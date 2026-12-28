"""Admin to-do lists: special chores, the chore plan and to-dos as editable text (no HA imports, unit-tested).

Each item is a title (summary) plus a few "key: value" lines (description), e.g.

    Eierkarton-Überraschung
    Wann: Mi
    Grösse: klein
    Wer: alle

Parsing turns the text into a raw spec that the existing validators (sonder.clean_def, engine.validate_chore)
clean up; formatting turns stored data back into the same text, so reading an item and writing it back changes
nothing. Keys and values are accepted in German and English and are case-insensitive. Unknown keys are ignored;
values that cannot be understood raise ParseError with the offending key, so the caller can say what is wrong.
"""
from __future__ import annotations

from typing import Any

from datetime import date, timedelta
import re

from . import validate

MAX_LINES = 20

DAYS_DE = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")
DAYS_EN = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
_DAY_WORDS = {
    "mo": 1, "montag": 1, "mon": 1, "monday": 1,
    "di": 2, "dienstag": 2, "tu": 2, "tue": 2, "tuesday": 2,
    "mi": 3, "mittwoch": 3, "we": 3, "wed": 3, "wednesday": 3,
    "do": 4, "donnerstag": 4, "th": 4, "thu": 4, "thursday": 4,
    "fr": 5, "freitag": 5, "fri": 5, "friday": 5,
    "sa": 6, "samstag": 6, "sat": 6, "saturday": 6,
    "so": 7, "sonntag": 7, "su": 7, "sun": 7, "sunday": 7,
}
_KEYS = {
    "wann": "when", "when": "when",
    "tage": "days", "days": "days",
    "alle": "every", "every": "every",
    "grösse": "size", "groesse": "size", "grosse": "size", "size": "size",
    "punkte": "points", "points": "points", "münzen": "points", "muenzen": "points",
    "wer": "who", "who": "who", "für": "who", "fuer": "who",
    "dauer": "span", "offen": "span", "open": "span", "fenster": "span", "window": "span",
    "von": "from", "ab": "from", "from": "from",
    "bis": "until", "until": "until",
    "saison": "season", "season": "season",
    "erwachsener": "adult", "adult": "adult",
    "geheim": "secret", "secret": "secret",  # nosec B105  # word list for the key 'Geheim', not a password
    "symbol": "icon", "icon": "icon",
    "abwechselnd": "rotate", "rotate": "rotate",
}
_SIZES = {"klein": "s", "small": "s", "s": "s", "mittel": "m", "medium": "m", "m": "m",
          "gross": "l", "groß": "l", "large": "l", "big": "l", "l": "l"}
SIZE_DE = {"s": "klein", "m": "mittel", "l": "gross"}
SIZE_EN = {"s": "small", "m": "medium", "l": "large"}
_SEASONS = {"frühling": "fruehling", "fruehling": "fruehling", "spring": "fruehling", "sommer": "sommer",
            "summer": "sommer", "herbst": "herbst", "autumn": "herbst", "fall": "herbst", "winter": "winter"}
SEASON_DE = {"fruehling": "Frühling", "sommer": "Sommer", "herbst": "Herbst", "winter": "Winter"}
SEASON_EN = {"fruehling": "spring", "sommer": "summer", "herbst": "autumn", "winter": "winter"}
_WEATHER = {"sonne": "sunny", "sonnig": "sunny", "sunny": "sunny", "regen": "rainy", "rainy": "rainy",
            "rain": "rainy", "schnee": "snowy", "snow": "snowy", "snowy": "snowy", "wind": "windy",
            "windy": "windy", "sturm": "windy", "wolken": "cloudy", "bewölkt": "cloudy", "cloudy": "cloudy"}
WEATHER_DE = {"sunny": "Sonne", "rainy": "Regen", "snowy": "Schnee", "windy": "Wind", "cloudy": "Wolken"}
WEATHER_EN = {"sunny": "sunny", "rainy": "rain", "snowy": "snow", "windy": "windy", "cloudy": "cloudy"}
_YES = {"ja", "yes", "j", "y", "true", "1", "an", "on"}
_NO = {"nein", "no", "n", "false", "0", "aus", "off"}
_ALL = {"alle", "all", "frei", "free", "wer zuerst", "jeder", "anyone"}
_EACH = {"jedes kind", "jeder einzeln", "each", "each child", "jedes"}
_SURPRISE = {"überraschung", "ueberraschung", "surprise", "zufall", "random"}
_DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
_MD = re.compile(r"\b(\d{2})-(\d{2})\b")
_HHMM = re.compile(r"^([01]?\d|2[0-3])[:.]([0-5]\d)$")


