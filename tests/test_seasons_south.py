"""South of the equator the four seasons are half a year apart; dated holidays stay (seasons.py, garden.py, trips.py)."""
import importlib
import pathlib
import sys
import types
from datetime import date, datetime, timedelta

import pytest

_dir = pathlib.Path(__file__).parents[1] / "custom_components/family_planer"
_pkg = types.ModuleType("fpkg")
_pkg.__path__ = [str(_dir)]
sys.modules.setdefault("fpkg", _pkg)
S = importlib.import_module("fpkg.seasons")
G = importlib.import_module("fpkg.garden")
T = importlib.import_module("fpkg.trips")
P = importlib.import_module("fpkg.pets")
SO = importlib.import_module("fpkg.sonder")
SPEC = importlib.import_module("fpkg.settings_spec")

SOUTH = {"hemisphere": "south"}


@pytest.mark.parametrize(("choice", "lat", "res"), [
    ("auto", 47.4, "north"), ("auto", -33.9, "south"), ("auto", 0, "north"), ("auto", None, "north"),
    (None, -10, "south"), ("north", -33.9, "north"), ("south", 47.4, "south"), ("<b>", 47.4, "north"),
])
def test_hemisphere(choice, lat, res):
    assert S.hemisphere(choice, lat) == res


def test_setting_is_checked():
    assert S.clean_settings({})["hemisphere"] == "auto"
    assert S.clean_settings({"hemisphere": "moon"})["hemisphere"] == "auto"
    patch, flags = SPEC.seasons({"hemisphere": "south"}, {})
    assert patch["seasons"]["hemisphere"] == "south" and flags == {"season"}


@pytest.mark.parametrize(("day", "north", "south"), [
    (date(2026, 1, 15), "winter", "sommer"), (date(2026, 4, 15), "fruehling", "herbst"),
    (date(2026, 7, 15), "sommer", "winter"), (date(2026, 10, 15), "herbst", "fruehling"),
])
def test_four_seasons(day, north, south):
    assert (S.jahreszeit(day), S.jahreszeit(day, True)) == (north, south)
    assert (G.season_of(day), G.season_of(day, True)) == (north, south)
    assert (T.season(day), T.season(day, True)) == (north, south)
    # the long season is what the header shows, unless a dated event wins
    assert S.resolve({}, day)["key"] == north or S.resolve({}, day)["kind"] != "season"
    res = S.resolve(SOUTH, day)
    assert res["south"] is True and res["jz"] == south and res["key"] == south


def test_christmas_in_the_south_is_in_summer_without_snow():
    for day in (date(2026, 12, 1), date(2026, 12, 21), date(2026, 12, 24), date(2026, 12, 25)):
        res = S.resolve(SOUTH, day)
        assert (res["vis"], res["jz"], res["snow"]) == ("weihnachten", "fruehling" if day.day < 21 else "sommer", False), day
        assert S.resolve({}, day)["snow"] is True
    assert S.resolve(SOUTH, date(2026, 12, 21))["label"]["en"] == "First day of summer"
    assert S.resolve(SOUTH, date(2026, 6, 21))["vis"] == "winter"


def test_dated_holidays_keep_their_date():
    moved = {*S.JZ, *S.FIRST_DAY.values()}
    north, south = S._ranges(2027), S._ranges(2027, True)
    assert set(north) == set(south)
    assert {k for k in north if north[k] != south[k]} == moved
    assert south["sommer"] == north["winter"] and south["fruehlingsanfang"] == north["herbstanfang"]
    days = S.event_dates(date(2026, 12, 1), None, SOUTH)
    assert date(2026, 9, 23) in days["fruehlingsanfang"]
    assert next(o for o in S.upcoming(SOUTH, date(2026, 12, 1)) if o["key"] == "sommeranfang")["start"] == "2026-12-21"


def test_north_never_changes():
    """An automatic setting without a location and the fixed north give the same picture every day of the year."""
    day = date(2026, 1, 1)
    while day.year == 2026:
        assert S.resolve({}, day) == S.resolve({"hemisphere": "north"}, day), day
        day += timedelta(days=1)


def test_winter_break_in_july_is_no_christmas():
    assert S.ferien_ranges([{"summary": "Winter break", "start": "2026-07-04", "end": "2026-07-19"}])[0]["key"] == "ferien_sport"
    assert S.ferien_ranges([{"summary": "Winter break", "start": "2026-12-19", "end": "2027-01-04"}])[0]["key"] == "ferien_weihnachten"


def test_shop_and_trips_follow_the_season():
    st = P.new_state(datetime(2026, 12, 28, 12))
    day = date(2026, 12, 28)
    assert G.DECO[G.offer(st, day)["item"]][1] == "winter"
    off = G.offer(st, day, south=True)
    assert G.DECO[off["item"]][1] == "sommer"
    view = G.view(st, day, south=True)
    assert view["sea"] == "sommer" and view["shop"]["offer"]["item"] == off["item"]
    st["pts"] = 5000
    with pytest.raises(P.PetError):
        G.buy(st, off["item"], day)   # not on offer in the north
    assert G.buy(st, off["item"], day, south=True)["item"] == off["item"]
    assert T._souvenir("wald", 1, types.SimpleNamespace(random=lambda: 0.0, choice=lambda x: x), day, True) == T.SEASON_SOUVENIRS["sommer"]


def test_extras_by_season():
    df = {"season": "jz:sommer"}
    assert SO._season_ok(df, date(2026, 12, 28), {"south": True})
    assert not SO._season_ok(df, date(2026, 12, 28), {})
