"""Admin to-do lists (admin_lists.py): text <-> special chores, chore plan and to-dos."""
import importlib
import pathlib
import sys
import types
from datetime import date

import pytest

_dir = pathlib.Path(__file__).parents[1] / "custom_components/family_planer"
_pkg = types.ModuleType("fpkg")
_pkg.__path__ = [str(_dir)]
sys.modules.setdefault("fpkg", _pkg)
AL = importlib.import_module("fpkg.admin_lists")
SO = importlib.import_module("fpkg.sonder")
PT = importlib.import_module("fpkg.persontodos")

PERSONS = {"a": {"name": "Lea", "role": "kid", "aliases": ["Leali"]}, "b": {"name": "Mia", "role": "kid"},
           "c": {"name": "Sarah", "role": "adult"}}
TODAY = date(2026, 12, 6)  # Sunday


# ------------------------------------------------------------------ special chores

def test_sonder_weekly_small_free():
    spec = AL.parse_sonder("Eierkarton-Überraschung", "Wann: Mi\nGrösse: klein\nWer: alle", PERSONS, TODAY)
    df = SO.clean_def(spec, PERSONS)
    assert df["anchor"] == {"t": "weekly", "days": [3]}
    assert df["size"] == "s" and df["mode"] == "free" and df["on"] is True


def test_sonder_defaults_saturday_medium():
    df = SO.clean_def(AL.parse_sonder("Käfig umstellen", "", PERSONS, TODAY), PERSONS)
    assert df["anchor"] == {"t": "weekly", "days": [6]} and df["size"] == "m"


def test_sonder_every_two_weeks_from_next_saturday():
    spec = AL.parse_sonder("Labyrinth", "Wann: Sa\nAlle: 2 Wochen\nGrösse: gross", PERSONS, TODAY)
    assert spec["anchor"] == {"t": "every", "n": 14, "d": "2026-12-12"}
    spec = AL.parse_sonder("Labyrinth", "Wann: alle 4 Wochen Sa", PERSONS, TODAY)
    assert spec["anchor"] == {"t": "every", "n": 28, "d": "2026-12-12"}


def test_sonder_all_fields_and_english_keys():
    spec = AL.parse_sonder("Erbsen", "When: Sun\nSize: 15\nWho: Lea, Mia\nOpen: 2\nFrom: 14:00\nUntil: 18.30\n"
                           "Season: summer\nAdult: yes\nSecret: no\nIcon: 🐀", PERSONS, TODAY)
    df = SO.clean_def(spec, PERSONS)
    assert df["anchor"]["days"] == [7] and df["size"] == "own" and df["pts"] == 15
    assert df["mode"] == "fixed" and df["persons"] == ["a", "b"]
    assert (df["span"], df["from"], df["until"], df["season"]) == (2, "14:00", "18:30", "jz:sommer")
    assert df["adult"] is True and df["secret"] is False and df["icon"] == "🐀"


@pytest.mark.parametrize("when,anchor", [
    ("täglich", {"t": "daily"}),
    ("einmalig 2026-12-24", {"t": "once", "d": "2026-12-24"}),
    ("jährlich 08-01", {"t": "yearly", "md": "08-01"}),
    ("Wetter Regen", {"t": "weather", "c": "rainy"}),
    ("ab 25°C", {"t": "temp", "min": 25}),
    ("Mo-Fr", {"t": "weekly", "days": [1, 2, 3, 4, 5]}),
    ("alle 10 Tage ab 2026-12-01", {"t": "every", "n": 10, "d": "2026-12-01"}),
])
def test_sonder_when(when, anchor):
    assert AL.parse_sonder("X", f"Wann: {when}", PERSONS, TODAY)["anchor"] == anchor


@pytest.mark.parametrize("desc,key", [
    ("Wann: irgendwann", "days"), ("Wer: Tom", "who"), ("Von: 25:00", "from"), ("Erwachsener: vielleicht", "adult"),
    ("Saison: Fasnacht", "season"), ("Grösse: riesig", "size"),
])
def test_sonder_errors_name_the_line(desc, key):
    with pytest.raises(AL.ParseError) as e:
        AL.parse_sonder("X", desc, PERSONS, TODAY)
    assert e.value.key == key


