"""Seasons, public holidays, customs, school holidays, birthdays and anniversaries (no HA imports, unit-tested).

The planner shows one *season* at a time as a design layer (header scene, background, avatar extras). This module
knows when each event takes place, how many days before it starts to show, and which one wins when several overlap.
"""
from __future__ import annotations

from typing import cast, Any

from datetime import date, timedelta
import re

from . import funday, validate

# ---------------------------------------------------------------------------------------------- date helpers


def easter(year: int) -> date:
    """Easter Sunday (Gregorian calendar, anonymous algorithm)."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month, day = divmod(h + l_ - 7 * m + 114, 31)
    return date(year, month, day + 1)


def nth_sunday(year: int, month: int, n: int) -> date:
    d = date(year, month, 1)
    d += timedelta(days=(6 - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def advent(year: int, n: int = 1) -> date:
    """n-th Advent Sunday (1st = fourth Sunday before Christmas)."""
    xmas = date(year, 12, 25)
    fourth = xmas - timedelta(days=(xmas.weekday() + 1) % 7 or 7)
    return fourth - timedelta(weeks=4 - n)


# ---------------------------------------------------------------------------------------------- catalogue
# kind: holiday (public holiday), custom (Brauch), season (long season), school (holidays from the calendar),
#       person (birthday), couple (anniversary)
KINDS = ("person", "couple", "holiday", "custom", "school", "season")
PRIORITY = ["person", "couple", "holiday", "custom", "school", "season"]
# visual themes the frontend can draw (header scene, background, avatar extras and effects)
VISUALS = ("alltag", "weihnachten", "silvester", "dreikoenig", "winter", "sport", "fasnacht", "liebe", "fruehling",
           "ostern", "pfingsten", "vatertag", "sommer", "august", "schule", "herbst", "geburtstag")

# key: (kind, visual, de, en, wild 1..5)
EVENTS: dict[str, tuple[str, str, str, str, int]] = {
    "weihnachten": ("season", "weihnachten", "Advent & Weihnachten", "Advent & Christmas", 2),
    "advent": ("custom", "weihnachten", "Advent", "Advent", 2),
    "samichlaus": ("custom", "weihnachten", "Samichlaus", "St. Nicholas", 2),
    "winteranfang": ("custom", "weihnachten", "Winteranfang", "First day of winter", 1),
    "heiligabend": ("custom", "weihnachten", "Heiligabend", "Christmas Eve", 3),
    "weihnachtstag": ("holiday", "weihnachten", "Weihnachten", "Christmas Day", 2),
    "stephanstag": ("holiday", "weihnachten", "Stephanstag", "Boxing Day", 2),
    "silvester": ("custom", "silvester", "Silvester", "New Year's Eve", 5),
    "neujahr": ("holiday", "silvester", "Neujahr", "New Year", 4),
    "berchtoldstag": ("holiday", "silvester", "Berchtoldstag", "St. Berchtold's Day", 3),
    "dreikoenig": ("custom", "dreikoenig", "Dreikönigstag", "Epiphany", 2),
    "winter": ("season", "winter", "Winter", "Winter", 1),
    "valentin": ("custom", "liebe", "Valentinstag", "Valentine's Day", 2),
    "fasnacht": ("custom", "fasnacht", "Fasnacht", "Carnival", 4),
    "fruehlingsanfang": ("custom", "fruehling", "Frühlingsanfang", "First day of spring", 2),
    "fruehling": ("season", "fruehling", "Frühling", "Spring", 2),
    "karfreitag": ("holiday", "ostern", "Karfreitag", "Good Friday", 1),
    "ostersonntag": ("custom", "ostern", "Ostern", "Easter", 2),
    "ostermontag": ("holiday", "ostern", "Ostermontag", "Easter Monday", 2),
    "tag_der_arbeit": ("holiday", "pfingsten", "Tag der Arbeit", "Labour Day", 1),
    "auffahrt": ("holiday", "pfingsten", "Auffahrt", "Ascension Day", 1),
    "muttertag": ("custom", "pfingsten", "Muttertag", "Mother's Day", 2),
    "pfingstsonntag": ("custom", "pfingsten", "Pfingsten", "Whitsun", 1),
    "pfingstmontag": ("holiday", "pfingsten", "Pfingstmontag", "Whit Monday", 1),
    "vatertag": ("custom", "vatertag", "Vatertag", "Father's Day", 2),
    "sommeranfang": ("custom", "sommer", "Sommeranfang", "First day of summer", 3),
    "sommer": ("season", "sommer", "Sommer", "Summer", 3),
    "august": ("holiday", "august", "1. August", "Swiss National Day", 4),
    "schulanfang": ("custom", "schule", "Schulanfang", "First day of school", 2),
    "bettag": ("custom", "herbst", "Bettag", "Federal Day of Thanksgiving", 1),
    "herbstanfang": ("custom", "herbst", "Herbstanfang", "First day of autumn", 2),
    "erntedank": ("custom", "herbst", "Erntedank", "Harvest festival", 2),
    "herbst": ("season", "herbst", "Herbst", "Autumn", 2),
    "ferien_sport": ("school", "sport", "Sportferien", "Winter sports holidays", 3),
    "ferien_fruehling": ("school", "fruehling", "Frühlingsferien", "Spring holidays", 2),
    "ferien_pfingsten": ("school", "pfingsten", "Pfingstferien", "Whitsun holidays", 2),
    "ferien_sommer": ("school", "sommer", "Sommerferien", "Summer holidays", 3),
    "ferien_herbst": ("school", "herbst", "Herbstferien", "Autumn holidays", 2),
    "ferien_weihnachten": ("school", "weihnachten", "Weihnachtsferien", "Christmas holidays", 2),
    "geburtstag": ("person", "geburtstag", "Geburtstag", "Birthday", 4),
    "hochzeitstag": ("couple", "liebe", "Hochzeitstag", "Wedding anniversary", 2),
    "kennenlerntag": ("couple", "liebe", "Kennenlerntag", "Couple anniversary", 2),
}
# words in calendar titles -> kind of school holidays (whole words or word endings, case-insensitive)
FERIEN_WORDS = [
    ("ferien_sport", ("sportferien", "skiferien", "skilager", "winterferien", "fasnachtsferien", "sport holidays", "ski holidays")),
    ("ferien_fruehling", ("frühlingsferien", "fruehlingsferien", "frühlingsferie", "osterferien", "spring break", "spring holidays", "easter holidays")),
    ("ferien_pfingsten", ("pfingstferien", "auffahrtsferien", "whitsun holidays")),
    ("ferien_sommer", ("sommerferien", "summer holidays", "summer vacation")),
    ("ferien_herbst", ("herbstferien", "autumn holidays", "fall break")),
    ("ferien_weihnachten", ("weihnachtsferien", "christmas holidays", "winter break")),
]
JZ = ("fruehling", "sommer", "herbst", "winter")
# where the family lives: the four seasons are half a year apart; dated holidays (Christmas, Easter …) stay
HEMISPHERES = ("auto", "north", "south")
OPPOSITE = {"fruehling": "herbst", "sommer": "winter", "herbst": "fruehling", "winter": "sommer"}
FIRST_DAY = {"fruehling": "fruehlingsanfang", "sommer": "sommeranfang", "herbst": "herbstanfang", "winter": "winteranfang"}
# south of the equator these days fall into another season and need another picture
SOUTH_VISUALS = {"winteranfang": "winter", "sommeranfang": "weihnachten", "bettag": "fruehling", "erntedank": "fruehling"}


def hemisphere(choice: Any, latitude: Any) -> str:
    """'north' or 'south': the choice from the settings; automatic = the latitude of Home Assistant."""
    if choice in ("north", "south"):
        return str(choice)
    return "south" if isinstance(latitude, (int, float)) and latitude < 0 else "north"


def visual(key: str, south: bool = False) -> str:
    return (SOUTH_VISUALS.get(key) if south else None) or EVENTS[key][1]


def _ranges(year: int, south: bool = False) -> dict[str, tuple[date, date]]:
    """(first, last) day of every date-based event of one year (Fasnacht and long seasons span several days)."""
    e = easter(year)
    a1 = advent(year, 1)
    def one(d: date) -> tuple[date, date]:
        return (d, d)

    out = {
        "neujahr": one(date(year, 1, 1)), "berchtoldstag": one(date(year, 1, 2)), "dreikoenig": one(date(year, 1, 6)),
        "valentin": one(date(year, 2, 14)), "fasnacht": (e - timedelta(days=52), e - timedelta(days=47)),
        "fruehlingsanfang": one(date(year, 3, 20)), "karfreitag": one(e - timedelta(days=2)), "ostersonntag": one(e),
        "ostermontag": one(e + timedelta(days=1)), "tag_der_arbeit": one(date(year, 5, 1)),
        "auffahrt": one(e + timedelta(days=39)), "muttertag": one(nth_sunday(year, 5, 2)),
        "pfingstsonntag": one(e + timedelta(days=49)), "pfingstmontag": one(e + timedelta(days=50)),
        "vatertag": one(nth_sunday(year, 6, 1)), "sommeranfang": one(date(year, 6, 21)), "august": one(date(year, 8, 1)),
        "bettag": one(nth_sunday(year, 9, 3)), "herbstanfang": one(date(year, 9, 23)), "erntedank": one(nth_sunday(year, 10, 1)),
        "advent": (a1, date(year, 12, 23)), "samichlaus": one(date(year, 12, 6)), "winteranfang": one(date(year, 12, 21)),
        "heiligabend": one(date(year, 12, 24)), "weihnachtstag": one(date(year, 12, 25)), "stephanstag": one(date(year, 12, 26)),
        "silvester": one(date(year, 12, 31)),
        # long seasons (fixed start, see settings); the Christmas season starts on the 1st Advent by default
        "weihnachten": (a1, date(year, 12, 26)),
        "winter": (date(year, 1, 7), e - timedelta(days=53)),
        "fruehling": (date(year, 3, 20), date(year, 6, 20)),
        "sommer": (date(year, 6, 21), date(year, 9, 22)),
        "herbst": (date(year, 9, 23), a1 - timedelta(days=1)),
    }
    if south:
        swap = OPPOSITE | {FIRST_DAY[k]: FIRST_DAY[OPPOSITE[k]] for k in JZ}
        out = {swap.get(k, k): v for k, v in out.items()}
    return out


def jahreszeit(d: date, south: bool = False) -> str:
    """Season of the year for the everyday house scene."""
    if south:
        return OPPOSITE[jahreszeit(d)]
    md = (d.month, d.day)
    if (3, 20) <= md < (6, 21):
        return "fruehling"
    if (6, 21) <= md < (9, 23):
        return "sommer"
    if (9, 23) <= md < (12, 21):
        return "herbst"
    return "winter"


def ferien_kind(title: str) -> str | None:
    low = (title or "").lower()
    toks = [t for t in re.split(r"[^\wäöüß]+", low) if t]
    for key, words in FERIEN_WORDS:
        for w in words:
            if " " in w:
                if w in low:
                    return key
            elif any(t == w or t.startswith(w) or (len(w) > 6 and t.endswith(w)) for t in toks):
                return key
    return None


def ferien_ranges(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """School holidays from calendar events: [{"key", "start", "end"}] (end inclusive), duplicates merged."""
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for ev in events or []:
        key = ferien_kind(ev.get("summary") or "")
        if not key:
            continue
        try:
            s = date.fromisoformat(str(ev.get("start"))[:10])
            e_raw = str(ev.get("end"))
            e = date.fromisoformat(e_raw[:10])
            if len(e_raw) == 10 and e > s:  # all-day: end is exclusive
                e -= timedelta(days=1)
        except ValueError:
            continue
        if e < s or (e - s).days > 62:
            continue
        if key == "ferien_weihnachten" and 5 <= s.month <= 9:  # "winter break" in July: south of the equator
            key = "ferien_sport"
        cur = out.get((key, s.isoformat()))
        if cur is None or e.isoformat() > cur["end"]:
            out[(key, s.isoformat())] = {"key": key, "start": s.isoformat(), "end": e.isoformat()}
    return sorted(out.values(), key=lambda r: r["start"])


def _md(value: Any) -> tuple[int, int, int | None] | None:
    """'YYYY-MM-DD' or 'MM-DD' -> (month, day, year|None)."""
    s = str(value or "")
    m = re.match(r"^(?:(\d{4})-)?(\d{2})-(\d{2})$", s)
    if not m:
        return None
    y = int(m.group(1)) if m.group(1) else None
    mo, d = int(m.group(2)), int(m.group(3))
    try:
        date(2024, mo, d)
    except ValueError:
        return None
    return mo, d, y


def clean_date(value: Any) -> str:
    """Birthday / anniversary as entered: 'YYYY-MM-DD' (year optional -> 'MM-DD'); invalid -> ''."""
    p = _md(value)
    if not p:
        return ""
    mo, d, y = p
    if y is not None and not 1900 <= y <= 2100:
        y = None
    return f"{y:04d}-{mo:02d}-{d:02d}" if y else f"{mo:02d}-{d:02d}"


def _on_year(mo: int, d: int, year: int) -> date:
    try:
        return date(year, mo, d)
    except ValueError:  # 29 February
        return date(year, 2, 28)


# ---------------------------------------------------------------------------------------------- settings
DEFAULTS = {
    "enabled": True, "lead_day": 3, "lead_school": 3, "christmas_start": "advent", "xmas_snow": True, "hemisphere": "auto",
    "weather": None, "storm_kmh": 50, "intensity": "normal", "priority": list(PRIORITY),
    "events": {}, "wedding": "", "couple": "", "anim_bday": True, "night_mode": True, "fun_days": True, "uk_days": True, "uk_for": "", "frost_mode": True, "frost_below": -1,
    "tap_anims": True, "surprises": "rare", "tap_hint": "activity", "tap_hint_min": 2,
}
INTENSITY = ("calm", "normal", "lots")
SURPRISES = ("off", "rare", "often")
TAP_HINT = ("off", "activity", "always")   # the hanging "Tap!" neon sign: never, after activity, every 30 s


def _short(val: Any) -> str:
    """A short name for the British Day dedication: plain text, no markup, at most 40 characters."""
    if not isinstance(val, str):
        return ""
    return "".join(c for c in val if c.isprintable() and c not in "<>&\"'`{}")[:40].strip()


def _frost(val: Any) -> int:
    """Frost threshold in degrees, -25 … 0, default -1."""
    try:
        num = int(float(val))
    except (TypeError, ValueError):
        return -1
    return max(-25, min(0, num))


def clean_settings(raw: Any) -> dict[str, Any]:
    raw = raw if isinstance(raw, dict) else {}
    ev_in = raw.get("events") if isinstance(raw.get("events"), dict) else {}
    events = {}
    for key, val in ev_in.items():
        if key in EVENTS and isinstance(val, dict):
            item: dict[str, Any] = {"on": bool(val.get("on", True))}
            if val.get("lead") is not None:
                item["lead"] = validate.integer(val.get("lead"), 0, 30, 3)
            events[key] = item
    prio = [k for k in (raw.get("priority") or []) if k in KINDS]
    prio = list(dict.fromkeys(prio + [k for k in PRIORITY if k not in prio]))
    return {
        "enabled": bool(raw.get("enabled", True)),
        "lead_day": validate.integer(raw.get("lead_day"), 0, 30, 3),
        "lead_school": validate.integer(raw.get("lead_school"), 0, 30, 3),
        "christmas_start": raw.get("christmas_start") if raw.get("christmas_start") in ("advent", "dec1") else "advent",
        "xmas_snow": bool(raw.get("xmas_snow", True)),
        "hemisphere": raw.get("hemisphere") if raw.get("hemisphere") in HEMISPHERES else "auto",
        "weather": validate.entity(raw.get("weather"), ("weather",)),
        "storm_kmh": validate.integer(raw.get("storm_kmh"), 20, 150, 50),
        "intensity": raw.get("intensity") if raw.get("intensity") in INTENSITY else "normal",
        "priority": prio,
        "events": events,
        "wedding": clean_date(raw.get("wedding")),
        "couple": clean_date(raw.get("couple")),
        "anim_bday": bool(raw.get("anim_bday", True)),
        "night_mode": bool(raw.get("night_mode", True)),
        "frost_mode": bool(raw.get("frost_mode", True)),
        "fun_days": bool(raw.get("fun_days", True)),
        "uk_days": bool(raw.get("uk_days", True)),
        "uk_for": _short(raw.get("uk_for")),
        "frost_below": _frost(raw.get("frost_below")),
        "tap_anims": bool(raw.get("tap_anims", True)),
        "surprises": raw.get("surprises") if raw.get("surprises") in SURPRISES else "rare",
        "tap_hint": raw.get("tap_hint") if raw.get("tap_hint") in TAP_HINT else "activity",
        "tap_hint_min": validate.integer(raw.get("tap_hint_min"), 1, 10, 2),
    }


def _lead(cfg: dict[str, Any], key: str) -> int:
    ov = (cfg.get("events") or {}).get(key) or {}
    if "lead" in ov:
        return cast("int", ov["lead"])

    kind = EVENTS[key][0]
    if key == "advent":  # the Christmas season starts on the 1st Advent itself
        return 0
    if kind == "school":
        return cast("int", cfg["lead_school"])

    if kind in ("holiday", "custom", "couple"):
        return cast("int", cfg["lead_day"])

    return 0


def _on(cfg: dict[str, Any], key: str) -> bool:
    return cast("bool", ((cfg.get("events") or {}).get(key) or {}).get("on", True))



# ---------------------------------------------------------------------------------------------- resolution


def occurrences(cfg: dict[str, Any], today: date, ferien: list[dict[str, Any]] | None = None, persons: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Every event that is shown today (lead included): [{"key", "kind", "start", "end", "show", "pid"?}]."""
    out: list[dict[str, Any]] = []
    for year in (today.year - 1, today.year, today.year + 1):
        for key, (s, e) in _ranges(year, cfg.get("hemisphere") == "south").items():
            if key in ("weihnachten", "advent") and cfg.get("christmas_start") == "dec1":
                s = max(s, date(year, 12, 1))
            out.append({"key": key, "start": s, "end": e})
    # Schulanfang: first Monday after the summer holidays found in the calendar
    for r in ferien or []:
        out.append({"key": r["key"], "start": date.fromisoformat(r["start"]), "end": date.fromisoformat(r["end"])})
        if r["key"] == "ferien_sommer":
            end = date.fromisoformat(r["end"])
            first = end + timedelta(days=1)
            first += timedelta(days=(7 - first.weekday()) % 7)
            out.append({"key": "schulanfang", "start": first, "end": first})
    for pid, p in (persons or {}).items():
        md = _md(p.get("birthday"))
        if md:
            for year in (today.year, today.year + 1):
                d = _on_year(md[0], md[1], year)
                out.append({"key": "geburtstag", "start": d, "end": d, "pid": pid,
                            "age": (year - md[2]) if md[2] else None})
    for key in ("wedding", "couple"):
        md = _md(cfg.get(key))
        if md:
            for year in (today.year, today.year + 1):
                d = _on_year(md[0], md[1], year)
                out.append({"key": "hochzeitstag" if key == "wedding" else "kennenlerntag", "start": d, "end": d,
                            "years": (year - md[2]) if md[2] else None})
    shown = []
    o: dict[str, Any]
    for o in out:
        if not _on(cfg, o["key"]):
            continue
        lead = 0 if o["key"] == "geburtstag" else _lead(cfg, o["key"])
        o["show"] = o["start"] - timedelta(days=lead)
        o["kind"] = EVENTS[o["key"]][0]
        if o["show"] <= today <= o["end"]:
            shown.append(o)
    return shown


