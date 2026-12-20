"""Tierchen part 3 (0.27.0): homes, wish tree, daily wish, shop and decorations (example data only)."""
import importlib.util
import pathlib
import random
import sys
from datetime import datetime, timedelta, timezone

import pytest

_root = pathlib.Path(__file__).parents[1] / "custom_components/family_planer"
if "fp_pets" not in sys.modules:
    _s = importlib.util.spec_from_file_location("fp_pets", _root / "pets.py")
    _m = importlib.util.module_from_spec(_s)
    sys.modules["fp_pets"] = _m
    _s.loader.exec_module(_m)
pets = sys.modules["fp_pets"]
_g = importlib.util.spec_from_file_location("fp_garden", _root / "garden.py")
garden = importlib.util.module_from_spec(_g)
sys.modules["fp_garden"] = garden
_g.loader.exec_module(garden)

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)   # Monday, winter
TODAY = NOW.date()


def mk(kinds=("fuchs", "ente", "drache", "katze")):
    st = pets.new_state(NOW)
    st["pets"].clear()
    for i, k in enumerate(kinds):
        st["pets"][f"p{i}"] = {**pets.new_egg(NOW), "kind": k, "step": 2}
    st["active"] = "p0"
    st["inv"].update({"futter": 50, "wasser": 50})
    return st


def chore(ref, day=TODAY, pts=5):
    return {"ref": ref, "kind": "chore", "pts": pts, "ts": f"{day.isoformat()}T08:00:00"}


def test_every_kind_has_exactly_one_home_and_deco_lists_match():
    assert set(garden.HOME) == set(pets.KINDS)
    assert set(garden.HOME.values()) <= set(garden.PLACES)
    assert garden.HOME["drache"] == garden.HOME["phoenix"] == "hoehle"
    assert garden.HOME["ente"] == "teich" and garden.HOME["eule"] == "kletter" and garden.HOME["hase"] == "wiese"
    assert set(garden.DECO) == set(pets.DECO_ITEMS)
    assert all(pets.CAPS[d] == 1 for d in pets.DECO_ITEMS)
    assert set(garden.TOY_PRICES) <= set(pets.TOYS) | set(pets.REST)


def test_build_homes_with_material_and_residents():
    st = mk()
    with pytest.raises(pets.PetError, match="no_material"):
        garden.build(st, "teich")
    st["inv"]["sand"] = 30
    assert [garden.build(st, "teich") for _ in range(3)] == [1, 2, 3]
    assert st["inv"]["sand"] == 30 - sum(garden.COST)
    with pytest.raises(pets.PetError, match="built"):
        garden.build(st, "teich")
    with pytest.raises(pets.PetError, match="bad_place"):
        garden.build(st, "wald")
    res = garden.residents(st)
    assert res["teich"] == ["p1"] and res["hoehle"] == []    # cave not built yet: the dragon walks in the garden
    st["pets"]["p4"] = pets.new_egg(NOW)
    assert "p4" in garden.residents(st)["stein"]


def test_helps_are_capped_together_with_the_glow_glass():
    st = mk()
    st["inv"].update({"sand": 30, "moos": 30})
    for _ in range(3):
        garden.build(st, "teich")
        garden.build(st, "wiese")
    h = garden.helps(st)
    assert h == {"hunger": garden.HELP_FULL, "durst": garden.HELP_FULL}
    a = {**pets.new_egg(NOW), "kind": "fuchs", "step": 2}
    b = {**pets.new_egg(NOW), "kind": "fuchs", "step": 2}
    c = {**pets.new_egg(NOW), "kind": "fuchs", "step": 2}
    eve = datetime(2026, 12, 21, 20, 0, tzinfo=timezone.utc)
    a["vt"] = b["vt"] = c["vt"] = eve.isoformat()
    later = eve + timedelta(hours=6)
    pets.decay(a, later)
    pets.decay(b, later, helps=h)
    pets.decay(c, later, night_free=True, helps=h)
    lost = {x: 70 - p["v"]["hunger"] for x, p in (("a", a), ("b", b), ("c", c))}
    assert lost["b"] == pytest.approx(lost["a"] * (1 - garden.HELP_FULL), abs=0.2)
    assert lost["c"] == pytest.approx(lost["a"] * (1 - pets.HELP_MAX), abs=0.2)   # never more than 30 % saved
    assert c["v"]["laune"] == a["v"]["laune"]                                      # mood gets no help


