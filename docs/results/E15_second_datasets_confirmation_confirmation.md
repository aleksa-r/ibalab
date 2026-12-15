# E15_second_datasets_confirmation (confirmation)

Do the round-2 lessons carry over to datasets that played no part in choosing them? One recipe fixed in advance (min-max predicates, literal limit sqrt of the group size, transformations chosen per group; per-class formulas with 'about' predicates and the log link for multiclass; clustered groups for the server metrics), with and without the bee-colony search, against raw-variable models and established interpretable models.

## appliances_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3663 |  | 1 | 16.0 | 0 |
| raw_ebm | 0.8230 |  | 1 |  | 775 |
| raw_ebm_full | 0.7711 |  | 1 |  | 5561 |
| raw_lasso | 0.3336 |  | 1 |  | 0 |
| raw_lightgbm | 0.3758 |  | 1 |  | 1 |
| raw_linear | 0.3343 |  | 1 |  | 0 |
| raw_rulefit | 0.3183 |  | 1 |  | 30 |
| raw_symreg | 0.3619 |  | 1 |  | 10 |
| raw_tree | 0.3344 |  | 1 |  | 0 |
| raw_xgboost | 0.4333 |  | 1 |  | 0 |
| recipe | 0.3566 |  | 1 | 17.0 | 3 |
| recipe_abc | 0.3496 | 0.0015 | 3 | 9.0 | 5 |
| recipe_lgbm | 0.3418 |  | 1 | 17.0 | 3 |

## appliances_spike — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3918 |  | 1 | 15.0 | 0 |
| raw_ebm | 1.7820 |  | 1 |  | 623 |
| raw_ebm_full | 1.7558 |  | 1 |  | 759 |
| raw_lasso | 0.3840 |  | 1 |  | 0 |
| raw_lightgbm | 0.3646 |  | 1 |  | 1 |
| raw_linear | 0.3840 |  | 1 |  | 0 |
| raw_rulefit | 0.4955 |  | 1 |  | 16 |
| raw_symreg | 0.3714 |  | 1 |  | 11 |
| raw_tree | 0.3619 |  | 1 |  | 0 |
| raw_xgboost | 0.3599 |  | 1 |  | 0 |
| recipe | 0.3832 |  | 1 | 18.0 | 2 |
| recipe_abc | 0.3859 | 0.0051 | 3 | 11.7 | 10 |
| recipe_lgbm | 0.3813 |  | 1 | 18.0 | 3 |

## beijing_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 2.6897 |  | 1 | 9.0 | 1 |
| raw_ebm | 2.2619 |  | 1 |  | 22 |
| raw_ebm_full | 2.2613 |  | 1 |  | 1380 |
| raw_lasso | 2.4427 |  | 1 |  | 1 |
| raw_lightgbm | 2.0259 |  | 1 |  | 1 |
| raw_linear | 2.4427 |  | 1 |  | 0 |
| raw_rulefit | 2.3897 |  | 1 |  | 56 |
| raw_symreg | 2.7790 |  | 1 |  | 9 |
| raw_tree | 2.6015 |  | 1 |  | 0 |
| raw_xgboost | 2.0821 |  | 1 |  | 1 |
| recipe | 2.6882 |  | 1 | 9.0 | 3 |
| recipe_abc | 2.6759 | 0.0155 | 3 | 7.3 | 5 |
| recipe_lgbm | 2.4488 |  | 1 | 9.0 | 3 |

