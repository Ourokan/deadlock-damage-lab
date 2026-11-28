# Recommended builds vs real win edge

Per-hero real win edge (Ritualist+, current patch builds, matched on hero/time/lead/own souls, vs other same-slot same-tier items, shrunk toward the item's all-hero edge, lowered for items the hero seldom buys) for every item in the Phantom+ "Best overall" builds. Clearly negative = upper 95% bound < 0. Script `analysis/scripts/build_win_check.py`.

Edges: patch 09-29-2026, matches 2026-11-13 to 2026-11-27, 111,509 Ritualist+ matches (refreshed 2026-11-28T15:00:59Z).

- Recommended item slots with data: 1883; mean edge +0.7 (popular builds +0.2); clearly positive 746, clearly negative 30.

Findings 2026-10-24 (one-off checks, not rerun by this script):
- Sim marginal item value (popular Phantom+ build + item, overall score per soul, z-scored within slot/tier) vs real per-hero edge, 16 heroes x 27k/37k, 4,515 pairs: Pearson 0.05, Spearman 0.07. The 1v1 damage-before-death score does not rank items the way real wins do.
- Sim loves / real hates: Metal Skin, Decay, Rusted Barrel, Return Fire, Capacitor, Arctic Blast, Rebuttal, Stalker, Silence Wave. Real loves / sim hates: Heroic Aura, Blood Tribute, Mystic Reverb, Cheat Death, Greater Expansion, Divine Barrier (team auras, AoE, death saves: outside a 1v1).
- Decay ticks running on past a refill (the immortal enemy's 'kill') are not the cause: ending them moves Decay's value < 1%. Its sim damage matches real (real/sim 1.39); the damage just doesn't turn into wins.
- Real edges are robust to matching: lead buckets 1,000 instead of 2,500 souls and own-souls buckets 750 instead of 1,500 give item edges correlated 0.99 with these. Items bought while behind still lose at equal lead (mean lead at purchase vs edge r = 0.5), so part of a negative edge may be unobserved game state (deaths, enemy picks), not the item.

## Recommended items that lose real games (hero x budget count)

| Item | slot/tier | builds | heroes (edge) |
|---|---|---:|---|
| Kinetic Dash | weapon 2 | 15 | Wraith -4.5, Warden -4.3, Silver -4.0, Drifter -0.9 |
| Stalker | weapon 2 | 6 | Yamato -1.5, Billy -1.5 |
| Escalating Exposure | spirit 4 | 5 | Victor -1.6, Kelvin -1.2, Lady Geist -0.8 |
| Rapid Recharge | spirit 3 | 1 | Dynamo -1.3 |
| Spiritual Overflow | weapon 4 | 1 | Infernus -0.9 |
| Sprint Boots | vitality 1 | 1 | Lady Geist -2.0 |
| Guardian Ward | vitality 2 | 1 | Paige -1.2 |

## Strong items the sim never picks (edge >= +1.5, lower 95% bound > 0)

| Item | slot/tier | heroes | heroes (edge) |
|---|---|---:|---|
| Ethereal Shift | spirit 4 | 11 | Celeste +3.6, Mina +3.5, Solomon +3.1, Drifter +2.5, Billy +2.4, Shiv +2.3, Nurse Harrow +2.1, Abrams +2.0, Victor +2.0, Pocket +1.9, Apollo +1.8 |
| Frenzy | weapon 4 | 9 | Abrams +3.5, Rat King +2.9, Lady Geist +2.8, Victor +2.7, Warden +2.6, Drifter +2.5, Billy +2.5, Dynamo +2.5, Silver +1.7 |
| Mystic Reverb | spirit 4 | 9 | Lash +4.1, Bebop +3.5, Grey Talon +3.4, Deadman Danny +2.7, Sinclair +2.5, The Doorman +2.5, Apollo +1.9, Yamato +1.7, Viscous +1.6 |
| Dispel Magic | vitality 3 | 7 | Kelvin +2.6, Violet +2.2, Billy +1.8, Seven +1.6, Mo & Krill +1.6, Venator +1.6, Bebop +1.5 |
| Spirit Lifesteal | vitality 2 | 6 | Graves +2.1, Grey Talon +2.1, Wraith +2.0, Nurse Harrow +1.8, Vindicta +1.6, Violet +1.5 |
| Siphon Bullets | vitality 4 | 5 | Lash +3.1, Haze +2.1, Rat King +2.0, Billy +1.9, Drifter +1.8 |
| Weakening Headshot | weapon 2 | 4 | Wraith +2.6, Drifter +2.4, Ivy +2.3, Holliday +1.5 |
| Extra Spirit | spirit 1 | 4 | Vyper +2.5, Wraith +2.4, Haze +1.8, Victor +1.7 |
| Silencer | weapon 4 | 4 | Wraith +2.2, Infernus +2.2, Ivy +2.1, Haze +1.6 |
| Magic Carpet | spirit 4 | 4 | Lash +5.4, Solomon +3.9, Sinclair +3.0, Venator +2.6 |
| Colossus | vitality 4 | 3 | Apollo +2.4, Abrams +1.8, Billy +1.8 |
| Berserker | weapon 3 | 3 | Bebop +2.1, Apollo +1.6, Abrams +1.5 |
| Enduring Speed | vitality 2 | 3 | Apollo +3.1, Bebop +1.6, Abrams +1.5 |
| Warp Stone | vitality 3 | 3 | Lady Geist +2.9, Victor +1.8, Apollo +1.6 |
| Spirit Strike | spirit 1 | 3 | Bebop +2.6, Calico +2.1, Baba +2.0 |
| Superior Cooldown | spirit 3 | 3 | Calico +2.3, Shiv +2.2, Baba +1.6 |
| Rapid Rounds | weapon 1 | 3 | Wraith +2.1, Bebop +1.7, Haze +1.7 |
| Spirit Burn | spirit 4 | 3 | Nurse Harrow +2.7, Calico +1.7, Bebop +1.6 |
| Witchmail | vitality 4 | 3 | Victor +2.0, Warden +2.0, Celeste +1.5 |
| Spiritual Overflow | weapon 4 | 3 | Graves +2.1, Mina +2.1, Haze +1.8 |
| Duration Extender | spirit 2 | 3 | Viscous +1.9, Kelvin +1.6, Paige +1.6 |
| Fleetfoot | weapon 2 | 3 | Victor +2.6, Warden +2.1, Wraith +1.9 |
| Compress Cooldown | spirit 2 | 2 | Mina +1.8, Baba +1.6 |
| Grit | vitality 1 | 2 | Vyper +1.7, Celeste +1.7 |
| Slowing Bullets | weapon 2 | 2 | Silver +1.9, Drifter +1.6 |
| Stamina Mastery | vitality 3 | 2 | McGinnis +1.8, Graves +1.7 |
| Extra Stamina | vitality 1 | 2 | Lady Geist +1.9, Graves +1.5 |
| Diviner's Kevlar | vitality 4 | 2 | McGinnis +3.8, Holliday +2.2 |
| Scourge | spirit 4 | 2 | Rem +2.4, Victor +2.0 |
| Superior Duration | spirit 3 | 2 | Rem +2.0, Violet +1.8 |
| Debuff Reducer | vitality 2 | 2 | Silver +1.6, Victor +1.6 |
| Mystic Expansion | spirit 1 | 1 | Billy +2.0 |
| Healing Tempo | vitality 4 | 1 | Dynamo +3.0 |
| Rapid Recharge | spirit 3 | 1 | Haze +4.0 |
| Tesla Bullets | weapon 3 | 1 | Haze +1.7 |
| Boundless Spirit | spirit 4 | 1 | Haze +1.5 |
| Mystic Vulnerability | spirit 2 | 1 | Holliday +1.5 |
| Sharpshooter | weapon 3 | 1 | Lash +2.5 |
| Recharging Rush | weapon 2 | 1 | Lash +1.7 |
| Lightning Scroll | spirit 4 | 1 | Seven +2.3 |
| Bullet Resist Shredder | spirit 2 | 1 | Seven +1.6 |
| Melee Lifesteal | vitality 1 | 1 | Shiv +1.8 |
| Extended Magazine | weapon 1 | 1 | Vindicta +2.4 |
| Sprint Boots | vitality 1 | 1 | Warden +2.8 |
| Spellslinger | weapon 4 | 1 | Wraith +3.1 |
| Melee Charge | weapon 2 | 1 | Yamato +1.6 |

## Per hero

### Abrams
- never picked: Frenzy +3.5, Ethereal Shift +2.0, Colossus +1.8, Berserker +1.5, Enduring Speed +1.5

### Apollo
- never picked: Enduring Speed +3.1, Colossus +2.4, Mystic Reverb +1.9, Ethereal Shift +1.8, Warp Stone +1.6, Berserker +1.6

### Baba
- never picked: Spirit Strike +2.0, Superior Cooldown +1.6, Compress Cooldown +1.6

### Bebop
- never picked: Mystic Reverb +3.5, Spirit Strike +2.6, Berserker +2.1, Rapid Rounds +1.7, Spirit Burn +1.6, Enduring Speed +1.6, Dispel Magic +1.5

### Billy
- 18k: Stalker -1.5
- 27k: Stalker -1.5
- 37k: Stalker -1.5
- 50k: Stalker -1.5
- never picked: Frenzy +2.5, Ethereal Shift +2.4, Mystic Expansion +2.0, Siphon Bullets +1.9, Dispel Magic +1.8, Colossus +1.8

### Calico
- never picked: Superior Cooldown +2.3, Spirit Strike +2.1, Spirit Burn +1.7

### Celeste
- never picked: Ethereal Shift +3.6, Grit +1.7, Witchmail +1.5

### Deadman Danny
- never picked: Mystic Reverb +2.7

### Drifter
- 10k: Kinetic Dash -0.9
- 18k: Kinetic Dash -0.9
- 27k: Kinetic Dash -0.9
- 37k: Kinetic Dash -0.9
- 50k: Kinetic Dash -0.9
- never picked: Frenzy +2.5, Ethereal Shift +2.5, Weakening Headshot +2.4, Siphon Bullets +1.8, Slowing Bullets +1.6

### Dynamo
- 18k: Rapid Recharge -1.3
- never picked: Healing Tempo +3.0, Frenzy +2.5

### Graves
- never picked: Spirit Lifesteal +2.1, Spiritual Overflow +2.1, Stamina Mastery +1.7, Extra Stamina +1.5

### Grey Talon
- never picked: Mystic Reverb +3.4, Spirit Lifesteal +2.1

### Haze
- never picked: Rapid Recharge +4.0, Siphon Bullets +2.1, Extra Spirit +1.8, Spiritual Overflow +1.8, Tesla Bullets +1.7, Rapid Rounds +1.7, Silencer +1.6, Boundless Spirit +1.5

### Holliday
- never picked: Diviner's Kevlar +2.2, Mystic Vulnerability +1.5, Weakening Headshot +1.5

### Infernus
- 50k: Spiritual Overflow -0.9
- never picked: Silencer +2.2

### Ivy
- never picked: Weakening Headshot +2.3, Silencer +2.1

### Kelvin
- 37k: Escalating Exposure -1.2
- 50k: Escalating Exposure -1.2
- never picked: Dispel Magic +2.6, Duration Extender +1.6

### Lady Geist
- 18k: Sprint Boots -2.0
- 50k: Escalating Exposure -0.8
- never picked: Warp Stone +2.9, Frenzy +2.8, Extra Stamina +1.9

### Lash
- never picked: Magic Carpet +5.4, Mystic Reverb +4.1, Siphon Bullets +3.1, Sharpshooter +2.5, Recharging Rush +1.7

### McGinnis
- never picked: Diviner's Kevlar +3.8, Stamina Mastery +1.8

### Mina
- never picked: Ethereal Shift +3.5, Spiritual Overflow +2.1, Compress Cooldown +1.8

### Mirage

### Mo & Krill
- never picked: Dispel Magic +1.6

### Nurse Harrow
- never picked: Spirit Burn +2.7, Ethereal Shift +2.1, Spirit Lifesteal +1.8

### Paige
- 10k: Guardian Ward -1.2
- never picked: Duration Extender +1.6

### Paradox

### Pocket
- never picked: Ethereal Shift +1.9

### Rat King
- never picked: Frenzy +2.9, Siphon Bullets +2.0

### Rem
- never picked: Scourge +2.4, Superior Duration +2.0

### Seven
- never picked: Lightning Scroll +2.3, Dispel Magic +1.6, Bullet Resist Shredder +1.6

### Shiv
- never picked: Ethereal Shift +2.3, Superior Cooldown +2.2, Melee Lifesteal +1.8

### Silver
- 27k: Kinetic Dash -4.0
- 37k: Kinetic Dash -4.0
- 50k: Kinetic Dash -4.0
- never picked: Slowing Bullets +1.9, Frenzy +1.7, Debuff Reducer +1.6

### Sinclair
- never picked: Magic Carpet +3.0, Mystic Reverb +2.5

### Solomon
- never picked: Magic Carpet +3.9, Ethereal Shift +3.1

### The Doorman
- never picked: Mystic Reverb +2.5

### Venator
- never picked: Magic Carpet +2.6, Dispel Magic +1.6

### Victor
- 37k: Escalating Exposure -1.6
- 50k: Escalating Exposure -1.6
- never picked: Frenzy +2.7, Fleetfoot +2.6, Scourge +2.0, Witchmail +2.0, Ethereal Shift +2.0, Warp Stone +1.8, Extra Spirit +1.7, Debuff Reducer +1.6

### Vindicta
- never picked: Extended Magazine +2.4, Spirit Lifesteal +1.6

### Violet
- never picked: Dispel Magic +2.2, Superior Duration +1.8, Spirit Lifesteal +1.5

### Viscous
- never picked: Duration Extender +1.9, Mystic Reverb +1.6

### Vyper
- never picked: Extra Spirit +2.5, Grit +1.7

### Warden
- 27k: Kinetic Dash -4.3
- 37k: Kinetic Dash -4.3
- 50k: Kinetic Dash -4.3
- never picked: Sprint Boots +2.8, Frenzy +2.6, Fleetfoot +2.1, Witchmail +2.0

### Wraith
- 10k: Kinetic Dash -4.5
- 18k: Kinetic Dash -4.5
- 27k: Kinetic Dash -4.5
- 50k: Kinetic Dash -4.5
- never picked: Spellslinger +3.1, Weakening Headshot +2.6, Extra Spirit +2.4, Silencer +2.2, Rapid Rounds +2.1, Spirit Lifesteal +2.0, Fleetfoot +1.9

### Yamato
- 37k: Stalker -1.5
- 50k: Stalker -1.5
- never picked: Mystic Reverb +1.7, Melee Charge +1.6

