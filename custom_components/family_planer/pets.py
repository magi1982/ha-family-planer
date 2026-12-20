"""Tierchen (pets): growth, care, inventory and the daily wheel (no Home Assistant imports, unit-testable).

Store layout (``data["pets"]``):

    {pid: {"on": bool,                      # pets switched on for this person (off = no points, nothing lost)
           "pts": int,                      # Tierchen-Punkte (separate from the reward coins)
           "base": int | None,              # lifetime coins already turned into points (see sync_points)
           "active": pet id,                # the pet that is cared for and sits on the planer card
           "pets": {pet id: PET},
           "inv": {item: count},
           "wheel": "YYYY-MM-DD" | "",      # day of the last spin
           "luck": {"fabel": days, "dev": spins},   # pity counters
           "drops": [ledger refs],          # chores that already dropped something (re-ticking drops nothing)
           "stats": {"fed", "spins", "evos"}}}

    PET = {"kind": str | None (None while an egg), "fabel": bool (egg from the star field), "step": 0..6,
           "g": growth, "look": {...}, "name": evolution name, "nick": child's name,
           "since": iso date, "v": {hunger, durst, energie, laune}, "vt": iso time of v}

Points: every coin a person earns (reward ledger, lifetime – spending coins never takes points away) is
turned into the same number of Tierchen-Punkte while pets are on. Switched off: coins yes, points no.
Growth only comes from points the child puts in, pills and the wheel; evolving is always the child's own action.
"""
from __future__ import annotations

from typing import cast, Any

import random
import re
import secrets
from datetime import date, datetime, timedelta

# ------------------------------------------------------------------ catalogue
FOOD = {"fuchs": "beeren", "katze": "fisch", "hund": "knochen", "hase": "karotte", "igel": "wurm", "waschbaer": "apfel",
        "panda": "bambus", "erdmann": "grille", "eichhorn": "nuss", "hamster": "koerner", "maus": "kaese", "einhorn": "apfel",
        "otter": "fisch", "frosch": "grille", "axolotl": "wurm", "eidechse": "grille", "chamae": "grille", "drache": "chili",
        "eule": "wurm", "pinguin": "fisch", "ente": "koerner", "papagei": "nuss", "biene": "nektar", "kaefer": "blatt",
        "falter": "nektar", "reh": "apfel", "pony": "karotte", "koala": "blatt", "faultier": "blatt", "robbe": "fisch",
        "biber": "zweig", "flamingo": "garnele", "fledermaus": "beeren", "kolibri": "nektar", "tiger": "keule",
        "pegasus": "apfel", "phoenix": "chili", "greif": "keule", "kitsune": "beeren", "yeti": "beeren", "nessie": "fisch",
        "wolpi": "karotte"}
KINDS = tuple(FOOD)
FABEL = ("pegasus", "phoenix", "greif", "kitsune", "yeti", "nessie", "wolpi")
STARTERS = tuple(k for k in KINDS if k not in FABEL)
MAX_PER_KIND = 3
# growth needed for each step: Ei, Baby, Jungtier, Gross, Endform, Schein, Legende
STEPS = (0, 30, 150, 450, 800, 1150, 1750)
STEP_NAMES = ("ei", "baby", "jung", "gross", "endform", "schein", "legende")
# the evolution trees end at step 5: Schein and Legende are both final forms on the same level of the tree
# (STEPS keeps 1750 for older data; no pet ever needs it). A way may end earlier – the browser marks it with "end".
LAST_STEP = 5
NEW_EGG_AT = 3          # reaching "Gross" brings a new egg
SPEND_MAX = 50          # points per tap
SPEEDS = {"slow": 1.5, "normal": 1.0, "fast": 0.6}

NEEDS = ("hunger", "durst", "energie", "laune")
NEED_FLOOR = 10         # pets never suffer: values never drop below this
DECAY = {"off": 0.0, "slow": 0.5, "normal": 1.0}
DECAY_PER_H = {"hunger": 3.0, "durst": 4.0, "energie": 2.0, "laune": 1.5}
# at night the pet sleeps and fills up its energy (local time of Home Assistant): no more tired pets in the morning
SLEEP_FROM, SLEEP_TO, SLEEP_PER_H = 21, 7, 8.0
# by day a tired pet takes a nap of about an hour by itself – unless the child gives it something first
NAP_BELOW, NAP_HOURS, NAP_PER_H = 25.0, 1.0, 40.0


def asleep(at: datetime) -> bool:
    return at.hour >= SLEEP_FROM or at.hour < SLEEP_TO

# item: (kind, effect) – care items are used up, toys stay, pills grow
CARE = {"futter": {"hunger": 35}, "wasser": {"durst": 48}, "keks": {"laune": 20}, "energy": {"energie": 100},
        "seife": {"laune": 10}, "happy": {"laune": 100}}
TOYS = {"ball": {"laune": 20, "energie": -10}, "wolle": {"laune": 20, "energie": -10},
        "blasen": {"laune": 20, "energie": -10}, "buerste": {"laune": 15},
        # 0.27.0 part 3: new toys from the shop
        "frisbee": {"laune": 25, "energie": -12}, "trampolin": {"laune": 30, "energie": -15},
        "rutschbahn": {"laune": 30, "energie": -10}}
