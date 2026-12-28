"""The planner with Home Assistant: calendars, to-do lists, pictures, import and timers (example data only)."""

from __future__ import annotations

import base64
import json
from datetime import timedelta
from typing import Any

from homeassistant.core import (
    HomeAssistant,
    ServiceCall,
    ServiceResponse,
    SupportsResponse,
)
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)

from custom_components.family_planer import get_planner

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 32


def _planner(hass: HomeAssistant, entry: MockConfigEntry) -> Any:
    return get_planner(hass, entry.entry_id)


def _fake_calendar(hass: HomeAssistant, events: list[dict[str, Any]]) -> list[ServiceCall]:
    calls: list[ServiceCall] = []

    async def get_events(call: ServiceCall) -> ServiceResponse:
        calls.append(call)
        ids = call.data["entity_id"]
        return {e: {"events": events} for e in ([ids] if isinstance(ids, str) else ids)}

    hass.services.async_register("calendar", "get_events", get_events, supports_response=SupportsResponse.ONLY)
    return calls


def _fake_todo(hass: HomeAssistant, lists: dict[str, list[dict[str, Any]]]) -> None:
    async def get_items(call: ServiceCall) -> ServiceResponse:
        ids = call.data["entity_id"]
        ids = [ids] if isinstance(ids, str) else ids
        return {e: {"items": lists.get(e, [])} for e in ids}

    hass.services.async_register("todo", "get_items", get_items, supports_response=SupportsResponse.ONLY)


async def test_holidays_from_calendar(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    lea = planner.person_by_name("Lea")
    today = dt_util.now().date()
    start, end = today + timedelta(days=3), today + timedelta(days=10)
    _fake_calendar(hass, [{"summary": "Ferien", "start": start.isoformat(), "end": end.isoformat()},
                          {"summary": "Zahnarzt", "start": f"{today}T10:00:00+00:00", "end": f"{today}T11:00:00+00:00"}])
    hass.states.async_set("calendar.lea", "off")
    await planner.async_update_person(lea, {"calendar": "calendar.lea"})
    await planner.async_refresh_away(apply=True, rescan=True)
    await hass.async_block_till_done()
    assert planner.vacation_settings()["words"]
    assert planner.vacation_review, planner.vacation_review
    key = planner.vacation_review[0]["key"]
    await planner.async_vacation_decide(key, "away", family=True, label="ferien")
    await planner.async_refresh_away(apply=True)
    assert planner.away.get(lea)
    await planner.async_vacation_decide(key, None)
    # the timer for the next change and its retry run without errors
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(days=4))
    await hass.async_block_till_done()


async def test_calendar_error(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)

    async def broken(call: ServiceCall) -> ServiceResponse:
        raise RuntimeError("down")

    hass.services.async_register("calendar", "get_events", broken, supports_response=SupportsResponse.ONLY)
    hass.states.async_set("calendar.mia", "off")
    now = dt_util.now()
    assert await planner._events("calendar.mia", now, now + timedelta(days=1)) == []
    assert await planner._events("calendar.none", now, now + timedelta(days=1)) == []


async def test_picture_upload(hass: HomeAssistant, loaded: MockConfigEntry, tmp_path: Any) -> None:
    planner = _planner(hass, loaded)
    hass.config.config_dir = str(tmp_path)
    lea = planner.person_by_name("Lea")
    url = "data:image/png;base64," + base64.b64encode(PNG).decode()
    first = await planner.async_upload_image(lea, url)
    assert first.startswith("img:")
    second = await planner.async_upload_image(lea, url)
    await hass.async_block_till_done()
    assert second != first and planner.data["persons"][lea]["image"] == second
    for bad in ("data:text/plain;base64,AAAA", "data:image/png;base64," + base64.b64encode(b"nope").decode()):
        try:
            await planner.async_upload_image(lea, bad)
        except ValueError:
            pass
        else:
            raise AssertionError(bad)


async def test_name_list_becomes_todos(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    items = [{"uid": "1", "summary": "Lea Zimmer aufräumen", "status": "needs_action"},
             {"uid": "2", "summary": "Milch", "status": "needs_action"}]
    _fake_todo(hass, {"todo.familie": items})
    hass.states.async_set("todo.familie", "2")
    await planner.async_save_section("todos", {"name_lists": ["todo.familie"]})
    await planner.async_sync_name_lists()
    lea = planner.person_by_name("Lea")
    mine = [t for t in planner.data["todos"].values() if t.get("person_id") == lea and t.get("src")]
    assert len(mine) == 1
    # ticked off in the other app: booked here too
    items[0]["status"] = "completed"
    hass.states.async_set("todo.familie", "1")
    await hass.async_block_till_done()
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=5))
    await hass.async_block_till_done()
    await planner.async_sync_name_list("todo.familie")
    assert all(t["done"] for t in planner.data["todos"].values() if t.get("src"))
    # deleted in the other app: an open to-do goes away
    items.clear()
    items.append({"uid": "3", "summary": "Mia Hausaufgaben", "status": "needs_action"})
    await planner.async_sync_name_list("todo.familie")
    items.clear()
    await planner.async_sync_name_list("todo.familie")
    assert not [t for t in planner.data["todos"].values() if t.get("src") and not t["done"]]


