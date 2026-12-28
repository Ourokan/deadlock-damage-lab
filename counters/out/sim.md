# Counter items in the sim (phantom and up)

Built 2026-12-28T04:29:02Z by `counters/scripts/export_sim.py`. Each hero's most popular real build gets the item added on top and is scored with the overall test (net damage dealt before dying against every hero's typical real build at that net worth; sustain, movement, mechanics and counterplay on). Gain = overall score change, weighted by how often each hero reaches that net worth; the overall score also multiplies in the item's real per-hero win edge (overall_search win_value), so items real buyers lose with score low on Gain even when the sim likes them. *Sim mean* = the same without the win edge (mean of vs over enemies). *Vs enemy* = the change in that one matchup's damage before dying, as a share of the popular build's mean over all matchups (so its enemy-weighted mean is the gain); *lift* = vs enemy minus the item's mean over all enemies.

## 18,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.160 | +0.050 | +0.138 | Lash +0.22, Lady Geist +0.18, Deadman Danny +0.16 | 0 heroes |
| Divine Barrier | 6,400 | +0.244 | +0.039 | +0.138 | Lash +0.14, Paradox +0.12, The Doorman +0.11 | 0 heroes |
| Reactive Barrier | 1,600 | +0.048 | +0.030 | +0.055 | Grey Talon +0.13, Deadman Danny +0.13, Graves +0.11 | 2 heroes |
| Dispel Magic | 3,200 | +0.093 | +0.029 | +0.091 | Mirage +0.22, Lash +0.13, Silver +0.11 | 5 heroes |
| Indomitable | 6,400 | +0.179 | +0.028 | +0.143 | The Doorman +0.21, Abrams +0.21, Haze +0.16 | 0 heroes |
| Debuff Reducer | 1,600 | +0.034 | +0.021 | +0.091 | Vyper +0.15, Grey Talon +0.10, Paige +0.08 | 0 heroes |
| Witchmail | 6,400 | +0.109 | +0.017 | +0.215 | Lash +0.21, Celeste +0.15, Graves +0.14 | 0 heroes |
| Bullet Resilience | 3,200 | +0.050 | +0.015 | +0.116 | Venator +0.26, Paradox +0.19, Lash +0.12 | 1 heroes |
| Spellbreaker | 6,400 | +0.099 | +0.015 | +0.190 | Lash +0.24, Lady Geist +0.23, Apollo +0.15 | 0 heroes |
| Healbane | 1,600 | +0.023 | +0.015 | +0.097 | Lash +0.13, Graves +0.09, Mo & Krill +0.08 | 17 heroes |
| Plated Armor | 6,400 | +0.025 | +0.004 | +0.140 | Deadman Danny +0.16, Paradox +0.15, Wraith +0.13 | 0 heroes |
| Unstoppable | 6,400 | +0.016 | +0.003 | +0.143 | Grey Talon +0.15, Vyper +0.15, Haze +0.11 | 0 heroes |
| Counterspell | 3,200 | -0.012 | -0.004 | +0.085 | Lash +0.11, Graves +0.08, Grey Talon +0.07 | 1 heroes |
| Metal Skin | 3,200 | -0.065 | -0.020 | +0.124 | Wraith +0.25, Paradox +0.22, Lash +0.17 | 0 heroes |
| Return Fire | 1,600 | -0.079 | -0.049 | +0.097 | Lash +0.10, Paradox +0.09, Graves +0.09 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Unstoppable +0.05 (+0.19), Dispel Magic +0.04 (+0.14), Spirit Resilience +0.03 (+0.17)
- **Seven**: Reactive Barrier -0.03 (+0.03), Counterspell -0.03 (+0.06), Healbane -0.04 (+0.06)
- **Vindicta**: Divine Barrier +0.01 (+0.15), Return Fire +0.00 (+0.10), Witchmail +0.00 (+0.22)
- **Lady Geist**: Spellbreaker +0.23 (+0.42), Spirit Resilience +0.18 (+0.32), Witchmail +0.10 (+0.32)
- **Abrams**: Indomitable +0.21 (+0.35), Divine Barrier +0.10 (+0.24), Spirit Resilience +0.07 (+0.21)
- **Wraith**: Metal Skin +0.25 (+0.37), Indomitable +0.15 (+0.29), Plated Armor +0.13 (+0.27)
- **McGinnis**: Healbane +0.03 (+0.13), Counterspell -0.01 (+0.08), Reactive Barrier -0.02 (+0.04)
- **Paradox**: Metal Skin +0.22 (+0.35), Bullet Resilience +0.19 (+0.30), Indomitable +0.15 (+0.29)
- **Dynamo**: Healbane +0.02 (+0.12), Reactive Barrier -0.03 (+0.02), Counterspell -0.03 (+0.05)
- **Kelvin**: Witchmail +0.01 (+0.23), Spirit Resilience +0.01 (+0.15), Healbane +0.00 (+0.10)
- **Haze**: Indomitable +0.16 (+0.30), Unstoppable +0.11 (+0.25), Plated Armor +0.07 (+0.21)
- **Holliday**: Spellbreaker +0.08 (+0.27), Debuff Reducer +0.07 (+0.16), Unstoppable +0.04 (+0.19)
- **Bebop**: Healbane +0.01 (+0.11), Counterspell +0.00 (+0.09), Reactive Barrier -0.02 (+0.04)
- **Calico**: Divine Barrier +0.03 (+0.16), Spellbreaker +0.02 (+0.21), Dispel Magic +0.02 (+0.11)
- **Grey Talon**: Unstoppable +0.15 (+0.30), Spellbreaker +0.14 (+0.33), Reactive Barrier +0.13 (+0.18)
- **Mo & Krill**: Spellbreaker +0.14 (+0.33), Witchmail +0.13 (+0.34), Spirit Resilience +0.09 (+0.23)
- **Shiv**: Healbane -0.02 (+0.08), Return Fire -0.02 (+0.08), Reactive Barrier -0.04 (+0.02)
- **Ivy**: Indomitable +0.09 (+0.23), Bullet Resilience +0.07 (+0.18), Metal Skin +0.06 (+0.18)
- **Warden**: Return Fire +0.02 (+0.12), Debuff Reducer +0.01 (+0.10), Counterspell +0.01 (+0.09)
- **Yamato**: Spellbreaker +0.05 (+0.24), Witchmail +0.05 (+0.26), Healbane +0.04 (+0.13)
- **Lash**: Spellbreaker +0.24 (+0.43), Spirit Resilience +0.22 (+0.36), Witchmail +0.21 (+0.42)
- **Viscous**: Divine Barrier +0.08 (+0.21), Return Fire +0.05 (+0.15), Counterspell +0.02 (+0.11)
- **Pocket**: Witchmail +0.03 (+0.25), Counterspell +0.02 (+0.11), Spirit Resilience +0.02 (+0.15)
- **Mirage**: Dispel Magic +0.22 (+0.32), Spirit Resilience +0.13 (+0.27), Spellbreaker +0.13 (+0.32)
- **Vyper**: Debuff Reducer +0.15 (+0.24), Unstoppable +0.15 (+0.29), Spellbreaker +0.14 (+0.33)
- **Sinclair**: Indomitable +0.11 (+0.25), Spellbreaker +0.09 (+0.28), Unstoppable +0.08 (+0.22)
- **Mina**: Return Fire +0.01 (+0.11), Witchmail +0.00 (+0.22), Divine Barrier -0.00 (+0.14)
- **Drifter**: Reactive Barrier -0.00 (+0.05), Healbane -0.00 (+0.09), Counterspell -0.01 (+0.08)
- **Venator**: Bullet Resilience +0.26 (+0.37), Unstoppable +0.02 (+0.17), Plated Armor +0.02 (+0.16)
- **Victor**: Spirit Resilience +0.08 (+0.22), Spellbreaker +0.06 (+0.25), Dispel Magic -0.02 (+0.07)
- **Paige**: Debuff Reducer +0.08 (+0.17), Unstoppable +0.07 (+0.21), Spellbreaker -0.01 (+0.18)
- **The Doorman**: Indomitable +0.21 (+0.35), Witchmail +0.14 (+0.36), Spirit Resilience +0.14 (+0.27)
- **Billy**: Spirit Resilience +0.07 (+0.21), Spellbreaker +0.06 (+0.25), Witchmail +0.06 (+0.28)
- **Graves**: Witchmail +0.14 (+0.36), Metal Skin +0.11 (+0.23), Reactive Barrier +0.11 (+0.16)
- **Apollo**: Spellbreaker +0.15 (+0.34), Spirit Resilience +0.01 (+0.15), Reactive Barrier -0.05 (+0.01)
- **Deadman Danny**: Plated Armor +0.16 (+0.30), Indomitable +0.16 (+0.30), Spirit Resilience +0.16 (+0.30)
- **Rem**: Debuff Reducer -0.03 (+0.06), Counterspell -0.03 (+0.05), Return Fire -0.04 (+0.06)
- **Silver**: Dispel Magic +0.11 (+0.21), Metal Skin +0.04 (+0.17), Reactive Barrier +0.04 (+0.09)
- **Celeste**: Spirit Resilience +0.15 (+0.29), Witchmail +0.15 (+0.37), Plated Armor +0.06 (+0.20)
- **Rat King**: Counterspell -0.00 (+0.08), Return Fire -0.01 (+0.09), Divine Barrier -0.02 (+0.12)
- **Solomon**: Healbane -0.01 (+0.09), Reactive Barrier -0.02 (+0.03), Counterspell -0.04 (+0.04)
- **Violet**: Return Fire +0.02 (+0.12), Witchmail +0.00 (+0.22), Divine Barrier -0.00 (+0.13)
- **Nurse Harrow**: Healbane +0.02 (+0.12), Counterspell -0.04 (+0.04), Reactive Barrier -0.04 (+0.01)
- **Baba**: Unstoppable -0.01 (+0.13), Reactive Barrier -0.02 (+0.04), Witchmail -0.02 (+0.19)