class ParseError(ValueError):
    """Text that cannot be understood; .key names the line (e.g. "when")."""

    def __init__(self, key: str, value: str) -> None:
        super().__init__(f"{key}: {value}")
        self.key = key
        self.value = value


# --------------------------------------------------------------------------------------------- helpers


def lines(description: str | None) -> dict[str, str]:
    """'Key: value' lines -> {canonical key: value}; later lines win, unknown keys are dropped."""
    out: dict[str, str] = {}
    for raw in str(description or "").splitlines()[:MAX_LINES]:
        if ":" not in raw:
            continue
        k, v = raw.split(":", 1)
        key = _KEYS.get(validate.text(k, 20).lower())
        val = validate.text(v, 200)
        if key and not (val.startswith("(") and val.endswith(")")):  # "(bday)": shown only, kept as it is
            out[key] = val
    return out


def _words(v: str) -> list[str]:
    return [w for w in re.split(r"[\s,;/+&]+|\bund\b|\band\b", v.lower()) if w]


def days(v: str) -> list[int]:
    """'Mo, Do' -> [1, 4]; 'täglich' -> 1..7; '' -> []."""
    low = v.strip().lower()
    if low in ("täglich", "taeglich", "daily", "jeden tag", "every day"):
        return [1, 2, 3, 4, 5, 6, 7]
    out: set[int] = set()
    for w in _words(low):
        m = re.match(r"^(\w+)-(\w+)$", w)
        if m and m.group(1) in _DAY_WORDS and m.group(2) in _DAY_WORDS:  # Mo-Fr
            a, b = _DAY_WORDS[m.group(1)], _DAY_WORDS[m.group(2)]
            out.update(range(a, b + 1) if a <= b else [*range(a, 8), *range(1, b + 1)])
        elif w.rstrip(".") in _DAY_WORDS:
            out.add(_DAY_WORDS[w.rstrip(".")])
        else:
            raise ParseError("days", v)
    return sorted(out)


def day_text(ds: Any, lang: str = "de") -> str:
    ds = sorted(set(ds))
    if ds == [1, 2, 3, 4, 5, 6, 7]:
        return "daily" if lang == "en" else "täglich"
    return ", ".join((DAYS_EN if lang == "en" else DAYS_DE)[d - 1] for d in ds)


def _bool(key: str, v: str) -> bool:
    low = v.strip().lower()
    if low in _YES:
        return True
    if low in _NO:
        return False
    raise ParseError(key, v)


def _hhmm(key: str, v: str) -> str:
    m = _HHMM.match(v.strip())
    if not m:
        raise ParseError(key, v)
    return f"{int(m.group(1)):02d}:{m.group(2)}"


def _int(key: str, v: str, lo: int, hi: int) -> int:
    m = re.search(r"-?\d+", v)
    if not m:
        raise ParseError(key, v)
    return max(lo, min(hi, int(m.group(0))))


def persons_by_name(v: str, persons: dict[str, Any]) -> list[str]:
    """'Lea, Mia' -> person ids by name or nickname; an unknown name raises ParseError('who')."""
    names: dict[str, str] = {}
    for pid, p in persons.items():
        for n in [p.get("name") or ""] + list(p.get("aliases") or []):
            if n.strip():
                names[n.strip().lower()] = pid
    out: list[str] = []
    for part in [x.strip() for x in re.split(r"[,;/+&]|\bund\b|\band\b", v, flags=re.I) if x.strip()]:
        found = names.get(part.lower())
        if found is None:
            raise ParseError("who", part)
        if found not in out:
            out.append(found)
    return out


def _names(pids: Any, persons: dict[str, Any]) -> str:
    return ", ".join(str((persons.get(p) or {}).get("name") or p) for p in pids)


# --------------------------------------------------------------------------------------------- special chores


