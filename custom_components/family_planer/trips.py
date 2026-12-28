"""Tierchen part 2 (0.27.0): trips, souvenirs, material, rucksack things, favourite food and plants.

Pure logic (no Home Assistant imports, unit-testable). Works on the same per-person state as pets.py and adds:

    "trips":   [TRIP]                   # away, back (not collected yet) and collected ones (kept 2 months)
    "trip_day": "YYYY-MM-DD"            # day of the last new trip (max 1 per day)
    "souv":    {souvenir id: count}     # the album (count > 1 = duplicates)
    "plants":  {kind: {"g": days grown, "ripe": bool, "n": harvests}}
    "fx":      {effect: "YYYY-MM-DD" end day or a number}   # krone, glanz, boot, party, honig, nacht, edel, fest
    "seen":    {"YYYY-MM-DD": ...}      # not used by the server

    TRIP = {"id", "pet", "place", "days", "start", "back" (ISO dates), "kompass", "fernglas", "edel",
            "finds": [{"t": "souv"|"mat"|"item"|"pts"|"egg", "id": str, "n": int, "new": bool, "r": rarity}] | None,
            "grow": int, "seed": int, "done": "YYYY-MM-DD" | ""}

The browser only sends the intent; every rule, price and amount is checked here.
"""
from __future__ import annotations

from typing import cast, Any

import random
from datetime import date, datetime, timedelta

try:
    from . import pets as _p
except ImportError:  # loaded as a single file by the unit tests
    import sys

    _p = sys.modules["fp_pets"]

PetError = _p.PetError

# ------------------------------------------------------------------ catalogue
PLACES = ("wald", "see", "berge", "strand", "hoehle")
# rarity: 1 oft, 2 selten, 3 sehr selten
SOUVENIRS: dict[str, tuple[str, int]] = {
    "tannzapfen": ("wald", 1), "fliegenpilz": ("wald", 1), "buntes_blatt": ("wald", 1), "spechtfeder": ("wald", 2),
    "hirschkaefer": ("wald", 3),
    "kiesel": ("see", 1), "teichmuschel": ("see", 1), "schilffloete": ("see", 1), "libellenfluegel": ("see", 2),
    "goldfischschuppe": ("see", 3),
    "gipfelstein": ("berge", 1), "alpenrose": ("berge", 1), "adlerfeder": ("berge", 1), "kuhglocke": ("berge", 2),
    "steinbockhorn": ("berge", 3),
    "muschel": ("strand", 1), "seestern": ("strand", 1), "schneckenhaus": ("strand", 1), "seeglas": ("strand", 2),
    "bernstein": ("strand", 3),
    "tropfstein": ("hoehle", 1), "leuchtpilz": ("hoehle", 1), "urzeitzahn": ("hoehle", 2), "fossil": ("hoehle", 3),
    "dracheneischale": ("hoehle", 3),
}
# 2 per season (album page "Jahreszeiten"); they count for no badge
SEASON_SOUVENIRS = {"fruehling": ("kirschbluete", "marienkaefer"), "sommer": ("sonnenhut", "gluehwuermchen"),
                    "herbst": ("kastanie", "drachenschnur"), "winter": ("eiszapfen", "schneekugel")}
SEASON_OF = {s: k for k, v in SEASON_SOUVENIRS.items() for s in v}
ALL_SOUVENIRS = (*SOUVENIRS, *SEASON_OF)
FINDER = {1: 10, 2: 30, 3: 80}          # stars for the first real find
SELL_SOUV = {1: 1, 2: 5, 3: 15}         # stars for a duplicate
SELL_OTHER = 2                          # seeds and material
TRADE_NEED = 3                          # duplicates of one place for 1 missing souvenir
RARITY_W = (70, 25, 5)
FINDS = {1: 2, 2: 3, 7: 8}
GROWTH = {1: 10, 2: 20, 7: 60}
MAX_AWAY = 3
NEST_CHANCE = 0.05
PEARL = {"see": ("perle", 200), "berge": ("goldnugget", 100)}
PEARL_CHANCE = 0.01
MAP_CHANCE = 0.04
SHARE_SOUV, SHARE_MAT = 0.35, 0.40      # the rest are rucksack things
SEASON_SHARE = 0.10
MATERIAL_OF = {"wald": ("holz", "moos"), "see": ("sand", "steine"), "berge": ("steine",), "strand": ("sand",),
               "hoehle": ("steine",)}
