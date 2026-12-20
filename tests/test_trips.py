"""Tierchen part 2 (0.27.0): trips, souvenirs, trade/sell, plants, rucksack things (example data only)."""
import importlib.util
import pathlib
import random
import sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone

import pytest

_root = pathlib.Path(__file__).parents[1] / "custom_components/family_planer"
_spec = importlib.util.spec_from_file_location("fp_pets", _root / "pets.py")
pets = importlib.util.module_from_spec(_spec)
sys.modules["fp_pets"] = pets
_spec.loader.exec_module(pets)
_tspec = importlib.util.spec_from_file_location("fp_trips", _root / "trips.py")
trips = importlib.util.module_from_spec(_tspec)
sys.modules["fp_trips"] = trips
_tspec.loader.exec_module(trips)

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)
TODAY = NOW.date()


def mk(n=4, step=2, kind="fuchs"):
    st = pets.new_state(NOW)
    st["pets"].clear()
    for i in range(n):
        st["pets"][f"p{i}"] = {**pets.new_egg(NOW), "kind": kind, "step": step}
    st["active"] = "p0"
    st["inv"].update({"futter": 50, "wasser": 50})
    trips._st(st)
    return st


def test_every_kind_has_a_home_place_and_catalogue_is_complete():
    assert set(pets.KINDS) <= set(trips.HOME_PLACE)
    for pl in trips.PLACES:
        rar = sorted(r for p, r in trips.SOUVENIRS.values() if p == pl)
        assert len(rar) == 5 and rar.count(1) >= 2 and 3 in rar
    assert len(trips.SEASON_OF) == 8
    for things in trips.THINGS_OF.values():
        assert all(t in pets.CAPS for t in things)
    assert len(pets.FAV_FOODS) == 17


def test_trip_rules():
    st = mk(5)
    st["pets"]["p4"]["step"] = 1
    with pytest.raises(pets.PetError, match="too_young"):
        trips.start(st, "p4", "wald", 1, TODAY)
    with pytest.raises(pets.PetError, match="too_young"):
        trips.start(st, "p1", "wald", 7, TODAY)  # 1 week only for Grosse
    with pytest.raises(pets.PetError, match="no_map"):
        trips.start(st, "p1", "hoehle", 1, TODAY)
    with pytest.raises(pets.PetError, match="bad_trip"):
        trips.start(st, "p1", "mond", 1, TODAY)
    t = trips.start(st, "p1", "wald", 2, TODAY)
    assert st["inv"]["futter"] == 48 and st["inv"]["wasser"] == 48 and t["back"] == "2026-12-23"
    with pytest.raises(pets.PetError, match="one_a_day"):
        trips.start(st, "p2", "see", 1, TODAY)
    with pytest.raises(pets.PetError, match="busy"):
        trips.start(st, "p1", "see", 1, TODAY + timedelta(days=1))
    trips.start(st, "p2", "see", 1, TODAY + timedelta(days=1))
    trips.start(st, "p3", "see", 1, TODAY + timedelta(days=2))
    with pytest.raises(pets.PetError, match="too_many"):
        trips.start(st, "p0", "see", 1, TODAY + timedelta(days=3))
    assert trips.away(st) == {"p1", "p2", "p3"}
    st2 = mk(2)
    st2["inv"]["futter"] = 1
    with pytest.raises(pets.PetError, match="no_food"):
        trips.start(st2, "p1", "wald", 2, TODAY)
    st3 = mk(9)
    pets.home(st3)
    with pytest.raises(pets.PetError, match="not_home"):
        trips.start(st3, "p8", "wald", 1, TODAY)


def test_tools_go_along_from_two_days_and_are_used_up():
    st = mk(3)
    st["inv"].update({"kompass": 1, "fernglas": 1})
    t = trips.start(st, "p1", "wald", 1, TODAY)
    assert not t["kompass"] and st["inv"]["kompass"] == 1
    t = trips.start(st, "p2", "wald", 2, TODAY + timedelta(days=1))
    assert t["kompass"] and t["fernglas"] and "kompass" not in st["inv"]


def test_return_collect_once_and_finder_reward():
    st = mk(3)
    t = trips.start(st, "p1", "strand", 1, TODAY)
    rng = random.Random(4)
    assert trips.sync(st, TODAY, rng) == []
    assert trips.sync(st, TODAY + timedelta(days=1), rng) == [t["id"]]
    assert trips.sync(st, TODAY + timedelta(days=1), rng) == []  # finds only once
    assert len(t["finds"]) == 2 and t["grow"] == 10
    pts = st["pts"]
    res = trips.collect(st, t["id"], TODAY + timedelta(days=1))
    souv = [f for f in res["finds"] if f["t"] == "souv"]
    assert st["pts"] - pts == sum(f.get("pay", 0) for f in souv) + sum(f["n"] for f in res["finds"] if f["t"] == "pts")
    with pytest.raises(pets.PetError, match="collected"):
        trips.collect(st, t["id"], TODAY + timedelta(days=1))
    # a souvenir that is already in the album pays nothing
    st["souv"] = {"muschel": 1}
    f = {"t": "souv", "id": "muschel", "n": 1}
    st["trips"].append({**t, "id": "aa", "finds": [f], "done": ""})
    before = st["pts"]
    trips.collect(st, "aa", TODAY)
    assert st["pts"] == before and st["souv"]["muschel"] == 2
    # collected cards go away after about 2 months
    trips.sync(st, TODAY + timedelta(days=80), rng)
    assert st["trips"] == []


