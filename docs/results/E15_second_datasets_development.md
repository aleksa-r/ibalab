# E15_second_datasets (development)

Do the round-2 lessons carry over to datasets that played no part in choosing them? One recipe fixed in advance (min-max predicates, literal limit sqrt of the group size, transformations chosen per group; per-class formulas with 'about' predicates and the log link for multiclass; clustered groups for the server metrics), with and without the bee-colony search, against raw-variable models and established interpretable models.

## appliances_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4224 |  | 1 | 16.2 | 2 |
| raw_ebm | 0.7672 |  | 1 |  | 4156 |
| raw_lasso | 0.3890 |  | 1 |  | 0 |
| raw_lightgbm | 0.3982 |  | 1 |  | 2 |
| raw_linear | 0.3982 |  | 1 |  | 0 |
| raw_rulefit | 0.3724 |  | 1 |  | 66 |
| raw_symreg | 0.4161 |  | 1 |  | 33 |
| raw_tree | 0.3881 |  | 1 |  | 0 |
| raw_xgboost | 0.4107 |  | 1 |  | 1 |
| recipe | 0.3900 |  | 1 | 19.8 | 6 |
| recipe_abc | 0.3900 | 0.0026 | 3 | 11.2 | 10 |
| recipe_lgbm | 0.3985 |  | 1 | 19.8 | 7 |

## appliances_spike — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4245 |  | 1 | 16.2 | 0 |
| raw_ebm | 0.9733 |  | 1 |  | 2392 |
| raw_lasso | 0.4166 |  | 1 |  | 0 |
| raw_lightgbm | 0.3734 |  | 1 |  | 2 |
| raw_linear | 0.4250 |  | 1 |  | 0 |
| raw_rulefit | 0.5173 |  | 1 |  | 31 |
| raw_symreg | 0.4238 |  | 1 |  | 48 |
| raw_tree | 0.3831 |  | 1 |  | 0 |
| raw_xgboost | 0.3649 |  | 1 |  | 1 |
| recipe | 0.4036 |  | 1 | 17.5 | 6 |
| recipe_abc | 0.4003 | 0.0054 | 3 | 8.9 | 23 |
| recipe_lgbm | 0.3997 |  | 1 | 17.5 | 7 |

## beijing_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 3.1329 |  | 1 | 9.0 | 2 |
| raw_ebm | 2.8393 |  | 1 |  | 204 |
| raw_lasso | 3.0282 |  | 1 |  | 2 |
| raw_lightgbm | 2.4921 |  | 1 |  | 2 |
| raw_linear | 3.0182 |  | 1 |  | 0 |
| raw_rulefit | 2.9538 |  | 1 |  | 164 |
| raw_symreg | 3.1725 |  | 1 |  | 43 |
| raw_tree | 3.1165 |  | 1 |  | 0 |
| raw_xgboost | 2.5014 |  | 1 |  | 2 |
| recipe | 3.0870 |  | 1 | 8.8 | 6 |
| recipe_abc | 3.0919 | 0.0023 | 3 | 6.5 | 10 |
| recipe_lgbm | 2.8033 |  | 1 | 8.8 | 7 |

## beijing_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.0902 |  | 1 | 8.8 | 1 |
| raw_ebm | 0.2390 |  | 1 |  | 902 |
| raw_lasso | 0.0847 |  | 1 |  | 3 |
| raw_lightgbm | 0.1383 |  | 1 |  | 2 |
| raw_linear | 0.0854 |  | 1 |  | 0 |
| raw_rulefit | 0.1146 |  | 1 |  | 56 |
| raw_symreg | 0.0872 |  | 1 |  | 50 |
| raw_tree | 0.1521 |  | 1 |  | 0 |
| raw_xgboost | 0.1173 |  | 1 |  | 1 |
| recipe | 0.0858 |  | 1 | 7.8 | 5 |
| recipe_abc | 0.0895 | 0.0038 | 3 | 6.3 | 28 |
| recipe_lgbm | 0.1422 |  | 1 | 7.8 | 6 |

## drybean — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2242 |  | 1 |  | 4 |
| raw_about_linear | 0.1968 |  | 1 |  | 3 |
| raw_ebm | 0.1929 |  | 1 |  | 119 |
| raw_lasso | 0.2183 |  | 1 |  | 7 |
| raw_lightgbm | 0.2252 |  | 1 |  | 8 |
| raw_linear | 0.2180 |  | 1 |  | 2 |
| raw_tree | 0.4478 |  | 1 |  | 1 |
| raw_xgboost | 0.1974 |  | 1 |  | 5 |
| recipe | 0.2224 |  | 1 |  | 4 |
| recipe_abc | 0.2097 | 0.0031 | 3 |  | 115 |
| recipe_lgbm | 0.2430 |  | 1 |  | 10 |