## 27,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.144 | +0.045 | +0.121 | Pocket +0.20, The Doorman +0.16, Lady Geist +0.15 | 6 heroes |
| Divine Barrier | 6,400 | +0.212 | +0.034 | +0.094 | Vindicta +0.11, Graves +0.09, Paradox +0.09 | 0 heroes |
| Indomitable | 6,400 | +0.163 | +0.026 | +0.103 | Wraith +0.26, The Doorman +0.18, Haze +0.15 | 0 heroes |
| Dispel Magic | 3,200 | +0.074 | +0.023 | +0.056 | Mirage +0.21, Silver +0.08, Graves +0.07 | 8 heroes |
| Spellbreaker | 6,400 | +0.132 | +0.021 | +0.158 | Lady Geist +0.21, Wraith +0.19, Mo & Krill +0.15 | 0 heroes |
| Witchmail | 6,400 | +0.117 | +0.018 | +0.178 | Celeste +0.19, Graves +0.15, Violet +0.12 | 0 heroes |
| Reactive Barrier | 1,600 | +0.022 | +0.014 | +0.023 | Graves +0.10, Deadman Danny +0.08, Grey Talon +0.07 | 4 heroes |
| Bullet Resilience | 3,200 | +0.021 | +0.006 | +0.077 | Venator +0.22, Paradox +0.14, Vindicta +0.11 | 1 heroes |
| Plated Armor | 6,400 | +0.033 | +0.005 | +0.102 | Paradox +0.12, Wraith +0.09, Graves +0.09 | 0 heroes |
| Debuff Reducer | 1,600 | +0.007 | +0.004 | +0.062 | Holliday +0.10, Vyper +0.10, Grey Talon +0.08 | 0 heroes |
| Healbane | 1,600 | +0.004 | +0.002 | +0.066 | Lash +0.08, Lady Geist +0.08, Yamato +0.07 | 20 heroes |
| Unstoppable | 6,400 | -0.016 | -0.003 | +0.104 | Mo & Krill +0.13, Vyper +0.09, Haze +0.09 | 0 heroes |
| Counterspell | 3,200 | -0.034 | -0.011 | +0.038 | Vindicta +0.04, Deadman Danny +0.03, Paradox +0.02 | 1 heroes |
| Metal Skin | 3,200 | -0.086 | -0.027 | +0.096 | Wraith +0.22, Paradox +0.19, Lash +0.17 | 0 heroes |
| Return Fire | 1,600 | -0.094 | -0.059 | +0.062 | Vindicta +0.08, Paradox +0.08, Graves +0.05 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.09 (+0.25), Unstoppable +0.09 (+0.19), Dispel Magic +0.06 (+0.12)
- **Seven**: Witchmail +0.02 (+0.20), Healbane -0.01 (+0.06), Counterspell -0.01 (+0.03)
- **Vindicta**: Bullet Resilience +0.11 (+0.19), Divine Barrier +0.11 (+0.21), Plated Armor +0.09 (+0.19)
- **Lady Geist**: Spellbreaker +0.21 (+0.37), Spirit Resilience +0.15 (+0.27), Healbane +0.08 (+0.15)
- **Abrams**: Indomitable +0.14 (+0.24), Unstoppable +0.07 (+0.17), Spirit Resilience +0.04 (+0.16)
- **Wraith**: Indomitable +0.26 (+0.36), Metal Skin +0.22 (+0.32), Spellbreaker +0.19 (+0.34)
- **McGinnis**: Spirit Resilience +0.07 (+0.19), Dispel Magic +0.02 (+0.08), Healbane +0.01 (+0.08)
- **Paradox**: Metal Skin +0.19 (+0.29), Indomitable +0.15 (+0.25), Bullet Resilience +0.14 (+0.22)
- **Dynamo**: Healbane +0.01 (+0.08), Counterspell -0.01 (+0.02), Reactive Barrier -0.02 (+0.00)
- **Kelvin**: Spirit Resilience +0.01 (+0.13), Healbane +0.01 (+0.07), Counterspell -0.00 (+0.04)
- **Haze**: Indomitable +0.15 (+0.25), Unstoppable +0.09 (+0.20), Plated Armor +0.06 (+0.16)
- **Holliday**: Debuff Reducer +0.10 (+0.16), Spellbreaker +0.09 (+0.25), Unstoppable +0.08 (+0.18)
- **Bebop**: Healbane -0.01 (+0.06), Reactive Barrier -0.02 (+0.01), Counterspell -0.02 (+0.02)
- **Calico**: Divine Barrier +0.03 (+0.12), Counterspell +0.01 (+0.05), Spirit Resilience +0.01 (+0.13)
- **Grey Talon**: Spellbreaker +0.09 (+0.25), Debuff Reducer +0.08 (+0.14), Unstoppable +0.08 (+0.18)
- **Mo & Krill**: Spellbreaker +0.15 (+0.31), Unstoppable +0.13 (+0.24), Debuff Reducer +0.08 (+0.14)
- **Shiv**: Bullet Resilience +0.06 (+0.14), Return Fire +0.05 (+0.11), Plated Armor +0.04 (+0.14)
- **Ivy**: Indomitable +0.07 (+0.18), Unstoppable +0.03 (+0.13), Metal Skin +0.03 (+0.12)
- **Warden**: Metal Skin +0.05 (+0.15), Divine Barrier +0.05 (+0.14), Plated Armor +0.04 (+0.14)
- **Yamato**: Healbane +0.07 (+0.13), Spellbreaker +0.04 (+0.20), Witchmail +0.02 (+0.20)
- **Lash**: Metal Skin +0.17 (+0.27), Healbane +0.08 (+0.15), Spirit Resilience +0.06 (+0.18)
- **Viscous**: Divine Barrier +0.07 (+0.16), Return Fire +0.02 (+0.08), Counterspell +0.00 (+0.04)
- **Pocket**: Spirit Resilience +0.20 (+0.32), Witchmail +0.10 (+0.28), Dispel Magic +0.05 (+0.11)
- **Mirage**: Dispel Magic +0.21 (+0.26), Metal Skin +0.10 (+0.20), Spirit Resilience +0.10 (+0.22)
- **Vyper**: Spellbreaker +0.12 (+0.27), Debuff Reducer +0.10 (+0.16), Unstoppable +0.09 (+0.20)
- **Sinclair**: Indomitable +0.11 (+0.22), Unstoppable +0.03 (+0.13), Spellbreaker +0.02 (+0.18)
- **Mina**: Return Fire +0.04 (+0.11), Plated Armor +0.03 (+0.13), Witchmail +0.01 (+0.19)
- **Drifter**: Dispel Magic +0.03 (+0.08), Counterspell +0.01 (+0.05), Witchmail +0.00 (+0.18)
- **Venator**: Bullet Resilience +0.22 (+0.30), Debuff Reducer +0.04 (+0.11), Unstoppable +0.04 (+0.14)
- **Victor**: Spellbreaker +0.11 (+0.27), Spirit Resilience +0.10 (+0.22), Dispel Magic +0.04 (+0.09)
- **Paige**: Counterspell +0.00 (+0.04), Divine Barrier -0.01 (+0.08), Reactive Barrier -0.01 (+0.01)
- **The Doorman**: Indomitable +0.18 (+0.28), Spirit Resilience +0.16 (+0.28), Spellbreaker +0.11 (+0.26)
- **Billy**: Spirit Resilience +0.02 (+0.14), Healbane +0.00 (+0.07), Counterspell -0.01 (+0.03)
- **Graves**: Witchmail +0.15 (+0.33), Metal Skin +0.14 (+0.24), Spirit Resilience +0.14 (+0.26)
- **Apollo**: Healbane +0.03 (+0.09), Counterspell -0.01 (+0.02), Spirit Resilience -0.02 (+0.11)
- **Deadman Danny**: Spirit Resilience +0.10 (+0.22), Witchmail +0.10 (+0.27), Reactive Barrier +0.08 (+0.10)
- **Rem**: Counterspell +0.01 (+0.04), Reactive Barrier -0.01 (+0.02), Indomitable -0.01 (+0.09)
- **Silver**: Dispel Magic +0.08 (+0.13), Metal Skin +0.05 (+0.15), Reactive Barrier +0.05 (+0.08)
- **Celeste**: Witchmail +0.19 (+0.37), Spirit Resilience +0.15 (+0.27), Plated Armor +0.08 (+0.18)
- **Rat King**: Counterspell +0.01 (+0.05), Return Fire -0.01 (+0.06), Divine Barrier -0.01 (+0.09)
- **Solomon**: Return Fire -0.00 (+0.06), Healbane -0.01 (+0.06), Reactive Barrier -0.01 (+0.02)
- **Violet**: Witchmail +0.12 (+0.30), Divine Barrier +0.07 (+0.16), Unstoppable +0.07 (+0.17)
- **Nurse Harrow**: Healbane +0.04 (+0.10), Counterspell -0.00 (+0.04), Return Fire -0.02 (+0.04)
- **Baba**: Healbane -0.00 (+0.07), Unstoppable -0.00 (+0.10), Counterspell -0.00 (+0.04)