def test_sonder_empty_title_refused():
    with pytest.raises(AL.ParseError):
        AL.parse_sonder("  ", "", PERSONS, TODAY)


def test_sonder_round_trip():
    text = "Wann: Mo, Do\nGrösse: klein\nWer: Lea, Mia\nDauer: 2 Tage\nBis: 19:00\nSaison: Herbst\nErwachsener: ja"
    df = SO.clean_def(AL.parse_sonder("Nüsse", text, PERSONS, TODAY), PERSONS)
    out = AL.format_sonder(df, PERSONS)
    assert out.startswith(text)
    again = SO.clean_def(AL.parse_sonder("Nüsse", out, PERSONS, TODAY), PERSONS)
    assert again == df


def test_sonder_catalogue_formats_without_error():
    for tid in SO.TEMPLATES:
        assert AL.format_sonder(SO.from_template(tid), PERSONS).startswith("Wann: ")


def test_merge_keeps_what_the_text_does_not_mention():
    cur = SO.from_template("bdaykarte")  # birthday anchor, secret, until 08:00
    parsed = AL.parse_sonder("Karte", "Grösse: gross", PERSONS, TODAY)
    out = SO.clean_def(AL.merge_sonder(cur, parsed, "Grösse: gross"), PERSONS)
    assert out["anchor"] == {"t": "bday"} and out["secret"] is True and out["until"] == "08:00"
    assert out["size"] == "l" and out["title"] == "Karte"


def test_ticking_a_birthday_chore_keeps_its_anchor():
    cur = SO.from_template("bdaykarte")
    text = AL.format_sonder(cur, PERSONS)  # what Home Assistant sends back when only the tick changes
    assert text.startswith("Wann: (bday)")
    out = SO.clean_def(AL.merge_sonder(cur, AL.parse_sonder(cur["title"], text, PERSONS, TODAY), text), PERSONS)
    assert out["anchor"] == {"t": "bday"} and out["off"] == cur["off"] and out["span"] == cur["span"]


def test_every_catalogue_entry_survives_its_own_text():
    for tid in SO.TEMPLATES:
        cur = SO.clean_def(SO.from_template(tid), PERSONS)
        text = AL.format_sonder(cur, PERSONS)
        out = SO.clean_def(AL.merge_sonder(cur, AL.parse_sonder(cur["title"], text, PERSONS, TODAY), text), PERSONS)
        assert out == cur, tid


def test_injection_is_plain_text():
    spec = AL.parse_sonder("<script>alert(1)</script>\u0000", "Symbol: <b>", PERSONS, TODAY)
    df = SO.clean_def(spec, PERSONS)
    assert "\u0000" not in df["title"] and len(df["icon"]) <= 8


def test_too_many_lines_are_ignored():
    desc = "\n".join(["x: y"] * 30 + ["Wann: Mo"])
    assert AL.parse_sonder("X", desc, PERSONS, TODAY)["anchor"]["days"] == [6]


# ------------------------------------------------------------------ chore plan

def test_chore_weekly_for_two():
    c = AL.parse_chore("Tisch decken", "Wer: Lea, Mia\nTage: Mo, Mi\nAlle: 2 Wochen", PERSONS, TODAY, 101)
    assert set(c["assign"]) == {"a", "b"} and set(c["assign"]["a"]) == {"1", "3"}
    assert c["assign"]["a"]["1"] == {"every": 2, "offset": 1, "window": 1}


def test_chore_per_person_lines():
    c = AL.parse_chore("Ratten füttern", "Lea: Mo, Di\nMia: Mi (alle 2 Wochen)\nPunkte: 5", PERSONS, TODAY, 100)
    assert set(c["assign"]["a"]) == {"1", "2"} and c["assign"]["b"]["3"]["every"] == 2
    assert c["points"] == 5