THINGS_OF = {
    "wald": ("s_walderdbeere", "s_kuerbis", "kleeblatt", "kitzelfeder", "honigwabe"),
    "see": ("s_seerose", "flaschenpost", "gluehglas", "kitzelfeder"),
    "berge": ("s_edelweiss", "s_sonnenblume", "bergkristall", "kleeblatt"),
    "strand": ("s_ananas", "flaschenpost", "kitzelfeder"),
    "hoehle": ("s_kristall", "drachenschuppe", "bergkristall", "gluehglas"),
}
# where a kind of pet feels at home: one thing more on a trip there
HOME_PLACE: dict[str, str] = {}
for _place, _kinds in {
    "wald": ("fuchs", "igel", "waschbaer", "eichhorn", "reh", "eule", "kitsune", "hase", "kaefer"),
    "see": ("otter", "frosch", "axolotl", "ente", "biber", "flamingo", "nessie", "robbe"),
    "berge": ("pony", "pegasus", "greif", "yeti", "hund", "panda", "koala", "faultier"),
    "strand": ("pinguin", "papagei", "eidechse", "chamae", "biene", "falter", "kolibri", "katze", "hamster", "maus"),
    "hoehle": ("drache", "phoenix", "fledermaus", "erdmann", "tiger", "wolpi", "einhorn"),
}.items():
    for _k in _kinds:
        HOME_PLACE.setdefault(_k, _place)

PRICES = {"kompass": 30, "fernglas": 50}
# things that trips.use() handles (everything else goes to pets.use)
USE_ITEMS = frozenset(("kleeblatt", "bergkristall", "drachenschuppe", "flaschenpost", "osterei", "kitzelfeder",
                       "honigwabe", "gluehglas", *("lf_" + f for f in _p.FAV_FOODS)))
PLANTS = {"sonnenblume": 4, "kuerbis": 5, "edelweiss": 7, "ananas": 5, "walderdbeere": 7, "kristall": 10, "seerose": 4}
REGROW = 0.55                           # a harvested plant is ripe again after this share of its time
BOAT_JOY = 30
FX_DAYS = {"krone": 3, "glanz": 3, "boot": 1, "party": 1, "honig": 2}
NIGHTS = 3                              # Glühwürmchen-Glas
KEEP_DAYS = 61                          # collected postcards stay about 2 months
FAV_GROW = 15
STEP_JUNG, STEP_GROSS = 2, 3


def season(d: date, south: bool = False) -> str:
    m = (d.month + 5) % 12 + 1 if south else d.month
    return "fruehling" if 3 <= m <= 5 else "sommer" if 6 <= m <= 8 else "herbst" if 9 <= m <= 11 else "winter"


def _st(st: dict[str, Any]) -> dict[str, Any]:
    st.setdefault("trips", [])
    st.setdefault("souv", {})
    st.setdefault("plants", {})
    st.setdefault("fx", {})
    return st


def badges(st: dict[str, Any]) -> list[str]:
    """Places with all 5 souvenirs."""
    have = _st(st)["souv"]
    return [pl for pl in PLACES if all(have.get(s) for s, (p, _) in SOUVENIRS.items() if p == pl)]


def away(st: dict[str, Any]) -> set[str]:
    """Pets on a trip right now (they keep their garden place and do not get hungry)."""
    _st(st)
    away_now: set[str] = _p.on_trip(st)
    return away_now


# ------------------------------------------------------------------ trips
def can_go(st: dict[str, Any], pet_id: str) -> str:
    """'' = the pet may go on a trip, otherwise the reason code."""
    pet = st["pets"].get(pet_id)
    if pet is None:
        return "no_pet"
    if pet["step"] < STEP_JUNG:
        return "too_young"
    if pet_id not in _p.home(st):
        return "not_home"
    if pet_id in away(st) or any(t["pet"] == pet_id and not t.get("done") for t in st["trips"]):
        return "busy"
    return ""


def suggest(st: dict[str, Any], today: date, rng: random.Random) -> list[str]:
    """The 3 pets that are home the longest (equal = random)."""
    last: dict[str, str] = {}
    for t in _st(st)["trips"]:
        last[t["pet"]] = max(last.get(t["pet"], ""), t.get("back", ""))
    ok = [k for k in _p.home(st) if not can_go(st, k)]
    rng.shuffle(ok)
    ok.sort(key=lambda k: last.get(k) or st["pets"][k].get("since", ""))
    return ok[:3]


