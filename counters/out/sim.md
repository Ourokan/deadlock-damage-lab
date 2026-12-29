# Counter items in the sim (phantom and up)

Built 2026-12-29T22:44:56Z by `counters/scripts/export_sim.py`. Each hero's most popular real build gets the item added on top and is scored with the overall test (net damage dealt before dying against every hero's typical real build at that net worth; sustain, movement, mechanics and counterplay on). Gain = overall score change, weighted by how often each hero reaches that net worth; the overall score also multiplies in the item's real per-hero win edge (overall_search win_value), so items real buyers lose with score low on Gain even when the sim likes them. *Sim mean* = the same without the win edge (mean of vs over enemies). *Vs enemy* = the change in that one matchup's damage before dying, as a share of the popular build's mean over all matchups (so its enemy-weighted mean is the gain); *lift* = vs enemy minus the item's mean over all enemies.

## 18,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.157 | +0.049 | +0.130 | Lady Geist +0.17, Deadman Danny +0.16, Celeste +0.15 | 0 heroes |
| Divine Barrier | 6,400 | +0.238 | +0.038 | +0.129 | Paradox +0.14, The Doorman +0.11, Abrams +0.11 | 0 heroes |
| Dispel Magic | 3,200 | +0.091 | +0.029 | +0.086 | Mirage +0.23, Silver +0.12, Paradox +0.11 | 5 heroes |
| Reactive Barrier | 1,600 | +0.045 | +0.028 | +0.050 | Deadman Danny +0.13, Graves +0.11, Grey Talon +0.08 | 2 heroes |
| Indomitable | 6,400 | +0.173 | +0.027 | +0.134 | Wraith +0.22, Abrams +0.21, The Doorman +0.21 | 0 heroes |
| Debuff Reducer | 1,600 | +0.030 | +0.019 | +0.083 | Vyper +0.16, Grey Talon +0.09, Holliday +0.09 | 0 heroes |
| Witchmail | 6,400 | +0.096 | +0.015 | +0.199 | The Doorman +0.15, Graves +0.14, Mo & Krill +0.14 | 0 heroes |
| Spellbreaker | 6,400 | +0.092 | +0.015 | +0.176 | Lady Geist +0.23, Wraith +0.20, Apollo +0.17 | 0 heroes |
| Healbane | 1,600 | +0.023 | +0.014 | +0.097 | Lash +0.09, Graves +0.08, Yamato +0.08 | 16 heroes |
| Bullet Resilience | 3,200 | +0.044 | +0.014 | +0.109 | Venator +0.19, Paradox +0.19, Pocket +0.06 | 1 heroes |
| Plated Armor | 6,400 | +0.021 | +0.003 | +0.133 | Paradox +0.16, Deadman Danny +0.16, Wraith +0.13 | 0 heroes |
| Unstoppable | 6,400 | +0.012 | +0.002 | +0.134 | Vyper +0.15, Haze +0.13, Paradox +0.11 | 0 heroes |
| Counterspell | 3,200 | -0.016 | -0.005 | +0.076 | Graves +0.08, Billy +0.07, Vyper +0.05 | 1 heroes |
| Metal Skin | 3,200 | -0.069 | -0.021 | +0.114 | Wraith +0.29, Paradox +0.22, Graves +0.11 | 0 heroes |
| Return Fire | 1,600 | -0.081 | -0.050 | +0.093 | Wraith +0.15, Paradox +0.11, Graves +0.09 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.06 (+0.15), Unstoppable +0.06 (+0.19), Spellbreaker +0.05 (+0.22)
- **Seven**: Reactive Barrier -0.02 (+0.03), Counterspell -0.02 (+0.05), Healbane -0.04 (+0.06)
- **Vindicta**: Divine Barrier +0.03 (+0.15), Witchmail +0.02 (+0.22), Return Fire +0.02 (+0.11)
- **Lady Geist**: Spellbreaker +0.23 (+0.40), Spirit Resilience +0.17 (+0.30), Witchmail +0.09 (+0.29)
- **Abrams**: Indomitable +0.21 (+0.35), Divine Barrier +0.11 (+0.24), Spirit Resilience +0.09 (+0.22)
- **Wraith**: Metal Skin +0.29 (+0.41), Indomitable +0.22 (+0.35), Spellbreaker +0.20 (+0.38)
- **McGinnis**: Healbane -0.01 (+0.09), Counterspell -0.03 (+0.05), Spirit Resilience -0.03 (+0.10)
- **Paradox**: Metal Skin +0.22 (+0.34), Bullet Resilience +0.19 (+0.29), Indomitable +0.17 (+0.30)
- **Dynamo**: Healbane +0.02 (+0.12), Counterspell -0.03 (+0.05), Reactive Barrier -0.03 (+0.02)
- **Kelvin**: Healbane -0.01 (+0.09), Counterspell -0.01 (+0.06), Reactive Barrier -0.02 (+0.03)
- **Haze**: Indomitable +0.16 (+0.30), Unstoppable +0.13 (+0.26), Plated Armor +0.07 (+0.20)
- **Holliday**: Spellbreaker +0.10 (+0.27), Debuff Reducer +0.09 (+0.17), Unstoppable +0.07 (+0.20)
- **Bebop**: Counterspell +0.02 (+0.09), Healbane +0.01 (+0.11), Divine Barrier -0.01 (+0.12)
- **Calico**: Spellbreaker +0.04 (+0.21), Divine Barrier +0.03 (+0.16), Dispel Magic +0.02 (+0.11)
- **Grey Talon**: Unstoppable +0.11 (+0.25), Spellbreaker +0.11 (+0.29), Debuff Reducer +0.09 (+0.18)
- **Mo & Krill**: Spellbreaker +0.15 (+0.33), Witchmail +0.14 (+0.34), Unstoppable +0.11 (+0.25)
- **Shiv**: Return Fire -0.02 (+0.07), Healbane -0.02 (+0.07), Spirit Resilience -0.03 (+0.10)
- **Ivy**: Indomitable +0.05 (+0.19), Bullet Resilience +0.04 (+0.14), Metal Skin +0.03 (+0.14)
- **Warden**: Return Fire +0.02 (+0.12), Debuff Reducer +0.02 (+0.11), Counterspell +0.01 (+0.09)
- **Yamato**: Healbane +0.08 (+0.17), Spellbreaker +0.07 (+0.25), Debuff Reducer +0.06 (+0.14)
- **Lash**: Spellbreaker +0.13 (+0.30), Spirit Resilience +0.12 (+0.25), Witchmail +0.11 (+0.30)
- **Viscous**: Divine Barrier +0.05 (+0.18), Return Fire +0.01 (+0.10), Bullet Resilience -0.00 (+0.11)
- **Pocket**: Witchmail +0.10 (+0.30), Spirit Resilience +0.09 (+0.22), Spellbreaker +0.07 (+0.24)
- **Mirage**: Dispel Magic +0.23 (+0.32), Spellbreaker +0.13 (+0.30), Spirit Resilience +0.12 (+0.25)
- **Vyper**: Debuff Reducer +0.16 (+0.24), Unstoppable +0.15 (+0.28), Spellbreaker +0.15 (+0.32)
- **Sinclair**: Spellbreaker +0.10 (+0.28), Indomitable +0.10 (+0.23), Unstoppable +0.07 (+0.20)
- **Mina**: Witchmail +0.02 (+0.22), Return Fire +0.01 (+0.11), Divine Barrier +0.01 (+0.14)
- **Drifter**: Counterspell -0.01 (+0.07), Reactive Barrier -0.01 (+0.04), Healbane -0.01 (+0.09)
- **Venator**: Bullet Resilience +0.19 (+0.30), Debuff Reducer -0.03 (+0.05), Plated Armor -0.04 (+0.09)
- **Victor**: Spirit Resilience +0.10 (+0.23), Spellbreaker +0.08 (+0.26), Healbane -0.01 (+0.09)
- **Paige**: Counterspell -0.02 (+0.06), Reactive Barrier -0.02 (+0.03), Return Fire -0.03 (+0.07)
- **The Doorman**: Indomitable +0.21 (+0.35), Witchmail +0.15 (+0.35), Spirit Resilience +0.14 (+0.27)
- **Billy**: Spirit Resilience +0.08 (+0.21), Spellbreaker +0.08 (+0.25), Counterspell +0.07 (+0.15)
- **Graves**: Witchmail +0.14 (+0.34), Metal Skin +0.11 (+0.23), Spirit Resilience +0.11 (+0.24)
- **Apollo**: Spellbreaker +0.17 (+0.35), Spirit Resilience +0.02 (+0.15), Reactive Barrier -0.04 (+0.01)
- **Deadman Danny**: Indomitable +0.17 (+0.30), Plated Armor +0.16 (+0.30), Spirit Resilience +0.16 (+0.29)
- **Rem**: Counterspell -0.02 (+0.06), Debuff Reducer -0.02 (+0.07), Indomitable -0.02 (+0.11)
- **Silver**: Dispel Magic +0.12 (+0.20), Metal Skin +0.06 (+0.18), Reactive Barrier +0.04 (+0.09)
- **Celeste**: Spirit Resilience +0.15 (+0.28), Witchmail +0.12 (+0.32), Plated Armor +0.06 (+0.19)
- **Rat King**: Counterspell +0.01 (+0.08), Return Fire -0.01 (+0.08), Divine Barrier -0.01 (+0.12)
- **Solomon**: Healbane -0.01 (+0.09), Reactive Barrier -0.02 (+0.03), Counterspell -0.03 (+0.05)
- **Violet**: Return Fire +0.03 (+0.12), Witchmail +0.01 (+0.21), Divine Barrier +0.01 (+0.14)
- **Nurse Harrow**: Healbane +0.03 (+0.12), Counterspell -0.03 (+0.05), Reactive Barrier -0.04 (+0.01)
- **Baba**: Unstoppable -0.00 (+0.13), Reactive Barrier -0.01 (+0.04), Counterspell -0.01 (+0.06)

