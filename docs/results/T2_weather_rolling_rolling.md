# T2_weather_rolling (rolling)

Study 2: do the statements transfer? the statements of the Aotizhongxin station on the other 11 Beijing stations (same variables, both tasks). L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model. Each scored on three consecutive hold-out windows.

## beijing_change_Changping — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6497 |  | 1 | 9.0 | 14 |
| L1_frozen | 2.7995 |  | 1 | 9.0 | 2 |
| L2_refit | 2.6578 |  | 1 | 9.0 | 2 |
| L3_tuned | 2.6066 |  | 1 | 8.0 | 15 |
| default_iba | 2.6996 |  | 1 | 9.0 | 4 |
| raw_linear | 2.3090 |  | 1 |  | 2 |

## beijing_change_Dingling — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6581 |  | 1 | 9.0 | 14 |
| L1_frozen | 2.7690 |  | 1 | 9.0 | 2 |
| L2_refit | 2.6677 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.6207 |  | 1 | 8.0 | 14 |
| default_iba | 2.6808 |  | 1 | 10.0 | 2 |
| raw_linear | 2.3420 |  | 1 |  | 0 |

## beijing_change_Dongsi — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6312 |  | 1 | 9.0 | 12 |
| L1_frozen | 2.7070 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6346 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5648 |  | 1 | 8.0 | 14 |
| default_iba | 2.6786 |  | 1 | 9.0 | 2 |
| raw_linear | 2.3219 |  | 1 |  | 0 |

## beijing_change_Guanyuan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6842 |  | 1 | 9.0 | 11 |
| L1_frozen | 2.6927 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6858 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.6112 |  | 1 | 8.0 | 14 |
| default_iba | 2.6980 |  | 1 | 9.0 | 2 |
| raw_linear | 2.4185 |  | 1 |  | 0 |

## beijing_change_Gucheng — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.8057 |  | 1 | 9.0 | 13 |
| L1_frozen | 2.8375 |  | 1 | 9.0 | 0 |
| L2_refit | 2.7935 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.7542 |  | 1 | 8.0 | 14 |
| default_iba | 2.8264 |  | 1 | 9.0 | 2 |
| raw_linear | 2.5013 |  | 1 |  | 0 |

## beijing_change_Huairou — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 3.0316 |  | 1 | 9.0 | 13 |
| L1_frozen | 2.9810 |  | 1 | 9.0 | 0 |
| L2_refit | 3.0217 |  | 1 | 9.0 | 0 |
| L3_tuned | 3.0316 |  | 1 | 9.0 | 10 |
| default_iba | 3.1418 |  | 1 | 9.0 | 2 |
| raw_linear | 2.6044 |  | 1 |  | 0 |

## beijing_change_Nongzhanguan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6173 |  | 1 | 9.0 | 12 |
| L1_frozen | 2.6918 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6194 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5648 |  | 1 | 8.7 | 14 |
| default_iba | 2.6700 |  | 1 | 9.0 | 2 |
| raw_linear | 2.3316 |  | 1 |  | 0 |

## beijing_change_Shunyi — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6271 |  | 1 | 9.0 | 13 |
| L1_frozen | 2.6385 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6246 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5655 |  | 1 | 9.0 | 14 |
| default_iba | 2.6733 |  | 1 | 9.0 | 2 |
| raw_linear | 2.2805 |  | 1 |  | 0 |

## beijing_change_Tiantan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6311 |  | 1 | 9.7 | 12 |
| L1_frozen | 2.7834 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6328 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5793 |  | 1 | 9.0 | 14 |
| default_iba | 2.6767 |  | 1 | 9.0 | 2 |
| raw_linear | 2.3241 |  | 1 |  | 0 |

## beijing_change_Wanliu — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.9995 |  | 1 | 9.0 | 12 |
| L1_frozen | 2.9986 |  | 1 | 9.0 | 0 |
| L2_refit | 3.0066 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.9995 |  | 1 | 9.0 | 11 |
| default_iba | 3.1055 |  | 1 | 9.0 | 2 |
| raw_linear | 2.6316 |  | 1 |  | 0 |

## beijing_change_Wanshouxigong — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6378 |  | 1 | 9.0 | 13 |
| L1_frozen | 2.7052 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6378 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5693 |  | 1 | 8.0 | 14 |
| default_iba | 2.6878 |  | 1 | 9.0 | 2 |
| raw_linear | 2.3908 |  | 1 |  | 0 |