## 37,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.142 | +0.044 | +0.136 | Deadman Danny +0.21, Mina +0.15, Graves +0.14 | 10 heroes |
| Dispel Magic | 3,200 | +0.087 | +0.027 | +0.069 | Mirage +0.36, Abrams +0.13, Mo & Krill +0.12 | 10 heroes |
| Indomitable | 6,400 | +0.158 | +0.025 | +0.098 | Wraith +0.25, The Doorman +0.16, Abrams +0.13 | 0 heroes |
| Spellbreaker | 6,400 | +0.153 | +0.024 | +0.178 | Grey Talon +0.19, Lady Geist +0.17, Wraith +0.17 | 0 heroes |
| Divine Barrier | 6,400 | +0.142 | +0.022 | +0.084 | Wraith +0.13, Vindicta +0.10, The Doorman +0.08 | 2 heroes |
| Witchmail | 6,400 | +0.107 | +0.017 | +0.177 | Celeste +0.19, Deadman Danny +0.16, Mina +0.12 | 0 heroes |
| Debuff Reducer | 1,600 | +0.012 | +0.007 | +0.069 | Rem +0.18, Grey Talon +0.17, Mo & Krill +0.12 | 0 heroes |
| Plated Armor | 6,400 | +0.033 | +0.005 | +0.099 | Wraith +0.18, Mina +0.12, Vindicta +0.08 | 0 heroes |
| Bullet Resilience | 3,200 | +0.015 | +0.005 | +0.064 | Venator +0.15, Vindicta +0.11, Shiv +0.06 | 1 heroes |
| Healbane | 1,600 | +0.001 | +0.000 | +0.064 | Lady Geist +0.15, Mo & Krill +0.07, Yamato +0.07 | 20 heroes |
| Reactive Barrier | 1,600 | -0.001 | -0.001 | +0.025 | Deadman Danny +0.11, Drifter +0.06, Holliday +0.06 | 2 heroes |
| Unstoppable | 6,400 | -0.007 | -0.001 | +0.118 | Mo & Krill +0.27, Haze +0.20, Rem +0.18 | 2 heroes |
| Counterspell | 3,200 | -0.037 | -0.012 | +0.034 | Deadman Danny +0.06, Drifter +0.05, Vindicta +0.04 | 1 heroes |
| Metal Skin | 3,200 | -0.080 | -0.025 | +0.100 | Wraith +0.35, Mina +0.14, Graves +0.13 | 0 heroes |
| Return Fire | 1,600 | -0.087 | -0.054 | +0.059 | Wraith +0.15, Drifter +0.06, Paradox +0.06 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.07 (+0.25), Healbane +0.07 (+0.13), Dispel Magic +0.06 (+0.13)
- **Seven**: Witchmail +0.04 (+0.22), Counterspell -0.01 (+0.03), Healbane -0.01 (+0.05)
- **Vindicta**: Bullet Resilience +0.11 (+0.18), Divine Barrier +0.10 (+0.18), Plated Armor +0.08 (+0.18)
- **Lady Geist**: Spellbreaker +0.17 (+0.35), Healbane +0.15 (+0.21), Spirit Resilience +0.12 (+0.25)
- **Abrams**: Indomitable +0.13 (+0.23), Dispel Magic +0.13 (+0.20), Spirit Resilience +0.08 (+0.22)
- **Wraith**: Metal Skin +0.35 (+0.45), Indomitable +0.25 (+0.35), Plated Armor +0.18 (+0.28)
- **McGinnis**: Spirit Resilience +0.09 (+0.23), Witchmail +0.03 (+0.21), Counterspell -0.00 (+0.03)
- **Paradox**: Indomitable +0.12 (+0.21), Spellbreaker +0.10 (+0.28), Dispel Magic +0.08 (+0.15)
- **Dynamo**: Counterspell -0.02 (+0.01), Healbane -0.02 (+0.04), Reactive Barrier -0.02 (+0.00)
- **Kelvin**: Spirit Resilience +0.01 (+0.15), Healbane +0.01 (+0.08), Counterspell +0.01 (+0.04)
- **Haze**: Unstoppable +0.20 (+0.32), Indomitable +0.10 (+0.19), Plated Armor +0.06 (+0.16)
- **Holliday**: Spellbreaker +0.12 (+0.30), Debuff Reducer +0.08 (+0.15), Unstoppable +0.08 (+0.20)
- **Bebop**: Healbane +0.03 (+0.09), Counterspell -0.01 (+0.02), Metal Skin -0.02 (+0.08)
- **Calico**: Divine Barrier +0.01 (+0.09), Spirit Resilience +0.00 (+0.14), Counterspell +0.00 (+0.03)
- **Grey Talon**: Spellbreaker +0.19 (+0.37), Debuff Reducer +0.17 (+0.24), Unstoppable +0.13 (+0.25)
- **Mo & Krill**: Unstoppable +0.27 (+0.39), Spellbreaker +0.16 (+0.34), Debuff Reducer +0.12 (+0.19)
- **Shiv**: Bullet Resilience +0.06 (+0.12), Reactive Barrier +0.04 (+0.07), Return Fire +0.04 (+0.10)
- **Ivy**: Debuff Reducer +0.03 (+0.10), Dispel Magic +0.02 (+0.08), Indomitable +0.01 (+0.11)
- **Warden**: Metal Skin +0.04 (+0.14), Dispel Magic +0.03 (+0.10), Return Fire +0.00 (+0.06)
- **Yamato**: Debuff Reducer +0.07 (+0.14), Healbane +0.07 (+0.13), Witchmail +0.07 (+0.24)
- **Lash**: Metal Skin +0.13 (+0.23), Spirit Resilience +0.05 (+0.19), Healbane +0.04 (+0.11)
- **Viscous**: Divine Barrier +0.07 (+0.15), Return Fire +0.04 (+0.10), Spirit Resilience +0.03 (+0.16)
- **Pocket**: Spirit Resilience +0.13 (+0.26), Witchmail +0.06 (+0.23), Spellbreaker +0.03 (+0.21)
- **Mirage**: Dispel Magic +0.36 (+0.43), Metal Skin +0.07 (+0.17), Spellbreaker +0.02 (+0.20)
- **Vyper**: Spellbreaker +0.10 (+0.27), Unstoppable +0.08 (+0.20), Debuff Reducer +0.06 (+0.13)
- **Sinclair**: Indomitable +0.07 (+0.17), Reactive Barrier -0.01 (+0.02), Unstoppable -0.02 (+0.10)
- **Mina**: Spirit Resilience +0.15 (+0.29), Metal Skin +0.14 (+0.24), Spellbreaker +0.14 (+0.31)
- **Drifter**: Debuff Reducer +0.07 (+0.13), Reactive Barrier +0.06 (+0.09), Return Fire +0.06 (+0.12)
- **Venator**: Bullet Resilience +0.15 (+0.21), Return Fire +0.02 (+0.08), Plated Armor +0.02 (+0.12)
- **Victor**: Spirit Resilience +0.01 (+0.15), Healbane +0.00 (+0.07), Spellbreaker -0.01 (+0.17)
- **Paige**: Counterspell +0.00 (+0.04), Divine Barrier +0.00 (+0.08), Reactive Barrier -0.01 (+0.01)
- **The Doorman**: Indomitable +0.16 (+0.26), Spirit Resilience +0.12 (+0.26), Witchmail +0.11 (+0.29)
- **Billy**: Reactive Barrier +0.03 (+0.05), Healbane +0.00 (+0.06), Debuff Reducer -0.01 (+0.06)
- **Graves**: Spirit Resilience +0.14 (+0.27), Metal Skin +0.13 (+0.23), Witchmail +0.11 (+0.29)
- **Apollo**: Spellbreaker +0.02 (+0.20), Debuff Reducer +0.00 (+0.07), Counterspell -0.00 (+0.03)
- **Deadman Danny**: Spirit Resilience +0.21 (+0.34), Witchmail +0.16 (+0.34), Spellbreaker +0.14 (+0.32)
- **Rem**: Unstoppable +0.18 (+0.30), Debuff Reducer +0.18 (+0.24), Spellbreaker +0.08 (+0.26)
- **Silver**: Dispel Magic +0.10 (+0.16), Reactive Barrier +0.05 (+0.07), Metal Skin +0.05 (+0.15)
- **Celeste**: Witchmail +0.19 (+0.37), Spirit Resilience +0.07 (+0.21), Plated Armor +0.03 (+0.13)
- **Rat King**: Counterspell -0.00 (+0.03), Healbane -0.01 (+0.06), Reactive Barrier -0.02 (+0.01)
- **Solomon**: Spellbreaker +0.05 (+0.23), Spirit Resilience +0.04 (+0.17), Reactive Barrier +0.04 (+0.06)
- **Violet**: Witchmail +0.08 (+0.25), Spirit Resilience +0.06 (+0.19), Dispel Magic +0.05 (+0.12)
- **Nurse Harrow**: Healbane +0.03 (+0.09), Counterspell -0.00 (+0.03), Divine Barrier -0.01 (+0.08)
- **Baba**: Counterspell -0.01 (+0.03), Reactive Barrier -0.01 (+0.01), Debuff Reducer -0.02 (+0.05)

