# E12_confirmation (confirmation)

Round 2, stage C: the set-ups chosen in E9-E10 on development splits, run once on the hold-out next to the default IBA model, the raw-variable benchmarks and established interpretable models.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2291 |  | 1 |  | 0 |
| raw_about_linear | 0.1277 |  | 1 |  | 0 |
| raw_ebm | 0.1274 |  | 1 |  | 11 |
| raw_ebm_full | 0.1208 |  | 1 |  | 431 |
| raw_lasso | 0.3127 |  | 1 |  | 0 |
| raw_lightgbm | 0.1465 |  | 1 |  | 1 |
| raw_linear | 0.3127 |  | 1 |  | 0 |
| raw_tree | 1.4205 |  | 1 |  | 0 |
| tuned_overall | 0.1210 |  | 1 |  | 0 |
| tuned_readable | 0.1322 | 0.0064 | 3 |  | 40 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4931 |  | 1 |  | 4 |
| raw_about_linear | 0.5526 |  | 1 |  | 2 |
| raw_ebm | 0.3039 |  | 1 |  | 1202 |
| raw_ebm_full | 0.2927 |  | 1 |  | 540 |
| raw_lasso | 0.3747 |  | 1 |  | 16 |
| raw_lightgbm | 0.4878 |  | 1 |  | 9 |
| raw_linear | 0.3191 |  | 1 |  | 0 |
| raw_tree | 2.0661 |  | 1 |  | 0 |
| tuned_overall | 0.3158 |  | 1 |  | 10 |
| tuned_readable | 0.3158 |  | 1 |  | 10 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 1.4713 |  | 1 | 6.0 | 0 |
| raw_ebm | 2.3054 |  | 1 |  | 87 |
| raw_ebm_full | 4.0341 |  | 1 |  | 636 |
| raw_lasso | 1.5692 |  | 1 |  | 0 |
| raw_lightgbm | 2.4557 |  | 1 |  | 0 |
| raw_linear | 1.6223 |  | 1 |  | 0 |
| raw_rulefit | 1.4204 |  | 1 |  | 25 |
| raw_symreg | 1.4795 |  | 1 |  | 9 |
| raw_tree | 1.8665 |  | 1 |  | 0 |
| tuned_overall | 1.5312 |  | 1 | 14.0 | 1 |
| tuned_readable | 1.4663 |  | 1 | 7.0 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3589 |  | 1 | 6.0 | 0 |
| raw_ebm | 1.1211 |  | 1 |  | 64 |
| raw_ebm_full | 0.8445 |  | 1 |  | 682 |
| raw_lasso | 0.3977 |  | 1 |  | 0 |
| raw_lightgbm | 0.5454 |  | 1 |  | 0 |
| raw_linear | 0.3957 |  | 1 |  | 0 |
| raw_rulefit | 0.3650 |  | 1 |  | 72 |
| raw_symreg | 0.3224 |  | 1 |  | 12 |
| raw_tree | 0.3749 |  | 1 |  | 0 |
| tuned_overall | 0.3654 |  | 1 | 18.0 | 0 |
| tuned_readable | 0.3761 |  | 1 | 9.0 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 2.6350 |  | 1 | 9.0 | 3 |
| raw_ebm | 1.9947 |  | 1 |  | 56 |
| raw_ebm_full | 1.8316 |  | 1 |  | 507 |
| raw_lasso | 2.3353 |  | 1 |  | 3 |
| raw_lightgbm | 1.7393 |  | 1 |  | 3 |
| raw_linear | 2.3396 |  | 1 |  | 1 |
| raw_rulefit | 2.3840 |  | 1 |  | 93 |
| raw_symreg | 2.5409 |  | 1 |  | 10 |
| raw_tree | 2.2472 |  | 1 |  | 2 |
| tuned_overall | 1.7528 |  | 1 | 19.0 | 3 |
| tuned_readable | 2.4045 | 0.0039 | 3 | 9.3 | 8 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2036 |  | 1 | 6.0 | 2 |
| raw_ebm | 0.3342 |  | 1 |  | 1103 |
| raw_ebm_full | 0.3696 |  | 1 |  | 1569 |
| raw_lasso | 0.1973 |  | 1 |  | 5 |
| raw_lightgbm | 0.2067 |  | 1 |  | 2 |
| raw_linear | 0.1972 |  | 1 |  | 2 |
| raw_rulefit | 0.3422 |  | 1 |  | 23 |
| raw_symreg | 0.2048 |  | 1 |  | 13 |
| raw_tree | 0.2096 |  | 1 |  | 2 |
| tuned_overall | 0.2011 | 0.0018 | 3 | 12.7 | 48 |
| tuned_readable | 0.2030 | 0.0024 | 3 | 8.3 | 27 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.1344 |  | 1 | 5.0 | 0 |
| raw_ebm | 0.1026 |  | 1 |  | 12 |
| raw_ebm_full | 0.1291 |  | 1 |  | 129 |
| raw_lasso | 0.0539 |  | 1 |  | 0 |
| raw_lightgbm | 0.0957 |  | 1 |  | 0 |
| raw_linear | 0.0696 |  | 1 |  | 0 |
| raw_rulefit | 0.0793 |  | 1 |  | 22 |
| raw_symreg | 0.0687 |  | 1 |  | 22 |
| raw_tree | 0.0826 |  | 1 |  | 0 |
| tuned_overall | 0.1039 |  | 1 | 5.0 | 0 |
| tuned_readable | 0.0594 |  | 1 | 5.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3614 |  | 1 | 6.0 | 0 |
| raw_ebm | 0.6218 |  | 1 |  | 80 |
| raw_ebm_full | 0.6130 |  | 1 |  | 842 |
| raw_lasso | 0.4021 |  | 1 |  | 0 |
| raw_lightgbm | 0.4204 |  | 1 |  | 0 |
| raw_linear | 0.3672 |  | 1 |  | 0 |
| raw_rulefit | 0.6292 |  | 1 |  | 6 |
| raw_symreg | 0.5005 |  | 1 |  | 11 |
| raw_tree | 0.3836 |  | 1 |  | 0 |
| tuned_overall | 0.3982 |  | 1 | 12.0 | 0 |
| tuned_readable | 0.3637 |  | 1 | 6.0 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 3.9193 |  | 1 | 7.0 | 0 |
| raw_ebm | 4.4509 |  | 1 |  | 111 |
| raw_ebm_full | 4.6498 |  | 1 |  | 2787 |
| raw_lasso | 3.5599 |  | 1 |  | 0 |
| raw_lightgbm | 3.6631 |  | 1 |  | 0 |
| raw_linear | 3.6571 |  | 1 |  | 0 |
| raw_rulefit | 3.5881 |  | 1 |  | 68 |
| raw_symreg | 4.6053 |  | 1 |  | 15 |
| raw_tree | 4.1557 |  | 1 |  | 0 |
| tuned_overall | 3.6289 | 0.0777 | 3 | 6.0 | 1 |
| tuned_readable | 3.6289 | 0.0777 | 3 | 6.0 | 1 |

