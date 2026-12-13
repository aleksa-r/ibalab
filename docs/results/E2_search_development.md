# E2_search (development)

Does searching the formula space (artificial bee colony, 400 evaluations scored on inner time-ordered folds) improve on the starting formula, and does the starting state matter once we search?

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 0.2028 |  | 1 |  | 1 |
| correlation_abc | 0.2034 |  | 1 |  | 120 |
| random_abc | 0.2045 | 0.0013 | 3 |  | 127 |
| empty_abc | 0.2048 |  | 1 |  | 134 |
| correlation_random_search | 0.2031 |  | 1 |  | 130 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 0.6281 |  | 1 | 17.0 | 3 |
| correlation_abc | 0.5844 |  | 1 | 21.5 | 18 |
| random_abc | 0.5943 | 0.1518 | 3 | 20.6 | 16 |
| empty_abc | 0.6124 |  | 1 | 15.5 | 14 |
| correlation_random_search | 0.6542 |  | 1 | 19.2 | 17 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 1.9026 |  | 1 | 6.2 | 1 |
| correlation_abc | 1.9691 |  | 1 | 4.0 | 3 |
| random_abc | 1.9649 | 0.0227 | 3 | 4.9 | 2 |
| empty_abc | 1.9329 |  | 1 | 5.2 | 2 |
| correlation_random_search | 1.8939 |  | 1 | 6.2 | 3 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 0.3841 |  | 1 | 7.2 | 0 |
| correlation_abc | 0.3809 |  | 1 | 5.5 | 12 |
| random_abc | 0.3739 | 0.0046 | 3 | 5.0 | 11 |
| empty_abc | 0.3719 |  | 1 | 4.2 | 10 |
| correlation_random_search | 0.3698 |  | 1 | 6.2 | 10 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 2.7622 |  | 1 | 9.0 | 5 |
| correlation_abc | 2.6444 |  | 1 | 8.8 | 14 |
| random_abc | 2.6976 | 0.0507 | 3 | 6.8 | 11 |
| empty_abc | 2.6582 |  | 1 | 6.2 | 10 |
| correlation_random_search | 2.7450 |  | 1 | 5.0 | 12 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 0.2090 |  | 1 | 5.8 | 3 |
| correlation_abc | 0.1959 |  | 1 | 5.8 | 42 |
| random_abc | 0.1958 | 0.0003 | 3 | 5.7 | 39 |
| empty_abc | 0.1995 |  | 1 | 5.2 | 38 |
| correlation_random_search | 0.2010 |  | 1 | 5.5 | 38 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 0.0535 |  | 1 | 5.0 | 0 |
| correlation_abc | 0.1049 |  | 1 | 5.2 | 9 |
| random_abc | 0.1385 | 0.0237 | 3 | 5.0 | 9 |
| empty_abc | 0.1563 |  | 1 | 4.8 | 9 |
| correlation_random_search | 0.1076 |  | 1 | 4.0 | 9 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 0.5999 |  | 1 | 6.5 | 1 |
| correlation_abc | 0.6583 |  | 1 | 5.5 | 8 |
| random_abc | 0.6820 | 0.0142 | 3 | 4.3 | 7 |
| empty_abc | 0.7075 |  | 1 | 4.0 | 7 |
| correlation_random_search | 0.7488 |  | 1 | 5.8 | 7 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation_none | 3.0826 |  | 1 | 8.0 | 1 |
| correlation_abc | 3.0025 |  | 1 | 7.0 | 3 |
| random_abc | 2.9661 | 0.0281 | 3 | 7.5 | 3 |
| empty_abc | 2.9785 |  | 1 | 6.5 | 3 |
| correlation_random_search | 3.0909 |  | 1 | 6.8 | 3 |