def test_cave_stone_and_sun_stone_warmth():
    st = mk()
    st["pets"]["e"] = pets.new_egg(NOW)
    st["inv"].update({"steine": 30})
    garden.build(st, "stein")
    garden.build(st, "hoehle")
    garden.daily(st, TODAY, random.Random(1))
    garden.daily(st, TODAY + timedelta(days=2), random.Random(1))
    assert st["pets"]["e"]["g"] == garden.WARM * 2
    got = 0
    for d in range(3, 200):
        before = st["inv"].get("steine", 0)
        garden.daily(st, TODAY + timedelta(days=d), random.Random(d))
        got += st["inv"].get("steine", 0) - before
    assert 5 < got < 40
    st["on"] = False
    assert garden.daily(st, TODAY + timedelta(days=300), random.Random(0)) == {}


def test_wish_tree_drops_stages_and_presents():
    kids = {"a": mk(), "b": mk()}
    t = garden.tree_state({})
    # care alone gives nothing without a chore that day
    garden.care_tap(t, kids["a"], TODAY)
    assert garden.tree_sync(t, kids, TODAY) == 0
    garden.count_chores(t, kids["a"], [chore("r1"), chore("r1"), chore("r2"), chore("old", TODAY - timedelta(days=1))], TODAY)
    assert garden.tree_sync(t, kids, TODAY) == 2 * 2 + 1
    for _ in range(9):
        garden.care_tap(t, kids["a"], TODAY)
    assert garden.tree_sync(t, kids, TODAY) == 4 + garden.CARE_MAX
    # many days of normal work for both children
    day = TODAY
    for i in range(80):
        day = TODAY + timedelta(days=i + 1)
        for p, st in kids.items():
            garden.count_chores(t, st, [chore(f"{p}{i}{j}", day) for j in range(4)], day)
            for _ in range(2):
                garden.care_tap(t, st, day)
        garden.tree_sync(t, kids, day)
    assert t["stage"] == garden.STAGES
    res = garden.claim(t, kids["a"], "a")
    assert {"happy", "vogelhaus", "kompass", "fernglas", "haengematte", "traumkristall"} <= set(res["items"])
    assert res["pts"] == garden.GOLD_FRUIT * len(t["fruit"])
    with pytest.raises(pets.PetError, match="nothing_to_claim"):
        garden.claim(t, kids["a"], "a")
    assert garden.claim(t, kids["b"], "b")["items"]       # every child gets its own presents
    v = garden.tree_view(t, kids, "a", day)
    assert v["stage"] == 10 and v["next"] is None and v["open"] == []


def test_stage_needs_more_drops_with_more_children():
    assert garden.target(1, 2) == 2 * garden.target(1, 1) == 2 * 3 * garden.DROPS_PER_DAY


def test_daily_wish_is_met_once_and_gives_drops_on_chore_days():
    st = mk()
    t = garden.tree_state({})
    w = garden.wish(st, TODAY, random.Random(3))
    assert w["pet"] in pets.home(st) and w["what"] in garden.WISHES
    assert garden.wish(st, TODAY, random.Random(99)) == w           # same wish all day
    item = {"spielen": "ball", "essen": "futter", "trinken": "wasser", "baden": "seife", "leckerli": "keks"}[w["what"]]
    other = next(k for k in st["pets"] if k != w["pet"])
    assert not garden.wish_check(t, st, other, item, TODAY)
    assert garden.wish_check(t, st, w["pet"], item, TODAY)
    assert not garden.wish_check(t, st, w["pet"], item, TODAY)
    assert garden.tree_drops(t, {"a": st}, TODAY) == 0                # no chore today: nothing
    garden.count_chores(t, st, [chore("x")], TODAY)
    assert garden.tree_drops(t, {"a": st}, TODAY) == 2 + garden.WISH_DROPS
    assert garden.wish(st, TODAY + timedelta(days=1), random.Random(1))["done"] is False


