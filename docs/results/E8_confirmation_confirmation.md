# E8_confirmation (confirmation)

Confirmation on data never used during development (the last 15% of each time series, the last experiments or days, the fixed test periods of occupancy and dsads, a stratified 15% of crop). The variants were frozen from E0-E7 before this run: the default IBA model, IBA with a formula search from the correlation start and from the language-model start (draw 0), IBA with min-max predicates, and two models on all raw variables.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 0.2291 |  | 1 |  | 0 |
| iba_abc | 0.2275 |  | 1 |  | 34 |
| iba_llm_abc | 0.2306 |  | 1 |  | 34 |
| iba_minmax | 0.1950 |  | 1 |  | 0 |
| raw_linear | 0.3127 |  | 1 |  | 0 |
| raw_lightgbm | 0.1465 |  | 1 |  | 1 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 0.4931 |  | 1 |  | 4 |
| iba_abc | 0.4519 |  | 1 |  | 99 |
| iba_llm_abc | 0.5100 |  | 1 |  | 98 |
| iba_minmax | 0.5101 |  | 1 |  | 4 |
| raw_linear | 0.3191 |  | 1 |  | 0 |
| raw_lightgbm | 0.4878 |  | 1 |  | 9 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 1.4713 |  | 1 | 6.0 | 0 |
| iba_abc | 1.4628 |  | 1 | 6.0 | 1 |
| iba_llm_abc | 1.4338 |  | 1 | 6.0 | 1 |
| iba_minmax | 1.4278 |  | 1 | 6.0 | 0 |
| raw_linear | 1.6223 |  | 1 |  | 0 |
| raw_lightgbm | 2.4557 |  | 1 |  | 0 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 0.3589 |  | 1 | 6.0 | 0 |
| iba_abc | 0.3372 |  | 1 | 4.0 | 4 |
| iba_llm_abc | 0.3396 |  | 1 | 3.0 | 4 |
| iba_minmax | 0.3419 |  | 1 | 5.0 | 0 |
| raw_linear | 0.3957 |  | 1 |  | 0 |
| raw_lightgbm | 0.5454 |  | 1 |  | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 2.6350 |  | 1 | 9.0 | 3 |
| iba_abc | 2.4837 |  | 1 | 8.0 | 6 |
| iba_llm_abc | 2.5249 |  | 1 | 6.0 | 6 |
| iba_minmax | 2.5632 |  | 1 | 8.0 | 2 |
| raw_linear | 2.3396 |  | 1 |  | 1 |
| raw_lightgbm | 1.7393 |  | 1 |  | 3 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 0.2036 |  | 1 | 6.0 | 2 |
| iba_abc | 0.2063 |  | 1 | 6.0 | 18 |
| iba_llm_abc | 0.2067 |  | 1 | 6.0 | 17 |
| iba_minmax | 0.1993 |  | 1 | 6.0 | 1 |
| raw_linear | 0.1972 |  | 1 |  | 1 |
| raw_lightgbm | 0.2067 |  | 1 |  | 2 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 0.1344 |  | 1 | 5.0 | 0 |
| iba_abc | 0.0649 |  | 1 | 4.0 | 6 |
| iba_llm_abc | 0.0649 |  | 1 | 4.0 | 6 |
| iba_minmax | 0.0594 |  | 1 | 5.0 | 0 |
| raw_linear | 0.0696 |  | 1 |  | 0 |
| raw_lightgbm | 0.0957 |  | 1 |  | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 0.3614 |  | 1 | 6.0 | 0 |
| iba_abc | 0.4738 |  | 1 | 5.0 | 2 |
| iba_llm_abc | 0.3659 |  | 1 | 5.0 | 2 |
| iba_minmax | 0.3902 |  | 1 | 6.0 | 0 |
| raw_linear | 0.3672 |  | 1 |  | 0 |
| raw_lightgbm | 0.4204 |  | 1 |  | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba | 3.9193 |  | 1 | 7.0 | 0 |
| iba_abc | 3.8048 |  | 1 | 7.0 | 1 |
| iba_llm_abc | 3.5720 |  | 1 | 7.0 | 1 |
| iba_minmax | 3.7129 |  | 1 | 6.0 | 0 |
| raw_linear | 3.6571 |  | 1 |  | 0 |
| raw_lightgbm | 3.6631 |  | 1 |  | 0 |

