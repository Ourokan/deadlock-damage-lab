# Counter items in the sim (phantom and up)

Built 2026-12-02T03:40:06Z by `counters/scripts/export_sim.py`. Each hero's most popular real build gets the item added on top and is scored with the overall test (net damage dealt before dying against every hero's typical real build at that net worth; sustain, movement, mechanics and counterplay on). Gain = overall score change, weighted by how often each hero reaches that net worth; the overall score also multiplies in the item's real per-hero win edge (overall_search win_value), so items real buyers lose with score low on Gain even when the sim likes them. *Sim mean* = the same without the win edge (mean of vs over enemies). *Vs enemy* = the change in that one matchup's damage before dying, as a share of the popular build's mean over all matchups (so its enemy-weighted mean is the gain); *lift* = vs enemy minus the item's mean over all enemies.

## 18,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.152 | +0.047 | +0.134 | Deadman Danny +0.25, Lady Geist +0.17, Lash +0.15 | 0 heroes |
| Divine Barrier | 6,400 | +0.244 | +0.039 | +0.124 | Paradox +0.12, Lash +0.11, Abrams +0.10 | 0 heroes |
| Indomitable | 6,400 | +0.169 | +0.026 | +0.130 | The Doorman +0.21, Abrams +0.19, Deadman Danny +0.18 | 0 heroes |
| Dispel Magic | 3,200 | +0.084 | +0.026 | +0.073 | Mirage +0.16, Paradox +0.11, Silver +0.10 | 4 heroes |
| Reactive Barrier | 1,600 | +0.041 | +0.025 | +0.037 | Deadman Danny +0.15, Graves +0.12, Vyper +0.08 | 2 heroes |
| Witchmail | 6,400 | +0.094 | +0.015 | +0.204 | Deadman Danny +0.19, The Doorman +0.13, Lash +0.13 | 0 heroes |
| Spellbreaker | 6,400 | +0.087 | +0.014 | +0.179 | Deadman Danny +0.21, Lady Geist +0.20, Lash +0.18 | 0 heroes |
| Debuff Reducer | 1,600 | +0.020 | +0.012 | +0.072 | Vyper +0.12, Deadman Danny +0.10, Holliday +0.07 | 0 heroes |
| Bullet Resilience | 3,200 | +0.038 | +0.012 | +0.095 | Paradox +0.17, Venator +0.16, Lash +0.06 | 0 heroes |
| Healbane | 1,600 | +0.011 | +0.007 | +0.080 | Graves +0.10, Lady Geist +0.05, Mo & Krill +0.04 | 20 heroes |
| Plated Armor | 6,400 | +0.025 | +0.004 | +0.130 | Deadman Danny +0.29, Paradox +0.14, Wraith +0.14 | 0 heroes |
| Unstoppable | 6,400 | +0.005 | +0.001 | +0.131 | Deadman Danny +0.18, Vyper +0.12, Paradox +0.09 | 0 heroes |
| Counterspell | 3,200 | -0.015 | -0.005 | +0.066 | Graves +0.06, Deadman Danny +0.05, Paradox +0.05 | 0 heroes |
| Metal Skin | 3,200 | -0.072 | -0.022 | +0.109 | Wraith +0.23, Paradox +0.19, Lash +0.13 | 0 heroes |
| Return Fire | 1,600 | -0.088 | -0.055 | +0.081 | Paradox +0.12, Vyper +0.04, Viscous +0.04 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.06 (+0.13), Unstoppable +0.05 (+0.18), Spellbreaker +0.04 (+0.22)
- **Seven**: Healbane +0.00 (+0.08), Witchmail -0.02 (+0.18), Spirit Resilience -0.02 (+0.11)
- **Vindicta**: Return Fire +0.02 (+0.10), Divine Barrier +0.02 (+0.14), Counterspell +0.02 (+0.08)
- **Lady Geist**: Spellbreaker +0.20 (+0.38), Spirit Resilience +0.17 (+0.31), Witchmail +0.08 (+0.28)
- **Abrams**: Indomitable +0.19 (+0.32), Divine Barrier +0.10 (+0.22), Witchmail +0.09 (+0.29)
- **Wraith**: Metal Skin +0.23 (+0.34), Indomitable +0.15 (+0.28), Spellbreaker +0.15 (+0.33)
- **McGinnis**: Spirit Resilience +0.02 (+0.15), Healbane +0.02 (+0.10), Counterspell +0.01 (+0.08)
- **Paradox**: Metal Skin +0.19 (+0.30), Bullet Resilience +0.17 (+0.27), Indomitable +0.14 (+0.27)
- **Dynamo**: Healbane +0.01 (+0.09), Counterspell -0.02 (+0.05), Reactive Barrier -0.03 (+0.01)
- **Kelvin**: Healbane +0.00 (+0.08), Witchmail -0.01 (+0.19), Counterspell -0.02 (+0.05)
- **Haze**: Indomitable +0.14 (+0.27), Unstoppable +0.09 (+0.22), Plated Armor +0.05 (+0.18)
- **Holliday**: Debuff Reducer +0.07 (+0.14), Spellbreaker +0.05 (+0.23), Unstoppable +0.05 (+0.18)
- **Bebop**: Healbane +0.01 (+0.09), Counterspell -0.01 (+0.06), Divine Barrier -0.02 (+0.11)
- **Calico**: Spellbreaker +0.09 (+0.27), Divine Barrier +0.08 (+0.20), Spirit Resilience +0.05 (+0.19)
- **Grey Talon**: Unstoppable +0.08 (+0.21), Spellbreaker +0.06 (+0.24), Debuff Reducer +0.05 (+0.12)
- **Mo & Krill**: Spellbreaker +0.10 (+0.28), Witchmail +0.07 (+0.28), Unstoppable +0.07 (+0.20)
- **Shiv**: Bullet Resilience +0.02 (+0.12), Return Fire +0.01 (+0.09), Metal Skin +0.01 (+0.12)
- **Ivy**: Indomitable +0.08 (+0.21), Unstoppable +0.03 (+0.16), Debuff Reducer +0.02 (+0.09)
- **Warden**: Return Fire +0.03 (+0.11), Debuff Reducer +0.02 (+0.10), Counterspell +0.01 (+0.08)
- **Yamato**: Spellbreaker +0.04 (+0.22), Witchmail +0.04 (+0.25), Healbane +0.03 (+0.11)
- **Lash**: Spellbreaker +0.18 (+0.36), Spirit Resilience +0.15 (+0.28), Metal Skin +0.13 (+0.24)
- **Viscous**: Divine Barrier +0.07 (+0.20), Bullet Resilience +0.04 (+0.13), Return Fire +0.04 (+0.12)
- **Pocket**: Spirit Resilience +0.13 (+0.26), Witchmail +0.12 (+0.32), Spellbreaker +0.10 (+0.28)
- **Mirage**: Dispel Magic +0.16 (+0.23), Metal Skin +0.07 (+0.18), Spirit Resilience +0.07 (+0.20)
- **Vyper**: Spellbreaker +0.13 (+0.31), Unstoppable +0.12 (+0.25), Debuff Reducer +0.12 (+0.19)
- **Sinclair**: Indomitable +0.13 (+0.26), Spellbreaker +0.07 (+0.25), Debuff Reducer +0.06 (+0.13)
- **Mina**: Return Fire +0.03 (+0.11), Counterspell -0.00 (+0.07), Witchmail -0.01 (+0.19)
- **Drifter**: Healbane +0.00 (+0.08), Counterspell -0.00 (+0.07), Return Fire -0.00 (+0.08)
- **Venator**: Bullet Resilience +0.16 (+0.26), Unstoppable +0.04 (+0.17), Debuff Reducer +0.03 (+0.11)
- **Victor**: Spirit Resilience +0.12 (+0.25), Spellbreaker +0.09 (+0.27), Dispel Magic -0.00 (+0.07)
- **Paige**: Counterspell -0.01 (+0.05), Return Fire -0.02 (+0.06), Healbane -0.02 (+0.06)
- **The Doorman**: Indomitable +0.21 (+0.34), Witchmail +0.13 (+0.33), Spirit Resilience +0.11 (+0.25)
- **Billy**: Spirit Resilience +0.01 (+0.15), Plated Armor +0.01 (+0.14), Counterspell -0.00 (+0.07)
- **Graves**: Reactive Barrier +0.12 (+0.16), Witchmail +0.11 (+0.31), Healbane +0.10 (+0.18)
- **Apollo**: Healbane +0.00 (+0.08), Reactive Barrier -0.02 (+0.02), Counterspell -0.03 (+0.04)
- **Deadman Danny**: Plated Armor +0.29 (+0.42), Spirit Resilience +0.25 (+0.38), Spellbreaker +0.21 (+0.39)
- **Rem**: Counterspell -0.01 (+0.05), Debuff Reducer -0.02 (+0.06), Reactive Barrier -0.03 (+0.01)
- **Silver**: Dispel Magic +0.10 (+0.17), Reactive Barrier +0.05 (+0.09), Metal Skin +0.04 (+0.15)
- **Celeste**: Spirit Resilience +0.14 (+0.28), Witchmail +0.12 (+0.33), Plated Armor +0.05 (+0.18)
- **Rat King**: Return Fire -0.00 (+0.08), Counterspell -0.00 (+0.06), Divine Barrier -0.01 (+0.11)
- **Solomon**: Reactive Barrier -0.01 (+0.03), Counterspell -0.01 (+0.05), Healbane -0.02 (+0.06)
- **Violet**: Unstoppable +0.03 (+0.16), Return Fire +0.03 (+0.11), Witchmail +0.00 (+0.21)
- **Nurse Harrow**: Counterspell +0.04 (+0.11), Healbane +0.04 (+0.12), Witchmail +0.04 (+0.24)
- **Baba**: Reactive Barrier -0.01 (+0.03), Counterspell -0.01 (+0.05), Debuff Reducer -0.02 (+0.06)