def test_shop_offer_buy_craft_and_prices():
    st = mk()
    st["pts"] = 1000
    off = garden.offer(st, TODAY)
    assert off["season"] and garden.DECO[off["item"]][1] == "winter" and 1 <= off["days"] <= 7
    cat = garden.catalogue(st, TODAY)
    assert off["item"] not in cat["deco"]                           # season deco only as the offer of the week
    assert "ball" in cat["toys"] and "kompass" in cat["trip"]
    other_winter = next(k for k, v in garden.DECO.items() if v[1] == "winter" and k != off["item"])
    with pytest.raises(pets.PetError, match="not_for_sale"):
        garden.buy(st, other_winter, TODAY)
    with pytest.raises(pets.PetError, match="not_for_sale"):
        garden.buy(st, "vogelhaus", TODAY)
    res = garden.buy(st, off["item"], TODAY)
    assert res["pts"] == 1000 - off["price"] and off["item"] in st["yard"]["deco"]
    with pytest.raises(pets.PetError, match="have_it"):
        garden.buy(st, off["item"], TODAY)
    assert garden.offer(st, TODAY)["item"] != off["item"]
    garden.buy(st, "frisbee", TODAY)
    assert st["inv"]["frisbee"] == 1
    st["pts"] = 10
    with pytest.raises(pets.PetError, match="no_points"):
        garden.buy(st, "springbrunnen", TODAY)
    # craft corner: with material instead of stars
    with pytest.raises(pets.PetError, match="no_material"):
        garden.buy(st, "windrad", TODAY, craft=True)
    st["inv"].update({"holz": 10, "sand": 5})
    garden.buy(st, "windrad", TODAY, craft=True)
    assert st["inv"]["holz"] == 5 and st["inv"]["sand"] == 3 and st["pts"] == 10
    assert garden.price_of(st, "springbrunnen", TODAY, "low") == 375
    assert garden.price_of(st, "springbrunnen", TODAY, "high") == 750
    with pytest.raises(pets.PetError, match="not_for_sale"):
        garden.buy(st, ["x"], TODAY)
    with pytest.raises(pets.PetError, match="have_it"):
        st["inv"]["kompass"] = 1
        garden.buy(st, "kompass", TODAY)


def test_deco_only_on_free_green_and_can_be_stored():
    st = mk()
    st["inv"]["blumenbeet"] = 1
    with pytest.raises(pets.PetError, match="bad_spot"):
        garden.place(st, "blumenbeet", 500, 400)       # on the path
    with pytest.raises(pets.PetError, match="bad_spot"):
        garden.place(st, "blumenbeet", 5, 100)         # in the sky
    with pytest.raises(pets.PetError, match="bad_spot"):
        garden.place(st, "blumenbeet", "a", None)
    assert garden.place(st, "blumenbeet", 600, 330) == [600, 330]
    assert "blumenbeet" not in st["inv"]
    garden.store(st, "blumenbeet")
    assert st["inv"]["blumenbeet"] == 1 and "blumenbeet" not in st["yard"]["deco"]
    with pytest.raises(pets.PetError, match="no_item"):
        garden.store(st, "blumenbeet")
    with pytest.raises(pets.PetError, match="no_item"):
        garden.place(st, "gartenzwerg", 600, 330)
    assert all(garden._free(x, y) for x, y in garden.SPOTS) and len(garden.SPOTS) >= 8


def test_view_has_everything_for_the_browser():
    st = mk()
    v = garden.view(st, TODAY)
    assert set(v) >= {"places", "residents", "helps", "deco", "zones", "shop", "wish", "cost", "place_mat"}