## ett2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 3.9682 |  | 1 | 6.5 | 1 |
| raw_ebm | 5.3638 |  | 1 |  | 399 |
| raw_lasso | 4.3080 |  | 1 |  | 0 |
| raw_lightgbm | 3.1215 |  | 1 |  | 1 |
| raw_linear | 4.3809 |  | 1 |  | 0 |
| raw_rulefit | 3.3147 |  | 1 |  | 66 |
| raw_symreg | 3.4054 |  | 1 |  | 44 |
| raw_tree | 3.4050 |  | 1 |  | 0 |
| raw_xgboost | 3.0933 |  | 1 |  | 1 |
| recipe | 3.7948 |  | 1 | 7.8 | 2 |
| recipe_abc | 3.7006 | 0.0270 | 3 | 5.8 | 4 |
| recipe_lgbm | 3.3247 |  | 1 | 7.8 | 3 |

## ett2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2424 |  | 1 | 7.0 | 0 |
| raw_ebm | 0.4564 |  | 1 |  | 554 |
| raw_lasso | 0.2298 |  | 1 |  | 2 |
| raw_lightgbm | 0.2361 |  | 1 |  | 1 |
| raw_linear | 0.2782 |  | 1 |  | 0 |
| raw_rulefit | 0.2818 |  | 1 |  | 113 |
| raw_symreg | 0.2264 |  | 1 |  | 50 |
| raw_tree | 0.2207 |  | 1 |  | 0 |
| raw_xgboost | 0.2262 |  | 1 |  | 1 |
| recipe | 0.2293 |  | 1 | 8.0 | 2 |
| recipe_abc | 0.2300 | 0.0018 | 3 | 3.8 | 15 |
| recipe_lgbm | 0.2240 |  | 1 | 8.0 | 3 |

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3262 |  | 1 | 1.8 | 7 |
| raw_lasso | 0.3788 |  | 1 |  | 62 |
| raw_lightgbm | 0.7072 |  | 1 |  | 12 |
| raw_linear | 0.3906 |  | 1 |  | 2 |
| raw_tree | 0.3758 |  | 1 |  | 5 |
| raw_xgboost | 0.6508 |  | 1 |  | 8 |
| recipe | 0.3931 |  | 1 | 12.5 | 23 |
| recipe_abc | 0.3420 | 0.0186 | 3 | 8.8 | 109 |
| recipe_lgbm | 0.5695 |  | 1 | 12.5 | 26 |

## smd — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.2904 |  | 1 | 0.2 | 2 |
| raw_ebm | 0.2846 |  | 1 |  | 90 |
| raw_lasso | 0.2872 |  | 1 |  | 8 |
| raw_lightgbm | 0.2940 |  | 1 |  | 1 |
| raw_linear | 0.2841 |  | 1 |  | 0 |
| raw_rulefit | 0.2935 |  | 1 |  | 168 |
| raw_symreg | 0.2906 |  | 1 |  | 20 |
| raw_tree | 0.2190 |  | 1 |  | 0 |
| raw_xgboost | 0.2941 |  | 1 |  | 1 |
| recipe | 0.2967 |  | 1 | 4.0 | 4 |
| recipe_abc | 0.2784 | 0.0174 | 3 | 2.2 | 9 |
| recipe_lgbm | 0.2885 |  | 1 | 4.0 | 5 |