## 27,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.143 | +0.045 | +0.134 | Lash +0.28, Lady Geist +0.14, Graves +0.14 | 9 heroes |
| Divine Barrier | 6,400 | +0.196 | +0.031 | +0.096 | Lash +0.15, Abrams +0.10, Paradox +0.10 | 1 heroes |
| Indomitable | 6,400 | +0.163 | +0.026 | +0.109 | Wraith +0.22, Abrams +0.21, Sinclair +0.16 | 0 heroes |
| Dispel Magic | 3,200 | +0.080 | +0.025 | +0.062 | Abrams +0.15, Mirage +0.13, Lash +0.10 | 9 heroes |
| Spellbreaker | 6,400 | +0.127 | +0.020 | +0.161 | Lash +0.21, Lady Geist +0.16, Wraith +0.15 | 0 heroes |
| Witchmail | 6,400 | +0.108 | +0.017 | +0.179 | Graves +0.16, Lash +0.15, Deadman Danny +0.09 | 0 heroes |
| Reactive Barrier | 1,600 | +0.026 | +0.017 | +0.024 | Abrams +0.12, Graves +0.10, Holliday +0.08 | 4 heroes |
| Bullet Resilience | 3,200 | +0.021 | +0.006 | +0.079 | Venator +0.18, Paradox +0.14, Haze +0.10 | 1 heroes |
| Plated Armor | 6,400 | +0.040 | +0.006 | +0.107 | Haze +0.14, Holliday +0.13, Paradox +0.13 | 0 heroes |
| Debuff Reducer | 1,600 | +0.006 | +0.004 | +0.066 | Rem +0.13, Holliday +0.11, Vyper +0.08 | 0 heroes |
| Healbane | 1,600 | +0.004 | +0.003 | +0.066 | Lady Geist +0.08, Yamato +0.07, Lash +0.05 | 21 heroes |
| Unstoppable | 6,400 | -0.017 | -0.003 | +0.109 | Abrams +0.19, Rem +0.13, Mo & Krill +0.11 | 0 heroes |
| Counterspell | 3,200 | -0.027 | -0.008 | +0.042 | Lash +0.07, Abrams +0.04, Vindicta +0.04 | 2 heroes |
| Metal Skin | 3,200 | -0.084 | -0.026 | +0.097 | Wraith +0.21, Paradox +0.18, Graves +0.14 | 0 heroes |
| Return Fire | 1,600 | -0.092 | -0.058 | +0.068 | Vindicta +0.07, Holliday +0.07, Paradox +0.07 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.06 (+0.23), Healbane +0.05 (+0.11), Unstoppable +0.05 (+0.15)
- **Seven**: Witchmail +0.02 (+0.20), Healbane -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)
- **Vindicta**: Divine Barrier +0.09 (+0.19), Bullet Resilience +0.08 (+0.16), Return Fire +0.07 (+0.14)
- **Lady Geist**: Spellbreaker +0.16 (+0.32), Spirit Resilience +0.14 (+0.27), Healbane +0.08 (+0.14)
- **Abrams**: Indomitable +0.21 (+0.32), Unstoppable +0.19 (+0.30), Dispel Magic +0.15 (+0.21)
- **Wraith**: Indomitable +0.22 (+0.33), Metal Skin +0.21 (+0.31), Spellbreaker +0.15 (+0.31)
- **McGinnis**: Spirit Resilience +0.07 (+0.20), Healbane +0.03 (+0.09), Dispel Magic +0.02 (+0.08)
- **Paradox**: Metal Skin +0.18 (+0.27), Indomitable +0.15 (+0.26), Bullet Resilience +0.14 (+0.22)
- **Dynamo**: Healbane -0.00 (+0.06), Reactive Barrier -0.02 (+0.00), Counterspell -0.03 (+0.01)
- **Kelvin**: Healbane -0.00 (+0.07), Spirit Resilience -0.00 (+0.13), Counterspell -0.00 (+0.04)
- **Haze**: Indomitable +0.15 (+0.26), Plated Armor +0.14 (+0.25), Bullet Resilience +0.10 (+0.18)
- **Holliday**: Plated Armor +0.13 (+0.24), Debuff Reducer +0.11 (+0.17), Unstoppable +0.09 (+0.20)
- **Bebop**: Healbane +0.00 (+0.07), Counterspell +0.00 (+0.04), Reactive Barrier -0.02 (+0.00)
- **Calico**: Divine Barrier +0.02 (+0.12), Counterspell +0.01 (+0.05), Spirit Resilience -0.00 (+0.13)
- **Grey Talon**: Unstoppable +0.08 (+0.19), Debuff Reducer +0.07 (+0.14), Spellbreaker +0.07 (+0.23)
- **Mo & Krill**: Unstoppable +0.11 (+0.22), Spellbreaker +0.11 (+0.27), Debuff Reducer +0.05 (+0.12)
- **Shiv**: Bullet Resilience +0.04 (+0.12), Return Fire +0.02 (+0.09), Metal Skin +0.01 (+0.11)
- **Ivy**: Unstoppable +0.07 (+0.18), Debuff Reducer +0.06 (+0.13), Indomitable +0.05 (+0.15)
- **Warden**: Divine Barrier +0.03 (+0.12), Plated Armor +0.01 (+0.12), Return Fire +0.01 (+0.08)
- **Yamato**: Spirit Resilience +0.07 (+0.21), Healbane +0.07 (+0.13), Spellbreaker +0.07 (+0.23)
- **Lash**: Spirit Resilience +0.28 (+0.41), Spellbreaker +0.21 (+0.37), Witchmail +0.15 (+0.33)
- **Viscous**: Divine Barrier +0.02 (+0.11), Reactive Barrier -0.02 (+0.00), Bullet Resilience -0.03 (+0.05)
- **Pocket**: Spirit Resilience +0.10 (+0.24), Witchmail +0.04 (+0.22), Spellbreaker +0.02 (+0.18)
- **Mirage**: Dispel Magic +0.13 (+0.20), Spirit Resilience +0.05 (+0.18), Metal Skin +0.04 (+0.14)
- **Vyper**: Spellbreaker +0.09 (+0.26), Debuff Reducer +0.08 (+0.14), Unstoppable +0.06 (+0.17)
- **Sinclair**: Indomitable +0.16 (+0.27), Unstoppable +0.04 (+0.15), Spellbreaker +0.04 (+0.20)
- **Mina**: Witchmail +0.01 (+0.19), Return Fire -0.00 (+0.07), Counterspell -0.00 (+0.04)
- **Drifter**: Witchmail +0.01 (+0.19), Dispel Magic +0.01 (+0.07), Counterspell -0.00 (+0.04)
- **Venator**: Bullet Resilience +0.18 (+0.26), Metal Skin +0.06 (+0.15), Return Fire +0.03 (+0.10)
- **Victor**: Spellbreaker +0.09 (+0.25), Spirit Resilience +0.07 (+0.20), Healbane +0.02 (+0.08)
- **Paige**: Counterspell -0.01 (+0.04), Divine Barrier -0.02 (+0.07), Reactive Barrier -0.03 (-0.00)
- **The Doorman**: Indomitable +0.14 (+0.25), Spirit Resilience +0.09 (+0.22), Witchmail +0.07 (+0.25)
- **Billy**: Healbane +0.01 (+0.07), Spirit Resilience -0.01 (+0.12), Reactive Barrier -0.02 (+0.00)
- **Graves**: Witchmail +0.16 (+0.34), Metal Skin +0.14 (+0.24), Spirit Resilience +0.14 (+0.27)
- **Apollo**: Healbane +0.01 (+0.07), Counterspell +0.00 (+0.05), Reactive Barrier -0.01 (+0.01)
- **Deadman Danny**: Witchmail +0.09 (+0.27), Spirit Resilience +0.08 (+0.22), Reactive Barrier +0.07 (+0.09)
- **Rem**: Debuff Reducer +0.13 (+0.20), Unstoppable +0.13 (+0.23), Spellbreaker +0.06 (+0.22)
- **Silver**: Dispel Magic +0.03 (+0.10), Reactive Barrier +0.03 (+0.05), Debuff Reducer -0.02 (+0.04)
- **Celeste**: Witchmail +0.08 (+0.26), Spirit Resilience +0.07 (+0.21), Healbane +0.01 (+0.07)
- **Rat King**: Return Fire -0.01 (+0.06), Counterspell -0.01 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Solomon**: Reactive Barrier -0.02 (+0.01), Counterspell -0.02 (+0.02), Healbane -0.04 (+0.02)
- **Violet**: Unstoppable +0.07 (+0.18), Indomitable +0.05 (+0.16), Witchmail +0.03 (+0.21)
- **Nurse Harrow**: Spirit Resilience +0.10 (+0.24), Healbane +0.03 (+0.10), Counterspell +0.01 (+0.05)
- **Baba**: Unstoppable +0.01 (+0.12), Debuff Reducer +0.01 (+0.07), Reactive Barrier -0.00 (+0.02)

