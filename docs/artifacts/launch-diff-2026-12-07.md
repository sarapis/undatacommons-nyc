---
layout: default
title: Launch diff — 2026-12-07
---

# Launch diff — 2026-12-07

Baseline taken 2026-09-16T10:18:47 · this run 2026-12-07T12:40:37.

Endpoint `https://unsd-datacommons.gcp.un-icc.cloud/mcp`.

**Drift detected.** Rows marked other than `same` below are the ones to read; nothing here is safe to summarise away.

- 57 series checked · 14 changed · 3 empty · 0 errored
- 12 variables checked · 3 changed
- corpus 689 -> 689 base indicators · 0 added · 0 removed
- tools: ['get_child_observations', 'get_multi_entity_observations', 'get_observations', 'get_variable_metadata', 'search_child_indicators', 'search_indicators'] — **CHANGED**
- REST node endpoint: answering

## Series

Every (variable, place) the crosswalk and its peer comparators depend on. An `EMPTY` status is the dangerous one — a withdrawn DCID and a country that does not report are the same shape.

| Pair | Variable @ place | Status | Verdict | Detail |
|---|---|---|---|---|
| pm25 | `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` @ `country/CAN` | OK | `CHANGED` | n_obs 10 -> 14; span 2010–2019 -> 2010–2023; values revised — 2010: 8.47442 -> 7.93974; 2011: 8.57062 -> 7.83161; 201... |
| pm25 | `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` @ `country/FRA` | OK | `CHANGED` | n_obs 10 -> 14; span 2010–2019 -> 2010–2023; values revised — 2010: 17.02156 -> 16.26717; 2011: 17.3067 -> 16.4557; 2... |
| pm25 | `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` @ `country/GBR` | OK | `CHANGED` | n_obs 10 -> 14; span 2010–2019 -> 2010–2023; values revised — 2010: 14.08168 -> 13.09766; 2011: 14.28739 -> 13.66237;... |
| pm25 | `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` @ `country/JPN` | OK | `CHANGED` | n_obs 10 -> 14; span 2010–2019 -> 2010–2023; values revised — 2010: 15.01486 -> 15.21345; 2011: 14.65254 -> 14.80536;... |
| pm25 | `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` @ `country/MEX` | OK | `CHANGED` | n_obs 10 -> 14; span 2010–2019 -> 2010–2023; values revised — 2010: 23.73214 -> 21.03509; 2011: 25.22318 -> 23.28348;... |
| pm25 | `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` @ `country/USA` | OK | `CHANGED` | n_obs 10 -> 14; span 2010–2019 -> 2010–2023; values revised — 2010: 9.947 -> 9.61369; 2011: 10.02445 -> 9.5287; 2012:... |
| housing-inadequate | `undata/sdg/EN_LND_SLUM.URBANIZATION--DOU_U` @ `country/COL` | OK | `CHANGED` | n_obs 12 -> 13; span 2000–2022 -> 2000–2024; values revised — 2000: 21.17683 -> 21.18; 2002: 19.83238 -> 19.83; 2004:... |
| housing-inadequate | `undata/sdg/EN_LND_SLUM.URBANIZATION--DOU_U` @ `country/GBR` | OK | `CHANGED` | n_obs 12 -> 13; span 2000–2022 -> 2000–2024; values revised — 2000: 0.1 -> 0.16; 2002: 0.1 -> 0.16; 2004: 0.1 -> 0.16... |
| housing-inadequate | `undata/sdg/EN_LND_SLUM.URBANIZATION--DOU_U` @ `country/MEX` | OK | `CHANGED` | n_obs 12 -> 13; span 2000–2022 -> 2000–2024; values revised — 2000: 32.16297 -> 32.9; 2002: 30.44793 -> 30.9; 2004: 2... |
| housing-inadequate | `undata/sdg/EN_LND_SLUM.URBANIZATION--DOU_U` @ `country/USA` | OK | `CHANGED` | n_obs 12 -> 13; span 2000–2022 -> 2000–2024; values revised — 2000: 0.2 -> 0.23; 2002: 0.2 -> 0.23; 2004: 0.2 -> 0.23... |
| municipal-waste | `undata/sdg/EN_MWT_COLLV` @ `country/DEU` | OK | same | identical |
| municipal-waste | `undata/sdg/EN_MWT_COLLV` @ `country/FRA` | OK | same | identical |
| municipal-waste | `undata/sdg/EN_MWT_COLLV` @ `country/JPN` | EMPTY | same | EMPTY |
| municipal-waste | `undata/sdg/EN_MWT_COLLV` @ `country/MEX` | EMPTY | same | EMPTY |
| municipal-waste | `undata/sdg/EN_MWT_COLLV` @ `country/USA` | EMPTY | same | EMPTY |
| waste-recycled | `undata/sdg/EN_MWT_RCYR` @ `country/CAN` | OK | same | identical |
| waste-recycled | `undata/sdg/EN_MWT_RCYR` @ `country/FRA` | OK | same | identical |
| waste-recycled | `undata/sdg/EN_MWT_RCYR` @ `country/GBR` | OK | same | identical |
| waste-recycled | `undata/sdg/EN_MWT_RCYR` @ `country/JPN` | OK | same | identical |
| waste-recycled | `undata/sdg/EN_MWT_RCYR` @ `country/USA` | OK | same | identical |
| drinking-water | `undata/sdg/SH_H2O_SAFE` @ `country/COL` | OK | same | identical |
| drinking-water | `undata/sdg/SH_H2O_SAFE` @ `country/GBR` | OK | same | identical |
| drinking-water | `undata/sdg/SH_H2O_SAFE` @ `country/MEX` | OK | same | identical |
| drinking-water | `undata/sdg/SH_H2O_SAFE` @ `country/USA` | OK | same | identical |
| maternal-mortality | `undata/sdg/SH_STA_MORT.SEX--F` @ `country/CAN` | OK | same | identical |
| maternal-mortality | `undata/sdg/SH_STA_MORT.SEX--F` @ `country/FRA` | OK | same | identical |
| maternal-mortality | `undata/sdg/SH_STA_MORT.SEX--F` @ `country/GBR` | OK | same | identical |
| maternal-mortality | `undata/sdg/SH_STA_MORT.SEX--F` @ `country/JPN` | OK | same | identical |
| maternal-mortality | `undata/sdg/SH_STA_MORT.SEX--F` @ `country/USA` | OK | same | identical |
| road-deaths | `undata/sdg/SH_STA_TRAF` @ `country/CAN` | OK | same | identical |
| road-deaths | `undata/sdg/SH_STA_TRAF` @ `country/FRA` | OK | same | identical |
| road-deaths | `undata/sdg/SH_STA_TRAF` @ `country/GBR` | OK | same | identical |
| road-deaths | `undata/sdg/SH_STA_TRAF` @ `country/JPN` | OK | same | identical |
| road-deaths | `undata/sdg/SH_STA_TRAF` @ `country/USA` | OK | same | identical |
| poverty | `undata/sdg/SI_POV_DAY1` @ `country/COL` | OK | `CHANGED` | n_obs 29 -> 30; span 1980–2023 -> 1980–2024; values revised — 2008: 16.6 -> 16.3; 2009: 15 -> 15.1; 2010: 13.1 -> 13.... |
| poverty | `undata/sdg/SI_POV_DAY1` @ `country/GBR` | OK | `CHANGED` | values revised — 1970: 0.2 -> 0.1; 1971: 0 -> 0.1; 1976: 0 -> 0.1; 1978: 0 -> 0.1; 1979: 0 -> 0.1; 1980: 0 -> 0.1 (+3... |
| poverty | `undata/sdg/SI_POV_DAY1` @ `country/MEX` | OK | `CHANGED` | n_obs 19 -> 20; span 1984–2022 -> 1984–2024 |
| poverty | `undata/sdg/SI_POV_DAY1` @ `country/USA` | OK | `CHANGED` | n_obs 61 -> 62; span 1963–2023 -> 1963–2024; values revised — 1963: 1.5 -> 1.6; 1965: 1.2 -> 1.3; 1967: 1 -> 1.1; 196... |
| homicide | `undata/sdg/VC_IHR_PSRC` @ `country/CAN` | OK | same | identical |
| homicide | `undata/sdg/VC_IHR_PSRC` @ `country/FRA` | OK | same | identical |
| homicide | `undata/sdg/VC_IHR_PSRC` @ `country/GBR` | OK | same | identical |
| homicide | `undata/sdg/VC_IHR_PSRC` @ `country/JPN` | OK | same | identical |
| homicide | `undata/sdg/VC_IHR_PSRC` @ `country/USA` | OK | same | identical |
| built-up-area | `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` @ `country/CAN` | OK | same | identical |
| built-up-area | `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` @ `country/FRA` | OK | same | identical |
| built-up-area | `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` @ `country/GBR` | OK | same | identical |
| built-up-area | `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` @ `country/JPN` | OK | same | identical |
| built-up-area | `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` @ `country/MEX` | OK | same | identical |
| built-up-area | `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` @ `country/USA` | OK | same | identical |
| air-pollution-deaths | `undata/who/AIR_DEATH.AIR_POL_TYPE--AMB` @ `country/FRA` | OK | same | identical |
| air-pollution-deaths | `undata/who/AIR_DEATH.AIR_POL_TYPE--AMB` @ `country/GBR` | OK | same | identical |
| air-pollution-deaths | `undata/who/AIR_DEATH.AIR_POL_TYPE--AMB` @ `country/JPN` | OK | same | identical |
| air-pollution-deaths | `undata/who/AIR_DEATH.AIR_POL_TYPE--AMB` @ `country/USA` | OK | same | identical |
| child-mortality | `undata/who/CHILD_DEATHS.AGE--Y0T4` @ `country/FRA` | OK | same | identical |
| child-mortality | `undata/who/CHILD_DEATHS.AGE--Y0T4` @ `country/GBR` | OK | same | identical |
| child-mortality | `undata/who/CHILD_DEATHS.AGE--Y0T4` @ `country/JPN` | OK | same | identical |
| child-mortality | `undata/who/CHILD_DEATHS.AGE--Y0T4` @ `country/USA` | OK | same | identical |

## Variables

Resolved through `get_variable_metadata`, which catches a rename or a redefinition even where observations still flow.

| DCID | Status | Verdict | Detail |
|---|---|---|---|
| `undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY` | OK | `CHANGED` | obs_count `60` -> `84`; date_range `2010-2019` -> `2010-2023` |
| `undata/sdg/EN_LND_SLUM.URBANIZATION--DOU_U` | OK | `CHANGED` | obs_count `48` -> `52`; date_range `2000-2022` -> `2000-2024` |
| `undata/sdg/EN_MWT_COLLV` | OK | same | identical |
| `undata/sdg/EN_MWT_RCYR` | OK | same | identical |
| `undata/sdg/SH_H2O_SAFE` | OK | same | identical |
| `undata/sdg/SH_STA_MORT.SEX--F` | OK | same | identical |
| `undata/sdg/SH_STA_TRAF` | OK | same | identical |
| `undata/sdg/SI_POV_DAY1` | OK | `CHANGED` | obs_count `163` -> `166`; date_range `1963-2023` -> `1963-2024` |
| `undata/sdg/VC_IHR_PSRC` | OK | same | identical |
| `undata/unicef/DM_BU_PC_DOU.URBANIZATION--DOU_CITY` | OK | same | identical |
| `undata/who/AIR_DEATH.AIR_POL_TYPE--AMB` | OK | same | identical |
| `undata/who/CHILD_DEATHS.AGE--Y0T4` | OK | same | identical |

## Corpus

SDG base indicators enumerated: **689** at baseline, **689** now.

No indicator appeared or vanished.