async def test_refresh_all_reads_name_lists(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    items = [{"uid": "a", "summary": "Lea Velo putzen", "status": "needs_action"}]
    _fake_todo(hass, {"todo.familie": items})
    hass.states.async_set("todo.familie", "1")
    await planner.async_save_section("todos", {"name_lists": ["todo.familie"]})
    assert await planner.async_refresh_all() in (True, False)
    await hass.async_block_till_done()
    assert not hasattr(planner, "async_optimize_all")  # smart lists moved to Family Lists (0.25.0)


async def test_import_legacy(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)

    def fp1(data: dict[str, Any]) -> str:
        return "fp1:" + json.dumps(data)

    _fake_todo(hass, {
        "todo.fp_settings": [{"uid": "s", "summary": "Personen",
                              "description": fp1({"p": {"Lea": {"farbe": "#336699", "alias": ["Leli"]}, "Nina": {}}})},
                             {"uid": "o", "summary": "Andere"}],
        "todo.fp_plan": [{"uid": "p1", "summary": "Tisch decken", "description": fp1({"z": {"Lea": [1, 3]}, "r": {"Lea|1": [2, 0]}})},
                         {"uid": "p2", "summary": "Müll", "description": fp1({"k": "Mia", "t": [5]})},
                         {"uid": "p3", "summary": "", "description": "kaputt"}],
        "todo.fp_history": [{"uid": "h", "summary": "2026-12-01",
                             "description": fp1({"s": [["Lea", 2, 3]], "x": [["Mia", "Müll"]]})},
                            {"uid": "h2", "summary": "2026-12-02", "description": "fp1:{nope"}],
        "todo.fp_today": [{"uid": "t", "summary": "Tisch decken", "status": "completed", "description": fp1({"k": "Lea"})}],
    })
    counts = await planner.async_import_legacy("todo.fp_plan", "todo.fp_today", "todo.fp_history", "todo.fp_settings")
    assert counts["persons"] == 2 and counts["chores"] == 2 and counts["history_days"] == 2
    assert planner.person_by_name("Nina")


async def test_birthday_counts_double(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    tom = planner.person_by_name("Tom")
    today = planner.today()
    await planner.async_update_person(tom, {"birthday": today.replace(year=2015).isoformat()})
    await planner.async_adjust_points(tom, 10, "Bonus")
    planner._birthday_bonus()
    bonus = [e for e in planner.data["ledger"] if e.get("kind") == "bday"]
    if tom in planner.season()["birthdays"]:
        assert bonus and bonus[0]["pts"] == 10
        planner.data["ledger"][:] = [e for e in planner.data["ledger"] if e.get("kind") in ("bday",)]
        planner._birthday_bonus()
        assert not [e for e in planner.data["ledger"] if e.get("kind") == "bday"]


async def test_weather(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)

    async def forecasts(call: ServiceCall) -> ServiceResponse:
        ids = call.data["entity_id"]
        return {e: {"forecast": [{"temperature": 31, "condition": "sunny"}]} for e in ([ids] if isinstance(ids, str) else ids)}

    hass.services.async_register("weather", "get_forecasts", forecasts, supports_response=SupportsResponse.ONLY)
    hass.states.async_set("weather.home", "sunny", {"temperature": 28})
    await planner.async_save_section("seasons", {"weather": "weather.home"})
    await planner._weather()
    assert planner._wx.get("tmax") == 31
    await planner.async_refresh_season(force=True)


async def test_timers_and_shutdown(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    for hours in (1, 6, 25):
        async_fire_time_changed(hass, dt_util.utcnow() + timedelta(hours=hours))
        await hass.async_block_till_done()
    assert planner is not None
    assert await hass.config_entries.async_unload(loaded.entry_id)
    assert get_planner(hass, loaded.entry_id) is None


async def test_seasons_follow_the_location(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    """Automatic takes the latitude of Home Assistant; a fixed choice wins."""
    planner = _planner(hass, loaded)
    hass.config.latitude = 47.0
    assert planner.season_settings()["hemisphere"] == "auto"
    assert planner.south is False
    hass.config.latitude = -33.9
    assert planner.south is True
    await planner.async_save_section("seasons", {"hemisphere": "north"})
    assert planner.south is False
    await planner.async_save_section("seasons", {"hemisphere": "south"})
    hass.config.latitude = 47.0
    assert planner.south is True
    assert planner._season_cfg()["hemisphere"] == "south"
    await planner.async_save_section("seasons", {"hemisphere": "moon"})
    assert planner.season_settings()["hemisphere"] == "auto"