## Paired comparison against `default_iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | raw_about_linear | 330 | -0.10138 | -44.25 | [-0.13494, -0.06695] | 0.000 | – |
| crop | raw_ebm | 330 | -0.10168 | -44.38 | [-0.12924, -0.07011] | 0.000 | – |
| crop | raw_ebm_full | 330 | -0.10838 | -47.30 | [-0.13643, -0.07323] | 0.000 | – |
| crop | raw_lasso | 330 | +0.08354 | +36.46 | [+0.04450, +0.11257] | 0.000 | – |
| crop | raw_lightgbm | 330 | -0.08263 | -36.06 | [-0.13416, -0.02506] | 0.002 | – |
| crop | raw_linear | 330 | +0.08354 | +36.46 | [+0.04450, +0.11257] | 0.000 | – |
| crop | raw_tree | 330 | +1.19138 | +519.96 | [+1.09294, +1.29063] | 0.000 | – |
| crop | tuned_overall | 330 | -0.10811 | -47.18 | [-0.13873, -0.07644] | 0.000 | – |
| crop | tuned_readable | 330 | -0.09691 | -42.29 | [-0.12934, -0.07251] | 0.000 | – |
| dsads | raw_about_linear | 2280 | +0.05951 | +12.07 | [-0.18079, +0.34665] | 0.660 | – |
| dsads | raw_ebm | 2280 | -0.18917 | -38.37 | [-0.43085, +0.04431] | 0.121 | – |
| dsads | raw_lasso | 2280 | -0.11835 | -24.00 | [-0.43370, +0.15706] | 0.430 | – |
| dsads | raw_lightgbm | 2280 | -0.00523 | -1.06 | [-0.27406, +0.24631] | 0.968 | – |
| dsads | raw_linear | 2280 | -0.17399 | -35.29 | [-0.46899, +0.05432] | 0.187 | – |
| dsads | raw_tree | 2280 | +1.57302 | +319.04 | [+1.08206, +2.05877] | 0.000 | – |
| dsads | tuned_overall | 2280 | -0.17724 | -35.95 | [-0.39073, -0.00053] | 0.071 | – |
| dsads | tuned_readable | 2280 | -0.17724 | -35.95 | [-0.39073, -0.00053] | 0.071 | – |
| ett_change | raw_ebm | 2613 | +3.14997 | +145.51 | [+2.57901, +3.74088] | 0.000 | – |
| ett_change | raw_ebm_full | 2613 | +14.10918 | +651.74 | [+10.94954, +16.98398] | 0.000 | – |
| ett_change | raw_lasso | 2613 | +0.29758 | +13.75 | [+0.17690, +0.41909] | 0.000 | – |
| ett_change | raw_lightgbm | 2613 | +3.86558 | +178.56 | [+3.00456, +4.67542] | 0.000 | – |
| ett_change | raw_linear | 2613 | +0.46712 | +21.58 | [+0.30385, +0.63685] | 0.000 | – |
| ett_change | raw_rulefit | 2613 | -0.14719 | -6.80 | [-0.21775, -0.07977] | 0.000 | – |
| ett_change | raw_symreg | 2613 | +0.02408 | +1.11 | [-0.04673, +0.09746] | 0.506 | – |
| ett_change | raw_tree | 2613 | +1.31902 | +60.93 | [+1.04731, +1.61288] | 0.000 | – |
| ett_change | tuned_overall | 2613 | +0.17967 | +8.30 | [+0.03322, +0.32078] | 0.015 | – |
| ett_change | tuned_readable | 2613 | -0.01492 | -0.69 | [-0.11290, +0.07183] | 0.757 | – |
| ett_rise | raw_ebm | 2613 | +0.76227 | +212.42 | [+0.56782, +0.95319] | 0.000 | – |
| ett_rise | raw_ebm_full | 2613 | +0.48568 | +135.34 | [+0.37790, +0.59141] | 0.000 | – |
| ett_rise | raw_lasso | 2613 | +0.03884 | +10.82 | [+0.02226, +0.05534] | 0.000 | – |
| ett_rise | raw_lightgbm | 2613 | +0.18652 | +51.98 | [+0.13779, +0.23403] | 0.000 | – |
| ett_rise | raw_linear | 2613 | +0.03689 | +10.28 | [+0.02038, +0.05346] | 0.000 | – |
| ett_rise | raw_rulefit | 2613 | +0.00620 | +1.73 | [-0.02311, +0.03717] | 0.687 | – |
| ett_rise | raw_symreg | 2613 | -0.03642 | -10.15 | [-0.04869, -0.02499] | 0.000 | – |
| ett_rise | raw_tree | 2613 | +0.01609 | +4.48 | [+0.00244, +0.02843] | 0.020 | – |
| ett_rise | tuned_overall | 2613 | +0.00656 | +1.83 | [-0.00742, +0.02124] | 0.371 | – |
| ett_rise | tuned_readable | 2613 | +0.01722 | +4.80 | [+0.00278, +0.03267] | 0.025 | – |
| jena_change | raw_ebm | 10506 | -2.96407 | -42.69 | [-3.37546, -2.59421] | 0.000 | – |
| jena_change | raw_lasso | 10506 | -1.48948 | -21.45 | [-1.67938, -1.28860] | 0.000 | – |
| jena_change | raw_lightgbm | 10506 | -3.91778 | -56.43 | [-4.35654, -3.51842] | 0.000 | – |
| jena_change | raw_linear | 10506 | -1.46920 | -21.16 | [-1.66584, -1.27245] | 0.000 | – |
| jena_change | raw_rulefit | 10506 | -1.25971 | -18.14 | [-1.47140, -1.03721] | 0.000 | – |
| jena_change | raw_symreg | 10506 | -0.48699 | -7.01 | [-0.65991, -0.30399] | 0.000 | – |
| jena_change | raw_tree | 10506 | -1.89300 | -27.26 | [-2.23765, -1.56815] | 0.000 | – |
| jena_change | tuned_overall | 10506 | -3.87082 | -55.75 | [-4.31821, -3.45870] | 0.000 | – |
| jena_change | tuned_readable | 10506 | -1.16147 | -16.73 | [-1.34214, -0.97063] | 0.000 | – |
| jena_frost | raw_ebm | 10506 | +0.13055 | +64.11 | [+0.07333, +0.19140] | 0.000 | – |
| jena_frost | raw_lasso | 10506 | -0.00629 | -3.09 | [-0.01460, +0.00164] | 0.123 | – |
| jena_frost | raw_lightgbm | 10506 | +0.00302 | +1.48 | [-0.02137, +0.02765] | 0.811 | – |
| jena_frost | raw_linear | 10506 | -0.00645 | -3.17 | [-0.01474, +0.00155] | 0.116 | – |
| jena_frost | raw_rulefit | 10506 | +0.13851 | +68.02 | [+0.09485, +0.18137] | 0.000 | – |
| jena_frost | raw_symreg | 10506 | +0.00119 | +0.58 | [-0.00816, +0.01057] | 0.806 | – |
| jena_frost | raw_tree | 10506 | +0.00592 | +2.91 | [-0.01135, +0.02136] | 0.469 | – |
| jena_frost | tuned_overall | 10506 | -0.00252 | -1.24 | [-0.01215, +0.00712] | 0.611 | – |
| jena_frost | tuned_readable | 10506 | -0.00063 | -0.31 | [-0.00999, +0.00886] | 0.896 | – |
| occupancy | raw_ebm | 12417 | -0.03181 | -23.66 | [-0.06674, +0.00759] | 0.091 | 0.954 |
| occupancy | raw_ebm_full | 12417 | -0.00538 | -4.00 | [-0.04968, +0.04413] | 0.820 | 0.820 |
| occupancy | raw_lasso | 12417 | -0.08055 | -59.91 | [-0.10190, -0.05942] | 0.000 | 0.656 |
| occupancy | raw_lightgbm | 12417 | -0.03876 | -28.83 | [-0.07028, -0.00267] | 0.027 | 0.946 |
| occupancy | raw_linear | 12417 | -0.06483 | -48.22 | [-0.08705, -0.04300] | 0.000 | 0.673 |
| occupancy | raw_rulefit | 12417 | -0.05519 | -41.05 | [-0.08263, -0.02746] | 0.000 | 0.910 |
| occupancy | raw_symreg | 12417 | -0.06579 | -48.93 | [-0.09129, -0.04020] | 0.000 | 0.701 |
| occupancy | raw_tree | 12417 | -0.05184 | -38.56 | [-0.08025, -0.02139] | 0.001 | 0.963 |
| occupancy | tuned_overall | 12417 | -0.03056 | -22.73 | [-0.06630, +0.00695] | 0.106 | 0.959 |
| occupancy | tuned_readable | 12417 | -0.07502 | -55.80 | [-0.09566, -0.05451] | 0.000 | 0.642 |
| skab | raw_ebm | 1178 | +1.66741 | +196.70 | [+0.56028, +3.08696] | 0.011 | – |
| skab | raw_ebm_full | 1178 | +1.81126 | +213.67 | [+0.63333, +3.26961] | 0.009 | – |
| skab | raw_lasso | 1178 | +2.52841 | +298.27 | [+0.82540, +4.70186] | 0.012 | – |
| skab | raw_lightgbm | 1178 | +0.22799 | +26.90 | [-0.04216, +0.53942] | 0.112 | – |
| skab | raw_linear | 1178 | +2.74474 | +323.80 | [+1.03206, +4.91090] | 0.006 | – |
| skab | raw_rulefit | 1178 | +0.16450 | +19.41 | [-0.09890, +0.49822] | 0.285 | – |
| skab | raw_symreg | 1178 | -0.15640 | -18.45 | [-0.36669, +0.03665] | 0.133 | – |
| skab | raw_tree | 1178 | +0.26182 | +30.89 | [-0.10701, +0.65930] | 0.183 | – |
| skab | tuned_overall | 1178 | +0.92557 | +109.19 | [+0.60232, +1.33859] | 0.000 | – |
| skab | tuned_readable | 1178 | +0.08202 | +9.68 | [-0.04639, +0.25383] | 0.285 | – |
| skippd | raw_ebm | 1773 | +4.44921 | +28.96 | [+1.41489, +7.98381] | 0.010 | – |
| skippd | raw_ebm_full | 1773 | +6.25978 | +40.75 | [+2.63299, +10.54497] | 0.002 | – |
| skippd | raw_lasso | 1773 | -2.68834 | -17.50 | [-3.81458, -1.73672] | 0.000 | – |
| skippd | raw_lightgbm | 1773 | -1.94306 | -12.65 | [-3.50412, -0.44730] | 0.010 | – |
| skippd | raw_linear | 1773 | -1.98695 | -12.93 | [-3.26064, -0.77089] | 0.002 | – |
| skippd | raw_rulefit | 1773 | -2.48651 | -16.19 | [-3.58886, -1.45587] | 0.000 | – |
| skippd | raw_symreg | 1773 | +5.84751 | +38.07 | [+1.34390, +10.92734] | 0.019 | – |
| skippd | raw_tree | 1773 | +1.90882 | +12.43 | [-0.41492, +4.58868] | 0.140 | – |
| skippd | tuned_overall | 1773 | -2.18822 | -14.25 | [-3.16932, -1.30102] | 0.000 | – |
| skippd | tuned_readable | 1773 | -2.18822 | -14.25 | [-3.16932, -1.30102] | 0.000 | – |

