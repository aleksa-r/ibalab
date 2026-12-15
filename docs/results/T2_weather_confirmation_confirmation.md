# T2_weather_confirmation (confirmation)

Study 2: do the statements transfer? the statements of the Aotizhongxin station on the other 11 Beijing stations (same variables, both tasks). L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model.

## beijing_change_Changping — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6528 |  | 1 | 9.0 | 6 |
| L1_frozen | 2.8064 |  | 1 | 9.0 | 2 |
| L2_refit | 2.6610 |  | 1 | 9.0 | 2 |
| L3_tuned | 2.6074 |  | 1 | 8.0 | 6 |
| default_iba | 2.7039 |  | 1 | 9.0 | 2 |
| raw_linear | 2.3142 |  | 1 |  | 2 |

## beijing_change_Dingling — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6616 |  | 1 | 9.0 | 6 |
| L1_frozen | 2.7753 |  | 1 | 9.0 | 2 |
| L2_refit | 2.6713 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.6219 |  | 1 | 8.0 | 4 |
| default_iba | 2.6839 |  | 1 | 10.0 | 1 |
| raw_linear | 2.3493 |  | 1 |  | 0 |

## beijing_change_Dongsi — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6352 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.7068 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6385 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5689 |  | 1 | 8.0 | 4 |
| default_iba | 2.6883 |  | 1 | 9.0 | 1 |
| raw_linear | 2.3270 |  | 1 |  | 0 |

## beijing_change_Guanyuan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6959 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.6927 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6959 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.6179 |  | 1 | 8.0 | 4 |
| default_iba | 2.7085 |  | 1 | 9.0 | 1 |
| raw_linear | 2.4287 |  | 1 |  | 0 |

## beijing_change_Gucheng — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.8084 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.8519 |  | 1 | 9.0 | 0 |
| L2_refit | 2.7969 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.7547 |  | 1 | 8.0 | 4 |
| default_iba | 2.8289 |  | 1 | 9.0 | 1 |
| raw_linear | 2.5027 |  | 1 |  | 0 |

## beijing_change_Huairou — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 3.0369 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.9810 |  | 1 | 9.0 | 0 |
| L2_refit | 3.0266 |  | 1 | 9.0 | 0 |
| L3_tuned | 3.0369 |  | 1 | 9.0 | 3 |
| default_iba | 3.1476 |  | 1 | 9.0 | 1 |
| raw_linear | 2.6108 |  | 1 |  | 0 |

## beijing_change_Nongzhanguan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6215 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.6920 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6235 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5709 |  | 1 | 9.0 | 4 |
| default_iba | 2.6777 |  | 1 | 9.0 | 1 |
| raw_linear | 2.3367 |  | 1 |  | 0 |

## beijing_change_Shunyi — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6331 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.6390 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6310 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5707 |  | 1 | 9.0 | 4 |
| default_iba | 2.6813 |  | 1 | 9.0 | 1 |
| raw_linear | 2.2904 |  | 1 |  | 0 |

## beijing_change_Tiantan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6326 |  | 1 | 10.0 | 4 |
| L1_frozen | 2.7853 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6371 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5862 |  | 1 | 9.0 | 4 |
| default_iba | 2.6858 |  | 1 | 9.0 | 1 |
| raw_linear | 2.3314 |  | 1 |  | 0 |

## beijing_change_Wanliu — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 3.0034 |  | 1 | 9.0 | 4 |
| L1_frozen | 3.0142 |  | 1 | 9.0 | 0 |
| L2_refit | 3.0112 |  | 1 | 9.0 | 0 |
| L3_tuned | 3.0034 |  | 1 | 9.0 | 4 |
| default_iba | 3.1135 |  | 1 | 9.0 | 1 |
| raw_linear | 2.6338 |  | 1 |  | 0 |

## beijing_change_Wanshouxigong — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 2.6418 |  | 1 | 9.0 | 4 |
| L1_frozen | 2.7091 |  | 1 | 9.0 | 0 |
| L2_refit | 2.6418 |  | 1 | 9.0 | 0 |
| L3_tuned | 2.5742 |  | 1 | 8.0 | 4 |
| default_iba | 2.6986 |  | 1 | 9.0 | 1 |
| raw_linear | 2.4010 |  | 1 |  | 0 |

