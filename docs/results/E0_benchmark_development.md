# E0_benchmark (development)

How close do IBA formulas (one readable feature per group) come to models that see every raw variable? Benchmarks: raw variables, PCA with as many components as groups, one PCA component per group, lasso.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 0.2028 |  | 1 |  | 1 |
| iba_lightgbm | 0.1411 |  | 1 |  | 7 |
| iba_xgboost | 0.2045 |  | 1 |  | 6 |
| raw_linear | 0.3194 |  | 1 |  | 0 |
| raw_lightgbm | 0.1328 |  | 1 |  | 4 |
| raw_xgboost | 0.1955 |  | 1 |  | 2 |
| pca_linear | 1.5203 |  | 1 |  | 0 |
| group_pca_linear | 1.4616 |  | 1 |  | 0 |
| lasso_linear | 0.3194 |  | 1 |  | 0 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 0.6281 |  | 1 | 17.0 | 3 |
| iba_lightgbm | 0.7966 |  | 1 | 17.0 | 10 |
| iba_xgboost | 0.7252 |  | 1 | 17.0 | 8 |
| raw_linear | 0.2610 |  | 1 |  | 0 |
| raw_lightgbm | 0.3637 |  | 1 |  | 29 |
| raw_xgboost | 0.4258 |  | 1 |  | 19 |
| pca_linear | 0.4694 |  | 1 |  | 0 |
| group_pca_linear | 0.6584 |  | 1 |  | 1 |
| lasso_linear | 0.2755 |  | 1 |  | 46 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 1.9026 |  | 1 | 6.2 | 1 |
| iba_lightgbm | 2.1037 |  | 1 | 6.2 | 1 |
| iba_xgboost | 1.9563 |  | 1 | 6.2 | 1 |
| raw_linear | 2.2085 |  | 1 |  | 0 |
| raw_lightgbm | 2.3201 |  | 1 |  | 1 |
| raw_xgboost | 2.2357 |  | 1 |  | 1 |
| pca_linear | 1.9350 |  | 1 |  | 0 |
| group_pca_linear | 2.1256 |  | 1 |  | 0 |
| lasso_linear | 1.9866 |  | 1 |  | 0 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 0.3841 |  | 1 | 7.2 | 0 |
| iba_lightgbm | 0.4048 |  | 1 | 7.2 | 1 |
| iba_xgboost | 0.3982 |  | 1 | 7.2 | 1 |
| raw_linear | 0.4463 |  | 1 |  | 0 |
| raw_lightgbm | 0.4361 |  | 1 |  | 1 |
| raw_xgboost | 0.4207 |  | 1 |  | 1 |
| pca_linear | 0.3804 |  | 1 |  | 0 |
| group_pca_linear | 0.4361 |  | 1 |  | 0 |
| lasso_linear | 0.4421 |  | 1 |  | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 2.7622 |  | 1 | 9.0 | 5 |
| iba_lightgbm | 2.2895 |  | 1 | 9.0 | 6 |
| iba_xgboost | 2.2956 |  | 1 | 9.0 | 6 |
| raw_linear | 2.4731 |  | 1 |  | 2 |
| raw_lightgbm | 1.8625 |  | 1 |  | 6 |
| raw_xgboost | 1.8853 |  | 1 |  | 4 |
| pca_linear | 2.9727 |  | 1 |  | 1 |
| group_pca_linear | 4.0479 |  | 1 |  | 1 |
| lasso_linear | 2.4802 |  | 1 |  | 5 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 0.2090 |  | 1 | 5.8 | 3 |
| iba_lightgbm | 0.2437 |  | 1 | 5.8 | 4 |
| iba_xgboost | 0.2258 |  | 1 | 5.8 | 3 |
| raw_linear | 0.1897 |  | 1 |  | 1 |
| raw_lightgbm | 0.2205 |  | 1 |  | 4 |
| raw_xgboost | 0.2004 |  | 1 |  | 3 |
| pca_linear | 0.1934 |  | 1 |  | 1 |
| group_pca_linear | 0.1953 |  | 1 |  | 1 |
| lasso_linear | 0.1910 |  | 1 |  | 4 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 0.0535 |  | 1 | 5.0 | 0 |
| iba_lightgbm | 0.0342 |  | 1 | 5.0 | 0 |
| iba_xgboost | 0.0220 |  | 1 | 5.0 | 0 |
| raw_linear | 0.0432 |  | 1 |  | 0 |
| raw_lightgbm | 0.0362 |  | 1 |  | 0 |
| raw_xgboost | 0.0351 |  | 1 |  | 0 |
| pca_linear | 0.0864 |  | 1 |  | 0 |
| group_pca_linear | 0.0524 |  | 1 |  | 0 |
| lasso_linear | 0.0416 |  | 1 |  | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 0.5999 |  | 1 | 6.5 | 0 |
| iba_lightgbm | 0.6598 |  | 1 | 6.5 | 1 |
| iba_xgboost | 0.6660 |  | 1 | 6.5 | 1 |
| raw_linear | 0.4500 |  | 1 |  | 1 |
| raw_lightgbm | 0.8262 |  | 1 |  | 2 |
| raw_xgboost | 0.8322 |  | 1 |  | 1 |
| pca_linear | 0.4459 |  | 1 |  | 0 |
| group_pca_linear | 0.3912 |  | 1 |  | 0 |
| lasso_linear | 0.4382 |  | 1 |  | 1 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_linear | 3.0826 |  | 1 | 8.0 | 1 |
| iba_lightgbm | 3.1709 |  | 1 | 8.0 | 1 |
| iba_xgboost | 3.1595 |  | 1 | 8.0 | 1 |
| raw_linear | 3.8090 |  | 1 |  | 0 |
| raw_lightgbm | 3.5077 |  | 1 |  | 2 |
| raw_xgboost | 3.5458 |  | 1 |  | 2 |
| pca_linear | 3.5834 |  | 1 |  | 0 |
| group_pca_linear | 3.1039 |  | 1 |  | 0 |
| lasso_linear | 3.2965 |  | 1 |  | 0 |