## Paired comparison against `iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | iba_abc | 330 | -0.00162 | -0.71 | [-0.01241, +0.00709] | 0.746 | – |
| crop | iba_llm_abc | 330 | +0.00147 | +0.64 | [-0.00604, +0.00798] | 0.679 | – |
| crop | iba_minmax | 330 | -0.03415 | -14.91 | [-0.05858, -0.01632] | 0.001 | – |
| crop | raw_lightgbm | 330 | -0.08263 | -36.06 | [-0.13416, -0.02506] | 0.002 | – |
| crop | raw_linear | 330 | +0.08354 | +36.46 | [+0.04450, +0.11257] | 0.000 | – |
| dsads | iba_abc | 2280 | -0.04118 | -8.35 | [-0.10855, +0.01849] | 0.214 | – |
| dsads | iba_llm_abc | 2280 | +0.01690 | +3.43 | [-0.07953, +0.10762] | 0.718 | – |
| dsads | iba_minmax | 2280 | +0.01702 | +3.45 | [-0.05995, +0.10222] | 0.674 | – |
| dsads | raw_lightgbm | 2280 | -0.00523 | -1.06 | [-0.27406, +0.24631] | 0.968 | – |
| dsads | raw_linear | 2280 | -0.17399 | -35.29 | [-0.46899, +0.05432] | 0.187 | – |
| ett_change | iba_abc | 2613 | -0.02500 | -1.15 | [-0.07638, +0.02657] | 0.343 | – |
| ett_change | iba_llm_abc | 2613 | -0.10900 | -5.04 | [-0.21064, -0.00919] | 0.033 | – |
| ett_change | iba_minmax | 2613 | -0.12632 | -5.83 | [-0.15678, -0.09484] | 0.000 | – |
| ett_change | raw_lightgbm | 2613 | +3.86558 | +178.56 | [+3.00456, +4.67542] | 0.000 | – |
| ett_change | raw_linear | 2613 | +0.46712 | +21.58 | [+0.30385, +0.63685] | 0.000 | – |
| ett_rise | iba_abc | 2613 | -0.02161 | -6.02 | [-0.02660, -0.01696] | 0.000 | – |
| ett_rise | iba_llm_abc | 2613 | -0.01921 | -5.35 | [-0.02387, -0.01437] | 0.000 | – |
| ett_rise | iba_minmax | 2613 | -0.01690 | -4.71 | [-0.02035, -0.01316] | 0.000 | – |
| ett_rise | raw_lightgbm | 2613 | +0.18652 | +51.98 | [+0.13779, +0.23403] | 0.000 | – |
| ett_rise | raw_linear | 2613 | +0.03689 | +10.28 | [+0.02038, +0.05346] | 0.000 | – |
| jena_change | iba_abc | 10506 | -0.77413 | -11.15 | [-0.91288, -0.64928] | 0.000 | – |
| jena_change | iba_llm_abc | 10506 | -0.56775 | -8.18 | [-0.89888, -0.23632] | 0.001 | – |
| jena_change | iba_minmax | 10506 | -0.37302 | -5.37 | [-0.47199, -0.26265] | 0.000 | – |
| jena_change | raw_lightgbm | 10506 | -3.91778 | -56.43 | [-4.35654, -3.51842] | 0.000 | – |
| jena_change | raw_linear | 10506 | -1.46920 | -21.16 | [-1.66584, -1.27245] | 0.000 | – |
| jena_frost | iba_abc | 10506 | +0.00271 | +1.33 | [-0.00720, +0.01314] | 0.603 | – |
| jena_frost | iba_llm_abc | 10506 | +0.00306 | +1.50 | [-0.00592, +0.01197] | 0.497 | – |
| jena_frost | iba_minmax | 10506 | -0.00429 | -2.11 | [-0.00920, +0.00029] | 0.083 | – |
| jena_frost | raw_lightgbm | 10506 | +0.00302 | +1.48 | [-0.02137, +0.02765] | 0.811 | – |
| jena_frost | raw_linear | 10506 | -0.00645 | -3.17 | [-0.01474, +0.00155] | 0.116 | – |
| occupancy | iba_abc | 12417 | -0.06953 | -51.71 | [-0.09218, -0.04803] | 0.000 | 0.697 |
| occupancy | iba_llm_abc | 12417 | -0.06953 | -51.71 | [-0.09218, -0.04803] | 0.000 | 0.697 |
| occupancy | iba_minmax | 12417 | -0.07502 | -55.80 | [-0.09566, -0.05451] | 0.000 | 0.642 |
| occupancy | raw_lightgbm | 12417 | -0.03876 | -28.83 | [-0.07028, -0.00267] | 0.027 | 0.946 |
| occupancy | raw_linear | 12417 | -0.06483 | -48.22 | [-0.08705, -0.04300] | 0.000 | 0.673 |
| skab | iba_abc | 1178 | -0.07231 | -8.53 | [-0.34177, +0.18455] | 0.603 | – |
| skab | iba_llm_abc | 1178 | +0.02451 | +2.89 | [-0.17674, +0.23480] | 0.814 | – |
| skab | iba_minmax | 1178 | -0.19599 | -23.12 | [-0.40279, -0.02130] | 0.046 | – |
| skab | raw_lightgbm | 1178 | +0.22799 | +26.90 | [-0.04216, +0.53942] | 0.112 | – |
| skab | raw_linear | 1178 | +2.74474 | +323.80 | [+1.03206, +4.91090] | 0.006 | – |
| skippd | iba_abc | 1773 | -0.88466 | -5.76 | [-1.91384, +0.03301] | 0.081 | – |
| skippd | iba_llm_abc | 1773 | -2.60233 | -16.94 | [-3.66103, -1.57762] | 0.000 | – |
| skippd | iba_minmax | 1773 | -1.57581 | -10.26 | [-2.45079, -0.75603] | 0.000 | – |
| skippd | raw_lightgbm | 1773 | -1.94306 | -12.65 | [-3.50412, -0.44730] | 0.010 | – |
| skippd | raw_linear | 1773 | -1.98695 | -12.93 | [-3.26064, -0.77089] | 0.002 | – |