def test_chore_interval_schedule():
    c = AL.parse_chore("Käfig putzen", "Wann: alle 2 Wochen\nWer: Lea, Mia\nAbwechselnd: ja", PERSONS, TODAY, 0)
    assert c["schedule"] == {"type": "interval", "every": 2, "unit": "weeks", "start": "2026-12-06"}
    assert c["persons"] == ["a", "b"] and c["rotate"] is True


def test_chore_needs_someone():
    with pytest.raises(AL.ParseError) as e:
        AL.parse_chore("Niemand", "Tage: Mo", PERSONS, TODAY, 0)
    assert e.value.key == "who"


def test_chore_round_trip_weekly_and_mixed():
    for text in ("Wer: Lea, Mia\nTage: Mo, Mi\nAlle: 2 Wochen", "Lea: Mo, Di\nMia: Mi (alle 2 Wochen)"):
        c = AL.parse_chore("T", text, PERSONS, TODAY, 100)
        again = AL.parse_chore("T", AL.format_chore(c, PERSONS), PERSONS, TODAY, 100)
        assert again["assign"] == c["assign"]


def test_chore_schedule_round_trip():
    c = AL.parse_chore("T", "Wann: monatlich 15\nWer: Sarah", PERSONS, TODAY, 0)
    assert AL.format_chore(c, PERSONS).startswith("Wann: monatlich 15\nWer: Sarah")


# ------------------------------------------------------------------ to-dos

def test_todo_name_in_title():
    assert AL.parse_todo("Lea Zimmer aufräumen gross", None, PERSONS, PT.match) == (["a"], "Zimmer aufräumen", "l")


def test_todo_who_line_wins_and_size():
    pids, title, size = AL.parse_todo("Fotos sortieren", "Wer: Mia, Sarah\nGrösse: klein", PERSONS, PT.match)
    assert (pids, title, size) == (["b", "c"], "Fotos sortieren", "s")


def test_todo_without_person_refused():
    with pytest.raises(AL.ParseError):
        AL.parse_todo("Zimmer aufräumen", None, PERSONS, PT.match)


def test_todo_format():
    assert AL.format_todo({"person_id": "a", "size": "m"}, PERSONS) == "Wer: Lea\nGrösse: mittel"


# ------------------------------------------------------------------ more text forms (0.24.0)

@pytest.mark.parametrize(("desc", "key", "value"), [
    ("Kommentar ohne Doppelpunkt\nWann: täglich", "anchor", {"t": "daily"}),
    ("Tage: täglich", "anchor", {"t": "weekly", "days": [1, 2, 3, 4, 5, 6, 7]}),
    ("Wann: einmal 2026-12-24", "anchor", {"t": "once", "d": "2026-12-24"}),
    ("Wann: jährlich 12-24", "anchor", {"t": "yearly", "md": "12-24"}),
    ("Wann: Wetter Regen", "anchor", {"t": "weather", "c": "rainy"}),
    ("Wann: alle 10 Tage ab 2026-12-01", "anchor", {"t": "every", "n": 10, "d": "2026-12-01"}),
    ("Wann: alle 3", "anchor", {"t": "every", "n": 21, "d": "2026-12-06"}),
    ("Punkte: 12", "pts", 12),
    ("Wer: jedes Kind", "mode", "each"),
    ("Wer: Überraschung", "mode", "surprise"),
    ("Saison: immer", "season", ""),
    ("Saison: Sommer", "season", "jz:sommer"),
])
def test_sonder_more_forms(desc, key, value):
    assert AL.parse_sonder("Spiel", desc, PERSONS, TODAY)[key] == value


@pytest.mark.parametrize("desc", ["Wann: einmal", "Wann: jährlich bald", "Wann: Wetter Nebel"])
def test_sonder_bad_when(desc):
    with pytest.raises(AL.ParseError) as e:
        AL.parse_sonder("Spiel", desc, PERSONS, TODAY)
    assert e.value.key == "when"


