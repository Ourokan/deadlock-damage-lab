# Counter items in the sim (phantom and up)

Built 2026-12-11T15:07:42Z by `counters/scripts/export_sim.py`. Each hero's most popular real build gets the item added on top and is scored with the overall test (net damage dealt before dying against every hero's typical real build at that net worth; sustain, movement, mechanics and counterplay on). Gain = overall score change, weighted by how often each hero reaches that net worth; the overall score also multiplies in the item's real per-hero win edge (overall_search win_value), so items real buyers lose with score low on Gain even when the sim likes them. *Sim mean* = the same without the win edge (mean of vs over enemies). *Vs enemy* = the change in that one matchup's damage before dying, as a share of the popular build's mean over all matchups (so its enemy-weighted mean is the gain); *lift* = vs enemy minus the item's mean over all enemies.

## 18,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.153 | +0.048 | +0.127 | Lash +0.23, Celeste +0.16, Lady Geist +0.16 | 0 heroes |
| Divine Barrier | 6,400 | +0.238 | +0.038 | +0.125 | Lash +0.15, Viscous +0.13, Graves +0.12 | 0 heroes |
| Dispel Magic | 3,200 | +0.086 | +0.027 | +0.077 | Mirage +0.16, Lash +0.11, Paradox +0.11 | 5 heroes |
| Indomitable | 6,400 | +0.169 | +0.026 | +0.130 | The Doorman +0.20, Abrams +0.18, Haze +0.17 | 0 heroes |
| Reactive Barrier | 1,600 | +0.041 | +0.025 | +0.043 | Graves +0.16, Deadman Danny +0.11, Lash +0.06 | 2 heroes |
| Debuff Reducer | 1,600 | +0.026 | +0.017 | +0.081 | Vyper +0.13, Lash +0.13, Deadman Danny +0.08 | 0 heroes |
| Witchmail | 6,400 | +0.096 | +0.015 | +0.197 | Lash +0.21, Deadman Danny +0.17, Graves +0.15 | 0 heroes |
| Spellbreaker | 6,400 | +0.086 | +0.013 | +0.174 | Lash +0.26, Lady Geist +0.21, Deadman Danny +0.16 | 0 heroes |
| Bullet Resilience | 3,200 | +0.038 | +0.012 | +0.100 | Venator +0.26, Paradox +0.16, Lash +0.15 | 1 heroes |
| Healbane | 1,600 | +0.010 | +0.006 | +0.080 | Lash +0.09, Deadman Danny +0.06, Mo & Krill +0.05 | 19 heroes |
| Plated Armor | 6,400 | +0.020 | +0.003 | +0.128 | Wraith +0.14, Paradox +0.13, Lash +0.13 | 0 heroes |
| Unstoppable | 6,400 | +0.010 | +0.002 | +0.131 | Haze +0.12, Deadman Danny +0.11, Vyper +0.11 | 0 heroes |
| Counterspell | 3,200 | -0.017 | -0.005 | +0.070 | Lash +0.11, Deadman Danny +0.07, Viscous +0.05 | 1 heroes |
| Metal Skin | 3,200 | -0.072 | -0.023 | +0.108 | Wraith +0.21, Lash +0.19, Paradox +0.18 | 0 heroes |
| Return Fire | 1,600 | -0.083 | -0.052 | +0.085 | Paradox +0.10, Lash +0.09, Viscous +0.09 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Unstoppable +0.07 (+0.20), Spellbreaker +0.06 (+0.24), Dispel Magic +0.06 (+0.14)
- **Seven**: Reactive Barrier -0.02 (+0.02), Counterspell -0.03 (+0.04), Healbane -0.04 (+0.04)
- **Vindicta**: Divine Barrier +0.01 (+0.14), Witchmail +0.01 (+0.20), Return Fire +0.00 (+0.09)
- **Lady Geist**: Spellbreaker +0.21 (+0.39), Spirit Resilience +0.16 (+0.29), Witchmail +0.09 (+0.28)
- **Abrams**: Indomitable +0.18 (+0.31), Divine Barrier +0.07 (+0.20), Spirit Resilience +0.06 (+0.18)
- **Wraith**: Metal Skin +0.21 (+0.32), Indomitable +0.16 (+0.29), Plated Armor +0.14 (+0.26)
- **McGinnis**: Healbane +0.02 (+0.10), Spirit Resilience +0.00 (+0.13), Counterspell -0.02 (+0.05)
- **Paradox**: Metal Skin +0.18 (+0.29), Bullet Resilience +0.16 (+0.26), Plated Armor +0.13 (+0.26)
- **Dynamo**: Healbane +0.01 (+0.09), Counterspell -0.02 (+0.05), Reactive Barrier -0.03 (+0.02)
- **Kelvin**: Witchmail +0.01 (+0.21), Spirit Resilience -0.00 (+0.12), Healbane -0.01 (+0.07)
- **Haze**: Indomitable +0.17 (+0.30), Unstoppable +0.12 (+0.25), Plated Armor +0.06 (+0.19)
- **Holliday**: Debuff Reducer +0.07 (+0.15), Spellbreaker +0.06 (+0.24), Unstoppable +0.04 (+0.17)
- **Bebop**: Healbane +0.01 (+0.09), Counterspell -0.01 (+0.06), Reactive Barrier -0.02 (+0.02)
- **Calico**: Spellbreaker +0.02 (+0.20), Divine Barrier +0.01 (+0.14), Counterspell -0.00 (+0.07)
- **Grey Talon**: Debuff Reducer +0.03 (+0.11), Unstoppable +0.02 (+0.15), Spellbreaker +0.02 (+0.19)
- **Mo & Krill**: Spellbreaker +0.11 (+0.28), Witchmail +0.10 (+0.30), Unstoppable +0.09 (+0.22)
- **Shiv**: Return Fire -0.01 (+0.08), Healbane -0.01 (+0.07), Spirit Resilience -0.02 (+0.11)
- **Ivy**: Indomitable +0.07 (+0.20), Bullet Resilience +0.04 (+0.14), Metal Skin +0.02 (+0.13)
- **Warden**: Return Fire +0.03 (+0.11), Debuff Reducer +0.02 (+0.10), Counterspell +0.01 (+0.08)
- **Yamato**: Spellbreaker +0.08 (+0.25), Spirit Resilience +0.06 (+0.19), Witchmail +0.05 (+0.25)
- **Lash**: Spellbreaker +0.26 (+0.44), Spirit Resilience +0.23 (+0.36), Witchmail +0.21 (+0.41)
- **Viscous**: Divine Barrier +0.13 (+0.25), Return Fire +0.09 (+0.17), Counterspell +0.05 (+0.12)
- **Pocket**: Spirit Resilience +0.06 (+0.19), Witchmail +0.06 (+0.25), Dispel Magic +0.04 (+0.12)
- **Mirage**: Dispel Magic +0.16 (+0.24), Spellbreaker +0.06 (+0.23), Spirit Resilience +0.04 (+0.16)
- **Vyper**: Debuff Reducer +0.13 (+0.22), Spellbreaker +0.13 (+0.30), Unstoppable +0.11 (+0.24)
- **Sinclair**: Indomitable +0.14 (+0.27), Spellbreaker +0.08 (+0.26), Unstoppable +0.05 (+0.19)
- **Mina**: Return Fire +0.02 (+0.11), Witchmail -0.00 (+0.20), Counterspell -0.01 (+0.06)
- **Drifter**: Healbane -0.00 (+0.08), Counterspell -0.01 (+0.07), Return Fire -0.01 (+0.08)
- **Venator**: Bullet Resilience +0.26 (+0.36), Debuff Reducer +0.06 (+0.14), Plated Armor +0.05 (+0.18)
- **Victor**: Spirit Resilience +0.09 (+0.21), Spellbreaker +0.07 (+0.24), Dispel Magic -0.01 (+0.06)
- **Paige**: Healbane -0.00 (+0.08), Reactive Barrier -0.02 (+0.02), Counterspell -0.02 (+0.05)
- **The Doorman**: Indomitable +0.20 (+0.33), Witchmail +0.12 (+0.32), Spellbreaker +0.12 (+0.29)
- **Billy**: Spellbreaker +0.05 (+0.23), Healbane +0.05 (+0.13), Plated Armor +0.04 (+0.17)
- **Graves**: Reactive Barrier +0.16 (+0.20), Witchmail +0.15 (+0.35), Metal Skin +0.13 (+0.24)
- **Apollo**: Plated Armor +0.04 (+0.17), Spirit Resilience +0.03 (+0.15), Bullet Resilience +0.01 (+0.11)
- **Deadman Danny**: Witchmail +0.17 (+0.36), Spellbreaker +0.16 (+0.33), Spirit Resilience +0.14 (+0.27)
- **Rem**: Healbane -0.02 (+0.06), Counterspell -0.03 (+0.05), Reactive Barrier -0.03 (+0.02)
- **Silver**: Dispel Magic +0.10 (+0.18), Reactive Barrier +0.03 (+0.07), Metal Skin +0.02 (+0.13)
- **Celeste**: Spirit Resilience +0.16 (+0.29), Witchmail +0.14 (+0.34), Plated Armor +0.06 (+0.19)
- **Rat King**: Return Fire -0.00 (+0.08), Counterspell -0.01 (+0.06), Divine Barrier -0.01 (+0.12)
- **Solomon**: Reactive Barrier -0.03 (+0.02), Return Fire -0.03 (+0.05), Healbane -0.04 (+0.04)
- **Violet**: Unstoppable +0.05 (+0.18), Return Fire +0.05 (+0.14), Witchmail +0.04 (+0.23)
- **Nurse Harrow**: Healbane +0.02 (+0.10), Witchmail -0.02 (+0.17), Reactive Barrier -0.03 (+0.01)
- **Baba**: Counterspell -0.02 (+0.05), Reactive Barrier -0.02 (+0.02), Healbane -0.03 (+0.05)

