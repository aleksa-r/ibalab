# E12_confirmation (confirmation)

Round 2, stage C: the set-ups chosen in E9-E10 on development splits, run once on the hold-out next to the default IBA model and the raw-variable benchmarks.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2291 |  | 1 |  | 0 |
| raw_lightgbm | 0.1465 |  | 1 |  | 1 |
| raw_linear | 0.3127 |  | 1 |  | 0 |
| tuned_overall | 0.1515 |  | 1 |  | 0 |
| tuned_readable | 0.1549 | 0.0010 | 3 |  | 40 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4931 |  | 1 |  | 4 |
| raw_lightgbm | 0.4878 |  | 1 |  | 9 |
| raw_linear | 0.3191 |  | 1 |  | 0 |
| tuned_overall | 0.4714 |  | 1 |  | 6 |
| tuned_readable | 0.4714 |  | 1 |  | 5 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 1.4713 |  | 1 | 6.0 | 0 |
| raw_lightgbm | 2.4557 |  | 1 |  | 0 |
| raw_linear | 1.6223 |  | 1 |  | 0 |
| tuned_overall | 1.5263 |  | 1 | 14.0 | 1 |
| tuned_readable | 1.4663 |  | 1 | 7.0 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3589 |  | 1 | 6.0 | 0 |
| raw_lightgbm | 0.5454 |  | 1 |  | 0 |
| raw_linear | 0.3957 |  | 1 |  | 0 |
| tuned_overall | 0.3654 |  | 1 | 18.0 | 0 |
| tuned_readable | 0.3761 |  | 1 | 9.0 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 2.6350 |  | 1 | 9.0 | 3 |
| raw_lightgbm | 1.7393 |  | 1 |  | 3 |
| raw_linear | 2.3396 |  | 1 |  | 1 |
| tuned_overall | 1.7528 |  | 1 | 19.0 | 3 |
| tuned_readable | 2.3915 | 0.0135 | 3 | 9.7 | 7 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2036 |  | 1 | 6.0 | 2 |
| raw_lightgbm | 0.2067 |  | 1 |  | 2 |
| raw_linear | 0.1972 |  | 1 |  | 2 |
| tuned_overall | 0.2013 | 0.0017 | 3 | 12.7 | 51 |
| tuned_readable | 0.2009 | 0.0040 | 3 | 8.3 | 27 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.1344 |  | 1 | 5.0 | 0 |
| raw_lightgbm | 0.0957 |  | 1 |  | 0 |
| raw_linear | 0.0696 |  | 1 |  | 0 |
| tuned_overall | 0.0541 | 0.0001 | 3 | 5.0 | 7 |
| tuned_readable | 0.0541 | 0.0001 | 3 | 5.0 | 7 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3614 |  | 1 | 6.0 | 0 |
| raw_lightgbm | 0.4204 |  | 1 |  | 0 |
| raw_linear | 0.3672 |  | 1 |  | 0 |
| tuned_overall | 0.3982 |  | 1 | 12.0 | 0 |
| tuned_readable | 0.3637 |  | 1 | 6.0 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 3.9193 |  | 1 | 7.0 | 0 |
| raw_lightgbm | 3.6631 |  | 1 |  | 0 |
| raw_linear | 3.6571 |  | 1 |  | 0 |
| tuned_overall | 3.6290 | 0.0789 | 3 | 5.7 | 1 |
| tuned_readable | 3.6290 | 0.0789 | 3 | 5.7 | 1 |

