"""Audit: how the sim's damage mix compares with real Phantom+ matches, per hero and per item, with the model as the
build searches use it (ability landing factors, real-data item factors, counterplay, mechanics, melee by build).

For each player-match in the sample, duel the player's real build (items and net worth at five times drawn from the
player's real damage over the match, see "Whole-match cover" below; 30/60/90% for importers of sim_player,
the player's real hero accuracy and headshot rate) against a real enemy from the same match at the same moment,
with the real mean count of other enemies near the target (Mechanics.extra_targets = mechanics.real_nearby, as the
searches fight; Ricochet and Split Shot hits on them count, and area items' replay-measured extra hits on other
heroes (mechanics.area_extra), since the real damage matrix has every enemy hero),
then compare where the damage comes from with the match's real damage matrix (damage to enemy heroes):

- per hero: share of gun / abilities / items / melee, real vs sim, and the total distance between the two mixes
  (half the sum of absolute share differences: 0 = same mix, 1 = nothing in common);
- per hero and source (each ability, each item): real / sim ratio of (source damage / gun damage);
- per item, item holders only, pooled over heroes: real vs sim (item damage / all the player's damage while the item
  was owned: real damage between buy and sell time from the damage matrix samples, sim damage of the duels whose
  build had the item). Needs a sample with damage_series (fetch_validation.py since 2026-10-24).
  Until 2026-10-26 these divided by gun damage only (AUDIT_NORM=gun still does). The sim follows a player's gun use
  only through build and aim, so builds that barely shoot (spirit Bebop: real gun share while holding Mystic Reverb
  half the sim's) read every item ~1.4x under per gun; per total damage they read ~1.0 (Tankbuster 1.34 -> 0.97).
  Split-half (fit item_landing_heroes.py on one half, audit the other): per-source gap 0.0361 -> 0.0346 and
  0.0331 -> 0.0319. The per-source ratios below stay per gun (whole hero, every player: same fixed point).

Whole-match cover (AUDIT_COVER=1, the default of main): the real mix is the whole match, so the duels cover it too:
duel i at the time the player's cumulative real damage passes (i + u) / 5 of the match total (lane included), and the
sim mix of each fifth of the match is weighted by the real damage in it. Before 2026-10-27 the duels were at 30/60/90%
only and pooled by sim damage, which grows much faster with the phase than real damage (late duels ~13x the lane's,
real ~4x): the whole-match sim mix read like the late game, and a late gun over-shoot had been hiding it (PR #165's
gun slowdown read 0.021 -> 0.028 there, 0.023 -> 0.020 here). Per-duel reweighting to real damage instead was biased
(gun +0.015: ability-heavy duels deal more damage). AUDIT_COVER=0: the old duels at 30/60/90%.
Per fifth (2026-11-08): each hero's mix distance in every fifth (real damage there from the damage series vs that
fifth's duels) and its real-damage-weighted mean (phase_distance), since the whole-match distance lets a fifth where
the sim is over offset one where it is under (validation/README.md "Audit phase weighting, per-fifth gaps").

Unlike landing_rates.py and item_landing.py this fits nothing and writes no model data; it says where the model
is furthest from real games now. Output: validation/damage_audit.json and validation/damage_audit.md.

usage: python3 scripts/damage_audit.py <sample.jsonl.gz> [max_players] [workers] [--badge N]
AUDIT_OUT=path writes path.json/.md instead; AUDIT_HEROES=name,name audits only those heroes' players (a quick
per-hero check: the items tables then pool only them). AUDIT_NORM=gun: items tables per gun damage (before 2026-10-26).
AUDIT_SEED=k: another draw of foes and per-fight draws (k=0 is the default draw), for averaging small samples.
AUDIT_REAL_TIERS=0: fight.ORDER_HEROES' players on the default (median) order instead of their real ability tiers.
AUDIT_TIER_HEROES=name,name: those heroes' players get their real tiers too (what-if before adding a hero to ORDER_HEROES).
AUDIT_LANE_TIER_HEROES=name,name (or all): those heroes' players get their real tiers below fight.LANE_ORDER_SOULS only
(what-if before adding a hero to fight.LANE_ORDER_HEROES). fight.ORDER_WINDOWS heroes' players get real tiers inside
their window. AUDIT_ORDER_WINDOWS=name:low:high;... (all:low:high = every hero not in ORDER_HEROES) adds windows.
AUDIT_AREA_PHASE=0: area abilities without their game-phase term (Mechanics.ability_area_phase).
The sample comes from scripts/fetch_validation.py (e.g. --api 91 5 for Phantom+ of the last 5 days).
"""
import bisect
import collections
import dataclasses
import gzip
import json
import math
import os
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deadsim import Loadout, duel, engine, game  # noqa: E402
from deadsim.abilities import load_heroes  # noqa: E402
from deadsim.fight import LANE_ORDER_SOULS, ORDER_HEROES, ORDER_WINDOWS  # noqa: E402
from deadsim.mechanics import DEFAULT as MECH, RICOCHET_RADIUS, area_extra, real_length, real_nearby  # noqa: E402
from deadsim.accuracy import HEADS, HITS, SHOTS, default_distance, gun_calibrated, hero_default_skill  # noqa: E402
import landing_rates as L  # noqa: E402
from deadsim.heroes import nurse  # noqa: E402

