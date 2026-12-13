# E7_llm_prior (development)

Can a language model that sees only the variable descriptions (no data) propose a useful starting formula? Three independent draws per task (priors/), compared with the formula chosen from training correlations, with and without a search from each start.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.2028 |  | 1 |  | 1 |
| llm_draw0 | 1.3014 |  | 1 |  | 1 |
| llm_draw1 | 1.4349 |  | 1 |  | 1 |
| llm_draw2 | 1.4349 |  | 1 |  | 1 |
| correlation_abc | 0.2034 |  | 1 |  | 130 |
| llm_draw0_abc | 0.2029 |  | 1 |  | 131 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.6281 |  | 1 | 17.0 | 3 |
| llm_draw0 | 0.7745 |  | 1 | 15.0 | 1 |
| llm_draw1 | 0.6806 |  | 1 | 20.0 | 2 |
| llm_draw2 | 0.6572 |  | 1 | 20.0 | 1 |
| correlation_abc | 0.5844 |  | 1 | 21.5 | 17 |
| llm_draw0_abc | 0.6284 |  | 1 | 20.2 | 15 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 1.9026 |  | 1 | 6.2 | 1 |
| llm_draw0 | 1.9183 |  | 1 | 6.0 | 0 |
| llm_draw1 | 1.9183 |  | 1 | 6.0 | 0 |
| llm_draw2 | 1.9327 |  | 1 | 5.0 | 0 |
| correlation_abc | 1.9691 |  | 1 | 4.0 | 3 |
| llm_draw0_abc | 1.9127 |  | 1 | 6.2 | 2 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.3841 |  | 1 | 7.2 | 0 |
| llm_draw0 | 0.4207 |  | 1 | 6.0 | 0 |
| llm_draw1 | 0.3792 |  | 1 | 6.0 | 0 |
| llm_draw2 | 0.3792 |  | 1 | 6.0 | 0 |
| correlation_abc | 0.3809 |  | 1 | 5.5 | 11 |
| llm_draw0_abc | 0.3693 |  | 1 | 5.5 | 12 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 2.7622 |  | 1 | 9.0 | 5 |
| llm_draw0 | 2.8484 |  | 1 | 7.0 | 3 |
| llm_draw1 | 3.0282 |  | 1 | 7.0 | 3 |
| llm_draw2 | 2.8484 |  | 1 | 7.0 | 3 |
| correlation_abc | 2.6444 |  | 1 | 8.8 | 16 |
| llm_draw0_abc | 2.6105 |  | 1 | 7.2 | 11 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.2090 |  | 1 | 5.8 | 3 |
| llm_draw0 | 0.2075 |  | 1 | 7.0 | 2 |
| llm_draw1 | 0.2097 |  | 1 | 7.0 | 2 |
| llm_draw2 | 0.2096 |  | 1 | 8.0 | 2 |
| correlation_abc | 0.1959 |  | 1 | 5.8 | 44 |
| llm_draw0_abc | 0.1956 |  | 1 | 5.8 | 41 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.0535 |  | 1 | 5.0 | 0 |
| llm_draw0 | 0.0938 |  | 1 | 6.0 | 0 |
| llm_draw1 | 0.0938 |  | 1 | 6.0 | 0 |
| llm_draw2 | 0.0938 |  | 1 | 6.0 | 0 |
| correlation_abc | 0.1049 |  | 1 | 5.2 | 9 |
| llm_draw0_abc | 0.1049 |  | 1 | 5.2 | 10 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 0.5999 |  | 1 | 6.5 | 0 |
| llm_draw0 | 0.5078 |  | 1 | 7.0 | 0 |
| llm_draw1 | 0.4969 |  | 1 | 6.0 | 0 |
| llm_draw2 | 0.4969 |  | 1 | 6.0 | 0 |
| correlation_abc | 0.6583 |  | 1 | 5.5 | 8 |
| llm_draw0_abc | 0.7324 |  | 1 | 5.5 | 9 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| correlation | 3.0826 |  | 1 | 8.0 | 1 |
| llm_draw0 | 3.4155 |  | 1 | 6.0 | 0 |
| llm_draw1 | 3.4155 |  | 1 | 6.0 | 0 |
| llm_draw2 | 3.4155 |  | 1 | 6.0 | 0 |
| correlation_abc | 3.0025 |  | 1 | 7.0 | 3 |
| llm_draw0_abc | 2.9187 |  | 1 | 6.8 | 3 |