## beijing_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.1278 |  | 1 | 8.0 | 0 |
| raw_ebm | 0.3154 |  | 1 |  | 281 |
| raw_ebm_full | 0.2902 |  | 1 |  | 1059 |
| raw_lasso | 0.1198 |  | 1 |  | 1 |
| raw_lightgbm | 0.1428 |  | 1 |  | 1 |
| raw_linear | 0.1195 |  | 1 |  | 0 |
| raw_rulefit | 0.1528 |  | 1 |  | 18 |
| raw_symreg | 0.1264 |  | 1 |  | 11 |
| raw_tree | 0.1844 |  | 1 |  | 0 |
| raw_xgboost | 0.1296 |  | 1 |  | 0 |
| recipe | 0.1251 |  | 1 | 8.0 | 2 |
| recipe_abc | 0.1221 | 0.0013 | 3 | 4.7 | 11 |
| recipe_lgbm | 0.1599 |  | 1 | 8.0 | 2 |

## drybean — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.1972 |  | 1 |  | 2 |
| raw_about_linear | 0.1688 |  | 1 |  | 2 |
| raw_ebm | 0.1695 |  | 1 |  | 22 |
| raw_ebm_full | 0.1656 |  | 1 |  | 283 |
| raw_lasso | 0.1959 |  | 1 |  | 3 |
| raw_lightgbm | 0.1697 |  | 1 |  | 3 |
| raw_linear | 0.1950 |  | 1 |  | 1 |
| raw_tree | 0.4324 |  | 1 |  | 1 |
| raw_xgboost | 0.1638 |  | 1 |  | 2 |
| recipe | 0.1887 |  | 1 |  | 2 |
| recipe_abc | 0.1860 | 0.0029 | 3 |  | 33 |
| recipe_lgbm | 0.1865 |  | 1 |  | 4 |

## ett2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 4.0939 |  | 1 | 6.0 | 0 |
| raw_ebm | 3.6898 |  | 1 |  | 35 |
| raw_ebm_full | 4.5362 |  | 1 |  | 1718 |
| raw_lasso | 4.0077 |  | 1 |  | 0 |
| raw_lightgbm | 2.9903 |  | 1 |  | 0 |
| raw_linear | 4.0113 |  | 1 |  | 0 |
| raw_rulefit | 3.5660 |  | 1 |  | 42 |
| raw_symreg | 3.7411 |  | 1 |  | 10 |
| raw_tree | 3.4508 |  | 1 |  | 0 |
| raw_xgboost | 2.9730 |  | 1 |  | 0 |
| recipe | 4.0232 |  | 1 | 8.0 | 1 |
| recipe_abc | 3.9485 | 0.0453 | 3 | 5.0 | 2 |
| recipe_lgbm | 3.4217 |  | 1 | 8.0 | 1 |

## ett2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2431 |  | 1 | 8.0 | 0 |
| raw_ebm | 0.2178 |  | 1 |  | 25 |
| raw_ebm_full | 0.2370 |  | 1 |  | 741 |
| raw_lasso | 0.2170 |  | 1 |  | 2 |
| raw_lightgbm | 0.1905 |  | 1 |  | 0 |
| raw_linear | 0.2170 |  | 1 |  | 0 |
| raw_rulefit | 0.2755 |  | 1 |  | 54 |
| raw_symreg | 0.2072 |  | 1 |  | 12 |
| raw_tree | 0.2215 |  | 1 |  | 0 |
| raw_xgboost | 0.1899 |  | 1 |  | 0 |
| recipe | 0.2302 |  | 1 | 7.0 | 1 |
| recipe_abc | 0.2346 | 0.0008 | 3 | 4.7 | 5 |
| recipe_lgbm | 0.2230 |  | 1 | 7.0 | 1 |

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.5428 |  | 1 | 2.0 | 5 |
| raw_ebm | 0.4834 |  | 1 |  | 1145 |
| raw_ebm_full | 0.4912 |  | 1 |  | 6307 |
| raw_lasso | 0.5621 |  | 1 |  | 56 |
| raw_lightgbm | 0.5047 |  | 1 |  | 10 |
| raw_linear | 0.5617 |  | 1 |  | 2 |
| raw_rulefit | 0.5414 |  | 1 |  | 98 |
| raw_symreg | 0.4458 |  | 1 |  | 14 |
| raw_tree | 0.4855 |  | 1 |  | 3 |
| raw_xgboost | 0.5186 |  | 1 |  | 10 |
| recipe | 0.2787 |  | 1 | 13.0 | 15 |
| recipe_abc | 0.3039 | 0.0610 | 3 | 7.3 | 64 |
| recipe_lgbm | 0.4932 |  | 1 | 13.0 | 20 |