## beijing_frost_Changping — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1676 |  | 1 | 7.0 | 3 |
| L1_frozen | 0.1269 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1357 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1676 |  | 1 | 7.0 | 3 |
| default_iba | 0.1730 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1330 |  | 1 |  | 0 |

## beijing_frost_Dingling — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1715 |  | 1 | 7.0 | 3 |
| L1_frozen | 0.1270 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1361 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1715 |  | 1 | 7.0 | 2 |
| default_iba | 0.1732 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1335 |  | 1 |  | 0 |

## beijing_frost_Dongsi — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1174 |  | 1 | 8.0 | 2 |
| L1_frozen | 0.1262 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1174 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1278 |  | 1 | 7.0 | 0 |
| default_iba | 0.1288 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1338 |  | 1 |  | 0 |

## beijing_frost_Guanyuan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1255 |  | 1 | 8.0 | 3 |
| L1_frozen | 0.1252 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1255 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1223 |  | 1 | 8.0 | 0 |
| default_iba | 0.1276 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1221 |  | 1 |  | 0 |

## beijing_frost_Gucheng — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1202 |  | 1 | 8.0 | 3 |
| L1_frozen | 0.1127 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1194 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1202 |  | 1 | 8.0 | 2 |
| default_iba | 0.1213 |  | 1 | 9.0 | 0 |
| raw_linear | 0.1221 |  | 1 |  | 0 |

## beijing_frost_Huairou — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0788 |  | 1 | 10.0 | 2 |
| L1_frozen | 0.1710 |  | 1 | 8.0 | 0 |
| L2_refit | 0.0796 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.0794 |  | 1 | 9.0 | 2 |
| default_iba | 0.0791 |  | 1 | 8.0 | 0 |
| raw_linear | 0.0745 |  | 1 |  | 0 |

## beijing_frost_Nongzhanguan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1259 |  | 1 | 8.0 | 3 |
| L1_frozen | 0.1283 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1259 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1251 |  | 1 | 8.0 | 0 |
| default_iba | 0.1295 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1219 |  | 1 |  | 0 |

## beijing_frost_Shunyi — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1155 |  | 1 | 8.0 | 3 |
| L1_frozen | 0.1109 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1155 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1137 |  | 1 | 8.0 | 0 |
| default_iba | 0.1094 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1021 |  | 1 |  | 0 |

## beijing_frost_Tiantan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1268 |  | 1 | 8.0 | 2 |
| L1_frozen | 0.1283 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1268 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1246 |  | 1 | 8.0 | 0 |
| default_iba | 0.1294 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1254 |  | 1 |  | 0 |

## beijing_frost_Wanliu — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1169 |  | 1 | 8.0 | 2 |
| L1_frozen | 0.1076 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1169 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1168 |  | 1 | 8.0 | 0 |
| default_iba | 0.1163 |  | 1 | 8.0 | 0 |
| raw_linear | 0.1177 |  | 1 |  | 0 |

