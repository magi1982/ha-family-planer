"""Tierchen part 3: garden homes, family wish tree, daily pet wish, shop and decorations (pure Python, no HA).

State of one child (next to pets.py and trips.py):
    st["yard"] = {"places": {place: 0..3}, "deco": {item: [x, y]}, "cave": "YYYY-MM-DD", "warm": "YYYY-MM-DD",
                  "seen": [ledger refs], "day": "YYYY-MM-DD", "ch": chores today, "care": care taps today,
                  "wish": {"day", "pet", "what", "done"}}
Family state: data["wishtree"] = {"bank": drops of past days, "stage": 0..10, "fruit": [months], "active": [months],
                                  "kids": {pid: {"got": [stages], "fruit": [months]}}}

The server checks everything itself; the browser only sends what the child wants to do.
"""
from __future__ import annotations

import random
import sys
from datetime import date
from typing import Any

try:
    from . import pets as _p
except ImportError:  # tests load the pure modules on their own
    _p = sys.modules["fp_pets"]

PetError = _p.PetError

# ------------------------------------------------------------------ homes ("Lieblingsplätze")
PLACES = ("teich", "kletter", "stein", "wiese", "hoehle")
PLACE_MAT = {"teich": "sand", "kletter": "holz", "stein": "steine", "wiese": "moos", "hoehle": "steine"}
COST = (4, 8, 15)                       # material for stage 1 / 2 / 3
HELP_FULL = 0.17                        # a fully built pond (thirst) or meadow (hunger) saves this much
HELP_MAX = 0.30                         # all helps together (homes + Glühwürmchen-Glas) never more than this
CAVE_STONE = 0.10                       # per stage: chance of 1 stone in the morning (only while there is something to build)
WARM = 2                                # per stage of the sun stone: eggs get this much warmth (growth) per day

SWIMMERS = frozenset(("ente", "otter", "pinguin", "frosch", "axolotl", "robbe", "biber", "flamingo", "nessie"))
FLIERS = frozenset(("eule", "papagei", "biene", "kaefer", "falter", "fledermaus", "kolibri", "pegasus", "phoenix", "greif",
                    "wolpi"))
CLIMBERS = frozenset(("katze", "waschbaer", "eichhorn", "koala", "faultier", "chamae", "kitsune", "yeti"))
CAVE = frozenset(("drache", *_p.FABEL))


def _home_of(kind: str) -> str:
    if kind in CAVE:
        return "hoehle"
    if kind in SWIMMERS:
        return "teich"
    if kind in FLIERS or kind in CLIMBERS:
        return "kletter"
    return "wiese"


# who lives where: exactly 1 place per kind (eggs and babies live at the sun stone, see residents())
HOME = {k: _home_of(k) for k in _p.KINDS}


def _yard(st: dict[str, Any]) -> dict[str, Any]:
    y: dict[str, Any] = st.setdefault("yard", {})
    y.setdefault("places", {})
    for p in PLACES:
        y["places"].setdefault(p, 0)
    y.setdefault("deco", {})
    y.setdefault("seen", [])
    return y


def build(st: dict[str, Any], place: str) -> int:
    """Build the next stage of a home with material from the backpack."""
    y = _yard(st)
    if place not in PLACES:
        raise PetError("bad_place")
    s = int(y["places"][place])
    if s >= len(COST):
        raise PetError("built")
    mat, need = PLACE_MAT[place], COST[s]
    if st["inv"].get(mat, 0) < need:
        raise PetError("no_material")
    st["inv"][mat] -= need
    if not st["inv"][mat]:
        del st["inv"][mat]
    y["places"][place] = s + 1
    return s + 1


def residents(st: dict[str, Any]) -> dict[str, list[str]]:
    """Garden pets at their home: a home with stage s has room for s pets; who is in the garden longest stays.

    Eggs and babies are at the sun stone (no limit, eggs do not count to the 8). Pets on a trip keep their place."""
    y = _yard(st)
    out: dict[str, list[str]] = {p: [] for p in PLACES}
    eggs = [k for k, p in st["pets"].items() if p["step"] <= 1]
    out["stein"] = eggs[:]
    for k in _p.home(st):
        pet = st["pets"].get(k)
        if not pet or pet["step"] <= 1:
            continue
        h = HOME.get(pet["kind"], "wiese")
        if len(out[h]) < y["places"][h]:
            out[h].append(k)
    return out