def start(st: dict[str, Any], pet_id: str, place: str, days: int, today: date) -> dict[str, Any]:
    _st(st)
    if not st["on"]:
        raise PetError("off")
    if place not in PLACES or days not in FINDS:
        raise PetError("bad_trip")
    why = can_go(st, pet_id)
    if why:
        raise PetError(why)
    if days == 7 and st["pets"][pet_id]["step"] < STEP_GROSS:
        raise PetError("too_young")
    if place == "hoehle" and not st["inv"].get("schatzkarte"):
        raise PetError("no_map")
    if len(away(st)) >= MAX_AWAY:
        raise PetError("too_many")
    if st.get("trip_day") == today.isoformat():
        raise PetError("one_a_day")
    if st["inv"].get("futter", 0) < days or st["inv"].get("wasser", 0) < days:
        raise PetError("no_food")
    for it in ("futter", "wasser"):
        st["inv"][it] -= days
        _p._count_use(st, it, days, today)
    trip = {"id": _p.new_id(), "pet": pet_id, "place": place, "days": days, "start": today.isoformat(),
            "back": (today + timedelta(days=days)).isoformat(), "kompass": False, "fernglas": False,
            "edel": False, "finds": None, "grow": 0, "seed": random.SystemRandom().randrange(1 << 30), "done": ""}
    if days >= 2:
        for tool in ("kompass", "fernglas"):
            if st["inv"].get(tool):
                _p._take(st, tool)
                trip[tool] = True
    if st["fx"].pop("edel", None):
        trip["edel"] = True
    st["trips"].append(trip)
    st["trip_day"] = today.isoformat()
    return trip


def _roll_rarity(rng: random.Random, fernglas: bool) -> int:
    w = [RARITY_W[0], RARITY_W[1] * (2 if fernglas else 1), RARITY_W[2] * (2 if fernglas else 1)]
    return rng.choices((1, 2, 3), weights=w)[0]


def _souvenir(place: str, rar: int, rng: random.Random, today: date, south: bool = False) -> str:
    if rng.random() < SEASON_SHARE:
        return rng.choice(SEASON_SOUVENIRS[season(today, south)])
    pool = [s for s, (p, r) in SOUVENIRS.items() if p == place and r == rar]
    return rng.choice(pool)


def make_finds(st: dict[str, Any], trip: dict[str, Any], rng: random.Random, today: date,
               south: bool = False) -> list[dict[str, Any]]:
    """What the pet brings home – decided once on the server (balance: tests/test_trips.py)."""
    place, days = trip["place"], trip["days"]
    pet = st["pets"].get(trip["pet"]) or {}
    n = FINDS[days] + (HOME_PLACE.get(pet.get("kind") or "") == place) + bool(trip.get("kompass"))
    n += place in badges(st)
    out: list[dict[str, Any]] = []
    if trip.get("edel"):
        out.append({"t": "souv", "id": rng.choice([s for s, (p, r) in SOUVENIRS.items() if p == place and r >= 2]),
                    "n": 1})
        n -= 1
    for _ in range(max(0, n)):
        x = rng.random()
        if x < SHARE_SOUV:
            out.append({"t": "souv", "id": _souvenir(place, _roll_rarity(rng, trip.get("fernglas", False)), rng, today, south), "n": 1})
        elif x < SHARE_SOUV + SHARE_MAT:
            out.append({"t": "mat", "id": rng.choice(MATERIAL_OF[place]), "n": 1})
        else:
            y = rng.random()
            if place in PEARL and y < PEARL_CHANCE:
                out.append({"t": "pts", "id": PEARL[place][0], "n": PEARL[place][1]})
            elif y < PEARL_CHANCE + MAP_CHANCE and not st["inv"].get("schatzkarte") \
                    and not any(f["id"] == "schatzkarte" for f in out):
                out.append({"t": "item", "id": "schatzkarte", "n": 1})
            elif season(today) == "fruehling" and y > 0.9:
                out.append({"t": "item", "id": "osterei", "n": 1})
            else:
                out.append({"t": "item", "id": rng.choice(THINGS_OF[place]), "n": 1})
    if days == 7 and rng.random() < NEST_CHANCE:
        out.append({"t": "egg", "id": "nest", "n": 1})
    return out