## Paired comparison against `default_iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | raw_lightgbm | 330 | -0.08263 | -36.06 | [-0.13416, -0.02506] | 0.002 | – |
| crop | raw_linear | 330 | +0.08354 | +36.46 | [+0.04450, +0.11257] | 0.000 | – |
| crop | tuned_overall | 330 | -0.07765 | -33.89 | [-0.10294, -0.05430] | 0.000 | – |
| crop | tuned_readable | 330 | -0.07419 | -32.38 | [-0.09553, -0.05732] | 0.000 | – |
| dsads | raw_lightgbm | 2280 | -0.00523 | -1.06 | [-0.27406, +0.24631] | 0.968 | – |
| dsads | raw_linear | 2280 | -0.17399 | -35.29 | [-0.46899, +0.05432] | 0.187 | – |
| dsads | tuned_overall | 2280 | -0.02162 | -4.39 | [-0.10503, +0.05873] | 0.602 | – |
| dsads | tuned_readable | 2280 | -0.02162 | -4.39 | [-0.10503, +0.05873] | 0.602 | – |
| ett_change | raw_lightgbm | 2613 | +3.86558 | +178.56 | [+3.00456, +4.67542] | 0.000 | – |
| ett_change | raw_linear | 2613 | +0.46712 | +21.58 | [+0.30385, +0.63685] | 0.000 | – |
| ett_change | tuned_overall | 2613 | +0.16490 | +7.62 | [+0.02878, +0.29663] | 0.021 | – |
| ett_change | tuned_readable | 2613 | -0.01492 | -0.69 | [-0.11290, +0.07183] | 0.757 | – |
| ett_rise | raw_lightgbm | 2613 | +0.18652 | +51.98 | [+0.13779, +0.23403] | 0.000 | – |
| ett_rise | raw_linear | 2613 | +0.03689 | +10.28 | [+0.02038, +0.05346] | 0.000 | – |
| ett_rise | tuned_overall | 2613 | +0.00656 | +1.83 | [-0.00742, +0.02124] | 0.371 | – |
| ett_rise | tuned_readable | 2613 | +0.01722 | +4.80 | [+0.00278, +0.03267] | 0.025 | – |
| jena_change | raw_lightgbm | 10506 | -3.91778 | -56.43 | [-4.35654, -3.51842] | 0.000 | – |
| jena_change | raw_linear | 10506 | -1.46920 | -21.16 | [-1.66584, -1.27245] | 0.000 | – |
| jena_change | tuned_overall | 10506 | -3.87082 | -55.75 | [-4.31821, -3.45870] | 0.000 | – |
| jena_change | tuned_readable | 10506 | -1.22355 | -17.62 | [-1.39686, -1.05319] | 0.000 | – |
| jena_frost | raw_lightgbm | 10506 | +0.00302 | +1.48 | [-0.02137, +0.02765] | 0.811 | – |
| jena_frost | raw_linear | 10506 | -0.00645 | -3.17 | [-0.01474, +0.00155] | 0.116 | – |
| jena_frost | tuned_overall | 10506 | -0.00233 | -1.15 | [-0.01191, +0.00740] | 0.636 | – |
| jena_frost | tuned_readable | 10506 | -0.00274 | -1.34 | [-0.01141, +0.00599] | 0.538 | – |
| occupancy | raw_lightgbm | 12417 | -0.03876 | -28.83 | [-0.07028, -0.00267] | 0.027 | 0.946 |
| occupancy | raw_linear | 12417 | -0.06483 | -48.22 | [-0.08705, -0.04300] | 0.000 | 0.673 |
| occupancy | tuned_overall | 12417 | -0.08035 | -59.77 | [-0.10330, -0.05782] | 0.000 | 0.663 |
| occupancy | tuned_readable | 12417 | -0.08035 | -59.77 | [-0.10330, -0.05782] | 0.000 | 0.663 |
| skab | raw_lightgbm | 1178 | +0.22799 | +26.90 | [-0.04216, +0.53942] | 0.112 | – |
| skab | raw_linear | 1178 | +2.74474 | +323.80 | [+1.03206, +4.91090] | 0.006 | – |
| skab | tuned_overall | 1178 | +0.92557 | +109.19 | [+0.60232, +1.33859] | 0.000 | – |
| skab | tuned_readable | 1178 | +0.08202 | +9.68 | [-0.04639, +0.25383] | 0.285 | – |
| skippd | raw_lightgbm | 1773 | -1.94306 | -12.65 | [-3.50412, -0.44730] | 0.010 | – |
| skippd | raw_linear | 1773 | -1.98695 | -12.93 | [-3.26064, -0.77089] | 0.002 | – |
| skippd | tuned_overall | 1773 | -2.18721 | -14.24 | [-3.21815, -1.25052] | 0.000 | – |
| skippd | tuned_readable | 1773 | -2.18721 | -14.24 | [-3.21815, -1.25052] | 0.000 | – |

## Formulas of `tuned_readable` (final split)

**crop** (one formula per class; 4 of 22 classes shown)

- *apple*: around_N: N__log NOT high AND temperature NOT high · around_P: P__log NOT high · around_K: humidity high AND humidity__log NOT high · around_rainfall: rainfall NOT high AND rainfall__log NOT high
- *banana*: around_N: N__log high · around_P: P NOT high AND P__log NOT high · around_K: K high AND humidity__log high AND K__log NOT high · around_rainfall: rainfall high AND rainfall__log NOT high
- *blackgram*: around_N: N__log high AND temperature high AND N NOT high · around_P: P high AND P__log NOT high · around_K: K high AND humidity NOT high AND humidity__log NOT high · around_rainfall: rainfall high AND rainfall__log NOT high
- *chickpea*: around_N: N NOT high AND temperature NOT high · around_P: ph NOT high · around_K: humidity NOT high AND humidity__log NOT high · around_rainfall: rainfall NOT high AND rainfall__log NOT high

**dsads** (one formula per class; 4 of 19 classes shown)