def resolve(cfg: dict[str, Any], today: date, ferien: list[dict[str, Any]] | None = None, persons: dict[str, Any] | None = None) -> dict[str, Any]:
    """The season the planner shows today and everything the frontend needs to draw it.

    cfg["hemisphere"] must be resolved (see hemisphere()); "auto" without a location counts as north."""
    cfg = clean_settings(cfg)
    south = cfg["hemisphere"] == "south"
    jz = jahreszeit(today, south)
    base = {"enabled": cfg["enabled"], "key": None, "vis": "alltag", "kind": None, "jz": jz, "sub": None, "advent": 0,
            "wild": 1, "snow": False, "beach": False, "birthdays": [], "ages": {}, "anniversary": None, "label": None,
            "intensity": cfg["intensity"], "weather": cfg["weather"], "storm_kmh": cfg["storm_kmh"],
            "anim_bday": cfg["anim_bday"], "south": south}
    if not cfg["enabled"]:
        return base
    occ = occurrences(cfg, today, ferien, persons)
    bdays = [o for o in occ if o["key"] == "geburtstag" and o["start"] == today]
    base["birthdays"] = [o["pid"] for o in bdays]
    base["ages"] = {o["pid"]: o["age"] for o in bdays if o.get("age")}
    ann = [o for o in occ if o["kind"] == "couple" and o["start"] == today]
    if ann:
        base["anniversary"] = {"key": ann[0]["key"], "years": ann[0].get("years")}
    rank = {k: i for i, k in enumerate(cfg["priority"])}
    # a birthday lead (person row) only shows on the day itself; long seasons are the fallback layer
    cands = [o for o in occ if not (o["key"] == "geburtstag" and o["start"] != today)]

    def order(o: Any) -> Any:
        today_on = o["start"] <= today <= o["end"]
        return (rank.get(o["kind"], 9), not today_on, abs((o["start"] - today).days))
    cands.sort(key=order)
    xmas_days = {"weihnachten", "advent", "samichlaus", "sommeranfang" if south else "winteranfang", "heiligabend", "weihnachtstag", "stephanstag",
                 "ferien_weihnachten"}
    if cands:
        top = cands[0]
        kind, _vis, de, en, wild = EVENTS[top["key"]]
        vis = visual(top["key"], south)
        # the season label stays the main event; during Christmas the details (Advent, St. Nicholas) are the sub-season
        base.update(key=top["key"], vis=vis, kind=kind, wild=wild, label={"de": de, "en": en},
                    start=top["start"].isoformat(), end=top["end"].isoformat())
    keys = {o["key"] for o in occ}
    if base["vis"] == "weihnachten" or (keys & xmas_days and base["vis"] in ("alltag", "winter", "herbst", *(("sommer", "fruehling") if south else ()))):
        base["vis"] = "weihnachten"
        a1 = advent(today.year, 1)
        base["advent"] = sum(1 for n in (1, 2, 3, 4) if advent(today.year, n) <= today) if a1 <= today <= date(today.year, 12, 26) else 0
        if today.month == 12 and 4 <= today.day <= 6:
            base["sub"] = "samichlaus"
        elif today.month == 12 and 24 <= today.day <= 26:
            base["sub"] = "heiligabend"
        elif base["advent"]:
            base["sub"] = f"advent{base['advent']}"
        base["snow"] = cfg["xmas_snow"] and not south   # midsummer there
        if base["key"] in (None, "winter", "herbst", *(("sommer", "fruehling") if south else ())):
            base.update(key="weihnachten", kind="season", wild=EVENTS["weihnachten"][4],
                        label={"de": EVENTS["weihnachten"][2], "en": EVENTS["weihnachten"][3]})
    if base["vis"] == "sommer":
        hol = next((o for o in occ if o["key"] == "ferien_sommer" and o["start"] <= today <= o["end"]), None)
        # beach and house with pool take turns day by day from the first day of the summer holidays (beach first);
        # outside the summer holidays summer is at home, the first day of summer itself stays a beach day
        if hol is not None:
            base["beach"] = (today - hol["start"]).days % 2 == 0
        else:
            base["beach"] = base["key"] == "sommeranfang"
    if base["vis"] == "dreikoenig":
        base["sub"] = "dreikoenig"
    if base["vis"] == "ostern":
        base["sub"] = {"karfreitag": "karfreitag", "ostersonntag": "ostern", "ostermontag": "ostermontag"}.get(base["key"])
    if base["vis"] == "pfingsten":
        base["sub"] = base["key"]
    if base["vis"] == "august":
        base["sub"] = "august"
    if base["vis"] == "silvester":
        base["sub"] = base["key"]
    top_kind = cands[0]["kind"] if cands else None
    if top_kind == "season" and base["vis"] == "weihnachten":
        top_kind = "custom"   # Christmas time is never replaced

    def plain(d: date) -> bool:
        occ_d = [o for o in occurrences(cfg, d, ferien, persons) if o["start"] <= d <= o["end"]]
        return all(o["kind"] == "season" and o["key"] not in xmas_days for o in occ_d)
    sig = repr((sorted(cfg.items(), key=str), ferien, sorted((persons or {}).keys())))
    base["fun"] = funday.dedicate(funday.pick(today, top_kind, cfg["fun_days"], cfg["uk_days"], plain, sig), cfg["uk_for"])
    ev_info = funday.EVENT_INFO.get(base["key"] or "")
    base["info"] = {"de": ev_info[0], "en": ev_info[1]} if ev_info else None
    return base