## beijing_frost_Changping — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1654 |  | 1 | 7.0 | 8 |
| L1_frozen | 0.1269 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1338 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1654 |  | 1 | 7.0 | 8 |
| default_iba | 0.1568 |  | 1 | 8.3 | 1 |
| raw_linear | 0.1324 |  | 1 |  | 0 |

## beijing_frost_Dingling — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1687 |  | 1 | 7.0 | 8 |
| L1_frozen | 0.1270 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1339 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1687 |  | 1 | 7.0 | 7 |
| default_iba | 0.1624 |  | 1 | 8.3 | 1 |
| raw_linear | 0.1332 |  | 1 |  | 0 |

## beijing_frost_Dongsi — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1177 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1261 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1177 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1247 |  | 1 | 8.3 | 1 |
| default_iba | 0.1295 |  | 1 | 8.0 | 1 |
| raw_linear | 0.1349 |  | 1 |  | 0 |

## beijing_frost_Guanyuan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1244 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1252 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1244 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1221 |  | 1 | 8.0 | 0 |
| default_iba | 0.1276 |  | 1 | 8.0 | 1 |
| raw_linear | 0.1222 |  | 1 |  | 0 |

## beijing_frost_Gucheng — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1190 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1127 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1188 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1190 |  | 1 | 8.0 | 7 |
| default_iba | 0.1205 |  | 1 | 9.0 | 1 |
| raw_linear | 0.1216 |  | 1 |  | 0 |

## beijing_frost_Huairou — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0763 |  | 1 | 10.0 | 8 |
| L1_frozen | 0.1710 |  | 1 | 8.0 | 0 |
| L2_refit | 0.0780 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.0768 |  | 1 | 9.0 | 7 |
| default_iba | 0.0773 |  | 1 | 8.0 | 1 |
| raw_linear | 0.0740 |  | 1 |  | 0 |

## beijing_frost_Nongzhanguan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1251 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1282 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1251 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1248 |  | 1 | 8.0 | 0 |
| default_iba | 0.1296 |  | 1 | 8.0 | 1 |
| raw_linear | 0.1217 |  | 1 |  | 0 |

## beijing_frost_Shunyi — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1411 |  | 1 | 7.7 | 8 |
| L1_frozen | 0.1107 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1141 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1353 |  | 1 | 8.0 | 0 |
| default_iba | 0.1091 |  | 1 | 8.0 | 1 |
| raw_linear | 0.1019 |  | 1 |  | 0 |

## beijing_frost_Tiantan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1254 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1283 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1254 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1243 |  | 1 | 8.0 | 0 |
| default_iba | 0.1296 |  | 1 | 8.0 | 1 |
| raw_linear | 0.1252 |  | 1 |  | 0 |

## beijing_frost_Wanliu — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1145 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1075 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1145 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1151 |  | 1 | 8.0 | 0 |
| default_iba | 0.1137 |  | 1 | 8.3 | 1 |
| raw_linear | 0.1178 |  | 1 |  | 0 |