def sync(st: dict[str, Any], today: date, rng: random.Random, speed: str = "normal",
         south: bool = False) -> list[str]:
    """Trips that are back get their finds (once); old collected postcards go. Returns ids of trips that came back."""
    _st(st)
    back = []
    if st["on"]:
        for t in st["trips"]:
            if t.get("finds") is None and t["back"] <= today.isoformat():
                t["finds"] = make_finds(st, t, rng, today, south)
                pet = st["pets"].get(t["pet"])
                need = _p.next_need(pet, speed) if pet else None
                t["grow"] = max(0, min(GROWTH[t["days"]], need - pet["g"])) if pet and need is not None else 0
                if pet:
                    pet["g"] += t["grow"]
                back.append(t["id"])
    keep = (today - timedelta(days=KEEP_DAYS)).isoformat()
    st["trips"] = [t for t in st["trips"] if not t.get("done") or t["done"] >= keep]
    return back


def collect(st: dict[str, Any], trip_id: str, today: date) -> dict[str, Any]:
    """'Alles einsammeln': everything goes into the rucksack / album, once. Returns what was new."""
    _st(st)
    t = next((x for x in st["trips"] if x["id"] == trip_id), None)
    if t is None:
        raise PetError("no_trip")
    if t.get("finds") is None:
        raise PetError("not_back")
    if t.get("done"):
        raise PetError("collected")
    pts = 0
    for f in t["finds"]:
        if f["t"] == "souv":
            first = not st["souv"].get(f["id"])
            st["souv"][f["id"]] = st["souv"].get(f["id"], 0) + 1
            if first:
                rar = SOUVENIRS.get(f["id"], ("", 2))[1]
                f["new"] = True
                f["pay"] = FINDER[rar]
                pts += FINDER[rar]
        elif f["t"] in ("mat", "item"):
            f["got"] = _p.add_item(st, f["id"], f["n"])
        elif f["t"] == "pts":
            pts += f["n"]
        elif f["t"] == "egg":
            if not any(p["step"] == 0 for p in st["pets"].values()):
                eid = _p.new_id()
                st["pets"][eid] = _p.new_egg(datetime.combine(today, datetime.min.time()))
                f["got"] = eid
            else:
                f["got"] = _p.add_item(st, "wachs_l")
    st["pts"] += pts
    t["done"] = today.isoformat()
    return {"pts": pts, "finds": t["finds"], "badges": badges(st)}


# ------------------------------------------------------------------ album: trade and sell
def trade(st: dict[str, Any], place: str, want: str) -> dict[str, Any]:
    """3 duplicates of one place → 1 missing souvenir of that place of the child's choice (not sehr selten)."""
    _st(st)
    if place not in PLACES or SOUVENIRS.get(want, ("", 0))[0] != place:
        raise PetError("bad_trade")
    if SOUVENIRS[want][1] >= 3 or st["souv"].get(want):
        raise PetError("bad_trade")
    dup = [s for s, (p, _) in SOUVENIRS.items() if p == place for _ in range(max(0, st["souv"].get(s, 0) - 1))]
    if len(dup) < TRADE_NEED:
        raise PetError("no_dupes")
    dup.sort(key=lambda s: SOUVENIRS[s][1])  # give away the common ones first
    for s in dup[:TRADE_NEED]:
        st["souv"][s] -= 1
    st["souv"][want] = 1
    return {"got": want, "badges": badges(st)}


def sell(st: dict[str, Any], thing: str) -> int:
    """Sell 1 duplicate souvenir (1/5/15 ⭐) or 1 seed / material (2 ⭐). The last of a souvenir is never sold."""
    _st(st)
    if thing in st["souv"] or thing in ALL_SOUVENIRS:
        if st["souv"].get(thing, 0) < 2:
            raise PetError("no_dupes")
        st["souv"][thing] -= 1
        price = SELL_SOUV[SOUVENIRS.get(thing, ("", 2))[1]]
    elif thing in _p.MATERIALS or thing in _p.SEEDS.values():
        _p._take(st, thing)
        price = SELL_OTHER
    else:
        raise PetError("not_sellable")
    st["pts"] += price
    return price


def buy(st: dict[str, Any], thing: str) -> int:
    if thing not in PRICES:
        raise PetError("not_for_sale")
    if st["inv"].get(thing, 0) >= _p.CAPS[thing]:
        raise PetError("have_it")
    if st["pts"] < PRICES[thing]:
        raise PetError("no_points")
    st["pts"] -= PRICES[thing]
    _p.add_item(st, thing)
    return cast("int", st["pts"])