## Paired comparison against `correlation_none` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | correlation_abc | 1870 | +0.00067 | +0.33 | [-0.00298, +0.00468] | 0.725 | 0.809 |
| crop | correlation_random_search | 1870 | +0.00038 | +0.19 | [-0.00278, +0.00356] | 0.804 | 0.917 |
| crop | empty_abc | 1870 | +0.00203 | +1.00 | [-0.00095, +0.00523] | 0.203 | 0.442 |
| crop | random_abc | 1870 | +0.00169 | +0.83 | [-0.00151, +0.00505] | 0.304 | 0.441 |
| dsads | correlation_abc | 6840 | -0.04371 | -6.96 | [-0.16993, +0.08465] | 0.513 | 0.509 |
| dsads | correlation_random_search | 6840 | +0.02604 | +4.15 | [-0.13888, +0.20479] | 0.770 | 0.834 |
| dsads | empty_abc | 6840 | -0.01573 | -2.50 | [-0.15521, +0.13378] | 0.836 | 0.868 |
| dsads | random_abc | 6840 | -0.03388 | -5.39 | [-0.15038, +0.08112] | 0.578 | 0.910 |
| ett_change | correlation_abc | 10361 | +0.25760 | +7.12 | [+0.16683, +0.34938] | 0.000 | 0.390 |
| ett_change | correlation_random_search | 10361 | -0.03291 | -0.91 | [-0.11673, +0.05161] | 0.433 | 0.791 |
| ett_change | empty_abc | 10361 | +0.11637 | +3.21 | [+0.04942, +0.18021] | 0.000 | 0.210 |
| ett_change | random_abc | 10361 | +0.24130 | +6.67 | [+0.15005, +0.33233] | 0.000 | 0.408 |
| ett_rise | correlation_abc | 10361 | -0.00311 | -0.81 | [-0.00957, +0.00292] | 0.339 | 0.913 |
| ett_rise | correlation_random_search | 10361 | -0.01421 | -3.70 | [-0.01980, -0.00826] | 0.000 | 0.457 |
| ett_rise | empty_abc | 10361 | -0.01218 | -3.17 | [-0.01706, -0.00781] | 0.000 | 0.483 |
| ett_rise | random_abc | 10361 | -0.01015 | -2.64 | [-0.01590, -0.00452] | 0.000 | 0.577 |
| jena_change | correlation_abc | 41671 | -0.63672 | -8.35 | [-0.75647, -0.51679] | 0.000 | 0.048 |
| jena_change | correlation_random_search | 41671 | -0.09448 | -1.24 | [-0.13759, -0.05177] | 0.000 | 0.001 |
| jena_change | empty_abc | 41671 | -0.56372 | -7.39 | [-0.66713, -0.45879] | 0.000 | 0.213 |
| jena_change | random_abc | 41671 | -0.35073 | -4.60 | [-0.41239, -0.28789] | 0.000 | 0.016 |
| jena_frost | correlation_abc | 41671 | -0.01307 | -6.25 | [-0.01884, -0.00726] | 0.000 | 0.306 |
| jena_frost | correlation_random_search | 41671 | -0.00798 | -3.82 | [-0.01423, -0.00148] | 0.018 | 0.623 |
| jena_frost | empty_abc | 41671 | -0.00948 | -4.54 | [-0.01456, -0.00439] | 0.000 | 0.071 |
| jena_frost | random_abc | 41671 | -0.01320 | -6.31 | [-0.01897, -0.00747] | 0.000 | 0.264 |
| occupancy | correlation_abc | 5701 | +0.05146 | +96.22 | [+0.01027, +0.09764] | 0.026 | 0.526 |
| occupancy | correlation_random_search | 5701 | +0.05416 | +101.26 | [+0.01120, +0.10199] | 0.022 | 0.504 |
| occupancy | empty_abc | 5701 | +0.10285 | +192.31 | [+0.05301, +0.15741] | 0.000 | 0.290 |
| occupancy | random_abc | 5701 | +0.08503 | +158.99 | [+0.04169, +0.13470] | 0.000 | 0.329 |
| skab | correlation_abc | 6751 | -0.19516 | -24.53 | [-0.30336, -0.09534] | 0.001 | 0.917 |
| skab | correlation_random_search | 6751 | -0.29173 | -36.66 | [-0.41425, -0.17711] | 0.000 | 0.307 |
| skab | empty_abc | 6751 | -0.25430 | -31.96 | [-0.37546, -0.14441] | 0.000 | 0.388 |
| skab | random_abc | 6751 | -0.23632 | -29.70 | [-0.35257, -0.12861] | 0.000 | 0.317 |
| skippd | correlation_abc | 10616 | -0.48779 | -5.13 | [-0.92817, -0.03710] | 0.036 | 0.357 |
| skippd | correlation_random_search | 10616 | +0.05111 | +0.54 | [-0.55449, +0.62029] | 0.869 | 0.819 |
| skippd | empty_abc | 10616 | -0.63152 | -6.65 | [-1.09157, -0.20069] | 0.006 | 0.442 |
| skippd | random_abc | 10616 | -0.70421 | -7.41 | [-1.13989, -0.27186] | 0.002 | 0.004 |