BADGE = 91
HERO_ITEM_MIN = int(os.environ.get("HERO_ITEM_MIN", "20"))
COUNTERPLAY = True   # item_landing.py fits with this off (items uncut) and everything else as the searches fight
PROFILE = False      # scripts/fight_length/profile_check.py: also "_by2s:k" / "_alive:k" (damage, duels going)
LENGTH = True        # damage expected over real fight lengths (mechanics.real_length); --no-length: in full to 20 s
# items tables: item dmg per "total" dmg while owned, or per "gun". The audit itself defaults to total (main); scripts
# that import sim_player for its held rows (item_landing.py, length_factors.py) keep gun, as their factors were fitted
ITEM_NORM = os.environ.get("AUDIT_NORM", "gun")
SEED = int(os.environ.get("AUDIT_SEED", "0"))
REAL_TIERS = os.environ.get("AUDIT_REAL_TIERS", "1") != "0"   # fight.ORDER_HEROES' players with their real ability tiers
# AUDIT_TIER_HEROES=name,name: these heroes' players get their real tiers too (a what-if for a hero not in ORDER_HEROES)
EXTRA_TIER_HEROES = {x.strip() for x in os.environ.get("AUDIT_TIER_HEROES", "").split(",") if x.strip()}
AREA_PHASE = os.environ.get("AUDIT_AREA_PHASE", "1") != "0"   # area abilities' extra heroes by phase (Mechanics.ability_area_phase)
ALLY_VAPORS = os.environ.get("AUDIT_ALLY_VAPORS", "1") != "0"   # an allied Nurse's vapors on the real teams (Mechanics.ally_vapors)
ITEM_PHASE = os.environ.get("AUDIT_ITEM_PHASE") == "1"   # items' damage by phase (Mechanics.item_phase, opt-in)
# both fighters carry the real mean map pickups (Mechanics.map_pickups, on by default); AUDIT_MAP_PICKUPS=0 turns them off
MAP_PICKUPS = {"1": True, "0": False}.get(os.environ.get("AUDIT_MAP_PICKUPS", ""))
# whole-match cover (main sets AUDIT_COVER=1; importers of sim_player keep the duels at L.FRACS): COVER_DUELS duels per
# player-match at times drawn from the player's real damage over the match, the sim mix of each fifth of the match
# weighted by the real damage in it
COVER_DUELS = 5
COVER_BINS = 5
_sk = {}


def sim_sources(r, key, exp=True):
    """The duel's damage to enemy heroes by source (key maps a sim source to the audit's name): the main target's,
    Ricochet / Split Shot hits on the other enemies near it, and area items' real extra hits on other heroes
    (x mechanics.area_extra, area_hits.json). exp: expected over real fight lengths (= in full when the duel's
    mechanics have no fight_length), else every hit in full."""
    d = collections.Counter()
    for k, v in (r.a_exp if exp else r.a_dmg).items():
        d[key(k)] += v * (1.0 + (area_extra(k) or 0.0))
    for k, v in (r.a_splash_exp if exp else r.a_splash).items():
        d[key(k)] += v
    return d


def skill_of(p):
    """The search's skill for the hero (landing factors, counterplay, melee by build), with the player's real aim."""
    hid = p["hero_id"]
    if hid not in _sk:
        _sk[hid] = hero_default_skill(game().hero(hid).name, badge=BADGE, counterplay=COUNTERPLAY)
    sk = _sk[hid]
    c = p["custom"]
    shots, hits = c.get(SHOTS, 0), c.get(HITS, 0)
    if L.own_aim(p) and not gun_calibrated(hid):   # Danny's API shots are a partial count: keep the replay fit
        sk = dataclasses.replace(sk, accuracy=hits / shots, headshot=c.get(HEADS, 0) / max(1, hits))
    return sk


def kind(key, G, classes):
    if key == "GUN":
        return "gun"
    if key == "MELEE":
        return "melee"
    if key.startswith("upgrade_") or key.lower() in G.items_by_name:
        return "item"
    if key in classes or (key in L.ALIASES.values() and key not in L.ENEMY_BOOKED):
        return "ability"
    return "other"


# AUDIT_LANE_TIER_HEROES=name,name (or "all"): those heroes' players get their real tiers in the lane only (net worth
# below fight.LANE_ORDER_SOULS), a what-if before adding a hero to fight.LANE_ORDER_HEROES
_lt = os.environ.get("AUDIT_LANE_TIER_HEROES", "")
EXTRA_LANE_HEROES = {x.strip() for x in _lt.split(",") if x.strip()}


# AUDIT_ORDER_WINDOWS=name:low:high;... (or all:low:high for every hero not in ORDER_HEROES): fight.ORDER_WINDOWS
# what-if (the sim follows the median order there; with AUDIT_REAL_TIERS=0 that is what the audit duels too)
for _w in filter(None, os.environ.get("AUDIT_ORDER_WINDOWS", "").split(";")):
    _n, _lo, _hi = _w.rsplit(":", 2)
    for _name in ([h.name for h in game().heroes.values() if h.name not in ORDER_HEROES] if _n == "all" else [_n]):
        ORDER_WINDOWS[_name] = (float(_lo), float(_hi))


