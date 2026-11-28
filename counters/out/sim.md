# Counter items in the sim (phantom and up)

Built 2026-11-28T16:56:16Z by `counters/scripts/export_sim.py`. Each hero's most popular real build gets the item added on top and is scored with the overall test (net damage dealt before dying against every hero's typical real build at that net worth; sustain, movement, mechanics and counterplay on). Gain = overall score change, weighted by how often each hero reaches that net worth; the overall score also multiplies in the item's real per-hero win edge (overall_search win_value), so items real buyers lose with score low on Gain even when the sim likes them. *Sim mean* = the same without the win edge (mean of vs over enemies). *Vs enemy* = the change in that one matchup's damage before dying, as a share of the popular build's mean over all matchups (so its enemy-weighted mean is the gain); *lift* = vs enemy minus the item's mean over all enemies.

## 18,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.150 | +0.047 | +0.132 | Deadman Danny +0.26, Celeste +0.17, Lash +0.17 | 0 heroes |
| Divine Barrier | 6,400 | +0.243 | +0.039 | +0.123 | Paradox +0.13, Lash +0.12, Abrams +0.11 | 0 heroes |
| Dispel Magic | 3,200 | +0.087 | +0.027 | +0.073 | Mirage +0.15, Paradox +0.10, Deadman Danny +0.10 | 4 heroes |
| Indomitable | 6,400 | +0.169 | +0.027 | +0.130 | Abrams +0.22, The Doorman +0.17, Deadman Danny +0.15 | 0 heroes |
| Reactive Barrier | 1,600 | +0.041 | +0.026 | +0.038 | Graves +0.14, Deadman Danny +0.14, Abrams +0.10 | 2 heroes |
| Witchmail | 6,400 | +0.093 | +0.015 | +0.203 | Deadman Danny +0.20, Lash +0.14, Graves +0.14 | 0 heroes |
| Spellbreaker | 6,400 | +0.087 | +0.013 | +0.179 | Deadman Danny +0.21, Lady Geist +0.18, Lash +0.17 | 0 heroes |
| Bullet Resilience | 3,200 | +0.042 | +0.013 | +0.096 | Venator +0.22, Paradox +0.19, Lash +0.09 | 0 heroes |
| Debuff Reducer | 1,600 | +0.018 | +0.011 | +0.070 | Sinclair +0.09, Venator +0.09, Vyper +0.08 | 0 heroes |
| Healbane | 1,600 | +0.009 | +0.006 | +0.076 | Graves +0.07, Lash +0.06, Lady Geist +0.05 | 22 heroes |
| Plated Armor | 6,400 | +0.031 | +0.005 | +0.132 | Deadman Danny +0.29, Paradox +0.16, Wraith +0.15 | 0 heroes |
| Unstoppable | 6,400 | +0.003 | +0.001 | +0.128 | Deadman Danny +0.18, Abrams +0.11, Paradox +0.10 | 0 heroes |
| Counterspell | 3,200 | -0.014 | -0.004 | +0.065 | Graves +0.10, Paradox +0.08, Deadman Danny +0.05 | 0 heroes |
| Metal Skin | 3,200 | -0.072 | -0.022 | +0.109 | Wraith +0.23, Paradox +0.20, Lash +0.15 | 0 heroes |
| Return Fire | 1,600 | -0.088 | -0.055 | +0.081 | Paradox +0.13, Graves +0.06, Viscous +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.07 (+0.15), Unstoppable +0.05 (+0.18), Spellbreaker +0.03 (+0.21)
- **Seven**: Healbane -0.00 (+0.07), Reactive Barrier -0.02 (+0.02), Counterspell -0.02 (+0.04)
- **Vindicta**: Divine Barrier +0.01 (+0.13), Counterspell +0.00 (+0.07), Healbane -0.00 (+0.07)
- **Lady Geist**: Spellbreaker +0.18 (+0.35), Spirit Resilience +0.15 (+0.29), Witchmail +0.07 (+0.27)
- **Abrams**: Indomitable +0.22 (+0.35), Divine Barrier +0.11 (+0.24), Unstoppable +0.11 (+0.23)
- **Wraith**: Metal Skin +0.23 (+0.34), Plated Armor +0.15 (+0.28), Spellbreaker +0.15 (+0.33)
- **McGinnis**: Spirit Resilience +0.06 (+0.19), Counterspell +0.03 (+0.10), Healbane +0.03 (+0.10)
- **Paradox**: Metal Skin +0.20 (+0.31), Bullet Resilience +0.19 (+0.29), Plated Armor +0.16 (+0.29)
- **Dynamo**: Healbane +0.01 (+0.08), Counterspell -0.02 (+0.05), Reactive Barrier -0.03 (+0.01)
- **Kelvin**: Healbane +0.01 (+0.08), Witchmail -0.01 (+0.19), Counterspell -0.01 (+0.06)
- **Haze**: Indomitable +0.13 (+0.26), Unstoppable +0.09 (+0.22), Plated Armor +0.04 (+0.18)
- **Holliday**: Debuff Reducer +0.06 (+0.13), Spellbreaker +0.05 (+0.23), Unstoppable +0.04 (+0.17)
- **Bebop**: Healbane +0.02 (+0.10), Counterspell -0.00 (+0.06), Divine Barrier -0.01 (+0.11)
- **Calico**: Spellbreaker +0.08 (+0.26), Divine Barrier +0.08 (+0.20), Spirit Resilience +0.05 (+0.18)
- **Grey Talon**: Unstoppable +0.08 (+0.21), Spellbreaker +0.06 (+0.24), Reactive Barrier +0.05 (+0.09)
- **Mo & Krill**: Spellbreaker +0.08 (+0.26), Unstoppable +0.06 (+0.19), Witchmail +0.06 (+0.26)
- **Shiv**: Return Fire +0.01 (+0.10), Bullet Resilience +0.00 (+0.10), Counterspell -0.00 (+0.06)
- **Ivy**: Indomitable +0.07 (+0.20), Bullet Resilience +0.03 (+0.12), Unstoppable +0.03 (+0.15)
- **Warden**: Debuff Reducer +0.00 (+0.07), Return Fire +0.00 (+0.08), Counterspell -0.01 (+0.05)
- **Yamato**: Spellbreaker +0.08 (+0.26), Witchmail +0.03 (+0.23), Healbane +0.03 (+0.10)
- **Lash**: Spirit Resilience +0.17 (+0.30), Spellbreaker +0.17 (+0.35), Metal Skin +0.15 (+0.26)
- **Viscous**: Divine Barrier +0.09 (+0.21), Return Fire +0.05 (+0.13), Counterspell +0.05 (+0.11)
- **Pocket**: Witchmail +0.11 (+0.32), Spirit Resilience +0.11 (+0.24), Spellbreaker +0.07 (+0.25)
- **Mirage**: Dispel Magic +0.15 (+0.22), Spellbreaker +0.04 (+0.22), Spirit Resilience +0.03 (+0.16)
- **Vyper**: Unstoppable +0.10 (+0.23), Spellbreaker +0.10 (+0.27), Debuff Reducer +0.08 (+0.15)
- **Sinclair**: Indomitable +0.10 (+0.23), Spellbreaker +0.10 (+0.28), Debuff Reducer +0.09 (+0.16)
- **Mina**: Return Fire +0.01 (+0.09), Counterspell -0.00 (+0.06), Witchmail -0.01 (+0.19)
- **Drifter**: Return Fire +0.02 (+0.10), Counterspell +0.01 (+0.08), Reactive Barrier +0.01 (+0.05)
- **Venator**: Bullet Resilience +0.22 (+0.31), Debuff Reducer +0.09 (+0.16), Plated Armor +0.04 (+0.17)
- **Victor**: Spirit Resilience +0.12 (+0.25), Spellbreaker +0.09 (+0.27), Dispel Magic +0.00 (+0.08)
- **Paige**: Reactive Barrier +0.01 (+0.05), Divine Barrier +0.00 (+0.12), Return Fire -0.00 (+0.08)
- **The Doorman**: Indomitable +0.17 (+0.30), Spirit Resilience +0.12 (+0.25), Spellbreaker +0.12 (+0.30)
- **Billy**: Spirit Resilience +0.00 (+0.13), Plated Armor -0.00 (+0.13), Debuff Reducer -0.01 (+0.06)
- **Graves**: Reactive Barrier +0.14 (+0.18), Witchmail +0.14 (+0.34), Metal Skin +0.13 (+0.24)
- **Apollo**: Healbane -0.01 (+0.06), Reactive Barrier -0.03 (+0.01), Bullet Resilience -0.10 (-0.01)
- **Deadman Danny**: Plated Armor +0.29 (+0.42), Spirit Resilience +0.26 (+0.39), Spellbreaker +0.21 (+0.38)
- **Rem**: Counterspell -0.01 (+0.05), Debuff Reducer -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)
- **Silver**: Dispel Magic +0.09 (+0.17), Reactive Barrier +0.02 (+0.05), Debuff Reducer -0.01 (+0.06)
- **Celeste**: Spirit Resilience +0.17 (+0.30), Witchmail +0.12 (+0.33), Dispel Magic +0.07 (+0.15)
- **Rat King**: Return Fire +0.00 (+0.08), Counterspell -0.00 (+0.06), Bullet Resilience -0.01 (+0.09)
- **Solomon**: Reactive Barrier -0.01 (+0.02), Healbane -0.01 (+0.06), Counterspell -0.03 (+0.04)
- **Violet**: Return Fire +0.04 (+0.12), Unstoppable +0.03 (+0.16), Witchmail +0.00 (+0.20)
- **Nurse Harrow**: Dispel Magic +0.08 (+0.15), Healbane +0.01 (+0.09), Witchmail +0.01 (+0.21)
- **Baba**: Reactive Barrier -0.01 (+0.03), Unstoppable -0.01 (+0.12), Counterspell -0.01 (+0.05)

