"""Spoken reminders and the diagnostics download (example data only)."""

from __future__ import annotations

from datetime import timedelta
from typing import Any

from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)

from custom_components.family_planer import get_planner
from custom_components.family_planer.diagnostics import (
    async_get_config_entry_diagnostics,
)


def _planner(hass: HomeAssistant, entry: MockConfigEntry) -> Any:
    return get_planner(hass, entry.entry_id)


def _notify(hass: HomeAssistant) -> list[ServiceCall]:
    calls: list[ServiceCall] = []

    async def send(call: ServiceCall) -> None:
        calls.append(call)

    async def broken(call: ServiceCall) -> None:
        raise RuntimeError("speaker offline")

    hass.services.async_register("notify", "send_message", send)
    hass.services.async_register("script", "turn_on", broken)
    return calls


async def _chore_for_everyone(planner: Any) -> None:
    every_day = {str(d): {} for d in range(1, 8)}
    assign = {pid: every_day for pid in planner.data["persons"]}
    await planner.async_save_chore(None, {"title": "Ratten füttern", "assign": assign})
    await planner.async_rollover()


async def test_motion_reminder(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    calls = _notify(hass)
    await _chore_for_everyone(planner)
    hass.states.async_set("binary_sensor.flur", "off")
    await planner.async_save_section("announce", {"enabled": True, "motion": ["binary_sensor.flur"],
                                                  "notify": ["notify.handy"], "scripts": ["script.gong"],
                                                  "start": "00:00", "end": "23:59", "queue_start": "00:00",
                                                  "queue_end": "23:59"})
    planner.announcer.start()
    assert planner.announcer.enqueue("Essen ist fertig", dt_util.now() + timedelta(hours=1), key="food")
    planner.announcer._pending["evening"] = planner.today().isoformat()
    hass.states.async_set("binary_sensor.flur", "on")
    await hass.async_block_till_done()
    assert calls and "Essen ist fertig" in calls[0].data["message"]
    # cooldown: a second motion right away says nothing new
    hass.states.async_set("binary_sensor.flur", "off")
    hass.states.async_set("binary_sensor.flur", "on")
    await hass.async_block_till_done()
    assert len(calls) == 1
    # timed announcements wait for the next motion when a sensor is set
    assert await planner.announcer.async_timed("evening") == ""
    assert await planner.announcer.async_timed("birthday") == ""
    planner.announcer.stop()


async def test_fixed_times_and_done(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    calls = _notify(hass)
    await _chore_for_everyone(planner)
    tom = planner.person_by_name("Tom")
    await planner.async_update_person(tom, {"birthday": planner.today().replace(year=2016).isoformat()})
    await planner.async_save_section("announce", {"enabled": True, "fixed": True, "notify": ["notify.handy"],
                                                  "times": ["12:30"], "praise": True})
    planner.announcer.start()
    assert await planner.announcer.async_timed("fixed")
    assert await planner.announcer.async_timed("evening")
    await planner.announcer.async_timed("birthday")
    for _ in range(6):  # more birthday lines than times: the list ends
        await planner.announcer.async_timed("birthday")
    for iid in list(planner.data["items"]):
        await planner.async_set_item(iid, True)
    kind, message = planner.announcer.build()
    assert kind == "done" and message
    assert await planner.announcer.async_check(force=True)
    await planner.announcer.async_timed("fixed")  # praise path
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(days=1))
    await hass.async_block_till_done()
    assert calls
    planner.announcer.stop()


async def test_bad_time_is_ignored(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    planner.announcer._at("late", "fixed")
    assert not planner.announcer._timers


async def test_nobody_home(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    today = planner.today().isoformat()
    planner.away = {pid: {today} for pid in planner.data["persons"]}
    assert planner.announcer._timed_text("evening") == ""


async def test_diagnostics(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    hass.states.async_set("todo.einkauf", "0")
    await planner.async_save_section("todos", {"name_lists": ["todo.einkauf"]})
    lea = planner.person_by_name("Lea")
    planner.away_spans = {lea: [{"start": "2026-12-20", "end": "2026-12-27", "kind": "holiday"}]}
    planner.vacation_review = [{"key": "k", "kind": "holiday", "start": "2026-12-20", "end": "2026-12-27",
                                "persons": [lea], "decision": None, "chosen": [], "family": False}]
    diag = await async_get_config_entry_diagnostics(hass, loaded)
    assert diag["counts"]["persons"] == 4
    assert diag["name_lists"] == [{"entity_available": True}] and "lists" not in diag
    assert next(iter(diag["away"]["spans"].values()))[0] == "holiday"
    text = str(diag)
    assert "2026-12" not in text  # no dates: they tell when the house is empty
    for name in ("Lea", "Mia", "Sarah", "Tom", "Einkauf"):
        assert name not in text  # no names or list titles in the download
