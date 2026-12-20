"""Tierchen part 1 in Home Assistant: feed all, play with all, garden of 8, only garden pets get hungry (example data)."""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.family_planer import get_planner, pets

from .test_websocket import Client


def _setup(planner: Any, pid: str, n: int) -> dict[str, Any]:
    """n hatched pets for one child, all a bit hungry and bored."""
    planner._pets_sync()
    st = planner.data["pets"][pid]
    st["on"] = True
    now = dt_util.now()
    st["pets"].clear()
    st.pop("home", None)
    st.pop("seen_home", None)
    for i in range(n):
        st["pets"][f"t{i}"] = {**pets.new_egg(now), "kind": "fuchs", "step": 2, "hunger": 40, "durst": 40, "laune": 40,
                               "energie": 90}
    st["active"] = "t0"
    return st


async def test_feed_play_home_and_only_garden_gets_hungry(hass: HomeAssistant, loaded: MockConfigEntry) -> None:
    planner = get_planner(hass, loaded.entry_id)
    await planner.async_save_section("pets", {"enabled": True, "wheel": True})
    lea = planner.person_by_name("Lea")
    st = _setup(planner, lea, 10)
    st["inv"].update({"futter": 30, "wasser": 30, "ball": 1})
    res = await planner.async_pet(lea, "feed_all", {})
    assert res["pets"] == 8 and res["given"]["futter"] > 0
    assert all(st["pets"][k]["hunger"] == 40 for k in ("t8", "t9"))  # waiting pets are not fed
    res = await planner.async_pet(lea, "play_all", {})
    assert len(res["played"]) == 8 and st["inv"]["ball"] == 1  # the toy stays
    with pytest.raises(pets.PetError):
        await planner.async_pet(lea, "home", {"pet": "t9", "on": True})  # garden full
    with pytest.raises(pets.PetError):
        await planner.async_pet(lea, "home", {"pet": "t0", "on": False})  # active pet stays
    await planner.async_pet(lea, "home", {"pet": "t7", "on": False})
    res = await planner.async_pet(lea, "home", {"pet": "t9", "on": True})
    assert res["home"] and "t9" in st["home"] and "t7" not in st["home"]
    # 48 hours later: garden pets got hungry, the waiting pet did not, and nothing is caught up when it comes back
    then = (dt_util.now() - timedelta(hours=48)).isoformat()
    for p in st["pets"].values():
        p["vt"] = then
    before = st["pets"]["t7"]["hunger"]
    planner._pets_sync()
    assert st["pets"]["t7"]["hunger"] == before
    assert st["pets"]["t9"]["hunger"] < 100
    assert planner.pets_view()


async def test_websocket_non_admin_tablet(hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any,
                                          hass_read_only_access_token: str) -> None:
    """The family tablet (no admin) can use the new buttons; bad values are refused by the schema."""
    planner = get_planner(hass, loaded.entry_id)
    await planner.async_save_section("pets", {"enabled": True, "wheel": True})
    lea = planner.person_by_name("Lea")
    st = _setup(planner, lea, 2)
    st["inv"].update({"futter": 5, "wasser": 5, "ball": 1})
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    res = await user.ok("pet", person_id=lea, action="feed_all")
    assert res["given"]["futter"] >= 1
    await user.ok("pet", person_id=lea, action="play_all")
    msg = await user.call("pet", person_id=lea, action="home", pet="t1", on=False)
    assert msg["success"], msg
    msg = await user.call("pet", person_id=lea, action="home", pet="x" * 40, on=True)
    assert not msg["success"]
    msg = await user.call("pet", person_id=lea, action="home", pet="t1", on="ja")
    assert not msg["success"]