## Formulas of `tuned_readable` (final split)

**crop** (one formula per class; 4 of 22 classes shown)

- *apple*: around_N: N NOT high AND temperature__log NOT high · around_P: P__log NOT high · around_K: humidity__log high AND K about 158 · around_rainfall: rainfall__log high
- *banana*: around_N: N__log NOT high AND N NOT about 99.2 · around_P: P__log high · around_K: K high AND humidity about 79.8 · around_rainfall: rainfall about 149
- *blackgram*: around_N: temperature high AND N about 44.7 · around_P: P about 54.7 AND ph NOT high · around_K: humidity about 71.6 · around_rainfall: rainfall about 73.4
- *chickpea*: around_N: N about 17.4 AND temperature about 20.3 · around_P: ph__log high · around_K: humidity NOT high AND humidity__log NOT high · around_rainfall: rainfall NOT high

**dsads** (one formula per class; 4 of 19 classes shown)

- *ascending stairs*: around_left_leg__mag__y_std: left_leg__mag__x_std high AND right_leg__mag__x_std NOT high AND left_leg__mag__y_std NOT high · around_right_leg__mag__y_mean: right_leg__mag__y_mean about -0.285 · around_left_arm__acc__z_std: right_arm__acc__x_std high AND right_arm__acc__z_std about 0.984 · around_right_leg__acc__y_std: right_leg__acc__y_std about 2.44 · around_right_arm__mag__z_std: left_arm__mag__x_std high AND right_arm__mag__y_std about 0.0834 AND left_arm__mag__z_std about 0.101 · around_left_leg__mag__z_mean: torso__mag__y_mean about 0.426 · around_right_leg__acc__x_mean: left_arm__mag__y_mean about 0.523 · around_left_arm__acc__y_mean: torso__mag__z_mean about -0.348 · around_left_arm__gyro__z_std: left_arm__gyro__y_std about 0.358 · around_left_arm__acc__x_mean: right_arm__mag__x_mean about -0.37 AND left_arm__acc__x_mean about 9 AND right_leg__acc__y_mean about 1.68 · around_torso__acc__z_std: torso__acc__z_std about 1.31 · around_torso__gyro__z_std: torso__acc__y_std about 0.952 AND torso__gyro__x_std about 0.333 AND torso__gyro__z_std about 0.217 · around_right_leg__gyro__y_mean: torso__mag__x_mean about -0.417 AND right_leg__gyro__y_mean about 0.056 AND left_leg__gyro__z_mean NOT about -0.00587 · around_torso__gyro__x_mean: right_leg__gyro__z_mean NOT high AND right_leg__gyro__z_mean NOT about -0.0234 · around_torso__mag__x_std: torso__mag__x_std high AND torso__mag__z_std about 0.0679 · around_right_leg__acc__x_std: right_leg__acc__x_std about 2.26 · around_right_leg__acc__z_mean: right_leg__mag__z_mean about 0.45 · around_right_leg__gyro__z_std: left_leg__gyro__z_std about 1.07 · around_torso__acc__x_mean: torso__acc__x_mean high AND torso__acc__x_mean NOT about 9.1 · around_torso__acc__y_mean: torso__acc__y_mean high AND torso__acc__y_mean about -0.0481 · around_torso__acc__z_mean: torso__acc__z_mean about 1.8 AND torso__acc__z_mean NOT high · around_right_arm__gyro__y_mean: right_arm__gyro__y_mean NOT high · around_right_leg__gyro__x_mean: right_leg__gyro__x_mean high · around_right_leg__mag__x_mean: right_leg__mag__x_mean about 0.332 · around_left_leg__gyro__x_mean: left_leg__gyro__x_mean NOT high · emb:motion_code: emb:motion_code:like_prototype_4 high AND emb:motion_code:like_prototype_1 NOT high
- *cycling, horizontal position*: around_left_leg__mag__y_std: right_leg__mag__y_std about 0.0571 · around_right_leg__mag__y_mean: left_leg__acc__y_mean about -9.08 · around_left_arm__acc__z_std: right_arm__acc__x_std about 0.26 · around_right_leg__acc__y_std: right_leg__acc__y_std about 4.28 AND left_leg__gyro__x_std about 0.505 · around_right_arm__mag__z_std: torso__mag__y_std about 0.0133 · around_left_leg__mag__z_mean: torso__mag__y_mean about -0.209 · around_right_leg__acc__x_mean: left_leg__acc__x_mean about 0.166 · around_left_arm__acc__y_mean: left_leg__mag__x_mean about 0.225 · around_left_arm__gyro__z_std: right_arm__gyro__z_std about 0.105 · around_left_arm__acc__x_mean: right_leg__acc__y_mean about 8.99 · around_torso__acc__z_std: torso__acc__x_std about 0.39 · around_torso__gyro__z_std: torso__acc__y_std about 0.515 · around_right_leg__gyro__y_mean: torso__mag__x_mean about -0.645 · around_torso__gyro__x_mean: torso__gyro__x_mean about 0.00143 AND right_leg__gyro__z_mean NOT about -0.00787 · around_torso__mag__x_std: torso__mag__x_std about 0.00643 AND torso__mag__z_std about 0.0132 · around_right_leg__acc__x_std: right_leg__acc__x_std about 3.6 · around_right_leg__acc__z_mean: right_leg__mag__z_mean about -0.226 · around_right_leg__gyro__z_std: right_leg__gyro__z_std high · around_torso__acc__x_mean: torso__acc__x_mean high AND torso__acc__x_mean NOT about 9.01 · around_torso__acc__y_mean: torso__acc__y_mean high · around_torso__acc__z_mean: torso__acc__z_mean high · around_right_arm__gyro__y_mean: right_arm__gyro__y_mean about -0.00467 · around_right_leg__gyro__x_mean: right_leg__gyro__x_mean NOT high · around_right_leg__mag__x_mean: right_leg__mag__x_mean about 0.281 · around_left_leg__gyro__x_mean: left_leg__gyro__x_mean high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *cycling, vertical position*: around_left_leg__mag__y_std: right_leg__mag__y_std about 0.146 · around_right_leg__mag__y_mean: left_arm__acc__z_mean about 9.54 · around_left_arm__acc__z_std: left_arm__acc__x_std about 0.439 · around_right_leg__acc__y_std: right_leg__gyro__x_std about 0.565 · around_right_arm__mag__z_std: torso__mag__y_std high AND right_arm__mag__z_std about 0.0141 AND left_arm__mag__x_std about 0.029 · around_left_leg__mag__z_mean: torso__mag__y_mean about 0.329 · around_right_leg__acc__x_mean: left_leg__acc__x_mean about -6.15 · around_left_arm__acc__y_mean: torso__mag__z_mean high AND left_leg__mag__x_mean about 0.559 · around_left_arm__gyro__z_std: right_arm__gyro__z_std about 0.164 · around_left_arm__acc__x_mean: right_leg__acc__y_mean about 6.84 · around_torso__acc__z_std: torso__acc__x_std about 0.328 · around_torso__gyro__z_std: torso__gyro__z_std high AND torso__gyro__x_std about 0.337 AND torso__gyro__z_std about 0.275 · around_right_leg__gyro__y_mean: torso__mag__x_mean about -0.891 · around_torso__gyro__x_mean: torso__gyro__x_mean about 0.00222 AND right_leg__gyro__z_mean NOT about -0.00541 · around_torso__mag__x_std: torso__mag__x_std about 0.0155 AND torso__mag__z_std about 0.0274 · around_right_leg__acc__x_std: right_leg__acc__x_std about 3.06 · around_right_leg__acc__z_mean: right_leg__mag__z_mean about 0.292 · around_right_leg__gyro__z_std: right_leg__gyro__z_std about 1.52 · around_torso__acc__x_mean: torso__acc__x_mean high · around_torso__acc__y_mean: torso__acc__y_mean about -0.316 · around_torso__acc__z_mean: torso__acc__z_mean NOT high · around_right_arm__gyro__y_mean: right_arm__gyro__y_mean about -0.00544 AND right_arm__gyro__y_mean NOT high · around_right_leg__gyro__x_mean: right_leg__gyro__x_mean NOT high · around_right_leg__mag__x_mean: right_leg__mag__x_mean about 0.544 · around_left_leg__gyro__x_mean: left_leg__gyro__x_mean high · emb:motion_code: emb:motion_code:like_prototype_1 high AND emb:motion_code:like_prototype_3 high
- *descending stairs*: around_left_leg__mag__y_std: right_leg__mag__y_std about 0.0884 · around_right_leg__mag__y_mean: right_arm__mag__z_mean about 0.339 · around_left_arm__acc__z_std: right_arm__acc__x_std high AND right_arm__acc__z_std about 0.827 AND left_arm__gyro__x_std about 0.533 · around_right_leg__acc__y_std: right_leg__gyro__x_std about 0.587 AND left_leg__acc__z_std about 1.52 · around_right_arm__mag__z_std: right_arm__mag__y_std high AND right_arm__mag__y_std about 0.0957 AND left_arm__mag__y_std about 0.0458 AND left_arm__mag__y_std NOT high · around_left_leg__mag__z_mean: torso__mag__y_mean about -0.376 · around_right_leg__acc__x_mean: left_arm__mag__y_mean about -0.233 · around_left_arm__acc__y_mean: torso__mag__z_mean about 0.0481 AND left_leg__mag__x_mean about 0.47 · around_left_arm__gyro__z_std: left_arm__gyro__y_std about 0.263 · around_left_arm__acc__x_mean: left_arm__mag__x_mean about -0.537 AND right_leg__acc__y_mean about 1.26 · around_torso__acc__z_std: torso__acc__x_std high AND torso__gyro__y_std about 0.173 · around_torso__gyro__z_std: torso__gyro__x_std about 0.27 · around_right_leg__gyro__y_mean: torso__mag__x_mean high AND torso__mag__x_mean about -0.589 AND right_leg__gyro__y_mean NOT high · around_torso__gyro__x_mean: right_leg__gyro__z_mean about -0.0072 AND torso__gyro__x_mean NOT about -0.00626 · around_torso__mag__x_std: torso__mag__x_std high AND torso__mag__z_std about 0.0386 · around_right_leg__acc__x_std: left_leg__acc__x_std high AND right_leg__acc__x_std about 2.99 · around_right_leg__acc__z_mean: right_leg__mag__z_mean about -0.346 · around_right_leg__gyro__z_std: left_leg__gyro__z_std about 0.57 · around_torso__acc__x_mean: torso__acc__x_mean about 8.64 AND torso__acc__x_mean NOT high · around_torso__acc__y_mean: torso__acc__y_mean high AND torso__acc__y_mean NOT about -0.141 · around_torso__acc__z_mean: torso__acc__z_mean about 3.33 · around_right_arm__gyro__y_mean: right_arm__gyro__y_mean high · around_right_leg__gyro__x_mean: right_leg__gyro__x_mean NOT high AND right_leg__gyro__x_mean NOT about 0.00961 · around_right_leg__mag__x_mean: right_leg__mag__x_mean about 0.574 · around_left_leg__gyro__x_mean: left_leg__gyro__x_mean high · emb:motion_code: emb:motion_code:like_prototype_4 high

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
| around_h2o_conc | T__diff1 high AND T_potential__diff1 high AND vp_max NOT high | +1.396 |
| around_wind_x | wind_y high AND wind_x NOT high | +0.457 |
| around_rel_humidity | rel_humidity high AND rel_humidity__diff1 high | +1.256 |
| around_wind_gust | hour_cos__diff1 high | -1.944 |
| around_hour_sin | hour_sin high | +0.328 |
| around_season_cos | season_cos high | -1.067 |

**jena_frost**

| group | formula | coefficient |
|---|---|---|
| around_h2o_conc | T NOT high AND h2o_conc NOT high | +5.209 |
| around_rel_humidity | vp_deficit high | +1.162 |
| around_wind_speed | wind_gust NOT high | +0.280 |
| around_wind_x | wind_x high | +0.328 |
| around_hour_sin | hour_sin high | -0.379 |
| around_hour_cos | hour_cos NOT high | +0.350 |
| around_season_sin | season_sin high AND season_sin__z24 high | +0.216 |

**occupancy**

| group | formula | coefficient |
|---|---|---|
| thermal | Temperature high | -0.943 |
| light | Light high | +3.247 |
| air | CO2 high | +1.335 |
| calendar | weekday high AND hour_cos NOT high | +0.801 |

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
| power_history | k_lag0 high AND pv_now high | +1.970 |
| clear_sky | pv_clear_target high | +4.502 |
| sun | sin_azimuth high | +0.295 |
| weather_forecast | gfs_cloud_cover high | -0.286 |
| emb:sky_image | emb:sky_image:like_prototype_2 high AND emb:sky_image:like_prototype_3 NOT high | -1.630 |