def test_balance_of_finds():
    rng = random.Random(1)
    c = Counter()
    rar = Counter()
    n = 4000
    for _ in range(n):
        st = mk(1, step=3)
        trip = {"pet": "p0", "place": "berge", "days": 2, "kompass": False, "fernglas": False, "edel": False}
        for f in trips.make_finds(st, trip, rng, TODAY):
            c[f["t"]] += 1
            if f["t"] == "souv" and f["id"] in trips.SOUVENIRS:
                rar[trips.SOUVENIRS[f["id"]][1]] += 1
    total = sum(c.values())
    assert total == n * 3
    assert 0.32 < c["souv"] / total < 0.38 and 0.37 < c["mat"] / total < 0.43
    s = sum(rar.values())
    assert 0.66 < rar[1] / s < 0.74 and 0.03 < rar[3] / s < 0.07
    assert c["pts"] / total < 0.01  # gold nuggets stay rare


def test_bonus_things_place_kompass_badge_and_edelweiss():
    st = mk(1, kind="pony")  # pony feels at home in the mountains
    for s, (p, _) in trips.SOUVENIRS.items():
        if p == "berge":
            st["souv"][s] = 1
    assert trips.badges(st) == ["berge"]
    trip = {"pet": "p0", "place": "berge", "days": 1, "kompass": True, "fernglas": False, "edel": True}
    out = trips.make_finds(st, trip, random.Random(2), TODAY)
    assert len(out) == 2 + 1 + 1 + 1
    assert trips.SOUVENIRS[out[0]["id"]][1] >= 2


def test_trade_and_sell():
    st = mk(1)
    st["souv"] = {"muschel": 3, "seestern": 2, "bernstein": 1}
    with pytest.raises(pets.PetError, match="bad_trade"):
        trips.trade(st, "strand", "bernstein")
    with pytest.raises(pets.PetError, match="bad_trade"):
        trips.trade(st, "strand", "tannzapfen")
    res = trips.trade(st, "strand", "seeglas")
    assert res["got"] == "seeglas" and st["souv"]["muschel"] == 1 and st["souv"]["seestern"] == 1
    with pytest.raises(pets.PetError, match="no_dupes"):
        trips.trade(st, "strand", "schneckenhaus")
    with pytest.raises(pets.PetError, match="no_dupes"):
        trips.sell(st, "muschel")
    st["souv"]["bernstein"] = 2
    assert trips.sell(st, "bernstein") == 15 and st["souv"]["bernstein"] == 1
    st["inv"]["holz"] = 1
    assert trips.sell(st, "holz") == 2 and "holz" not in st["inv"]
    with pytest.raises(pets.PetError, match="not_sellable"):
        trips.sell(st, "futter")


def test_buy():
    st = mk(1)
    st["pts"] = 40
    with pytest.raises(pets.PetError, match="no_points"):
        trips.buy(st, "fernglas")
    assert trips.buy(st, "kompass") == 10
    with pytest.raises(pets.PetError, match="have_it"):
        trips.buy(st, "kompass")
    with pytest.raises(pets.PetError, match="not_for_sale"):
        trips.buy(st, "drachenschuppe")


def test_plants_grow_ripen_harvest_regrow_and_honey():
    st = mk(2)
    st["inv"]["s_seerose"] = 1
    with pytest.raises(pets.PetError, match="no_item"):
        trips.plant(st, "kuerbis")
    trips.plant(st, "seerose")
    st["inv"]["s_seerose"] = 1
    with pytest.raises(pets.PetError, match="planted"):
        trips.plant(st, "seerose")
    trips.grow_plants(st, TODAY)
    assert trips.grow_plants(st, TODAY + timedelta(days=3)) == []
    with pytest.raises(pets.PetError, match="not_ripe"):
        trips.harvest(st, "seerose", TODAY)
    assert trips.grow_plants(st, TODAY + timedelta(days=4)) == ["seerose"]
    res = trips.harvest(st, "seerose", TODAY + timedelta(days=4))
    assert res["plant"] == "seerose" and st["fx"]["boot"] == "2026-12-25"
    with pytest.raises(pets.PetError, match="not_ripe"):
        trips.harvest(st, "seerose", TODAY + timedelta(days=4))
    # grows again faster (55 %): 4 * 0.55 = 2.2 days, with honey double speed
    st["fx"]["honig"] = "2026-12-30"
    assert trips.grow_plants(st, TODAY + timedelta(days=6)) == ["seerose"]
    trips.clean_fx(st, TODAY + timedelta(days=40))
    assert "boot" not in st["fx"] and "honig" not in st["fx"]
    st["on"] = False
    st["plants"]["seerose"]["ripe"] = False
    assert trips.grow_plants(st, TODAY + timedelta(days=60)) == []