def upcoming(cfg: dict[str, Any], today: date, ferien: list[dict[str, Any]] | None = None, persons: dict[str, Any] | None = None, days: int = 400) -> list[dict[str, Any]]:
    """Next events (settings page / year list): [{"key", "start", "end", "show", "kind"}]."""
    cfg = clean_settings(cfg)
    out: list[dict[str, Any]] = []
    for year in (today.year, today.year + 1):
        for key, (s, e) in _ranges(year, cfg.get("hemisphere") == "south").items():
            if key in ("weihnachten", "advent") and cfg.get("christmas_start") == "dec1":
                s = max(s, date(year, 12, 1))
            if today <= e and s <= today + timedelta(days=days):
                lead = _lead(cfg, key)
                out.append({"key": key, "kind": EVENTS[key][0], "start": s.isoformat(), "end": e.isoformat(),
                            "show": (s - timedelta(days=lead)).isoformat(), "on": _on(cfg, key)})
    for r in ferien or []:
        if r["end"] >= today.isoformat():
            s = date.fromisoformat(r["start"])
            out.append({"key": r["key"], "kind": "school", "start": r["start"], "end": r["end"],
                        "show": (s - timedelta(days=_lead(cfg, r["key"]))).isoformat(), "on": _on(cfg, r["key"])})
    out.sort(key=lambda o: str(o["start"]))
    return out[:80]


def event_dates(today: date, ferien: list[dict[str, Any]] | None = None, cfg: dict[str, Any] | None = None) -> dict[str, list[date]]:
    """Start day of every event in the years around today (special chores anchor on these)."""
    cfg = clean_settings(cfg or {})
    out: dict[str, list[date]] = {}
    for year in (today.year - 1, today.year, today.year + 1):
        for key, (s, _e) in _ranges(year, cfg.get("hemisphere") == "south").items():
            out.setdefault(key, []).append(s)
    for r in ferien or []:
        out.setdefault(r["key"], []).append(date.fromisoformat(r["start"]))
        if r["key"] == "ferien_sommer":
            first = date.fromisoformat(r["end"]) + timedelta(days=1)
            out.setdefault("schulanfang", []).append(first + timedelta(days=(7 - first.weekday()) % 7))
    return out