## Paired comparison against `default_iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| appliances_change | raw_ebm | 11736 | +0.41016 | +229.88 | [+0.35802, +0.46810] | 0.000 | 0.020 |
| appliances_change | raw_lasso | 11736 | -0.02709 | -15.18 | [-0.03427, -0.02018] | 0.000 | 0.093 |
| appliances_change | raw_lightgbm | 11736 | -0.01988 | -11.14 | [-0.03183, -0.00786] | 0.001 | 0.107 |
| appliances_change | raw_linear | 11736 | -0.01989 | -11.15 | [-0.02761, -0.01248] | 0.000 | 0.188 |
| appliances_change | raw_rulefit | 11736 | -0.03977 | -22.29 | [-0.04729, -0.03244] | 0.000 | 0.020 |
| appliances_change | raw_symreg | 11736 | -0.00527 | -2.95 | [-0.01016, -0.00056] | 0.035 | 0.406 |
| appliances_change | raw_tree | 11736 | -0.02783 | -15.60 | [-0.03686, -0.01897] | 0.000 | 0.039 |
| appliances_change | raw_xgboost | 11736 | -0.00973 | -5.46 | [-0.02231, +0.00341] | 0.137 | 0.594 |
| appliances_change | recipe | 11736 | -0.02629 | -14.74 | [-0.03435, -0.01865] | 0.000 | 0.098 |
| appliances_change | recipe_abc | 11736 | -0.02632 | -14.75 | [-0.03348, -0.01946] | 0.000 | 0.085 |
| appliances_change | recipe_lgbm | 11736 | -0.01961 | -10.99 | [-0.03197, -0.00688] | 0.001 | 0.236 |
| appliances_spike | raw_ebm | 11736 | +0.54879 | +129.28 | [+0.46439, +0.64051] | 0.000 | 0.034 |
| appliances_spike | raw_lasso | 11736 | -0.00786 | -1.85 | [-0.01681, +0.00204] | 0.112 | 0.623 |
| appliances_spike | raw_lightgbm | 11736 | -0.05111 | -12.04 | [-0.06636, -0.03465] | 0.000 | 0.031 |
| appliances_spike | raw_linear | 11736 | +0.00044 | +0.10 | [-0.00992, +0.01192] | 0.937 | 0.984 |
| appliances_spike | raw_rulefit | 11736 | +0.09275 | +21.85 | [+0.06472, +0.12269] | 0.000 | 0.167 |
| appliances_spike | raw_symreg | 11736 | -0.00073 | -0.17 | [-0.01144, +0.00950] | 0.892 | 0.977 |
| appliances_spike | raw_tree | 11736 | -0.04144 | -9.76 | [-0.05306, -0.02958] | 0.000 | 0.197 |
| appliances_spike | raw_xgboost | 11736 | -0.05960 | -14.04 | [-0.07315, -0.04538] | 0.000 | 0.009 |
| appliances_spike | recipe | 11736 | -0.02088 | -4.92 | [-0.03028, -0.01223] | 0.000 | 0.068 |
| appliances_spike | recipe_abc | 11736 | -0.02424 | -5.71 | [-0.03265, -0.01602] | 0.000 | 0.054 |
| appliances_spike | recipe_lgbm | 11736 | -0.02478 | -5.84 | [-0.03803, -0.01172] | 0.000 | 0.068 |
| beijing_change | raw_lasso | 20849 | -0.64546 | -6.58 | [-0.95885, -0.34865] | 0.000 | 0.431 |
| beijing_change | raw_lightgbm | 20849 | -3.60479 | -36.73 | [-3.93699, -3.30162] | 0.000 | 0.023 |
| beijing_change | raw_linear | 20849 | -0.70583 | -7.19 | [-1.01681, -0.41257] | 0.000 | 0.396 |
| beijing_change | raw_rulefit | 20849 | -1.09060 | -11.11 | [-1.26839, -0.93034] | 0.000 | 0.059 |
| beijing_change | raw_symreg | 20849 | +0.24946 | +2.54 | [+0.00011, +0.51409] | 0.060 | 0.725 |
| beijing_change | raw_tree | 20849 | -0.10260 | -1.05 | [-0.32566, +0.10594] | 0.356 | 0.773 |
| beijing_change | raw_xgboost | 20849 | -3.55855 | -36.25 | [-3.87565, -3.26817] | 0.000 | 0.020 |
| beijing_change | recipe | 20849 | -0.28571 | -2.91 | [-0.46393, -0.10298] | 0.002 | 0.668 |
| beijing_change | recipe_abc | 20849 | -0.25559 | -2.60 | [-0.45067, -0.06818] | 0.009 | 0.785 |
| beijing_change | recipe_lgbm | 20849 | -1.95709 | -19.94 | [-2.21415, -1.69586] | 0.000 | 0.048 |
| beijing_frost | raw_lasso | 20849 | -0.00547 | -6.06 | [-0.00975, -0.00085] | 0.017 | 0.473 |
| beijing_frost | raw_lightgbm | 20849 | +0.04806 | +53.27 | [+0.02549, +0.07450] | 0.000 | 0.208 |
| beijing_frost | raw_linear | 20849 | -0.00485 | -5.37 | [-0.00922, -0.00004] | 0.036 | 0.525 |
| beijing_frost | raw_rulefit | 20849 | +0.02440 | +27.05 | [+0.00596, +0.04650] | 0.023 | 0.473 |
| beijing_frost | raw_symreg | 20849 | -0.00298 | -3.31 | [-0.00769, +0.00192] | 0.240 | 0.689 |
| beijing_frost | raw_tree | 20849 | +0.06188 | +68.59 | [+0.04115, +0.08717] | 0.000 | 0.126 |
| beijing_frost | raw_xgboost | 20849 | +0.02706 | +29.99 | [+0.01177, +0.04569] | 0.002 | 0.183 |
| beijing_frost | recipe | 20849 | -0.00439 | -4.86 | [-0.00789, -0.00087] | 0.019 | 0.237 |
| beijing_frost | recipe_abc | 20849 | -0.00068 | -0.76 | [-0.00497, +0.00389] | 0.768 | 0.871 |
| beijing_frost | recipe_lgbm | 20849 | +0.05202 | +57.66 | [+0.03262, +0.07207] | 0.000 | 0.307 |
| drybean | raw_about_linear | 11569 | -0.02740 | -12.22 | [-0.03627, -0.01864] | 0.000 | 0.028 |
| drybean | raw_ebm | 11569 | -0.03123 | -13.93 | [-0.03919, -0.02350] | 0.000 | 0.012 |
| drybean | raw_lasso | 11569 | -0.00586 | -2.61 | [-0.01219, +0.00178] | 0.107 | 0.441 |
| drybean | raw_lightgbm | 11569 | +0.00099 | +0.44 | [-0.00909, +0.01046] | 0.844 | 0.865 |
| drybean | raw_linear | 11569 | -0.00615 | -2.75 | [-0.01251, +0.00144] | 0.086 | 0.414 |
| drybean | raw_tree | 11569 | +0.22367 | +99.77 | [+0.19887, +0.24842] | 0.000 | 0.001 |
| drybean | raw_xgboost | 11569 | -0.02675 | -11.93 | [-0.03461, -0.01937] | 0.000 | 0.015 |
| drybean | recipe | 11569 | -0.00175 | -0.78 | [-0.00774, +0.00592] | 0.624 | 0.813 |
| drybean | recipe_abc | 11569 | -0.01450 | -6.47 | [-0.02074, -0.00721] | 0.000 | 0.123 |
| drybean | recipe_lgbm | 11569 | +0.01881 | +8.39 | [+0.00796, +0.02890] | 0.001 | 0.041 |
| ett2_change | raw_lasso | 10361 | +2.81248 | +17.86 | [+0.55258, +5.46324] | 0.027 | 0.712 |
| ett2_change | raw_lightgbm | 10361 | -6.00250 | -38.12 | [-6.77389, -5.19843] | 0.000 | 0.010 |
| ett2_change | raw_linear | 10361 | +3.44611 | +21.89 | [+0.94936, +6.35917] | 0.013 | 0.661 |
| ett2_change | raw_rulefit | 10361 | -4.75936 | -30.23 | [-5.17493, -4.33603] | 0.000 | 0.010 |
| ett2_change | raw_symreg | 10361 | -4.14959 | -26.35 | [-4.63615, -3.65406] | 0.000 | 0.017 |
| ett2_change | raw_tree | 10361 | -4.15263 | -26.37 | [-4.61766, -3.68448] | 0.000 | 0.046 |
| ett2_change | raw_xgboost | 10361 | -6.17811 | -39.24 | [-6.94865, -5.33321] | 0.000 | 0.002 |
| ett2_change | recipe | 10361 | -1.34591 | -8.55 | [-1.67520, -1.00945] | 0.000 | 0.057 |
| ett2_change | recipe_abc | 10361 | -2.05167 | -13.03 | [-2.43243, -1.62673] | 0.000 | 0.007 |
| ett2_change | recipe_lgbm | 10361 | -4.69277 | -29.80 | [-5.30878, -4.06298] | 0.000 | 0.007 |
| ett2_rise | raw_ebm | 10361 | +0.21396 | +88.27 | [+0.16452, +0.27138] | 0.000 | 0.166 |
| ett2_rise | raw_lasso | 10361 | -0.01264 | -5.21 | [-0.02032, -0.00381] | 0.003 | 0.621 |
| ett2_rise | raw_lightgbm | 10361 | -0.00635 | -2.62 | [-0.01854, +0.00653] | 0.348 | 0.760 |
| ett2_rise | raw_linear | 10361 | +0.03582 | +14.78 | [-0.00187, +0.07974] | 0.097 | 0.644 |
| ett2_rise | raw_rulefit | 10361 | +0.03939 | +16.25 | [+0.01861, +0.05780] | 0.000 | 0.546 |
| ett2_rise | raw_symreg | 10361 | -0.01595 | -6.58 | [-0.02225, -0.00787] | 0.000 | 0.060 |
| ett2_rise | raw_tree | 10361 | -0.02174 | -8.97 | [-0.02723, -0.01588] | 0.000 | 0.098 |
| ett2_rise | raw_xgboost | 10361 | -0.01623 | -6.70 | [-0.02699, -0.00471] | 0.007 | 0.226 |
| ett2_rise | recipe | 10361 | -0.01308 | -5.39 | [-0.01711, -0.00886] | 0.000 | 0.232 |
| ett2_rise | recipe_abc | 10361 | -0.01236 | -5.10 | [-0.01654, -0.00797] | 0.000 | 0.343 |
| ett2_rise | recipe_lgbm | 10361 | -0.01844 | -7.61 | [-0.02497, -0.01179] | 0.000 | 0.234 |
| psm | raw_lasso | 52265 | +0.49570 | +76.69 | [+0.41398, +0.57841] | 0.000 | 0.856 |
| psm | raw_lightgbm | 52265 | -0.20068 | -31.05 | [-0.23766, -0.16138] | 0.000 | 0.283 |
| psm | raw_linear | 52265 | +0.46293 | +71.62 | [+0.38062, +0.54431] | 0.000 | 0.852 |
| psm | raw_tree | 52265 | +0.07651 | +11.84 | [+0.04384, +0.10859] | 0.000 | 0.378 |
| psm | raw_xgboost | 52265 | -0.16512 | -25.55 | [-0.19777, -0.13064] | 0.000 | 0.280 |
| psm | recipe | 52265 | +0.07621 | +11.79 | [+0.03481, +0.11604] | 0.000 | 0.549 |
| psm | recipe_abc | 52265 | +0.23948 | +37.05 | [+0.17873, +0.29951] | 0.000 | 0.528 |
| psm | recipe_lgbm | 52265 | -0.00230 | -0.36 | [-0.04944, +0.04693] | 0.927 | 0.151 |
| smd | raw_lasso | 16945 | +0.02380 | +0.67 | [-0.00677, +0.06253] | 0.190 | – |
| smd | raw_lightgbm | 16945 | +0.01296 | +0.36 | [-0.01642, +0.04976] | 0.449 | – |
| smd | raw_linear | 16945 | +0.02596 | +0.73 | [-0.00651, +0.06689] | 0.180 | – |
| smd | raw_rulefit | 16945 | +0.01597 | +0.45 | [-0.01456, +0.05407] | 0.368 | – |
| smd | raw_symreg | 16945 | -0.00332 | -0.09 | [-0.01788, +0.01178] | 0.657 | – |
| smd | raw_tree | 16945 | +0.06303 | +1.77 | [+0.02953, +0.10219] | 0.001 | – |
| smd | raw_xgboost | 16945 | +0.00462 | +0.13 | [-0.02075, +0.03584] | 0.754 | – |
| smd | recipe | 16945 | -0.00948 | -0.27 | [-0.02494, +0.00473] | 0.222 | – |
| smd | recipe_abc | 16945 | +0.00534 | +0.15 | [-0.01305, +0.02348] | 0.565 | – |
| smd | recipe_lgbm | 16945 | +0.01270 | +0.36 | [-0.00873, +0.03710] | 0.280 | – |

