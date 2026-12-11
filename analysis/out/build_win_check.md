# Recommended builds vs real win edge

Per-hero real win edge (Ritualist+, current patch builds, matched on hero/time/lead/own souls, vs other same-slot same-tier items, shrunk toward the item's all-hero edge, lowered for items the hero seldom buys) for every item in the Phantom+ "Best overall" builds. Clearly negative = upper 95% bound < 0. Script `analysis/scripts/build_win_check.py`.

Edges: patch 09-29-2026, matches 2026-11-13 to 2026-12-10, 218,704 Ritualist+ matches (refreshed 2026-12-11T13:18:46Z).

- Recommended item slots with data: 1910; mean edge +1.0 (popular builds +0.2); clearly positive 950, clearly negative 64.

Findings 2026-10-24 (one-off checks, not rerun by this script):
- Sim marginal item value (popular Phantom+ build + item, overall score per soul, z-scored within slot/tier) vs real per-hero edge, 16 heroes x 27k/37k, 4,515 pairs: Pearson 0.05, Spearman 0.07. The 1v1 damage-before-death score does not rank items the way real wins do.
- Sim loves / real hates: Metal Skin, Decay, Rusted Barrel, Return Fire, Capacitor, Arctic Blast, Rebuttal, Stalker, Silence Wave. Real loves / sim hates: Heroic Aura, Blood Tribute, Mystic Reverb, Cheat Death, Greater Expansion, Divine Barrier (team auras, AoE, death saves: outside a 1v1).
- Decay ticks running on past a refill (the immortal enemy's 'kill') are not the cause: ending them moves Decay's value < 1%. Its sim damage matches real (real/sim 1.39); the damage just doesn't turn into wins.
- Real edges are robust to matching: lead buckets 1,000 instead of 2,500 souls and own-souls buckets 750 instead of 1,500 give item edges correlated 0.99 with these. Items bought while behind still lose at equal lead (mean lead at purchase vs edge r = 0.5), so part of a negative edge may be unobserved game state (deaths, enemy picks), not the item.

## Recommended items that lose real games (hero x budget count)

| Item | slot/tier | builds | heroes (edge) |
|---|---|---:|---|
| Kinetic Dash | weapon 2 | 23 | Wraith -5.1, Graves -4.8, Warden -4.8, Seven -4.1, Silver -3.1, Mina -3.0, Haze -1.8 |
| Stalker | weapon 2 | 9 | Haze -6.0, Ivy -2.9, Yamato -1.9, Billy -1.1 |
| Sprint Boots | vitality 1 | 8 | Mina -3.8, Graves -3.1, Lady Geist -2.4 |
| Escalating Exposure | spirit 4 | 8 | Victor -2.6, Shiv -1.2, Lady Geist -0.8, Kelvin -0.8, Infernus -0.8 |
| Spirit Snatch | spirit 3 | 5 | Billy -1.0 |
| Rapid Recharge | spirit 3 | 3 | Dynamo -1.2, Paige -0.5 |
| Toxic Bullets | weapon 3 | 2 | Drifter -1.5, Mina -1.0 |
| Arcane Surge | spirit 2 | 2 | Victor -4.1, Paige -0.7 |
| Melee Charge | weapon 2 | 2 | Venator -1.1 |
| Greater Expansion | spirit 3 | 1 | Bebop -1.2 |
| Boundless Spirit | spirit 4 | 1 | Solomon -1.7 |

## Strong items the sim never picks (edge >= +1.5, lower 95% bound > 0)

| Item | slot/tier | heroes | heroes (edge) |
|---|---|---:|---|
| Ethereal Shift | spirit 4 | 13 | Mina +3.5, Celeste +3.1, Violet +2.9, Drifter +2.6, Billy +2.4, Infernus +2.4, Shiv +2.4, Solomon +2.2, Abrams +2.2, Pocket +2.0, Deadman Danny +1.9, Victor +1.9, Calico +1.7 |
| Mystic Reverb | spirit 4 | 13 | Grey Talon +3.5, Deadman Danny +3.5, Bebop +3.4, Sinclair +3.0, Violet +2.7, Solomon +2.4, Drifter +2.4, Yamato +2.4, Rem +2.3, Rat King +2.2, Apollo +2.0, Viscous +1.8, Holliday +1.6 |
| Spirit Lifesteal | vitality 2 | 7 | Grey Talon +3.3, Pocket +3.0, Vyper +2.8, Nurse Harrow +2.0, Deadman Danny +1.8, Sinclair +1.7, McGinnis +1.6 |
| Frenzy | weapon 4 | 6 | Venator +3.2, Billy +2.8, Abrams +2.7, Warden +2.5, Lady Geist +2.3, Drifter +1.9 |
| Slowing Bullets | weapon 2 | 6 | Grey Talon +3.2, Rat King +2.3, Shiv +2.0, Abrams +1.9, Drifter +1.8, Silver +1.8 |
| Colossus | vitality 4 | 6 | Bebop +3.8, Apollo +2.8, Yamato +2.7, Warden +2.1, Billy +1.8, Abrams +1.7 |
| Debuff Reducer | vitality 2 | 6 | Calico +1.9, Paradox +1.8, Abrams +1.7, Rat King +1.7, Silver +1.6, Victor +1.6 |
| Silencer | weapon 4 | 6 | Rem +2.4, Wraith +2.4, Ivy +2.3, Infernus +2.3, Billy +2.1, Graves +2.0 |
| Diviner's Kevlar | vitality 4 | 6 | Mirage +5.1, McGinnis +4.3, Lash +3.4, Paige +3.1, Viscous +2.9, Calico +2.2 |
| Grit | vitality 1 | 6 | Violet +1.9, Celeste +1.8, Vyper +1.8, Wraith +1.8, Sinclair +1.6, McGinnis +1.6 |
| Berserker | weapon 3 | 5 | Bebop +2.0, Abrams +1.8, Apollo +1.7, Shiv +1.7, Yamato +1.6 |
| Compress Cooldown | spirit 2 | 5 | Billy +3.1, Victor +2.4, Shiv +2.1, Mina +2.0, Baba +2.0 |
| Superior Cooldown | spirit 3 | 5 | Baba +1.9, Holliday +1.6, Shiv +1.6, Drifter +1.5, Celeste +1.5 |
| Spirit Burn | spirit 4 | 5 | Nurse Harrow +3.2, Bebop +1.7, Infernus +1.7, Sinclair +1.6, Holliday +1.5 |
| Witchmail | vitality 4 | 5 | Victor +3.2, Infernus +3.1, Warden +2.0, Kelvin +2.0, Celeste +1.6 |
| Healing Tempo | vitality 4 | 5 | Dynamo +3.6, Haze +2.6, Victor +2.1, Ivy +1.8, McGinnis +1.6 |
| Magic Carpet | spirit 4 | 5 | Lash +6.0, Solomon +3.6, McGinnis +3.5, Sinclair +2.8, Graves +2.6 |
| Duration Extender | spirit 2 | 4 | Grey Talon +2.5, Kelvin +1.9, Silver +1.6, Abrams +1.6 |
| Warp Stone | vitality 3 | 4 | Ivy +3.6, Lady Geist +3.0, Apollo +2.4, Victor +2.3 |
| Weakening Headshot | weapon 2 | 4 | Drifter +2.6, Grey Talon +2.6, Wraith +2.1, Vyper +1.9 |
| Mystic Expansion | spirit 1 | 3 | Baba +2.4, Billy +1.9, Silver +1.8 |
| Lucky Shot | weapon 4 | 3 | Grey Talon +2.6, Ivy +2.1, Calico +1.9 |
| Spiritual Overflow | weapon 4 | 3 | Graves +2.3, Haze +2.0, Mina +1.8 |
| Extra Spirit | spirit 1 | 3 | Haze +2.6, Infernus +1.9, Victor +1.8 |
| Siphon Bullets | vitality 4 | 3 | Haze +1.8, Rat King +1.8, Warden +1.6 |
| Recharging Rush | weapon 2 | 3 | Lash +2.3, McGinnis +1.7, Haze +1.7 |
| Spellslinger | weapon 4 | 3 | Wraith +2.8, Vyper +2.2, Lash +1.8 |
| Extended Magazine | weapon 1 | 3 | Vindicta +2.6, Seven +2.0, Mirage +1.7 |
| Scourge | spirit 4 | 3 | Paige +2.8, Victor +2.5, Rem +2.0 |
| Spirit Strike | spirit 1 | 2 | Baba +3.3, Bebop +2.7 |
| High-Velocity Rounds | weapon 1 | 2 | Lash +2.4, Dynamo +2.1 |
| Extra Stamina | vitality 1 | 2 | Lady Geist +2.1, Graves +1.8 |
| Boundless Spirit | spirit 4 | 2 | Haze +2.2, Warden +1.5 |
| Stamina Mastery | vitality 3 | 2 | McGinnis +3.2, Paige +1.6 |
| Superior Duration | spirit 3 | 2 | Rem +2.0, Violet +1.8 |
| Mystic Slow | spirit 2 | 2 | Seven +1.9, Sinclair +1.6 |
| Mystic Burst | spirit 1 | 2 | Shiv +2.0, Violet +1.5 |
| Extra Health | vitality 1 | 2 | Shiv +1.7, Yamato +1.6 |
| Sprint Boots | vitality 1 | 2 | Warden +2.4, Victor +1.8 |
| Hunter's Aura | weapon 3 | 1 | Apollo +1.6 |
| Plated Armor | vitality 4 | 1 | Baba +1.7 |
| Enduring Speed | vitality 2 | 1 | Bebop +1.9 |
| Glass Cannon | weapon 4 | 1 | Drifter +1.6 |
| Indomitable | vitality 4 | 1 | Drifter +1.6 |
| Reactive Barrier | vitality 2 | 1 | Dynamo +1.8 |
| Cheat Death | vitality 4 | 1 | Dynamo +1.6 |
| Hollow Point | weapon 3 | 1 | Grey Talon +3.3 |
| Burst Fire | weapon 3 | 1 | Grey Talon +1.7 |
| Rapid Recharge | spirit 3 | 1 | Haze +4.9 |
| Improved Spirit | spirit 2 | 1 | Haze +1.8 |
| Leech | vitality 4 | 1 | Haze +1.7 |
| Rapid Rounds | weapon 1 | 1 | Haze +1.6 |
| Vampiric Burst | vitality 4 | 1 | Holliday +1.6 |
| Tesla Bullets | weapon 3 | 1 | Ivy +1.9 |
| Crippling Headshot | weapon 4 | 1 | Ivy +1.6 |
| Kinetic Dash | weapon 2 | 1 | Lady Geist +2.3 |
| Ballistic Enchantment | weapon 3 | 1 | Lady Geist +2.1 |
| Long Range | weapon 2 | 1 | Lash +2.2 |
| Spellbreaker | vitality 4 | 1 | Lash +1.9 |
| Mercurial Magnum | spirit 4 | 1 | Lash +1.7 |
| Lightning Scroll | spirit 4 | 1 | Seven +3.1 |
| Rebuttal | vitality 1 | 1 | Solomon +2.1 |
| Fleetfoot | weapon 2 | 1 | Victor +3.6 |
| Point Blank | weapon 3 | 1 | Viscous +1.7 |
| Mystic Vulnerability | spirit 2 | 1 | Warden +1.7 |
| Melee Charge | weapon 2 | 1 | Yamato +2.3 |

## Per hero

### Abrams
- never picked: Frenzy +2.7, Ethereal Shift +2.2, Slowing Bullets +1.9, Berserker +1.8, Colossus +1.7, Debuff Reducer +1.7, Duration Extender +1.6

### Apollo
- never picked: Colossus +2.8, Warp Stone +2.4, Mystic Reverb +2.0, Berserker +1.7, Hunter's Aura +1.6

### Baba
- never picked: Spirit Strike +3.3, Mystic Expansion +2.4, Compress Cooldown +2.0, Superior Cooldown +1.9, Plated Armor +1.7

### Bebop
- 37k: Greater Expansion -1.2
- never picked: Colossus +3.8, Mystic Reverb +3.4, Spirit Strike +2.7, Berserker +2.0, Enduring Speed +1.9, Spirit Burn +1.7

### Billy
- 10k: Spirit Snatch -1.0
- 18k: Stalker -1.1, Spirit Snatch -1.0
- 27k: Stalker -1.1, Spirit Snatch -1.0
- 37k: Stalker -1.1, Spirit Snatch -1.0
- 50k: Stalker -1.1, Spirit Snatch -1.0
- never picked: Compress Cooldown +3.1, Frenzy +2.8, Ethereal Shift +2.4, Silencer +2.1, Mystic Expansion +1.9, Colossus +1.8

### Calico
- never picked: Diviner's Kevlar +2.2, Lucky Shot +1.9, Debuff Reducer +1.9, Ethereal Shift +1.7

### Celeste
- never picked: Ethereal Shift +3.1, Grit +1.8, Witchmail +1.6, Superior Cooldown +1.5

### Deadman Danny
- never picked: Mystic Reverb +3.5, Ethereal Shift +1.9, Spirit Lifesteal +1.8

### Drifter
- 37k: Toxic Bullets -1.5
- never picked: Weakening Headshot +2.6, Ethereal Shift +2.6, Mystic Reverb +2.4, Frenzy +1.9, Slowing Bullets +1.8, Glass Cannon +1.6, Indomitable +1.6, Superior Cooldown +1.5

### Dynamo
- 27k: Rapid Recharge -1.2
- 50k: Rapid Recharge -1.2
- never picked: Healing Tempo +3.6, High-Velocity Rounds +2.1, Reactive Barrier +1.8, Cheat Death +1.6

### Graves
- 18k: Sprint Boots -3.1
- 27k: Kinetic Dash -4.8
- 37k: Kinetic Dash -4.8
- never picked: Magic Carpet +2.6, Spiritual Overflow +2.3, Silencer +2.0, Extra Stamina +1.8

### Grey Talon
- never picked: Mystic Reverb +3.5, Hollow Point +3.3, Spirit Lifesteal +3.3, Slowing Bullets +3.2, Lucky Shot +2.6, Weakening Headshot +2.6, Duration Extender +2.5, Burst Fire +1.7

### Haze
- 10k: Kinetic Dash -1.8
- 27k: Kinetic Dash -1.8
- 37k: Stalker -6.0, Kinetic Dash -1.8
- never picked: Rapid Recharge +4.9, Healing Tempo +2.6, Extra Spirit +2.6, Boundless Spirit +2.2, Spiritual Overflow +2.0, Siphon Bullets +1.8, Improved Spirit +1.8, Recharging Rush +1.7

### Holliday
- never picked: Vampiric Burst +1.6, Mystic Reverb +1.6, Superior Cooldown +1.6, Spirit Burn +1.5

### Infernus
- 50k: Escalating Exposure -0.8
- never picked: Witchmail +3.1, Ethereal Shift +2.4, Silencer +2.3, Extra Spirit +1.9, Spirit Burn +1.7

### Ivy
- 10k: Stalker -2.9
- 18k: Stalker -2.9
- 50k: Stalker -2.9
- never picked: Warp Stone +3.6, Silencer +2.3, Lucky Shot +2.1, Tesla Bullets +1.9, Healing Tempo +1.8, Crippling Headshot +1.6

### Kelvin
- 37k: Escalating Exposure -0.8
- 50k: Escalating Exposure -0.8
- never picked: Witchmail +2.0, Duration Extender +1.9

### Lady Geist
- 10k: Sprint Boots -2.4
- 18k: Sprint Boots -2.4
- 27k: Sprint Boots -2.4
- 37k: Sprint Boots -2.4
- 50k: Escalating Exposure -0.8
- never picked: Warp Stone +3.0, Frenzy +2.3, Kinetic Dash +2.3, Ballistic Enchantment +2.1, Extra Stamina +2.1

### Lash
- never picked: Magic Carpet +6.0, Diviner's Kevlar +3.4, High-Velocity Rounds +2.4, Recharging Rush +2.3, Long Range +2.2, Spellbreaker +1.9, Spellslinger +1.8, Mercurial Magnum +1.7

### McGinnis
- never picked: Diviner's Kevlar +4.3, Magic Carpet +3.5, Stamina Mastery +3.2, Recharging Rush +1.7, Healing Tempo +1.6, Spirit Lifesteal +1.6, Grit +1.6

### Mina
- 18k: Sprint Boots -3.8, Kinetic Dash -3.0
- 37k: Sprint Boots -3.8, Toxic Bullets -1.0, Kinetic Dash -3.0
- 50k: Sprint Boots -3.8, Kinetic Dash -3.0
- never picked: Ethereal Shift +3.5, Compress Cooldown +2.0, Spiritual Overflow +1.8

### Mirage
- never picked: Diviner's Kevlar +5.1, Extended Magazine +1.7

### Mo & Krill

### Nurse Harrow
- never picked: Spirit Burn +3.2, Spirit Lifesteal +2.0

### Paige
- 37k: Arcane Surge -0.7
- 50k: Rapid Recharge -0.5
- never picked: Diviner's Kevlar +3.1, Scourge +2.8, Stamina Mastery +1.6

### Paradox
- never picked: Debuff Reducer +1.8

### Pocket
- never picked: Spirit Lifesteal +3.0, Ethereal Shift +2.0

### Rat King
- never picked: Slowing Bullets +2.3, Mystic Reverb +2.2, Siphon Bullets +1.8, Debuff Reducer +1.7

### Rem
- never picked: Silencer +2.4, Mystic Reverb +2.3, Scourge +2.0, Superior Duration +2.0

### Seven
- 37k: Kinetic Dash -4.1
- 50k: Kinetic Dash -4.1
- never picked: Lightning Scroll +3.1, Extended Magazine +2.0, Mystic Slow +1.9

### Shiv
- 37k: Escalating Exposure -1.2
- 50k: Escalating Exposure -1.2
- never picked: Ethereal Shift +2.4, Compress Cooldown +2.1, Slowing Bullets +2.0, Mystic Burst +2.0, Extra Health +1.7, Berserker +1.7, Superior Cooldown +1.6

### Silver
- 27k: Kinetic Dash -3.1
- 37k: Kinetic Dash -3.1
- 50k: Kinetic Dash -3.1
- never picked: Mystic Expansion +1.8, Slowing Bullets +1.8, Debuff Reducer +1.6, Duration Extender +1.6

### Sinclair
- never picked: Mystic Reverb +3.0, Magic Carpet +2.8, Spirit Lifesteal +1.7, Grit +1.6, Spirit Burn +1.6, Mystic Slow +1.6

### Solomon
- 50k: Boundless Spirit -1.7
- never picked: Magic Carpet +3.6, Mystic Reverb +2.4, Ethereal Shift +2.2, Rebuttal +2.1

### The Doorman

### Venator
- 10k: Melee Charge -1.1
- 18k: Melee Charge -1.1
- never picked: Frenzy +3.2

### Victor
- 37k: Escalating Exposure -2.6
- 50k: Arcane Surge -4.1, Escalating Exposure -2.6
- never picked: Fleetfoot +3.6, Witchmail +3.2, Scourge +2.5, Compress Cooldown +2.4, Warp Stone +2.3, Healing Tempo +2.1, Ethereal Shift +1.9, Sprint Boots +1.8

### Vindicta
- never picked: Extended Magazine +2.6

### Violet
- never picked: Ethereal Shift +2.9, Mystic Reverb +2.7, Grit +1.9, Superior Duration +1.8, Mystic Burst +1.5

### Viscous
- never picked: Diviner's Kevlar +2.9, Mystic Reverb +1.8, Point Blank +1.7

### Vyper
- never picked: Spirit Lifesteal +2.8, Spellslinger +2.2, Weakening Headshot +1.9, Grit +1.8

### Warden
- 10k: Kinetic Dash -4.8
- 18k: Kinetic Dash -4.8
- 27k: Kinetic Dash -4.8
- 37k: Kinetic Dash -4.8
- 50k: Kinetic Dash -4.8
- never picked: Frenzy +2.5, Sprint Boots +2.4, Colossus +2.1, Witchmail +2.0, Mystic Vulnerability +1.7, Siphon Bullets +1.6, Boundless Spirit +1.5

### Wraith
- 10k: Kinetic Dash -5.1
- 18k: Kinetic Dash -5.1
- 27k: Kinetic Dash -5.1
- 37k: Kinetic Dash -5.1
- 50k: Kinetic Dash -5.1
- never picked: Spellslinger +2.8, Silencer +2.4, Weakening Headshot +2.1, Grit +1.8

### Yamato
- 50k: Stalker -1.9
- never picked: Colossus +2.7, Mystic Reverb +2.4, Melee Charge +2.3, Berserker +1.6, Extra Health +1.6