## 27,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.147 | +0.046 | +0.130 | Lash +0.34, The Doorman +0.21, Celeste +0.18 | 8 heroes |
| Divine Barrier | 6,400 | +0.216 | +0.034 | +0.097 | Lash +0.15, Vindicta +0.13, The Doorman +0.11 | 1 heroes |
| Indomitable | 6,400 | +0.164 | +0.026 | +0.107 | Wraith +0.26, The Doorman +0.24, Haze +0.15 | 0 heroes |
| Dispel Magic | 3,200 | +0.080 | +0.025 | +0.062 | Nurse Harrow +0.15, Mirage +0.13, Abrams +0.11 | 7 heroes |
| Spellbreaker | 6,400 | +0.132 | +0.021 | +0.168 | Lash +0.30, Lady Geist +0.16, The Doorman +0.16 | 0 heroes |
| Witchmail | 6,400 | +0.112 | +0.017 | +0.176 | Celeste +0.19, Lash +0.19, Graves +0.15 | 0 heroes |
| Reactive Barrier | 1,600 | +0.023 | +0.014 | +0.025 | Graves +0.09, Deadman Danny +0.09, Abrams +0.08 | 5 heroes |
| Bullet Resilience | 3,200 | +0.017 | +0.005 | +0.076 | Venator +0.20, Paradox +0.17, Vindicta +0.14 | 1 heroes |
| Plated Armor | 6,400 | +0.033 | +0.005 | +0.101 | Paradox +0.15, Deadman Danny +0.12, Vindicta +0.11 | 0 heroes |
| Debuff Reducer | 1,600 | +0.006 | +0.004 | +0.063 | Rem +0.12, Vyper +0.09, Mo & Krill +0.08 | 0 heroes |
| Healbane | 1,600 | -0.001 | -0.001 | +0.059 | Lady Geist +0.08, Mo & Krill +0.08, Yamato +0.06 | 21 heroes |
| Unstoppable | 6,400 | -0.013 | -0.002 | +0.111 | Mo & Krill +0.13, Abrams +0.11, Rem +0.11 | 0 heroes |
| Counterspell | 3,200 | -0.031 | -0.010 | +0.042 | Lash +0.05, The Doorman +0.05, Vindicta +0.04 | 2 heroes |
| Metal Skin | 3,200 | -0.090 | -0.028 | +0.083 | Paradox +0.22, Wraith +0.19, Graves +0.16 | 0 heroes |
| Return Fire | 1,600 | -0.092 | -0.058 | +0.063 | Vindicta +0.10, Paradox +0.07, The Doorman +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Healbane +0.05 (+0.11), Unstoppable +0.03 (+0.14), Dispel Magic +0.03 (+0.10)
- **Seven**: Witchmail -0.00 (+0.17), Counterspell -0.01 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Vindicta**: Bullet Resilience +0.14 (+0.21), Divine Barrier +0.13 (+0.23), Plated Armor +0.11 (+0.21)
- **Lady Geist**: Spellbreaker +0.16 (+0.33), Spirit Resilience +0.12 (+0.25), Healbane +0.08 (+0.14)
- **Abrams**: Indomitable +0.12 (+0.22), Unstoppable +0.11 (+0.22), Dispel Magic +0.11 (+0.17)
- **Wraith**: Indomitable +0.26 (+0.37), Metal Skin +0.19 (+0.28), Spellbreaker +0.16 (+0.33)
- **McGinnis**: Spirit Resilience +0.06 (+0.19), Healbane +0.01 (+0.07), Dispel Magic -0.00 (+0.06)
- **Paradox**: Metal Skin +0.22 (+0.30), Bullet Resilience +0.17 (+0.25), Plated Armor +0.15 (+0.25)
- **Dynamo**: Healbane +0.01 (+0.07), Counterspell -0.01 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Kelvin**: Healbane +0.00 (+0.06), Counterspell -0.01 (+0.03), Dispel Magic -0.01 (+0.05)
- **Haze**: Indomitable +0.15 (+0.26), Unstoppable +0.11 (+0.22), Plated Armor +0.08 (+0.18)
- **Holliday**: Debuff Reducer +0.08 (+0.14), Unstoppable +0.06 (+0.17), Spellbreaker +0.05 (+0.21)
- **Bebop**: Healbane -0.00 (+0.06), Counterspell -0.02 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Calico**: Divine Barrier +0.02 (+0.12), Counterspell +0.00 (+0.04), Spirit Resilience -0.01 (+0.12)
- **Grey Talon**: Debuff Reducer +0.07 (+0.13), Unstoppable +0.06 (+0.17), Reactive Barrier +0.04 (+0.07)
- **Mo & Krill**: Spellbreaker +0.15 (+0.32), Unstoppable +0.13 (+0.24), Spirit Resilience +0.09 (+0.22)
- **Shiv**: Bullet Resilience +0.04 (+0.11), Divine Barrier +0.02 (+0.12), Plated Armor +0.02 (+0.12)
- **Ivy**: Indomitable +0.08 (+0.19), Metal Skin +0.03 (+0.12), Unstoppable +0.03 (+0.14)
- **Warden**: Debuff Reducer +0.01 (+0.07), Return Fire +0.00 (+0.06), Counterspell -0.01 (+0.03)
- **Yamato**: Spellbreaker +0.11 (+0.28), Witchmail +0.10 (+0.28), Spirit Resilience +0.08 (+0.21)
- **Lash**: Spirit Resilience +0.34 (+0.47), Spellbreaker +0.30 (+0.47), Witchmail +0.19 (+0.36)
- **Viscous**: Divine Barrier +0.02 (+0.12), Return Fire +0.01 (+0.08), Healbane +0.01 (+0.06)
- **Pocket**: Spirit Resilience +0.15 (+0.28), Witchmail +0.06 (+0.24), Spellbreaker +0.04 (+0.21)
- **Mirage**: Dispel Magic +0.13 (+0.20), Metal Skin +0.06 (+0.14), Spirit Resilience +0.05 (+0.18)
- **Vyper**: Spellbreaker +0.10 (+0.27), Debuff Reducer +0.09 (+0.15), Unstoppable +0.07 (+0.18)
- **Sinclair**: Indomitable +0.11 (+0.21), Unstoppable +0.01 (+0.12), Debuff Reducer +0.01 (+0.07)
- **Mina**: Witchmail +0.03 (+0.21), Plated Armor +0.02 (+0.12), Healbane +0.01 (+0.07)
- **Drifter**: Counterspell +0.01 (+0.05), Return Fire +0.00 (+0.07), Dispel Magic -0.00 (+0.06)
- **Venator**: Bullet Resilience +0.20 (+0.28), Debuff Reducer +0.07 (+0.14), Return Fire +0.05 (+0.11)
- **Victor**: Spirit Resilience +0.06 (+0.19), Spellbreaker +0.05 (+0.22), Healbane +0.00 (+0.06)
- **Paige**: Counterspell +0.00 (+0.04), Healbane -0.01 (+0.04), Reactive Barrier -0.02 (+0.01)
- **The Doorman**: Indomitable +0.24 (+0.35), Spirit Resilience +0.21 (+0.34), Spellbreaker +0.16 (+0.33)
- **Billy**: Healbane +0.01 (+0.07), Counterspell -0.01 (+0.04), Reactive Barrier -0.01 (+0.01)
- **Graves**: Metal Skin +0.16 (+0.24), Witchmail +0.15 (+0.33), Spirit Resilience +0.15 (+0.28)
- **Apollo**: Spirit Resilience +0.03 (+0.16), Dispel Magic +0.02 (+0.08), Counterspell -0.00 (+0.04)
- **Deadman Danny**: Plated Armor +0.12 (+0.22), Spirit Resilience +0.10 (+0.23), Witchmail +0.10 (+0.28)
- **Rem**: Debuff Reducer +0.12 (+0.18), Unstoppable +0.11 (+0.22), Spellbreaker +0.03 (+0.20)
- **Silver**: Dispel Magic +0.06 (+0.12), Metal Skin +0.03 (+0.12), Reactive Barrier +0.02 (+0.05)
- **Celeste**: Witchmail +0.19 (+0.37), Spirit Resilience +0.18 (+0.31), Spellbreaker +0.10 (+0.26)
- **Rat King**: Counterspell +0.01 (+0.05), Bullet Resilience +0.01 (+0.08), Return Fire +0.00 (+0.07)
- **Solomon**: Reactive Barrier -0.02 (+0.01), Healbane -0.02 (+0.04), Counterspell -0.02 (+0.02)
- **Violet**: Indomitable +0.08 (+0.19), Witchmail +0.07 (+0.25), Unstoppable +0.06 (+0.17)
- **Nurse Harrow**: Dispel Magic +0.15 (+0.21), Healbane +0.02 (+0.08), Spirit Resilience +0.01 (+0.14)
- **Baba**: Healbane +0.01 (+0.07), Counterspell +0.00 (+0.04), Reactive Barrier +0.00 (+0.03)