## 50,000 souls

| Item | Cost | Gain | Per 1k souls | Sim mean | Best vs (lift) | Already in popular build |
|---|---|---|---|---|---|---|
| Spirit Resilience | 3,200 | +0.134 | +0.042 | +0.123 | The Doorman +0.26, Deadman Danny +0.21, Viscous +0.20 | 17 heroes |
| Indomitable | 6,400 | +0.160 | +0.025 | +0.093 | Wraith +0.41, The Doorman +0.19, Mo & Krill +0.16 | 2 heroes |
| Spellbreaker | 6,400 | +0.159 | +0.025 | +0.166 | Wraith +0.29, Infernus +0.19, Mo & Krill +0.19 | 1 heroes |
| Dispel Magic | 3,200 | +0.078 | +0.025 | +0.049 | Mirage +0.32, Paradox +0.14, Infernus +0.10 | 10 heroes |
| Divine Barrier | 6,400 | +0.138 | +0.021 | +0.067 | Vindicta +0.10, Viscous +0.10, The Doorman +0.08 | 2 heroes |
| Witchmail | 6,400 | +0.105 | +0.016 | +0.166 | Celeste +0.22, Wraith +0.18, Paradox +0.17 | 1 heroes |
| Debuff Reducer | 1,600 | +0.008 | +0.005 | +0.079 | Mo & Krill +0.21, Paige +0.15, Wraith +0.14 | 0 heroes |
| Plated Armor | 6,400 | +0.025 | +0.004 | +0.092 | Haze +0.17, Wraith +0.14, Vindicta +0.08 | 2 heroes |
| Bullet Resilience | 3,200 | +0.005 | +0.002 | +0.052 | Haze +0.12, Venator +0.11, Shiv +0.06 | 1 heroes |
| Unstoppable | 6,400 | -0.007 | -0.001 | +0.124 | Paige +0.33, Mo & Krill +0.20, Infernus +0.17 | 6 heroes |
| Healbane | 1,600 | -0.002 | -0.001 | +0.066 | Lady Geist +0.10, Lash +0.07, Victor +0.06 | 21 heroes |
| Reactive Barrier | 1,600 | -0.015 | -0.009 | +0.014 | Deadman Danny +0.08, Silver +0.05, Shiv +0.05 | 1 heroes |
| Counterspell | 3,200 | -0.044 | -0.014 | +0.026 | Deadman Danny +0.05, Apollo +0.03, Viscous +0.03 | 1 heroes |
| Metal Skin | 3,200 | -0.089 | -0.028 | +0.080 | Wraith +0.23, Lash +0.10, Mirage +0.08 | 0 heroes |
| Return Fire | 1,600 | -0.087 | -0.054 | +0.042 | Vindicta +0.07, Deadman Danny +0.06, Paradox +0.06 | 0 heroes |