@pytest.mark.parametrize("anchor", [{"t": "daily"}, {"t": "every", "n": 14, "d": "2026-12-01"},
                                    {"t": "every", "n": 10, "d": "2026-12-01"}, {"t": "once", "d": "2026-12-24"},
                                    {"t": "yearly", "md": "12-24"}, {"t": "weather", "c": "snowy"}])
def test_sonder_round_trip(anchor):
    df = {"title": "X", "anchor": anchor, "size": "own", "pts": 7, "mode": "each"}
    text = AL.format_sonder(df, PERSONS)
    assert "Grösse: 7" in text and "Wer: jedes Kind" in text
    assert AL.parse_sonder("X", text, PERSONS, TODAY)["anchor"]["t"] == anchor["t"]


def test_merge_sonder_new_rhythm():
    cur = {"title": "X", "anchor": {"t": "weekly", "days": [6]}, "end_md": "12-31", "next_wd": 3}
    parsed = AL.parse_sonder("X", "Wann: Mo", PERSONS, TODAY)
    out = AL.merge_sonder(cur, parsed, "Wann: Mo")
    assert out["anchor"] == {"t": "weekly", "days": [1]} and "end_md" not in out and "next_wd" not in out


@pytest.mark.parametrize(("when", "sched"), [
    ("einmalig 2026-12-24", {"type": "once", "dates": ["2026-12-24"]}),
    ("monatlich 15", {"type": "monthly", "mode": "day", "day": 15, "every": 1, "start": "2026-12-01"}),
    ("jährlich 12-24", {"type": "yearly", "dates": ["12-24"]}),
    ("alle 3 Monate ab 2026-12-01", {"type": "interval", "every": 3, "unit": "months", "start": "2026-12-01"}),
    ("alle 10 Tage", {"type": "interval", "every": 10, "unit": "days", "start": "2026-12-06"}),
])
def test_chore_schedules_round_trip(when, sched):
    c = AL.parse_chore("T", f"Wann: {when}\nWer: Lea\nDauer: 3\nAbwechselnd: ja", PERSONS, TODAY, 0)
    assert c["schedule"] == sched and c["window"] == 3
    text = AL.format_chore(c, PERSONS)
    assert "Abwechselnd: ja" in text and "Dauer: 3 Tage" in text
    assert AL.parse_chore("T", text, PERSONS, TODAY, 0)["schedule"]["type"] == sched["type"]


@pytest.mark.parametrize(("desc", "key"), [
    ("Wann: einmal\nWer: Lea", "when"), ("Wann: jährlich bald\nWer: Lea", "when"), ("Wann: irgendwann\nWer: Lea", "when"),
    ("Wann: monatlich 1", "who"), ("Wer: Lea\nTage: Mo\nAlle: 2 Tage", "every"),
])
def test_chore_bad_text(desc, key):
    with pytest.raises(AL.ParseError) as e:
        AL.parse_chore("T", desc, PERSONS, TODAY, 0)
    assert e.value.key == key


def test_chore_empty_title_and_lines():
    with pytest.raises(AL.ParseError):
        AL.parse_chore("  ", "Wer: Lea", PERSONS, TODAY, 0)
    c = AL.parse_chore("T", "Notiz\nLea: Mo\nNiemand: Di\nPunkte: 3", PERSONS, TODAY, 0)
    assert set(c["assign"]) == {"a"}
    text = AL.format_chore({**c, "assign": {**c["assign"], "b": {}}}, PERSONS)
    assert "Punkte: 3" in text


def test_format_chore_other_type_and_groups():
    assert AL.format_chore({"schedule": {"type": "monthly", "mode": "weekday"}, "persons": ["a"]},
                           PERSONS).startswith("Wann: (monthly)")
    rule = {"every": 2, "offset": 0, "window": 1}
    text = AL.format_chore({"assign": {"a": {"1": rule}, "b": {"3": {"every": 1, "offset": 0, "window": 1}}}}, PERSONS)
    assert "Lea: Mo (alle 2 Wochen)" in text