def parse_sonder(title: str, description: str | None, persons: dict[str, Any], today: date) -> dict[str, Any]:
    """Raw definition for sonder.clean_def. Defaults: once a week on Saturday, medium, first come first served."""
    kv = lines(description)
    spec: dict[str, Any] = {"title": validate.text(title, 80), "size": "m", "mode": "free", "span": 1,
                  "anchor": {"t": "weekly", "days": [6]}, "on": True}
    if not spec["title"]:
        raise ParseError("title", title)
    if "when" in kv:
        spec["anchor"] = _anchor(kv["when"], today)
    elif "days" in kv:
        spec["anchor"] = {"t": "weekly", "days": days(kv["days"]) or [6]}
    if "every" in kv:  # "Alle: 2 Wochen" together with weekdays -> every N days from the next of those days
        n = _every_days(kv["every"])
        wd = (spec["anchor"].get("days") or [6])[0] if spec["anchor"]["t"] == "weekly" else today.isoweekday()
        start = today + timedelta(days=(wd - today.isoweekday()) % 7)
        spec["anchor"] = {"t": "every", "n": n, "d": start.isoformat()}
    if "size" in kv:
        s = kv["size"].strip().lower()
        if s in _SIZES:
            spec["size"] = _SIZES[s]
        else:
            spec.update(size="own", pts=_int("size", s, 0, 1000))
    if "points" in kv:
        spec.update(size="own", pts=_int("points", kv["points"], 0, 1000))
    if "who" in kv:
        w = kv["who"].strip().lower()
        if w in _ALL:
            spec["mode"] = "free"
        elif w in _EACH:
            spec["mode"] = "each"
        elif w in _SURPRISE:
            spec["mode"] = "surprise"
        else:
            spec.update(mode="fixed", persons=persons_by_name(kv["who"], persons))
    if "span" in kv:
        spec["span"] = _int("span", kv["span"], 1, 60)
    if "from" in kv:
        spec["from"] = _hhmm("from", kv["from"])
    if "until" in kv:
        spec["until"] = _hhmm("until", kv["until"])
    if "season" in kv:
        s = kv["season"].strip().lower()
        if s in ("", "immer", "always", "-"):
            spec["season"] = ""
        elif s in _SEASONS:
            spec["season"] = "jz:" + _SEASONS[s]
        else:
            raise ParseError("season", kv["season"])
    for key in ("adult", "secret"):
        if key in kv:
            spec[key] = _bool(key, kv[key])
    if "icon" in kv:
        spec["icon"] = validate.text(kv["icon"], 8)
    return spec


def _every_days(v: str) -> int:
    n = _int("every", v, 1, 52)
    low = v.lower()
    if "woche" in low or "week" in low:
        return min(365, max(2, n * 7))
    if "tag" in low or "day" in low:
        return min(365, max(2, n))
    return min(365, max(2, n * 7))  # a bare number means weeks


def _anchor(v: str, today: date) -> dict[str, Any]:
    low = v.strip().lower()
    if low in ("täglich", "taeglich", "daily", "jeden tag", "every day"):
        return {"t": "daily"}
    if low.startswith(("einmal", "once", "am ")) or (_DATE.search(low) and not low.startswith(("alle", "every"))):
        d = _DATE.search(low)
        if not d:
            raise ParseError("when", v)
        return {"t": "once", "d": d.group(1)}
    if low.startswith(("alle", "every")):
        n = _every_days(low)
        d = _DATE.search(low)
        start = d.group(1) if d else None
        if not start:  # "alle 2 Wochen Sa" -> from the next Saturday
            wds = [_DAY_WORDS[w] for w in _words(low) if w in _DAY_WORDS]
            wd = wds[0] if wds else today.isoweekday()
            start = (today + timedelta(days=(wd - today.isoweekday()) % 7)).isoformat()
        return {"t": "every", "n": n, "d": start}
    if low.startswith(("jährlich", "jaehrlich", "yearly")):
        m = _MD.search(low)
        if not m:
            raise ParseError("when", v)
        return {"t": "yearly", "md": f"{m.group(1)}-{m.group(2)}"}
    if low.startswith(("wetter", "weather")):
        w = low.split(None, 1)[1].strip() if " " in low else ""
        if w not in _WEATHER:
            raise ParseError("when", v)
        return {"t": "weather", "c": _WEATHER[w]}
    if re.match(r"^(ab|temp|from)\s*-?\d+", low) or "°" in low:
        return {"t": "temp", "min": _int("when", low, -20, 45)}
    return {"t": "weekly", "days": days(v) or [6]}