def test_harvest_effects():
    st = mk(3)
    for k in trips.PLANTS:
        st["plants"][k] = {"g": 99, "ripe": True, "n": 0}
    st["pets"]["p1"]["v"]["laune"] = 20
    trips.harvest(st, "ananas", TODAY)
    assert st["pets"]["p1"]["v"]["laune"] == 100
    trips.harvest(st, "edelweiss", TODAY)
    t = trips.start(st, "p1", "wald", 1, TODAY)
    assert t["edel"] and "edel" not in st["fx"]
    st["wheel"] = TODAY.isoformat()
    trips.harvest(st, "walderdbeere", TODAY)
    assert st["wheel"] == ""
    st["inv"]["kuerbislaterne"] = 2
    assert trips.harvest(st, "kuerbis", TODAY).get("fest")
    for k in ("sonnenblume", "kristall"):
        trips.harvest(st, k, TODAY)
    assert st["fx"]["krone"] == st["fx"]["glanz"] == "2026-12-23"


def test_rucksack_things():
    st = mk(2)
    pet = st["pets"]["p1"]
    st["inv"].update({"kitzelfeder": 1, "osterei": 1, "bergkristall": 1, "kleeblatt": 1, "drachenschuppe": 1,
                      "flaschenpost": 2, "honigwabe": 1, "gluehglas": 1, "lf_beeren": 2, "lf_fisch": 1})
    pet["v"].update({"laune": 40, "energie": 5})
    assert trips.use(st, "p1", "kitzelfeder", NOW)["v"]["laune"] == 70  # also when tired
    assert pet["v"]["energie"] == 5
    trips.use(st, "p1", "osterei", NOW)
    with pytest.raises(pets.PetError, match="not_needed"):
        trips.use(st, "p1", "lf_fisch", NOW)  # does not fit and mood is full
    res = trips.use(st, "p1", "lf_beeren", NOW)  # the fox likes berries: grows too
    assert res["fits"] and res["grow"] == 15
    assert trips.use(st, "p1", "bergkristall", NOW)["grow"] == 30
    with pytest.raises(pets.PetError, match="not_needed"):
        trips.use(st, "p1", "kleeblatt", NOW)
    st["wheel"] = TODAY.isoformat()
    trips.use(st, "p1", "kleeblatt", NOW)
    assert st["wheel"] == ""
    trips.use(st, "p1", "drachenschuppe", NOW)
    assert st["luck"]["fabel"] == 15
    for _ in range(2):
        assert trips.use(st, "p1", "flaschenpost", NOW, rng=random.Random(3))["items"]
    trips.use(st, "p1", "honigwabe", NOW)
    assert st["fx"]["honig"] == "2026-12-22"
    trips.use(st, "p1", "gluehglas", NOW)
    assert trips.nights(st, TODAY) and trips.nights(st, TODAY + timedelta(days=2))
    assert not trips.nights(st, TODAY + timedelta(days=3))
    with pytest.raises(pets.PetError, match="no_item"):
        trips.use(st, "p1", "gluehglas", NOW)


def test_night_free_decay_skips_hunger_at_night():
    a = {**pets.new_egg(NOW), "kind": "fuchs", "step": 2}
    b = {**pets.new_egg(NOW), "kind": "fuchs", "step": 2}
    eve = datetime(2026, 12, 21, 20, 0, tzinfo=timezone.utc)
    a["vt"] = b["vt"] = eve.isoformat()
    later = eve + timedelta(hours=12)
    pets.decay(a, later)
    pets.decay(b, later, night_free=True)
    assert b["v"]["hunger"] > a["v"]["hunger"]


def test_wheel_extra_gives_food_or_material_sometimes():
    st = mk(2)
    seen = set()
    for i in range(300):
        st["wheel"] = ""
        rng = random.Random(i)
        res = pets.spin(st, TODAY, rng)
        seen.update(res["items"])
    assert any(x.startswith("lf_") for x in seen) and any(x in pets.MATERIALS for x in seen)
    assert not any(x in pets.TOYS for x in seen)


def test_view_has_part_two():
    st = mk(4)
    v = trips.view(st, TODAY)
    assert {"trips", "souv", "badges", "plants", "fx", "suggest", "away"} <= set(v)
    assert len(v["suggest"]) == 3


def test_feed_and_play_all_leave_pets_on_a_trip_alone():
    st = mk(3)
    st["inv"]["ball"] = 1
    for p in st["pets"].values():
        p["v"].update({"hunger": 30, "laune": 30})
    trips.start(st, "p1", "wald", 1, TODAY)
    res = pets.feed_all(st, NOW)
    assert res["pets"] == 2 and st["pets"]["p1"]["v"]["hunger"] == 30
    res = pets.play_all(st, NOW)
    assert "p1" not in res["played"]