GROW = {"wachs_s": 15, "wachs_m": 30, "wachs_l": 60}
# sleeping things stay (like toys) and need no energy: the pillow refills energy, the lantern brings a good mood
REST = {"kissen": {"energie": 40}, "laterne": {"laune": 15}}
DEV_PILL = "glitzerpille"
ARTEFACTS = ("sternenstein", "weitblick", "zauberspiegel", "traumkristall", "regenbogenfeder")
# the wheel field "extra" (0.27.0: no toys any more – they come as the start present and later from the shop)
EXTRAS = ("keks", "energy", "seife", "happy")
CAPS = {"futter": 99, "wasser": 99, "keks": 20, "energy": 10, "seife": 10, "happy": 10, "wachs_s": 20, "wachs_m": 20,
        "wachs_l": 20, DEV_PILL: 5, "ball": 1, "wolle": 1, "blasen": 1, "buerste": 1, "kissen": 1, "laterne": 1,
        **{a: 1 for a in ARTEFACTS}}
# 0.27.0 part 2: things from trips (see trips.py). Material builds the favourite places (part 3).
MATERIALS = ("holz", "steine", "moos", "sand")
SEEDS = {"walderdbeere": "s_walderdbeere", "seerose": "s_seerose", "edelweiss": "s_edelweiss",
         "sonnenblume": "s_sonnenblume", "kuerbis": "s_kuerbis", "ananas": "s_ananas", "kristall": "s_kristall"}
SPECIALS = ("kleeblatt", "bergkristall", "drachenschuppe", "schatzkarte", "flaschenpost", "osterei", "kitzelfeder",
            "honigwabe", "gluehglas", "kompass", "fernglas", "kuerbislaterne")
FAV_FOODS = tuple(sorted(set(FOOD.values())))
FAV_MAX = 5
CAPS.update({m: 30 for m in MATERIALS})
CAPS.update({s: 5 for s in SEEDS.values()})
CAPS.update({"kleeblatt": 5, "bergkristall": 5, "drachenschuppe": 5, "schatzkarte": 1, "flaschenpost": 5, "osterei": 5,
             "kitzelfeder": 5, "honigwabe": 3, "gluehglas": 3, "kompass": 1, "fernglas": 1, "kuerbislaterne": 3})
CAPS.update({"lf_" + f: FAV_MAX for f in FAV_FOODS})
# part 3: garden decorations (garden.DECO has prices; in the backpack until they stand in the garden) and new toys
DECO_ITEMS = ("blumenbeet", "gartenzwerg", "windrad", "sonnenschirm", "lichterkette", "pilzhaus", "springbrunnen",
              "tulpen", "vogeltraenke", "osterhase", "schmetterlingshaus", "bluetenbogen", "blumentor",
              "liegestuhl", "sandburg", "planschbecken", "palmenbar", "leuchtturm", "glacewagen",
              "laubhaufen", "drachen", "kuerbisturm", "apfelkiste", "vogelscheuche", "laternenbaum",
              "schneemann", "schlitten", "sternlaterne", "eistor", "iglu", "rentier", "vogelhaus", "haengematte")
CAPS.update({d: 1 for d in DECO_ITEMS})
CAPS.update({"frisbee": 1, "trampolin": 1, "rutschbahn": 1})
ITEMS = tuple(CAPS)

# the daily wheel: 24 equal fields (same order is used by the planer to draw the wheel)
# "pts" gives PRIZE_PTS points; "egg" a new egg (only when none is waiting, otherwise a big growth pill).
# How many egg fields depends on the setting "new eggs": rare 0 / normal 1 / often 2 (taken from food).
PRIZES = (("grow", 6), ("extra", 6), ("food", 4), ("pts", 4), ("dev", 1), ("egg", 1), ("again", 1), ("star", 1))
PRIZE_PTS = 30
EGG_MODES = {"rare": 0, "normal": 1, "often": 2}
# pets in the garden (not the active one) grow a little by themselves every day – only babies and young ones,
# so there are always some pets "in between"; checked by tests/test_pets_balance.py (10 pets after 3 months)
GARDEN_GROW = 3
GARDEN_UNTIL = 3        # step below which garden growth works (Baby, Jungtier)
GARDEN_MAX_DAYS = 7     # a long pause does not pay out all at once
STAR = ("fabel_egg", "artefact", "jackpot")
FABEL_PITY_DAYS = 60    # a fable egg at the latest after this many spins without one
DEV_PITY_SPINS = 24     # an evolution pill at the latest after this many spins without one (balance: tests/test_pets_balance.py)


def prizes(eggs: str = "normal") -> tuple[Any, ...]:
    """The 24 fields for an egg setting: egg fields are taken from (or given back to) the food fields."""
    want = EGG_MODES.get(eggs, 1)
    out = []
    for k, n in PRIZES:
        if k == "egg":
            n = want
        elif k == "food":
            n = n + 1 - want
        if n > 0:
            out.append((k, n))
    return tuple(out)


def wheel_fields(eggs: str = "normal") -> list[str]:
    """24 fields, the big prizes spread around the wheel (never two equal fields next to each other)."""
    left = {k: n for k, n in prizes(eggs)}
    out: list[str] = []
    last = None
    for _ in range(sum(left.values())):
        pick = max((k for k in left if left[k] and k != last), key=lambda k: left[k], default=None)
        if pick is None:
            pick = next(k for k in left if left[k])
        out.append(pick)
        left[pick] -= 1
        last = pick
    return out