def helps(st: dict[str, Any]) -> dict[str, float]:
    """Share of hunger / thirst saved by the homes (grows with the built stages)."""
    pl = _yard(st)["places"]
    return {"hunger": round(HELP_FULL * pl["wiese"] / 3, 4), "durst": round(HELP_FULL * pl["teich"] / 3, 4)}


def _something_to_build(y: dict[str, Any]) -> bool:
    return any(v < len(COST) for v in y["places"].values())


def daily(st: dict[str, Any], today: date, rng: random.Random, speed: str = "normal") -> dict[str, Any]:
    """Once a day: the cave may give a stone, the sun stone warms the eggs. Nothing while pets are off."""
    y = _yard(st)
    res: dict[str, Any] = {}
    iso = today.isoformat()
    if not st["on"]:
        y["cave"] = y["warm"] = iso
        return res
    if y.get("cave") != iso:
        y["cave"] = iso
        s = y["places"]["hoehle"]
        if s and _something_to_build(y) and rng.random() < CAVE_STONE * s and _p.add_item(st, "steine"):
            res["stone"] = True
    if y.get("warm") != iso:
        last = y.get("warm")
        y["warm"] = iso
        s = y["places"]["stein"]
        try:
            days = min(_p.GARDEN_MAX_DAYS, (today - date.fromisoformat(last)).days) if last else 0
        except ValueError:
            days = 0
        if s and days > 0:
            for pet in st["pets"].values():
                need = _p.next_need(pet, speed)
                if pet["step"] == 0 and need is not None and pet["g"] < need:
                    pet["g"] = min(need, pet["g"] + WARM * s * days)
    return res


# ------------------------------------------------------------------ the family wish tree
STAGES = 10
STAGE_DAYS = (3, 7, 12, 18, 25, 33, 42, 52, 63, 75)    # days of a "normal" child (simulation: ~10 drops a day)
DROPS_PER_DAY = 10
CHORE_DROPS, CHORE_MAX = 2, 10
CARE_MAX = 4
WISH_DROPS = 2
GIFTS: dict[int, tuple[tuple[str, int], ...]] = {
    2: (("happy", 3),), 4: (("vogelhaus", 1),), 6: (("kompass", 1), ("fernglas", 1)), 8: (("haengematte", 1),),
    10: (("traumkristall", 1),)}
GOLD_FRUIT = 50                         # ⭐ per child and month after stage 10 (only when the family was active)


def tree_state(data: dict[str, Any]) -> dict[str, Any]:
    t: dict[str, Any] = data.setdefault("wishtree", {})
    t.setdefault("bank", 0)
    t.setdefault("stage", 0)
    t.setdefault("fruit", [])
    t.setdefault("active", [])
    t.setdefault("kids", {})
    return t


def _today_drops(y: dict[str, Any]) -> int:
    ch = int(y.get("ch", 0))
    if not ch:
        return 0      # care drops and the wish count only on days with at least 1 chore
    w = y.get("wish") or {}
    wish = WISH_DROPS if w.get("done") and w.get("day") == y.get("day") else 0
    return min(CHORE_MAX, CHORE_DROPS * ch) + min(CARE_MAX, int(y.get("care", 0))) + wish


def _roll(t: dict[str, Any], y: dict[str, Any], today: date) -> None:
    """A new day: yesterday's drops go to the family bank."""
    iso = today.isoformat()
    if y.get("day") != iso:
        if y.get("day"):
            t["bank"] += _today_drops(y)
        y["day"], y["ch"], y["care"] = iso, 0, 0


def count_chores(t: dict[str, Any], st: dict[str, Any], entries: list[dict[str, Any]], today: date) -> int:
    """New chores of today (each ref once) give drops; returns how many were new."""
    y = _yard(st)
    _roll(t, y, today)
    seen = set(y["seen"])
    n = 0
    for e in entries:
        ref = e.get("ref") or ""
        if (not ref or ref in seen or e.get("pts", 0) <= 0 or e.get("kind") not in ("chore", "fair", "todo", "sonder")
                or str(e.get("ts", ""))[:10] != today.isoformat()):
            continue
        seen.add(ref)
        y["seen"].append(ref)
        n += 1
    y["seen"] = y["seen"][-200:]
    if n:
        y["ch"] = int(y.get("ch", 0)) + n
        month = today.isoformat()[:7]
        if month not in t["active"]:
            t["active"] = (t["active"] + [month])[-24:]
    return n


def care_tap(t: dict[str, Any], st: dict[str, Any], today: date) -> None:
    y = _yard(st)
    _roll(t, y, today)
    y["care"] = min(CARE_MAX, int(y.get("care", 0)) + 1)


