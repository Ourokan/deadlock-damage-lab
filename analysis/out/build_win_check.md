# Recommended builds vs real win edge

Per-hero real win edge (Ritualist+, current patch builds, matched on hero/time/lead/own souls, vs other same-slot same-tier items, shrunk toward the item's all-hero edge, lowered for items the hero seldom buys) for every item in the Phantom+ "Best overall" builds. Clearly negative = upper 95% bound < 0. Script `analysis/scripts/build_win_check.py`.

Edges: patch 09-29-2026, matches 2026-11-13 to 2026-11-29, 127,788 Ritualist+ matches (refreshed 2026-11-30T08:52:15Z).

- Recommended item slots with data: 1880; mean edge +0.8 (popular builds +0.1); clearly positive 781, clearly negative 39.

Findings 2026-10-24 (one-off checks, not rerun by this script):
- Sim marginal item value (popular Phantom+ build + item, overall score per soul, z-scored within slot/tier) vs real per-hero edge, 16 heroes x 27k/37k, 4,515 pairs: Pearson 0.05, Spearman 0.07. The 1v1 damage-before-death score does not rank items the way real wins do.
- Sim loves / real hates: Metal Skin, Decay, Rusted Barrel, Return Fire, Capacitor, Arctic Blast, Rebuttal, Stalker, Silence Wave. Real loves / sim hates: Heroic Aura, Blood Tribute, Mystic Reverb, Cheat Death, Greater Expansion, Divine Barrier (team auras, AoE, death saves: outside a 1v1).
- Decay ticks running on past a refill (the immortal enemy's 'kill') are not the cause: ending them moves Decay's value < 1%. Its sim damage matches real (real/sim 1.39); the damage just doesn't turn into wins.
- Real edges are robust to matching: lead buckets 1,000 instead of 2,500 souls and own-souls buckets 750 instead of 1,500 give item edges correlated 0.99 with these. Items bought while behind still lose at equal lead (mean lead at purchase vs edge r = 0.5), so part of a negative edge may be unobserved game state (deaths, enemy picks), not the item.

## Recommended items that lose real games (hero x budget count)

| Item | slot/tier | builds | heroes (edge) |
|---|---|---:|---|
| Kinetic Dash | weapon 2 | 16 | Silver -4.0, Seven -3.8, Warden -3.3, Drifter -1.0 |
| Stalker | weapon 2 | 7 | Yamato -1.7, Billy -1.3 |
| Sprint Boots | vitality 1 | 5 | Graves -2.6, Lady Geist -2.3 |
| Escalating Exposure | spirit 4 | 5 | Victor -1.7, Kelvin -1.1, Lady Geist -0.8 |
| Toxic Bullets | weapon 3 | 2 | Drifter -1.0 |
| Rapid Recharge | spirit 3 | 2 | Dynamo -1.2 |
| Arcane Surge | spirit 2 | 1 | Lady Geist -1.6 |
| Weighted Shots | weapon 3 | 1 | Venator -1.1 |

## Strong items the sim never picks (edge >= +1.5, lower 95% bound > 0)

| Item | slot/tier | heroes | heroes (edge) |
|---|---|---:|---|
| Ethereal Shift | spirit 4 | 14 | Celeste +3.7, Mina +3.5, Solomon +3.1, Drifter +3.0, Billy +2.5, Shiv +2.3, Venator +2.3, Abrams +2.2, Violet +2.1, Pocket +2.1, Nurse Harrow +2.0, Victor +1.9, Apollo +1.8, Deadman Danny +1.7 |
| Frenzy | weapon 4 | 9 | Abrams +3.5, Venator +3.5, Rat King +2.6, Victor +2.5, Drifter +2.5, Warden +2.4, Lady Geist +2.3, Billy +2.1, Silver +1.6 |
| Mystic Reverb | spirit 4 | 9 | Lash +4.1, Bebop +3.5, Grey Talon +3.4, Deadman Danny +2.9, Sinclair +2.6, Violet +2.3, Yamato +2.2, Apollo +1.8, Viscous +1.7 |
| Magic Carpet | spirit 4 | 6 | Lash +5.8, Solomon +3.9, McGinnis +3.4, Sinclair +2.9, Venator +2.5, Graves +2.4 |
| Diviner's Kevlar | vitality 4 | 6 | Mirage +4.2, McGinnis +3.8, Lash +3.2, Yamato +2.9, Viscous +2.7, Holliday +2.3 |
| Dispel Magic | vitality 3 | 6 | Violet +2.4, Kelvin +2.3, Yamato +1.8, Mo & Krill +1.7, Sinclair +1.6, Seven +1.6 |
| Colossus | vitality 4 | 5 | Bebop +3.1, Apollo +2.5, Yamato +2.0, Abrams +1.9, Billy +1.7 |
| Spirit Strike | spirit 1 | 4 | Bebop +2.5, Baba +2.5, Abrams +1.9, Drifter +1.5 |
| Superior Cooldown | spirit 3 | 4 | Calico +2.6, Shiv +2.0, Baba +1.7, Celeste +1.5 |
| Spirit Burn | spirit 4 | 4 | Nurse Harrow +2.9, Violet +2.5, Bebop +1.7, Sinclair +1.7 |
| Extra Spirit | spirit 1 | 4 | Vyper +2.9, Wraith +2.6, Haze +2.0, Victor +1.9 |
| Witchmail | vitality 4 | 4 | Victor +2.2, Warden +2.1, Kelvin +1.9, Lady Geist +1.6 |
| Enduring Speed | vitality 2 | 3 | Apollo +2.9, Abrams +1.7, Bebop +1.6 |
| Warp Stone | vitality 3 | 3 | Victor +1.8, Viscous +1.7, Apollo +1.6 |
| Grit | vitality 1 | 3 | Baba +2.8, Celeste +1.6, Wraith +1.5 |
| Weakening Headshot | weapon 2 | 3 | Drifter +2.9, Wraith +2.6, The Doorman +2.1 |
| Spiritual Overflow | weapon 4 | 3 | Graves +2.3, Mina +2.2, Haze +1.9 |
| Duration Extender | spirit 2 | 3 | Grey Talon +2.6, Viscous +1.9, Kelvin +1.6 |
| Fleetfoot | weapon 2 | 3 | Victor +3.0, Wraith +2.0, Warden +1.9 |
| Mystic Expansion | spirit 1 | 2 | Baba +2.4, Billy +2.0 |
| Compress Cooldown | spirit 2 | 2 | Mina +1.9, Baba +1.7 |
| Melee Charge | weapon 2 | 2 | Yamato +2.0, Billy +1.5 |
| Healing Tempo | vitality 4 | 2 | Dynamo +3.4, Ivy +1.6 |
| Spirit Lifesteal | vitality 2 | 2 | Grey Talon +2.4, Graves +2.3 |
| Stamina Mastery | vitality 3 | 2 | McGinnis +2.0, Graves +1.7 |
| Rapid Rounds | weapon 1 | 2 | Wraith +2.1, Haze +1.6 |
| Tesla Bullets | weapon 3 | 2 | Infernus +2.3, Haze +1.5 |
| Mystic Vulnerability | spirit 2 | 2 | Warden +1.7, Holliday +1.5 |
| Silencer | weapon 4 | 2 | Infernus +2.1, Ivy +1.9 |
| Scourge | spirit 4 | 2 | Rem +2.2, Victor +1.7 |
| Debuff Reducer | vitality 2 | 2 | Silver +1.9, Victor +1.5 |
| Sprint Boots | vitality 1 | 2 | Victor +2.0, Warden +1.7 |
| Berserker | weapon 3 | 1 | Apollo +1.6 |
| Long Range | weapon 2 | 1 | Deadman Danny +1.5 |
| Glass Cannon | weapon 4 | 1 | Drifter +1.9 |
| Rapid Recharge | spirit 3 | 1 | Haze +4.3 |
| Mercurial Magnum | spirit 4 | 1 | Haze +2.0 |
| Siphon Bullets | vitality 4 | 1 | Haze +1.9 |
| Boundless Spirit | spirit 4 | 1 | Haze +1.7 |
| Crippling Headshot | weapon 4 | 1 | Ivy +1.6 |
| Ballistic Enchantment | weapon 3 | 1 | Lady Geist +2.3 |
| Extra Stamina | vitality 1 | 1 | Lady Geist +2.0 |
| Sharpshooter | weapon 3 | 1 | Lash +2.8 |
| Recharging Rush | weapon 2 | 1 | Lash +1.8 |
| Cheat Death | vitality 4 | 1 | McGinnis +4.0 |
| Lightning Scroll | spirit 4 | 1 | Seven +2.3 |
| Mystic Slow | spirit 2 | 1 | Seven +2.1 |
| Extra Health | vitality 1 | 1 | Silver +1.6 |
| Slowing Bullets | weapon 2 | 1 | Silver +1.5 |
| Hollow Point | weapon 3 | 1 | The Doorman +2.0 |
| Extended Magazine | weapon 1 | 1 | Vindicta +2.4 |
| Bullet Lifesteal | vitality 2 | 1 | Vindicta +2.4 |
| Superior Duration | spirit 3 | 1 | Violet +1.8 |
| Spellslinger | weapon 4 | 1 | Wraith +3.4 |

## Per hero

### Abrams
- never picked: Frenzy +3.5, Ethereal Shift +2.2, Spirit Strike +1.9, Colossus +1.9, Enduring Speed +1.7

### Apollo
- never picked: Enduring Speed +2.9, Colossus +2.5, Mystic Reverb +1.8, Ethereal Shift +1.8, Berserker +1.6, Warp Stone +1.6

### Baba
- never picked: Grit +2.8, Spirit Strike +2.5, Mystic Expansion +2.4, Compress Cooldown +1.7, Superior Cooldown +1.7

### Bebop
- never picked: Mystic Reverb +3.5, Colossus +3.1, Spirit Strike +2.5, Spirit Burn +1.7, Enduring Speed +1.6

### Billy
- 18k: Stalker -1.3
- 27k: Stalker -1.3
- 37k: Stalker -1.3
- 50k: Stalker -1.3
- never picked: Ethereal Shift +2.5, Frenzy +2.1, Mystic Expansion +2.0, Colossus +1.7, Melee Charge +1.5

### Calico
- never picked: Superior Cooldown +2.6

### Celeste
- never picked: Ethereal Shift +3.7, Grit +1.6, Superior Cooldown +1.5

### Deadman Danny
- never picked: Mystic Reverb +2.9, Ethereal Shift +1.7, Long Range +1.5

### Drifter
- 10k: Kinetic Dash -1.0
- 18k: Kinetic Dash -1.0
- 27k: Toxic Bullets -1.0, Kinetic Dash -1.0
- 37k: Toxic Bullets -1.0, Kinetic Dash -1.0
- 50k: Kinetic Dash -1.0
- never picked: Ethereal Shift +3.0, Weakening Headshot +2.9, Frenzy +2.5, Glass Cannon +1.9, Spirit Strike +1.5

### Dynamo
- 27k: Rapid Recharge -1.2
- 50k: Rapid Recharge -1.2
- never picked: Healing Tempo +3.4

### Graves
- 18k: Sprint Boots -2.6
- 37k: Sprint Boots -2.6
- never picked: Magic Carpet +2.4, Spirit Lifesteal +2.3, Spiritual Overflow +2.3, Stamina Mastery +1.7

### Grey Talon
- never picked: Mystic Reverb +3.4, Duration Extender +2.6, Spirit Lifesteal +2.4

### Haze
- never picked: Rapid Recharge +4.3, Mercurial Magnum +2.0, Extra Spirit +2.0, Siphon Bullets +1.9, Spiritual Overflow +1.9, Boundless Spirit +1.7, Rapid Rounds +1.6, Tesla Bullets +1.5

### Holliday
- never picked: Diviner's Kevlar +2.3, Mystic Vulnerability +1.5

### Infernus
- never picked: Tesla Bullets +2.3, Silencer +2.1

### Ivy
- never picked: Silencer +1.9, Healing Tempo +1.6, Crippling Headshot +1.6

### Kelvin
- 37k: Escalating Exposure -1.1
- 50k: Escalating Exposure -1.1
- never picked: Dispel Magic +2.3, Witchmail +1.9, Duration Extender +1.6

### Lady Geist
- 10k: Sprint Boots -2.3
- 27k: Arcane Surge -1.6, Sprint Boots -2.3
- 37k: Sprint Boots -2.3
- 50k: Escalating Exposure -0.8
- never picked: Frenzy +2.3, Ballistic Enchantment +2.3, Extra Stamina +2.0, Witchmail +1.6

### Lash
- never picked: Magic Carpet +5.8, Mystic Reverb +4.1, Diviner's Kevlar +3.2, Sharpshooter +2.8, Recharging Rush +1.8

### McGinnis
- never picked: Cheat Death +4.0, Diviner's Kevlar +3.8, Magic Carpet +3.4, Stamina Mastery +2.0

### Mina
- never picked: Ethereal Shift +3.5, Spiritual Overflow +2.2, Compress Cooldown +1.9

### Mirage
- never picked: Diviner's Kevlar +4.2

### Mo & Krill
- never picked: Dispel Magic +1.7

### Nurse Harrow
- never picked: Spirit Burn +2.9, Ethereal Shift +2.0

### Paige

### Paradox

### Pocket
- never picked: Ethereal Shift +2.1

### Rat King
- never picked: Frenzy +2.6

### Rem
- never picked: Scourge +2.2

### Seven
- 27k: Kinetic Dash -3.8
- 37k: Kinetic Dash -3.8
- 50k: Kinetic Dash -3.8
- never picked: Lightning Scroll +2.3, Mystic Slow +2.1, Dispel Magic +1.6

### Shiv
- never picked: Ethereal Shift +2.3, Superior Cooldown +2.0

### Silver
- 18k: Kinetic Dash -4.0
- 27k: Kinetic Dash -4.0
- 37k: Kinetic Dash -4.0
- 50k: Kinetic Dash -4.0
- never picked: Debuff Reducer +1.9, Frenzy +1.6, Extra Health +1.6, Slowing Bullets +1.5

### Sinclair
- never picked: Magic Carpet +2.9, Mystic Reverb +2.6, Spirit Burn +1.7, Dispel Magic +1.6

### Solomon
- never picked: Magic Carpet +3.9, Ethereal Shift +3.1

### The Doorman
- never picked: Weakening Headshot +2.1, Hollow Point +2.0

### Venator
- 50k: Weighted Shots -1.1
- never picked: Frenzy +3.5, Magic Carpet +2.5, Ethereal Shift +2.3

### Victor
- 37k: Escalating Exposure -1.7
- 50k: Escalating Exposure -1.7
- never picked: Fleetfoot +3.0, Frenzy +2.5, Witchmail +2.2, Sprint Boots +2.0, Ethereal Shift +1.9, Extra Spirit +1.9, Warp Stone +1.8, Scourge +1.7

### Vindicta
- never picked: Extended Magazine +2.4, Bullet Lifesteal +2.4

### Violet
- never picked: Spirit Burn +2.5, Dispel Magic +2.4, Mystic Reverb +2.3, Ethereal Shift +2.1, Superior Duration +1.8

### Viscous
- never picked: Diviner's Kevlar +2.7, Duration Extender +1.9, Warp Stone +1.7, Mystic Reverb +1.7

### Vyper
- never picked: Extra Spirit +2.9

### Warden
- 10k: Kinetic Dash -3.3
- 27k: Kinetic Dash -3.3
- 37k: Kinetic Dash -3.3
- 50k: Kinetic Dash -3.3
- never picked: Frenzy +2.4, Witchmail +2.1, Fleetfoot +1.9, Sprint Boots +1.7, Mystic Vulnerability +1.7

### Wraith
- never picked: Spellslinger +3.4, Extra Spirit +2.6, Weakening Headshot +2.6, Rapid Rounds +2.1, Fleetfoot +2.0, Grit +1.5

### Yamato
- 27k: Stalker -1.7
- 37k: Stalker -1.7
- 50k: Stalker -1.7
- never picked: Diviner's Kevlar +2.9, Mystic Reverb +2.2, Melee Charge +2.0, Colossus +2.0, Dispel Magic +1.8

