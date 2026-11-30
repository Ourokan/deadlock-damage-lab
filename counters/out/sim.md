# Counter items in the sim (phantom and up)

Built 2026-11-30T10:45:28Z by `counters/scripts/export_sim.py`. Each hero's most popular real build gets the item added on top and is scored with the overall test (net damage dealt before dying against every hero's typical real build at that net worth; sustain, movement, mechanics and counterplay on). Gain = overall score change, weighted by how often each hero reaches that net worth; the overall score also multiplies in the item's real per-hero win edge (overall_search win_value), so items real buyers lose with score low on Gain even when the sim likes them. *Sim mean* = the same without the win edge (mean of vs over enemies). *Vs enemy* = the change in that one matchup's damage before dying, as a share of the popular build's mean over all matchups (so its enemy-weighted mean is the gain); *lift* = vs enemy minus the item's mean over all enemies.

## 18,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.148 | +0.046 | +0.130 | Deadman Danny +0.24, Lady Geist +0.17, Celeste +0.15 | 0 heroes |
| Divine Barrier | 6,400 | +0.246 | +0.039 | +0.122 | Paradox +0.13, Viscous +0.11, Abrams +0.11 | 0 heroes |
| Dispel Magic | 3,200 | +0.085 | +0.026 | +0.071 | Mirage +0.16, Paradox +0.12, Silver +0.09 | 4 heroes |
| Indomitable | 6,400 | +0.167 | +0.026 | +0.129 | Abrams +0.20, The Doorman +0.20, Wraith +0.16 | 0 heroes |
| Reactive Barrier | 1,600 | +0.040 | +0.025 | +0.036 | Deadman Danny +0.14, Abrams +0.10, Vyper +0.07 | 2 heroes |
| Witchmail | 6,400 | +0.093 | +0.015 | +0.200 | Deadman Danny +0.18, The Doorman +0.13, Celeste +0.12 | 0 heroes |
| Spellbreaker | 6,400 | +0.087 | +0.014 | +0.176 | Lady Geist +0.20, Deadman Danny +0.20, Lash +0.16 | 0 heroes |
| Bullet Resilience | 3,200 | +0.037 | +0.012 | +0.096 | Venator +0.19, Paradox +0.19, Lash +0.06 | 0 heroes |
| Debuff Reducer | 1,600 | +0.018 | +0.011 | +0.070 | Vyper +0.12, Sinclair +0.08, Deadman Danny +0.08 | 0 heroes |
| Healbane | 1,600 | +0.008 | +0.005 | +0.074 | Vyper +0.06, Lady Geist +0.06, Mo & Krill +0.05 | 21 heroes |
| Plated Armor | 6,400 | +0.025 | +0.004 | +0.128 | Deadman Danny +0.29, Paradox +0.15, Wraith +0.14 | 0 heroes |
| Unstoppable | 6,400 | +0.004 | +0.001 | +0.128 | Deadman Danny +0.17, Vyper +0.13, Paradox +0.10 | 0 heroes |
| Counterspell | 3,200 | -0.015 | -0.005 | +0.062 | Paradox +0.06, Vyper +0.06, Deadman Danny +0.05 | 0 heroes |
| Metal Skin | 3,200 | -0.072 | -0.022 | +0.108 | Wraith +0.24, Paradox +0.20, Lash +0.13 | 0 heroes |
| Return Fire | 1,600 | -0.088 | -0.055 | +0.082 | Paradox +0.13, Vyper +0.05, The Doorman +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.06 (+0.13), Unstoppable +0.06 (+0.19), Spellbreaker +0.05 (+0.22)
- **Seven**: Healbane -0.01 (+0.07), Counterspell -0.02 (+0.04), Reactive Barrier -0.02 (+0.02)
- **Vindicta**: Healbane +0.03 (+0.11), Divine Barrier +0.03 (+0.15), Counterspell +0.02 (+0.09)
- **Lady Geist**: Spellbreaker +0.20 (+0.38), Spirit Resilience +0.17 (+0.30), Witchmail +0.08 (+0.28)
- **Abrams**: Indomitable +0.20 (+0.33), Divine Barrier +0.11 (+0.23), Witchmail +0.10 (+0.30)
- **Wraith**: Metal Skin +0.24 (+0.35), Indomitable +0.16 (+0.29), Spellbreaker +0.15 (+0.33)
- **McGinnis**: Spirit Resilience +0.04 (+0.17), Healbane +0.03 (+0.10), Counterspell +0.02 (+0.09)
- **Paradox**: Metal Skin +0.20 (+0.30), Bullet Resilience +0.19 (+0.28), Indomitable +0.15 (+0.28)
- **Dynamo**: Healbane +0.01 (+0.08), Counterspell -0.02 (+0.04), Reactive Barrier -0.02 (+0.01)
- **Kelvin**: Healbane +0.03 (+0.11), Witchmail -0.00 (+0.20), Counterspell -0.00 (+0.06)
- **Haze**: Indomitable +0.13 (+0.26), Unstoppable +0.09 (+0.22), Plated Armor +0.05 (+0.18)
- **Holliday**: Debuff Reducer +0.07 (+0.14), Spellbreaker +0.05 (+0.23), Unstoppable +0.05 (+0.18)
- **Bebop**: Healbane +0.01 (+0.09), Counterspell -0.00 (+0.06), Divine Barrier -0.00 (+0.12)
- **Calico**: Spellbreaker +0.10 (+0.27), Divine Barrier +0.09 (+0.21), Spirit Resilience +0.06 (+0.19)
- **Grey Talon**: Unstoppable +0.08 (+0.21), Spellbreaker +0.06 (+0.24), Debuff Reducer +0.05 (+0.12)
- **Mo & Krill**: Spellbreaker +0.09 (+0.27), Unstoppable +0.07 (+0.20), Witchmail +0.07 (+0.27)
- **Shiv**: Return Fire +0.00 (+0.08), Healbane +0.00 (+0.07), Bullet Resilience -0.00 (+0.10)
- **Ivy**: Indomitable +0.07 (+0.20), Unstoppable +0.04 (+0.17), Debuff Reducer +0.02 (+0.09)
- **Warden**: Return Fire +0.00 (+0.09), Debuff Reducer +0.00 (+0.07), Counterspell -0.01 (+0.06)
- **Yamato**: Witchmail +0.04 (+0.24), Healbane +0.04 (+0.11), Spellbreaker +0.04 (+0.21)
- **Lash**: Spellbreaker +0.16 (+0.34), Spirit Resilience +0.14 (+0.27), Metal Skin +0.13 (+0.24)
- **Viscous**: Divine Barrier +0.11 (+0.23), Metal Skin +0.03 (+0.14), Counterspell +0.03 (+0.09)
- **Pocket**: Witchmail +0.07 (+0.27), Spirit Resilience +0.06 (+0.19), Dispel Magic +0.06 (+0.13)
- **Mirage**: Dispel Magic +0.16 (+0.23), Metal Skin +0.08 (+0.19), Spirit Resilience +0.07 (+0.20)
- **Vyper**: Spellbreaker +0.13 (+0.30), Unstoppable +0.13 (+0.25), Debuff Reducer +0.12 (+0.18)
- **Sinclair**: Indomitable +0.11 (+0.24), Spellbreaker +0.10 (+0.28), Unstoppable +0.09 (+0.22)
- **Mina**: Return Fire +0.02 (+0.10), Counterspell +0.00 (+0.06), Witchmail -0.01 (+0.19)
- **Drifter**: Healbane +0.01 (+0.09), Return Fire +0.01 (+0.09), Counterspell +0.01 (+0.07)
- **Venator**: Bullet Resilience +0.19 (+0.29), Unstoppable +0.06 (+0.19), Debuff Reducer +0.05 (+0.12)
- **Victor**: Spirit Resilience +0.13 (+0.26), Spellbreaker +0.10 (+0.27), Dispel Magic +0.00 (+0.07)
- **Paige**: Reactive Barrier +0.01 (+0.04), Divine Barrier +0.00 (+0.12), Return Fire -0.00 (+0.08)
- **The Doorman**: Indomitable +0.20 (+0.33), Spirit Resilience +0.14 (+0.27), Spellbreaker +0.13 (+0.30)
- **Billy**: Spirit Resilience +0.02 (+0.14), Plated Armor +0.00 (+0.13), Counterspell +0.00 (+0.07)
- **Graves**: Witchmail +0.06 (+0.26), Reactive Barrier +0.03 (+0.07), Counterspell +0.03 (+0.09)
- **Apollo**: Healbane -0.04 (+0.04), Reactive Barrier -0.04 (-0.00), Debuff Reducer -0.11 (-0.04)
- **Deadman Danny**: Plated Armor +0.29 (+0.42), Spirit Resilience +0.24 (+0.37), Spellbreaker +0.20 (+0.37)
- **Rem**: Counterspell -0.01 (+0.05), Reactive Barrier -0.02 (+0.01), Debuff Reducer -0.03 (+0.04)
- **Silver**: Dispel Magic +0.09 (+0.17), Reactive Barrier +0.03 (+0.07), Debuff Reducer -0.00 (+0.07)
- **Celeste**: Spirit Resilience +0.15 (+0.27), Witchmail +0.12 (+0.32), Plated Armor +0.05 (+0.18)
- **Rat King**: Return Fire +0.01 (+0.09), Counterspell +0.00 (+0.06), Bullet Resilience -0.01 (+0.09)
- **Solomon**: Reactive Barrier -0.01 (+0.03), Healbane -0.01 (+0.06), Counterspell -0.01 (+0.05)
- **Violet**: Unstoppable +0.03 (+0.16), Return Fire +0.03 (+0.11), Healbane +0.00 (+0.08)
- **Nurse Harrow**: Counterspell +0.04 (+0.11), Witchmail +0.04 (+0.24), Healbane +0.03 (+0.10)
- **Baba**: Reactive Barrier -0.01 (+0.03), Counterspell -0.01 (+0.05), Unstoppable -0.01 (+0.11)

