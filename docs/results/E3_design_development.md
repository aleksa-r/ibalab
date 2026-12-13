# E3_design (development)

Sensitivity to the design choices: how predicates are scaled (rank vs min-max), the t-norm (product vs minimum), and how many literals a formula may have.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 0.2028 |  | 1 |  | 1 |
| minmax | 0.1724 |  | 1 |  | 1 |
| minimum_tnorm | 0.2024 |  | 1 |  | 1 |
| one_literal | 0.2062 |  | 1 |  | 0 |
| three_literals | 0.2049 |  | 1 |  | 1 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 0.6281 |  | 1 | 17.0 | 3 |
| minmax | 0.7625 |  | 1 | 18.0 | 3 |
| minimum_tnorm | 0.6069 |  | 1 | 16.5 | 3 |
| one_literal | 0.6001 |  | 1 | 16.0 | 2 |
| three_literals | 0.6174 |  | 1 | 17.2 | 3 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 1.9026 |  | 1 | 6.2 | 1 |
| minmax | 1.9112 |  | 1 | 7.0 | 1 |
| minimum_tnorm | 1.9153 |  | 1 | 5.5 | 1 |
| one_literal | 1.9090 |  | 1 | 5.0 | 1 |
| three_literals | 1.9127 |  | 1 | 7.5 | 0 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 0.3841 |  | 1 | 7.2 | 0 |
| minmax | 0.3800 |  | 1 | 6.5 | 0 |
| minimum_tnorm | 0.3826 |  | 1 | 8.8 | 0 |
| one_literal | 0.3749 |  | 1 | 5.0 | 0 |
| three_literals | 0.3852 |  | 1 | 8.2 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 2.7622 |  | 1 | 9.0 | 5 |
| minmax | 2.6808 |  | 1 | 7.8 | 3 |
| minimum_tnorm | 2.7586 |  | 1 | 9.0 | 5 |
| one_literal | 2.7521 |  | 1 | 5.0 | 4 |
| three_literals | 2.7365 |  | 1 | 11.0 | 6 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 0.2090 |  | 1 | 5.8 | 3 |
| minmax | 0.2019 |  | 1 | 6.0 | 2 |
| minimum_tnorm | 0.2083 |  | 1 | 5.8 | 2 |
| one_literal | 0.2120 |  | 1 | 5.0 | 2 |
| three_literals | 0.2090 |  | 1 | 5.8 | 3 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 0.0535 |  | 1 | 5.0 | 0 |
| minmax | 0.0336 |  | 1 | 4.8 | 0 |
| minimum_tnorm | 0.1152 |  | 1 | 5.0 | 0 |
| one_literal | 0.0648 |  | 1 | 4.0 | 0 |
| three_literals | 0.0535 |  | 1 | 5.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 0.5999 |  | 1 | 6.5 | 0 |
| minmax | 0.4034 |  | 1 | 5.8 | 0 |
| minimum_tnorm | 0.6099 |  | 1 | 7.2 | 0 |
| one_literal | 0.6506 |  | 1 | 4.0 | 0 |
| three_literals | 0.5998 |  | 1 | 7.5 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default | 3.0826 |  | 1 | 8.0 | 1 |
| minmax | 2.9303 |  | 1 | 7.8 | 1 |
| minimum_tnorm | 3.1588 |  | 1 | 6.5 | 1 |
| one_literal | 3.0950 |  | 1 | 5.0 | 0 |
| three_literals | 3.1313 |  | 1 | 10.0 | 1 |

