# E4_groups (development)

Can groups found by clustering the training correlations replace expert groups? Compared with no grouping (each variable its own group) and one group holding everything.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 0.2028 |  | 1 |  | 1 |
| hierarchical | 0.2015 |  | 1 |  | 1 |
| spectral | 0.1819 |  | 1 |  | 1 |
| kmeans | 0.1938 |  | 1 |  | 1 |
| varclus | 0.1935 |  | 1 |  | 1 |
| singletons | 0.1742 |  | 1 |  | 1 |
| single_group | 0.2333 |  | 1 |  | 1 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 0.6281 |  | 1 | 17.0 | 3 |
| hierarchical | 0.4019 |  | 1 | 31.8 | 3 |
| spectral | 0.2970 |  | 1 | 27.0 | 3 |
| kmeans | 0.3605 |  | 1 | 25.8 | 3 |
| varclus | 0.4215 |  | 1 | 29.2 | 3 |
| singletons | 0.3024 |  | 1 | 91.0 | 2 |
| single_group | 1.6990 |  | 1 | 2.0 | 3 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 1.9026 |  | 1 | 6.2 | 1 |
| hierarchical | 2.0897 |  | 1 | 8.8 | 1 |
| spectral | 1.9379 |  | 1 | 5.8 | 1 |
| kmeans | 2.0849 |  | 1 | 9.2 | 1 |
| varclus | 1.9239 |  | 1 | 6.0 | 0 |
| singletons | 1.9260 |  | 1 | 13.5 | 0 |
| single_group | 1.9248 |  | 1 | 1.0 | 0 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 0.3841 |  | 1 | 7.2 | 0 |
| hierarchical | 0.3639 |  | 1 | 9.5 | 0 |
| spectral | 0.3734 |  | 1 | 6.2 | 0 |
| kmeans | 0.3634 |  | 1 | 10.0 | 1 |
| varclus | 0.3651 |  | 1 | 6.8 | 0 |
| singletons | 0.3936 |  | 1 | 15.2 | 0 |
| single_group | 0.3763 |  | 1 | 1.0 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 2.7622 |  | 1 | 9.0 | 5 |
| hierarchical | 2.7282 |  | 1 | 16.5 | 5 |
| spectral | 2.8176 |  | 1 | 9.0 | 5 |
| kmeans | 2.7229 |  | 1 | 16.0 | 5 |
| varclus | 2.7544 |  | 1 | 10.8 | 5 |
| singletons | 2.7305 |  | 1 | 36.0 | 4 |
| single_group | 2.9187 |  | 1 | 1.0 | 5 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 0.2090 |  | 1 | 5.8 | 2 |
| hierarchical | 0.1993 |  | 1 | 10.0 | 3 |
| spectral | 0.2074 |  | 1 | 6.0 | 3 |
| kmeans | 0.1996 |  | 1 | 9.8 | 3 |
| varclus | 0.2040 |  | 1 | 7.2 | 3 |
| singletons | 0.1970 |  | 1 | 19.0 | 2 |
| single_group | 0.2172 |  | 1 | 1.0 | 3 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 0.0535 |  | 1 | 5.0 | 0 |
| hierarchical | 0.1527 |  | 1 | 3.0 | 0 |
| spectral | 0.1830 |  | 1 | 3.5 | 0 |
| kmeans | 0.1398 |  | 1 | 3.2 | 0 |
| varclus | 0.0502 |  | 1 | 4.0 | 0 |
| singletons | 0.0582 |  | 1 | 7.8 | 0 |
| single_group | 0.1293 |  | 1 | 1.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 0.5999 |  | 1 | 6.5 | 0 |
| hierarchical | 0.5939 |  | 1 | 4.8 | 0 |
| spectral | 0.5878 |  | 1 | 5.0 | 0 |
| kmeans | 0.5874 |  | 1 | 5.8 | 0 |
| varclus | 0.5893 |  | 1 | 4.0 | 0 |
| singletons | 0.5893 |  | 1 | 13.0 | 0 |
| single_group | 0.5965 |  | 1 | 1.5 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| expert | 3.0826 |  | 1 | 8.0 | 1 |
| hierarchical | 3.5826 |  | 1 | 11.0 | 1 |
| spectral | 3.6450 |  | 1 | 9.0 | 1 |
| kmeans | 3.5820 |  | 1 | 11.0 | 1 |
| varclus | 3.1448 |  | 1 | 11.0 | 1 |
| singletons | 3.0050 |  | 1 | 20.0 | 0 |
| single_group | 3.6947 |  | 1 | 3.5 | 1 |