## beijing_frost_Wanshouxigong — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1245 |  | 1 | 8.0 | 8 |
| L1_frozen | 0.1286 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1245 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1251 |  | 1 | 9.0 | 0 |
| default_iba | 0.1300 |  | 1 | 9.0 | 1 |
| raw_linear | 0.1208 |  | 1 |  | 0 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| beijing_change_Changping | L1_frozen | 5256 | +0.81632 | +11.63 | [+0.54991, +1.05355] | 0.000 | 0.008 |
| beijing_change_Changping | L2_refit | 5256 | +0.04271 | +0.61 | [+0.00421, +0.08460] | 0.038 | 0.381 |
| beijing_change_Changping | L3_tuned | 5256 | -0.22674 | -3.23 | [-0.37638, -0.07852] | 0.005 | 0.317 |
| beijing_change_Changping | default_iba | 5256 | +0.26671 | +3.80 | [+0.04578, +0.49370] | 0.023 | 0.455 |
| beijing_change_Changping | raw_linear | 5256 | -1.68931 | -24.06 | [-1.98893, -1.41260] | 0.000 | 0.030 |
| beijing_change_Dingling | L1_frozen | 5256 | +0.60207 | +8.52 | [+0.35994, +0.82337] | 0.000 | 0.010 |
| beijing_change_Dingling | L2_refit | 5256 | +0.05148 | +0.73 | [+0.01091, +0.09628] | 0.018 | 0.356 |
| beijing_change_Dingling | L3_tuned | 5256 | -0.19744 | -2.79 | [-0.35047, -0.04982] | 0.013 | 0.320 |
| beijing_change_Dingling | default_iba | 5256 | +0.12144 | +1.72 | [-0.10105, +0.35313] | 0.303 | 0.594 |
| beijing_change_Dingling | raw_linear | 5256 | -1.58037 | -22.37 | [-1.86210, -1.31944] | 0.000 | 0.020 |
| beijing_change_Dongsi | L1_frozen | 5256 | +0.40461 | +5.84 | [+0.27388, +0.53460] | 0.000 | 0.073 |
| beijing_change_Dongsi | L2_refit | 5256 | +0.01758 | +0.25 | [-0.04067, +0.07647] | 0.558 | 0.467 |
| beijing_change_Dongsi | L3_tuned | 5256 | -0.34490 | -4.98 | [-0.50539, -0.17768] | 0.000 | 0.045 |
| beijing_change_Dongsi | default_iba | 5256 | +0.25176 | +3.64 | [+0.03203, +0.49610] | 0.042 | 0.694 |
| beijing_change_Dongsi | raw_linear | 5256 | -1.53208 | -22.13 | [-1.84417, -1.22834] | 0.000 | 0.106 |
| beijing_change_Guanyuan | L1_frozen | 5256 | +0.04530 | +0.63 | [-0.02950, +0.11712] | 0.214 | 0.722 |
| beijing_change_Guanyuan | L2_refit | 5256 | +0.00818 | +0.11 | [-0.03014, +0.04770] | 0.685 | 0.654 |
| beijing_change_Guanyuan | L3_tuned | 5256 | -0.38657 | -5.37 | [-0.56024, -0.20461] | 0.000 | 0.035 |
| beijing_change_Guanyuan | default_iba | 5256 | +0.07399 | +1.03 | [-0.19583, +0.35430] | 0.609 | 0.902 |
| beijing_change_Guanyuan | raw_linear | 5256 | -1.35587 | -18.82 | [-1.75678, -0.98301] | 0.000 | 0.274 |
| beijing_change_Gucheng | L1_frozen | 5256 | +0.17935 | +2.28 | [+0.01113, +0.34097] | 0.034 | 0.309 |
| beijing_change_Gucheng | L2_refit | 5256 | -0.06862 | -0.87 | [-0.15568, +0.02092] | 0.123 | 0.497 |
| beijing_change_Gucheng | L3_tuned | 5256 | -0.28671 | -3.64 | [-0.47146, -0.09167] | 0.005 | 0.311 |
| beijing_change_Gucheng | default_iba | 5256 | +0.11623 | +1.48 | [-0.13931, +0.38509] | 0.381 | 0.398 |
| beijing_change_Gucheng | raw_linear | 5256 | -1.61564 | -20.52 | [-1.95142, -1.29686] | 0.000 | 0.047 |
| beijing_change_Huairou | L1_frozen | 5256 | -0.30419 | -3.31 | [-0.55895, -0.05186] | 0.017 | 0.426 |
| beijing_change_Huairou | L2_refit | 5256 | -0.05951 | -0.65 | [-0.13640, +0.01822] | 0.126 | 0.367 |
| beijing_change_Huairou | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_change_Huairou | default_iba | 5256 | +0.68063 | +7.41 | [+0.38594, +0.98044] | 0.000 | 0.133 |
| beijing_change_Huairou | raw_linear | 5256 | -2.40747 | -26.20 | [-2.76042, -2.05465] | 0.000 | 0.034 |
| beijing_change_Nongzhanguan | L1_frozen | 5256 | +0.39521 | +5.77 | [+0.25811, +0.53370] | 0.000 | 0.012 |
| beijing_change_Nongzhanguan | L2_refit | 5256 | +0.01098 | +0.16 | [-0.04739, +0.06929] | 0.713 | 0.636 |
| beijing_change_Nongzhanguan | L3_tuned | 5256 | -0.27227 | -3.97 | [-0.44076, -0.09624] | 0.002 | 0.178 |
| beijing_change_Nongzhanguan | default_iba | 5256 | +0.27826 | +4.06 | [+0.04128, +0.53302] | 0.028 | 0.632 |
| beijing_change_Nongzhanguan | raw_linear | 5256 | -1.41397 | -20.64 | [-1.74325, -1.09049] | 0.000 | 0.134 |
| beijing_change_Shunyi | L1_frozen | 5256 | +0.05962 | +0.86 | [-0.05671, +0.17057] | 0.304 | 0.409 |
| beijing_change_Shunyi | L2_refit | 5256 | -0.01321 | -0.19 | [-0.08579, +0.06216] | 0.727 | 0.834 |
| beijing_change_Shunyi | L3_tuned | 5256 | -0.32004 | -4.64 | [-0.50485, -0.12183] | 0.001 | 0.115 |
| beijing_change_Shunyi | default_iba | 5256 | +0.24487 | +3.55 | [+0.01759, +0.48462] | 0.044 | 0.573 |
| beijing_change_Shunyi | raw_linear | 5256 | -1.70119 | -24.65 | [-1.98294, -1.41577] | 0.000 | 0.027 |
| beijing_change_Tiantan | L1_frozen | 5256 | +0.82432 | +11.91 | [+0.58416, +1.05049] | 0.000 | 0.019 |
| beijing_change_Tiantan | L2_refit | 5256 | +0.00870 | +0.13 | [-0.05031, +0.06741] | 0.773 | 0.814 |
| beijing_change_Tiantan | L3_tuned | 5256 | -0.27020 | -3.90 | [-0.44112, -0.09043] | 0.003 | 0.276 |
| beijing_change_Tiantan | default_iba | 5256 | +0.24203 | +3.50 | [+0.01760, +0.48853] | 0.049 | 0.711 |
| beijing_change_Tiantan | raw_linear | 5256 | -1.52136 | -21.98 | [-1.84547, -1.20118] | 0.000 | 0.062 |
| beijing_change_Wanliu | L1_frozen | 5256 | -0.00569 | -0.06 | [-0.23451, +0.19771] | 0.960 | 0.979 |
| beijing_change_Wanliu | L2_refit | 5256 | +0.04241 | +0.47 | [-0.04046, +0.12015] | 0.305 | 0.618 |
| beijing_change_Wanliu | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_change_Wanliu | default_iba | 5256 | +0.64731 | +7.19 | [+0.33063, +0.96698] | 0.000 | 0.186 |
| beijing_change_Wanliu | raw_linear | 5256 | -2.07193 | -23.03 | [-2.48351, -1.70083] | 0.000 | 0.032 |
| beijing_change_Wanshouxigong | L1_frozen | 5256 | +0.36027 | +5.18 | [+0.23471, +0.47799] | 0.000 | 0.082 |
| beijing_change_Wanshouxigong | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_change_Wanshouxigong | L3_tuned | 5256 | -0.35674 | -5.13 | [-0.54519, -0.16504] | 0.000 | 0.011 |
| beijing_change_Wanshouxigong | default_iba | 5256 | +0.26647 | +3.83 | [-0.00915, +0.53969] | 0.064 | 0.673 |
| beijing_change_Wanshouxigong | raw_linear | 5256 | -1.24186 | -17.85 | [-1.60609, -0.90681] | 0.000 | 0.235 |
| beijing_frost_Changping | L1_frozen | 5256 | -0.03855 | -23.30 | [-0.05987, -0.01785] | 0.000 | 0.381 |
| beijing_frost_Changping | L2_refit | 5256 | -0.03161 | -19.11 | [-0.04676, -0.01600] | 0.000 | 0.331 |
| beijing_frost_Changping | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Changping | default_iba | 5256 | -0.00868 | -5.25 | [-0.02074, +0.00233] | 0.135 | 0.851 |
| beijing_frost_Changping | raw_linear | 5256 | -0.03304 | -19.97 | [-0.05981, -0.00721] | 0.014 | 0.482 |
| beijing_frost_Dingling | L1_frozen | 5256 | -0.04170 | -24.71 | [-0.06379, -0.02038] | 0.000 | 0.369 |
| beijing_frost_Dingling | L2_refit | 5256 | -0.03483 | -20.64 | [-0.05225, -0.01771] | 0.000 | 0.330 |
| beijing_frost_Dingling | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Dingling | default_iba | 5256 | -0.00634 | -3.76 | [-0.01996, +0.00641] | 0.336 | 0.899 |
| beijing_frost_Dingling | raw_linear | 5256 | -0.03555 | -21.07 | [-0.06552, -0.00736] | 0.017 | 0.486 |
| beijing_frost_Dongsi | L1_frozen | 5256 | +0.00846 | +7.19 | [-0.00535, +0.02456] | 0.290 | 0.245 |
| beijing_frost_Dongsi | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Dongsi | L3_tuned | 5256 | +0.00709 | +6.03 | [-0.00182, +0.01924] | 0.215 | 0.547 |
| beijing_frost_Dongsi | default_iba | 5256 | +0.01182 | +10.04 | [-0.00220, +0.03159] | 0.192 | 0.590 |
| beijing_frost_Dongsi | raw_linear | 5256 | +0.01725 | +14.66 | [-0.00901, +0.05366] | 0.298 | 0.569 |
| beijing_frost_Guanyuan | L1_frozen | 5256 | +0.00074 | +0.59 | [+0.00009, +0.00146] | 0.033 | 0.681 |
| beijing_frost_Guanyuan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Guanyuan | L3_tuned | 5256 | -0.00231 | -1.85 | [-0.00498, +0.00021] | 0.081 | 0.293 |
| beijing_frost_Guanyuan | default_iba | 5256 | +0.00322 | +2.59 | [-0.00299, +0.01098] | 0.381 | 0.746 |
| beijing_frost_Guanyuan | raw_linear | 5256 | -0.00219 | -1.76 | [-0.01215, +0.00728] | 0.656 | 0.282 |
| beijing_frost_Gucheng | L1_frozen | 5256 | -0.00632 | -5.31 | [-0.02046, +0.00750] | 0.390 | 0.549 |
| beijing_frost_Gucheng | L2_refit | 5256 | -0.00017 | -0.14 | [-0.00078, +0.00043] | 0.582 | 0.796 |
| beijing_frost_Gucheng | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Gucheng | default_iba | 5256 | +0.00154 | +1.29 | [-0.00253, +0.00633] | 0.488 | 0.363 |
| beijing_frost_Gucheng | raw_linear | 5256 | +0.00256 | +2.15 | [-0.01030, +0.01725] | 0.722 | 0.821 |
| beijing_frost_Huairou | L1_frozen | 5256 | +0.09473 | +124.21 | [+0.06991, +0.12250] | 0.000 | 0.336 |
| beijing_frost_Huairou | L2_refit | 5256 | +0.00171 | +2.24 | [-0.00205, +0.00528] | 0.366 | 0.649 |
| beijing_frost_Huairou | L3_tuned | 5256 | +0.00050 | +0.65 | [-0.00007, +0.00116] | 0.123 | 0.640 |
| beijing_frost_Huairou | default_iba | 5256 | +0.00107 | +1.41 | [-0.00281, +0.00585] | 0.625 | 0.862 |
| beijing_frost_Huairou | raw_linear | 5256 | -0.00226 | -2.97 | [-0.00724, +0.00407] | 0.436 | 0.699 |
| beijing_frost_Nongzhanguan | L1_frozen | 5256 | +0.00308 | +2.46 | [-0.00499, +0.01204] | 0.473 | 0.694 |
| beijing_frost_Nongzhanguan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Nongzhanguan | L3_tuned | 5256 | -0.00037 | -0.30 | [-0.00562, +0.00491] | 0.889 | 0.887 |
| beijing_frost_Nongzhanguan | default_iba | 5256 | +0.00449 | +3.59 | [-0.00286, +0.01235] | 0.258 | 0.523 |
| beijing_frost_Nongzhanguan | raw_linear | 5256 | -0.00346 | -2.77 | [-0.01455, +0.00732] | 0.533 | 0.559 |
| beijing_frost_Shunyi | L1_frozen | 5256 | -0.03036 | -21.52 | [-0.05160, -0.01074] | 0.006 | 0.548 |
| beijing_frost_Shunyi | L2_refit | 5256 | -0.02698 | -19.13 | [-0.04729, -0.00901] | 0.008 | 0.592 |
| beijing_frost_Shunyi | L3_tuned | 5256 | -0.00573 | -4.06 | [-0.01223, +0.00032] | 0.074 | 0.339 |
| beijing_frost_Shunyi | default_iba | 5256 | -0.03201 | -22.69 | [-0.05363, -0.01216] | 0.004 | 0.517 |
| beijing_frost_Shunyi | raw_linear | 5256 | -0.03919 | -27.78 | [-0.06542, -0.01448] | 0.004 | 0.472 |
| beijing_frost_Tiantan | L1_frozen | 5256 | +0.00285 | +2.27 | [-0.00702, +0.01356] | 0.587 | 0.756 |
| beijing_frost_Tiantan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Tiantan | L3_tuned | 5256 | -0.00115 | -0.91 | [-0.00601, +0.00371] | 0.651 | 0.593 |
| beijing_frost_Tiantan | default_iba | 5256 | +0.00419 | +3.34 | [-0.00340, +0.01204] | 0.305 | 0.613 |
| beijing_frost_Tiantan | raw_linear | 5256 | -0.00023 | -0.18 | [-0.01353, +0.01309] | 0.973 | 0.963 |
| beijing_frost_Wanliu | L1_frozen | 5256 | -0.00696 | -6.08 | [-0.01150, -0.00295] | 0.002 | 0.370 |
| beijing_frost_Wanliu | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Wanliu | L3_tuned | 5256 | +0.00067 | +0.58 | [-0.00264, +0.00448] | 0.702 | 0.900 |
| beijing_frost_Wanliu | default_iba | 5256 | -0.00081 | -0.70 | [-0.00431, +0.00276] | 0.661 | 0.795 |
| beijing_frost_Wanliu | raw_linear | 5256 | +0.00337 | +2.94 | [-0.00315, +0.01081] | 0.345 | 0.770 |
| beijing_frost_Wanshouxigong | L1_frozen | 5256 | +0.00418 | +3.36 | [-0.00009, +0.01030] | 0.112 | 0.385 |
| beijing_frost_Wanshouxigong | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| beijing_frost_Wanshouxigong | L3_tuned | 5256 | +0.00064 | +0.52 | [-0.00182, +0.00301] | 0.606 | 0.738 |
| beijing_frost_Wanshouxigong | default_iba | 5256 | +0.00552 | +4.43 | [-0.00133, +0.01402] | 0.173 | 0.652 |
| beijing_frost_Wanshouxigong | raw_linear | 5256 | -0.00363 | -2.92 | [-0.01187, +0.00520] | 0.392 | 0.232 |

