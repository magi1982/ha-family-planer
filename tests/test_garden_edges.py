"""Tierchen part 3: edge checks of the tester (example data only)."""
import random
from datetime import timedelta

import pytest
from test_garden import NOW, TODAY, chore, garden, mk, pets


def tree():
    return {}


def test_drops_limits_and_care_only_on_chore_days():
    t = garden.tree_state({})
    st = mk(("fuchs",))
    for i in range(8):
        garden.count_chores(t, st, [chore(f"r{i}")], TODAY)
    for _ in range(9):
        garden.care_tap(t, st, TODAY)
    assert garden._today_drops(st["yard"]) == 10 + 4
    # same ref twice = once
    assert garden.count_chores(t, st, [chore("r0")], TODAY) == 0
    # day without chore: care gives nothing
    st2 = mk(("fuchs",))
    for _ in range(3):
        garden.care_tap(t, st2, TODAY)
    assert garden._today_drops(st2["yard"]) == 0
    # old chore (yesterday) and zero points do not count
    assert garden.count_chores(t, st2, [chore("o", TODAY - timedelta(days=1)), chore("z", pts=0)], TODAY) == 0


def test_gifts_once_per_child_and_fruit_only_active_months():
    data = {}
    t = garden.tree_state(data)
    t["stage"] = 10
    st = mk(("fuchs",))
    st["inv"]["happy"] = 10   # cap full
    r = garden.claim(t, st, "k1")
    assert "traumkristall" in r["items"]
    with pytest.raises(pets.PetError):
        garden.claim(t, st, "k1")
    # fruit only if month active
    garden.tree_sync(t, {"k1": st}, TODAY)
    assert t["fruit"] == []
    t["active"].append(TODAY.isoformat()[:7])
    garden.tree_sync(t, {"k1": st}, TODAY)
    assert t["fruit"] == [TODAY.isoformat()[:7]]
    r = garden.claim(t, st, "k1")
    assert r["pts"] == 50
    with pytest.raises(pets.PetError):
        garden.claim(t, st, "k1")


def test_late_child_gets_no_old_fruits_and_full_bag_keeps_the_present():
    """A child who joins later collects only fruits from then on; a full backpack keeps a present for later."""
    t = garden.tree_state({})
    t["stage"] = 10
    t["fruit"] = ["2026-01", "2026-02", "2026-03"]
    st = mk(("fuchs",))
    garden.tree_sync(t, {"late": st}, TODAY)
    st["inv"]["happy"] = 10   # cap full: the lucky candies of stage 2 wait
    r = garden.claim(t, st, "late")
    assert r["pts"] == 0 and "happy" not in r["items"]
    assert 2 not in t["kids"]["late"]["got"]
    with pytest.raises(pets.PetError, match="bag_full"):
        garden.claim(t, st, "late")
    st["inv"]["happy"] = 0
    assert garden.claim(t, st, "late")["items"] == ["happy"]


def test_craft_rules():
    st = mk(("fuchs",))
    st["inv"].update({"holz": 20, "sand": 20, "moos": 20, "steine": 20})
    # season deco not on offer cannot be crafted or bought
    other = next(k for k, v in garden.DECO.items() if v[1] == "winter" and k != garden.offer(st, TODAY)["item"])
    with pytest.raises(pets.PetError):
        garden.buy(st, other, TODAY, craft=True)
    st["pts"] = 9999
    with pytest.raises(pets.PetError):
        garden.buy(st, other, TODAY)
    # gift deco and toys cannot be crafted/bought
    for it in ("vogelhaus", "frisbee"):
        with pytest.raises(pets.PetError):
            garden.buy(st, it, TODAY, craft=True)
    with pytest.raises(pets.PetError):
        garden.buy(st, "vogelhaus", TODAY)
    # off-season sommer deco
    with pytest.raises(pets.PetError):
        garden.buy(st, "sandburg", TODAY, craft=True)
    # garbage
    for bad in (None, 5, ["x"], "nope", "__proto__"):
        with pytest.raises(pets.PetError):
            garden.buy(st, bad, TODAY)
    # offer item works by craft and by price; no double buy
    off = garden.offer(st, TODAY)
    assert off["season"] is True
    garden.buy(st, off["item"], TODAY, craft=True)
    with pytest.raises(pets.PetError):
        garden.buy(st, off["item"], TODAY, craft=True)
    # negative / no points
    st["pts"] = 0
    with pytest.raises(pets.PetError):
        garden.buy(st, "windrad", TODAY)


def test_offer_season_only_in_its_season_and_craft_costs_material():
    st = mk(("fuchs",))
    st["inv"].update({"holz": 20, "sand": 20, "moos": 20, "steine": 20})
    # a week in summer: other season item not purchasable
    from datetime import date
    s = date(2026, 7, 6)
    off = garden.offer(st, s)
    assert garden.DECO[off["item"]][1] == "sommer"
    with pytest.raises(pets.PetError):
        garden.price_of(st, "schneemann", s)
    # price from catalogue only: unknown level falls back to normal
    assert garden.price_of(st, "windrad", s, "bogus") == 90
    assert garden.buy(st, "windrad", s, craft=True)["item"] == "windrad"