FIELDS = tuple(wheel_fields())
FIELDS_BY_MODE = {m: tuple(wheel_fields(m)) for m in EGG_MODES}


class PetError(ValueError):
    """Reason in .args[0] – a translatable code shown to the child (e.g. not_needed, no_item)."""


def new_id() -> str:
    return secrets.token_hex(5)


# ------------------------------------------------------------------ helpers
def thresholds(speed: str = "normal") -> tuple[int, ...]:
    f = SPEEDS.get(speed, 1.0)
    return tuple(round(s * f) for s in STEPS)


def next_need(pet: dict[str, Any], speed: str = "normal") -> int | None:
    """Growth needed for the next step (None = fully grown)."""
    if pet.get("end") or pet["step"] >= LAST_STEP:
        return None
    th = thresholds(speed)
    return th[pet["step"] + 1] if pet["step"] + 1 < len(th) else None


def ready(pet: dict[str, Any], speed: str = "normal") -> bool:
    need = next_need(pet, speed)
    return need is not None and pet["g"] >= need


def _now_iso(now: datetime) -> str:
    return now.replace(microsecond=0).isoformat()


def new_egg(now: datetime, fabel: bool = False) -> dict[str, Any]:
    return {"kind": None, "fabel": bool(fabel), "step": 0, "g": 0, "look": {}, "name": "", "nick": "",
            "since": now.date().isoformat(), "v": {n: 70 for n in NEEDS}, "vt": _now_iso(now)}


def new_state(now: datetime, on: bool = True) -> dict[str, Any]:
    eid = new_id()
    return {"on": bool(on), "pts": 0, "base": None, "active": eid, "pets": {eid: new_egg(now)},
            "inv": {"futter": 3, "wasser": 3}, "wheel": "", "luck": {"fabel": 0, "dev": 0}, "drops": [],
            "stats": {"fed": 0, "spins": 0, "evos": 0}}


def gift_toy(st: dict[str, Any], rng: random.Random) -> str:
    """One-time present (0.19.8): a random toy for everyone, one they don't have yet if possible. '' = already given."""
    if st.get("gift_toy"):
        return ""
    st["gift_toy"] = True
    pool = [t for t in TOYS if not st["inv"].get(t)] or list(TOYS)
    toy = rng.choice(sorted(pool))
    return toy if add_item(st, toy) else ""


def ensure(data: dict[str, Any], persons: dict[str, Any], now: datetime, adults_default: bool = False) -> bool:
    """Every person gets a state (kids switched on, adults as set); removed persons are dropped. True = changed."""
    store = data.setdefault("pets", {})
    changed = False
    for pid, p in persons.items():
        if pid not in store:
            store[pid] = new_state(now, on=(p.get("role") != "adult") or adults_default)
            changed = True
    for pid in [k for k in store if k not in persons]:
        del store[pid]
        changed = True
    return changed


def add_item(st: dict[str, Any], item: str, n: int = 1) -> int:
    """Put n of an item into the inventory (up to its maximum); returns how many really went in."""
    if item not in CAPS or n <= 0:
        return 0
    have = st["inv"].get(item, 0)
    put = max(0, min(n, CAPS[item] - have))
    if put:
        st["inv"][item] = have + put
    return cast("int", put)



def gift_items(st: dict[str, Any], item: str, n: int) -> dict[str, Any]:
    """Items given by a parent (service add_pet_items): up to the item's maximum. Raises PetError for unknown items."""
    if item not in CAPS:
        raise PetError("unknown_item")
    put = add_item(st, item, max(0, min(int(n), CAPS[item])))
    return {"given": put, "have": st["inv"].get(item, 0)}


def _take(st: dict[str, Any], item: str) -> None:
    if st["inv"].get(item, 0) <= 0:
        raise PetError("no_item")
    st["inv"][item] -= 1
    if not st["inv"][item]:
        del st["inv"][item]


def _pet(st: dict[str, Any], pet_id: str) -> dict[str, Any]:
    pet = st["pets"].get(pet_id)
    if pet is None:
        raise PetError("no_pet")
    return cast("dict[str, Any]", pet)



# ------------------------------------------------------------------ points and drops
def sync_points(st: dict[str, Any], lifetime_coins: int) -> int:
    """Turn newly earned coins into Tierchen-Punkte; returns the points added (may be negative after un-ticking).

    While pets are off, earnings are only remembered (base moves on) – switching on again does not pay them out,
    but nothing that was already there is lost.
    """
    if st["base"] is None:
        st["base"] = lifetime_coins
        return 0
    delta = lifetime_coins - st["base"]
    st["base"] = lifetime_coins
    if not st["on"] or not delta:
        return 0
    st["pts"] += delta
    return cast("int", delta)



def grant(st: dict[str, Any], points: int) -> int:
    """Pet points given by a parent (service add_pet_points): only pet points, no coins. Returns the new total."""
    points = int(points)
    if not -1000 <= points <= 1000:
        raise PetError("bad_amount")
    st["pts"] = max(0, st["pts"] + points) if points < 0 else st["pts"] + points
    return cast("int", st["pts"])



def _grow_pill(pts: int) -> str:
    return "wachs_s" if pts < 10 else "wachs_m" if pts < 20 else "wachs_l"