## 27,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.148 | +0.046 | +0.144 | Lash +0.40, Pocket +0.16, Graves +0.14 | 10 heroes |
| Divine Barrier | 6,400 | +0.190 | +0.030 | +0.102 | Lash +0.24, Abrams +0.13, Paradox +0.08 | 0 heroes |
| Indomitable | 6,400 | +0.166 | +0.026 | +0.114 | Wraith +0.22, Abrams +0.19, Sinclair +0.17 | 0 heroes |
| Dispel Magic | 3,200 | +0.084 | +0.026 | +0.063 | Abrams +0.15, Mirage +0.12, Paradox +0.11 | 8 heroes |
| Spellbreaker | 6,400 | +0.132 | +0.021 | +0.175 | Lash +0.34, Lady Geist +0.14, Wraith +0.14 | 0 heroes |
| Reactive Barrier | 1,600 | +0.029 | +0.018 | +0.026 | Abrams +0.12, Graves +0.11, Deadman Danny +0.10 | 3 heroes |
| Witchmail | 6,400 | +0.114 | +0.018 | +0.192 | Lash +0.28, Graves +0.17, Deadman Danny +0.12 | 0 heroes |
| Bullet Resilience | 3,200 | +0.023 | +0.007 | +0.079 | Lash +0.14, Venator +0.14, Haze +0.12 | 1 heroes |
| Plated Armor | 6,400 | +0.045 | +0.007 | +0.105 | Haze +0.17, Lash +0.12, Abrams +0.09 | 0 heroes |
| Healbane | 1,600 | +0.009 | +0.006 | +0.075 | Vindicta +0.09, Lash +0.06, Haze +0.06 | 23 heroes |
| Debuff Reducer | 1,600 | +0.006 | +0.004 | +0.067 | Rem +0.13, Sinclair +0.07, Wraith +0.07 | 0 heroes |
| Unstoppable | 6,400 | -0.015 | -0.002 | +0.113 | Abrams +0.18, Rem +0.12, Mo & Krill +0.12 | 0 heroes |
| Counterspell | 3,200 | -0.024 | -0.007 | +0.045 | Lash +0.08, Abrams +0.05, Deadman Danny +0.04 | 1 heroes |
| Metal Skin | 3,200 | -0.086 | -0.027 | +0.092 | Wraith +0.18, Lash +0.18, Graves +0.11 | 0 heroes |
| Return Fire | 1,600 | -0.091 | -0.057 | +0.071 | Lash +0.09, Haze +0.06, Paradox +0.06 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.05 (+0.23), Dispel Magic +0.05 (+0.12), Unstoppable +0.04 (+0.15)
- **Seven**: Witchmail +0.01 (+0.20), Healbane -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)
- **Vindicta**: Healbane +0.09 (+0.16), Divine Barrier +0.05 (+0.15), Return Fire +0.04 (+0.11)
- **Lady Geist**: Spellbreaker +0.14 (+0.32), Spirit Resilience +0.13 (+0.27), Healbane +0.06 (+0.13)
- **Abrams**: Indomitable +0.19 (+0.30), Unstoppable +0.18 (+0.29), Dispel Magic +0.15 (+0.21)
- **Wraith**: Indomitable +0.22 (+0.34), Metal Skin +0.18 (+0.27), Spellbreaker +0.14 (+0.31)
- **McGinnis**: Spirit Resilience +0.05 (+0.19), Dispel Magic +0.01 (+0.07), Reactive Barrier -0.01 (+0.01)
- **Paradox**: Indomitable +0.12 (+0.23), Dispel Magic +0.11 (+0.18), Bullet Resilience +0.11 (+0.19)
- **Dynamo**: Healbane +0.02 (+0.09), Counterspell -0.02 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Kelvin**: Counterspell -0.00 (+0.04), Healbane -0.01 (+0.07), Spirit Resilience -0.01 (+0.14)
- **Haze**: Plated Armor +0.17 (+0.27), Indomitable +0.16 (+0.27), Bullet Resilience +0.12 (+0.20)
- **Holliday**: Debuff Reducer +0.06 (+0.12), Return Fire +0.04 (+0.11), Plated Armor +0.04 (+0.14)
- **Bebop**: Counterspell +0.01 (+0.05), Healbane -0.00 (+0.07), Divine Barrier -0.01 (+0.09)
- **Calico**: Spirit Resilience +0.02 (+0.17), Divine Barrier +0.02 (+0.12), Dispel Magic +0.01 (+0.07)
- **Grey Talon**: Unstoppable +0.08 (+0.20), Debuff Reducer +0.06 (+0.13), Reactive Barrier +0.05 (+0.07)
- **Mo & Krill**: Unstoppable +0.12 (+0.23), Spellbreaker +0.09 (+0.27), Debuff Reducer +0.06 (+0.12)
- **Shiv**: Bullet Resilience +0.04 (+0.12), Metal Skin +0.02 (+0.11), Return Fire +0.02 (+0.09)
- **Ivy**: Indomitable +0.10 (+0.21), Unstoppable +0.07 (+0.18), Bullet Resilience +0.03 (+0.11)
- **Warden**: Return Fire +0.01 (+0.08), Divine Barrier +0.00 (+0.11), Debuff Reducer -0.00 (+0.06)
- **Yamato**: Spirit Resilience +0.08 (+0.22), Spellbreaker +0.08 (+0.25), Witchmail +0.07 (+0.26)
- **Lash**: Spirit Resilience +0.40 (+0.55), Spellbreaker +0.34 (+0.52), Witchmail +0.28 (+0.47)
- **Viscous**: Divine Barrier +0.03 (+0.13), Metal Skin +0.00 (+0.09), Counterspell -0.01 (+0.04)
- **Pocket**: Spirit Resilience +0.16 (+0.30), Witchmail +0.10 (+0.29), Dispel Magic +0.04 (+0.11)
- **Mirage**: Dispel Magic +0.12 (+0.18), Metal Skin +0.04 (+0.13), Spirit Resilience +0.03 (+0.17)
- **Vyper**: Spellbreaker +0.11 (+0.28), Debuff Reducer +0.06 (+0.13), Unstoppable +0.06 (+0.17)
- **Sinclair**: Indomitable +0.17 (+0.28), Unstoppable +0.08 (+0.19), Debuff Reducer +0.07 (+0.14)
- **Mina**: Plated Armor +0.02 (+0.13), Return Fire +0.02 (+0.09), Dispel Magic +0.00 (+0.07)
- **Drifter**: Counterspell -0.01 (+0.04), Reactive Barrier -0.01 (+0.02), Healbane -0.01 (+0.07)
- **Venator**: Bullet Resilience +0.14 (+0.22), Debuff Reducer +0.06 (+0.12), Unstoppable +0.04 (+0.16)
- **Victor**: Spirit Resilience +0.06 (+0.20), Spellbreaker +0.06 (+0.23), Dispel Magic -0.01 (+0.05)
- **Paige**: Counterspell -0.01 (+0.04), Healbane -0.02 (+0.05), Divine Barrier -0.03 (+0.08)
- **The Doorman**: Indomitable +0.13 (+0.24), Spirit Resilience +0.09 (+0.23), Divine Barrier +0.04 (+0.15)
- **Billy**: Healbane -0.01 (+0.07), Reactive Barrier -0.02 (+0.01), Counterspell -0.02 (+0.02)
- **Graves**: Witchmail +0.17 (+0.36), Spirit Resilience +0.14 (+0.29), Reactive Barrier +0.11 (+0.14)
- **Apollo**: Counterspell +0.01 (+0.06), Return Fire +0.00 (+0.07), Bullet Resilience +0.00 (+0.08)
- **Deadman Danny**: Spirit Resilience +0.14 (+0.28), Spellbreaker +0.13 (+0.30), Witchmail +0.12 (+0.31)
- **Rem**: Debuff Reducer +0.13 (+0.20), Unstoppable +0.12 (+0.23), Spellbreaker +0.05 (+0.22)
- **Silver**: Dispel Magic +0.04 (+0.11), Reactive Barrier +0.01 (+0.04), Metal Skin -0.00 (+0.09)
- **Celeste**: Witchmail +0.12 (+0.31), Spirit Resilience +0.11 (+0.25), Plated Armor +0.01 (+0.12)
- **Rat King**: Return Fire -0.01 (+0.06), Counterspell -0.01 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Solomon**: Reactive Barrier -0.03 (-0.00), Counterspell -0.03 (+0.01), Return Fire -0.05 (+0.02)
- **Violet**: Unstoppable +0.08 (+0.19), Indomitable +0.05 (+0.16), Divine Barrier +0.02 (+0.12)
- **Nurse Harrow**: Divine Barrier +0.06 (+0.16), Witchmail +0.05 (+0.25), Spirit Resilience +0.04 (+0.19)
- **Baba**: Unstoppable +0.01 (+0.13), Debuff Reducer +0.00 (+0.07), Reactive Barrier -0.00 (+0.02)