## beijing_frost_Wanshouxigong — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1253 |  | 1 | 8.0 | 2 |
| L1_frozen | 0.1286 |  | 1 | 8.0 | 0 |
| L2_refit | 0.1253 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.1256 |  | 1 | 9.0 | 0 |
| default_iba | 0.1300 |  | 1 | 9.0 | 0 |
| raw_linear | 0.1210 |  | 1 |  | 0 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| beijing_change_Changping | L1_frozen | 5256 | +0.83857 | +11.92 | [+0.56633, +1.08309] | 0.000 | – |
| beijing_change_Changping | L2_refit | 5256 | +0.04322 | +0.61 | [+0.00462, +0.08565] | 0.037 | – |
| beijing_change_Changping | L3_tuned | 5256 | -0.23912 | -3.40 | [-0.39328, -0.08866] | 0.004 | – |
| beijing_change_Changping | default_iba | 5256 | +0.27383 | +3.89 | [+0.05131, +0.50355] | 0.022 | – |
| beijing_change_Changping | raw_linear | 5256 | -1.68221 | -23.90 | [-1.97606, -1.40321] | 0.000 | – |
| beijing_change_Dingling | L1_frozen | 5256 | +0.61832 | +8.73 | [+0.36864, +0.84627] | 0.000 | – |
| beijing_change_Dingling | L2_refit | 5256 | +0.05175 | +0.73 | [+0.01091, +0.09708] | 0.018 | – |
| beijing_change_Dingling | L3_tuned | 5256 | -0.20962 | -2.96 | [-0.36672, -0.05800] | 0.010 | – |
| beijing_change_Dingling | default_iba | 5256 | +0.11940 | +1.69 | [-0.10386, +0.34977] | 0.317 | – |
| beijing_change_Dingling | raw_linear | 5256 | -1.56479 | -22.09 | [-1.84306, -1.31008] | 0.000 | – |
| beijing_change_Dongsi | L1_frozen | 5256 | +0.38267 | +5.51 | [+0.25690, +0.50559] | 0.000 | – |
| beijing_change_Dongsi | L2_refit | 5256 | +0.01741 | +0.25 | [-0.04078, +0.07611] | 0.562 | – |
| beijing_change_Dongsi | L3_tuned | 5256 | -0.34491 | -4.97 | [-0.50901, -0.17522] | 0.000 | – |
| beijing_change_Dongsi | default_iba | 5256 | +0.28254 | +4.07 | [+0.05848, +0.53167] | 0.026 | – |
| beijing_change_Dongsi | raw_linear | 5256 | -1.52907 | -22.02 | [-1.84309, -1.22221] | 0.000 | – |
| beijing_change_Guanyuan | L1_frozen | 5256 | -0.01716 | -0.24 | [-0.07422, +0.03515] | 0.525 | – |
| beijing_change_Guanyuan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_change_Guanyuan | L3_tuned | 5256 | -0.41419 | -5.70 | [-0.60112, -0.22172] | 0.000 | – |
| beijing_change_Guanyuan | default_iba | 5256 | +0.06811 | +0.94 | [-0.21916, +0.35684] | 0.652 | – |
| beijing_change_Guanyuan | raw_linear | 5256 | -1.36933 | -18.84 | [-1.78362, -0.97763] | 0.000 | – |
| beijing_change_Gucheng | L1_frozen | 5256 | +0.24632 | +3.12 | [+0.06269, +0.41819] | 0.007 | – |
| beijing_change_Gucheng | L2_refit | 5256 | -0.06454 | -0.82 | [-0.15096, +0.02451] | 0.147 | – |
| beijing_change_Gucheng | L3_tuned | 5256 | -0.29854 | -3.79 | [-0.48741, -0.10275] | 0.004 | – |
| beijing_change_Gucheng | default_iba | 5256 | +0.11552 | +1.46 | [-0.13845, +0.39051] | 0.389 | – |
| beijing_change_Gucheng | raw_linear | 5256 | -1.62383 | -20.59 | [-1.95030, -1.30923] | 0.000 | – |
| beijing_change_Huairou | L1_frozen | 5256 | -0.33679 | -3.65 | [-0.60505, -0.07232] | 0.012 | – |
| beijing_change_Huairou | L2_refit | 5256 | -0.06236 | -0.68 | [-0.13985, +0.01543] | 0.111 | – |
| beijing_change_Huairou | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_change_Huairou | default_iba | 5256 | +0.68423 | +7.42 | [+0.38556, +0.98795] | 0.000 | – |
| beijing_change_Huairou | raw_linear | 5256 | -2.40677 | -26.10 | [-2.76364, -2.05210] | 0.000 | – |
| beijing_change_Nongzhanguan | L1_frozen | 5256 | +0.37488 | +5.46 | [+0.24529, +0.50603] | 0.000 | – |
| beijing_change_Nongzhanguan | L2_refit | 5256 | +0.01074 | +0.16 | [-0.04766, +0.06897] | 0.720 | – |
| beijing_change_Nongzhanguan | L3_tuned | 5256 | -0.26283 | -3.82 | [-0.43932, -0.08217] | 0.005 | – |
| beijing_change_Nongzhanguan | default_iba | 5256 | +0.29803 | +4.34 | [+0.05610, +0.56051] | 0.021 | – |
| beijing_change_Nongzhanguan | raw_linear | 5256 | -1.41179 | -20.54 | [-1.74506, -1.08496] | 0.000 | – |
| beijing_change_Shunyi | L1_frozen | 5256 | +0.03109 | +0.45 | [-0.08923, +0.14018] | 0.595 | – |
| beijing_change_Shunyi | L2_refit | 5256 | -0.01123 | -0.16 | [-0.08495, +0.06494] | 0.768 | – |
| beijing_change_Shunyi | L3_tuned | 5256 | -0.32499 | -4.69 | [-0.51288, -0.12383] | 0.001 | – |
| beijing_change_Shunyi | default_iba | 5256 | +0.25574 | +3.69 | [+0.02289, +0.50094] | 0.039 | – |
| beijing_change_Shunyi | raw_linear | 5256 | -1.68726 | -24.34 | [-1.97037, -1.39922] | 0.000 | – |
| beijing_change_Tiantan | L1_frozen | 5256 | +0.82715 | +11.93 | [+0.57884, +1.05799] | 0.000 | – |
| beijing_change_Tiantan | L2_refit | 5256 | +0.02371 | +0.34 | [-0.03922, +0.08387] | 0.447 | – |
| beijing_change_Tiantan | L3_tuned | 5256 | -0.24212 | -3.49 | [-0.41169, -0.06709] | 0.007 | – |
| beijing_change_Tiantan | default_iba | 5256 | +0.28274 | +4.08 | [+0.05753, +0.53196] | 0.024 | – |
| beijing_change_Tiantan | raw_linear | 5256 | -1.49511 | -21.57 | [-1.81811, -1.16924] | 0.000 | – |
| beijing_change_Wanliu | L1_frozen | 5256 | +0.06477 | +0.72 | [-0.18385, +0.28883] | 0.592 | – |
| beijing_change_Wanliu | L2_refit | 5256 | +0.04700 | +0.52 | [-0.03583, +0.12547] | 0.259 | – |
| beijing_change_Wanliu | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_change_Wanliu | default_iba | 5256 | +0.67345 | +7.47 | [+0.34851, +1.00198] | 0.000 | – |
| beijing_change_Wanliu | raw_linear | 5256 | -2.08338 | -23.10 | [-2.48837, -1.70805] | 0.000 | – |
| beijing_change_Wanshouxigong | L1_frozen | 5256 | +0.36013 | +5.16 | [+0.22956, +0.48018] | 0.000 | – |
| beijing_change_Wanshouxigong | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_change_Wanshouxigong | L3_tuned | 5256 | -0.35230 | -5.05 | [-0.54534, -0.15937] | 0.000 | – |
| beijing_change_Wanshouxigong | default_iba | 5256 | +0.30337 | +4.35 | [+0.01551, +0.58531] | 0.040 | – |
| beijing_change_Wanshouxigong | raw_linear | 5256 | -1.21404 | -17.40 | [-1.58651, -0.87115] | 0.000 | – |
| beijing_frost_Changping | L1_frozen | 5256 | -0.04073 | -24.30 | [-0.06239, -0.01843] | 0.000 | – |
| beijing_frost_Changping | L2_refit | 5256 | -0.03195 | -19.06 | [-0.04883, -0.01455] | 0.000 | – |
| beijing_frost_Changping | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Changping | default_iba | 5256 | +0.00540 | +3.22 | [-0.00100, +0.01224] | 0.112 | – |
| beijing_frost_Changping | raw_linear | 5256 | -0.03463 | -20.66 | [-0.06129, -0.00743] | 0.013 | – |
| beijing_frost_Dingling | L1_frozen | 5256 | -0.04450 | -25.94 | [-0.06657, -0.02245] | 0.000 | – |
| beijing_frost_Dingling | L2_refit | 5256 | -0.03540 | -20.64 | [-0.05358, -0.01693] | 0.000 | – |
| beijing_frost_Dingling | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Dingling | default_iba | 5256 | +0.00168 | +0.98 | [-0.00675, +0.01022] | 0.702 | – |
| beijing_frost_Dingling | raw_linear | 5256 | -0.03803 | -22.17 | [-0.06841, -0.00887] | 0.013 | – |
| beijing_frost_Dongsi | L1_frozen | 5256 | +0.00880 | +7.49 | [-0.00630, +0.02685] | 0.323 | – |
| beijing_frost_Dongsi | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Dongsi | L3_tuned | 5256 | +0.01048 | +8.93 | [-0.00534, +0.03526] | 0.336 | – |
| beijing_frost_Dongsi | default_iba | 5256 | +0.01140 | +9.72 | [-0.00279, +0.03138] | 0.215 | – |
| beijing_frost_Dongsi | raw_linear | 5256 | +0.01643 | +14.00 | [-0.00946, +0.05208] | 0.315 | – |
| beijing_frost_Guanyuan | L1_frozen | 5256 | -0.00035 | -0.28 | [-0.00055, -0.00016] | 0.001 | – |
| beijing_frost_Guanyuan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Guanyuan | L3_tuned | 5256 | -0.00320 | -2.55 | [-0.00622, -0.00049] | 0.030 | – |
| beijing_frost_Guanyuan | default_iba | 5256 | +0.00210 | +1.67 | [-0.00391, +0.00932] | 0.550 | – |
| beijing_frost_Guanyuan | raw_linear | 5256 | -0.00340 | -2.71 | [-0.01275, +0.00535] | 0.462 | – |
| beijing_frost_Gucheng | L1_frozen | 5256 | -0.00748 | -6.23 | [-0.02230, +0.00658] | 0.323 | – |
| beijing_frost_Gucheng | L2_refit | 5256 | -0.00072 | -0.60 | [-0.00230, +0.00086] | 0.383 | – |
| beijing_frost_Gucheng | L3_tuned | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Gucheng | default_iba | 5256 | +0.00115 | +0.96 | [-0.00323, +0.00637] | 0.626 | – |
| beijing_frost_Gucheng | raw_linear | 5256 | +0.00197 | +1.64 | [-0.01036, +0.01688] | 0.780 | – |
| beijing_frost_Huairou | L1_frozen | 5256 | +0.09221 | +117.04 | [+0.06728, +0.12002] | 0.000 | – |
| beijing_frost_Huairou | L2_refit | 5256 | +0.00085 | +1.08 | [-0.00407, +0.00511] | 0.718 | – |
| beijing_frost_Huairou | L3_tuned | 5256 | +0.00063 | +0.80 | [+0.00004, +0.00132] | 0.066 | – |
| beijing_frost_Huairou | default_iba | 5256 | +0.00032 | +0.41 | [-0.00308, +0.00400] | 0.859 | – |
| beijing_frost_Huairou | raw_linear | 5256 | -0.00430 | -5.46 | [-0.00906, +0.00110] | 0.100 | – |
| beijing_frost_Nongzhanguan | L1_frozen | 5256 | +0.00240 | +1.91 | [-0.00570, +0.01150] | 0.584 | – |
| beijing_frost_Nongzhanguan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Nongzhanguan | L3_tuned | 5256 | -0.00076 | -0.61 | [-0.00632, +0.00475] | 0.786 | – |
| beijing_frost_Nongzhanguan | default_iba | 5256 | +0.00368 | +2.93 | [-0.00359, +0.01106] | 0.331 | – |
| beijing_frost_Nongzhanguan | raw_linear | 5256 | -0.00392 | -3.11 | [-0.01492, +0.00659] | 0.476 | – |
| beijing_frost_Shunyi | L1_frozen | 5256 | -0.00461 | -3.99 | [-0.01032, +0.00152] | 0.143 | – |
| beijing_frost_Shunyi | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Shunyi | L3_tuned | 5256 | -0.00187 | -1.62 | [-0.00825, +0.00433] | 0.583 | – |
| beijing_frost_Shunyi | default_iba | 5256 | -0.00612 | -5.30 | [-0.01248, +0.00028] | 0.069 | – |
| beijing_frost_Shunyi | raw_linear | 5256 | -0.01343 | -11.62 | [-0.02793, +0.00101] | 0.085 | – |
| beijing_frost_Tiantan | L1_frozen | 5256 | +0.00153 | +1.21 | [-0.00849, +0.01234] | 0.779 | – |
| beijing_frost_Tiantan | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Tiantan | L3_tuned | 5256 | -0.00220 | -1.73 | [-0.00752, +0.00281] | 0.412 | – |
| beijing_frost_Tiantan | default_iba | 5256 | +0.00260 | +2.05 | [-0.00479, +0.01005] | 0.509 | – |
| beijing_frost_Tiantan | raw_linear | 5256 | -0.00136 | -1.07 | [-0.01468, +0.01199] | 0.841 | – |
| beijing_frost_Wanliu | L1_frozen | 5256 | -0.00932 | -7.98 | [-0.01454, -0.00499] | 0.000 | – |
| beijing_frost_Wanliu | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Wanliu | L3_tuned | 5256 | -0.00006 | -0.05 | [-0.00360, +0.00391] | 0.974 | – |
| beijing_frost_Wanliu | default_iba | 5256 | -0.00060 | -0.52 | [-0.00490, +0.00358] | 0.781 | – |
| beijing_frost_Wanliu | raw_linear | 5256 | +0.00081 | +0.69 | [-0.00622, +0.00833] | 0.831 | – |
| beijing_frost_Wanshouxigong | L1_frozen | 5256 | +0.00330 | +2.63 | [-0.00122, +0.00939] | 0.224 | – |
| beijing_frost_Wanshouxigong | L2_refit | 5256 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| beijing_frost_Wanshouxigong | L3_tuned | 5256 | +0.00022 | +0.18 | [-0.00241, +0.00276] | 0.867 | – |
| beijing_frost_Wanshouxigong | default_iba | 5256 | +0.00463 | +3.69 | [-0.00214, +0.01301] | 0.247 | – |
| beijing_frost_Wanshouxigong | raw_linear | 5256 | -0.00432 | -3.45 | [-0.01244, +0.00393] | 0.294 | – |