## Formulas of `iba` (final split)

**crop** (one formula per class; 4 of 22 classes shown)

- *apple*: soil: P high · climate: humidity high AND temperature NOT high
- *banana*: soil: N high AND P high · climate: rainfall high AND humidity NOT high
- *blackgram*: soil: P high AND K NOT high · climate: temperature high AND humidity NOT high
- *chickpea*: soil: P high AND ph high · climate: humidity NOT high

**dsads** (one formula per class; 4 of 19 classes shown)

- *ascending stairs*: torso_acc: torso__acc__x_std high AND torso__acc__z_mean NOT high · torso_gyro: torso__gyro__z_std high AND torso__gyro__y_mean NOT high · torso_mag: torso__mag__x_std high AND torso__mag__y_mean high · right_arm_acc: right_arm__acc__x_mean high AND right_arm__acc__y_mean NOT high · right_arm_gyro: right_arm__gyro__x_std high AND right_arm__gyro__y_std NOT high · right_arm_mag: right_arm__mag__y_mean high AND right_arm__mag__z_mean NOT high · left_arm_acc: left_arm__acc__x_mean high AND left_arm__acc__y_mean high · left_arm_gyro: left_arm__gyro__x_std high AND left_arm__gyro__y_std NOT high · left_arm_mag: left_arm__mag__x_std high AND left_arm__mag__z_mean high · right_leg_acc: right_leg__acc__x_std high AND right_leg__acc__z_std NOT high · right_leg_gyro: right_leg__gyro__y_mean high AND right_leg__gyro__x_std NOT high · right_leg_mag: right_leg__mag__x_std high AND right_leg__mag__z_mean high · left_leg_acc: left_leg__acc__x_std high AND left_leg__acc__z_std NOT high · left_leg_gyro: left_leg__gyro__x_mean NOT high AND left_leg__gyro__x_std NOT high · left_leg_mag: left_leg__mag__x_std high AND left_leg__mag__z_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_4 high AND emb:motion_code:like_prototype_1 NOT high
- *cycling, horizontal position*: torso_acc: torso__acc__y_mean high AND torso__acc__z_std NOT high · torso_gyro: torso__gyro__z_std high AND torso__gyro__x_std NOT high · torso_mag: torso__mag__z_mean high AND torso__mag__z_std NOT high · right_arm_acc: right_arm__acc__x_mean NOT high AND right_arm__acc__x_std NOT high · right_arm_gyro: right_arm__gyro__x_std high AND right_arm__gyro__y_std NOT high · right_arm_mag: right_arm__mag__z_mean high AND right_arm__mag__y_std NOT high · left_arm_acc: left_arm__acc__z_mean high AND left_arm__acc__x_std NOT high · left_arm_gyro: left_arm__gyro__x_std high AND left_arm__gyro__z_std NOT high · left_arm_mag: left_arm__mag__x_mean NOT high AND left_arm__mag__z_mean NOT high · right_leg_acc: right_leg__acc__x_std high AND right_leg__acc__y_mean high · right_leg_gyro: right_leg__gyro__z_std high AND right_leg__gyro__x_std NOT high · right_leg_mag: right_leg__mag__x_mean NOT high AND right_leg__mag__z_mean NOT high · left_leg_acc: left_leg__acc__x_mean high AND left_leg__acc__x_std high · left_leg_gyro: left_leg__gyro__z_std high AND left_leg__gyro__x_std NOT high · left_leg_mag: left_leg__mag__x_std high AND left_leg__mag__x_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *cycling, vertical position*: torso_acc: torso__acc__y_std high AND torso__acc__x_std NOT high · torso_gyro: torso__gyro__z_std high AND torso__gyro__y_std NOT high · torso_mag: torso__mag__y_mean high AND torso__mag__z_mean high · right_arm_acc: right_arm__acc__z_mean high · right_arm_gyro: right_arm__gyro__y_std high AND right_arm__gyro__z_std NOT high · right_arm_mag: right_arm__mag__x_mean NOT high AND right_arm__mag__z_mean NOT high · left_arm_acc: left_arm__acc__z_mean high · left_arm_gyro: left_arm__gyro__y_std high AND left_arm__gyro__z_std NOT high · left_arm_mag: left_arm__mag__y_mean high AND left_arm__mag__z_std NOT high · right_leg_acc: right_leg__acc__x_std high AND right_leg__acc__y_mean high · right_leg_gyro: right_leg__gyro__z_std high AND right_leg__gyro__x_std NOT high · right_leg_mag: right_leg__mag__z_mean high AND right_leg__mag__x_std NOT high · left_leg_acc: left_leg__acc__x_std high AND left_leg__acc__y_mean NOT high · left_leg_gyro: left_leg__gyro__z_std high AND left_leg__gyro__y_mean NOT high · left_leg_mag: left_leg__mag__y_mean high AND left_leg__mag__z_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *descending stairs*: torso_acc: torso__acc__x_std high AND torso__acc__z_mean high · torso_gyro: torso__gyro__y_mean high AND torso__gyro__z_std high · torso_mag: torso__mag__z_mean high AND torso__mag__y_mean NOT high · right_arm_acc: right_arm__acc__x_mean high AND right_arm__acc__x_std high · right_arm_gyro: right_arm__gyro__x_std high AND right_arm__gyro__y_std NOT high · right_arm_mag: right_arm__mag__z_mean high · left_arm_acc: left_arm__acc__x_mean high AND left_arm__acc__x_std high · left_arm_gyro: left_arm__gyro__x_std high AND left_arm__gyro__y_mean high · left_arm_mag: left_arm__mag__y_mean NOT high · right_leg_acc: right_leg__acc__x_mean high AND right_leg__acc__z_std high · right_leg_gyro: right_leg__gyro__x_std high AND right_leg__gyro__y_mean NOT high · right_leg_mag: right_leg__mag__y_mean high AND right_leg__mag__z_mean NOT high · left_leg_acc: left_leg__acc__x_std high AND left_leg__acc__y_std NOT high · left_leg_gyro: left_leg__gyro__x_mean high AND left_leg__gyro__x_std high · left_leg_mag: left_leg__mag__z_mean high AND left_leg__mag__y_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_4 high