## 37,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.149 | +0.047 | +0.161 | Lash +0.43, Graves +0.17, Calico +0.14 | 12 heroes |
| Dispel Magic | 3,200 | +0.090 | +0.028 | +0.065 | Mina +0.32, Mirage +0.25, Lash +0.12 | 10 heroes |
| Divine Barrier | 6,400 | +0.175 | +0.027 | +0.093 | Lash +0.25, Calico +0.11, Viscous +0.10 | 2 heroes |
| Indomitable | 6,400 | +0.162 | +0.025 | +0.111 | Wraith +0.23, The Doorman +0.14, Violet +0.12 | 0 heroes |
| Spellbreaker | 6,400 | +0.151 | +0.024 | +0.192 | Lash +0.38, Mina +0.15, Wraith +0.15 | 0 heroes |
| Witchmail | 6,400 | +0.106 | +0.017 | +0.194 | Lash +0.29, Graves +0.17, Celeste +0.13 | 0 heroes |
| Plated Armor | 6,400 | +0.044 | +0.007 | +0.098 | Lash +0.12, Holliday +0.09, Mina +0.09 | 0 heroes |
| Bullet Resilience | 3,200 | +0.021 | +0.007 | +0.071 | Lash +0.14, Venator +0.14, Vindicta +0.08 | 1 heroes |
| Debuff Reducer | 1,600 | +0.008 | +0.005 | +0.068 | Rem +0.13, Grey Talon +0.11, Holliday +0.11 | 0 heroes |
| Healbane | 1,600 | +0.004 | +0.003 | +0.074 | Nurse Harrow +0.13, Kelvin +0.09, Mo & Krill +0.09 | 27 heroes |
| Reactive Barrier | 1,600 | +0.001 | +0.001 | +0.019 | Deadman Danny +0.10, Graves +0.07, Grey Talon +0.05 | 2 heroes |
| Unstoppable | 6,400 | -0.012 | -0.002 | +0.116 | Grey Talon +0.13, Abrams +0.12, Violet +0.11 | 2 heroes |
| Counterspell | 3,200 | -0.029 | -0.009 | +0.036 | Nurse Harrow +0.06, Calico +0.03, Kelvin +0.03 | 1 heroes |
| Metal Skin | 3,200 | -0.079 | -0.025 | +0.101 | Lash +0.20, Wraith +0.19, Graves +0.13 | 0 heroes |
| Return Fire | 1,600 | -0.086 | -0.054 | +0.062 | Holliday +0.12, Paradox +0.08, Vindicta +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.08 (+0.15), Spellbreaker +0.06 (+0.26), Unstoppable +0.06 (+0.18)
- **Seven**: Witchmail +0.04 (+0.23), Healbane +0.01 (+0.08), Counterspell -0.00 (+0.03)
- **Vindicta**: Bullet Resilience +0.08 (+0.15), Healbane +0.06 (+0.13), Divine Barrier +0.06 (+0.15)
- **Lady Geist**: Spellbreaker +0.12 (+0.31), Spirit Resilience +0.08 (+0.24), Healbane +0.06 (+0.14)
- **Abrams**: Unstoppable +0.12 (+0.24), Dispel Magic +0.06 (+0.12), Indomitable +0.05 (+0.16)
- **Wraith**: Indomitable +0.23 (+0.34), Metal Skin +0.19 (+0.29), Spellbreaker +0.15 (+0.34)
- **McGinnis**: Spirit Resilience +0.09 (+0.25), Dispel Magic +0.04 (+0.11), Debuff Reducer +0.03 (+0.10)
- **Paradox**: Indomitable +0.09 (+0.20), Return Fire +0.08 (+0.14), Dispel Magic +0.07 (+0.14)
- **Dynamo**: Counterspell -0.01 (+0.02), Reactive Barrier -0.02 (+0.00), Healbane -0.02 (+0.05)
- **Kelvin**: Healbane +0.09 (+0.16), Spirit Resilience +0.05 (+0.21), Counterspell +0.03 (+0.07)
- **Haze**: Indomitable +0.11 (+0.22), Unstoppable +0.07 (+0.19), Bullet Resilience +0.06 (+0.13)
- **Holliday**: Metal Skin +0.13 (+0.23), Return Fire +0.12 (+0.18), Debuff Reducer +0.11 (+0.17)
- **Bebop**: Healbane +0.05 (+0.12), Counterspell -0.01 (+0.03), Reactive Barrier -0.01 (+0.01)
- **Calico**: Spirit Resilience +0.14 (+0.30), Divine Barrier +0.11 (+0.20), Dispel Magic +0.06 (+0.13)
- **Grey Talon**: Unstoppable +0.13 (+0.24), Debuff Reducer +0.11 (+0.18), Spellbreaker +0.08 (+0.27)
- **Mo & Krill**: Unstoppable +0.11 (+0.22), Spellbreaker +0.09 (+0.28), Healbane +0.09 (+0.16)
- **Shiv**: Bullet Resilience +0.03 (+0.10), Plated Armor +0.00 (+0.10), Metal Skin +0.00 (+0.10)
- **Ivy**: Healbane -0.00 (+0.07), Bullet Resilience -0.01 (+0.06), Metal Skin -0.01 (+0.09)
- **Warden**: Debuff Reducer +0.05 (+0.12), Return Fire +0.01 (+0.08), Counterspell +0.01 (+0.05)
- **Yamato**: Healbane +0.07 (+0.15), Witchmail +0.07 (+0.26), Debuff Reducer +0.07 (+0.13)
- **Lash**: Spirit Resilience +0.43 (+0.60), Spellbreaker +0.38 (+0.57), Witchmail +0.29 (+0.48)
- **Viscous**: Divine Barrier +0.10 (+0.20), Spirit Resilience +0.07 (+0.23), Spellbreaker +0.04 (+0.23)
- **Pocket**: Spirit Resilience +0.06 (+0.22), Witchmail +0.04 (+0.24), Dispel Magic -0.00 (+0.06)
- **Mirage**: Dispel Magic +0.25 (+0.31), Debuff Reducer +0.04 (+0.11), Spellbreaker +0.03 (+0.22)
- **Vyper**: Unstoppable +0.09 (+0.21), Spellbreaker +0.06 (+0.26), Debuff Reducer +0.05 (+0.12)
- **Sinclair**: Indomitable +0.07 (+0.18), Reactive Barrier -0.01 (+0.01), Counterspell -0.02 (+0.02)
- **Mina**: Dispel Magic +0.32 (+0.39), Spellbreaker +0.15 (+0.35), Spirit Resilience +0.14 (+0.30)
- **Drifter**: Witchmail +0.08 (+0.27), Spirit Resilience +0.07 (+0.23), Metal Skin +0.02 (+0.12)
- **Venator**: Bullet Resilience +0.14 (+0.21), Debuff Reducer +0.03 (+0.10), Unstoppable +0.02 (+0.14)
- **Victor**: Spirit Resilience +0.03 (+0.19), Spellbreaker +0.03 (+0.22), Dispel Magic +0.00 (+0.07)
- **Paige**: Counterspell +0.01 (+0.05), Reactive Barrier +0.00 (+0.02), Divine Barrier -0.00 (+0.09)
- **The Doorman**: Indomitable +0.14 (+0.25), Spirit Resilience +0.12 (+0.28), Divine Barrier +0.05 (+0.14)
- **Billy**: Reactive Barrier +0.02 (+0.04), Counterspell -0.00 (+0.03), Healbane -0.00 (+0.07)
- **Graves**: Spirit Resilience +0.17 (+0.34), Witchmail +0.17 (+0.36), Metal Skin +0.13 (+0.23)
- **Apollo**: Return Fire +0.00 (+0.06), Counterspell +0.00 (+0.04), Reactive Barrier -0.00 (+0.02)
- **Deadman Danny**: Witchmail +0.11 (+0.31), Spirit Resilience +0.11 (+0.27), Reactive Barrier +0.10 (+0.12)
- **Rem**: Debuff Reducer +0.13 (+0.20), Unstoppable +0.10 (+0.22), Spellbreaker +0.05 (+0.24)
- **Silver**: Healbane +0.06 (+0.13), Metal Skin +0.05 (+0.15), Bullet Resilience +0.01 (+0.09)
- **Celeste**: Witchmail +0.13 (+0.32), Spirit Resilience +0.08 (+0.24), Healbane +0.04 (+0.12)
- **Rat King**: Counterspell -0.01 (+0.03), Return Fire -0.01 (+0.05), Reactive Barrier -0.02 (+0.00)
- **Solomon**: Reactive Barrier +0.03 (+0.04), Counterspell -0.00 (+0.03), Debuff Reducer -0.01 (+0.05)
- **Violet**: Indomitable +0.12 (+0.23), Unstoppable +0.11 (+0.23), Witchmail +0.10 (+0.30)
- **Nurse Harrow**: Healbane +0.13 (+0.21), Divine Barrier +0.06 (+0.15), Counterspell +0.06 (+0.09)
- **Baba**: Unstoppable +0.00 (+0.12), Debuff Reducer +0.00 (+0.07), Counterspell +0.00 (+0.04)

