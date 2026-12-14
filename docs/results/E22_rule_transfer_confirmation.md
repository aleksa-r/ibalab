# E22_rule_transfer (confirmation)

Do the statements learned on ETTh1 (E12) predict on ETTh2, a second transformer with the same variables and tasks, when only the attribute scaling and the weights are refitted on ETTh2's development rows? Compared with ETTh2's own recipe (E15), the default IBA model and the linear model.

## ett2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 4.0939 |  | 1 | 6.0 | 1 |
| raw_linear | 4.0113 |  | 1 |  | 0 |
| recipe | 4.0232 |  | 1 | 8.0 | 2 |
| transfer | 4.0763 |  | 1 | 7.0 | 0 |

## ett2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2431 |  | 1 | 8.0 | 0 |
| raw_linear | 0.2170 |  | 1 |  | 0 |
| recipe | 0.2302 |  | 1 | 7.0 | 1 |
| transfer | 0.2490 |  | 1 | 9.0 | 0 |

## Paired comparison against `recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| ett2_change | default_iba | 2613 | +0.57383 | +3.55 | [-0.12147, +1.23106] | 0.094 | – |
| ett2_change | raw_linear | 2613 | -0.09613 | -0.59 | [-1.59205, +1.35562] | 0.899 | – |
| ett2_change | transfer | 2613 | +0.42964 | +2.65 | [+0.03115, +0.82167] | 0.033 | – |
| ett2_rise | default_iba | 2613 | +0.01284 | +5.58 | [+0.00535, +0.02026] | 0.000 | – |
| ett2_rise | raw_linear | 2613 | -0.01318 | -5.73 | [-0.02093, -0.00558] | 0.001 | – |
| ett2_rise | transfer | 2613 | +0.01873 | +8.14 | [+0.01042, +0.02765] | 0.000 | – |

## Formulas of `transfer` (final split)

**ett2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | +0.188 |
| middle_voltage_load | MULL__z24 high AND MUFL__diff1 NOT high | -0.265 |
| low_voltage_load | LULL__z24 high | +0.150 |
| oil_temperature | OT__z24 NOT high | +1.008 |
| calendar | hour_sin__lag1 high | +3.544 |

**ett2_rise**

| group | formula | coefficient |
|---|---|---|
| around_MUFL | hour_cos__diff1 NOT high | +1.674 |
| around_HULL | HULL__z24 high | -0.050 |
| around_LUFL | LULL__z24 high | -0.010 |
| around_OT | OT__z24 NOT high | -0.038 |
| around_hour_sin | hour_sin high AND hour_sin__z24 high AND hour_sin__diff1 NOT high | +1.308 |
| around_season_sin | season_sin__diff1 high AND season_sin__z24 NOT high | +0.249 |

## Formulas of `recipe` (final split)

**ett2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | -0.515 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.232 |
| low_voltage_load | LUFL__diff1 NOT high AND LULL__diff1 NOT high | +0.033 |
| oil_temperature | OT__z24 NOT high | +1.160 |
| calendar | hour_sin__lag1 high | +3.871 |

**ett2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | +0.215 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.429 |
| low_voltage_load | LUFL__diff1 NOT high | +0.008 |
| oil_temperature | OT__z24 NOT high | -0.234 |
| calendar | hour_sin__lag1 high | +4.640 |
