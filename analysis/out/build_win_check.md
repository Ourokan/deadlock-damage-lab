# Recommended builds vs real win edge

Per-hero real win edge (Ritualist+, current patch builds, matched on hero/time/lead/own souls, vs other same-slot same-tier items, shrunk toward the item's all-hero edge, lowered for items the hero seldom buys) for every item in the Phantom+ "Best overall" builds. Clearly negative = upper 95% bound < 0. Script `analysis/scripts/build_win_check.py`.

Edges: patch 09-29-2026, matches 2026-11-13 to 2026-12-28, 339,399 Ritualist+ matches (refreshed 2026-12-29T20:51:49Z).

- Recommended item slots with data: 1920; mean edge +1.1 (popular builds +0.3); clearly positive 1052, clearly negative 73.

Findings 2026-10-24 (one-off checks, not rerun by this script):
- Sim marginal item value (popular Phantom+ build + item, overall score per soul, z-scored within slot/tier) vs real per-hero edge, 16 heroes x 27k/37k, 4,515 pairs: Pearson 0.05, Spearman 0.07. The 1v1 damage-before-death score does not rank items the way real wins do.
- Sim loves / real hates: Metal Skin, Decay, Rusted Barrel, Return Fire, Capacitor, Arctic Blast, Rebuttal, Stalker, Silence Wave. Real loves / sim hates: Heroic Aura, Blood Tribute, Mystic Reverb, Cheat Death, Greater Expansion, Divine Barrier (team auras, AoE, death saves: outside a 1v1).
- Decay ticks running on past a refill (the immortal enemy's 'kill') are not the cause: ending them moves Decay's value < 1%. Its sim damage matches real (real/sim 1.39); the damage just doesn't turn into wins.
- Real edges are robust to matching: lead buckets 1,000 instead of 2,500 souls and own-souls buckets 750 instead of 1,500 give item edges correlated 0.99 with these. Items bought while behind still lose at equal lead (mean lead at purchase vs edge r = 0.5), so part of a negative edge may be unobserved game state (deaths, enemy picks), not the item.

## Recommended items that lose real games (hero x budget count)

| Item | slot/tier | builds | heroes (edge) |
|---|---|---:|---|
| Kinetic Dash | weapon 2 | 27 | Wraith -5.0, Seven -4.6, Mina -4.5, Graves -4.4, Warden -4.3, Silver -4.0, Haze -2.4, Celeste -2.2, Drifter -0.6 |
| Stalker | weapon 2 | 10 | Yamato -1.6, Billy -1.1, Drifter -0.8 |
| Melee Charge | weapon 2 | 7 | Venator -0.7, Abrams -0.4 |
| Sprint Boots | vitality 1 | 7 | Mina -4.0, Lady Geist -2.2, Graves -2.2, Grey Talon -1.7, Paradox -0.7 |
| Escalating Exposure | spirit 4 | 7 | Victor -2.4, Lady Geist -0.9, Shiv -0.9, Kelvin -0.7 |
| Spirit Snatch | spirit 3 | 4 | Billy -1.2, Abrams -0.9 |
| Tankbuster | spirit 3 | 2 | Apollo -0.9 |
| Extra Charge | spirit 1 | 1 | Baba -1.0 |
| Enchanter's Emblem | vitality 2 | 1 | Bebop -0.6 |
| Greater Expansion | spirit 3 | 1 | Bebop -1.6 |
| Battle Vest | vitality 2 | 1 | Haze -0.8 |
| Arcane Surge | spirit 2 | 1 | McGinnis -1.1 |
| Toxic Bullets | weapon 3 | 1 | Mina -0.7 |
| Guardian Ward | vitality 2 | 1 | Paige -0.9 |
| Rapid Recharge | spirit 3 | 1 | Paige -0.5 |
| Titanic Magazine | weapon 2 | 1 | Warden -0.5 |

## Strong items the sim never picks (edge >= +1.5, lower 95% bound > 0)

| Item | slot/tier | heroes | heroes (edge) |
|---|---|---:|---|
| Frenzy | weapon 4 | 12 | Venator +3.4, Billy +3.4, Bebop +3.2, Warden +2.8, Abrams +2.8, Lady Geist +2.8, Dynamo +2.6, Victor +2.3, Drifter +2.0, Shiv +1.9, Haze +1.9, Rat King +1.7 |
| Ethereal Shift | spirit 4 | 11 | Mina +3.7, Violet +3.0, Drifter +2.8, Shiv +2.5, Celeste +2.3, Abrams +2.0, Victor +2.0, Pocket +1.9, Nurse Harrow +1.9, Infernus +1.9, Solomon +1.8 |
| Mystic Reverb | spirit 4 | 11 | Lash +4.7, Grey Talon +3.5, Deadman Danny +3.5, Bebop +3.3, Drifter +3.2, Sinclair +3.2, Violet +3.1, Solomon +2.9, Rem +2.4, Viscous +2.0, Apollo +2.0 |
| Witchmail | vitality 4 | 8 | Victor +3.5, Infernus +2.8, Solomon +2.4, Dynamo +2.3, Apollo +2.3, Kelvin +1.9, Warden +1.8, Lady Geist +1.7 |
| Grit | vitality 1 | 8 | Baba +2.5, Celeste +2.5, Violet +2.0, Nurse Harrow +1.8, Vyper +1.8, Wraith +1.8, Grey Talon +1.6, Dynamo +1.6 |
| Silencer | weapon 4 | 8 | Wraith +2.5, McGinnis +2.5, Infernus +2.5, Rem +2.5, Ivy +2.4, Billy +2.3, Calico +2.1, Graves +1.8 |
| Compress Cooldown | spirit 2 | 7 | Victor +2.8, Billy +2.7, Venator +2.3, Mina +2.1, Shiv +2.0, Baba +1.9, Calico +1.9 |
| Weakening Headshot | weapon 2 | 7 | Mina +2.8, Paradox +2.2, The Doorman +2.1, Calico +2.1, Wraith +1.8, Grey Talon +1.7, Drifter +1.6 |
| Healing Tempo | vitality 4 | 7 | Venator +4.6, Dynamo +3.6, Wraith +2.9, Haze +2.8, Victor +2.6, Ivy +2.0, McGinnis +2.0 |
| Magic Carpet | spirit 4 | 6 | Lash +6.4, McGinnis +5.3, Solomon +4.1, Graves +2.6, Abrams +2.5, Sinclair +2.5 |
| Slowing Bullets | weapon 2 | 6 | Grey Talon +3.1, Calico +2.6, Abrams +2.3, Drifter +2.2, Silver +2.1, Shiv +1.6 |
| Scourge | spirit 4 | 6 | Victor +2.5, Apollo +2.4, Paige +2.3, Viscous +2.2, Rem +2.0, Mo & Krill +1.7 |
| Berserker | weapon 3 | 6 | Vyper +3.3, Billy +2.2, Yamato +2.2, Shiv +1.9, Apollo +1.7, Dynamo +1.6 |
| Dispel Magic | vitality 3 | 6 | Kelvin +2.4, Violet +1.6, Seven +1.6, Vindicta +1.6, Celeste +1.6, Deadman Danny +1.6 |
| Colossus | vitality 4 | 5 | Bebop +3.4, Apollo +2.9, Yamato +2.0, Abrams +1.8, Billy +1.5 |
| Superior Cooldown | spirit 3 | 5 | Baba +1.9, Vindicta +1.9, Venator +1.7, Drifter +1.6, Celeste +1.5 |
| Lucky Shot | weapon 4 | 5 | Grey Talon +3.2, Ivy +2.5, Yamato +2.5, Calico +2.4, Bebop +1.8 |
| Spirit Lifesteal | vitality 2 | 5 | Vyper +2.7, Graves +2.4, Ivy +2.2, Mirage +2.2, Violet +1.9 |
| Duration Extender | spirit 2 | 4 | Grey Talon +2.3, Abrams +2.0, Kelvin +1.9, Viscous +1.6 |
| Debuff Reducer | vitality 2 | 4 | Paradox +2.3, Abrams +1.9, Calico +1.8, Rat King +1.6 |
| Warp Stone | vitality 3 | 4 | Lady Geist +3.1, Victor +2.8, Ivy +2.4, Apollo +2.2 |
| Spirit Burn | spirit 4 | 4 | Ivy +2.1, Infernus +2.0, Bebop +1.6, Drifter +1.6 |
| Siphon Bullets | vitality 4 | 4 | Graves +2.1, Haze +1.9, Victor +1.8, Warden +1.7 |
| Extra Spirit | spirit 1 | 4 | Wraith +4.6, Haze +2.5, Victor +1.9, Infernus +1.7 |
| Diviner's Kevlar | vitality 4 | 4 | McGinnis +4.4, Paige +4.3, Lash +2.7, Holliday +1.9 |
| High-Velocity Rounds | weapon 1 | 3 | Yamato +2.4, Shiv +2.1, Deadman Danny +1.6 |
| Fleetfoot | weapon 2 | 3 | Victor +2.8, Wraith +2.6, Dynamo +2.1 |
| Stamina Mastery | vitality 3 | 3 | McGinnis +3.5, Graves +1.6, Paige +1.6 |
| Spiritual Overflow | weapon 4 | 3 | Mina +2.0, Haze +1.9, Vyper +1.5 |
| Recharging Rush | weapon 2 | 3 | Lash +2.3, McGinnis +2.2, Haze +1.8 |
| Ballistic Enchantment | weapon 3 | 3 | Paradox +1.9, Viscous +1.7, Lady Geist +1.6 |
| Sprint Boots | vitality 1 | 3 | Warden +2.5, Mo & Krill +1.7, Victor +1.7 |
| Hunter's Aura | weapon 3 | 2 | Billy +1.8, Apollo +1.7 |
| Mystic Expansion | spirit 1 | 2 | Billy +2.3, Baba +2.1 |
| Enduring Speed | vitality 2 | 2 | Yamato +1.9, Bebop +1.9 |
| Cheat Death | vitality 4 | 2 | McGinnis +4.2, Dynamo +1.8 |
| Restorative Shot | weapon 1 | 2 | Graves +1.9, Violet +1.8 |
| Extra Stamina | vitality 1 | 2 | Lady Geist +2.0, Graves +1.7 |
| Vampiric Burst | vitality 4 | 2 | Holliday +2.0, Grey Talon +1.8 |
| Boundless Spirit | spirit 4 | 2 | Warden +2.5, Haze +2.3 |
| Improved Spirit | spirit 2 | 2 | Warden +1.7, Haze +1.6 |
| Superior Duration | spirit 3 | 2 | Violet +2.4, Rem +1.9 |
| Fury Trance | vitality 3 | 2 | Yamato +3.5, Vindicta +1.6 |
| Spirit Strike | spirit 1 | 1 | Bebop +2.6 |
| Bullet Lifesteal | vitality 2 | 1 | Calico +2.2 |
| Hollow Point | weapon 3 | 1 | Calico +2.2 |
| Indomitable | vitality 4 | 1 | Dynamo +1.6 |
| Reactive Barrier | vitality 2 | 1 | Dynamo +1.5 |
| Burst Fire | weapon 3 | 1 | Grey Talon +1.8 |
| Rapid Recharge | spirit 3 | 1 | Haze +5.0 |
| Tesla Bullets | weapon 3 | 1 | Ivy +2.4 |
| Crippling Headshot | weapon 4 | 1 | Ivy +1.6 |
| Monster Rounds | weapon 1 | 1 | Kelvin +1.6 |
| Long Range | weapon 2 | 1 | Lash +2.0 |
| Mystic Vulnerability | spirit 2 | 1 | Mo & Krill +1.6 |
| Blood Tribute | weapon 3 | 1 | Nurse Harrow +2.3 |
| Healing Nova | vitality 3 | 1 | Paige +2.1 |
| Lightning Scroll | spirit 4 | 1 | Seven +3.2 |
| Mystic Slow | spirit 2 | 1 | Seven +2.0 |
| Inhibitor | vitality 4 | 1 | Silver +1.8 |
| Rebuttal | vitality 1 | 1 | Solomon +3.3 |
| Bullet Resilience | vitality 3 | 1 | Solomon +2.5 |
| Majestic Leap | vitality 3 | 1 | The Doorman +3.3 |
| Veil Walker | vitality 3 | 1 | The Doorman +2.0 |
| Extra Health | vitality 1 | 1 | Victor +1.6 |
| Extended Magazine | weapon 1 | 1 | Vindicta +2.2 |
| Fortitude | vitality 3 | 1 | Vindicta +1.7 |
| Mystic Burst | spirit 1 | 1 | Violet +1.7 |
| Lifestrike | vitality 3 | 1 | Viscous +2.3 |
| Point Blank | weapon 3 | 1 | Viscous +2.2 |
| Spellslinger | weapon 4 | 1 | Wraith +2.5 |
| Rapid Rounds | weapon 1 | 1 | Wraith +2.0 |
| Split Shot | weapon 2 | 1 | Yamato +4.6 |
| Melee Charge | weapon 2 | 1 | Yamato +1.5 |

## Per hero

### Abrams
- 10k: Melee Charge -0.4
- 18k: Melee Charge -0.4
- 27k: Melee Charge -0.4, Spirit Snatch -0.9
- 37k: Melee Charge -0.4
- never picked: Frenzy +2.8, Magic Carpet +2.5, Slowing Bullets +2.3, Ethereal Shift +2.0, Duration Extender +2.0, Debuff Reducer +1.9, Colossus +1.8

### Apollo
- 27k: Tankbuster -0.9
- 50k: Tankbuster -0.9
- never picked: Colossus +2.9, Scourge +2.4, Witchmail +2.3, Warp Stone +2.2, Mystic Reverb +2.0, Berserker +1.7, Hunter's Aura +1.7

### Baba
- 10k: Extra Charge -1.0
- never picked: Grit +2.5, Mystic Expansion +2.1, Superior Cooldown +1.9, Compress Cooldown +1.9

### Bebop
- 10k: Enchanter's Emblem -0.6
- 37k: Greater Expansion -1.6
- never picked: Colossus +3.4, Mystic Reverb +3.3, Frenzy +3.2, Spirit Strike +2.6, Enduring Speed +1.9, Lucky Shot +1.8, Spirit Burn +1.6

### Billy
- 10k: Stalker -1.1
- 27k: Stalker -1.1, Spirit Snatch -1.2
- 37k: Stalker -1.1, Spirit Snatch -1.2
- 50k: Stalker -1.1, Spirit Snatch -1.2
- never picked: Frenzy +3.4, Compress Cooldown +2.7, Mystic Expansion +2.3, Silencer +2.3, Berserker +2.2, Hunter's Aura +1.8, Colossus +1.5

### Calico
- never picked: Slowing Bullets +2.6, Lucky Shot +2.4, Bullet Lifesteal +2.2, Hollow Point +2.2, Silencer +2.1, Weakening Headshot +2.1, Compress Cooldown +1.9, Debuff Reducer +1.8

### Celeste
- 10k: Kinetic Dash -2.2
- 18k: Kinetic Dash -2.2
- 27k: Kinetic Dash -2.2
- never picked: Grit +2.5, Ethereal Shift +2.3, Dispel Magic +1.6, Superior Cooldown +1.5

### Deadman Danny
- never picked: Mystic Reverb +3.5, High-Velocity Rounds +1.6, Dispel Magic +1.6

### Drifter
- 10k: Stalker -0.8, Kinetic Dash -0.6
- 18k: Kinetic Dash -0.6
- 27k: Kinetic Dash -0.6
- 37k: Stalker -0.8, Kinetic Dash -0.6
- 50k: Stalker -0.8, Kinetic Dash -0.6
- never picked: Mystic Reverb +3.2, Ethereal Shift +2.8, Slowing Bullets +2.2, Frenzy +2.0, Weakening Headshot +1.6, Spirit Burn +1.6, Superior Cooldown +1.6

### Dynamo
- never picked: Healing Tempo +3.6, Frenzy +2.6, Witchmail +2.3, Fleetfoot +2.1, Cheat Death +1.8, Indomitable +1.6, Berserker +1.6, Grit +1.6

### Graves
- 18k: Sprint Boots -2.2
- 27k: Kinetic Dash -4.4
- 37k: Kinetic Dash -4.4
- never picked: Magic Carpet +2.6, Spirit Lifesteal +2.4, Siphon Bullets +2.1, Restorative Shot +1.9, Silencer +1.8, Extra Stamina +1.7, Stamina Mastery +1.6

### Grey Talon
- 37k: Sprint Boots -1.7
- never picked: Mystic Reverb +3.5, Lucky Shot +3.2, Slowing Bullets +3.1, Duration Extender +2.3, Vampiric Burst +1.8, Burst Fire +1.8, Weakening Headshot +1.7, Grit +1.6

### Haze
- 10k: Battle Vest -0.8, Kinetic Dash -2.4
- 27k: Kinetic Dash -2.4
- 37k: Kinetic Dash -2.4
- 50k: Kinetic Dash -2.4
- never picked: Rapid Recharge +5.0, Healing Tempo +2.8, Extra Spirit +2.5, Boundless Spirit +2.3, Frenzy +1.9, Siphon Bullets +1.9, Spiritual Overflow +1.9, Recharging Rush +1.8

### Holliday
- never picked: Vampiric Burst +2.0, Diviner's Kevlar +1.9

### Infernus
- never picked: Witchmail +2.8, Silencer +2.5, Spirit Burn +2.0, Ethereal Shift +1.9, Extra Spirit +1.7

### Ivy
- never picked: Lucky Shot +2.5, Tesla Bullets +2.4, Silencer +2.4, Warp Stone +2.4, Spirit Lifesteal +2.2, Spirit Burn +2.1, Healing Tempo +2.0, Crippling Headshot +1.6

### Kelvin
- 37k: Escalating Exposure -0.7
- 50k: Escalating Exposure -0.7
- never picked: Dispel Magic +2.4, Duration Extender +1.9, Witchmail +1.9, Monster Rounds +1.6

### Lady Geist
- 18k: Sprint Boots -2.2
- 27k: Sprint Boots -2.2
- 37k: Sprint Boots -2.2
- 50k: Escalating Exposure -0.9
- never picked: Warp Stone +3.1, Frenzy +2.8, Extra Stamina +2.0, Witchmail +1.7, Ballistic Enchantment +1.6

### Lash
- never picked: Magic Carpet +6.4, Mystic Reverb +4.7, Diviner's Kevlar +2.7, Recharging Rush +2.3, Long Range +2.0

### McGinnis
- 50k: Arcane Surge -1.1
- never picked: Magic Carpet +5.3, Diviner's Kevlar +4.4, Cheat Death +4.2, Stamina Mastery +3.5, Silencer +2.5, Recharging Rush +2.2, Healing Tempo +2.0

### Mina
- 37k: Toxic Bullets -0.7, Kinetic Dash -4.5
- 50k: Sprint Boots -4.0, Kinetic Dash -4.5
- never picked: Ethereal Shift +3.7, Weakening Headshot +2.8, Compress Cooldown +2.1, Spiritual Overflow +2.0

### Mirage
- never picked: Spirit Lifesteal +2.2

### Mo & Krill
- never picked: Scourge +1.7, Sprint Boots +1.7, Mystic Vulnerability +1.6

### Nurse Harrow
- never picked: Blood Tribute +2.3, Ethereal Shift +1.9, Grit +1.8

### Paige
- 10k: Guardian Ward -0.9
- 50k: Rapid Recharge -0.5
- never picked: Diviner's Kevlar +4.3, Scourge +2.3, Healing Nova +2.1, Stamina Mastery +1.6

### Paradox
- 18k: Sprint Boots -0.7
- never picked: Debuff Reducer +2.3, Weakening Headshot +2.2, Ballistic Enchantment +1.9

### Pocket
- never picked: Ethereal Shift +1.9

### Rat King
- never picked: Frenzy +1.7, Debuff Reducer +1.6

### Rem
- never picked: Silencer +2.5, Mystic Reverb +2.4, Scourge +2.0, Superior Duration +1.9

### Seven
- 18k: Kinetic Dash -4.6
- never picked: Lightning Scroll +3.2, Mystic Slow +2.0, Dispel Magic +1.6

### Shiv
- 37k: Escalating Exposure -0.9
- 50k: Escalating Exposure -0.9
- never picked: Ethereal Shift +2.5, High-Velocity Rounds +2.1, Compress Cooldown +2.0, Frenzy +1.9, Berserker +1.9, Slowing Bullets +1.6

### Silver
- 37k: Kinetic Dash -4.0
- 50k: Kinetic Dash -4.0
- never picked: Slowing Bullets +2.1, Inhibitor +1.8

### Sinclair
- never picked: Mystic Reverb +3.2, Magic Carpet +2.5

### Solomon
- never picked: Magic Carpet +4.1, Rebuttal +3.3, Mystic Reverb +2.9, Bullet Resilience +2.5, Witchmail +2.4, Ethereal Shift +1.8

### The Doorman
- never picked: Majestic Leap +3.3, Weakening Headshot +2.1, Veil Walker +2.0

### Venator
- 10k: Melee Charge -0.7
- 18k: Melee Charge -0.7
- 27k: Melee Charge -0.7
- never picked: Healing Tempo +4.6, Frenzy +3.4, Compress Cooldown +2.3, Superior Cooldown +1.7

### Victor
- 37k: Escalating Exposure -2.4
- 50k: Escalating Exposure -2.4
- never picked: Witchmail +3.5, Fleetfoot +2.8, Compress Cooldown +2.8, Warp Stone +2.8, Healing Tempo +2.6, Scourge +2.5, Frenzy +2.3, Ethereal Shift +2.0

### Vindicta
- never picked: Extended Magazine +2.2, Superior Cooldown +1.9, Fortitude +1.7, Dispel Magic +1.6, Fury Trance +1.6

### Violet
- never picked: Mystic Reverb +3.1, Ethereal Shift +3.0, Superior Duration +2.4, Grit +2.0, Spirit Lifesteal +1.9, Restorative Shot +1.8, Mystic Burst +1.7, Dispel Magic +1.6

### Viscous
- never picked: Lifestrike +2.3, Point Blank +2.2, Scourge +2.2, Mystic Reverb +2.0, Ballistic Enchantment +1.7, Duration Extender +1.6

### Vyper
- never picked: Berserker +3.3, Spirit Lifesteal +2.7, Grit +1.8, Spiritual Overflow +1.5

### Warden
- 18k: Titanic Magazine -0.5
- 27k: Kinetic Dash -4.3
- 37k: Kinetic Dash -4.3
- 50k: Kinetic Dash -4.3
- never picked: Frenzy +2.8, Boundless Spirit +2.5, Sprint Boots +2.5, Witchmail +1.8, Siphon Bullets +1.7, Improved Spirit +1.7

### Wraith
- 10k: Kinetic Dash -5.0
- 18k: Kinetic Dash -5.0
- 27k: Kinetic Dash -5.0
- 37k: Kinetic Dash -5.0
- 50k: Kinetic Dash -5.0
- never picked: Extra Spirit +4.6, Healing Tempo +2.9, Fleetfoot +2.6, Silencer +2.5, Spellslinger +2.5, Rapid Rounds +2.0, Grit +1.8, Weakening Headshot +1.8

### Yamato
- 27k: Stalker -1.6
- 37k: Stalker -1.6
- 50k: Stalker -1.6
- never picked: Split Shot +4.6, Fury Trance +3.5, Lucky Shot +2.5, High-Velocity Rounds +2.4, Berserker +2.2, Colossus +2.0, Enduring Speed +1.9, Melee Charge +1.5