## 50,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.128 | +0.040 | +0.141 | Deadman Danny +0.36, The Doorman +0.35, Lash +0.28 | 16 heroes |
| Indomitable | 6,400 | +0.170 | +0.027 | +0.115 | Wraith +0.35, The Doorman +0.33, Mo & Krill +0.13 | 2 heroes |
| Dispel Magic | 3,200 | +0.083 | +0.026 | +0.045 | Mirage +0.23, The Doorman +0.16, Viscous +0.12 | 10 heroes |
| Spellbreaker | 6,400 | +0.161 | +0.025 | +0.186 | Deadman Danny +0.26, Rem +0.23, The Doorman +0.23 | 2 heroes |
| Divine Barrier | 6,400 | +0.132 | +0.021 | +0.072 | The Doorman +0.16, Lash +0.15, Vindicta +0.10 | 2 heroes |
| Witchmail | 6,400 | +0.097 | +0.015 | +0.167 | The Doorman +0.23, Deadman Danny +0.18, Lash +0.17 | 1 heroes |
| Plated Armor | 6,400 | +0.035 | +0.005 | +0.089 | Holliday +0.31, Vindicta +0.16, Celeste +0.10 | 2 heroes |
| Debuff Reducer | 1,600 | +0.004 | +0.003 | +0.075 | Bebop +0.19, Mo & Krill +0.17, Rem +0.17 | 0 heroes |
| Bullet Resilience | 3,200 | +0.007 | +0.002 | +0.049 | Holliday +0.20, Vindicta +0.19, Paradox +0.12 | 1 heroes |
| Healbane | 1,600 | +0.001 | +0.001 | +0.066 | Lady Geist +0.10, Victor +0.07, Vindicta +0.06 | 22 heroes |
| Unstoppable | 6,400 | -0.004 | -0.001 | +0.137 | Haze +0.23, Paradox +0.21, Infernus +0.20 | 5 heroes |
| Reactive Barrier | 1,600 | -0.013 | -0.008 | +0.008 | Deadman Danny +0.11, Solomon +0.05, Grey Talon +0.04 | 2 heroes |
| Counterspell | 3,200 | -0.035 | -0.011 | +0.029 | The Doorman +0.05, Viscous +0.04, Vindicta +0.04 | 2 heroes |
| Metal Skin | 3,200 | -0.088 | -0.027 | +0.083 | Holliday +0.32, Wraith +0.18, Lash +0.16 | 0 heroes |
| Return Fire | 1,600 | -0.088 | -0.055 | +0.043 | Vindicta +0.16, Paradox +0.10, Shiv +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Unstoppable +0.20 (+0.33), Spellbreaker +0.17 (+0.36), Dispel Magic +0.09 (+0.14)
- **Seven**: Witchmail +0.04 (+0.21), Counterspell +0.01 (+0.04), Reactive Barrier +0.00 (+0.01)
- **Vindicta**: Bullet Resilience +0.19 (+0.24), Plated Armor +0.16 (+0.25), Return Fire +0.16 (+0.20)
- **Lady Geist**: Healbane +0.10 (+0.17), Spellbreaker +0.09 (+0.27), Spirit Resilience +0.08 (+0.22)
- **Abrams**: Unstoppable +0.10 (+0.24), Spirit Resilience +0.07 (+0.21), Indomitable +0.04 (+0.15)
- **Wraith**: Indomitable +0.35 (+0.47), Spellbreaker +0.19 (+0.38), Metal Skin +0.18 (+0.26)
- **McGinnis**: Witchmail +0.02 (+0.19), Dispel Magic +0.01 (+0.06), Spirit Resilience +0.01 (+0.15)
- **Paradox**: Unstoppable +0.21 (+0.35), Witchmail +0.15 (+0.31), Metal Skin +0.14 (+0.22)
- **Dynamo**: Healbane -0.01 (+0.06), Reactive Barrier -0.01 (+0.00), Debuff Reducer -0.01 (+0.07)
- **Kelvin**: Spirit Resilience +0.16 (+0.30), Witchmail +0.04 (+0.21), Spellbreaker +0.01 (+0.20)
- **Haze**: Unstoppable +0.23 (+0.36), Indomitable +0.04 (+0.16), Return Fire +0.03 (+0.07)
- **Holliday**: Metal Skin +0.32 (+0.40), Plated Armor +0.31 (+0.40), Bullet Resilience +0.20 (+0.25)
- **Bebop**: Debuff Reducer +0.19 (+0.26), Unstoppable +0.14 (+0.28), Spellbreaker +0.11 (+0.29)
- **Calico**: Spirit Resilience +0.08 (+0.22), Counterspell +0.00 (+0.03), Reactive Barrier -0.00 (+0.01)
- **Grey Talon**: Spellbreaker +0.20 (+0.39), Unstoppable +0.20 (+0.33), Debuff Reducer +0.16 (+0.24)
- **Mo & Krill**: Spellbreaker +0.18 (+0.37), Debuff Reducer +0.17 (+0.25), Unstoppable +0.16 (+0.30)
- **Shiv**: Bullet Resilience +0.09 (+0.14), Metal Skin +0.09 (+0.17), Plated Armor +0.05 (+0.14)
- **Ivy**: Metal Skin +0.01 (+0.09), Healbane -0.00 (+0.06), Dispel Magic -0.01 (+0.04)
- **Warden**: Spirit Resilience +0.04 (+0.18), Dispel Magic +0.03 (+0.08), Witchmail +0.03 (+0.20)
- **Yamato**: Spirit Resilience +0.08 (+0.22), Healbane +0.05 (+0.11), Witchmail +0.04 (+0.21)
- **Lash**: Spirit Resilience +0.28 (+0.42), Spellbreaker +0.21 (+0.39), Witchmail +0.17 (+0.34)
- **Viscous**: Dispel Magic +0.12 (+0.16), Return Fire +0.04 (+0.08), Divine Barrier +0.04 (+0.11)
- **Pocket**: Return Fire -0.00 (+0.04), Reactive Barrier -0.00 (+0.00), Counterspell -0.01 (+0.02)
- **Mirage**: Dispel Magic +0.23 (+0.28), Spellbreaker +0.06 (+0.25), Debuff Reducer +0.02 (+0.10)
- **Vyper**: Debuff Reducer +0.09 (+0.17), Unstoppable +0.06 (+0.20), Spellbreaker +0.06 (+0.25)
- **Sinclair**: Indomitable +0.13 (+0.24), Reactive Barrier +0.01 (+0.02), Spellbreaker +0.00 (+0.19)
- **Mina**: Counterspell +0.00 (+0.03), Reactive Barrier -0.00 (+0.01), Spirit Resilience -0.01 (+0.14)
- **Drifter**: Healbane -0.00 (+0.06), Witchmail -0.00 (+0.17), Reactive Barrier -0.00 (+0.01)
- **Venator**: Bullet Resilience +0.05 (+0.10), Metal Skin +0.01 (+0.09), Reactive Barrier -0.01 (-0.00)
- **Victor**: Spellbreaker +0.07 (+0.26), Healbane +0.07 (+0.13), Spirit Resilience +0.03 (+0.17)
- **Paige**: Divine Barrier +0.02 (+0.09), Counterspell +0.02 (+0.04), Witchmail +0.01 (+0.18)
- **The Doorman**: Spirit Resilience +0.35 (+0.49), Indomitable +0.33 (+0.44), Witchmail +0.23 (+0.40)
- **Billy**: Reactive Barrier +0.01 (+0.02), Counterspell -0.01 (+0.02), Healbane -0.03 (+0.04)
- **Graves**: Witchmail +0.04 (+0.21), Return Fire +0.03 (+0.08), Spirit Resilience +0.03 (+0.17)
- **Apollo**: Counterspell +0.01 (+0.04), Bullet Resilience +0.01 (+0.05), Reactive Barrier -0.01 (+0.00)
- **Deadman Danny**: Spirit Resilience +0.36 (+0.50), Spellbreaker +0.26 (+0.44), Witchmail +0.18 (+0.34)
- **Rem**: Spellbreaker +0.23 (+0.42), Debuff Reducer +0.17 (+0.24), Unstoppable +0.13 (+0.27)
- **Silver**: Dispel Magic +0.09 (+0.13), Reactive Barrier +0.03 (+0.04), Bullet Resilience +0.02 (+0.06)
- **Celeste**: Witchmail +0.16 (+0.32), Plated Armor +0.10 (+0.19), Spirit Resilience +0.05 (+0.19)
- **Rat King**: Healbane -0.01 (+0.06), Return Fire -0.01 (+0.04), Reactive Barrier -0.01 (+0.00)
- **Solomon**: Reactive Barrier +0.05 (+0.06), Return Fire +0.00 (+0.04), Divine Barrier -0.00 (+0.07)
- **Violet**: Divine Barrier +0.01 (+0.08), Witchmail +0.01 (+0.18), Return Fire +0.01 (+0.05)
- **Nurse Harrow**: Spirit Resilience +0.15 (+0.29), Divine Barrier +0.08 (+0.15), Bullet Resilience +0.05 (+0.10)
- **Baba**: Reactive Barrier +0.00 (+0.01), Counterspell -0.01 (+0.02), Healbane -0.01 (+0.06)