- *ascending stairs*: torso_acc: torso__acc__x_std high AND torso__acc__y_mean NOT high AND torso__acc__z_mean NOT high · torso_gyro: torso__gyro__x_mean high AND torso__gyro__y_mean NOT high AND torso__gyro__y_std NOT high · torso_mag: torso__mag__y_mean high · right_arm_acc: right_arm__acc__x_mean high AND right_arm__acc__y_mean NOT high AND right_arm__acc__z_mean NOT high · right_arm_gyro: right_arm__gyro__x_std high AND right_arm__gyro__y_std NOT high AND right_arm__gyro__z_std NOT high · right_arm_mag: right_arm__mag__y_mean high AND right_arm__mag__x_mean NOT high AND right_arm__mag__z_mean NOT high · left_arm_acc: left_arm__acc__x_mean high AND left_arm__acc__y_mean high · left_arm_gyro: left_arm__gyro__x_std high AND left_arm__gyro__y_std NOT high AND left_arm__gyro__z_std NOT high · left_arm_mag: left_arm__mag__y_mean high AND left_arm__mag__z_mean high · right_leg_acc: right_leg__acc__x_std high AND right_leg__acc__y_mean NOT high AND right_leg__acc__y_std NOT high · right_leg_gyro: right_leg__gyro__x_mean high AND right_leg__gyro__y_mean high · right_leg_mag: right_leg__mag__z_mean high · left_leg_acc: left_leg__acc__x_std high AND left_leg__acc__y_mean high AND left_leg__acc__z_std NOT high · left_leg_gyro: left_leg__gyro__x_mean NOT high · left_leg_mag: left_leg__mag__x_std high AND left_leg__mag__y_std NOT high AND left_leg__mag__z_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_4 high AND emb:motion_code:like_prototype_1 NOT high
- *cycling, horizontal position*: torso_acc: torso__acc__y_mean high AND torso__acc__x_std NOT high AND torso__acc__z_std NOT high · torso_gyro: torso__gyro__x_std NOT high · torso_mag: torso__mag__z_mean high AND torso__mag__y_mean NOT high AND torso__mag__y_std NOT high · right_arm_acc: right_arm__acc__z_mean high AND right_arm__acc__x_std NOT high AND right_arm__acc__y_std NOT high · right_arm_gyro: right_arm__gyro__y_std NOT high · right_arm_mag: right_arm__mag__y_std NOT high · left_arm_acc: left_arm__acc__z_mean high AND left_arm__acc__x_std NOT high · left_arm_gyro: left_arm__gyro__z_std NOT high · left_arm_mag: left_arm__mag__x_mean NOT high AND left_arm__mag__y_mean NOT high AND left_arm__mag__z_mean NOT high · right_leg_acc: right_leg__acc__x_mean high AND right_leg__acc__y_mean high AND right_leg__acc__y_std high · right_leg_gyro: right_leg__gyro__z_std high AND right_leg__gyro__x_mean NOT high AND right_leg__gyro__x_std NOT high · right_leg_mag: right_leg__mag__y_mean NOT high AND right_leg__mag__z_mean NOT high · left_leg_acc: left_leg__acc__x_mean high AND left_leg__acc__y_std high · left_leg_gyro: left_leg__gyro__z_std high AND left_leg__gyro__x_std NOT high AND left_leg__gyro__y_mean NOT high · left_leg_mag: left_leg__mag__y_mean high AND left_leg__mag__z_mean high AND left_leg__mag__x_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *cycling, vertical position*: torso_acc: torso__acc__x_mean high AND torso__acc__x_std NOT high · torso_gyro: torso__gyro__z_std high AND torso__gyro__x_std NOT high AND torso__gyro__y_std NOT high · torso_mag: torso__mag__y_mean high AND torso__mag__z_mean high AND torso__mag__x_mean NOT high · right_arm_acc: right_arm__acc__z_mean high AND right_arm__acc__x_std NOT high · right_arm_gyro: right_arm__gyro__z_std NOT high · right_arm_mag: right_arm__mag__x_mean NOT high AND right_arm__mag__z_mean NOT high AND right_arm__mag__z_std NOT high · left_arm_acc: left_arm__acc__z_mean high · left_arm_gyro: left_arm__gyro__z_std NOT high · left_arm_mag: left_arm__mag__y_mean high AND left_arm__mag__x_mean NOT high AND left_arm__mag__z_mean NOT high · right_leg_acc: right_leg__acc__y_mean high AND right_leg__acc__x_mean NOT high · right_leg_gyro: right_leg__gyro__z_std high AND right_leg__gyro__x_std NOT high AND right_leg__gyro__y_mean NOT high · right_leg_mag: right_leg__mag__y_std high AND right_leg__mag__z_mean high AND right_leg__mag__x_std NOT high · left_leg_acc: left_leg__acc__x_mean NOT high AND left_leg__acc__y_mean NOT high · left_leg_gyro: left_leg__gyro__z_std high AND left_leg__gyro__y_mean NOT high AND left_leg__gyro__y_std NOT high · left_leg_mag: left_leg__mag__y_mean high AND left_leg__mag__x_std NOT high AND left_leg__mag__z_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *descending stairs*: torso_acc: torso__acc__x_std high AND torso__acc__z_mean high AND torso__acc__z_std NOT high · torso_gyro: torso__gyro__y_mean high AND torso__gyro__x_mean NOT high AND torso__gyro__y_std NOT high · torso_mag: torso__mag__y_mean NOT high · right_arm_acc: right_arm__acc__x_mean high AND right_arm__acc__x_std high AND right_arm__acc__z_std NOT high · right_arm_gyro: right_arm__gyro__x_std high AND right_arm__gyro__y_std NOT high AND right_arm__gyro__z_std NOT high · right_arm_mag: right_arm__mag__z_mean high · left_arm_acc: left_arm__acc__x_mean high AND left_arm__acc__x_std high AND left_arm__acc__y_std NOT high · left_arm_gyro: left_arm__gyro__y_mean high · left_arm_mag: left_arm__mag__y_mean NOT high · right_leg_acc: right_leg__acc__z_std high AND right_leg__acc__x_std NOT high AND right_leg__acc__y_std NOT high · right_leg_gyro: right_leg__gyro__x_std high AND right_leg__gyro__y_mean NOT high AND right_leg__gyro__z_std NOT high · right_leg_mag: right_leg__mag__y_mean high AND right_leg__mag__z_mean NOT high · left_leg_acc: left_leg__acc__x_mean high AND left_leg__acc__x_std high AND left_leg__acc__y_mean high · left_leg_gyro: left_leg__gyro__x_mean high · left_leg_mag: left_leg__mag__z_mean high AND left_leg__mag__y_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_4 high