## Formulas of `recipe` (final split)

**appliances_change**

| group | formula | coefficient |
|---|---|---|
| kitchen | RH_1__std24 NOT high | +0.001 |
| living_room | T2 NOT high | -0.048 |
| laundry | T3__diff1 NOT high | +0.036 |
| office | T4__std24 NOT high AND RH_4__std24 NOT high | +0.011 |
| bathroom | RH_5__z24 NOT high | +0.026 |
| ironing_room | RH_7 high | -0.039 |
| teenager_room | T8__z24 NOT high AND RH_8__z24 NOT high | -0.049 |
| parents_room | RH_9 high | +0.001 |
| outside_north | T6__std24 NOT high | +0.043 |
| weather | T_out__std24 NOT high | -0.011 |
| recent_use | log_use__diff1 high AND log_last_hour NOT high | +0.232 |
| calendar | hour_cos__std24 high AND hour_cos NOT high | +0.150 |

**appliances_spike**

| group | formula | coefficient |
|---|---|---|
| kitchen | T1 NOT high | -0.056 |
| living_room | T2 NOT high AND RH_2 NOT high | +0.036 |
| laundry | T3__z24 NOT high AND RH_3__z24 NOT high | +0.340 |
| office | T4 NOT high | +0.184 |
| bathroom | T5 NOT high AND RH_5__z24 NOT high | +0.129 |
| ironing_room | RH_7__z24 NOT high | -0.041 |
| teenager_room | T8 NOT high AND RH_8__z24 NOT high | -0.059 |
| parents_room | RH_9__z24 NOT high | +0.006 |
| outside_north | T6__z24 high | -0.237 |
| weather | T_out__z24 high AND Press_mm_hg__z24 high AND Tdewpoint__z24 high | +0.052 |
| recent_use | log_use__diff1 high | +0.452 |
| calendar | hour_sin__z24 NOT high | +0.760 |