## 37,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.158 | +0.049 | +0.176 | Lash +0.31, Deadman Danny +0.21, Mina +0.19 | 12 heroes |
| Dispel Magic | 3,200 | +0.087 | +0.027 | +0.067 | Mirage +0.28, Mo & Krill +0.12, Paradox +0.09 | 10 heroes |
| Indomitable | 6,400 | +0.172 | +0.027 | +0.129 | Wraith +0.33, Haze +0.31, The Doorman +0.17 | 0 heroes |
| Spellbreaker | 6,400 | +0.157 | +0.025 | +0.202 | Lash +0.28, Wraith +0.17, Mo & Krill +0.17 | 0 heroes |
| Divine Barrier | 6,400 | +0.156 | +0.024 | +0.099 | Lash +0.11, Viscous +0.10, Calico +0.09 | 2 heroes |
| Witchmail | 6,400 | +0.110 | +0.017 | +0.204 | Lash +0.18, Deadman Danny +0.17, Graves +0.17 | 0 heroes |
| Plated Armor | 6,400 | +0.046 | +0.007 | +0.113 | Haze +0.18, Holliday +0.13, Wraith +0.10 | 0 heroes |
| Bullet Resilience | 3,200 | +0.023 | +0.007 | +0.081 | Venator +0.23, Haze +0.16, Vindicta +0.09 | 1 heroes |
| Debuff Reducer | 1,600 | +0.011 | +0.007 | +0.074 | Rem +0.13, Grey Talon +0.13, Wraith +0.10 | 0 heroes |
| Healbane | 1,600 | +0.005 | +0.003 | +0.075 | Mo & Krill +0.09, Yamato +0.09, Lady Geist +0.08 | 25 heroes |
| Reactive Barrier | 1,600 | +0.002 | +0.001 | +0.023 | Vyper +0.07, Deadman Danny +0.07, Grey Talon +0.07 | 2 heroes |
| Unstoppable | 6,400 | -0.009 | -0.001 | +0.121 | Haze +0.24, Mo & Krill +0.17, Rem +0.12 | 1 heroes |
| Counterspell | 3,200 | -0.026 | -0.008 | +0.045 | Vyper +0.05, Calico +0.04, Lash +0.04 | 1 heroes |
| Metal Skin | 3,200 | -0.075 | -0.023 | +0.111 | Wraith +0.28, Haze +0.14, Graves +0.13 | 0 heroes |
| Return Fire | 1,600 | -0.084 | -0.053 | +0.065 | Holliday +0.11, Paradox +0.08, Haze +0.08 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.07 (+0.14), Spellbreaker +0.06 (+0.27), Unstoppable +0.06 (+0.18)
- **Seven**: Witchmail +0.03 (+0.23), Counterspell -0.01 (+0.04), Reactive Barrier -0.01 (+0.01)
- **Vindicta**: Bullet Resilience +0.09 (+0.17), Plated Armor +0.06 (+0.18), Divine Barrier +0.06 (+0.16)
- **Lady Geist**: Spellbreaker +0.09 (+0.29), Healbane +0.08 (+0.15), Spirit Resilience +0.05 (+0.23)
- **Abrams**: Unstoppable +0.10 (+0.22), Indomitable +0.07 (+0.20), Dispel Magic +0.07 (+0.13)
- **Wraith**: Indomitable +0.33 (+0.46), Metal Skin +0.28 (+0.39), Spellbreaker +0.17 (+0.37)
- **McGinnis**: Spirit Resilience +0.05 (+0.23), Dispel Magic +0.02 (+0.09), Debuff Reducer -0.00 (+0.07)
- **Paradox**: Dispel Magic +0.09 (+0.16), Indomitable +0.09 (+0.22), Return Fire +0.08 (+0.14)
- **Dynamo**: Healbane -0.02 (+0.05), Reactive Barrier -0.02 (-0.00), Counterspell -0.03 (+0.02)
- **Kelvin**: Spirit Resilience +0.12 (+0.30), Dispel Magic +0.04 (+0.11), Witchmail +0.02 (+0.23)
- **Haze**: Indomitable +0.31 (+0.44), Unstoppable +0.24 (+0.36), Plated Armor +0.18 (+0.30)
- **Holliday**: Plated Armor +0.13 (+0.24), Return Fire +0.11 (+0.18), Debuff Reducer +0.08 (+0.16)
- **Bebop**: Healbane +0.03 (+0.11), Counterspell -0.02 (+0.03), Reactive Barrier -0.02 (-0.00)
- **Calico**: Spirit Resilience +0.12 (+0.30), Divine Barrier +0.09 (+0.19), Dispel Magic +0.07 (+0.14)
- **Grey Talon**: Debuff Reducer +0.13 (+0.20), Spellbreaker +0.12 (+0.32), Unstoppable +0.11 (+0.23)
- **Mo & Krill**: Unstoppable +0.17 (+0.29), Spellbreaker +0.17 (+0.37), Spirit Resilience +0.12 (+0.30)
- **Shiv**: Reactive Barrier +0.06 (+0.08), Bullet Resilience +0.05 (+0.13), Plated Armor +0.02 (+0.14)
- **Ivy**: Reactive Barrier +0.00 (+0.02), Healbane -0.00 (+0.07), Bullet Resilience -0.01 (+0.07)
- **Warden**: Metal Skin +0.04 (+0.15), Dispel Magic +0.03 (+0.10), Return Fire +0.01 (+0.08)
- **Yamato**: Healbane +0.09 (+0.16), Debuff Reducer +0.08 (+0.16), Witchmail +0.07 (+0.28)
- **Lash**: Spirit Resilience +0.31 (+0.48), Spellbreaker +0.28 (+0.48), Witchmail +0.18 (+0.38)
- **Viscous**: Spirit Resilience +0.10 (+0.28), Divine Barrier +0.10 (+0.20), Spellbreaker +0.03 (+0.23)
- **Pocket**: Spirit Resilience +0.05 (+0.23), Return Fire -0.01 (+0.06), Witchmail -0.01 (+0.20)
- **Mirage**: Dispel Magic +0.28 (+0.35), Metal Skin +0.02 (+0.13), Debuff Reducer +0.01 (+0.09)
- **Vyper**: Spellbreaker +0.08 (+0.29), Reactive Barrier +0.07 (+0.10), Healbane +0.06 (+0.13)
- **Sinclair**: Indomitable +0.06 (+0.19), Unstoppable +0.02 (+0.14), Reactive Barrier -0.01 (+0.02)
- **Mina**: Spirit Resilience +0.19 (+0.37), Spellbreaker +0.15 (+0.36), Witchmail +0.14 (+0.35)
- **Drifter**: Reactive Barrier +0.01 (+0.03), Counterspell -0.00 (+0.04), Return Fire -0.01 (+0.06)
- **Venator**: Bullet Resilience +0.23 (+0.31), Plated Armor +0.09 (+0.20), Debuff Reducer +0.06 (+0.14)
- **Victor**: Spirit Resilience +0.01 (+0.19), Spellbreaker -0.00 (+0.20), Healbane -0.01 (+0.07)
- **Paige**: Counterspell +0.00 (+0.05), Reactive Barrier -0.00 (+0.02), Divine Barrier -0.00 (+0.09)
- **The Doorman**: Indomitable +0.17 (+0.30), Spirit Resilience +0.17 (+0.34), Witchmail +0.09 (+0.29)
- **Billy**: Reactive Barrier +0.04 (+0.06), Counterspell +0.01 (+0.05), Debuff Reducer +0.01 (+0.08)
- **Graves**: Spirit Resilience +0.17 (+0.35), Witchmail +0.17 (+0.37), Metal Skin +0.13 (+0.24)
- **Apollo**: Healbane +0.02 (+0.10), Counterspell -0.01 (+0.04), Reactive Barrier -0.02 (+0.00)
- **Deadman Danny**: Spirit Resilience +0.21 (+0.39), Witchmail +0.17 (+0.38), Spellbreaker +0.17 (+0.37)
- **Rem**: Debuff Reducer +0.13 (+0.20), Unstoppable +0.12 (+0.24), Spellbreaker +0.03 (+0.23)
- **Silver**: Metal Skin +0.07 (+0.18), Healbane +0.04 (+0.12), Dispel Magic +0.03 (+0.10)
- **Celeste**: Witchmail +0.14 (+0.34), Spirit Resilience +0.09 (+0.26), Plated Armor +0.04 (+0.15)
- **Rat King**: Counterspell -0.01 (+0.03), Return Fire -0.02 (+0.05), Reactive Barrier -0.02 (+0.00)
- **Solomon**: Reactive Barrier +0.03 (+0.05), Counterspell -0.00 (+0.04), Return Fire -0.01 (+0.06)
- **Violet**: Unstoppable +0.09 (+0.21), Witchmail +0.05 (+0.26), Indomitable +0.05 (+0.18)
- **Nurse Harrow**: Dispel Magic +0.08 (+0.15), Healbane +0.07 (+0.15), Divine Barrier +0.02 (+0.11)
- **Baba**: Reactive Barrier -0.01 (+0.01), Counterspell -0.01 (+0.03), Unstoppable -0.02 (+0.10)