## 27,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.147 | +0.046 | +0.142 | Lash +0.39, Lady Geist +0.18, Graves +0.15 | 10 heroes |
| Divine Barrier | 6,400 | +0.204 | +0.032 | +0.100 | Lash +0.24, Abrams +0.12, Graves +0.09 | 1 heroes |
| Indomitable | 6,400 | +0.165 | +0.026 | +0.113 | Wraith +0.25, Abrams +0.23, Sinclair +0.16 | 0 heroes |
| Dispel Magic | 3,200 | +0.080 | +0.025 | +0.060 | Abrams +0.16, Mirage +0.13, Paradox +0.11 | 8 heroes |
| Spellbreaker | 6,400 | +0.131 | +0.020 | +0.168 | Lash +0.33, Lady Geist +0.15, Wraith +0.14 | 0 heroes |
| Witchmail | 6,400 | +0.113 | +0.018 | +0.187 | Lash +0.28, Graves +0.16, Wraith +0.14 | 0 heroes |
| Reactive Barrier | 1,600 | +0.027 | +0.017 | +0.025 | Abrams +0.13, Graves +0.11, Deadman Danny +0.08 | 3 heroes |
| Plated Armor | 6,400 | +0.041 | +0.006 | +0.105 | Paradox +0.13, Lash +0.12, Abrams +0.09 | 0 heroes |
| Bullet Resilience | 3,200 | +0.019 | +0.006 | +0.078 | Venator +0.18, Paradox +0.15, Lash +0.13 | 1 heroes |
| Healbane | 1,600 | +0.007 | +0.004 | +0.070 | Lady Geist +0.08, Yamato +0.06, Lash +0.06 | 21 heroes |
| Debuff Reducer | 1,600 | +0.005 | +0.003 | +0.065 | Rem +0.14, Vyper +0.09, Wraith +0.08 | 0 heroes |
| Unstoppable | 6,400 | -0.017 | -0.003 | +0.110 | Abrams +0.19, Rem +0.13, Mo & Krill +0.11 | 0 heroes |
| Counterspell | 3,200 | -0.026 | -0.008 | +0.041 | Lash +0.08, Abrams +0.04, Paradox +0.02 | 2 heroes |
| Metal Skin | 3,200 | -0.085 | -0.026 | +0.095 | Wraith +0.21, Paradox +0.17, Graves +0.16 | 0 heroes |
| Return Fire | 1,600 | -0.093 | -0.058 | +0.067 | Paradox +0.08, Lash +0.08, Graves +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.07 (+0.23), Unstoppable +0.06 (+0.17), Dispel Magic +0.05 (+0.11)
- **Seven**: Witchmail +0.02 (+0.20), Healbane -0.01 (+0.06), Counterspell -0.02 (+0.02)
- **Vindicta**: Healbane +0.05 (+0.12), Divine Barrier +0.04 (+0.14), Return Fire +0.04 (+0.10)
- **Lady Geist**: Spirit Resilience +0.18 (+0.32), Spellbreaker +0.15 (+0.32), Healbane +0.08 (+0.15)
- **Abrams**: Indomitable +0.23 (+0.35), Unstoppable +0.19 (+0.30), Dispel Magic +0.16 (+0.22)
- **Wraith**: Indomitable +0.25 (+0.36), Metal Skin +0.21 (+0.31), Spellbreaker +0.14 (+0.31)
- **McGinnis**: Spirit Resilience +0.07 (+0.21), Healbane +0.01 (+0.08), Dispel Magic +0.00 (+0.06)
- **Paradox**: Metal Skin +0.17 (+0.27), Bullet Resilience +0.15 (+0.23), Indomitable +0.13 (+0.25)
- **Dynamo**: Healbane +0.01 (+0.08), Counterspell -0.02 (+0.02), Reactive Barrier -0.02 (+0.00)
- **Kelvin**: Spirit Resilience +0.01 (+0.16), Dispel Magic +0.01 (+0.07), Counterspell +0.00 (+0.04)
- **Haze**: Indomitable +0.12 (+0.24), Plated Armor +0.08 (+0.19), Unstoppable +0.08 (+0.19)
- **Holliday**: Plated Armor +0.06 (+0.16), Debuff Reducer +0.05 (+0.11), Bullet Resilience +0.03 (+0.11)
- **Bebop**: Healbane +0.00 (+0.07), Counterspell -0.01 (+0.03), Reactive Barrier -0.02 (+0.01)
- **Calico**: Counterspell +0.00 (+0.04), Divine Barrier +0.00 (+0.10), Reactive Barrier -0.00 (+0.02)
- **Grey Talon**: Unstoppable +0.08 (+0.19), Debuff Reducer +0.06 (+0.12), Spellbreaker +0.04 (+0.21)
- **Mo & Krill**: Unstoppable +0.11 (+0.22), Spellbreaker +0.11 (+0.28), Debuff Reducer +0.06 (+0.12)
- **Shiv**: Bullet Resilience +0.04 (+0.12), Metal Skin +0.02 (+0.12), Plated Armor +0.02 (+0.12)
- **Ivy**: Indomitable +0.03 (+0.14), Bullet Resilience +0.02 (+0.10), Metal Skin +0.01 (+0.11)
- **Warden**: Plated Armor +0.02 (+0.12), Metal Skin +0.01 (+0.10), Return Fire +0.01 (+0.07)
- **Yamato**: Spellbreaker +0.08 (+0.24), Spirit Resilience +0.08 (+0.22), Witchmail +0.07 (+0.26)
- **Lash**: Spirit Resilience +0.39 (+0.53), Spellbreaker +0.33 (+0.49), Witchmail +0.28 (+0.46)
- **Viscous**: Divine Barrier +0.03 (+0.13), Metal Skin -0.01 (+0.09), Bullet Resilience -0.01 (+0.07)
- **Pocket**: Spirit Resilience +0.02 (+0.17), Witchmail +0.00 (+0.19), Counterspell -0.01 (+0.03)
- **Mirage**: Dispel Magic +0.13 (+0.19), Metal Skin +0.04 (+0.13), Spirit Resilience +0.04 (+0.18)
- **Vyper**: Spellbreaker +0.12 (+0.29), Debuff Reducer +0.09 (+0.16), Unstoppable +0.07 (+0.18)
- **Sinclair**: Indomitable +0.16 (+0.28), Unstoppable +0.09 (+0.20), Spellbreaker +0.07 (+0.24)
- **Mina**: Return Fire +0.03 (+0.09), Witchmail +0.02 (+0.21), Plated Armor +0.02 (+0.12)
- **Drifter**: Healbane +0.03 (+0.10), Counterspell +0.01 (+0.05), Reactive Barrier +0.00 (+0.03)
- **Venator**: Bullet Resilience +0.18 (+0.26), Unstoppable +0.07 (+0.18), Debuff Reducer +0.07 (+0.14)
- **Victor**: Spellbreaker +0.07 (+0.24), Spirit Resilience +0.07 (+0.21), Healbane +0.00 (+0.07)
- **Paige**: Counterspell -0.00 (+0.04), Divine Barrier -0.02 (+0.08), Healbane -0.02 (+0.05)
- **The Doorman**: Indomitable +0.15 (+0.26), Spirit Resilience +0.09 (+0.23), Spellbreaker +0.07 (+0.24)
- **Billy**: Healbane +0.01 (+0.08), Counterspell -0.01 (+0.03), Reactive Barrier -0.01 (+0.01)
- **Graves**: Witchmail +0.16 (+0.35), Metal Skin +0.16 (+0.26), Spirit Resilience +0.15 (+0.30)
- **Apollo**: Reactive Barrier -0.02 (+0.01), Counterspell -0.02 (+0.02), Healbane -0.02 (+0.05)
- **Deadman Danny**: Witchmail +0.08 (+0.27), Spirit Resilience +0.08 (+0.22), Reactive Barrier +0.08 (+0.10)
- **Rem**: Debuff Reducer +0.14 (+0.20), Unstoppable +0.13 (+0.24), Spellbreaker +0.06 (+0.22)
- **Silver**: Dispel Magic +0.07 (+0.13), Reactive Barrier +0.04 (+0.07), Metal Skin +0.02 (+0.12)
- **Celeste**: Witchmail +0.12 (+0.31), Spirit Resilience +0.12 (+0.26), Healbane +0.04 (+0.11)
- **Rat King**: Counterspell -0.01 (+0.03), Return Fire -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)
- **Solomon**: Counterspell -0.02 (+0.02), Reactive Barrier -0.03 (-0.00), Return Fire -0.05 (+0.02)
- **Violet**: Unstoppable +0.09 (+0.20), Indomitable +0.06 (+0.17), Divine Barrier +0.03 (+0.13)
- **Nurse Harrow**: Spirit Resilience +0.12 (+0.26), Divine Barrier +0.02 (+0.12), Healbane +0.02 (+0.09)
- **Baba**: Unstoppable +0.02 (+0.13), Debuff Reducer +0.01 (+0.07), Reactive Barrier +0.01 (+0.03)