**ett_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 NOT high | +0.109 |
| middle_voltage_load | MUFL__diff1 NOT high | +0.118 |
| low_voltage_load | LUFL high AND LULL__diff1 high | +0.107 |
| oil_temperature | OT NOT high | +0.225 |
| calendar | hour_cos__diff1 NOT high | +0.946 |

**ett_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 NOT high | +0.061 |
| middle_voltage_load | MUFL__diff1 NOT high | +0.213 |
| low_voltage_load | LULL high | +0.137 |
| oil_temperature | OT high AND OT__diff1 high | +0.040 |
| calendar | hour_cos__diff1 NOT high | +1.056 |

**jena_change**

| group | formula | coefficient |
|---|---|---|
| pressure | air_density high AND air_density__diff1 NOT high | +1.207 |
| temperature | T__diff1 high AND T_potential NOT high | -1.092 |
| humidity | rel_humidity high AND vp_max__diff1 high | +0.791 |
| wind | wind_gust__diff1 high AND wind_gust NOT high | +0.483 |
| calendar | hour_sin high | +2.611 |

**jena_frost**

| group | formula | coefficient |
|---|---|---|
| pressure | air_density high | +1.094 |
| temperature | dew_point NOT high | +6.943 |
| humidity | h2o_conc NOT high | -3.522 |
| wind | wind_x high AND wind_y high | +0.546 |
| calendar | season_cos high | +0.698 |