def tree_drops(t: dict[str, Any], kids: dict[str, dict[str, Any]], today: date) -> int:
    total = int(t["bank"])
    for st in kids.values():
        y = _yard(st)
        _roll(t, y, today)
        total += _today_drops(y)
    return total


def target(stage: int, n_kids: int) -> int:
    return STAGE_DAYS[stage - 1] * DROPS_PER_DAY * max(1, n_kids)


def tree_sync(t: dict[str, Any], kids: dict[str, dict[str, Any]], today: date) -> int:
    """Kids = the states of all children with pets switched on. The stage never goes down."""
    drops = tree_drops(t, kids, today)
    for pid in kids:   # a child who joins later gets no golden fruits of the months before
        t["kids"].setdefault(pid, {"got": [], "fruit": list(t["fruit"])})
    n = len(kids)
    s = int(t["stage"])
    while s < STAGES and drops >= target(s + 1, n):
        s += 1
    t["stage"] = s
    month = today.isoformat()[:7]
    if s >= STAGES and month not in t["fruit"] and month in t["active"]:
        t["fruit"] = (t["fruit"] + [month])[-24:]
    return drops


def claim(t: dict[str, Any], st: dict[str, Any], pid: str) -> dict[str, Any]:
    """The child picks up the presents of all reached stages (once each) and the golden fruits."""
    k = t["kids"].setdefault(pid, {"got": [], "fruit": []})
    got: list[str] = []
    pts = 0
    full = False
    for stage, items in GIFTS.items():
        if stage <= t["stage"] and stage not in k["got"]:
            mine = []
            for item, n in items:
                if item in DECO:
                    if not st["inv"].get(item) and item not in _yard(st)["deco"]:
                        st["inv"][item] = 1
                        mine.append(item)
                elif _p.add_item(st, item, n):
                    mine.append(item)
            if mine or all(i in DECO for i, _ in items):   # a full backpack keeps the present for later
                k["got"].append(stage)
            else:
                full = True
            got += mine
    for m in t["fruit"]:
        if m not in k["fruit"]:
            k["fruit"].append(m)
            pts += GOLD_FRUIT
    k["fruit"] = k["fruit"][-24:]
    if not got and not pts:
        raise PetError("bag_full" if full else "nothing_to_claim")
    st["pts"] += pts
    return {"items": got, "pts": pts}


def tree_view(t: dict[str, Any], kids: dict[str, dict[str, Any]], pid: str, today: date) -> dict[str, Any]:
    drops = tree_drops(t, kids, today)
    s = int(t["stage"])
    n = len(kids)
    k = t["kids"].get(pid, {"got": [], "fruit": []})
    nxt = target(s + 1, n) if s < STAGES else None
    prev = target(s, n) if s else 0
    mine = {p: _today_drops(_yard(x)) for p, x in kids.items()}
    return {"stage": s, "drops": drops, "next": nxt, "prev": prev, "today": mine,
            "open": [g for g in GIFTS if g <= s and g not in k["got"]],
            "fruit": len([m for m in t["fruit"] if m not in k["fruit"]]), "gifts": {g: [i for i, _ in v] for g, v in GIFTS.items()}}


# ------------------------------------------------------------------ the daily wish of one garden pet
WISHES = ("spielen", "essen", "trinken", "baden", "leckerli")


def _wish_of(item: str) -> str | None:
    if item in _p.TOYS or item in _p.REST:
        return "spielen"
    if item == "futter" or item.startswith("lf_"):
        return "essen"
    return {"wasser": "trinken", "seife": "baden", "keks": "leckerli"}.get(item)


def wish(st: dict[str, Any], today: date, rng: random.Random) -> dict[str, Any] | None:
    """Every day 1 pet in the garden has a wish (nothing bad happens if it is not met)."""
    y = _yard(st)
    w = y.get("wish") or {}
    iso = today.isoformat()
    if w.get("day") == iso and w.get("pet") in st["pets"]:
        return dict(w)
    pool = [k for k in _p.home(st) if st["pets"].get(k, {}).get("step", 0) > 0 and k not in _p.on_trip(st)]
    if not pool or not st["on"]:
        return None
    y["wish"] = {"day": iso, "pet": rng.choice(sorted(pool)), "what": rng.choice(WISHES), "done": False}
    return dict(y["wish"])