# ------------------------------------------------------------------ plants
def plant(st: dict[str, Any], kind: str) -> None:
    _st(st)
    seed = _p.SEEDS.get(kind)
    if seed is None:
        raise PetError("no_item")
    if kind in st["plants"]:
        raise PetError("planted")
    _p._take(st, seed)
    st["plants"][kind] = {"g": 0.0, "ripe": False, "n": 0}


def need_days(kind: str, harvests: int) -> float:
    return PLANTS[kind] * (REGROW if harvests else 1.0)


def grow_plants(st: dict[str, Any], today: date) -> list[str]:
    """Once a day (also in winter); nothing while pets are off. Honigwabe = double speed. Returns plants now ripe."""
    _st(st)
    last = st.get("plant_day")
    st["plant_day"] = today.isoformat()
    if not last or not st["on"]:
        return []
    try:
        days = max(0, min(14, (today - date.fromisoformat(last)).days))
    except ValueError:
        return []
    ripe = []
    for i in range(days):
        d = (date.fromisoformat(last) + timedelta(days=i + 1)).isoformat()
        speed = 2.0 if st["fx"].get("honig", "") >= d else 1.0
        for kind, p in st["plants"].items():
            if p["ripe"] or kind not in PLANTS:
                continue
            p["g"] = round(p["g"] + speed, 2)
            if p["g"] >= need_days(kind, p["n"]):
                p["ripe"] = True
                ripe.append(kind)
    return ripe


def _until(today: date, days: int) -> str:
    return (today + timedelta(days=days - 1)).isoformat()


def harvest(st: dict[str, Any], kind: str, today: date) -> dict[str, Any]:
    """Harvest a ripe plant once; it grows again. Each plant brings something special (no food or drink)."""
    _st(st)
    p = st["plants"].get(kind)
    if p is None:
        raise PetError("no_plant")
    if not p["ripe"]:
        raise PetError("not_ripe")
    p["ripe"], p["g"], p["n"] = False, 0.0, p["n"] + 1
    fx = st["fx"]
    res: dict[str, Any] = {"plant": kind}
    if kind == "sonnenblume":
        fx["krone"] = _until(today, FX_DAYS["krone"])
    elif kind == "kristall":
        fx["glanz"] = _until(today, FX_DAYS["glanz"])
    elif kind == "seerose":
        fx["boot"] = _until(today, FX_DAYS["boot"])
        for k in _p.home(st):           # a boat trip on the pond: everybody in the garden is happier
            pet = st["pets"].get(k)
            if pet and pet["step"] > 0 and k not in away(st):
                pet["v"]["laune"] = min(100, pet["v"]["laune"] + BOAT_JOY)
    elif kind == "ananas":
        fx["party"] = _until(today, FX_DAYS["party"])
        for k in _p.home(st):
            pet = st["pets"].get(k)
            if pet and pet["step"] > 0 and k not in away(st):
                pet["v"]["laune"] = 100
    elif kind == "edelweiss":
        fx["edel"] = 1
    elif kind == "walderdbeere":
        if st.get("wheel") == today.isoformat():
            st["wheel"] = ""          # spin once more today
        elif not _p.add_item(st, "kleeblatt"):
            res["full"] = "kleeblatt"
    elif kind == "kuerbis":
        _p.add_item(st, "kuerbislaterne")
        if st["inv"].get("kuerbislaterne", 0) >= 3:
            st["inv"].pop("kuerbislaterne", None)
            fx["fest"] = _until(today, 1)
            res["fest"] = True
    return res


