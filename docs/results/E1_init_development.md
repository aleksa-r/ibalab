# E1_init (development)

Is a formula chosen greedily from correlations (on training rows) a better starting state than a random formula? No search: the initial state is the model.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.2028 |  | 1 |  | 1 |
| random | 1.8058 | 0.4149 | 5 |  | 0 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.6281 |  | 1 | 17.0 | 3 |
| random | 0.8344 | 0.1214 | 5 | 20.4 | 1 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 1.9026 |  | 1 | 6.2 | 1 |
| random | 2.0242 | 0.1213 | 5 | 6.6 | 0 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.3841 |  | 1 | 7.2 | 0 |
| random | 0.4133 | 0.0365 | 5 | 6.6 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 2.7622 |  | 1 | 9.0 | 5 |
| random | 3.7700 | 0.5763 | 5 | 6.2 | 3 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.2090 |  | 1 | 5.8 | 3 |
| random | 0.2491 | 0.0639 | 5 | 5.6 | 2 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.0535 |  | 1 | 5.0 | 0 |
| random | 0.1279 | 0.1029 | 5 | 5.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.5999 |  | 1 | 6.5 | 0 |
| random | 0.4032 | 0.0739 | 5 | 5.0 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 3.0826 |  | 1 | 8.0 | 1 |
| random | 4.7042 | 1.6944 | 5 | 5.8 | 0 |

## Paired comparison against `correlation` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | random | 1870 | +1.60305 | +790.60 | [+1.58171, +1.62589] | 0.000 | 0.000 |
| dsads | random | 6840 | +0.20623 | +32.83 | [+0.08581, +0.31675] | 0.001 | 0.214 |
| ett_change | random | 10361 | +0.48929 | +13.52 | [+0.34722, +0.63654] | 0.000 | 0.371 |
| ett_rise | random | 10361 | +0.02920 | +7.60 | [+0.01973, +0.03867] | 0.000 | 0.319 |
| jena_change | random | 41671 | +6.84891 | +89.77 | [+6.47996, +7.24803] | 0.000 | 0.000 |
| jena_frost | random | 41671 | +0.04012 | +19.20 | [+0.03164, +0.04895] | 0.000 | 0.017 |
| occupancy | random | 5701 | +0.07446 | +139.24 | [+0.05567, +0.09441] | 0.000 | 0.320 |
| skab | random | 6751 | -0.13619 | -17.11 | [-0.25067, -0.03461] | 0.021 | 0.238 |
| skippd | random | 10616 | +14.92404 | +157.05 | [+13.66056, +16.13733] | 0.000 | 0.002 |

## Formulas of `correlation` (final split)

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
