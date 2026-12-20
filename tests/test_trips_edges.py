"""Edge checks for part 2 (tester). Example data only."""
import random
from datetime import timedelta

import pytest
from test_trips import NOW, TODAY, mk, pets, trips


def _go(st, pet="p1", day=0, days=1, place="wald"):
    return trips.start(st, pet, place, days, TODAY + timedelta(days=day))


def test_max_three_away_and_one_a_day():
    st = mk(5)
    _go(st, "p0", 0)
    with pytest.raises(pets.PetError, match="one_a_day"):
        _go(st, "p1", 0)
    _go(st, "p1", 1, 2)
    _go(st, "p2", 2, 2)
    with pytest.raises(pets.PetError, match="too_many"):
        _go(st, "p3", 3, 2)


def test_collect_once_and_no_negative():
    st = mk(3)
    t = _go(st)
    with pytest.raises(pets.PetError, match="not_back"):
        trips.collect(st, t["id"], TODAY)
    trips.sync(st, TODAY + timedelta(days=1), random.Random(1))
    trips.collect(st, t["id"], TODAY + timedelta(days=1))
    with pytest.raises(pets.PetError, match="collected"):
        trips.collect(st, t["id"], TODAY + timedelta(days=1))
    assert all(v > 0 for v in st["inv"].values())
    with pytest.raises(pets.PetError):
        trips.sell(st, "holz") if not st["inv"].get("holz") else None
        trips.sell(st, "tannzapfen")


def test_away_pet_cannot_be_fed_or_moved_out():
    st = mk(3)
    _go(st, "p1")
    st["pets"]["p1"]["v"]["hunger"] = 10
    with pytest.raises(pets.PetError):
        pets.use(st, "p1", "futter", NOW)
    with pytest.raises(pets.PetError):
        pets.set_home(st, "p1", False)


def test_boat_cheers_up_and_full_bag_keeps_things():
    st = mk(3)
    for k in ("seerose", "walderdbeere"):
        st["plants"][k] = {"g": 99, "ripe": True, "n": 0}
    st["pets"]["p1"]["v"]["laune"] = 20
    trips.harvest(st, "seerose", TODAY)
    assert st["pets"]["p1"]["v"]["laune"] == 20 + trips.BOAT_JOY
    st["inv"]["kleeblatt"] = pets.CAPS["kleeblatt"]
    assert trips.harvest(st, "walderdbeere", TODAY)["full"] == "kleeblatt"
    # message in a bottle: kept when nothing fits any more
    st["inv"]["flaschenpost"] = 1
    for k in list(pets.MATERIALS) + [k for k in pets.CAPS if k.startswith("lf_")]:
        st["inv"][k] = pets.CAPS[k]
    with pytest.raises(pets.PetError, match="bag_full"):
        trips.use(st, "p1", "flaschenpost", NOW)
    assert st["inv"]["flaschenpost"] == 1
    st["inv"]["holz"] = 0
    assert trips.use(st, "p1", "flaschenpost", NOW, rng=random.Random(1))["items"] == ["holz"]
    assert st["inv"]["holz"] == 2 and not st["inv"].get("flaschenpost")