def drops(st: dict[str, Any], entries: list[dict[str, Any]], rng: random.Random, helper: str = "normal", mode: str = "normal") -> list[str]:
    """Things found when chores are done: food and drinks by the supply help (see supply()), sometimes a pill.

    entries: new ledger entries (chore / todo / sonder) of this person. Every ref drops only once, so
    un-ticking and ticking again brings nothing new. Pill chance = points in percent (special chores double,
    at most 50 %); of the pills 7/10 growth (size by the chore's points), 2/10 evolution, 1/10 happy.
    """
    if not st["on"]:
        return []
    seen = set(st["drops"])
    got: list[str] = []
    for e in entries:
        ref = e.get("ref") or ""
        if not ref or ref in seen or e.get("pts", 0) <= 0 or e.get("kind") not in ("chore", "fair", "todo", "sonder"):
            continue
        seen.add(ref)
        st["drops"].append(ref)
        got += supply(st, helper, mode)
        chance = min(50, e["pts"] * (2 if e["kind"] == "sonder" else 1))
        if rng.random() * 100 < chance:
            r = rng.random()
            pill = _grow_pill(e["pts"]) if r < .7 else DEV_PILL if r < .9 else "happy"
            if add_item(st, pill):
                got.append(pill)
    st["drops"] = st["drops"][-400:]
    return got


# ------------------------------------------------------------------ needs (they sink slowly, never below the floor)
HELP_MAX = 0.30   # all helps together (homes, Glühwürmchen-Glas) save at most this share of hunger and thirst


def decay(pet: dict[str, Any], now: datetime, mode: str = "normal", paused: bool = False, night_free: bool = False,
          helps: dict[str, float] | None = None) -> None:
    """Bring the care values up to now. Away (holidays) = paused: values stay as they were.

    night_free (Glühwürmchen-Glas): no hunger and thirst while the pet sleeps at night. helps: share of hunger /
    thirst saved by the garden homes. Together never more than HELP_MAX, so the child feeds every day."""
    try:
        then = datetime.fromisoformat(pet["vt"])
    except (KeyError, TypeError, ValueError):
        then = now
    if then.tzinfo is None and now.tzinfo is not None:
        then = then.replace(tzinfo=now.tzinfo)
    hours = max(0.0, (now - then).total_seconds() / 3600)
    pet["vt"] = _now_iso(now)
    f = DECAY.get(mode, 1.0)
    if paused or not f or not hours or pet["step"] == 0:
        return
    saved = 0.0
    if night_free:
        q = int(min(hours, 96) * 4)
        saved = sum(1 for i in range(1, q + 1) if asleep(then + timedelta(minutes=15 * i))) / q if q else 0.0
    for n in NEEDS:
        if n != "energie":
            cut = min(HELP_MAX, saved + (helps or {}).get(n, 0.0)) if n in ("hunger", "durst") else 0.0
            pet["v"][n] = max(NEED_FLOOR, round(pet["v"].get(n, 70) - DECAY_PER_H[n] * f * hours * (1 - cut), 1))
    # energy in quarter hours: it sinks by day and fills up while the pet sleeps at night
    e = float(pet["v"].get("energie", 70))
    step = 0.25
    at = then
    try:
        nap = datetime.fromisoformat(pet.get("nap") or "")
        if nap.tzinfo is None and now.tzinfo is not None:
            nap = nap.replace(tzinfo=now.tzinfo)
    except ValueError:
        nap = None
    for _ in range(int(min(hours, 96) / step)):
        at += timedelta(hours=step)
        if asleep(at):
            e = min(100.0, e + SLEEP_PER_H * step)
        elif nap and at <= nap:
            e = min(100.0, e + NAP_PER_H * step)
        elif e < NAP_BELOW:  # tired: a nap of about an hour
            nap = at + timedelta(hours=NAP_HOURS)
            e = min(100.0, e + NAP_PER_H * step)
        else:
            e = max(NEED_FLOOR, e - DECAY_PER_H["energie"] * f * step)
    pet["v"]["energie"] = round(e, 1)
    pet["nap"] = _now_iso(nap) if nap and nap > now else ""


# ------------------------------------------------------------------ actions (each raises PetError with a reason code)
def spend(st: dict[str, Any], pet_id: str, amount: int, speed: str = "normal") -> int:
    """Put points into a pet's growth (at most SPEND_MAX per tap, never more than it still needs)."""
    pet = _pet(st, pet_id)
    need = next_need(pet, speed)
    if need is None:
        raise PetError("fully_grown")
    if pet["g"] >= need:
        raise PetError("bar_full")
    amt = min(int(amount), SPEND_MAX, st["pts"], need - pet["g"])
    if amt <= 0:
        raise PetError("no_points")
    st["pts"] -= amt
    pet["g"] += amt
    return cast("int", amt)