## Paired comparison against `correlation` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | correlation_abc | 1870 | +0.00067 | +0.33 | [-0.00298, +0.00468] | 0.725 | 0.809 |
| crop | llm_draw0 | 1870 | +1.09859 | +541.81 | [+1.06734, +1.13205] | 0.000 | 0.000 |
| crop | llm_draw0_abc | 1870 | +0.00015 | +0.07 | [-0.00299, +0.00332] | 0.926 | 0.942 |
| crop | llm_draw1 | 1870 | +1.23212 | +607.66 | [+1.19210, +1.27215] | 0.000 | 0.000 |
| crop | llm_draw2 | 1870 | +1.23212 | +607.66 | [+1.19210, +1.27215] | 0.000 | 0.000 |
| dsads | correlation_abc | 6840 | -0.04371 | -6.96 | [-0.16993, +0.08465] | 0.513 | 0.509 |
| dsads | llm_draw0 | 6840 | +0.14639 | +23.31 | [+0.01575, +0.28201] | 0.040 | 0.040 |
| dsads | llm_draw0_abc | 6840 | +0.00029 | +0.05 | [-0.15680, +0.15205] | 0.997 | 0.798 |
| dsads | llm_draw1 | 6840 | +0.05251 | +8.36 | [-0.05585, +0.16172] | 0.363 | 0.506 |
| dsads | llm_draw2 | 6840 | +0.02906 | +4.63 | [-0.09706, +0.15530] | 0.659 | 0.617 |
| ett_change | correlation_abc | 10361 | +0.25760 | +7.12 | [+0.16683, +0.34938] | 0.000 | 0.390 |
| ett_change | llm_draw0 | 10361 | +0.06009 | +1.66 | [-0.03725, +0.16564] | 0.222 | 0.726 |
| ett_change | llm_draw0_abc | 10361 | +0.03850 | +1.06 | [-0.05676, +0.14213] | 0.440 | 0.842 |
| ett_change | llm_draw1 | 10361 | +0.06009 | +1.66 | [-0.03725, +0.16564] | 0.222 | 0.726 |
| ett_change | llm_draw2 | 10361 | +0.11554 | +3.19 | [+0.07753, +0.15727] | 0.000 | 0.154 |
| ett_rise | correlation_abc | 10361 | -0.00311 | -0.81 | [-0.00957, +0.00292] | 0.339 | 0.913 |
| ett_rise | llm_draw0 | 10361 | +0.03667 | +9.55 | [+0.02324, +0.05181] | 0.000 | 0.455 |
| ett_rise | llm_draw0_abc | 10361 | -0.01477 | -3.84 | [-0.02127, -0.00851] | 0.000 | 0.398 |
| ett_rise | llm_draw1 | 10361 | -0.00486 | -1.27 | [-0.01129, +0.00235] | 0.156 | 0.569 |
| ett_rise | llm_draw2 | 10361 | -0.00486 | -1.27 | [-0.01129, +0.00235] | 0.156 | 0.569 |
| jena_change | correlation_abc | 41671 | -0.63672 | -8.35 | [-0.75647, -0.51679] | 0.000 | 0.048 |
| jena_change | llm_draw0 | 41671 | +0.48390 | +6.34 | [+0.26741, +0.70620] | 0.000 | 0.193 |
| jena_change | llm_draw0_abc | 41671 | -0.81487 | -10.68 | [-0.99617, -0.62827] | 0.000 | 0.028 |
| jena_change | llm_draw1 | 41671 | +1.54019 | +20.19 | [+1.30343, +1.77863] | 0.000 | 0.036 |
| jena_change | llm_draw2 | 41671 | +0.48390 | +6.34 | [+0.26741, +0.70620] | 0.000 | 0.193 |
| jena_frost | correlation_abc | 41671 | -0.01307 | -6.25 | [-0.01884, -0.00726] | 0.000 | 0.306 |
| jena_frost | llm_draw0 | 41671 | -0.00152 | -0.73 | [-0.00550, +0.00245] | 0.467 | 0.726 |
| jena_frost | llm_draw0_abc | 41671 | -0.01341 | -6.42 | [-0.01967, -0.00740] | 0.000 | 0.308 |
| jena_frost | llm_draw1 | 41671 | +0.00071 | +0.34 | [-0.00312, +0.00454] | 0.721 | 0.666 |
| jena_frost | llm_draw2 | 41671 | +0.00057 | +0.27 | [-0.00333, +0.00452] | 0.782 | 0.739 |
| occupancy | correlation_abc | 5701 | +0.05146 | +96.22 | [+0.01027, +0.09764] | 0.026 | 0.526 |
| occupancy | llm_draw0 | 5701 | +0.04034 | +75.43 | [+0.01210, +0.07329] | 0.011 | 0.408 |
| occupancy | llm_draw0_abc | 5701 | +0.05143 | +96.17 | [+0.01026, +0.09763] | 0.026 | 0.526 |
| occupancy | llm_draw1 | 5701 | +0.04034 | +75.43 | [+0.01210, +0.07329] | 0.011 | 0.408 |
| occupancy | llm_draw2 | 5701 | +0.04034 | +75.43 | [+0.01210, +0.07329] | 0.011 | 0.408 |
| skab | correlation_abc | 6751 | -0.19516 | -24.53 | [-0.30336, -0.09534] | 0.001 | 0.917 |
| skab | llm_draw0 | 6751 | -0.16304 | -20.49 | [-0.26978, -0.06632] | 0.003 | 0.460 |
| skab | llm_draw0_abc | 6751 | -0.28635 | -35.99 | [-0.40626, -0.17458] | 0.000 | 0.261 |
| skab | llm_draw1 | 6751 | -0.16431 | -20.65 | [-0.27920, -0.06214] | 0.006 | 0.544 |
| skab | llm_draw2 | 6751 | -0.16431 | -20.65 | [-0.27920, -0.06214] | 0.006 | 0.544 |
| skippd | correlation_abc | 10616 | -0.48779 | -5.13 | [-0.92817, -0.03710] | 0.036 | 0.357 |
| skippd | llm_draw0 | 10616 | +2.16270 | +22.76 | [+1.42065, +2.99000] | 0.000 | 0.113 |
| skippd | llm_draw0_abc | 10616 | -0.98363 | -10.35 | [-1.37715, -0.59128] | 0.000 | 0.169 |
| skippd | llm_draw1 | 10616 | +2.16270 | +22.76 | [+1.42065, +2.99000] | 0.000 | 0.113 |
| skippd | llm_draw2 | 10616 | +2.16270 | +22.76 | [+1.42065, +2.99000] | 0.000 | 0.113 |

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
