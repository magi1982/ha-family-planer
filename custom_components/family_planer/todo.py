"""To-do lists of the planner.

* One list per family member with the chores that can be done today. Ticking an item here (dashboard, Assist,
  Alexa via HA) counts exactly like ticking it on the planner card.
* Three admin lists (switched off by default): special chores, the chore plan and to-dos. Administrators can
  add, change and delete entries there with a title and a few "key: value" lines (see admin_lists.py) – e.g.
  from an automation, a script or an assistant – without the parent PIN. Everybody else may only read them.
"""
from __future__ import annotations

from typing import cast, Any

from datetime import date

from homeassistant.components.todo import TodoItem, TodoItemStatus, TodoListEntity, TodoListEntityFeature
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import FamilyPlanerConfigEntry, admin_lists, engine, persontodos
from .const import DOMAIN, SIGNAL_UPDATE
from .const import MODULE_WEEK
from .entity import PersonEntity

PARALLEL_UPDATES = 0


async def async_setup_entry(hass: HomeAssistant, entry: FamilyPlanerConfigEntry,
                            async_add_entities: AddEntitiesCallback) -> None:
    planner = entry.runtime_data
    if not planner.module_on(MODULE_WEEK):
        return
    async_add_entities([*(PersonChoresTodo(planner, pid) for pid in planner.data["persons"]),
                        SonderAdminTodo(planner), PlanAdminTodo(planner), TodosAdminTodo(planner)])


class PersonChoresTodo(PersonEntity, TodoListEntity):
    """Today's chores of one person."""

    _attr_translation_key = "chores"
    _attr_supported_features = TodoListEntityFeature.UPDATE_TODO_ITEM

    def __init__(self, planner: Any, person_id: str) -> None:
        super().__init__(planner, person_id, "chores")

    @property
    def todo_items(self) -> list[TodoItem]:
        today = self.planner.today()
        return [
            TodoItem(
                summary=it.get("title", ""),
                uid=iid,
                status=TodoItemStatus.COMPLETED if it.get("done") else TodoItemStatus.NEEDS_ACTION,
                due=date.fromisoformat(it["due"]) if it.get("due") and it["due"] != it.get("start") else None,
            )
            for iid, it in engine.active_items(self.planner.data["items"], self.person_id, today)
        ]

    async def async_update_todo_item(self, item: TodoItem) -> None:
        if item.uid is None or item.uid not in self.planner.data["items"]:
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="unknown_item")
        await self.planner.async_set_item(item.uid, item.status == TodoItemStatus.COMPLETED)


# ------------------------------------------------------------------------------------------------ admin lists

_EDIT = (TodoListEntityFeature.CREATE_TODO_ITEM | TodoListEntityFeature.UPDATE_TODO_ITEM
         | TodoListEntityFeature.DELETE_TODO_ITEM | TodoListEntityFeature.SET_DESCRIPTION_ON_ITEM)


class AdminTodo(TodoListEntity):
    """A planner area as an editable list – administrators only, off until switched on in Home Assistant."""

    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_entity_registry_enabled_default = False
    _attr_supported_features = _EDIT
    key = ""

    def __init__(self, planner: Any) -> None:
        self.planner = planner
        entry_id = planner.entry.entry_id
        self._attr_translation_key = f"admin_{self.key}"
        self._attr_unique_id = f"{entry_id}_admin_{self.key}"
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, entry_id)}, name="Family Planer",
                                            manufacturer="Family Planer", model="Planner")

    async def async_added_to_hass(self) -> None:
        self.async_on_remove(async_dispatcher_connect(
            self.hass, SIGNAL_UPDATE.format(self.planner.entry.entry_id), self.async_write_ha_state))

    async def _check_admin(self) -> None:
        """Changes need an administrator; calls without a user (automations, scripts) were set up by one."""
        ctx = self._context
        user_id = ctx.user_id if ctx is not None else None
        if user_id is None:
            return
        user = await self.hass.auth.async_get_user(user_id)
        if user is None or not user.is_admin:
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="admin_only")

    @staticmethod
    def _bad(err: admin_lists.ParseError | ValueError | KeyError) -> ServiceValidationError:
        key = getattr(err, "key", "title")
        value = getattr(err, "value", "")
        return ServiceValidationError(translation_domain=DOMAIN, translation_key="admin_list_value",
                                      translation_placeholders={"key": str(key), "value": str(value)[:80]})

    @property
    def _persons(self) -> dict[str, Any]:
        return cast("dict[str, Any]", self.planner.data["persons"])