## 27,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.143 | +0.045 | +0.118 | Pocket +0.20, Celeste +0.18, The Doorman +0.17 | 6 heroes |
| Divine Barrier | 6,400 | +0.200 | +0.032 | +0.090 | Paradox +0.10, The Doorman +0.10, Graves +0.09 | 0 heroes |
| Indomitable | 6,400 | +0.160 | +0.025 | +0.098 | Wraith +0.27, Abrams +0.19, The Doorman +0.18 | 0 heroes |
| Dispel Magic | 3,200 | +0.077 | +0.024 | +0.060 | Mirage +0.22, Abrams +0.15, Graves +0.07 | 9 heroes |
| Spellbreaker | 6,400 | +0.132 | +0.021 | +0.160 | Lady Geist +0.21, Wraith +0.18, Mo & Krill +0.15 | 0 heroes |
| Witchmail | 6,400 | +0.111 | +0.017 | +0.175 | Celeste +0.21, Graves +0.15, The Doorman +0.13 | 0 heroes |
| Reactive Barrier | 1,600 | +0.022 | +0.014 | +0.024 | Abrams +0.10, Graves +0.10, Deadman Danny +0.07 | 4 heroes |
| Debuff Reducer | 1,600 | +0.007 | +0.005 | +0.063 | Holliday +0.16, Rem +0.15, Vyper +0.11 | 0 heroes |
| Bullet Resilience | 3,200 | +0.014 | +0.004 | +0.068 | Venator +0.19, Paradox +0.14, Haze +0.06 | 1 heroes |
| Plated Armor | 6,400 | +0.027 | +0.004 | +0.093 | Wraith +0.13, Paradox +0.12, Graves +0.10 | 0 heroes |
| Healbane | 1,600 | +0.002 | +0.001 | +0.065 | Lady Geist +0.08, Yamato +0.07, Mo & Krill +0.06 | 20 heroes |
| Unstoppable | 6,400 | -0.015 | -0.002 | +0.108 | Abrams +0.16, Rem +0.15, Holliday +0.14 | 0 heroes |
| Counterspell | 3,200 | -0.035 | -0.011 | +0.037 | Abrams +0.03, Vyper +0.02, Vindicta +0.02 | 1 heroes |
| Metal Skin | 3,200 | -0.089 | -0.028 | +0.086 | Wraith +0.25, Paradox +0.20, Graves +0.15 | 0 heroes |
| Return Fire | 1,600 | -0.096 | -0.060 | +0.059 | Wraith +0.11, Viscous +0.08, Paradox +0.08 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Unstoppable +0.06 (+0.16), Spellbreaker +0.05 (+0.21), Healbane +0.04 (+0.11)
- **Seven**: Witchmail +0.02 (+0.20), Healbane -0.01 (+0.06), Counterspell -0.01 (+0.03)
- **Vindicta**: Divine Barrier +0.05 (+0.14), Return Fire +0.04 (+0.10), Witchmail +0.04 (+0.21)
- **Lady Geist**: Spellbreaker +0.21 (+0.37), Spirit Resilience +0.15 (+0.27), Healbane +0.08 (+0.14)
- **Abrams**: Indomitable +0.19 (+0.29), Unstoppable +0.16 (+0.27), Dispel Magic +0.15 (+0.21)
- **Wraith**: Indomitable +0.27 (+0.36), Metal Skin +0.25 (+0.33), Spellbreaker +0.18 (+0.34)
- **McGinnis**: Spirit Resilience +0.08 (+0.20), Dispel Magic +0.01 (+0.07), Witchmail +0.01 (+0.18)
- **Paradox**: Metal Skin +0.20 (+0.28), Indomitable +0.15 (+0.25), Bullet Resilience +0.14 (+0.21)
- **Dynamo**: Healbane +0.01 (+0.08), Counterspell -0.01 (+0.02), Reactive Barrier -0.02 (+0.00)
- **Kelvin**: Spirit Resilience +0.01 (+0.13), Healbane +0.01 (+0.07), Counterspell +0.00 (+0.04)
- **Haze**: Indomitable +0.16 (+0.26), Unstoppable +0.11 (+0.22), Plated Armor +0.09 (+0.19)
- **Holliday**: Debuff Reducer +0.16 (+0.23), Unstoppable +0.14 (+0.24), Spellbreaker +0.13 (+0.29)
- **Bebop**: Healbane -0.01 (+0.05), Reactive Barrier -0.02 (+0.00), Counterspell -0.02 (+0.02)
- **Calico**: Spirit Resilience +0.07 (+0.19), Divine Barrier +0.06 (+0.15), Spellbreaker +0.05 (+0.21)
- **Grey Talon**: Debuff Reducer +0.06 (+0.12), Unstoppable +0.05 (+0.16), Spellbreaker +0.05 (+0.21)
- **Mo & Krill**: Spellbreaker +0.15 (+0.31), Unstoppable +0.13 (+0.24), Debuff Reducer +0.08 (+0.14)
- **Shiv**: Spellbreaker +0.07 (+0.23), Divine Barrier +0.03 (+0.12), Spirit Resilience +0.03 (+0.15)
- **Ivy**: Indomitable +0.07 (+0.17), Debuff Reducer +0.03 (+0.09), Dispel Magic +0.02 (+0.08)
- **Warden**: Return Fire +0.01 (+0.06), Counterspell +0.00 (+0.04), Debuff Reducer +0.00 (+0.06)
- **Yamato**: Healbane +0.07 (+0.13), Spellbreaker +0.04 (+0.20), Witchmail +0.02 (+0.20)
- **Lash**: Metal Skin +0.14 (+0.22), Spirit Resilience +0.07 (+0.19), Healbane +0.06 (+0.12)
- **Viscous**: Return Fire +0.08 (+0.14), Divine Barrier +0.05 (+0.14), Counterspell +0.00 (+0.04)
- **Pocket**: Spirit Resilience +0.20 (+0.32), Witchmail +0.11 (+0.28), Spellbreaker +0.05 (+0.21)
- **Mirage**: Dispel Magic +0.22 (+0.28), Metal Skin +0.11 (+0.20), Spirit Resilience +0.11 (+0.22)
- **Vyper**: Spellbreaker +0.12 (+0.28), Debuff Reducer +0.11 (+0.17), Unstoppable +0.09 (+0.20)
- **Sinclair**: Indomitable +0.12 (+0.22), Unstoppable +0.03 (+0.14), Spellbreaker +0.02 (+0.18)
- **Mina**: Witchmail +0.08 (+0.25), Plated Armor +0.07 (+0.16), Spellbreaker +0.05 (+0.21)
- **Drifter**: Dispel Magic +0.03 (+0.09), Bullet Resilience +0.01 (+0.08), Counterspell +0.01 (+0.05)
- **Venator**: Bullet Resilience +0.19 (+0.25), Unstoppable -0.00 (+0.10), Return Fire -0.01 (+0.05)
- **Victor**: Spellbreaker +0.10 (+0.26), Spirit Resilience +0.08 (+0.20), Healbane +0.01 (+0.08)
- **Paige**: Counterspell -0.00 (+0.03), Divine Barrier -0.02 (+0.07), Reactive Barrier -0.02 (+0.00)
- **The Doorman**: Indomitable +0.18 (+0.28), Spirit Resilience +0.17 (+0.28), Witchmail +0.13 (+0.30)
- **Billy**: Spirit Resilience +0.02 (+0.14), Healbane +0.01 (+0.07), Counterspell -0.00 (+0.03)
- **Graves**: Witchmail +0.15 (+0.33), Metal Skin +0.15 (+0.24), Spirit Resilience +0.14 (+0.25)
- **Apollo**: Healbane +0.02 (+0.09), Spirit Resilience -0.01 (+0.10), Counterspell -0.01 (+0.02)
- **Deadman Danny**: Spirit Resilience +0.10 (+0.22), Witchmail +0.10 (+0.27), Spellbreaker +0.07 (+0.23)
- **Rem**: Debuff Reducer +0.15 (+0.22), Unstoppable +0.15 (+0.26), Spellbreaker +0.07 (+0.23)
- **Silver**: Dispel Magic +0.06 (+0.12), Reactive Barrier +0.02 (+0.04), Metal Skin +0.02 (+0.10)
- **Celeste**: Witchmail +0.21 (+0.38), Spirit Resilience +0.18 (+0.30), Plated Armor +0.04 (+0.13)
- **Rat King**: Counterspell +0.01 (+0.05), Return Fire -0.00 (+0.06), Divine Barrier -0.01 (+0.08)
- **Solomon**: Return Fire +0.00 (+0.06), Healbane -0.00 (+0.06), Reactive Barrier -0.01 (+0.02)
- **Violet**: Witchmail +0.08 (+0.26), Return Fire +0.06 (+0.11), Divine Barrier +0.05 (+0.14)
- **Nurse Harrow**: Healbane +0.02 (+0.09), Divine Barrier +0.02 (+0.11), Counterspell +0.01 (+0.05)
- **Baba**: Unstoppable +0.00 (+0.11), Counterspell -0.00 (+0.04), Healbane -0.00 (+0.06)