## 37,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.144 | +0.045 | +0.142 | Deadman Danny +0.25, Nurse Harrow +0.22, The Doorman +0.19 | 10 heroes |
| Dispel Magic | 3,200 | +0.084 | +0.026 | +0.061 | Nurse Harrow +0.37, Mirage +0.32, Paradox +0.10 | 10 heroes |
| Indomitable | 6,400 | +0.162 | +0.025 | +0.106 | Wraith +0.31, Haze +0.20, The Doorman +0.18 | 0 heroes |
| Spellbreaker | 6,400 | +0.146 | +0.023 | +0.174 | Grey Talon +0.22, Wraith +0.20, Deadman Danny +0.19 | 0 heroes |
| Divine Barrier | 6,400 | +0.122 | +0.019 | +0.085 | Nurse Harrow +0.11, Graves +0.10, The Doorman +0.10 | 2 heroes |
| Witchmail | 6,400 | +0.103 | +0.016 | +0.179 | Mina +0.17, Deadman Danny +0.16, Nurse Harrow +0.16 | 0 heroes |
| Debuff Reducer | 1,600 | +0.010 | +0.006 | +0.068 | Grey Talon +0.20, Holliday +0.14, Rem +0.11 | 0 heroes |
| Plated Armor | 6,400 | +0.032 | +0.005 | +0.095 | Haze +0.10, Wraith +0.09, Vindicta +0.09 | 0 heroes |
| Bullet Resilience | 3,200 | +0.012 | +0.004 | +0.064 | Venator +0.17, Vindicta +0.09, Shiv +0.07 | 1 heroes |
| Healbane | 1,600 | -0.001 | -0.001 | +0.063 | Lady Geist +0.08, Mo & Krill +0.07, Infernus +0.06 | 22 heroes |
| Reactive Barrier | 1,600 | -0.003 | -0.002 | +0.022 | Grey Talon +0.11, Deadman Danny +0.08, Shiv +0.06 | 2 heroes |
| Unstoppable | 6,400 | -0.013 | -0.002 | +0.106 | Grey Talon +0.18, Haze +0.17, Holliday +0.13 | 2 heroes |
| Counterspell | 3,200 | -0.036 | -0.011 | +0.034 | Nurse Harrow +0.05, Paradox +0.04, Calico +0.03 | 2 heroes |
| Metal Skin | 3,200 | -0.083 | -0.026 | +0.093 | Wraith +0.19, Lash +0.17, Graves +0.14 | 0 heroes |
| Return Fire | 1,600 | -0.086 | -0.054 | +0.056 | Paradox +0.07, Vindicta +0.06, Haze +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.09 (+0.26), Unstoppable +0.08 (+0.18), Healbane +0.06 (+0.13)
- **Seven**: Witchmail +0.01 (+0.19), Healbane -0.00 (+0.06), Counterspell -0.01 (+0.02)
- **Vindicta**: Plated Armor +0.09 (+0.19), Bullet Resilience +0.09 (+0.15), Divine Barrier +0.07 (+0.15)
- **Lady Geist**: Spellbreaker +0.14 (+0.32), Spirit Resilience +0.12 (+0.26), Healbane +0.08 (+0.15)
- **Abrams**: Indomitable +0.07 (+0.18), Unstoppable +0.05 (+0.16), Dispel Magic +0.04 (+0.10)
- **Wraith**: Indomitable +0.31 (+0.41), Spellbreaker +0.20 (+0.37), Metal Skin +0.19 (+0.28)
- **McGinnis**: Spirit Resilience +0.09 (+0.24), Dispel Magic +0.03 (+0.09), Witchmail +0.02 (+0.20)
- **Paradox**: Indomitable +0.10 (+0.21), Dispel Magic +0.10 (+0.16), Metal Skin +0.08 (+0.17)
- **Dynamo**: Healbane -0.01 (+0.05), Counterspell -0.01 (+0.02), Reactive Barrier -0.02 (+0.00)
- **Kelvin**: Healbane +0.02 (+0.09), Spirit Resilience +0.01 (+0.15), Counterspell +0.00 (+0.03)
- **Haze**: Indomitable +0.20 (+0.31), Unstoppable +0.17 (+0.27), Plated Armor +0.10 (+0.19)
- **Holliday**: Debuff Reducer +0.14 (+0.21), Spellbreaker +0.14 (+0.31), Unstoppable +0.13 (+0.24)
- **Bebop**: Healbane +0.02 (+0.08), Counterspell -0.02 (+0.02), Reactive Barrier -0.03 (-0.00)
- **Calico**: Counterspell +0.03 (+0.06), Healbane +0.02 (+0.08), Spellbreaker +0.01 (+0.18)
- **Grey Talon**: Spellbreaker +0.22 (+0.40), Debuff Reducer +0.20 (+0.27), Unstoppable +0.18 (+0.28)
- **Mo & Krill**: Spellbreaker +0.13 (+0.31), Unstoppable +0.11 (+0.22), Spirit Resilience +0.08 (+0.23)
- **Shiv**: Bullet Resilience +0.07 (+0.13), Reactive Barrier +0.06 (+0.08), Plated Armor +0.05 (+0.14)
- **Ivy**: Metal Skin +0.02 (+0.11), Bullet Resilience +0.02 (+0.08), Reactive Barrier +0.00 (+0.02)
- **Warden**: Metal Skin +0.04 (+0.14), Dispel Magic +0.02 (+0.09), Return Fire +0.01 (+0.06)
- **Yamato**: Spellbreaker +0.08 (+0.25), Spirit Resilience +0.07 (+0.22), Debuff Reducer +0.07 (+0.14)
- **Lash**: Metal Skin +0.17 (+0.26), Spirit Resilience +0.09 (+0.24), Divine Barrier +0.06 (+0.15)
- **Viscous**: Spirit Resilience +0.07 (+0.21), Divine Barrier +0.05 (+0.13), Spellbreaker +0.02 (+0.20)
- **Pocket**: Spirit Resilience +0.11 (+0.25), Witchmail +0.04 (+0.21), Spellbreaker +0.00 (+0.18)
- **Mirage**: Dispel Magic +0.32 (+0.38), Metal Skin +0.05 (+0.14), Spellbreaker +0.05 (+0.22)
- **Vyper**: Spellbreaker +0.08 (+0.25), Unstoppable +0.07 (+0.18), Plated Armor +0.05 (+0.14)
- **Sinclair**: Indomitable +0.05 (+0.16), Debuff Reducer -0.01 (+0.06), Reactive Barrier -0.02 (+0.00)
- **Mina**: Spellbreaker +0.18 (+0.35), Witchmail +0.17 (+0.35), Spirit Resilience +0.17 (+0.31)
- **Drifter**: Return Fire +0.00 (+0.06), Counterspell +0.00 (+0.03), Bullet Resilience -0.01 (+0.06)
- **Venator**: Bullet Resilience +0.17 (+0.23), Plated Armor +0.04 (+0.14), Return Fire +0.03 (+0.08)
- **Victor**: Spellbreaker +0.04 (+0.21), Spirit Resilience +0.03 (+0.17), Healbane +0.01 (+0.07)
- **Paige**: Counterspell +0.00 (+0.04), Reactive Barrier -0.01 (+0.01), Divine Barrier -0.01 (+0.08)
- **The Doorman**: Spirit Resilience +0.19 (+0.33), Indomitable +0.18 (+0.28), Spellbreaker +0.12 (+0.29)
- **Billy**: Reactive Barrier +0.00 (+0.02), Healbane -0.00 (+0.06), Counterspell -0.02 (+0.02)
- **Graves**: Witchmail +0.16 (+0.34), Spirit Resilience +0.16 (+0.30), Metal Skin +0.14 (+0.24)
- **Apollo**: Counterspell -0.00 (+0.03), Healbane -0.01 (+0.05), Reactive Barrier -0.01 (+0.01)
- **Deadman Danny**: Spirit Resilience +0.25 (+0.39), Spellbreaker +0.19 (+0.36), Witchmail +0.16 (+0.34)
- **Rem**: Unstoppable +0.11 (+0.22), Debuff Reducer +0.11 (+0.18), Spellbreaker +0.03 (+0.20)
- **Silver**: Dispel Magic +0.03 (+0.09), Bullet Resilience +0.01 (+0.08), Reactive Barrier +0.01 (+0.03)
- **Celeste**: Witchmail +0.12 (+0.30), Spirit Resilience +0.08 (+0.22), Metal Skin +0.06 (+0.15)
- **Rat King**: Counterspell -0.00 (+0.03), Healbane -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)
- **Solomon**: Reactive Barrier +0.03 (+0.05), Counterspell -0.00 (+0.03), Return Fire -0.01 (+0.05)
- **Violet**: Indomitable +0.11 (+0.22), Unstoppable +0.08 (+0.19), Witchmail +0.05 (+0.23)
- **Nurse Harrow**: Dispel Magic +0.37 (+0.43), Spirit Resilience +0.22 (+0.36), Witchmail +0.16 (+0.34)
- **Baba**: Counterspell -0.01 (+0.03), Healbane -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)