## Paired comparison against `default` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | minimum_tnorm | 1870 | -0.00036 | -0.18 | [-0.00611, +0.00586] | 0.910 | 0.964 |
| crop | minmax | 1870 | -0.03036 | -14.98 | [-0.03868, -0.02281] | 0.000 | 0.015 |
| crop | one_literal | 1870 | +0.00344 | +1.70 | [-0.00003, +0.00654] | 0.036 | 0.485 |
| crop | three_literals | 1870 | +0.00214 | +1.06 | [-0.00019, +0.00462] | 0.086 | 0.142 |
| dsads | minimum_tnorm | 6840 | -0.02128 | -3.39 | [-0.07179, +0.02448] | 0.406 | 0.602 |
| dsads | minmax | 6840 | +0.13432 | +21.38 | [+0.06336, +0.19417] | 0.000 | 0.374 |
| dsads | one_literal | 6840 | -0.02806 | -4.47 | [-0.08576, +0.02671] | 0.346 | 0.488 |
| dsads | three_literals | 6840 | -0.01069 | -1.70 | [-0.02639, +0.00172] | 0.145 | 0.559 |
| ett_change | minimum_tnorm | 10361 | +0.04872 | +1.35 | [+0.03098, +0.06730] | 0.000 | 0.528 |
| ett_change | minmax | 10361 | +0.03294 | +0.91 | [+0.00420, +0.06246] | 0.028 | 0.580 |
| ett_change | one_literal | 10361 | +0.02461 | +0.68 | [+0.01099, +0.03816] | 0.000 | 0.498 |
| ett_change | three_literals | 10361 | +0.03870 | +1.07 | [+0.02379, +0.05350] | 0.000 | 0.459 |
| ett_rise | minimum_tnorm | 10361 | -0.00146 | -0.38 | [-0.00587, +0.00280] | 0.512 | 0.900 |
| ett_rise | minmax | 10361 | -0.00409 | -1.06 | [-0.00644, -0.00163] | 0.001 | 0.539 |
| ett_rise | one_literal | 10361 | -0.00914 | -2.38 | [-0.01170, -0.00649] | 0.000 | 0.515 |
| ett_rise | three_literals | 10361 | +0.00112 | +0.29 | [+0.00031, +0.00193] | 0.006 | 0.390 |
| jena_change | minimum_tnorm | 41671 | -0.01996 | -0.26 | [-0.05866, +0.02037] | 0.319 | 0.530 |
| jena_change | minmax | 41671 | -0.44308 | -5.81 | [-0.50574, -0.38248] | 0.000 | 0.014 |
| jena_change | one_literal | 41671 | -0.05551 | -0.73 | [-0.10476, -0.00494] | 0.027 | 0.365 |
| jena_change | three_literals | 41671 | -0.14140 | -1.85 | [-0.18860, -0.09649] | 0.000 | 0.102 |
| jena_frost | minimum_tnorm | 41671 | -0.00069 | -0.33 | [-0.00137, +0.00000] | 0.047 | 0.453 |
| jena_frost | minmax | 41671 | -0.00711 | -3.40 | [-0.01012, -0.00413] | 0.000 | 0.508 |
| jena_frost | one_literal | 41671 | +0.00294 | +1.41 | [+0.00079, +0.00495] | 0.005 | 0.444 |
| jena_frost | three_literals | 41671 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| occupancy | minimum_tnorm | 5701 | +0.06170 | +115.38 | [+0.01854, +0.11726] | 0.018 | 0.553 |
| occupancy | minmax | 5701 | -0.01990 | -37.20 | [-0.04066, -0.00198] | 0.045 | 0.574 |
| occupancy | one_literal | 5701 | +0.01131 | +21.14 | [+0.00007, +0.02313] | 0.064 | 0.691 |
| occupancy | three_literals | 5701 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| skab | minimum_tnorm | 6751 | -0.02338 | -2.94 | [-0.05137, +0.00432] | 0.110 | 0.858 |
| skab | minmax | 6751 | -0.14636 | -18.39 | [-0.28026, -0.03070] | 0.033 | 0.315 |
| skab | one_literal | 6751 | -0.05936 | -7.46 | [-0.10938, -0.01108] | 0.019 | 0.495 |
| skab | three_literals | 6751 | +0.00059 | +0.07 | [-0.00433, +0.00494] | 0.814 | 0.716 |
| skippd | minimum_tnorm | 10616 | +0.47545 | +5.00 | [+0.12233, +0.84179] | 0.012 | 0.461 |
| skippd | minmax | 10616 | -0.91606 | -9.64 | [-1.21893, -0.62702] | 0.000 | 0.076 |
| skippd | one_literal | 10616 | +0.07614 | +0.80 | [-0.25985, +0.43097] | 0.666 | 0.811 |
| skippd | three_literals | 10616 | +0.30261 | +3.18 | [+0.01314, +0.59870] | 0.050 | 0.558 |

## Formulas of `default` (final split)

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