## smd — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.0014 |  | 1 | 1.0 | 1 |
| raw_ebm | 0.0110 |  | 1 |  | 279 |
| raw_ebm_full | 0.0096 |  | 1 |  | 158 |
| raw_lasso | 0.0069 |  | 1 |  | 27 |
| raw_lightgbm | 0.0079 |  | 1 |  | 1 |
| raw_linear | 0.0071 |  | 1 |  | 1 |
| raw_rulefit | 0.0068 |  | 1 |  | 520 |
| raw_symreg | 0.0047 |  | 1 |  | 12 |
| raw_tree | 0.0111 |  | 1 |  | 0 |
| raw_xgboost | 0.0054 |  | 1 |  | 1 |
| recipe | 0.0916 |  | 1 | 16.0 | 3 |
| recipe_abc | 0.0572 | 0.0484 | 3 | 7.0 | 10 |
| recipe_lgbm | 0.0083 |  | 1 | 16.0 | 4 |

## Paired comparison against `default_iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| appliances_change | raw_lasso | 2959 | -0.02290 | -17.07 | [-0.03417, -0.01156] | 0.000 | – |
| appliances_change | raw_lightgbm | 2959 | +0.00704 | +5.25 | [-0.01752, +0.03447] | 0.601 | – |
| appliances_change | raw_linear | 2959 | -0.02241 | -16.71 | [-0.03392, -0.01049] | 0.000 | – |
| appliances_change | raw_rulefit | 2959 | -0.03286 | -24.49 | [-0.04507, -0.02004] | 0.000 | – |
| appliances_change | raw_symreg | 2959 | -0.00318 | -2.37 | [-0.01131, +0.00478] | 0.434 | – |
| appliances_change | raw_tree | 2959 | -0.02232 | -16.64 | [-0.03507, -0.00980] | 0.001 | – |
| appliances_change | raw_xgboost | 2959 | +0.05358 | +39.93 | [+0.02153, +0.08907] | 0.003 | – |
| appliances_change | recipe | 2959 | -0.00699 | -5.21 | [-0.01813, +0.00538] | 0.232 | – |
| appliances_change | recipe_abc | 2959 | -0.01191 | -8.88 | [-0.02060, -0.00284] | 0.008 | – |
| appliances_change | recipe_lgbm | 2959 | -0.01735 | -12.93 | [-0.03089, -0.00180] | 0.019 | – |
| appliances_spike | raw_lasso | 2959 | -0.00775 | -1.98 | [-0.01981, +0.00706] | 0.266 | – |
| appliances_spike | raw_lightgbm | 2959 | -0.02716 | -6.93 | [-0.05905, +0.00671] | 0.108 | – |
| appliances_spike | raw_linear | 2959 | -0.00779 | -1.99 | [-0.02010, +0.00775] | 0.281 | – |
| appliances_spike | raw_rulefit | 2959 | +0.10367 | +26.46 | [+0.04569, +0.16905] | 0.001 | – |
| appliances_spike | raw_symreg | 2959 | -0.02038 | -5.20 | [-0.03752, -0.00117] | 0.030 | – |
| appliances_spike | raw_tree | 2959 | -0.02988 | -7.63 | [-0.05441, -0.00302] | 0.023 | – |
| appliances_spike | raw_xgboost | 2959 | -0.03189 | -8.14 | [-0.06203, +0.00014] | 0.040 | – |
| appliances_spike | recipe | 2959 | -0.00856 | -2.18 | [-0.02419, +0.00651] | 0.265 | – |
| appliances_spike | recipe_abc | 2959 | -0.00585 | -1.49 | [-0.01910, +0.00768] | 0.379 | – |
| appliances_spike | recipe_lgbm | 2959 | -0.01050 | -2.68 | [-0.03979, +0.02114] | 0.499 | – |
| beijing_change | raw_ebm | 5256 | -2.11785 | -29.28 | [-2.60774, -1.66452] | 0.000 | – |
| beijing_change | raw_ebm_full | 5256 | -2.12099 | -29.32 | [-2.75952, -1.55777] | 0.000 | – |
| beijing_change | raw_lasso | 5256 | -1.26766 | -17.52 | [-1.64936, -0.90975] | 0.000 | – |
| beijing_change | raw_lightgbm | 5256 | -3.13001 | -43.27 | [-3.56976, -2.72170] | 0.000 | – |
| beijing_change | raw_linear | 5256 | -1.26765 | -17.52 | [-1.64935, -0.90974] | 0.000 | – |
| beijing_change | raw_rulefit | 5256 | -1.52348 | -21.06 | [-1.74033, -1.29005] | 0.000 | – |
| beijing_change | raw_symreg | 5256 | +0.48844 | +6.75 | [+0.22028, +0.78809] | 0.001 | – |
| beijing_change | raw_tree | 5256 | -0.46634 | -6.45 | [-0.81043, -0.11865] | 0.009 | – |
| beijing_change | raw_xgboost | 5256 | -2.89927 | -40.08 | [-3.30463, -2.51393] | 0.000 | – |
| beijing_change | recipe | 5256 | -0.00772 | -0.11 | [-0.28857, +0.27473] | 0.958 | – |
| beijing_change | recipe_abc | 5256 | -0.07351 | -1.02 | [-0.30813, +0.15119] | 0.549 | – |
| beijing_change | recipe_lgbm | 5256 | -1.23752 | -17.11 | [-1.60334, -0.86223] | 0.000 | – |
| beijing_frost | raw_ebm_full | 5256 | +0.16242 | +127.11 | [+0.06401, +0.27927] | 0.003 | – |
| beijing_frost | raw_lasso | 5256 | -0.00799 | -6.25 | [-0.01544, -0.00122] | 0.030 | – |
| beijing_frost | raw_lightgbm | 5256 | +0.01504 | +11.77 | [-0.01465, +0.04988] | 0.353 | – |
| beijing_frost | raw_linear | 5256 | -0.00824 | -6.45 | [-0.01514, -0.00186] | 0.018 | – |
| beijing_frost | raw_rulefit | 5256 | +0.02502 | +19.58 | [-0.01298, +0.06873] | 0.248 | – |
| beijing_frost | raw_symreg | 5256 | -0.00139 | -1.09 | [-0.00703, +0.00441] | 0.631 | – |
| beijing_frost | raw_tree | 5256 | +0.05661 | +44.30 | [+0.01101, +0.10253] | 0.021 | – |
| beijing_frost | raw_xgboost | 5256 | +0.00182 | +1.42 | [-0.02225, +0.02916] | 0.890 | – |
| beijing_frost | recipe | 5256 | -0.00273 | -2.14 | [-0.01037, +0.00338] | 0.448 | – |
| beijing_frost | recipe_abc | 5256 | -0.00569 | -4.45 | [-0.01441, +0.00113] | 0.158 | – |
| beijing_frost | recipe_lgbm | 5256 | +0.03212 | +25.14 | [+0.00925, +0.05880] | 0.012 | – |
| drybean | raw_about_linear | 2042 | -0.02842 | -14.41 | [-0.04262, -0.01240] | 0.000 | – |
| drybean | raw_ebm_full | 2042 | -0.03158 | -16.02 | [-0.04503, -0.01401] | 0.000 | – |
| drybean | raw_lasso | 2042 | -0.00132 | -0.67 | [-0.01345, +0.01188] | 0.836 | – |
| drybean | raw_lightgbm | 2042 | -0.02753 | -13.96 | [-0.04241, -0.01189] | 0.001 | – |
| drybean | raw_linear | 2042 | -0.00220 | -1.11 | [-0.01391, +0.01093] | 0.732 | – |
| drybean | raw_tree | 2042 | +0.23519 | +119.27 | [+0.17191, +0.27901] | 0.000 | – |
| drybean | raw_xgboost | 2042 | -0.03343 | -16.95 | [-0.04869, -0.01725] | 0.000 | – |
| drybean | recipe | 2042 | -0.00848 | -4.30 | [-0.02075, +0.00509] | 0.194 | – |
| drybean | recipe_abc | 2042 | -0.01122 | -5.69 | [-0.02238, -0.00052] | 0.044 | – |
| drybean | recipe_lgbm | 2042 | -0.01066 | -5.41 | [-0.02993, +0.00709] | 0.297 | – |
| ett2_change | raw_ebm | 2613 | -3.14581 | -18.77 | [-5.43916, -0.79064] | 0.009 | – |
| ett2_change | raw_ebm_full | 2613 | +3.81687 | +22.77 | [+0.24785, +7.59168] | 0.046 | – |
| ett2_change | raw_lasso | 2613 | -0.69847 | -4.17 | [-1.93697, +0.46659] | 0.271 | – |
| ett2_change | raw_lightgbm | 2613 | -7.81857 | -46.65 | [-9.36317, -6.29032] | 0.000 | – |
| ett2_change | raw_linear | 2613 | -0.66996 | -4.00 | [-1.90032, +0.50260] | 0.292 | – |
| ett2_change | raw_rulefit | 2613 | -4.04366 | -24.13 | [-4.81092, -3.29943] | 0.000 | – |
| ett2_change | raw_symreg | 2613 | -2.76483 | -16.50 | [-3.73822, -1.81029] | 0.000 | – |
| ett2_change | raw_tree | 2613 | -4.85208 | -28.95 | [-5.91828, -3.82008] | 0.000 | – |
| ett2_change | raw_xgboost | 2613 | -7.92166 | -47.26 | [-9.43746, -6.45075] | 0.000 | – |
| ett2_change | recipe | 2613 | -0.57383 | -3.42 | [-1.23106, +0.12147] | 0.094 | – |
| ett2_change | recipe_abc | 2613 | -1.16830 | -6.97 | [-1.85436, -0.39931] | 0.002 | – |
| ett2_change | recipe_lgbm | 2613 | -5.05223 | -30.14 | [-6.15864, -3.94373] | 0.000 | – |
| ett2_rise | raw_ebm | 2613 | -0.02524 | -10.38 | [-0.05047, +0.00286] | 0.059 | – |
| ett2_rise | raw_ebm_full | 2613 | -0.00604 | -2.49 | [-0.03257, +0.02403] | 0.676 | – |
| ett2_rise | raw_lasso | 2613 | -0.02609 | -10.73 | [-0.03410, -0.01804] | 0.000 | – |
| ett2_rise | raw_lightgbm | 2613 | -0.05256 | -21.62 | [-0.06759, -0.03782] | 0.000 | – |
| ett2_rise | raw_linear | 2613 | -0.02603 | -10.71 | [-0.03438, -0.01777] | 0.000 | – |
| ett2_rise | raw_rulefit | 2613 | +0.03242 | +13.34 | [+0.00439, +0.06250] | 0.029 | – |
| ett2_rise | raw_symreg | 2613 | -0.03592 | -14.78 | [-0.04300, -0.02912] | 0.000 | – |
| ett2_rise | raw_tree | 2613 | -0.02157 | -8.87 | [-0.03172, -0.01160] | 0.000 | – |
| ett2_rise | raw_xgboost | 2613 | -0.05317 | -21.88 | [-0.06603, -0.03910] | 0.000 | – |
| ett2_rise | recipe | 2613 | -0.01284 | -5.28 | [-0.02026, -0.00535] | 0.000 | – |
| ett2_rise | recipe_abc | 2613 | -0.00852 | -3.51 | [-0.01494, -0.00180] | 0.011 | – |
| ett2_rise | recipe_lgbm | 2613 | -0.02004 | -8.24 | [-0.03227, -0.00830] | 0.002 | – |
| psm | raw_ebm | 13177 | +3.52897 | +392.72 | [+3.08010, +3.97154] | 0.000 | – |
| psm | raw_lasso | 13177 | +0.28927 | +32.19 | [+0.20088, +0.37315] | 0.000 | – |
| psm | raw_lightgbm | 13177 | +1.09136 | +121.45 | [+0.94335, +1.23498] | 0.000 | – |
| psm | raw_linear | 13177 | +0.27662 | +30.78 | [+0.18872, +0.35928] | 0.000 | – |
| psm | raw_rulefit | 13177 | +1.43593 | +159.80 | [+1.25359, +1.61472] | 0.000 | – |
| psm | raw_symreg | 13177 | +0.23099 | +25.71 | [+0.18166, +0.27872] | 0.000 | – |
| psm | raw_tree | 13177 | +0.03093 | +3.44 | [+0.01596, +0.04600] | 0.000 | – |
| psm | raw_xgboost | 13177 | +0.87052 | +96.88 | [+0.74838, +0.98643] | 0.000 | – |
| psm | recipe | 13177 | +0.73986 | +82.34 | [+0.65311, +0.82916] | 0.000 | – |
| psm | recipe_abc | 13177 | +0.40955 | +45.58 | [+0.35421, +0.46627] | 0.000 | – |
| psm | recipe_lgbm | 13177 | +0.35323 | +39.31 | [+0.26649, +0.43515] | 0.000 | – |
| smd | raw_ebm | 4272 | +2.32858 | +1623.16 | [+1.56658, +3.17991] | 0.000 | – |
| smd | raw_lasso | 4272 | +1.67449 | +1167.23 | [+1.12616, +2.26205] | 0.000 | – |
| smd | raw_lightgbm | 4272 | +0.47535 | +331.35 | [+0.29521, +0.67644] | 0.000 | – |
| smd | raw_linear | 4272 | +1.31419 | +916.07 | [+0.87912, +1.77581] | 0.000 | – |
| smd | raw_rulefit | 4272 | +0.13596 | +94.77 | [+0.03642, +0.24275] | 0.011 | – |
| smd | raw_symreg | 4272 | +0.01095 | +7.63 | [-0.01376, +0.03706] | 0.397 | – |
| smd | raw_tree | 4272 | +0.27962 | +194.91 | [+0.15810, +0.41170] | 0.000 | – |
| smd | raw_xgboost | 4272 | +0.44852 | +312.65 | [+0.26760, +0.64099] | 0.000 | – |
| smd | recipe | 4272 | +0.61455 | +428.38 | [+0.27774, +1.06157] | 0.003 | – |
| smd | recipe_abc | 4272 | +0.45150 | +314.73 | [+0.19487, +0.77380] | 0.003 | – |
| smd | recipe_lgbm | 4272 | +0.50321 | +350.77 | [+0.33421, +0.68132] | 0.000 | – |