## 50,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.139 | +0.044 | +0.138 | The Doorman +0.30, Lash +0.27, Deadman Danny +0.22 | 17 heroes |
| Indomitable | 6,400 | +0.172 | +0.027 | +0.114 | The Doorman +0.29, Wraith +0.28, Haze +0.25 | 4 heroes |
| Spellbreaker | 6,400 | +0.167 | +0.026 | +0.189 | Grey Talon +0.20, The Doorman +0.18, Lash +0.18 | 1 heroes |
| Dispel Magic | 3,200 | +0.082 | +0.026 | +0.054 | Mirage +0.29, Lash +0.19, The Doorman +0.18 | 10 heroes |
| Divine Barrier | 6,400 | +0.149 | +0.023 | +0.075 | The Doorman +0.15, Viscous +0.13, Lash +0.12 | 2 heroes |
| Witchmail | 6,400 | +0.102 | +0.016 | +0.170 | The Doorman +0.24, Paradox +0.20, Lash +0.15 | 1 heroes |
| Debuff Reducer | 1,600 | +0.013 | +0.008 | +0.090 | Rem +0.17, Grey Talon +0.16, Paige +0.15 | 0 heroes |
| Plated Armor | 6,400 | +0.034 | +0.005 | +0.110 | Haze +0.23, Vindicta +0.09, Wraith +0.08 | 3 heroes |
| Bullet Resilience | 3,200 | +0.008 | +0.002 | +0.064 | Haze +0.20, Venator +0.13, Vindicta +0.12 | 1 heroes |
| Healbane | 1,600 | +0.002 | +0.001 | +0.069 | Yamato +0.11, Lady Geist +0.08, Victor +0.07 | 18 heroes |
| Unstoppable | 6,400 | +0.001 | +0.000 | +0.141 | Paige +0.32, Haze +0.20, Grey Talon +0.19 | 6 heroes |
| Reactive Barrier | 1,600 | -0.016 | -0.010 | +0.014 | Deadman Danny +0.07, Silver +0.06, Shiv +0.05 | 1 heroes |
| Counterspell | 3,200 | -0.042 | -0.013 | +0.028 | Haze +0.07, The Doorman +0.05, Vindicta +0.03 | 1 heroes |
| Metal Skin | 3,200 | -0.084 | -0.026 | +0.094 | Drifter +0.20, Wraith +0.19, Haze +0.15 | 0 heroes |
| Return Fire | 1,600 | -0.084 | -0.052 | +0.047 | Haze +0.13, Wraith +0.09, Vindicta +0.09 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Unstoppable +0.18 (+0.32), Spellbreaker +0.16 (+0.35), Dispel Magic +0.09 (+0.14)
- **Seven**: Witchmail +0.09 (+0.26), Healbane +0.04 (+0.10), Metal Skin +0.02 (+0.11)
- **Vindicta**: Bullet Resilience +0.12 (+0.18), Return Fire +0.09 (+0.13), Plated Armor +0.09 (+0.20)
- **Lady Geist**: Spellbreaker +0.09 (+0.27), Spirit Resilience +0.08 (+0.22), Healbane +0.08 (+0.15)
- **Abrams**: Spirit Resilience +0.05 (+0.19), Reactive Barrier +0.03 (+0.04), Unstoppable +0.02 (+0.17)
- **Wraith**: Indomitable +0.28 (+0.39), Metal Skin +0.19 (+0.28), Spellbreaker +0.17 (+0.36)
- **McGinnis**: Spirit Resilience +0.05 (+0.19), Healbane -0.00 (+0.07), Dispel Magic -0.00 (+0.05)
- **Paradox**: Witchmail +0.20 (+0.37), Unstoppable +0.18 (+0.32), Indomitable +0.15 (+0.26)
- **Dynamo**: Counterspell +0.00 (+0.03), Reactive Barrier -0.01 (-0.00), Healbane -0.02 (+0.04)
- **Kelvin**: Spirit Resilience +0.08 (+0.22), Witchmail +0.02 (+0.19), Spellbreaker -0.00 (+0.19)
- **Haze**: Indomitable +0.25 (+0.36), Plated Armor +0.23 (+0.34), Bullet Resilience +0.20 (+0.27)
- **Holliday**: Spellbreaker +0.14 (+0.32), Debuff Reducer +0.09 (+0.18), Unstoppable +0.06 (+0.20)
- **Bebop**: Debuff Reducer +0.09 (+0.18), Unstoppable +0.05 (+0.20), Healbane +0.02 (+0.09)
- **Calico**: Spirit Resilience +0.01 (+0.14), Divine Barrier +0.00 (+0.08), Reactive Barrier -0.01 (+0.00)
- **Grey Talon**: Spellbreaker +0.20 (+0.39), Unstoppable +0.19 (+0.33), Spirit Resilience +0.16 (+0.30)
- **Mo & Krill**: Debuff Reducer +0.10 (+0.19), Unstoppable +0.10 (+0.24), Spellbreaker +0.09 (+0.28)
- **Shiv**: Bullet Resilience +0.07 (+0.13), Reactive Barrier +0.05 (+0.07), Metal Skin +0.03 (+0.13)
- **Ivy**: Indomitable +0.08 (+0.20), Unstoppable +0.04 (+0.19), Reactive Barrier +0.02 (+0.03)
- **Warden**: Debuff Reducer +0.14 (+0.23), Spellbreaker +0.13 (+0.32), Spirit Resilience +0.04 (+0.18)
- **Yamato**: Healbane +0.11 (+0.17), Spirit Resilience +0.10 (+0.24), Spellbreaker +0.09 (+0.28)
- **Lash**: Spirit Resilience +0.27 (+0.41), Dispel Magic +0.19 (+0.25), Spellbreaker +0.18 (+0.37)
- **Viscous**: Spirit Resilience +0.16 (+0.30), Divine Barrier +0.13 (+0.21), Witchmail +0.07 (+0.24)
- **Pocket**: Return Fire -0.01 (+0.04), Counterspell -0.01 (+0.02), Spirit Resilience -0.01 (+0.13)
- **Mirage**: Dispel Magic +0.29 (+0.35), Unstoppable +0.16 (+0.30), Spellbreaker +0.08 (+0.27)
- **Vyper**: Debuff Reducer +0.10 (+0.19), Spellbreaker +0.06 (+0.25), Unstoppable +0.04 (+0.18)
- **Sinclair**: Indomitable +0.11 (+0.22), Debuff Reducer +0.00 (+0.09), Return Fire -0.00 (+0.04)
- **Mina**: Divine Barrier +0.02 (+0.09), Counterspell +0.01 (+0.04), Spirit Resilience -0.00 (+0.13)
- **Drifter**: Metal Skin +0.20 (+0.29), Bullet Resilience +0.06 (+0.13), Healbane +0.04 (+0.11)
- **Venator**: Bullet Resilience +0.13 (+0.19), Plated Armor +0.06 (+0.17), Return Fire -0.00 (+0.05)
- **Victor**: Healbane +0.07 (+0.14), Spellbreaker +0.01 (+0.20), Spirit Resilience +0.01 (+0.15)
- **Paige**: Unstoppable +0.32 (+0.46), Debuff Reducer +0.15 (+0.24), Spellbreaker +0.07 (+0.26)
- **The Doorman**: Spirit Resilience +0.30 (+0.44), Indomitable +0.29 (+0.40), Witchmail +0.24 (+0.41)
- **Billy**: Reactive Barrier +0.02 (+0.03), Healbane -0.01 (+0.06), Counterspell -0.01 (+0.02)
- **Graves**: Healbane +0.01 (+0.08), Witchmail +0.01 (+0.18), Metal Skin +0.00 (+0.10)
- **Apollo**: Spirit Resilience +0.10 (+0.24), Spellbreaker +0.08 (+0.27), Witchmail +0.02 (+0.19)
- **Deadman Danny**: Spirit Resilience +0.22 (+0.35), Spellbreaker +0.10 (+0.29), Witchmail +0.09 (+0.26)
- **Rem**: Debuff Reducer +0.17 (+0.26), Unstoppable +0.11 (+0.25), Spellbreaker +0.11 (+0.30)
- **Silver**: Reactive Barrier +0.06 (+0.07), Dispel Magic +0.06 (+0.11), Divine Barrier +0.02 (+0.10)
- **Celeste**: Witchmail +0.11 (+0.28), Spirit Resilience +0.03 (+0.17), Metal Skin +0.02 (+0.12)
- **Rat King**: Return Fire +0.01 (+0.06), Healbane -0.01 (+0.06), Counterspell -0.01 (+0.02)
- **Solomon**: Counterspell +0.02 (+0.05), Reactive Barrier +0.02 (+0.03), Return Fire -0.00 (+0.04)
- **Violet**: Witchmail +0.08 (+0.25), Spirit Resilience +0.08 (+0.22), Indomitable +0.07 (+0.19)
- **Nurse Harrow**: Dispel Magic +0.12 (+0.18), Spirit Resilience +0.10 (+0.24), Divine Barrier +0.07 (+0.14)
- **Baba**: Reactive Barrier -0.00 (+0.01), Counterspell -0.01 (+0.02), Divine Barrier -0.04 (+0.03)