## 37,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.156 | +0.049 | +0.174 | Lash +0.44, Deadman Danny +0.20, Graves +0.17 | 12 heroes |
| Divine Barrier | 6,400 | +0.180 | +0.028 | +0.104 | Lash +0.27, Graves +0.12, Viscous +0.10 | 2 heroes |
| Dispel Magic | 3,200 | +0.087 | +0.027 | +0.063 | Mirage +0.28, Lash +0.12, Paradox +0.09 | 10 heroes |
| Indomitable | 6,400 | +0.170 | +0.027 | +0.126 | Wraith +0.27, Haze +0.17, The Doorman +0.16 | 0 heroes |
| Spellbreaker | 6,400 | +0.161 | +0.025 | +0.207 | Lash +0.38, Deadman Danny +0.14, Mina +0.14 | 0 heroes |
| Witchmail | 6,400 | +0.110 | +0.017 | +0.202 | Lash +0.29, Graves +0.18, Deadman Danny +0.15 | 0 heroes |
| Debuff Reducer | 1,600 | +0.013 | +0.008 | +0.077 | Bebop +0.15, Grey Talon +0.12, Yamato +0.08 | 0 heroes |
| Plated Armor | 6,400 | +0.043 | +0.007 | +0.105 | Holliday +0.14, Lash +0.10, Haze +0.09 | 0 heroes |
| Bullet Resilience | 3,200 | +0.020 | +0.006 | +0.077 | Venator +0.18, Lash +0.14, Vindicta +0.09 | 1 heroes |
| Healbane | 1,600 | +0.005 | +0.004 | +0.076 | Mo & Krill +0.09, Lady Geist +0.08, Yamato +0.08 | 26 heroes |
| Reactive Barrier | 1,600 | +0.003 | +0.002 | +0.027 | Deadman Danny +0.15, Grey Talon +0.06, Silver +0.06 | 2 heroes |
| Unstoppable | 6,400 | -0.008 | -0.001 | +0.123 | Deadman Danny +0.13, Bebop +0.12, Mo & Krill +0.11 | 1 heroes |
| Counterspell | 3,200 | -0.027 | -0.009 | +0.040 | Lash +0.05, Paradox +0.03, Yamato +0.03 | 1 heroes |
| Metal Skin | 3,200 | -0.074 | -0.023 | +0.113 | Wraith +0.27, Lash +0.20, Graves +0.14 | 0 heroes |
| Return Fire | 1,600 | -0.085 | -0.053 | +0.064 | Holliday +0.12, Paradox +0.08, Vindicta +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Dispel Magic +0.08 (+0.14), Spellbreaker +0.06 (+0.27), Unstoppable +0.06 (+0.18)
- **Seven**: Witchmail +0.00 (+0.21), Healbane +0.00 (+0.08), Counterspell -0.01 (+0.03)
- **Vindicta**: Bullet Resilience +0.09 (+0.17), Plated Armor +0.06 (+0.17), Healbane +0.05 (+0.13)
- **Lady Geist**: Spellbreaker +0.09 (+0.29), Healbane +0.08 (+0.16), Spirit Resilience +0.06 (+0.24)
- **Abrams**: Unstoppable +0.08 (+0.20), Dispel Magic +0.05 (+0.11), Healbane +0.03 (+0.10)
- **Wraith**: Indomitable +0.27 (+0.40), Metal Skin +0.27 (+0.38), Spellbreaker +0.14 (+0.34)
- **McGinnis**: Spirit Resilience +0.05 (+0.22), Witchmail +0.02 (+0.22), Dispel Magic +0.02 (+0.08)
- **Paradox**: Dispel Magic +0.09 (+0.15), Indomitable +0.08 (+0.21), Return Fire +0.08 (+0.14)
- **Dynamo**: Counterspell -0.02 (+0.02), Healbane -0.02 (+0.05), Reactive Barrier -0.03 (-0.00)
- **Kelvin**: Healbane +0.04 (+0.12), Counterspell +0.02 (+0.06), Spirit Resilience +0.01 (+0.19)
- **Haze**: Indomitable +0.17 (+0.30), Plated Armor +0.09 (+0.19), Bullet Resilience +0.09 (+0.16)
- **Holliday**: Plated Armor +0.14 (+0.24), Return Fire +0.12 (+0.18), Metal Skin +0.11 (+0.22)
- **Bebop**: Debuff Reducer +0.15 (+0.23), Unstoppable +0.12 (+0.24), Spellbreaker +0.07 (+0.28)
- **Calico**: Spirit Resilience +0.10 (+0.27), Divine Barrier +0.09 (+0.19), Dispel Magic +0.04 (+0.10)
- **Grey Talon**: Debuff Reducer +0.12 (+0.20), Unstoppable +0.11 (+0.23), Spellbreaker +0.11 (+0.31)
- **Mo & Krill**: Unstoppable +0.11 (+0.24), Spellbreaker +0.10 (+0.31), Healbane +0.09 (+0.16)
- **Shiv**: Bullet Resilience +0.05 (+0.12), Reactive Barrier +0.04 (+0.07), Return Fire +0.03 (+0.10)
- **Ivy**: Reactive Barrier -0.00 (+0.02), Healbane -0.01 (+0.07), Bullet Resilience -0.01 (+0.07)
- **Warden**: Metal Skin +0.04 (+0.15), Dispel Magic +0.04 (+0.10), Return Fire +0.01 (+0.08)
- **Yamato**: Debuff Reducer +0.08 (+0.16), Healbane +0.08 (+0.15), Witchmail +0.07 (+0.28)
- **Lash**: Spirit Resilience +0.44 (+0.61), Spellbreaker +0.38 (+0.58), Witchmail +0.29 (+0.49)
- **Viscous**: Spirit Resilience +0.12 (+0.29), Divine Barrier +0.10 (+0.20), Plated Armor +0.04 (+0.14)
- **Pocket**: Spirit Resilience +0.04 (+0.21), Dispel Magic -0.00 (+0.06), Counterspell -0.01 (+0.03)
- **Mirage**: Dispel Magic +0.28 (+0.34), Metal Skin +0.02 (+0.13), Healbane +0.01 (+0.09)
- **Vyper**: Unstoppable +0.08 (+0.20), Spellbreaker +0.06 (+0.27), Debuff Reducer +0.06 (+0.13)
- **Sinclair**: Indomitable +0.14 (+0.26), Debuff Reducer +0.05 (+0.12), Unstoppable +0.05 (+0.17)
- **Mina**: Spirit Resilience +0.17 (+0.35), Spellbreaker +0.14 (+0.35), Witchmail +0.13 (+0.33)
- **Drifter**: Witchmail +0.06 (+0.27), Spirit Resilience +0.05 (+0.23), Bullet Resilience +0.00 (+0.08)
- **Venator**: Bullet Resilience +0.18 (+0.26), Debuff Reducer +0.06 (+0.14), Unstoppable +0.04 (+0.16)
- **Victor**: Spirit Resilience +0.04 (+0.21), Healbane +0.01 (+0.09), Spellbreaker +0.00 (+0.21)
- **Paige**: Counterspell +0.00 (+0.04), Reactive Barrier -0.01 (+0.02), Divine Barrier -0.01 (+0.09)
- **The Doorman**: Indomitable +0.16 (+0.29), Spirit Resilience +0.16 (+0.33), Witchmail +0.07 (+0.28)
- **Billy**: Reactive Barrier +0.02 (+0.05), Counterspell +0.01 (+0.05), Healbane +0.00 (+0.08)
- **Graves**: Witchmail +0.18 (+0.39), Spirit Resilience +0.17 (+0.35), Metal Skin +0.14 (+0.25)
- **Apollo**: Return Fire +0.04 (+0.10), Debuff Reducer +0.02 (+0.10), Bullet Resilience -0.00 (+0.08)
- **Deadman Danny**: Spirit Resilience +0.20 (+0.38), Witchmail +0.15 (+0.35), Reactive Barrier +0.15 (+0.18)
- **Rem**: Debuff Reducer +0.08 (+0.16), Unstoppable +0.08 (+0.21), Spellbreaker -0.01 (+0.20)
- **Silver**: Dispel Magic +0.07 (+0.13), Reactive Barrier +0.06 (+0.09), Metal Skin +0.06 (+0.17)
- **Celeste**: Witchmail +0.08 (+0.28), Spirit Resilience +0.06 (+0.23), Plated Armor +0.02 (+0.13)
- **Rat King**: Return Fire +0.00 (+0.07), Counterspell -0.01 (+0.03), Healbane -0.02 (+0.05)
- **Solomon**: Reactive Barrier +0.03 (+0.05), Counterspell +0.01 (+0.05), Healbane -0.00 (+0.07)
- **Violet**: Unstoppable +0.07 (+0.19), Indomitable +0.05 (+0.18), Witchmail +0.05 (+0.25)
- **Nurse Harrow**: Healbane +0.03 (+0.11), Divine Barrier +0.01 (+0.11), Counterspell -0.00 (+0.04)
- **Baba**: Counterspell -0.00 (+0.04), Reactive Barrier -0.01 (+0.02), Unstoppable -0.01 (+0.11)