class SonderAdminTodo(AdminTodo):
    """Special chores: ticked = switched off (paused), open = active."""

    key = "sonder"

    @property
    def todo_items(self) -> list[TodoItem]:
        defs = sorted(self.planner.data["sonder"].items(), key=lambda x: (not x[1].get("on", True), x[1].get("title", "").lower()))
        return [TodoItem(summary=df.get("title", ""), uid=sid, description=admin_lists.format_sonder(df, self._persons, self.planner.lang),
                         status=TodoItemStatus.NEEDS_ACTION if df.get("on", True) else TodoItemStatus.COMPLETED)
                for sid, df in defs]

    async def async_create_todo_item(self, item: TodoItem) -> None:
        await self._check_admin()
        try:
            spec = admin_lists.parse_sonder(item.summary or "", item.description, self._persons, self.planner.today())
        except (admin_lists.ParseError, ValueError) as err:
            raise self._bad(err) from err
        spec["on"] = item.status != TodoItemStatus.COMPLETED
        await self.planner.async_sonder_save(None, spec)

    async def async_update_todo_item(self, item: TodoItem) -> None:
        await self._check_admin()
        cur = self.planner.data["sonder"].get(item.uid or "")
        if cur is None:
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="unknown_item")
        try:
            parsed = admin_lists.parse_sonder(item.summary or cur.get("title", ""), item.description,
                                              self._persons, self.planner.today())
        except (admin_lists.ParseError, ValueError) as err:
            raise self._bad(err) from err
        spec = admin_lists.merge_sonder(cur, parsed, item.description)
        spec["on"] = item.status != TodoItemStatus.COMPLETED if item.status is not None else cur.get("on", True)
        await self.planner.async_sonder_save(item.uid, spec)

    async def async_delete_todo_items(self, uids: list[str]) -> None:
        await self._check_admin()
        for uid in uids:
            await self.planner.async_sonder_delete(uid)


class PlanAdminTodo(AdminTodo):
    """The chore plan (what is due on which day for whom). Ticking has no meaning here."""

    key = "plan"

    @property
    def todo_items(self) -> list[TodoItem]:
        chores = sorted(self.planner.data["chores"].items(), key=lambda x: x[1].get("title", "").lower())
        return [TodoItem(summary=c.get("title", ""), uid=cid, description=admin_lists.format_chore(c, self._persons, self.planner.lang),
                         status=TodoItemStatus.NEEDS_ACTION) for cid, c in chores]

    def _parse(self, item: TodoItem, title: str) -> dict[str, Any]:
        today = self.planner.today()
        try:
            return admin_lists.parse_chore(title, item.description, self._persons, today, engine.week_index(today))
        except (admin_lists.ParseError, ValueError) as err:
            raise self._bad(err) from err

    async def async_create_todo_item(self, item: TodoItem) -> None:
        await self._check_admin()
        await self.planner.async_save_chore(None, self._parse(item, item.summary or ""))

    async def async_update_todo_item(self, item: TodoItem) -> None:
        await self._check_admin()
        cur = self.planner.data["chores"].get(item.uid or "")
        if cur is None:
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="unknown_item")
        if item.description is None or item.description == admin_lists.format_chore(cur, self._persons, self.planner.lang):
            # only the title (or the tick) changed: keep the plan exactly as it is
            spec = {**cur, "title": item.summary or cur.get("title", "")}
        else:
            spec = self._parse(item, item.summary or cur.get("title", ""))
        await self.planner.async_save_chore(item.uid, spec)

    async def async_delete_todo_items(self, uids: list[str]) -> None:
        await self._check_admin()
        for uid in uids:
            await self.planner.async_delete_chore(uid)


class TodosAdminTodo(AdminTodo):
    """To-dos of all family members: ticking works like on the planner (coins are booked)."""

    key = "todos"

    @property
    def todo_items(self) -> list[TodoItem]:
        todos = sorted(self.planner.data["todos"].items(), key=lambda x: (bool(x[1].get("done")), x[1].get("created") or ""))
        return [TodoItem(summary=t.get("title", ""), uid=tid, description=admin_lists.format_todo(t, self._persons, self.planner.lang),
                         status=TodoItemStatus.COMPLETED if t.get("done") else TodoItemStatus.NEEDS_ACTION)
                for tid, t in todos if t.get("person_id") in self._persons]

    async def async_create_todo_item(self, item: TodoItem) -> None:
        await self._check_admin()
        try:
            pids, title, size = admin_lists.parse_todo(item.summary or "", item.description, self._persons,
                                                       persontodos.match)
        except (admin_lists.ParseError, ValueError) as err:
            raise self._bad(err) from err
        for pid in pids:
            tid = await self.planner.async_save_todo(None, {"title": title, "person_id": pid, "size": size}, True)
            if item.status == TodoItemStatus.COMPLETED:
                await self.planner.async_set_todo(tid, True)

    async def async_update_todo_item(self, item: TodoItem) -> None:
        await self._check_admin()
        cur = self.planner.data["todos"].get(item.uid or "")
        if cur is None:
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="unknown_item")
        title, pid, size = item.summary or cur.get("title", ""), cur.get("person_id"), None
        if item.description is not None:
            try:
                pids, title, size = admin_lists.parse_todo(title, item.description, self._persons, persontodos.match)
            except (admin_lists.ParseError, ValueError) as err:
                raise self._bad(err) from err
            pid = pids[0]
        try:
            await self.planner.async_save_todo(item.uid, {"title": title, "person_id": pid, "size": size}, size is not None)
        except (ValueError, KeyError) as err:
            raise self._bad(err) from err
        if item.status is not None:
            await self.planner.async_set_todo(item.uid, item.status == TodoItemStatus.COMPLETED)

    async def async_delete_todo_items(self, uids: list[str]) -> None:
        await self._check_admin()
        for uid in uids:
            await self.planner.async_delete_todo(uid)