## Formulas of `L0_recipe` (final split)

**beijing_change_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.865 |
| pressure | PRES__z24 high | -0.143 |
| wind | wind_v__lag1 high AND WSPM__lag1 NOT high | +0.323 |
| rain | RAIN high | +0.098 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.397 |
| calendar | hour_sin high | +3.284 |

**beijing_change_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.870 |
| pressure | PRES__z24 high | -0.147 |
| wind | wind_v__lag1 high AND WSPM__lag1 NOT high | +0.329 |
| rain | RAIN high | +0.097 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.317 |
| calendar | hour_sin high | +3.327 |

**beijing_change_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.895 |
| pressure | PRES__z24 high | -0.240 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.390 |
| rain | RAIN high | -0.001 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.341 |
| calendar | hour_sin high | +3.158 |

**beijing_change_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.137 |
| pressure | PRES__z24 high | -0.224 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.332 |
| rain | RAIN high | +0.017 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.438 |
| calendar | hour_sin high | +3.124 |

**beijing_change_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.005 |
| pressure | PRES__z24 high | -0.166 |
| wind | WSPM__diff1 high AND WSPM__z24 NOT high | +0.368 |
| rain | RAIN high | +0.046 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.244 |
| calendar | hour_sin high | +3.273 |

**beijing_change_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.299 |
| pressure | PRES__z24 high | -0.137 |
| wind | WSPM NOT high AND WSPM__z24 NOT high | +0.278 |
| rain | RAIN high | +0.048 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.397 |
| calendar | hour_sin high | +3.672 |