## Formulas of `L0_recipe` (final split)

**beijing_change_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.904 |
| pressure | PRES__z24 high | -0.154 |
| wind | wind_v__lag1 high AND WSPM__lag1 NOT high | +0.316 |
| rain | RAIN high | +0.092 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.380 |
| calendar | hour_sin high | +3.316 |

**beijing_change_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.911 |
| pressure | PRES__z24 high | -0.158 |
| wind | wind_v__lag1 high AND WSPM__lag1 NOT high | +0.323 |
| rain | RAIN high | +0.091 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.297 |
| calendar | hour_sin high | +3.359 |

**beijing_change_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.929 |
| pressure | PRES__z24 high | -0.254 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.389 |
| rain | RAIN high | -0.001 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.349 |
| calendar | hour_sin high | +3.185 |

**beijing_change_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.201 |
| pressure | PRES__z24 high | -0.192 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.251 |
| rain | RAIN high | +0.016 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.470 |
| calendar | hour_sin high | +3.160 |

**beijing_change_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.020 |
| pressure | PRES__z24 high | -0.175 |
| wind | WSPM__diff1 high AND WSPM__z24 NOT high | +0.377 |
| rain | RAIN high | +0.047 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.234 |
| calendar | hour_sin high | +3.311 |

**beijing_change_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.361 |
| pressure | PRES__z24 high | -0.151 |
| wind | WSPM NOT high AND WSPM__z24 NOT high | +0.278 |
| rain | RAIN high | +0.044 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.361 |
| calendar | hour_sin high | +3.727 |