def test_todo_text_forms():
    match = PT.match
    assert AL.parse_todo("Zimmer", "Wer: Lea\nGrösse: keine", PERSONS, match) == (["a"], "Zimmer", "none")
    assert AL.parse_todo("Lea Zimmer aufräumen", "Grösse: gross", PERSONS, match)[2] == "l"
    for desc, key in (("Grösse: riesig\nWer: Lea", "size"), ("Wer: Niemand", "who")):
        with pytest.raises(AL.ParseError) as e:
            AL.parse_todo("Zimmer", desc, PERSONS, match)
        assert e.value.key == key
    with pytest.raises(AL.ParseError) as e:
        AL.parse_todo("", "Wer: Lea", PERSONS, match)
    assert e.value.key == "title"


# ------------------------------------------------------------------ English planner: English text, same data

GERMAN = ("Wann", "Grösse", "Wer", "Dauer", "Von:", "Bis", "Saison", "Tage", "Alle", "Punkte", "ja", "täglich", "Mo,")


@pytest.mark.parametrize("text", [
    "When: Mon, Thu\nSize: small\nWho: all", "When: daily\nSize: 15\nWho: each child", "When: every 3 weeks from 2026-12-12\nWho: surprise",
    "When: every 5 days from 2026-12-12\nWho: Lea, Mia", "When: once 2026-12-24\nSize: large\nOpen: 3 days", "When: yearly 12-24\nSeason: spring",
    "When: weather snow\nFrom: 08:00\nUntil: 18:00", "When: from 20°C\nAdult: yes\nSecret: yes\nIcon: ⭐\nSeason: autumn"])
def test_english_special_chore_reads_back_the_same(text):
    df = SO.clean_def(AL.parse_sonder("T", text, PERSONS, TODAY), PERSONS)
    out = AL.format_sonder(df, PERSONS, "en")
    assert set(text.split("\n")) <= set(out.split("\n"))
    assert not any(g in out for g in GERMAN)
    assert SO.clean_def(AL.parse_sonder("T", out, PERSONS, TODAY), PERSONS) == df
    assert SO.clean_def(AL.parse_sonder("T", AL.format_sonder(df, PERSONS), PERSONS, TODAY), PERSONS) == df


def test_every_english_word_is_understood():
    for words in (AL.SIZE_EN, AL.SEASON_EN, AL.WEATHER_EN):
        table = {id(AL.SIZE_EN): AL._SIZES, id(AL.SEASON_EN): AL._SEASONS, id(AL.WEATHER_EN): AL._WEATHER}[id(words)]
        assert all(table[w] == k for k, w in words.items())
    assert AL.days(", ".join(AL.DAYS_EN)) == [1, 2, 3, 4, 5, 6, 7]


@pytest.mark.parametrize("text", [
    "Who: Lea, Mia\nDays: Mon, Thu\nEvery: 2 weeks\nOpen: 2 days\nPoints: 5", "Lea: Mon (every 2 weeks)\nMia: Tue",
    "When: every 3 days from 2026-12-10\nWho: Lea, Mia\nRotate: yes", "When: every 2 months from 2026-12-10\nWho: Mia",
    "When: monthly 15\nWho: Sarah", "When: once 2026-12-24\nWho: Mia\nOpen: 3 days", "When: yearly 12-24\nWho: Mia"])
def test_english_plan_chore_reads_back_the_same(text):
    c = AL.parse_chore("T", text, PERSONS, TODAY, 100)
    assert AL.format_chore(c, PERSONS, "en") == text
    assert AL.parse_chore("T", AL.format_chore(c, PERSONS), PERSONS, TODAY, 100) == c


def test_english_todo():
    assert AL.format_todo({"person_id": "a", "size": "m"}, PERSONS, "en") == "Who: Lea\nSize: medium"
    assert AL.format_todo({"person_id": "a", "size": "none"}, PERSONS, "en") == "Who: Lea\nSize: none"
    assert AL.parse_todo("T", "Who: Lea\nSize: none", PERSONS, PT.match) == (["a"], "T", "none")