**beijing_change_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.904 |
| pressure | PRES__z24 high | -0.236 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.386 |
| rain | RAIN high | +0.003 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.424 |
| calendar | hour_sin high | +3.094 |

**beijing_change_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.030 |
| pressure | PRES__z24 high | -0.170 |
| wind | wind_v__lag1 high AND WSPM__lag1 NOT high | +0.427 |
| rain | RAIN high | +0.005 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.350 |
| calendar | hour_sin high | +3.230 |

**beijing_change_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.891 |
| pressure | PRES__z24 high | -0.235 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.375 |
| rain | RAIN high | +0.002 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.419 |
| calendar | hour_sin high | +3.115 |

**beijing_change_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.249 |
| pressure | PRES__z24 high | -0.175 |
| wind | wind_u high AND WSPM__lag1 NOT high | +0.430 |
| rain | RAIN high | +0.018 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.446 |
| calendar | hour_sin high | +3.287 |

**beijing_change_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.114 |
| pressure | PRES__z24 high | -0.212 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.331 |
| rain | RAIN high | +0.012 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.419 |
| calendar | hour_sin high | +3.010 |

**beijing_frost_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high | +3.661 |
| pressure | PRES high | +0.465 |
| wind | wind_u__std24 high AND wind_u NOT high | +0.478 |
| rain | RAIN__std24 NOT high | +1.639 |
| air_quality | O3__std24 NOT high | -0.715 |
| calendar | season_cos high | +2.696 |

