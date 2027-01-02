"""Security fixes of 0.28.1: PIN lock, start PIN, read errors, photo type."""

from __future__ import annotations

import asyncio
import base64
from typing import Any

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, ServiceResponse, SupportsResponse
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.family_planer.settings_spec import DEFAULT_PIN

from .test_websocket import NEW_PIN, Client, _planner


async def test_parallel_pin_tries_hit_the_limit(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    await planner.async_set_pin(NEW_PIN)
    res = await asyncio.gather(*(planner.async_check_pin(f"{n:04d}") for n in range(20)))
    assert res.count("wrong") == 5 and res.count("locked") == 15
    assert await planner.async_check_pin(NEW_PIN) == "locked"
    assert await planner.async_check_pin(None) == "locked"


async def test_only_an_admin_replaces_the_start_pin(
    hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any, hass_read_only_access_token: str
) -> None:
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    assert await user.err("pin/change", old=DEFAULT_PIN, new=NEW_PIN) == "unauthorized"
    assert _planner(hass, loaded).pin_default
    admin = Client(await hass_ws_client(hass))
    await admin.ok("pin/change", old=DEFAULT_PIN, new=NEW_PIN)
    await user.ok("pin/change", old=NEW_PIN, new="86420")  # with the own PIN every parent can change it


async def test_admin_only_option_covers_the_settings(
    hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any, hass_read_only_access_token: str
) -> None:
    planner = _planner(hass, loaded)
    await planner.async_set_pin(NEW_PIN)
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    token = (await user.ok("pin/unlock", pin=NEW_PIN))["token"]
    await user.ok("reward/save", token=token, data={"title": "Kino", "cost": 50})
    await planner.async_update_settings({"admin_only_edit": True})
    for cmd, data in (("settings/save", {"section": "general", "data": {}}), ("reward/save", {"data": {"title": "x"}})):
        assert await user.err(cmd, token=token, **data) == "unauthorized"


async def test_list_error_keeps_the_todos(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    answer: dict[str, Any] = {"items": [{"uid": "1", "summary": "Lea Tisch decken", "status": "needs_action"}]}

    async def get_items(call: ServiceCall) -> ServiceResponse:
        if answer.get("error"):
            raise TimeoutError
        return {call.data["entity_id"]: {"items": answer["items"]}}

    hass.services.async_register("todo", "get_items", get_items, supports_response=SupportsResponse.ONLY)
    hass.states.async_set("todo.familie", "1")
    await planner.async_sync_name_list("todo.familie")
    before = dict(planner.data["todos"])
    assert len(before) == 1
    answer["error"] = True
    await planner.async_sync_name_list("todo.familie")
    assert planner.data["todos"] == before
    answer.update(error=False, items=[])  # the list is really empty: now the to-do goes
    await planner.async_sync_name_list("todo.familie")
    assert not planner.data["todos"]


async def test_calendar_error_keeps_the_absences(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    lea = planner.person_by_name("Lea")
    planner.data["persons"][lea]["calendar"] = "calendar.lea"
    hass.states.async_set("calendar.lea", "off")
    today = dt_util.now().date()
    state = {"error": True}

    async def get_events(call: ServiceCall) -> ServiceResponse:
        if state["error"]:
            raise TimeoutError
        from datetime import timedelta

        event = {"summary": "Ferien", "start": today.isoformat(), "end": (today + timedelta(days=3)).isoformat()}
        return {call.data["entity_id"]: {"events": [event]}}

    hass.services.async_register("calendar", "get_events", get_events, supports_response=SupportsResponse.ONLY)
    await planner.async_refresh_away()
    assert not planner.away and "calendar.lea" not in planner.vacation_settings()["scanned"]  # learned later
    state["error"] = False
    await planner.async_refresh_away()
    known = {k: set(v) for k, v in planner.away.items()}
    assert known.get(lea)
    state["error"] = True
    await planner.async_refresh_away(apply=True)
    assert planner.away == known


async def test_one_broken_calendar_does_not_stop_the_others(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    from datetime import timedelta

    planner = _planner(hass, loaded)
    lea, mia = list(planner.data["persons"])[:2]
    today = dt_util.now().date()
    planner.settings["vacation"] = {**planner.vacation_settings(), "scope": "owner"}
    for pid, cal in ((lea, "calendar.lea"), (mia, "calendar.mia")):
        planner.data["persons"][pid]["calendar"] = cal
        hass.states.async_set(cal, "off")
    broken: set[str] = set()
    names = {"calendar.lea": "Herbstferien", "calendar.mia": "Ferien"}

    async def get_events(call: ServiceCall) -> ServiceResponse:
        cal = call.data["entity_id"]
        if cal in broken:
            raise TimeoutError
        event = {"summary": names[cal], "start": today.isoformat(), "end": (today + timedelta(days=3)).isoformat()}
        return {cal: {"events": [event] if names[cal] else []}}

    hass.services.async_register("calendar", "get_events", get_events, supports_response=SupportsResponse.ONLY)
    await planner.async_refresh_away()
    await planner.async_refresh_season(force=True)
    assert planner.away[lea] and planner.away[mia]
    ferien = [f["key"] for f in planner.data["ferien"]]
    assert "ferien_herbst" in ferien
    broken.add("calendar.lea")
    names["calendar.mia"] = ""
    await planner.async_refresh_away()
    await planner.async_refresh_season(force=True)
    assert planner.away.get(lea) and not planner.away.get(mia)  # Mia's holiday was deleted, Lea's only cannot be read
    assert "ferien_herbst" in [f["key"] for f in planner.data["ferien"]] and planner._ferien_day is None
    # after a restart: nothing read yet, the calendar is not even there
    planner._cal_last = {}
    hass.states.async_remove("calendar.lea")
    await planner.async_refresh_away(apply=True)
    assert planner.away.get(lea) and planner.data["away_known"]["calendar.lea"][lea]
    # Lea's autumn holidays and absences are deleted while Mia's calendar does not answer: only Mia's are kept
    hass.states.async_set("calendar.lea", "off")
    broken.clear()
    names["calendar.mia"] = "Sportferien"
    await planner.async_refresh_away()
    await planner.async_refresh_season(force=True)
    broken.add("calendar.mia")
    names["calendar.lea"] = ""
    planner._cal_last = {}
    await planner.async_refresh_away()
    await planner.async_refresh_season(force=True)
    assert not planner.away.get(lea) and planner.away[mia]
    assert [f["key"] for f in planner.data["ferien"]] == ["ferien_sport"]
    # the calendar of Mia is taken away: nothing of it is kept, and old days are not kept either
    planner.data["persons"][mia]["calendar"] = ""
    await planner.async_refresh_away()
    assert not planner.away.get(mia)
    planner.data["persons"][mia]["calendar"] = "calendar.mia"
    hass.states.async_remove("calendar.lea")
    planner._cal_last = {}
    old = (today - timedelta(days=200)).isoformat()
    planner.data["away_known"] = {"calendar.lea": {lea: {today.isoformat(): "holiday", old: "holiday"}, "gone": {}}}
    await planner._store.async_save(planner.data)
    assert await hass.config_entries.async_reload(loaded.entry_id)
    await hass.async_block_till_done()
    assert _planner(hass, loaded).away[lea] == {today.isoformat()}


async def test_photo_must_match_its_type(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = _planner(hass, loaded)
    lea = planner.person_by_name("Lea")
    for kind, raw in (("png", b"\xff\xd8\xff" + b"0" * 20), ("webp", b"0000" + b"0000" + b"WEBP" + b"0" * 9)):
        data = f"data:image/{kind};base64," + base64.b64encode(raw).decode()
        with pytest.raises(ValueError):
            await planner.async_upload_image(lea, data)