Best counter per enemy hero (highest lift; matchup change in brackets):

- **Infernus**: Spellbreaker +0.19 (+0.35), Unstoppable +0.17 (+0.30), Dispel Magic +0.10 (+0.15)
- **Seven**: Witchmail +0.02 (+0.19), Metal Skin +0.02 (+0.10), Counterspell +0.00 (+0.03)
- **Vindicta**: Divine Barrier +0.10 (+0.17), Plated Armor +0.08 (+0.18), Return Fire +0.07 (+0.11)
- **Lady Geist**: Spellbreaker +0.11 (+0.28), Healbane +0.10 (+0.17), Witchmail +0.05 (+0.22)
- **Abrams**: Unstoppable +0.04 (+0.17), Dispel Magic +0.04 (+0.09), Spirit Resilience +0.03 (+0.16)
- **Wraith**: Indomitable +0.41 (+0.50), Spellbreaker +0.29 (+0.46), Metal Skin +0.23 (+0.31)
- **McGinnis**: Spirit Resilience +0.03 (+0.15), Healbane -0.00 (+0.07), Counterspell -0.01 (+0.02)
- **Paradox**: Spirit Resilience +0.18 (+0.30), Witchmail +0.17 (+0.33), Dispel Magic +0.14 (+0.19)
- **Dynamo**: Healbane +0.00 (+0.07), Counterspell -0.01 (+0.02), Divine Barrier -0.01 (+0.05)
- **Kelvin**: Spirit Resilience +0.01 (+0.14), Counterspell +0.00 (+0.03), Reactive Barrier -0.00 (+0.01)
- **Haze**: Plated Armor +0.17 (+0.26), Bullet Resilience +0.12 (+0.17), Indomitable +0.12 (+0.21)
- **Holliday**: Debuff Reducer +0.11 (+0.19), Spellbreaker +0.07 (+0.24), Unstoppable +0.07 (+0.20)
- **Bebop**: Healbane +0.03 (+0.10), Counterspell -0.00 (+0.02), Divine Barrier -0.01 (+0.06)
- **Calico**: Spirit Resilience +0.04 (+0.16), Reactive Barrier -0.02 (-0.00), Divine Barrier -0.02 (+0.04)
- **Grey Talon**: Spellbreaker +0.16 (+0.32), Unstoppable +0.15 (+0.28), Debuff Reducer +0.13 (+0.21)
- **Mo & Krill**: Debuff Reducer +0.21 (+0.29), Unstoppable +0.20 (+0.32), Spellbreaker +0.19 (+0.35)
- **Shiv**: Bullet Resilience +0.06 (+0.11), Reactive Barrier +0.05 (+0.07), Return Fire +0.04 (+0.08)
- **Ivy**: Indomitable +0.09 (+0.19), Unstoppable +0.09 (+0.21), Dispel Magic +0.04 (+0.09)
- **Warden**: Debuff Reducer +0.11 (+0.19), Spellbreaker +0.10 (+0.27), Unstoppable +0.07 (+0.19)
- **Yamato**: Spellbreaker +0.09 (+0.25), Spirit Resilience +0.08 (+0.20), Witchmail +0.07 (+0.23)
- **Lash**: Metal Skin +0.10 (+0.18), Healbane +0.07 (+0.13), Divine Barrier +0.03 (+0.09)
- **Viscous**: Spirit Resilience +0.20 (+0.32), Divine Barrier +0.10 (+0.17), Spellbreaker +0.09 (+0.26)
- **Pocket**: Spirit Resilience +0.12 (+0.24), Return Fire +0.00 (+0.04), Counterspell -0.00 (+0.02)
- **Mirage**: Dispel Magic +0.32 (+0.37), Unstoppable +0.14 (+0.27), Metal Skin +0.08 (+0.16)
- **Vyper**: Spellbreaker +0.08 (+0.25), Debuff Reducer +0.07 (+0.15), Unstoppable +0.07 (+0.19)
- **Sinclair**: Indomitable +0.09 (+0.18), Debuff Reducer +0.00 (+0.08), Reactive Barrier +0.00 (+0.01)
- **Mina**: Spirit Resilience +0.06 (+0.18), Divine Barrier +0.04 (+0.11), Plated Armor +0.02 (+0.11)
- **Drifter**: Dispel Magic +0.06 (+0.10), Return Fire +0.05 (+0.09), Reactive Barrier +0.03 (+0.04)
- **Venator**: Bullet Resilience +0.11 (+0.16), Return Fire +0.01 (+0.05), Debuff Reducer -0.01 (+0.07)
- **Victor**: Spellbreaker +0.09 (+0.26), Healbane +0.06 (+0.13), Spirit Resilience +0.05 (+0.17)
- **Paige**: Unstoppable +0.33 (+0.46), Debuff Reducer +0.15 (+0.23), Spellbreaker +0.08 (+0.24)
- **The Doorman**: Spirit Resilience +0.26 (+0.38), Indomitable +0.19 (+0.28), Witchmail +0.16 (+0.33)
- **Billy**: Reactive Barrier +0.02 (+0.04), Counterspell +0.00 (+0.03), Healbane +0.00 (+0.07)
- **Graves**: Witchmail +0.04 (+0.20), Healbane +0.03 (+0.09), Return Fire +0.01 (+0.05)
- **Apollo**: Spirit Resilience +0.13 (+0.25), Spellbreaker +0.11 (+0.27), Witchmail +0.08 (+0.25)
- **Deadman Danny**: Spirit Resilience +0.21 (+0.33), Witchmail +0.14 (+0.31), Spellbreaker +0.13 (+0.30)
- **Rem**: Divine Barrier +0.02 (+0.09), Counterspell +0.00 (+0.03), Return Fire -0.00 (+0.04)
- **Silver**: Metal Skin +0.07 (+0.15), Dispel Magic +0.07 (+0.12), Reactive Barrier +0.05 (+0.07)
- **Celeste**: Witchmail +0.22 (+0.39), Spirit Resilience +0.05 (+0.18), Healbane +0.03 (+0.10)
- **Rat King**: Counterspell -0.00 (+0.02), Debuff Reducer -0.01 (+0.07), Reactive Barrier -0.01 (+0.00)
- **Solomon**: Reactive Barrier +0.04 (+0.05), Return Fire +0.00 (+0.04), Counterspell -0.01 (+0.02)
- **Violet**: Return Fire +0.02 (+0.06), Divine Barrier +0.01 (+0.08), Counterspell +0.00 (+0.03)
- **Nurse Harrow**: Spirit Resilience +0.17 (+0.29), Divine Barrier +0.02 (+0.09), Counterspell +0.02 (+0.04)
- **Baba**: Counterspell -0.00 (+0.03), Reactive Barrier -0.00 (+0.01), Healbane -0.01 (+0.06)