def wish_check(t: dict[str, Any], st: dict[str, Any], pet_id: str, item: str, today: date) -> bool:
    """After a care action: was it today's wish? Returns True once."""
    y = _yard(st)
    _roll(t, y, today)
    w = y.get("wish") or {}
    if w.get("day") != today.isoformat() or w.get("done") or w.get("pet") != pet_id or _wish_of(item) != w.get("what"):
        return False
    w["done"] = True
    return True


# ------------------------------------------------------------------ decorations and the shop
# deco: price in ⭐, season (None = all year), material for the craft corner ("Bastel-Ecke")
DECO: dict[str, tuple[int, str | None, dict[str, int]]] = {
    "blumenbeet": (40, None, {"moos": 3, "sand": 1}), "gartenzwerg": (60, None, {"steine": 3, "holz": 2}),
    "windrad": (90, None, {"holz": 5, "sand": 2}), "sonnenschirm": (100, None, {"holz": 3, "sand": 4}),
    "lichterkette": (120, None, {"holz": 4, "steine": 3}), "pilzhaus": (150, None, {"holz": 6, "moos": 5}),
    "springbrunnen": (500, None, {"steine": 15, "sand": 10}),
    "tulpen": (150, "fruehling", {"moos": 6, "sand": 3}), "vogeltraenke": (180, "fruehling", {"steine": 7, "sand": 3}),
    "osterhase": (200, "fruehling", {"moos": 6, "holz": 4}), "schmetterlingshaus": (220, "fruehling", {"holz": 8, "moos": 3}),
    "bluetenbogen": (250, "fruehling", {"holz": 8, "moos": 5}), "blumentor": (300, "fruehling", {"holz": 10, "moos": 6}),
    "liegestuhl": (150, "sommer", {"holz": 6, "sand": 3}), "sandburg": (160, "sommer", {"sand": 10}),
    "planschbecken": (200, "sommer", {"sand": 6, "steine": 5}), "palmenbar": (250, "sommer", {"holz": 8, "sand": 6}),
    "leuchtturm": (280, "sommer", {"steine": 10, "holz": 4}), "glacewagen": (300, "sommer", {"holz": 10, "steine": 5}),
    "laubhaufen": (150, "herbst", {"moos": 5, "holz": 3}), "drachen": (150, "herbst", {"holz": 5, "moos": 2}),
    "kuerbisturm": (160, "herbst", {"moos": 4, "holz": 4}), "apfelkiste": (180, "herbst", {"holz": 8}),
    "vogelscheuche": (220, "herbst", {"holz": 7, "moos": 4}), "laternenbaum": (280, "herbst", {"holz": 9, "steine": 4}),
    "schneemann": (150, "winter", {"sand": 4, "steine": 4}), "schlitten": (160, "winter", {"holz": 8}),
    "sternlaterne": (200, "winter", {"holz": 5, "steine": 4}), "eistor": (220, "winter", {"steine": 8, "sand": 4}),
    "iglu": (280, "winter", {"steine": 10, "sand": 6}), "rentier": (300, "winter", {"holz": 10, "moos": 4}),
    # presents of the wish tree (not in the shop)
    "vogelhaus": (0, "gift", {}), "haengematte": (0, "gift", {}),
}
TOY_PRICES = {"ball": 60, "wolle": 60, "blasen": 60, "buerste": 60, "kissen": 60, "laterne": 60,
              "frisbee": 60, "trampolin": 180, "rutschbahn": 250}
TRIP_PRICES = {"kompass": 30, "fernglas": 50, "schatzkarte": 300}
CARE_PRICES = {"keks": 10, "seife": 10, "energy": 15, "happy": 40}
PRICE_LEVELS = {"low": 0.75, "normal": 1.0, "high": 1.5}
OFFER_OFF = 0.8                         # an all-year thing as offer of the week: 20 % off

# where deco may stand: the green garden (scene 1000 x 520), not on beds, pond, trees, homes or the path
GROUND = (20, 268, 980, 505)
# the drawn things of plan A (frontend_src/pets/garden_art.js): path, climbing tree, cave, bunny hill, pond + jetty,
# sun stone, fenced beds, hill with the wish tree and the bench
ZONES = (
    ("weg", 458, 238, 548, 520), ("kletter", 95, 238, 292, 352), ("hoehle", 278, 228, 402, 302),
    ("wiese", 130, 286, 302, 352), ("teich", 58, 402, 392, 496), ("stein", 338, 438, 432, 508),
    ("beete", 628, 384, 988, 515), ("baum", 718, 288, 992, 372),
)