**ett_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | +0.222 |
| middle_voltage_load | MULL__z24 high AND MUFL__diff1 NOT high | +0.057 |
| low_voltage_load | LULL__z24 high | +0.149 |
| oil_temperature | OT__z24 NOT high | +0.460 |
| calendar | hour_sin__lag1 high | +0.796 |

**ett_rise**

| group | formula | coefficient |
|---|---|---|
| around_MUFL | hour_cos__diff1 NOT high | -0.171 |
| around_HULL | HULL__z24 high | +0.323 |
| around_LUFL | LULL__z24 high | +0.088 |
| around_OT | OT__z24 NOT high | +0.515 |
| around_hour_sin | hour_sin high AND hour_sin__z24 high AND hour_sin__diff1 NOT high | +1.118 |
| around_season_sin | season_sin__diff1 high AND season_sin__z24 NOT high | +0.363 |

**jena_change**

| group | formula | coefficient |
|---|---|---|
| around_h2o_conc | T__diff1 high AND T_potential__diff1 high AND vp_max NOT high | +1.024 |
| around_wind_x | pressure high AND wind_x NOT high | +0.428 |
| around_rel_humidity | rel_humidity high AND vp_deficit NOT high | +1.105 |
| around_wind_gust | wind_gust NOT high AND hour_cos__diff1 NOT high | +2.676 |
| around_hour_sin | hour_sin NOT high | +0.308 |
| around_season_cos | season_cos high | -0.916 |

**jena_frost**

| group | formula | coefficient |
|---|---|---|
| around_h2o_conc | T NOT high AND h2o_conc NOT high | +5.034 |
| around_rel_humidity | rel_humidity NOT high | +0.497 |
| around_wind_speed | wind_gust NOT high | +0.283 |
| around_wind_x | wind_x NOT high | -0.363 |
| around_hour_sin | hour_sin high | -0.349 |
| around_hour_cos | hour_cos NOT high | +0.331 |

**occupancy**

| group | formula | coefficient |
|---|---|---|
| thermal | Humidity__diff1 NOT high | -0.202 |
| light | Light NOT high | -3.244 |
| air | CO2 NOT high | -0.738 |
| calendar | hour_cos NOT high AND weekday NOT high | -5.582 |

**skab**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_2 high | +1.261 |
| electrical | current high AND voltage NOT high | +0.486 |
| thermal | temperature NOT high AND thermocouple NOT high | -0.151 |
| hydraulic | flow_rate NOT high | +2.071 |

**skippd**

| group | formula | coefficient |
|---|---|---|
| power_history | pv_now high | +3.037 |
| clear_sky | pv_clear_target NOT high | -3.379 |
| sun | sin_azimuth high AND cos_zenith NOT high | +0.361 |
| emb:sky_image | emb:sky_image:like_prototype_3 high | +1.606 |