# AUDIT_TIER_MEAN=name:limit:class,class;... adds fight.TIER_MEAN_HEROES rows; AUDIT_TIER_MEAN_FILE=path reads the mean tiers from
# there (scripts/tier_mean.py --parity: fit on one half of the matches, audit the other)
import deadsim.fight as _F  # noqa: E402
for _w in filter(None, os.environ.get("AUDIT_TIER_MEAN", "").split(";")):
    _n, _lim, _cls = _w.split(":")
    _F.TIER_MEAN_HEROES[_n] = (float(_lim), tuple(_cls.split(",")))
if os.environ.get("AUDIT_TIER_MEAN_FILE"):
    _F.TIER_MEAN_FILE = os.environ["AUDIT_TIER_MEAN_FILE"]


def _lane_tiers(name, souls):
    if souls is None:
        return False
    w = ORDER_WINDOWS.get(name)
    if w is not None and w[0] <= souls < w[1]:
        return True
    if souls >= LANE_ORDER_SOULS:
        return False
    return name in EXTRA_LANE_HEROES or ("all" in EXTRA_LANE_HEROES and name not in ORDER_HEROES)


def real_tiers(p, t, souls=None):
    """Loadout tiers / unlocked from the player's real ability events up to t (sample items: an ability id's first
    buy unlocks it, each later one is an upgrade), for heroes in fight.ORDER_HEROES (their default order is the
    median one; the audit gives their players their own); {} for the rest (default order) or AUDIT_REAL_TIERS=0."""
    G = game()
    h = G.hero(p["hero_id"])
    if not REAL_TIERS or (h.name not in ORDER_HEROES and h.name not in EXTRA_TIER_HEROES
                          and not _lane_tiers(h.name, souls)):
        return {}
    ids = [ab.id for ab in h.abilities]
    tiers, unlocked = [0] * len(ids), [False] * len(ids)
    for i, bt, _, _ in sorted(p["items"], key=lambda x: x[1]):
        if i in ids and bt <= t:
            k = ids.index(i)
            if unlocked[k]:
                tiers[k] = min(3, tiers[k] + 1)
            else:
                unlocked[k] = True
    return {"tiers": tiers, "unlocked": unlocked}


DEFAULT_FRACS = L.FRACS


def cover_bin(frac):
    return min(COVER_BINS - 1, int(frac * COVER_BINS))


def cover_fracs(m, p):
    """COVER_DUELS duel times (fractions of the match) drawn stratified from the player's real damage to enemy heroes:
    duel i where the cumulative damage passes (i + u) / n of the match total; None without damage_series."""
    real = L.real_gun_series(m, p, gun_only=False)
    T = m["duration_s"]
    if real is None or real(T) <= 0:
        return None
    rnd = random.Random(m["match_id"] * 7 + p["slot"] + SEED * 1000003)
    out = []
    for i in range(COVER_DUELS):
        q, lo, hi = (i + rnd.random()) / COVER_DUELS * real(T), 0.0, T
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if real(mid) < q else (lo, mid)
        out.append(0.5 * (lo + hi) / T)
    return out


def real_bins(m, p):
    """The player's real damage to enemy heroes in each COVER_BINS-th of the match, or None."""
    real = L.real_gun_series(m, p, gun_only=False)
    if real is None:
        return None
    T = m["duration_s"]
    return [real((b + 1) / COVER_BINS * T) - real(b / COVER_BINS * T) for b in range(COVER_BINS)]


def real_source_bins(m, p, classes):
    """The player's real damage by source (real_key) in each COVER_BINS-th of the match, or None."""
    times, ser = m.get("damage_times"), p.get("damage_series")
    if not times or not ser:
        return None
    T, xs = m["duration_s"], [0.0] + list(times)
    edges = [b / COVER_BINS * T for b in range(COVER_BINS + 1)]
    pos = []   # (index j, weight w) of each edge on the sample grid: value = y[j-1] + w (y[j] - y[j-1])
    for x in edges:
        j = min(len(xs) - 1, max(1, bisect.bisect_left(xs, x)))
        pos.append((j, min(1.0, max(0.0, (x - xs[j - 1]) / max(1e-9, xs[j] - xs[j - 1])))))
    out = [collections.Counter() for _ in range(COVER_BINS)]
    for k, arr in ser.items():
        if k in L.CATEGORY:
            continue
        ys = [0.0] + list(arr)
        cum = [ys[j - 1] + w * (ys[j] - ys[j - 1]) for j, w in pos]
        rk = L.real_key(k, classes)
        for b in range(COVER_BINS):
            out[b][rk] += cum[b + 1] - cum[b]
    return out


def phase_gaps(sim_bin, real_src_bin, G):
    """{hero id: (per-fifth mix distance list (None without duels or real damage), real-damage-weighted mean)}: the
    whole-match distance lets a fifth where the sim is over offset one where it is under; this one doesn't."""
    out = {}
    for hid in {h for h, _ in sim_bin}:
        classes = {ab.class_name for ab in G.hero(hid).abilities}
        dists, num, den = [], 0.0, 0.0
        for b in range(COVER_BINS):
            sc, rc = sim_bin.get((hid, b)), real_src_bin.get((hid, b))
            if not sc or not rc or sum(rc.values()) <= 0:
                dists.append(None)
                continue
            rm, sm = mix(rc, G, classes), mix(sc, G, classes)
            d = 0.5 * sum(abs(rm[k] - sm[k]) for k in rm)
            dists.append(round(d, 3))
            w = sum(rc.values())
            num, den = num + w * d, den + w
        out[hid] = (dists, round(num / den, 3) if den else None)
    return out