## 50,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.116 | +0.036 | +0.119 | Nurse Harrow +0.35, The Doorman +0.22, Lash +0.20 | 18 heroes |
| Indomitable | 6,400 | +0.168 | +0.026 | +0.106 | Wraith +0.45, Sinclair +0.18, The Doorman +0.18 | 2 heroes |
| Dispel Magic | 3,200 | +0.081 | +0.025 | +0.050 | Mirage +0.27, Viscous +0.13, Lash +0.11 | 9 heroes |
| Spellbreaker | 6,400 | +0.158 | +0.025 | +0.177 | Wraith +0.27, Infernus +0.20, Lash +0.16 | 1 heroes |
| Divine Barrier | 6,400 | +0.151 | +0.024 | +0.070 | Nurse Harrow +0.22, Paradox +0.09, Wraith +0.06 | 2 heroes |
| Witchmail | 6,400 | +0.094 | +0.015 | +0.161 | Nurse Harrow +0.20, The Doorman +0.14, Wraith +0.13 | 1 heroes |
| Plated Armor | 6,400 | +0.029 | +0.005 | +0.090 | Holliday +0.18, Wraith +0.13, Vindicta +0.07 | 2 heroes |
| Debuff Reducer | 1,600 | +0.007 | +0.004 | +0.082 | Mo & Krill +0.15, Bebop +0.15, Wraith +0.14 | 0 heroes |
| Bullet Resilience | 3,200 | +0.007 | +0.002 | +0.054 | Holliday +0.15, Paradox +0.10, Venator +0.10 | 1 heroes |
| Healbane | 1,600 | +0.001 | +0.001 | +0.069 | Lady Geist +0.10, Nurse Harrow +0.08, Victor +0.06 | 22 heroes |
| Unstoppable | 6,400 | -0.008 | -0.001 | +0.130 | Haze +0.20, Paradox +0.19, Infernus +0.18 | 6 heroes |
| Reactive Barrier | 1,600 | -0.012 | -0.007 | +0.013 | Drifter +0.10, Deadman Danny +0.05, Nurse Harrow +0.03 | 1 heroes |
| Counterspell | 3,200 | -0.037 | -0.011 | +0.030 | Nurse Harrow +0.09, Abrams +0.06, Paradox +0.04 | 2 heroes |
| Metal Skin | 3,200 | -0.089 | -0.028 | +0.079 | Holliday +0.33, Wraith +0.19, Silver +0.15 | 0 heroes |
| Return Fire | 1,600 | -0.087 | -0.054 | +0.043 | Paradox +0.09, Vindicta +0.07, Haze +0.04 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.20 (+0.38), Unstoppable +0.18 (+0.31), Dispel Magic +0.09 (+0.14)
- **Seven**: Witchmail +0.08 (+0.24), Healbane +0.02 (+0.09), Divine Barrier +0.02 (+0.08)
- **Vindicta**: Bullet Resilience +0.10 (+0.15), Return Fire +0.07 (+0.11), Plated Armor +0.07 (+0.16)
- **Lady Geist**: Spellbreaker +0.11 (+0.29), Healbane +0.10 (+0.17), Witchmail +0.08 (+0.24)
- **Abrams**: Unstoppable +0.09 (+0.22), Spirit Resilience +0.07 (+0.19), Counterspell +0.06 (+0.09)
- **Wraith**: Indomitable +0.45 (+0.55), Spellbreaker +0.27 (+0.45), Metal Skin +0.19 (+0.27)
- **McGinnis**: Dispel Magic +0.02 (+0.07), Witchmail +0.02 (+0.18), Spirit Resilience +0.00 (+0.12)
- **Paradox**: Unstoppable +0.19 (+0.32), Metal Skin +0.14 (+0.22), Witchmail +0.13 (+0.29)
- **Dynamo**: Counterspell -0.01 (+0.02), Healbane -0.01 (+0.06), Reactive Barrier -0.02 (-0.00)
- **Kelvin**: Spirit Resilience +0.15 (+0.27), Dispel Magic +0.01 (+0.07), Counterspell +0.01 (+0.04)
- **Haze**: Unstoppable +0.20 (+0.33), Plated Armor +0.06 (+0.15), Indomitable +0.05 (+0.16)
- **Holliday**: Metal Skin +0.33 (+0.41), Plated Armor +0.18 (+0.27), Bullet Resilience +0.15 (+0.21)
- **Bebop**: Debuff Reducer +0.15 (+0.23), Unstoppable +0.11 (+0.24), Spellbreaker +0.05 (+0.23)
- **Calico**: Spirit Resilience +0.10 (+0.22), Divine Barrier +0.01 (+0.08), Reactive Barrier -0.00 (+0.01)
- **Grey Talon**: Spellbreaker +0.15 (+0.33), Unstoppable +0.11 (+0.24), Debuff Reducer +0.10 (+0.18)
- **Mo & Krill**: Spellbreaker +0.16 (+0.34), Debuff Reducer +0.15 (+0.24), Unstoppable +0.14 (+0.27)
- **Shiv**: Metal Skin +0.08 (+0.16), Bullet Resilience +0.08 (+0.13), Plated Armor +0.03 (+0.12)
- **Ivy**: Indomitable +0.09 (+0.19), Unstoppable +0.08 (+0.21), Reactive Barrier +0.03 (+0.04)
- **Warden**: Debuff Reducer +0.08 (+0.16), Spellbreaker +0.07 (+0.25), Metal Skin +0.04 (+0.12)
- **Yamato**: Healbane +0.04 (+0.11), Witchmail +0.03 (+0.19), Debuff Reducer +0.01 (+0.09)
- **Lash**: Spirit Resilience +0.20 (+0.32), Spellbreaker +0.16 (+0.34), Dispel Magic +0.11 (+0.16)
- **Viscous**: Dispel Magic +0.13 (+0.18), Return Fire +0.01 (+0.05), Divine Barrier +0.01 (+0.08)
- **Pocket**: Counterspell +0.00 (+0.03), Return Fire -0.01 (+0.03), Reactive Barrier -0.01 (+0.00)
- **Mirage**: Dispel Magic +0.27 (+0.32), Unstoppable +0.17 (+0.30), Spellbreaker +0.05 (+0.23)
- **Vyper**: Debuff Reducer +0.13 (+0.21), Spellbreaker +0.11 (+0.29), Unstoppable +0.09 (+0.22)
- **Sinclair**: Indomitable +0.18 (+0.28), Spellbreaker +0.00 (+0.18), Reactive Barrier +0.00 (+0.02)
- **Mina**: Spirit Resilience +0.03 (+0.15), Divine Barrier +0.01 (+0.08), Counterspell -0.00 (+0.03)
- **Drifter**: Spirit Resilience +0.12 (+0.24), Reactive Barrier +0.10 (+0.12), Metal Skin +0.06 (+0.13)
- **Venator**: Bullet Resilience +0.10 (+0.15), Plated Armor +0.04 (+0.13), Return Fire +0.00 (+0.05)
- **Victor**: Spellbreaker +0.07 (+0.25), Healbane +0.06 (+0.13), Spirit Resilience +0.02 (+0.14)
- **Paige**: Divine Barrier +0.02 (+0.09), Counterspell +0.02 (+0.05), Witchmail +0.01 (+0.17)
- **The Doorman**: Spirit Resilience +0.22 (+0.33), Indomitable +0.18 (+0.28), Witchmail +0.14 (+0.30)
- **Billy**: Reactive Barrier +0.02 (+0.04), Counterspell -0.01 (+0.02), Healbane -0.01 (+0.06)
- **Graves**: Witchmail +0.04 (+0.20), Metal Skin +0.03 (+0.11), Return Fire +0.03 (+0.07)
- **Apollo**: Reactive Barrier -0.01 (+0.00), Counterspell -0.02 (+0.01), Healbane -0.02 (+0.05)
- **Deadman Danny**: Spirit Resilience +0.16 (+0.28), Spellbreaker +0.12 (+0.30), Witchmail +0.11 (+0.27)
- **Rem**: Divine Barrier +0.00 (+0.07), Counterspell -0.01 (+0.02), Reactive Barrier -0.01 (+0.00)
- **Silver**: Metal Skin +0.15 (+0.23), Dispel Magic +0.05 (+0.10), Bullet Resilience +0.03 (+0.08)
- **Celeste**: Witchmail +0.13 (+0.29), Dispel Magic +0.04 (+0.09), Healbane +0.03 (+0.10)
- **Rat King**: Return Fire +0.02 (+0.06), Healbane -0.01 (+0.06), Counterspell -0.01 (+0.02)
- **Solomon**: Reactive Barrier +0.03 (+0.04), Counterspell +0.01 (+0.04), Return Fire +0.00 (+0.04)
- **Violet**: Counterspell +0.04 (+0.07), Divine Barrier +0.02 (+0.09), Witchmail +0.02 (+0.18)
- **Nurse Harrow**: Spirit Resilience +0.35 (+0.47), Divine Barrier +0.22 (+0.29), Witchmail +0.20 (+0.36)
- **Baba**: Counterspell -0.01 (+0.02), Reactive Barrier -0.01 (+0.00), Healbane -0.01 (+0.06)