## Paired comparison against `expert` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | hierarchical | 1870 | -0.00126 | -0.62 | [-0.00521, +0.00277] | 0.531 | 0.927 |
| crop | kmeans | 1870 | -0.00898 | -4.43 | [-0.01279, -0.00532] | 0.000 | 0.077 |
| crop | single_group | 1870 | +0.03053 | +15.06 | [+0.02647, +0.03435] | 0.000 | 0.009 |
| crop | singletons | 1870 | -0.02853 | -14.07 | [-0.03327, -0.02441] | 0.000 | 0.016 |
| crop | spectral | 1870 | -0.02087 | -10.29 | [-0.02556, -0.01610] | 0.000 | 0.003 |
| crop | varclus | 1870 | -0.00930 | -4.59 | [-0.01412, -0.00528] | 0.000 | 0.321 |
| dsads | hierarchical | 6840 | -0.22627 | -36.02 | [-0.34381, -0.11121] | 0.000 | 0.738 |
| dsads | kmeans | 6840 | -0.26763 | -42.61 | [-0.37792, -0.16276] | 0.000 | 0.407 |
| dsads | single_group | 6840 | +1.07089 | +170.49 | [+0.95526, +1.18934] | 0.000 | 0.000 |
| dsads | singletons | 6840 | -0.32569 | -51.85 | [-0.42908, -0.23047] | 0.000 | 0.153 |
| dsads | spectral | 6840 | -0.33113 | -52.72 | [-0.44326, -0.22069] | 0.000 | 0.192 |
| dsads | varclus | 6840 | -0.20661 | -32.89 | [-0.31926, -0.09808] | 0.000 | 0.278 |
| ett_change | hierarchical | 10361 | +0.74701 | +20.64 | [+0.56131, +0.93793] | 0.000 | 0.447 |
| ett_change | kmeans | 10361 | +0.72696 | +20.08 | [+0.54378, +0.91758] | 0.000 | 0.469 |
| ett_change | single_group | 10361 | +0.08507 | +2.35 | [+0.03799, +0.13047] | 0.000 | 0.574 |
| ett_change | singletons | 10361 | +0.08958 | +2.47 | [+0.04523, +0.13320] | 0.000 | 0.534 |
| ett_change | spectral | 10361 | +0.13557 | +3.75 | [+0.09392, +0.17640] | 0.000 | 0.207 |
| ett_change | varclus | 10361 | +0.08178 | +2.26 | [+0.04131, +0.12037] | 0.000 | 0.566 |
| ett_rise | hierarchical | 10361 | -0.02017 | -5.25 | [-0.02548, -0.01539] | 0.000 | 0.287 |
| ett_rise | kmeans | 10361 | -0.02063 | -5.37 | [-0.02591, -0.01595] | 0.000 | 0.284 |
| ett_rise | single_group | 10361 | -0.00778 | -2.03 | [-0.01288, -0.00252] | 0.003 | 0.707 |
| ett_rise | singletons | 10361 | +0.00952 | +2.48 | [+0.00331, +0.01532] | 0.002 | 0.520 |
| ett_rise | spectral | 10361 | -0.01061 | -2.76 | [-0.01419, -0.00711] | 0.000 | 0.393 |
| ett_rise | varclus | 10361 | -0.01899 | -4.94 | [-0.02329, -0.01497] | 0.000 | 0.419 |
| jena_change | hierarchical | 41671 | -0.18678 | -2.45 | [-0.24228, -0.13358] | 0.000 | 0.004 |
| jena_change | kmeans | 41671 | -0.21553 | -2.82 | [-0.27631, -0.15759] | 0.000 | 0.003 |
| jena_change | single_group | 41671 | +0.88918 | +11.65 | [+0.80120, +0.98593] | 0.000 | 0.007 |
| jena_change | singletons | 41671 | -0.17395 | -2.28 | [-0.22139, -0.12726] | 0.000 | 0.067 |
| jena_change | spectral | 41671 | +0.30945 | +4.06 | [+0.24462, +0.37469] | 0.000 | 0.031 |
| jena_change | varclus | 41671 | -0.04267 | -0.56 | [-0.11271, +0.02617] | 0.219 | 0.398 |
| jena_frost | hierarchical | 41671 | -0.00974 | -4.66 | [-0.01398, -0.00544] | 0.000 | 0.073 |
| jena_frost | kmeans | 41671 | -0.00939 | -4.49 | [-0.01309, -0.00551] | 0.000 | 0.057 |
| jena_frost | single_group | 41671 | +0.00815 | +3.90 | [-0.00024, +0.01749] | 0.082 | 0.650 |
| jena_frost | singletons | 41671 | -0.01200 | -5.74 | [-0.01642, -0.00755] | 0.000 | 0.027 |
| jena_frost | spectral | 41671 | -0.00161 | -0.77 | [-0.00596, +0.00291] | 0.486 | 0.734 |
| jena_frost | varclus | 41671 | -0.00507 | -2.42 | [-0.00938, -0.00060] | 0.024 | 0.425 |
| occupancy | hierarchical | 5701 | +0.09927 | +185.62 | [+0.04863, +0.15883] | 0.001 | 0.480 |
| occupancy | kmeans | 5701 | +0.08635 | +161.46 | [+0.03585, +0.14534] | 0.003 | 0.550 |
| occupancy | single_group | 5701 | +0.07579 | +141.72 | [+0.04787, +0.10405] | 0.000 | 0.380 |
| occupancy | singletons | 5701 | +0.00468 | +8.74 | [-0.00544, +0.01584] | 0.390 | 0.870 |
| occupancy | spectral | 5701 | +0.12949 | +242.13 | [+0.08597, +0.17909] | 0.000 | 0.252 |
| occupancy | varclus | 5701 | -0.00327 | -6.11 | [-0.01926, +0.01158] | 0.691 | 0.867 |
| skab | hierarchical | 6751 | +0.00302 | +0.38 | [-0.02867, +0.03355] | 0.852 | 0.717 |
| skab | kmeans | 6751 | +0.03059 | +3.84 | [+0.00503, +0.05268] | 0.012 | 0.513 |
| skab | single_group | 6751 | +0.00060 | +0.07 | [-0.03091, +0.03130] | 0.970 | 0.494 |
| skab | singletons | 6751 | -0.06908 | -8.68 | [-0.11759, -0.02650] | 0.005 | 0.256 |
| skab | spectral | 6751 | -0.03695 | -4.64 | [-0.07834, +0.00127] | 0.082 | 0.625 |
| skab | varclus | 6751 | -0.08922 | -11.21 | [-0.14718, -0.03724] | 0.003 | 0.814 |
| skippd | hierarchical | 10616 | +3.33234 | +35.07 | [+2.36163, +4.19176] | 0.000 | 0.030 |
| skippd | kmeans | 10616 | +3.32777 | +35.02 | [+2.34469, +4.21937] | 0.000 | 0.030 |
| skippd | single_group | 10616 | +4.14828 | +43.65 | [+3.17305, +5.02709] | 0.000 | 0.013 |
| skippd | singletons | 10616 | -0.47274 | -4.97 | [-0.88068, -0.05108] | 0.027 | 0.776 |
| skippd | spectral | 10616 | +3.78338 | +39.81 | [+2.85890, +4.56465] | 0.000 | 0.006 |
| skippd | varclus | 10616 | +0.38711 | +4.07 | [+0.04289, +0.75071] | 0.041 | 0.614 |

## Formulas of `expert` (final split)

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