def test_all_year_offer_is_20_percent_off():
    st = mk(("fuchs",))
    for k, v in garden.DECO.items():
        if v[1] == "winter":
            st["inv"][k] = 1
    off = garden.offer(st, TODAY)
    assert off["season"] is False
    base = garden.DECO[off["item"]][0] if off["item"] in garden.DECO else garden.TOY_PRICES[off["item"]]
    assert off["price"] == garden._price(int(base * 0.8), "normal")


def test_deco_zones_and_spots():
    st = mk(("fuchs",))
    st["inv"]["gartenzwerg"] = 1
    for xy in ((500, 400), (100, 320), (100, 450), (730, 350), (800, 450), (10, 400), (500, 510), (1000, 400), (float("nan"), 400), ("a", 1), (None, None)):
        with pytest.raises(pets.PetError):
            garden.place(st, "gartenzwerg", *xy)
    assert garden.place(st, "gartenzwerg", 590, 410) == [590, 410]
    assert garden.place(st, "gartenzwerg", 600, 470) == [600, 470]   # move
    with pytest.raises(pets.PetError):
        garden.place(st, "windrad", 590, 410)   # not owned
    garden.store(st, "gartenzwerg")
    assert st["inv"]["gartenzwerg"] == 1 and "gartenzwerg" not in st["yard"]["deco"]
    assert all(garden._free(*s) for s in garden.SPOTS) and len(garden.SPOTS) >= 12 or print(len(garden.SPOTS))


def test_decay_help_cap():
    pets.new_state(NOW)
    p = {**pets.new_egg(NOW), "kind": "fuchs", "step": 2}
    p["vt"] = (NOW - timedelta(hours=10)).isoformat()
    q = {**p, "v": dict(p["v"])}
    pets.decay(p, NOW, "normal", helps={"hunger": 0.9, "durst": 0.9})
    pets.decay(q, NOW, "normal", helps={"hunger": 0.30, "durst": 0.30})
    assert p["v"] == q["v"]
    r = {**p, "v": {"hunger": 100, "durst": 100, "laune": 100, "energie": 100}, "vt": (NOW - timedelta(hours=5)).isoformat()}
    s = {**r, "v": dict(r["v"])}
    pets.decay(r, NOW, "normal", helps={"hunger": 0.0, "durst": 0.0, "laune": 0.9})
    pets.decay(s, NOW, "normal")
    assert r["v"]["laune"] == s["v"]["laune"]


def test_wish_once_per_day():
    t = garden.tree_state({})
    st = mk(("fuchs", "ente"))
    w = garden.wish(st, TODAY, random.Random(1))
    assert w and not w["done"]
    item = {"spielen": "ball", "essen": "futter", "trinken": "wasser", "baden": "seife", "leckerli": "keks"}[w["what"]]
    wrong = "wasser" if item != "wasser" else "futter"
    assert garden.wish_check(t, st, w["pet"], wrong, TODAY) is False
    other = next(k for k in st["pets"] if k != w["pet"])
    assert garden.wish_check(t, st, other, item, TODAY) is False
    assert garden.wish_check(t, st, w["pet"], item, TODAY) is True
    assert garden.wish_check(t, st, w["pet"], item, TODAY) is False
    # same wish stays for the day even when asked again with another rng
    assert garden.wish(st, TODAY, random.Random(99))["done"] is True
    # next day: new wish, done reset
    assert garden.wish(st, TODAY + timedelta(days=1), random.Random(2))["done"] is False


def test_build_costs_and_errors():
    st = mk(("fuchs",))
    st["inv"].update({"steine": 27, "moos": 3})
    with pytest.raises(pets.PetError):
        garden.build(st, "bogus")
    with pytest.raises(pets.PetError):
        garden.build(st, "wiese")   # 4 moos needed, 3 there
    for n in (1, 2, 3):
        assert garden.build(st, "hoehle") == n
    assert "steine" not in st["inv"]
    with pytest.raises(pets.PetError):
        garden.build(st, "hoehle")


def test_narrow_strips_are_not_free():
    # the gap between the wish tree and the beds and the thin edges are too small for a decoration
    assert not garden._free(800, 378)
    assert not garden._free(25, 500)
    # the big green middle is free, and every free rectangle lies on the ground and outside every zone
    assert garden._free(600, 340) and garden._free(380, 385)
    gx0, gy0, gx1, gy1 = garden.GROUND
    for x0, y0, x1, y1 in garden.FREE:
        assert gx0 <= x0 < x1 <= gx1 and gy0 <= y0 < y1 <= gy1
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        assert garden._inside(cx, cy)