## Formulas of `correlation_none` (final split)

**crop** (one formula per class; 4 of 22 classes shown)

- *apple*: soil: P high · climate: humidity high AND temperature NOT high
- *banana*: soil: N high AND P high · climate: rainfall high AND humidity NOT high
- *blackgram*: soil: P high AND K NOT high · climate: temperature high AND humidity NOT high
- *chickpea*: soil: P high AND ph high · climate: humidity NOT high

**dsads**

| group | formula | coefficient |
|---|---|---|
| torso_acc | torso__acc__x_std high |  |
| torso_gyro | torso__gyro__y_std high |  |
| torso_mag | torso__mag__z_std high |  |
| right_arm_acc | right_arm__acc__x_std high |  |
| right_arm_gyro | right_arm__gyro__y_std high |  |
| right_arm_mag | right_arm__mag__x_std high |  |
| left_arm_acc | left_arm__acc__x_std high |  |
| left_arm_gyro | left_arm__gyro__z_std high |  |
| left_arm_mag | left_arm__mag__x_std high |  |
| right_leg_acc | right_leg__acc__y_std high |  |
| right_leg_gyro | right_leg__gyro__z_std high |  |
| right_leg_mag | right_leg__mag__y_std high |  |
| left_leg_acc | left_leg__acc__y_std high |  |
| left_leg_gyro | left_leg__gyro__z_std high |  |
| left_leg_mag | left_leg__mag__y_std high |  |
| emb:motion_code | emb:motion_code:like_prototype_4 high |  |

**ett_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 NOT high | +0.086 |
| middle_voltage_load | MUFL__diff1 NOT high | +0.157 |
| low_voltage_load | LUFL__diff1 high AND LULL__diff1 high | +0.040 |
| oil_temperature | OT NOT high | +0.273 |
| calendar | hour_cos__diff1 NOT high | +1.058 |

**ett_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL high AND HUFL__diff1 NOT high | +0.207 |
| middle_voltage_load | MUFL__diff1 NOT high | +0.137 |
| low_voltage_load | LUFL high AND LULL high | +0.156 |
| oil_temperature | OT NOT high | +0.166 |
| calendar | hour_cos__diff1 NOT high | +1.070 |

**jena_change**

| group | formula | coefficient |
|---|---|---|
| pressure | air_density high AND air_density__diff1 NOT high | +1.317 |
| temperature | T__diff1 high AND T_potential NOT high | -1.216 |
| humidity | rel_humidity high AND vp_max__diff1 high | +0.813 |
| wind | wind_gust__diff1 high AND wind_gust NOT high | +0.489 |
| calendar | hour_sin high | +2.593 |

**jena_frost**

| group | formula | coefficient |
|---|---|---|
| pressure | air_density high | +1.233 |
| temperature | dew_point NOT high | +5.640 |
| humidity | h2o_conc NOT high | -2.283 |
| wind | wind_x high AND wind_y high | +0.571 |
| calendar | season_cos high | +0.759 |

**occupancy**

| group | formula | coefficient |
|---|---|---|
| thermal | Temperature high | -1.974 |
| light | Light high | +3.865 |
| air | CO2 high | +5.028 |
| calendar | weekday high AND hour_cos NOT high | -0.385 |

**skab**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_2__std24 high | +0.317 |
| electrical | current__std24 high AND voltage__std24 NOT high | +0.118 |
| thermal | thermocouple__std24 high AND thermocouple NOT high | +0.625 |
| hydraulic | flow_rate NOT high | +2.198 |

**skippd**

| group | formula | coefficient |
|---|---|---|
| power_history | pv_now high | +2.416 |
| clear_sky | pv_clear_target high | +4.255 |
| sun | cos_zenith high AND sin_azimuth NOT high | -1.107 |
| weather_forecast | gfs_wind_u high AND gfs_precipitation NOT high | +0.175 |
| emb:sky_image | emb:sky_image:like_prototype_1 high AND emb:sky_image:like_prototype_2 NOT high | +1.833 |