## Formulas of `recipe` (final split)

**appliances_change**

| group | formula | coefficient |
|---|---|---|
| kitchen | RH_1__std24 NOT high | +0.010 |
| living_room | T2__lag1 high AND T2 NOT high | +0.023 |
| laundry | T3__diff1 NOT high | +0.048 |
| office | RH_4__std24 NOT high | -0.009 |
| bathroom | RH_5__z24 NOT high | +0.008 |
| ironing_room | RH_7 high | -0.028 |
| teenager_room | T8__z24 NOT high AND RH_8__z24 NOT high | -0.016 |
| parents_room | RH_9 high | +0.003 |
| outside_north | T6__std24 NOT high | +0.065 |
| weather | T_out__std24 NOT high AND RH_out__std24 NOT high AND Windspeed__std24 NOT high | -0.016 |
| recent_use | log_use__diff1 high AND log_last_hour NOT high | +0.226 |
| calendar | hour_cos NOT high | +0.125 |

**appliances_spike**

| group | formula | coefficient |
|---|---|---|
| kitchen | T1 NOT high | -0.190 |
| living_room | T2 NOT high AND RH_2 NOT high | +0.102 |
| laundry | RH_3__z24 NOT high | +0.311 |
| office | T4 NOT high | +0.245 |
| bathroom | T5 NOT high AND RH_5__z24 NOT high | +0.103 |
| ironing_room | T7 NOT high AND RH_7__z24 NOT high | -0.139 |
| teenager_room | T8 NOT high AND RH_8__z24 NOT high | +0.027 |
| parents_room | RH_9__diff1 NOT high | +0.087 |
| outside_north | T6__z24 high | -0.226 |
| weather | T_out__z24 high AND Press_mm_hg__diff1 high | +0.068 |
| recent_use | log_use__z24 high AND log_last_hour NOT high | +0.498 |
| calendar | hour_sin__z24 NOT high | +0.753 |

