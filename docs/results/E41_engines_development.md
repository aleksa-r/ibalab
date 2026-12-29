# E41_engines (development)

E41, development: flights left until failure (at most 125) of NASA's simulated jet engines, FD001 training engines only, whole engines per fold. Does a time-to-event model on top of the IBA statements beat ridge?

## engines_fd001 — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| iba_ridge.G04 | 18.2614 |  | 1 | 21.8 | 15 |
| iba_cox.C0.1 | 18.1885 |  | 1 | 21.8 | 15 |
| iba_cox.C1 | 18.1893 |  | 1 | 21.8 | 16 |
| iba_cox.C10 | 18.1894 |  | 1 | 21.8 | 15 |
| linear_ridge.raw | 20.5070 |  | 1 |  | 0 |
| linear_cox.C0.1.raw | 19.0307 |  | 1 |  | 0 |
| linear_cox.C1.raw | 19.0303 |  | 1 |  | 0 |
| linear_cox.C10.raw | 19.0303 |  | 1 |  | 0 |
| lasso.raw | 20.5059 |  | 1 |  | 1 |
| lightgbm.nl7_lr0.03_n200.raw | 16.7200 |  | 1 |  | 1 |
| lightgbm.nl7_lr0.03_n600.raw | 16.5368 |  | 1 |  | 2 |
| lightgbm.nl7_lr0.1_n200.raw | 16.5986 |  | 1 |  | 1 |
| lightgbm.nl7_lr0.1_n600.raw | 16.7134 |  | 1 |  | 2 |
| lightgbm.nl31_lr0.03_n200.raw | 16.5944 |  | 1 |  | 2 |
| lightgbm.nl31_lr0.03_n600.raw | 16.7272 |  | 1 |  | 5 |
| lightgbm.nl31_lr0.1_n200.raw | 16.8978 |  | 1 |  | 2 |
| lightgbm.nl31_lr0.1_n600.raw | 17.2500 |  | 1 |  | 4 |
| linear_ridge.mean | 20.0867 |  | 1 |  | 1 |
| linear_cox.C0.1.mean | 18.7021 |  | 1 |  | 2 |
| linear_cox.C1.mean | 18.6017 |  | 1 |  | 2 |
| linear_cox.C10.mean | 18.5721 |  | 1 |  | 3 |
| lasso.mean | 20.0298 |  | 1 |  | 2 |
| lightgbm.nl7_lr0.03_n200.mean | 17.0141 |  | 1 |  | 2 |
| lightgbm.nl7_lr0.03_n600.mean | 16.8326 |  | 1 |  | 4 |
| lightgbm.nl7_lr0.1_n200.mean | 17.0534 |  | 1 |  | 2 |
| lightgbm.nl7_lr0.1_n600.mean | 17.3242 |  | 1 |  | 4 |
| lightgbm.nl31_lr0.03_n200.mean | 17.0163 |  | 1 |  | 4 |
| lightgbm.nl31_lr0.03_n600.mean | 17.1350 |  | 1 |  | 8 |
| lightgbm.nl31_lr0.1_n200.mean | 17.4497 |  | 1 |  | 3 |
| lightgbm.nl31_lr0.1_n600.mean | 17.7524 |  | 1 |  | 8 |
| linear_ridge.mean_std | 19.7675 |  | 1 |  | 2 |
| linear_cox.C0.1.mean_std | 17.8799 |  | 1 |  | 3 |
| linear_cox.C1.mean_std | 17.8973 |  | 1 |  | 4 |
| linear_cox.C10.mean_std | 17.9002 |  | 1 |  | 4 |
| lasso.mean_std | 19.7817 |  | 1 |  | 4 |
| lightgbm.nl7_lr0.03_n200.mean_std | 16.6682 |  | 1 |  | 4 |
| lightgbm.nl7_lr0.03_n600.mean_std | 16.3409 |  | 1 |  | 7 |
| lightgbm.nl7_lr0.1_n200.mean_std | 16.4748 |  | 1 |  | 4 |
| lightgbm.nl7_lr0.1_n600.mean_std | 16.5552 |  | 1 |  | 6 |
| lightgbm.nl31_lr0.03_n200.mean_std | 16.3436 |  | 1 |  | 6 |
| lightgbm.nl31_lr0.03_n600.mean_std | 16.3135 |  | 1 |  | 14 |
| lightgbm.nl31_lr0.1_n200.mean_std | 16.4967 |  | 1 |  | 6 |
| lightgbm.nl31_lr0.1_n600.mean_std | 16.6278 |  | 1 |  | 13 |