**beijing_frost_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high | +3.638 |
| pressure | PRES high | +0.457 |
| wind | wind_u__std24 high AND wind_u NOT high | +0.502 |
| rain | RAIN__std24 NOT high | +1.774 |
| air_quality | O3__std24 NOT high | -0.395 |
| calendar | season_cos high | +2.490 |

**beijing_frost_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.131 |
| pressure | PRES high | +0.229 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.353 |
| rain | RAIN__std24 NOT high | -0.412 |
| air_quality | O3__std24 NOT high | +0.463 |
| calendar | season_cos high | +2.702 |

**beijing_frost_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.770 |
| pressure | PRES high | +0.118 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.096 |
| rain | RAIN__std24 NOT high | -0.633 |
| air_quality | O3__std24 NOT high | +0.229 |
| calendar | season_cos high | +2.784 |

**beijing_frost_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.181 |
| pressure | PRES high | +0.500 |
| wind | wind_u__std24 high AND wind_v high | -0.030 |
| rain | RAIN__std24 NOT high | -0.616 |
| air_quality | O3__std24 NOT high | +0.281 |
| calendar | season_cos high | +2.458 |

**beijing_frost_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.153 |
| pressure | PRES high | -0.046 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.085 |
| rain | RAIN__std24 NOT high | -0.891 |
| air_quality | CO__std24 high AND PM25__std24 NOT high AND O3__std24 NOT high | +0.014 |
| calendar | season_cos high | +2.913 |