def cover_mix(sim_bin, real_bin):
    """{hero: Counter source -> damage}: each fifth's sim mix (pooled by sim damage inside it) x the real damage in that
    fifth. A fifth without sim duels (rare: duels follow the real damage) is left out, the shares come from the rest."""
    out = collections.defaultdict(collections.Counter)
    for (hid, b), c in sim_bin.items():
        st = sum(c.values())
        if st > 0:
            for k, v in c.items():
                out[hid][k] += real_bin[hid, b] * v / st
    return out


def sim_player(job, both=False):
    """(hero id, sim damage by source, {item: [item dmg, gun or all dmg (ITEM_NORM)] of the duels holding it});
    both=True: each of the two as a pair (expected over real fight lengths, in full) from the same duels
    (scripts/fight_length)."""
    m, slot = job
    G = game()
    load_heroes()
    me = next(p for p in m["players"] if p["slot"] == slot)
    foes = [p for p in m["players"] if p["team"] != me["team"] and p["hero_id"] in G.heroes]
    h = G.hero(me["hero_id"])
    names = {ab.name: ab.class_name for ab in h.abilities}
    rnd = random.Random(m["match_id"] * 31 + slot + SEED * 1000003)
    out, out_u = collections.Counter(), collections.Counter()
    held = collections.defaultdict(lambda: [0.0, 0.0])   # item class -> [sim item dmg, sim gun/all dmg] in duels holding it
    held_u = collections.defaultdict(lambda: [0.0, 0.0])
    # cover mode: every duel's damage is tagged with its fifth of the match (main weights the fifths by real damage);
    # a player without damage_series keeps the 30/60/90% duels, tagged the same way
    tag = os.environ.get("AUDIT_COVER") == "1" and L.FRACS == DEFAULT_FRACS and not (PROFILE or both)
    fracs = cover_fracs(m, me) if tag else None
    for frac in fracs or L.FRACS:
        t = m["duration_s"] * frac
        items, souls = L.build_at(me, t)
        foe = rnd.choice(foes)
        fitems, fsouls = L.build_at(foe, t)
        a = Loadout(h.name, items, souls=souls, skill=skill_of(me), **real_tiers(me, t, souls))
        b = Loadout(foe["hero_id"], fitems, souls=fsouls, skill=skill_of(foe), **real_tiers(foe, t, fsouls))
        try:
            team = lambda pl: {G.hero(x["hero_id"]).name for x in m["players"]   # noqa: E731
                               if x["team"] == pl["team"] and x["hero_id"] in G.heroes}
            vapors = (nurse.ally_vapors_share(team(me), h.name), nurse.ally_vapors_share(team(foe), G.hero(foe["hero_id"]).name)) \
                if ALLY_VAPORS else (0.0, 0.0)
            mech = dataclasses.replace(MECH, extra_targets=real_nearby("extra", RICOCHET_RADIUS, souls), ally_vapors=vapors,
                                       ability_area_phase=MECH.ability_area_phase and AREA_PHASE,
                                       map_pickups=MECH.map_pickups if MAP_PICKUPS is None else MAP_PICKUPS,
                                       item_phase=MECH.item_phase or ITEM_PHASE,
                                       fight_length=real_length(souls) if LENGTH else None)
            r = duel(a, b, distance=default_distance(h.name), max_time=L.FIGHT_TIME, rng=random.Random(rnd.random()),
                     mechanics=mech)
        except Exception as e:  # noqa: BLE001
            out["_err:" + type(e).__name__ + ":" + str(e)[:80]] += 1
            continue
        if PROFILE:
            for k, v in r.a_by_2s.items():
                out[f"_by2s:{k}"] += v
            for k in range(int(math.ceil(r.time / 2))):
                out[f"_alive:{k}"] += 1
            # opener timing (scripts/fight_length/opener_timing.py): first hit of each held source, 0.5 s buckets,
            # "_fu" used in the bucket, "_fc" duel over in the bucket without a use
            first = {}
            for k, v in r.a_first.items():
                key = L.sim_key(k, names, G)
                first[key] = min(v, first.get(key, v))
            have = set(names.values()) | {G.items[i].class_name for i in items} | set(first)
            for key in have:
                if key in ("GUN", "MELEE"):
                    continue
                if key in first:
                    out[f"_fu:{key}:{min(40, int(max(0.0, first[key]) / 0.5))}"] += 1
                else:
                    out[f"_fc:{key}:{min(40, int(r.time / 0.5))}"] += 1
            for (k, b), v in r.a_src_2s.items():
                out[f"_s2:{L.sim_key(k, names, G)}:{b}"] += v
            # cast timing (scripts/cast_timing/fit_cast_timing.py): first cast of each unlocked ability, "_cu" cast in
            # the 0.5 s bucket, "_cn" duel over in the bucket without a cast
            for cls in r.a_castable:
                if cls in r.a_cast_first:
                    out[f"_cu:{cls}:{min(40, int(max(0.0, r.a_cast_first[cls]) / 0.5))}"] += 1
                else:
                    out[f"_cn:{cls}:{min(40, int(r.time / 0.5))}"] += 1
                if cls in r.a_cast_first and cls in first and first[cls] >= r.a_cast_first[cls]:
                    # "_lg" first hit after the first cast, 0.25 s buckets (charge-up, fuse, travel)
                    out[f"_lg:{cls}:{min(40, int((first[cls] - r.a_cast_first[cls]) / 0.25))}"] += 1
        for o, hd, exp in ((out, held, True), (out_u, held_u, False)) if both else ((out, held, True),):
            d = sim_sources(r, lambda k: L.sim_key(k, names, G), exp)
            o.update({f"{cover_bin(frac)}|{k}": v for k, v in d.items()} if tag else d)
            for i in items:
                c = G.items[i].class_name
                hd[c][0] += d.get(c, 0.0)
                hd[c][1] += d.get("GUN", 0.0) if ITEM_NORM == "gun" else sum(v for k, v in d.items() if k[0] != "_")
    if both:
        return me["hero_id"], (dict(out), dict(out_u)), (dict(held), dict(held_u))
    return me["hero_id"], dict(out), dict(held)