def use(st: dict[str, Any], pet_id: str, item: str, now: datetime, speed: str = "normal", wish: str | None = None) -> dict[str, Any]:
    """Use an item on a pet. Nothing is used up when the pet does not need it."""
    pet = _pet(st, pet_id)
    if pet_id in on_trip(st):
        raise PetError("away")
    if item not in CAPS:
        raise PetError("no_item")
    if st["inv"].get(item, 0) <= 0:
        raise PetError("no_item")
    if item in GROW:
        need = next_need(pet, speed)
        if need is None:
            raise PetError("fully_grown")
        if pet["g"] >= need:
            raise PetError("bar_full")
        _take(st, item)
        add = min(GROW[item], need - pet["g"])
        pet["g"] += add
        return {"grow": add}
    if item == DEV_PILL:
        need = next_need(pet, speed)
        if need is None:
            raise PetError("fully_grown")
        _take(st, item)
        pet["g"] = max(pet["g"], need)
        return {"ready": True}
    if item in ARTEFACTS:
        return _use_artefact(st, pet, item, now, speed, wish)
    if pet["step"] == 0:
        raise PetError("egg")
    if item in ("energy", "kissen"):
        pet["nap"] = ""  # the child gave energy: no nap needed any more
    if item in REST:
        eff = REST[item]
        if all(pet["v"].get(n, 0) >= 95 for n in eff):
            raise PetError("not_needed")
    elif item in CARE:
        eff = CARE[item]
        if all(pet["v"].get(n, 0) >= 95 for n in eff):
            raise PetError("not_needed")
        _take(st, item)
        _count_use(st, item, 1, now.date())
    elif item in TOYS:
        eff = TOYS[item]
        if pet["v"].get("energie", 0) < 20:
            raise PetError("too_tired")
        if pet["v"].get("laune", 0) >= 95:
            raise PetError("not_needed")
    else:
        raise PetError("not_usable")
    for n, d in eff.items():
        pet["v"][n] = max(NEED_FLOOR, min(100, pet["v"].get(n, 70) + d))
    pet["vt"] = _now_iso(now)
    if item == "futter":
        st["stats"]["fed"] += 1
    return {"v": dict(pet["v"])}


# ------------------------------------------------------------------ artefacts: their effect stays with the pet for good
ART_SKINS = {"regenbogenfeder": "regenbogen", "zauberspiegel": "kristall"}
# levels that used to unlock an avatar companion give an artefact instead (once per level and school year)
LEVEL_ARTEFACTS = {4: "sternenstein", 8: "regenbogenfeder", 13: "weitblick", 18: "zauberspiegel", 22: "traumkristall",
                   27: "sternenstein"}


def art(pet: dict[str, Any]) -> dict[str, Any]:
    """What artefacts did to this pet: unlocked colours, star aura, far-sight – and what is switched on."""
    a = pet.setdefault("art", {})
    a.setdefault("skins", [])
    a.setdefault("aura", False)
    a.setdefault("sight", False)
    a.setdefault("skin", "")
    a.setdefault("aura_on", False)
    return cast("dict[str, Any]", a)



def _use_artefact(st: dict[str, Any], pet: dict[str, Any], item: str, now: datetime, speed: str, wish: str | None) -> dict[str, Any]:
    if item == "traumkristall":
        # the child picks an animal and gets the egg of exactly that animal right away
        if wish not in KINDS:
            raise PetError("bad_wish")
        _take(st, item)
        eid = new_id()
        egg = new_egg(now, fabel=wish in FABEL)
        egg["wish"] = wish
        st["pets"][eid] = egg
        return {"egg": eid, "wish": wish}
    if pet["step"] == 0:
        raise PetError("egg")
    a = art(pet)
    if item == "weitblick":
        if a["sight"]:
            raise PetError("not_needed")
        _take(st, item)
        a["sight"] = True
        return {"sight": True}
    if item == "sternenstein":
        need = next_need(pet, speed)
        if need is None and a["aura"]:
            raise PetError("fully_grown")
        _take(st, item)
        if need is not None:
            pet["g"] = max(pet["g"], need)
        a["aura"] = a["aura_on"] = True
        return {"ready": need is not None, "art": dict(a)}
    skin = ART_SKINS[item]
    if skin in a["skins"]:
        raise PetError("not_needed")
    _take(st, item)
    a["skins"].append(skin)
    a["skin"] = skin
    return {"art": dict(a)}


def set_art(st: dict[str, Any], pet_id: str, skin: str | None, aura: bool | None) -> dict[str, Any]:
    """The child switches unlocked artefact effects on or off (in the evolution tree)."""
    pet = _pet(st, pet_id)
    a = art(pet)
    if skin is not None:
        if skin and skin not in a["skins"]:
            raise PetError("locked")
        a["skin"] = skin
    if aura is not None:
        if aura and not a["aura"]:
            raise PetError("locked")
        a["aura_on"] = bool(aura)
    return {"art": dict(a)}


def level_gifts(st: dict[str, Any], levels_reached: list[int], season: str) -> list[str]:
    """Artefacts for levels reached (once per level and season); returns the items given."""
    got = []
    done = st.setdefault("level_gifts", [])
    for lvl in levels_reached:
        item = LEVEL_ARTEFACTS.get(lvl)
        key = f"{season}:{lvl}"
        if item and key not in done and add_item(st, item):  # a full slot (artefacts: 1) waits until it is used
            done.append(key)
            got.append(item)
    st["level_gifts"] = done[-60:]
    return got


def hatch(st: dict[str, Any], pet_id: str, rng: random.Random, speed: str = "normal") -> str:
    """The egg hatches (growth full): the kind is a missing one (fable eggs: a missing fable)."""
    pet = _pet(st, pet_id)
    if pet["step"] != 0:
        raise PetError("not_egg")
    if not ready(pet, speed):
        raise PetError("not_ready")
    have: dict[str, int] = {}
    for p in st["pets"].values():
        if p.get("kind"):
            have[p["kind"]] = have.get(p["kind"], 0) + 1
    pool = FABEL if pet.get("fabel") else STARTERS
    missing = [k for k in pool if k not in have]
    pick = missing or [k for k in pool if have.get(k, 0) < MAX_PER_KIND] or list(pool)
    pet["kind"] = pet.pop("wish") if pet.get("wish") in KINDS else rng.choice(sorted(pick))
    pet["step"] = 1
    st["stats"]["evos"] += 1
    return cast("str", pet["kind"])



