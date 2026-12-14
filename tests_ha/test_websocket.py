"""The websocket API of the dashboard: PIN, rights, every command with example data."""

from __future__ import annotations

from typing import Any

import pytest
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.family_planer import websocket as ws_mod
from custom_components.family_planer.settings_spec import DEFAULT_PIN

NEW_PIN = "2468"


class Client:
    """A small helper: send one command and return the answer."""

    def __init__(self, ws: Any) -> None:
        self.ws = ws

    async def call(self, type_: str, **data: Any) -> dict[str, Any]:
        await self.ws.send_json_auto_id({"type": f"family_planer/{type_}", **data})
        msg: dict[str, Any] = await self.ws.receive_json()
        while msg.get("type") == "event":  # subscription events of an earlier subscribe
            msg = await self.ws.receive_json()
        return msg

    async def ok(self, type_: str, **data: Any) -> Any:
        msg = await self.call(type_, **data)
        assert msg["success"], msg
        return msg["result"]

    async def err(self, type_: str, **data: Any) -> str:
        msg = await self.call(type_, **data)
        assert not msg["success"], msg
        return str(msg["error"]["code"])


@pytest.fixture
async def client(hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any) -> Client:
    return Client(await hass_ws_client(hass))


@pytest.fixture
async def token(client: Client) -> str:
    """Change the start PIN and unlock: the token every PIN-protected command needs."""
    assert await client.err("settings/get", token="x") == "pin_change_required"
    assert await client.err("pin/unlock", pin=DEFAULT_PIN) == "pin_change_required"
    assert await client.err("pin/change", old=DEFAULT_PIN, new=DEFAULT_PIN) == "pin_bad_pin"
    res = await client.ok("pin/change", old=DEFAULT_PIN, new=NEW_PIN)
    assert res["ttl"] == ws_mod.TOKEN_TTL
    res = await client.ok("pin/unlock", pin=NEW_PIN)
    return str(res["token"])


def _planner(hass: HomeAssistant, entry: MockConfigEntry) -> Any:
    from custom_components.family_planer import get_planner

    return get_planner(hass, entry.entry_id)


def _pid(hass: HomeAssistant, entry: MockConfigEntry, name: str) -> str:
    pid = _planner(hass, entry).person_by_name(name)
    assert pid
    return str(pid)


async def test_subscribe_and_read(hass: HomeAssistant, loaded: MockConfigEntry, client: Client) -> None:
    await client.ws.send_json_auto_id({"type": "family_planer/subscribe"})
    assert (await client.ws.receive_json())["success"]
    event = await client.ws.receive_json()
    assert event["type"] == "event"
    assert {p["name"] for p in event["event"]["persons"]} == {"Lea", "Mia", "Sarah", "Tom"}
    stats = await client.ok("stats", period="w")
    assert isinstance(stats, dict)
    assert "done" in await client.ok("refresh")
    await client.ok("rollover")


async def test_unknown_entry(hass: HomeAssistant, loaded: MockConfigEntry, client: Client) -> None:
    for cmd, data in (("stats", {}), ("refresh", {}), ("rollover", {}), ("subscribe", {}),
                      ("item/set", {"item_id": "x", "done": True}), ("pin/unlock", {"pin": "1"}),
                      ("todo/set", {"todo_id": "x", "done": True}), ("settings/get", {"token": "x"})):
        assert await client.err(cmd, entry_id="nope", **data) == "not_found"