LABEL_NEW_MIN = 0.002    # share of all real damage for an unknown API label to be flagged
LABEL_REAL_MIN = 0.01    # share of a hero's real damage the sim books nothing under
LABEL_SIM_MIN = 0.02     # share of a hero's sim damage the real matches book nothing under
LABEL_HERO_MIN = 40      # players of the hero for its per-hero label checks
# real labels the sim leaves out on purpose: the zip line's ability (map traversal damage, ~0.2% of all damage)
LABEL_UNMODELED = frozenset({"citadel_ability_zip_line"})
# (hero, label) disagreements already known, not alerted again: Graves's Split Shot holders book no Split Shot damage
# in the API (0 over 207 holders in November, 404 in December) while the sim deals ~2% of her damage under it; whether
# the game books the copies as gun or Split Shot doesn't work with her gun is open (found 2026-12-27)
LABEL_KNOWN = frozenset({("Graves", "upgrade_split_shot")})


def label_alerts(raw_labels, heroes, G):
    """Damage labels the sim and the API's damage matrix disagree on, as when the API renamed or folded sources
    (December 2026: Escalating Exposure, Bloodscent, Rabbit Hex... folded into the hits they amplified, Riposte got
    its own damage): labels the game data has no item or ability for, sources real players deal that the sim books
    nothing under, and sources the sim deals that the real matches have none of. Each is [{"kind", "hero", "label",
    "real", "sim", "text"}]; scripts/drift_check.py fails the weekly check on any."""
    known = (set(G.items_by_class) | {ab.class_name for h in G.heroes.values() for ab in h.abilities}
             | set(L.ALIASES.values()))
    tot = sum(v for k, v in raw_labels.items() if k not in L.CATEGORY) or 1.0
    out = []
    for k, v in raw_labels.most_common():
        if k in L.CATEGORY or v / tot < LABEL_NEW_MIN:
            continue
        if k.startswith("citadel_weapon") or "_primary_weapon" in k or "ability_melee_" in k:
            continue
        if not any(k == c or k.startswith(c + "_") for c in known) and k not in L.ENEMY_BOOKED | LABEL_UNMODELED:
            out.append({"kind": "unknown", "hero": None, "label": k, "real": round(v / tot, 4), "sim": None,
                        "text": f"{k}: {v / tot:.2%} of all real damage, no item or ability of that name in the game data"})
    for hn, h in heroes.items():
        if h["players"] < LABEL_HERO_MIN:
            continue
        for k, v in h["sources"].items():
            if k in L.ENEMY_BOOKED or (hn, k) in LABEL_KNOWN:   # enemy Shiv's / Nurse's damage: depends on the foes
                continue
            if v["real_share"] >= LABEL_REAL_MIN and v["sim_share"] == 0:
                out.append({"kind": "sim_missing", "hero": hn, "label": k, "real": v["real_share"], "sim": 0.0,
                            "text": f"{hn} {v['name']}: real {v['real_share']:.1%} of damage, sim books none"})
            elif v["sim_share"] >= LABEL_SIM_MIN and v["real_share"] == 0:
                out.append({"kind": "real_missing", "hero": hn, "label": k, "real": 0.0, "sim": v["sim_share"],
                            "text": f"{hn} {v['name']}: sim {v['sim_share']:.1%} of damage, the real matches book none"})
    return out


def mix(c, G, classes):
    tot = sum(c.values()) or 1.0
    k = collections.Counter()
    for s, v in c.items():
        k[kind(s, G, classes)] += v / tot
    return {x: round(k.get(x, 0.0), 4) for x in ("gun", "ability", "item", "melee", "other")}