_LOOK_KEY = re.compile(r"^[a-z_]{1,16}$")
_LOOK_VAL = re.compile(r"^[a-z0-9_-]{0,24}$")
_CTRL = re.compile(r"[\x00-\x1f<>\"&]")


def clean_look(raw: Any) -> dict[str, Any]:
    """The look chosen in the evolution tree: only short plain words (it is drawn, never shown as HTML)."""
    out: dict[str, Any] = {}
    if not isinstance(raw, dict):
        return out
    for k, v in list(raw.items())[:16]:
        if not isinstance(k, str) or not _LOOK_KEY.match(k):
            continue
        if isinstance(v, bool) or (isinstance(v, (int, float)) and abs(v) < 1e6) or (isinstance(v, str) and _LOOK_VAL.match(v)):
            out[k] = v
        elif isinstance(v, list):
            out[k] = [x for x in v[:8] if isinstance(x, str) and _LOOK_VAL.match(x)]
    return out


def clean_name(raw: Any, limit: int) -> str:
    return _CTRL.sub("", str(raw or "")).strip()[:limit]


def evolve(st: dict[str, Any], pet_id: str, look: Any, name: Any, now: datetime, speed: str = "normal", end: bool = False) -> dict[str, Any]:
    """The child evolves its pet (bar full): next step with the look chosen in the tree. Reaching Gross brings a new egg.

    end: the chosen form is the last one of its way in the tree – the pet is fully grown afterwards."""
    pet = _pet(st, pet_id)
    if pet["step"] == 0:
        raise PetError("egg")
    if not ready(pet, speed):
        raise PetError("not_ready")
    pet["step"] += 1
    pet["look"] = clean_look(look)
    pet["name"] = clean_name(name, 24)
    if end is True:
        pet["end"] = True
    st["stats"]["evos"] += 1
    egg = None
    if pet["step"] == NEW_EGG_AT:
        egg = new_id()
        st["pets"][egg] = new_egg(now)
    return {"step": pet["step"], "egg": egg}


def settle(st: dict[str, Any], pet_id: str) -> bool:
    """The pet stands at the end of its way in the tree (seen by the browser): fully grown from now on.

    Only marks the pet – nothing is taken away (growth, points and items stay). Returns whether it changed."""
    pet = _pet(st, pet_id)
    if pet["step"] == 0:
        raise PetError("egg")
    if pet.get("end"):
        return False
    pet["end"] = True
    return True


def set_active(st: dict[str, Any], pet_id: str) -> None:
    _pet(st, pet_id)
    st["active"] = pet_id


def set_nick(st: dict[str, Any], pet_id: str, nick: Any) -> str:
    pet = _pet(st, pet_id)
    pet["nick"] = clean_name(nick, 16)
    return cast("str", pet["nick"])



def set_on(st: dict[str, Any], on: bool) -> None:
    """Switching off or on never loses anything (pets, inventory and points stay)."""
    st["on"] = bool(on)


# ------------------------------------------------------------------ the garden: at most HOME_MAX pets live there
HOME_MAX = 8
# care values: one portion fills this much; "feed all" gives a portion only while it does not overfill by more than half
PORTION = {"futter": ("hunger", 35), "wasser": ("durst", 48)}
# supply help: chores fill food and drinks up to this many days of need (off = 1 of each per two garden pets)
HELPER_DAYS = {"normal": 2, "generous": 3, "off": 0}
USAGE_DAYS = 14


def home(st: dict[str, Any]) -> list[str]:
    """The pets in the garden (only they get hungry and thirsty). Built on first use: active pet first, max HOME_MAX.

    Removed pets drop out, a newly hatched pet moves in by itself while there is room, the active pet is always in."""
    hatched = [k for k, p in st["pets"].items() if p.get("step", 0) > 0]
    cur = st.get("home")
    if not isinstance(cur, list):
        order = ([st["active"]] if st.get("active") in hatched else []) + [k for k in hatched if k != st.get("active")]
        cur = order[:HOME_MAX]
        st["seen_home"] = list(hatched)
    cur = [k for k in dict.fromkeys(cur) if k in hatched][:HOME_MAX]
    seen = set(st.get("seen_home") or [])
    for k in hatched:
        if k not in seen and k not in cur and len(cur) < HOME_MAX:
            cur.append(k)
    if st.get("active") in hatched and st["active"] not in cur:
        cur = ([st["active"]] + cur)[:HOME_MAX]
    st["home"] = cur
    st["seen_home"] = list(hatched)
    return cast("list[str]", cur)


def on_trip(st: dict[str, Any]) -> set[str]:
    """Pets on a trip right now (trips.py): they keep their garden place, but nobody feeds or plays with them."""
    return {t["pet"] for t in st.get("trips", []) if t.get("finds") is None}


def set_home(st: dict[str, Any], pet_id: str, inside: bool) -> list[str]:
    """The child moves a hatched pet into the garden or out of it (the active pet always stays)."""
    pet = _pet(st, pet_id)
    if pet["step"] == 0:
        raise PetError("egg")
    cur = home(st)
    if inside and pet_id not in cur:
        if len(cur) >= HOME_MAX:
            raise PetError("home_full")
        cur.append(pet_id)
    elif not inside and pet_id in cur:
        if pet_id in on_trip(st):
            raise PetError("away")
        if pet_id == st.get("active"):
            raise PetError("home_active")
        cur.remove(pet_id)
    st["home"] = cur
    return list(cur)