def format_sonder(df: dict[str, Any], persons: dict[str, Any], lang: str = "de") -> str:
    en = lang == "en"
    a = df.get("anchor") or {}
    t = a.get("t")
    if t == "weekly":
        when = day_text(a.get("days") or [6], lang)
    elif t == "daily":
        when = "daily" if en else "täglich"
    elif t == "every":
        n = int(a.get("n") or 7)
        if en:
            when = (f"every {n // 7} weeks" if n % 7 == 0 else f"every {n} days") + f" from {a.get('d')}"
        else:
            when = (f"alle {n // 7} Wochen" if n % 7 == 0 else f"alle {n} Tage") + f" ab {a.get('d')}"
    elif t == "once":
        when = f"{'once' if en else 'einmalig'} {a.get('d')}"
    elif t == "yearly":
        when = f"{'yearly' if en else 'jährlich'} {a.get('md')}"
    elif t == "weather":
        c = str(a.get("c"))
        when = f"weather {WEATHER_EN.get(c, 'rain')}" if en else f"Wetter {WEATHER_DE.get(c, 'Regen')}"
    elif t == "temp":
        when = f"{'from' if en else 'ab'} {a.get('min')}°C"
    else:  # events, birthdays, Advent … – shown, but edited in the planner
        when = f"({t})"
    who = ({"free": "all", "each": "each child", "surprise": "surprise"} if en
           else {"free": "alle", "each": "jedes Kind", "surprise": "Überraschung"})
    size = str(df.get("pts")) if df.get("size") == "own" else (SIZE_EN if en else SIZE_DE)[
        str(df.get("size")) if str(df.get("size")) in SIZE_DE else "m"]
    out = [f"{'When' if en else 'Wann'}: {when}", f"{'Size' if en else 'Grösse'}: {size}",
           f"{'Who' if en else 'Wer'}: " + (who.get(str(df.get("mode"))) or _names(df.get("persons") or [], persons) or who["free"])]
    if int(df.get("span") or 1) != 1 and not df.get("end_md"):
        out.append(f"{'Open' if en else 'Dauer'}: {df.get('span')} {'days' if en else 'Tage'}")
    if df.get("from"):
        out.append(f"{'From' if en else 'Von'}: {df['from']}")
    if df.get("until"):
        out.append(f"{'Until' if en else 'Bis'}: {df['until']}")
    season = str(df.get("season") or "")
    if season.startswith("jz:"):
        out.append(f"{'Season' if en else 'Saison'}: {(SEASON_EN if en else SEASON_DE).get(season[3:], season[3:])}")
    if df.get("adult"):
        out.append("Adult: yes" if en else "Erwachsener: ja")
    if df.get("secret"):
        out.append("Secret: yes" if en else "Geheim: ja")
    if df.get("icon"):
        out.append(f"{'Icon' if en else 'Symbol'}: {df['icon']}")
    return "\n".join(out)


def merge_sonder(current: dict[str, Any], parsed: dict[str, Any], description: str | None) -> dict[str, Any]:
    """Keep what the text does not mention (e.g. a birthday anchor or an end date) when an item is edited."""
    kv = lines(description)
    out = {**current, "title": parsed["title"]}
    if ("when" in kv or "days" in kv or "every" in kv) and parsed["anchor"] != current.get("anchor"):
        out["anchor"] = parsed["anchor"]  # a new rhythm: the old end date / weekday shift no longer fit
        out.pop("end_md", None)
        out.pop("next_wd", None)
    for key, fields in (("size", ("size", "pts")), ("points", ("size", "pts")), ("who", ("mode", "persons")),
                        ("span", ("span",)), ("from", ("from",)), ("until", ("until",)), ("season", ("season",)),
                        ("adult", ("adult",)), ("secret", ("secret",)), ("icon", ("icon",))):
        if key in kv:
            for f in fields:
                if f in parsed:
                    out[f] = parsed[f]
    return out


# --------------------------------------------------------------------------------------------- chore plan