## 37,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.148 | +0.046 | +0.146 | The Doorman +0.18, Deadman Danny +0.17, Mina +0.16 | 10 heroes |
| Dispel Magic | 3,200 | +0.086 | +0.027 | +0.067 | Mirage +0.36, Mo & Krill +0.11, Violet +0.10 | 10 heroes |
| Indomitable | 6,400 | +0.160 | +0.025 | +0.103 | Wraith +0.23, The Doorman +0.22, Haze +0.17 | 0 heroes |
| Spellbreaker | 6,400 | +0.152 | +0.024 | +0.176 | Grey Talon +0.25, Mina +0.20, Wraith +0.19 | 0 heroes |
| Divine Barrier | 6,400 | +0.147 | +0.023 | +0.086 | The Doorman +0.12, Mina +0.12, Wraith +0.11 | 2 heroes |
| Witchmail | 6,400 | +0.106 | +0.017 | +0.185 | Celeste +0.22, Deadman Danny +0.15, The Doorman +0.14 | 0 heroes |
| Debuff Reducer | 1,600 | +0.012 | +0.007 | +0.069 | Grey Talon +0.23, Holliday +0.15, Mo & Krill +0.12 | 0 heroes |
| Plated Armor | 6,400 | +0.030 | +0.005 | +0.094 | Wraith +0.19, Vindicta +0.08, Mina +0.08 | 0 heroes |
| Bullet Resilience | 3,200 | +0.013 | +0.004 | +0.064 | Venator +0.14, Vindicta +0.10, Lash +0.07 | 1 heroes |
| Healbane | 1,600 | -0.001 | -0.000 | +0.064 | Infernus +0.07, Lady Geist +0.07, Mo & Krill +0.06 | 20 heroes |
| Unstoppable | 6,400 | -0.010 | -0.002 | +0.113 | Mo & Krill +0.29, Grey Talon +0.20, Holliday +0.13 | 2 heroes |
| Reactive Barrier | 1,600 | -0.003 | -0.002 | +0.022 | Deadman Danny +0.12, Grey Talon +0.09, Yamato +0.09 | 2 heroes |
| Counterspell | 3,200 | -0.036 | -0.011 | +0.037 | Grey Talon +0.08, Deadman Danny +0.04, Mina +0.03 | 1 heroes |
| Metal Skin | 3,200 | -0.081 | -0.025 | +0.096 | Wraith +0.32, Graves +0.17, Lash +0.17 | 0 heroes |
| Return Fire | 1,600 | -0.089 | -0.056 | +0.054 | Wraith +0.13, Grey Talon +0.07, Paradox +0.06 | 1 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.14 (+0.32), Dispel Magic +0.10 (+0.17), Unstoppable +0.10 (+0.21)
- **Seven**: Witchmail +0.03 (+0.21), Healbane -0.01 (+0.06), Reactive Barrier -0.01 (+0.01)
- **Vindicta**: Divine Barrier +0.10 (+0.19), Bullet Resilience +0.10 (+0.16), Plated Armor +0.08 (+0.18)
- **Lady Geist**: Spellbreaker +0.15 (+0.33), Spirit Resilience +0.12 (+0.27), Witchmail +0.09 (+0.27)
- **Abrams**: Indomitable +0.10 (+0.21), Unstoppable +0.09 (+0.20), Dispel Magic +0.09 (+0.15)
- **Wraith**: Metal Skin +0.32 (+0.42), Indomitable +0.23 (+0.33), Plated Armor +0.19 (+0.28)
- **McGinnis**: Spirit Resilience +0.07 (+0.21), Counterspell +0.01 (+0.05), Witchmail +0.01 (+0.19)
- **Paradox**: Indomitable +0.10 (+0.20), Spellbreaker +0.09 (+0.27), Dispel Magic +0.06 (+0.13)
- **Dynamo**: Healbane -0.01 (+0.06), Counterspell -0.02 (+0.02), Reactive Barrier -0.02 (-0.00)
- **Kelvin**: Spirit Resilience +0.06 (+0.21), Counterspell +0.02 (+0.05), Spellbreaker +0.00 (+0.18)
- **Haze**: Indomitable +0.17 (+0.28), Unstoppable +0.13 (+0.24), Plated Armor +0.05 (+0.15)
- **Holliday**: Debuff Reducer +0.15 (+0.22), Spellbreaker +0.14 (+0.32), Unstoppable +0.13 (+0.24)
- **Bebop**: Healbane +0.02 (+0.08), Counterspell -0.01 (+0.03), Return Fire -0.01 (+0.04)
- **Calico**: Divine Barrier +0.02 (+0.11), Counterspell +0.02 (+0.06), Spirit Resilience +0.02 (+0.16)
- **Grey Talon**: Spellbreaker +0.25 (+0.43), Debuff Reducer +0.23 (+0.30), Unstoppable +0.20 (+0.32)
- **Mo & Krill**: Unstoppable +0.29 (+0.41), Spellbreaker +0.16 (+0.33), Debuff Reducer +0.12 (+0.19)
- **Shiv**: Reactive Barrier +0.04 (+0.07), Bullet Resilience +0.04 (+0.11), Return Fire +0.01 (+0.06)
- **Ivy**: Unstoppable +0.05 (+0.17), Debuff Reducer +0.05 (+0.12), Dispel Magic +0.04 (+0.11)
- **Warden**: Metal Skin +0.06 (+0.15), Dispel Magic +0.03 (+0.10), Return Fire +0.01 (+0.06)
- **Yamato**: Spirit Resilience +0.13 (+0.27), Witchmail +0.12 (+0.31), Reactive Barrier +0.09 (+0.11)
- **Lash**: Metal Skin +0.17 (+0.26), Spirit Resilience +0.08 (+0.23), Bullet Resilience +0.07 (+0.13)
- **Viscous**: Divine Barrier +0.07 (+0.15), Spirit Resilience +0.06 (+0.21), Return Fire +0.05 (+0.10)
- **Pocket**: Spirit Resilience +0.11 (+0.26), Witchmail +0.03 (+0.22), Spellbreaker +0.01 (+0.19)
- **Mirage**: Dispel Magic +0.36 (+0.43), Metal Skin +0.05 (+0.14), Healbane +0.01 (+0.08)
- **Vyper**: Spellbreaker +0.10 (+0.27), Unstoppable +0.08 (+0.19), Reactive Barrier +0.05 (+0.07)
- **Sinclair**: Indomitable +0.05 (+0.16), Reactive Barrier -0.01 (+0.02), Unstoppable -0.02 (+0.10)
- **Mina**: Spellbreaker +0.20 (+0.38), Spirit Resilience +0.16 (+0.30), Witchmail +0.13 (+0.31)
- **Drifter**: Spirit Resilience +0.09 (+0.24), Witchmail +0.07 (+0.25), Metal Skin +0.03 (+0.12)
- **Venator**: Bullet Resilience +0.14 (+0.20), Plated Armor +0.01 (+0.10), Debuff Reducer -0.00 (+0.07)
- **Victor**: Healbane +0.01 (+0.08), Spirit Resilience +0.00 (+0.15), Spellbreaker -0.00 (+0.17)
- **Paige**: Counterspell +0.00 (+0.04), Divine Barrier -0.00 (+0.08), Reactive Barrier -0.01 (+0.01)
- **The Doorman**: Indomitable +0.22 (+0.32), Spirit Resilience +0.18 (+0.33), Witchmail +0.14 (+0.32)
- **Billy**: Reactive Barrier +0.03 (+0.05), Healbane +0.00 (+0.06), Counterspell -0.01 (+0.02)
- **Graves**: Metal Skin +0.17 (+0.27), Spirit Resilience +0.14 (+0.29), Witchmail +0.05 (+0.24)
- **Apollo**: Spellbreaker +0.03 (+0.20), Debuff Reducer -0.00 (+0.07), Healbane -0.01 (+0.06)
- **Deadman Danny**: Spirit Resilience +0.17 (+0.31), Witchmail +0.15 (+0.34), Reactive Barrier +0.12 (+0.14)
- **Rem**: Healbane +0.00 (+0.07), Reactive Barrier -0.01 (+0.01), Counterspell -0.01 (+0.03)
- **Silver**: Dispel Magic +0.05 (+0.12), Reactive Barrier +0.01 (+0.03), Metal Skin +0.00 (+0.10)
- **Celeste**: Witchmail +0.22 (+0.40), Spirit Resilience +0.07 (+0.21), Plated Armor +0.04 (+0.13)
- **Rat King**: Counterspell +0.00 (+0.04), Healbane -0.00 (+0.06), Return Fire -0.01 (+0.04)
- **Solomon**: Spellbreaker +0.04 (+0.22), Reactive Barrier +0.03 (+0.05), Spirit Resilience +0.02 (+0.16)
- **Violet**: Spirit Resilience +0.12 (+0.26), Witchmail +0.11 (+0.30), Dispel Magic +0.10 (+0.17)
- **Nurse Harrow**: Healbane +0.03 (+0.09), Divine Barrier +0.01 (+0.09), Counterspell +0.00 (+0.04)
- **Baba**: Healbane -0.00 (+0.06), Counterspell -0.01 (+0.03), Reactive Barrier -0.01 (+0.01)