def main():
    args = sys.argv[1:]
    global BADGE, LENGTH, ITEM_NORM
    os.environ.setdefault("AUDIT_NORM", "total")   # an env var, so spawned workers get it too
    ITEM_NORM = os.environ["AUDIT_NORM"]
    os.environ.setdefault("AUDIT_COVER", "1")
    cover = os.environ["AUDIT_COVER"] == "1" and L.FRACS == DEFAULT_FRACS
    if "--no-length" in args:
        LENGTH = False
        args.remove("--no-length")
    if "--badge" in args:
        i = args.index("--badge")
        BADGE = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    sample = args[0]
    max_players = int(args[1]) if len(args) > 1 else 10 ** 9
    workers = int(args[2]) if len(args) > 2 else os.cpu_count()
    G = game()
    load_heroes()
    real = collections.defaultdict(collections.Counter)
    real_item = collections.defaultdict(lambda: [0.0, 0.0, 0])   # item -> [item dmg, gun/all dmg, holders]
    real_hero_item = collections.defaultdict(lambda: [0.0, 0.0, 0])   # (hero, item) -> the same, per hero
    jobs, real_of, held_of = [], {}, {}
    real_src_bin = collections.defaultdict(collections.Counter)   # (hero, fifth) -> real damage by source
    only = {G.hero(x.strip()).id for x in os.environ.get("AUDIT_HEROES", "").split(",") if x.strip()}
    n_matches = 0
    raw_labels = collections.Counter()   # summed real damage by raw API label, every player (label checks)
    for line in gzip.open(sample):
        m = json.loads(line)
        n_matches += 1
        for p in m["players"]:
            raw_labels.update(p["damage_sources"])
            if p["hero_id"] not in G.heroes or not L.gun_known(p) or (only and p["hero_id"] not in only):
                continue
            classes = [ab.class_name for ab in G.hero(p["hero_id"]).abilities]
            d = collections.Counter()
            for k, v in p["damage_sources"].items():
                if k not in L.CATEGORY:
                    d[L.real_key(k, classes)] += v
            real_of[m["match_id"], p["slot"]] = d
            hg = L.held_gun(m, p, ITEM_NORM == "gun")
            if hg is not None:
                held_of[m["match_id"], p["slot"]] = hg
            jobs.append((m, p["slot"]))
    # how the sample books damage amps (engine.AMP_BOOKING): the duels book them the same way; an env var, so the
    # workers get it too. AUDIT_AMP_BOOKING=split|merged overrides the detection.
    amp_mode = os.environ.get("AUDIT_AMP_BOOKING") or L.amp_booking_of(raw_labels)
    os.environ["DEADSIM_AMP_BOOKING"] = amp_mode
    engine.set_amp_booking(amp_mode)
    print("amp booking:", amp_mode, flush=True)
    random.Random(1).shuffle(jobs)
    jobs = jobs[:max_players]
    for m, slot in jobs if cover else ():   # the players the duels run for (after max_players)
        p = next(p for p in m["players"] if p["slot"] == slot)
        for b, c in enumerate(real_source_bins(m, p, [ab.class_name for ab in G.hero(p["hero_id"]).abilities]) or ()):
            real_src_bin[p["hero_id"], b].update(c)
    sim = collections.defaultdict(collections.Counter)
    sim_item = collections.defaultdict(lambda: [0.0, 0.0, 0])
    sim_hero_item = collections.defaultdict(lambda: [0.0, 0.0, 0])
    errs = collections.Counter()
    sim_bin = collections.defaultdict(collections.Counter)   # (hero, fifth of the match) -> sim damage by source
    real_bin = collections.Counter()                          # (hero, fifth) -> real damage to enemy heroes
    t0 = time.time()
    with ProcessPoolExecutor(workers) as ex:
        for i, ((m, slot), (hid, d, held)) in enumerate(zip(jobs, ex.map(sim_player, jobs, chunksize=8))):
            rd = real_of[m["match_id"], slot]
            real[hid].update(rd)
            rb = real_bins(m, next(p for p in m["players"] if p["slot"] == slot)) if cover else None
            for k, v in d.items():
                if k.startswith("_"):
                    errs[k] += v
                elif "|" in k:
                    b, kk = k.split("|", 1)
                    sim_bin[hid, int(b)][kk] += v
                else:
                    sim[hid][k] += v
            if rb is not None:
                for b, v in enumerate(rb):
                    real_bin[hid, b] += v
            # holders only, and only damage while the item was owned: real = damage between buy and sell
            # (damage matrix samples), sim = the duels whose build had it
            hg = held_of.get((m["match_id"], slot))
            for it, (si, sg) in held.items():
                if hg is None or hg.get(it, 0) <= 0:
                    continue
                for acc, key, a, b in ((real_item, it, rd.get(it, 0.0), hg[it]), (sim_item, it, si, sg),
                                       (real_hero_item, (hid, it), rd.get(it, 0.0), hg[it]),
                                       (sim_hero_item, (hid, it), si, sg)):
                    row = acc[key]
                    row[0] += a
                    row[1] += b
                    row[2] += 1
            if i % 500 == 0:
                print(f"{i}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
    print("errors:", errs.most_common(10))
    # whole-match cover: the sim's damage per duel grows much faster with the phase than real damage does (late duels
    # ~13x the lane's, real ~4x), so the sim mix of each fifth of the match weighs as much as the real damage in it
    for hid, c in cover_mix(sim_bin, real_bin).items():
        sim[hid].update(c)
    phases = phase_gaps(sim_bin, real_src_bin, G) if cover else {}

    heroes = {}
    for hid in sorted(sim):
        h = G.hero(hid)
        classes = {ab.class_name for ab in h.abilities}
        r, s = real[hid], sim[hid]
        rm, sm = mix(r, G, classes), mix(s, G, classes)
        dist = 0.5 * sum(abs(rm[k] - sm[k]) for k in rm)
        rt, st = sum(r.values()) or 1.0, sum(s.values()) or 1.0
        srcs = {}
        for k in set(r) | set(s):
            rs, ss = r.get(k, 0) / rt, s.get(k, 0) / st
            if max(rs, ss) < 0.01 or k == "GUN":
                continue
            ratio = None
            if r["GUN"] > 0 and s["GUN"] > 0 and s.get(k, 0) > 0:
                ratio = round((r.get(k, 0) / r["GUN"]) / (s[k] / s["GUN"]), 3)
            name = G.items_by_class[k].name if k in G.items_by_class else next(
                (ab.name for ab in h.abilities if ab.class_name == k), k)
            srcs[k] = {"name": name, "kind": kind(k, G, classes), "real_share": round(rs, 4),
                       "sim_share": round(ss, 4), "real_over_sim": ratio}
        heroes[h.name] = {"players": 0, "real_mix": rm, "sim_mix": sm, "mix_distance": round(dist, 3),
                          "sources": dict(sorted(srcs.items(), key=lambda x: -x[1]["real_share"]))}
        if hid in phases:
            heroes[h.name]["fifths"], heroes[h.name]["phase_distance"] = phases[hid]
            if os.environ.get("AUDIT_FIFTH_SOURCES") == "1":   # each fifth's real / sim share of every source >= 1%
                fs = []
                for b in range(COVER_BINS):
                    sc, rc = sim_bin.get((hid, b)), real_src_bin.get((hid, b))
                    st, rt = sum(sc.values()) if sc else 0.0, sum(rc.values()) if rc else 0.0
                    if st <= 0 or rt <= 0:
                        fs.append(None)
                        continue
                    row = {k: [round(rc.get(k, 0.0) / rt, 3), round(sc.get(k, 0.0) / st, 3)] for k in set(rc) | set(sc)}
                    fs.append({k: v for k, v in sorted(row.items(), key=lambda x: -max(x[1])) if max(v) >= float(os.environ.get("AUDIT_FIFTH_MIN", "0.01"))})
                heroes[h.name]["fifth_sources"] = fs
    counts = collections.Counter()
    for (m, slot) in jobs:
        p = next(p for p in m["players"] if p["slot"] == slot)
        counts[p["hero_id"]] += 1
    for hid in sim:
        heroes[G.hero(hid).name]["players"] = counts[hid]

    items = {}
    for it, (ri, rg, n) in real_item.items():
        si, sg, _ = sim_item[it]
        if n < 25 or it not in G.items_by_class or (ri <= 0 and si <= 0):
            continue
        rp, sp = (ri / rg if rg else 0.0), (si / sg if sg else 0.0)
        if max(rp, sp) < 0.01:
            continue
        items[it] = {"name": G.items_by_class[it].name, "holders": n, "real_rate": round(rp, 4),
                     "sim_rate": round(sp, 4), "real_over_sim": round(rp / sp, 3) if sp > 0 else None}

    # the same per hero: the hero table's shares compare the whole real match (early game without the item
    # included) with duels at 30/60/90% of it, which overweights items bought mid-game; this one doesn't
    hero_items = []
    for (hid, it), (ri, rg, n) in real_hero_item.items():
        si, sg, _ = sim_hero_item[hid, it]
        # sim 0: bookkeeping (amps booked under the hit's source) or multi-target items, see validation/README.md
        if n < HERO_ITEM_MIN or it not in G.items_by_class or rg <= 0 or sg <= 0 or si <= 0 or max(ri / rg, si / sg) < 0.02:
            continue
        rp, sp = ri / rg, si / sg
        hero_items.append({"hero": G.hero(hid).name, "item": G.items_by_class[it].name, "holders": n,
                           "real_rate": round(rp, 4), "sim_rate": round(sp, 4),
                           "real_over_sim": round(rp / sp, 3) if sp > 0 else None})
    hero_items.sort(key=lambda x: -abs(math.log(x["real_over_sim"])) if x["real_over_sim"] else -9.0)

    alerts = label_alerts(raw_labels, heroes, G)
    for a in alerts:
        print("LABEL ALERT:", a["text"], flush=True)
    meta = {"sample": os.path.basename(sample), "matches": n_matches, "player_matches": len(jobs),
            "amp_booking": amp_mode, "label_alerts": alerts,
            "duels": f"{len(L.FRACS)} per player-match, {L.FIGHT_TIME:.0f} s max, real builds both sides, "
                     "real nearby enemies (extra_targets)", "item_norm": ITEM_NORM,
            "model": f"hero_default_skill(badge={BADGE}, counterplay=True) with each player's real aim",
            "errors": sum(errs.values())}
    n_all = sum(h["players"] for h in heroes.values()) or 1
    meta["mix_distance_mean"] = round(sum(h["players"] * h["mix_distance"] for h in heroes.values()) / n_all, 4)
    ph = [h for h in heroes.values() if h.get("phase_distance") is not None]
    if ph:   # players-weighted, like mix_distance_mean; see phase_gaps
        meta["phase_distance_mean"] = round(sum(h["players"] * h["phase_distance"] for h in ph) /
                                            (sum(h["players"] for h in ph) or 1), 4)
    out = {"meta": meta, "heroes": dict(sorted(heroes.items(), key=lambda x: -x[1]["mix_distance"])),
           "items": dict(sorted(items.items(), key=lambda x: -x[1]["holders"])), "hero_items": hero_items}
    json.dump(out, open(os.environ.get("AUDIT_OUT", os.path.join(ROOT, "validation", "damage_audit")) + ".json", "w"), indent=1)
    write_md(out)


def fmt_ratio(x):
    return "-" if x is None else f"{x:.2f}"


def write_md(out):
    NORM_COL = "gun" if ITEM_NORM == "gun" else "dmg"
    L_ = ["# Sim vs real damage mix audit", "",
          f"Sample: {out['meta']['matches']} matches, {out['meta']['player_matches']} player-matches "
          f"({out['meta']['sample']}). Model: {out['meta']['model']}. "
          f"Duels: {out['meta']['duels']}.", "",
          "## Heroes by how far the damage mix is off", "",
          "Shares of damage to enemy heroes. Distance = half the summed absolute share gaps (0 = same mix). Per fifth = the "
          "same distance in each fifth of the match (real vs the duels there), and its real-damage-weighted mean: the "
          "whole-match distance lets a fifth where the sim is over offset one where it is under.", "",
          f"Players-weighted mean distance {out['meta'].get('mix_distance_mean', 0):.4f}"
          + (f", per fifth {out['meta']['phase_distance_mean']:.4f}." if "phase_distance_mean" in out["meta"] else "."), "",
          "| Hero | n | gun real / sim | abilities | items | melee | distance | per fifth (mean) |",
          "|---|---|---|---|---|---|---|---|"]
    for hn, h in out["heroes"].items():
        r, s = h["real_mix"], h["sim_mix"]
        fifths = " ".join("-" if d is None else f"{d:.2f}" for d in h.get("fifths", []))
        pd = h.get("phase_distance")
        L_.append(f"| {hn} | {h['players']} | {r['gun']:.2f} / {s['gun']:.2f} | {r['ability']:.2f} / {s['ability']:.2f}"
                  f" | {r['item']:.2f} / {s['item']:.2f} | {r['melee']:.2f} / {s['melee']:.2f} | {h['mix_distance']:.2f} |"
                  f" {fifths} ({'-' if pd is None else f'{pd:.3f}'}) |")
    al = out["meta"].get("label_alerts") or []
    L_ += ["", "## Damage label check", "",
           f"Damage amps booked {out['meta'].get('amp_booking', 'merged')} (engine.AMP_BOOKING, detected from the sample). "
           + ("No label disagreements." if not al else f"{len(al)} label disagreement(s): the API or the game may have "
              "renamed or folded a source, or the sim misses one.")]
    if al:
        L_ += [""] + [f"- {a['text']}" for a in al]
    L_ += ["", "## Sources furthest off (share of hero damage at least 3% in real or sim)", "",
           "real/sim = (real source dmg / real gun dmg) / (sim source dmg / sim gun dmg). Below 1 = the sim overrates "
           "the source against the gun.", "",
           "| Hero | Source | kind | real share | sim share | real/sim |", "|---|---|---|---|---|---|"]
    rows = []
    for hn, h in out["heroes"].items():
        for k, v in h["sources"].items():
            if max(v["real_share"], v["sim_share"]) >= 0.03:
                x = v["real_over_sim"]
                off = abs(math.log(x)) if x else 9.0
                rows.append((off * max(v["real_share"], v["sim_share"]), hn, v))
    for _, hn, v in sorted(rows, key=lambda x: -x[0])[:40]:
        L_.append(f"| {hn} | {v['name']} | {v['kind']} | {v['real_share']:.3f} | {v['sim_share']:.3f} | "
                  f"{fmt_ratio(v['real_over_sim'])} |")
    L_ += ["", "## Items (holders only, all heroes)", "",
           f"Item damage per {'gun' if ITEM_NORM == 'gun' else 'all the player'}'s damage while the item was owned "
           "(players who had it at a sampled point). "
           "real/sim below 1 = the sim overrates the item; above 1 is partly team fights (several heroes hit).", "",
           f"| Item | holders | real per {NORM_COL} | sim per {NORM_COL} | real/sim |", "|---|---|---|---|---|"]
    for k, v in out["items"].items():
        L_.append(f"| {v['name']} | {v['holders']} | {v['real_rate']:.3f} | {v['sim_rate']:.3f} | "
                  f"{fmt_ratio(v['real_over_sim'])} |")
    L_ += ["", f"## Items by hero (holders only, at least {HERO_ITEM_MIN} holders), furthest off first", "",
           "As above, per hero. The source table above compares the whole real match with duels at 30/60/90% of it, "
           "so an item bought mid-game looks overrated there; this table doesn't have that bias.", "",
           f"| Hero | Item | holders | real per {NORM_COL} | sim per {NORM_COL} | real/sim |", "|---|---|---|---|---|---|"]
    for v in out.get("hero_items", [])[:40]:
        L_.append(f"| {v['hero']} | {v['item']} | {v['holders']} | {v['real_rate']:.3f} | {v['sim_rate']:.3f} | "
                  f"{fmt_ratio(v['real_over_sim'])} |")
    open(os.environ.get("AUDIT_OUT", os.path.join(ROOT, "validation", "damage_audit")) + ".md", "w").write("\n".join(L_) + "\n")


if __name__ == "__main__":
    main()