def season_of(d: date, south: bool = False) -> str:
    m = (d.month + 5) % 12 + 1 if south else d.month
    return "fruehling" if 3 <= m <= 5 else "sommer" if 6 <= m <= 8 else "herbst" if 9 <= m <= 11 else "winter"


def _price(base: int, level: str) -> int:
    return max(5, round(base * PRICE_LEVELS.get(level, 1.0) / 5.0) * 5)


def _owned(st: dict[str, Any], item: str) -> bool:
    return st["inv"].get(item, 0) > 0 or item in _yard(st)["deco"]


def offer(st: dict[str, Any], today: date, level: str = "normal", south: bool = False) -> dict[str, Any] | None:
    """The offer of the week: a new season deco (only buyable while offered); else an all-year thing 20 % off."""
    year, week, wd = today.isocalendar()
    left = 7 - wd + 1
    sea = season_of(today, south)
    items = [k for k, v in DECO.items() if v[1] == sea]
    for i in range(len(items)):
        k = items[(week + i) % len(items)]
        if not _owned(st, k):
            return {"item": k, "price": _price(DECO[k][0], level), "days": left, "season": True}
    rest = [k for k, v in DECO.items() if v[1] is None and not _owned(st, k)]
    rest += [k for k in TOY_PRICES if not _owned(st, k)]
    if not rest:
        return None
    k = rest[(year * 53 + week) % len(rest)]
    base = DECO[k][0] if k in DECO else TOY_PRICES[k]
    return {"item": k, "price": _price(int(base * OFFER_OFF), level), "days": left, "season": False}


def catalogue(st: dict[str, Any], today: date, level: str = "normal", south: bool = False) -> dict[str, Any]:
    """What the shop shows now (things the child has are left out)."""
    off = offer(st, today, level, south)
    deco = {k: {"price": _price(v[0], level), "mat": dict(v[2])} for k, v in DECO.items()
            if v[1] is None and not _owned(st, k)}
    if off and off["item"] in DECO:
        off = {**off, "mat": dict(DECO[off["item"]][2])}
    toys = {k: _price(v, level) for k, v in TOY_PRICES.items() if not _owned(st, k)}
    trip = {k: _price(v, level) for k, v in TRIP_PRICES.items()
            if st["inv"].get(k, 0) < _p.CAPS.get(k, 1)}
    care = {k: _price(v, level) for k, v in CARE_PRICES.items()}
    return {"offer": off, "deco": deco, "toys": toys, "trip": trip, "care": care}


def price_of(st: dict[str, Any], item: str, today: date, level: str = "normal", south: bool = False) -> int:
    off = offer(st, today, level, south)
    if off and off["item"] == item:
        return int(off["price"])
    if item in DECO and DECO[item][1] is None:
        return _price(DECO[item][0], level)
    for table in (TOY_PRICES, TRIP_PRICES, CARE_PRICES):
        if item in table:
            return _price(table[item], level)
    raise PetError("not_for_sale")


def buy(st: dict[str, Any], item: str, today: date, level: str = "normal", craft: bool = False,
        south: bool = False) -> dict[str, Any]:
    """Buy with ⭐ or – deco only – craft with material. Prices come from the catalogue on the server."""
    if not isinstance(item, str):
        raise PetError("not_for_sale")
    if item in DECO or item in TOY_PRICES:
        if _owned(st, item):
            raise PetError("have_it")
    elif (item in TRIP_PRICES or item in CARE_PRICES) and st["inv"].get(item, 0) >= _p.CAPS.get(item, 1):
        raise PetError("have_it")
    if craft:
        off = offer(st, today, level, south)
        if item not in DECO or not (DECO[item][1] is None or (off and off["item"] == item)):
            raise PetError("not_for_sale")
        mats = DECO[item][2]
        if any(st["inv"].get(m, 0) < n for m, n in mats.items()):
            raise PetError("no_material")
        for m, n in mats.items():
            st["inv"][m] -= n
            if not st["inv"][m]:
                del st["inv"][m]
        st["inv"][item] = 1
        place_auto(st, item)
        return {"item": item, "pts": st["pts"]}
    price = price_of(st, item, today, level, south)
    if st["pts"] < price:
        raise PetError("no_points")
    if item in DECO:
        st["pts"] -= price
        st["inv"][item] = 1
        place_auto(st, item)
    elif not _p.add_item(st, item):
        raise PetError("have_it")
    else:
        st["pts"] -= price
    return {"item": item, "pts": st["pts"]}