**beijing_change_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.945 |
| pressure | PRES__z24 high | -0.249 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.385 |
| rain | RAIN high | +0.004 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.426 |
| calendar | hour_sin high | +3.120 |

**beijing_change_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.076 |
| pressure | PRES__z24 high | -0.180 |
| wind | wind_v__lag1 high AND WSPM__lag1 NOT high | +0.428 |
| rain | RAIN high | +0.009 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.352 |
| calendar | hour_sin high | +3.267 |

**beijing_change_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.886 |
| pressure | PRES__z24 high | -0.239 |
| wind | wind_v high AND WSPM__lag1 NOT high | +0.319 |
| rain | RAIN high | +0.009 |
| air_quality | O3__diff1 high AND O3 NOT high AND O3__z24 NOT high | +0.528 |
| calendar | hour_sin high | +3.121 |

**beijing_change_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.276 |
| pressure | PRES__z24 high | -0.192 |
| wind | wind_u high AND WSPM__lag1 NOT high | +0.435 |
| rain | RAIN high | +0.015 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.431 |
| calendar | hour_sin high | +3.341 |

**beijing_change_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.163 |
| pressure | PRES__z24 high | -0.225 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.334 |
| rain | RAIN high | +0.018 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.435 |
| calendar | hour_sin high | +3.024 |