**beijing_change**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.364 |
| pressure | PRES__z24 high | -0.141 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.273 |
| rain | RAIN high | +0.010 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.361 |
| calendar | hour_sin high | +3.156 |

**beijing_frost**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.700 |
| pressure | PRES high | -0.039 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.050 |
| rain | RAIN__std24 NOT high | -0.630 |
| air_quality | O3__std24 NOT high | +0.239 |
| calendar | season_cos high | +2.600 |

**drybean** (one formula per class; 4 of 7 classes shown)

- *BARBUNYA*: size: EquivDiameter about 298 · shape: AspectRatio NOT high AND Roundness NOT high · shape_factors: ShapeFactor1 about 0.00532
- *BOMBAY*: size: EquivDiameter about 466 · shape: Extent high AND Roundness about 0.864 AND Eccentricity NOT high AND Roundness NOT high · shape_factors: ShapeFactor1 about 0.00345
- *CALI*: size: EquivDiameter about 309 · shape: Eccentricity about 0.817 · shape_factors: ShapeFactor1 about 0.00546
- *DERMASON*: size: Area NOT high AND MinorAxisLength NOT high · shape: Roundness about 0.912 AND Compactness about 0.819 · shape_factors: ShapeFactor1 high AND ShapeFactor4 high

**ett2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | -0.318 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.445 |
| low_voltage_load | LUFL__diff1 NOT high | +0.017 |
| oil_temperature | OT__z24 NOT high | +0.954 |
| calendar | hour_cos__diff1 NOT high | +3.943 |