# ------------------------------------------------------------------ rucksack things
def use(st: dict[str, Any], pet_id: str, item: str, now: datetime, speed: str = "normal",
        rng: random.Random | None = None) -> dict[str, Any]:
    """Use a rucksack thing or favourite food. Nothing is used up when it would do nothing."""
    _st(st)
    rng = rng or random.Random()
    today = now.date()
    if st["inv"].get(item, 0) <= 0:
        raise PetError("no_item")
    if item == "kleeblatt":
        if st.get("wheel") != today.isoformat():
            raise PetError("not_needed")
        _p._take(st, item)
        st["wheel"] = ""
        return {"wheel": True}
    if item == "drachenschuppe":
        _p._take(st, item)
        st["luck"]["fabel"] = min(_p.FABEL_PITY_DAYS - 1, st["luck"].get("fabel", 0) + 15)
        return {"fabel": True}
    if item == "flaschenpost":
        def room(k: str) -> bool:
            return bool(st["inv"].get(k, 0) < _p.CAPS.get(k, 0))
        liked = sorted({"lf_" + _p.FOOD[st["pets"][k]["kind"]] for k in _p.home(st)
                        if st["pets"].get(k, {}).get("kind") in _p.FOOD})
        liked = [k for k in liked if room(k)]
        mats = [m for m in _p.MATERIALS if room(m)]
        if not liked and not mats:
            raise PetError("bag_full")      # keep the bottle until there is room
        _p._take(st, item)
        if liked and (not mats or rng.random() < 0.5):
            it = rng.choice(liked)
            _p.add_item(st, it)
            return {"items": [it]}
        m = rng.choice(mats)
        _p.add_item(st, m, 2)
        return {"items": [m]}
    if item == "honigwabe":
        if st["fx"].get("honig", "") >= today.isoformat():
            raise PetError("not_needed")
        _p._take(st, item)
        st["fx"]["honig"] = _until(today, FX_DAYS["honig"])
        return {"honig": st["fx"]["honig"]}
    if item == "gluehglas":
        if int(st["fx"].get("nacht", 0) or 0) > 0:
            raise PetError("not_needed")
        _p._take(st, item)
        st["fx"]["nacht"] = NIGHTS
        st["fx"]["nacht_day"] = today.isoformat()
        return {"nacht": NIGHTS}
    pet = _p._pet(st, pet_id)
    if pet["step"] == 0:
        raise PetError("egg")
    if pet_id in away(st):
        raise PetError("away")
    v = pet["v"]
    if item == "bergkristall":
        need = _p.next_need(pet, speed)
        if need is None:
            raise PetError("fully_grown")
        if pet["g"] >= need:
            raise PetError("bar_full")
        _p._take(st, item)
        add = min(30, need - pet["g"])
        pet["g"] += add
        return {"grow": add}
    if item in ("osterei", "kitzelfeder"):
        if v.get("laune", 0) >= 95:
            raise PetError("not_needed")
        _p._take(st, item)
        v["laune"] = 100 if item == "osterei" else min(100, v.get("laune", 70) + 30)
        return {"v": dict(v)}
    if item.startswith("lf_") and item in _p.CAPS:
        fits = _p.FOOD.get(pet.get("kind") or "") == item[3:]
        if not fits and v.get("laune", 0) >= 95:
            raise PetError("not_needed")
        _p._take(st, item)
        res: dict[str, Any] = {"fits": fits}
        if fits:
            v["laune"] = 100
            need = _p.next_need(pet, speed)
            if need is not None and pet["g"] < need:
                res["grow"] = min(FAV_GROW, need - pet["g"])
                pet["g"] += res["grow"]
        else:
            v["laune"] = min(100, v.get("laune", 70) + 20)
        res["v"] = dict(v)
        return res
    raise PetError("not_usable")


def nights(st: dict[str, Any], today: date) -> bool:
    """Glühwürmchen-Glas: True while nights are left; one night is used per new day."""
    fx = _st(st)["fx"]
    left = int(fx.get("nacht", 0) or 0)
    if left <= 0:
        return False
    last = fx.get("nacht_day") or today.isoformat()
    try:
        gone = (today - date.fromisoformat(last)).days
    except ValueError:
        gone = 0
    if gone > 0:
        left = max(0, left - gone)
        fx["nacht"], fx["nacht_day"] = left, today.isoformat()
    return left > 0


def clean_fx(st: dict[str, Any], today: date) -> None:
    """Effects with an end day go away after it."""
    fx = _st(st)["fx"]
    for k in ("krone", "glanz", "boot", "party", "honig", "fest"):
        if k in fx and str(fx[k]) < today.isoformat():
            del fx[k]


def view(st: dict[str, Any], today: date, rng: random.Random | None = None) -> dict[str, Any]:
    """The part-2 data for the browser."""
    _st(st)
    return {"today": today.isoformat(), "trips": [dict(t) for t in st["trips"]], "trip_day": st.get("trip_day", ""),
            "souv": dict(st["souv"]), "badges": badges(st), "plants": {k: dict(v) for k, v in st["plants"].items()},
            "fx": dict(st["fx"]), "suggest": suggest(st, today, rng or random.Random(today.toordinal())),
            "away": sorted(away(st)), "prices": dict(PRICES), "plant_days": dict(PLANTS)}