**beijing_frost_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high | +3.556 |
| pressure | PRES high | +0.388 |
| wind | wind_u__z24 high AND wind_u NOT high | +0.111 |
| rain | RAIN__std24 NOT high | +1.926 |
| air_quality | O3__std24 NOT high | -0.791 |
| calendar | season_cos high | +2.671 |

**beijing_frost_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high | +3.517 |
| pressure | PRES high | +0.366 |
| wind | wind_u__z24 high AND wind_u NOT high | +0.129 |
| rain | RAIN__std24 NOT high | +2.074 |
| air_quality | O3__std24 NOT high | -0.486 |
| calendar | season_cos high | +2.462 |

**beijing_frost_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.217 |
| pressure | PRES high | +0.052 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.356 |
| rain | RAIN__std24 NOT high | -0.534 |
| air_quality | O3__std24 NOT high | +0.601 |
| calendar | season_cos high | +2.638 |

**beijing_frost_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.780 |
| pressure | PRES high | -0.025 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.077 |
| rain | RAIN__std24 NOT high | -0.635 |
| air_quality | O3__std24 NOT high | +0.342 |
| calendar | season_cos high | +2.784 |

**beijing_frost_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.086 |
| pressure | PRES high | +0.339 |
| wind | wind_u__std24 high AND WSPM__std24 NOT high | +0.120 |
| rain | RAIN__std24 NOT high | -0.612 |
| air_quality | O3__std24 NOT high | +0.392 |
| calendar | season_cos high | +2.530 |

