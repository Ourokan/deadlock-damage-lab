# Recommended builds vs real win edge

Per-hero real win edge (Ritualist+, current patch builds, matched on hero/time/lead/own souls, vs other same-slot same-tier items, shrunk toward the item's all-hero edge, lowered for items the hero seldom buys) for every item in the Phantom+ "Best overall" builds. Clearly negative = upper 95% bound < 0. Script `analysis/scripts/build_win_check.py`.

Edges: patch 09-29-2026, matches 2026-11-13 to 2026-12-01, 143,109 Ritualist+ matches (refreshed 2026-12-02T01:53:06Z).

- Recommended item slots with data: 1889; mean edge +0.8 (popular builds +0.2); clearly positive 811, clearly negative 47.

Findings 2026-10-24 (one-off checks, not rerun by this script):
- Sim marginal item value (popular Phantom+ build + item, overall score per soul, z-scored within slot/tier) vs real per-hero edge, 16 heroes x 27k/37k, 4,515 pairs: Pearson 0.05, Spearman 0.07. The 1v1 damage-before-death score does not rank items the way real wins do.
- Sim loves / real hates: Metal Skin, Decay, Rusted Barrel, Return Fire, Capacitor, Arctic Blast, Rebuttal, Stalker, Silence Wave. Real loves / sim hates: Heroic Aura, Blood Tribute, Mystic Reverb, Cheat Death, Greater Expansion, Divine Barrier (team auras, AoE, death saves: outside a 1v1).
- Decay ticks running on past a refill (the immortal enemy's 'kill') are not the cause: ending them moves Decay's value < 1%. Its sim damage matches real (real/sim 1.39); the damage just doesn't turn into wins.
- Real edges are robust to matching: lead buckets 1,000 instead of 2,500 souls and own-souls buckets 750 instead of 1,500 give item edges correlated 0.99 with these. Items bought while behind still lose at equal lead (mean lead at purchase vs edge r = 0.5), so part of a negative edge may be unobserved game state (deaths, enemy picks), not the item.

## Recommended items that lose real games (hero x budget count)

| Item | slot/tier | builds | heroes (edge) |
|---|---|---:|---|
| Kinetic Dash | weapon 2 | 20 | Wraith -4.7, Graves -4.5, Seven -3.8, Warden -3.4, Silver -3.3, Drifter -0.8 |
| Stalker | weapon 2 | 7 | Yamato -1.8, Billy -1.2 |
| Escalating Exposure | spirit 4 | 6 | Victor -2.1, Kelvin -1.0, Lady Geist -0.9 |
| Rapid Recharge | spirit 3 | 4 | Dynamo -1.3, Paige -0.7 |
| Sprint Boots | vitality 1 | 4 | Graves -2.6, Lady Geist -2.5 |
| Boundless Spirit | spirit 4 | 2 | Solomon -1.4 |
| Toxic Bullets | weapon 3 | 1 | Drifter -1.1 |
| Arcane Surge | spirit 2 | 1 | Lady Geist -1.6 |
| Spirit Shielding | vitality 2 | 1 | Silver -1.1 |
| Opening Rounds | weapon 2 | 1 | Vindicta -1.3 |

## Strong items the sim never picks (edge >= +1.5, lower 95% bound > 0)

| Item | slot/tier | heroes | heroes (edge) |
|---|---|---:|---|
| Ethereal Shift | spirit 4 | 12 | Mina +3.4, Celeste +3.3, Solomon +3.1, Drifter +2.8, Billy +2.4, Shiv +2.3, Abrams +2.2, Violet +2.1, Nurse Harrow +2.0, Pocket +2.0, Victor +1.9, Apollo +1.7 |
| Mystic Reverb | spirit 4 | 12 | Lash +4.3, Bebop +3.5, Grey Talon +3.4, The Doorman +2.9, Deadman Danny +2.8, Sinclair +2.5, Violet +2.4, Rem +2.3, Yamato +2.2, Solomon +1.9, Apollo +1.8, Viscous +1.6 |
| Frenzy | weapon 4 | 8 | Venator +3.4, Abrams +3.4, Victor +3.0, Drifter +2.5, Rat King +2.5, Lady Geist +2.4, Billy +2.3, Warden +2.3 |
| Grit | vitality 1 | 6 | Baba +2.5, Infernus +1.8, Nurse Harrow +1.7, Wraith +1.6, Celeste +1.5, Violet +1.5 |
| Magic Carpet | spirit 4 | 6 | Lash +5.8, Solomon +4.1, McGinnis +3.5, Sinclair +3.1, Graves +2.5, Venator +2.4 |
| Colossus | vitality 4 | 5 | Bebop +3.0, Apollo +2.6, Yamato +2.3, Abrams +1.7, Billy +1.7 |
| Spirit Burn | spirit 4 | 5 | Nurse Harrow +3.1, Ivy +2.0, Bebop +1.7, Yamato +1.7, Sinclair +1.6 |
| Spirit Lifesteal | vitality 2 | 5 | Grey Talon +2.4, Vyper +2.2, Violet +2.1, Nurse Harrow +2.0, Deadman Danny +1.6 |
| Dispel Magic | vitality 3 | 5 | Kelvin +2.4, Violet +2.1, Seven +1.6, Yamato +1.6, Mo & Krill +1.5 |
| Warp Stone | vitality 3 | 4 | Lady Geist +3.2, Victor +2.0, Apollo +1.7, Viscous +1.7 |
| Superior Cooldown | spirit 3 | 4 | Shiv +1.9, Baba +1.7, Yamato +1.5, Sinclair +1.5 |
| Enduring Speed | vitality 2 | 3 | Apollo +2.6, Bebop +1.7, Abrams +1.5 |
| Spirit Strike | spirit 1 | 3 | Bebop +2.6, Baba +2.5, Calico +1.9 |
| Compress Cooldown | spirit 2 | 3 | Mina +1.9, Baba +1.8, Shiv +1.6 |
| Siphon Bullets | vitality 4 | 3 | Haze +2.0, Rat King +1.8, Drifter +1.8 |
| Spiritual Overflow | weapon 4 | 3 | Graves +2.3, Mina +2.1, Haze +1.9 |
| Weakening Headshot | weapon 2 | 3 | Wraith +2.5, Warden +2.4, Grey Talon +2.3 |
| Silencer | weapon 4 | 3 | Wraith +2.6, Infernus +2.0, Ivy +2.0 |
| Witchmail | vitality 4 | 3 | Victor +2.3, Warden +2.0, Kelvin +1.7 |
| Diviner's Kevlar | vitality 4 | 3 | McGinnis +4.0, Paige +3.0, Viscous +2.8 |
| Superior Duration | spirit 3 | 3 | Vindicta +2.1, Violet +1.7, Silver +1.5 |
| Berserker | weapon 3 | 2 | Abrams +1.6, Apollo +1.6 |
| Mystic Expansion | spirit 1 | 2 | Baba +2.5, Billy +1.9 |
| Rapid Rounds | weapon 1 | 2 | Bebop +1.8, Haze +1.6 |
| Healing Tempo | vitality 4 | 2 | Dynamo +3.2, Ivy +1.7 |
| Indomitable | vitality 4 | 2 | Dynamo +2.1, Venator +1.6 |
| Extra Stamina | vitality 1 | 2 | Lady Geist +2.3, Graves +1.5 |
| Extra Spirit | spirit 1 | 2 | Victor +2.0, Haze +2.0 |
| Boundless Spirit | spirit 4 | 2 | Haze +1.8, Warden +1.8 |
| Recharging Rush | weapon 2 | 2 | Lash +2.0, Haze +1.5 |
| Duration Extender | spirit 2 | 2 | Viscous +1.8, Kelvin +1.7 |
| Extended Magazine | weapon 1 | 2 | Vindicta +2.5, Mirage +2.1 |
| Mystic Vulnerability | spirit 2 | 2 | Warden +1.7, Mo & Krill +1.6 |
| Scourge | spirit 4 | 2 | Rem +2.0, Victor +1.8 |
| Fleetfoot | weapon 2 | 2 | Victor +3.4, Warden +1.9 |
| Sprint Boots | vitality 1 | 2 | Victor +2.4, Warden +2.0 |
| Plated Armor | vitality 4 | 1 | Baba +1.7 |
| Hunter's Aura | weapon 3 | 1 | Billy +1.5 |
| Glass Cannon | weapon 4 | 1 | Drifter +1.7 |
| Reactive Barrier | vitality 2 | 1 | Dynamo +1.7 |
| Restorative Shot | weapon 1 | 1 | Graves +1.6 |
| Rapid Recharge | spirit 3 | 1 | Haze +4.3 |
| Vampiric Burst | vitality 4 | 1 | Holliday +1.5 |
| Crippling Headshot | weapon 4 | 1 | Ivy +1.6 |
| Ballistic Enchantment | weapon 3 | 1 | Lady Geist +2.2 |
| Kinetic Dash | weapon 2 | 1 | Lady Geist +2.2 |
| Sharpshooter | weapon 3 | 1 | Lash +3.2 |
| Stamina Mastery | vitality 3 | 1 | McGinnis +2.2 |
| Lightning Scroll | spirit 4 | 1 | Seven +2.6 |
| Mystic Slow | spirit 2 | 1 | Seven +2.0 |
| Slowing Bullets | weapon 2 | 1 | Silver +1.7 |
| Extra Health | vitality 1 | 1 | Silver +1.5 |
| Close Quarters | weapon 1 | 1 | Viscous +1.7 |
| Spellslinger | weapon 4 | 1 | Wraith +3.4 |
| Melee Charge | weapon 2 | 1 | Yamato +1.9 |

## Per hero

### Abrams
- never picked: Frenzy +3.4, Ethereal Shift +2.2, Colossus +1.7, Berserker +1.6, Enduring Speed +1.5

### Apollo
- never picked: Enduring Speed +2.6, Colossus +2.6, Mystic Reverb +1.8, Warp Stone +1.7, Ethereal Shift +1.7, Berserker +1.6

### Baba
- never picked: Grit +2.5, Spirit Strike +2.5, Mystic Expansion +2.5, Compress Cooldown +1.8, Superior Cooldown +1.7, Plated Armor +1.7

### Bebop
- never picked: Mystic Reverb +3.5, Colossus +3.0, Spirit Strike +2.6, Rapid Rounds +1.8, Spirit Burn +1.7, Enduring Speed +1.7

### Billy
- 18k: Stalker -1.2
- 27k: Stalker -1.2
- 37k: Stalker -1.2
- 50k: Stalker -1.2
- never picked: Ethereal Shift +2.4, Frenzy +2.3, Mystic Expansion +1.9, Colossus +1.7, Hunter's Aura +1.5

### Calico
- never picked: Spirit Strike +1.9

### Celeste
- never picked: Ethereal Shift +3.3, Grit +1.5

### Deadman Danny
- never picked: Mystic Reverb +2.8, Spirit Lifesteal +1.6

### Drifter
- 10k: Kinetic Dash -0.8
- 18k: Kinetic Dash -0.8
- 27k: Toxic Bullets -1.1, Kinetic Dash -0.8
- 37k: Kinetic Dash -0.8
- 50k: Kinetic Dash -0.8
- never picked: Ethereal Shift +2.8, Frenzy +2.5, Siphon Bullets +1.8, Glass Cannon +1.7

### Dynamo
- 27k: Rapid Recharge -1.3
- 37k: Rapid Recharge -1.3
- 50k: Rapid Recharge -1.3
- never picked: Healing Tempo +3.2, Indomitable +2.1, Reactive Barrier +1.7

### Graves
- 18k: Sprint Boots -2.6
- 37k: Kinetic Dash -4.5
- never picked: Magic Carpet +2.5, Spiritual Overflow +2.3, Restorative Shot +1.6, Extra Stamina +1.5

### Grey Talon
- never picked: Mystic Reverb +3.4, Spirit Lifesteal +2.4, Weakening Headshot +2.3

### Haze
- never picked: Rapid Recharge +4.3, Siphon Bullets +2.0, Extra Spirit +2.0, Spiritual Overflow +1.9, Boundless Spirit +1.8, Rapid Rounds +1.6, Recharging Rush +1.5

### Holliday
- never picked: Vampiric Burst +1.5

### Infernus
- never picked: Silencer +2.0, Grit +1.8

### Ivy
- never picked: Spirit Burn +2.0, Silencer +2.0, Healing Tempo +1.7, Crippling Headshot +1.6

### Kelvin
- 37k: Escalating Exposure -1.0
- 50k: Escalating Exposure -1.0
- never picked: Dispel Magic +2.4, Witchmail +1.7, Duration Extender +1.7

### Lady Geist
- 18k: Sprint Boots -2.5
- 27k: Arcane Surge -1.6, Sprint Boots -2.5
- 37k: Escalating Exposure -0.9, Sprint Boots -2.5
- 50k: Escalating Exposure -0.9
- never picked: Warp Stone +3.2, Frenzy +2.4, Extra Stamina +2.3, Ballistic Enchantment +2.2, Kinetic Dash +2.2

### Lash
- never picked: Magic Carpet +5.8, Mystic Reverb +4.3, Sharpshooter +3.2, Recharging Rush +2.0

### McGinnis
- never picked: Diviner's Kevlar +4.0, Magic Carpet +3.5, Stamina Mastery +2.2

### Mina
- never picked: Ethereal Shift +3.4, Spiritual Overflow +2.1, Compress Cooldown +1.9

### Mirage
- never picked: Extended Magazine +2.1

### Mo & Krill
- never picked: Mystic Vulnerability +1.6, Dispel Magic +1.5

### Nurse Harrow
- never picked: Spirit Burn +3.1, Ethereal Shift +2.0, Spirit Lifesteal +2.0, Grit +1.7

### Paige
- 50k: Rapid Recharge -0.7
- never picked: Diviner's Kevlar +3.0

### Paradox

### Pocket
- never picked: Ethereal Shift +2.0

### Rat King
- never picked: Frenzy +2.5, Siphon Bullets +1.8

### Rem
- never picked: Mystic Reverb +2.3, Scourge +2.0

### Seven
- 27k: Kinetic Dash -3.8
- 37k: Kinetic Dash -3.8
- 50k: Kinetic Dash -3.8
- never picked: Lightning Scroll +2.6, Mystic Slow +2.0, Dispel Magic +1.6

### Shiv
- never picked: Ethereal Shift +2.3, Superior Cooldown +1.9, Compress Cooldown +1.6

### Silver
- 18k: Spirit Shielding -1.1
- 27k: Kinetic Dash -3.3
- 37k: Kinetic Dash -3.3
- 50k: Kinetic Dash -3.3
- never picked: Slowing Bullets +1.7, Extra Health +1.5, Superior Duration +1.5

### Sinclair
- never picked: Magic Carpet +3.1, Mystic Reverb +2.5, Spirit Burn +1.6, Superior Cooldown +1.5

### Solomon
- 37k: Boundless Spirit -1.4
- 50k: Boundless Spirit -1.4
- never picked: Magic Carpet +4.1, Ethereal Shift +3.1, Mystic Reverb +1.9

### The Doorman
- never picked: Mystic Reverb +2.9

### Venator
- never picked: Frenzy +3.4, Magic Carpet +2.4, Indomitable +1.6

### Victor
- 37k: Escalating Exposure -2.1
- 50k: Escalating Exposure -2.1
- never picked: Fleetfoot +3.4, Frenzy +3.0, Sprint Boots +2.4, Witchmail +2.3, Extra Spirit +2.0, Warp Stone +2.0, Ethereal Shift +1.9, Scourge +1.8

### Vindicta
- 37k: Opening Rounds -1.3
- never picked: Extended Magazine +2.5, Superior Duration +2.1

### Violet
- never picked: Mystic Reverb +2.4, Spirit Lifesteal +2.1, Dispel Magic +2.1, Ethereal Shift +2.1, Superior Duration +1.7, Grit +1.5

### Viscous
- never picked: Diviner's Kevlar +2.8, Duration Extender +1.8, Close Quarters +1.7, Warp Stone +1.7, Mystic Reverb +1.6

### Vyper
- never picked: Spirit Lifesteal +2.2

### Warden
- 27k: Kinetic Dash -3.4
- 37k: Kinetic Dash -3.4
- 50k: Kinetic Dash -3.4
- never picked: Weakening Headshot +2.4, Frenzy +2.3, Witchmail +2.0, Sprint Boots +2.0, Fleetfoot +1.9, Boundless Spirit +1.8, Mystic Vulnerability +1.7

### Wraith
- 10k: Kinetic Dash -4.7
- 18k: Kinetic Dash -4.7
- 27k: Kinetic Dash -4.7
- 37k: Kinetic Dash -4.7
- 50k: Kinetic Dash -4.7
- never picked: Spellslinger +3.4, Silencer +2.6, Weakening Headshot +2.5, Grit +1.6

### Yamato
- 27k: Stalker -1.8
- 37k: Stalker -1.8
- 50k: Stalker -1.8
- never picked: Colossus +2.3, Mystic Reverb +2.2, Melee Charge +1.9, Spirit Burn +1.7, Dispel Magic +1.6, Superior Cooldown +1.5

