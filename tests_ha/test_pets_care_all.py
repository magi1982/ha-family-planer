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


async def test_trips_plants_and_shop_in_home_assistant(hass: HomeAssistant, loaded: MockConfigEntry,
                                                        hass_ws_client: Any, hass_read_only_access_token: str) -> None:
    """Part 2 over the websocket as the family tablet (no admin): trip, collect, plant, harvest, sell, trade, buy."""
    planner = get_planner(hass, loaded.entry_id)
    await planner.async_save_section("pets", {"enabled": True, "wheel": True})
    lea = planner.person_by_name("Lea")
    st = _setup(planner, lea, 3)
    st["inv"].update({"futter": 20, "wasser": 20, "s_seerose": 1, "kitzelfeder": 1, "holz": 2})
    st["pts"] = 100
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    res = await user.ok("pet", person_id=lea, action="trip", pet="t1", place="strand", days=1)
    trip = res["trip"]["id"]
    assert "t1" in planner.pets_view()[lea]["away"]
    assert (await user.call("pet", person_id=lea, action="trip", pet="t2", place="mond", days=1))["success"] is False
    assert (await user.call("pet", person_id=lea, action="trip", pet="t2", place="see", days=3))["success"] is False
    msg = await user.call("pet", person_id=lea, action="collect", trip=trip)
    assert msg["error"]["code"] == "pet_not_back"
    st["trips"][0]["back"] = planner.today().isoformat()
    res = await user.ok("pet", person_id=lea, action="collect", trip=trip)
    assert len(res["finds"]) >= 2
    await user.ok("pet", person_id=lea, action="plant", kind="seerose")
    st["plants"]["seerose"]["ripe"] = True
    await user.ok("pet", person_id=lea, action="harvest", kind="seerose")
    assert (await user.ok("pet", person_id=lea, action="sell", item="holz"))["pts"] == 2
    await user.ok("pet", person_id=lea, action="buy", item="kompass")
    st["souv"].update({"muschel": 4})
    st["souv"].pop("seeglas", None)  # the trip may have found it already
    await user.ok("pet", person_id=lea, action="trade", place="strand", item="seeglas")
    st["pets"]["t2"]["v"]["laune"] = 30
    await user.ok("pet", person_id=lea, action="use", pet="t2", item="kitzelfeder")
    await planner.async_save_section("pets", {"enabled": True, "trips": False})
    msg = await user.call("pet", person_id=lea, action="trip", pet="t2", place="see", days=1)
    assert msg["error"]["code"] == "pet_trips_off"


async def test_garden_tree_and_shop_in_home_assistant(hass: HomeAssistant, loaded: MockConfigEntry,
                                                       hass_ws_client: Any, hass_read_only_access_token: str) -> None:
    """Part 3 over the websocket as the family tablet (no admin): build, buy, craft, deco, claim, the daily wish."""
    planner = get_planner(hass, loaded.entry_id)
    await planner.async_save_section("pets", {"enabled": True, "wheel": True})
    lea = planner.person_by_name("Lea")
    st = _setup(planner, lea, 2)
    st["inv"].update({"futter": 20, "wasser": 20, "sand": 12, "moos": 6, "keks": 2})
    for toy in ("frisbee", "trampolin", "rutschbahn"):  # the one-time toy present is random and may be one of these
        st["inv"].pop(toy, None)
    st["pts"] = 500
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    assert (await user.ok("pet", person_id=lea, action="build", place="teich"))["stage"] == 1
    assert not (await user.call("pet", person_id=lea, action="build", place="dach"))["success"]
    assert (await user.call("pet", person_id=lea, action="build", place="wald"))["error"]["code"] == "pet_bad_place"
    assert (await user.call("pet", person_id=lea, action="build", place="kletter"))["error"]["code"] == "pet_no_material"
    res = await user.ok("pet", person_id=lea, action="buy", item="frisbee")
    assert res["pts"] == 440 and st["inv"]["frisbee"] == 1
    assert (await user.call("pet", person_id=lea, action="buy", item="frisbee"))["error"]["code"] == "pet_have_it"
    await user.ok("pet", person_id=lea, action="buy", item="blumenbeet", craft=True)
    assert "blumenbeet" in st["yard"]["deco"] and st["inv"]["moos"] == 3
    assert (await user.call("pet", person_id=lea, action="deco", item="blumenbeet", x=500, y=400))["error"]["code"] == "pet_bad_spot"
    assert (await user.ok("pet", person_id=lea, action="deco", item="blumenbeet", x=590, y=410))["at"] == [590, 410]
    await user.ok("pet", person_id=lea, action="deco", item="blumenbeet", store=True)
    assert st["inv"]["blumenbeet"] == 1
    assert not (await user.call("pet", person_id=lea, action="deco", item="blumenbeet", x="hier", y=1))["success"]
    assert (await user.call("pet", person_id=lea, action="claim"))["error"]["code"] == "pet_nothing_to_claim"
    planner.data["wishtree"]["stage"] = 2
    res = await user.ok("pet", person_id=lea, action="claim")
    assert res["items"] == ["happy"]
    # the daily wish: fulfil it with the right care button
    view = planner.pets_view()[lea]
    w = view["garden"]["wish"]
    assert w and view["tree"]["stage"] == 2 and view["shop_on"] and view["garden"]["shop"]["offer"]
    item = {"spielen": "ball", "essen": "futter", "trinken": "wasser", "baden": "seife", "leckerli": "keks"}[w["what"]]
    st["inv"].update({"seife": 2, "ball": 1})
    st["pets"][w["pet"]]["v"] = {"hunger": 20, "durst": 20, "energie": 90, "laune": 20}
    res = await user.ok("pet", person_id=lea, action="use", pet=w["pet"], item=item)
    assert res.get("wish") == w["pet"]
    # switched off: no shop, no tree; compass still on the trips tab
    await planner.async_save_section("pets", {"enabled": True, "shop": False, "tree": False})
    assert (await user.call("pet", person_id=lea, action="buy", item="trampolin"))["error"]["code"] == "pet_shop_off"
    assert (await user.call("pet", person_id=lea, action="claim"))["error"]["code"] == "pet_tree_off"
    await user.ok("pet", person_id=lea, action="buy", item="kompass")