## Paired comparison against `raw_linear` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | group_pca_linear | 1870 | +1.14225 | +357.63 | [+1.11494, +1.16909] | 0.000 | 0.000 |
| crop | iba_lightgbm | 1870 | -0.17827 | -55.81 | [-0.20230, -0.15326] | 0.000 | 0.004 |
| crop | iba_linear | 1870 | -0.11663 | -36.52 | [-0.12838, -0.10549] | 0.000 | 0.000 |
| crop | iba_xgboost | 1870 | -0.11493 | -35.98 | [-0.13196, -0.09571] | 0.000 | 0.005 |
| crop | lasso_linear | 1870 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| crop | pca_linear | 1870 | +1.20092 | +376.00 | [+1.17298, +1.23164] | 0.000 | 0.000 |
| crop | raw_lightgbm | 1870 | -0.18663 | -58.43 | [-0.20851, -0.16037] | 0.000 | 0.009 |
| crop | raw_xgboost | 1870 | -0.12391 | -38.80 | [-0.13963, -0.10522] | 0.000 | 0.002 |
| dsads | group_pca_linear | 6840 | +0.39733 | +152.21 | [+0.28639, +0.50878] | 0.000 | 0.095 |
| dsads | iba_lightgbm | 6840 | +0.53556 | +205.16 | [+0.38936, +0.69392] | 0.000 | 0.189 |
| dsads | iba_linear | 6840 | +0.36709 | +140.63 | [+0.26902, +0.47599] | 0.000 | 0.033 |
| dsads | iba_xgboost | 6840 | +0.46411 | +177.79 | [+0.34451, +0.59609] | 0.000 | 0.189 |
| dsads | lasso_linear | 6840 | +0.01443 | +5.53 | [+0.00196, +0.02800] | 0.042 | 0.187 |
| dsads | pca_linear | 6840 | +0.20835 | +79.81 | [+0.13221, +0.28901] | 0.000 | 0.025 |
| dsads | raw_lightgbm | 6840 | +0.10261 | +39.31 | [+0.03215, +0.18115] | 0.008 | 0.263 |
| dsads | raw_xgboost | 6840 | +0.16475 | +63.11 | [+0.10191, +0.23177] | 0.000 | 0.250 |
| ett_change | group_pca_linear | 10361 | -0.35906 | -7.36 | [-0.72198, -0.01448] | 0.055 | 0.247 |
| ett_change | iba_lightgbm | 10361 | -0.45176 | -9.26 | [-0.82239, -0.10806] | 0.015 | 0.736 |
| ett_change | iba_linear | 10361 | -1.25748 | -25.78 | [-1.56681, -0.98984] | 0.000 | 0.210 |
| ett_change | iba_xgboost | 10361 | -1.05021 | -21.53 | [-1.37620, -0.76806] | 0.000 | 0.357 |
| ett_change | lasso_linear | 10361 | -0.93065 | -19.08 | [-1.22711, -0.65913] | 0.000 | 0.404 |
| ett_change | pca_linear | 10361 | -1.13300 | -23.23 | [-1.43551, -0.86347] | 0.000 | 0.223 |
| ett_change | raw_lightgbm | 10361 | +0.50544 | +10.36 | [+0.21798, +0.78347] | 0.000 | 0.539 |
| ett_change | raw_xgboost | 10361 | +0.12113 | +2.48 | [-0.17001, +0.40706] | 0.404 | 0.817 |
| ett_rise | group_pca_linear | 10361 | -0.01023 | -2.29 | [-0.03477, +0.01328] | 0.402 | 0.854 |
| ett_rise | iba_lightgbm | 10361 | -0.04155 | -9.31 | [-0.06193, -0.02090] | 0.000 | 0.633 |
| ett_rise | iba_linear | 10361 | -0.06226 | -13.95 | [-0.08090, -0.04389] | 0.000 | 0.446 |
| ett_rise | iba_xgboost | 10361 | -0.04810 | -10.78 | [-0.06774, -0.02839] | 0.000 | 0.560 |
| ett_rise | lasso_linear | 10361 | -0.00422 | -0.95 | [-0.00978, +0.00088] | 0.132 | 0.691 |
| ett_rise | pca_linear | 10361 | -0.06588 | -14.76 | [-0.08475, -0.04753] | 0.000 | 0.405 |
| ett_rise | raw_lightgbm | 10361 | -0.01020 | -2.28 | [-0.02901, +0.00834] | 0.307 | 0.909 |
| ett_rise | raw_xgboost | 10361 | -0.02562 | -5.74 | [-0.04517, -0.00761] | 0.012 | 0.799 |
| jena_change | group_pca_linear | 41671 | +10.26918 | +167.90 | [+9.66594, +10.96208] | 0.000 | 0.001 |
| jena_change | iba_lightgbm | 41671 | -0.87445 | -14.30 | [-1.01759, -0.74014] | 0.000 | 0.006 |
| jena_change | iba_linear | 41671 | +1.51319 | +24.74 | [+1.37923, +1.64671] | 0.000 | 0.001 |
| jena_change | iba_xgboost | 41671 | -0.84653 | -13.84 | [-0.98316, -0.71442] | 0.000 | 0.007 |
| jena_change | lasso_linear | 41671 | +0.03501 | +0.57 | [-0.05397, +0.11755] | 0.404 | 0.600 |
| jena_change | pca_linear | 41671 | +2.72034 | +44.48 | [+2.53877, +2.90545] | 0.000 | 0.004 |
| jena_change | raw_lightgbm | 41671 | -2.64769 | -43.29 | [-2.82668, -2.48046] | 0.000 | 0.000 |
| jena_change | raw_xgboost | 41671 | -2.56197 | -41.89 | [-2.73939, -2.39804] | 0.000 | 0.000 |
| jena_frost | group_pca_linear | 41671 | +0.00556 | +2.93 | [+0.00042, +0.01077] | 0.048 | 0.121 |
| jena_frost | iba_lightgbm | 41671 | +0.05400 | +28.46 | [+0.03902, +0.06946] | 0.000 | 0.199 |
| jena_frost | iba_linear | 41671 | +0.01932 | +10.18 | [+0.01419, +0.02443] | 0.000 | 0.056 |
| jena_frost | iba_xgboost | 41671 | +0.03614 | +19.05 | [+0.02392, +0.04823] | 0.000 | 0.210 |
| jena_frost | lasso_linear | 41671 | +0.00135 | +0.71 | [+0.00067, +0.00214] | 0.000 | 0.095 |
| jena_frost | pca_linear | 41671 | +0.00375 | +1.98 | [-0.00047, +0.00814] | 0.097 | 0.410 |
| jena_frost | raw_lightgbm | 41671 | +0.03084 | +16.25 | [+0.01735, +0.04413] | 0.000 | 0.409 |
| jena_frost | raw_xgboost | 41671 | +0.01073 | +5.66 | [+0.00103, +0.02035] | 0.034 | 0.604 |
| occupancy | group_pca_linear | 5701 | +0.00922 | +21.36 | [+0.00047, +0.01877] | 0.051 | 0.505 |
| occupancy | iba_lightgbm | 5701 | -0.00901 | -20.86 | [-0.03394, +0.01337] | 0.467 | 0.794 |
| occupancy | iba_linear | 5701 | +0.01031 | +23.87 | [-0.01584, +0.03565] | 0.440 | 0.690 |
| occupancy | iba_xgboost | 5701 | -0.02122 | -49.15 | [-0.04410, -0.00312] | 0.054 | 0.454 |
| occupancy | lasso_linear | 5701 | -0.00162 | -3.75 | [-0.00548, +0.00209] | 0.411 | 0.554 |
| occupancy | pca_linear | 5701 | +0.04323 | +100.12 | [+0.01465, +0.07895] | 0.009 | 0.294 |
| occupancy | raw_lightgbm | 5701 | -0.00694 | -16.06 | [-0.02623, +0.01325] | 0.508 | 0.735 |
| occupancy | raw_xgboost | 5701 | -0.00812 | -18.80 | [-0.03114, +0.01559] | 0.518 | 0.662 |
| skab | group_pca_linear | 6751 | -2.17337 | -59.46 | [-2.92046, -1.35625] | 0.000 | 0.489 |
| skab | iba_lightgbm | 6751 | -2.85238 | -78.04 | [-3.81123, -1.78566] | 0.000 | 0.224 |
| skab | iba_linear | 6751 | -2.85934 | -78.23 | [-3.82400, -1.80754] | 0.000 | 0.205 |
| skab | iba_xgboost | 6751 | -2.93589 | -80.32 | [-3.89216, -1.87123] | 0.000 | 0.250 |
| skab | lasso_linear | 6751 | +0.01575 | +0.43 | [+0.00937, +0.02220] | 0.000 | 0.263 |
| skab | pca_linear | 6751 | -2.52742 | -69.15 | [-3.40452, -1.58671] | 0.000 | 0.518 |
| skab | raw_lightgbm | 6751 | -3.09039 | -84.55 | [-4.03683, -2.03474] | 0.000 | 0.101 |
| skab | raw_xgboost | 6751 | -3.17363 | -86.83 | [-4.11599, -2.13435] | 0.000 | 0.088 |
| skippd | group_pca_linear | 10616 | -4.87423 | -33.60 | [-7.93253, -2.31208] | 0.001 | 0.577 |
| skippd | iba_lightgbm | 10616 | -4.45395 | -30.70 | [-7.86929, -1.43487] | 0.007 | 0.679 |
| skippd | iba_linear | 10616 | -5.00557 | -34.50 | [-8.05524, -2.33032] | 0.001 | 0.572 |
| skippd | iba_xgboost | 10616 | -4.52571 | -31.19 | [-7.77697, -1.57479] | 0.005 | 0.661 |
| skippd | lasso_linear | 10616 | -3.64147 | -25.10 | [-5.37145, -2.09896] | 0.000 | 0.432 |
| skippd | pca_linear | 10616 | -1.66717 | -11.49 | [-4.99983, +1.33941] | 0.324 | 0.946 |
| skippd | raw_lightgbm | 10616 | -2.20434 | -15.19 | [-4.70898, +0.11084] | 0.088 | 0.806 |
| skippd | raw_xgboost | 10616 | -1.93569 | -13.34 | [-4.57198, +0.53211] | 0.155 | 0.855 |