## 50,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.127 | +0.040 | +0.139 | Lash +0.29, The Doorman +0.23, Deadman Danny +0.21 | 17 heroes |
| Indomitable | 6,400 | +0.166 | +0.026 | +0.106 | Wraith +0.35, The Doorman +0.21, Sinclair +0.21 | 3 heroes |
| Dispel Magic | 3,200 | +0.080 | +0.025 | +0.047 | Mirage +0.20, Infernus +0.09, Paradox +0.08 | 9 heroes |
| Spellbreaker | 6,400 | +0.155 | +0.024 | +0.168 | Grey Talon +0.22, Lash +0.20, Wraith +0.20 | 1 heroes |
| Divine Barrier | 6,400 | +0.152 | +0.024 | +0.073 | Lash +0.14, Viscous +0.11, Paradox +0.09 | 2 heroes |
| Witchmail | 6,400 | +0.099 | +0.015 | +0.167 | Celeste +0.22, Lash +0.19, The Doorman +0.16 | 1 heroes |
| Plated Armor | 6,400 | +0.029 | +0.004 | +0.086 | Holliday +0.19, Vindicta +0.08, Wraith +0.07 | 3 heroes |
| Bullet Resilience | 3,200 | +0.003 | +0.001 | +0.049 | Holliday +0.16, Venator +0.12, Paradox +0.10 | 1 heroes |
| Debuff Reducer | 1,600 | +0.001 | +0.001 | +0.069 | Grey Talon +0.18, Rem +0.15, Vyper +0.13 | 0 heroes |
| Unstoppable | 6,400 | -0.008 | -0.001 | +0.129 | Haze +0.21, Paradox +0.20, Infernus +0.19 | 5 heroes |
| Healbane | 1,600 | -0.002 | -0.002 | +0.062 | Lady Geist +0.10, Victor +0.05, Nurse Harrow +0.05 | 23 heroes |
| Reactive Barrier | 1,600 | -0.015 | -0.009 | +0.008 | Deadman Danny +0.08, Ivy +0.04, Solomon +0.03 | 1 heroes |
| Counterspell | 3,200 | -0.034 | -0.011 | +0.033 | Abrams +0.08, McGinnis +0.05, Vindicta +0.04 | 1 heroes |
| Metal Skin | 3,200 | -0.088 | -0.027 | +0.083 | Holliday +0.31, Wraith +0.19, Lash +0.15 | 0 heroes |
| Return Fire | 1,600 | -0.089 | -0.055 | +0.040 | Paradox +0.09, Vindicta +0.06, Graves +0.04 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Unstoppable +0.19 (+0.32), Spellbreaker +0.17 (+0.34), Dispel Magic +0.09 (+0.14)
- **Seven**: Dispel Magic +0.03 (+0.08), Witchmail +0.02 (+0.18), Plated Armor +0.01 (+0.10)
- **Vindicta**: Bullet Resilience +0.10 (+0.14), Divine Barrier +0.08 (+0.15), Plated Armor +0.08 (+0.16)
- **Lady Geist**: Healbane +0.10 (+0.16), Spirit Resilience +0.10 (+0.23), Spellbreaker +0.07 (+0.24)
- **Abrams**: Unstoppable +0.11 (+0.24), Counterspell +0.08 (+0.11), Spirit Resilience +0.05 (+0.19)
- **Wraith**: Indomitable +0.35 (+0.46), Spellbreaker +0.20 (+0.37), Metal Skin +0.19 (+0.27)
- **McGinnis**: Spirit Resilience +0.09 (+0.23), Dispel Magic +0.07 (+0.11), Witchmail +0.05 (+0.22)
- **Paradox**: Unstoppable +0.20 (+0.33), Witchmail +0.13 (+0.30), Metal Skin +0.11 (+0.20)
- **Dynamo**: Healbane -0.01 (+0.06), Counterspell -0.01 (+0.02), Reactive Barrier -0.01 (-0.00)
- **Kelvin**: Spirit Resilience +0.10 (+0.24), Counterspell +0.01 (+0.04), Dispel Magic -0.00 (+0.05)
- **Haze**: Unstoppable +0.21 (+0.34), Indomitable +0.05 (+0.15), Return Fire +0.02 (+0.06)
- **Holliday**: Metal Skin +0.31 (+0.39), Plated Armor +0.19 (+0.28), Bullet Resilience +0.16 (+0.21)
- **Bebop**: Healbane +0.03 (+0.09), Reactive Barrier +0.01 (+0.02), Counterspell -0.00 (+0.03)
- **Calico**: Spirit Resilience +0.09 (+0.23), Divine Barrier +0.02 (+0.09), Reactive Barrier +0.00 (+0.01)
- **Grey Talon**: Spellbreaker +0.22 (+0.39), Unstoppable +0.18 (+0.31), Debuff Reducer +0.18 (+0.25)
- **Mo & Krill**: Spellbreaker +0.10 (+0.26), Indomitable +0.08 (+0.19), Unstoppable +0.08 (+0.21)
- **Shiv**: Bullet Resilience +0.08 (+0.13), Metal Skin +0.07 (+0.15), Plated Armor +0.05 (+0.14)
- **Ivy**: Indomitable +0.10 (+0.21), Unstoppable +0.10 (+0.23), Debuff Reducer +0.04 (+0.11)
- **Warden**: Spirit Resilience +0.04 (+0.18), Witchmail +0.04 (+0.20), Return Fire +0.03 (+0.07)
- **Yamato**: Spirit Resilience +0.05 (+0.19), Healbane +0.04 (+0.10), Spellbreaker +0.04 (+0.21)
- **Lash**: Spirit Resilience +0.29 (+0.43), Spellbreaker +0.20 (+0.37), Witchmail +0.19 (+0.35)
- **Viscous**: Spirit Resilience +0.18 (+0.32), Divine Barrier +0.11 (+0.18), Witchmail +0.07 (+0.24)
- **Pocket**: Reactive Barrier -0.00 (+0.00), Return Fire -0.01 (+0.03), Counterspell -0.01 (+0.02)
- **Mirage**: Dispel Magic +0.20 (+0.25), Spellbreaker +0.06 (+0.22), Unstoppable -0.00 (+0.13)
- **Vyper**: Debuff Reducer +0.13 (+0.20), Spellbreaker +0.11 (+0.28), Unstoppable +0.09 (+0.21)
- **Sinclair**: Indomitable +0.21 (+0.31), Spellbreaker +0.02 (+0.19), Reactive Barrier +0.01 (+0.02)
- **Mina**: Divine Barrier +0.00 (+0.07), Counterspell -0.00 (+0.03), Dispel Magic -0.00 (+0.04)
- **Drifter**: Spirit Resilience +0.07 (+0.21), Witchmail +0.04 (+0.21), Return Fire +0.01 (+0.06)
- **Venator**: Bullet Resilience +0.12 (+0.17), Plated Armor +0.04 (+0.13), Debuff Reducer -0.01 (+0.06)
- **Victor**: Spellbreaker +0.09 (+0.26), Healbane +0.05 (+0.11), Spirit Resilience +0.02 (+0.16)
- **Paige**: Divine Barrier +0.02 (+0.09), Counterspell +0.02 (+0.05), Witchmail +0.01 (+0.17)
- **The Doorman**: Spirit Resilience +0.23 (+0.37), Indomitable +0.21 (+0.31), Witchmail +0.16 (+0.33)
- **Billy**: Spirit Resilience +0.03 (+0.17), Reactive Barrier +0.01 (+0.02), Counterspell -0.00 (+0.03)
- **Graves**: Witchmail +0.06 (+0.22), Return Fire +0.04 (+0.08), Spirit Resilience +0.03 (+0.17)
- **Apollo**: Counterspell +0.01 (+0.04), Reactive Barrier -0.01 (+0.00), Bullet Resilience -0.01 (+0.04)
- **Deadman Danny**: Spirit Resilience +0.21 (+0.35), Spellbreaker +0.17 (+0.34), Witchmail +0.13 (+0.29)
- **Rem**: Debuff Reducer +0.15 (+0.22), Unstoppable +0.10 (+0.23), Spellbreaker +0.07 (+0.23)
- **Silver**: Dispel Magic +0.06 (+0.11), Bullet Resilience +0.02 (+0.07), Reactive Barrier +0.01 (+0.02)
- **Celeste**: Witchmail +0.22 (+0.39), Plated Armor +0.07 (+0.15), Metal Skin +0.06 (+0.14)
- **Rat King**: Return Fire +0.01 (+0.05), Healbane -0.00 (+0.06), Reactive Barrier -0.01 (+0.00)
- **Solomon**: Reactive Barrier +0.03 (+0.04), Counterspell +0.01 (+0.04), Return Fire -0.00 (+0.04)
- **Violet**: Unstoppable +0.02 (+0.15), Counterspell +0.02 (+0.05), Return Fire +0.02 (+0.06)
- **Nurse Harrow**: Spirit Resilience +0.15 (+0.29), Divine Barrier +0.06 (+0.13), Healbane +0.05 (+0.11)
- **Baba**: Reactive Barrier +0.00 (+0.01), Counterspell -0.01 (+0.02), Healbane -0.01 (+0.05)