**beijing_frost_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.153 |
| pressure | PRES high | +0.243 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.360 |
| rain | RAIN__std24 NOT high | -0.429 |
| air_quality | O3__std24 NOT high | +0.491 |
| calendar | season_cos high | +2.664 |

**beijing_frost_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.822 |
| pressure | PRES high | -0.181 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.301 |
| rain | RAIN__std24 NOT high | -0.544 |
| air_quality | O3__std24 NOT high | +0.711 |
| calendar | season_cos high | +2.539 |

**beijing_frost_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.103 |
| pressure | PRES high | +0.228 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.366 |
| rain | RAIN__std24 NOT high | -0.483 |
| air_quality | O3__std24 NOT high | +0.299 |
| calendar | season_cos high | +2.756 |

**beijing_frost_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.446 |
| pressure | PRES high | +0.178 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.007 |
| rain | RAIN__std24 NOT high | -0.553 |
| air_quality | O3__std24 NOT high | +0.328 |
| calendar | season_cos high | +2.821 |

**beijing_frost_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.423 |
| pressure | PRES high | +0.236 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.197 |
| rain | RAIN__std24 NOT high | -0.561 |
| air_quality | O3__std24 NOT high | +0.009 |
| calendar | season_cos high | +3.184 |

## Formulas of `L2_refit` (final split)

**beijing_change_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.892 |
| pressure | PRES__z24 high | -0.122 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.206 |
| rain | RAIN high | +0.092 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.438 |
| calendar | hour_sin high | +3.309 |

**beijing_change_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.899 |
| pressure | PRES__z24 high | -0.126 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.199 |
| rain | RAIN high | +0.092 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.359 |
| calendar | hour_sin high | +3.356 |

**beijing_change_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.886 |
| pressure | PRES__z24 high | -0.179 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.304 |
| rain | RAIN high | -0.006 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.356 |
| calendar | hour_sin high | +3.176 |

