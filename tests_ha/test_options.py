"""Every page of the options dialog."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.family_planer.const import (
    CONF_ALIASES,
    CONF_CALENDAR,
    CONF_COLOR,
    CONF_NAME,
    CONF_PERSON,
)


async def _open(hass: HomeAssistant, entry: MockConfigEntry, *path: str) -> dict[str, Any]:
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.MENU
    for step in path:
        result = await hass.config_entries.options.async_configure(result["flow_id"], {"next_step_id": step})
    return result


async def _send(hass: HomeAssistant, result: dict[str, Any], data: dict[str, Any]) -> dict[str, Any]:
    return await hass.config_entries.options.async_configure(result["flow_id"], data)


def _pid(entry: MockConfigEntry, name: str) -> str:
    return next(pid for pid, p in entry.runtime_data.data["persons"].items() if p["name"] == name)


async def test_menu_has_no_lists_or_modules(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    result = await hass.config_entries.options.async_init(loaded.entry_id)
    assert result["type"] is FlowResultType.MENU
    assert "lists" not in result["menu_options"] and "modules" not in result["menu_options"]  # moved to Family Lists (0.25.0)


async def test_design(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    result = await _open(hass, loaded, "design")
    assert result["step_id"] == "design"
    result = await _send(hass, result, {"language": "de", "theme": "dark", "accent": "aurora", "motion": "calm", "panel": True,
                                        "panel_title": "Planer", "idle_seconds": 60,
                                        "fullscreen_dblclick": True, "fullscreen_auto": False})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    settings = loaded.runtime_data.settings
    assert (settings["theme"], settings["accent"], settings["motion"]) == ("dark", "aurora", "calm")


async def test_vacation(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    result = await _open(hass, loaded, "week", "vacation")
    result = await _send(hass, result, {"enabled": True, "words": "Ferien, Urlaub", "scope": "family",
                                        "min_hours": 20, "refresh_minutes": 45, "rescan": True})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert loaded.runtime_data.vacation_settings()["words"] == ["Ferien", "Urlaub"]


async def test_school(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    result = await _open(hass, loaded, "week", "school")
    result = await _send(hass, result, {CONF_PERSON: _pid(loaded, "Lea")})
    assert result["step_id"] == "school_edit"
    bad = {"mon_start": "10:00:00", "mon_end": "09:00:00", "tue_start": "08:00:00", "travel": False}
    result = await _send(hass, result, bad)
    assert result["errors"] == {"mon_end": "bad_times", "tue_end": "bad_times"}
    overlap = {"wed_start": "08:00:00", "wed_end": "12:00:00", "wed_start2": "11:00:00", "wed_end2": "15:00:00", "travel": False}
    result = await _send(hass, result, overlap)
    assert result["errors"] == {"wed_end2": "bad_times"}
    good = {"mon_start": "08:00:00", "mon_end": "12:00:00", "mon_start2": "13:30:00", "mon_end2": "15:30:00",
            "travel": True, "travel_minutes": 10}
    result = await _send(hass, result, good)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()


async def test_school_for_a_removed_person(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    result = await _open(hass, loaded, "week", "school")
    pid = _pid(loaded, "Tom")
    await loaded.runtime_data.async_remove_person(pid)
    result = await _send(hass, result, {CONF_PERSON: pid})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "unknown_person"


async def test_rewards(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = loaded.runtime_data
    planner.data["rewards"].clear()
    for step in ("reward_select", "reward_remove"):
        result = await _open(hass, loaded, "week", "rewards", step)
        assert result["reason"] == "no_rewards"
    result = await _open(hass, loaded, "week", "rewards", "reward_add")
    reward = {"title": "Kino", "icon": "mdi:movie", "cost": 200, "approval": True, "persons": [], "per_week": 1}
    result = await _send(hass, result, reward)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    rid = next(iter(planner.data["rewards"]))
    result = await _open(hass, loaded, "week", "rewards", "reward_select")
    result = await _send(hass, result, {"reward": rid})
    assert result["step_id"] == "reward_edit"
    result = await _send(hass, result, {**reward, "title": "Kino gross"})
    assert planner.data["rewards"][rid]["title"] == "Kino gross"
    result = await _open(hass, loaded, "week", "rewards", "reward_select")
    planner.data["rewards"].clear()
    result = await _send(hass, result, {"reward": rid})
    assert result["reason"] == "no_rewards"
    await planner.async_save_reward(None, reward)
    rid = next(iter(planner.data["rewards"]))
    result = await _open(hass, loaded, "week", "rewards", "reward_remove")
    result = await _send(hass, result, {"reward": rid})
    assert not planner.data["rewards"]


async def test_gamification_and_pin(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    base = {"mode": "fair", "day_points": 30, "default_points": 10, "day_bonus": 5, "streak_bonus": 5,
            "reward_value": 20, "currency": "CHF", "remove_pin": False}
    result = await _open(hass, loaded, "week", "rewards", "gamification")
    result = await _send(hass, result, {**base, "pin": "12"})
    assert result["errors"] == {"pin": "bad_pin"}
    result = await _send(hass, result, {**base, "pin": "482915"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert not loaded.runtime_data.pin_default
    result = await _open(hass, loaded, "week", "rewards", "gamification")
    result = await _send(hass, result, {**base, "remove_pin": True})
    assert loaded.runtime_data.pin_default


async def test_announce(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    base = {"enabled": True, "start": "15:00:00", "end": "20:00:00", "cooldown": 60, "all_done": False,
            "queue": False, "queue_start": "07:00:00", "queue_end": "21:00:00", "queue_rewards": False,
            "queue_special": False, "max_items": 3, "reward_hours": 0}
    result = await _open(hass, loaded, "week", "announce")
    result = await _send(hass, result, base)
    assert result["errors"] == {"motion": "no_motion"}
    result = await _send(hass, result, {**base, "motion": ["binary_sensor.flur"]})
    assert result["errors"] == {"base": "no_target"}
    result = await _send(hass, result, {**base, "motion": ["binary_sensor.flur"], "notify": ["notify.wohnzimmer"],
                                        "persons": [_pid(loaded, "Lea")]})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()


async def test_week_settings(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    data = {"rollover_time": "04:00:00", "match_names": True, "show_owner": False, "admin_only_edit": False,
            "reliability_days": 30, "school_gap": 0, "school_window": 60, "todo_confirm": True, "todo_size": "s",
            "todo_keep_days": 1}
    result = await _open(hass, loaded, "week", "week_settings")
    result = await _send(hass, result, data)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    result = await _open(hass, loaded, "week", "week_settings")
    result = await _send(hass, result, data)  # same time: no reload
    assert result["type"] is FlowResultType.CREATE_ENTRY


async def test_persons(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    result = await _open(hass, loaded, "week", "person_add")
    result = await _send(hass, result, {CONF_NAME: " "})
    assert result["errors"] == {CONF_NAME: "no_persons"}
    result = await _send(hass, result, {CONF_NAME: "lea"})
    assert result["errors"] == {CONF_NAME: "duplicate_person"}
    result = await _send(hass, result, {CONF_NAME: "Nora", CONF_COLOR: "#ff0000", CONF_ALIASES: "Nori"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    result = await _open(hass, loaded, "week", "person_select")
    result = await _send(hass, result, {CONF_PERSON: _pid(loaded, "Nora")})
    assert result["step_id"] == "person_edit"
    result = await _send(hass, result, {CONF_NAME: ""})
    assert result["errors"] == {CONF_NAME: "no_persons"}
    result = await _send(hass, result, {CONF_NAME: "Mia"})
    assert result["errors"] == {CONF_NAME: "duplicate_person"}
    result = await _send(hass, result, {CONF_NAME: "Nora", CONF_ALIASES: "Nori, No", CONF_CALENDAR: "calendar.schule"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    result = await _open(hass, loaded, "week", "person_select")
    pid = _pid(loaded, "Nora")
    await loaded.runtime_data.async_remove_person(pid)
    result = await _send(hass, result, {CONF_PERSON: pid})
    assert result["reason"] == "unknown_person"
    result = await _open(hass, loaded, "week", "person_remove")
    result = await _send(hass, result, {CONF_PERSON: _pid(loaded, "Tom")})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()


async def test_reward_removed_while_editing(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = loaded.runtime_data
    reward = {"title": "Kino", "icon": "mdi:movie", "cost": 200, "approval": True, "persons": [], "per_week": 1}
    first = await planner.async_save_reward(None, reward)
    await planner.async_save_reward(None, {**reward, "title": "Glace"})
    result = await _open(hass, loaded, "week", "rewards", "reward_select")
    planner.data["rewards"].pop(first)
    result = await _send(hass, result, {"reward": first})
    assert result["reason"] == "no_rewards"