## Paired comparison against `iba_ridge.G04` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| engines_fd001 | iba_cox.C0.1 | 20631 | -2.65961 | -0.80 | [-12.59805, +7.48771] | 0.605 | 0.767 |
| engines_fd001 | iba_cox.C1 | 20631 | -2.62934 | -0.79 | [-12.72415, +7.57332] | 0.611 | 0.774 |
| engines_fd001 | iba_cox.C10 | 20631 | -2.62428 | -0.79 | [-12.73517, +7.58213] | 0.612 | 0.775 |
| engines_fd001 | lasso.mean | 20631 | +67.71468 | +20.31 | [+47.45335, +88.46002] | 0.000 | 0.023 |
| engines_fd001 | lasso.mean_std | 20631 | +57.83737 | +17.34 | [+35.69975, +79.17589] | 0.000 | 0.075 |
| engines_fd001 | lasso.raw | 20631 | +87.01133 | +26.09 | [+65.93377, +109.74005] | 0.000 | 0.000 |
| engines_fd001 | lightgbm.nl31_lr0.03_n200.mean | 20631 | -43.92398 | -13.17 | [-62.78375, -24.04734] | 0.000 | 0.061 |
| engines_fd001 | lightgbm.nl31_lr0.03_n200.mean_std | 20631 | -66.36466 | -19.90 | [-87.39307, -45.90043] | 0.000 | 0.009 |
| engines_fd001 | lightgbm.nl31_lr0.03_n200.raw | 20631 | -58.10450 | -17.42 | [-72.08127, -43.83515] | 0.000 | 0.006 |
| engines_fd001 | lightgbm.nl31_lr0.03_n600.mean | 20631 | -39.87240 | -11.96 | [-61.03584, -17.33050] | 0.001 | 0.131 |
| engines_fd001 | lightgbm.nl31_lr0.03_n600.mean_std | 20631 | -67.34755 | -20.20 | [-90.34870, -44.33070] | 0.000 | 0.020 |
| engines_fd001 | lightgbm.nl31_lr0.03_n600.raw | 20631 | -53.68071 | -16.10 | [-68.45866, -38.67598] | 0.000 | 0.007 |
| engines_fd001 | lightgbm.nl31_lr0.1_n200.mean | 20631 | -28.98584 | -8.69 | [-50.94182, -4.94605] | 0.015 | 0.216 |
| engines_fd001 | lightgbm.nl31_lr0.1_n200.mean_std | 20631 | -61.33782 | -18.39 | [-84.90176, -38.59203] | 0.000 | 0.031 |
| engines_fd001 | lightgbm.nl31_lr0.1_n200.raw | 20631 | -47.94422 | -14.38 | [-62.81429, -32.57771] | 0.000 | 0.008 |
| engines_fd001 | lightgbm.nl31_lr0.1_n600.mean | 20631 | -18.33167 | -5.50 | [-41.25298, +7.22919] | 0.145 | 0.432 |
| engines_fd001 | lightgbm.nl31_lr0.1_n600.mean_std | 20631 | -56.99552 | -17.09 | [-80.41544, -33.76161] | 0.000 | 0.044 |
| engines_fd001 | lightgbm.nl31_lr0.1_n600.raw | 20631 | -35.91522 | -10.77 | [-51.42736, -19.96765] | 0.000 | 0.019 |
| engines_fd001 | lightgbm.nl7_lr0.03_n200.mean | 20631 | -43.99877 | -13.19 | [-58.70118, -28.97007] | 0.000 | 0.019 |
| engines_fd001 | lightgbm.nl7_lr0.03_n200.mean_std | 20631 | -55.65062 | -16.69 | [-72.01874, -39.00693] | 0.000 | 0.013 |
| engines_fd001 | lightgbm.nl7_lr0.03_n200.raw | 20631 | -53.92047 | -16.17 | [-66.07530, -41.28528] | 0.000 | 0.014 |
| engines_fd001 | lightgbm.nl7_lr0.03_n600.mean | 20631 | -50.14305 | -15.04 | [-67.60013, -32.07047] | 0.000 | 0.028 |
| engines_fd001 | lightgbm.nl7_lr0.03_n600.mean_std | 20631 | -66.45390 | -19.93 | [-86.47359, -46.29677] | 0.000 | 0.017 |
| engines_fd001 | lightgbm.nl7_lr0.03_n600.raw | 20631 | -60.01436 | -18.00 | [-73.44069, -46.11615] | 0.000 | 0.007 |
| engines_fd001 | lightgbm.nl7_lr0.1_n200.mean | 20631 | -42.66102 | -12.79 | [-61.62980, -23.38005] | 0.000 | 0.069 |
| engines_fd001 | lightgbm.nl7_lr0.1_n200.mean_std | 20631 | -62.06116 | -18.61 | [-82.55912, -41.01429] | 0.000 | 0.016 |
| engines_fd001 | lightgbm.nl7_lr0.1_n200.raw | 20631 | -57.96564 | -17.38 | [-71.55200, -43.94941] | 0.000 | 0.009 |
| engines_fd001 | lightgbm.nl7_lr0.1_n600.mean | 20631 | -33.35188 | -10.00 | [-54.81003, -10.75519] | 0.004 | 0.158 |
| engines_fd001 | lightgbm.nl7_lr0.1_n600.mean_std | 20631 | -59.40388 | -17.81 | [-82.89846, -34.91505] | 0.000 | 0.036 |
| engines_fd001 | lightgbm.nl7_lr0.1_n600.raw | 20631 | -54.14135 | -16.24 | [-68.75288, -39.19423] | 0.000 | 0.008 |
| engines_fd001 | linear_cox.C0.1.mean | 20631 | +16.29064 | +4.89 | [-3.93496, +36.16436] | 0.120 | 0.415 |
| engines_fd001 | linear_cox.C0.1.mean_std | 20631 | -13.78725 | -4.13 | [-37.80608, +9.15227] | 0.255 | 0.636 |
| engines_fd001 | linear_cox.C0.1.raw | 20631 | +28.68716 | +8.60 | [+7.26625, +48.95446] | 0.008 | 0.104 |
| engines_fd001 | linear_cox.C1.mean | 20631 | +12.54445 | +3.76 | [-7.69484, +32.26609] | 0.233 | 0.530 |
| engines_fd001 | linear_cox.C1.mean_std | 20631 | -13.16500 | -3.95 | [-37.35879, +10.02382] | 0.280 | 0.657 |
| engines_fd001 | linear_cox.C1.raw | 20631 | +28.67397 | +8.60 | [+7.26967, +48.94643] | 0.008 | 0.104 |
| engines_fd001 | linear_cox.C10.mean | 20631 | +11.44516 | +3.43 | [-8.87626, +31.78131] | 0.281 | 0.574 |
| engines_fd001 | linear_cox.C10.mean_std | 20631 | -13.06135 | -3.92 | [-37.48132, +10.21393] | 0.286 | 0.664 |
| engines_fd001 | linear_cox.C10.raw | 20631 | +28.67274 | +8.60 | [+7.27009, +48.94568] | 0.008 | 0.104 |
| engines_fd001 | linear_ridge.mean | 20631 | +69.99622 | +20.99 | [+49.96963, +90.77658] | 0.000 | 0.027 |
| engines_fd001 | linear_ridge.mean_std | 20631 | +57.27600 | +17.18 | [+35.61267, +79.01305] | 0.000 | 0.092 |
| engines_fd001 | linear_ridge.raw | 20631 | +87.05707 | +26.11 | [+66.05161, +109.79302] | 0.000 | 0.000 |

## Formulas of `iba_ridge.G04` (final split)

**engines_fd001**

| group | formula | coefficient |
|---|---|---|
| age | flights NOT high | +10.229 |
| flight | mach above 0.00045 AND altitude NOT above 0.00255 AND mach NOT high | +0.354 |
| temperature | T30__mean24 NOT high | +0.608 |
| pressure | Ps30 NOT high | +1.469 |
| speed | Nc__mean24 NOT high AND NRf NOT high | +1.290 |
| flow | htBleed__mean24 NOT high | +3.258 |
| pressure (2) | Ps30 high AND Ps30 above 47.7 AND P30 NOT high | -6.910 |
| speed (2) | NRc__mean24 high | -3.737 |
| flow (2) | BPR above 8.47 | -2.938 |
| age (2) | flights above 112 AND flights NOT high | -4.894 |
| temperature (2) | T24__mean24 high AND T30__mean24 high AND T50 high AND T50 above 1410 | -9.900 |
| speed (3) | Nf NOT high AND NRc__mean24 NOT above 8150 | +3.836 |
