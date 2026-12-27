# Combat model validation

How far the step 2 fight model (`deadsim`) can be trusted, checked against hand calculations and 400 real
ranked matches (badge 60+, current patch, 2026-10-13; `matches_sample.jsonl.gz`, 4,800 player-matches), and since
2026-10-24 against 600 Phantom+ matches (`phantom_sample.jsonl.gz`, see "Damage mix audit against Phantom+").

## What it is checked against

| Check | Script | Result |
|---|---|---|
| Hand-calculated mechanics (resist stacking, falloff, headshots, reload gaps, CDR, spirit scaling, procs) | `tests/test_mechanics.py` | 19 tests pass |
| Static stats vs in-game stat snapshots (38,587 snapshots, every ~3 min of every match) | `scripts/validate_stats.py` | max health within 1 HP 72%, spirit power exact 74%, weapon damage % exact 72% |
| Real aim inputs | `scripts/build_skill_defaults.py` | per-hero hero-only accuracy / headshot percentiles + fight distance in `data/skill_defaults.json` |
| Damage mix by source (gun, each ability, each item) vs the real damage matrix | `scripts/landing_rates.py` | 119 of 129 abilities within 0.2-2x of real after fixes; gun share within 10 points for 26 of 40 heroes |
| Item proc rates vs wiki per-hero numbers | `tests/test_mechanics.py` | Toxic Bullets build-up within 5% of wiki for Wraith and Ivy |

## Formulas the data pinned down

- **Level:** net worth runs 600 souls ahead of the souls that count toward level, so level = level table at
  (net worth − 600) and boons = level − 1. True level = ability points + 4; this matches 97% of snapshots.
  (The first version used boons = level − 2 from raw net worth, which was right early and one boon short after
  ~15k souls.)
- **Health / spirit / weapon %:** see the docstring of `deadsim/build.py`. The remaining misses are items whose
  bonus is conditional or stacking (Hollow Point, Berserker, Enchanter's Emblem, Cultist Sacrifice, Battle Vest);
  those are handled by item effects in fights, not static stats. In-game spirit power is shown floored.
- **Item proc build-up** (Toxic Bullets, Silencer, Inhibitor, Spiritual Overflow): build-up per bullet =
  BuildUpPerShot% × hero base bullet damage × 1.4 × falloff, fitted to deadlock.wiki's per-hero numbers.
  The raw 1.28%/hit made Toxic Bullets take ~79 hits; real is ~10-20.
- **Burst guns** (Seven, Paradox, Lash, Sinclair): one trigger pull every cycle_time + burst × intra-burst time,
  matching the data's bullets/second (the first version fired twice as fast).
  **Spin-up guns** (McGinnis, Victor) speed up toward their spun-up cycle time while firing.
- **Ability upgrades:** `abilities.json` merged upgrade tiers and lost the flat part when a tier gave both
  "+22 damage" and "+0.2 spirit scaling" (63 abilities). `deadsim/data.py` now rebuilds upgrades from
  `raw/items.json` with their types; `CastCtx.val()` applies scale upgrades.

## Real damage mix and ability landing rates

The Deadlock API has no per-ability hit/miss data. Instead `scripts/landing_rates.py` replays each player's real
build (items and net worth at 30/60/90% of the match, real gun accuracy and headshot rate) against a real enemy
from the same match at the same moment, with abilities always landing, and compares each ability's damage
relative to gun damage with the real damage matrix:

    landing = (real ability dmg / real gun dmg) / (sim ability dmg / sim gun dmg)

Output: `data/landing_rates.json` (per hero, per ability) and `damage_shares.json` (real vs sim share of every
source). Median landing is 0.59. `Skill.ability_landing` applies the factors in fights;
`accuracy.hero_default_skill(hero)` loads them by default (`landing=False` to turn off).

What the factor contains, so it is not read as pure aim: missed skillshots, partial time in zones and DoTs,
casts on creeps, and the fact that every sim duel starts with all cooldowns ready while real match totals
include gun time spent waiting on cooldowns. Long-cooldown ultimates therefore come out low (0.2-0.4) even when
modeled correctly. Factors above 1 are mostly abilities that hit several heroes in real team fights
(Pocket Barrage 1.7, Shiv Slice and Dice 1.5, Celeste Shining Wonder 1.4).

The comparison found and fixed real bugs in about 20 heroes (examples: Haze Fixation proc dealing 40 × spirit,
Shiv knife bleed at 12 × spirit, Paige +1400% fire rate, Doorman barrier × spirit, Kelvin and Holliday scaling
counted twice, ultimates that never came into range at duel distance, damage booked under the wrong name).

## Items

`item_shares.json` compares each item's share of all hero damage, real vs sim. After the build-up fix Toxic Bullets
went from 0% to 0.83% (real 0.67%); Headhunter 0.67% vs 0.55%, Tankbuster 1.5% vs 2.5%, Spirit Burn 0.43% vs
0.58%. Underrated: Torment Pulse (0.28% vs 1.12%), Mystic Reverb (0.10% vs 0.54%), Capacitor (0.11% vs 0.72%).
Those handlers should be reviewed before build search leans on them.

Mystic Shot (sim 0.67% vs real 0.34%) was fixed 2026-10-14. Measured as Mystic Shot / gun damage to enemy heroes
while the item is held (full damage matrix of 80 matches, 126 holders): real 0.32, sim 0.45. Per-proc damage and the
8 s cooldown match the game data; the gap was that every sim fight opened with the proc ready, while in real games
62% of Mystic Shot damage lands on creeps and troopers, so the cooldown is usually part spent when a hero fight
starts. Its cooldown now starts mid-cycle (random point with an rng), giving 0.31. Other cooldown-gated on-hit procs
start ready too, but they come out underrated, so they were left alone.

Coverage: 115 of 173 shop items have an effect handler on top of their always-on stats (37 of 50 actives); the
rest are pure stat items or effects with no value in a fixed-distance 1v1 (list at the top of
`deadsim/items_fx_extra.py`). Proc thresholds are read from the game data (Mystic Burst 80, Tankbuster 165 damage
per ability hit). Outgoing healing amp (Healing Booster, Healing Tempo) applies to ability heals, lifesteal and
item heals; regen amp to regen.

## Melee

The API has no melee hit counts, so `scripts/landing_rates.py --fit-melee` fits each hero's landed basic melee
hits per second (`data/melee_rates.json`) so that sim melee/gun damage matches the real damage matrix. It
converged in 3 passes. Abrams lands 0.29 rotation melees/s plus a heavy melee after every Shoulder Charge that
connects (melee is 40% of his real damage), Billy 0.22, Venator 0.19, Drifter
0.16, Apollo 0.12, and the median hero 0.03. Assumptions: 30% of melees are heavy; a light melee stops the
gun for 0.6 s and a heavy for 1.1 s. Melee items have handlers: Melee Charge, Crushing Fists, Spirit Snatch,
Spirit Strike, Lifestrike, Melee Lifesteal. `accuracy.hero_default_skill` loads the rate; users can set their own
with `hero_default_skill(hero, melee_rate_override=0.5, heavy_share=0.4)` (or `Skill(melee_rate=..., heavy_share=...)`).
`Skill.combo_melee` (on by default) adds Abrams' charge into heavy melee combo on top of the rate.

### Melee rates refit to the audit

`landing_rates.py` fits in its own model (abilities at 100%, no mechanics, the older all-ranks sample), so by
2026-10-26 some heroes' rates were stale in the model the searches use: in the damage audit Paradox meleed 1.6x his
real melee/gun damage (0.63x), Bebop 1.3x, while Kelvin, McGinnis and Violet meleed half or less. Hit sizes are not
the cause: every hero's light melee in the replays is 0.93-1.03x the sim's formula (`scripts/mechanics/melee_scaling.py`).
`scripts/melee_audit_fit.py` scales a hero's rate by the audit's MELEE real/sim (2 rounds). Split-half (fit on even
match ids, audit odd, and reverse) kept 11 heroes with a lower mix distance both ways: Paradox (0.030 -> 0.019),
Bebop, Kelvin, Violet, Paige, Mo & Krill, Nurse Harrow, Lady Geist, Rem, Apollo, McGinnis. Infernus, Calico, Grey
Talon, Dynamo, Baba, Wraith and Deadman Danny were worse or flat on one half and keep their rates. Those rows carry
`audit_fit` and a `landing_rates.py --fit-melee` run leaves them alone.

Stale-fit sweep (2026-10-26): Graves had no melee row at all (sim melee 0, real 2.4% of his damage); fitted to
0.020/s, his mix distance 0.039 -> 0.023. Viscous (not tried above) passed split-half (0.063 -> 0.042 / 0.081 ->
0.068 held out) and was refit (0.042 -> 0.024/s, mix 0.066 -> 0.051).

### Stale ability corrections

Most heroes' ability `length_corr` came from `length_factors.py` runs before the later model changes (melee scaling
#107, real cast reader #108, execute timing #113, Paradox pokes #114, melee rates #117). `scripts/ability_corr_heroes.py
--split` refit every hero (43) on one half of the sample (even/odd match ids, 3 rounds) and audited the other half,
both ways, keeping a hero only if the held-out per-source distance fell on both halves and the mix distance rose by at
most 0.002. Only Haze (sources 0.038 -> 0.021 / 0.039 -> 0.024; Bullet Dance corr 1.92 -> 1.48, it dealt 1.25x real)
and Mina (0.046 -> 0.032 / 0.026 -> 0.021; Nox Nostra 2.46 -> 2.00) passed; every other hero was worse or mixed on a
held-out half, so their corrections still fit. Pocket's sources halved both ways but his mix rose 0.005 on one half:
left as is. With the melee rows above and the four heroes' item factors refit once (`item_landing_heroes.py --hero`),
the whole audit on main after #116: mix 0.0274 -> 0.0263, per-source 0.0257 -> 0.0239 (Haze 0.044 -> 0.031, Graves
0.041 -> 0.025, Viscous 0.066 -> 0.051). `analysis/scripts/sim_vs_win.py` 27k all heroes: 0.173 -> 0.172, per item
0.249 -> 0.248 (flat).

### Melee follows the build

The fitted rate is the hero's average player, but players who buy melee items melee more. `scripts/melee_items_fit.py`
replays every player's real build (30/60/90% of the match) at the hero's average rate and compares real melee/gun
damage with the sim's, grouped by how many melee items the player held (Melee Charge, Crushing Fists, Lifestrike,
Melee Lifesteal, Spirit Snatch, Spirit Strike, Rebuttal). The sim already gives those items their per-hit damage, so
what is left is how often the player lands melees. Fit with hero fixed effects (within-hero comparison), 3,600
player-matches, `data/melee_items.json`:

| Melee items held | Gun heroes (rate < 0.08) | Melee heroes (Abrams, Billy, Drifter, Shiv, Calico, Yamato, Venator, Silver, Apollo) |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 1.86x (90% CI 1.49-2.12), **used 1.49x** | 1.07x (0.86-1.41), **used 1x** |
| 2+ | 3.80x (2.53-4.80, 40 players), **used 2.53x** | 1.51x (1.19-2.02), **used 1.19x** |

This compares players who chose melee items with players who didn't, so part of the gap is selection: players who
like to melee buy the items. Fights therefore use each multiplier's 90% lower bound, never below 1 ("used" in the
JSON). That is a conservative middle between "the item changes nothing about how you play" and "you play like
today's holders", and it keeps the thinnest group (gun heroes with 2+ items) from driving build search.

`accuracy.melee_rates_by_items(hero)` turns this into three rates per hero, scaled so the hero's real mix of builds
still averages to its fitted rate (Haze 0.013 / 0.019 / 0.032 hits/s, Abrams 0.256 / 0.256 / 0.304).
`hero_default_skill` stores the multipliers in `Skill.melee_item_mult` and `fight.make_fighter` (duels and team
fights) scales `melee_rate` by the one that matches the build (so a caller's own `melee_rate`, 0 included, is scaled,
never replaced; heroes missing from the fit keep the flat rate), so adding Lifestrike to a build also makes its holder melee more. A user-set
`melee_rate_override` turns this off. `melee_items_fit.py --check` reruns with the used rates: real/sim per group is
then 0.93-1.15 (the conservative bound leaves gun heroes with 2+ items 15% under real); with the average rate it
was up to 1.9x off.

Items with MeleeDistanceScale lunge heavy melees that much farther (game data: Melee Charge 50%, Crushing Fists 60%,
Runed Gauntlets 150%; the largest held counts): with movement on,
a chaser lands heavies on a runner from that much farther (`mechanics.melee_reach`). Lifestrike's slow was
already in the movement model.

`scripts/melee_value.py` measures what melee is worth on real builds: real mid/late-game snapshots of each
hero against real enemies from the same match, 30 s duels. It compares the hero's real melee rate vs none,
and each melee item vs a same-cost non-melee item on the same cases (`melee_value.json`). The HP margin is
(my HP left − enemy HP left) as a fraction of max HP. Rerun 2026-10-24 with build-based melee rates:

| Hero | Win rate from melee | Lifestrike vs Bullet Resilience | Spirit Snatch vs Bullet Resilience | Crushing Fists vs Leech | Melee Charge vs Swift Striker |
|---|---|---|---|---|---|
| Abrams | +19 pts | +0.23 | +0.22 | −0.03 | +0.03 |
| Billy | +13 pts | +0.21 | +0.21 | −0.01 | +0.08 |
| Drifter | +24 pts | +0.12 | +0.07 | −0.20 | +0.01 |
| Calico | +19 pts | +0.07 | +0.07 | −0.14 | +0.04 |
| Shiv | +8 pts | +0.08 | +0.04 | −0.15 | 0.00 |
| Yamato / Apollo / Silver | +9 / +12 / +6 pts | +0.06 / +0.04 / +0.06 | +0.14 / +0.08 / +0.03 | ≈0 | +0.01 to +0.04 |
| Gun heroes (Infernus, Haze, Venator) | 0-5 pts | −0.03 to +0.10 | −0.09 to +0.05 | −0.09 to −0.27 | −0.08 to +0.04 |

Compared with the average-rate version, melee items gained up to ~0.07 of HP margin on most melee heroes (Billy's
Melee Charge +0.03 → +0.08, Spirit Snatch +0.13 → +0.21) and stay behind for gun heroes. Melee Lifesteal and Spirit
Strike stay within ±0.09 of their comparison item. Heavy share (30%) is still an assumption: the API counts parries but not light vs heavy melees.

## Cleanses

Dispel Magic (added 2026-10-14 during step 3): its active purges enemy debuffs and DoTs (`Fighter.dispel`) and heals
250. The AI fires it at once when silenced/disarmed. Against a DoT (>= 2 s left) it fires on only
`Skill.dot_cleanse_share` of DoT episodes (drawn once while some enemy DoT runs and Dispel is ready), `Skill.dot_cleanse_delay` after it lands (reaction: 1.5 s Eternus,
3 s below). Fit (2026-10-24, `scripts/fit_dispel.py`, `validation/dispel/`): in real matches Dispel holders take 85%
of their teammates' Decay damage at Phantom+ (1500 matches, 90% CI 0.81-0.89), 87% at all ranks, 91% at Eternus+
(175 matches, CI 0.77-1.07), from `damage/scripts/decay_vs_dispel.py` with the right-aligned damage-matrix read (the
first run read arrays from the start and got 1.00). Real (Decay, Dispel) holder item snapshots from the same matches,
dueled with and without Dispel (the holder can't die, like a fixed real window), give that ratio at share 0.26
(Phantom+, CI 0.19-0.33) and 0.16 (all ranks); Eternus+ (0.13, CI 0.00-0.34) is too thin and uses the Phantom+ share.
Cleansing every DoT at the old rank timings gave 0.35
(3 s) and 0.26 (1.5 s). A share, not a longer delay, so short DoTs (burns, Toxic Bullets) can still be cleansed. Which
DoTs get cleansed is a deterministic Bernoulli started at `Skill.fight_phase`, so the overall score's spread fight
phases cleanse the first DoT in exactly that share of fights. 13-17% of ranked players hold it from
27k souls up, so DoT builds (Decay, Toxic Bullets, burn abilities) were overvalued before.

Per enemy source (2026-10-24, `counters/scripts/cleanse_real.py`, Phantom+, 2200 matches with a Dispel holder, 5400
Infernus windows): the same pairing for every enemy damage source, ratio = holders / teammates without Dispel.
Holders get shot more by Infernus (gun 1.16, Napalm 1.17), so read each source against those: **Afterburn 0.73
(0.63 of Napalm)**, **Toxic Bullets 0.70 (0.61 of Infernus' gun; 0.68 of gun from every dealer)**, Escalating
Exposure 0.72, Decay 0.80 of gun, Crow Familiar 0.86 and Fire Scarabs 0.87 of their owners' gun, Flame Dash's ground
trail 1.03 (not purged). Holders die 21% less to Infernus (kills per window 0.79) and 11% less to anyone. So players
spend Dispel on the DoTs an enemy's gun keeps re-applying, and much less on Decay. Model since then:
- Hero DoTs that tick on their own (Afterburn, Crow Familiar's bleed, Fire Scarabs) register with
  `CastCtx.dot_track` and stop on a purge (`dot_live`); before, Dispel could not touch them, so it had no value
  against Infernus (counter sim: -0.03 extra vs Infernus at 27k, +0.24 after).
- Build-up DoTs (Afterburn and Toxic Bullets, `buildup=True`) draw with `Skill.dot_cleanse_share_buildup`, fitted
  by `scripts/fit_dispel_buildup.py` to Afterburn / Napalm (`validation/dispel/buildup_fit_91.json`): the fit sits
  at its ceiling, 1.0. Even cleansing every one, the 30 s fixed-window duel removes only 25% of Afterburn (real 37%):
  Infernus re-ignites within seconds and Dispel has a 45 s cooldown, while a real 3-minute window holds several
  short fights (a 13 s duel removes 30%). So 1.0 is a lower bound, not a measured share, and Dispel's value
  against Infernus (+0.24 extra in the counter sim) is the most this model can give, still short of real. Other
  DoTs keep `dot_cleanse_share` (Decay fit). Only Phantom+ is measured, so every badge uses it.
- Toxic Bullets check (same duel design, 300 real (Toxic holder, Dispel holder) snapshot pairs, Toxic damage per
  gun damage, Dispel holder vs the same build without Dispel): 0.98 at the Decay share it had before, 0.92 at the
  build-up share of 1.0; real 0.68. So moving it to the build-up share goes toward real and still falls short. A
  Toxic Bullets build loses about 6% of its Toxic damage against Dispel holders (13-17% of players from 27k up).
- Dispel purges Afterburn's build-up meter too.

Counterspell, same pairing (`cleanse_real.py Counterspell`, 2200 matches, 62k windows): ability damage taken 0.965
for non-ultimates and 0.98 for ultimates vs gun damage 0.96 (Counterspell can't block guns): no measurable block.
Against Lash, the hero that triggers it most (x2.1): Death Slam 1.00 (CI 0.95-1.06), Ground Strike 1.00, Flog 1.00,
and holders die to Lash as often (1.03). A few slow-detonation abilities do drop (Sticky Bomb 0.82, Gloom Bombs 0.73,
Affliction 0.79 of gun), too few casts to move the total. `Skill.spell_parry_rate_ult` (new, ultimates) and
`spell_parry_rate` are fitted by `scripts/fit_counterspell.py` (`validation/counterspell/fit_91.json`, set by
`accuracy.spell_parry_rates` in `hero_default_skill`): both are 0 (was a hand-set 0.05), the grid floor: the real
targets (1.004 non-ult, 1.025 ult, against gun) sit above what a zero rate gives, so the fit clips there and its
"CI" is that clip, not a tight bound. The data says no measurable block, and Counterspell is worth its +50 HP and
spirit power. A parried cast stays blocked for
`mechanics.PARRIED_CAST_SPAN` (3.5 s), so a rate set by hand can block Death Slam, whose slam lands 2.6 s after the
grab (it never could before). So the sim's
verdict that Counterspell is the weakest defensive item per soul matches real Phantom+ play (win edge -0.8 points).

## New mechanics: parry, summons, nearby enemies, movement (2026-10-15)

`deadsim/mechanics.py`, **on by default since 2026-10-16** (`mechanics.DEFAULT = Mechanics()`; it was off while the
step 3 searches ran). Turn off per fight with `duel(a, b, mechanics=None)`, or for everything with
`deadsim.mechanics.DEFAULT = None`. The dummy in `time_to_kill` doesn't run, parry or time Counterspell, and the
survival search runs with movement off (an escape would count as surviving). With it on, `hero_default_skill` landing factors switch to
`data/landing_rates_mech.json` (refit with the mechanics on; median factor x0.97, McGinnis turret x2.3).
Real data: 600 ranked matches (badge 60+, 2026-10-10..13) with full damage matrix and 1 s position/health tracks
(`scripts/mechanics/fetch_mech.py`); every number below is in `validation/mechanics/`. Damage-matrix arrays are
right-aligned (shorter arrays start later); the scripts align them. Ability damage in the matrix barely drops with
Spirit Resilience (-8% for 30% spirit resist), so before/after effects of defensive items are weak and noisy.

| Mechanic | Model | Fitted to | Real | Sim |
|---|---|---|---|---|
| Parry | defender parries `Skill.parry_rate` of incoming heavy melees: attacker stunned 2.75 s, +25% damage taken | team Parry Success vs enemy melee hits (800 teams) | 5% of hero melees parried (90% CI 2.7-7.5%); 75% of parries are vs troopers | 15% of heavies = 5% of melees |
| Rebuttal | on parry: heal + return the parried damage, +30% damage 6 s; holders parry 1.9x | parries per 3 min, holders 0.88 vs 0.47 | 0.06% of hero damage, 45 dmg per 3 min held | 0.02% (underrated ~3x) |
| Counterspell | spell parry timed vs `spell_parry_rate` of enemy aimed casts, blocks that cast for 0.8 s | same-player before/after buying, vs teammates | ability damage taken -4.6% (CI -6.4..-2.6); +50 HP alone explains ~4% (Extra Health -8%) | -2% (rate 0.05) |
| Turrets | McGinnis turrets have HP (100 + 9/boon, 35% spirit resist); the enemy shoots them (see "Targetable summons" for the fit, 2026-10-24) | replays | | turret damage -15%, landing 0.06 -> 0.14 |
| Split Shot | during the active each landed gun bullet adds 0.73 copies on the main target and 0.73 x nearby enemies (at most 1) on others (replays; 2.8 x accuracy before 2026-10-24, see "Vyper") | Split Shot dmg / gun dmg of holders | 0.271 | 0.266 |
| Ricochet | bounces 65% of each gun hit to `Mechanics.extra_targets` nearby enemies (booked as splash) | Ricochet dmg / gun dmg of holders | 0.150 = 0.23 bounces per hit | `extra_targets=0.23` gives 0.145 |
| Escape | below `flee_hp` (0.15) and losing, a fighter stops shooting and runs (sprint after 2 s, dashes); the other chases 85% of the time; escape at 40 m | isolated 1v1s where one side drops below 25% HP (11,720 episodes) | 20% escape, 80% die (of decided) | 21% / 79% |

Escape effect of each item (change in escape share; real is adjusted for hero and 5-min game-time bin, n holders in
brackets; sim adds the item to real builds; base rate 20%):

| Runner item | Real | Sim | Enemy item | Real | Sim |
|---|---|---|---|---|---|
| Warp Stone (312) | +6.5 | +5.3 | Slowing Hex (657) | -1.6 | -4.2 |
| Fleetfoot (753) | +6.0 | +3.5 | Mystic Slow (88) | -4.6 | -4.2 |
| Sprint Boots (335) | +5.6 | +2.5 | Slowing Bullets (77) | -2.7 | -2.4 |
| Enduring Speed (1426) | +3.3 | +3.9 | Cold Front (572) | -0.4 | +0.3 |
| Dispel Magic (690) | +2.8 | +1.6 | Arctic Blast (174) | +1.9 | -1.8 |
| Stamina Mastery (653) | +2.6 | +6.1 | Phantom Strike (62) | -3.1 | -1.7 |
| Extra Health (721, control) | +2.5 | +3.2 | Knockdown (119) | +1.0 | -1.7 |
| Ethereal Shift (45) | +1.2 | +1.2 | Lifestrike (506) | +0.3 | -0.6 |
| Extra Stamina (429) | +0.1 | +1.7 | | | |
| Kinetic Dash (256) | -4.4 | +0.7 | | | |
| Magic Carpet (33) | +14 | +19 | | | |
| Majestic Leap (110) | -15 | +2.5 | | | |

Standard error of the real numbers is about 1.5 pts at n=700, 2.3 at n=300, 4 at n=100. Two fixes came from this table:
Majestic Leap first had an escape leap (sim +74 pts) but real holders escape *less*: it is an engage tool, so it keeps
only its barrier. Warp Stone's full 11 m teleport gave +23; only 30% of it counts as distance (`WARP_AWAY`).

What the new mechanics change on real build pairs (1,138 duels, `impact.txt`): 11% of duels now end in an escape
(no winner), 86% of results are unchanged, 1% flip winner; speed unchanged (~12 ms per 30 s duel).

Limits: parry misses (as frequent as successes) cost nothing; light melees are never parried. McGinnis' sim gun
share stayed ~3% vs 26% real even with every shot on turrets, so her gap is elsewhere (Heavy Barrage locking the gun
at fight start, the fresh-cooldown bias). Summon targeting is now fitted to replays (next section). Nearby enemies only feed Ricochet and Split Shot (AoE abilities already carry
team-fight hits in their landing factors); splash damage never kills anyone and is reported apart
(`FightResult.a_splash`). Hero mobility abilities (grapples, teleports, flight) are not modeled; only items, base
speed, sprint and stamina. Fighters hold their distance unless someone runs, so melee gap-closing is still unvalued.
Ability slows are applied generically from SlowPercent-type properties at spirit accuracy. Real escape episodes are
"no teammate and exactly one enemy within 25 m", which is closer to a 1v1 than a team fight but not the same.

## Targetable summons (2026-10-24)

Which summons can be hurt, and how much enemies go for them, from 160 Phantom+ replays (Oct 20-24, Deadlock API demo
queries; `scripts/summons/fetch_summons.py` pulls each summon entity's spawn, despawn and health plus every hit on it,
`summon_stats.py` -> `validation/summons/summon_stats.json`). A summon counts as killed when the hits on it add up to
its health (the extracts leave `victim_health_new` empty).

Only these summons have health in the replays: Graves' zombies and Ghouls (`CNPC_NecroSkele`, 212 HP at 0-5 min to
~430 late = 180 + 8/boon), Deadheads (24 -> 62 HP = 20 + 1.3/boon), the Borrowed Decree gravestone (100 HP) and
McGinnis' Mini Turrets (131 -> 406 HP). Sinclair's Spectral Assistant, Medicinal Specter, Rat King's banner, The Cube
and Nurse Harrow's leeches sit at 1 HP and never take hero damage; Solomon's pieces, Grey Talon's owl model and the
Goo Ball have none; Rat King's rats (100 HP) and Rem's Helpers are never hit. Vindicta's crow is a projectile, not an
entity with health. So Graves and McGinnis are the only heroes whose summons the sim lets the enemy shoot.

| Summon (n, matches) | Real life (s, median) | Killed by an enemy hero (all / of those a hero hit) | Gun share | Non-gun ratio |
|---|---|---|---|---|
| McGinnis turret (8,199, 43) | 10.5 | 29% / 71% | 0.57 | 0.60 |
| Graves zombie / Ghoul (16,616, 99) | 9.3 | 28% / 58% | 0.67 | 1.15 |
| Deadhead (21,541, 99) | 8.6 | 40% / 90% | 0.50 | 0.14 |
| Gravestone (1,171, 99) | 17.8 | 20% / 83% (median 11 s after landing) | 0 (bullets never hurt it) | 0.05 |

Gun share = enemy gun damage on summons of that kind / (that + enemy gun damage on the owner), while one is alive.
Non-gun ratio = enemy non-gun damage (abilities, items, melee) on them / non-gun damage on the owner in the same
windows: 63% of what turrets take and 72% of what zombies take is area damage, not aimed shots.

Model (`deadsim/mechanics.py`, `data/summon_targeting.json`, refit with `scripts/summons/fit_targeting.py`):
- Each summon has its data health (+ boons). The enemy spends `focus` of its trigger pulls on the oldest living
  summon of each kind, at `acc_mult` x its hero accuracy (assumption: stationary turret 2.5x, walking zombies 2x,
  small flying Deadheads 1x). `focus` is fitted so the sim's gun share matches the real one, over duels of every
  sample McGinnis and Graves player against a real enemy build: turret 0.48, zombie 0.53, Deadhead 0.69.
- Non-gun damage the owner takes also lands on every living summon x its kind's `splash`, fitted the same way
  against the damage all summons of a kind take (turret 0.29, zombie 0.48, Deadhead 0.03, gravestone 0.05). Area
  damage is most of what zombies take in the replays.
- The gravestone can't be shot. Besides splash the enemy breaks it 11 s after it lands, 83% of the time (the real
  rate among gravestones a hero hit), as an expected value: from then on zombie spawns and the aura are scaled by
  0.17 (a single deterministic draw would break it in every fight). Once it is gone no more zombies spawn and the aura stops: in the replays zombie
  spawns drop from 0.46/s to 0.14/s after a gravestone breaks.
- A summon lives at most the real median life of those no hero killed (`life_other_s`: turret 12.8 s, zombie 10.5 s,
  Deadhead 11.1 s, gravestone 18.6 s): troopers and other heroes kill them in real games. Zombies used to live a fixed
  4.5 s (`ZOMBIE_LIFE`, still the value with mechanics off).
- `Skill.summon_focus` (default None) overrides every kind's share; `FightResult.*_summon_kind`,
  `*_hit_while_summon` and `*_summons_out` report what the fit compares.

Fit result (sim vs real): gun share turret 0.57 / 0.57, zombie 0.67 / 0.67, Deadhead 0.47 / 0.50; non-gun ratio within
0.01 for all four. Kill shares in the sim (of all summons spawned in a duel) are turret 61%, zombie 39%, Deadhead 32%
against 71% / 58% / 90% of real ones a hero hit (the gravestone's break is the expected value above). The sim spreads area damage evenly over every
summon, while real damage piles onto a few (a real Deadhead that gets hit at all almost always dies at 50 HP).

Effect on the 252 Graves and 90 McGinnis sample duels (real builds, 30 s): Graves' damage per second -1% (275 -> 271),
win share 69% -> 75% (zombies now live up to 10.5 s instead of 4.5 s and soak shots); McGinnis -18% (65 -> 53), 7% ->
6%. McGinnis' landing factors were not refit: her sim damage mix with mechanics on already matches (turret 45% of her
damage vs 44% real). Graves has no landing factors (his gun
records no accuracy in the data), and his ability mix moved: Borrowed Decree 30% -> 39% (real 29%), Jar of Dead 29%
-> 24% (real 23%), Grasping Hands 28% -> 24% (real 11%); his gun stays at 4% vs 18% real.

## Hero fight patterns (2026-10-16)

Before this the sim cast every ready ability in slot order (1, 2, 3, ult). `deadsim/patterns.py` now gives each hero its
real combo from `data/fight_patterns.json` (on by default; `Skill(fight_pattern=False)` restores slot order):
`order` (cast priority), `ult_after` (the ultimate waits for one of these setup casts, at most 4 s) and `prefight`
(an ability used before the fight; only Mo & Krill have one: Mo arrives under Burrow and spins on the target at t=0,
Burrow's cooldown already running). Each hero file's own conditions (range, health thresholds) still apply.

Sources, scripts in `scripts/fight_patterns/`:
- **Replays** (`fetch_replays.py`, `replay_openers.py`): 158 Phantom+ replays (Oct 13-16) through the Deadlock API demo
  queries (ability cooldown starts = casts, hero-vs-hero damage events). A fight is hero damage to or from the hero
  with gaps under 8 s and at least 300 damage; 235 to 3,719 fights per hero. `order` ranks the abilities cast in at
  least 10% of fights by which usually comes first; `ult_after` lists abilities cast before the ultimate in at least
  60% of fights with one. Per-hero numbers are in each row's `replay` block.
- **Movement** (`fetch_paths.py`, `path_openers.py`): match_paths of 300 Phantom+ matches. Engage abilities show up
  as ability movement at 25-37% of fight starts for Abrams, Kelvin, Vindicta and Grey Talon. Burrow is not flagged
  as ability movement there, so Mo & Krill come from the replays.
- **Guides** (`guide_order`, `engage`, `ult`, `holds`, `notes`, `sources`): web summaries; most guide pages could not
  be opened, so they are reference only. The replays overrule them where they differ, e.g. Seven opens with Power
  Surge rather than Static Charge into Storm Cloud.

Check against the real damage mix (`fit_check.py`, mechanics on): a replay combo is used only when the sim's damage
mix with it fits the real damage matrix within 0.05 of slot order (mean |log landing factor|). Haze, Yamato,
Sinclair and Apollo fit worse with their real order, which points at gaps in those ability models, so they keep slot
order (re-checked under cast timing in "Yamato, Sinclair, Apollo" below). The ultimate stops waiting for its setup when no setup ability is off cooldown, when either side is
below 30% health, or after 4 s. Landing factors were refit for every hero whose fights changed
(`scripts/refit_landing_heroes.py`). `tests/test_patterns.py` pins a few duels with patterns on.

**Yamato, Sinclair, Apollo (2026-10-25, on top of cast timing #86/#90).** `scripts/fight_patterns/combo_check.py`
runs the damage audit's duels per pattern variant and compares the sim's casts with the fight_patterns replays (cast
share weighted by the real chance the fight still goes on, first-cast share, median first cast) plus the audit mix.
- Yamato: Shadow Transformation is not held by cast timing (it is not cast on sight) and came at 1.2 s in 90% of
  fights; it now waits until all the other unlocked abilities are on cooldown: 7.3 s in 36% (replays 9 s, 26%).
  It also casts below 35% health, and 16 s into the fight at the latest (a slow or silenced kit never gets all three
  on cooldown; 12 s cast it in 41% of fights, 16 s gives 36% at 7.3 s with mix 0.019).
  combo_check's survival weight is clamped to [0, 1] and starts at t = 0 for precasts (first-cast shares had gone
  outside [0, 1]).
- Sinclair: Rabbit Hex's damage amp on his own hits is booked under Rabbit Hex (`engine.BOOKED_AMPS`; the mod tag
  carries the caster), as the damage matrix lists ~5% of his damage under it though it deals none itself.
- Acceptance rule under cast timing (fight_patterns.json `_doc`): a replay combo is on when combo_check, with 20+
  audit players with gun data, gives it an ability log error and mix distance no worse than slot order and a timing
  error at least 0.03 better. Sinclair's combo is within noise (20 players: timing 0.429 -> 0.418, log error
  0.146 -> 0.141; the timing error moves ~0.05 between runs) and Apollo's has 6 players and no cast_timing rows (his abilities land at t=0, real 3-5 s in), so
  both keep slot order; the Rabbit Hex booking and the Sinclair refit stay.
- Haze: a Bullet Dance hold on Fixation stacks helped before cast timing, but now compounds with its held cast
  (cast share 0.16 vs real 0.23), so Haze is unchanged.
Refit for Yamato and Sinclair: `refit_landing_heroes.py --iterate 3 --sample validation/phantom_sample.jsonl.gz`, then
`length_factors.py --write --refit --no-cast-timing --hero X`, then `length_factors.py --write --hero X` (keep mode).
Damage mix distance (audit) main (with #91) -> this: Yamato 0.080 -> 0.020, Sinclair 0.027 -> 0.024, Apollo 0.201
(unchanged), Haze 0.043 -> 0.044; other heroes 0.0432 -> 0.0430.
Also fixed: Nurse Harrow's specter heal hook didn't take engine.heal's `origin` (#93), so a lifesteal heal during
Wretched Vapors crashed the duel (103 audit duels on main).

Mo & Krill: Mo is underground when 26% of all fights start, 36% after laning (47% have a Burrow cast in the 10 s
before the first hit), 9-24% in lane. So "most fights" holds for committed mid-game engages more than for lane
trades; the sim models the committed engage. With it, Mo's 5 s damage on a dummy is ~14% higher at 18k souls.
Biggest 5 s damage changes elsewhere at 18k: Venator -26% (Snap Trap before Consecrating Grenade), The Doorman -21%
(Call Bell first), Pocket +10%, Mirage -7%.

Imbue target: with patterns on, imbue items go on the ability real players imbue (`imbue` in fight_patterns.json,
`scripts/fight_patterns/replay_imbues.py`). Quicksilver Reload's bonus is its own damage event on the same tick as the
imbued ability's hit, so each Quicksilver hit names the ability. 12 heroes have enough hits (20+ in 3+ matches); 6
differ from the old "highest base damage" pick: Mo & Krill Scorn (not Burrow, 99.8% of 1307 hits), Infernus Napalm,
Vindicta Crow Familiar, McGinnis Mini Turret, Warden Alchemical Flask, Graves Jar of Dead. An explicit
`Loadout.imbues` still wins.

Imbue evidence also comes from Mercurial Magnum's charge hit (same tick, 40+ damage) and Mystic Reverb's echo
(194 ticks after the triggering hit). Picks need 20+ votes in 3+ matches and an 80% majority. 18 heroes qualify;
9 differ from the old default (also Paradox Kinetic Carbine, Yamato Power Slash, Deadman Danny Chimera Mk1).

Imbue item fixes (2026-10-16):
- Mercurial Magnum's bullet bonus is "+X% Base Bullet Damage" (X = 20 + 0.38 x Spirit Power), not X flat damage.
  Replays: each proc is ~0.4-0.55 x the hero's base bullet damage (Wraith median 4, Warden 11, Holliday 31). The sim
  gave ~10x that; its real-data factor goes from 0.18 to 0.83 after the fix.
- Mystic Reverb's 22% imbued lifesteal never applied: it was added as a 0.01 s mod after engine.damage had already
  applied lifesteal. It now heals on the hit. Its real/sim damage factor drops from 6.5 to 3.6 with the replay imbue
  targets (the rest is its 16 m echo hitting other heroes in team fights).
- data/item_landing.json was refit on the current sim (fight patterns and these fixes); other factors moved by up to
  ~0.1 except Cold Front (2.1 -> 1.7).
- Frostbite Charm and Omnicharge Signet (cost 9999) appear in no real builds and are not modeled.

Scorn healing: Mo's health jumps by 1.20 x (Scorn + Mystic Burst + Quicksilver Reload damage) on the tick Scorn lands
(two Phantom+ replays, pawn health vs same-tick damage events), so Scorn's heal now counts the item procs its hit sets
off. With Mystic Burst + Quicksilver on Scorn at 18k souls, Mo heals 26% more in a 30 s duel vs Abrams (974 -> 1227).

## Haze duels and a real 1v1 benchmark (2026-10-21)

Tyler: the popular Haze build won only 28% of 27k Phantom+ duels, though Haze is a duelist. Findings:

- **Real benchmark** (`analysis/scripts/isolated_kills.py`, out: `analysis/out/isolated_kills.json`): Phantom+
  ranked, 7 days, 21.8k matches. An isolated kill has no other hero death within 15 s; only kills where killer and
  victim net worth are within 10% count (the sim gives both sides the same souls). Haze's share is 0.58-0.62 with no
  net worth filter (5th of 41) but 0.50-0.52 at equal net worth (net worth interpolated between the 3 min snapshots): most of her real edge is out-farming.
- **Gun stayed idle after a cut-short channel** (all heroes): `gun_tick` slept until the lock time it saw, so when a
  channel was interrupted (Bullet Dance stunned, Warden/Dynamo/Kelvin/Bebop/Forge/Shiv channels ended early) the
  gun stayed silent until the old lock end. It now re-checks every `GUN_POLL` = 0.1 s. Haze vs Venator: she was
  silent from 1.6 s (stun over) to her death at 4.3 s.
- **Bullet Dance landing (0.11) cut its damage but kept the full 3.9 s gun lock**, so the ult cost Haze more gun
  damage than it dealt. The factor now shortens the channel (`gun_volley(..., landed=True)` skips the damage scale).
- **Fixation's landing 0.36 was a calibration artifact:** in the calibration duels a full Bullet Dance (perfect
  accuracy) built Fixation stacks, so Fixation looked 2.5x too strong. `landing_rates.py --iterate` fits with the
  current factors applied (`refit_landing_heroes.py --iterate N`); Haze converges to Fixation 1.0, Bullet Dance
  0.17, Sleep Dagger 0.64. Iterating every hero moves many factors (some oddly: Strix Salvo 0.67 -> 0.04, Soul
  Exchange 1.2 -> 2.2) and barely changes the cross-hero fit, so only Haze was refit.
- **Sleep Dagger** now wakes on any damage the sleeping target takes (DoT ticks included), via the new
  `on_any_damage_dealt` ability hook.
- Popular Haze at 27k: 28% -> 35% (18k 39%, 37k 44%).

**Still open, all heroes:** sim duel win rates of the popular builds don't correlate with the real equal-net-worth
isolated-kill shares (Spearman ~0 at 27k). The sim overrates Lady Geist (0.89 vs 0.38 real), Shiv, Deadman Danny,
Silver, Venator, Apollo, Infernus, Seven and underrates Vindicta, Mina, Calico, Wraith, Vyper. Giving ultimates
only their real cast share of fights (15-35%, `fight_patterns.json` replay `cast_share`) did not help (tested,
not kept). The real shares carry gank noise (spread 0.30-0.66 vs sim 0.10-0.91), so check single heroes first.

## Range spread (2026-10-21)

Tyler: range changes all the time in a fight while each hero tries to play at its ideal range. `mechanics.range_drift`
(on by default) models it.

**Real data** (`scripts/range/fetch_paths.py`, `fit_range.py` -> `data/fight_range.json`): 400 Phantom+ matches,
match_paths (1 s positions). A fight second = player in hero combat with the nearest living enemy within 40 m, also in
hero combat; 1v1 = no other enemy or teammate within 25 m. Over 133k 1v1 seconds the distance is lognormal-like around
the hero's median (p25 8.5 m, median 16.2, p75 25.6). A log-distance variogram over 1,766 segments of 10+ s fits an
Ornstein-Uhlenbeck process with log sd 0.76 and time constant 2.1 s: about half to twice the median, re-drawn every
few seconds. Per hero the spread is similar (log sd 0.65-0.87), so one global value is used. Heroes' medians differ
(Billy 10.6 m to Rem 23 m) and both fighters' preferences set a duel's range (fit weights 0.69 own, 0.51 enemy).

**Sim:** the hero's calibrated distance (`skill_defaults.json`, mean of both heroes in duels) is the median, and every
distance effect is the expectation over the spread (`Engine.p_within`, `spread_mean`, `reach_ready`):
- gun falloff and headshot crit bonus: averaged over the spread (crit jointly with falloff);
- Close Quarters / Point Blank and Long Range / Sharpshooter: bonus x share of time inside / outside their range;
  Torment Pulse, aura ticks, Hunter's Aura: x share of time in radius; Stalker and Restorative Locket procs at that rate;
- ability reach (`CastCtx.within`): cast at once, damage x cooldown / (cooldown + expected wait), where the wait is
  walking in when the target is in the 5 m walk-in band and drift time (tau / P(in reach)) beyond it. Range items
  shorten the wait, smoothly. Item actives with a reach (Alchemical Fire, damage actives) wait the expected time.
A single random distance path was tried first and dropped: in a 30 s fight with 8-10 s cooldowns a fraction of a
second decides a whole extra cast, so an item's value on one path swung by +-200 damage (Greater Expansion on Mina:
mean +35, sd 200 over 12 paths). Melee keeps its fitted per-second rate; escapes still move the distance.

**Checks:**
- Real bullet-hit distance histogram ("Outgoing Bullet Dist", creeps included) vs the sim (`range/bullet_dist_check.py`):
  share of hits at 0-10 / 10-20 / 20-30 / 30-40 m is real 0.35 / 0.35 / 0.19 / 0.07, fixed distance 0.17 / 0.79 /
  0.04 / 0, spread 0.34 / 0.33 / 0.16 / 0.17 (the 40 m cap piles the far tail into the last bucket).
- Damage mix (`range/drift_check.py`, each model with its own refit landing factors, `range/refit_landing_drift.py`):
  mean |ln(real/sim)| of ability and melee vs gun ratios 0.073 fixed, 0.076 spread: the same, landing factors absorb
  the average.
- Tradeoff: the spread is not better calibrated than the fixed distance on damage mix (landing factors absorb the
  average either way); what it buys is smooth item values and radius/range items that pay part of the time (item share
  error down, Torment Pulse right). The ability wait `tau / p` is a heuristic, not the OU first-passage time; at
  p near 0 it drives an ability's damage factor towards 0 where fixed distance never cast it.
- Item share of all hero damage (24 items above 0.1%): mean |ln(sim/real)| 0.48 fixed -> 0.42 spread. Torment Pulse
  0.42% -> 1.04% (real 1.12%), Cold Front 0.25% -> 0.49% (real 0.41%); Stalker overshoots (0.48% -> 1.21%, real 0.64%).
- Popular 27k builds on the dummy: median 30 s damage -7% (Lady Geist -26%, Deadman Danny -25%; Vindicta +24%, Victor +22%,
  Calico +15% from Torment Pulse / close-range items). Item value on the dummy (median over heroes): Close Quarters
  +24 -> +80, Sharpshooter +316 -> +320, Long Range +197 -> +154, Point Blank +316 -> +296. Close/long range bonuses use
  the joint expectation with falloff (`Engine.band_corr`): paid where the target actually is, not at the average falloff.

## Damage mix audit against Phantom+ (2026-10-24)

`scripts/damage_audit.py` checks the model as the searches use it (fitted landing factors, item factors,
counterplay, mechanics, melee by build) against a fresh sample: 600 Phantom+ ranked matches of the last 5 days
(`phantom_sample.jsonl.gz`, from `scripts/fetch_validation.py --api 91 5`, 5,115 player-matches). Each player's real
build and real aim duel a real enemy at 30/60/90% of the match; the damage mix (gun / abilities / items / melee) and
every source are compared with the damage matrix. It fits nothing. Output: `damage_audit.md` / `damage_audit.json`.
The sample now also keeps each source's cumulative damage at every damage-matrix sample (`damage_series`), so item
damage can be divided by the gun damage dealt while the item was owned.

Found and fixed:
- **Nurse Harrow** (347 player-matches, 3rd most played) had no landing factors and no melee rate: she is newer than
  the 2026-10-13 sample. Fitted on the Phantom+ sample (Leech Therapy 1.81 / 1.37 with mechanics, Lurking Terrors
  1.37 / 1.18, melee 0.03 hits/s). Mix distance 0.15 -> 0.09.
- **Silver's wolf form** (Go For The Throat, Mauling Leap, Tail Whack) had no landing factors: the game books them
  under their own classes (`ability_werewolf_frenzy`...), which the fit never matched (`landing_rates.ALIASES`). Fitted
  0.5 / 0.47 / 0.8. Mix distance 0.10 -> 0.02.
- **Sinclair's Audience Participation**: the game books the copied ultimate under the enemy hero's class, so the fit
  found no real damage and stored 0.0 (applied as 0.05), and the engine then skipped the factor because the copy is
  named "Audience Participation (X)". Real classes of other heroes now map to it (`landing_rates.COPY_ULT`) and the
  copy uses its factor (`Ability.landing_key`). Small sample (20), still 0.05 off.
- **Ability sub-sources skipped their landing factor**: the fit pools "Setup Bishop squares", "Ira Domini (blessed)",
  "Serrated Knives (rage)", "Mini Turret (wall)"... with their ability, but the engine applied the factor only to the
  exact ability name. With mechanics on, refits had pushed Setup Bishop to 0.02 and Ira Domini to 0.03 to make up for
  it. The engine now falls back to the ability's factor (`engine.damage`); Solomon, Venator, Celeste and Sinclair were
  refit from scratch on the Phantom+ sample. Celeste's Shining Wonder was 1.5 (clipped from 1.9) and is 0.5 now: real
  Phantom+ players get 0.4x of what the sim gave it.
- **Capacitor's shock** never fired for 40 s after its active: both shared one cooldown timer. Real/sim was 4.7, now
  0.99 (Ivy 0.105 -> 0.018, Wraith 0.061 -> 0.012).
- **Siphon Bullets** only lowered the target's max health, so a hurt target lost nothing. The game books the stolen
  health as damage (0.24 per gun damage for holders); the sim now deals it (item factor 0.38).
- **Melee Charge** damage was counted as melee by the fit (`sim_key` matched "melee" before item names).
- **Item factors** (`data/item_landing.json`) were biased low for items bought late: real item damage was divided by
  the whole match's gun damage, while the sim divided by gun damage of the duels holding the item. They also fought
  with abilities always landing, so on-ability procs fired too often. Refit with gun damage while owned and the
  searches' ability factors (`python3 scripts/item_landing.py 4 --sample validation/phantom_sample.jsonl.gz`; ability
  refits: `python3 scripts/refit_landing_heroes.py --sample validation/phantom_sample.jsonl.gz HERO ...`). Applied factors that changed: Scourge 0.63 -> 1,
  Lightning Scroll 0.71 -> 1, Quicksilver 0.86 -> 1, Phantom Strike 0.89 -> 1, Tesla Bullets 0.92 -> 1, Mystic Shot
  0.75 -> 0.91, Headhunter 0.75 -> 0.92, Mercurial Magnum 0.83 -> 0.89, Focus Lens 0.32 -> 0.59 (min holders 40 -> 30
  to keep it; 36 holders, low confidence), Stalker 1 -> 0.77, Capacitor 1 -> 0.95, Siphon Bullets 1 -> 0.38.

Result: the player-weighted mix distance went 0.069 -> 0.051, and no item with 30+ holders is now overrated by more
than 2% except Silence Wave (25 holders, 0.71). What is left in the table is mostly bookkeeping or team fights, not
1v1 damage:
- the game books amp bonuses under the item (Escalating Exposure, Express Shot, Rabbit Hex's amp; Melee Charge and
  Crushing Fists probably their melee bonus too), the sim under the hit. This is why Shiv, Paige, Kelvin, Seven, Victor
  and McGinnis show a lower item share in the sim;
- items and abilities that hit several heroes in team fights come out above 1 and are left alone: Mystic Reverb 3.9,
  Return Fire 3.9, Tankbuster 2.0, Arctic Blast 1.9, Ricochet (0 in a 1v1). Paradox (0.14) and Mo & Krill (0.12)
  are mostly this.
- Graves and Deadman Danny joined the audit on 2026-10-24 once their guns were calibrated from replays (next section).

### Area items' hits on other heroes (2026-10-24)

Mo & Krill's items were all 1.5-2.6x under real (holders only: Torment Pulse 1.87, Tankbuster 2.07, Cold Front 1.65).
Torment Pulse's uptime on the main target is right (real 45% of its pulses land on the fight's main target, sim
47% at his 10 m duel distance), so the gap is the other heroes. In 110 Phantom+ replays (every hero-vs-hero
DamageEvent, kept in the project folder analysis/work/replay_damage; `scripts/team/area_hits.py`) a fight's main
target is the hero who took most of the attacker's gun damage, and per item other / main = damage on every other hero
/ damage on the main target. Single-target gun procs (Toxic Bullets, Mystic Shot) give 0.44 from target switching
alone; an area item's extra hits per main hit is its other / main minus that:

| Item | other / main | extra hits per main hit | position count used before |
|---|---|---|---|
| Mystic Reverb | 1.24 | 0.80 | 0.41 |
| Alchemical Fire | 1.20 | 0.76 | 0.20 |
| Scourge | 0.95 | 0.51 | 0.07 |
| Torment Pulse | 0.89 | 0.45 | 0.06 |
| Capacitor | 0.74 | 0.30 | 0.20 |
| Arctic Blast | 0.71 | 0.27 | 0.21 |
| Cold Front | 0.67 | 0.24 | 0.07 |
| Tesla Bullets | 0.50 | 0.06 | 0.14 |

The position count (team_value.json "positions": other enemies within the radius at 1 s samples, at 27k) misses most
of it for items around the holder: most position fight seconds are approach and poke at 15-20 m, while these items
fire in the brawl. Torment Pulse's other / main is about the same for every holder (Mo & Krill 0.85, Celeste 1.05,
Graves 0.90, Victor 0.77), so one pooled value per item. `data/area_hits.json` (`mechanics.area_extra`) now gives
the overall search's area items their extra damage (position count as fallback) and the audit adds the same to the
sim's item damage. Item factors refit: Mystic Reverb 1.08 -> 0.60, Scourge 1.06 -> 0.70, Capacitor 0.90 -> 0.69,
Torment Pulse 1.33 -> 0.92, Alchemical Fire 1.61 -> 0.92, Cold Front 1.10 -> 0.89, Tesla Bullets 0.96 -> 0.90,
Arctic Blast 1.76 -> 1.38 (unused); every area item's holders-only real / sim is now 1.00-1.03 except Arctic Blast
1.41. In the search (at 27k), an item's value is its duel damage x factor x (1 + extra): Torment Pulse 1.06 -> 1.33
of its duel damage, Alchemical Fire 1.20 -> 1.61, Arctic Blast 1.21 -> 1.27, Cold Front 1.07 -> 1.10, Scourge
1.07 -> 1.06, Tesla Bullets 1.09 -> 0.95, Capacitor 1.08 -> 0.90, Mystic Reverb 1.41 -> 1.08 (the sim's echo on the
main target is too strong). Mo & Krill distance 0.100 -> 0.071;
Victor 0.047 -> 0.065 and Graves 0.091 -> 0.097 (their per-hero Torment Pulse share is now over real, the
whole-match vs mid-game duel bias); player-weighted 0.0446 -> 0.0445. The patch rerun does not refit area_hits.json
(it needs replay queries): rerun area_hits.py on fresh replays after a big patch, then item_landing.py, since the item factors were fitted with these extra hits in the sim.
The extra hits were first one pooled value per item, the same at every net worth; by fight start time they grew
later in the match (Cold Front 0.14 at 0-15 min vs 0.38 at 25+), so early Cold Front or Capacitor builds were
over-valued.

### Extra hits by game phase (2026-10-24)

150 more Phantom+ replays (matches of the validation sample where area items are bought before 20 min; 260 in all,
kept in analysis/work/replay_damage) and each fight's net worth (the match's mean player net worth at the fight's
start, from the sample's per-player stats). Too few area items are bought early to fit each item per phase, so one
phase curve for every area item: per net worth bin (own baseline), every area item's extra damage / what its pooled
extra_per_main predicts, made non-decreasing (pool adjacent violators), linear in ln net worth between bins, flat
outside. `mechanics.area_extra(name, souls)` = pooled value x curve; overall_search.area_damage passes the build's
souls, so the overall search, game paths (3k-50k stages) and lane fights use it. The audit still uses the pooled
value (it compares whole matches).

| fight net worth | 7.5k | 12.6k | 17.4k | 22.4k | 28.5k | 35.6k | 47.4k |
|---|---|---|---|---|---|---|---|
| observed / pooled | 0.21 | 0.72 | 0.93 | 1.24 | 1.07 | 1.11 | 1.15 |
| fit (95% band) | 0.21 (-0.17-0.58) | 0.72 (0.44-0.96) | 0.93 (0.68-1.10) | 1.12 (1.02-1.18) | 1.12 | 1.12 | 1.15 (1.09-1.45) |

The lowest bin is the weak point: its band includes 0 (no extra hits in lane) and reaches ~0.6, so 3k-7k builds' area value (0.21x pooled) is a soft estimate; everything from 12.6k up is clear of 0. A straight line in ln net worth fit worse (it put 0.57 at 7.5k): extra hits are low in lane, rise to ~1.1x by 22k
and stay. Pooled values with 260 replays: Mystic Reverb 0.99, Alchemical Fire 0.94, Scourge 0.62, Torment Pulse
0.48, Capacitor 0.26, Cold Front 0.19, Arctic Blast 0.18, Tesla Bullets 0.07 (110 replays: 0.80 / 0.76 / 0.51 /
0.45 / 0.30 / 0.24 / 0.27 / 0.06). Item factors refit with them (item_landing.py on phantom_sample): Mystic Reverb
0.60 -> 0.54, Alchemical Fire 0.92 -> 0.83, Scourge 0.70 -> 0.65, Capacitor 0.69 -> 0.72, Cold Front 0.89 -> 0.92,
others within 0.02; audit player-weighted distance 0.0445 -> 0.0446. Effect on an item's value in the overall fight
(vs no items, Abrams target): at 6k Cold Front (Kelvin) +0.30 -> +0.22, Capacitor (Seven) +0.57 -> +0.39, Torment
Pulse (Mo & Krill) +0.85 -> +0.69, Alchemical Fire (Infernus) +5.6 -> +3.5; at 10k 5-25% less; at 18k about the
same; at 27k+ slightly more. Rerun with fresh replays after a big patch: `python3 -I scripts/team/area_hits.py
<replay dirs> --write`, then `python3 scripts/item_landing.py 4 --sample validation/phantom_sample.jsonl.gz`
(its default sample is the old all-rank one).

## Guns with no hero accuracy: Graves and Deadman Danny (2026-10-24)

The match stats record no hero accuracy for Graves (The Teacher is a tether: Shots and Hits are always 0) and only
a partial count for Danny (Chimera Peace Bringer is a charged shot; the API counts about half the replay's hits), so
both fell back to the all-hero 26% and were left out of every fit. `scripts/gun_calib/` measures them in Phantom+
replays instead (Deadlock API demo queries, 70 matches of Oct 20-24 with one of them, 817 player-matches):

1. `fetch_guns.py` pulls one row per trigger pull (every weapon table's `m_nShotNumber` step), every hero-vs-hero
   `DamageEvent` and the API's final and per-3-min stats (`python3 -I fetch_guns.py WORK 70 4`; WORK holds the
   replay list `with_demo.json`, e.g. the summons one).
2. `gun_stats.py` counts per player shots, gun hits on enemy heroes (the hero's weapon ability id), headshots
   (`crit_damage` > 0), and shots inside fight windows (within W s of any damage between the player and an enemy
   hero). Gun damage is also taken back to base damage with the player's weapon power at that minute. Per-player
   rows: `validation/gun_calib/gun_stats.json.gz`.
3. `fit_guns.py` maps replay numbers onto the API's scale with the 395 reference players (one-bullet guns whose
   replay hits match the API's within 20%): API hero-aimed shots = 0.97 x replay shots in 4 s fight windows, with a
   per-player spread of 13% (the same ratio, 0.9-1.25, on all 29 reference heroes). Applied to Graves and Danny this
   gives their hero accuracy (`python3 scripts/gun_calib/fit_guns.py gun_stats.json validation/phantom_sample.jsonl.gz
   --write` -> `data/gun_calibration.json`, read by `hero_default_skill` / `default_distance` / `player_skill`).

| | accuracy p25 / p50 / p75 | headshots | base damage per hit | fight distance |
|---|---|---|---|---|
| Graves | 0.42 / 0.46 / 0.51 | none (the gun can't headshot) | 4.6 (sim 3.6 x 1.25, like any hero's hit) | 11.2 m |
| Deadman Danny | 0.24 / 0.28 / 0.34 | none recorded | 49.4 = 2.64 x an ordinary hit of his 15-damage bullet | 14.3 m |

- **Danny's charged shot:** every hit lands 2.64x the base damage of an ordinary hit (weapon power, headshots and
  resists out), and he fires about one shot a second while the data's gun fires four. The sim keeps the gun's base
  damage per second and fires 2.64x bigger shots 2.64x less often (`build.gun_quirks`, `charge_factor`), so on-hit
  procs fire as often as real hits. Each shot spends 2.64 rounds (clip 14 -> 5; replays show about 6 shots between
  reloads), so reload downtime stays the data gun's. Any headshot bonus is inside the factor.
- **Graves' tether** only attaches within MaxRange 20 m (the gun's own data). Beyond it a shot misses: no hit and no
  on-hit procs (`Engine.gun_reach` takes the out-of-range share of the distance spread off the hit chance; real
  Phantom+ Graves deal 2% of their bullet damage beyond 20 m). Inside it the tether has no distance falloff
  (`"falloff": false`, `Stats.gun_falloff`), see "Graves' hit damage" below. The fit's accuracy counts all his shots
  inside fights, so the out-of-range cut is taken relative to the fit distance (`Engine.hit_reach`, see "Mystic Shot
  and Torment Pulse by hero" below).
- **Patches:** the file records the gun it was fitted on (`fit_weapon`). If a patch changes either gun, the old fit
  keeps running and `build.gun_quirks` warns once per hero. Patch reruns can't refit, because that needs live
  replay queries: rerun `fetch_guns.py`, `gun_stats.py` and `fit_guns.py --write` by hand, then
  `refit_landing_heroes.py` for both heroes.
- **Cross-check:** a second, independent estimate (gun base damage per second of fighting over the gun's damage per
  second, scaled on the references) gives 0.51 for Graves and 0.27 for Danny, close to the shot-based 0.46 / 0.28.
  It is not used for the fit: its scale runs 0.5-2.3 between reference heroes (how much of a fight each spends
  shooting), against 0.9-1.25 for the shot count.
- **Landing factors** for both were refit on the Phantom+ sample with the calibrated gun as the anchor (Graves had
  none, so his abilities landed 100%): Graves Jar of Dead 0.23 / 0.25 with mechanics, Grasping Hands 0.09 / 0.10,
  Borrowed Decree 0.24 / 0.15; Danny Strix Salvo 0.44 / 0.40 (was 0.67 / 0.02), Chimera Mk1 0.33 / 0.29, Jettison Fuel
  0.47 / 0.40, Close The Deal 0.14 / 0.13.

Result on the Phantom+ audit: Graves' gun share 4% -> 18% (real 20%), mix distance 0.37 -> 0.18; Danny's gun share
25% -> 20% (real 16%), mix distance 0.37 -> 0.12 (audit table; Graves 0.16 there). Graves' damage items came out
about 2x real (fixed below); Danny's Express Shot and Tankbuster are the bookkeeping and team-fight cases above. The damage audit, ability fit and item fit now
include both heroes (`landing_rates.gun_known`).

### Graves' hit damage (2026-10-24)

Graves' on-hit items (Capacitor, Tesla Bullets, Mystic Shot, Siphon Bullets) dealt 0.42-0.51x real in the audit, as
a share of his gun damage. In the replays their proc rate per gun hit matches the sim's (Tesla 0.13 vs 0.14 per hit,
Capacitor about 0.2 like other heroes), so the hits themselves were off: the sim's Graves hit dealt 0.60x the real
one, while the other one-bullet guns sat at 0.8-1.6x (median 1.07; `scripts/gun_calib/hit_damage.py`,
`validation/gun_calib/hit_damage.json`). So he needed about 1.7x the real number of hits for his gun damage, and every
extra hit could proc. Two causes, both in the tether:

- the data's distance falloff (from 7.6 m, 50% by 17 m) cut the average hit to 0.64x at his 11.2 m spread. Real
  Graves hits show no such loss: their base damage per hit is 1.28x the data's, about the same as other heroes
  (1.25x), and 54% of his bullet damage lands at 10-20 m. The tether now has no falloff;
- shots beyond 20 m were 0-damage hits that still procced. They now miss.

Result: Graves' hit 0.60x -> 0.92x real. After refitting his landing factors (Jar of Dead 0.28 / 0.30 with mechanics,
Grasping Hands 0.11 / 0.12, Borrowed Decree 0.29 / 0.18), the Phantom+ audit gives: gun share 0.18 -> 0.20 (real 0.20),
items 0.43 -> 0.37 (real 0.27), mix distance 0.16 -> 0.10. Real/sim went from 0.51 to 0.73 for Capacitor, 0.46 to 0.70
for Tesla Bullets, 0.42 to 0.52 for Mystic Shot and 0.45 to 0.59 for Siphon Bullets. Pooled over all holders, Tesla
Bullets is now 0.98 and Capacitor 0.94. Build-up items (Toxic Bullets) scale their build-up by the landed hit's falloff
(`Engine.hit_falloff`, 1 on the tether): Toxic Bullets 0.95. Still high: Mystic Shot and Torment Pulse (about 0.55).

### Mystic Shot and Torment Pulse by hero (2026-10-24)

The audit's per-hero source table compares the whole real match (the early game without the item included) with
duels at 30/60/90% of it, so an item bought mid-game looks overrated there: Mystic Shot and Torment Pulse read about
0.5x on Graves. `damage_audit.py` now also writes **items by hero, holders only** (real gun damage between buy and
sell, at least 20 holders; `hero_items` in the json), which doesn't have that bias. Pooled over every hero neither
item is overrated (Mystic Shot 0.96, Torment Pulse 1.24). Per hero:

- **Graves** (0.61 / 0.63 holders only) came from a double cut. His fitted accuracy already counts the real shots
  he fires beyond the tether as misses, and the sim also took the out-of-range share off his hit chance. Now the hit
  chance is scaled by reach / reach at the fit distance (`Engine.hit_reach`, `Stats.gun_fit_m` = the calibration's
  median distance), so a fight at the fitted distance keeps the fitted accuracy. Landing factors refit (with
  mechanics: Jar of Dead 0.38, Grasping Hands 0.15, Borrowed Decree 0.23). Result: Torment Pulse 0.77, Mystic Shot 0.80,
  Tesla Bullets 0.83, Capacitor 0.73, mix distance 0.10 -> 0.08, gun share still 0.20 (real 0.20).
- **Paradox's Mystic Shot** is 2.6x under. In the replays, 73% of his Mystic Shot procs on heroes land together with
  a Kinetic Carbine hit, so the Carbine now procs it (`Hit.weapon_proc`). That barely moves the ratio, because his
  gun share is too high to begin with (0.34 vs 0.24 real), which deflates every item per gun damage. That is the
  Paradox mix gap, not Mystic Shot.
- **Calico and Yamato's Mystic Shot** (0.41 / 0.57, 30-35 holders) remain high. Their mixes match closely (distance
  0.03 / 0.02), and Mystic Shot is under 3% of their damage. Not fixed.
- **Torment Pulse** is under on melee-range heroes: Shiv 2.0, Mo & Krill 1.8, Celeste 1.45. That is team fights,
  since the 9 m pulse hits every enemy nearby and a duel has one.
- Found on the way: **Deadman Danny's Toxic Bullets** built up from his charged shot as if it were an uncharged one.
  Build-up now scales with the shot (`Stats.gun_charge`): 88x -> 3.7x under. The rest is probably his ability
  bullets building it up in the game.

### Paradox's gun share, charge-up items and item bookkeeping (2026-10-24)

Paradox had the worst mix in the audit (distance 0.14): gun 0.34 of his damage vs 0.24 real, items 0.10 vs 0.23.
His gun hit itself is about right after the early game (sim 27 vs real 25 per hit after 20% of the match, replays);
the gap came from five places, all checked in the 70 Phantom+ replays (`gun_calib`):

- **Time Wall** gave +30-65% weapon damage for its whole duration. Only ~3% more of his gun hits land well above his
  local median than for heroes without such a buff, so the bonus now reaches 10% of its uptime
  (`TIMEWALL_SHOOT_THROUGH`).
- **Kinetic Carbine** was ~0.55x its real hit late in the match and made up for it with a landing factor of 2.4,
  clipped to 1.5 in fights. A real Carbine hit is 10-17x his gun hit at every stage (96 at 0-5 min, ~470 at
  20-30 min), so its weapon scaling also follows the per-level bullet damage. It also charges for MaxChargeDuration
  (2.5 s, was 1 s): the gap from his previous gun shot to a mid-fight Carbine hit is mostly 2.5-6 s. Landing factor
  now 0.93 (mechanics 0.80).
- **Mystic Burst and Tankbuster** "charge up over time": each ability hit over the threshold releases what has
  charged since the last release, up to the full amount at 14 s (Mystic Burst median 2 after <1 s, 20 after 7 s,
  39 after 14 s+; Tankbuster 7 / 75 / 188), with releases 0.2-2 s apart on the same victim. The sim fired a full
  proc on a 14 s cooldown, so multi-hit abilities (Pulse Grenade's 5 pulses) got one proc where the game gives one
  plus a trickle. Item factors: Tankbuster 1.89 -> 1.44, Mystic Burst 1.52 -> 1.22.
- **Express Shot and Escalating Exposure** are booked under the item in the game's records (an Express Shot proc
  shot, 1-2 hits for one-bullet guns, the whole doubled burst for Paradox) and were booked under the gun / the
  ability in the sim, which inflated the sim's gun share for every holder and hid the items. `Engine.damage(book=)`
  and `Engine.booking` now book them the game's way. In the default mode only the label changes; in realistic mode
  (counterplay, the searches) the booked part gets the item's factor like an item's own damage, which cuts
  Escalating Exposure's amp to 0.54x (the sim's amp is ~2x what the game books). Express Shot fits 1.02 (pooled,
  Paradox 0.40), and factors above 1 are not applied, so it is unchanged.
  Landing factors refit for the holders (Paradox, Shiv, Paige, Viscous, Yamato, Kelvin, Victor, Seven, McGinnis,
  Infernus). Deadman Danny keeps his previous factors: the refit halved them and made his audit mix worse
  (distance 0.06 -> 0.09).

Result (on top of the Mystic Reverb fix, #59): Paradox gun 0.33 -> 0.27 (real 0.24), items 0.11 -> 0.24 (0.23),
distance 0.14 -> 0.06; Shiv gun 0.33 -> 0.29 (0.27), distance 0.12 -> 0.04; Paige 0.09 -> 0.04; player-weighted
mix distance 0.053 -> 0.045. Over a whole match
Paradox's hit is still 1.5x real in `hit_damage.json` because the duels sample later points of the match.

Still off then: **Vyper** (gun 0.55 vs 0.46), fixed below. **Nurse Harrow** (0.35 vs 0.29) is Lurking Terrors 1.5x
under. **Warden** is the other way (0.46 vs 0.52): Last Stand is overrated (0.66).

### Vyper: Mercurial Magnum, Split Shot, Petrifying Bola (2026-10-24)

Vyper's gun share was 0.55 (real 0.46) with Split Shot 2.8x and Mercurial Magnum 2.1x under real. Every hero-vs-hero
damage event of 84 Phantom+ replays (45 with a Vyper, the rest Mercurial or Split Shot holders;
`scripts/mechanics/split_shot_replays.py`, numbers in `mechanics/split_shot_replays.json`) showed three causes:

- **Mercurial Magnum's bullet bonus lasts its 12 s buff**, not until the next reload. 82% of a Vyper holder's gun
  hits after his first proc carry it (Wraith 79%, Warden 93%, McGinnis 93%), and Vyper empties a clip in 1.7 s, so the
  sim's "until reload" gave him 24%. With the 14 s charge and 12 s buff, ~86% is what the item allows.
  Mercurial procs also ride on Split Shot pellets (17% of Vyper's Mercurial damage) and Ricochet bounces.
- **Split Shot per landed bullet:** in the 5 s after an activation (614 activations: Vyper, Wraith, Yamato, Paige)
  the main target takes 0.73 Split Shot hits per gun bullet landed on it (Vyper 0.76, Wraith 0.59), other heroes
  0.29 of that. The sim gave 2.8 x accuracy copies per landed shot on the main target, a fudge for real players spending
  more of their gun damage inside the window, and its side hits needed accuracy x 0.5 x nearby per trigger pull.
  Now: SPLIT_PRIMARY_HIT 0.73 copies per landed bullet (they proc on-hit items, as real pellets do) and
  SPLIT_SECONDARY_COVER 0.73 x nearby enemies on others (at most one per bullet, for team fights), with ~0.29 other enemies within 13 m of the target
  (`mechanics.real_nearby`, the PR #57 position counts, now shared with the overall search). The active waits until
  the holder can shoot a target that can be hurt. Pooled over all 170 holders Split Shot is now 1.00x real (was 1.25).
- **Petrifying Bola went out at 0.7 s in every duel**, petrifying the target (and stopping Vyper's gun) for 2-3 s
  right inside Split Shot's window: the sim's Vyper landed 18% of his gun damage in Split Shot windows, real 41%.
  Real bolas land a median 4.1 s into a fight (quartiles 0.7 / 9.9 s); with a target health gate (BOLA_CAST_HP 0.9)
  the sim's median is 4.4 s (1.3 / 9.6 s). It is thrown anyway BOLA_MAX_WAIT (10 s) in, for a target healed back up.

The audit now fights with the real nearby-enemy count (`Mechanics.extra_targets = real_nearby("extra", 13 m)`, as
the overall search does) and counts Ricochet / Split Shot hits on those enemies, since the real damage matrix has
every enemy hero: pooled Ricochet goes from 0 (nothing to bounce to) to 0.88x real. Item factors refit
(`item_landing.py --sample phantom_sample.jsonl.gz`): Mercurial Magnum 0.90 -> 0.83, Ricochet now 0.88, Split Shot
0.92 (was 1.24, unused). Vyper's landing factors stay: a Phantom+ refit (`refit_landing_heroes.py`) cut Lethal Venom to
0.57 and made his audit mix worse (0.070 -> 0.087).

Result: Vyper distance 0.092 -> 0.067 (gun 0.52, Split Shot holders 1.64x real, was 2.84; Mercurial 1.21x, was
2.15), Haze 0.062 -> 0.044, Warden 0.084 -> 0.076; player-weighted 0.0450 -> 0.0446. Counting
Ricochet raises Wraith (0.012 -> 0.025), Mirage and Nurse Harrow a little: their per-hero Ricochet share is now above
real, the whole-match vs 30/60/90% duel bias for a mid-game item (holders-only Ricochet is 0.88). Vyper's remaining
Split Shot gap is the window share: real fights put 41% of his gun damage in its 5 s, the sim's 20 s duels 27%
(all holders 33%; Vyper 18% before the Bola fix).

## Fight length (2026-10-24)

Real fights are shorter than the sim's duels, and they mostly end without a death. `Mechanics.fight_length` (off by
default; on in the damage audit, the landing corrections and the overall search) books every hit also x P(a real
fight is still going at its time).

**Real data** (`scripts/fight_length/fetch_fights.py` -> project folder `analysis/work/fight_length/raw`,
`fit_length.py` -> `data/fight_length.json`): every hero-vs-hero DamageEvent with the victim's health after the hit,
from the 260 Phantom+ replays of the validation sample. A fight = damage between two enemy heroes, either way, with
no gap over 5 s, at least 4 hits and damage both ways (what a duel stands for; 67% of all hero damage). Of 66.7k
fights 16% end in a death (a hit to 0 health); median length 6.6 s. The sim already ends a duel at a death, so the
curve is the Kaplan-Meier survival of the disengage time with deaths censored: S(5 s) 0.69, S(10) 0.33, S(20) 0.06,
median 7.5 s, mean 9.0 s to 30 s. By game phase (fight net worth = the two heroes' mean; lane < 10k, late > 27k)
it barely moves: mean 8.5 / 9.4 / 9.4 s. Per hero (the hero's fights, either side) means run 0.78-1.38x the pool; not
used (a pair's length is both heroes'). The gap sets the scale: 3 s gives mean 6.9 s, 8 s 11.6 s; counting
one-way runs too (91% of hero damage) 7.0 s. 5 s is about a reload plus a reposition.

**Sim:** `Engine.length_w(t)` interpolates the phase curve (`mechanics.real_length(souls)`); `Fighter.dmg_exp`,
`healed_exp`, the splash and `FightResult.a_exp` carry the expected values, `dmg_out` stays the fight's own (items
and abilities that read it are unchanged), and the booking alone leaves the fight as it was (to a death or max_time). The landing corrections below do move
the fight: abilities and items land at the corrected rate, so kill times, `time_alive` and `survived` shift with them.
A single
random cut was not used for the same reason as the range spread (whole casts would swing results). The disengage is
taken as independent of the fight's path (real players back off more when losing: not modeled).

**Landing factors:** the ability (`landing_rates_mech.json`) and item (`item_landing.json`) factors were fitted with
every hit of a 20 s duel in full, so they had absorbed the average effect of shorter fights. `length_factors.py`
gives each row a `length_corr` = (sim source / gun in full) / (the same expected), from the audit's duels, iterated
3 rounds (fighting with the corrections moves kill times and procs). `accuracy.ability_length_corr` /
`item_length_corr` apply them only to fights with `fight_length` (`make_fighter`), so the dummy page and the other
full-booking fights keep the fit as it is. Median ability correction ~0.7: under real lengths an opener counts for
more of a fight, so the same real share needs a lower factor (Vyper Lethal Venom, a ramping DoT, x1.97; Silver's
Boot Kick x0.48). Items: Toxic Bullets x1.5, Escalating Exposure x1.3 (stacks build late), Split Shot x0.58, Cold
Front x0.50 (fight openers). Rerun it after any landing refit (`item_landing.py` keeps the old corrections).

**Also fixed:** Mystic Burst / Tankbuster's MinimumDamage and Witchmail's DamageThreshold checked the hit after the
ability landing factor and reach availability, which stand for hits landing less often, not smaller hits; low-factor
abilities (The Doorman, Rem) never procced them. They now check `amount / Hit.landing`. Alone (full booking):
Tankbuster holders' real/sim 1.44 -> 1.10, Mystic Burst 1.22 -> 1.09, per-hero item median |ln| 0.268 -> 0.242, The
Doorman 0.167 -> 0.102.

**Checks** (600-match Phantom+ audit, `scripts/damage_audit.py`; `--no-length` books in full):
- Damage over time into a fight (`scripts/fight_length/profile_check.py`), share of fight damage per 2 s:
  real 0.32 / 0.20 / 0.15 / 0.11 / 0.07 / 0.05; sim expected 0.31 / 0.24 / 0.13 / 0.11 / 0.08 / 0.05; sim in full
  0.16 / 0.14 / 0.09 / 0.10 / 0.10 / 0.09. Not fitted: the rate per fight still going (opener = 1) is real 1.00 /
  0.70 / 0.64 / 0.60 / 0.59, sim 1.00 / 0.88 / 0.58 / 0.64 / 0.66 (the sim's opener lasts a little longer).
- Damage mix, player-weighted distance 0.0446 (main) -> 0.0448 (min-damage fix) -> 0.0403 (fight length), hero mean
  0.0527 -> 0.0511 -> 0.0501; holders-only items pooled median |ln real/sim| 0.08 throughout (the corrections keep
  them); per-hero items 0.268 -> 0.242 -> 0.260 (the corrections are pooled over heroes, a hero who opens with an
  item more than most moves away: Rem's Tankbuster). Most improved: Nurse Harrow 0.088 -> 0.013, Mo & Krill 0.085
  -> 0.047, Graves 0.098 -> 0.060, Lash 0.034 -> 0.016; most worse: Rem 0.039 -> 0.100 (Tankbuster, Decay), Calico
  0.030 -> 0.059, Yamato 0.059 -> 0.081.
- Vyper's gun share inside Split Shot windows (after the first use): real 0.41, sim in full 0.27, expected 0.53 (the
  sim opens every fight with it; real players don't always).
- Overall search (`damage/scripts/overall_search.py`, `FIGHT_LENGTH`), 8 heroes at 27k, with vs without: builds drop
  late sustain (Healing Nova, Restorative Locket, Escalating Resilience on 3-4 of 8) for fight openers and team items
  (Heroic Aura, Alchemical Fire, Toxic Bullets); the best builds' time alive falls ~2-8 s. Mean real win edge of the
  picked items (analysis/out/hero_item_edge.json) 1.14 -> 1.34 points. The first run picked Silence Wave on 5 of 8
  (real edge about -1.6 on every hero): it had no real-data cut (26 holders, threshold 30) and its silence landed in
  full at the opening. The threshold is now 25 and an item active's stun / silence / disarm is x its fitted factor
  (`DamageActive.cc`, realistic mode): 2 of 8 after. Decay still shows up on 2.

## Opener timing (2026-10-24)

With real fight lengths (above), Vyper's gun share inside Split Shot windows was 0.53 expected vs 0.41 real: the sim
starts every fight with every cooldown ready and casts each opener as soon as its rule allows. This measures when real
Phantom+ players' damage abilities and items land inside a fight (`scripts/fight_length/opener_timing.py`, table in
`validation/opener_timing.md`, real rows in `opener_timing_real.json.gz`; the fights of `fit_length.py`).

**Real:** half of the openers are still on cooldown from an earlier fight: the median source is ready (no hit in its
base cooldown before) at 68% of fight starts. Vyper's Split Shot is ready at 54%, is used in 51% of his fights (64%
when ready), and its first hit comes a median ~1 s in when ready; its fight damage by 2 s slice is 0.43 / 0.34 / 0.14 /
0.05, the sim's (expected) 0.65 / 0.23 / 0.11 / 0.00. Over 232 hero sources the sim puts clearly more of the damage in
the first 2 s (by 0.15+) for 69 (casts on sight: Abrams Seismic Impact, Haze Bullet Dance, Paradoxical Swap,
Quicksilver Reload on every holder, Wraith Card Trick, ...) and clearly less for 66 (its cast rules wait too long:
Calico Spirit Strike / Mystic Shot procs, Victor Pain Battery, Silver Slam Fire, Bebop Spirit Strike, Lash Death Slam,
Vyper Lethal Venom). The gun is the mirror: real 0.33 of a hero's gun damage in
the first 2 s, sim 0.23 (casts lock the gun at the start).

**Model** (`Mechanics.opener_timing`, needs `fight_length`; **off by default**): for each source the sim casts on sight
(70%+ of its first hits in the first second), `data/opener_timing.json` holds 20 equal-probability values of the real
hold before its first use (Kaplan-Meier first use given a use by 20 s, less the sim's own median first hit); items are
also pooled over heroes. Its hits are booked x the mean over those values h of P(fight still going at t + h), as if
it had opened h later; only sources with a length correction get one (the correction keeps the level). 122 hero
sources, median hold 3.3 s. The per-source timing distance to real (half the summed 2 s slice gaps) goes 0.26 -> 0.16
(85 of 122 closer; a pooled scale on the holds does no better, 0.167 at x0.9).

**With it on** (length corrections rerun, `length_factors.py`):
- The corrections lose most of their fudge: ability median 0.74 -> 0.99 (median |ln| 0.36 -> 0.26), Split Shot 0.48
  -> 0.76, Mystic Burst 0.74 -> 0.98, Tankbuster 0.69 -> 0.89, Cold Front 0.50 -> 0.71, Quicksilver Reload 0.56 -> 0.81.
- Audit: player-weighted mix 0.0403 -> 0.0399, hero mean 0.0500 -> 0.0491 (Abrams 0.043 -> 0.017, Pocket 0.060 ->
  0.047; Venator 0.034 -> 0.047, Apollo, Nurse Harrow 0.013 -> 0.022), but pooled items 0.063 -> 0.082 and per-hero
  items 0.257 -> 0.274 (the 3-round corrections leave items 2-4% off; Vyper's Split Shot holders real/sim 1.31 ->
  1.42 under the pooled correction).
- Overall search, 12 heroes at 27k: every best build changes, the mean real win edge of the picked items stays
  (1.26 -> 1.24 points) and Decay, which loses in real matches on every hero, comes in on 4 of 12 (Haze, Dynamo,
  Mo & Krill, Lady Geist); Vyper picks Silence Wave. So it stays off until the holds also move the fight itself
  (casts later in the fight path, not only in the booking) or the search's item values are rechecked with it.

**Found on the way:** `length_factors.py` skips ability rows without a "class" (rows added by
`refit_landing_heroes.py`: Graves, Nurse Harrow, Silver), so they have no length correction. Giving them one pins them
to their in-full fits and worsens their audit (Graves 0.060 -> 0.101, Nurse Harrow 0.013 -> 0.086: the uncorrected
fight-length booking happens to suit them); a refit of those three under the fight-length booking is the fix.

## Fight replay (2026-10-25)

The Real match tab replays a fight from a real match (`web/replay.js`, `bridge.replay`). Fights come from the
match's `match_paths` (1 s positions, health %, combat flags) and `death_details` in `/v1/matches/{id}/metadata`:
two enemy heroes within 50 m, one flagged in hero combat, one losing health that second; groups chain into a fight
across gaps up to 4 s, kills add victim and killer over their time to kill, fights over 40 s are cut at 2 s lulls.
Each hero starts at its real health with its items, net worth, ability unlocks and upgrades (the ability buys in the
item list) at the fight's start, its own hero accuracy from the match, at the median distance to the nearest enemy,
for the real length (max 45 s), with the real arrival, leaving and targets (see "Real timing" below; team sim, movement off). `team_fight(start_hp=)` is new;
default fights are unchanged.

**Against the real fights** (`scripts/fight_replay/check_replay.py`, 30 recent Phantom+ matches, 1,894 fights, 8,943
heroes): the first version (everyone there from the start to the end, each team focusing the enemy with the least
health) had 1.82x the deaths (3,355 vs 1,846; 60% of the real deaths are also deaths in the sim). Health lost per fight
correlated 0.89 (sim 1.35x real), per hero 0.35. In the 699 fights where only one side lost heroes the sim had more
deaths on the same side 329 times, on the other side 180, even 190. A retreat rule (a hero hit below 10-30% health
leaves the fight alive) was tried: deaths fall to 0.15-0.27x real and the side agreement gets worse (54 vs 53 at 10%),
so it was dropped.

**Real timing (2026-10-25).** Real fights are not everyone-from-the-start: 46% of heroes join after the first second
(median 5 s in) and 37% of the survivors stop fighting before the fight ends (median 3 s early)
(`scripts/fight_replay/fit_disengage.py`). Leaving is not a low-health decision: per second of fighting a hero walks
out alive 1.4-2.1% of the time at every health level (1.5% at 0-10%, 1.5% at 90-100%), while dying climbs from 0.1%
above half health to 17% below 10%. So the replay now uses the real timing instead of a rule: each hero arrives at its
first fighting second (`team_fight(join=)`: not targetable and not acting before; a side with nobody there yet waits),
a hero that lived walks out after its last fighting second (`leave=`; a hero that really died stays to the end), and
each hero shoots the enemy nearest to it in the real positions that second (`targets=`, `rpDetect` `near`), falling
back to the team focus when that enemy is out. Same 30-match benchmark, refetched (1,933 fights, 8,936 heroes, 1,791
real deaths); F1 = deaths in both / mean of the two death counts:

| replay | sim/real deaths | F1 | HP lost corr per hero | one-sided fights same/other side | HP swing corr |
|---|---|---|---|---|---|
| everyone from the start, focus weakest (old) | 1.76 | 0.423 | 0.34 | 326 / 135 | 0.13 |
| + real arrival | 1.48 | 0.451 | 0.43 | 319 / 142 | 0.20 |
| + survivors leave at their real time | 1.31 | 0.469 | 0.45 | 304 / 130 | 0.20 |
| + shoot the real nearest enemy (**site**) | **1.04** | **0.469** | **0.51** | 292 / 140 | 0.19 |
| real nearest only, no timing | 1.42 | 0.432 | 0.44 | 326 / 159 | 0.12 |
| site, leaving at the fitted flat 1.6%/s instead of real times | 0.87 | 0.400 | 0.42 | 261 / 116 | 0.20 |

The site version gets the death count right and best follows who loses health; the side agreement stays where it
was (0.68-0.71 of the one-sided fights the sim calls, within noise). The flat leave rate does worse than the real
leave times, so it is not used (a replay knows when each player left). The arrival, leave and target inputs come from the same real fights the replay is scored on: that is the point of a replay (it repeats the players' real decisions and asks what the items change), but it is not a test of predicting those decisions. Modes: `check_replay.py ... 0 <site|all0|join|leave|nearonly|hazard>`. Still missing: who comes out ahead is decided
by positioning, cover and timing the replay does not know (HP swing correlation 0.19), and half the real deaths are
still a different hero in the sim. Read a changed build against the replay with the real items, which is what the
page compares.

## Violet added (2026-10-25)

Violet (id 86, `hero_artist`) and Baba (88) are pickable and played a lot (last 3 days ~180k and ~53k player-matches)
but the API marks them `in_development`, which `data/scripts/normalize_game.py` dropped. The hero set now keeps an
in-development hero once the sim has a hero file for it (`deadsim/heroes/<class without hero_>.py`), so a new hero
never runs on generic abilities; `fetch_analytics.py` uses the same rule. Violet's model is `deadsim/heroes/artist.py`.

Real data used (Phantom+ replays: 50 matches, Oct 22-25, 32 with a Violet, 939 fights; `phantom_sample.jsonl.gz`: 424
Violet player-matches):
- Living Ink: each empowered hit is two damage events on the same tick, a gun bullet (booked under the weapon) and the
  spirit splash (booked under Living Ink), so the sim books them the same way. Each hit moves the other abilities'
  cooldown starts back 1.5 s; Living Ink's own never moves.
- Flow State: casts are at least ~21 s apart (p10 of 44 gaps, cooldown 23 s), so the Living Ink passive ("casting any
  other ability refreshes the cooldown of Flow State") is not a cooldown reset and is left out.
- Abstract Landscape: an enemy that takes its damage first does 3.7 s after the cast (median), and is hit 1.71 times
  (crossing the ink again ~1.3 s later; 1.29 since the 10-30 hotfix took away T3's unbreakable ink, 72 post-hotfix
  replays, PR #235); 1.53 enemies per cast (the landing factor holds the multi-target part).
- Casts per fight (in fights: 0.65 Living Ink, 0.28 Flow State, 0.35 Still Life, 0.10 ultimate per 10 s).
- `scripts/fight_patterns/replay_openers.py` now counts a cast only when the cooldown start equals the game time:
  cooldown cuts also change it (Violet, Witchmail). Earlier rows were built without this; their cast shares may be a
  little high for heroes whose cooldowns get cut.
- Aim: `scripts/build_skill_defaults.py --add-missing` adds rows only for heroes the file lacks, here from a fresh
  all-rank sample (`fetch_validation.py --api 60 4`, 400 matches): Violet acc p50 0.271, headshots 0.211.
- Fight pattern: replay order Still Life > Living Ink > Abstract Landscape > Flow State, but it fits the real damage
  mix worse than slot order (0.39 -> 0.47), so slot order is kept (row `dropped`).
- Fits on the Phantom+ sample: melee 0.0225 hits/s; landing (mechanics on) Living Ink 0.68, Flow State 0.47, Still
  Life 0.75, Abstract Landscape 1.18, fight-length factors 0.78-0.96 (`length_factors.py --hero`, which leaves the
  item factors alone). Sim vs real damage mix after the fit: gun 0.29/0.29, Living Ink 0.28/0.28, ultimate
  0.17/0.17, Still Life 0.15/0.15, Flow State 0.06/0.06.
- Pooled (no Violet-specific fit yet): fight range spread, fight length ratio, death cost, item win edges (the next
  patch rerun rebuilds the win edge and team values with her).

## Baba added (2026-10-25)

Baba (id 88, `hero_baba`) enters the hero set the same way as Violet (a hero file, `deadsim/heroes/baba.py`). Real
data: Phantom+ replays (89 matches, 31 with a Baba, 868 fights) and 151 Baba player-matches in `phantom_sample`.
- Threadsap steals spirit (Baba gains StolenSpiritEffectiveness % of it) and, while she holds it, each gun bullet
  that hits deals MagicDamagePerBullet spirit damage, booked as the game does under its own Threadsap source
  (`ability_baba_bubbling_brew_gun_damage`, 16% of her real damage).
- Granny Long Legs: status and melee resist; heavy melees during it are ground pounds with spirit damage. The game
  books her bench melee as `ability_baba_bench_melee`, which `landing_rates.real_key` now counts as melee.
- Baba's Brew: modeled as the scalding brew (burn + spirit shred). In replays its first damage lands 1.0 s after the
  cooldown starts, so it is thrown pre-brewed.
- Feed The Birds: full bread count, then the barrage and the hex (as a stun). Real damage starts 2.1 s after the
  cooldown starts and comes as ~4.5 hits per victim over 1.8 s.
- Fight pattern (kept, fit 0.653 slot order vs 0.654 replay order): Baba's Brew > Threadsap > Granny Long Legs >
  Feed The Birds, ultimate after Threadsap / Granny Long Legs / Baba's Brew.
- Fits: melee 0.23 hits/s; landing (mechanics on) Threadsap 0.62, Granny Long Legs 1.29, Baba's Brew 0.53, Feed The
  Birds 0.52, each with a fight-length factor. Mix in the full audit (real/sim, Baba's 146 sample players):
  Threadsap 0.23/0.25, Torment Pulse 0.17/0.12, ultimate 0.13/0.14, melee 0.12/0.14, Granny Long Legs 0.10/0.06,
  Baba's Brew 0.07/0.08, gun 0.07/0.07; class mix distance 0.025. Torment Pulse (it pays for standing next to
  enemies) is under because item fits are pooled over heroes. Granny Long Legs is under once fight length is booked
  (length factor 0.66: the landing fit alone puts it at 0.11), an open follow-up.
- The first Brew was waiting the brew time and later ones none (inverted); fixed so only repeat throws brew, and
  Baba refit after it (mix distance 0.027 -> 0.025).
- Aim: the existing row (old all-rank sample, acc p50 0.16).

## Baba's damage gaps (2026-10-25)

- Granny Long Legs was under (0.06 vs real 0.10). In 89 Phantom+ replays, 672 of Baba's 943 melee hits during it are
  ground pounds: a heavy bench-melee event on the same tick as the spirit hit, median 131 melee damage vs 62 for a
  light kick. The sim used the usual 30% heavy split, so `GLL_HEAVY_SHARE` = 0.71 now holds while it is up
  (Engine.melee_tick reads a `heavy_share` (share, until) counter). Refit: melee rate 0.24 -> 0.18 hits/s (heavies
  hit harder); landing Granny Long Legs set from the audit (1.10; landing_rates.py's own fit gives 1.62 and
  overshoots to 0.14 in the audit, whose duels use the searches' skills), the other three refit. Audit (146 Baba
  players): Granny Long Legs 0.103/0.104, every ability within 0.01, mix distance 0.037.
- Torment Pulse stays under (real 0.17, sim 0.11): not a Baba model gap. Victims per pulse match other holders in
  the replays (1.11 both), and in real fights (match_paths, 90 Baba matches) she spends 37% of fight seconds within
  its 9.5 m against the sim's 31% (1.19x). The rest comes from item factors being one pooled fit over heroes and
  capped at 1 (`item_landing`). The same check across heroes ranges 0.65x (Abrams, sim too close) to 2.45x
  (Grey Talon, sim too far): the aim-based median distance is not the real fight distance for close-range items.

## Per-hero item factors (2026-10-25)

- The pooled item factors (`item_landing`) fit every holder at once, so they follow the heroes that buy an item most.
  Per hero the audit's holders-only table was far off in both directions: Torment Pulse real/sim 0.57 on Graves and
  0.64 on Yamato (sim too high) to 1.75 on Shiv and 2.1 on Baba (sim too low), Cold Front 0.53 on Danny and Pocket,
  Stalker 0.68 on Bebop and Yamato. Hero x item error (holder-weighted mean |ln real/sim|) 0.338, radius items 0.313.
- Fight distance is not the cause. In 400 Phantom+ match_paths matches the share of fight seconds with the nearest
  enemy within 9.5 m is 0.54x the sim's for Abrams (aim-based median 7.3 m, real fights centred near 14 m) and up to
  2x for Grey Talon and Vindicta. Making item radii follow each hero's real fight distance (a per-hero radius scale
  fitted to those shares, pooled factors rescaled) left the per-hero gaps as wide: radius items 0.313 -> 0.323, and
  on held-out halves it made the per-hero factors below worse too (0.249 -> 0.255). Not shipped. Team fights explain
  little: replays' other-hero / main-target ratio for Torment Pulse runs 0.71 (Bebop) to 1.12 (Baba) around the
  pooled 0.92, a few percent of the gap.
- Fix: `scripts/item_landing_heroes.py` takes the audit's hero x item rows (>= 20 holders) and sets that hero's factor
  to current x (real/sim)^(n/(n+20)), same 0.25-1 cap as the pooled ones (item_landing.json "heroes", read by
  `accuracy.item_landing(hero)`; `HERO_ITEM_LANDING = False` turns it off). Under-booked items can only rise to an
  uncut 1 (Shiv and Baba Torment Pulse 0.90 -> 1), so what is left above 1 stays out of 1v1s on purpose.
- Split-half check (fit on even match ids, audit the odd ones and the other way round): hero x item error 0.338 ->
  0.250, radius items 0.317 -> 0.179, damage-mix distance 0.0417 -> 0.0383. Shrinkage priors 0 / 20 / 40 / 80 gave
  0.249 / 0.250 / 0.260 / 0.277. Full sample after the fit (118 rows): hero x item 0.338 -> 0.215, radius items
  0.313 -> 0.135, mix distance 0.041 -> 0.037 (Graves 0.060 -> 0.043, Yamato 0.081 -> 0.058, Calico 0.058 -> 0.041).
- sim_vs_win (all heroes at 27k): all pairs Pearson 0.176 -> 0.173, damage items -0.025 -> -0.020, edges clear of
  noise 0.257 -> 0.254, per item 0.268 -> 0.268: flat.
- Rerun order after a big patch: item_landing.py, damage_audit.py, item_landing_heroes.py --write (it starts from the
  audit's residuals, so run it once per audit, not twice in a row on the same audit).

## Kelvin, Billy, Celeste: item factors on the fresh sample (2026-10-28)

- Out of sample (the 3,661-match `small_heroes_sample.jsonl.gz`, 40,400 players, not in `phantom_sample`), after
  Paradox the heroes furthest off were Ivy, Warden, Kelvin, Billy and Celeste at ~0.03. Kelvin's gap is items (0.19
  vs real 0.16; holders Mystic Reverb 0.59, Spirit Burn 0.78, Tankbuster 0.79, Decay 0.82), fitted before on 40-88
  Kelvins in `phantom_sample` (only Escalating Exposure and Torment Pulse had rows).
- Not a general spirit-build over-shoot: holders' item real/sim by final-build spirit share (12,000 players) is
  0.94-0.96 in every bin up to 80% spirit (0.875 above), and per item flat except Mystic Reverb (0.83 -> 0.66 as
  spirit share grows; known, its current-health bonus stays for sim_vs_win, "Target health for Tankbuster and
  Decay").
- Not Arctic Beam's gun lock either (`scripts/mechanics/kelvin_beam.py`, 1,463 beams): half the beams stop hitting
  before 4 s, but Kelvin keeps channelling (0.05 gun hits/s for the rest of the 5 s vs 0.19 after it).
- Per-hero item rows (`item_landing_heroes.py --hero`, 2 rounds) on the fresh sample. Split-half (fit even match
  ids, audit odd, and back): Kelvin mix 0.029 -> 0.021 both halves, his item rows' error 0.16 -> 0.04; Billy item
  rows 0.087 -> 0.033 / 0.084 -> 0.034, Celeste 0.080 -> 0.050 / 0.058 -> 0.026 (mixes flat, -0.001); Ivy's rows
  worse both halves and Warden's one half: left. Kept Kelvin (without the Mystic Reverb row: same mix, and cutting it
  lowered his sim_vs_win most), Billy, Celeste.
- sim_vs_win (blend off, 27k + 37k, within slot and tier): Kelvin 0.432 -> 0.426, Billy 0.276 -> 0.274, Celeste
  0.453 -> 0.450: the cut items include ones with positive real win edges (Spirit Burn, Mystic Burst) that the sim
  overrates in damage. Shipped on Tyler's call (damage accuracy first; the real win blend carries the edge).
- Paradox on the same call (the refit from "Pulse Grenade hits", held split-half there): ability corrections
  (`ability_corr_heroes.py`, 3 rounds) then item rows (2 rounds) on the fresh sample, mix 0.032 -> 0.013; sim_vs_win
  Paradox within 0.307 -> 0.302.

## Known gaps (not yet modeled)

- **Melee movement:** melee is in fights and its rate follows the build (see "Melee" above). Melee Charge's lunge
  and Lifestrike's slow only count in chases (movement on); there is no positioning AI that dives in to melee, and
  the light/heavy split (30% heavy) is an assumption.
- **Distance:** the fight distance spreads around the hero's median (see "Range spread") as an average, not a path: there is no positioning AI (kiting to stay at range, diving with a gap closer), and ability effects inside a cast still check the median distance. Hero range checks follow the spread: cast gates through `CastCtx.within` (engage margin + walk-in) or `CastCtx.reach` (hard reach; self buffs keep the median check, since the expected wait only scales damage), in-effect radii (Frank's revive blast, Kelvin's heal, Unicorn's barrier pop, Gigawatt's storm, Ghost's tether) scale damage, heals and stun/silence durations by `CastCtx.p_in` with no cutoff at the median (the tether breaks only at p = 0), Haze's Fixation bonus and McGinnis' turret falloff average over the spread. Still at the median: melee reach (Drifter's bonus melee, Billy's Bashdown melee), Drifter's vision check (a self buff) and Paige's distance amp (scales with distance travelled). Short-range ultimates use per-hero "approach" constants to be cast.
- **Summons:** Graves' and McGinnis' summons can be shot and splashed (see "Targetable summons"); real enemies also
  hit them with area abilities aimed elsewhere, which the sim folds into the splash share. Accuracy on summons is an
  assumption. McGinnis is still the worst-matched hero (gun share 2% vs 26% real), for reasons other than turret uptime.
- **Paradox Kinetic Carbine** is one big hit per fight; real Paradox lands about twice as many hits per gun damage at
  ~0.6x the size (see "Paradox's Carbine count"). Its total is right, the procs that ride on the count (Tankbuster,
  Mystic Burst, Mystic Shot) are not.
- **Bebop Hyper Beam** dominates any 20 s duel that starts with it ready (landing 0.06); the model matches the
  data, the gap is the fresh-cooldown bias above. (Haze Bullet Dance: fixed 2026-10-21, see "Haze duels" below.)
- **Multi-target items** (Ricochet, Split Shot) do nothing in a 1v1 without mechanics; see above. Deadman Danny's charged primary fire is
  modeled as a plain gun with fewer, bigger shots (see "Guns with no hero accuracy"); charge timing and its
  explosion radius are not.
- **Attribution:** the game books amp bonuses under the item. Express Shot and Escalating Exposure are booked the
  same way now; Siphon Bullets, Rabbit Hex's amp and Pulse Grenade's stacking amp (~2.5% of Paradox's gun damage
  in replays) are still booked under the hit's source. This affects only the item-share comparison.
- **TTK:** sim 1v1 duels between real builds take a median 19 s (28 s with landing factors) vs 13 s for real
  deaths, which are mostly team fights with several attackers. Real fights between two heroes mostly end in a
  disengage (see "Fight length"); the searches that use `fight_length` weigh late damage down instead of cutting.

## Speed

About 9 ms per 20-second duel on one core (abilities and items on), after caching. Fine for thousands of fights;
the build search will want more.

## Cast timing (2026-10-25)

Follow-up of the opener timing above: why 66 sources landed LATER in the sim than in real fights. The main cause was the
opposite of a late cast rule: the sim opened every duel with every ability, the ultimate included (~90% of duels cast
it at t=0; real Phantom+ players cast it in 17-40% of their fights by 20 s), and the ult's cast lock / channel
(Heavy Barrage, Singularity, Concussive Combustion, ...) plus the enemy's t=0 stuns kept the gun quiet for the first
~4 s: gun damage in the first 2 s was 0.20 of the gun's fight damage vs 0.32 real, and Mystic Shot and the other gun
procs followed it.

**Real cast times:** `scripts/cast_timing/fetch_ability_casts.py` (ability cooldown starts per pawn, the 259
fight-length replays; raw in the project folder `analysis/work/cast_timing/raw`), `fit_cast_timing.py real`: per
hero ability, P(first cast by t | the pair fight still going), Kaplan-Meier, a cast up to 1 s before the first hit
counts as t = 0 (`validation/cast_timing_real.json`). Pair fights, not merged engagements: the sim's duel clock is
the pair fight's (the fight-length booking is fitted on them); merged engagements put the casts ~1 s too late.

**Model:** `Mechanics.cast_timing` (ON, fights with `fight_length` and an rng or a `Skill.fight_phase`): each ability
the sim casts on sight gets its first cast held by a draw of 20 equal-probability real values (None = not cast in
that fight), less the sim's own median cast time (`data/cast_timing.json`, 109 abilities; gated abilities keep their
own timing; Mo & Krill's prefight Burrow keeps its own). Phase draws are quasi-random like `engine.unused_items`.
`length_factors.py` then keeps each source's expected level (source / gun with the current corrections in duels that
cast on sight) instead of refitting to the in-full ratios, so the holds move when damage lands, not how much the
fitted factors give; held ults need up to 10x (`KEEP_RANGE`; Hyper Beam, Blasted, Develop Queen hit it).
Rows without a class (Graves, Nurse Harrow) get a correction now too.

**Results** (main with Violet / Baba / the Nurse Harrow refit): cast curve |real - sim| 0.40 -> 0.12 over 146
abilities (`validation/cast_timing.md`); gun damage in the first 2 s 0.20 -> 0.27 (real 0.32); sim_vs_win at 27k
all pairs 0.181 -> 0.205, per item 0.277 -> 0.303, damage items -0.018 -> +0.028, edges clear of noise 0.265 ->
0.283; damage audit mix 0.0409 -> 0.0428 (pooled items unchanged, 0.083 -> 0.084). The audit loss is mostly
Tankbuster / Mystic Reverb on spirit heroes: spaced-out casts let the linear charge-up release more per cast, and
the item corrections are pooled over heroes (Grey Talon Tankbuster share 0.096 -> 0.136, real 0.071).
On main after the per-hero item factors (#85), refit with `item_landing_heroes.py --write` after the keep run:
sim_vs_win all pairs 0.178 -> 0.205, per item 0.277 -> 0.302, damage items -0.014 -> +0.026, edges clear of noise
0.261 -> 0.282; damage audit mix 0.0367 -> 0.0377 (the per-hero factors take back most of the Tankbuster loss).

Holds are `AbilityState.held_until`, not the cooldown: Witchmail / Runed Gauntlets cuts and Refresher's reset see a
held ability as ready, so they neither waste a cut on it nor release a "not cast" draw. `length_factors.py` keep mode
is one-shot: it marks the files (meta `cast_timing_kept`) and refuses to rescale them again. Abilities without a
`cast_timing.json` entry (gated ones, Violet and Baba, new abilities after a patch) keep the sim's own timing.

Refit after a patch that changes cooldowns: `fetch_ability_casts.py` (new replays) -> `fit_cast_timing.py real` ->
`fit --write` -> `length_factors.py --write` starting from the factors before the keep run -> `item_landing_heroes.py
--write` (not wired into the patch rerun: `cast_timing.json` and the corrections are static snapshots like
`opener_timing.json`).

### Holds on hit time, precast openers, melee item openers (2026-10-25)

After the cast holds, `opener_timing.py compare` still put 143 of 262 sources > 0.5 s later than real. The sim's
casts followed the real ones, and the cast -> hit time matched too (real median from the replays: Kinetic Carbine
2.3 s vs sim 2.5, Sticky Bomb 3.5 / 3.5, Concussive Combustion 3.25 / 3.25), but the real cast curve lost the fights a
charged or fused ability opens: its cast comes more than PRE_S before the fight's first hit (which is its own hit),
so that fight counted a later cast or none. Paradox's Carbine put 61% of its fight damage in the first 2 s real, 0%
in the sim.

- `fit_cast_timing.py real` now also gives each damage ability its median cast -> hit time (`hit_lag_s`) and a due
  curve (`due_by`): when the first cast's damage lands, counted from the fight's first hit, taking casts up to
  LAG_MAX before the fight whose hit lands from PRE_S before it on.
- `holds()` (PRECAST): for those abilities the holds are the due curve less the sim's median cast and cast -> hit
  time (`_lg` from the audit duels), down to -(cast -> hit time). A negative hold is `mechanics.precast`: after both
  fight starts the ability is cast that long before t = 0 (its charge and gun lock fall before the fight), if its rule
  allows; otherwise it waits for the first chance. 94 of 113 held abilities have some precast values.
- `Mechanics.melee_timing` (on): a melee item holder (Spirit Strike, Spirit Snatch, Melee Charge, Crushing Fists)
  lands one full melee hit at a time drawn from the real holders' first proc (`data/melee_timing.json`,
  `scripts/fight_length/melee_timing.py`, pooled over heroes: 11-19% by 1 s, 64-76% by 20 s), heavy for Melee Charge /
  Crushing Fists; later melee ticks that land pay it back (`counters["melee_debt"]`), so a long fight keeps the fitted
  rate and a short one gets up to one hit more (audit pooled melee share 2.43 -> 2.57, real 2.67). Before, the first melee came at 2.5 s as a fraction of a hit, and holders' procs waited for the weights to
  add up.

Results (main with cast timing -> this, refit in the same order as above): opener timing sources > 0.5 s late
143 -> 124, mean shift -0.78 -> -0.59 s (Carbine first-2 s share 0.00 -> 0.49, real 0.61; Spirit Strike on Bebop
0.00 -> 0.38, real 0.59); damage audit mix 0.0377 -> 0.0372, per-source |log ratio| 0.137 -> 0.124, items 0.102 ->
0.083; sim_vs_win at 27k all pairs 0.205 -> 0.217, damage items 0.026 -> 0.099, per item 0.302 -> 0.309, edges clear
of noise 0.282 -> 0.275. Precast alone: 0.215 / audit 0.0389.

Left: gated abilities keep their own timing (Lash's Death Slam waits ~4 s for its combo, real 62% of its damage in
the first 2 s); precasts that fail their range rule (half of Sticky Bomb's) wait for the fight.

### Combo-held ultimates on real timing

An ultimate with a setup (`patterns.Plan.allows`, ult_after: Lash's Death Slam after Grapple, ...) waited up to
SETUP_WAIT = 4 s for the setup even when its first cast was already held to the real cast time, so the real timing
was counted twice (Death Slam 0% of its damage in the first 2 s, real 62%).

- A first cast held by `mechanics.cast_timing` (`AbilityState.timed`, no casts yet) skips the wait; later casts wait
  as before. A setup ability that is itself held (`held_until`) no longer counts as castable, so it doesn't block.
- `fit_cast_timing.py fit` measures the sim's own timing twice: with the wait (all abilities, as before) and with
  `patterns.ULT_WAIT = False` (only for ultimates that aren't cast on sight with the wait). One run without the wait
  shifted other abilities and lost their holds (Lash's Flog, Grapple, Ground Strike).
- `mechanics.precast` goes earliest first and sees a free gun at its cast time (a later precast's gun lock, or the
  fight-start lock, turned down Death Slam's), and restores the lock when the cast is refused.

Results (main -> this, same refit order): held abilities 113 -> 114 (Death Slam); Death Slam first-2 s share 0.00 ->
0.51 (real 0.62); opener timing sources > 0.5 s late 124 -> 118, mean shift -0.59 -> -0.53 s; Carbine hits by 1 s
22% -> 30%; damage audit mix 0.0380 -> 0.0375; sim_vs_win at 27k (correlation, higher is better) all pairs 0.215 ->
0.213, damage items 0.097 -> 0.093, per item 0.308 -> 0.311, edges clear of noise 0.272 -> 0.276 (flat within noise).

Left: health-gated executes (Killing Blow, Assassinate, Close The Deal, Lethal Venom) need the enemy's real
fight-entry health (sim duels start full); resource gates (Slam Fire rage, Pain Battery, Djinn's Mark stacks) still
land 2-7 s later than real.

### Fight entry health (opt-in), Pain Battery and Slam Fire on real timing

Health-gated abilities (Killing Blow, Assassinate, Close The Deal, Lethal Venom) wait for the target to drop below
their threshold from full health, while real fights start with the target already short (sustain.json
entry_deficit_q: about half start full, a quarter 15%+ short); Slam Fire waited for the last shell, Pain Battery
started empty.

- `Mechanics.entry_hp` (**off by default**, with fight_length): a fighter whose start health wasn't set
  (`Fighter.entry_set`; survive's start_hp sets it, so the overall search keeps its own entry health for the build)
  starts short by a deficit drawn from the real spread for its net worth (phase or rng draw like cast_timing).
  With it on, Pain Battery starts charged by the health Victor is missing.
- Slam Fire (on): a first cast held to real cast timing opens with it whatever the clip
  (`AbilityState.held_opener`; the ultimate setup skip from #92 uses it too). `fit_cast_timing.py` measures such
  abilities with `abilities.PROBE_HELD` (every first cast acts as held) in place of #92's ULT_WAIT pass; ultimates and
  abilities marked `held_opens` take that run.
- `length_factors.py --entry [--target-holds PATH]`: on factors already kept for cast timing (and refit since, #91,
  #78), target = the current corrections in duels at full health with the previous cast_timing.json; rounds scale
  them until the duels as configured give that again. Without it a refit doubled health-gated damage (the landing
  factors already priced in the missing low-health casts: Assassinate share 0.11 -> 0.40, real 0.16) and newly held
  abilities lost their level (Storm Cloud 0.21 -> 0.04, real 0.20).

Results (sim_vs_win is a correlation: higher is better). "This (default)" is measured on main after #96/#97, with
only the Silver, Celeste and Rat King rows refit (`fit_cast_timing.py --hero`, then `length_factors.py --entry
--target-holds --hero`). "With entry_hp on" is a full refit on main after #78/#95, whose own numbers it is compared
with (main moved 0.0314 -> 0.0316 audit between the two):

| | main | this (default) | with entry_hp on |
|---|---|---|---|
| damage audit mix | 0.0316 | 0.0320 | 0.0330 (main 0.0314) |
| sim_vs_win all / damage items | 0.165 / 0.044 | 0.163 / 0.043 | 0.164 / 0.037 (main 0.164 / 0.042) |
| clear of noise / per item | 0.267 / 0.238 | 0.266 / 0.235 | 0.259 / 0.216 (main 0.267 / 0.239) |
| opener timing sources > 0.5 s late (of 222), mean real - sim | 103, -0.47 s | 103, -0.49 s | 83, -0.25 s |

Mean first hit real / main / entry_hp on: Slam Fire 3.3 / 6.0 / 3.2 (3.3 by default); Assassinate 7.4 / 9.6 / 5.9;
Lethal Venom 6.3 / 12.0 / 6.8; Close The Deal 6.2 / 8.6 / 5.6; Killing Blow 6.9 / 11.1 / 9.6; Pain Battery 5.0 / 7.6
/ 6.0; Soul Exchange 4.3 / 4.4 / 2.5 (too early). Entry health puts the executes on real timing but lowers the
per-item win match (Silver, Vindicta, Sinclair lose most; Seven gains), so it stays opt-in: to use it, set
entry_hp=True and rerun `length_factors.py 4 --write --entry --target-holds <cast_timing.json before>`.

Left: Djinn's Mark (stacks build in the fight, real first pop 9.8 s vs sim 12.6 s); with entry_hp, Killing Blow is
still ~3 s late and Soul Exchange ~2 s early. (Executes and Djinn's Mark: next section.)

### Execute gates on real entry health; Djinn's Mark gaps (2026-10-26)

Follow-up of the section above: entry health put the executes on real timing but lowered the per-item win match,
because every fight then started short (shorter fights for every hero, not only the executes). Djinn's Mark popped
~3 s late.

- `Mechanics.entry_gate` (**on**, with fight_length, entry_hp off): a fighter facing an execute (Killing Blow,
  Assassinate, Close The Deal, Lethal Venom: `mechanics.EXECUTE_GATES`) gets the same real entry deficit draw, but
  its health stays; only those gates and their low-health scaling see it (`Fighter.gate_hp` / `gate_frac`). Fights
  against other heroes draw nothing. Levels kept with `length_factors.py --entry --target-holds --hero` for the four
  heroes (target run with entry_gate off).
- Djinn's Mark: in 260 Phantom+ replays, after a mark real Mirage lands no next mark on that enemy within
  VictimStackDuration ~48% of the time at 5 s, ~24% at 8 s (fight still going; `scripts/mechanics/djinn_gaps.py` ->
  `data/djinn_gaps.json`): most first pops are low-stack expiry pops. The sim's steady gun never let marks expire.
  Now (`mirage.MARK_GAPS`, fights booked over real lengths with an rng or phase) each mark draws that gap: no mark
  until they expire and pop. A first cast held to real cast timing pops the marks there are (`held_opens =
  "first_hit"`; the fit's probe counts it on sight by 2 s since the first mark waits for a gun hit). Mirage's rows
  refit with `fit_cast_timing.py --hero Mirage`, then `length_factors.py --entry --target-holds <before> --target-off
  deadsim.heroes.mirage.MARK_GAPS --hero Mirage` (Djinn's Mark length_corr 2.54 -> 6.56: the duel holds one target,
  real Mirage marks several).

Timing (mean first-hit time real / main / this; P(first hit by 1 / 3 / 6 s) real vs this):

| source | real | main | this | used by 1/3/6 s real | this |
|---|---|---|---|---|---|
| Killing Blow | 6.9 | 11.3 | 8.3 | 0.01 / 0.03 / 0.06 | 0.00 / 0.02 / 0.05 |
| Assassinate | 7.4 | 10.2 | 6.2 | 0.02 / 0.06 / 0.13 | 0.07 / 0.10 / 0.17 |
| Lethal Venom | 6.3 | 11.8 | 6.9 | 0.00 / 0.04 / 0.27 | 0.00 / 0.18 / 0.26 |
| Close The Deal | 6.2 | 9.4 | 6.0 | 0.01 / 0.04 / 0.10 | 0.00 / 0.15 / 0.24 |
| Djinn's Mark | 9.8 | 12.2 | 9.1 | 0.06 / 0.10 / 0.23 | 0.05 / 0.10 / 0.21 |

Djinn's Mark split-half (gaps fit on one half of the replays, first-pop curve of the other half; holds as fitted):
mean |real - sim| of the 0-20 s curve 0.164 -> 0.046 (even) and 0.164 -> 0.076 (odd).

Results on main after #100 (sim_vs_win is a correlation: higher is better): sim_vs_win at 27k all pairs 0.159 ->
0.162, damage items 0.041 -> 0.050, clear of noise 0.264 -> 0.265, per item 0.230 -> 0.231 (full entry_hp: per item
-0.023). Damage audit mix 0.0311 -> 0.0317 (Vindicta 0.056 -> 0.061, Danny 0.022 -> 0.026); source levels kept
(Killing Blow share 0.033, Djinn's Mark 0.284 -> 0.273, real 0.291).

Left: Assassinate now ~1 s early (the shot-would-kill check on gate health); Killing Blow ~1.4 s late.

### Killing Blow and Soul Exchange on real timing (2026-10-26)

Follow-up of the section above, on the real cast curves after the cast reader fix (#108). P(first cast by t | fight
still going), Shiv's Killing Blow: real 0.03 / 0.07 / 0.13 / 0.36 by 1 / 3 / 6 / 20 s, main 0.00 / 0.02 / 0.08 /
0.84 (median of the casts 8.5 s real, 11.2 s main): late, and cast in 2.3x the fights. Lady Geist's Soul Exchange: real
0.03 / 0.09 / 0.16 / 0.42, main 0.02 / 0.05 / 0.08 / 0.18 (median 8.6 s real, 6.4 s main): early, and in half the
fights. From the 260 replays (`scripts/mechanics/execute_timing.py` -> `data/execute_timing.json`):

- Most real first Killing Blows in a fight are no execute: by 20 s 26% of fights have a first cast without one (the
  slash on a target at ~55% health for ~7% of its health, or a miss; the ult then sits out its whole cooldown, next
  cast ~200 s later vs ~10 s after an execute's recast), 10% an execute. The sim only cast on an execute.
- Real Geists swap at ~25% health on a ~90% target. They enter fights at ~75% health and take ~1.15x as much from
  other enemies as from their pair enemy: the 1v1 duel rarely opens that gap.
- Shiv's target also takes ~0.9x from others, but the sim's duels already bring it down faster than a real pair
  fight: with that damage seen by the gate the executes came ~3 s early, so Killing Blow doesn't use it.

**Change:**
- `Mechanics.execute_timing` (**on**, with cast_timing): each fight draws a Killing Blow plan, spent at a real time
  (`commit_holds`, the real no-execute first cast curve; an execute if the target is under the threshold by then), wait
  for the execute gate (`exec_share` 0.10 of the fights, fitted on the audit duels so the cast share by 20 s matches),
  or not cast (on cooldown). Soul Exchange's first cast is held to a real first cast time (or not cast; `hold_share`
  0.79, fitted the same way), then its gap gate. Draws like cast_timing (phase or rng; deterministic fights skip).
- `Mechanics.gate_assist` (**on**, with fight_length): Geist's gate health (`Fighter.gate_hp`) is short by a real entry
  deficit and by 1.14x the damage she takes in the duel; the swap's gap and its damage use it. Health stays.
- Levels kept: `length_factors.py --entry --target-entry --target-off MECH.gate_assist,MECH.execute_timing --hero
  Shiv` (and Lady Geist): the target run has the two new flags off and the entry gate as on main (new options
  `--target-entry`, `MECH.flag` in `--target-off`). Killing Blow length_corr 0.65 -> 2.22 (landing x corr 0.23 ->
  0.78), Soul Exchange 0.96 -> 0.40.

**Results:**
- Curves now: Killing Blow 0.04 / 0.05 / 0.12 / 0.36 (quartiles of the casts 4.0 / 7.9 / 13.5 s, real 4.1 / 8.5 /
  13.6), Soul Exchange 0.02 / 0.06 / 0.14 / 0.48 (4.0 / 8.4 / 15.4 s, real 3.7 / 8.6 / 13.7). Mean |real - sim| of the
  0-20 s curve 0.201 -> 0.011 and 0.103 -> 0.021.
- Damage audit, all heroes on main after #112: mix 0.0303 -> 0.0303 (player-weighted).
- Damage audit (full sample, both heroes): Shiv mix 0.03 -> 0.03, Geist 0.01 -> 0.02; Killing Blow share 0.034 ->
  0.031 (real 0.056), Soul Exchange 0.089 -> 0.094 (real 0.139). Split-half (plans and levels fitted on one half, the
  other half audited, against main): source distance Shiv 0.051 -> 0.057 / 0.026 -> 0.025, Geist 0.083 -> 0.086 /
  0.065 -> 0.059 (odd / even audited): flat.
- sim_vs_win at 27k (a correlation: higher is better): all pairs 0.171 -> 0.174, damage items 0.054 -> 0.053, clear
  of noise 0.272 -> 0.273, per item 0.251 -> 0.250: flat.

## Tankbuster minimum damage (2026-10-25)

Follow-up of cast timing (its audit loss was mostly Tankbuster on spirit heroes). In 260 Phantom+ replays (every
hero-vs-hero DamageEvent, `analysis/work/replay_damage` in the project folder) Tankbuster releases on ~93% of ability
hits big enough, with small releases (mean 75-170 per release): Flog 1226 of 1381 hits, Kinetic Carbine 952 of 1005,
Scorn 929 of 1122. By the damage the hit dealt, its trigger share ramps from 0.26 at 80-100 to 0.63 at 120-140 and
0.92 at 165+: the 165 MinimumDamage is checked before the target's resists (which vary). Mystic Burst's 80 is a step
at 80 dealt (0.21 at 60-80, 0.57 at 80-100), so it checks the damage dealt. The sim checked Tankbuster after resists,
so hits of 100-165 dealt never released it: Mo & Krill's Scorn, Drifter's Rend, Holliday's Powder Keg, Mina's Rake.

**Change:** `Hit.pre_mit` (the hit / landing before the target's resists and damage-taken amps); Tankbuster checks it.
The sim's trigger share by damage dealt now ramps too (0.10 at 80-100, 0.42 at 120-140, 0.94 at 165+), a little
later than real (sim resists are lower or replay damage leaves out barrier hits; not fitted).

**Results** (main after cast timing):
- Tankbuster hero x item error (holder-weighted |ln real/sim|) 0.353 -> 0.245 (Mo & Krill 2.37 -> 1.08, Holliday
  1.89 -> 1.11, Drifter 2.26 -> 1.63, Lash 1.17 -> 1.02); pooled holders real/sim 1.36 -> 1.16. All hero x item rows
  0.223 -> 0.212. Same on each half of the sample (even / odd match ids: 0.232 -> 0.224, 0.231 -> 0.216).
- Whole-match damage mix 0.0377 -> 0.0387: Mo & Krill (0.025 -> 0.045), Lash, Holliday. Their items were already over
  in the whole-match mix while Tankbuster was 1.9-2.4x under in the holders-only table: the mix compares the whole
  match (early game without the item) with duels at 30/60/90%, which overweights mid-game items.
- sim_vs_win at 27k: all pairs 0.205 -> 0.204, per item 0.302 -> 0.300, damage items 0.026 -> 0.024: flat.
- A per-hero factor refit (`item_landing_heroes.py`) on top no longer helps held-out data on this main (mix and
  hero x item worse on both halves), so the factors are unchanged.

Left: Paradox (3.3x under) and Bebop (2.1x) Tankbuster; both trigger right in the sim (Kinetic Carbine, Sticky Bomb),
but have few qualifying hits per duel. Grey Talon / Pocket / Mina are 0.88-0.93 (fine).

## Heroes furthest from real damage: refit to the audit, Victor's ult, Bebop's hook (2026-10-25)

Damage audit on main after cast timing (#86) and the timing follow-ups (#90, #92): player-weighted mix distance 0.0378. Many heroes' ability factors
came from the old all-rank sample (Deadman Danny's Close The Deal real share 0.043 there vs 0.098 in Phantom+).

- **Refit straight to the audit.** `length_factors.py` can't redo a refit hero's length_corr once the factors are
  scaled for cast timing (keep mode refuses; `--refit` targets the in-full ratio of duels with held casts, which is
  not what the landing fit saw: held-out 0.040 -> 0.063). So, per hero: `refit_landing_heroes.py --iterate 2
  --sample phantom` (in-full landing, the dummy page), then 3 rounds of audit + `scripts/ability_corr_heroes.py
  --hero H --write` (length_corr x (real/sim)^(n/(n+20)) per ability, from the audit's sources), then audit +
  `item_landing_heroes.py --hero H --write` (new `--hero`: refits that hero's item rows, keeps everyone else's;
  without it the script replaced the whole "heroes" block).
- **Held-out check.** Fit on even match ids, audit the odd ones, then the reverse. Kept only heroes better both
  ways (checked again after #90): Venator, Infernus, Victor, Silver, Seven, Vyper, Paige, Mirage, Ivy, Kelvin, plus
  Bebop (needs a row for the new hook; one half better, one worse). Rem was better before #90, not after. Worse in one direction (left as they were): Shiv, Baba, Billy, Celeste, Warden, Violet;
  worse or flat held-out: Paradox, Vindicta, Danny, Drifter, McGinnis, Lash, Grey Talon, Dynamo, Lady Geist, Viscous.
  Haze, Yamato, Sinclair and Apollo were left to the fight-combo PR (#78).
- **Victor (`heroes/frank.py`, `data/victor_revive.json`, `scripts/mechanics/victor_revive.py`).** Real ult damage
  is 53% the T1 per-bullet bonus ("while on cooldown") and 47% the revive blast. In 59 Phantom+ replays (4.6
  revives a match) the ult is still on cooldown at the start of 11% of his lane fights and 30-50% later; the sim
  always started with it ready. Fights with fight_length and an rng or fight phase now draw the seconds since his
  last revive (20 bins per phase) and start with the rest of the cooldown left.
- **Bebop (`heroes/bebop.py`).** Grapple Arm deals 0.7 x light melee damage on hit (raw ability data: Damage 0 with
  an ELightMeleeDamage stat_scale 0.7, dropped by `data/game/abilities.json`). Replays: one hit on 42% of casts,
  median 51 before 8 min and 96 at 30-40 min, ~1 s after the cast. The sim dealt 0 (real 4.6% of his damage).
  Other zero-base scaled properties the normalizer drops (Kelvin Ice Path ExplodeDamage, Magnetic Flux GrabDamage,
  Setup Bishop PulseDamage...) are a possible follow-up.

Results (full Phantom+ sample, on main after #92): mix 0.0378 -> 0.0331; Vyper 0.076 -> 0.018, Mirage 0.110 ->
0.026, Victor 0.059 -> 0.018 (ult share 0.023 -> 0.056, real 0.058), Paige 0.066 -> 0.017, Seven 0.050 -> 0.026,
Infernus 0.043 -> 0.021, Bebop 0.023 -> 0.021. sim_vs_win at 27k flat (checked on main after #90: all pairs
0.167 -> 0.166, per item 0.235 -> 0.238, damage items 0.040 -> 0.038). `damage_audit.py` writes to
`$AUDIT_OUT.json/.md` when set.
Left: Paradox Kinetic Carbine hit count (real often partly charged, ~3.7 hits per 1000 gun dmg vs sim 2.0) and
Bebop Sticky / Uppercut hit counts (both drive Tankbuster procs).

### Deadman Danny and a per-ability check (2026-10-25)

The mix distance above only compares gun / abilities / items / melee, so it misses a hero whose ability total is right
but whose abilities are off against each other. Danny was like that: Close The Deal 0.030 of his damage vs 0.098
real, Strix Salvo 0.31 vs 0.25, Chimera Mk1 0.27 vs 0.20. The per-ability check is half the summed share gaps over every
source. The same refit as above was tried on the 28 heroes not refit yet, fit on one half and audited on the other,
both ways. Only Danny got better on both measures both ways (sources 0.113 -> 0.019 and 0.119 -> 0.018, mix 0.032 ->
0.025 and 0.037 -> 0.020). Full sample (main after #78): Danny sources 0.116 -> 0.014, mix 0.035 -> 0.022 (Close The Deal 0.096,
Strix 0.247, Chimera 0.200), audit 0.0314 -> 0.0306 (0.0316 -> 0.0309 on main after #97, Apollo unchanged). Paradox, Vindicta, Shiv, Pocket, Solomon and the rest were
mixed or worse on one half and were left as they were.

## Apollo: slow-gun players back in the fits, cast timing rows (2026-10-25)

Apollo had no `data/cast_timing.json` rows and the worst audit mix (0.20). The replays were not the gap: the cast
timing replays hold 1,366-1,812 Apollo fights per ability. The sim side was: `landing_rates.gun_known` needed 150 API
hero hits, and Apollo's gun (0.38 s cycle) lands a median 69 a Phantom+ match (300 shots, vs 334 / 1360 over all
heroes), so 6 of 111 Apollo players were in the audit, the landing fits and the cast timing sim curves (MIN_DUELS
30 dropped him).

- `landing_rates.SLOW_GUNS` gives a hero its own (min hits, min shots): Apollo (40, 150), about the old limits x his
  shots share, 92 of 111 players. `own_aim` replaces the hard-coded 300 shots in `skill_of` and the audit. The
  0.20 was those 6 gun-heavy players: with 92 the mix is 0.06 before any refit (real gun share 0.11, not 0.24).
  Others with the same gap (The Doorman 5%, Violet 1%, Kelvin 14%, Solomon 31% of players known) need their own
  refit before they join.
- `fit_cast_timing.py fit --hero NAME [--write]` fits one hero (all its players) and swaps only its rows into the
  data file and the report. Apollo: Sigil, Riposte and Flawless Advance held (sim cast all three on sight; real by
  3 s 0.37 / 0.33 / 0.21), timing curve gap 0.333 -> 0.079; the ult keeps its health gate (not on sight).
- Then 3 rounds of audit + `ability_corr_heroes.py --hero Apollo --write` and `item_landing_heroes.py --hero Apollo
  --write`. A landing refit first gave the same end factors (length_corr absorbs it), so it was left out.

Held-out (fit on even match ids, audit odd, and the reverse), Apollo mix distance: 0.065 -> 0.045 and 0.071 ->
0.048 (cast timing alone: 0.065 / 0.078). Full sample: Apollo 0.06 -> 0.04; player-weighted mix 0.0314 on main
(6 Apollo players) -> 0.0316 (92), other heroes unchanged. sim_vs_win 27k: all pairs 0.164 -> 0.165, damage items
0.042 -> 0.044, per item 0.239 -> 0.238; Apollo's own 129 pairs 0.31 -> 0.28 (noise level at that n).
Left: Melee Charge on Apollo 5x under (real 0.42 of gun damage while held, sim 0.08), Itani Lo Sahn cast in 80% of
sim duels by 20 s vs 43% real (health gate, duels to the death).

## Violet, The Doorman, Kelvin, Solomon: the other slow guns (2026-10-25)

The Apollo gap again: their guns land a median 67 (Violet), 99 (The Doorman), 98 (Kelvin), 129 (Solomon) API hero
hits a Phantom+ match, so 150 hits kept 4 of 424 Violet, 2 of 39 Doorman, 12 of 88 Kelvin and 42 of 137 Solomon
players. `landing_rates.SLOW_GUNS` gives them (40, 150), Kelvin (55, 150): 376, 38, 80, 136 players.

- `fit_cast_timing.py fit --hero NAME --write` for each: Violet all four abilities held (curve gap 0.190 -> 0.050),
  The Doorman Call Bell, Luggage Cart, Hotel Guest (0.399 -> 0.164), Solomon refit with all players (his three rows
  had come from 42; 0.585 -> 0.153).
- Then 3 rounds of audit + `ability_corr_heroes.py --write` and `item_landing_heroes.py --write` for those three.

Held-out (fit on even match ids, audit odd, and the reverse), mix distance with the new players, before -> after:
Violet 0.043 -> 0.031 / 0.036 -> 0.033, The Doorman 0.185 -> 0.036 / 0.217 -> 0.058, Solomon 0.032 -> 0.014 /
0.080 -> 0.054. Kelvin got worse both ways with his holds (0.056 -> 0.068 / 0.024 -> 0.072: holding his casts doubles
his gun share, real 0.09, and the refit overshoots abilities) and flat without them (0.051 / 0.024), so he only
gets the extra players: no cast timing rows, factors from PR #91 kept.
Full sample: Violet 0.051 -> 0.028, The Doorman 0.285 -> 0.019, Solomon 0.049 -> 0.018, Kelvin 0.046 -> 0.040;
player-weighted mix 0.0309 -> 0.0302 with 670 more players. sim_vs_win 27k (correlation, higher is better) flat:
all pairs 0.164 -> 0.163, damage items 0.042 -> 0.040, per item 0.237 -> 0.237.
Left: The Doorman's corrections (x3-4) rest on 38 players; Violet's four real cast curves are near identical (ult
cast by 20 s in 98% of fights), worth a look in the cast replays; Solomon's Develop Queen corr sits at the 10 cap;
Rem, Paige, Sinclair also keep under half their players at 150 hits.

## Close-range items on far heroes: Stalker's reach, melee openers (2026-10-26)

Tyler: the site recommended Stalker and Melee Charge to Vindicta, who plays too far away to use them (Phantom+
builds had Melee Charge at 18k, Stalker at 27k; Grey Talon, McGinnis, Mina, Sinclair... had Spirit Snatch / Stalker
the same way). Vindicta at 18k, popular build + item: Melee Charge +26% score (melee damage 4 -> 85 per fight),
Stalker +16%.

- Melee openers. `Mechanics.melee_timing` gave every melee item holder one full opening melee (heavy for Melee
  Charge) in ~65% of fights, drawn from the holds pooled over real holders. Later melee ticks pay it back, which keeps
  the fitted rate for heroes who melee often, but Vindicta lands 0.0094 melees/s even with a melee item, so the debt
  was never paid and the opener was ~6x her real melee. Every hero with real opener rows melees >= 0.036/s with one
  melee item (Bebop the lowest) and opens about as often as the pool (real by 20 s / pooled 0.45-1.17, no trend with
  rate). Below `MELEE_OPEN_FULL_RATE` = 0.036 (outside the data) a hero now opens in rate / 0.036 of those fights:
  Vindicta 26% of them (~17% of all fights, was ~65%), McGinnis 20%, Haze 52%, Infernus 71%; heroes with rows
  unchanged. Real low-melee heroes almost never
  buy these items (11 melee item holders among them in the 600-match sample), so their landing can't be checked
  directly; their absence is the evidence.
- Stalker procs off cooldown on a bullet hit with the target within 8 m. It took a per-bullet chance p_within(8.5),
  so a hero 8 m away 7-13% of the time procced it about every 1 / p bullets: on cooldown. Now each proc counts x
  cooldown / (cooldown + the expected wait for the drift to bring the target within 8 m) (`FX.reach_share`, the mean
  field abilities use, `Engine.reach_ready`): Vindicta vs typical enemies 0.24-0.35, close heroes 0.55-0.75. Real
  holders proc it later than the old sim on every hero (opener timing: used by 1 / 3 / 6 s real 0.08-0.30 / 0.32-0.48 /
  0.46-0.59, sim 0.38-0.81 / 0.65-0.95 / 0.86-1.0), which the old landing factors (pooled 0.754, per hero ~0.63)
  absorbed. Refit: pooled 0.754 -> 0.946, then `item_landing_heroes.py --item Stalker --write` (new option: refit one
  item's rows): Abrams 0.66, Bebop 0.89, Billy 0.74, Calico 0.76, Silver 0.69, Yamato 0.63, Drifter 1.0 (cap; real/sim
  1.30). The 8 Stalker holders on low-melee heroes: real/sim 1.16 -> 0.97.

Results (main -> this): damage audit player-weighted mix 0.0311 -> 0.0313 (0.0317 -> 0.0317 after rebasing on #103, 0.0309 -> 0.0310 on #101),
pooled Stalker real/sim 1.06 -> 1.11 (Drifter at the cap), items |log real/sim| 0.158 -> 0.164; most of that is Rebuttal 1.26 -> 1.61, whose sim damage is a
handful of parries per player and flips with any change to a fight (per-hero rows move both ways: Bebop 0.13 -> 0.07,
Wraith 0.02 -> 0.10 of gun damage); turning the melee cap off leaves it the same. sim_vs_win 27k: all pairs 0.159 ->
0.168, damage items 0.041 -> 0.063, edges clear of noise 0.264 -> 0.264, per item 0.230 -> 0.237. Mean sim gain per
1000 souls: Spirit Strike 0.114 -> 0.097, Spirit Snatch 0.084 -> 0.068, Melee Charge 0.070 -> 0.057; on Vindicta
Melee Charge 0.049 -> 0.009, Spirit Snatch 0.106 -> 0.022 (Stalker is a movement item, not in sim_vs_win). Vindicta's
overall search: no Stalker or Melee Charge at any budget (18k: Mystic Shot, Headshot Booster, Locket... ; 27k: Focus
Lens, Toxic Bullets...). Stalker's movement speed value (movement_value.json, pooled over holders) is unchanged.

## Rem, Paige, Sinclair: just under the hit cutoff; Violet's cast curves were cooldown cuts (2026-10-26)

Rem (median 551 shots / 133 API hero hits a Phantom+ match), Paige (447 / 135) and Sinclair (685 / 141) sit just under
150 hits, so `gun_known` kept 23 of 62, 58 of 139 and 20 of 56 players. `landing_rates.SLOW_GUNS` gives them (60, 200):
57, 135 and 55 players.

Violet's four real cast curves were near identical (each "cast" in 97-99% of fights by 20 s) because the replay reader
took every new cooldown start as a cast. Two things move the start without a cast: cooldown cuts (Violet's Living Ink
hits cut her other cooldowns 1.5 s: 75% of the dropped Violet rows land within 0.1 s of a hit by another of her
abilities, 2% of the kept ones) and pauses (they shift the tick -> game time offset, 1-10 stretches a replay).
`fit_cast_timing.real_casts` keeps a row only when its start is the game time in one of the replay's offset
stretches, or up to 20 s later and past the ability's last start (cooldown after the duration: Rem's Lil Helpers).
Cuts were 63% of Violet's rows, 63% of Rem's, 76% of Deadman Danny's, 3-20% for most heroes. Real cast by 20 s:
Violet's Abstract Landscape 0.98 -> 0.36, Flow State 0.99 -> 0.80, Still Life 0.99 -> 0.87; Rem's Naptime 0.98 ->
0.55; Deadman Danny's Rocketeer 0.91 -> 0.55; 50 of 170 real rows move by more than 0.05
(`validation/cast_timing_real.json` is refit for all heroes; holds were refit only for Rem and Violet).

Cast timing refit (`fit_cast_timing.py fit --hero`) for all four, then 3 rounds of audit + `ability_corr_heroes.py`
and `item_landing_heroes.py`. Held-out (fit on even match ids, audit odd, and the reverse), mix distance with the new
players, before -> after:

| hero | fit odd, audit even | fit even, audit odd | kept |
|---|---|---|---|
| Rem | 0.089 -> 0.036 | 0.132 -> 0.045 | holds + refit |
| Paige | 0.018 -> 0.044 | 0.038 -> 0.035 | players only |
| Sinclair | 0.019 -> 0.026 | 0.066 -> 0.050 | players only |
| Violet | 0.024 -> 0.035 | 0.032 -> 0.037 | holds + refit |

Violet keeps the new holds although her mix is a little worse: the old holds were fitted on the cut rows (her ult
held as cast by 20 s in all but 2% of fights), and sim_vs_win 27k (correlation, higher is better) is the same with
either: main all pairs 0.162 / damage items 0.048 / per item 0.233; this branch 0.163 / 0.037 / 0.237; with Violet's
old holds 0.162 / 0.039 / 0.236. Full sample: Rem 0.108 -> 0.024, Violet 0.028 -> 0.036, Paige 0.026, Sinclair 0.040;
player-weighted mix 0.0315 -> 0.0313.
Left: the other 46 heroes' holds still rest on the old real curves (biggest moves: Deadman Danny's Rocketeer, Graves'
ability_necro_gravestone, Ivy's Air Drop, Grey Talon's Guided Arrow); refit hero by hero with a split-half check.
`fight_patterns/replay_openers.py` filters cuts with one offset per replay, so it drops real casts after a pause.

## The other heroes' cast holds on the fixed real curves (2026-10-26)

After the cast reader fix above, 21 more heroes held a first cast whose real curve moved by more than 0.05 (Deadman
Danny's Chimera Mk1 0.40, Graves' Borrowed Decree 0.28, Ivy's Air Drop 0.25, Grey Talon, Seven, McGinnis, ...). Each was
refit on its own (`fit_cast_timing.py fit --hero`, then 3 rounds of audit + `ability_corr_heroes.py` and
`item_landing_heroes.py`) on the even or odd match ids of the sample and audited on the other half
(`AUDIT_HEROES=name` audits one hero's players, ~5 s a half). The comparison is with the same refit on the old holds
("ref"), since a half-sample refit alone moves the mix; main's own factors ("base") were fitted on both halves.
Kept only where the mix is better on both halves and the per-source gap (half the summed |real - sim| share over all
sources) is not worse by more than 0.005:

| hero | half audited | base | ref (old holds, refit) | new holds only | new holds + refit |
|---|---|---|---|---|---|
| Ivy | even | 0.039 | 0.036 | 0.054 | 0.031 |
| Ivy | odd | 0.041 | 0.039 | 0.051 | 0.033 |
| Vindicta | even | 0.069 | 0.023 | 0.077 | 0.023 |
| Vindicta | odd | 0.055 | 0.022 | 0.065 | 0.024 |
| Deadman Danny | even | 0.022 | 0.028 | 0.076 | 0.018 |
| Deadman Danny | odd | 0.025 | 0.028 | 0.081 | 0.026 |

Kept: Ivy and Vindicta (Vindicta's gain is mostly the refit: Assassinate's length_corr 0.21 -> 0.35, Crow Familiar
1.29 -> 1.62; the new holds are level with the old ones there). Deadman Danny is borderline (mix better than ref
both ways, per-source 0.021 -> 0.027 on the odd half) and keeps #98's audit fit. The other 18 were mixed or worse
on the held-out half; "new holds only" is worse for most because their length corrections were fitted to the old
holds. Full sample: Ivy 0.040 -> 0.030, Vindicta 0.062 -> 0.018; player-weighted mix 0.0313 -> 0.0302.
sim_vs_win 27k (correlation, higher is better) is flat: all pairs 0.172 -> 0.170, damage items 0.058, per item
0.244 -> 0.243.

## Melee hits grow with weapon damage; Uppercut procs spirit items (2026-10-26)

The hero calibration thread found the sim's Exploding Uppercut far smaller than real (sim median 98 before resists,
none at 165+; real median 104 after resists, 90th percentile 187). `scripts/mechanics/melee_scaling.py` (260 Phantom+
fight replays, every hero-vs-hero DamageEvent, + the validation sample's builds and real weapon power):

- Uppercut is one hit per victim, the size of the victim's own light melee hit from the same Bebop (ratio 1.0), and
  melee-resisted, not spirit-resisted (no trend with the victim's spirit resist). So the ability is right and the
  light melee formula is short: real / (base + boon growth) x (1 + melee bonus) x (1 - melee resist) climbs with the
  attacker's real weapon power, within the same match minute, for Uppercut and for every hero's light melee alike
  (lowest fifth of basic melee hits: 0.99 below 10% weapon power, 1.33 at 30-60%, 1.69 above 100%). It is flat with
  0.5 x the weapon bonus (0.97 / 1.00 / 1.08 / 1.09 / 1.05); 1.0 overshoots (0.76 above 100%). Now
  `engine.MELEE_WEAPON_SCALE` = 0.5: every melee hit (basic and ability: `Fighter.melee_mult`) x (1 + melee bonus +
  0.5 x weapon bonus). Uppercut stays ~1.10 x the formula at every weapon power (not modeled).
- Uppercut alone on a tick releases Tankbuster on 24% and Mystic Burst on 19% of holders' hits; Grapple Arm and basic
  melee (also melee damage) never do. `AbilityImpl.spirit_procs`: Uppercut's hits pass Mystic Burst / Tankbuster's
  spirit check (their MinimumDamage checks unchanged).
- On-melee items proc on ability melee hits too: Spirit Snatch on 72% of Grapple Arm hits by holders, 33% of Uppercut,
  27% of basic melee; Spirit Strike 44 / 17 / 11%. The sim procced them on basic melee only. `items_fx._any_melee`:
  Spirit Snatch, Spirit Strike, Lifestrike / Melee Lifesteal (and its slow) proc on any non-item melee hit, an ability
  hit weighing its landing factor. Melee Charge / Crushing Fists stay basic-melee only (heavy melee).

Refits, so damage totals stay where the audit had them (bigger hits, fewer of them): every hero's melee rate x (old /
new sim melee per gun damage, two rounds; Bebop 0.0396 -> 0.030, Venator 0.195 -> 0.12, Billy 0.218 -> 0.151) and the
length_corr of the abilities that scale with light melee (Uppercut 1.71 -> 1.44, Grapple Arm 2.18 -> 1.74, Calico
Leaping Slash, Yamato Flying Slash, Viscous Puddle Punch, Drifter Rend, Billy Bashdown, Silver Boot Kick); then Spirit
Snatch / Spirit Strike: pooled landing x new / old pooled real/sim (1.213 (uncut) -> 0.853, 1.073 -> 0.872) and
`item_landing_heroes.py --item "Spirit Snatch" --item "Spirit Strike"`.

Results (main -> this, full sample): damage audit player-weighted mix 0.0310 -> 0.0316, sources 0.0304 -> 0.0306;
Bebop Mystic Burst real/sim 1.53 -> 1.20, Spirit Snatch 1.09 -> 0.96, Spirit Strike 1.23 -> 0.97, Uppercut 1.00 ->
1.00; Tankbuster stays 1.57 (Bebop's spirit builds rarely reach 165 before resists; real Uppercut releases it even at
84-150 dealt). Split halves (even / odd match ids; the Spirit Snatch / Strike refit fit on one half, audited on the
other): mix 0.0343 -> 0.0345 and 0.0309 -> 0.0318, hero x item |log real/sim| 0.210 -> 0.208 and 0.207 -> 0.204
(melee and Mystic Burst / Tankbuster rows 0.256 -> 0.241, 0.248 -> 0.232). sim_vs_win 27k: all pairs 0.171 -> 0.169, damage items 0.070 -> 0.067, edges clear of noise
0.265 -> 0.267, per item 0.240 -> 0.241 (flat); mean gain per 1000 souls Spirit Snatch 0.066 -> 0.060, Spirit Strike
0.094 -> 0.093. On main after #106/#108: audit mix 0.0302 -> 0.0308.

## Tankbuster on Bebop: Uppercut releases it on a flat share of hits (2026-10-26)

Bebop's Tankbuster was 1.55 x under real in the holders-only table (43 holders). Replays (260 Phantom+ fight
replays, every hero-vs-hero DamageEvent with victim health) say Tankbuster's own rule is right: a release is exactly
(40 + 7.5% of the victim's health before it) x charge (ratio 1.00 at 14 s+ since the last release, 0.68 at 7-14 s),
the charge is shared over victims (not per victim), and Tankbuster per Sticky Bomb damage for Bebop holders is 0.25
real vs 0.26 sim. Sticky Bomb triggers 88% of Bebop's real releases, Uppercut ~10%. The same 43 players are ~1.5 x
under per gun on Sticky Bomb (5.05 vs 3.19) and Uppercut (1.04 vs 0.77) too: the Bebops who buy Tankbuster barely
shoot, so most of the gap is the gun denominator, not the item (all Bebops by game phase: Sticky Bomb per gun
0.97-1.02 real/sim, Tankbuster 1.10 late).

What was wrong: Uppercut releases Tankbuster on a flat share of its hits whatever their size (215 Uppercuts alone on
their tick by 27 holders: 7-26% in every 20-damage bin from 80 to 200 dealt, 38 of 215 overall; the misses come a
median 37 s after the last release, so not for lack of charge). The sim applied the 165 minimum, so only 5% of its
Uppercuts released. Now `AbilityImpl.tankbuster_chance` (Uppercut: `bebop.TANKBUSTER_CHANCE` = 0.18) releases it on
that share of hits and skips the minimum; Mystic Burst keeps its 80 dealt check (its Uppercut share falls with hit
size in replays, likely holders selling it late, so not changed). Nothing refit: Bebop has no per-hero Tankbuster
factor and the pooled one is above 1 (uncut).

Results (main -> this, full sample, same machine): audit mix 0.0309 -> 0.0308, hero x item |log real/sim| 0.2335 ->
0.2328; Bebop Tankbuster 1.53 -> 1.35, Bebop sources 0.0252 -> 0.0245; split halves (even / odd match ids, Bebop
only, nothing fitted): sources 0.0292 -> 0.0290 and 0.0212 -> 0.0212, odd-half Tankbuster 1.12 -> 1.04 (even half
under 20 holders). sim_vs_win 27k for Bebop unchanged (only Bebop's Uppercut changes). Left: the gun of spirit-built
Bebops; Tankbuster under on Paradox / Drifter / Violet (pooled real/sim 1.42, uncut) is not this.

## Paradox's Carbine count (2026-10-26)

Paradox had the 6th widest mix gap (0.062: gun 0.28 vs 0.24 real, melee 0.046 vs 0.025, Kinetic Carbine / Pulse
Grenade / Swap 1.2-1.5x under per gun damage, Tankbuster 1.6x, Mystic Burst 1.8x, Spirit Burn 2.6x). In 70 Phantom+
replays (`scripts/mechanics/carbine_replays.py`, fight-length raw) against the audit's own duels:

| | real | sim |
|---|---|---|
| Carbine hits per 1000 gun damage | 3.7 | 1.9 |
| Carbine hit, median, at 30 / 60 / 90% of the match | 196 / 432 / 508 | 351 / 613 / 888 (before landing) |
| his gun hit, median, same points | 17 / 26 / 31 | 17 / 26 / 31 |
| Carbine hits per fight (fights where he dealt 300+) | 0.67-0.77 | 0.60-0.68 per duel |
| gap from his last gun hit to a mid-fight Carbine hit, median | 3.2 s | 2.9 s |

So his gun hits are right and the Carbine hit is ~0.6x the sim's full-charge formula, at every stage and at T2 and T3
alike (a Carbine hit is 11.6x his median gun hit at 30% of the match, 16.4x at 90%, sim 21-29x). A short charge
explains part of it (hits that come less than 2 s after his last gun hit are 5.6-9.4x his gun hit, longer ones level
off at ~13x), the rest is the formula. Per fight the count is right; the gap is that a real fight is short and
mostly Carbine-opened (half the hits are the fight's first damage), so real Paradox lands twice the Carbines for his
gun damage. 1102 of 1375 real Tankbuster releases come with a Carbine hit (Swap 216, Pulse Grenade 28), so Tankbuster
and Mystic Burst follow the count.

Tried, on even/odd match halves (fit the ability length corrections on one, audit the other):

| | mix, odd half | mix, even half |
|---|---|---|
| main | 0.054 | 0.074 |
| refit (3 rounds `ability_corr_heroes.py --hero Paradox`) | 0.051 | 0.036 |
| Carbine at 0.6x + refit | 0.065 | 0.055 |
| Paradox fights 0.877x the pooled length (fit_length.py's hero_mean_ratio) + refit | 0.051 | 0.034 |
| the same at 0.7x + refit | 0.049 | 0.034 |

The smaller Carbine is worse: Mystic Reverb echoes the hit (1.37x under) and the length correction just scales the
hit back up, so the count stays as it is. Shorter Paradox fights move Tankbuster a little (1.63 -> 1.42 at 0.7x) and
need a per-hero fight length the engine doesn't have. Kept: the refit alone, better on both halves (redone on main after #107/#110: odd 0.058 -> 0.052, even 0.075 ->
0.043). Full sample: Paradox 0.064 -> 0.045 (gun 0.278 -> 0.252, abilities 0.435 -> 0.502, real 0.483; length_corr
Pulse Grenade 1.236 -> 1.680, Kinetic Carbine 1.204 -> 1.437, Paradoxical Swap 1.526 -> 2.350), then
`item_landing_heroes.py --hero Paradox` (Express Shot, Headhunter barely move); player-weighted audit 0.0308 ->
0.0303, other heroes move only by duel noise. sim_vs_win 27k (correlation, higher is better) flat: all
pairs 0.171 -> 0.172, damage items 0.054 -> 0.055, per item 0.251. Left: Tankbuster
1.72x under and melee 0.6x over; the count needs short, Carbine-opened fights in the duel model.

## Carbine pokes (2026-10-26)

Follow-up of "Paradox's Carbine count": where real Paradox's extra Carbines per gun damage come from. In the 260
fight-length replays (`scripts/fight_length/ability_pokes.py`, fit_length.py's fights: gaps < 5 s, 4+ hits both
ways):

| | real |
|---|---|
| Carbine hits outside any fight (pokes: a lone hit, or a target that doesn't answer) | 58% (his gun damage: 44%) |
| Carbine hits per 1000 gun damage, in fights / in all | 2.78 / 3.73 (sim 1.9) |
| poke hits per fight of his | 0.55 |
| median Carbine hit / his median gun hit, in fights / pokes | 13.7x / 21.5x (sim formula 21-29x) |
| fights opened by a Carbine | 24% (the sim's precast already opens ~25%) |
| Tankbuster with the Carbine hit, in fights / pokes | 39% / 48% |

So the duel was not missing Carbine-opened fights: it was missing the pokes beside them, which are full-charge hits
(the formula's size), while hits in fights, openers included, are 0.64x that. New `Mechanics.pokes` (on with
fight_length): an ability with a used row in `data/ability_pokes.json` lands its real poke hits per fight beside the
duel (`fight.add_pokes`): one cast on the duel's target in a fresh engine (full health, cooldowns ready, no gun, no
other casts, 10 s for Mystic Reverb's echo and DoTs), its damage and procs added x pokes_per_fight to the duel's
damage, the fight itself untouched. `survival.survive` (overall score, sim_vs_win) adds the hero's own pokes too.
Kinetic Carbine in a fight deals `chrono.CARBINE_FIGHT_HIT` = 0.64 x the formula, a poke the full hit. Only Paradox's
Carbine is used: it is the one ability whose poke hits are much bigger than its fight hits (Sinclair's Vexing Bolt
1.5x is next); other abilities with many pokes (Grey Talon Guided Owl, Ivy Air Drop, Lurking Terrors) are in the
file for later.

Split-half (fit on one half: 3 rounds `ability_corr_heroes.py --hero Paradox`, then 3 rounds of
`item_landing_heroes.py --hero Paradox` with an ability round between; audit the other half; same recipe for both):

| held-out half | mix, main | mix, pokes | sources, main | sources, pokes | holders' item log error, main | pokes |
|---|---|---|---|---|---|---|
| odd | 0.051 | 0.031 | 0.049 | 0.026 | 0.32 | 0.09 |
| even | 0.044 | 0.035 | 0.045 | 0.037 | 0.43 | 0.14 |

(Two item rounds on main change nothing; the gain is the pokes.) Full sample: Paradox 0.045 -> 0.030, sources
0.041 -> 0.024; holders-only real/sim Tankbuster 2.08 -> 1.14, Mystic Burst 1.81 -> 1.12, Mystic Shot 1.49 -> 1.24,
Spirit Burn 2.32 -> 1.00, Mystic Reverb 1.12 -> 0.99. length_corr Kinetic Carbine 1.437 -> 1.052, Pulse Grenade
1.680 -> 1.724, Swap 2.350 -> 2.344. Paradox's Mystic Reverb row falls to 0.315: a poke's echo hits a full-health
target (+10% of current health) every time, while real Reverb lands 0.3-0.37 echoes per Carbine hit in pokes and
fights alike. Player-weighted audit 0.0303 -> 0.0299 on main after #113 (only Paradox moves). sim_vs_win 27k flat: all pairs 0.172 -> 0.171, damage items 0.055 -> 0.054, per item
0.251 -> 0.251 (Paradox is 1 of 44 heroes and pokes only add his own damage). Left: melee 0.63x over.

## Item rows per total damage (2026-10-26)

The audit's item tables (and so `item_landing_heroes.py`, which fits on the hero x item rows) divided an item's
damage by the holder's gun damage while it was owned. The sim follows how much a player shoots only through build
and aim (per-player real vs sim gun share correlates 0.3-0.8 by hero), so a build that barely shoots gets a sim gun
denominator that is too big: Bebop's Mystic Reverb holders' real gun share is half the sim's, and Tankbuster, Sticky
Bomb and Uppercut all read ~1.4x under on those Bebops (PR #110). Divided by all of the holder's damage while owned
instead, Bebop Tankbuster reads 0.97 (was 1.34), Mystic Burst 1.03 (1.16).

Per total damage the rows are steadier: the even/odd match halves' hero x item ratios agree better (mean |log A -
log B| 0.105 -> 0.072, correlation 0.91 -> 0.95, 120 shared rows). Fitting the per-hero item factors (two passes of
`item_landing_heroes.py` from main's factors) on one half and auditing the other:

| fit half -> audit half | per-source gap, per gun fit | per total fit | mix, per gun fit | per total fit |
|---|---|---|---|---|
| even -> odd | 0.0361 | 0.0346 | 0.0350 | 0.0347 |
| odd -> even | 0.0331 | 0.0319 | 0.0295 | 0.0300 |

(per-source gap = player-weighted half the summed absolute share gaps over every source.) Full sample after two
passes, on main after #117: mix 0.0284 -> 0.0274, per-source gap 0.0278 -> 0.0257; 139 hero x item factors (was 127),
mostly lower (Bebop Mystic Reverb 0.56 -> 0.36, Tankbuster on Bebop/Celeste/Rem/Solomon now just under 1). sim_vs_win
27k (on main after #114): all pairs 0.175 -> 0.173, damage items 0.054 -> 0.052, edges clear of noise 0.273 -> 0.270, per item 0.251 -> 0.248
(as flat as PR #85's 0.176 -> 0.173). `AUDIT_NORM=gun` gives the old tables. The per-source ratios (and
`ability_corr_heroes.py`) stay per gun: they pool every player of a hero, where per gun and per share have the same
fixed point. Scripts that import the audit's `sim_player` for its held-item rows (`item_landing.py`, `length_factors.py`) keep per gun: only the audit's own run defaults to total. The pooled `item_landing.py` fit is unchanged
(per gun; refitting it moves pooled factors a lot, see "Per-hero item factors").

## Baba's gun: 8.8 per shot, not per pellet (2026-10-26)

Baba had the audit's widest mix gap (0.093) with Torment Pulse 2.17x under per gun, though Torment Pulse itself matches
replays (uptime and hit size). The anchor was off: her gun dealt 2.0x real damage per shot (sim gun damage / shots vs
replay gun damage / `shots_fight4`, `gun_calib/gun_stats.json.gz`; other heroes 0.93-1.33x), and every Baba ability,
melee and item factor is fitted relative to gun damage, so all her sources ran 2-3.6x real per fight second while the
time-based Torment Pulse could not follow.

Replays: a Baba gun hit is one damage event per shot. In the first 70 s (level 1, no items) the values peak at 9 (8.8
body) and 14 (x1.65 head) with steps near 3 and 6; almost none reach 17-26, which 2-3 pellets of 8.8 would give
although the API counts 2.14 pellets per hitting shot. Mo & Krill's 2.82 x 4 peak at 3, 6, 9, 12 as listed. So the
data's 8.8 (and its level growth) is the whole shot: `build.SHOT_SPLIT_PELLETS` divides it by the pellets (and
`BuildUp.per_hit`). Threadsap's gun bonus is one event on the tick of 74-78% of gun hits, one shot's worth each: now
once per landed shot, not per pellet. After the split the gun reads 0.67x real per shot.

Refit of Baba only (`refit_landing_heroes.py --iterate 2`, 3x `ability_corr_heroes.py`, `melee_audit_fit.py`,
3x `ability_corr_heroes.py` again since the melee rate drives Granny Long Legs' ground pounds, 2x
`item_landing_heroes.py --hero Baba`). Split-half (fit on even match ids, audit odd, and reverse), old code with the
same refit as reference:

| fit -> audit | mix old | mix new | per-source old | per-source new |
|---|---|---|---|---|
| even -> odd | 0.099 | 0.032 | 0.105 | 0.056 |
| odd -> even | 0.090 | 0.049 | 0.108 | 0.055 |

Full sample: Baba 0.093 -> 0.031, Torment Pulse holders 1.87 -> 0.98, all heroes 0.0256 -> 0.0243; melee rate
0.176 -> 0.070. sim_vs_win 27k all pairs 0.166 -> 0.167, edges clear of noise 0.266, per item 0.238. Drifter's
"3 x 19.5" looks the same in replays (early hits peak at 20, never 39 or 58; gun 1.64x real per shot): not changed.

## Abrams' gun per shot (2026-10-26)

The Drifter thread read Abrams' gun at 2.0x real per shot (sim gun damage / trigger pulls in the Phantom+ audit duels
vs replay gun damage / shots within 4 s of hero damage). That compares different players at different times: the 16
Abrams in the replays aimed 0.228 per pellet where the sample's 138 aim 0.278 (1.22x), and his real hits come early
(laning) while the audit duels sit at 30/60/90% of the match (1.17x on the same players). `scripts/gun_calib/
shot_damage.py` runs the audit duels for the replay matches' own players (fetched in `fetch_validation` format) at 19
evenly spaced points and takes the per-player sim/real geometric mean: Abrams 1.19x (95% 1.05-1.35, 16 players), in the
band of Billy 1.19, Danny 1.17, Kelvin 1.15, Apollo 1.20 (Haze 1.03, Wraith 1.01, Bebop 1.00).

Checked against his replay gun DamageEvents (16 matches, 2111 hits; `effectiveness` is the falloff, `pre_damage` the
damage before resists, head pellets come as their own event): body hits sit at whole multiples of 3.6 x (1 + weapon
power) per pellet, so 3.6 is per pellet as listed; falloff 0.94 damage-weighted (sim 0.96); Close Quarters' +20%
shows on hits inside 17 m; Shoulder Charge T3's +1.5 lands per pellet after weapon power, within 6 s of a charge hit
(the sim's weapon % conversion gives the same). Real pellets land together (a third of shots hit, 5.5 pellets each;
the sim draws them one by one, 0.86 of shots hitting) but damage per shot doesn't depend on that. No model change.

Same measure on main for the other split-pellet guns: Drifter 1.36x (1.27-1.46), Baba 0.61x (0.55-0.68); with the
Drifter PR's whole-shot landing Drifter 0.74x, Baba 0.85x. Shot-count outliers (replay shot steps don't match the
sim's trigger pulls: charged or alt-fire guns): Paradox 6.7, Venator 3.3, Seven 3.1, Lash 3.0, Sinclair 2.4, Violet
1.8.
## Drifter's gun: 19.5 per shot; split shots land whole (2026-10-26)

Drifter's "19.5 x 3" is the whole shot as well: in the first 45 s of 10 Phantom+ replays (pulled with the gun's
`hits`/`crit_damage` columns) his body hits peak at 19-20 and his heads at 26-27, with nothing near 39 or 58, which two
or three pellets of 19.5 would give although the API counts 1.87 pellet hits per hitting shot. The sim's gun dealt
1.63x real per shot. Every other shotgun (Abrams, Calico, Mo & Krill, Shiv, Pocket, Silver, Yamato, Rat King) shows
volleys of several pellets' worth, so the data is per pellet there. `build.SHOT_SPLIT_PELLETS` gains 64.

Split, the two guns read low instead (Drifter 0.57x, Baba 0.65x real per shot): their replay hits sit at the full
shot, but the sim drew each pellet on its own with the API's pellet accuracy, landing ~1.2 pellets per hitting shot.
`SHOT_SPLIT_PELLETS` now maps each hero to a shot-landing factor and `Engine.fire` lands such a shot whole (pellets
and head or body together) with chance pellet accuracy x that factor. Drifter 2.16: fitted on the replay players
themselves (`gun_calib/shot_damage.py`), 0.97x real per shot (95% 0.90-1.05; other heroes 1.0-1.04x). Baba 1.40 =
pellets / API pellet hits per replay gun hit (3 / 2.14), 0.88x per shot: at the per-shot fit (1.59, 1.01x) her
split-half refit got worse both ways (mix 0.029 -> 0.045 / 0.039 -> 0.029). Per-shot on-hit items
(`items_fx.shots_hit`) and Threadsap's once-per-shot bonus follow; Express Shot's double shot is two whole shots.

Refit of Baba and Drifter only (same order as for Baba above). Split-half, old code with the same refit as reference:

| hero | fit -> audit | mix old | mix new | per-source old | per-source new |
|---|---|---|---|---|---|
| Drifter | even -> odd | 0.046 | 0.026 | 0.031 | 0.019 |
| Drifter | odd -> even | 0.033 | 0.013 | 0.031 | 0.027 |
| Baba | even -> odd | 0.029 | 0.034 | 0.054 | 0.047 |
| Baba | odd -> even | 0.039 | 0.017 | 0.052 | 0.049 |

Full sample: Drifter 0.045 -> 0.021, Baba 0.031 -> 0.023, all heroes 0.0243 -> 0.0233. sim_vs_win 27k all pairs
0.167 -> 0.170, edges clear of noise 0.266 -> 0.270, per item 0.238 -> 0.240. Baba's Granny Long Legs fits a
landing x length_corr of 2.9 (2.0 before, 1.8 before Baba's split): the pounds per cast or their damage are short
of real, not new here (follow-up).

## Target health for Opening Rounds (2026-10-26)

Opening Rounds adds weapon damage against targets above half health. `scripts/fight_length/target_health.py` measures
how gun damage spreads over the target's health share at the hit (before it). The real side uses every hero gun hit in
the 260 Phantom+ replays (`fetch_fights.py` extracts, weapon id from `data/game/weapons.json`). The sim side uses the
damage audit's duels, with each hit weighted by P(fight still going):

| | gun damage on targets above half health |
|---|---|
| real, all gun hits on heroes | 0.628 |
| real, inside pair fights (lane / mid / late) | 0.640 (0.686 / 0.635 / 0.614) |
| sim duels before | 0.846 |
| sim, as Opening Rounds now sees the target | 0.643 / 0.633 (even / odd match halves; real 0.641 / 0.640) |

The cause is that a sim target starts every duel at full health, and only the duel's opponent damages it. In real
pair fights, 47% of targets enter in the top decile and the rest enter already hurt. During the fight, other enemies
add 0.71x as much damage to the target as the pair opponent does.

`Mechanics.target_health` (on, with fight_length) handles this. When the enemy holds an item in
`mechanics.TARGET_HEALTH_ITEMS` (Opening Rounds), that item sees the fighter's health
(`Fighter.item_hp_frac`) as short by two amounts:

- a real entry deficit (the same draw as `entry_gate`, shared through `Fighter.entry_drawn`);
- `TARGET_ASSIST` x the damage the fighter has taken in the duel.

The fighter's real health, the fight's length and execute gates don't change, as with `entry_gate` (making the health
itself short, `entry_hp`, hurt sim_vs_win). With the raw 0.71, the share falls to 0.54 and damage piles up at 0-10%,
because real targets losing health that fast also die or back off sooner. So `TARGET_ASSIST` is fitted instead: 0.35
matches real on both halves (0.25 gives 0.67 / 0.66). An immortal enemy's refill (survive) starts a new life that the
item sees as full; without that, the overall search's enemy would read 0% for the rest of the fight.

Tankbuster, Mystic Reverb and Rupture deal damage based on the target's current health, so the same skew applies to
them. They were left as they were here; Tankbuster and Decay (Rupture) followed with their factors refit, see "Target
health for Tankbuster and Decay" below.

Results:

| | main | this |
|---|---|---|
| damage audit mix (player-weighted) | 0.0243 | 0.0243 (gun share 0.2465 -> 0.2458, real 0.2431; no hero moves > 0.002) |
| sim_vs_win 27k all pairs / damage items | 0.167 / 0.047 | 0.170 / 0.051 |
| edges clear of noise / per item | 0.266 / 0.238 | 0.269 / 0.240 |
| Opening Rounds sim gain per 1000 souls (real edge -1.47 pt) | 0.0716 | 0.0648 |

Nothing is refit. Opening Rounds' bonus isn't a fitted factor, and only its holders' gun damage moves (~2%).

## Baba's melee bunches into Granny Long Legs (2026-10-26)

Granny Long Legs fitted a landing x length_corr of ~1.9 (landing 2.42, clipped to 1.5, x 1.275): the sim's ground
pounds came out at about half of real before the fit. Per pound, nothing is short: in 260 Phantom+ replays (59 Baba
players) 97% of the pounds land on the tick of a heavy bench melee, 71% of bench melees are pounds (the
`GLL_HEAVY_SHARE`), 5% of pounds hit a second hero, and a pound is 1.15x its heavy melee (median 149 vs 132). The gap
is when she melees. With her casts from `cast_timing/raw` (window = cast + 10 s, or to her last bench melee), the
bench is up 38% of her fight seconds and holds 82% of her melee hits in fights: she melees 7.7x as often on it as off
it. The sim's melee was one steady rate, so only 53% of her melee damage (and so of her heavies) fell in the window.

`baba.py` now splits her fitted melee rate into 2.17x inside the window and 0.28x outside (`GLL_MELEE_RATIO` 7.7,
average kept at the 38% uptime) through a new engine counter `melee_focus` (rate mult in, rate mult out, until), with
0.5 s weighted melee ticks so the rate follows the window's edges. In the audit 75% of her melee now lands in it.

Refit of Baba only (melee rate, ability length_corr, per-hero item factors; 4 rounds): melee rate 0.107 -> 0.126 hits/s,
Granny Long Legs length_corr 1.275 -> 0.818 (effective 1.91 -> 1.23), Spirit Strike 0.53 -> 0.64 and Spirit Snatch
0.69 -> 0.79 (melee items needed less of a cut). Split-half, old code with the same refit as reference:

| fit -> audit | mix old | mix new | per-source old | per-source new | GLL real / old / new |
|---|---|---|---|---|---|
| even -> odd | 0.031 | 0.036 | 0.053 | 0.053 | 0.103 / 0.092 / 0.097 |
| odd -> even | 0.016 | 0.017 | 0.054 | 0.056 | 0.103 / 0.122 / 0.117 |

Granny Long Legs itself is closer on both held-out halves; the mix is flat (the even -> odd half: Feed The Birds is
over there, so a fuller Granny Long Legs pushes the ability share further over). Full sample: mix 0.023 -> 0.024,
per-source 0.023 -> 0.024 (0.023 again after rebasing on the target-health change). sim_vs_win 27k (all heroes, side by side): all pairs 0.170 -> 0.170, edges clear of
noise 0.270 -> 0.270, per item 0.240 -> 0.240. Kept as the more faithful model: the fudge factor that stood in for the timing is mostly
gone, and her melee items now see her melee where she really lands it.

## Silver's wolf form on real fight timing (2026-10-26)

Survey first (scratch scripts): for every hero ability with a duration, the share of the hero's gun / melee / ability /
item damage landing inside [cast, cast + AbilityDuration], real Phantom+ pair fights (fight_length + cast_timing
replays, every damage id named by hashing raw/items.json class names) against the audit duels (expected over real
fight lengths). For the self buffs the in-window share is close: Wraith Full Auto gun 0.40 real / 0.36 sim, Grey
Talon Rain of Arrows 0.53 / 0.55, Lady Geist Life Drain 0.39 / 0.33, Rat King Royal Pestments 0.44 / 0.35, Baba
Granny Long Legs melee 0.74 / 0.78 (after the bunching above). Several sim buffs are up longer than real (Seven Power
Surge, Solomon, Paige: recasts), which is cast frequency, not bunching. The one large gap was Silver's wolf form.

Read from her hits (Lycan Curse's cooldown starts when the form ends, so its cooldown starts are not casts): a run of
wolf hits (Lycan Claws, Go For The Throat, Mauling Leap, Tail Whack) broken by a human-form hit or a 6 s gap. In 2383
pair fights of 50 Silver players: 12% start with her already in wolf form, the form is up 21% of fight time, and wolf
hits are 40% of her damage (claws 15%, rifle 25%). She transforms in only ~1 in 3 of the other fights (Kaplan-Meier:
3% by 2 s, 11% by 5 s, 32% by 10 s, 60% by 20 s). The sim started every duel at 0 rage and transformed 7-12 s into
nearly all of them (by 5 s 2%, by 20 s 95%): wolf form 14% of fight time, wolf hits 25% (claws ~5%), and the wolf
abilities carried landing x length_corr fudges of 1.25-1.55 while her human abilities were cut to 0.5-0.7.

Rage and the cooldown carry over between fights. `werewolf.LycanCurse.draw_plan` (Mechanics.execute_timing's draw,
`WOLF_TIMING`) now draws each fight's first transform from data/wolf_timing.json (scripts/mechanics/wolf_timing.py):
cast at t = 0 (already in wolf form) in 12%, else at a real time or not at all; later casts follow the rage rule.
Deterministic fights keep the rage rule. Audit duels: wolf form 23.5% of fight time, wolf hits 28%, claws 9%.

Refit of Silver only (her three wolf rows got their `class` so ability_corr_heroes.py fits them; 3 rounds, then
item_landing_heroes.py): landing x length_corr Slam Fire 0.51 -> 0.61, Boot Kick 0.72 -> 0.86, Entangling Bola 1.06
-> 1.17, Go For The Throat 1.25 -> 1.15, Mauling Leap 1.45 -> 1.09, Tail Whack 1.55 -> 2.09 (summed |log| 2.09 ->
1.76). Audit, full sample: mix 0.034 -> 0.019. Split-half (old code refit the same way as reference): one draw per
duel and 3 duels a player make her wolf shares swing between samples, so held-out runs were averaged over 5 draw
offsets: mix 0.033 -> 0.020 and 0.032 -> 0.024 (better both halves), per-source 0.037 -> 0.034 and 0.028 -> 0.039.
sim_vs_win 27k (all heroes, side by side): all pairs 0.172 -> 0.173, edges clear of noise 0.273 -> 0.273, per item
0.243 -> 0.243. Kept as the more faithful model: the wolf form comes when real players have it, the mix is closer on
both held-out halves, and four of her six ability fudges moved toward 1.

## Target health for Tankbuster and Decay (2026-10-26)

`target_health.py items` takes the items that deal damage from the target's health and measures, for each real hit
on an enemy hero in the 260 replays, the target's health share before it, and the hit's damage per current and per
max health by health decile (the one that stays flat is what the item scales with):

| item | scales with (replays) | mean target health share at a hit: real | sim duels before | as the item sees it now |
|---|---|---|---|---|
| Tankbuster | current health (40 + 7.5%) | 0.586 (halves 0.585 / 0.588) | 0.71 | 0.59 / 0.59 |
| Decay (Rupture) | current health (1.9%/s) | 0.628 (0.643 / 0.615) | 0.74 | 0.65 / 0.65 |
| Toxic Bullets | max health (control) | 0.485 | 0.71 | - |
| Mystic Reverb | neither (see below) | 0.637 | 0.68 | - |

Tankbuster and Decay are now in `TARGET_HEALTH_ITEMS` and deal their health part from `Fighter.item_hp`: the entry
deficit and third parties as for Opening Rounds, but at `CURRENT_HEALTH_ASSIST` 0.15 x the damage taken instead of
0.35 (0.35 piles Tankbuster hits on near-empty targets, mean 0.53 and 13% in the bottom decile vs real 8%; 0.15
matches the real deciles too).

Refit (`item_landing_heroes.py --item Tankbuster --item Decay --pooled --keep-level <audit before>`, audit,
`--item` alone for the hero rows, audit). Tankbuster's pooled factor is uncut (1.42) so its 1.04 -> 1.14 real/sim
drop can't be fit by the factor; `--keep-level` scales its length_corr 0.91 -> 1.00 to keep the old level (the
change moves which targets it hits hardest, not how often real holders get it). Decay's pooled factor goes 1.17
(uncut) -> 0.97. Split-half (fit on even match ids, audit the odd half): pooled Tankbuster 1.144 -> 1.076, Decay
0.929 -> 0.903, these items' hero rows |log real/sim| 0.172 -> 0.122 (unfit -> fit; main's own factors were fit on
both halves, so it is no held-out baseline).

Mystic Reverb: the sim adds the tooltip's 10% of the target's current health to the echo, but real echoes on heroes
don't scale with health at all (1457 echoes: damage = 0.27 x the trigger damage 3 s earlier + 0.006 x current +
0.007 x max health + 83; median echo / trigger 0.48, the 50% alone). Without the bonus (factors refit, real/sim 0.80
-> 1.06) sim_vs_win's damage items fell 0.056 -> 0.038 and all pairs 0.172 -> 0.170: its real win edge is positive on
most heroes (up to +5 pt), and the overrated echo is what gave it value. So it stays on
(`MysticReverb.CURRENT_HEALTH_BONUS`) until something else explains Reverb's edge.

Results (sim_vs_win per pair: the Decay change alone lifts damage items by ~0.011, Tankbuster's leaves every pair as
it was):

| | main | this |
|---|---|---|
| damage audit mix (player-weighted) | 0.0233 | 0.0235 |
| real/sim: Tankbuster / Decay (holders, per damage) | 1.04 / 0.86 | 1.05 / 0.96 |
| sim_vs_win 27k all pairs / damage items | 0.172 / 0.056 | 0.175 / 0.066 |
| edges clear of noise / per item | 0.273 / 0.242 | 0.277 / 0.248 |
| Decay sim gain per 1000 souls (real edge -4.55 pt) | 0.0889 | 0.0809 |

## Silver's Tail Whack and the wolf abilities' holds (2026-10-26)

After the wolf form moved to real timing, Tail Whack's landing x length_corr went 1.55 -> 2.09 while the other wolf
fudges moved toward 1. Replays (fight_length raw, 50 Silver players): per hit Tail Whack matches its formula
(45 + 1.5 x spirit power, pre-resist, ratio ~1.1 with the T1 +25 unknown), so the gap was cast count. Real wolf runs
open with their abilities at once (median first hit after the run start: Mauling Leap 0.5 s, Tail Whack 0.7 s, Go For
The Throat 1.1 s), Tail Whack 0.85x as many casts as Go For The Throat. The sim cast it 0.70 times per transform
(0.55x Go For The Throat), median 2.9 s in: each wolf ability shares an AbilityState with the human ability in its
slot, and that slot's first-cast hold (Mechanics.cast_timing, fitted on the human ability's own class) held the wolf
casts too. The Bola's long hold blocked Tail Whack most (in the audit duels 7124 blocked checks vs 115 casts).

Fix: `AbilityImpl.held(c)` says whether the slot's hold applies; Silver's wolf slots answer no while transformed, and
a wolf cast doesn't count as the human ability's first cast (`held_opener`). Replays also show 1.20 enemy heroes hit
per Tail Whack (Go For The Throat 1.07, Mauling Leap 1.01): `werewolf.TAIL_WHACK_OTHERS` = 0.20 x Damage lands on the
others near the target (mechanics._splash). Sim now: Tail Whack 1.04 casts per transform, median 1.1 s in.

Refit of Silver only (ability_corr_heroes.py 3 rounds, then item_landing_heroes.py): landing x length_corr Tail
Whack 2.09 -> 0.96, Go For The Throat 1.15 -> 0.76, Mauling Leap 1.09 -> 0.59 (both now cast as often as their
cooldowns allow, more than real players do), human abilities unchanged. Audit, full sample averaged over 5 draws
(`AUDIT_SEED`): mix 0.0196 -> 0.0180, per-source 0.0178 -> 0.0161. Split-half (main refit the same way as
reference, 5 draws): per-source 0.048 -> 0.043 and 0.047 -> 0.037 (better both halves), mix 0.022 -> 0.018 and
0.026 -> 0.028; held-out Tail Whack real/sim 0.76 -> 0.82 and 1.18 -> 1.01.
sim_vs_win 27k (all heroes, main vs this side by side): all pairs 0.173 -> 0.174, edges clear of noise 0.273 -> 0.273,
per item 0.243 -> 0.244.

## Aim table rebuilt from Phantom+ (2026-10-26)

`data/skill_defaults.json` (each hero's hero-only gun accuracy and headshot rate p25/p50/p75/p90, median bullet
distance; the searches' aim and the dummy defaults) came from the 400-match `matches_sample.jsonl.gz` of 13 Oct,
below Phantom. Now `scripts/fetch_aim_sample.py` pulls final custom stats of 4,200 Phantom+ ranked matches (average
badge 91-116, 420 a day over 10 days of patch 09-29, six 4-hour slices a day so every region's prime time is in;
bulk metadata endpoint, ~1.5 min, no SQL quota) into `validation/aim_sample.jsonl.gz` (no account ids), and
`build_skill_defaults.py` builds from it: 42,523 player-games with >= 300 hero-aimed shots (was 4,486), every hero
>= 171 (was 26). Graves and Deadman Danny are skipped explicitly (API under-records their guns; aim stays replay-fitted
in `gun_calibration.json`).

Change vs the old table: all-hero p50 0.2585 -> 0.2623, p75 0.3197 -> 0.3264; per hero p50 mean |change| 1.1 points
(Shiv +3.3, Violet +2.6, Lady Geist +2.3; Doorman -5.5, old n was 26), headshot rate +0.2 points on average.
No refit: landing/item/melee fits and the damage audit use each player's own real aim, the table only fills in
low-shot players and the distance. Damage audit (full phantom_sample, main vs this): mix 0.0233 -> 0.0236 (noise;
Mo & Krill +0.007 from his 10.0 -> 9.4 m distance). sim_vs_win 27k all heroes: all pairs 0.177 -> 0.171, edges clear
of noise 0.277 -> 0.271, per item 0.249 -> 0.248. Seven alone is 0.0043 of the drop: his p75 aim 0.266 -> 0.272 tips
his 27k popular build over a kill threshold, so every gun item's gain jumps ~+0.16 together (Close Quarters, HVR,
Extended Magazine), a knife-edge rather than a model change; without Seven the change is -0.001.
Refresh after a patch: `python3 scripts/fetch_aim_sample.py && python3 scripts/build_skill_defaults.py` (defaults =
the committed sample: --badge 91 --days 10 --per-day 420, i.e. 70 matches per 4-hour slice; the Ranked filter runs
after the per-slice limit but every fetched match was Ranked). Matches of 25+ minutes only, the same filter as the
old sample (fetch_validation.py), so old vs new differ by rank and size, not game length.

## Silver's claws and rifle aim (2026-10-26)

After the wolf form moved to real timing and its abilities to real holds, Silver's wolf hits were still 28% of her
damage against real 40% (wolf_timing.py's per-pair-fight count). Broken down on the 50 replay players (fight_length
raw, union of her pair fights, damage to enemy heroes) against the audit duels (expected over real fight lengths):

| | real | sim before | sim now |
|---|---|---|---|
| wolf form up, share of fight time | 0.18 | 0.25 | 0.24 |
| Lycan Claws, share of her damage | 0.158 | 0.099 | 0.155 |
| rifle, share of her damage | 0.233 | 0.263 | 0.212 |
| wolf hits (claws + Go For The Throat + Mauling Leap + Tail Whack) | 0.357 | 0.27 | 0.32 |
| claw hits per wolf run | 5.7 (run 6.8 s) | 3.8 (6.1 s) | 5.9 (5.8 s) |
| rifle damage per shot, replay players (shot_damage.py, rifle only) | 1 | 1.26 (1.13-1.41) | 1.01 |

The form is up as often as real (more, if anything) and the wolf abilities already matched per source; the claws
were short and the rifle long. Both aim with the player's API hero accuracy, which is mostly the rifle's pellets
(0.41): the claws are one large swing at close range and land ~1.5x that per swing in replays, and the rifle's
pellets land less than the blend says. `Stats.hit_mult` (Engine.fire's hit chance x it): `werewolf.CLAW_HIT` 1.55 for
the claws, `build.GUN_HIT` {Silver: 0.80} for the rifle. Claw damage per hit already matched (real mean 90, sim 93). Both are fitted at her
sample aim (~0.41): hit chance is capped at 1, so above ~0.65 aim (a dummy-page slider) the claws gain less than 1.55x.

Refit of Silver only (ability_corr_heroes.py 3 rounds, then item_landing_heroes.py): landing x length_corr moved
little (Slam Fire 0.70 -> 0.75, Entangling Bola 0.93 -> 0.98, Tail Whack 1.17 -> 1.07; items Stalker, Spirit Snatch,
Cold Front rows), as her gun total stays where it was. Audit, Silver, full sample averaged over 5 draws: mix 0.0204
-> 0.0174, per-source 0.0209 -> 0.0184. Split-half (main refit the same way as reference, 5 draws per held-out half):
per-source 0.0378 -> 0.0378 and 0.0435 -> 0.0438, mix 0.0242 -> 0.0240 and 0.0310 -> 0.0282 (the audit pools both
weapons as gun, so it can't see the split itself; claws alone at 1.6 with the rifle as it was: mix worse on one half).
sim_vs_win 27k (all heroes, main vs this side by side): all pairs 0.177 -> 0.176, edges clear of noise 0.277 ->
0.276, per item 0.249 -> 0.248, damage items 0.066 -> 0.066 (flat: only Silver changes).
The remaining wolf gap is the wolf abilities in fights (real 20% of her pair-fight damage, sim 16%; they match per
whole match), likely team fights.

## McGinnis's Mini Turret (2026-10-26)

McGinnis was second-furthest from real in the audit (mix 0.083): Mini Turret 58% of her sim damage against 47% real,
her gun 15% against 20%. Per audit phase the gap was largest in the lane (30% of the match: turret 0.65 sim vs 0.45
real, gun 0.15 vs 0.31). Not her ability order: duels on each player's real unlock and upgrade order (the sample's
item list carries the ability events) put the turret at 0.59, no better.

Cause: from tier 2 (3 charges, 3 s between charges, most players by 5-8 min) the sim cast every charge on sight, ~2.6
turrets by 10 s into every duel. Real McGinnis players place far fewer (summons replays, 160 Phantom+ matches, own
turrets placed from 1 s before a pair fight's first hit, wall turrets dropped: they come in groups a few ticks
apart): 0.89 by 10 s in the lane (< 15 min), 1.11 mid, 1.13 late, and the gap to the next one is median ~9-11 s,
2-9% within 2 s (scripts/mechanics/turret_gaps.py -> data/turret_gaps.json).

`forge.TURRET_PACING` (on, with fight_length and cast_timing, in fights with an rng or a fight phase): after each turret
the next one waits a gap drawn from the real ones for the net worth's phase (mechanics.LENGTH_PHASES), as well as for
its charge. Sim turrets by 10 s: 1.05 / 1.10 / 1.21 at 30 / 60 / 90% of the match. Deterministic fights (the dummy
page) keep casting on sight.

Audit, McGinnis, before any refit, on 6 draws (AUDIT_SEED 0-5): mix 0.083 / 0.116 / 0.113 / 0.106 / 0.100 / 0.102 ->
0.033 / 0.072 / 0.073 / 0.048 / 0.049 / 0.052. Draw 0 (the default) is a lucky one for her: her 49 players x 3 duels
move the mix by ~0.03 between draws, so the refit averages 4 draws. Heavy Barrage was already over on the other draws
(0.18-0.25 vs real 0.14) and pacing raised its share further.

Refit of McGinnis only (ability_corr_heroes.fit on the mean of draws 0-3, 3 rounds; then item_landing_heroes.py --hero):
length_corr Mini Turret 4.01 -> 3.85, Heavy Barrage 9.66 -> 4.44, Spectral Wall 1.66 -> 2.41; Escalating Exposure row
0.59 -> 0.62. Split-half (fit on draws 0-3 of one half's matches, audit draws 6-9 of the other; reference: pacing with
the old corrections): per-source 0.102 -> 0.027 and 0.071 -> 0.037, mix 0.056 -> 0.047 and 0.044 -> 0.040. The
one-draw --split (draw 0 only) refused it (mix +0.004 on one half). Whole sample, draws 6-9: mix 0.032, turret 0.49
vs real 0.47; draw 0: 0.028 (from 0.084). Whole audit mean mix on main after #135: 0.0259 -> 0.0247.
sim_vs_win 27k (all heroes, main vs this side by side): all pairs 0.172 -> 0.170, edges clear of noise 0.268 -> 0.266,
per item 0.250 -> 0.244, damage items 0.067 -> 0.066 (about flat; McGinnis also moves every hero's fights against her).
turret_gaps.py reads the summons replays in the shared folder (manual refit, like the other replay fits).

## Ability recasts on real timing (2026-10-26)

The sim recast every ability the moment its cooldown was up (its own rule allowing). `scripts/cast_timing/recast_timing.py
real` measures what real Phantom+ players do in the 259 cast-timing replays: in each pair fight, every cast whose
cooldown runs out before the fight ends is a recast chance, ready = the cast + the player's cooldown at that moment
(the sim's `AbilityState.cooldown()` of the player's real build at that minute), delay = the next cast - ready,
censored at the fight's end (Kaplan-Meier). Charged abilities and ultimates are left out. 19k chances:

| P(recast by t s after ready, fight still going) | 0.5 s | 1 s | 2 s | 4 s | 8 s |
|---|---|---|---|---|---|
| real, pooled | 0.14 | 0.24 | 0.39 | 0.58 | 0.78 |
| sim before (typical ability) | ~0.9 | ~0.9 | ~0.9 | ~0.95 | ~1.0 |

Per ability in `recast_timing.md` (e.g. Geist Malice real 0.20 / 0.39 / 0.59 / 0.79 / 0.93, Warden Flask 0.17 / 0.33 /
0.51 / 0.72 / 0.85). `Mechanics.recast_timing` (on): after each cast of a single-charge, non-ultimate ability the next
one waits a delay past the cooldown drawn from `data/recast_timing.json` (20 equal-probability waits per ability with
100+ real chances, the chance-weighted pooled curve for the rest; abilities the sim already gates, Victor's Aura of
Suffering and Pain Battery, Solomon's Setup Bishop, skip). Draws like cast_timing (fight phase hash or rng);
deterministic fights (the dummy page) are unchanged; a cooldown reset (Refresher) clears the wait. Mean |real - sim|
of the curves (0-8 s, 40 abilities) 0.344 -> 0.119.

Split-half: waits fitted on even match ids against the odd ids' real curves and the reverse: 0.13 / 0.13 with per-ability
rows, 0.14 / 0.14 pooled-only, ~0.34 without. The two halves' pooled curves agree within 0.015.

Levels kept: `length_factors.py 4 --entry --target-entry --target-off MECH.recast_timing --write` scales every
correction so each source gives the expected source / gun it gave with recasts on ready (Geist Malice x1.47, Yamato
Crimson Slash x1.22, Mina Rake x1.22; items within 0.94-1.13). The change moves when in a fight ability damage lands and
what cooldown reduction buys, not the fitted levels.

| | main | this |
|---|---|---|
| damage audit mix (player-weighted) | 0.0231 | 0.0225 |
| sim_vs_win 27k all pairs / damage items | 0.172 / 0.068 | 0.174 / 0.069 |
| edges clear of noise / per item | 0.267 / 0.248 | 0.266 / 0.250 |
| sim gain per 1000 souls: Compress / Superior / Transcendent Cooldown | 0.019 / 0.021 / 0.013 | 0.014 / 0.017 / 0.011 |

Left: Silver's form swaps reset cooldowns (`reset_cooldown` clears the wait), so Boot Kick and Slam Fire still recast
fast in the sim; charged abilities still spend charges on ready.

## Victor's Aura of Suffering on at the fight start (2026-10-26)

The opener-timing check put Victor's aura damage late: P(first aura hit by 1 s) 0.11 in the sim against 0.46 real,
damage-weighted mean time 9.0 s against 5.2, 6% of it in the first 2 s against 26%. Its length_corr had grown to 4.83
to make up the level.

Cause: the aura is a toggle, and its cooldown starts when it is toggled OFF. In the cast-timing replays every aura
cooldown start sits at the end of a run of aura ticks (3,806 of 3,815 within 0.5 s of a run's last tick), none at a
run's start, so `fit_cast_timing.py`'s "first cast in the fight" for the aura was its first toggle-off, a median
~7.5 s in, and the sim held the toggle-on that long. Read from his hits instead (scripts/mechanics/aura_timing.py ->
data/aura_timing.json, 59 Victors, pair fights after his first aura hit of the match), real Victors keep it on
between fights: it is already on at the start of 31% of lane fights, 59% mid and 76% late (on for a median 1.7 /
3.5 / 5.0 s, so partly ramped: the first tick of a carried aura is a median 18 damage against 6 for a fresh one), and
in the other fights it goes on early (lane / mid / late by 1 s 0.27 / 0.40 / 0.47).

`frank.AURA_TIMING` (on, with Mechanics.execute_timing: fight length, cast timing, an rng or a fight phase):
AuraOfSuffering.draw_plan draws per fight, by net worth phase, either on at the start with the ramp that far along,
or a real toggle-on time (or not by 20 s). The aura's cast-timing row is dropped and fit_cast_timing.py skips
abilities with their own draw_plan. Pre-fight self-damage is not booked. Deterministic fights (dummy page) unchanged.

Refit of Victor only, on main after the recast timing (#138) (ability_corr_heroes.fit on the mean of audit draws
0-3, 5 rounds): Aura of Suffering length_corr 4.83 -> 1.045, Pain Battery 1.55 -> 1.64, Shocking Reanimation 3.06 ->
3.49. Victor audit (mean of draws 0-3): mix 0.0097 -> 0.0105, per-source 0.0359 -> 0.0077. Split-half (fit 3 rounds
on one half's matches, audit the other, draws 0-3; reference: main's model refit the same way): mix 0.0178 -> 0.0145
and 0.0163 -> 0.0158, per-source 0.0235 -> 0.0184 and 0.0198 -> 0.0181 (better on both halves). opener_timing
compare: aura first 2 s 0.06 -> 0.20 (real 0.26), mean time 9.0 -> 6.3 s (real 5.2). sim_vs_win 27k (before #138):
Victor's pairs 0.258 -> 0.250 (damage items 0.230 -> 0.238, clear edges 0.400 -> 0.404); all heroes 0.171, clear
edges 0.267, per item 0.248, damage items 0.066 (flat against main's 0.170 / 0.266 / 0.244 / 0.066).

## Cooldown items at the fight start (2026-10-27)

After the recast fix (#138) cooldown items lost 20-30% of their sim value, and they were already ranked low against
real wins: sim_vs_win 27k per-item sim gain rank (of 141) vs real Phantom+ win edge rank, before #138 / on main:
Superior Cooldown 109 / 121 (edge +0.7, rank 12), Compress Cooldown 115 / 126 (+0.4, rank 22), Transcendent
Cooldown 126 / 131 (-0.4, rank 56). Two checks on the 259 cast-timing replays:
- Recasts: real holders' wait past the (shorter) cooldown matches matched non-holders' (same hero, ability, 10-min
  bin): P(recast by 0.5/1/2/4/8 s) 0.14/0.23/0.38/0.58/0.82 vs 0.15/0.25/0.40/0.61/0.80. Measured from the cooldown
  they would have had without the items it is 0.35/0.41/0.51/0.67/0.86, so the cut is used in full; recast_timing's
  waits drawn independent of the cooldown are right.
- Fight starts: the sim opens each fight with every ability ready and holds the first cast to the real cast timing,
  whose share of fights started with an ability still cooling came from real (mostly item-less) cooldowns, so
  cooldown items bought no fight starts. `scripts/cast_timing/cdr_ready.py real` -> per fight start and single-charge
  ability (ults included): time since the last cast tau, the cooldown, the cooldown without item cdr. Ready = tau >=
  cooldown (item cdr: cooldown items, ult cooldown items, a Compress Cooldown imbue; mechanics.item_cd_keep). Ults: holders ready at 0.467 of fight starts vs matched non-holders 0.425; non-holders' tau at the
  holders' cooldown ratio (0.81) would give 0.513, so holders get rho 0.47 of it (halves by hero id parity 0.48 /
  0.47). Abilities: 0.572 vs 0.545 vs 0.616, rho 0.38 (halves 0.45 / 0.23). Holders cast more between fights, so
  their tau is shorter.
- Model (Mechanics.cdr_ready, ON): mechanics.cdr_ready_u moves the first-cast hold quantile so the ready share goes
  from r(1) to r(1) + rho x (r(k) - r(1)), k = the cooldown share the build's items leave, r = non-holders' share
  of fights with tau >= k x cooldown (per ability with >= 300 fights, else pooled ult / ability; data/cdr_ready.json).
  The real holds' early quantiles stretch over the new ready share, the late / not-cast ones shrink into the rest.
- Results (27k sim_vs_win, main -> this): all pairs 0.176 -> 0.179, clear edges 0.269 -> 0.274, per item 0.255 ->
  0.260, damage items 0.068 -> 0.069. Superior Cooldown sim gain 0.0171 -> 0.0222 (rank 121 -> 108), Transcendent
  0.0111 -> 0.0138 (131 -> 127), Compress 0.0136 -> 0.0152 (126 -> 123). Damage audit mix 0.0228 -> 0.0232 (noise:
  real builds hold few cooldown items). Cooldown items still rank below their real edge: what is left is outside a
  fight (farming, pushing, more casts between fights), which the overall score does not see; the win blend carries it.

## Djinn's Mark after the fight (2026-10-27)

Re-ranking heroes by audit mix distance after the 2026-10-26 evening merges (4 draws, AUDIT_SEED 0-3, on main after
#141): Mirage 0.066, Viscous 0.055 (n 29), Celeste 0.052, Apollo 0.050, Ivy 0.047 (all heroes 0.024). Mirage had
drifted from ~0.03: bisecting main (Mirage-only audits, 4 draws per commit) put most of it on #138, whose
level-keeping pass cut Djinn's Mark's length_corr 6.56 -> 5.81 (Djinn's Mark share 0.263 -> 0.236, real 0.291) and
pushed his items' share up. Skipping its recast wait alone moved it 0.005; the fitted correction was absorbing a
mechanism gap.

`scripts/mechanics/djinn_pops.py real` (260 Phantom+ replays, 923 Mirage pair fights) vs `sim` (the audit's duels of
the sample's Mirage players, weighted as booked):

| | pops / 10 s of fight | expiry pops | marks popped 1 / 2 / 3 / 4+ |
|---|---|---|---|
| real | 0.72 | 64% | 58 / 23 / 17 / 2% |
| sim before | 0.43 | 34% | 58 / 28 / 9 / 6% |
| sim, marks outlast a disengage | 0.78 | 53% | 54 / 30 / 10 / 6% |

Real marks mostly pop on expiry after the shooting stops. The sim booked each pop by P(the real fight still goes on)
at the pop, so marks still on a target when a fight ends (most real fights end in a disengage) never popped. In game
they pop on expiry anyway. mirage.MARKS_OUTLAST (on): a pop books as likely as the fight still going at the last
mark (Engine.book_at, the time length_w reads by default). A fight that ends between the mark and a cast still gets
the marks, on expiry instead.

Refit Mirage only (ability_corr_heroes.py 3 rounds, item_landing_heroes.py --hero Mirage): Djinn's Mark length_corr
5.85 -> 4.05, Ricochet 0.40 -> 0.39, Toxic Bullets 0.69 -> 0.65. Mirage, 4 draws: mix 0.065 -> 0.046, per-source
0.059 -> 0.038, Djinn's Mark 0.237 -> 0.287 (real 0.291). His item share stays high (0.21 vs 0.17): his holders-only
item rows already read 0.93-0.97, so that is the per-hero table's mid-game item bias. Split-half (fit on one half,
audit the other, 4 draws; a refit on the old model as the reference): held-out half 1 per-source 0.053 -> 0.061, mix
0.047 -> 0.047; half 0 per-source 0.065 -> 0.056, mix 0.083 -> 0.069. Halves are 22 players each and their real
Djinn's Mark share differs (0.278 / 0.298), so the replays above carry the case. All-hero audit flat (0.0232 ->
0.0232, seed 0). sim_vs_win 27k, Mirage (the only hero touched): all pairs 0.233 -> 0.232, damage items -0.158 ->
-0.127, clear edges Spearman 0.18 -> 0.27.

## Melee Charge and Crushing Fists heavies (2026-10-27)

Apollo and Celeste tied as the heroes furthest from real (mix 0.051, 4 draws). Apollo's gap was mostly Melee Charge:
holders-only real/sim 4.4 (pooled 1.58, Crushing Fists 1.74, Drifter 3.6 / 5.4). Three causes, from the fight-length
replays (`scripts/mechanics/melee_heavy.py`, 260 Phantom+ replays):

- Real holders' basic melee hits are about half heavies that proc the item (a proc is 0.25x the melee hit on the same
  tick, every one): Apollo 0.67, Abrams 0.54, Venator 0.67, Yamato 0.46, Billy 0.20, pooled 0.475. The sim's
  rotation was 30% heavy for everyone. Mechanics.heavy_holders (on): a holder's rotation takes the hero's share
  (data/melee_heavy.json, shrunk to pooled with 100 hits) at a melee rate cut so melee damage per second stays the
  fitted one (fight.heavy_holder_skill); only the item's procs move.
- Below MELEE_MIN_RATE a melee tick is weighted (Apollo 0.64, Drifter 0.47): the proc already comes in the weight's
  share of ticks, but the bonus was also of the weighted hit, so the item scaled with w^2. The bonus is now of a
  whole heavy (Lifestrike's % heal the same).
- Apollo's Riposte follow-up was an ability light melee that never procced the item (and was cut by reach
  availability, though it follows a dash). The game books it as basic melee: a peak of melee hits 0.75-2.25 s after
  real Riposte casts, about 39% of his melee hits (sim 36%), 46% of holders' follow-ups proc Melee Charge. It is now
  a basic melee (Engine.melee_hit, heavy at the rotation's share). Drifter's Rend, Viscous' Puddle Punch and Billy's
  Bashdown proc the item in replays like a heavy (307 of 438, 99 of 124, 201 of 281 procs on their tick):
  items_fx.HEAVY_MELEE_ABILITIES.

Apollo's melee rate refit to the audit (melee_audit_fit.py, 0.128 -> 0.078: the follow-ups now land in full). Full
audit: Melee Charge 1.58 -> 1.12, Crushing Fists 1.74 -> 1.15; holders Apollo MC 4.1 -> 1.4, Drifter MC 3.6 -> 1.1,
CF 5.4 -> 1.4, Billy 1.8 -> 1.0, Abrams 1.19 -> 1.07; Apollo mix 0.043 -> 0.038, Drifter 0.030 -> 0.023, weighted
0.0232 -> 0.0230. The pooled factors (2.25 / 3.05) are above 1 and so unused (accuracy.item_landing caps at 1): no
item refit. Apollo's ability corrections (ability_corr_heroes.py --split): mix lower on both halves (0.035 -> 0.027,
0.048 -> 0.039) but per-source worse on one (0.031 -> 0.033), so kept as they were. sim_vs_win 27k all heroes: all
pairs 0.178 -> 0.181, damage items 0.069 -> 0.078, clear edges Spearman 0.279 -> 0.287.

Left: Apollo's items read ~1.2x under per holder (Tankbuster, Torment Pulse, Mystic Burst 1.5); real Mystic Burst
procs off Spirit Snatch's spirit hit, which the sim books procs=False. Celeste's gun is right per shot
(shot_damage.py 1.03, 8 players) and her items per gun ~1.0; all four abilities read ~1.2x under per gun.

## An allied Nurse's Wretched Vapors (2026-10-27)

Re-ranking heroes by damage mix after #142/#143 (4 audit draws) put Ivy first among heroes with a steady gap (0.046;
Viscous 29 players and Celeste noise). Her item holders' gaps (Alchemical Fire, Decay, Cold Front ~0.65x real) rest
on 9-16 players, and replay item casts show her use per fight and damage per cast in line with other heroes. Her
largest single source gap was "other": `ability_nurse_adrenaline_rush`, real 1.0% of her damage, sim 0.03%.

The game credits Wretched Vapors' crash to whoever hit the vapored hero, and real Nurses mostly vapor their allies
(`nurse.SELF_CAST` 0.2). In the validation sample, crash credit is 1.50% of the damage of every player whose enemy team
has a Nurse and exactly 0 for the rest; the audit's duels booked 0.08% (only her self-cast, when the foe is her).

`Mechanics.ally_vapors` (a share, b share): a duel fighter with a Nurse teammate (not Nurse herself) gets
`nurse.AllyVapors`: `ALLY_VAPORS` of each incoming hit is deferred, then crashes `CRASH_DELAY` 2 s later at
+DeferredDamageBonusPercent (30%), credited to the attacker as the crash (no procs). The damage audit sets it from the
real teams (`AUDIT_ALLY_VAPORS=0` turns it off); everywhere else it is (0, 0), so the build search, survival and
sim_vs_win are unchanged. `scripts/nurse/fit_ally_vapors.py` fits the share: 0.018 gives 1.48% (real 1.50%).

Damage audit, 4 draws (AUDIT_SEED 0-3), mix distance weighted by players 0.0243 -> 0.0209 (unweighted 0.0262 ->
0.0229), 41 heroes better, 2 worse (Solomon 0.013 -> 0.015). Ivy 0.046 -> 0.042, Apollo 0.050 -> 0.045, Violet
0.034 -> 0.028, Calico 0.036 -> 0.031. Sim "other" share 0.006 -> 0.013 (real 0.018; the rest is Shiv's deferred
damage, 0.009 real vs 0.006, and zip lines). One scalar fitted on the whole sample: the real share is the same in
both match-id halves (even 1.46%, odd 1.54%). No landing refit: the crash takes the same share from every other source.

## Area abilities hit more heroes later in the match (2026-10-27)

Re-ranking heroes after #145 (4 audit draws): Viscous (29 players), Celeste, Apollo, Mirage and Ivy lead but swing
0.03-0.06 between draws or were checked already; Nurse Harrow (347 players) sat at a steady 0.034, gun under (real
0.29, sim 0.26), Lurking Terrors over (0.300 / 0.328). Split by game phase (real damage between 25-35 / 55-65 /
85-95% of the match vs the audit's 30 / 60 / 90% duels), her ult share is real 0.15 / 0.36 / 0.45, sim 0.28 / 0.35 /
0.35. The same early-over / late-under shape shows for Sinclair, Violet, Pocket, Seven, Dynamo, Warden and Solomon.

Real ult casts per fight (once the ult has been cast in the match) do not change with the phase (~0.2-0.3 by 20 s
for Nurse in every third of the match), but the heroes an area ability hits do: replay DamageEvents give Lurking
Terrors 2.3 heroes per hitting cast before 45% of the match, 2.8 to 75%, 3.1 after. An ability's landing factor
absorbs the pooled count; area items already had a phase curve (area_hits.py), abilities had none.

`scripts/team/ability_area_phase.py` (fight_length replays, 260 matches): fights as area_hits.py (one attacker's run
of hero damage, gaps < 8 s, main target = most gun damage); per hero ability and the attacker's own net worth bin,
rel = (1 + other / main) / (1 + the gun's other / main) (the gun switches targets more late too: 0.21 in lane, 0.40
late, and its calibration already counts every hero); shrunk to the pooled rel (60 fights), non-decreasing.
`Mechanics.ability_area_phase` multiplies the ability's damage at the duel's souls by rel(souls) / pooled rel
(`mechanics.ability_area_mult`, data/ability_area_phase.json), so the pooled level stays and only the shape moves;
the damage audit's `AUDIT_AREA_PHASE=0` turns it off.

Split-half (corrections refit 2 rounds on one match-id half with the term off and on, judged on the other half by
the source distance at each of the 30 / 60 / 90% points, mix not worse by more than 0.002): better on both halves for
Baba, Bebop, Dynamo, Grey Talon, Kelvin, Mina, Mo & Krill, Nurse Harrow, Paige, Paradox, Pocket, Rat King, Violet,
Viscous (Nurse 0.119 -> 0.111 / 0.119 -> 0.109, Rat King 0.068 -> 0.062 / 0.070 -> 0.052, Paige 0.141 -> 0.127 /
0.126 -> 0.114); clearly worse for Haze, Infernus and Deadman Danny (their sim ability share already follows the real
one by phase, so something else in their model leans the other way). Only the 14 kept heroes get rows
(`ability_area_phase.HEROES`; `--all` writes every hero to judge more). Their ability corrections refit 3 rounds on
the whole sample (ability_corr_heroes.py).

Damage audit, 4 draws, mix distance weighted by players 0.0209 -> 0.0200; Nurse 0.034 -> 0.012, Kelvin 0.020 ->
0.014, Baba 0.017 -> 0.013, Grey Talon 0.026 -> 0.023; Viscous 0.051 -> 0.056, Mo & Krill 0.014 -> 0.019, Bebop
0.018 -> 0.022, Paige 0.013 -> 0.016 (kept: their held-out per-phase distance fell on both halves, the pooled mix
rose within the 0.002 slack there). The curve is a static snapshot like area_hits.json (fight_length replays in the
project folder): rerun ability_area_phase.py --write and refit the 14 heroes' corrections after a big patch.
Most of Nurse's pooled gain is the refit itself (her corrections were stale:
held-out mix 0.009 / 0.014 with the term off and refit, 0.010 / 0.015 on); the term moves her damage between phases.
sim_vs_win 27k all heroes: all pairs 0.181 -> 0.183, damage items 0.078 -> 0.080, clear edges Spearman 0.287 -> 0.291.

## Apollo's ult on real readiness (2026-10-27)

Re-ranking heroes after #147 / #150 / #153 (4 audit draws, weighted mix 0.0203): Viscous 0.054 (29 players),
Celeste 0.049, Apollo 0.045, Ivy 0.044, Mirage 0.042, Calico 0.041. Viscous, Celeste and Ivy were judged noise before;
Apollo's gap is steady in its mean shares: abilities 0.579 vs real 0.534, Itani Lo Sahn 0.120 vs 0.100.

Cause: Itani Lo Sahn has no cast_timing hold (its own gate: target at or below 60% health), so every duel started
with it ready. Apollo cast it in 92% of his audit duels by 20 s, real Phantom+ Apollos in 38% of pair fights
(cast_timing_real.json; 1 / 3 / 6 / 20 s: real 0.01 / 0.04 / 0.10 / 0.38, sim 0.01 / 0.09 / 0.35 / 0.92). The
replays' readiness rows (cdr_ready.py) say why: real Apollos start only 53% of fights with the ult off cooldown
(time since the last cast >= its cooldown). Per cast the sim then dealt 0.80x the real damage (446 vs 556 per real
cast, fight_length replays + real_casts, 276 casts of 43 Apollos), its landing correction having absorbed the
extra casts.

`Mechanics.gate_ready` (on): an ability in `mechanics.GATE_READY` (only Apollo's ult) starts a fight on cooldown
past its real ready share (data/cdr_ready.json at 1 x cooldown, raised by cooldown items as cdr_ready). The cast curve
becomes 0.01 / 0.05 / 0.20 / 0.52. Itani Lo Sahn's delayed hit is booked at the slash's fight weight
(`fencer.FROZEN_BOOKED`, Engine.book_at): the target is frozen, the fight can't end before the hit. Itani's length
correction refit to the audit (6 draws): 1.625 -> 1.93, per cast now 537 (0.97x real), 0.49 casts per duel (was 0.86).

Lowering the gate to 40% health matches the real cast curve exactly (0.00 / 0.03 / 0.09 / 0.41) but Apollo's
sim_vs_win fell 0.367 -> 0.350 with it, so the gate stays at 60%.

Results: Apollo mix 0.045 -> 0.038 (4 draws; 0.034 over 6), per-source 0.040 -> 0.029; weighted audit 0.0203 ->
0.0202. Split-half (correction fitted on one match-id half, 10 draws on the other): mix 0.046 -> 0.037 and 0.040 ->
0.035 vs main; per-source 0.041 -> 0.035 on one half, 0.042 -> 0.048 on the other (the ult's share at ~50 casts per
half swings). A plain correction refit on main (1.625 -> 1.33) scores about the same on the audit (mix 0.032) and
sim_vs_win (0.370), but by making each of the extra casts smaller (0.65x real per cast). Apollo sim_vs_win 27k:
all items 0.367 -> 0.375, within slot and tier 0.385 -> 0.390, clear edges 0.569 -> 0.578, damage items 0.238 ->
0.236. Other gated ults cast too often (Seven's Storm Cloud 0.90 vs 0.57, Venator 0.84 vs 0.34, Yamato 0.99 vs 0.47,
Grey Talon 1.00 vs 0.47, Mo & Krill 1.00 vs 0.49 by 20 s, cast_timing.md) are candidates for GATE_READY, each with
its own correction refit.

## More gated ults on real readiness (2026-10-27)

Follow-up of "Apollo's ult on real readiness": five more ults the sim gates itself (no cast_timing hold) started
every duel ready. First cast by 1 / 3 / 6 / 20 s, real Phantom+ pair fights vs audit duels on main:

| ult | real | sim (always ready) | sim (gate_ready) | real fights started ready |
|---|---|---|---|---|
| Seven: Storm Cloud | 0.06 / 0.11 / 0.17 / 0.41 | 0.85 / 0.85 / 0.85 / 0.91 | 0.38 / 0.38 / 0.38 / 0.41 | 0.48 |
| Venator: Ira Domini | 0.03 / 0.07 / 0.14 / 0.33 | 0.06 / 0.31 / 0.61 / 0.98 | 0.02 / 0.14 / 0.27 / 0.42 | 0.43 |
| Yamato: Shadow Transformation | 0.03 / 0.10 / 0.19 / 0.45 | 0.00 / 0.10 / 0.24 / 1.00 | 0.00 / 0.05 / 0.10 / 0.50 | 0.50 |
| Grey Talon: Guided Owl | 0.02 / 0.04 / 0.09 / 0.29 | 0.87 / 0.88 / 0.99 / 1.00 | 0.32 / 0.32 / 0.39 / 0.39 | 0.39 |
| Mo & Krill: Combo | 0.07 / 0.13 / 0.20 / 0.42 | 0.00 / 0.94 / 1.00 / 1.00 | 0.00 / 0.45 / 0.47 / 0.47 | 0.42 |

Their length corrections had absorbed the extra casts (Storm Cloud 0.31, Guided Owl 0.45, Combo 0.49); with the gate
an ult-only refit brings them to 1.01 / 1.24 / 1.34. Each hero was judged by split-half: every ability correction of
the five fitted on one match-id half (4 rounds of 4 audit draws), 6 draws on the other half, against the same
refit with the gate off (main's own factors were fitted on both halves, so they are not a fair baseline):

| hero | mix gate / plain refit (half 1, half 0) | per source (half 1, half 0) |
|---|---|---|
| Seven | 0.032 / 0.021, 0.029 / 0.025 | 0.057 / 0.052, 0.046 / 0.045 |
| Venator | 0.066 / 0.014, 0.061 / 0.022 | 0.045 / 0.015, 0.047 / 0.017 |
| Yamato | 0.038 / 0.040, 0.040 / 0.048 | 0.038 / 0.039, 0.034 / 0.041 |
| Grey Talon | 0.020 / 0.025, 0.019 / 0.031 | 0.021 / 0.019, 0.020 / 0.025 |
| Mo & Krill | 0.045 / 0.014, 0.021 / 0.035 | 0.041 / 0.032, 0.032 / 0.043 |

sim_vs_win 27k for the five heroes (Pearson, all items): main 0.174, all five gated + refit 0.254, all five refit
with the gate off 0.158; per hero (main -> gated): Seven 0.107 -> 0.246, Yamato 0.200 -> 0.235, Grey Talon 0.288 ->
0.284, Mo & Krill 0.303 -> 0.304, Venator 0.205 -> 0.201.

Kept: Yamato only (better on both held-out halves). Venator's stakes count as gun damage, so gating the ult takes
~18% of his gun damage away (gun share 0.49 -> 0.40 vs real 0.48) and only a gun refit could fix it. Seven gains the
most on sim_vs_win but his held-out mix is worse on both halves; Grey Talon's per-source distance is worse on one
half, Mo & Krill's mix on one; their sim_vs_win is flat. They stay always ready.

Yamato with the gate (mechanics.GATE_READY), his three ability corrections refit on the whole sample (4 rounds of 6
draws): Power Slash 2.292 -> 2.611, Flying Slash 0.869 -> 0.917, Crimson Slash 1.412 -> 1.468. Yamato audit (8 draws)
mix 0.0236 -> 0.0224, per source 0.0197 -> 0.0197; sim_vs_win of the five heroes 0.174 -> 0.183, within slot and tier
0.232 -> 0.237, clear edges 0.294 -> 0.307; Yamato 0.200 -> 0.252.

## Venator's stakes and ult readiness (2026-10-27)

Follow-up of "More gated ults on real readiness", where gating Ira Domini dropped Venator's gun share 0.49 -> 0.40.
The game books the ult's stakes under their own weapon, `citadel_weapon_priest_crossbow(_crit)`, not his gun
(`citadel_weapon_priest_set`), and the damage matrix shows them apart: Phantom+ Venator damage is plain gun 0.378,
stakes 0.101, Ira Domini (blessed + execute) 0.117. The sim booked stakes as "gun" with no landing factor, at 0.27-0.33
of his damage, while his plain gun sat at 0.16. Both added up to the real 0.48 "gun" share, and his ability
corrections had been fitted on top of that (Consecrating Grenade 1.62, Gutshot 1.57, Snap Trap 2.37, melee rate
0.114). Plain gun damage per shot is right: scripts/gun_calib/shot_damage.py read Venator 3.31x real per shot with
the stakes in, 1.05x (0.97-1.13) without them. Replays (analysis/work/replay_damage, 100 Venators): 1.63 stake hits on
heroes per cast (of 3) for 1.42 blessed hits, 258 / 296 damage each.

Now: stakes are "Ira Domini (stakes)" (bullet damage that procs like the gun, priest.STAKES_AS_ULT) with their own
landing row (class citadel_weapon_priest_crossbow, landing_rates.ALIASES); the audit maps the real crossbow to it
(landing_rates.real_key), so stakes count as ability damage on both sides; melee_items_fit.py leaves them out of real
gun. Ira Domini joins mechanics.GATE_READY. Venator's corrections and melee rate refit to the audit (3 rounds of 4
draws): Grenade 0.866, Gutshot 1.015, Snap Trap 1.206, Ira Domini 1.908, stakes 0.918 (x landing 0.65), melee rate
0.051.

Split-half, judged with stakes as a source of their own on both sides (main's own audit hides them inside gun), each
variant fitted on one match-id half, 3 draws on the other:

| variant | per source (half 1, half 0) | mix (half 1, half 0) |
|---|---|---|
| main (stakes as gun), refit | 0.128, 0.129 | 0.242, 0.236 |
| stakes under the ult, gate off, refit | 0.022, 0.026 | 0.029, 0.023 |
| stakes under the ult, gate on, refit | 0.020, 0.015 | 0.026, 0.019 |

Whole sample, 4 draws: per source 0.007, mix 0.014 (gun 0.376 vs real 0.379). Full audit flat 0.0186 -> 0.0187 (one
draw; other heroes move by their Venator foes). sim_vs_win 27k, Venator only: all items 0.210 -> 0.225, damage items
0.187 -> 0.240, within slot and tier 0.234 -> 0.255.

## Melee by game phase (2026-10-27)

Re-rank on main after #150-#159 (4 draws, all heroes 0.0202): Viscous 0.054 (n 29), Celeste 0.049, Ivy 0.044 (all
three judged noise before), Mirage 0.041, Calico 0.040 (n 110, steady), Warden 0.038 (n 33), Apollo 0.037. Calico's
whole-match mix had melee under (0.123 vs real 0.149) and items over (0.348 vs 0.312). Phase by phase (real damage in
the frac +- 15% window of the sample's damage_series, sim duels at that frac only) her items match real at every
phase (0.26 / 0.30 / 0.40 both), so "items over" was the late duels' weight; melee was 0.188 / 0.146 / 0.108 real vs
0.148 / 0.131 / 0.108 sim. Per hit sizes match the formula at every phase (replays, melee_scaling.py k = 0.5), so it is
the rate. The same holds for nearly every hero: real melee share over sim, players weighted, 1.20 / 0.91 / 0.74 at
30 / 60 / 90% of the match (ranged heroes drop most: Ivy 1.47 / 0.72 / 0.51, Nurse 1.10 / 0.59 / 0.44; melee heroes
flat: Abrams 0.92 / 1.01 / 1.05). Real players melee in the lane and stop later; the fitted rate is one number.

Mechanics.melee_phase: the melee rate x melee_phase_mult(hero, net worth) (data/melee_phase.json,
scripts/mechanics/melee_phase.py, 3 rounds): real over sim melee share at each frac, shrunk in ln to the pooled curve
(heroes weighted by real melee damage, 30 players), at the hero's median net worth there, linear in ln net worth
between, flat outside. Pooled 1.16 / 0.97 / 0.87; Calico 1.39 / 1.18 / 0.98.

Split-half (fit on one match-id half, audit the other, 4 draws whole match / 2 draws per phase):

| half | whole-match mix | phase mix 30 / 60 / 90% | phase melee gap 30 / 60 / 90% |
|---|---|---|---|
| odd, base | 0.0233 | 0.0406 / 0.0328 / 0.0434 | 0.0116 / 0.0055 / 0.0103 |
| odd, fit on even | 0.0240 | 0.0370 / 0.0317 / 0.0409 | 0.0058 / 0.0032 / 0.0054 |
| even, base | 0.0219 | 0.0384 / 0.0339 / 0.0405 | 0.0112 / 0.0065 / 0.0089 |
| even, fit on odd | 0.0229 | 0.0359 / 0.0332 / 0.0386 | 0.0073 / 0.0046 / 0.0047 |

Phase by phase every number is better on both halves; the whole-match mix is a little worse because it compares the
whole real match (lane-heavy melee included) with three duels whose damage grows with the phase, so the flat rate
fitted to it was its own optimum. Kept on the phase-matched view (as for ability_area_phase) and sim_vs_win 27k, all
heroes: all items 0.242 -> 0.245, damage items 0.146 -> 0.154, within slot and tier 0.282 -> 0.286, per item 0.341 ->
0.343. Whole sample, 4 draws: all heroes 0.0202 -> 0.0206; Calico 0.040 -> 0.036 (melee 0.123 -> 0.132), Apollo
0.037 -> 0.034, Dynamo 0.017 -> 0.013, Nurse 0.013 -> 0.017 (whole-match melee 0.031 -> 0.021 vs real 0.032).

## Ult casts by game phase (2026-10-27)

Follow-up of melee by game phase: the same phase-matched audit for every kind of damage (scripts/phase_mix.py: real
damage in the frac +- 5% window of the sample's damage_series vs audit duels at that frac only, 2 draws, players
weighted). Real / sim share at 30 / 60 / 90% of the match before:

| kind | 30% | 60% | 90% |
|---|---|---|---|
| gun | 0.270 / 0.275 | 0.230 / 0.248 | 0.202 / 0.224 |
| melee | 0.068 / 0.068 | 0.050 / 0.050 | 0.042 / 0.042 |
| ult | 0.100 / 0.106 | 0.110 / 0.108 | 0.125 / 0.107 |
| other abilities | 0.465 / 0.467 | 0.445 / 0.442 | 0.402 / 0.406 |
| items (all) | 0.080 / 0.074 | 0.146 / 0.140 | 0.209 / 0.207 |

Items and plain abilities follow real by phase. The ult is over early and under late; the gun over late. Big-burst ults
were the early ones (Violet 0.11 real vs 0.19 sim at 30%, Solomon 0.12 / 0.19, Seven, Sinclair, McGinnis, Pocket).

Cause of the early part: the ult holds (data/cast_timing.json) are one curve over the whole match, but real players
cast the ult in fewer fights early. From the fight-length replays' pair fights (scripts/cast_timing/ult_phase.py), the
Kaplan-Meier P(ult cast by 20 s) over the hero's whole-match one is 0.88 before 45% of the match, 1.06 to 75%, 1.02
after (Solomon 0.53 / 1.50 / 0.78, Infernus 0.76 / 1.15 / 1.07). A fight counts once the ult is unlocked: cast before
in the match, or the fourth ability unlock reached at that net worth (with "cast before" alone the fights between the
unlock and the first cast are left out and the early bin came out 1.11).

Mechanics.ult_phase: the ult hold's cast share c becomes min(0.98, c x ult_phase_mult(net worth)) (data/ult_phase.json,
per hero shrunk in ln to the pooled ratio with 3000 fights, linear in ln net worth between the bins' median net worths);
the cast holds keep their order and stretch over the new share. 28 heroes with an ult hold; gated ults keep their own
timing. Split-half on the replays (fit on one match-id half, weighted squared ln error on the other half's per-bin
ratios): off 1693 / 1952, fit 1560 / 1703 (shrink 300: 1775 / 1851, pooled only: 1571 / 1724).

Results: ult share at 30% 0.106 -> 0.100 (real 0.100), phase mix distance 0.0543 / 0.0468 / 0.0672 -> 0.0534 /
0.0460 / 0.0657; whole-match mix flat (3 draws 0.0208 / 0.0208); sim_vs_win 27k all 0.245 -> 0.246, clear of noise
0.350 -> 0.352, within slot and tier 0.287 flat. No levels refit.

Left: the late ult gap (real 0.125 vs 0.109 at 90%) is mostly Nurse (0.45 vs 0.32) and Violet (0.23 vs 0.18), both
already on ability_area_phase; real ult casts per fight are flat from 60% to 90%, so it is damage per cast. The gun's
late over (0.91x) is spread (Paige 0.135 real vs 0.262 sim at 90%, Nurse, Violet, Shiv, Lash, Abrams). Permanent
pickups (sample power_ups: by 90% +97 HP, +9.6% weapon power, +4.8% fire rate, +7 spirit) are not modelled; small and
on both sides.

## Gun damage late in the match (2026-10-27)

Follow-up of ult casts by game phase: the phase-matched audit (scripts/phase_mix.py) had the gun 0.97x / 0.93x / 0.91x
real at 30 / 60 / 90% of the match, spread over many heroes. scripts/gun_calib/gun_phase.py splits it per hero bullet
hit (real: damage_series gun damage / stats hero_bullets_hit in frac +- 0.1; sim: the audit's duels): real damage per
hit is flat from 60% to 90% for most heroes (Paige 54.2 -> 54.6, Nurse 27.1 -> 27.2, Wraith 11.2 -> 11.0) while the
sim's grows (67 -> 72, 32 -> 38, 13 -> 16); geo mean sim/real 0.82 / 0.83 / 0.93.

Replays (160 Phantom+ matches of the validation sample, scripts/gun_calib/fetch_gun_hits.py: every gun hit on a hero
with pre_damage, effectiveness, crit_damage, damage_absorbed; raw in /mnt/project-files/analysis/work/gun_phase) split
the per hit gap (gun_phase.py --replays): falloff (0.88 / 0.91 / 0.87 real, 0.90 sim) and crit share (0.14 / 0.13 /
0.13 vs 0.14 / 0.15 / 0.15) match; damage / pre_damage does not (0.94 / 0.89 / 0.83 real, 1.00 / 1.00 / 0.97 sim).
Two parts:

- Barriers: the game's damage numbers (DamageEvent damage = the API damage matrix, checked per player) leave out what a
  barrier soaks. Real: 5% / 9% / 9% of gun damage, 5% / 9% / 10% of other damage (grouped demo query, 30 matches). The
  sim books barrier damage as dealt (gun 6% / 11% / 12%, all 6% / 9% / 10%). Mechanics.unbook_absorbed drops it from
  dmg_out / dmg_exp (the duel is unchanged). Kept OFF: late gun share only 0.223 -> 0.221, and the whole-match audit
  goes 0.0207 -> 0.0215 (items rise; item_landing was fitted with barrier damage booked).
- Bullet resist: per hit (damage + absorbed) / pre_damage over 1 - the target's build resist after the shooter's build
  shred (compute_stats at the hit's time; scripts/gun_calib/resist_check.py) is 0.99 / 0.99 / 0.98 real (match-id
  halves 0.993 / 0.996 / 0.983 and 0.991 / 0.988 / 0.973), the audit's duels 1.01 / 1.04 / 1.05: a duel keeps every
  shred debuff (shred items, Hunter's Aura at its single-target x2, hero abilities: Rat King's bites, Silver, Wraith,
  Yamato, Haze) on its one target. Late, items add +0.057 and abilities +0.024 over no in-fight shred (0.967).
  Per shooting hero (late, real vs sim at 60 / 90%), fitting separate item and ability factors gave 0.40 / 0.40 on one
  half and 0.30 / 0.25 on the other (one factor 0.40 / 0.30); held-out per hero rmse 0.082 -> 0.055 and 0.074 -> 0.048
  (no shred at all 0.059 / 0.061). Mechanics.shred_uptime = 0.35 multiplies the in-fight bullet_shred debuffs (build
  shred unchanged). Holders of a shred item read +10-14% in real (Hunter's Aura 1.114 vs 0.978 without) against
  +13-18% in the sim with every debuff in full; per holder comparisons mix in who builds them, so the per hero fit
  decides.

Results (shred_uptime 0.35, unbook off): phase_mix gun 0.276 / 0.243 / 0.219 (real 0.270 / 0.230 / 0.202; before
0.278 / 0.247 / 0.223), mix distance 0.0534 / 0.0460 / 0.0657 -> 0.0529 / 0.0453 / 0.0642; whole-match audit (2
draws) 0.0207 -> 0.0209 (heroes with their own gun shred lose gun share: Drifter, Silver, Bebop, Paradox, Yamato).
sim_vs_win 27k flat: all 0.246 -> 0.245, within slot and tier 0.286 -> 0.287, clear of noise 0.352 -> 0.354, damage
items 0.154 -> 0.155 (no tier_caps locally, both runs the same).

Left: the late gun over (0.219 vs 0.202) is now mostly spirit builds that shoot less late in real games (Paige 0.254 vs
0.135, Nurse, Celeste, Dynamo, Doorman, Viscous, Rem, Kelvin: their real gun share drops 3x from 30% to 90%), and the
late ult under (Nurse, Violet) takes share from the gun too. Per victim, real damage / pre_damage is far lower on Shiv
(0.65: Bloodletting defers), Viscous 0.80, Mo & Krill 0.84, Yamato 0.87 (the sim's Shiv defers too).

## Ability order (2026-10-27)

Re-ranking heroes by damage mix on main after #160-#163 (4 audit draws, all heroes 0.021): Viscous 0.057 (29
players), Celeste 0.048, Ivy 0.047, Mirage 0.045, Calico 0.038. Phase-matched (scripts/phase_mix.py) Ivy is in line at
every phase (her whole-match item gap is the mid-game bias of the per-hero table). Celeste is not: her ult share was
0.13 / 0.12 / 0.16 at 30 / 60 / 90% of the match against the real 0.12 / 0.17 / 0.21, her gun 0.24 / 0.18 / 0.18
against 0.20 / 0.14 / 0.13.

Not the orb's bounces: in the fight-length replays (447 Shining Wonder casts) the orb hits the cast's main target 2.0
times per cast in lane and 2.8 late, other heroes 0.63 -> 0.86 x that; the sim's hits per cast (1 + prism rebounds at
Dazzling Trick T3) grow 1.0 -> 1.4 over the same net worths, about the real shape, and the landing x length_corr carries
the level. The per-hit damage does not: sim raw 169 / 182 / 193 / 202 / 348 at 8k / 14k / 20k / 27k / 35k souls, real
(after resist) 157 / 177 / 257 / 306 / 313. A loadout without an ability order follows the hero's single most played
full order (fight.popular_ability_order), and Celeste's top row puts every point into Dazzling Trick before the ult:
Shining Wonder tier 0.42 at 60% of the match, real players (their ability events in the sample's items) 1.57.

The same shows on many heroes (mean |real - popular| tier gap over abilities x 30 / 60 / 90%: Ivy 0.84, Sinclair 0.81,
Paige 0.67, Doorman 0.63, McGinnis 0.62; all heroes 0.39; Ivy's Kudzu Connection 0.0 vs 2.1 real at 60%).
`scripts/ability_order.py` writes data/ability_order.json: each hero's ability events sorted by the median net worth
real players bought them at (a player who never did counts above every net worth), an ability's own events in order.
Tier gap with it 0.39 -> 0.26 over all heroes (Celeste 0.27 -> 0.21; her ult at 60% 0.88: one order cannot reach a mean
of 1.57).

On for `fight.ORDER_HEROES` (Celeste only so far): their loadouts without an order follow the median order
(fight.default_ability_order), and the damage audit gives their players their real tiers at the duel's moment
(damage_audit.real_tiers; AUDIT_REAL_TIERS=0 for the median order), so the fitted factors are per cast at real tiers.
Celeste's corrections refit 3 rounds (ability_corr_heroes.py: Light Eater 1.60 -> 1.88, Dazzling Trick 1.47 -> 2.29,
Radiant Daggers 0.92 -> 1.13, Shining Wonder 3.99 -> 4.03). Split-half against the same refit on main's code (fit on
one match-id half, 4 draws on the other): mix 0.0225 -> 0.0223 and 0.0275 -> 0.0232, per-source 0.0595 -> 0.0581 and
0.0516 -> 0.0523.

Results: Celeste mix (6 draws) 0.049 -> 0.019 (0.040 before the refit); phase-matched ult 0.126 / 0.157 / 0.158 (real
0.122 / 0.169 / 0.208), gun 0.203 / 0.158 / 0.170 (real 0.204 / 0.135 / 0.132); phase mix distance (all heroes) 0.0515
/ 0.0457 / 0.0606 -> 0.0514 / 0.0453 / 0.0602. sim_vs_win Celeste 27k all 0.429 -> 0.445, within slot and tier 0.430
-> 0.444; 37k 0.347 -> 0.355 / 0.348 -> 0.354.

Left: her late ult (0.158 vs 0.208 at 90%, with real tiers) and late gun; the other heroes with large tier gaps (Ivy,
Sinclair, Paige, Doorman, McGinnis) need the same split-half judgement before going on ORDER_HEROES.

### More heroes on the median order (2026-10-27)

The five heroes with the largest tier gaps, each judged on its own: the hero added to `ORDER_HEROES` with its ability
corrections refit 3 rounds on one match-id half, audited on the other (8 draws), against the same refit on main's code.
McGinnis (49 players) was then judged again the way his draws need (each fit round on the mean of seeds 0-3, held-out
test on seeds 6-9, as for #136), and Ivy and Paige too.

| hero | held-out mix, main code -> median order (half 1 / half 0) | per-source | kept |
| --- | --- | --- | --- |
| Ivy | 0.0483 -> 0.0469 / 0.0440 -> 0.0394 (seed-averaged 0.0443 -> 0.0429 / 0.0487 -> 0.0467) | better both | yes |
| Paige | 0.0353 -> 0.0262 / 0.0245 -> 0.0211 (seed-averaged 0.0325 -> 0.0228 / 0.0339 -> 0.0218) | better both | yes |
| McGinnis | 0.0826 -> 0.0820 / 0.0402 -> 0.0391, seed-averaged 0.0325 -> 0.0376 / 0.0465 -> 0.0445 | seed-averaged worse one half | no |
| Sinclair | 0.0238 -> 0.0249 / 0.0376 -> 0.0392 | better both | no |
| The Doorman | 0.0191 -> 0.0216 / 0.0187 -> 0.0233 | worse one half | no |

Sinclair's and the Doorman's corrections already absorb their popular orders (both sit near 0.01-0.02 mix), and
McGinnis's turret pacing (#136) already found his real per-player order no better. Ivy and Paige corrections refit on
the whole sample (seed-averaged, 3 rounds): Ivy Entangling Thorns 1.60 -> 1.86, Stone Form 0.78 -> 0.90, Air Drop
1.49 -> 1.68; Paige Bookwyrm 1.50 -> 2.01, Captivating Read 1.18 -> 1.29, Rallying Charge 2.16 -> 1.99. Ivy now has
Kudzu Connection at tier 2-3 by 8-14k souls (popular order: 0 until ~27k).

Results (4 draws): all heroes 0.0207 -> 0.0205, Ivy 0.047 -> 0.043, Paige 0.015 -> 0.013, others flat.
sim_vs_win (all heroes, 27k + 37k pooled): all 0.240 -> 0.241, within slot and tier 0.276 -> 0.277; Ivy 27k 0.163 ->
0.168, 37k 0.158 -> 0.163; Paige 27k 0.188 -> 0.207, 37k 0.172 -> 0.190.
## Gun time by build (2026-10-27)

After the shred fix the late gun was still over (phase_mix gun 0.276 / 0.243 / 0.219 sim vs 0.270 / 0.230 / 0.202
real at 30 / 60 / 90%), mostly on spirit heroes (Paige 0.261 vs 0.135 at 90%). scripts/gun_calib/gun_build.py puts
each player-match's real gun share in the window frac +- 0.05 beside the audit duel at that frac, with the build's
spirit item souls. Real over sim gun share (share-corrected: r(1-g) / g(1-r)) falls with the souls in spirit items,
not with the phase: 0.95 with none, 0.93 under 2k, 0.88 at 2-5k, 0.84 at 5-9k, 0.80 at 9-14k, 0.74 at 14-20k, 0.66
past 20k, and each bin is the same at 30, 60 and 90% of the match. It holds within a hero (low vs high spirit lean at
90%: Ivy 1.23 / 0.38, Bebop 1.03 / 0.58, Holliday 1.22 / 0.66, Graves 1.00 / 0.73; within-hero slope -18e-3 ln per 1k
spirit souls). The real lost share goes to abilities; items match.

Mechanics.gun_lean: the gun's fire interval and reload are / exp(-gun_lean x spirit item souls / 1000) (stretching
only the interval moved the share half as much: a longer clip means fewer reloads). Fitted by the ln-ratio slope over
spirit souls crossing 0: 0.0264 on even match ids, 0.0257 on odd; within-hero slope at 0.028: -2.7e-3 / -1.0e-3 per
1k (from -18e-3). Set 0.028.

Results (gun_lean 0.028): phase_mix gun real/sim 0.98 / 0.95 / 0.93 -> 1.00 / 1.00 / 1.04. sim_vs_win 27k: all 0.245
-> 0.263, within slot and tier 0.287 -> 0.296, clear of noise 0.354 -> 0.369, damage items 0.155 -> 0.166. The
whole-match audit (4 draws) 0.0210 -> 0.0299: it compares the whole real match, gun-heavy lane included, with duels at
30 / 60 / 90% only, and the old late over-shooting had been filling in for the missing lane (Drifter, Graves, Danny,
Grey Talon, Paradox, Yamato whole-match gun 0.02-0.03 under now, though each phase matches). Split-half ability
refit (ability_corr_heroes.py --split, all heroes) kept Seven, Dynamo, Shiv, Mina, Violet: whole-match 0.0277, phase
mix 0.0529 / 0.0453 / 0.0642 -> 0.0547 / 0.0424 / 0.0615. Left: the sim gun is ~0.95x real share even without spirit
items; melee over for spirit builds too (0.031 vs 0.023 past 0.65 spirit lean at 90%).

## Violet's Still Life draws (2026-10-27)

Re-ranking on main after #164/#166 with each hero's sampling noise (bootstrap of the real players, 200 draws): Violet
had the largest gap clear of noise (0.029 with 376 players, noise 0.005); Calico 0.041 is the known mid-game bias of the
whole-match table, Warden / Viscous (0.06) have 33 / 29 players and noise ~0.03. Violet's time-based items were under on
her only (holders: Torment Pulse 1.9x, Mystic Burst 1.6x, Tankbuster 1.4x, Mystic Shot 1.25x; ~1.0 on every other
hero) and she killed in 64% of her audit duels (median 13.8 s; Baba 10%, Celeste 24%), so those items got little time.

Same players (the 155 Violets of the 260 fight-length replays), per gun hit: Tankbuster and Mystic Shot procs 0.72 /
0.14 in the sim vs 0.95 / 0.18 real, and open PR #165 (gun time by build) moves them to 0.95 / 0.17; that part is the
spirit-build gun rate. The rest is Still Life (`scripts/mechanics/still_life_draws.py`, 4917 draws):

- a completed draw ends 2.61 s after its first tick (AbilityChannelTime 2.6) whatever Violet hit meanwhile: the BuildUp
  props do not shorten it;
- Violet lands 0.01 gun hits per second while drawing vs 0.55 when engaged, and casts nearly nothing else;
- 48% of draws complete; P(broken by t) 0.05 / 0.18 / 0.34 / 0.44 / 0.52 at 0 / 0.75 / 1.5 / 2.0 / 2.5 s.

The sim let her shoot through the draw, completed it when the meter reached 100 (seconds plus shots) and stunned in 92%
of draws. Now (deadsim/heroes/artist.py) a draw channels AbilityChannelTime with the gun locked and her other abilities
waiting, breaks at a time drawn from the real curve (SKETCH_BREAK; fights with a phase or an rng, as recast waits are
drawn), and only an unbroken draw ends in Damage + stun.

Judged on main before #165: split-half (corrections refit 3 rounds on one match-id half, 2 draws on the other, against
the same refit on main's code) mix 0.0340 -> 0.0300 and 0.0260 -> 0.0240; Violet mix (4 draws) 0.030 -> 0.027; duels
she wins outright 64% -> 59%; sim_vs_win 27k all heroes flat (all 0.249, within slot and tier 0.297).

Again after #165 merged (gun time by build): split-half with 6 draws per half, per-source 0.0209 -> 0.0198 and 0.0172
-> 0.0163, mix 0.0195 -> 0.0158 and 0.0168 -> 0.0167. Violet's corrections refit 3 rounds on top of #165 (Still Life
1.79 -> 2.66, Abstract Landscape 2.04 -> 2.23, Flow State 2.60 -> 2.46, Living Ink 1.36 -> 1.33). Violet mix (4 draws)
0.018 -> 0.014; holders' Torment Pulse 1.68 -> 1.51, Mystic Shot 1.12 -> 1.06. sim_vs_win Violet 27k + 37k: all 0.360
-> 0.380, within slot and tier 0.396 -> 0.407, clear of noise 0.432 -> 0.496 (damage items 0.507 -> 0.464).

Left: she still kills fast in duels (Living Ink's cooldown cuts are the next
suspect: in replays Still Life was recast early in 83% of chances).
## Whole-match audit cover (2026-10-27)

After the gun slowdown (above) the whole-match audit read 0.0210 -> 0.0280 while every phase matched real better. The
audit compared the whole real match (lane included) with duels at 30 / 60 / 90% pooled by sim damage, and sim damage
per duel grows much faster with the phase than real damage does (per fifth of the match, real 18 / 29 / 42 / 57 / 76
vs sim duel damage ~1 / 2 / 5 / 9 / 13): the sim side read like the late game. Duels drawn across the match by real
damage, pooled the same way, gave 0.0316 (item share 0.171 vs real 0.152, the late game again); reweighting each duel
to the real damage gave 0.0344 (gun +0.015: ability-heavy duels deal more, so equal weights favour the gun).

damage_audit.py now (AUDIT_COVER=1, main's default; importers of sim_player keep 30 / 60 / 90%): 5 duels per
player-match at the times its cumulative real damage passes (i + u) / 5 of the total, and the sim mix of each fifth of
the match (pooled by sim damage inside it) weighted by the real damage in that fifth, per hero. Per fifth the sim mix
matches real: gun 0.388 / 0.378, 0.262 / 0.261, 0.237 / 0.238, 0.222 / 0.214, 0.207 / 0.192 (real / sim).

Results (2 draws): whole-match mix 0.0280 (30 / 60 / 90%) -> 0.0202; the same audit with gun_lean 0 reads 0.0230, so
the gun slowdown is an improvement there. ability_corr_heroes.py --split (all heroes, now on the cover audit) kept
Apollo, Mirage, Lash, McGinnis, Mina, Infernus: 0.0202 -> 0.0193 (Apollo 0.040 -> 0.018, Lash 0.028 -> 0.017,
McGinnis 0.023 -> 0.011). The audit runs 5 duels instead of 3 (~2 min on 4 cores).

## Nurse's Lurking Terrors runs its channel (2026-10-27)

Re-ranked on the cover audit (#169), per-source distance with each hero split by match-id halves: Sinclair (0.094) is
noise (Audience Participation 0.18 / 0.35 on one half, 0.23 / 0.20 on the other: the copied ult varies), Lady Geist
(0.084, 37 players), Viscous and Warden (29 / 33) are small; Nurse Harrow (0.040, 347 players) had the same gaps on
both halves. By phase (phase_mix.py --window 0.05) her ult share was 0.21 / 0.34 / 0.33 in the sim vs 0.15 / 0.36 /
0.45 real at 30 / 60 / 90% of the match, Leech Therapy over late (0.37 vs 0.26).

Replays (234 Nurse matches of the fight-length replays): Terrors deals 304 / 747 / 1117 / 1321 per cast at net worth
<10k / 10-20k / 20-30k / 30k+ (2.1 to 3.1 heroes, damage spanning 3.9 to 6.6 s; T3 casts 6.4 s of the 10 s channel,
taking 2 damage meanwhile); the first cast share per fight is flat over the match for all her abilities. In the audit
duels the channel was cut short more and more as the match goes on: the channel left when the duel ended (time cap,
target dead, Nurse dead or stunned) was 15% of it at 30% of the match and 35% at 90% (T3 channel 10 s, faster kills),
on top of every tick being weighed by P(the two still trade then).

Now (deadsim/heroes/nurse.py TERRORS_COMMIT): Terrors' ticks are booked at the channel start's fight weight
(Engine.book_at: feared targets flee but keep taking the DPS), and the channel left when the duel ends lands at the
last tick's damage, in full at the time cap and x TERRORS_OTHERS (0.5: the other heroes' share of a real cast, 0.40
in lane to 0.53 late) when the target died; none when Nurse died or is stunned (Engine.run calls the abilities'
on_fight_end). Real ability tiers for Nurse (fight.ORDER_HEROES) were tried too: Leech late better, early ult worse,
dropped.

Split-half (Nurse's corrections refit 3 rounds on one half, against the same refit on the old code, judged on the
other): phase mix 0.090 / 0.042 / 0.110 -> 0.067 / 0.041 / 0.086 and 0.143 / 0.101 / 0.078 -> 0.110 / 0.096 / 0.041
at 30 / 60 / 90%; whole-match held-out mix 0.022 -> 0.024 and 0.021 -> 0.021. Refit on the whole sample (Terrors
length_corr 2.55 -> 1.84, Leech 1.48 -> 1.42): audit 0.0187 -> 0.0184, Nurse 0.016 -> 0.013 (per source 0.040 ->
0.008). A stun that broke the channel leaves nothing to land at the end. sim_vs_win Nurse 27k + 37k: all 0.286 -> 0.302, within slot and tier 0.312 -> 0.332.

Left: Nurse's early ult is still over (0.22 vs 0.15 at 30%).

## Victor's revive (2026-10-27)

After the cover audit (#169) Victor's ult share was under at every phase and more so late, on both match-id halves
(phase_mix.py --window 0.05, real / sim: 1.45 / 1.78 / 2.12 at 30 / 60 / 90%; even 1.59 / 1.61 / 2.25, odd 1.30 /
1.97 / 2.01). In the replays (59 Victor matches) half his ult damage is the T1 bonus per bullet while it is on
cooldown, and real Victors shoot ~50% of their mid / late bullets with it on. Per bullet hit the sim's bonus matches
(its T1 damage per on-cooldown gun damage ~0.47 raw); the duels just started on cooldown too rarely.

scripts/mechanics/victor_revive.py (data/victor_revive.json, read by heroes/frank.py CARRY_COOLDOWN) had three faults:
- casts: it kept cooldown starts at the replay's one most common tick offset, so every cast after a game pause was
  dropped (273 of 342 revives kept; 25% of his T1 hits came >240 s after the last kept cast, impossible). Now
  fit_cast_timing.real_casts (per stretch of the replay): 96% of T1 hits fall inside a cooldown.
- phases: split by minutes (9 / 25), the sim reads net worth (10k / 27k); now his net worth at the fight start.
- fights: his aura's self-damage ticks out of combat counted as fights (~40% of the mid ones); now left out. And the
  rest of a fight he revives in counts as a fight of its own started on cooldown (3 s after the cast): real fights
  with a revive in them last ~25 s vs 6-9 s and go on a mean 9-11 s after it with half the fight's bullets, but a sim
  duel's blast mostly finishes its one foe, so nothing of that part was in the sim.
On cooldown at a fight's start (T3 145 s / T1 240 s): lane 0.11 / 0.11 -> 0.13 / 0.18, mid 0.30 / 0.54 -> 0.44 /
0.67, late 0.29 / 0.47 -> 0.51 / 0.72.

Split-half (data from one half's replays and Victor's corrections refit 3 rounds on that half of the sample, against
the same refit on the old data, judged on the other half): whole-match held-out mix 0.0220 -> 0.0210 and 0.0200 ->
0.0180, per source 0.0399 -> 0.0392 and 0.0272 -> 0.0256; phase mix 0.0545 / 0.0433 / 0.0495 -> 0.0469 / 0.0430 /
0.0458 and 0.0385 / 0.0227 / 0.0426 -> 0.0344 / 0.0281 / 0.0411 at 30 / 60 / 90%.

Kept without a refit (corrections as they were): ult by phase 1.45 / 1.78 / 2.12 -> 1.34 / 1.42 / 1.63 real / sim,
phase mix 0.0298 / 0.0414 / 0.0467 -> 0.0253 / 0.0325 / 0.0433, Victor whole-match mix 0.021 -> 0.020 (ult share
0.030 -> 0.036, real 0.058), audit 0.0184 -> 0.0185. sim_vs_win Victor 27k + 37k: all 0.238 -> 0.257, within slot
and tier 0.264 -> 0.276, damage items 0.145 -> 0.162, edges clear of noise 0.496 -> 0.523. A Victor refit on top
(3 / 5 rounds) runs Shocking Reanimation's length_corr from 3.49 to 8.9 / 10.0 (the KEEP_RANGE cap; landing 2.94),
puts the ult at 0.64 / 1.01 / 1.04 (over at 30%: natural lane revives x that correction) and lowers sim_vs_win
(within 0.257 / 0.251), so the levels stay.

Tried, not kept: a drawn third-party revive. Real Victors who start a fight with the ult ready revive in it in 3%
of lane fights, 21% mid and 27% late, a median ~14 s in (victor_revive.py prints it, json "in_fight"), mostly to
the fight's other enemies; a sim duel's lone foe gets him there in ~5%, late in the duel where the length weights
count the blast at ~0.1, which is why the blast's correction runs to the cap. Drawing those revives (blast booked
at the fight start's weight) brought the correction to 0.5-1.2, but the halves disagreed (held-out per source
0.0399 -> 0.0244 on one, 0.0272 -> 0.0397 on the other; 60% phase mix 0.0227 -> 0.0617): a few big blasts per
half sample. Left: the ult is still under (1.34 / 1.42 / 1.63); those third-party revives are the cause, and need a
version with less variance (an expected-value blast per fight) before a refit can follow.

## Soul Exchange swaps whole (2026-10-28)

Lady Geist was the next hero gap on the whole-match audit: Soul Exchange at 0.073 of her damage vs 0.139 real
(1.70x under), Essence Bomb and Malice over (0.235 / 0.190 vs 0.190 / 0.144), and under at every phase (ult real /
sim 3.05 / 1.96 / 1.71 at 30 / 60 / 90%, scripts/phase_mix.py). The audit sample has only 37 Geist players, so
validation/geist_sample.jsonl.gz adds 443 more Phantom+ matches with a Geist (match ids from aim_sample.jsonl.gz,
none in phantom_sample; fetch_validation.get + slim): ~240 more Geist players. Soul Exchange there: 0.137 real vs
0.074 sim, the same gap.

Cause (scripts/mechanics/swap_real.py on the 260 replays, 33 Geists, 144 casts): a real swap takes 0.52 of the
target's max health (median; target at 0.88, Geist at 0.25), 93% of casts hit a hero. The sim swap went through
Soul Exchange's fitted landing factor x length_corr (1.42 x 0.41 = 0.58, a level kept through #113's timing change
from fits on 37 players), so its target lost ~0.20 per swap. The swap is a health swap, not a hit that lands part
of the time: Mechanics.swap_full (on) books it whole on ghost.SWAP_LAND = 0.93 of casts (Accum draw), without the
factor; ability_corr_heroes.py leaves its row alone (UNSCALED).

Swap alone (no refit): Soul Exchange 0.088 -> 0.135 (2 seeds), right on both match-id halves of both samples
(phantom 0.116 / 0.151 vs real 0.121 / 0.155; Geist sample 0.116 / 0.111 vs 0.135 / 0.139); held-out per-source
distance 0.076 / 0.084 -> 0.050 / 0.048 and 0.108 / 0.097 -> 0.082 / 0.071, but the class mix worse (Essence Bomb,
Malice, Life Drain corrections had been fitted around the short swap: ability share too high, gun 0.26 vs 0.29).

Geist's other corrections refit (ability_corr_heroes fit, 3 rounds) on phantom + Geist samples: Essence Bomb 1.576
-> 0.942, Life Drain 1.763 -> 1.536, Malice 1.852 -> 1.228. Split-half on the Geist sample (fit one half, audit the
other, 2 seeds): per source 0.108 / 0.097 -> 0.035 / 0.026, mix 0.058 / 0.051 -> 0.022 / 0.015; the same refit
without swap_full lands about the same (0.029 / 0.027, mix 0.018 / 0.022, its Soul Exchange correction refit to
~0.58), so on the audit the two are even: swap_full is kept because it is what the replays show per cast, with one
free factor fewer. (On 18-player halves of the phantom sample alone the refits disagreed: why the earlier sweeps
left Geist.)

Results: Geist whole-match mix 0.035 -> 0.010, Soul Exchange 0.073 -> 0.145, Essence Bomb 0.235 -> 0.162, Malice
0.190 -> 0.146 (real 0.139 / 0.190 / 0.144); audit 0.0185 -> 0.0184. Phase mix (both samples, window 0.05) 0.135 /
0.128 / 0.129 -> 0.015 / 0.069 / 0.080, ult real / sim 2.37 / 1.69 / 1.55 -> 0.95 / 0.77 / 0.81 (now a little over
mid and late). sim_vs_win Lady Geist 27k + 37k: all 0.410 -> 0.398, within slot and tier 0.409 -> 0.395, damage
items 0.389 -> 0.415 (swap alone 0.416 within; the plain refit 0.396), within one hero's noise.

## Replay readers after game pauses (2026-10-28)

A pause moves the replay's tick -> game time offset (1-10 stretches per replay; the 259 cast replays: median 21 s of
pauses, 75th percentile 46 s). #172 found victor_revive.py dropped every cast after a pause; the other replay readers:

- `fight_patterns/replay_openers.py` kept only casts on the replay's most common offset: 21% of the casts in the 259
  cast replays dropped (half the replays lost over 18%), plus every cast whose cooldown starts after its duration
  (Calico's Ava, Ivy's Air Drop, Rem's Lil Helpers read ~0). Now `fit_cast_timing.real_casts`, and `--split` reads the
  cast_timing + fight_length extracts (259 matches; no Mo burrow rows). The 'replay' block of data/fight_patterns.json
  (what combo_check.py compares with) is rebuilt from them: cast shares ~25% higher for every hero. On the same 259
  replays the fix alone changes the replay order of Shiv, Wraith, Rem and Warden's ult setup; combo_check.py with the
  file's and the fixed variant: timing error, mix and ability log error the same to 0.001 for all four (under cast
  timing the holds decide when abilities go out, the order only breaks ties), so `order` / `ult_after` stay.
- `team/area_hits.py` and `team/ability_area_phase.py` put a fight's game time at one offset per match (the ticks
  past the game clock at its end), so fights before a pause read their net worth up to a pause's length early (median
  16 s). Now `fit_length.clock_offset` (deaths line the clock up per stretch; all 260 replays): area item phase bins
  move <= 0.05 (inside their 95% bands), ability phase curves <= 0.04. Audit 0.0184 -> 0.0186, sim_vs_win 27k all
  0.296 -> 0.296, within slot and tier 0.331 -> 0.331, damage items 0.184 -> 0.183: kept as the correct reading, no
  refit (nothing moved enough to need one).
- `nurse/nurse_replays.py` (report only, its leech extracts are not kept) has the same one-offset net worth; left.
- `fight_patterns/replay_imbues.py` and `mechanics/split_shot_replays.py` only compare damage ticks with each other
  (no game clock): not affected.

## Soul Exchange waits for a real swap gap (2026-10-28)

After the whole swap (#173) Soul Exchange matched the whole match (0.145 vs 0.139) but not the phases: on the Geist
sample (238 players) real ult share 0.142 / 0.134 / 0.145 at 30 / 60 / 90% (flat), sim 0.154 / 0.174 / 0.182 (real /
sim 0.92 / 0.77 / 0.80, scripts/phase_mix.py).

Replays (swap_real.py, now also printing the gap at each swap): a real swap takes the same ~0.48 of the target's max
health at every phase (0.49 / 0.47 / 0.48), 0.89-0.98 of casts hit. The sim's swap took 0.30 / 0.35 / 0.34, and it
swapped ~1.3x as often per damage Geist dealt (pair fights: real swaps per Geist damage in target max healths 0.32 /
0.36 mid / late, sim duels ~0.45 at every phase): two errors that cancel early and not later. Why: the sim swapped as
soon as Geist was SWAP_MIN_GAIN 0.3 below her target (gap at swap median 0.43, target 0.79), real Geists wait for a
bigger gap (median 0.61, quartiles 0.45 / 0.75; target 0.88, Geist 0.25; the halves agree within 0.03).

Mechanics.swap_gap (on): each fight's swap (Mechanics.execute_timing's plan, SoulExchange.draw_plan) waits for a gap
drawn from the real swaps' gaps (ghost.SWAP_GAPS, 20 quantiles; a draw independent of the hold's) instead of 0.3. The
sim's gaps at swap then match real (median 0.59, quartiles 0.47 / 0.74). Fewer duels reach their gap, so the hold
share was refit (execute_timing.py --se-only --write, new option: keeps Killing Blow's rows): 0.789 -> 0.992, at its
cap: the sim's cast by 20 s is 0.33 vs real 0.42 (the duels don't open a real gap as often as real fights with fresh
third parties do). Swap size per cast 0.37 / 0.40 / 0.47.

Tried first, dropped: Geist's area abilities on Mechanics.ability_area_phase (Essence Bomb 0.86 -> 1.20, Malice 0.89
-> 1.03 by net worth): late phase better, early much worse, held-out phase distance worse on both halves.

Split-half (phantom + Geist samples, 507 matches; Geist corrections refit 3 rounds on one match-id half, audit the
other; reference = main's model refit the same way):
| held-out | per-source | whole mix | phase mix 30 / 60 / 90% | ult real / sim 30 / 60 / 90% |
|---|---|---|---|---|
| odd, main | 0.0285 | 0.0160 | 0.011 / 0.078 / 0.084 | 0.95 / 0.74 / 0.78 |
| odd, swap_gap | 0.0223 | 0.0210 | 0.038 / 0.037 / 0.073 | 1.25 / 0.93 / 0.83 |
| even, main | 0.0258 | 0.0250 | 0.029 / 0.049 / 0.067 | 0.93 / 0.80 / 0.84 |
| even, swap_gap | 0.0234 | 0.0130 | 0.032 / 0.033 / 0.056 | 1.23 / 0.99 / 0.94 |

Per source and summed phase distance better on both halves; mid game now right, late closer, early now under (the
early duels rarely open a 0.6 gap). Whole-sample refit moved Geist's corrections by < 0.003.

Results: full audit (phantom sample, all heroes) 0.0184 -> 0.0184; Geist there (37 players) 0.015 -> 0.023, Soul
Exchange 0.145 -> 0.121 (real 0.139). sim_vs_win Lady Geist 27k + 37k: all 0.405 -> 0.380, within slot and tier 0.402
-> 0.380, edges clear of noise 0.604 -> 0.641 (one hero, 259 pairs). Left: early swaps (0.8x real).

## Viscous: Express Shot on the alt fire (2026-10-28)

Viscous was the hero furthest from real damage on the whole-match audit after #177: mix 0.068 (29 players), 0.077 on
validation/viscous_sample.jsonl.gz, 410 Phantom+ matches with a Viscous (221 players; match ids from aim_sample.jsonl.gz not in
phantom_sample, fetch_validation.get + slim, as the Geist sample). Express Shot read 2.7x under (0.069 of his damage
real vs 0.026 sim), Spirit Snatch 1.7x, Melee Charge 1.5x, his abilities a little over.

Cause (scripts/mechanics/viscous_alt_fire.py, 22 Viscous players in the fight_length replays):
- Viscous has an alt fire (citadel_weapon_viscous_set_2: one 42-damage slow goo shot per 1.26 s) beside his
  10.34-damage primary. Players holding Express Shot put a median 45% of their gun damage in it (4% without the item),
  and its proc events sit at 1.3x an alt-fire hit (median 113 vs alt 88, primary 26): the proc rides the alt shot,
  whose bonus is the item's ProcBaseAttackDamagePercentAltFire. Real damage per proc ~160 from the second fifth on;
  the sim fired it as two primary bullets with +125%, ~50.
- Spirit Snatch procs on 0.98 of landed Puddle Punch casts (286 / 292; 83% of the procs right after a Punch; Melee
  Charge 99 / 124). The sim procced on-melee items on an ability melee hit in its landing factor's share
  (min(1, landing)): Punch's landing x length_corr is 0.51, but it stands for a real hit about half the sim's full one
  (real median ~125 vs ~280 before the factor), not for half the hits landing.

Fix: items_fx.EXPRESS_ALT (Viscous): the proc shot's damage is the alt weapon's bullet over the primary's (raw
items.json) with the alt-fire bonus; items_fx.FULL_MELEE_PROC (Puddle Punch) procs on-melee items in full. Sim
landed damage per proc 111 / 150 / 167 at 0-40 / 40-70 / 70-100% of the match (real ~160 throughout). No refit:
ability_corr_heroes --split on the phantom + Viscous sample (250 players) was worse on one half's mix, kept none.

Results (Viscous, phantom + Viscous sample, 250 players): mix 0.076 -> 0.038; per-source distance by match-id half
0.070 -> 0.048 / 0.083 -> 0.056 (mix 0.074 -> 0.034 / 0.077 -> 0.041); holders Express Shot real/sim 2.66 -> 1.03,
Spirit Snatch 1.66 -> 1.45, Melee Charge 1.55 -> 1.24. Full audit 0.0184 -> 0.0185 (Viscous there 0.068 -> 0.027).
sim_vs_win Viscous 27k + 37k: all 0.448 -> 0.453, within slot and tier 0.438 -> 0.444, damage items 0.408 -> 0.434.
Left: his abilities still a little over (Splatter 0.31 vs 0.28), and the alt fire's own shots (non-proc) are not
modelled: holders' gun is one primary weapon in the sim. Shiv and Yamato also have alt weapons and read Express Shot
1.35x / ~1.2x under: the same check may apply.

## Shiv and Yamato: Express Shot on the alt fire (2026-10-28)

Follow-up of the Viscous check: Shiv and Yamato also have a secondary weapon (raw heroes.json items.weapon_secondary)
and Express Shot read 1.33x (Shiv, 125 holders) and 1.40x (Yamato, 47) under in the holder table.

Cause (scripts/mechanics/express_alt_fire.py, fight_length replays: 88 Shiv and 85 Yamato players):
- Both heroes' alt fire is most of a holder's gun damage: Shiv 0.85 with Express Shot (0.38 without), Yamato 0.84
  (0.78 without). Shiv's alt (citadel_weapon_shiv_alt) is a 12 x 4.53 blast per 1.26 s beside his 6 x 4.8 primary;
  Yamato's (citadel_weapon_yamato_alt) one 50-damage shot per 1.05 s beside her 5 x 5.31 primary. Real Express Shot
  runs ~250 per proc from mid game on both (Shiv 245 / 240 / 284 by fifth 3-5, Yamato 250 / 250 / 246); the sim fired
  it as two primary shots with +125%.

Fix: items_fx.EXPRESS_ALT adds both heroes. alt_bullet_ratio is now the alt shot over the primary shot (bullet damage x
bullets: Shiv 1.89, Yamato 1.88, Viscous unchanged 4.06), spread over the primary's pellets, with the item's alt-fire
bonus (+40%) in place of +125%.

Results (phantom sample): holders' Express Shot real/sim Shiv 1.33 -> 1.04, Yamato 1.40 -> 1.05; per-source distance
by match-id half Shiv 0.028 -> 0.019 / 0.032 -> 0.025, Yamato 0.025 -> 0.020 / 0.031 -> 0.026. ability_corr_heroes
--split: Shiv kept (held-out sources 0.019 -> 0.013 / 0.025 -> 0.020; Serrated Knives corr 1.67 -> 1.73), Yamato not
(one half 0.020 -> 0.035). Full audit 0.0185 -> 0.0180 (Shiv 0.026 -> 0.010, Yamato 0.024 -> 0.026: her abilities
read a little over now that items are right). sim_vs_win Shiv + Yamato 27k + 37k: all 0.300 -> 0.295, within slot and
tier 0.325 -> 0.322, damage items up (Shiv 0.229 -> 0.249, Yamato 0.165 -> 0.176); the dip is Shiv's gun items
(Extended / Titanic Magazine) gaining a little less beside a bigger Express Shot, about noise for two heroes.

## Sinclair's copied ultimates (2026-10-28)

After #180 Sinclair had the widest per-source gap of any hero (half the summed share gaps 0.10; class mix only 0.01):
Audience Participation's copies 0.28-0.30 of her damage vs real 0.18-0.20, Vexing Bolt and Spectral Assistant
1.15x / 1.3x under. Her phantom_sample has 55 players, so `validation/sinclair_sample.jsonl.gz` adds 370 Phantom+
matches with a Sinclair (aim_sample ids not in phantom_sample, fetch_validation.get + slim): 0.103 on 368 players.

Where the copy damage comes from (`scripts/mechanics/copy_ult.py`, real damage matrix: a copy is booked under the
copied hero's class): real Sinclairs copy most enemy ultimates (0.5-0.9 of matches facing them) but get most of
their copy damage from area ultimates: Lurking Terrors 0.043 of all her damage, Abstract Landscape 0.031, Storm Cloud
0.018 (40 players facing Seven: ~7,000 a match, 18% of her damage), Rule Ratannia 0.013, Close The Deal 0.012. The
sim's copies all took Audience Participation's one factor (0.60 x length_corr 4.8), so ultimates built around their
owner's kit came out 3-7x their real share (Combo, Nox Nostra, Seismic Impact, Feed The Birds, Guided Owl, Paradoxical
Swap, Bullet Dance) and Storm Cloud ~0.4x (copied late in the duel; its cast needs the target above 20% health).

- Mechanics.copy_ult (opt-in, off): the copy's factor x a per-ultimate factor (data/copy_ult.json, fitted between
  Audience Participation refits, normalised to keep the copy total). Split-half on the 426-match Sinclair sample (fit
  on one half's match ids, audit the other), against the plain refit on the same half: copy split by ultimate
  0.37 -> 0.19 / 0.20 (plain refit 0.37 / 0.36), per-source 0.0275 -> 0.0236 / 0.0369 -> 0.0440. sim_vs_win for
  Sinclair (27k + 37k): within slot and tier 0.381 (main) / 0.380 (refit) / 0.366 (copy_ult), all items 0.360 /
  0.358 / 0.349. Left off for that drop.
- Kept: Sinclair's ability corrections refit on the Sinclair sample (ability_corr_heroes.py --split: held-out
  per-source 0.085 -> 0.027 and 0.118 -> 0.037, mix +0.001): Vexing Bolt 1.135 -> 1.307, Spectral Assistant 1.661 ->
  2.198, Audience Participation 4.562 -> 2.462, Rabbit Hex 2.461 -> 2.372. Sinclair 0.103 -> 0.011 per-source, mix
  0.011 -> 0.008 (423 players).
- Storm Cloud's opening lightning strike now books under the ability's own name (a copy was booked as "Storm Cloud").

## Pain Battery carried into fights (2026-10-28, opt-in)

Re-ranking after #181 (half the summed |real - sim| share over every source, whole-match audit): Dynamo's 0.044 mix
on 53 players was the sample: `validation/dynamo_sample.jsonl.gz` (450 Phantom+ matches with a Dynamo, aim_sample ids
not in phantom_sample, fetch_validation.get + slim) reads 0.029 mix / 0.022 per-source on 248 players. Victor was the
widest real gap: per-source 0.053 on 129 players, 0.060 on 511 (phantom_sample's Victors + `validation/victor_sample.jsonl.gz`,
400 more matches): Aura of Suffering over (0.34 of his damage vs real 0.29), Pain Battery under (0.25 vs 0.28),
Shocking Reanimation under (0.035 vs 0.063, the known revive gap, see "Victor's revive").

Cause: Pain Battery charges from any damage Victor takes and keeps it between fights. Real Victors land its first
bolt by 1 / 3 / 6 s of a pair fight in 0.16 / 0.39 / 0.58 of mid-game fights (`scripts/mechanics/battery_timing.py`
on the fight-length replays: 3,048 fights, data/battery_timing.json per phase); the sim's duels start empty and fill
it from the duel's own damage (opener_timing.py: used by 1 / 3 / 6 s 0.01 / 0.05 / 0.27, mean first hit 8.3 s vs
real 5.0). Its length_corr (1.64) and the aura's had been fitted around the late bolt.

- frank.BATTERY_TIMING (off): with Mechanics.execute_timing, each fight with an rng or a fight phase draws the first
  bolt's time per phase and fires it then whatever the duel's charge; later bolts need a battery filled in the duel.
  First bolt 0.16 / 0.36 / 0.53 by 1 / 3 / 6 s, mean 5.2 s (real 5.0). Off, nothing is drawn (Pain Battery's
  `plans` is False, mechanics.execute_plans skips it), so the audit is identical to before.
- Refit (ability_corr_heroes.py --split on the 536-match Victor sample, `--skip ability_frank_revive`: the ult's gap
  is the revive, and refitting it hurt sim_vs_win before): Pain Battery 1.641 -> 1.024, Aura 1.045 -> 0.803.
  Held-out per-source against the same refit with the old timing: 0.039 -> 0.032 and 0.031 -> 0.018, mix 0.042 ->
  0.037 and 0.023 -> 0.022; whole sample per-source 0.060 -> 0.024 (Pain Battery 0.276 vs real 0.277, aura 0.290 vs
  0.292), mix 0.018 -> 0.028 (abilities 0.61 vs 0.63: the old mix matched with the aura over making up the ult).
- Not kept: sim_vs_win for Victor (27k + 37k) within slot and tier 0.298 -> 0.287, all items 0.300 -> 0.290 with that
  refit; 0.288 with the timing alone or with a Pain-Battery-only refit (which also failed split-half), 0.270 with the
  ult refit too. Damage items with negative real edges on Victor gain (Decay, Mystic Shot, Arctic Blast, Disarming Hex)
  and Superior Cooldown loses (cooldown no longer speeds the first bolt).
- `ability_corr_heroes.py --skip CLASS` leaves an ability's row alone; `analysis/scripts/sim_vs_win.py --heroes X`
  for one or two heroes no longer crashes at the per-item table (and writes --out first).

### Post-hotfix re-check (2026-11-07, still opt-in)

- Replays: 101 post-hotfix Phantom+ matches with a Victor (2026-11-05..07, ids 132.7-132.8M, fetch_fights.py SQL;
  raw files and the 600-match metadata sample in the project folder analysis/work/victor_battery/). The carried
  charge is still there: first bolt by 1 / 3 / 6 s in 0.13 / 0.30 / 0.51 of lane fights, 0.15 / 0.39 / 0.62 mid,
  0.16 / 0.40 / 0.61 late (4,720 fights; pre-hotfix 0.15 / 0.39 / 0.57 mid). data/battery_timing.json is now this set
  (`battery_timing.py --raw DIR --sample PATH`).
- Cooldown reduction: the game scales the generation by (1 + cdr), and real late fights agree: Victors with cooldown
  items (mean cdr 0.21) land the first bolt by 3 / 6 s in 0.42 / 0.64 of fights, without 0.39 / 0.60 (pre- and
  post-hotfix replays pooled; time-scaled curve 0.44 / 0.65). Each phase's row now carries ALL its real Victors' mean cdr
  (lane 0, mid 0.005, late 0.12) and the drawn time is scaled by (1 + that) / (1 + the build's cdr).
- Refit (ability_corr_heroes.py --split on the 600 post-hotfix matches, `--skip ability_frank_revive`): Pain Battery
  1.649 -> 0.914, Aura 0.893 -> 0.740. Held-out per-source against the same refit with the timing off: 0.0269 ->
  0.0193 and 0.0308 -> 0.0283; mix 0.0280 -> 0.0280 and 0.0320 -> 0.0310. The off refit alone fails split-half (mix).
- Still not kept: Victor's sim_vs_win (27k + 37k, post-hotfix pools and edges) within slot and tier 0.418 -> 0.400
  (0.392 without the cooldown term, 0.404 / 0.415 with the timing and no refit); raw day-half edges
  (`sim_vs_win_raw.py`) -0.014 / -0.024 / +0.005 / +0.005. The lower Pain Battery level takes value from what made the
  duel's battery fill (survival items: Grit, Weapon / Spirit Shielding; cooldown items) and Tankbuster and Rebuttal
  gain, against their real edges.
- `sim_vs_win_raw.py` no longer divides by zero when one hero is checked (the empty hero half reads 0).

## Viscous: procs per hit (2026-10-28)

Viscous was again the widest per-source gap with a real sample after #182 (Victor, Warden and Sinclair handled; Lady
Geist 0.016 and Dynamo fine on their samples): per-source distance 0.052, mix 0.039 on validation/viscous_sample.jsonl.gz
(221 players). Holders read Mystic Burst 1.49x, Spirit Snatch 1.47x and Tankbuster 1.17x under; Splatter and Goo Ball
a little over in share.

Replays (scripts/mechanics/viscous_procs.py; 93 Viscous in the fight_length replays plus 71 fetched from the Viscous
sample into analysis/work/viscous_replays, scripts/fight_length/fetch_fights.py --ids):
- Hits on extra heroes are not it: Viscous' item damage off the main target is the pooled level (Tankbuster 1.25 of
  main vs 1.20 pooled), and a release's charge matches (real mean 0.75 since the last one on the victim, sim 0.79;
  release sizes Tankbuster 124 vs 126, Mystic Burst 29 vs 30).
- Splatter: its landing x length_corr is 1.33, which the sim books as bigger hits. Real hits that set off Tankbuster
  deal a median 239 (sim 325), Mystic Burst 117 (sim 198); Tankbuster per Splatter damage real 0.44, sim 0.25. Every
  real hit releases its own charge (Splatter's cooldown is past the 14 s charge-up), so the factor stands for more hits.
- Goo Ball: a cast reaches 1.48 heroes and hits each 1.47 times (555 once, 206 twice, 54 / 18 / 6 three to five
  times; re-hits a median 2.1 s apart). The sim hit the target twice, 2.5 s apart, every cast: Mystic Burst per Goo
  Ball damage sim 0.091 vs real 0.025, Tankbuster 0.33 vs 0.20 (27% / 33% of the sim's releases, real 8% / 11%).
- Puddle Punch: the sim cast its second charge 1.7 s after the first (recast timing skips charged abilities), inside
  Spirit Snatch's 6 s cooldown: 54% of sim Punches met Snatch on cooldown, 24% of real ones (real landed Punches 6 s+
  after the last proc Snatch 1.10 times, under 6 s 0.20). Real gaps past 30% of the match: 22% under 6 s.
- 12% of real Mystic Burst comes from Express Shot and Puddle Punch hits, which the sim doesn't count (left).

Fix:
- items_fx.LANDING_PROCS (Splatter): Mystic Burst / Tankbuster charge released by its hit x its landing when above 1.
- viscous.REAL_HITS: Goo Ball hits once and again with the replays' chances (REHIT_P 0.34 / 0.27 / 0.31 / 0.25, mean
  1.47), REAL_REHIT 2.1 s apart; he leaves the ball when he did before. Its length_corr refit alone (ability_corr_heroes
  --skip Splatter --skip Puddle Punch, 3 rounds on the Viscous sample) keeps its damage level: 2.38 -> 2.905.
- Mechanics.charge_gaps (opt-in, OFF): a charged ability with a data/charge_gaps.json row (scripts/mechanics/
  charge_gaps.py; Puddle Punch) waits a real gap from one cast to the next. Snatch per landed sim Punch 0.46 -> 0.88
  (real 0.88), but the sim then lands fewer Punches (Punch 1.27x -> 1.91x under), and the Punch refit that needs made
  the held-out mix worse on one half (0.024 -> 0.038), so not kept.

Split-half (match-id halves of the Viscous sample, ability_corr_heroes --split, current rows vs the same rows with the
change), held-out per-source / mix: main 0.056 / 0.044 and 0.052 / 0.035; Splatter procs 0.054 / 0.033 and 0.041 /
0.023; + Goo Ball hits 0.053 / 0.024 and 0.038 / 0.019. Refits on top were better per source but worse on one half's
mix every time (kept none; a Goo Ball-only refit: per source 0.049 / 0.038, mix 0.030 / 0.018). With charge gaps too: 0.076 / 0.013 and 0.063 / 0.031 before a refit.

Kept the two fixes and the Goo Ball level: without it Goo Ball read 1.22x under per gun, and the 29 Viscous of
phantom_sample (an independent third sample, real Goo Ball share 0.107) read per-source 0.056 -> 0.063.

Results: Viscous sample per-source 0.052 -> 0.039, mix 0.039 -> 0.023 (0.043 / 0.018 before the Goo Ball refit);
phantom_sample's Viscous 0.056 -> 0.055, mix 0.027 -> 0.019; holders Tankbuster 1.17 -> 0.99, Mystic Burst 1.49 -> 1.28.
Left: Spirit Snatch 1.48 under (needs the Punch count, above). sim_vs_win Viscous 27k + 37k: within slot and tier
0.443 -> 0.443, all 0.451 -> 0.451. Other heroes unchanged (LANDING_PROCS and the Goo Ball draw are Viscous only).

## Mo & Krill and Graves by game phase (2026-10-28)

After the Viscous fixes, Mo & Krill (176 players) and Graves (151) had the widest per-source gaps left on the
whole-match audit (0.032 each). Bigger samples: Phantom+ matches with each hero from aim_sample.jsonl.gz not in
phantom_sample (fetch_validation.get + slim), 1,174 with Mo & Krill and 953 with Graves; kept in the project folder
(analysis/work/hero_samples/mokrill_sample.jsonl.gz, graves_sample.jsonl.gz), not in the repo. By phase
(scripts/phase_mix.py per source): Burrow over at 30% of the match (0.159 vs 0.135) and under at 60 / 90%; Graves'
Grasping Hands over at 30% (0.118 vs 0.077), Jar of Dead over and the gun under at 90%.

Replay states (scripts/fight_patterns/fetch_states.py: Burrow's m_bInGround and Jar of Dead's m_iRemainingCharges as
change rows, plus cast times, for the 90 Mo & Krill and 73 Graves fight_length replays; analysis/work/krill_graves):
- Mo & Krill (scripts/mechanics/krill_burrow.py, 2,577 fights): the sim opened every fight with Mo popping out of
  Burrow on the target (deadsim.patterns prefight). Real Mos are underground at a fight's start in 6% of fights in the
  first 15% of the match, 14% to 30%, then 22 / 25 / 32 / 30 / 29%. Otherwise their first Burrow comes out a median
  7-13 s in, in 23-64% of those fights.
- Graves (scripts/mechanics/graves_jars.py, 1,883 fights): a duel collects no deaths, so the sim opened every fight
  with 2 stored jars and threw both. Real Graves hold 1.3 jars at the start of lane fights, ~1.9 later, but throw
  0 / 1 / 2 / 3+ in 41 / 45 / 12 / 3% of fights before 30% of the match and ~28 / 49 / 17 / 6% after; Grasping Hands is
  cast in 46% of lane fights vs 72-76% later (0.70x / 1.17x / 1.11x the match's share).

Fix:
- Mechanics.burrow_prefight (on): with cast_timing, Mo opens burrowed in the real share at his net worth
  (data/burrow_prefight.json, `krill_burrow.py --write`: the bins at Mo's median net worth in phantom_sample, linear in
  ln net worth); otherwise Burrow's first cast waits a hold from the non-negative part of its real hold (the negative
  part is the burrowed starts). Mo & Krill's corrections refit (ability_corr_heroes --split, Mo & Krill sample):
  Scorn 0.867 -> 0.771, Burrow 0.526 -> 1.212, Sand Blast 0.407 -> 0.375, Combo 0.494 -> 0.527.
- Mechanics.graves_phase (opt-in, OFF): jars at the start drawn from the real throw shares at his net worth
  (necro.JarOfDead), Grasping Hands' hold cast share x its phase mult (as ult_phase; data/graves_phase.json,
  `graves_jars.py --write`). Graves keeps a plain refit: Jar of Dead 2.206 -> 1.697, Grasping Hands 1.927 -> 1.460,
  Borrowed Decree 4.132 -> 4.216.
- ability_corr_heroes.py maps a landing row without a "class" field to the ability by name (Graves' rows have none,
  so his corrections were never refit before).

Split-half (match-id halves of each hero's sample; held-out per-source / mix, each against the same refit without
the change):
- Mo & Krill: plain refit 0.024 / 0.011 and 0.026 / 0.020; with burrow_prefight 0.018 / 0.012 and 0.025 / 0.023
  (main 0.037 / 0.019 and 0.038 / 0.017). Per-source better both halves; Burrow by phase 0.150 / 0.172 / 0.154 vs real
  0.136 / 0.173 / 0.161 (plain refit 0.177 / 0.166 / 0.148), Scorn at 30% 0.267 vs 0.279 (0.259). Kept.
- Graves: graves_phase alone beat main (0.054 / 0.036 -> 0.046 / 0.013 and 0.056 / 0.028 -> 0.051 / 0.027), but after a
  refit it lost to the plain refit on both halves (0.023 / 0.017 vs 0.019 / 0.016, 0.027 / 0.027 vs 0.025 / 0.024).
  Not kept. Its jar damage still grows faster with the phase than real (Jar per gun 1.04 / 1.26 / 1.23 real at 30 / 60
  / 90%; sim 1.09 / 1.36 / 2.05 before, about the same shape with it), so the late gap is the size of a throw
  (real 160 -> ~450 hero damage per throw), not the count.

Results (phantom_sample, all heroes): mix 0.0179 -> 0.0174; Mo & Krill per-source 0.032 -> 0.014, mix 0.017 -> 0.013;
Graves mix 0.035 -> 0.010, per-source 0.032 -> 0.032. sim_vs_win (27k + 37k): Mo & Krill all 0.355 -> 0.364, within
slot and tier 0.347 -> 0.349; Graves all 0.469 -> 0.467, within 0.480 -> 0.479. Left: Graves' late Jar of Dead per
throw; Mo & Krill's Torment Pulse over and Tankbuster under at 60%.

## Graves' Jar of Dead by phase (2026-10-28, opt-in)

Follow-up of the section above: by phase (Graves sample, real window +- 0.15 vs the audit's duels at one fraction)
Jar of Dead is 0.212 / 0.188 / 0.227 of Graves' damage at 30 / 60 / 90% of the match vs real 0.236 / 0.212 / 0.199.
The size of a throw is not the cause (scripts/mechanics/graves_jar_hits.py, the 73 Graves replays in phantom_sample):
- Real damage per Deadhead hit on a hero is the formula Damage + 0.25 x spirit power at the throw's build: 1.03 / 1.02
  / 0.94-1.00 of it in lane / mid / late (resist and amps cancel). The sim's applied hit over the same formula is 0.68 /
  0.69 / 0.61 (landing x corr in it), the same slope.
- Real hero hits per throw are flat over the match by Jar tier: ~4 below T3 (4.1 / 3.9 / 4.4), ~7 at T3 (7.0 / 7.4),
  so damage per throw grows only with spirit power (85 -> 163 below T3, 245 -> 295 at T3). Real hits decay after the
  throw (1.5 / 1.1 / 0.7 / 0.5 / 0.3 per 2 s below T3) and run to 14 s at T3.
- Sim throws per duel are flat (1.4-1.5) and its in-full damage per throw grows like real (229 -> 308 below T3, 408 ->
  489 at T3, real 118 -> 163, 245 -> 295).
- With each player's real Jar tier the late over is mostly late Graves without Jar T3 (sim 0.211 vs real 0.153; T3
  0.231 vs 0.214; 60%: 0.187 / 0.257 vs 0.181 / 0.253). Those players also throw fewer jars in real fights (0.50 vs
  0.72 at T3). The sim's default ability order has Jar T3 at 5% of Graves at 60% of the match vs real 39% (70% vs 72%
  at 90%), which is why the sim is under at 60% on the audit.

One per-throw difference: Deadhead hits are weighted by the fight still going at each hit, so the sim's expected hits
per throw grow 1.31x from lane to late below T3 (longer late fights) while real stay flat. necro.SKULLS_OUTLAST
(opt-in, env GRAVES_SKULLS_OUTLAST=1) books them at the throw's fight weight (Engine.book_at), as skulls chase a
target that disengages. It lifts Jar of Dead's level (refit corr 1.697 -> ~1.11) but not its phase shape (the second
jar at 13 s still gains from longer fights), and after a Graves refit it lost split-half on both halves
(ability_corr_heroes --split, held-out per-source / mix: 0.0185 / 0.0160 -> 0.0186 / 0.0170 and 0.0251 / 0.0240 ->
0.0255 / 0.0260 against the same refit without it). Not kept; no model change. Left: the late jar share is a
build / play difference (Graves who skip Jar T3 throw less), not per-throw scaling.

### Graves on the median order (2026-10-28)

Follow-up of the Jar of Dead phase survey above: the popular order maxes Grasping Hands first and keeps Jar of Dead at
tier 2 until 26k souls; the median order (151 players) has Jar at tier 3 by 18k. Graves joins `ORDER_HEROES` (the audit
then gives his players their real tiers). Judged as for Ivy/Paige on the Graves sample (953 matches): ability
corrections refit 3 rounds on one match-id half, 8 draws on the other, against the same refit on main's code.

| held-out half | mix, main code -> median order | per-source |
| --- | --- | --- |
| 1 | 0.0138 -> 0.0125 | 0.0174 -> 0.0160 |
| 0 | 0.0260 -> 0.0243 | 0.0257 -> 0.0242 |

Kept. Refit on the whole sample: Jar of Dead 1.697 -> 1.604, Grasping Hands 1.460 -> 1.541, Borrowed Decree 4.216 ->
3.962; in-sample mix (4 draws) 0.0140 -> 0.0145 (main was fitted on this sample). sim_vs_win Graves 27k+37k flat (all
items 0.465 -> 0.464, within slot and tier 0.478 -> 0.478).

### Drifter: Stalker's Mark bleeds current health (2026-10-28)

The audit's largest gap after #188 with a real sample was Drifter (0.035, 186 players; Warden 0.064 and Dynamo 0.044
fall to 0.03 on their own hero samples, 158 and 248 players). By phase the sim's gun share fell late (0.25 / 0.22 /
0.20 at 30 / 60 / 90% vs real 0.25 / 0.25 / 0.26) because Stalker's Mark grew against the gun (sim 0.11 -> 0.17,
real 0.13 -> 0.13). Replays (fight_length raw, 82 matches, 1983 bleeds): each tick is ~1.05% of the health the target
had before it at every health level in the first 6 min (0.9-1.0 of max health: 1.00% of max; 0.4-0.5: 0.47%), and
1 bleed in 2000 ends on a kill. So the bleed is DotHealthPercent of CURRENT health, nonlethal; the sim used max
health. drifter.MARK_CURRENT (on) via Engine.dot(cur_health=True), which ticks from Fighter.item_hp (third parties'
damage included, as Decay). Real bleeds also end early more often later (23% of bleeds lane, ~45% after 15 min,
not by the teleport or a kill); left to the landing factor.

Split-half (ability corrections refit 3 rounds on one match-id half, 6 draws on the other, against the same refit on
main's code): held-out per-source 0.0239 -> 0.0232 / 0.0230 -> 0.0221, mix 0.0200 -> 0.0198 / 0.0228 -> 0.0225.
Kept. Drifter's corrections were stale (a plain refit alone takes him 0.035 -> 0.018). Melee rate refit
(melee_audit_fit.py --split) 0.0948 -> 0.080, held-out mix 0.015 -> 0.007 / 0.020 -> 0.012. Final corrections: Rend
1.761 -> 1.468, Stalker's Mark 1.628 -> 2.137, Bloodscent 1.07 -> 1.147. Drifter mix 0.035 -> 0.01, whole audit
0.0176 -> 0.0168. sim_vs_win Drifter 27k+37k: all items 0.321 -> 0.330, within slot and tier 0.313 -> 0.325, edges
clear of noise 0.449 -> 0.471.

### Nurse's ult casts per fight by net worth (2026-10-28)

The whole-match audit has Nurse Harrow close (0.013, 347 players), but by phase (scripts/phase_mix.py, window 0.05) she
was the furthest well-sampled hero: Lurking Terrors 0.222 of her damage at 30% of the match vs real 0.147, 0.402 vs
0.447 at 90%, Leech Therapy 0.323 vs 0.262 late. Replays (fight_length raw + cast_timing raw, pair fights): damage per
Terrors cast follows real by phase (sim / real 1.25-1.4 at every net worth bin, the level the corrections absorb), and
Leech casts per fight are a flat 1.55x real. The ult's casts per fight are not: real Nurses cast it in 16% of their
pair fights with the ult unlocked below 8k souls and 25-28% later; the audit's duels (first cast weighted by
Engine.length_w at the cast) 29-30% and 32-36%. ult_phase's match-fraction bins put the lane in one 0.87 point (the
early bin runs to 45% of the match, where Nurse is already at 1.26x); its points by net worth instead (an
ult_phase.py variant, all heroes) moved her lane ult only 0.222 -> 0.204, phase distance 0.0522 -> 0.0516: not kept.

scripts/cast_timing/ult_rate_match.py rewrites one hero's ult_phase points from the sim's own response: per net worth
bin new mult = old x real / sim rate, scaled to keep the sim-duel weighted mean, two rounds (sim / real then a flat
1.34-1.36 in every bin). The row carries "matched" and ult_phase.py fit --write keeps it. Nurse: 0.64 at 5.6k souls,
1.0 at 10-12k, 1.13-1.19 from 16k. Lurking Terrors corr refit 1.844 -> 1.723 (Leech 1.419 -> 1.416).

Split-half (match id halves: real rows and the audit sample of one half for the match + 3 corr rounds, 4 draws on the
other, against the same corr refit on main): held-out phase distance (mean of 30 / 60 / 90%) 0.0615 -> 0.0503 and
0.0793 -> 0.0650 (30% 0.066 -> 0.028 / 0.102 -> 0.058; 60% a bit worse both ways, 0.033 -> 0.049 / 0.082 -> 0.091),
per-source whole-match 0.0257 -> 0.0259 / 0.0359 -> 0.0359, mix 0.0348 -> 0.0345 / 0.0200 -> 0.0217. Kept on the
phase-matched halves (as melee_phase and ability_area_phase). Full sample: Nurse ult 0.166 / 0.381 / 0.418 at
30 / 60 / 90% (real 0.147 / 0.362 / 0.447); pooled phase distance 0.0522 / 0.0389 / 0.0508 -> 0.0495 / 0.0389 / 0.0507;
whole audit 0.0168 flat (Nurse 0.013 -> 0.014). sim_vs_win Nurse 27k + 37k (Pearson): within slot and tier 0.380 ->
0.389, clear of noise 0.465 -> 0.469, damage items 0.424 -> 0.425, all items 0.373 -> 0.367 (Spearman a bit lower).
Left: Leech Therapy still over late (0.318 vs 0.262), Nurse's weapon/spirit items under at 60-90% (Quicksilver Reload
2.1x under).

### Dynamo: real ability tiers and ult casts per fight (2026-10-28)

After #192/#193 the whole-match audit is diffuse (0.0168, nothing above 0.06; Warden n33 and Dynamo n53 on top). By
phase (phase_mix.py, window 0.05) the furthest hero on a real sample was Dynamo: on his own sample (248 players)
Singularity was 0.132 of his damage at 30% of the match vs real 0.078, 0.218 vs 0.274 at 90%, phase distance
0.061 / 0.043 / 0.068. Singularity's extra heroes hit are flat over the game (ability_area_phase.py --all: rel 0.92
-> 1.13 of pooled, n127), so not team fights. Replays (fight_length + cast_timing raw plus 40 more Dynamo replays,
/mnt/project-files/analysis/work/dynamo_replays): per-tick damage on the main target equals the nominal
(75 + 0.28 x spirit power) x 0.25 s until ~20k souls, then grows past it (27k: 42 vs 26; 35k: 60 vs 28): the tier 3
6% max health per second. Real Dynamos have Singularity at tier 3 in 45% of player-matches at 20-27k souls, 64% at
27-35k (sample ability events); the popular order (and the median one) has nobody at tier 3 before 35k. And real
Dynamos cast it less early: in 16% of their pair fights with the ult unlocked below 8k souls, 13% at 6-8k, 24-28% at
11-27k, 33% past 27k; the audit's duels 30-35%, 38-42% late.

Fix: Dynamo joins `ORDER_HEROES` (the audit gives his players their real tiers; the searches follow his median order)
and his ult_phase row is matched to real casts per fight (ult_rate_match.py --rows with 2305 real rows from 76 matches,
scripts/cast_timing/hero_ult_rows.py: 0.79 at 4.6k souls, 0.46 at 6.6k, 0.81-1.31 at 10-17k, 1.0 at 23k, 1.29 at
33k), then Kinetic Pulse / Singularity corrections refit 3 rounds on the Dynamo sample (1.063 -> 1.178, 1.326 ->
1.118).

Split-half (Dynamo sample match-id halves: real rows and audit sample of one half for the match + 3 corr rounds, 4
draws and the phase survey on the other, against the same corr refit on main):

| held-out half | per-source | mix | phase distance (mean 30/60/90%) |
| --- | --- | --- | --- |
| 1 | 0.0380 -> 0.0363 | 0.0447 -> 0.0380 | 0.0607 -> 0.0512 |
| 0 | 0.0235 -> 0.0225 | 0.0298 -> 0.0272 | 0.0563 -> 0.0353 |

The order alone (no ult match) was better on mix and phase both halves but per-source worse on half 0
(0.0235 -> 0.0281). Kept with both. Full Dynamo sample: Singularity 0.090 / 0.147 / 0.249 at 30 / 60 / 90% (real
0.078 / 0.135 / 0.274), phase distance 0.061 / 0.043 / 0.068 -> 0.033 / 0.054 / 0.058 (60% a bit worse: spirit items
0.023 vs 0.034). Phantom audit Dynamo 0.043 -> 0.030, whole audit 0.0168 -> 0.0166. sim_vs_win Dynamo 27k + 37k
(Pearson): within slot and tier 0.229 -> 0.229, all items 0.167 -> 0.164, damage items 0.171 -> 0.164, clear of
noise 0.262 -> 0.256.

### Ult casts per fight for four more heroes (2026-10-28)

Follow-up of Nurse's match (scripts/cast_timing/ult_rate_match.py) for the other heroes whose ult ran high early in
scripts/phase_mix.py (window 0.05, ult share real / sim at 30%): Violet 0.113 / 0.160, Sinclair 0.125 / 0.202,
McGinnis 0.090 / 0.201, Pocket 0.073 / 0.130. Ult casts per unlocked pair fight, real vs the audit's duels: Violet
0.12 / 0.32 below 8k souls, 0.17-0.20 / 0.37-0.43 later; McGinnis 0.04-0.08 / 0.18-0.22, then 0.09-0.15 / 0.23-0.26;
Sinclair 0.15-0.19 / 0.29-0.30, then 0.22-0.27 / 0.33-0.38. Pocket's Affliction has no cast_timing hold (with the
holds off it waits on Barrage's lock, 0.57 cast by 2 s, so fit_cast_timing never judged it on sight): the duels cast
it in 97% of unlocked fights vs real 20-29%.

Split-half (match id halves; ref = 3 corr rounds on the fit half, new = ult_rate_match on that half's real rows and
sample + the same 3 rounds; held-out half 4 draws; phase distance = mean of the hero's 30 / 60 / 90% mix distance):
- Violet: phase 0.0668 -> 0.0599 / 0.0563 -> 0.0520, per-source 0.0131 -> 0.0127 / 0.0124 -> 0.0117, mix flat. Kept.
- Sinclair (his 370-match sample, validation/sinclair_sample.jsonl.gz; on the 55 Phantom+ players it was mixed):
  phase 0.0679 -> 0.0602 / 0.0869 -> 0.0825, per-source 0.0156 flat / 0.0161 -> 0.0159, mix 0.0097 -> 0.0092 /
  0.0127 -> 0.0132. Kept, matched and refit on his sample.
- McGinnis (49 players): phase 0.0604 -> 0.0766 / 0.0739 -> 0.0741. Not kept.
- Pocket (a hold for Affliction from fit_cast_timing with on sight judged by 3 s, its ult_phase row, then the match):
  phase better both halves (0.0452 -> 0.0394 / 0.0507 -> 0.0420) but the whole-match per-source distance worse both
  (0.0186 -> 0.0242 / 0.0209 -> 0.0300). Not kept.

Full sample: Violet points 0.78 at 5.5k souls, 0.62 at 6.8k, 1.04-1.11 at 10-17k, 0.95 at 23k, 1.20 at 32k; refit
Abstract Landscape 1.617 -> 1.884, Living Ink 1.502 -> 1.684, Flow State 1.823 -> 2.168, Still Life 2.028 -> 2.163.
Sinclair 0.73 at 4.5k ... 1.22 at 23k, 0.87 at 33k; Audience Participation 2.462 -> 2.245 (Rabbit Hex 2.372 ->
2.432). Ult share at 30 / 60 / 90%: Violet 0.155 / 0.210 / 0.205 (real 0.113 / 0.180 / 0.229), Sinclair 0.178 /
0.241 / 0.254 on the Phantom+ sample (real 0.125 / 0.206 / 0.292). Pooled phase distance 0.0495 / 0.0389 / 0.0507 ->
0.0481 / 0.0393 / 0.0500; whole audit (players weighted) 0.0168 -> 0.0161, 0.0166 -> 0.0159 on main after #194 (Violet 0.025 -> 0.012, Sinclair 0.012 ->
0.016 on 55 players). sim_vs_win 27k + 37k (Pearson): Violet within slot and tier 0.423 -> 0.426, all items 0.444 ->
0.442; Sinclair within 0.382 -> 0.388, all items 0.360 -> 0.365.

### Rem's Tag Along (2026-10-28)

Which hero is furthest off out of sample: the audit on 2,400 Phantom+ matches not in phantom_sample (ids from
aim_sample.jsonl.gz, 26,430 player-matches, ~4x the usual players per hero) ranks Rem first (mix 0.043, on 268
players; 0.021 on phantom_sample's 57, where his corrections were fitted): sim gun 0.21 vs real 0.18, every Rem
ability and most items 1.1-1.6x under per gun. By phase (scripts/phase_mix.py on his 325 players) the gun is over at
every phase, most mid and late (real / sim 0.90 / 0.77 / 0.78 at 30 / 60 / 90%). His damage per gun shot matches
(gun_calib/shot_damage.py 1.04, 6 players), and his gun timing in fights too (opener_timing mean 4.0 / 4.6 s).

Cause: Tag Along. It needs an ally, so the sim never cast it. In replays Rem napping on an ally is pawn state bit 261
(cc_time raw; on within 0.6 s of every cast's cast delay, never otherwise). scripts/mechanics/rem_tag_along.py (25
replays with Rem, 15,631 combat seconds = within 2 s of hero damage dealt or taken): attached 4.7% / 9.1% / 10.6% /
13.9% of combat time by match quarter, 446 attaches in fights, median 5.7 s. Free: Pillow Toss 13.0 dps, gun 6.1,
items 4.8, Naptime 3.6, melee 1.4; attached: gun and melee 0, Pillow Toss 0.4, Naptime 4.0, items 12.1 (Cold Front,
Decay, Scourge, Torment Pulse cast from the ally); damage taken 38.2 -> 3.2 per s.

Mechanics.tag_along (on, data/tag_along.json): with fight draws Rem is on an ally for windows drawn so the share of
the duel matches the real share at his net worth (lengths from the real quantiles, exponential free gaps, attached at
the start with that share): gun, melee and Pillow Toss locked (a held Pillow charge goes out after), damage
taken x familiar.TAG_TAKEN 0.084, a multiplier (Mods "damage_taken_mult") on top of any foe amps (the replays' 3.2 / 38.2; this moves Rem's survival and search results too). Heal, T3 spirit power and Lil Helpers' damage (real 1.6% of Rem's, sim 0) are left out.

Split-half on his 325 players (validation/rem_sample.jsonl.gz: his matches of both samples; match id halves, 3
corr rounds on the fit half, held-out half 4 draws): ref = main + refit, new = tag_along + refit. Per-source 0.0422
-> 0.0408 / 0.0462 -> 0.0405, mix 0.0107 -> 0.0070 / 0.0097 -> 0.0075. Kept. Full refit on rem_sample: Pillow Toss
length_corr 1.736 -> 1.992, Naptime 2.619 -> 2.839. Rem on rem_sample (2 draws): mix 0.037 -> 0.006, gun 0.205 ->
0.185 (real 0.184), per-source 0.043 -> 0.038. phantom_sample audit flat 0.0159 (Rem 0.021 there). sim_vs_win Rem
27k + 37k: all items 0.350 -> 0.360, within slot and tier 0.373 -> 0.389.

### Apollo out of sample (2026-10-28)

Second on the out-of-sample ranking after Rem (mix 0.039 on 2,400 fresh Phantom+ matches). validation/apollo_sample.jsonl.gz:
every match with Apollo in phantom_sample (111) and aim_sample's ids (753 fetched), 864 matches, 742 Apollos. Audit
there (2 draws): mix 0.039, melee 0.185 vs real 0.152, abilities 0.52 vs 0.55; by phase (phase_mix.py) melee over at
30 / 60 / 90% (0.182 / 0.190 / 0.163 vs 0.150 / 0.165 / 0.138), the ult over in the lane and under late (0.141 / 0.097
/ 0.086 vs 0.111 / 0.103 / 0.108). Apollo's corrections were fitted on the 92 phantom_sample players, whose real
melee share is 0.171 (0.152 over all 742).

Two mechanisms measured in replays, neither kept:
- Riposte's follow-up melee (scripts/mechanics/riposte_follow_up.py: Riposte stun notifications in the cc_time
  replays, then Apollo's basic melee on the stunned hero): 691 counters in 43 replays, followed up within 1.2 s after
  53% (median 0.75 s); the follow-ups are 40% of his basic melee hits, 52% of their damage. The sim follows up every
  counter at 0.2 s. fencer.FOLLOW_UP_RATE 0.53 + Apollo refit vs a plain refit, split-half (match id halves of
  apollo_sample, melee rate 2 rounds + ability corrections 3 rounds + melee 1 round on the fit half, held-out half 4
  draws): mix 0.0304 -> 0.0305 / 0.0228 -> 0.0204, per-source 0.0255 -> 0.0263 / 0.0238 -> 0.0215: one half only, rate stays 1.
- Itani Lo Sahn's casts by net worth: real casts per unlocked pair fight 0.10 below 11k souls, 0.18 at 14-27k, 0.13
  after; the audit duels' gated ult had no phase term. mechanics.gate_ready now multiplies the ready share by an
  ult_phase.json row when the ult has one, and ult_rate_match.py starts a flat row for a gated ult. Matched for
  Apollo (sim casts per bin to 0.63x real everywhere, the level stays with the corr) + refit: mix 0.0304 -> 0.0313 /
  0.0228 -> 0.0237, per-source worse both halves: no row written. Both together: one half better.

Plain refit (melee_audit_fit.py + ability_corr_heroes.py on apollo_sample), split-half against main: held-out mix
0.0423 -> 0.0228 / 0.0350 -> 0.0304, per-source 0.0407 -> 0.0238 / 0.0319 -> 0.0255. Kept, fitted on all 742:
melee rate 0.0783 -> 0.0606, Disengaging Sigil length_corr 1.130 -> 1.220, Flawless Advance 1.643 -> 1.844, Itani Lo
Sahn 2.073 -> 2.250. Apollo on apollo_sample (2 draws): mix 0.039 -> 0.022, per-source 0.036 -> 0.019, melee 0.185 ->
0.161. On phantom_sample's 92 Apollos (in sample for the old fit) 0.017 -> 0.033, weighted all heroes 0.0159 -> 0.0162.
sim_vs_win Apollo 27k + 37k: all items 0.354 -> 0.362, within slot and tier 0.381 -> 0.383. The per-hero item refit
(item_landing_heroes.py --hero Apollo) on top lowered them (0.354, 0.379): not kept. Left: items 0.16 vs real 0.18
(Tankbuster 1.2x, Mystic Burst 1.4x under per holder).

## Ivy's items on her own sample (2026-10-28)

Out of sample (2,400 fresh Phantom+ matches) Ivy was among the heroes furthest off. On validation/ivy_sample.jsonl.gz
(700 matches with an Ivy from aim_sample.jsonl.gz ids not in phantom_sample, 696 Ivy players, ~6x phantom_sample's)
her mix read 0.039: items 0.30 vs real 0.26, gun 0.29 vs 0.32. Holders only, her active spirit items were well over:
Decay real/sim 0.60 (64 holders), Alchemical Fire 0.65 (71), Arctic Blast 0.67 (41), Escalating Exposure 0.77 (68),
while the same items on other heroes of that sample read 1.1-1.2 (Shiv Decay 1.13, Calico Arctic Blast 1.14). Her
rows in item_landing.json "heroes" had only Capacitor, Siphon and Tesla (the rest had < 20 holders in phantom_sample),
and the earlier 0.65x readings on 9-16 holders had been put down to noise.

Where: by the spirit share of her final build, sim and real agree on gun builds' items (0.35 / 0.32 below 20% spirit)
but not on spirit builds: above 60% spirit the sim gives items 0.25-0.27 of her damage, real 0.17-0.18 (abilities a
little under, 0.54-0.64 vs 0.59-0.70). Other heroes there are over too, but less (items 0.21 / 0.23 vs real 0.17 /
0.18). The replays agree that real Ivys are not odd: in the 57 fight_length replays with an Ivy her Decay / Alchemical
Fire / Arctic Blast shares of her own damage (0.17 / 0.13 / 0.15) are those of other holders (0.18 / 0.12 / 0.13), and
so are her casts per damage (few holders, 3-8 Ivys per item). The sim's Ivy duels put more of her damage on the items
than real games do; a per-hero item factor is the fix the model has for that (item_landing_heroes.py).

Fix: two rounds of audit + `item_landing_heroes.py --hero Ivy --write` on ivy_sample. Split-half (match id halves of
ivy_sample, 2 rounds on the fit half, held-out half 2 draws, base = main): mix 0.0330 -> 0.0230 / 0.0430 -> 0.0350,
per-source 0.0259 -> 0.0188 / 0.0255 -> 0.0202, holders' item log error 0.147 -> 0.096 / 0.134 -> 0.074. Kept. New
Ivy factors: Decay 0.54, Alchemical Fire 0.44, Arctic Blast 0.65, Escalating Exposure 0.41, Toxic Bullets 0.58,
Headhunter 0.73, Capacitor 0.81 (was 0.80), Siphon 0.33 (was 0.38), Tesla 1.0. Ivy mix on ivy_sample 0.039 -> 0.026,
on phantom_sample (116 players) 0.028 -> 0.016. Other heroes' rows unchanged. A later per-hero refit on phantom_sample
alone would put Ivy back on 116 players: refit her with `--hero Ivy` on ivy_sample.
sim_vs_win Ivy 27k + 37k (258 pairs): all items 0.250 -> 0.255, within slot and tier 0.248 -> 0.253, damage items
0.178 -> 0.181.

Left: the spirit-build item over-shoot is smaller but general (items 1.2x real above 60% spirit for other heroes on
ivy_sample), and spirit Ivy's melee is under (0.023 vs real 0.053).

### Mirage out of sample (2026-10-28)

On the 2,400-match out-of-sample ranking after Rem and Apollo, Mirage (mix 0.035). validation/mirage_sample.jsonl.gz:
every match with Mirage in phantom_sample (46) and aim_sample's ids (338 fetched), 384 matches, 381 Mirages. His
ability corrections and melee-by-phase row were fitted on the 45 phantom_sample players. Audit there (4 draws): mix
0.030, Dust Devil 1.27x under, Fire Scarabs 1.13x under, melee 1.48x under, gun 0.32 vs 0.30. By phase (melee_phase
windows, 2 draws): the lane holds most of it, gun 0.37 vs 0.305, melee 0.031 vs 0.044, Scarabs 0.117 vs 0.142; later
phases within ~0.02.

- Ability corrections (ability_corr_heroes.py --split --sample validation/mirage_sample.jsonl.gz): held-out mix
  0.033 -> 0.018 / 0.028 -> 0.019, per-source 0.028 -> 0.017 / 0.029 -> 0.018. Kept, fitted on all 381: Fire Scarabs
  length_corr 0.980 -> 1.107, Dust Devil 1.262 -> 1.634, Djinn's Mark 3.520 -> 3.604.
- Melee: a plain rate refit (melee_audit_fit.py, 0.0138 -> 0.0205) brought the mix to 0.009 but made mid and late melee
  over (0.025 / 0.016 vs real 0.020 / 0.011) and lowered sim_vs_win Mirage within slot and tier 0.384 -> 0.380: not kept.
  The gap is the lane (real 0.044 vs sim 0.030 at 30%, 0.020 vs 0.017 at 60%, 0.011 vs 0.011 at 90%), so his
  melee_phase row was refit instead (melee_phase.py --hero Mirage: only that row, shrunk to the file's pooled curve):
  1.12 / 0.85 / 0.47 -> 1.60 / 0.99 / 0.50 at 6.2k / 15.3k / 28.6k souls. Split-half (row fitted on one half with
  --parity, held-out half 4 draws, on top of the ability refit): mix 0.0165 -> 0.0123 on both halves, per-source
  0.0229 -> 0.0197 / 0.0189 -> 0.0156. Kept.
- Per-hero item rows (item_landing_heroes.py --hero Mirage, 2 rounds per half): per-source better both halves but mix
  0.0090 -> 0.0085 / 0.0115 -> 0.0125: not kept. Ricochet stays 1.3x over and Escalating Exposure 1.2x over on him.

Mirage on mirage_sample (4 draws): mix 0.029 -> 0.011, per-source 0.036 -> 0.015. sim_vs_win Mirage 27k + 37k: all
items 0.370 -> 0.373, within slot and tier 0.384 -> 0.384, damage items 0.072 -> 0.079. Left: lane gun 0.35 vs real
0.305 with abilities a little under there (Headshot Booster 1.8x over in the lane), and Djinn's Mark a little under
in the lane / over late.
phantom_sample's 45 Mirages (in sample for the old fit) 0.01 -> 0.03, weighted all heroes 0.0162 -> 0.0163.

## Abilities by build (2026-10-28)

The Ivy work found items over on spirit builds for every hero (whole-match shares by final build: items ~1.2x real
above 60% spirit). Compared fairly (each player's duels against the real damage in the same fifth of the match,
players of the same hero and fifth split at the median of their spirit item souls; phantom_sample and the
out-of-sample ivy_sample agree): with more spirit item souls the sim's item share runs ~8-10% over real
(1.00 -> 0.92 real/sim) and its ability share ~3-4% under (1.02 -> 1.05), gun flat. Each item on its own is not the
cause: per item, holders' real/sim is flat with spirit item souls (pooled 0.99-1.02 over six spirit-souls bands), the
count of damage items or actives held does nothing, and per-item or per-hero-item corrections from one half of the
matches only cut a third of the item slope on the other half. The shares mostly trade against each other: abilities are
~60% of a spirit build's damage, so 3-4% fewer ability damage is the 8-10% more item share.

Replays (259 Phantom+ matches, fight_length pair fights and their ability casts, scripts/cast_timing/ability_lean.py):
real players with more souls in spirit items open fights with their abilities sooner and recast them sooner once the
cooldown is up, at the same net worth. A Cox model stratified by hero ability, each fighter's real build at that
minute: first casts log hazard +0.0060 +- 0.0006 per 1000 spirit item souls with net worth (-0.0008) and cooldown
reduction (+0.031 per 10%, which cdr_ready already models) in the model, +0.0079 / +0.0075 on the even / odd match ids
without cdr; recasts +0.0101 +- 0.0021 (19k chances). The sim drew a build's first-cast holds (cast_timing) and recast
waits (recast_timing) from one curve per ability, whatever the build.

Mechanics.ability_lean (0.006 when on): each hold / wait draw u becomes 1 - (1 - u) ^ (1 / hr), hr = exp(0.006 x (spirit item
souls - the hero's mean over its real first-cast chances) / 1000) (data/ability_lean.json), so each hero's average
curve stays and a spirit build casts sooner, a gun build later. Fitted on replays, so both halves of the audit samples
are held out. Ability slope (hi / lo spirit souls in the same hero and fifth), phantom_sample even / odd ids
1.033 -> 1.025 / 1.025 -> 1.016, ivy_sample 1.052 -> 1.043 / 1.036 -> 1.028; item slope 0.910 -> 0.913 /
0.922 -> 0.929 and 0.894 -> 0.900 / 0.910 -> 0.916. Whole audit (phantom_sample) mix 0.0161 -> 0.0162.

sim_vs_win 27k (local pools, both runs alike): all items 0.307 -> 0.302, within slot and tier 0.343 -> 0.342, damage
items 0.193 -> 0.195, edges clear of noise 0.433 -> 0.434 (Extra Charge, Mystic Shot, Healing Nova and Decay gain a
little value). It lowers the win check, so it ships opt-in: Mechanics.ability_lean = 0.0, set 0.006 to turn it on
(the scores and the site are unchanged). Left: the rest of the spirit-build gap (about three quarters of the ability
slope and most of the item slope) is not in cast timing; candidates not yet checked are spirit power reaching
abilities and items differently than in real games, and real spirit builds' fights against other targets.

### Small-sample heroes refit (2026-10-28)

Apollo (92 players) and Mirage (45) had out-of-sample gaps from rows fitted on few phantom_sample players. The other
heroes with under ~140 phantom_sample players and no own-sample refit: Warden 36, The Doorman 39, McGinnis 51, Vyper 78,
Kelvin 88, Billy 94, Seven 97, Silver 100, Grey Talon 108, Calico 110, Pocket 118, plus Victor (his victor_sample was
used for Pain Battery only). Fresh sample: scripts/fetch_hero_sample.py, every aim_sample match (badge >= 91) not in
phantom_sample with one of them, 3,661 matches (~70 MB, not committed; a copy is in the project's shared folder as
sim/validation/small_heroes_sample.jsonl.gz). Its halves are out of sample for main's rows, so main is the base on both.

- Ability corrections (ability_corr_heroes.py --split, 3 rounds/half, all 12 heroes): held both halves for Warden
  (sources 0.031 -> 0.012 / 0.030 -> 0.011), Billy, Seven, Silver. Not kept: Kelvin, Calico, Doorman, Vyper, Grey Talon
  (worse one or both halves), McGinnis, Pocket and Victor (sources better both, mix worse past the slack; Victor's
  sources 0.060 -> 0.021-0.031).
- Melee rates (melee_audit_fit.py --split, 2 rounds, on top of those): held for Billy, Silver, Victor.
- sim_vs_win per hero (27k + 37k, all items / within slot and tier): Seven 0.151 / 0.204 -> 0.192 / 0.243, Silver 0.197
  / 0.283 flat, Victor 0.305 / 0.309 flat, Warden 0.322 / 0.296 -> 0.318 / 0.289, Billy 0.272 / 0.266 -> 0.267 / 0.262
  (from his ability rows; his melee rate alone is flat but makes his audit worse, 0.029 -> 0.034, since it was fitted
  on top of them). Warden and Billy dropped.

Kept: Seven Lightning Ball length_corr 0.650 -> 0.778, Static Charge 0.445 -> 0.470, Power Surge 1.837 -> 2.060, Storm
Cloud 0.236 -> 0.310; Silver Slam Fire 0.752 -> 0.799, Boot Kick 0.837 -> 0.762, Entangling Bola 0.978 -> 0.951, Go For
The Throat 1.900 -> 1.920, Mauling Leap 1.737 -> 1.891, Tail Whack 1.093 -> 1.176, melee rate 0.0784 -> 0.0702; Victor
melee rate 0.0304 -> 0.0254. On the fresh sample: Seven (723 players) mix 0.034 -> 0.019, per-source 0.028 -> 0.013;
Silver (652) 0.027 -> 0.019, 0.024 -> 0.012; Victor (795) 0.022 -> 0.018, 0.060 -> 0.059 (Pain Aura 0.34 vs real 0.29
and Revive 0.04 vs 0.07 left).

## Spirit power reaching abilities and items (2026-10-28)

Follow-up of "Abilities by build": is the rest of the spirit-build gap (sim abilities ~3-4% under, items ~8% over as
spirit item souls grow, same hero and fifth) in how spirit power reaches ability and item damage? No: in replays it
reaches both exactly as the tooltip formulas say, so the gap is in how often abilities land, not how hard.

- Spirit power itself: compute_stats on the real build plus the permanent spirit pickups matches the in-game
  snapshots (scripts/validate_stats.py on phantom_sample: median error 0.00, misses are conditional buffs the fight
  models: Enchanter's Emblem above 65% health, Arcane Surge, Spirit Snatch steals). Sim fights leave the map pickups
  out (spirit +5 / +10 / +12 at 20k / 40k / 50k net worth, weapon damage +7 / +13 / +16%, health +70 / +130 / +165);
  a flat missing amount is a smaller share of a spirit build's damage, so it would put the sim's abilities further
  over on spirit builds after the fits, the wrong way for this gap (not changed here).
- Per hit (scripts/mechanics/spirit_reach.py, 260 fight_length replays, 2.1M hero hits, 81 spirit-scaled sources):
  real damage before the victim's spirit resist over Base(tier) + scale(tier) x the attacker's spirit power at that
  minute. Within source x net-worth bin, fighters above vs at or below the median spirit item souls: abilities
  1.000 (even / odd ids 0.998 / 0.999, 1.000 without spirit-amp items). Items: Torment Pulse 1.008, Spirit Snatch
  1.008, Mystic Shot 0.994, Cold Front 0.975; real Tesla Bullets / Capacitor chains grow ~0.14 / ~0.07 per spirit
  power vs the tooltip 0.19 (hi/lo 0.97 / 0.93; gun items, small on spirit builds). Quicksilver Reload's events don't
  fit one prop (ignore its row).
- Targets: enemy heroes per ability hit cluster (1.5 s) 1.17, +0.007 per 10k spirit item souls (even / odd -0.003 /
  +0.016) within ability x net-worth bin, +0.027 with a range item: spirit builds don't reach more heroes per cast.

Left: casts and landed casts per fight by build. Spirit builds casting sooner (ability_lean, opt-in) is about a
quarter of the ability slope; the rest isn't per-hit size, spirit power or targets.
## Paradox's Pulse Grenade pulses (2026-10-28, opt-in)

Out-of-sample audit (all heroes, 3,661 fresh Phantom+ matches: the aim_sample matches not in phantom_sample, the
small_heroes_sample of PR #203; 40,400 players, ~18 min on 4 cores): Paradox furthest (mix 0.032, n 1,016; Ivy,
Warden 0.030, Kelvin, Billy, Celeste 0.029). His gun 0.229 vs real 0.252, Pulse Grenade per gun 0.76x real (over),
items 0.242 vs 0.228.

Replays (scripts/mechanics/pulse_grenade.py: 3,311 throws in 70 replays, cast rows + DamageEvents): 40-50% of throws
hit a hero (1.2-1.5 heroes per landed throw), and the main victim takes 1.73 pulses in the lane, ~2.1 later; the sim
dealt all 5 (7 at T3) and stacked the amp 5-7 times. The game books the amp under Pulse Grenade (events on the tick
of another of Paradox's hits on that victim: 19% of its damage, median 0.083 of the hit = ~2 stacks).
Mechanics.pulse_hits deals and stacks pulse i x P(> i pulses) (data/pulse_hits.json) and books the amp
(engine.BOOKED_AMPS). Before refit it moves the held-out mix 0.030 / 0.033 -> 0.024 / 0.029, but ability_corr_heroes
--split on top of it held out worse than a plain refit on the same halves (per-source 0.027 / 0.026 vs 0.023 / 0.023,
mix 0.032 / 0.034 vs 0.028 / 0.031; amp booked but not scaled by the landing factor 0.027 / 0.026, amp unbooked 0.025 /
0.024): the refit lifts Pulse Grenade's correction to ~2.1 and the gun share, already under, drops. Off.

Plain Paradox refit on that sample (not kept): ability corrections (Pulse 1.733 -> 1.316, Carbine 1.067 -> 0.958,
Swap 2.461 -> 2.719) + 2 rounds of item_landing_heroes --hero Paradox held out much better (mix 0.028 -> 0.011 /
0.031 -> 0.017; whole sample 0.032 -> 0.013, phantom_sample 0.024 -> 0.013; Mystic Reverb hits the 0.25 floor), but
Paradox sim_vs_win (27k + 37k, 260 pairs) went 0.325 / 0.307 (all / within) -> 0.321 / 0.302; abilities only 0.323 /
0.305, items only (mix 0.029) 0.323 / 0.306.

## Ability casts per fight by build (2026-10-28)

Follow-up of "Spirit power reaching abilities and items": count the casts. scripts/cast_timing/casts_by_build.py
(real: 259 fight_length + cast_timing replays, pair fights, 435k fighter-ability-fight rows; sim: damage audit duels
of 8,000 players, casts weighted by Engine.length_w). Within hero ability x net-worth bin (8k), fighters above vs at
or below the median spirit item souls, geometric mean of the ratios (real hi/lo / sim hi/lo, even / odd match ids):

- casts per fight 1.012 (1.016 / 1.019), casts per fight second 1.006, cooldown use (casts / (1 + length /
  cooldown), plain abilities) 1.013, landed share of casts (real only) 1.008: spirit builds cast and use their
  cooldowns like the sim already has them (their CDR items included). Not where the gap is.
- damage per fight 1.075 (1.094 / 1.075) = casts 1.012 x damage per cast 1.046 (1.068 / 1.034); damage per hit
  0.999 (1.002 / 1.003, as spirit_reach.py), hits per cast 1.039 (1.050 / 1.032). The gap is hits per cast.
- Split by item holders (holders vs not, same hero ability and bin): Duration Extender holders' damage per cast
  1.22 / 1.46 in real, 1.00 / 1.00 in the sim; range items (Mystic Expansion and co.) 1.18 vs 1.07; spirit-amp
  items 1.18 vs 1.19 (per hit lower, more hits). Within holders or within non-holders of range items the spirit
  hi/lo hits per cast match (1.011 / 1.012).
- Duration Extender is an imbue (one ability). The sim imbued the hero's usual slot (Quicksilver's, never an ult);
  real holders' extra damage sits in the ult for Nurse (Lurking Terrors), Baba (Feed The Birds), Violet (Abstract
  Landscape) and Graves (Borrowed Decree): the top ability in both halves, 1.1x or more each. fight.IMBUE_OVERRIDE
  now imbues Duration Extender there (once unlocked) for Nurse and Graves; Baba's and Violet's ults take no duration
  in the sim, so moving it there would only drop its effect (they keep the usual slot; the figures below had all four). Their ults' held / not damage per fight: real 1.15 / 1.26,
  sim 0.96 / 1.04 -> 1.03 / 1.13; their other abilities real 0.94 / 0.97, sim 0.96 / 1.02 -> 0.92 / 1.01 (both
  halves closer).
- sim_vs_win 27k: all 0.314 -> 0.314, within slot and tier 0.345 -> 0.346, per item 0.447 -> 0.447. Damage audit
  mix 0.0159 -> 0.0159; Lurking Terrors real / sim 1.001 -> 0.978 (no refit: within the audit's spread).

Left: range items add hits per cast in real (bigger zones, longer inside) but only shorten the walk-in in the sim;
Duration Extender on other heroes is noisy at 259 replays; map pickups.

## Range items and hits per cast (2026-10-28, no model change)

Follow-up of the last line above. scripts/team/range_hits.py (260 replays; casts_by_build.py's real and sim rows). The
1.18 vs 1.07 holders' damage per cast was mostly the holders' spirit investment (1.66x the spirit item souls of
non-holders in the same hero ability x bin), which the sim already prices per hit.

- area: hits on heroes other than the fight's main target, per main-target damage, over the gun's in the same fights,
  holders / non-holders (even / odd match ids). Greater Expansion: area abilities 1.113 (1.166 / 1.091), single-target
  1.015 (1.109 / 0.948); Mystic Expansion (one imbued ability, diluted): area 1.036 (1.046 / 1.024), single 1.029.
  Range does widen area abilities' reach to other heroes a little.
- casts: holders vs non-holders with at least 0.7x the holders' median spirit item souls, damage per cast real / sim:
  Greater Expansion 0.937 / 0.957 = 0.98 (0.91 / 0.97), hits per cast 0.916 / 0.987; Mystic Expansion 1.012 / 0.968 =
  1.05 (1.16 / 1.07). The wider reach does not show up as more damage per cast: Greater Expansion holders (+30% range
  and radius on every ability) deal no more per cast than the sim already gives them (fewer main-target hits offset
  the other heroes). Mystic Expansion's lift sits on one ability per hero, the one real players imbue (casts_by_build.py
  imbues "Mystic Expansion": Nurse Lurking Terrors, Pocket Affliction, Danny Strix Salvo, Mina Nox Nostra in both
  halves); with Greater Expansion flat it reads as which ability they imbue (the one they lean on), not as range.
- So no range term: a hits-per-cast lift from range would move Greater Expansion holders further from real. Not refit.
- Duration Extender after #205 (same check): real 1.217 (1.516 / 1.335), sim 0.924: still the largest holder gap, on the
  imbued ability (heroes other than Nurse and Graves keep the usual slot in the sim). Lead, small samples per hero.

## Duration Extender damage per cast (2026-10-28, opt-in Mechanics.birds_duration OFF, no refit)

Follow-up of the last line above. The 1.22x real holders' damage per cast was a counting artifact: casts_by_build.py's
rows count damage in the fight's span but only casts inside it, so a cell whose holders cast before the fight (Graves'
zombies, McGinnis' Heavy Barrage, Haze's Bullet Dance, Billy's Blasted still going) divided real damage by ~0 casts
(cell ratios up to 1e8); those few cells carried the whole lift. range_hits.py casts and casts_by_build.py imbues now
skip cells with fewer than 3 in-fight casts on either side.

- Fixed check, holders / matched non-holders, damage per cast real / sim: Duration Extender 0.974 / 0.923 (even
  0.904 / 0.897, odd 1.004 / 0.965), hits per cast 1.007 / 0.956. No pooled duration gap.
- Per ability (casts_by_build.py imbues, and the sim's with --sim): the one gap in both halves is Baba's Feed The Birds,
  real 1.19 (1.08 / 1.33) vs sim 0.91. Real Birds is a barrage of ~14 hits of ~72 per cast that ticks over the channel:
  holders land 1.15x the hits per cast at the same damage per hit; the sim books one 450 hit with no duration term.
  Nurse's Lurking Terrors (on the ult since #205) reads 1.42 (1.69 / 1.06) vs sim 1.17 (1.27 / 1.01), close per half;
  Violet's Abstract Landscape 0.95 / 4.18 on 50 holders is noise.
- Mechanics.birds_duration: the barrage x (1 + the ult's duration bonus), the hex lasts its duration, Duration Extender
  goes on Baba's ult (fight.IMBUE_OVERRIDE_MECH). Sim Birds lift 0.91 -> 1.01 (0.98 / 1.04). Kept OFF: Baba refit on
  top of it (ability_corr_heroes.py --split) held out slightly worse than a plain Baba refit on the same halves:
  per-source 0.0537 / 0.0585 vs 0.0523 / 0.0561, mix 0.016 / 0.041 vs 0.015 / 0.041. Not refit, no rerun.
- Same fix changes range_hits.py's range numbers: Greater Expansion real 1.078 vs sim 0.969 (halves 1.083 / 0.951 and
  1.072 / 0.967), Mystic Expansion 1.034 vs 0.967 (1.040 / 0.952, 1.019 / 0.977). Range holders' damage per cast is
  ~1.1x under in the sim in both halves, so the "no range term" call above rested on the artifact: lead.

## Range items reach more heroes per cast (2026-10-28, Mechanics.range_reach 0.5, 16 heroes refit)

Follow-up of the last line above: "Range items and hits per cast" rested on the zero-cast cells. With them skipped
(scripts/team/range_hits.py casts, 259 replays vs 8,000 audit players), holders / spirit-matched non-holders, damage
per cast real / sim: Greater Expansion 1.078 / 0.960 (even 1.083 / 0.944, odd 1.072 / 0.971), Mystic Expansion
1.034 / 0.965 (1.040 / 0.956, 1.019 / 0.977). Range items are under in the sim in both halves.

- Where (range_hits.py split: each ability's hits per cast on the fight's main target vs other heroes): Greater
  Expansion other-hero damage 1.153 (1.083 / 1.157), main target 1.019 (1.040 / 1.000). The wider radius and range
  catch more heroes; the main target barely moves. Mystic Expansion's lift sits on the ability players imbue
  (casts_by_build.py imbues: Nurse Lurking Terrors 1.41, Pocket Affliction 1.45, Victor Aura of Suffering 1.48 vs sim
  ~1.0).
- Model: Mechanics.range_reach: an ability's damage x (1 + its range bonus) ** 0.5 (the bonus from items and imbues,
  AbilityState.range_pct; Greater Expansion 30% -> x1.14, Mystic Expansion 20% on its ability -> x1.10). Sim holders
  then read Greater Expansion 1.09 (exponent 0.4: 1.06, 0.8: 1.17), Mystic Expansion 0.99. One damage term rather than
  extra targets: a duel has one enemy and the landing factors already carry the pooled other heroes.
- Refit (ability_corr_heroes.py) of the 16 heroes whose audited ability share moved most (Paige, Solomon, Doorman,
  Celeste, Rem, Danny, Dynamo, Ivy, Lash, Viscous, Pocket, Rat King, Victor, Kelvin, Sinclair, Apollo). Split-half
  against the same --split refit on the old code, player-weighted held-out: mix 0.0191 -> 0.0186 (half 0),
  0.0207 -> 0.0202 (half 1), per-source 0.0329 -> 0.0327 / 0.0329 -> 0.0330. Victor's Shocking Reanimation kept its
  correction (the refit ran it 3.5 -> 7.5 with the gap still open: a missing mechanic, not range).
- Whole sample: audit mix 0.0159 -> 0.0153, per-source 0.0194 -> 0.0170. sim_vs_win 27k: all 0.314 -> 0.318, within
  slot and tier 0.345 -> 0.353, per item 0.447 -> 0.453, damage items 0.200 -> 0.203.

## Yamato on a fresh sample: the spirit meta (2026-11-06, ability corrections refit)

- Fresh out-of-sample audit: 4,000 Phantom+ matches from 2026-10-30 to 2026-11-06 (fetch_validation.ids_from_api 91,
  7 days, not in phantom_sample; 43,128 player-matches, ~11 min on 4 cores; the file is in the project's shared folder,
  sim/validation/fresh_2026-11-06_sample.jsonl.gz, too big for the repo). Furthest hero: Yamato 0.098 (647 players),
  then Viscous, Apollo, Nurse Harrow 0.05, Kelvin and Ivy 0.04.
- Why: Yamato players went spirit. Players with more than 40% of their item souls in spirit: 28% of the 197 in
  phantom_sample, 77% of the 1,270 here. Real mix by build spirit share (fifths, fresh sample): Power Slash
  0.08 -> 0.33 of his damage, melee 0.22 -> 0.05. The sim's Power Slash stayed at 0.13 -> 0.14: the popular ability
  order (build aggregates' top row) leaves it at tier 0 until 60% of the match (real players tier 2.3 then).
- Tried: the real median order (ability_order.py on the half, Yamato in fight.ORDER_HEROES) + refit vs the same refit
  on the popular order, split-half on even/odd match ids: 0.039 vs 0.037 and 0.032 vs 0.031 (0.041 with the median
  order in the audit too). The order alone keeps Power Slash's correction where it was (2.59) but does not beat the
  refit on the audit: not kept.
- Full Yamato refit (ability corrections 3 rounds, per-hero item rows 2 rounds, melee rate) holds split-half by a lot
  (mix 0.099 -> 0.037 and 0.097 -> 0.031) but lowers his sim_vs_win (27k + 37k, within slot and tier 0.326 -> 0.313).
  Parts alone: corrections 0.331, item rows 0.318, melee rate (0.079 -> 0.035) 0.327, corrections + melee 0.320.
- Kept: the ability corrections alone (Power Slash 2.61 -> 3.78, Flying Slash 0.92 -> 0.66, Crimson Slash 1.47 -> 1.03).
  Split-half held-out per-source 0.125 -> 0.079 and 0.125 -> 0.089, mix 0.099 -> 0.093 and 0.097 -> 0.099 (within the
  usual +0.002); whole fresh sample mix 0.098 -> 0.096, per-source 0.125 -> 0.084; Yamato sim_vs_win within 0.326 -> 0.331.
  The item rows and melee rate wait on Tyler (they close most of the gap but cost sim_vs_win). Note: sim_vs_win's popular
  builds are the shared search/work snapshots from 2026-10-14, before the spirit meta.
- 2026-11-07, Tyler's call ("Ship full refit", damage accuracy first): Yamato's per-hero item rows (2 rounds) and melee
  rate (0.079 -> 0.035) refit on the same fresh sample, on top of the corrections (they moved < 0.01). Fresh sample
  mix 0.096 -> 0.031, per-source 0.084 -> 0.027 (split-half held earlier: 0.099 -> 0.037 / 0.097 -> 0.031). Yamato
  sim_vs_win within 0.331 -> ~0.313 accepted.

## Grey Talon, Kelvin and Ivy item rows; Mystic Reverb without the health term (2026-11-07)

- Fresh post-hotfix sample (fresh_2026-11-06_sample.jsonl.gz, 4,000 matches): the three heroes' gaps are items, not
  abilities (ability refits failed split-half, PR #218). Holders-only rows: Kelvin Mystic Reverb 0.53 real/sim (84
  holders), Grey Talon Reverb 0.76 (296, its per-hero factor already at the 0.25 floor), Grey Talon Tankbuster 0.80
  (774), Kelvin Tankbuster 0.89, Mystic Burst 0.84, Torment Pulse 0.90; Ivy small (Thorns / Stone Form over a bit).
- Why Reverb: items_fx.MysticReverb adds MaxHealthDamage 10% of the target's current health to each echo, which real
  echoes don't have (scripts/mechanics/reverb_echoes.py, 260 replays: echo / trigger 0.52-0.70 on every hero). The term
  is ~40% of the sim's echo damage: without it Grey Talon / Kelvin Reverb read 1.25 / 1.23 (the same, instead of
  0.76 / 0.53).
- Option A, tested, NOT shipped: health term off + pooled Reverb refit (0.542 -> 0.648) + every hero's Reverb row + the
  three heroes' rows (2 rounds). Split-half (fit even, audit odd / fit odd, audit even): mix 0.0220 -> 0.0208 /
  0.0212 -> 0.0202, per-source 0.0273 -> 0.0262 / 0.0270 -> 0.0261, Grey Talon 0.036 -> 0.020 / 0.030 -> 0.011,
  Kelvin 0.043 -> 0.015 / 0.034 -> 0.008, pooled Reverb held-out 0.75 -> 1.00. Whole sample mix -> 0.0200. But
  sim_vs_win (post-hotfix pools, repo edges) within slot and tier 27k 0.376 -> 0.372, 37k 0.347 -> 0.343, damage items
  0.263 -> 0.243, all from Reverb's lower gain (its real edge is positive on most heroes: Kelvin +2.2, Rem +2.0);
  with the base Reverb rows the rest is flat. Patch + audit in the shared folder (sim/reverb_health_off/).
- Shipped (option B): the three heroes' item rows (item_landing_heroes, 2 rounds, Reverb rows left out). Whole fresh
  sample: Grey Talon 0.033 -> 0.014, Kelvin 0.039 -> 0.027, Ivy 0.036 -> 0.034; hero x item error for them
  0.096 -> 0.048. Grey Talon Tankbuster 0.574 -> 0.438, Kelvin Tankbuster 0.738 -> 0.640. sim_vs_win within 27k
  0.376 -> 0.376, 37k 0.347 -> 0.347 (the rows held split-half inside option A's check).

## Ivy's Kudzu Connection (2026-11-07, Mechanics.kudzu_connect 0.45, Ivy refit)

After #221 refit Ivy's item rows her mix gap on the fresh 2026-11-06 sample (1,577 Ivys) was still 0.033 and not from
items (holders-only rows all ~1.00): gun 0.326 sim vs 0.354 real, Entangling Thorns 0.83x and Stone Form 0.78x over
against the gun. scripts/phase_mix.py: gun under at every phase (1.06 / 1.06 / 1.13 at 30 / 60 / 90%), plain
abilities over at every phase (0.86 / 0.93 / 0.90), the ult fine.

- Kudzu Connection gives its full fire rate and bullet lifesteal while connected to an ally (16 m cast range), 50%
  with no connection; the duel has no ally, so the sim always gave Ivy the half. The replay's ability entity carries
  no tether target and no pawn state bit marks it, so scripts/mechanics/ivy_kudzu.py measures the chance from pawn
  positions: in 75 post-hotfix Phantom+ Ivy matches (/mnt/project-files/analysis/work/ivy_kudzu/raw) a living ally is
  within 16 m for 0.44 of Ivy's combat seconds (0.46 / 0.37 / 0.43 / 0.46 / 0.49 by fifth of the match), 0.51 inside a
  Kudzu window and 0.48 at the cast. Mechanics.kudzu_connect = 0.45: the bonus is 0.5 + 0.5 x 0.45 of the full value.
- Split-half (even / odd match ids, Ivy ability corrs fit 3 rounds on one half, audited on the other) vs a plain refit
  of the same half: per-source 0.0162 -> 0.0156 / 0.0249 -> 0.0230, mix 0.023 -> 0.020 / 0.028 -> 0.025.
- The rest of her gap is by build (scripts/gun_calib/gun_build.py restricted to Ivy): gun builds (< 20% spirit item
  souls, most Ivys) shoot more than the sim (gun 0.43 real vs 0.39) and spirit builds (> 50%) much less (0.11 vs 0.15),
  so one ability factor can't fit both. An Ivy-only gun_lean 0.07 (vs 0.028) fixed the spirit builds' slope but put
  the pooled gun further under and lost split-half (mix 0.029 / 0.035), not kept.
- Shipped: kudzu_connect 0.45, Ivy ability corrs (Thorns 1.716 -> 1.464, Stone Form 0.825 -> 0.658, Air Drop 1.509 ->
  1.470) and item rows refit on the whole sample. Ivy mix 0.033 -> 0.015 (gun 0.349 vs real 0.354). sim_vs_win for Ivy
  (27k + 37k, post-hotfix pools 10-31..11-05): all 0.346 -> 0.355, within slot and tier 0.368 -> 0.374. Mystic Reverb
  rows untouched (Ivy has none).

## Ally-targeted abilities (2026-11-07, Mechanics.plot_armor_self / knight_self, both opt-in, off)

Follow-up of Kudzu Connection: which other abilities and items depend on teammates the 1v1 duel doesn't have. Survey of
the ability and shop item texts ("ally", "allies", "friendly"): the ones that change the caster's own damage or
survival in a duel are Kudzu Connection (done, kudzu_connect), Tag Along (done, tag_along), Wretched Vapors (done,
SELF_CAST + ally_vapors), and two the sim self-casts every time: Paige's Plot Armor (barrier, +25% weapon damage, T1
fire rate on the target) and Solomon's Kingside Knight (barrier + the King move). The rest only help teammates (heals,
movement, Paige's knights, Kelvin's dome, Rat King's banner also covers him) or are scored as team value already
(Healing Nova, Rescue Beam, Divine Barrier, Heroic Aura). Scourge can go on a teammate too (the holder then misses its
resists); not measured.

- Measuring the target: replays carry no modifier target (ModifierAppliedEvent and AuraModifierAppliedEvent are empty,
  DamageEvent victim_shield_* is null), but DamageEvent damage_absorbed is what a barrier soaked. After each cast
  (ability cooldown start change), the hero whose absorbed hits appear (none in the 3 s before) got it.
  scripts/mechanics/ally_target.py fetch / report; raw in /mnt/project-files/analysis/work/ally_target/{paige,solomon}.
  The fair estimate is from casts where the caster and a teammate both took hits in the buff window (who got hit at
  all is biased toward the caster when they self-cast defensively).
- Demo gotcha (corrected 2026-11-07, see "Post-hotfix replay decode" below): this thread saw post-hotfix replays
  (match id > ~132.0M) decode no hero ability entities; that did not reproduce a few hours later. About half the older
  ids 404 (demo gone).
- Paige (64 matches, 2,220 casts): her own barrier on 0.52 of the both-hit casts (teammate 0.33, none 0.27).
  plot_armor_self = 0.52 draws each cast on her with that chance (else nothing for her, cooldown spent). With a Paige
  corr + item row refit, split-half (2 draws) vs a plain refit of the same half: per-source 0.0104 -> 0.0107 / 0.0078
  -> 0.0085, mix 0.0060 -> 0.0060 / 0.0045 -> 0.0050; Paige sim_vs_win (27k + 37k) within 0.433 -> 0.423. Not kept.
  Her mix was already 0.01: the bonus only lasts while a 125 barrier holds, so it moves her gun little.
- Solomon (59 matches, 2,499 casts): his own barrier on 0.41 of the both-hit casts (teammate 0.32). knight_self = 0.41
  with a Solomon corr + item row refit, split-half (4 draws): per-source 0.0431 -> 0.0416 / 0.0410 -> 0.0381, mix
  0.0302 -> 0.0295 / 0.0208 -> 0.0217; but Solomon sim_vs_win within 0.523 -> 0.513 (all 0.495 -> 0.485) against the
  same plain refit (= main's 0.523). Not kept.
- Left: Baba's Brew is 1.53x under on the fresh sample (real 0.123 of her damage vs 0.076), but that is the 11-05 brew
  rework (random-order brews, no FireLockTime), not teammates.

## Post-hotfix replay decode (2026-11-07, no model change)

The ally-targeted abilities thread (#224) saw replays of matches after the 11-05 hotfix (match id > ~132.0M) decode no
hero ability entities (only Slide and a few movement tables had rows) and fell back to older ids. Re-checked on
2026-11-07 ~03:00 UTC+1 with scripts/fight_patterns/demo_check.py (counts every ability table's rows per owner pawn
and names the heroes by ability id):

- Post-hotfix Phantom+ matches 132000503, 132002151, 132124778, 132520198, 132531881, 132541466, 132551079: every one
  decodes all 12 heroes' ability entities, 51-63 hero ability tables with rows, DamageEvent ability ids filled at the
  same rate as before (~60%), the same as pre-hotfix 131881563. The exact #224 Paige query (ally_target.py fetch,
  Bookworm_KnightBarrier) returns 38-71 casts per match; fetch_replays.py's query + replay_openers.load_replay finds
  all 12 heroes with normal cast counts (71-229 per hero).
- The demo schema (/v1/matches/demo/schema) is identical before and after the hotfix (998 tables, same columns), so no
  table or column was renamed; ability ids (m_nSubclassID) still map to our heroes.
- So the empty decode was upstream and transient (the API's parser behind the hotfix's entity data for a while); there
  is no fix needed in our readers, and ability studies can use post-hotfix replays again.
- Gotcha that can keep a broken result alive: the API dedupes identical (match_id, query, format) submissions and hands
  back the cached result (second submit returns 200 with the first job id). A query first run while decoding was broken
  returns the broken result again. demo_query.run(..., fresh="tag") or env DEMO_QUERY_FRESH=tag appends a SQL comment
  so a new job runs; demo_check.py takes --fresh TAG. If a match shows 0 heroes, rerun it with --fresh before
  concluding the decode is broken.
- Not all post-hotfix ids have demos (132252985: 404 "No demo available"); skip those as before. A job can also fail
  on Valve's download ("error decoding response body", 132520198 once, fine on another run): retry later.

## Lady Geist's Essence Bomb tier after the 10-30 buff (2026-11-07)

Audit on 2,939 fresh post-11-05-hotfix Phantom+ matches (match id > 132.0M, copy at
/mnt/project-files/sim/validation/post_hotfix_2026-11-07_sample.jsonl.gz): overall 0.0191; furthest Lady Geist 0.042
(156 players: Soul Exchange 1.43x and Essence Bomb 1.29x under, melee 0.59x over), Nurse 0.038, Yamato 0.034.

- Bigger sample: 3,202 Phantom+ matches with a Geist since 10-31 (metadata endpoint with include_player_info, filter
  hero_id 4; /mnt/project-files/sim/validation/geist_post_2026-11-07_sample.jsonl.gz). There Geist was 0.025 (1,089
  players): Essence Bomb 1.20x under, Life Drain 0.96, Malice 0.95, Soul Exchange 1.14, melee 0.62. Pre-10-30 Geists
  (geist_sample) had Essence Bomb at 0.92, so the gap came with the 10-30 hotfix (EB spirit scaling 1.22 -> 1.35).
- Mechanism: real Geists now level Essence Bomb further (scripts/ability_order.py --check: real mean tier 1.93 / 2.32
  / 2.59 at 30 / 60 / 90% vs the popular order's 2.00 / 2.00 / 2.04, which never takes the tier-3 puddle), and real
  share of Essence Bomb rose 0.16 -> 0.20. With only the players' real tiers in the audit (new AUDIT_TIER_HEROES what-if,
  no refit) Essence Bomb reads 1.01 and Life Drain 1.01; per-source distance 0.048 -> 0.027, mix 0.025 -> 0.017.
- Fix: Lady Geist in fight.ORDER_HEROES (searches use her median order from the 3,202 matches, Essence Bomb tier 3
  first; the audit gives her players their real tiers), corrections refit (EB 0.944 -> 0.957, LD 1.536 -> 1.558,
  Malice 1.227 -> 1.190: the order explains the gap without moving them).
- Split-half (even / odd match ids, 3 fit rounds on one half, 4 audit draws on the other) against a plain corr refit of
  the same half on the popular order: per-source 0.0305 -> 0.0294 and 0.0252 -> 0.0221, mix 0.0178 -> 0.0173 and
  0.0180 -> 0.0178. Kept.
- Melee: melee_audit_fit.py --split "Lady Geist" on the same sample held both halves (mix 0.018 -> 0.009, 0.015 ->
  0.008): rate 0.0349 -> 0.0214 (real melee share 0.022).
- Result: Geist on the 3,202-match sample 0.025 -> 0.008; on the fresh all-hero sample 0.042 -> 0.023, overall 0.0191
  -> 0.0190, no other hero moved by 0.002. sim_vs_win Lady Geist (27k + 37k, post-hotfix pools 10-31..11-05, repo
  edges): within slot and tier 0.362 -> 0.394, all items 0.346 -> 0.371.
- Left: Soul Exchange ~1.1x under and Tankbuster 1.3x under on Geist; Nurse (0.038, items Toxic Bullets 1.6x / Quicksilver
  1.8x under) and Yamato (0.034) next on the fresh audit.

## Buy rate in the overall score (2026-11-07, buy_rate.md)

- Items the hero's players seldom buy count slightly less: overall_search.buy_value, min(1, share / 0.1) ^ 0.003 per
  held item (share of the hero's same-slot same-tier holdings in the bracket's pools), at most -1.4%.
- The shipped edges' rare-pick prior uses buy shares, so the usual sim_vs_win jumps (within 27k 0.392 -> 0.439, 37k
  0.371 -> 0.422) by construction. Fair check, raw edges from alternate days (sim_vs_win_raw.py): +0.003 to +0.005 on
  both day halves, both budgets, both hero halves. Rare-pair gain shrinkage lowered it, not kept.

## Seven on fresh matches: Storm Cloud's lightning strike (2026-11-07)

Audit on the 2,939-match post-11-05-hotfix Phantom+ sample (633 Sevens): mix 0.019, per-source 0.031, the biggest
single gap a real source the sim never had: citadel_ability_gigawatt_lightning_strike, 1.2% of real Seven damage
(637 of 669 Sevens; correlates with Storm Cloud 0.51, the next ability 0.28; first seen before Storm Cloud 3 times).
It is Storm Cloud's opening strike (LightningStrikeDamage 75 + 0.5 spirit), which the API books under its own class
while the sim booked it as Storm Cloud, so Storm Cloud's factor was fitted on cloud + strike vs the cloud alone.
- The sim landed it every cast: under its own label (gigawatt.py "Storm Cloud (strike)", landing_rates.ALIASES) it read
  real/sim 0.45. 229 replay Storm Clouds (fight_length raw: one hit 2-4.5x the cloud's tick size in its first 2.5 s)
  have 0.43 strikes per cast, so gigawatt.STRIKE_HIT 0.43 (audit strike real/sim 1.05 before any refit).
- Seven corrs refit on the fresh sample (ability_corr_heroes --split, kept: held-out better on both halves): Lightning
  Ball 0.778 -> 0.856, Static Charge 0.47 -> 0.515, Power Surge 2.06 -> 2.016, Storm Cloud 0.31 -> 0.342 (the cloud
  alone is 1.09x under once the strike is its own source). Fresh mix 0.019 -> 0.011, per-source 0.031 -> 0.008.
- sim_vs_win, Seven (post-hotfix pools, 27k + 37k): within slot and tier 0.368 -> 0.384, all items 0.318 -> 0.333.
  Raw day-half edges (sim_vs_win_raw): 27k +0.012 / +0.015, 37k -0.001 / +0.001.
- Left: Seven melee 0.82x real (0.3% of his damage), Escalating Exposure 0.94x.

## Abilities the 10-30 and 11-05 hotfixes changed: stale fits (2026-11-07)

The two hotfixes changed 53 abilities on 27 heroes (diff of data/game/abilities.json at a56e2d09 and 80097880).
Damage numbers flow into the sim from the game data by themselves; what goes stale is hand-coded timing and the
fitted length_corr rows. Whole-match audit on the 4,103 post-11-05 Phantom+ matches (post_hotfix_2026-11-07 +
post_hotfix_2026-11-07b_new), real/sim of each changed ability on the 16 heroes not refit since the hotfix: most
are within ~7%; off by more: Baba's Brew 1.47 (0.82 on the old sample), Shiv's Killing Blow 0.78 (1.02),
Venator's Ira Domini 1.16, Victor's Aura of Suffering 0.84, Billy, The Doorman, Wraith, Warden, Danny, Graves,
Celeste 10-25%.

- Baba's Brew: the hotfix replaced the fixed brew (FireLockTime 4.5 s) by barrier / silence / burn windows of 1.6 s
  in a random order; the sim fell back to 4.5 s. baba.brew_wait: half the other two windows (1.6 s) before each
  throw after the first. Barely moves the audit (1.47 -> 1.45: the 28 s cooldown sets the casts in a 20 s duel).
- ability_corr_heroes --split on the 11 heroes (3 rounds a half): kept Shiv, Venator, Wraith, Warden, Danny; Baba's
  sources halved on both halves but mix +0.013 on one, so Baba's Brew alone (--skip the rest): sources
  0.055 -> 0.026 / 0.057 -> 0.036, mix 0.023 -> 0.013 / 0.020 -> 0.009, kept. Billy, Victor, Graves, Celeste failed
  the mix check, The Doorman was flat on one half.
- sim_vs_win per hero (local post-hotfix pools, 27k / 37k within slot and tier, shipped edges): Venator
  -0.003 / -0.005, Wraith -0.002 / +0.001, Warden -0.001 / -0.001: not shipped. Shipped Shiv (+0.000 / +0.000),
  Danny (+0.002 / +0.004), Baba (+0.001 / +0.001); the three together 0.419 -> 0.422 / 0.385 -> 0.389 (both
  match halves up), raw day-half edges 27k +0.001 / +0.001, 37k +0.002 / +0.003.
- Rows: Shiv Killing Blow 4.13 -> 3.19 (Serrated Knives 1.73 -> 1.77, Slice and Dice 1.94 -> 1.97); Danny Chimera
  Mk1 2.84 -> 3.21, Jettison Fuel 1.38 -> 1.26, Strix Salvo 1.53 -> 1.58; Baba's Brew 1.78 -> 2.58.

## Rem's Lil Helpers damage (2026-11-07)

Fresh audit on 4,952 post-hotfix Phantom+ matches (post_hotfix_2026-11-07 + 07b + 849 new matches id > 132865903,
`/mnt/project-files/sim/validation/post_hotfix_2026-11-07c_new_sample.jsonl.gz`): Rem had the largest per-source gap
(0.040; Vindicta 0.039, Venator/McGinnis 0.038). Part of it: Lil Helpers deals 1.4% of Rem's hero damage in real games
(every Rem has some) and the sim had none. Replays (25 fight_length matches, ability id 536278136): ~17 short bursts a
match of ~16 damage after resists (2 ticks of 2-15), about one `Damage` (20) each.

- familiar.LilHelpers: each follow also deals one `Damage` spirit hit when the target is within `AuraRadius`
  (p_in); HELPER_DAMAGE switches it. New Rem row "Lil Helpers" in landing_rates_mech.json, length_corr fitted by
  ability_corr_heroes --split with Pillow Toss / Naptime skipped (held both halves: sources 0.0400 -> 0.0366 /
  0.0386 -> 0.0347, mix 0.011 -> 0.006 / 0.019 -> 0.019). length_corr 5.3: real helpers follow all match, a duel
  gets about one follow.
- Refitting Pillow Toss / Naptime too halved per-source but made mix worse by 0.001-0.003: not kept. Rem item rows
  (Decay 0.81, Scourge 1.9, Torment Pulse 1.56, Spirit Burn 2.3): split-half per-source better but mix worse by
  0.002 / 0.007: not kept. Melee rate refit (melee_audit_fit --split) held: 0.0373 -> 0.0337.
- Rem whole sample: mix 0.015 -> 0.011, per-source 0.040 -> 0.032, Lil Helpers real/sim 1.00.
- sim_vs_win Rem (27k + 37k): within 0.468 -> 0.486, all 0.429 -> 0.446; sim_vs_win_raw day halves 27k +0.003 / -0.002,
  37k +0.002 / -0.001 (flat).

## McGinnis' Heavy Barrage; Vindicta and Venator refits rejected on sim_vs_win (2026-11-07)

Next three heroes by per-source gap on the same 4,952-match post-hotfix sample (see "Rem's Lil Helpers damage").
Per-hero samples cut from it (matches with the hero); ability_corr_heroes --split, then sim_vs_win (27k + 37k,
the three heroes) and sim_vs_win_raw with one hero's rows spliced into the base rows at a time.

- McGinnis (per-source 0.038, mix 0.018): Heavy Barrage real/sim 1.30. Its real share is 0.174 of McGinnis' hero
  damage now vs 0.136 when it was last fitted (no hotfix change to it: players use it more). Split-half held
  (sources 0.034 -> 0.015 / 0.041 -> 0.015, mix 0.023 -> 0.013 / 0.013 -> 0.015). length_corr Heavy Barrage
  4.84 -> 6.68, Spectral Wall 1.94 -> 2.25, Mini Turret 3.47 -> 3.49. Whole sample mix 0.018 -> 0.007, per-source
  0.038 -> 0.008. sim_vs_win_raw day halves 27k +0.001 / +0.003, 37k +0.002 / -0.003: kept.
- Vindicta (0.039): Crow Familiar 0.77, Assassinate 1.23, no hotfix change (stale fit). Full refit held split-half
  (0.036 -> 0.013 / 0.041 -> 0.011, mix better) but sim_vs_win_raw fell on all four splits (-0.001..-0.006): not
  kept. Crow-only refit failed split-half mix.
- Venator (0.038): Ira Domini 1.15 and its stakes 1.24 under since the 10-30 BonusDamage nerf 115 -> 95, Grenade
  0.85 over. Full refit held split-half (0.038 -> 0.011 / 0.042 -> 0.016) but sim_vs_win_raw 27k -0.003 / +0.003,
  37k -0.014 / +0.008 (as in "Abilities the 10-30 and 11-05 hotfixes changed"): not kept. Ult-only refit failed
  split-half mix.

## Venator's unblessed stakes are booked under Ira Domini (2026-11-07)

Venator's ult read under real since the 10-30 hotfix (crossbow 1.24x, Ira 1.15x), and two plain refits lowered
sim_vs_win. The hotfix itself is not the cause: it cut Bonus Damage 115 -> 95 but raised its per-boon growth
3.0 -> 3.6, and replays show real blessed hits as big as before (median by minute within a few %) and stakes per cast
unchanged (104 pre-hotfix fight-length replays vs 62 fresh post-hotfix Venator replays, fetch_fights --ids).

By phase (phase_mix, post-hotfix 4,952 matches) the ult was 1.67x under at 30% of the match and fine later. Two causes:
- Booking: before T3 the game books an unblessed stake under ability_priest_weaponswap; only the blessed (final)
  stake goes to citadel_weapon_priest_crossbow. Replays joined with the players' ult upgrade times: tier 0-2 casts
  have ~1.4 stake hits with only an Ira event and ~0.6 with crossbow + blessed; tier 3 casts 0.03 Ira-only. The sim
  booked every stake as crossbow (early crossbow 0.118 vs real 0.103, Ira 0.093 vs 0.157). priest.BOOK_UNBLESSED books
  them as "Ira Domini" with the stakes' own landing factor (new Engine.damage book_only: a relabel, no second factor).
- Tiers: real Venators have Ira tier 3 at 30% of the match in 38% of player-matches vs 18% on the popular order;
  Venator joins fight.ORDER_HEROES (median order, real tiers in the audit).

Refit (ability_corr_heroes --split, Venator only): Grenade 0.866 -> 0.766, Ira 1.908 -> 2.43, stakes 0.918 -> 1.45.
Held-out per-source 0.040 -> 0.015 / 0.037 -> 0.012, mix 0.020 -> 0.014 / 0.018 -> 0.014. Against the same refit
without the mechanic (fair base) whole-match is flat (0.0151 vs 0.0156, 0.0122 vs 0.0113; mix equal or better), but by
phase the summed source gap drops 0.13 -> 0.05 at 30%, 0.035 -> 0.019 at 60%, 0.021 -> 0.017 at 90%.
sim_vs_win_raw (Venator rows spliced into an all-hero base): 27k -0.0002/+0.0002, 37k -0.0008/+0.0005 (flat; the
plain refit was -0.014); shipped within 27k 0.4382 -> 0.4378, 37k 0.4129 -> 0.4121.

## Vindicta's Crow Familiar bleeds on real target health (2026-11-07)

The fresh post-hotfix audit (4,952 Phantom+ matches) had Crow Familiar 1.3x over (real/sim 0.77) and a plain Vindicta
refit lowered sim_vs_win_raw. Replays (49 matches with Vindicta in fight_length/raw + replay_damage, 1,750 crow hits,
ability id 2048438176; events chained per attacker-victim at 1 s ticks):
- Impact then 5 ticks (7 at T3), each ~2.4% of the target's health at the tick, as the sim has. Hits per cast 1.08.
- The target sits at 0.61 / 0.57 / 0.52 of max health at the ticks (lane / mid / late, by Vindicta's net worth); the
  sim's duel target at 0.76 (it opens on a full-health foe). Per hit the sim's bleed was 2.4x the impact, real 1.5x.
- Real bleeds also end early without a kill: per-tick chance 0.037 / 0.099 / 0.130 (16% / 36% / 43% of hits cut
  short, the victim alive and still being hit), mostly on mobile targets (Vyper, Mina, Rat King, Pocket, Calico cut
  0.7-0.9 of bleeds; Bebop, Kelvin, Billy ~0.1). Real ticks per hit 4.2 / 3.6 / 3.3, sim 4.6.

hornet.BLEED_CURRENT (on): ticks on Fighter.item_hp (real entry deficit + third parties' damage, as Tankbuster/Decay and
Stalker's Mark). Vindicta mix 0.020 -> 0.013, per half 0.016 -> 0.009 and 0.025 -> 0.017 (sources 0.041 -> 0.038,
0.037 -> 0.033), Crow 0.77 -> 0.82. sim_vs_win_raw (Vindicta, 27k/37k x day halves): -0.0006 / +0.0005 / -0.0016 /
+0.0030. hornet.BLEED_BREAK (opt-in, OFF): the early breaks as an expected value per tick. With both, Crow 0.96 and
the bleed share of crow damage matches real (0.61), but sim_vs_win_raw fell on all four splits (-0.006 / -0.011 /
-0.002 / -0.007), mostly spirit items (Mystic Expansion, Extra Spirit) losing value whose real edge is high. A
Vindicta corr refit on top of BLEED_CURRENT failed the split-half mix (+0.003 on one half): no refit.

## Nurse's Quicksilver Reload follows her Leech Therapy casts (2026-11-08)

Fresh audit on 5,462 post-hotfix Phantom+ matches (the 4,952 of 2026-11-07 + 510 newer, after PRs #238-#241): Nurse
had the widest mix gap (0.044; per-source ranking Billy 0.047, Geist 0.045, Nurse 0.044, Victor/Apollo 0.042). Items
0.091 real vs 0.061 sim: Quicksilver Reload 2.2x under (226 holders, per gun and per total damage alike) and Toxic
Bullets 1.5x under.

Quicksilver is imbued on Leech Therapy (in 235 replays with a Nurse, 481 of 483 procs land in the same tick as a leech
hit) and spends one charge per cast. A leech deals a formula-sized stream per victim (median 136 over 4.6 s, mean 165;
1.16 victims per cast; scripts/mechanics/nurse_quicksilver.py), but the sim's Leech factor (landing x length_corr)
is 2.26: it stands for about twice the casts the sim's cadence lands, not bigger leeches, so Quicksilver read
~1 / factor under, the Splatter / Mystic Burst case (items_fx.LANDING_PROCS). Leech Therapy joins LANDING_PROCS and
ImbueCharge scales the charge damage by the hit's landing above 1 (IMBUE_LANDING_PROCS, on). Then Nurse's item rows
refit (item_landing_heroes.py --hero; Toxic Bullets 0.616 -> 0.887, new Quicksilver row 0.955, Ricochet stays at the
0.25 floor; the Decay row kept).

Split-half (even / odd match ids, Nurse players): the mechanic alone 0.048 -> 0.037 and 0.039 -> 0.027 (no fit);
item rows fit on one half, audited on the other, 0.037 -> 0.031 and 0.027 -> 0.015. Full sample: Nurse mix
0.044 -> 0.022, per-source 0.044 -> 0.025, Quicksilver 2.19 -> 1.00, Toxic Bullets 1.50 -> 1.11. sim_vs_win_raw
(Nurse spliced into a full base run, 27k/37k x day halves): +0.0002 / +0.0002 / -0.0001 / -0.0002 (flat).

## Billy's basic melee feeds Blasted (2026-11-08)

Next on the fresh post-hotfix audit (5,462 matches) after Nurse: Billy (1,646 players, per-source 0.047). His gun read
0.178 of his damage vs real 0.195 (1.12x under in mid and late game by phase_mix.py), Bashdown 0.354 vs 0.327 and
Blasted 1.36x under with its length_corr at the 10 cap. Blasted's passive reloads BulletsReloadedPerLightMeleePct
(35%) of the clip per light melee (100% heavy) and, while active, each melee extends the window and adds max health,
but punkgoat.py only ran it on Bashdown's melee, from when the engine had no melee rotation; Billy's rotation melee
(20% of his damage) never reloaded or extended. punkgoat.ROTATION_MELEE (on): rotation melee hits call Blasted's melee
effects by the hit's expected weight (fractional reloads add up to whole bullets).

Billy mix 0.023 -> 0.011, per-source 0.047 -> 0.034, gun 0.178 -> 0.190; per match half 0.023 -> 0.011 and
0.022 -> 0.010 (no fit). An ability corr refit on top (ability_corr_heroes --split) halved the held-out sources but
put the mix +0.005 on one half: not kept. sim_vs_win_raw (Billy spliced, 27k/37k x day halves): +0.0000 / +0.0000 /
-0.0001 / -0.0001.

## Lady Geist swaps with fresh enemies (2026-11-08)

Geist (303 players, per-source 0.045): Soul Exchange 0.112 of her damage vs real 0.138, 1.1-1.2x under at every
phase. The sim's swaps are the right size (loss 0.48 of the target's max health vs real 0.48-0.52) but too few. In
260 replays (scripts/mechanics/swap_targets.py, 134 swaps) only 32% of real swaps go to the hero Geist was mostly
hitting in the 5 s before and 49% to one she hadn't hit at all, sitting at 0.94 of its health (26% untouched by
anyone). The duel has only its own target, already at 0.78 when she swaps, so the real-size gap she waits for
(ghost.SWAP_GAPS, median 0.6) opened late. Mechanics.swap_fresh (on): in a fight with another enemy near
(nearby_enemies, at most 1 as a chance drawn per fight) the swap can go to a fresh enemy at ghost.FRESH_HP 0.94 once the
duel target's gap is short of the drawn one; it is booked as damage to other heroes (splash, as Ricochet), Geist takes
the 0.94, and the T2 silence doesn't land on the duel's target. One fresh swap per fight.

Geist mix 0.018 -> 0.012, per-source 0.045 -> 0.027, Soul Exchange 0.112 -> 0.141 (real 0.138); per match half mix
0.011 -> 0.012 / 0.025 -> 0.016, sources 0.036 -> 0.019 / 0.057 -> 0.037 (no fit).
sim_vs_win_raw (Geist spliced, 27k/37k x day halves): -0.0002 / -0.0000 / -0.0000 / -0.0000 (flat). No refit: Soul
Exchange skips its landing factor (swap_full), so there is nothing to refit for it.

## Victor's item rows refit on post-hotfix holders (2026-11-08)

Victor (per-source 0.042 on the fresh post-hotfix audit): Escalating Exposure read 1.33x over on 883 holders (real/sim
0.755). His item rows (data/item_landing.json) were fitted on 102 holders before the hotfix; refit on the fresh sample
(item_landing_heroes.py --hero Victor): Escalating Exposure 0.473 -> 0.359, Torment Pulse 0.599 -> 0.579, new rows for
Mercurial Magnum, Phantom Strike, Scourge, Siphon Bullets and Spirit Burn. Split-half (fit on one match half, audit the
other): mix 0.023 -> 0.015 / 0.021 -> 0.020, sources 0.044 -> 0.039 / 0.039 -> 0.036. Whole sample mix 0.020 -> 0.017,
per-source 0.042 -> 0.037. sim_vs_win_raw (Victor spliced, 27k/37k x day halves): +0.0002 / -0.0001 / -0.0000 /
-0.0000 (flat).

Tried and dropped: Shocking Reanimation's revive as an expected value booked at fight start (the sim's duel rarely
sees an ally die). The ult went to 0.090 of his damage vs real 0.063 and mix 0.020 -> 0.026; refitting only the ult
still left it at 0.080. His late ult (2x under at 90% by phase_mix.py) stays open.
## Yamato refit on 7,687 post-hotfix matches (2026-11-08)

Audit of main (7262f7e) on the 2,939-match post-11-05 sample: overall 0.0176; furthest Yamato 0.034 (Power Slash 1.08x
under, melee 0.87x and Torment Pulse / Mystic Shot / Stalker 0.8-0.9x over), Apollo 0.030, Lash 0.029.

- Sample: every Phantom+ match with a Yamato since 10-31 (metadata endpoint, include_player_info, hero_id 27): 7,687
  matches, /mnt/project-files/sim/validation/yamato_post_2026-11-08_sample.jsonl.gz.
- Real ability order (again): the popular order keeps Power Slash at tier 0 until late (real tier 1.56 / 2.41 / 2.65 at
  30 / 60 / 90%; median order 1.78 / 3.00 / 3.00). Split-half (even / odd match ids, 3 fit rounds, 2 held-out draws)
  against a plain refit of the same half: corr-only, mix better both halves (0.0165 -> 0.0155, 0.0230 -> 0.0185) but
  per-source worse both (0.0159 -> 0.0188, 0.0220 -> 0.0228); with item rows refit in both arms, per-source even
  (0.0096 -> 0.0093, 0.0138 -> 0.0137) and mix worse both (0.0075 -> 0.0105, 0.0130 -> 0.0135). Not kept (as on
  2026-11-06): her corrs (Power Slash 3.8) make up for the order and the search keeps the popular one.
- Plain refit (ability corrs + per-hero item rows, 3 rounds) against main on the held-out halves: per-source 0.0267 ->
  0.0138 and 0.0227 -> 0.0096, mix 0.0255 -> 0.0130 and 0.0215 -> 0.0075. Shipped: Power Slash 3.786 -> 3.857, Flying
  Slash 0.660 -> 0.715, Crimson Slash 1.030 -> 1.022, Yamato item rows refit (Cold Front 0.677 -> 0.566 on 498 holders,
  Arctic Blast row added, Melee Charge / Crushing Fists rows back to pooled). The fit drifts because her spirit builds
  keep growing (the 11-06 refit was on games before 11-05).
- Melee rate: melee_audit_fit --split did not hold (0.007 -> 0.008 one half), unchanged.
- sim_vs_win Yamato (27k + 37k, post-hotfix pools): within slot and tier 0.408 -> 0.411, all 0.337 -> 0.340.

## Solomon's Setup Bishop hits and Checkmate executes from replays (2026-11-08)

Solomon (per-source 0.034 on the fresh post-hotfix audit, 5,767 Phantom+ matches; 2nd after Vindicta) had the largest
fitted corrections in the sim (Setup Bishop landing 0.28 x corr 5.0, Develop Queen 0.19 x 9.5), a sign of missing
damage pieces. Replays (92 Solomon matches, DamageEvents from scripts/mechanics/ally_target.py, spirit power from the
API; scripts/mechanics/solomon_bishop.py):

- Setup Bishop hits fall in two sizes: ~25% at ImpactDamage (70 + 2.0 x spirit; its scale is "movedamagesf", the move
  passing through) and ~75% at Damage (25 + 0.85 x spirit, "tiledamagesf", the diagonal squares), 2.95 square hits per
  move hit, no DPS-sized ticks. The sim dealt Damage on the move and the squares as a DPS DoT (DoT ticks don't proc
  Mystic Burst / Tankbuster). Now (chessmaster.BISHOP_REAL): the move deals ImpactDamage, then TILE_HITS separate square
  hits of Damage at spirit accuracy.
- Checkmate: 113 of 162 queen kills left the target hp the hit didn't take (median 220) = executes, yet no queen hit is
  execute-sized: the game books only the queen hit. The sim booked hp + barrier + 1 as "Checkmate" damage (1.3% of
  Solomon's damage, with procs and lifesteal). Now (CHECKMATE_UNBOOKED, Engine.damage(unbooked=True)) it kills
  without booking damage, procs or lifesteal.

Solomon refit (3 rounds ability_corr_heroes.py + 2 rounds item_landing_heroes.py --hero Solomon): bishop corr 5.02 ->
3.69 (landing x corr now 1.03), queen 9.47 -> 8.90; item rows: Mystic Burst row dropped (now reads 1.09), new Alchemical
Fire / Escalating Exposure / Mystic Reverb rows. Whole sample: per-source 0.034 -> 0.021, mix 0.024 -> 0.023,
Tankbuster 1.28 -> 1.14 under, Mystic Burst 1.43 -> 1.09. Split-half against the old model refit the same way: mix
0.022 -> 0.022 / 0.026 -> 0.022, per-source 0.0386 -> 0.0390 / 0.0408 -> 0.0322 (bishop alone: mix better both halves,
per-source -0.001 / +0.001). sim_vs_win_raw (Solomon spliced into the full base, 27k/37k x day halves): +0.0002 /
-0.0002 / +0.0002 / -0.0003 (flat; Solomon alone 27k up both halves, 37k down both). Spirit Burn stays ~1.6x under
(once per 20 s, team fights; per-hero rows are capped at 1).

## Kelvin refit on post-hotfix matches; his Reverb imbue checked (2026-11-08)

Kelvin (per-source 0.030, mix 0.027 on the fresh post-hotfix audit, 1,126 players): Mystic Reverb 2.4x over, Arctic
Beam 1.08x under, melee 1.25x over. Replays of 52 post-hotfix Reverb holders (scripts/mechanics/kelvin_reverb.py, raw
/mnt/project-files/analysis/work/kelvin_reverb): real Kelvins imbue Reverb on Frost Grenade (381 echoes follow a grenade
hit on the victim 3 s earlier, 69 a beam), the sim on Arctic Beam (highest listed damage). The grenade override made
Reverb read further over (each grenade crosses MinimumDamage, and the echo's current-health bonus, kept on in #221, is
not in real echoes) and was worse held-out on both match halves, so it is not used.

Kelvin refit instead (3 rounds ability_corr_heroes.py + 2 rounds item_landing_heroes.py --hero Kelvin): Arctic Beam
corr 0.485 -> 0.523, Frost Grenade 0.622 -> 0.610, item rows refit on 1,126 players (new Alchemical Fire and Decay rows).
The fit's Mystic Reverb row (0.25, the floor) is left out as in #206: with it mix 0.027 -> 0.011 but sim_vs_win_raw
(Kelvin spliced into the full base) -0.0005 / -0.0004 / -0.0000 / +0.0000; without it mix 0.027 -> 0.020, per-source
0.030 -> 0.019, sim_vs_win_raw -0.0000 / +0.0000 / +0.0001 / +0.0002. Split-half without the Reverb row, held-out vs
main (fitted on both halves): mix 0.031 -> 0.028 / 0.025 -> 0.016, per-source 0.033 -> 0.025 / 0.028 -> 0.015.
## Lash's Quicksilver Reload follows his Flog casts (2026-11-08)

Next after Yamato on the post-11-05 audit (main 7cb72ed, 2,939 matches): Lash 0.029 (1,177 players): abilities over
(Ground Strike 0.90x, Flog 0.90x per gun), Quicksilver Reload 1.49x under, Mystic Burst 1.11x under, melee 0.80x over.

- Lash imbues Quicksilver on Flog (fight_patterns replay_imbue 0.98). Flog's factor (landing x length_corr) is 1.37.
  Replays (scripts/mechanics/lash_quicksilver.py, 260 in analysis/work/fight_length/raw, 73 Quicksilver Lashes): a
  Flog hits 1.17 heroes per cast at a formula-sized hit (median 138), Quicksilver procs on 0.95 of Flog casts (2,242 of
  2,271 procs land with a Flog), real Quicksilver / Flog damage 0.235, the sim's ~0.6x that. As with Nurse's Leech
  Therapy (#242) the factor stands for more casts than the sim's cadence lands, each spending a charge (Quicksilver
  18 s charge < Flog 26 s cooldown) and, Flog hits not being DoTs, each releasing Mystic Burst / Tankbuster charge:
  Flog joins items_fx.LANDING_PROCS. Alone (no refit): Lash 0.029 -> 0.017, Quicksilver 1.06x, Mystic Burst 0.97x,
  Tankbuster 0.85x (its row then refits).
- Sample: every Phantom+ match with a Lash since 10-31, 11,190 matches,
  /mnt/project-files/sim/validation/lash_post_2026-11-08_sample.jsonl.gz.
- Split-half (even / odd match ids, corr + item rows 3 rounds on one half, 2 draws on the other) against the same refit
  without the change: per-source 0.0148 -> 0.0093 and 0.0181 -> 0.0113, mix 0.0145 -> 0.0075 and 0.0175 -> 0.0100.
  melee_audit_fit --split held too (rate 0.0357 -> 0.0297).
- Shipped: Flog in LANDING_PROCS; corrs Ground Strike 1.605 -> 1.514, Flog 0.995 -> 0.919, Death Slam 1.765 -> 1.761;
  Lash item rows refit (Tankbuster 0.868 on 9,309 holders, Spirit Burn, Siphon, Toxic, Alchemical Fire ... rows added;
  the fitted Mystic Reverb row, 0.334, left out while Reverb waits on Tyler); melee rate 0.0297.
- Result on the Lash sample (9,915 players): mix 0.023 -> 0.006, per-source 0.025 -> 0.009; on the 2,939-match sample
  0.029 -> 0.009. sim_vs_win Lash (27k + 37k, post-hotfix pools): within slot and tier 0.459 -> 0.460.

## Per-cast item procs across heroes (2026-11-08, no model change)

After Nurse's Leech Therapy (#242) and Lash's Flog (#248), where an ability's landing x length_corr above 1 stood for
more casts than the sim's cadence lands (each spending a Quicksilver Reload charge, items_fx.LANDING_PROCS), every
hero was checked for the same miss on the audit of main cd066e1 (2,939 post-11-05 matches) and in replays
(scripts/mechanics/ability_procs.py, 260 in analysis/work/fight_length/raw).

- Imbued abilities (fight_patterns "imbue") with a factor above 1: Mina's Rake 1.85, Lash's Flog 1.27 (listed), McGinnis'
  Mini Turret 1.22, Rem's Pillow Toss 1.10, Mo & Krill's Scorn 1.06, Yamato's Power Slash 1.04; the rest are below 1,
  and Quicksilver reads near 1 on every hero with 100+ holders (Vindicta 0.97, Infernus 0.97, Warden 1.00, Nurse 1.02,
  Vyper 1.05, Wraith 1.07, Mo & Krill 1.07) except Mina 0.86 and Lash 1.25 (1.16 on the 9,915-player Lash sample).
  Mercurial Magnum 0.97-1.16. So a factor below 1 (misses, fewer casts) is right to leave the charge whole.
- Mina: Rake hits 1.08 heroes per cast, once each, formula-sized (median 235), and Quicksilver procs with 0.98 of Rakes,
  0.92 per cast; yet Quicksilver reads over (0.86 on 1,103 holders, her row 0.854), the opposite of the miss: listing
  Rake would push it further over. Rake's 16 s cooldown is under Quicksilver's 18 s charge, so extra casts can't add
  procs. Her rows are a plain refit (left to the per-hero audit).
- Mystic Burst / Tankbuster releases from any ability with landing > 1.05 and factor > 1.1: Shiv's Slice and Dice
  (2.14) releases almost none (77 Mystic Burst, 11 Tankbuster procs in 88 Shivs); Violet's Abstract Landscape (1.75)
  sets off only 0.31 of her Tankbuster procs (already 1.29 hits per hero, #235); Lash's Ground Strike (1.70, 1.18
  heroes per cast) 0.39 of his, with Tankbuster at 1.01 and Mystic Burst 1.12 (listing it would push Tankbuster ~1.3x
  over). Venator's Consecrating Grenade is a DoT. No other hero shows the signature; nothing listed.

## Haze Lucky Shot on Fixation, Ricochet / Split Shot side hits take item_landing (2026-11-08)

Fresh audit (post-hotfix 07/07b/07c/08 samples + 305 new matches, 5,767 in all) with Apollo, Yamato, Lash, Vindicta,
Kelvin and Mina left to other threads: Haze was furthest off (per-source 0.030), Lucky Shot read 1.69x under and
Ricochet ~0.7 (over) on her and every other holder.

- Lucky Shot (replays, scripts/mechanics/haze_lucky.py, 41 post-hotfix Haze holders): 7,625 procs vs 0.25 x (14,610 gun
  and Bullet Dance hits + 15,020 Fixation hits) = 7,400, so Fixation's bonus rolls Lucky Shot as its own hits
  (haze.LUCKY_FIXATION). Bullet Dance bullets now crit off their own size, not the last gun bullet's.
- Ricochet: real bounces (0.275 procs per gun hit, 0.6 of the hit) match the sim's, but mechanics._splash skipped the
  item's item_landing factor, so its per-hero rows did nothing and item_landing_heroes.py had pushed them to the 0.25
  floor (Wraith, Infernus, Nurse ...). Side hits now take the factor (mechanics.SPLASH_ITEM_LANDING); Ricochet and Split
  Shot rows refit for the 14 heroes that hold them (two full-audit rounds; Mina's new row left out while her thread
  refits her), Haze corr + item rows refit.
- Haze (3,327 players): per-source 0.030 -> 0.007, mix 0.012 -> 0.010; Lucky Shot 1.69 -> 1.24, Ricochet 0.70 -> 1.03.
  Split-half (fit even / audit odd and back, against the same refit without the change): per-source better on both
  halves. sim_vs_win_raw over the 15 changed heroes spliced into main: +0.0009 / +0.0005 / +0.0004 / +0.0001.

## Holliday's melee rate refit on post-hotfix matches (2026-11-08)

Fresh all-hero audit of main on post_hotfix_2026-11-07_sample (2,939 matches): Vyper (Split Shot, another thread) and
Holliday (0.027) furthest off of the heroes not worked on since the hotfix. Holliday's gap was mostly melee: real share
0.038 vs sim 0.055 (real/sim 0.67); her melee rate 0.0472 dated from a sample where real melee was 0.044.

- Replays (scripts/mechanics/ability_procs.py, 51 Holliday players): Powder Keg 1.14 heroes / cast, Crackshot and Spirit
  Lasso 1 hit per cast, Quicksilver procs 0.99 on Powder Keg ticks; no per-cast item miss.
- Sample: 7,454 post-hotfix Phantom+ matches with a Holliday (metadata since 2026-10-31).
- melee_audit_fit.py "Holliday" --split: held-out mix 0.016 -> 0.008 (odd half) / 0.011 (even half), kept; full-sample
  rate 0.0472 -> 0.0318 (melee real/sim 0.99).
- Ability corr + item rows refit on top (split-half, 3 rounds, 2 seeds): per-source gap 0.0109 -> 0.0071 / 0.0116 ->
  0.0067 but mix 0.0095 -> 0.0175 / 0.0075 -> 0.0145, not kept (same pattern as Mina's refit this morning, which was
  dropped too: ability/item corr refits trade a better per-source fit for a worse mix on low-gap heroes).
- sim_vs_win Holliday 27k+37k: within slot and tier 0.405 -> 0.405; sim_vs_win_raw day half A -0.0040 / -0.0042, half B
  +0.0055 / +0.0083 (mean +0.0014).

## Lucky Shot procs at the replay rate (2026-11-08)

Item holders per hero on the post-hotfix audit (2,939 matches) read Lucky Shot under on most holders: Shiv 1.36,
Drifter 1.42, Vindicta 1.41, Holliday 1.54, Ivy 1.27, Vyper 1.21 (pooled 1.26). Its item_landing factor (1.74 pooled)
could not follow: uncut items are capped at min(1, landing x length_corr).

- Replays (scripts/mechanics/item_ticks.py "Lucky Shot", 890 distinct replays across the analysis/work dumps): procs
  per hero gun hit after a holder's first proc Venator 0.29 (29 holders, 1,144 procs), Vindicta 0.28, Drifter 0.30,
  Ivy 0.30, Wraith 0.32, Holliday 0.34, Graves 0.27, Warden 0.36; pooled 0.296 (2,434 / 8,226; Haze has Fixation
  rolls, Vyper Split Shot copies, Shiv / Calico weapons the dump doesn't name). Within 4 ticks almost every proc has a
  gun hit on the same victim, at its size (proc / hit median 1.0): more procs, not bigger ones.
- items_fx.LUCKY_PROC_MULT = 0.296 / 0.25 on the listed chance. Nothing fitted: audit of the 11 holder heroes (Haze,
  Shiv, Venator, Vyper, Drifter, Vindicta, Holliday, Ivy, Wraith, Warden, Graves) on each half of the sample, 2 seeds:
  players-weighted mix 0.0180 -> 0.0174 (even) / 0.0177 -> 0.0174 (odd), per-source 0.0189 -> 0.0185 / 0.0181 -> 0.0175;
  Lucky Shot holders pooled 1.24 -> 1.07.
- Also checked, no change: Mercurial Magnum (Victor / McGinnis 2x under): real uptime (gun hits with a proc within 3
  ticks after the first proc) Victor 0.42, McGinnis 0.46 matches the sim's duels (0.42 / 0.53), and the sim's
  per-bullet bonus is ~0.53 of a bullet for every hero; real holders show ~2 Mercurial events per buffed gun hit on
  every hero (Wraith, Warden, Vyper too), unexplained, left as a lead. Lightning Scroll: 9-18 holders per hero in the
  replays, too few to tell procs per ult cast.

## Split Shot hero rows lift past the fight-length cut (2026-11-08)

Split Shot read under for its biggest holders on the fresh audit (Vyper 1.49, Wraith 1.16, also Calico 1.65, Yamato
1.75, McGinnis 1.44 on ~20 holders each) with every hero row at the 1.0 cap. Split Shot's pooled row is a cut item
(landing 0.916, length_corr 0.435), so a hero's factor is min(1, hero landing) x 0.435: no hero row could get past 0.435.

- Replays (890 distinct across the analysis/work dumps): Vyper 64 holders / 675 activations, Split Shot damage 0.316 of
  his gun damage, 40% of his gun damage inside the 5 s windows; Wraith 0.202, window share 0.34. The sim's duels put
  0.54 / 0.55 of the gun inside windows, and side hits land and proc as the sim books them (_splash with item_landing
  since #250). Not a per-hit or proc gap: the cap.
- accuracy.HERO_LENGTH_LIFT: a hero row of an item whose pooled length_corr is below 1 (and not LENGTH_CAP_SKIP) may go
  above 1 and gives min(1, landing x length_corr) through item_length_corr(hero); item_landing(hero) stays min(1, landing).
  item_landing_heroes.py fits such rows up to 1 / length_corr. Only rows above 1 change anything: before this refit there
  were none.
- Split-half (even/odd match_id, Split Shot rows fit 2 rounds on one half, audit of the 7 holder heroes on the other,
  2 seeds): players-weighted mix 0.0188 -> 0.0182, 0.0195 -> 0.0189 (odd held out), 0.0215 -> 0.0208, 0.0201 -> 0.0189
  (even); Vyper mix 0.032 -> 0.022 avg, his Split Shot 1.49 -> 1.01; Wraith flat (1.26 / 1.10 -> 1.17 / 0.88).
- Full post-hotfix sample, 2 rounds, Vyper and Wraith rows only (the other heroes have < 20 holders there and keep
  theirs): Vyper 1.0 -> 1.591 (factor 0.435 -> 0.692), Wraith 1.0 -> 1.171 (0.509).
- sim_vs_win_raw for Vyper + Wraith against main: raw within 27k +0.0011 / +0.0172, 37k +0.0033 / +0.0148 (day halves
  A / B), all four up.

## Other items stuck under the hero cap (2026-11-08)

After the Split Shot lift, a fresh audit of every hero on the post-hotfix sample (5,767 matches) looked for the same
trap: hero x item rows with >= 20 holders, an item whose pooled length_corr is below 1, a factor at or near the cap
and real/sim > 1.1. Four rows qualify: Shiv Cold Front (89 holders, 1.12), Arctic Blast (30, 1.22), Phantom Strike
(25, 1.17) and Violet Cold Front (27, 1.16). Rows on uncut items whose pooled product already reaches 1 (Mystic Burst,
Lightning Scroll: McGinnis 2.25, Solomon 4.35, Bebop 4.49 on 26-79 holders) can't gain from a lift: the ceiling is 1.
Lightning Scroll is a lead.

- item_landing_heroes.fit: a hero with no row of a liftable item starts from the pooled row (the audit saw the pooled
  factor), so its first fit can lift (review note on #253); --hero with --item keeps the other heroes' rows of those
  items (it dropped them).
- Split-half (Shiv + Violet, rows fit 2 rounds on one half with HERO_ITEM_MIN=10, 2 seeds on the other): the four
  rows' real/sim moved toward 1 on both halves (odd held out 1.19-1.31 -> 1.12-1.22; even 1.05-1.14 -> 0.90-1.01);
  players-weighted mix flat on the odd half (0.0217 / 0.0202 both), down on the even (0.0167 -> 0.0157, 0.0178 -> 0.0170).
- Full sample, 2 rounds: Shiv Cold Front 1.126, Arctic Blast 1.777 (factor 0.95), Phantom Strike 1.369 (0.66),
  Violet Cold Front 1.133.
- sim_vs_win_raw for Shiv + Violet: raw within 27k +0.0026 / -0.0021, 37k +0.0028 / -0.0017 (day halves A / B): flat.

## Lightning Scroll procs follow the ult's damage (2026-11-08)

Lightning Scroll pooled read about right on the post-hotfix audit (1.09) but per hero it spread from Seven 0.38 to
McGinnis 2.25, Solomon 4.35 and Bebop 4.49 (26-101 holders). The sim gave one proc per ult cast, 3 s after its first
hit.

- Replays (scripts/mechanics/scroll_procs.py, 890 distinct replays): a proc hits each enemy hero the ult damages,
  0.57-0.92 procs per hero hit (Seven 2.86 per cast, McGinnis 2.34, Bebop 2.83, Ivy 1.35, Solomon 1.27), at the listed
  size (median 119-157 dealt).
- A sim cast stands for a different number of real hero hits on each hero, since the ult's landing factor fits its
  damage, not its casts: procs per 1000 ult damage were sim 0.53 / 0.40 / 0.74 / 1.75 / 2.61 for Solomon / Bebop /
  McGinnis / Seven / Ivy against real 1.21 / 1.63 / 1.16 / 0.94 / 2.28, the direction of every per-hero gap.
- items_fx.SCROLL_PER_ULT_DMG: for heroes with >= 15 real procs (Seven, McGinnis, Ivy, Solomon, Nurse Harrow, Bebop)
  each ult hit deals Damage x its damage x the replay rate, booked with the hit (the real rate already loses the procs
  of victims dying inside the 3 s; delaying them cut 40% of McGinnis' at the duel's end). The stun keeps its delay; other
  heroes keep one proc per cast. No factor refit: pooled stays 1.07 on the full sample.
- Audit of the 8 holder heroes on each half, 2 seeds (nothing fitted; a pooled refit on one half moved the factor by
  <= 10% and changed little): holders-weighted |ln real/sim| of the hero rows 0.74 -> 0.26, 0.65 -> 0.19 (odd half),
  0.55 -> 0.24, 0.56 -> 0.07 (even); Solomon 4.7 -> 1.6-2.0, McGinnis 1.9-2.5 -> 1.0-1.5, Seven 0.4 -> 0.9-1.1, Ivy
  0.8-0.9 -> 0.7-1.0; players-weighted mix 0.0157 -> 0.0155, 0.0152 -> 0.0152, 0.0175 -> 0.0170, 0.0163 -> 0.0158.
- sim_vs_win_raw for Seven, Solomon, Bebop, McGinnis, Ivy, Nurse Harrow: raw within 27k -0.0023 / -0.0017, 37k
  -0.0019 / -0.0013 (day halves A / B), down on all four. Kept opt-in OFF (SCROLL_ULT_DMG = False), like other
  audit-only fixes that cost the win check; the sim is unchanged.

## Wraith's opening hand from replays, melee builds cards (2026-11-08)

Wraith's Card Trick read high on the post-hotfix audit (0.30 of his damage vs real 0.28, mix 0.026 over 1,409 players).
The sim gave him a full hand at every fight's start (4 cards) and threw it one card per 0.5 s.

- Replays (scripts/mechanics/wraith_cards.py, 890 distinct replays, 4,538 engagements of >= 3 s after a 10 s gap):
  cards that hit a hero within 3 s of the first one 1.8 (sim 3.9), within 1 s 1.35 (sim 2.24); 22% of engagements
  no card at all (sim 5%); first card a median 2.5 s in (sim 2.8, cast timing already holds it). Real Wraiths spend
  cards on creeps and pokes between fights.
- wraith.ENTRY_HAND: with fight draws the opening hand is drawn from the real burst histogram (0-5+ cards, mean 1.4),
  capped at max charges; the dummy page (no draws) keeps a full hand. MELEE_CARDS: melee hits build cards
  (CardResourcePerLightMelee 10 / PerHeavyMelee 25, which the sim skipped; little effect).
- Card Trick then read 1.8x under (its corr 0.86 had shrunk the full-hand dump): Card Trick's length_corr refit only,
  3 rounds. Split-half (fit on one half, audit the other, 2 seeds; base = main, fitted on both halves): Wraith mix
  0.022 / 0.025 -> 0.013 / 0.012 (odd held out), 0.029 / 0.027 -> 0.012 / 0.014 (even); per-source 0.023-0.025 ->
  0.016-0.020. Full sample: corr 0.86 -> 1.543.
- sim_vs_win_raw for Wraith against main: raw within 27k +0.0260 / -0.0121, 37k +0.0278 / -0.0102 (day halves
  A / B): mixed, net up (+0.008 mean). Kept on for the audit gain; ENTRY_HAND_DRAW / MELEE_CARDS switch it off.
## Split Shot rows for Calico, Yamato and McGinnis (2026-11-08)

Follow-up to the hero-row lift (#253): these three read Split Shot 1.4-1.75x under with rows still at 1.0, short of
20 holders on the 07 sample. On the 07/07b/07c/08 post-hotfix samples + yamato_post_2026-11-08 (9,003 matches with one
of them) they have 55 / 38 / 35 holders and read 1.63 / 1.66 / 1.71. Two rounds of item_landing_heroes.py --item
"Split Shot" for the three: rows 1.634 / 1.614 / 1.617, now 1.07 / 1.10 / 1.09.
- Split-half (fit even / audit odd and back): only Calico has 20+ holders per half; her held-out gap 1.61 -> 1.12 and
  1.67 -> 1.16, mix flat (0.0130 / 0.0131). Yamato and McGinnis halves are under the floor, so their rows rest on the
  whole sample and the same ~1.65 gap.
- sim_vs_win_raw (3 heroes spliced into main): +0.0000 / +0.0000 / -0.0001 / -0.0001, flat.

## Dynamo: replays show no missing mechanic, melee rate refit (2026-11-08)

Dynamo on the post-hotfix 07/07b/07c/08 samples (1,227 matches, 609 players) is already close: mix 0.019, Kinetic Pulse
0.93, Singularity 0.95, items near 1 apart from Mystic Reverb (0.30-0.46 on 23 holders, left while Reverb waits on
Tyler) and Return Fire (3x under, cut on every hero). Melee read 0.76 (sim 1.25x over at every phase: 0.83 / 0.83 /
0.64 at 30 / 60 / 90%); the ult 0.93 / 0.92 / 1.15 by phase.
- Replays (scripts/mechanics/dynamo_singularity.py, 69 matches): Singularity hits 1.60 / 1.98 / 2.05 heroes per cast
  before 45% / 45-75% / after 75%, but the gun spreads the same way, so against it the area is flat (rel 1.21 / 1.20 /
  1.21): no ability_area_phase row. Kinetic Pulse 1.14 -> 1.30 is already phased. Melee is locked through Singularity
  and Aurora channels in the sim, as in game.
- Melee rate refit (melee_audit_fit.py --split): held-out mix 0.016 -> 0.013 and 0.022 -> 0.019; rate 0.0282 -> 0.0215,
  melee 0.76 -> 1.00, mix 0.019 -> 0.016. sim_vs_win_raw for Dynamo: -0.0000 / -0.0000 / +0.0000 / +0.0001 (flat).

## Vyper's Lethal Venom misses, Mirage checked (2026-11-08)

Fresh post-hotfix audit: Vyper's Lethal Venom was 0.82x real (both halves 0.85-0.88), Mirage's Dust Devil 0.81x and
Fire Scarabs 0.85x. Replays were checked first for a mechanic the sim lacks (`scripts/mechanics/venom_misses.py`,
47 Phantom+ Vyper matches).

- **Lethal Venom:** of 772 casts, 491 land, 100 come with no hero fight around, and of the 672 in-fight casts 12% are
  lost to the target dying inside the 3 s (the duel has that on its own) and **15% miss a target that lives on** (54
  it leaves the fight, 48 it stays and takes no venom). The sim never missed those. T3 gun build-up venoms are 36.5%
  of real venom hits and 38% of the sim's, so build-up is right. `viper.VENOM_MISS` (0.152, a draw per cast in fights
  with a phase or rng draw; build-up venoms never miss) **ties a plain refit on the split-half check** (held-out mix
  0.014/0.011 and 0.011/0.009 plain vs 0.012/0.012 and 0.012/0.008 with misses; per-source a bit worse with misses),
  so it ships **off** (opt-in) and Lethal Venom gets the plain refit: length_corr 0.912 -> 0.743 (3 rounds, full
  sample). Vyper mix 0.024 -> 0.012. sim_vs_win raw (Vyper, day halves): 27k +0.0015 / -0.0004, 37k +0.0018 /
  -0.0037, flat.
- **Mirage:** Dust Devil hits a hero on 44% of casts (1.18 heroes when it hits, matching the sim's landing 0.45), and
  Fire Scarabs tick their whole duration (5.2 ticks per infested hero): no missing mechanic. A plain refit of his
  three abilities halved the held-out mix both ways (0.020/0.018 -> 0.014/0.015, 0.028/0.031 -> 0.012/0.013), but
  sim_vs_win raw dropped at 37k in both halves (-0.007 / -0.010; 27k +0.005 / +0.002), so it is **not kept**. His
  remaining "other" gap (0.013 real vs 0.005) is enemy Shiv's deferred damage, not his.

## Audit phase weighting, per-fifth gaps (2026-11-08)

Bebop's Sticky Bomb read 0.87x real in the whole-match audit but 0.91 / 1.00 / 1.00 at 30 / 60 / 90% of the match
(phase_mix-style windows), which raised the question whether the whole-match audit weights game phases unlike real
matches. It doesn't: in cover mode (2026-10-27, "audit cover") each fifth of the match is weighted by the hero's real
damage in it on both sides (real: the damage itself; sim: each fifth's sim mix x that real damage), so the phase
weights are the real ones. The 30/60/90% windows left out the lane fifth, where Bebop's mix is furthest off (0.048).

What the whole-match number does hide is offsetting phase errors: a fifth where the sim overrates a source can
cancel one where it underrates it. Per-hero mix distance in each fifth (real damage in that fifth from the damage
series vs the cover duels in it), on the post-hotfix sample with main as of #259:

- players-weighted mean: whole match 0.0152, per fifth (each hero's real-damage-weighted mean over fifths) 0.0289.
  Sampling floor: real even vs odd matches differ by 0.0084 whole-match and 0.0113 per fifth, so most of the gap
  is real per-phase error, not noise.
- by fifth: 0.054 / 0.028 / 0.023 / 0.024 / 0.031. The lane fifth (7-11% of a hero's real damage) is the worst:
  Vyper 0.12, Paradox 0.10, Paige 0.10, Kelvin 0.11, Abrams 0.09, Vindicta 0.09, Grey Talon 0.09. Its gun-vs-ability
  error runs both ways by hero (ability under in the lane for Vyper, Vindicta, Grey Talon, Seven; over for Kelvin,
  Paradox, Paige, Rem, Celeste), so it is per-hero lane ability timing (ability order / unlocks), not one sim term.
  Pooled over heroes the per-kind errors are small at every fifth (|real - sim| <= 0.012).
- a lean that cuts too much gun on very spirit-heavy late builds was checked and rejected (gun_build.py on the same
  sample: at 90% the sim's gun share is at or slightly over real in every spirit-lean bin).

No model change. damage_audit.py now reports each hero's per-fifth distances ("fifths") and their real-damage-weighted
mean ("phase_distance"), plus players-weighted means of both numbers in meta ("mix_distance_mean",
"phase_distance_mean"), and the markdown hero table shows them. Use phase_distance beside mix_distance when judging a
fix: a change that only moves damage between phases can leave the whole-match number flat.

## Mo & Krill: Mystic Burst releases per victim (opt-in, off) and refit (2026-11-08)

Fresh audit (post-hotfix samples, 1,258 matches, 1,247 players): mix 0.017, per-source 0.030. Mystic Burst read 1.2x
under on 1,219 holders with no hero row (factor 1), Return Fire 8x under (cut on every hero, accuracy.LENGTH_CAP_SKIP),
melee 0.80, Torment Pulse 0.875.
- Replays (scripts/mechanics/mk_area_releases.py, 129 matches): Mystic Burst follows Scorn (70% of releases), Sand Blast
  (14%) and other hits. A Scorn cast hitting 1 / 2 / 3 heroes releases Mystic Burst on 0.71 / 1.35 / 1.82 of them at a
  near-full size each (median 34 / 30 / 24), Tankbuster 0.15 / 0.30 / 0.53: each victim gets its own release, while the
  sim's duel has one victim. items_fx.AREA_RELEASES scales a Scorn / Sand Blast release by the real heroes per cast (1.22
  / 1.20).
- It fixes the holders' rows (Mystic Burst 1.17 -> 0.98) but the whole-match Mystic Burst share then reads 1.2x over, and
  a split-half refit with it held out worse on both halves than the same refit without it (mix 0.017 -> 0.026, 0.011 ->
  0.020; per-source 0.027 -> 0.034, 0.019 -> 0.026). Kept as an opt-in, AREA_RELEASES_ON = False.
- Shipped: plain Mo & Krill refit (corr x3 + item rows x2; rows added for Mystic Burst 1.018, Quicksilver Reload 1.17,
  Alchemical Fire 0.50, Spirit Burn 0.71, Decay 0.91) and melee rate 0.0482 -> 0.0389. Split-half against main: per-source
  0.033 -> 0.027 and 0.030 -> 0.019; melee --split 0.015 -> 0.009, 0.012 -> 0.005. Whole sample: mix 0.017 -> 0.007,
  per-source 0.030 -> 0.014. sim_vs_win_raw for Mo & Krill: +0.0001 / +0.0001 / +0.0000 / +0.0000.

## The Doorman: refit; Spirit Burn immunity is per victim (2026-11-08)

Fresh audit (post-hotfix samples, 666 matches, 652 players): mix 0.009, per-source 0.028. Hotel Guest read 1.20 under,
Luggage Cart 1.14, Call Bell 0.96, melee 0.81, Spirit Burn 1.34 under on 167 holders (no row), Mystic Reverb 0.74 on 88.
- Replays (scripts/mechanics/spirit_burn_victims.py, 897 holder-matches): Spirit Burn's 20 s immunity is per victim:
  51% of a holder's next burns on another hero come within 20 s (7% on the same hero), 1.21 heroes per burn start. Team
  fights burn more heroes than the duel's one; per-hero rows absorb it (most heroes' rows are below 1). Spirit Burn has
  no pooled cut, so a row can't go past 1: Doorman stays 1.4 under (lead: Spirit Burn under on several heroes).
- Shipped: Doorman ability corr (Call Bell 1.471 -> 1.418, Luggage Cart 1.13 -> 1.292, Hotel Guest 1.553 -> 1.872) and
  item rows (Cold Front 1.227, Mystic Burst 1.018, Alchemical Fire 0.661 added; the fitted Reverb row left out while
  Reverb waits on Tyler). Split-half against main: per-source 0.029 -> 0.012, 0.028 -> 0.009 (mix 0.009 -> 0.012, 0.009
  -> 0.007). Whole sample: mix 0.009 -> 0.006, per-source 0.028 -> 0.008. sim_vs_win_raw: -0.0001 / +0.0000 / -0.0000 /
  +0.0001 (flat).
- Not shipped: melee rate 0.0377 -> 0.0302 (melee_audit_fit --split held, 0.008 -> 0.007, 0.006 -> 0.005), because with
  it sim_vs_win_raw was down on all 4 splits (-0.0003 / -0.0002 / -0.0001 / -0.0000).

## Lane damage: ability tiers for Kelvin (2026-11-08)

The per-fifth audit (#262) put Vyper, Kelvin, Paradox and Paige furthest off in the lane fifth (0.10-0.12). Lane
per-source real / sim: Vyper Screwjab Dagger 0.18 / 0.07 and gun 0.54 / 0.66; Kelvin Arctic Beam 0.26 / 0.33 and gun
0.32 / 0.21; Paradox Kinetic Carbine 0.23 / 0.30, Pulse Grenade 0.15 / 0.19, gun 0.46 / 0.40; Paige Bookwyrm 0.09 /
0.14, Captivating Read 0.07 / 0.12, gun 0.71 / 0.62.

- Not the number of ability points: real players' ability events by net worth match the sim's table
  (fight._EVENTS_BY_SOULS) within one event at every net worth.
- Not lane pokes: in replays (hits with no damage back within 4 s) the lane's poke share is no higher than later
  (Paradox 0.48 lane vs 0.54-0.63 later, Paige 0.42 vs 0.51-0.72, Kelvin 0.32 vs 0.33-0.43, Vyper 0.30 vs 0.30-0.36).
- Which abilities players have levelled: the audit with each player's real tiers (AUDIT_TIER_HEROES) cuts the lane
  fifth Kelvin 0.106 -> 0.049, Paradox 0.102 -> 0.072, Vyper 0.121 -> 0.095. One popular order can't show how differently
  real players level their abilities early. Paige already gets her real tiers (fight.ORDER_HEROES) and keeps 0.10:
  her lane gap is something else (left).
- Split-half, ORDER_HEROES + ability refit (3 rounds) vs a plain refit on the same half, 2 seeds on the other half
  (mix / per-fifth / per-source):
  Kelvin 0.022/0.024 -> 0.016/0.018, 0.037/0.038 -> 0.032/0.029, 0.053/0.047 -> 0.045/0.037 (fit even) and
  0.009/0.012 -> 0.009/0.012, 0.023/0.024 -> 0.018/0.020, 0.048/0.045 -> 0.042/0.039 (fit odd): better both ways.
  Paradox: per-fifth 0.031/0.036 -> 0.024/0.027 and 0.035/0.032 -> 0.024/0.022, lane ~0.11 -> ~0.04, mix and
  per-source flat to slightly worse one way. Vyper: per-source worse both ways (not kept).
- Full sample: Kelvin mix 0.016 -> 0.012, per fifth 0.030 -> 0.024, lane 0.106 -> 0.056 (Frost Grenade corr 0.61 ->
  0.664). Paradox 0.022 -> 0.008, per fifth 0.043 -> 0.024.
- sim_vs_win_raw (day halves A / B): Kelvin 27k +0.0033 / +0.0030, 37k -0.0033 / -0.0012 (net +0.002); Paradox
  -0.0016 / -0.0004 and -0.0023 / -0.0031, down in all four, so **only Kelvin** joins ORDER_HEROES. Paradox's
  audit gain stays a lead: his real lane tiers differ by player, which one search order can't carry.

## Paige's lane: Bookwyrm burn and lane landing from replays (2026-11-08)

Paige kept the lane fifth's gap (0.13) with her real ability tiers: lane real / sim share Captivating Read 0.059 /
0.118, Bookwyrm 0.086 / 0.131, gun 0.75 / 0.62, while the later fifths matched. Two causes in the cast_timing +
fight_length replays (54 Phantom+ matches with a Paige, 8,100 casts):

- **Bookwyrm burn per victim.** The sim burned each victim for 0.5 of GroundFlameDuration plus the 1.5 s DebuffDuration
  linger: 10 trail ticks at T0-T1, 13 at T2+, at every phase. Real victims take 2.4 trail ticks per cast below 5k souls
  and 4.4-4.9 late (the share of the flame they burn: 0.20 lane, 0.27-0.30 later, the same in both halves of the
  replays; in the lane DoT is 28% of a victim's Bookwyrm damage, the sim's 60%). Mechanics.bookwyrm_burn (on): burn =
  flame x the real uptime at Paige's net worth, no linger (data/bookwyrm_burn.json, scripts/mechanics/bookwyrm_burn.py).
- **Lane casts land less.** In pair fights Captivating Read hits an enemy hero on 0.87x its whole-match share of casts
  below 5k souls (Bookwyrm 0.89x; both replay halves 0.77-0.88), ~1.05-1.14x late; the landing factor was one number
  for the match. Most heroes' non-ult casts land MORE in the lane (0.69 vs 0.61), so this is per ability:
  Mechanics.landing_phase (on) with rows only for Paige's two (data/landing_phase.json,
  scripts/cast_timing/landing_phase.py, shrunk 50 casts toward the pooled share). Heroes hit per landed cast are
  already Mechanics.ability_area_phase.
- Ruled out: casts per fight by phase (real lane / late 0.87 vs sim 0.87 for Captivating Read), per-hit size
  (sim per-hit grows faster than real, not slower), a general lane gun gap (lane gun real / sim spreads 0.72-1.43 by hero).
- Split-half (Paige ability corr refit 3 rounds on one half of phantom_sample vs the same refit on main, 4 seeds on
  the other half; mix / per-source / per-fifth): fit odd 0.0173 / 0.0270 / 0.0555 -> 0.0145 / 0.0261 / 0.0468,
  fit even 0.0103 / 0.0263 / 0.0473 -> 0.0113 / 0.0258 / 0.0395 (mix +0.001, inside the 0.002 slack). Lane fifth
  0.12 -> 0.09 both ways. Burn alone: per-fifth 0.0555 -> 0.051 / 0.0473 -> 0.044.
- Full sample refit: Bookwyrm corr 1.818 -> 2.543, Captivating Read 1.185 -> 1.147, Rallying Charge 2.033 -> 2.000.
  Paige mix 0.008 -> 0.004, per fifth 0.050 -> 0.040, fifths 0.13/0.07/0.03/0.01/0.05 -> 0.10/0.05/0.03/0.01/0.04.
- sim_vs_win_raw (Paige, day halves A / B): 27k +0.014 / +0.014, 37k +0.041 / +0.019, up in all four. Usual within
  slot and tier (27k + 37k) 0.494 -> 0.508.
- Left: lane Captivating Read still ~1.8x its real share and gun 0.65 vs 0.75.

## Paige's lane Captivating Read: pokes by game phase (opt-in, off) (2026-11-08)

After #264 the lane fifth still had Captivating Read at 0.105 vs real 0.059.

- **Not the fights.** In the replays' pair fights (54 Paige matches), sim / real by caster net worth: casts per fight
  second 1.45x in the lane vs 1.42x late (all fights as the denominator; CR unlocked in 0.65 of real lane fight time,
  0.72 in the sim), damage per cast 1.18x vs 1.09x. Lane over late: ~1.1x, inside the noise. Heroes hit per cast
  (landed x heroes) by phase match the area + landing terms (in-fight hits per cast over the area term 0.87 in the lane
  = Mechanics.landing_phase's row).
- **The pokes.** Real Captivating Read hits outside any pair fight, per fight: 0.11 below 5k souls, 0.27, 0.42,
  0.69, 0.70 and 0.93 above 30k (even / odd matches 0.09 / 0.09 in the lane, 0.83 / 0.71 late). Out-of-fight damage is
  also a bigger part of late damage (out / in 0.51 lane, 0.83 late), and its CR / gun ratio is 1.14x the in-fight one
  in the lane but 1.87x late. The ability corr is fitted to whole-match shares, so it soaks the late pokes into
  the in-fight level, which lifts the lane where there are hardly any.
- **Test:** Mechanics.pokes with a phase curve on the CR row (ability_pokes.json "phase", poke_rows at the fighter's
  net worth), corr refit. Split-half (4 seeds) vs main refit: per fifth 0.039 -> 0.039 / 0.047 -> 0.042, lane fifth
  0.088 -> 0.072 both ways, mix +0.0005 / +0.0013, per-source worse on one half (+0.0055: Tankbuster rides the pokes,
  0.018 vs real 0.012). Full sample: lane CR 0.105 -> 0.074 (real 0.059), per fifth 0.040 -> 0.036, CR corr 1.147 ->
  0.683. sim_vs_win_raw (Paige, day halves A / B): 27k -0.011 / +0.003, 37k -0.011 / +0.018; usual within 0.508 ->
  0.520.
- **Shipped off:** the win check is split (two down, two up), so the row keeps use: false. Its phase curve and the
  poke_rows phase support stay in for a later try (e.g. with a Paige Tankbuster row, or poke damage without procs).
- **Retry, shipped on (2026-11-08):** the poke row now has "procs": false (mechanics.poke_procs): a poke books only
  Captivating Read's own damage, not the items riding on it. Split-half vs main refit (4 seeds): per fifth 0.039 ->
  0.033 / 0.047 -> 0.041, per-source 0.0245 -> 0.0258 / 0.0271 -> 0.0272, mix +0.0008 / +0.0003. Full sample: lane CR
  0.105 -> 0.074 (real 0.059), Paige per fifth 0.040 -> 0.034, Tankbuster 0.011 (real 0.012), CR corr 1.147 -> 0.679
  (Bookwyrm 2.543 -> 2.613, Rallying Charge 2.000 -> 2.050). sim_vs_win_raw (Paige, A / B): 27k +0.004 / +0.002,
  37k +0.007 / +0.014, up in all four; usual within 0.508 -> 0.511. The row's use is now true.
- Out of sample (post-hotfix samples 11-07..11-08, 1,611 Paige player-matches, audit only, 2 seeds): Paige per fifth
  0.031 -> 0.022, lane fifth 0.057 -> 0.034, mix 0.0075 -> 0.008 (#264 terms in both arms; this change vs main).
- ability_pokes.py now lists the CR row in USE and keeps the hand-added "phase", "phase_note" and "procs" keys on
  --write.

## Paradox's lane: fewer Kinetic Carbine pokes in lane (2026-11-08)

On the post-hotfix sample (2,645 Paradox players) Paradox had the next biggest per-phase gap after Paige: lane
fifth 0.104, with Kinetic Carbine at 0.302 of sim damage vs 0.231 real. In the cast_timing + fight_length replays,
real Carbine poke hits outside fights grow with net worth, both match parities agreeing: about 0.28 per fight in lane,
0.53 by 7.6k, then up to ~0.86 late. The pooled row gave 0.545 at every phase.

- Full curve (rising late too), split-half with Paradox corr refit: lane fifth 0.099 -> 0.052 but the late fifths and
  whole-match mix got worse on both halves. Rejected. The same curve with `procs: false` was far worse (mix ~0.075).
- **Lane-only curve** (0.277 at 2.6k, 0.525 at 7.6k, the pooled 0.545 from 12.4k): split-half held-out
  mix 0.0093 -> 0.0088 / 0.0148 -> 0.0130, phase 0.029 -> 0.024 / 0.043 -> 0.038, lane fifth 0.099 -> 0.062 both.
- Full-sample Paradox corr refit (3 rounds): Kinetic Carbine 0.958 -> 1.008, Pulse Grenade 1.316 -> 1.426,
  Paradoxical Swap 2.719 -> 2.467.
- Out of sample (post-hotfix): mix 0.021 -> 0.015, phase 0.043 -> 0.034, fifths
  [0.104, 0.016, 0.054, 0.039, 0.036] -> [0.078, 0.018, 0.045, 0.029, 0.030]. The curve without the refit was mixed
  (lane 0.062 but mix 0.025).
- sim_vs_win_raw (Paradox): 27k +0.0039 / +0.0027, 37k -0.0005 / -0.0009 (net +0.005). The poke curve alone moves
  svw by 0.0000; the change comes from the Carbine corr. Shipped on, same call as Kelvin's lane tiers (37k -0.003 /
  -0.001, net +0.002).

Left: lane Pulse Grenade is still over (0.222 sim vs 0.145 real after the refit), and lane melee under (0.066 vs 0.086).
## Paradox's lane Pulse Grenade: real ability order (2026-11-08)

After the poke curve (#267), Paradox's lane fifth was still the worst one: per-fifth sources (new
`AUDIT_FIFTH_SOURCES=1` audit option) put Pulse Grenade at 0.222 of his lane damage vs 0.145 real, falling to
0.131 / 0.099 / 0.087 / 0.100 vs 0.098 / 0.086 / 0.086 / 0.095 later. Replays (`pulse_grenade.py`) give hero pulses
per throw of 1.03 / 0.97 / 1.16 / 1.35 by phase, the same shape as the sim, so the gap is not per throw. It is the
cast mix: the default order upgrades Pulse Grenade first and the refit then pushed its corr to 1.43 to fit the
whole match.

- Paradox joins `fight.ORDER_HEROES` again (median real order + real tiers in the audit) with a Paradox corr refit
  (3 rounds): Pulse Grenade 1.426 -> 0.877, Carbine 1.008 -> 1.013, Swap 2.467 -> 2.894.
- Full sample (2,645 post-hotfix Paradox players): mix 0.015 -> 0.009, per source 0.026 -> 0.009, phase 0.034 ->
  0.020, fifths [0.078, 0.018, 0.045, 0.029, 0.030] -> [0.020, 0.011, 0.017, 0.015, 0.028]; lane Pulse Grenade
  0.145 (real 0.145).
- Split-half (refit on one match-id half, audit the other, vs the same refit without the order): phase 0.028 ->
  0.020 and 0.032 -> 0.020, mix 0.009 -> 0.009 and 0.011 -> 0.009, lane fifth 0.074 -> 0.021 and 0.066 -> 0.020.
- sim_vs_win_raw (Paradox, day halves A / B): 27k -0.0000 / +0.0000, 37k -0.0001 / +0.0000, flat. The earlier
  rejection (svw down in all four, Lane damage section) was on the pre-#267 corr; with the current corr the order no
  longer costs svw.

Left: lane melee is still a little under (0.072 sim vs 0.086 real, was 0.064).

## Spirit Burn hero rows above 1 (2026-11-08)

Spirit Burn's 20 s immunity is per victim (scripts/mechanics/spirit_burn_victims.py: 51% of a holder's next burns on
another hero come within 20 s) and its explosion has a 3 m radius, so team fights burn more heroes than the duel's one.
Its pooled row is uncut (landing 1.11) with length_corr 1.53, so the Split Shot lift (pooled corrections below 1) never
applied and hero rows were capped at 1: on the fresh all-hero audit (5,767 matches) Rem read 1.79 under, Solomon 1.42,
The Doorman 1.31, Viscous 1.29, Apollo 1.21, Drifter 1.15.
- accuracy.ROW_ABOVE_ONE ({"Spirit Burn": 2.0}): a hero row may hold a landing above 1 that multiplies the length_corr in
  fights booked over real fight lengths; the plain 1v1 keeps min(1, landing). item_landing_heroes.py fits up to the cap.
- Split-half (17 heroes reading > 1, Spirit Burn rows fit 2 rounds on one half): held-out holders' |log gap| 0.076 ->
  0.036 and 0.083 -> 0.044 against the same refit capped at 1; per-source 0.0214 -> 0.0211, 0.0211 -> 0.0209; mix flat.
- Shipped: 14 rows above 1 (Rem 1.776, Solomon 1.448, The Doorman 1.336, Viscous 1.308, Apollo 1.225, Drifter 1.171,
  Sinclair, Vindicta, Graves, Bebop, Violet, Baba, Mina, Lash 1.01-1.07). sim_vs_win_raw: +0.0003 / +0.0003 / +0.0002 /
  +0.0002. Not shipped: the same refit lowering the over-reading heroes' rows (Pocket 0.69 -> 0.59, Calico 0.61, Kelvin,
  Paradox ...): with them sim_vs_win_raw was down on all 4 splits (-0.0001 to -0.0004).

## Abrams's lane melee, and Vyper's ability order rechecked (2026-11-08)

On a full post-hotfix audit of main after #269 (5,767 matches), the biggest lane-fifth gaps were Vyper 0.123, Abrams
0.101, Vindicta 0.082, Seven 0.079 and Warden 0.078.

**Vyper's real ability order, rechecked** (it was rejected in "Lane damage: ability tiers"; Paradox's rejection
flipped once his corr changed). On 1,000 post-hotfix Vyper matches, with the order and a 3-round Vyper corr refit:
lane 0.123 -> 0.101, phase 0.034 -> 0.029. Split-half (against the same refit without the order): lane 0.119 -> 0.086
and 0.128 -> 0.115, phase 0.033 -> 0.030 and 0.031 -> 0.028, but mix 0.010 -> 0.011 and 0.010 -> 0.012.
sim_vs_win_raw: 27k +0.0000 / -0.0002, 37k +0.0000 / -0.0004. Still not kept. The lane gap that remains is Screwjab
Dagger: 0.10 of lane damage in the sim (with the order) vs 0.18 real. In 45 Vyper replays its poke hits outside
fights run 0.20 per fight in the first 10 minutes and 0.12 after 30. A Dagger poke row with that curve, on top of
the order, made held-out mix worse (0.014 / 0.016) and barely moved the lane Dagger (0.104), so it stays off. That's
the lead.

**Abrams's lane melee.** His lane fifth read melee 0.453 vs 0.365 real, and gun 0.367 vs 0.462. His
`melee_phase.json` row came from 138 players, and its first point sat at 6,106 souls, so the lane got that point's
0.91. `scripts/mechanics/melee_phase.py` takes `--fracs` now: `--fracs 0.1,0.3,0.6,0.9` adds a lane point (window
0 - 0.2 of the match). A `--hero` row shrinks a frac the file has no pooled value for to the nearest pooled one.

- Abrams's row refit on 2,438 post-hotfix Abrams players: points 0.71 at 1,789 souls, 0.88 at 6,325, 1.03 at 15,848,
  1.07 at 28,854. The melee rate is unchanged: refitting it as well was mixed on split-half.
- Split-half (fit the row on one match-id half, audit the other): lane 0.109 -> 0.089 and 0.099 -> 0.079, phase
  0.029 -> 0.026 and 0.031 -> 0.028, mix 0.018 -> 0.018 and 0.014 -> 0.014.
- Full sample: phase 0.030 -> 0.027, fifths [0.101, 0.031, 0.021, 0.022, 0.024] -> [0.081, 0.028, 0.020, 0.019,
  0.021], lane melee 0.426 (real 0.365).
- sim_vs_win_raw (Abrams, day halves A / B): 27k +0.0001 / +0.0000, 37k -0.0000 / -0.0000. Flat.

## Seven's lane Lightning Ball: real ability order (2026-11-08)

Next lane gap after Abrams (Vindicta is with the Paige thread). In Seven's lane fifth, Lightning Ball read 0.055 of
his damage vs 0.138 real, with Power Surge (0.225 vs 0.169) and the gun (0.577 vs 0.498) over. Real players' tiers
(the audit's real order) move Lightning Ball to 0.12, so the gap is the popular order's lane tiers.

- Seven joins `fight.ORDER_HEROES` (median real order + real tiers in the audit), with a 3-round Seven corr refit:
  Lightning Ball 0.856 -> 0.806, Static Charge 0.515 -> 0.389, Power Surge 2.016 -> 2.024, Storm Cloud 0.342 ->
  0.324.
- Split-half on 1,365 post-hotfix Seven matches (refit on one match-id half, audit the other, against the same refit
  without the order): lane 0.076 -> 0.054 and 0.084 -> 0.043, phase 0.031 -> 0.021 and 0.030 -> 0.020, mix 0.011 ->
  0.012 and 0.012 -> 0.012, lane Lightning Ball 0.12 (real 0.14).
- Full sample: phase 0.031 -> 0.020, fifths [0.079, 0.035, 0.020, 0.026, 0.029] -> [0.049, 0.012, 0.012, 0.015,
  0.024], mix 0.011 -> 0.012.
- sim_vs_win_raw (Seven, day halves A / B): 27k -0.0004 / -0.0010, 37k -0.0000 / +0.0001. Not down in all four, so
  kept, but net slightly negative (-0.0013).
- A melee lane point (`melee_phase.py --fracs`, as for Abrams) helped a little on split-half too (lane 0.078 ->
  0.070 and 0.081 -> 0.073), but with it the 37k halves read -0.0000 as well, so it is left out.

## Warden's lane melee: melee phase lane point + refit (2026-11-08)

In Warden's lane fifth, melee read 0.066 of his damage vs 0.097 real, and the gun 0.66 vs 0.58. His late fifth read 0.054 off
(melee and Toxic Bullets over, gun under). His `melee_phase.json` row came from 33 players, and its first point sat at 6.5k
souls.

- Split-half on 1,385 post-hotfix Warden matches (fit on one match-id half, audit the other):
  - A plain Warden corr refit cut held-out mix 0.018 -> 0.011 and 0.021 -> 0.010, but left the lane where it was.
  - The real ability order (ORDER_HEROES) with the refit was worse than the plain refit on both halves.
  - A melee lane point (`melee_phase.py --fracs 0.1,0.3,0.6,0.9`) followed by the refit, against the plain refit:
    lane 0.080 -> 0.064 and 0.092 -> 0.077, phase 0.031 -> 0.027 and 0.039 -> 0.036, mix 0.011 -> 0.012 and 0.010 ->
    0.012. Against main it is better on every measure.
- Shipped: Warden's row refit on all 1,370 players (2.34 at 1.8k, 2.14 at 6.8k, 0.74 at 17.6k, 0.38 at 32.3k), then a
  3-round corr refit: Alchemical Flask 2.017 -> 1.943, Binding Word 0.991 -> 1.075, Last Stand 1.472 -> 1.262.
- Full sample: mix 0.019 -> 0.008, phase 0.038 -> 0.031, fifths [0.078, 0.023, 0.011, 0.031, 0.054] -> [0.069,
  0.031, 0.020, 0.017, 0.038], lane melee 0.088 (real 0.097).
- sim_vs_win_raw (Warden, day halves A / B): 27k -0.0001 / +0.0001, 37k -0.0000 / -0.0001. Flat.
## Lane melee: a lane point on the melee-by-phase curve (2026-11-08)

The lane fifth was still the worst per-fifth gap after the Paige/Paradox/Kelvin fixes (post-hotfix audit of main
after #269: Vyper 0.123, Abrams 0.101, Vindicta 0.082, Seven 0.079, Warden 0.078, Grey Talon 0.072). Vyper and
Abrams were taken by another thread; from Vindicta on:

- **Real ability order (ORDER_HEROES) + corr refit.** Vindicta: held out better on split halves of her 1,702
  post-hotfix matches (lane 0.11 -> 0.083, phase 0.048 -> 0.041), but sim_vs_win_raw fell in all four splits
  (-0.015 / -0.009 / -0.025 / -0.008); the order alone moves svw by 0.0000 and the drop is the corr refit (Crow
  Familiar 1.60 -> 1.32, Flight 2.80 -> 2.44; keeping Crow unchanged still fell in all four). Seven: real tiers halve
  his lane fifth (0.079 -> 0.038), but the refit cost svw raw at 27k (-0.016 / -0.026). Warden and Grey Talon: real
  tiers make the lane worse. None shipped.
- **Shared cause.** In every one of those heroes the lane melee share was under (Vindicta 0.047 real vs 0.020 sim,
  Warden 0.097 vs 0.066, Seven 0.074 vs 0.054, Grey Talon 0.049 vs 0.028, Paradox 0.086 vs 0.066). The
  Mechanics.melee_phase curve (#160) is measured at 30 / 60 / 90% of the match and flat below its first point
  (~6k net worth), so the lane got the 30% multiplier.
- **Fit at 10% of the match** (melee_phase.py's method with FRACS 0.1): rows hit the 3.0 clamp, and held out the lane
  fifth got worse (0.049 -> 0.060 both halves). Duels drawn at one frac melee far less than the audit's lane
  fifth, so the ratio overshoots. Rejected.
- **Fit to the audit's own lane fifth** (scripts/mechanics/melee_phase_lane.py): lane point = multiplier now in use
  at the hero's lane net worth (median at 10% of the match, ~1.8k) x real / sim lane-fifth melee share, shrunk to the
  pooled ratio (1.38). Split-half on post_hotfix_2026-11-07 (2,939 matches), fit on one half, audit the other:
  lane fifth 0.0491 -> 0.0395 / 0.0493 -> 0.0396, lane melee gap 0.025 -> 0.011 both, phase 0.0283 -> 0.0277 /
  0.0283 -> 0.0274 (22 / 27 heroes better), whole-match mix 0.0147 -> 0.0151 / 0.0150 -> 0.0153 (the flat-rate
  optimum, as when melee_phase shipped). Shipped on, fit on the whole sample after rebasing on #270-#272: Abrams and
  Warden keep the lane points those PRs fitted per hero (melee_phase.py --fracs), the other 42 rows get one, pooled
  ratio 1.49 without them (Vindicta 1.10 -> 2.53, Seven 1.13 -> 1.57). The other thread's per-hero split-half
  (--fracs 0.1) agreed in direction for Baba, Bebop, Haze, Ivy, Silver, Kelvin, Venator, Grey Talon, Drifter, Geist,
  Graves.
- The lane point sits below the 27k / 37k budgets sim_vs_win scores, so svw is unchanged by construction (checked).

## Lane gaps after the melee point: Vyper's Screwjab Dagger lands more in lane (2026-11-08)

Post-hotfix audit of main after #273 (post_hotfix_2026-11-07, 2,939 matches), biggest lane fifths: Vyper 0.109, Grey
Talon 0.081, Vindicta 0.079, Abrams 0.074, Rem 0.072, Celeste 0.069. Vyper's lane: Screwjab Dagger 0.178 real vs
0.073 sim, gun 0.54 vs 0.65.

- Replay pair fights (casts_by_build.py real rows): the dagger lands 1.19x its match share below 5k souls, 1.04x at
  7k, ~0.87x late, both halves agreeing (lane 1.13 / 1.22). The sim lands it evenly and also casts it more late
  (12.4 / min vs real 9.0; lane 8.6 vs 10.5).
- Full landing_phase row + Vyper refit: split-half phase 0.032 -> 0.029 / 0.031 -> 0.028, lane 0.113 -> 0.102 /
  0.122 -> 0.112, mix +0.0007 / +0.0003; sim_vs_win_raw split (27k +0.007 / -0.006, 37k -0.002 / -0.013), and the row
  alone without the refit split too. Not shipped.
- **Lane-only row** (landing_phase.LANE_ONLY: bins from 10k held at 1.0), no refit: lane 0.111 -> 0.102, phase 0.033
  -> 0.032 on the post-hotfix sample (the replays are a separate, pre-hotfix set); it sits below the 27k / 37k budgets,
  so svw is unchanged. Shipped.
- Left: most of the lane dagger gap (0.076 vs 0.178) and Petrifying Bola (0.009 vs 0.036) look like ability tiers;
  Vyper's real order was rechecked in #270 and still not kept.

## Real ability order in the lane only (2026-11-08)

Real players' ability order fixed lane-fifth gaps for several heroes, but adding them to fight.ORDER_HEROES needed a
whole-match corr refit that cost sim_vs_win_raw (Vindicta, Rem, Seven's 27k). New: fight.LANE_ORDER_HEROES follow the
median order (data/ability_order.json) below fight.LANE_ORDER_SOULS (10k net worth) and the popular order after, with
no refit. The damage audit gives their players their real tiers in the lane (as it does ORDER_HEROES' players all
match); AUDIT_LANE_TIER_HEROES=name,.../all is the what-if.

- Post-hotfix sample (post_hotfix_2026-11-07, 2,939 matches) split by match id parity (1,495 / 1,444). Audit of main
  vs AUDIT_LANE_TIER_HEROES=all (every hero not in ORDER_HEROES), AUDIT_FIFTH_SOURCES=1.
- Real lane tiers: lane fifth and phase_distance better on both halves for Lash, Warden, Rem, Billy, Mina, Vyper,
  Deadman Danny, Mo & Krill, Vindicta, Infernus, Wraith (same list picked on half A alone and confirmed on B). Worse
  on both: McGinnis, Holliday, Shiv, Pocket, Grey Talon, Nurse, Drifter, Haze and others.
- The sim itself follows the median order, not each player's own, so the eleven were also audited on the median order
  (AUDIT_REAL_TIERS=0): Rem, Billy, Mina get worse in lane (Rem 0.062 -> 0.072), Infernus and Wraith worse on one half.
  Kept the six that pass both ways: **Lash, Warden, Vyper, Deadman Danny, Mo & Krill, Vindicta**.
- Those six, players-weighted, halves A / B (main -> real lane tiers -> median lane order):
  lane fifth 0.061 -> 0.043 -> 0.027 / 0.061 -> 0.038 -> 0.028; phase 0.032 -> 0.030 -> 0.029 / 0.030 -> 0.028 ->
  0.027; whole-match mix 0.009 -> 0.009 -> 0.012 / 0.011 -> 0.012 -> 0.014 (the corr stays fitted to the
  whole-match mix on the popular order, as with the lane melee point). Vyper lane 0.107 -> 0.029 / 0.090 -> 0.017,
  Vindicta 0.072 -> 0.018 / 0.086 -> 0.027.
- Below the 27k / 37k budgets sim_vs_win scores: the builds it scores keep the popular order and their corr
  (test_skill_order checks the tiers at 27k / 37k), so svw is unchanged by construction.

## Real ability order in the middle of the match (2026-11-08)

Post-hotfix audit of main after #275 (post_hotfix_2026-11-07, 2,939 matches): per fifth 0.034 / 0.027 / 0.021 /
0.022 / 0.029, phase 0.0257. Worst middle fifths (2nd to 4th): Haze (2nd 0.070: Bullet Dance 0.153 real vs 0.098
sim, gun over), Viscous (187 players), Nurse, Vindicta, Apollo, Dynamo, Shiv, Danny.

- Real tiers over the whole match (AUDIT_TIER_HEROES, every hero not in ORDER_HEROES): Haze's 2nd fifth 0.070 ->
  0.043, and the middle fifths better for Holliday, Doorman, Billy, Infernus, Silver; phase mean worse overall
  (0.0257 -> 0.0275: lane and late fifths of many heroes).
- The median order cannot give Haze that: it matches the popular one in the middle (ult tier 0 until 18k), while
  real Hazes average ult tier 0.25 / 0.6 / 1.1 in fifths 2-4, spread over players. Not fixable by an order; left.
- fight.LANE_ORDER_HEROES became fight.ORDER_WINDOWS (hero -> net worth window on the median order, popular outside).
  What-if all heroes on the median order below 27k (AUDIT_ORDER_WINDOWS=all:0:27000, AUDIT_REAL_TIERS=0) on the two
  match-id halves, per fifth vs main; windows set to the fifths better on both halves (~4k / 9.5k / 16.5k / 25k
  bound fifths 2-4), then rerun on both halves: **The Doorman 4k-16.5k, Infernus 4k-16.5k, Wraith 4k-9.5k, Shiv
  4k-9.5k, Baba 9.5k-25k, Lash 0-16.5k (was 0-10k)**. Solomon (2nd fifth only, phase flat) dropped. Billy, Danny,
  Grey Talon, Rat King, Nurse, McGinnis, Yamato, Silver get worse on the median order in the middle.
- Those six, players-weighted, halves A / B: fifths 2-4 [0.029, 0.021, 0.019] -> [0.023, 0.019, 0.020] /
  [0.030, 0.020, 0.022] -> [0.024, 0.018, 0.020]; phase 0.0222 -> 0.0216 / 0.0226 -> 0.0213; whole-match mix
  0.0127 -> 0.0123 / 0.0143 -> 0.0140. Doorman 3rd fifth 0.042 -> 0.036 / 0.028 -> 0.017, Shiv 2nd 0.042 -> 0.030
  / 0.039 -> 0.029, Baba 4th 0.016 -> 0.012 / 0.022 -> 0.015. No refit.
- Every window ends below 25k, under the 27k / 37k budgets sim_vs_win scores: unchanged by construction
  (test_skill_order checks the tiers there).

## Haze's mid-game Bullet Dance: mean real tiers (2026-11-08)

Haze's 2nd fifth was the worst middle-fifth gap after #276 (0.070; Bullet Dance 0.15 real vs 0.10 sim, gun over).
Real Hazes level the ult at widely spread times: mean Bullet Dance tier 0.19 at 6.5k net worth, 0.37 at 11k, 0.62 at
18k (scripts/tier_mean.py on post_hotfix_2026-11-07), while every order (popular and median) keeps it at 0 until
18k. Duels run on expected values (rng None), so a per-fight random tier draw would not average; instead
fight.TIER_MEAN_HEROES gives listed abilities the real mean tier, fractional (deadsim.abilities: an upgrade's values
count x the fraction, scale multipliers interpolate from 1).

- Split-half: mean tiers from one match-id half, Haze audited on the other (AUDIT_TIER_MEAN, AUDIT_TIER_MEAN_FILE).
- All four abilities on mean tiers: 2nd fifth worse (0.074 -> 0.087 / 0.065 -> 0.081). Sleep Dagger's Fixation
  stacks switch on at tier 2 (`tier >= 2`), so its mean 1.46 at 6.5k read as tier 1 and Fixation fell 0.32 -> 0.29.
  Hence only abilities whose upgrades are all values.
- Bullet Dance only, below 16.5k: fifths [0.017, 0.074, 0.029, 0.019, 0.027] -> [0.017, 0.069, 0.024, 0.020,
  0.027] / [0.017, 0.065, 0.029, 0.030, 0.019] -> [0.017, 0.061, 0.024, 0.031, 0.019]; phase 0.029 -> 0.028 /
  0.028 -> 0.027; mix flat. 2nd-fifth Bullet Dance 0.098 -> 0.107 (real 0.15). Shipped.
- Below 27k instead: 4th fifth over (0.019 -> 0.025 / 0.030 -> 0.037), mix +0.002. Not shipped.
- Most of the 2nd-fifth ult gap is not tiers: left open. The limit sits below the 27k / 37k budgets, so sim_vs_win is
  unchanged by construction (test_skill_order checks the tiers there).

## Haze's Bullet Dance in replays; Apollo's lane Sigil (2026-11-08)

After #277 most of Haze's 2nd-fifth Bullet Dance gap (0.107 sim vs 0.15 real) was left. Pair-fight replays
(casts_by_build.py real rows, 259 matches) vs the audit's duels of Haze (phantom_sample, 324 players), by net worth:

- Casts per fight match: real 0.20 / 0.24 / 0.19 at 5-10k / 10-16.5k / 16.5-25k, sim (expected over real fight
  lengths) 0.17 / 0.23 / 0.25. Landed 0.97+ of casts in every bin.
- Damage per fight real / sim 2.3 / 2.0 / 2.0 / 2.0 from 5k up (whole-match fits carry the level). The 5-10k excess
  splits by replay half: 1.63 and 3.21. No phase-specific shortfall in casts, hits per cast (real 25 -> 45,
  sim 15 -> 20, the same ratio across bins) or damage per cast that holds. No source fix; left.
- Same replays, landed share by net worth for the other mid-gap heroes: Deadman Danny's Jettison Fuel lands 1.39x
  early and 0.3x late in both halves, but the audit reads it flat by fifth (1.01 / 1.14 / 1.04 / 0.99 / 0.98): not
  used. Apollo's Disengaging Sigil 1.11 / 1.07 below 10k and ~0.85 late, audit 1.42 / 1.14 / 0.98 / 0.95 / 0.88.
- landing_phase row for the Sigil (no refit), audit halves A / B:
  - held at 1.0 from 15k: lane 0.049 -> 0.038 / 0.067 -> 0.058, but the 3rd fifth went over on both (+0.002 /
    +0.003). Not shipped.
  - **lane-only (from 10k at 1.0)**: lane 0.049 -> 0.038 / 0.067 -> 0.058, 2nd fifth 0.016 -> 0.014 / 0.027 ->
    0.030, 3rd flat, phase 0.029 -> 0.028 / 0.050 -> 0.050, mix +0.002 / +0.001. Shipped. Below the 27k / 37k
    budgets, so sim_vs_win is unchanged.
## Barriers late in the match: others soak them, trigger items aren't always ready (2026-11-08)

The sim's duels put 14% of gun damage into barriers at 90% of the match, real 8% (`scripts/gun_calib/gun_phase.py
--replays`, 160 replays: DamageEvent damage_absorbed). Split by the target's items (real: items held at the hit's
time; sim: the audit duel's target), targets with no barrier item match (0.052 real / 0.055 sim late); holders of one
absorb about 2x in the sim:

| target holds (90%) | real | sim before | sim after |
|---|---|---|---|
| no barrier item | 0.052 | 0.055 | 0.052 |
| Spirit Shielding | 0.169 | 0.337 | 0.209 |
| Reactive Barrier | 0.141 | 0.297 | 0.183 |
| Weapon Shielding | 0.229 | 0.353 | 0.272 |
| all | 0.083 | 0.143 | 0.100 |

Two causes:
- A real target's damage comes ~75% from the hitting attacker (damage-weighted share within +-4 s, 0.81 / 0.77 / 0.75
  at 30 / 60 / 90%), so other enemies soak part of its barrier. `Mechanics.barrier_assist` 0.35 (= TARGET_ASSIST):
  the attacker meets barrier / 1.35. That alone took the late share to 0.118.
- Spirit / Weapon Shielding and Reactive Barrier always started a sim fight ready; real ones are often spent on
  creeps and pokes. `Mechanics.barrier_start_random` 0.5: in half the fights their cooldown starts at a random point
  of its cycle. All fights spent overshot (Spirit Shielding 0.117, Reactive 0.066).

All absorbed shares 30 / 60 / 90%: 0.067 / 0.112 / 0.143 -> 0.050 / 0.077 / 0.100 (real 0.052 / 0.076 / 0.083). The
active barrier items (Divine Barrier, Guardian Ward, Diviner's Kevlar) are still ~2.5x: real holders often cast them
on allies. Damage audit (even half of 5,767 post-hotfix matches, no refit) flat: mix 0.0147 -> 0.0148, phase 0.0258 ->
0.0256. sim_vs_win_raw within (main at #278): 27k A +0.0043, 37k A +0.0029, 27k B +0.0040, 37k B +0.0023. The
overall score's deterministic fights draw the start from the fight phase (as unused_items). Warden vs Seven re-pinned.
The late-game gun tilt it was found under is not changed by this (last-fifth gun -0.0157 -> -0.0153).

## Divine Barrier and Guardian Ward go on teammates half the time: opt-in, off (2026-11-08)

After the barrier fix above, the active barrier items were still ~2.5x real on their holders late (Divine Barrier 0.38
sim vs 0.135 real, Guardian Ward 0.27 vs 0.116). A duel has no teammates, so the holder always got the barrier. With
the `scripts/mechanics/ally_target.py` method (a fresh barrier soak on the caster or a teammate after each cast;
casts from item_use raw, soaks from the 160 gun_phase replays, casts where caster and a teammate both took hits):
self share Divine Barrier 0.39 (83 casts), Guardian Ward 0.51 (266), the self-only Diviner's Kevlar 0.80 (52), so
about 0.5 / 0.65 true. `Mechanics.barrier_ally_cast` {"Divine Barrier": 0.5, "Guardian Ward": 0.35}: in that share
of casts the cooldown is spent and the duel's holder gets nothing (team fights keep team.TeamBarrier).

Late holders (audit duels with the overall score's item use emulated): Divine Barrier 0.36 -> 0.19, Guardian Ward
0.23 -> 0.22, all 0.099 -> 0.091 (real 0.083). sim_vs_win_raw within (main at #279): 27k A -0.0003, 37k A -0.0009,
27k B +0.0001, 37k B -0.0005. Kept off, as plot_armor_self / knight_self. The audit's duels don't apply item_use
(no fight_phase), which also leaves these actives used in every audit fight; Kevlar's gap (0.29-0.41 vs 0.21) is not
ally casts.

## Stalker's DoT breaks early, more so late in the match (2026-11-09)

On the post-hotfix audit (5,767 matches, main at #280) Stalker read 1.08 / 1.05 / 1.09 / 1.18 / 1.30x real by fifth
of the match. Replays (fight_length raw, 11k procs; ticks 0.5 s apart, a new proc after a 0.75 s gap or 10 ticks):
real Stalker DoT ticks per proc by the holder's net worth 8.34 (5k) / 7.37 (9k) / 7.08 (16k) / 6.57 (25k) / 5.97
(37.5k), both match-id halves within 0.1. The audit duels give 8.7 / 8.8 / 9.0 at 30 / 60 / 90% (cut only by deaths).
`Mechanics.stalker_ticks` (data/stalker_ticks.json, scripts/mechanics/stalker_ticks.py): the DoT's damage x min(1,
real ticks at the holder's net worth / 8.8); its bullet shred is left as it was (the replays measured ticks only).
Stalker by fifth -> 1.03 / 0.95 / 0.90 / 0.93 / 0.94; whole audit flat (mix 0.0149, phase 0.0249), no refit.
sim_vs_win_raw within: 27k A -0.0003, 37k A +0.0002, 27k B -0.0003, 37k B +0.0008 (net +0.0004, 2 of 4 up): on.
Barrier ally casts above were kept off at net -0.0004 with 3 of 4 down; this one is a measured DoT break with
the audit tilt gone and sim_vs_win net up.

## Vyper's dagger: real gaps between charges (2026-11-09)

On the post-hotfix audit (5,767 matches, 1,000 Vypers) Screwjab Dagger's share of Vyper's damage read 0.80 / 0.89 /
1.04 / 1.33 / 1.63x real by fifth of the match. Replays (52 post-hotfix matches, the dagger's DamageEvent rows,
analysis/work/vyper_dagger/raw): real damage per hit tracks the sim's growth (sim / real ~1.4 in every fifth, the
landing factor's level), but only ~15% of real hits land on a stack (another hit on that hero within StackDuration),
and past 30% of the match 11% of the gaps between landed daggers are under 5 s (median under 20 s 6.5 s; 58% over
20 s). The sim threw the next charge as soon as AbilityCooldownBetweenCharge allowed (4 s), so 65-72% of its hits
were on a stack, and the T1 charge + T3 refund grew its hits per duel 2.38 -> 3.52 from 10% to 90% of the match.
`mechanics.CHARGE_GAP_ON` puts the dagger on the real gaps (data/charge_gaps.json row from scripts/mechanics/
charge_gaps.py) with `Mechanics.charge_gaps` still off for everyone else: hits per duel 1.92 -> 2.32, 48% on a stack.
Split-half (ability_corr_heroes --split, 2 rounds) against the plain refit on main, held out: mix 0.011 / 0.015 ->
0.009 / 0.011, per-source 0.008 / 0.011 -> 0.012 / 0.013. Vyper refit with it (dagger 1.265 -> 1.603): Vyper audit
mix 0.012 -> 0.010 and phase 0.034 -> 0.022 vs the plain refit, every fifth better; dagger by fifth 0.37 / 0.85 / 1.03
/ 1.33 / 1.66 (plain refit) -> 0.71 / 0.82 / 0.98 / 1.18 / 1.28. sim_vs_win_raw (Vyper only, vs main): 27k A -0.0036,
37k A +0.0228, 27k B -0.0006, 37k B -0.0083 (net +0.0103; the plain refit +0.0092), so on.
Shiv's Serrated Knives (same charged-skillshot shape, 1.3 knives per bleed real vs 3 sim) did not take it: after a
refit the knife tilt stayed and held-out mix got worse.

## Mystic Reverb without the current-health term, shipped (2026-11-09)

- Tyler chose option A of the 2026-11-07 section above (damage accuracy first, sim_vs_win -0.004 accepted).
  items_fx.MysticReverb.CURRENT_HEALTH_BONUS = False, refit on current main with the fresh post-hotfix sample:
  pooled Reverb 0.542 -> 0.675 (audit 1.25), then every hero's Reverb row 2 rounds (item_landing_heroes --item).
- Whole fresh sample: mix 0.0148 -> 0.0146, per-source 0.0183 -> 0.0178, pooled Reverb real/sim 0.78 -> 0.99,
  Reverb hero rows error 0.239 -> 0.023; Grey Talon 0.0123 -> 0.0059, Kelvin 0.0149 -> 0.0069.
- sim_vs_win (same local post-hotfix pools, main vs this): within slot and tier 27k 0.444 -> 0.440, 37k 0.414 -> 0.410,
  damage items 0.337 -> 0.321 / 0.320 -> 0.305 (the expected Reverb cost).


## Mirage's Dust Devil late (2026-11-10)

- Fresh audit (4,000 Phantom+ matches 2026-11-06..11-10, mix 0.0154, per fifth 0.025): Mirage had the biggest per-fifth
  gap after Apollo (0.040, last fifth 0.063): Dust Devil 1.26x and Djinn's Mark 1.17x over real against the gun late.
- Replays (casts_by_build.py real rows, 259 pair-fight matches): Dust Devil hits an enemy hero on 0.68 / 0.82 / 0.60 /
  0.76 of casts below 22k souls, 0.51 at 22-30k and 0.34 past 30k (replay halves 0.67 / 0.32 and 0.32 / 0.35 late).
  The sim landed it at one rate all game. landing_phase.py now has a Mirage row (rel 1.05 / 1.18 / 0.97 / 1.09 / 0.91
  / 0.75 by net worth), then Dust Devil's length_corr refit alone (1.634 -> 1.348, Fire Scarabs and Djinn's Mark
  skipped: the 2026-11-08 refit of all three lowered 37k sim_vs_win).
- Split-half (fit the row on one replay half and the corr on one audit half, audit the other), against the same
  Dust Devil-only refit without the row: per fifth 0.0335 -> 0.0330 and 0.0345 -> 0.0325, per-source 0.0256 -> 0.0254
  and 0.0293 -> 0.0287, mix the same, last fifth 0.0405 -> 0.0400 and 0.0555 -> 0.0530.
- Whole sample (2 seeds): Mirage mix 0.029 -> 0.020, per fifth 0.038 -> 0.031, last fifth 0.058 -> 0.045, Dust Devil
  real/sim 0.81 -> 1.02. sim_vs_win_raw (Mirage only, vs main): 27k A +0.0011, 37k A +0.0005, 27k B +0.0002, 37k B
  -0.0029.
- Not it: Djinn's Mark gaps by net worth. Real marks are dropped more often late (no next mark within 8 s: 0.16 at
  11-19k, 0.41 past 34k), but a log-odds shift of mirage.MARK_GAPS by it left the audit flat (late Djinn's Mark
  share 0.257 -> 0.257, 2 seeds). Real late pops carry fewer marks (mean x1.6 vs 2.2 mid); the rest of the late tilt is the
  generic late gun share ("Late gun tilt").


## Sinclair's Mystic Reverb goes on Vexing Bolt (2026-11-10)

- Fresh audit (same 4,000-match sample as Mirage's section, with Mirage's fix in): Sinclair had the biggest whole-match
  mix gap of the heroes not already worked on (0.030, per fifth 0.030); her Reverb holders (43) got 2.4x more Reverb
  damage than the sim gave them (0.151 of their damage vs 0.063). Her Reverb row was at the 1.0 cap.
- Cause: the sim imbued Reverb on Spectral Assistant, the non-ultimate with the highest listed damage (Vexing Bolt lists
  only MinDamage / MaxDamage, which fight._default_imbue_target doesn't read). Its 15-damage turret shots fill the echo
  threshold slowly. Replays (scripts/mechanics/sinclair_reverb.py, 51 post-hotfix Phantom+ holders): echoes 3 s after
  a hit on the same hero follow Vexing Bolt 274 times, the Assistant 46, Rabbit Hex 4 (328 match none: the echo
  splashes other heroes). fight.IMBUE_OVERRIDE now puts Sinclair's Reverb on Vexing Bolt; her Reverb row refit
  (2 rounds, item_landing_heroes --hero Sinclair --item "Mystic Reverb") 1.0 -> 0.644.
- Split-half (fit on one match_id half of her 352 matches, audit the other) vs main: mix 0.025 -> 0.020 and
  0.034 -> 0.025, per fifth 0.026 -> 0.023 and 0.034 -> 0.025, per-source 0.035 -> 0.029 and 0.032 -> 0.026. Against
  main's imbue with all her item rows refit the same way: mix 0.026 / 0.038, so the refit alone doesn't do it.
  Refitting all her item rows with the override was about the same as Reverb alone; only the Reverb row is changed.
- Whole sample: Sinclair mix 0.030 -> 0.022, per fifth 0.030 -> 0.024, per-source 0.030 -> 0.023, Reverb holders
  real/sim 2.40 -> 0.91. sim_vs_win_raw (Sinclair only, vs main): 27k A -0.0037, 37k A -0.0027, 27k B +0.0129,
  37k B +0.0161.
- Other heroes without a fight_patterns "imbue" row whose damage ability lists no Damage/DPS key may be mis-imbued the
  same way (Kelvin's Frost Grenade case was checked and not kept).


## Celeste's Radiant Daggers by phase (2026-11-10)

- Fresh audit (same 4,000-match sample, main after #287: mix 0.0150, per fifth 0.0247): Celeste had the biggest
  whole-match mix gap of the heroes not already worked on (0.025, per fifth 0.027, lane fifth 0.047). In the lane
  the sim overrated Radiant Daggers (real 0.139 of her damage vs sim 0.190) and underrated the gun; late it
  underrated Shining Wonder (0.178 vs 0.152).
- Replays: her area abilities hit more heroes per main-target hit as the game goes on (ability_area_phase.py --all,
  fight_length raw): Radiant Daggers 0.79x its pooled rate at ~5k souls, 1.20x past 40k (1,202 fights), Dazzling
  Trick 0.83 -> 1.12 (587), Shining Wonder 0.82 -> 1.08 (397). Daggers also land on a hero more often late
  (casts_by_build real rows: 0.48 of casts below 5k -> 0.63 past 30k, both replay halves).
- Split-half (Celeste's matches by match_id parity, 3 seeds each, no refit): all three area rows lowered mix
  0.0240 -> 0.0230 / 0.0237 -> 0.0223, per fifth 0.0280 -> 0.0267 / 0.0287 -> 0.0263, per-source 0.0271 -> 0.0264 /
  0.0294 -> 0.0293. Daggers row alone: mix 0.0230 / 0.0230, per fifth 0.0267 / 0.0270, per-source 0.0260 / 0.0291.
  Refits on top (Daggers-only or all four corrs) were worse held out; a landing_phase Daggers row on top of or
  instead of the area row was no better.
- sim_vs_win_raw (Celeste only, vs main; 27k A / 37k A / 27k B / 37k B): all three rows -0.0063 / -0.0136 / +0.0011 /
  -0.0049; landing row -0.0155 / -0.0040 / -0.0038 / -0.0066; Daggers area row alone -0.0026 / -0.0005 / +0.0014 /
  -0.0017. Shipped: the Daggers row only (ability_area_phase.ONLY).
- Whole sample: Celeste mix 0.025 -> 0.024, per fifth 0.027 -> 0.025, lane fifth 0.047 -> 0.033, last fifth
  0.033 -> 0.029, per-source 0.0274 -> 0.0269; overall audit unchanged (0.0150 / 0.0247).
- Left: Dazzling Trick 0.71x real against the gun in every fifth (its length_corr 2.16 and Shining Wonder's 3.29 are
  large fudges on a prism pop / bounce model that is a guess); Torment Pulse 0.84x.


## Infernus's lane order (2026-11-11)

- Fresh audit (4,000 Phantom+ matches 2026-11-06..11-10, main after #289): Infernus's lane fifth had Flame Dash at 0.196
  of his damage vs real 0.158 (1.24x). In replays (casts_by_build real rows) Flame Dash lands 0.83-0.88 of casts and is
  cast 0.47-0.56 times per fight at every net worth, so neither landing nor cast rate moves with the phase; he had the
  popular order below 4k souls and his players' median order from 4k to 16.5k (fight.ORDER_WINDOWS).
- Median order from 0 (AUDIT_ORDER_WINDOWS="Infernus:0:16500"), Infernus's matches by match_id parity, 3 seeds each:
  lane fifth 0.023 -> 0.010 and 0.016 -> 0.009, 2nd fifth 0.025 -> 0.021 and 0.029 -> 0.024, per fifth 0.021 -> 0.019 and
  0.028 -> 0.027, mix 0.014 -> 0.013 and 0.022 -> 0.022, per-source +0.001 / +0.002 (corrs fitted to the old order).
  Post-hotfix 11-07 sample (853 players, 3 seeds): lane 0.020 -> 0.013, per fifth 0.027 -> 0.026, mix the same.
  The 11-08 check had Infernus fail the lane with the median order; with seed averaging on two samples it now passes.
- Shipped: ORDER_WINDOWS Infernus (0, 16500). The window ends below the 27k / 37k budgets, so sim_vs_win is unchanged.


## Lane order rechecked over seeds (2026-11-11)

- The audit's lane fifth swings ~0.02 by AUDIT_SEED for one hero (Celeste 0.026-0.074, Infernus likewise), so the
  2026-11-08 lane-order picks, made on one seed, could reject heroes wrongly (Infernus was one: "Infernus's lane order").
- Rechecked the heroes with a lane fifth >= 0.04 that are on no order list, median order below 10k souls
  (AUDIT_ORDER_WINDOWS="Hero:0:10000"), match_id halves of the fresh 11-06..11-10 sample, 3 seeds each. Per fifth
  (half 0 / half 1) and lane fifth, base -> median order:
  - Rem 0.028 -> 0.026 / 0.031 -> 0.027, lane 0.066 -> 0.041 / 0.069 -> 0.049
  - Billy 0.033 -> 0.029 / 0.035 -> 0.032, lane 0.050 -> 0.034 / 0.049 -> 0.042, 2nd fifth 0.052 -> 0.032 / 0.047 -> 0.026
  - Mina 0.017 -> 0.015 / 0.017 -> 0.016, lane 0.047 -> 0.028 / 0.048 -> 0.032
  - Abrams 0.027 -> 0.026 / 0.028 -> 0.027, lane 0.091 -> 0.077 / 0.084 -> 0.072
  - Haze 0.023 -> 0.021 / 0.024 -> 0.022, 2nd fifth 0.056 -> 0.037 / 0.048 -> 0.027
  - Nurse 0.046 -> 0.042 / 0.046 -> 0.041 (fails the post-hotfix sample: 0.036 -> 0.037)
  - Worse on both halves: McGinnis (lane 0.03 -> 0.11), Grey Talon, Solomon, Drifter, Pocket.
  Whole-match mix +0.001 to +0.002 for the kept five (corrs fitted to the popular order).
- Post-hotfix 11-07 sample, 3 seeds, per fifth: Rem 0.027 -> 0.025, Billy 0.030 -> 0.026, Mina 0.016 -> 0.014, Abrams
  0.027 -> 0.026, Haze 0.025 -> 0.022 (lane 0.016 -> 0.019, 2nd fifth 0.059 -> 0.035).
- Shipped: Rem, Billy, Mina, Abrams and Haze in fight.LANE_ORDER_HEROES (median order below 10k). Below the 27k / 37k
  budgets, so sim_vs_win is unchanged.


## Mid-game order rechecked over seeds (2026-11-11)

- The 2026-11-08 mid-window picks ("Real ability order in the middle of the match") were one seed. Rechecked the heroes
  it rejected, median order to 16.5k souls (from 4k, or from 0 for the lane heroes Billy and Danny), match_id halves
  of the fresh 11-06..11-10 sample, 3 seeds each. Per fifth (half 0 / half 1), base -> median order:
  - Nurse 0.046 -> 0.039 / 0.045 -> 0.035 (3rd fifth 0.049 -> 0.021 / 0.052 -> 0.020), but mix 0.016 -> 0.014 /
    0.009 -> 0.016 and per-source worse: her corrs were fitted to the popular order.
  - Billy, Silver: flat. Deadman Danny, Grey Talon, Rat King, McGinnis, Yamato: worse.
- Nurse with her corrs refit on one half (2 rounds, ability_corr_heroes.py), audited on the other (3 seeds), against
  the same refit on the popular order: per fifth 0.042 -> 0.037 / 0.045 -> 0.040, per-source 0.0184 -> 0.0176 /
  0.0155 -> 0.0143, mix 0.024 -> 0.025 / 0.015 -> 0.014. Post-hotfix 11-07 sample (no refit): per fifth 0.035 -> 0.031.
- Shipped: ORDER_WINDOWS Nurse Harrow (4000, 16500) + her corrs refit on the whole fresh sample (3 rounds: Leech
  Therapy 1.741 -> 1.708, Lurking Terrors 0.811 -> 0.869). Whole sample (3 seeds): per fifth 0.042 -> 0.033, 2nd/3rd
  fifths 0.036 / 0.051 -> 0.021 / 0.018; mix 0.012 -> 0.015 and per-source 0.008 -> 0.011 (the old corrs were fitted on
  this sample; held out both were better). sim_vs_win_raw (Nurse, vs main): +0.0010 / +0.0008 / +0.0005 / +0.0005.


## Refits rechecked over seeds (2026-11-12)

- Ability corr refits once rejected on a one-seed split-half, retested on the fresh 11-06..11-10 sample: refit on one
  match_id half (2 rounds, ability_corr_heroes.py), audit the other (3 seeds), against no refit. Mix / per fifth /
  per-source (half 0 / half 1):
  - Mina: 0.0117 -> 0.0077 / 0.0110 -> 0.0097, 0.0160 -> 0.0130 / 0.0150 -> 0.0137, 0.024 -> 0.017 / 0.026 -> 0.018
  - Baba: mix 0.017 -> 0.039 / 0.011 -> 0.024 (worse). Shiv, Bebop: mixed. Vindicta: sources much better, per fifth flat,
    lane worse.
- Shipped: Mina's corrs refit on the whole sample (3 rounds: Rake 1.720 -> 1.734, Love Bites 1.107 -> 1.086, Nox Nostra
  1.812 -> 1.995). Whole sample (3 seeds): mix 0.0113 -> 0.0077, per fifth 0.0147 -> 0.0127, per-source 0.024 ->
  0.016. sim_vs_win_raw (Mina, vs main): +0.0053 / +0.0007 / +0.0041 / -0.0003.

## Permanent map pickups (2026-11-11, on since 2026-11-12)

- Fresh audit on main (4,000-match post-hotfix sample from 11-06..11-10, 42k players): the last fifth of the match is
  the worst phase after the lane (per fifth 0.036 / 0.025 / 0.021 / 0.020 / 0.028), and pooled over heroes the sim's
  gun share there is 0.201 vs real 0.213 (earlier checks found no per-player shooting deficit behind it).
- Real players collect permanent pickups from breakables and urn drops (the sample's `power_ups`; validate_stats.py
  rebuilds the real stat sheet as build + pickups). Mean by net worth (scripts/mechanics/map_pickups.py,
  data/map_pickups.json): +3.5% weapon damage, +1.7% fire rate, +2.4 spirit power, +34 health at 12k; +10.6% weapon,
  +5.2% fire rate, +7.8 spirit, +106 health and ~1.9% cooldown / bullet / spirit resist at 37k. The sim's fighters
  had none, and the gun (tooltip x the player's real accuracy) has no fitted factor that could have absorbed it.
- Mechanics.map_pickups (both fighters get the curve at their net worth, fight.make_fighter) with no refit: mix
  0.0150 -> 0.0148, per fifth 0.0247 -> 0.0243, last fifth 0.0278 -> 0.0264, last-fifth gun 0.201 -> 0.206 (mid-game
  gun, already over, 0.244 -> 0.247). Split-half (curve from the other match_id half): mix 0.0155 -> 0.0152 and
  0.0157 -> 0.0155, per fifth 0.0251 -> 0.0249 and 0.0258 -> 0.0257, last fifth 0.0286 -> 0.0273 and 0.0279 -> 0.0268.
- sim_vs_win_raw (27k + 37k, --movement keep, post-hotfix pools): 27k A +0.0000, 37k A -0.0006, 27k B +0.0027,
  37k B -0.0039. Weapon and fire rate pickups alone: -0.0009 / -0.0022 / +0.0034 / -0.0046. At 37k the extra gun lifts
  weapon items (Headshot Booster, Split Shot, Close Quarters) and lowers spirit ones (Extra Spirit, Mystic Expansion)
  against their real edges, the same way a late melee refit did on 2026-11-09. Kept OFF at first (see the held-out check
  below for why it is on now); AUDIT_MAP_PICKUPS=0 runs the damage audit without pickups.
- Held-out win check (2026-11-12). The tuning-window check falls at 37k for any perturbation: negated pickups
  (scale -1) +0.0006 / -0.0061, item phase curves inverted +0.0002 / -0.0006, random-sign +0.0002 / -0.0005 (all days
  pooled, 27k / 37k), so weeks of changes kept only when it rose have fitted it to those days' noise. On fresh builds
  11-06..11-11 (48,230 Ritualist+ matches, never used in tuning; same sim rows): pickups +0.0037 at 27k (day halves
  +0.0005 / +0.0042, hero halves +0.0020 / +0.0059) and -0.0002 at 37k (day halves +0.0007 / +0.0016); negated
  pickups -0.0023 / -0.0070; weapon and fire rate alone +0.0009 / -0.0049. Phantom+ only (thin): +0.0018 / +0.0016.
  Turned ON (Tyler's choice).

## Sinclair's copied ultimate by net worth (2026-11-12)

- Fresh 11-06..11-10 audit (3 seeds): Audience Participation 1.3x over real in the 2nd-4th fifths (0.146 / 0.162 /
  0.186 of her damage vs real 0.112 / 0.128 / 0.149) and under in the last (0.163 vs 0.180).
- Replays (scripts/mechanics/copy_ult_phase.py): Sinclair's pawn deals ~145 damage from another hero's ultimate in the
  12 s after a cast at 7k net worth, 249 at 13k, 501 at 21k, 669 at 29k, 968 at 41k (both match_id halves rise 3-7x).
  The audit duels' copy deals 383 at 6.5k, 392 at 11.5k, 501 at 16k, 772 at 28.5k (~2x).
- Mechanics.copy_ult_phase (on): the copy's factor x real / sim per cast at her net worth, normalised to a mean of 1
  (data/copy_ult_phase.json: 0.55 / 0.85 / 1.16 / 1.26 / 1.50), plus a refit of Audience Participation's corr only
  (2.155 -> 1.798).
- Split-half (corr refit on one match_id half, other half audited over 3 seeds), against the same refit without the
  curve: per fifth 0.0250 -> 0.0247 / 0.0237 -> 0.0223, per-source 0.0252 -> 0.0249 / 0.0261 -> 0.0254, mix 0.0197 ->
  0.0203 / 0.0183 -> 0.0190.
- Whole sample against main (3 seeds): mix 0.0217 -> 0.0193, per fifth 0.0250 -> 0.0227 (2nd-4th fifths 0.030 / 0.025 /
  0.027 -> 0.020 / 0.020 / 0.025), per-source 0.022 -> 0.019. sim_vs_win_raw (Sinclair): +0.0072 / +0.0044 / -0.0046 /
  +0.0001.
- Rejected the same night: Violet's Flow State landing by phase (replays 1.10x its match share in lane, ~0.96x after).
  The row alone moved the audit by ~0.0003 and the refit on top made it worse; sim_vs_win_raw -0.0059 / +0.0003 /
  +0.0047 / +0.0001.


## Item damage by phase (2026-11-12, kept off)

- Survey: the damage audit on main (4,000-match post-hotfix sample, every source with AUDIT_FIFTH_MIN=0.0005), each
  item's share pooled over heroes, sim / real by fifth of the match. Several items' curves differ from real: Tankbuster
  0.72 in the 2nd fifth -> 1.03 in the last, Toxic Bullets 0.76 -> 1.04, Headhunter 0.91 -> 1.11, Mystic Shot 0.93 ->
  1.15, Quicksilver 0.93 -> 1.20, Headshot Booster 1.22 -> 2.09; Split Shot and Ricochet go the other way. Map pickups
  (section above) don't change these.
- Replays (399 post-hotfix matches with hero-vs-hero damage by source) per hero hit: Tankbuster's real release is
  89 / 102 / 108 / 108 from the 2nd to the last fifth while the sim's keeps growing (55 / 60 / 67 / 73); Mystic Shot's
  growth matches real (real 90 -> 141, sim 72 -> 110).
- Mechanics.item_phase (scripts/mechanics/item_phase.py, data/item_phase.json): like melee_phase, a per-item curve fitted
  to the audit's fifths, real / sim over its real-damage-weighted mean (the item_landing level stays), shrunk toward 1,
  at each fifth's log-mean net worth, applied to the item's landing factor at the holder's net worth.
- Split-half (curves from one match_id half's audit, audit the other): 12 items' held-out per-fifth error fell on both
  halves (Mystic Shot 0.077 -> 0.033 / 0.097 -> 0.073, Quicksilver 0.094 -> 0.050 / 0.072 -> 0.035, Headhunter
  0.055 -> 0.029 / 0.069 -> 0.048, Tankbuster 0.041 -> 0.023 / 0.050 -> 0.033, plus Express Shot, Melee Charge, Cold
  Front, Toxic Bullets, Mystic Reverb, Tesla Bullets, Stalker, Mystic Burst); Spirit Burn, Siphon Bullets, Capacitor,
  Torment Pulse, Acolyte's Glove, Escalating Exposure and Headshot Booster were worse or mixed and get no row. Overall
  mix and phase distance moved little (phase 0.0245 -> 0.0242 / 0.0254 -> 0.0254).
- sim_vs_win_raw with the 12 rows: 27k A -0.0004, 37k A -0.0010, 27k B -0.0006, 37k B -0.0015 (pooled days 27k
  -0.0007, 37k -0.0013). Putting any one item's rows back changes it by 0.0001 or less: the drop is spread over other
  items' gains through the popular builds. Kept OFF; the audit can run with it (AUDIT_ITEM_PHASE=1).


## December label change, Riposte rework and a December retune (2026-12-27)

- Drift: on a 4,000-match Phantom+ sample from the last days before 2026-12-27 (match ids 160.74M-161.71M, validation/fresh_2026-12-27_sample.jsonl.gz in the shared
  folder) main's audit read 0.035 (per fifth 0.042) against 0.021 / 0.030 on the November 11-24 sample. Every
  calibration predates the Nov 28 / Nov 30 / Dec 2 / Dec 11 hotfixes, and the API changed its damage labels.
- Label change: December samples have none of the amp labels the sim books apart (upgrade_escalating_exposure ~1% of all
  damage in November, ability_magician_animalhexarea, citadel_ability_chrono_pulse_grenade_AMP, ability_drifter_hunger,
  ability_punkgoat_blasted, ability_blood_shards_amplification): the matrix now books an amp under the hit it amplified.
  engine.AMP_BOOKING "merged" books them so; the amp keeps its own landing factor, so totals are unchanged and only the
  labels move (tests/test_damage_booking.py). The default stays "split": overall_search (kill_cut, area_damage) and
  survival weight damage by source name, so the searches keep the labels they were built with. damage_audit.py and
  landing_rates.py (refit_landing_heroes.py) switch to the sample's booking (landing_rates.amp_booking_of: amp labels over
  1e-4 of all damage = split); other scripts that compare with a December sample need DEADSIM_AMP_BOOKING=merged.
- Riposte: since the late-November hotfix the counter-attack is its own spirit hit (Damage 100, T2 +100, slow, no stun,
  no melee-resist cut; StunDuration and MeleeResistReduction are gone from the data, so the old stun had no duration).
  December samples book ~9% of Apollo's damage under ability_fencer_riposte and his basic melee fell 0.24 -> 0.02 of it.
  fencer.Riposte deals Damage under Riposte instead of the follow-up melee when the data has Damage.
- Label check: damage_audit.label_alerts lists API labels the game data has no item or ability for, sources real players
  deal that the sim books nothing under, and sources the sim deals that the real matches have none of (heroes with 40+
  players). On the December sample, once the amps are merged, only Graves's Split Shot remains: her holders book no
  Split Shot damage in the API (0 over 207 holders in November, 404 in December) while the sim books ~2% of her damage
  under it. Known, not alerted (LABEL_KNOWN); open whether the game books the copies as gun.
- Retune on December games: the sample split by match order, even matches to fit, odd held out. The 10 furthest heroes on
  the fitting half after the label fix (Kelvin, Apollo, Mirage, Lash, Baba, Venator, Nurse Harrow, Rem, Billy, Yamato,
  150+ players each): melee rate (melee_audit_fit.py, 2 rounds), then 2 rounds of ability corrections
  (ability_corr_heroes.py) and per-hero item rows (item_landing_heroes.py --hero). Real December players melee far less
  than the rates had (melee real/sim 0.32 Apollo, 0.53 Baba, 0.59 Lash, 0.62 Rem, 0.68 Mirage, 0.70 Yamato, 0.81 Billy).
- Held-out half (2,000 matches, 21,654 player-matches), players-weighted whole-match / per-fifth distance: main
  0.0352 / 0.0415, label fix 0.0277 / 0.0349, label fix + retune 0.0211 / 0.0300. Every retuned hero is closer than on
  main (per fifth): Kelvin 0.064 -> 0.033, Apollo 0.120 -> 0.031, Mirage 0.060 -> 0.040, Lash 0.056 -> 0.022, Baba
  0.068 -> 0.016, Venator 0.042 -> 0.028, Nurse Harrow 0.038 -> 0.037, Rem 0.051 -> 0.024, Billy 0.055 -> 0.027,
  Yamato 0.035 -> 0.026.
- Win check (sim_vs_win_raw on the 10 heroes, 27k/37k x day halves A/B of the 10-31..11-05 edges, tuned vs main):
  Kelvin -0.036 (+0.008 / +0.015 / -0.088 / -0.080), Yamato -0.039 (all four -0.04), Lash -0.012 (all four down), Baba
  -0.008, Venator -0.005, Billy -0.004, Mirage -0.002, Rem / Nurse Harrow -0.001, Apollo +0.001. Kelvin, Yamato and Lash
  are held back for Tyler's call (their rows: analysis/work/dec_retune/held_rows_kelvin_yamato_lash.json in the shared
  folder); the other 7 shipped. Held-out with the 7: 0.0240 / 0.0324 (Kelvin 0.079, Lash 0.056, Yamato 0.035 per
  fifth, as with the label fix alone). The edges predate every hotfix the retune follows.
- Weekly drift check (scripts/drift_check.py, .github/workflows/drift-check.yml, Mondays): the audit on 2,000 fresh
  Phantom+ matches against validation/drift/baseline.json (the held-out audit of what shipped); drift = mean distance up by more
  than 0.005 and 25%, a hero (60+ players) per fifth up by 0.03 and 50%, or any label alert. Reports go to
  validation/drift/ and an issue labelled sim-drift. Small samples read higher (120 matches: 0.032 / 0.047), so the
  check samples as many matches as the baseline had.
- Not done: guns were not refit after the Nov 30 +4% bullet damage (build.py warns for Graves and Danny, whose
  gun_calibration rows carry the old numbers); the next furthest heroes on the held-out half are Drifter 0.043, Vindicta
  0.041, Bebop 0.039, Shiv 0.037.