def parse_chore(title: str, description: str | None, persons: dict[str, Any], today: date, week_index: int) -> dict[str, Any]:
    """Raw chore for engine.validate_chore.

    Weekly:   'Wer: Lea, Mia' + 'Tage: Mo, Do' (+ 'Alle: 2 Wochen', 'Dauer: 2 Tage')
              or one line per person: 'Lea: Mo, Do'
    Interval: 'Wann: alle 3 Tage' / 'monatlich 15' / 'einmalig 2026-12-24' + 'Wer: …' (+ 'Abwechselnd: ja')
    """
    title = validate.text(title, 120)
    if not title:
        raise ParseError("title", title)
    kv = lines(description)
    every = _int("every", kv["every"], 1, 8) if "every" in kv else 1
    if "every" in kv and ("tag" in kv["every"].lower() or "day" in kv["every"].lower()):
        raise ParseError("every", kv["every"])  # weekly plan repeats in weeks; use 'Wann: alle N Tage'
    window = _int("span", kv["span"], 1, 14) if "span" in kv else 1
    rule = {"every": every, "offset": week_index % every, "window": window}
    chore: dict[str, Any] = {"title": title}
    if "points" in kv:
        chore["points"] = _int("points", kv["points"], 0, 1000)
    when = kv.get("when", "").strip()
    if when and not _looks_weekly(when):
        pids = persons_by_name(kv["who"], persons) if "who" in kv else []
        if not pids:
            raise ParseError("who", kv.get("who", ""))
        chore.update(schedule=_schedule(when, today), persons=pids, rotate=_bool("rotate", kv["rotate"]) if "rotate" in kv else False,
                     window=_int("span", kv["span"], 1, 60) if "span" in kv else 1)
        return chore
    assign: dict[str, Any] = {}
    if "who" in kv:
        ds = days(kv.get("days") or when or "täglich")
        for pid in persons_by_name(kv["who"], persons):
            assign[pid] = {str(d): dict(rule) for d in ds}
    for raw in str(description or "").splitlines()[:MAX_LINES]:  # 'Lea: Mo, Do' lines
        if ":" not in raw:
            continue
        k, v = (x.strip() for x in raw.split(":", 1))
        line_pid = next((p for p, x in persons.items()
                         if k.lower() in {n.strip().lower() for n in [x.get("name") or ""] + list(x.get("aliases") or []) if n}), None)
        if line_pid:
            m = re.search(r"\(?\s*alle\s+(\d+)\s+wochen?\s*\)?|\(?\s*every\s+(\d+)\s+weeks?\s*\)?", v, re.I)
            r = dict(rule)
            if m:
                n = max(1, min(8, int(m.group(1) or m.group(2))))
                r.update(every=n, offset=week_index % n)
                v = v[:m.start()] + v[m.end():]
            assign[line_pid] = {str(d): dict(r) for d in days(v)}
    if not assign:
        raise ParseError("who", kv.get("who", ""))
    chore["assign"] = assign
    return chore


def _looks_weekly(v: str) -> bool:
    try:
        return bool(days(v))
    except ParseError:
        return False


def _schedule(v: str, today: date) -> dict[str, Any]:
    low = v.strip().lower()
    d = _DATE.search(low)
    if low.startswith(("einmal", "once", "am ")) or (d and not low.startswith(("alle", "every"))):
        if not d:
            raise ParseError("when", v)
        return {"type": "once", "dates": [d.group(1)]}
    if low.startswith(("monatlich", "monthly")):
        return {"type": "monthly", "mode": "day", "day": _int("when", low, -1, 31), "every": 1,
                "start": today.replace(day=1).isoformat()}
    if low.startswith(("jährlich", "jaehrlich", "yearly")):
        m = _MD.search(low)
        if not m:
            raise ParseError("when", v)
        return {"type": "yearly", "dates": [f"{m.group(1)}-{m.group(2)}"]}
    if low.startswith(("alle", "every")):
        n = _int("when", low, 1, 365)
        unit = "weeks" if ("woche" in low or "week" in low) else "months" if ("monat" in low or "month" in low) else "days"
        return {"type": "interval", "every": n, "unit": unit, "start": d.group(1) if d else today.isoformat()}
    raise ParseError("when", v)