**beijing_frost_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.093 |
| pressure | PRES high | -0.100 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.080 |
| rain | RAIN NOT high | -0.216 |
| air_quality | CO__std24 high AND PM25__std24 NOT high AND O3__std24 NOT high | +0.094 |
| calendar | season_cos high | +2.697 |

**beijing_frost_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.236 |
| pressure | PRES high | +0.059 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.356 |
| rain | RAIN__std24 NOT high | -0.515 |
| air_quality | O3__std24 NOT high | +0.575 |
| calendar | season_cos high | +2.628 |

**beijing_frost_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.849 |
| pressure | PRES high | -0.244 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.298 |
| rain | RAIN__std24 NOT high | -0.582 |
| air_quality | O3__std24 NOT high | +0.775 |
| calendar | season_cos high | +2.436 |

**beijing_frost_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.233 |
| pressure | PRES high | +0.028 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.363 |
| rain | RAIN__std24 NOT high | -0.524 |
| air_quality | O3__std24 NOT high | +0.458 |
| calendar | season_cos high | +2.651 |

**beijing_frost_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.619 |
| pressure | PRES high | +0.057 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.006 |
| rain | RAIN__std24 NOT high | -0.509 |
| air_quality | O3__std24 NOT high | +0.489 |
| calendar | season_cos high | +2.714 |

**beijing_frost_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.414 |
| pressure | PRES high | +0.077 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.149 |
| rain | RAIN__std24 NOT high | -0.681 |
| air_quality | O3__std24 NOT high | +0.089 |
| calendar | season_cos high | +3.160 |

## Formulas of `L2_refit` (final split)

**beijing_change_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.931 |
| pressure | PRES__z24 high | -0.132 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.199 |
| rain | RAIN high | +0.088 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.419 |
| calendar | hour_sin high | +3.341 |

**beijing_change_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.939 |
| pressure | PRES__z24 high | -0.135 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.194 |
| rain | RAIN high | +0.087 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.337 |
| calendar | hour_sin high | +3.387 |

**beijing_change_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.917 |
| pressure | PRES__z24 high | -0.191 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.299 |
| rain | RAIN high | -0.005 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.367 |
| calendar | hour_sin high | +3.205 |

**beijing_change_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.201 |
| pressure | PRES__z24 high | -0.192 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.251 |
| rain | RAIN high | +0.016 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.470 |
| calendar | hour_sin high | +3.160 |

**beijing_change_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.138 |
| pressure | PRES__z24 high | -0.206 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.226 |
| rain | RAIN high | +0.025 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.340 |
| calendar | hour_sin high | +3.246 |

