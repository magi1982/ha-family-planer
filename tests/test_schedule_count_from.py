"""'Zählt ab: Erledigt' (count from done): flexible interval chores."""
from datetime import date, timedelta
import importlib.util
from pathlib import Path
import sys


def _load(name, file):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, Path(__file__).parents[1] / "custom_components/family_planer" / file)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


schedule = _load("fp_schedule", "schedule.py")
engine = _load("fp_engine", "engine.py")

P = {"a": {"name": "Anna"}, "b": {"name": "Ben"}}


def _data(rotate=False, persons=("a",), every=3, unit="days", start="2026-03-02", window=1):
    chore = engine.validate_chore({"title": "Filter", "schedule": {"type": "interval", "start": start, "every": every,
                                   "unit": unit, "from": "done"}, "persons": list(persons), "rotate": rotate,
                                   "window": window}, P)
    return {"persons": dict(P), "chores": {"c1": chore}, "items": {}, "history": {}}


def _open(data):
    return [it for it in data["items"].values() if it["chore_id"] == "c1"]


def _do(data, day):
    for it in _open(data):
        it["done"], it["done_at"] = True, f"{day}T10:00:00"


def test_validate_keeps_from_only_for_interval():
    today = date(2026, 3, 1)
    assert schedule.validate({"type": "interval", "start": "2026-03-01", "every": 2, "unit": "days",
                              "from": "done"}, today)["from"] == "done"
    assert "from" not in schedule.validate({"type": "interval", "start": "2026-03-01", "from": "bogus"}, today)
    assert "from" not in schedule.validate({"type": "monthly", "every": 1, "from": "done"}, today)
    assert not schedule.is_flexible({"type": "interval", "start": "2026-03-01", "every": 1, "unit": "days"})


def test_done_early_moves_next_from_done_day():
    data = _data(every=3, window=3)
    engine.rollover(data, date(2026, 3, 2))
    assert len(_open(data)) == 1
    _do(data, "2026-03-02")
    for n in range(3, 8):
        engine.rollover(data, date(2026, 3, n))
    # done 2.3. -> next 5.3.; archived on 5.3. (due 4.3.) -> new item on 5.3.
    assert data["chores"]["c1"]["cycle"]["next"] == "2026-03-05"
    assert [it["start"] for it in _open(data)] == ["2026-03-05"]


def test_done_late_counts_from_done_day_not_calendar():
    data = _data(every=7, window=5)
    engine.rollover(data, date(2026, 3, 2))
    for n in range(3, 7):
        engine.rollover(data, date(2026, 3, n))
    _do(data, "2026-03-06")
    engine.rollover(data, date(2026, 3, 7))
    assert data["chores"]["c1"]["cycle"]["next"] == "2026-03-13"
    engine.rollover(data, date(2026, 3, 9))  # calendar would start on 9.3.
    assert _open(data) == []
    engine.rollover(data, date(2026, 3, 13))
    assert [it["start"] for it in _open(data)] == ["2026-03-13"]


def test_missed_comes_back_next_day():
    data = _data(every=14, window=2)
    engine.rollover(data, date(2026, 3, 2))
    engine.rollover(data, date(2026, 3, 4))  # due 3.3., missed
    assert data["history"]["2026-03-03"]["a"]["missed"] == ["Filter"]
    assert [it["start"] for it in _open(data)] == ["2026-03-04"]


def test_rotation_moves_once_per_round():
    data = _data(rotate=True, persons=("a", "b"), every=2)
    seen = []
    day = date(2026, 3, 2)
    for _ in range(12):
        engine.rollover(data, day)
        for it in _open(data):
            if it["start"] == day.isoformat():
                seen.append(it["person_id"])
        _do(data, day.isoformat())
        day += timedelta(days=1)
    assert seen[:4] == ["a", "b", "a", "b"]


def test_absence_still_hands_over():
    data = _data(rotate=True, persons=("a", "b"))
    engine.rollover(data, date(2026, 3, 2), away={"a": {"2026-03-02"}})
    assert [it["person_id"] for it in _open(data)] == ["b"]


def test_two_rollovers_same_day_delete_nothing():
    data = _data(every=1)
    engine.rollover(data, date(2026, 3, 2))
    before = dict(data["items"])
    assert engine.rollover(data, date(2026, 3, 2)) is False
    assert data["items"] == before


def test_save_again_keeps_cycle_and_upcoming_projects():
    data = _data(every=1, unit="weeks")
    engine.rollover(data, date(2026, 3, 2))
    _do(data, "2026-03-04")
    engine.rollover(data, date(2026, 3, 3))
    old = data["chores"]["c1"]
    assert old["cycle"]["next"] == "2026-03-11"
    again = engine.validate_chore({"title": "Filter neu", "schedule": old["schedule"], "persons": ["a"]}, P, old)
    assert again["cycle"]["next"] == "2026-03-11"
    up = schedule.upcoming(again, P, date(2026, 3, 5))
    assert [u["date"] for u in up] == ["2026-03-11", "2026-03-18", "2026-03-25"]
    # a new start date restarts the cycle
    moved = engine.validate_chore({"title": "x", "schedule": {**old["schedule"], "start": "2026-04-01"},
                                   "persons": ["a"]}, P, old)
    assert "cycle" not in moved


def test_calendar_chores_unchanged():
    data = _data()
    data["chores"]["c1"]["schedule"].pop("from")
    engine.rollover(data, date(2026, 3, 2))
    _do(data, "2026-03-02")
    engine.rollover(data, date(2026, 3, 5))
    assert "cycle" not in data["chores"]["c1"]
    assert [it["start"] for it in _open(data)] == ["2026-03-05"]