## 50,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.139 | +0.043 | +0.134 | The Doorman +0.27, Deadman Danny +0.24, Nurse Harrow +0.22 | 16 heroes |
| Dispel Magic | 3,200 | +0.085 | +0.027 | +0.063 | Mirage +0.31, Viscous +0.16, The Doorman +0.14 | 10 heroes |
| Spellbreaker | 6,400 | +0.163 | +0.025 | +0.174 | Wraith +0.30, Grey Talon +0.20, Mo & Krill +0.18 | 1 heroes |
| Indomitable | 6,400 | +0.158 | +0.025 | +0.089 | Wraith +0.41, The Doorman +0.23, Paradox +0.19 | 2 heroes |
| Divine Barrier | 6,400 | +0.144 | +0.023 | +0.074 | Calico +0.12, Paradox +0.12, Nurse Harrow +0.07 | 2 heroes |
| Witchmail | 6,400 | +0.102 | +0.016 | +0.166 | Paradox +0.21, The Doorman +0.18, Wraith +0.18 | 1 heroes |
| Debuff Reducer | 1,600 | +0.009 | +0.006 | +0.080 | Mo & Krill +0.19, Grey Talon +0.18, Rem +0.17 | 0 heroes |
| Plated Armor | 6,400 | +0.022 | +0.004 | +0.090 | Wraith +0.19, Drifter +0.16, Paradox +0.10 | 3 heroes |
| Bullet Resilience | 3,200 | +0.005 | +0.002 | +0.055 | Drifter +0.27, Vindicta +0.12, Paradox +0.08 | 1 heroes |
| Unstoppable | 6,400 | -0.005 | -0.001 | +0.131 | Grey Talon +0.21, Mo & Krill +0.20, Paradox +0.19 | 6 heroes |
| Healbane | 1,600 | -0.002 | -0.001 | +0.065 | Lady Geist +0.06, Wraith +0.06, Victor +0.06 | 19 heroes |
| Reactive Barrier | 1,600 | -0.014 | -0.009 | +0.016 | Deadman Danny +0.09, Yamato +0.08, Solomon +0.05 | 1 heroes |
| Counterspell | 3,200 | -0.042 | -0.013 | +0.030 | Paradox +0.06, Deadman Danny +0.05, Yamato +0.03 | 1 heroes |
| Metal Skin | 3,200 | -0.084 | -0.026 | +0.092 | Drifter +0.51, Wraith +0.20, Paradox +0.12 | 0 heroes |
| Return Fire | 1,600 | -0.088 | -0.055 | +0.040 | Deadman Danny +0.08, Vindicta +0.07, Paradox +0.07 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.16 (+0.34), Unstoppable +0.15 (+0.29), Dispel Magic +0.06 (+0.12)
- **Seven**: Witchmail +0.08 (+0.24), Dispel Magic +0.04 (+0.10), Spirit Resilience +0.04 (+0.17)
- **Vindicta**: Bullet Resilience +0.12 (+0.17), Plated Armor +0.09 (+0.18), Divine Barrier +0.07 (+0.15)
- **Lady Geist**: Spellbreaker +0.09 (+0.27), Healbane +0.06 (+0.13), Spirit Resilience +0.04 (+0.17)
- **Abrams**: Indomitable +0.02 (+0.11), Dispel Magic +0.02 (+0.08), Unstoppable +0.02 (+0.15)
- **Wraith**: Indomitable +0.41 (+0.50), Spellbreaker +0.30 (+0.47), Metal Skin +0.20 (+0.29)
- **McGinnis**: Spirit Resilience +0.04 (+0.17), Counterspell -0.00 (+0.03), Healbane -0.00 (+0.06)
- **Paradox**: Witchmail +0.21 (+0.37), Unstoppable +0.19 (+0.32), Spirit Resilience +0.19 (+0.32)
- **Dynamo**: Healbane -0.01 (+0.06), Counterspell -0.01 (+0.02), Reactive Barrier -0.01 (+0.00)
- **Kelvin**: Spirit Resilience +0.04 (+0.18), Counterspell +0.00 (+0.03), Reactive Barrier -0.01 (+0.01)
- **Haze**: Unstoppable +0.17 (+0.31), Indomitable +0.04 (+0.13), Return Fire +0.04 (+0.08)
- **Holliday**: Spellbreaker +0.10 (+0.27), Debuff Reducer +0.08 (+0.16), Return Fire +0.03 (+0.07)
- **Bebop**: Healbane +0.03 (+0.10), Return Fire -0.02 (+0.02), Reactive Barrier -0.02 (-0.00)
- **Calico**: Divine Barrier +0.12 (+0.20), Spirit Resilience +0.09 (+0.23), Witchmail +0.03 (+0.19)
- **Grey Talon**: Unstoppable +0.21 (+0.34), Spellbreaker +0.20 (+0.38), Debuff Reducer +0.18 (+0.26)
- **Mo & Krill**: Unstoppable +0.20 (+0.34), Debuff Reducer +0.19 (+0.27), Spellbreaker +0.18 (+0.35)
- **Shiv**: Bullet Resilience +0.05 (+0.11), Reactive Barrier +0.04 (+0.06), Return Fire +0.03 (+0.07)
- **Ivy**: Indomitable +0.08 (+0.17), Unstoppable +0.06 (+0.19), Reactive Barrier +0.04 (+0.05)
- **Warden**: Debuff Reducer +0.07 (+0.15), Spellbreaker +0.07 (+0.24), Spirit Resilience +0.04 (+0.18)
- **Yamato**: Spirit Resilience +0.13 (+0.26), Spellbreaker +0.12 (+0.29), Witchmail +0.12 (+0.28)
- **Lash**: Metal Skin +0.07 (+0.17), Spirit Resilience +0.03 (+0.16), Healbane +0.02 (+0.09)
- **Viscous**: Dispel Magic +0.16 (+0.22), Unstoppable +0.07 (+0.20), Divine Barrier +0.05 (+0.13)
- **Pocket**: Spirit Resilience +0.11 (+0.24), Return Fire +0.00 (+0.04), Counterspell -0.01 (+0.02)
- **Mirage**: Dispel Magic +0.31 (+0.38), Unstoppable +0.14 (+0.27), Spellbreaker +0.07 (+0.25)
- **Vyper**: Debuff Reducer +0.14 (+0.22), Unstoppable +0.12 (+0.25), Spellbreaker +0.10 (+0.27)
- **Sinclair**: Indomitable +0.11 (+0.20), Debuff Reducer +0.01 (+0.09), Reactive Barrier +0.00 (+0.02)
- **Mina**: Spirit Resilience +0.13 (+0.26), Plated Armor +0.09 (+0.18), Witchmail +0.07 (+0.23)
- **Drifter**: Metal Skin +0.51 (+0.60), Bullet Resilience +0.27 (+0.32), Plated Armor +0.16 (+0.25)
- **Venator**: Bullet Resilience +0.07 (+0.12), Return Fire +0.00 (+0.04), Reactive Barrier -0.01 (+0.01)
- **Victor**: Spellbreaker +0.07 (+0.24), Healbane +0.06 (+0.12), Spirit Resilience +0.04 (+0.18)
- **Paige**: Divine Barrier +0.02 (+0.09), Counterspell +0.01 (+0.04), Witchmail -0.00 (+0.17)
- **The Doorman**: Spirit Resilience +0.27 (+0.41), Indomitable +0.23 (+0.32), Witchmail +0.18 (+0.35)
- **Billy**: Reactive Barrier +0.01 (+0.02), Counterspell +0.00 (+0.03), Healbane +0.00 (+0.07)
- **Graves**: Witchmail +0.02 (+0.19), Healbane +0.02 (+0.09), Metal Skin +0.01 (+0.10)
- **Apollo**: Spellbreaker +0.09 (+0.27), Spirit Resilience +0.09 (+0.22), Witchmail +0.06 (+0.23)
- **Deadman Danny**: Spirit Resilience +0.24 (+0.38), Spellbreaker +0.17 (+0.34), Witchmail +0.16 (+0.33)
- **Rem**: Debuff Reducer +0.17 (+0.25), Unstoppable +0.12 (+0.25), Spellbreaker +0.12 (+0.29)
- **Silver**: Reactive Barrier +0.01 (+0.03), Dispel Magic +0.00 (+0.06), Counterspell -0.01 (+0.02)
- **Celeste**: Witchmail +0.18 (+0.35), Spirit Resilience +0.01 (+0.14), Plated Armor +0.00 (+0.09)
- **Rat King**: Counterspell -0.01 (+0.02), Debuff Reducer -0.01 (+0.07), Reactive Barrier -0.01 (+0.00)
- **Solomon**: Reactive Barrier +0.05 (+0.06), Return Fire +0.02 (+0.06), Divine Barrier +0.01 (+0.08)
- **Violet**: Witchmail +0.05 (+0.21), Healbane +0.04 (+0.10), Divine Barrier +0.01 (+0.09)
- **Nurse Harrow**: Spirit Resilience +0.22 (+0.35), Dispel Magic +0.13 (+0.20), Witchmail +0.10 (+0.26)
- **Baba**: Counterspell -0.00 (+0.03), Reactive Barrier -0.01 (+0.01), Healbane -0.01 (+0.05)