**occupancy**

| group | formula | coefficient |
|---|---|---|
| thermal | Temperature high | -1.717 |
| light | Light high | +4.288 |
| air | CO2 high | +4.181 |
| calendar | weekday high AND hour_cos NOT high | -0.287 |

**skab**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_2__std24 high | +0.884 |
| electrical | current__std24 high AND voltage__std24 NOT high | +0.218 |
| thermal | thermocouple__std24 high AND temperature NOT high | -0.264 |
| hydraulic | flow_rate NOT high | +1.481 |

**skippd**

| group | formula | coefficient |
|---|---|---|
| power_history | pv_now high | +3.269 |
| clear_sky | pv_clear_target high | +3.106 |
| sun | cos_zenith high AND sin_azimuth NOT high | -0.308 |
| weather_forecast | gfs_wind_u high AND gfs_precipitation NOT high | +0.255 |
| emb:sky_image | emb:sky_image:like_prototype_3 high | +1.607 |

## Formulas of `iba_abc` (final split)

**crop** (one formula per class; 4 of 22 classes shown)

- *apple*: soil: P high AND N NOT high · climate: humidity high AND rainfall high
- *banana*: soil: N high AND P high · climate: humidity high AND rainfall high
- *blackgram*: soil: P high AND K NOT high · climate: temperature high
- *chickpea*: soil: P high AND ph high · climate: humidity NOT high AND rainfall NOT high

**dsads** (one formula per class; 4 of 19 classes shown)