**ett2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | +0.231 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.397 |
| low_voltage_load | LUFL__z24 NOT high AND LULL__z24 NOT high | -0.054 |
| oil_temperature | OT__z24 NOT high | -0.270 |
| calendar | hour_sin__lag1 high | +4.619 |

**psm**

| group | formula | coefficient |
|---|---|---|
| around_f09 | f10 high AND f07 NOT high AND f16__std24 NOT high | +0.247 |
| around_f00 | f01 high | +0.077 |
| around_f14 | f13 high | +0.328 |
| around_f11 | f24 high AND f24__std24 high | +0.230 |
| around_f21 | f21 high AND f23 high | +0.047 |
| around_f15 | f15__std24 high | +1.950 |
| around_f18 | f18 high | +0.439 |
| around_f22 | f22 high | +0.547 |

**smd**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m30__z24 high | +0.921 |
| around_m08 | m12__std24 high AND m13 high | +1.053 |
| around_m10 | m06 high | +2.540 |
| around_m02 | m03__std24 high | -0.038 |
| around_m09 | m09__std24 high AND m29 high | +8.940 |
| around_m23 | m25 high | -3.575 |
| around_m24 | m31__std24 high AND m24 NOT high | +0.126 |
| around_m26 | m28 high | +2.702 |
| around_m00 | m00 high | +2.655 |
| around_m01 | m01 high | -0.430 |
| around_m05 | m05__diff1 NOT high | +0.048 |
| around_m22 | m22__std24 NOT high | +0.163 |
| around_m32 | m32__std24 NOT high | +0.445 |