def format_chore(chore: dict[str, Any], persons: dict[str, Any], lang: str = "de") -> str:
    en = lang == "en"
    when, who, span, days_ = ("When", "Who", "Open", "days") if en else ("Wann", "Wer", "Dauer", "Tage")
    out: list[str] = []
    sched = chore.get("schedule")
    if sched:
        t = sched.get("type")
        if t == "interval":
            unit = str(sched.get("unit"))
            unit = unit if unit in ("days", "weeks", "months") else "days"
            if en:
                out.append(f"When: every {sched.get('every')} {unit} from {sched.get('start')}")
            else:
                unit = {"days": "Tage", "weeks": "Wochen", "months": "Monate"}[unit]
                out.append(f"Wann: alle {sched.get('every')} {unit} ab {sched.get('start')}")
        elif t == "monthly" and sched.get("mode") != "weekday":
            out.append(f"{when}: {'monthly' if en else 'monatlich'} {sched.get('day')}")
        elif t == "once":
            out.append(f"{when}: {'once' if en else 'einmalig'} " + ", ".join(sched.get("dates") or []))
        elif t == "yearly":
            out.append(f"{when}: {'yearly' if en else 'jährlich'} " + ", ".join(sched.get("dates") or []))
        else:
            out.append(f"{when}: ({t})")
        out.append(f"{who}: " + _names(chore.get("persons") or [], persons))
        if chore.get("rotate"):
            out.append("Rotate: yes" if en else "Abwechselnd: ja")
        if int(chore.get("window") or 1) > 1:
            out.append(f"{span}: {chore['window']} {days_}")
    else:
        groups: dict[tuple[Any, ...], list[str]] = {}
        for pid, ds in (chore.get("assign") or {}).items():
            if not ds:
                continue
            rules = {(r.get("every", 1), r.get("window", 1)) for r in ds.values()}
            key = (tuple(sorted(int(d) for d in ds)), *(sorted(rules)[0] if len(rules) == 1 else (1, 1)))
            groups.setdefault(key, []).append(pid)
        if len(groups) == 1:
            (ds, every, window), pids = next(iter(groups.items()))
            out += [f"{who}: {_names(pids, persons)}", f"{'Days' if en else 'Tage'}: {day_text(ds, lang)}"]
            if every > 1:
                out.append(f"Every: {every} weeks" if en else f"Alle: {every} Wochen")
            if window > 1:
                out.append(f"{span}: {window} {days_}")
        else:
            for (ds, every, _window), pids in groups.items():
                for pid in pids:
                    rest = (f" (every {every} weeks)" if en else f" (alle {every} Wochen)") if every > 1 else ""
                    out.append(f"{_names([pid], persons)}: {day_text(ds, lang)}{rest}")
    if chore.get("points") is not None:
        out.append(f"{'Points' if en else 'Punkte'}: {chore['points']}")
    return "\n".join(out)


# --------------------------------------------------------------------------------------------- to-dos


def parse_todo(title: str, description: str | None, persons: dict[str, Any], match: Any) -> tuple[list[str], str, str | None]:
    """(person ids, title, size). 'Wer:' in the description wins; else a name in the title assigns it (match)."""
    kv = lines(description)
    size = None
    if "size" in kv:
        s = kv["size"].strip().lower()
        if s in ("keine", "none", "0", "-"):
            size = "none"
        elif s in _SIZES:
            size = _SIZES[s]
        else:
            raise ParseError("size", kv["size"])
    if "who" in kv:
        pids, clean = persons_by_name(kv["who"], persons), validate.text(title, 80)
    else:
        pids, clean, sz = match(title, persons)
        size = size or sz
    if not pids:
        raise ParseError("who", kv.get("who", title))
    if not clean:
        raise ParseError("title", title)
    return pids, clean, size


def format_todo(todo: dict[str, Any], persons: dict[str, Any], lang: str = "de") -> str:
    en = lang == "en"
    out = [f"{'Who' if en else 'Wer'}: {_names([todo.get('person_id')], persons)}"]
    size = todo.get("size")
    if size in SIZE_DE:
        out.append(f"{'Size' if en else 'Grösse'}: {(SIZE_EN if en else SIZE_DE)[size]}")
    elif size == "none":
        out.append("Size: none" if en else "Grösse: keine")
    return "\n".join(out)