- *ascending stairs*: torso_gyro: torso__gyro__z_std high AND torso__gyro__y_mean NOT high · torso_mag: torso__mag__x_std high AND torso__mag__y_mean high · right_arm_acc: right_arm__acc__x_mean high AND right_arm__acc__y_mean high · right_arm_gyro: right_arm__gyro__x_std high · left_arm_acc: left_arm__acc__y_mean high AND left_arm__acc__z_mean high · left_arm_mag: left_arm__mag__x_std high · right_leg_acc: right_leg__acc__x_std high AND right_leg__acc__z_std NOT high · right_leg_gyro: right_leg__gyro__y_mean high AND right_leg__gyro__x_std NOT high · right_leg_mag: right_leg__mag__z_mean high · left_leg_acc: left_leg__acc__y_mean high AND left_leg__acc__z_std high · left_leg_gyro: left_leg__gyro__y_mean NOT high · left_leg_mag: left_leg__mag__z_std high AND left_leg__mag__z_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_4 high AND emb:motion_code:like_prototype_1 NOT high
- *cycling, horizontal position*: torso_acc: torso__acc__y_mean high AND torso__acc__z_std high · torso_mag: torso__mag__z_mean high AND torso__mag__z_std NOT high · right_arm_acc: right_arm__acc__x_std NOT high AND right_arm__acc__y_mean NOT high · right_arm_gyro: right_arm__gyro__z_std NOT high · right_arm_mag: right_arm__mag__z_mean high AND right_arm__mag__y_std NOT high · left_arm_acc: left_arm__acc__x_std NOT high · left_arm_mag: left_arm__mag__x_mean NOT high AND left_arm__mag__z_mean NOT high · right_leg_acc: right_leg__acc__x_std high AND right_leg__acc__y_mean high · right_leg_mag: right_leg__mag__x_mean NOT high AND right_leg__mag__z_mean NOT high · left_leg_acc: left_leg__acc__x_mean high AND left_leg__acc__x_std high · left_leg_gyro: left_leg__gyro__x_std NOT high AND left_leg__gyro__z_std NOT high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_4 high
- *cycling, vertical position*: torso_gyro: torso__gyro__z_std high AND torso__gyro__y_std NOT high · torso_mag: torso__mag__y_mean high AND torso__mag__z_mean high · right_arm_acc: right_arm__acc__x_mean high AND right_arm__acc__z_std NOT high · right_arm_gyro: right_arm__gyro__y_std high AND right_arm__gyro__z_std NOT high · left_arm_acc: left_arm__acc__z_mean NOT high · left_arm_gyro: left_arm__gyro__y_std high AND left_arm__gyro__z_std NOT high · left_arm_mag: left_arm__mag__y_mean high AND left_arm__mag__z_std NOT high · right_leg_acc: right_leg__acc__y_std high AND right_leg__acc__x_std NOT high · right_leg_gyro: right_leg__gyro__z_std high AND right_leg__gyro__x_std NOT high · right_leg_mag: right_leg__mag__y_std high AND right_leg__mag__x_std NOT high · left_leg_acc: left_leg__acc__y_std high · left_leg_gyro: left_leg__gyro__z_std high · left_leg_mag: left_leg__mag__y_mean high AND left_leg__mag__z_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *descending stairs*: torso_acc: torso__acc__x_std high AND torso__acc__z_mean high · torso_gyro: torso__gyro__y_mean high AND torso__gyro__z_std high · torso_mag: torso__mag__z_mean high AND torso__mag__y_mean NOT high · right_arm_gyro: right_arm__gyro__y_mean NOT high · right_arm_mag: right_arm__mag__z_mean high · left_arm_acc: left_arm__acc__x_mean high · left_arm_mag: left_arm__mag__z_mean NOT high · right_leg_acc: right_leg__acc__x_mean high AND right_leg__acc__z_std high · right_leg_gyro: right_leg__gyro__y_mean NOT high · right_leg_mag: right_leg__mag__y_mean high AND right_leg__mag__z_mean NOT high · left_leg_acc: left_leg__acc__x_std high AND left_leg__acc__y_std NOT high · left_leg_gyro: left_leg__gyro__x_mean high AND left_leg__gyro__x_std high · emb:motion_code: emb:motion_code:like_prototype_4 high AND emb:motion_code:like_prototype_1 NOT high

**ett_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL NOT high AND HUFL__diff1 NOT high | +0.482 |
| middle_voltage_load | MUFL NOT high | -0.269 |
| low_voltage_load | LUFL high AND LUFL__diff1 high | +0.219 |
| calendar | hour_cos__diff1 high | -0.925 |

**ett_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL NOT high | -0.083 |
| middle_voltage_load | MUFL NOT high AND MUFL__diff1 NOT high | +0.417 |
| calendar | hour_cos__diff1 NOT high | +1.095 |

**jena_change**

| group | formula | coefficient |
|---|---|---|
| pressure | air_density NOT high | -0.272 |
| temperature | T_potential high AND T_potential__diff1 NOT high | -0.885 |
| humidity | rel_humidity high AND h2o_conc high | +0.884 |
| wind | wind_gust NOT high | +0.388 |
| calendar | hour_sin high AND hour_cos__diff1 NOT high | +2.566 |

**jena_frost**

| group | formula | coefficient |
|---|---|---|
| temperature | T NOT high AND dew_point NOT high | +3.212 |
| humidity | rel_humidity high AND vp_max high | -0.805 |
| wind | wind_x high | +0.481 |
| calendar | hour_cos NOT high | +0.246 |

**occupancy**

| group | formula | coefficient |
|---|---|---|
| light | Light high | +4.655 |
| air | CO2 NOT high | -1.236 |
| calendar | hour_cos NOT high AND weekday NOT high | -3.315 |

**skab**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_2 high | +0.387 |
| electrical | current__std24 high | +0.015 |
| thermal | temperature NOT high | +0.010 |
| hydraulic | flow_rate high AND flow_rate__std24 NOT high | -1.779 |

**skippd**

| group | formula | coefficient |
|---|---|---|
| power_history | pv_now NOT high | -2.777 |
| clear_sky | pv_clear_now NOT high AND pv_clear_target NOT high | -3.193 |
| sun | cos_azimuth high AND sin_azimuth NOT high | -0.701 |
| emb:sky_image | emb:sky_image:like_prototype_3 high AND emb:sky_image:like_prototype_2 NOT high | +1.737 |