**beijing_change_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.139 |
| pressure | PRES__z24 high | -0.179 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.263 |
| rain | RAIN high | +0.012 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.454 |
| calendar | hour_sin high | +3.131 |

**beijing_change_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.113 |
| pressure | PRES__z24 high | -0.195 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.244 |
| rain | RAIN high | +0.025 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.341 |
| calendar | hour_sin high | +3.209 |

**beijing_change_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.311 |
| pressure | PRES__z24 high | -0.164 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.270 |
| rain | RAIN high | +0.033 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.426 |
| calendar | hour_sin high | +3.683 |

**beijing_change_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.896 |
| pressure | PRES__z24 high | -0.175 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.306 |
| rain | RAIN high | -0.002 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.442 |
| calendar | hour_sin high | +3.108 |

**beijing_change_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.998 |
| pressure | PRES__z24 high | -0.109 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.349 |
| rain | RAIN high | -0.002 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.366 |
| calendar | hour_sin high | +3.265 |

**beijing_change_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.880 |
| pressure | PRES__z24 high | -0.176 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.296 |
| rain | RAIN high | -0.003 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.442 |
| calendar | hour_sin high | +3.128 |

**beijing_change_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.301 |
| pressure | PRES__z24 high | -0.161 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.260 |
| rain | RAIN high | +0.016 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.518 |
| calendar | hour_sin high | +3.289 |

**beijing_change_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.114 |
| pressure | PRES__z24 high | -0.212 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.331 |
| rain | RAIN high | +0.012 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.419 |
| calendar | hour_sin high | +3.010 |

**beijing_frost_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.174 |
| pressure | PRES high | +0.248 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.336 |
| rain | RAIN__std24 NOT high | -0.348 |
| air_quality | O3__std24 NOT high | +0.236 |
| calendar | season_cos high | +2.479 |

**beijing_frost_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.130 |
| pressure | PRES high | +0.249 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.336 |
| rain | RAIN__std24 NOT high | -0.434 |
| air_quality | O3__std24 NOT high | +0.188 |
| calendar | season_cos high | +2.530 |

**beijing_frost_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.131 |
| pressure | PRES high | +0.229 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.353 |
| rain | RAIN__std24 NOT high | -0.412 |
| air_quality | O3__std24 NOT high | +0.463 |
| calendar | season_cos high | +2.702 |

**beijing_frost_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.770 |
| pressure | PRES high | +0.118 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.096 |
| rain | RAIN__std24 NOT high | -0.633 |
| air_quality | O3__std24 NOT high | +0.229 |
| calendar | season_cos high | +2.784 |

**beijing_frost_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.152 |
| pressure | PRES high | +0.523 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.047 |
| rain | RAIN__std24 NOT high | -0.619 |
| air_quality | O3__std24 NOT high | +0.277 |
| calendar | season_cos high | +2.489 |

**beijing_frost_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.334 |
| pressure | PRES high | -0.125 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.106 |
| rain | RAIN__std24 NOT high | -0.908 |
| air_quality | O3__std24 NOT high | +0.541 |
| calendar | season_cos high | +2.740 |

**beijing_frost_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.153 |
| pressure | PRES high | +0.243 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.360 |
| rain | RAIN__std24 NOT high | -0.429 |
| air_quality | O3__std24 NOT high | +0.491 |
| calendar | season_cos high | +2.664 |

**beijing_frost_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.822 |
| pressure | PRES high | -0.181 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.301 |
| rain | RAIN__std24 NOT high | -0.544 |
| air_quality | O3__std24 NOT high | +0.711 |
| calendar | season_cos high | +2.539 |

**beijing_frost_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.103 |
| pressure | PRES high | +0.228 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.366 |
| rain | RAIN__std24 NOT high | -0.483 |
| air_quality | O3__std24 NOT high | +0.299 |
| calendar | season_cos high | +2.756 |

**beijing_frost_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.446 |
| pressure | PRES high | +0.178 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.007 |
| rain | RAIN__std24 NOT high | -0.553 |
| air_quality | O3__std24 NOT high | +0.328 |
| calendar | season_cos high | +2.821 |

**beijing_frost_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.423 |
| pressure | PRES high | +0.236 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.197 |
| rain | RAIN__std24 NOT high | -0.561 |
| air_quality | O3__std24 NOT high | +0.009 |
| calendar | season_cos high | +3.184 |
