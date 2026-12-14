"""Edge cases for 'count from done' (tester round)."""
from datetime import date

from test_schedule_count_from import P, _data, _do, _open, engine, schedule


def test_month_end_from_done():
    d = _data(every=1, unit="months", start="2026-01-31")
    engine.rollover(d, date(2026, 1, 31))
    _do(d, "2026-01-31")
    engine.rollover(d, date(2026, 2, 1))
    assert d["chores"]["c1"]["cycle"]["next"] == "2026-02-28"


def test_year_leap_day_from_done():
    d = _data(every=1, unit="years", start="2028-02-29")
    engine.rollover(d, date(2028, 2, 29))
    _do(d, "2028-02-29")
    engine.rollover(d, date(2028, 3, 1))
    assert d["chores"]["c1"]["cycle"]["next"] == "2029-02-28"


def test_chore_without_persons_stays_quiet():
    d = _data(persons=())
    engine.rollover(d, date(2026, 3, 2))
    assert d["items"] == {}
    assert schedule.upcoming(d["chores"]["c1"], P, date(2026, 3, 2)) == []


def test_delete_person_in_rotation():
    d = _data(rotate=True, persons=("a", "b"))
    engine.rollover(d, date(2026, 3, 2))
    _do(d, "2026-03-02")
    engine.rollover(d, date(2026, 3, 3))
    del d["persons"]["b"]
    engine.rollover(d, date(2026, 3, 5))
    assert [it["person_id"] for it in _open(d)] == ["a"]


def test_delete_all_persons_no_crash():
    d = _data(persons=("a",))
    engine.rollover(d, date(2026, 3, 2))
    d["persons"].clear()
    engine.rollover(d, date(2026, 3, 9))


def test_broken_cycle_values_no_crash():
    for bad in ({"next": 5}, {"next": "x", "turn": "y"}, "junk", None,
                {"next": "2026-03-02", "turn": -4, "counted": 7}):
        d = _data()
        d["chores"]["c1"]["cycle"] = bad
        engine.rollover(d, date(2026, 3, 5))
        schedule.upcoming(d["chores"]["c1"], P, date(2026, 3, 5))


import pytest


def test_impossible_date_in_cycle():
    d = _data()
    d["chores"]["c1"]["cycle"] = {"next": "2026-13-45", "turn": 0}
    engine.rollover(d, date(2026, 3, 5))
