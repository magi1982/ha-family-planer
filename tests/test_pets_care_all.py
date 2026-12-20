"""Tierchen-Update part 1 (0.27.0): garden of 8, feed all, play with all, supply help, no toys from the wheel."""
import importlib.util
import pathlib
import random
import sys
from datetime import date, datetime, timedelta, timezone

import pytest

_spec = importlib.util.spec_from_file_location("fp_pets", pathlib.Path(__file__).parents[1] / "custom_components/family_planer/pets.py")
pets = importlib.util.module_from_spec(_spec)
sys.modules["fp_pets"] = pets
_spec.loader.exec_module(pets)

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)


def st_with(n, step=2):
    st = pets.new_state(NOW)
    st["pets"].clear()
    ids = []
    for i in range(n):
        k = f"p{i}"
        st["pets"][k] = {**pets.new_egg(NOW), "kind": "fuchs", "step": step}
        ids.append(k)
    st["active"] = ids[0] if ids else ""
    return st, ids


def test_caps_and_drink_size():
    assert pets.CAPS["futter"] == pets.CAPS["wasser"] == 99
    assert pets.CARE["wasser"] == {"durst": 48}


def test_home_migration_active_first_max_eight():
    st, ids = st_with(10)
    st["active"] = "p5"
    h = pets.home(st)
    assert h[0] == "p5" and len(h) == 8 and len(set(h)) == 8


def test_new_hatched_moves_in_only_when_room():
    st, ids = st_with(7)
    pets.home(st)
    st["pets"]["n1"] = {**pets.new_egg(NOW), "kind": "hase", "step": 1}
    assert "n1" in pets.home(st)
    st["pets"]["n2"] = {**pets.new_egg(NOW), "kind": "hase", "step": 1}
    assert "n2" not in pets.home(st) and len(pets.home(st)) == 8


def test_set_home_full_active_and_eggs():
    st, ids = st_with(9)
    h = pets.home(st)
    out = [k for k in ids if k not in h][0]
    with pytest.raises(pets.PetError, match="home_full"):
        pets.set_home(st, out, True)
    with pytest.raises(pets.PetError, match="home_active"):
        pets.set_home(st, st["active"], False)
    pets.set_home(st, h[1], False)
    assert out not in pets.home(st)
    assert out in pets.set_home(st, out, True)
    st["pets"]["egg"] = pets.new_egg(NOW)
    with pytest.raises(pets.PetError, match="egg"):
        pets.set_home(st, "egg", True)


def test_feed_all_hungriest_first_only_what_is_missing():
    st, ids = st_with(3)
    for k, h in zip(ids, (20, 60, 90)):
        st["pets"][k]["v"].update(hunger=h, durst=95)
    st["inv"] = {"futter": 10, "wasser": 10}
    res = pets.feed_all(st, NOW)
    # 20 -> 55 -> 90 (2 portions), 60 -> 95 (1), 90 stays (would overfill)
    assert res["given"] == {"futter": 3, "wasser": 0} and res["pets"] == 2
    assert st["inv"]["futter"] == 7 and st["inv"]["wasser"] == 10
    with pytest.raises(pets.PetError, match="not_needed"):
        pets.feed_all(st, NOW)


def test_feed_all_short_supply_gives_what_it_can():
    st, ids = st_with(3)
    for k in ids:
        st["pets"][k]["v"].update(hunger=20, durst=20)
    st["inv"] = {"futter": 2}
    res = pets.feed_all(st, NOW)
    assert res["given"]["futter"] == 2 and res["short"] is True
    assert st["inv"].get("futter", 0) == 0
    for k in ids:
        st["pets"][k]["v"].update(hunger=20, durst=20)
    with pytest.raises(pets.PetError, match="no_item"):
        pets.feed_all(st, NOW)


def test_feed_all_skips_pets_outside_the_garden():
    st, ids = st_with(9)
    out = [k for k in ids if k not in pets.home(st)][0]
    for k in ids:
        st["pets"][k]["v"].update(hunger=20, durst=95)
    st["inv"] = {"futter": 99}
    pets.feed_all(st, NOW)
    assert st["pets"][out]["v"]["hunger"] == 20


def test_play_all_skips_tired_and_keeps_toys():
    st, ids = st_with(3)
    st["pets"]["p0"]["v"].update(laune=40, energie=80)
    st["pets"]["p1"]["v"].update(laune=40, energie=10)
    st["pets"]["p2"]["v"].update(laune=99, energie=80)
    with pytest.raises(pets.PetError, match="no_toy"):
        pets.play_all(st, NOW)
    st["inv"]["ball"] = 1
    res = pets.play_all(st, NOW)
    assert res == {"played": ["p0"], "tired": ["p1"]}
    assert st["inv"]["ball"] == 1 and st["pets"]["p0"]["v"]["laune"] == 60


def test_supply_help_fills_up_to_days_of_need_never_above_max():
    st, ids = st_with(4)
    st["inv"] = {}
    got = pets.supply(st, "normal", "normal")
    need = pets.daily_need(st, "normal")
    assert set(got) == {"futter", "wasser"}
    assert st["inv"]["futter"] == round(need["futter"] * 2) and st["inv"]["wasser"] == round(need["wasser"] * 2)
    assert pets.supply(st, "normal", "normal") == []          # already enough: nothing more
    st["inv"] = {}
    pets.supply(st, "generous", "normal")
    assert st["inv"]["futter"] == round(need["futter"] * 3)
    st["inv"] = {"futter": 98, "wasser": 98}
    pets.supply(st, "off", "normal")
    assert st["inv"] == {"futter": 99, "wasser": 99}


def test_supply_off_gives_one_per_two_pets():
    st, ids = st_with(5)
    st["inv"] = {}
    pets.supply(st, "off")
    assert st["inv"] == {"futter": 3, "wasser": 3}


def test_usage_counts_only_marked_days_and_raises_the_need():
    st, ids = st_with(1)
    base = pets.daily_need(st, "slow")["futter"]
    for i in range(5):
        d = date(2026, 12, 10) + timedelta(days=i)
        pets.mark_day(st, d, away=False)
        pets._count_use(st, "futter", 4, d)
    pets.mark_day(st, date(2026, 12, 15), away=True)       # holiday: not counted
    assert pets.daily_need(st, "slow")["futter"] == pytest.approx(4.0)
    assert 4.0 > base


def test_drops_use_the_supply_help_once_per_chore():
    st, ids = st_with(2)
    st["inv"] = {}
    rng = random.Random(1)
    e = [{"ref": "c1", "pts": 1, "kind": "chore"}]
    got = pets.drops(st, e, rng, "normal", "slow")
    assert "futter" in got and "wasser" in got
    assert pets.drops(st, e, rng, "normal", "slow") == []


def test_wheel_extra_never_gives_toys():
    assert not set(pets.EXTRAS) & (set(pets.TOYS) | set(pets.REST))


def test_view_has_home():
    st, ids = st_with(2)
    v = pets.view(st)
    assert v["home"] == ids and v["home_max"] == 8