def _count_use(st: dict[str, Any], item: str, n: int, today: date) -> None:
    if item not in PORTION or n <= 0:
        return
    u = st.setdefault("usage", {})
    day = u.setdefault(today.isoformat(), [0, 0])
    day[0 if item == "futter" else 1] += n
    for k in sorted(u)[:-USAGE_DAYS - 2]:
        del u[k]


def mark_day(st: dict[str, Any], today: date, away: bool) -> None:
    """Remember the days the supply help counts (holidays and days off do not)."""
    days = st.setdefault("usage_days", [])
    key = today.isoformat()
    if not away and st["on"] and key not in days:
        days.append(key)
    st["usage_days"] = days[-USAGE_DAYS:]


def daily_need(st: dict[str, Any], mode: str = "normal") -> dict[str, float]:
    """Portions per day: the higher of what the garden pets need (decay speed) and what was used (last 14 counted days)."""
    n = len(home(st))
    f = DECAY.get(mode, 1.0)
    out = {}
    days = st.get("usage_days") or []
    usage = st.get("usage") or {}
    for i, (item, (need, size)) in enumerate(PORTION.items()):
        model = n * DECAY_PER_H[need] * f * 24 / size
        used = sum(usage.get(d, [0, 0])[i] for d in days) / len(days) if len(days) >= 3 else 0.0
        out[item] = max(model, used)
    return out