**beijing_change_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.377 |
| pressure | PRES__z24 high | -0.177 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.261 |
| rain | RAIN high | +0.030 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.392 |
| calendar | hour_sin high | +3.736 |

**beijing_change_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.935 |
| pressure | PRES__z24 high | -0.187 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.301 |
| rain | RAIN high | +0.001 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.445 |
| calendar | hour_sin high | +3.137 |

**beijing_change_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.044 |
| pressure | PRES__z24 high | -0.119 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.340 |
| rain | RAIN high | +0.003 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.369 |
| calendar | hour_sin high | +3.307 |

**beijing_change_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +0.914 |
| pressure | PRES__z24 high | -0.188 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.290 |
| rain | RAIN high | -0.001 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.456 |
| calendar | hour_sin high | +3.154 |

**beijing_change_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.328 |
| pressure | PRES__z24 high | -0.177 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.261 |
| rain | RAIN high | +0.011 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.507 |
| calendar | hour_sin high | +3.344 |

**beijing_change_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.163 |
| pressure | PRES__z24 high | -0.225 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.334 |
| rain | RAIN high | +0.018 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.435 |
| calendar | hour_sin high | +3.024 |

**beijing_frost_Changping**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.197 |
| pressure | PRES high | +0.090 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.358 |
| rain | RAIN__std24 NOT high | -0.410 |
| air_quality | O3__std24 NOT high | +0.304 |
| calendar | season_cos high | +2.415 |

**beijing_frost_Dingling**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.174 |
| pressure | PRES high | +0.093 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.362 |
| rain | RAIN__std24 NOT high | -0.442 |
| air_quality | O3__std24 NOT high | +0.279 |
| calendar | season_cos high | +2.476 |

**beijing_frost_Dongsi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.217 |
| pressure | PRES high | +0.052 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.356 |
| rain | RAIN__std24 NOT high | -0.534 |
| air_quality | O3__std24 NOT high | +0.601 |
| calendar | season_cos high | +2.638 |

**beijing_frost_Guanyuan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.780 |
| pressure | PRES high | -0.025 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.077 |
| rain | RAIN__std24 NOT high | -0.635 |
| air_quality | O3__std24 NOT high | +0.342 |
| calendar | season_cos high | +2.784 |

**beijing_frost_Gucheng**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.239 |
| pressure | PRES high | +0.328 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.039 |
| rain | RAIN__std24 NOT high | -0.592 |
| air_quality | O3__std24 NOT high | +0.312 |
| calendar | season_cos high | +2.445 |

**beijing_frost_Huairou**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.340 |
| pressure | PRES high | -0.253 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.107 |
| rain | RAIN__std24 NOT high | -0.827 |
| air_quality | O3__std24 NOT high | +0.574 |
| calendar | season_cos high | +2.656 |

**beijing_frost_Nongzhanguan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.236 |
| pressure | PRES high | +0.059 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.356 |
| rain | RAIN__std24 NOT high | -0.515 |
| air_quality | O3__std24 NOT high | +0.575 |
| calendar | season_cos high | +2.628 |

**beijing_frost_Shunyi**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.849 |
| pressure | PRES high | -0.244 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.298 |
| rain | RAIN__std24 NOT high | -0.582 |
| air_quality | O3__std24 NOT high | +0.775 |
| calendar | season_cos high | +2.436 |

**beijing_frost_Tiantan**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +5.233 |
| pressure | PRES high | +0.028 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.363 |
| rain | RAIN__std24 NOT high | -0.524 |
| air_quality | O3__std24 NOT high | +0.458 |
| calendar | season_cos high | +2.651 |

**beijing_frost_Wanliu**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.619 |
| pressure | PRES high | +0.057 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.006 |
| rain | RAIN__std24 NOT high | -0.509 |
| air_quality | O3__std24 NOT high | +0.489 |
| calendar | season_cos high | +2.714 |

**beijing_frost_Wanshouxigong**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.414 |
| pressure | PRES high | +0.077 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.149 |
| rain | RAIN__std24 NOT high | -0.681 |
| air_quality | O3__std24 NOT high | +0.089 |
| calendar | season_cos high | +3.160 |