def _inside(x: float, y: float) -> bool:
    gx0, gy0, gx1, gy1 = GROUND
    if not (gx0 <= x <= gx1 and gy0 <= y <= gy1):
        return False
    return not any(x0 <= x <= x1 and y0 <= y <= y1 for _, x0, y0, x1, y1 in ZONES)


def _free_rects(cell: int = 10, radius: int = 25) -> tuple[tuple[int, int, int, int], ...]:
    """The green garden where decorations may stand, as rectangles. Strips narrower than 2 x radius are left out
    (an "opening": shrink the free cells by the radius, then grow them back)."""
    gx0, gy0, gx1, gy1 = GROUND
    xs = list(range(gx0 + cell // 2, gx1, cell))
    ys = list(range(gy0 + cell // 2, gy1, cell))
    w, h, k = len(xs), len(ys), radius // cell
    disc = [(a, b) for a in range(-k, k + 1) for b in range(-k, k + 1) if a * a + b * b <= k * k]
    ok = [[_inside(x, y) for x in xs] for y in ys]

    def cell_ok(grid: list[list[bool]], i: int, j: int) -> bool:
        return 0 <= j < h and 0 <= i < w and grid[j][i]

    core = [[all(cell_ok(ok, i + a, j + b) for a, b in disc) for i in range(w)] for j in range(h)]
    keep = [[ok[j][i] and any(cell_ok(core, i + a, j + b) for a, b in disc) for i in range(w)] for j in range(h)]
    rects: list[list[int]] = []
    for j, y in enumerate(ys):
        i = 0
        while i < w:
            if not keep[j][i]:
                i += 1
                continue
            start = i
            while i < w and keep[j][i]:
                i += 1
            row = [xs[start] - cell // 2, y - cell // 2, xs[i - 1] + cell // 2, y + cell // 2]
            above = next((r for r in rects if r[0] == row[0] and r[2] == row[2] and r[3] == row[1]), None)
            if above:
                above[3] = row[3]
            else:
                rects.append(row)
    return tuple((max(r[0], gx0), max(r[1], gy0), min(r[2], gx1), min(r[3], gy1)) for r in rects)


FREE = _free_rects()


def _free(x: float, y: float) -> bool:
    return any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in FREE)


SPOTS = tuple(xy for xy in ((590, 340), (600, 470), (380, 385), (110, 385), (660, 340), (590, 410), (240, 385), (440, 420),
                            (60, 375), (350, 330), (575, 450), (700, 365)) if _free(*xy))


def place_auto(st: dict[str, Any], item: str) -> list[int]:
    deco = _yard(st)["deco"]
    taken = {tuple(v) for v in deco.values()}
    spot = next((s for s in SPOTS if s not in taken), SPOTS[0])
    deco[item] = [int(spot[0]), int(spot[1])]
    if st["inv"].get(item):
        del st["inv"][item]
    return list(deco[item])


def place(st: dict[str, Any], item: str, x: Any, y: Any) -> list[int]:
    """Put an owned deco on the green garden (or move it). Not on beds, pond, trees, homes or the path."""
    deco = _yard(st)["deco"]
    if item not in DECO or not (st["inv"].get(item) or item in deco):
        raise PetError("no_item")
    try:
        fx, fy = float(x), float(y)
    except (TypeError, ValueError):
        raise PetError("bad_spot") from None
    if not _free(fx, fy):
        raise PetError("bad_spot")
    deco[item] = [int(fx), int(fy)]
    if st["inv"].get(item):
        del st["inv"][item]
    return list(deco[item])


def store(st: dict[str, Any], item: str) -> None:
    """Take a deco out of the garden into the backpack."""
    deco = _yard(st)["deco"]
    if item not in deco:
        raise PetError("no_item")
    del deco[item]
    st["inv"][item] = 1


def view(st: dict[str, Any], today: date, level: str = "normal", south: bool = False) -> dict[str, Any]:
    y = _yard(st)
    return {"places": dict(y["places"]), "place_mat": dict(PLACE_MAT), "cost": list(COST), "residents": residents(st),
            "helps": helps(st), "deco": {k: list(v) for k, v in y["deco"].items()}, "zones": [list(z) for z in ZONES],
            "ground": list(GROUND), "free": [list(r) for r in FREE], "wish": y.get("wish") if (y.get("wish") or {}).get("day") == today.isoformat() else None,
            "shop": catalogue(st, today, level, south), "sea": season_of(today, south)}