**beijing_change**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.221 |
| pressure | PRES__z24 high | -0.187 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.262 |
| rain | RAIN high | +0.017 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.401 |
| calendar | hour_sin high | +3.179 |

**beijing_frost**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.774 |
| pressure | PRES high | -0.021 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.072 |
| rain | RAIN__std24 NOT high | -0.631 |
| air_quality | O3__std24 NOT high | +0.287 |
| calendar | season_cos high | +2.836 |

**drybean** (one formula per class; 4 of 7 classes shown)

- *BARBUNYA*: size: EquivDiameter about 297 · shape: AspectRatio NOT high AND Roundness NOT high · shape_factors: ShapeFactor1 about 0.00533
- *BOMBAY*: size: EquivDiameter about 467 · shape: Extent high AND Roundness about 0.864 AND Eccentricity NOT high AND Roundness NOT high · shape_factors: ShapeFactor1 about 0.00345
- *CALI*: size: EquivDiameter about 308 · shape: Compactness about 0.755 · shape_factors: ShapeFactor1 about 0.00547
- *DERMASON*: size: Area NOT high · shape: Roundness about 0.912 AND Compactness about 0.819 · shape_factors: ShapeFactor1 high AND ShapeFactor4 high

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

**psm**

| group | formula | coefficient |
|---|---|---|
| around_f09 | f10 high | -0.473 |
| around_f12 | f13 high AND f19 NOT high AND f19__lag1 NOT high | +0.708 |
| around_f00 | f01 high | +0.095 |
| around_f03 | f03__std24 NOT high | -0.090 |
| around_f06 | f06__std24 high AND f21 high | +0.567 |
| around_f11 | f11__z24 NOT high | +0.086 |
| around_f15 | f15__std24 high | +1.518 |
| around_f18 | f18 high | +1.368 |
| around_f22 | f22 high | +0.261 |
| around_f24 | f24__std24 high | +0.105 |

**smd**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.326 |
| around_m08 | m08__std24 high AND m12__std24 high | +4.190 |
| around_m28 | m06 high | +1.589 |
| around_m02 | m02 high | -1.618 |
| around_m09 | m09__std24 high AND m29 high | +8.992 |
| around_m10 | m10 high | +0.061 |
| around_m23 | m25 high | -1.460 |
| around_m24 | m31 high | +1.026 |
| around_m32 | m33 high AND m32 NOT high | +1.945 |
| around_m00 | m00 high | +2.486 |
| around_m01 | m01 high | +0.225 |
| around_m05 | m05 high | +0.118 |
| around_m22 | m22 NOT high | -0.405 |