async def test_pin_wrong_and_lock(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    assert await client.err("settings/get", token="wrong") == "pin_required"
    assert await client.err("settings/get") == "invalid_format"  # token is required
    for _ in range(4):
        assert await client.err("pin/unlock", pin="9999") == "pin_wrong"
    assert await client.err("pin/unlock", pin="9999") == "pin_wrong"
    assert await client.err("pin/unlock", pin=NEW_PIN) == "pin_locked"


async def test_token_expires(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    eid, uid, _exp = ws_mod._TOKENS[token]
    ws_mod._TOKENS[token] = (eid, uid, 0.0)
    assert await client.err("settings/get", token=token) == "pin_required"
    assert not ws_mod._token_ok("other", "x", uid)
    assert not ws_mod._token_ok(eid, 123, uid)


async def test_settings_sections(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    view = await client.ok("settings/get", token=token)
    assert isinstance(view, dict)
    res = await client.ok("settings/save", token=token, section="general", data={"language": "en"})
    assert res["reload"] in (True, False)
    for section in ("vacation", "points", "todos", "seasons", "sonder", "pets", "screen", "house"):
        await client.ok("settings/save", token=token, section=section, data={})
    await hass.async_block_till_done()


async def test_persons(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    lea = _pid(hass, loaded, "Lea")
    assert await client.err("settings/person", token=token, data={"name": ""}) == "invalid_name"
    assert await client.err("settings/person", token=token, data={"name": "Mia"}) == "invalid_name"
    assert await client.err("settings/person", token=token, person_id="nope", data={"name": "Zoe"}) == "not_found"
    res = await client.ok("settings/person", token=token, person_id=lea,
                          data={"name": "Lea", "color": "#336699", "aliases": ["Leli"], "role": "child"})
    assert res == {"person_id": lea, "reload": False}
    res = await client.ok("settings/person", token=token, data={"name": "Zoe", "aliases": "bad"})
    zoe = res["person_id"]
    assert res["reload"] is True
    await client.ok("person/update", token=token, person_id=lea, color="#112233", aliases=["L"])
    assert await client.err("person/update", token=token, person_id="nope", color="#112233") == "not_found"
    assert await client.err("person/update", person_id=lea, color="#112233") == "pin_required"
    await client.ok("person/order", token=token, order=[zoe, lea])
    assert await client.err("settings/person_remove", token=token, person_id="nope") == "invalid_last_person"
    assert (await client.ok("settings/person_remove", token=token, person_id=zoe))["reload"] is True
    await hass.async_block_till_done()


async def test_upload_image(hass: HomeAssistant, loaded: MockConfigEntry, client: Client) -> None:
    lea = _pid(hass, loaded, "Lea")
    assert await client.err("person/upload_image", person_id="nope", data="data:image/png;base64,AAAA") in (
        "not_found", "invalid_format")
    assert await client.err("person/upload_image", person_id=lea, data="not an image") == "invalid_format"


async def test_chores_and_items(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    lea = _pid(hass, loaded, "Lea")
    every_day = {str(d): {} for d in range(1, 8)}
    assert await client.err("chore/save", title="Tisch decken", assign={lea: every_day}) == "pin_required"
    res = await client.ok("chore/save", token=token, title="Tisch decken", assign={lea: every_day}, points=5)
    cid = res["chore_id"]
    await client.ok("chore/save", token=token, chore_id=cid, title="Tisch decken", assign={lea: every_day},
                    schedule={"type": "interval", "every": 2, "unit": "days"})
    await client.ok("rollover")
    planner = _planner(hass, loaded)
    items = [iid for iid, it in planner.data["items"].items() if it.get("chore_id") == cid or it.get("cid") == cid]
    if items:
        await client.ok("item/set", item_id=items[0], done=True)
        await client.ok("item/set", item_id=items[0], done=False)
    assert await client.err("item/set", item_id="nope", done=True) == "not_found"
    await client.ok("chore/delete", token=token, chore_id=cid)
    assert cid not in planner.data["chores"]


async def test_todos(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    mia = _pid(hass, loaded, "Mia")
    assert await client.err("todo/save", person_id=mia, title="Zimmer aufräumen") == "pin_required"
    res = await client.ok("todo/save", token=token, person_id=mia, title="Zimmer aufräumen", size="m")
    tid = res["todo_id"]
    await client.ok("todo/save", token=token, todo_id=tid, person_id=mia, title="Zimmer aufräumen", points=10)
    assert await client.err("todo/save", token=token, todo_id="nope", person_id=mia, title="x") == "not_found"
    assert await client.err("todo/save", token=token, person_id="nope", title="x") == "invalid_todo"
    await client.ok("todo/set", todo_id=tid, done=True)
    assert await client.err("todo/set", todo_id="nope", done=True) == "not_found"
    await client.ok("todo/delete", token=token, todo_id=tid)


async def test_rewards_and_points(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    tom = _pid(hass, loaded, "Tom")
    res = await client.ok("reward/save", token=token, data={"title": "Kinoabend", "cost": 1, "approval": True})
    rid = res["reward_id"]
    assert await client.err("reward/save", token=token, reward_id="nope", data={"title": "x"}) == "not_found"
    await client.ok("points/adjust", person_id=tom, points=50, reason="Bonus")  # the test user is an admin
    assert await client.err("points/adjust", person_id="nope", points=5) == "not_found"
    assert (await client.ok("reward/redeem", person_id=tom, reward_id=rid))["status"] == "pending"
    assert await client.err("reward/redeem", person_id=tom, reward_id="nope") in ("not_found", "reward_unknown")
    planner = _planner(hass, loaded)
    req = next(r for r, v in planner.data["requests"].items() if v["status"] == "pending")
    assert (await client.ok("reward/decide", request_id=req, approve=True, token=token))["status"] == "approved"
    assert await client.err("reward/decide", request_id="nope", approve=True) == "not_found"
    await client.ok("reward/remove", token=token, reward_id=rid)


async def test_list_commands_are_gone(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    """The smart lists moved to the integration Family Lists (0.25.0): their commands no longer exist."""
    for cmd in ("list/refresh", "list/categories", "list/assign", "settings/list", "settings/list_remove"):
        assert await client.err(cmd, token=token, list_id="x") == "unknown_command"
    assert await client.err("settings/save", token=token, section="lists_settings", data={}) == "invalid_format"
    view = await client.ok("settings/get", token=token)
    assert "lists" not in view and "lists_settings" not in view and view["general"]["modules"] == {"week": True}


async def test_sonder(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    lea = _pid(hass, loaded, "Lea")
    res = await client.ok("sonder/list", token=token)
    assert "defs" in res and "missing" in res
    sid = (await client.ok("sonder/save", token=token, data={"title": "Käfig putzen", "points": 5}))["sonder_id"]
    if res["missing"]:
        await client.ok("sonder/template", token=token, template=res["missing"][0]["id"])
    assert await client.err("sonder/template", token=token, template="nope") == "not_found"
    assert await client.err("sonder/claim", inst_id="nope", person_id=lea) == "not_found"
    assert await client.err("sonder/set", inst_id="nope", done=True) == "not_found"
    assert await client.err("sonder/release", token=token, inst_id="nope") == "not_possible"
    planner = _planner(hass, loaded)
    inst = next(iter(planner.data["sonder_inst"]), None)
    if inst:
        msg = await client.call("sonder/claim", inst_id=inst, person_id=lea)
        if msg["success"]:
            await client.ok("sonder/set", inst_id=inst, done=True)
            await client.ok("sonder/set", inst_id=inst, done=False)
    await client.ok("sonder/delete", token=token, sonder_id=sid)


async def test_theme_vacation_pet(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    lea = _pid(hass, loaded, "Lea")
    await client.ok("theme/set", token=token, theme="ha")
    await client.ok("vacation/decide", token=token, key="0000000000000000", decision="home")
    msg = await client.call("pet", person_id="nope", action="spin")
    assert not msg["success"]
    msg = await client.call("pet", person_id=lea, action="spin")
    assert msg["success"] or msg["error"]["code"].startswith("pet_")


async def test_announce_test(hass: HomeAssistant, loaded: MockConfigEntry, client: Client, token: str) -> None:
    res = await client.ok("announce/test", token=token)
    assert "message" in res


async def test_admin_only_edit(hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any,
                               hass_read_only_access_token: str, token: str) -> None:
    planner = _planner(hass, loaded)
    planner.settings["admin_only_edit"] = True
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    lea = _pid(hass, loaded, "Lea")
    assert await user.err("chore/save", token=token, title="x", assign={lea: {"1": {}}}) == "unauthorized"
    assert await user.err("person/upload_image", person_id=lea, data="x") == "unauthorized"
    # a non-admin needs the PIN for points; a wrong PIN is refused
    assert await user.err("points/adjust", person_id=lea, points=5, pin="0000") == "pin_wrong"
    # the token of another user does not work; the user's own unlock does
    assert await user.err("points/adjust", person_id=lea, points=5, token=token) == "pin_wrong"
    own = (await user.ok("pin/unlock", pin=NEW_PIN))["token"]
    await user.ok("points/adjust", person_id=lea, points=5, token=own)
    assert await user.err("announce/test", token=token) == "unauthorized"


async def test_token_is_bound_to_the_user(hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any,
                                         hass_read_only_access_token: str, client: Client, token: str) -> None:
    """A token from the PIN of one user does not unlock anything for another user."""
    user = Client(await hass_ws_client(hass, hass_read_only_access_token))
    assert await user.err("settings/get", token=token) == "pin_required"
    await client.ok("settings/get", token=token)
    eid, uid, _exp = ws_mod._TOKENS[token]
    assert not ws_mod._token_ok(eid, token, uid + "-other")
    assert ws_mod._token_ok(eid, token, uid)


async def test_season_av_schema(hass: HomeAssistant, loaded: MockConfigEntry, client: Client) -> None:
    lea = _pid(hass, loaded, "Lea")
    await client.ok("person/update", person_id=lea, season_av={"weihnachten": {"x": ["zipfel"], "fx": "glow"}, "sommer": {"x": [], "fx": ""}})
    for bad in ({"bad key!": {"x": []}}, {"ostern": "nope"}, {"ostern": {"x": ["<b>"]}}, {"ostern": {"fx": "<script>"}},
                {"ostern": {"x": ["a", "b", "c", "d"]}}, {"ostern": {"other": 1}}, {f"k{i}": {} for i in range(21)}):
        assert await client.err("person/update", person_id=lea, season_av=bad) == "invalid_format"


def test_token_store_is_bounded() -> None:
    ws_mod._TOKENS.clear()
    for _ in range(25):
        ws_mod._issue_token("e", "u")
    assert len(ws_mod._TOKENS) <= 20
    ws_mod._TOKENS.clear()


NOT_FOUND = [
    ("chore/save", {"title": "x"}), ("chore/delete", {"chore_id": "x"}), ("person/update", {"person_id": "x"}),
    ("person/upload_image", {"person_id": "x", "data": "x"}), ("pet", {"person_id": "x", "action": "spin"}), ("reward/redeem", {"person_id": "x", "reward_id": "y"}),
    ("reward/decide", {"request_id": "x", "approve": True}), ("points/adjust", {"person_id": "x", "points": 1}),
    ("announce/test", {}), ("pin/change", {"old": "1", "new": "2"}),
    ("settings/save", {"token": "x", "section": "general", "data": {}}),
    ("settings/person", {"token": "x", "data": {}}), ("settings/person_remove", {"token": "x", "person_id": "x"}),
    ("reward/save", {"token": "x", "data": {}}), ("reward/remove", {"token": "x", "reward_id": "x"}),
    ("theme/set", {}), ("todo/save", {"person_id": "x", "title": "y"}), ("todo/delete", {"todo_id": "x"}),
    ("vacation/decide", {"key": "0000000000000000", "decision": None}), ("person/order", {"order": []}),
    ("sonder/claim", {"inst_id": "x", "person_id": "y"}), ("sonder/set", {"inst_id": "x", "done": True}),
    ("sonder/release", {"token": "x", "inst_id": "x"}), ("sonder/list", {"token": "x"}),
    ("sonder/save", {"token": "x", "data": {}}), ("sonder/delete", {"token": "x", "sonder_id": "x"}),
    ("sonder/template", {"token": "x", "template": "x"}),
]


@pytest.mark.parametrize(("cmd", "data"), NOT_FOUND)
async def test_every_command_without_planner(client: Client, cmd: str, data: dict[str, Any]) -> None:
    assert await client.err(cmd, entry_id="nope", **data) == "not_found"


PIN_COMMANDS = [c for c in NOT_FOUND if "token" in c[1] or c[0] in (
    "chore/save", "chore/delete", "theme/set", "todo/delete",
    "vacation/decide", "person/order")]


@pytest.mark.parametrize(("cmd", "data"), PIN_COMMANDS)
async def test_every_change_needs_the_pin(client: Client, token: str, cmd: str, data: dict[str, Any]) -> None:
    assert await client.err(cmd, **{**data, "token": "wrong"}) == "pin_required"


async def test_tablet_user_keeps_daily_use(
    hass: HomeAssistant, loaded: MockConfigEntry, hass_ws_client: Any, hass_read_only_access_token: str
) -> None:
    """A non-admin dashboard user (family tablet): reading, design, refresh and ticking off stay free.
    The day change by hand needs the parent PIN; the daily day change runs by itself."""
    tablet = Client(await hass_ws_client(hass, hass_read_only_access_token))
    await tablet.ws.send_json_auto_id({"type": "family_planer/subscribe"})
    assert (await tablet.ws.receive_json())["success"]
    design = await tablet.ok("design")
    assert set(design) >= {"theme"}
    assert "done" in await tablet.ok("refresh")
    await tablet.ok("stats", period="w")
    code = await tablet.err("rollover", pin="0000")
    assert code.startswith("pin_")