def supply(st: dict[str, Any], helper: str = "normal", mode: str = "normal") -> list[str]:
    """What one chore brings as food and drinks (the supply help). Never above the maximum, never 'endless'."""
    got: list[str] = []
    days = HELPER_DAYS.get(helper, 2)
    if not days:
        each = max(1, -(-len(home(st)) // 2))
        for item in PORTION:
            if add_item(st, item, each):
                got.append(item)
        return got
    for item, per_day in daily_need(st, mode).items():
        target = min(CAPS[item], max(1, round(per_day * days)))
        if st["inv"].get(item, 0) < target and add_item(st, item, target - st["inv"].get(item, 0)):
            got.append(item)
    return got


def feed_all(st: dict[str, Any], now: datetime) -> dict[str, Any]:
    """Food and drinks for every pet in the garden: the hungriest first, one portion at a time, only what is missing."""
    pets_in = [st["pets"][k] for k in home(st) if k not in on_trip(st)]
    if not pets_in:
        raise PetError("no_pet")
    given = {"futter": 0, "wasser": 0}
    fed: set[int] = set()
    got: dict[str, list[str]] = {}
    key = {id(st["pets"][k]): k for k in home(st)}
    short = False
    for item, (need, size) in PORTION.items():
        while True:
            hungry = [p for p in pets_in if p["v"].get(need, 70) < 100 - size / 2]
            if not hungry:
                break
            if st["inv"].get(item, 0) <= 0:
                short = True
                break
            p = min(hungry, key=lambda x: x["v"].get(need, 70))
            _take(st, item)
            p["v"][need] = min(100, p["v"].get(need, 70) + size)
            p["vt"] = _now_iso(now)
            given[item] += 1
            fed.add(id(p))
            got.setdefault(key[id(p)], [])
            if item not in got[key[id(p)]]:
                got[key[id(p)]].append(item)
    if not any(given.values()):
        raise PetError("no_item" if short else "not_needed")
    st["stats"]["fed"] += given["futter"]
    _count_use(st, "futter", given["futter"], now.date())
    _count_use(st, "wasser", given["wasser"], now.date())
    return {"given": given, "pets": len(fed), "short": short, "got": got}


def play_all(st: dict[str, Any], now: datetime) -> dict[str, Any]:
    """Every pet in the garden plays once with the best own toy (toys stay); tired ones (< 20 energy) are skipped."""
    toys = [t for t in TOYS if st["inv"].get(t, 0) > 0]
    if not toys:
        raise PetError("no_toy")
    played: list[str] = []
    tired: list[str] = []
    for k in [k for k in home(st) if k not in on_trip(st)]:
        p = st["pets"][k]
        if p["v"].get("laune", 0) >= 95:
            continue
        if p["v"].get("energie", 0) < 20:
            tired.append(k)
            continue
        toy = max(toys, key=lambda t: (TOYS[t]["laune"], TOYS[t].get("energie", 0)))
        for n, d in TOYS[toy].items():
            p["v"][n] = max(NEED_FLOOR, min(100, p["v"].get(n, 70) + d))
        p["vt"] = _now_iso(now)
        played.append(k)
    if not played and not tired:
        raise PetError("not_needed")
    return {"played": played, "tired": tired}


def garden_grow(st: dict[str, Any], today: date, paused: bool = False, speed: str = "normal") -> int:
    """Once a day the other pets in the garden grow a little by themselves (babies and young ones only).

    Never past a full bar (the child still evolves them), at most GARDEN_MAX_DAYS at once, nothing while off or
    on holiday (the day still moves on). Returns the growth added.
    """
    last = st.get("garden")
    st["garden"] = today.isoformat()
    if not last or not st["on"] or paused:
        return 0
    try:
        days = (today - date.fromisoformat(last)).days
    except ValueError:
        return 0
    days = max(0, min(GARDEN_MAX_DAYS, days))
    added = 0
    for k, pet in st["pets"].items():
        need = next_need(pet, speed)
        if k == st["active"] or not 0 < pet["step"] < GARDEN_UNTIL or need is None or pet["g"] >= need:
            continue
        add = min(GARDEN_GROW * days, need - pet["g"])
        pet["g"] += add
        added += add
    return added


# ------------------------------------------------------------------ the daily wheel
def spin(st: dict[str, Any], today: date, rng: random.Random, eggs: str = "normal") -> dict[str, Any]:
    """One spin per day (reset at midnight). Every spin brings food and a drink for the day plus the field's prize."""
    if not st["on"]:
        raise PetError("off")
    if st["wheel"] == today.isoformat():
        raise PetError("spun")
    st["wheel"] = today.isoformat()
    st["stats"]["spins"] += 1
    st["luck"]["fabel"] += 1
    st["luck"]["dev"] += 1
    add_item(st, "futter", 2)
    add_item(st, "wasser", 2)
    fields = FIELDS_BY_MODE.get(eggs, FIELDS)
    idx = rng.randrange(len(fields))
    if st["luck"]["fabel"] >= FABEL_PITY_DAYS:
        idx = fields.index("star")
    elif st["luck"]["dev"] >= DEV_PITY_SPINS and fields[idx] not in ("dev", "star"):
        idx = fields.index("dev")
    field = fields[idx]
    res: dict[str, Any] = {"field": idx, "prize": field, "items": []}
    if field == "grow":
        it = rng.choice(("wachs_s", "wachs_s", "wachs_m", "wachs_m", "wachs_l"))
        if add_item(st, it):
            res["items"].append(it)
    elif field == "extra":
        liked = sorted({"lf_" + FOOD[st["pets"][k]["kind"]] for k in home(st)
                        if st["pets"].get(k, {}).get("kind") in FOOD})
        pool = [x for x in EXTRAS if st["inv"].get(x, 0) < CAPS[x]]
        pool += [x for x in liked if st["inv"].get(x, 0) < CAPS[x]][:1] and ["fav"]
        pool += [m for m in MATERIALS if st["inv"].get(m, 0) < CAPS[m]][:1] and ["mat"]
        it = rng.choice(pool or ["keks"])
        if it == "fav":
            it = rng.choice([x for x in liked if st["inv"].get(x, 0) < CAPS[x]])
        if it == "mat":
            it = rng.choice([m for m in MATERIALS if st["inv"].get(m, 0) < CAPS[m]])
            if add_item(st, it, 2):
                res["items"].append(it)
        elif add_item(st, it):
            res["items"].append(it)
    elif field == "food":
        add_item(st, "futter", 3)
        add_item(st, "wasser", 3)
        res["items"] += ["futter", "wasser"]
    elif field == "pts":
        st["pts"] += PRIZE_PTS
        res["pts"] = PRIZE_PTS
    elif field == "egg":
        if any(p["step"] == 0 for p in st["pets"].values()):
            if add_item(st, "wachs_l"):  # an egg is already waiting: a big growth pill instead
                res["items"].append("wachs_l")
            res["instead"] = True
        else:
            eid = new_id()
            st["pets"][eid] = new_egg(datetime.combine(today, datetime.min.time()))
            res["egg"] = eid
    elif field == "dev":
        st["luck"]["dev"] = 0
        if add_item(st, DEV_PILL):
            res["items"].append(DEV_PILL)
    elif field == "again":
        st["wheel"] = ""
    if field == "star":
        star = rng.choice(STAR)
        if st["luck"]["fabel"] >= FABEL_PITY_DAYS:
            star = "fabel_egg"
        res["star"] = star
        if star == "fabel_egg":
            st["luck"]["fabel"] = 0
            eid = new_id()
            st["pets"][eid] = new_egg(datetime.combine(today, datetime.min.time()), fabel=True)
            res["egg"] = eid
        elif star == "artefact" and any(not st["inv"].get(a) for a in ARTEFACTS):
            it = rng.choice([a for a in ARTEFACTS if not st["inv"].get(a)])
            add_item(st, it)
            res["items"].append(it)
        else:  # the jackpot – also when every artefact is already in the inventory (nothing is lost)
            res["star"] = "jackpot"
            st["pts"] += 100
            res["pts"] = 100
    return res


# ------------------------------------------------------------------ what the planer gets
def view(st: dict[str, Any], speed: str = "normal", today: date | None = None) -> dict[str, Any]:
    """A copy for the browser: with the growth needed for the next step and whether the bar is full.

    "spun" is only true on the day of the spin – the wheel is free again on the next planner day."""
    pets = {}
    for k, p in st["pets"].items():
        pets[k] = {**p, "art": dict(art(dict(p))), "need": next_need(p, speed), "ready": ready(p, speed),
                   "v": {n: round(p["v"].get(n, 70)) for n in NEEDS}}
    return {"on": st["on"], "pts": st["pts"], "active": st["active"], "pets": pets, "home": home(st), "home_max": HOME_MAX, "inv": dict(st["inv"]), "sleep": [SLEEP_FROM, SLEEP_TO],
            "spun": bool(st["wheel"]) and (today is None or st["wheel"] == today.isoformat()), "wheel_day": st["wheel"], "stats": dict(st["stats"])}
