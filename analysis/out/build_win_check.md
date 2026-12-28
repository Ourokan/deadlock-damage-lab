# Recommended builds vs real win edge

Per-hero real win edge (Ritualist+, current patch builds, matched on hero/time/lead/own souls, vs other same-slot same-tier items, shrunk toward the item's all-hero edge, lowered for items the hero seldom buys) for every item in the Phantom+ "Best overall" builds. Clearly negative = upper 95% bound < 0. Script `analysis/scripts/build_win_check.py`.

Edges: patch 09-29-2026, matches 2026-11-13 to 2026-12-27, 330,618 Ritualist+ matches (refreshed 2026-12-28T02:09:17Z).

- Recommended item slots with data: 1940; mean edge +1.3 (popular builds +0.3); clearly positive 1088, clearly negative 67.

Findings 2026-10-24 (one-off checks, not rerun by this script):
- Sim marginal item value (popular Phantom+ build + item, overall score per soul, z-scored within slot/tier) vs real per-hero edge, 16 heroes x 27k/37k, 4,515 pairs: Pearson 0.05, Spearman 0.07. The 1v1 damage-before-death score does not rank items the way real wins do.
- Sim loves / real hates: Metal Skin, Decay, Rusted Barrel, Return Fire, Capacitor, Arctic Blast, Rebuttal, Stalker, Silence Wave. Real loves / sim hates: Heroic Aura, Blood Tribute, Mystic Reverb, Cheat Death, Greater Expansion, Divine Barrier (team auras, AoE, death saves: outside a 1v1).
- Decay ticks running on past a refill (the immortal enemy's 'kill') are not the cause: ending them moves Decay's value < 1%. Its sim damage matches real (real/sim 1.39); the damage just doesn't turn into wins.
- Real edges are robust to matching: lead buckets 1,000 instead of 2,500 souls and own-souls buckets 750 instead of 1,500 give item edges correlated 0.99 with these. Items bought while behind still lose at equal lead (mean lead at purchase vs edge r = 0.5), so part of a negative edge may be unobserved game state (deaths, enemy picks), not the item.

## Recommended items that lose real games (hero x budget count)

| Item | slot/tier | builds | heroes (edge) |
|---|---|---:|---|
| Kinetic Dash | weapon 2 | 25 | Wraith -4.4, Mina -4.1, Warden -4.1, Seven -3.9, Silver -3.5, Haze -2.4, Celeste -2.2, Drifter -0.6 |
| Stalker | weapon 2 | 7 | Yamato -1.5, Billy -1.1, Drifter -0.9 |
| Escalating Exposure | spirit 4 | 7 | Victor -2.3, Lady Geist -0.9, Shiv -0.8, Kelvin -0.7 |
| Spirit Snatch | spirit 3 | 6 | Billy -1.3, Abrams -0.8 |
| Sprint Boots | vitality 1 | 6 | Mina -3.3, Lady Geist -2.3, Graves -2.1, Paradox -0.8 |
| Melee Charge | weapon 2 | 4 | Venator -0.7, Abrams -0.4 |
| Enchanter's Emblem | vitality 2 | 2 | Bebop -0.6 |
| Titanic Magazine | weapon 2 | 2 | Vyper -3.2, Warden -0.5 |
| Tankbuster | spirit 3 | 1 | Apollo -0.8 |
| Extra Charge | spirit 1 | 1 | Baba -1.1 |
| Indomitable | vitality 4 | 1 | Deadman Danny -1.3 |
| Battle Vest | vitality 2 | 1 | Haze -0.8 |
| Arcane Surge | spirit 2 | 1 | McGinnis -1.0 |
| Toxic Bullets | weapon 3 | 1 | Mina -0.7 |
| Guardian Ward | vitality 2 | 1 | Paige -0.9 |
| Rapid Recharge | spirit 3 | 1 | Paige -0.5 |

## Strong items the sim never picks (edge >= +1.5, lower 95% bound > 0)

| Item | slot/tier | heroes | heroes (edge) |
|---|---|---:|---|
| Ethereal Shift | spirit 4 | 16 | Ivy +4.1, Mina +3.8, Drifter +3.0, Violet +2.9, Venator +2.6, Shiv +2.6, Celeste +2.4, Nurse Harrow +2.2, Victor +2.1, Abrams +2.0, Billy +2.0, Pocket +2.0, Infernus +1.9, Solomon +1.7, Calico +1.7, Apollo +1.7 |
| Mystic Reverb | spirit 4 | 15 | Lash +4.8, Deadman Danny +3.5, Grey Talon +3.5, Drifter +3.4, Bebop +3.4, Sinclair +3.1, Violet +3.0, Solomon +2.9, Rem +2.4, Yamato +2.3, Rat King +2.2, Apollo +2.1, Viscous +2.0, Holliday +1.6, Shiv +1.5 |
| Frenzy | weapon 4 | 14 | Bebop +3.8, Billy +3.5, Venator +3.5, Dynamo +3.0, Yamato +2.9, Lady Geist +2.9, Warden +2.8, Victor +2.7, Abrams +2.7, Shiv +2.2, Drifter +2.1, Silver +2.1, Haze +2.0, Rat King +1.7 |
| Witchmail | vitality 4 | 10 | Victor +3.5, Lash +3.1, Infernus +3.0, Dynamo +2.4, Apollo +2.3, Solomon +2.2, Kelvin +2.0, Warden +1.8, Viscous +1.6, Lady Geist +1.6 |
| Silencer | weapon 4 | 10 | Rem +2.6, McGinnis +2.6, Wraith +2.6, Billy +2.4, Infernus +2.3, Ivy +2.3, Calico +2.2, Haze +2.2, Deadman Danny +2.0, Graves +1.7 |
| Weakening Headshot | weapon 2 | 10 | Seven +2.8, Warden +2.6, Mina +2.5, Paradox +2.1, The Doorman +2.0, Grey Talon +1.9, Calico +1.9, Drifter +1.9, Vyper +1.8, Wraith +1.8 |
| Grit | vitality 1 | 9 | Baba +2.6, Calico +2.2, Infernus +1.9, Violet +1.8, Wraith +1.8, Celeste +1.7, Grey Talon +1.7, Vyper +1.7, Ivy +1.5 |
| Colossus | vitality 4 | 8 | Bebop +3.5, Apollo +3.1, Venator +2.6, Yamato +2.3, Abrams +1.9, Drifter +1.8, Warden +1.7, Billy +1.6 |
| upgrade_white_elephant_gift | spirit 1 | 8 | Bebop +6.1, Mo & Krill +4.3, Drifter +3.9, Lash +3.7, Shiv +3.5, Venator +3.2, Seven +3.0, Haze +2.7 |
| Lucky Shot | weapon 4 | 8 | Grey Talon +3.3, Yamato +2.9, Ivy +2.7, Calico +2.5, The Doorman +2.4, Rem +2.2, McGinnis +2.1, Bebop +2.0 |
| Magic Carpet | spirit 4 | 7 | Lash +6.2, McGinnis +5.3, Solomon +4.1, Graves +2.9, Abrams +2.8, Sinclair +2.7, Dynamo +2.5 |
| Berserker | weapon 3 | 7 | Vyper +3.1, Billy +2.3, Shiv +1.9, Abrams +1.9, Dynamo +1.8, Apollo +1.8, Bebop +1.6 |
| Scourge | spirit 4 | 7 | Victor +2.5, Paige +2.5, Apollo +2.4, Viscous +2.4, Rem +2.1, Baba +2.0, Mo & Krill +1.8 |
| Spirit Burn | spirit 4 | 7 | Lash +3.0, Ivy +2.2, Sinclair +2.1, Infernus +2.0, Bebop +1.7, Drifter +1.6, Deadman Danny +1.5 |
| Healing Tempo | vitality 4 | 7 | Venator +4.5, Dynamo +3.6, Haze +3.0, Wraith +3.0, Victor +2.4, McGinnis +2.1, Ivy +2.1 |
| Slowing Bullets | weapon 2 | 6 | Grey Talon +3.1, Calico +2.5, Drifter +2.3, Abrams +2.2, Silver +2.0, Shiv +1.6 |
| Compress Cooldown | spirit 2 | 6 | Billy +2.6, Victor +2.6, Shiv +2.1, Mina +2.0, Baba +1.8, Calico +1.8 |
| Superior Cooldown | spirit 3 | 5 | Mirage +2.8, Baba +2.1, Vindicta +1.8, Celeste +1.6, Shiv +1.5 |
| Diviner's Kevlar | vitality 4 | 5 | McGinnis +4.3, Kelvin +3.4, Lash +3.0, Yamato +2.8, Calico +1.8 |
| Duration Extender | spirit 2 | 4 | Grey Talon +2.5, Kelvin +1.9, Abrams +1.9, Viscous +1.6 |
| Debuff Reducer | vitality 2 | 4 | Paradox +2.4, Calico +1.8, Abrams +1.8, Rat King +1.7 |
| Warp Stone | vitality 3 | 4 | Lady Geist +3.1, Ivy +2.6, Victor +2.6, Apollo +2.3 |
| Hunter's Aura | weapon 3 | 4 | Venator +2.7, Billy +1.8, Apollo +1.8, Rat King +1.7 |
| Fleetfoot | weapon 2 | 4 | Victor +2.6, Wraith +2.5, Warden +2.3, Dynamo +2.1 |
| Spiritual Overflow | weapon 4 | 4 | Mina +2.3, Graves +2.2, Haze +1.9, Vyper +1.5 |
| Siphon Bullets | vitality 4 | 4 | Graves +2.1, Victor +1.9, Warden +1.9, Haze +1.9 |
| Extra Spirit | spirit 1 | 4 | Vyper +5.4, Haze +2.3, Victor +1.9, Infernus +1.6 |
| Recharging Rush | weapon 2 | 4 | McGinnis +2.3, Lash +2.3, Haze +1.7, Viscous +1.6 |
| Spirit Lifesteal | vitality 2 | 4 | Vyper +2.8, Ivy +2.2, Wraith +1.9, Sinclair +1.7 |
| Dispel Magic | vitality 3 | 4 | Kelvin +2.5, Vindicta +1.7, Violet +1.6, Seven +1.5 |
| Mystic Expansion | spirit 1 | 3 | Billy +2.3, Baba +2.1, Kelvin +1.6 |
| Extended Magazine | weapon 1 | 3 | Dynamo +2.5, Vindicta +2.3, Seven +1.5 |
| upgrade_six_geese_a_laying_hatched | spirit 2 | 3 | Haze +4.1, Vindicta +3.8, Lash +2.9 |
| Ballistic Enchantment | weapon 3 | 3 | Paradox +1.9, Lady Geist +1.8, Viscous +1.6 |
| Spellslinger | weapon 4 | 3 | Wraith +2.5, Lash +1.9, Rat King +1.6 |
| Spellbreaker | vitality 4 | 2 | Apollo +1.7, Dynamo +1.6 |
| Enduring Speed | vitality 2 | 2 | Yamato +1.9, Bebop +1.9 |
| High-Velocity Rounds | weapon 1 | 2 | Shiv +1.9, Deadman Danny +1.6 |
| Restorative Shot | weapon 1 | 2 | Graves +1.9, Violet +1.8 |
| Extra Stamina | vitality 1 | 2 | Lady Geist +1.7, Graves +1.6 |
| Stamina Mastery | vitality 3 | 2 | McGinnis +3.2, Graves +1.6 |
| Vampiric Burst | vitality 4 | 2 | Holliday +2.2, Grey Talon +2.2 |
| Boundless Spirit | spirit 4 | 2 | Warden +2.8, Haze +2.4 |
| upgrade_static_sweater | vitality 3 | 2 | Infernus +4.2, Mo & Krill +3.3 |
| Long Range | weapon 2 | 2 | Lash +2.0, Rat King +1.6 |
| Healing Nova | vitality 3 | 2 | Paige +1.9, Rem +1.6 |
| Superior Duration | spirit 3 | 2 | Violet +2.4, Rem +1.8 |
| Fury Trance | vitality 3 | 2 | Yamato +3.0, Vindicta +1.6 |
| Spirit Strike | spirit 1 | 1 | Bebop +2.5 |
| Hollow Point | weapon 3 | 1 | Calico +2.5 |
| Bullet Lifesteal | vitality 2 | 1 | Calico +2.3 |
| Indomitable | vitality 4 | 1 | Dynamo +1.6 |
| Rapid Recharge | spirit 3 | 1 | Haze +5.0 |
| Extra Charge | spirit 1 | 1 | Haze +2.9 |
| upgrade_new_years_countdown | weapon 3 | 1 | Haze +2.6 |
| Improved Spirit | spirit 2 | 1 | Haze +1.6 |
| Bullet Resist Shredder | spirit 2 | 1 | Holliday +1.5 |
| Crippling Headshot | weapon 4 | 1 | Ivy +1.6 |
| Kinetic Dash | weapon 2 | 1 | Lady Geist +2.0 |
| Cheat Death | vitality 4 | 1 | McGinnis +4.2 |
| Mystic Vulnerability | spirit 2 | 1 | Mo & Krill +1.5 |
| upgrade_christmas_miracle | vitality 3 | 1 | Paige +3.2 |
| Lightning Scroll | spirit 4 | 1 | Seven +3.2 |
| Mystic Slow | spirit 2 | 1 | Seven +1.9 |
| Inhibitor | vitality 4 | 1 | Silver +1.7 |
| Rebuttal | vitality 1 | 1 | Solomon +2.9 |
| Bullet Resilience | vitality 3 | 1 | Solomon +2.4 |
| Veil Walker | vitality 3 | 1 | The Doorman +1.9 |
| Healing Booster | vitality 2 | 1 | Venator +6.0 |
| Extra Health | vitality 1 | 1 | Victor +1.8 |
| Fortitude | vitality 3 | 1 | Vindicta +1.8 |
| Mystic Burst | spirit 1 | 1 | Violet +1.8 |
| Lifestrike | vitality 3 | 1 | Viscous +2.2 |
| Sprint Boots | vitality 1 | 1 | Warden +2.4 |
| Rapid Rounds | weapon 1 | 1 | Wraith +1.9 |
| Split Shot | weapon 2 | 1 | Yamato +4.2 |
| Melee Charge | weapon 2 | 1 | Yamato +1.7 |

## Per hero

### Abrams
- 10k: Melee Charge -0.4
- 18k: Melee Charge -0.4, Spirit Snatch -0.8
- 27k: Spirit Snatch -0.8
- 37k: Melee Charge -0.4
- never picked: Magic Carpet +2.8, Frenzy +2.7, Slowing Bullets +2.2, Ethereal Shift +2.0, Colossus +1.9, Duration Extender +1.9, Berserker +1.9, Debuff Reducer +1.8

### Apollo
- 50k: Tankbuster -0.8
- never picked: Colossus +3.1, Scourge +2.4, Warp Stone +2.3, Witchmail +2.3, Mystic Reverb +2.1, Berserker +1.8, Hunter's Aura +1.8, Spellbreaker +1.7

### Baba
- 10k: Extra Charge -1.1
- never picked: Grit +2.6, Mystic Expansion +2.1, Superior Cooldown +2.1, Scourge +2.0, Compress Cooldown +1.8

### Bebop
- 10k: Enchanter's Emblem -0.6
- 37k: Enchanter's Emblem -0.6
- never picked: upgrade_white_elephant_gift +6.1, Frenzy +3.8, Colossus +3.5, Mystic Reverb +3.4, Spirit Strike +2.5, Lucky Shot +2.0, Enduring Speed +1.9, Spirit Burn +1.7

### Billy
- 10k: Spirit Snatch -1.3
- 27k: Stalker -1.1, Spirit Snatch -1.3
- 37k: Stalker -1.1, Spirit Snatch -1.3
- 50k: Stalker -1.1, Spirit Snatch -1.3
- never picked: Frenzy +3.5, Compress Cooldown +2.6, Silencer +2.4, Berserker +2.3, Mystic Expansion +2.3, Ethereal Shift +2.0, Hunter's Aura +1.8, Colossus +1.6

### Calico
- never picked: Lucky Shot +2.5, Hollow Point +2.5, Slowing Bullets +2.5, Bullet Lifesteal +2.3, Silencer +2.2, Grit +2.2, Weakening Headshot +1.9, Compress Cooldown +1.8

### Celeste
- 10k: Kinetic Dash -2.2
- 18k: Kinetic Dash -2.2
- 27k: Kinetic Dash -2.2
- 37k: Kinetic Dash -2.2
- never picked: Ethereal Shift +2.4, Grit +1.7, Superior Cooldown +1.6

### Deadman Danny
- 50k: Indomitable -1.3
- never picked: Mystic Reverb +3.5, Silencer +2.0, High-Velocity Rounds +1.6, Spirit Burn +1.5

### Drifter
- 10k: Kinetic Dash -0.6
- 18k: Kinetic Dash -0.6
- 27k: Kinetic Dash -0.6
- 37k: Stalker -0.9, Kinetic Dash -0.6
- 50k: Stalker -0.9, Kinetic Dash -0.6
- never picked: upgrade_white_elephant_gift +3.9, Mystic Reverb +3.4, Ethereal Shift +3.0, Slowing Bullets +2.3, Frenzy +2.1, Weakening Headshot +1.9, Colossus +1.8, Spirit Burn +1.6

### Dynamo
- never picked: Healing Tempo +3.6, Frenzy +3.0, Extended Magazine +2.5, Magic Carpet +2.5, Witchmail +2.4, Fleetfoot +2.1, Berserker +1.8, Spellbreaker +1.6

### Graves
- 18k: Sprint Boots -2.1
- never picked: Magic Carpet +2.9, Spiritual Overflow +2.2, Siphon Bullets +2.1, Restorative Shot +1.9, Silencer +1.7, Extra Stamina +1.6, Stamina Mastery +1.6

### Grey Talon
- never picked: Mystic Reverb +3.5, Lucky Shot +3.3, Slowing Bullets +3.1, Duration Extender +2.5, Vampiric Burst +2.2, Weakening Headshot +1.9, Grit +1.7

### Haze
- 10k: Battle Vest -0.8, Kinetic Dash -2.4
- 18k: Kinetic Dash -2.4
- 27k: Kinetic Dash -2.4
- never picked: Rapid Recharge +5.0, upgrade_six_geese_a_laying_hatched +4.1, Healing Tempo +3.0, Extra Charge +2.9, upgrade_white_elephant_gift +2.7, upgrade_new_years_countdown +2.6, Boundless Spirit +2.4, Extra Spirit +2.3

### Holliday
- never picked: Vampiric Burst +2.2, Mystic Reverb +1.6, Bullet Resist Shredder +1.5

### Infernus
- never picked: upgrade_static_sweater +4.2, Witchmail +3.0, Silencer +2.3, Spirit Burn +2.0, Ethereal Shift +1.9, Grit +1.9, Extra Spirit +1.6

### Ivy
- never picked: Ethereal Shift +4.1, Lucky Shot +2.7, Warp Stone +2.6, Silencer +2.3, Spirit Burn +2.2, Spirit Lifesteal +2.2, Healing Tempo +2.1, Crippling Headshot +1.6

### Kelvin
- 37k: Escalating Exposure -0.7
- 50k: Escalating Exposure -0.7
- never picked: Diviner's Kevlar +3.4, Dispel Magic +2.5, Witchmail +2.0, Duration Extender +1.9, Mystic Expansion +1.6

### Lady Geist
- 18k: Sprint Boots -2.3
- 37k: Sprint Boots -2.3
- 50k: Escalating Exposure -0.9
- never picked: Warp Stone +3.1, Frenzy +2.9, Kinetic Dash +2.0, Ballistic Enchantment +1.8, Extra Stamina +1.7, Witchmail +1.6

### Lash
- never picked: Magic Carpet +6.2, Mystic Reverb +4.8, upgrade_white_elephant_gift +3.7, Witchmail +3.1, Diviner's Kevlar +3.0, Spirit Burn +3.0, upgrade_six_geese_a_laying_hatched +2.9, Recharging Rush +2.3

### McGinnis
- 50k: Arcane Surge -1.0
- never picked: Magic Carpet +5.3, Diviner's Kevlar +4.3, Cheat Death +4.2, Stamina Mastery +3.2, Silencer +2.6, Recharging Rush +2.3, Lucky Shot +2.1, Healing Tempo +2.1

### Mina
- 27k: Sprint Boots -3.3, Kinetic Dash -4.1
- 37k: Toxic Bullets -0.7, Kinetic Dash -4.1
- 50k: Sprint Boots -3.3, Kinetic Dash -4.1
- never picked: Ethereal Shift +3.8, Weakening Headshot +2.5, Spiritual Overflow +2.3, Compress Cooldown +2.0

### Mirage
- never picked: Superior Cooldown +2.8

### Mo & Krill
- never picked: upgrade_white_elephant_gift +4.3, upgrade_static_sweater +3.3, Scourge +1.8, Mystic Vulnerability +1.5

### Nurse Harrow
- never picked: Ethereal Shift +2.2

### Paige
- 10k: Guardian Ward -0.9
- 50k: Rapid Recharge -0.5
- never picked: upgrade_christmas_miracle +3.2, Scourge +2.5, Healing Nova +1.9

### Paradox
- 50k: Sprint Boots -0.8
- never picked: Debuff Reducer +2.4, Weakening Headshot +2.1, Ballistic Enchantment +1.9

### Pocket
- never picked: Ethereal Shift +2.0

### Rat King
- never picked: Mystic Reverb +2.2, Debuff Reducer +1.7, Hunter's Aura +1.7, Frenzy +1.7, Spellslinger +1.6, Long Range +1.6

### Rem
- never picked: Silencer +2.6, Mystic Reverb +2.4, Lucky Shot +2.2, Scourge +2.1, Superior Duration +1.8, Healing Nova +1.6

### Seven
- 18k: Kinetic Dash -3.9
- never picked: Lightning Scroll +3.2, upgrade_white_elephant_gift +3.0, Weakening Headshot +2.8, Mystic Slow +1.9, Dispel Magic +1.5, Extended Magazine +1.5

### Shiv
- 37k: Escalating Exposure -0.8
- 50k: Escalating Exposure -0.8
- never picked: upgrade_white_elephant_gift +3.5, Ethereal Shift +2.6, Frenzy +2.2, Compress Cooldown +2.1, High-Velocity Rounds +1.9, Berserker +1.9, Slowing Bullets +1.6, Mystic Reverb +1.5

### Silver
- 37k: Kinetic Dash -3.5
- 50k: Kinetic Dash -3.5
- never picked: Frenzy +2.1, Slowing Bullets +2.0, Inhibitor +1.7

### Sinclair
- never picked: Mystic Reverb +3.1, Magic Carpet +2.7, Spirit Burn +2.1, Spirit Lifesteal +1.7

### Solomon
- never picked: Magic Carpet +4.1, Mystic Reverb +2.9, Rebuttal +2.9, Bullet Resilience +2.4, Witchmail +2.2, Ethereal Shift +1.7

### The Doorman
- never picked: Lucky Shot +2.4, Weakening Headshot +2.0, Veil Walker +1.9

### Venator
- 18k: Melee Charge -0.7
- never picked: Healing Booster +6.0, Healing Tempo +4.5, Frenzy +3.5, upgrade_white_elephant_gift +3.2, Hunter's Aura +2.7, Colossus +2.6, Ethereal Shift +2.6

### Victor
- 37k: Escalating Exposure -2.3
- 50k: Escalating Exposure -2.3
- never picked: Witchmail +3.5, Frenzy +2.7, Compress Cooldown +2.6, Warp Stone +2.6, Fleetfoot +2.6, Scourge +2.5, Healing Tempo +2.4, Ethereal Shift +2.1

### Vindicta
- never picked: upgrade_six_geese_a_laying_hatched +3.8, Extended Magazine +2.3, Superior Cooldown +1.8, Fortitude +1.8, Dispel Magic +1.7, Fury Trance +1.6

### Violet
- never picked: Mystic Reverb +3.0, Ethereal Shift +2.9, Superior Duration +2.4, Restorative Shot +1.8, Grit +1.8, Mystic Burst +1.8, Dispel Magic +1.6

### Viscous
- never picked: Scourge +2.4, Lifestrike +2.2, Mystic Reverb +2.0, Ballistic Enchantment +1.6, Recharging Rush +1.6, Witchmail +1.6, Duration Extender +1.6

### Vyper
- 27k: Titanic Magazine -3.2
- never picked: Extra Spirit +5.4, Berserker +3.1, Spirit Lifesteal +2.8, Weakening Headshot +1.8, Grit +1.7, Spiritual Overflow +1.5

### Warden
- 18k: Titanic Magazine -0.5
- 27k: Kinetic Dash -4.1
- 37k: Kinetic Dash -4.1
- 50k: Kinetic Dash -4.1
- never picked: Boundless Spirit +2.8, Frenzy +2.8, Weakening Headshot +2.6, Sprint Boots +2.4, Fleetfoot +2.3, Siphon Bullets +1.9, Witchmail +1.8, Colossus +1.7

### Wraith
- 18k: Kinetic Dash -4.4
- 27k: Kinetic Dash -4.4
- 37k: Kinetic Dash -4.4
- 50k: Kinetic Dash -4.4
- never picked: Healing Tempo +3.0, Silencer +2.6, Fleetfoot +2.5, Spellslinger +2.5, Rapid Rounds +1.9, Spirit Lifesteal +1.9, Weakening Headshot +1.8, Grit +1.8

### Yamato
- 37k: Stalker -1.5
- 50k: Stalker -1.5
- never picked: Split Shot +4.2, Fury Trance +3.0, Frenzy +2.9, Lucky Shot +2.9, Diviner's Kevlar +2.8, Colossus +2.3, Mystic Reverb +2.3, Enduring Speed +1.9

