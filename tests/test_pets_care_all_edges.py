"""Edge cases for Tierchen part 1 (tester): empty supply, all full, caps, active pet, egg."""
import importlib.util
import pathlib
import random
import sys
from datetime import date, datetime, timedelta, timezone

import pytest

_spec = importlib.util.spec_from_file_location("fp_pets_e", pathlib.Path(__file__).parents[1] / "custom_components/family_planer/pets.py")
pets = importlib.util.module_from_spec(_spec)
sys.modules["fp_pets_e"] = pets
_spec.loader.exec_module(pets)

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)


def mk(n, step=2):
    st = pets.new_state(NOW)
    st["pets"].clear()
    for i in range(n):
        st["pets"][f"p{i}"] = {**pets.new_egg(NOW), "kind": "fuchs", "step": step}
    st["active"] = "p0" if n else ""
    return st


def test_feed_all_no_food_at_all():
    st = mk(2)
    st["inv"] = {}
    for p in st["pets"].values():
        p["v"]["hunger"] = 10
    with pytest.raises(pets.PetError) as e:
        pets.feed_all(st, NOW)
    assert e.value.args[0] == "no_item"


def test_feed_all_everybody_full():
    st = mk(2)
    st["inv"] = {"futter": 5, "wasser": 5}
    for p in st["pets"].values():
        p["v"].update(hunger=90, durst=90)
    with pytest.raises(pets.PetError) as e:
        pets.feed_all(st, NOW)
    assert e.value.args[0] == "not_needed"
    assert st["inv"] == {"futter": 5, "wasser": 5}


def test_feed_all_never_below_zero_or_above_100():
    st = mk(8)
    st["inv"] = {"futter": 3, "wasser": 99}
    for p in st["pets"].values():
        p["v"].update(hunger=0, durst=0)
    r = pets.feed_all(st, NOW)
    assert r["given"]["futter"] == 3 and r["short"]
    assert st["inv"].get("futter", 0) == 0 and st["inv"]["wasser"] == 99 - r["given"]["wasser"]
    assert all(0 <= p["v"][n] <= 100 for p in st["pets"].values() for n in ("hunger", "durst"))


def test_feed_all_ignores_eggs_and_outside():
    st = mk(2)
    st["pets"]["egg"] = {**pets.new_egg(NOW)}
    st["inv"] = {"futter": 9, "wasser": 9}
    for p in st["pets"].values():
        p["v"].update(hunger=0, durst=0)
    r = pets.feed_all(st, NOW)
    assert r["pets"] == 2 and st["pets"]["egg"]["v"]["hunger"] == 0


def test_home_nine_hatched_only_eight_and_set_home_full():
    st = mk(9)
    assert len(pets.home(st)) == 8 and "p8" not in st["home"]
    with pytest.raises(pets.PetError) as e:
        pets.set_home(st, "p8", True)
    assert e.value.args[0] == "home_full"
    with pytest.raises(pets.PetError):
        pets.set_home(st, "nope", True)


def test_active_switch_outside_garden_keeps_active_inside_and_eight():
    st = mk(9)
    pets.home(st)
    st["active"] = "p8"
    h = pets.home(st)
    assert h[0] == "p8" and len(h) == 8


def test_play_all_no_toy_and_all_happy():
    st = mk(2)
    with pytest.raises(pets.PetError) as e:
        pets.play_all(st, NOW)
    assert e.value.args[0] == "no_toy"
    st["inv"]["ball"] = 1
    for p in st["pets"].values():
        p["v"]["laune"] = 99
    with pytest.raises(pets.PetError) as e:
        pets.play_all(st, NOW)
    assert e.value.args[0] == "not_needed"
    assert st["inv"]["ball"] == 1


def test_supply_never_over_cap_and_off_with_full_inventory():
    st = mk(8)
    st["inv"] = {"futter": 98, "wasser": 99}
    for h in ("normal", "generous", "off"):
        for _ in range(5):
            pets.supply(st, h, "normal")
        assert st["inv"]["futter"] <= 99 and st["inv"]["wasser"] <= 99


def test_supply_no_pets_does_not_crash():
    st = mk(0)
    for h in ("normal", "generous", "off"):
        pets.supply(st, h, "slow")
    pets.daily_need(st)


def test_decay_paused_outside_keeps_values_after_48h():
    st = mk(2)
    out, inn = st["pets"]["p1"], st["pets"]["p0"]
    later = NOW + timedelta(hours=48)
    pets.decay(out, later, "normal", paused=True)
    pets.decay(inn, later, "normal", paused=False)
    assert out["v"]["hunger"] == 70 and inn["v"]["hunger"] < 70
    pets.decay(out, later + timedelta(hours=1), "normal", paused=False)
    assert out["v"]["hunger"] == 67.0


def test_wheel_extra_over_many_spins_no_toys():
    rng = random.Random(1)
    for i in range(400):
        st = mk(1)
        res = pets.spin(st, date(2026, 12, 21), rng)
        assert not set(res["items"]) & (set(pets.TOYS) | {"kissen", "laterne"})
        assert all(0 <= v <= pets.CAPS[k] for k, v in st["inv"].items())
