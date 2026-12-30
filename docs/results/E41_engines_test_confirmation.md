# E41_engines_test (confirmation)

E41, test: the settings chosen on FD001's training engines, scored once on NASA's official test engines (last recorded flight of each). FD003, a second kind of fault, is refitted with the same settings.

## engines_fd001 — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| lightgbm | 15.9564 |  | 1 |  | 5 |
| linear_cox | 16.7708 |  | 1 |  | 2 |
| iba_cox | 18.4758 |  | 1 | 23.0 | 6 |
| iba_ridge | 19.1183 |  | 1 | 23.0 | 6 |
| linear_ridge | 18.8710 |  | 1 |  | 1 |
| lasso | 18.8462 |  | 1 |  | 2 |

## engines_fd003 — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| lightgbm | 16.1988 |  | 1 |  | 5 |
| linear_cox | 17.3418 |  | 1 |  | 2 |
| iba_cox | 19.3508 |  | 1 | 23.0 | 6 |
| iba_ridge | 19.3016 |  | 1 | 23.0 | 7 |
| linear_ridge | 18.8931 |  | 1 |  | 2 |
| lasso | 18.9038 |  | 1 |  | 2 |

## Paired comparison against `iba_cox` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| engines_fd001 | iba_ridge | 100 | +24.15317 | +7.08 | [+6.37884, +72.77776] | 0.201 | – |
| engines_fd001 | lasso | 100 | +13.82052 | +4.05 | [-35.44057, +52.92689] | 0.592 | – |
| engines_fd001 | lightgbm | 100 | -86.75102 | -25.41 | [-165.12712, -37.86249] | 0.008 | – |
| engines_fd001 | linear_cox | 100 | -60.09772 | -17.61 | [-183.52187, +4.33695] | 0.245 | – |
| engines_fd001 | linear_ridge | 100 | +14.75819 | +4.32 | [-35.05554, +53.51138] | 0.569 | – |
| engines_fd003 | iba_ridge | 100 | -1.89965 | -0.51 | [-27.55963, +24.87322] | 0.882 | – |
| engines_fd003 | lasso | 100 | -17.09769 | -4.57 | [-98.18611, +74.67264] | 0.696 | – |
| engines_fd003 | lightgbm | 100 | -112.05133 | -29.92 | [-191.56373, +30.06741] | 0.071 | – |
| engines_fd003 | linear_cox | 100 | -73.71500 | -19.69 | [-174.73756, +46.66805] | 0.188 | – |
| engines_fd003 | linear_ridge | 100 | -17.50303 | -4.67 | [-99.06771, +75.01501] | 0.687 | – |

## Formulas of `iba_cox` (final split)

**engines_fd001**

| group | formula | coefficient |
|---|---|---|
| age | flights NOT high | +1.112 |
| flight | altitude NOT high AND altitude NOT above 0.00255 AND mach NOT above -0.00035 | -0.012 |
| temperature | T30__mean24 NOT high | +0.210 |
| pressure | Ps30 NOT high | +0.706 |
| speed | Nf NOT high AND Nc__mean24 NOT high AND NRf NOT high | +0.438 |
| flow | htBleed__mean24 NOT high | -0.116 |
| flow (2) | BPR__mean24 high AND BPR__mean24 above 8.45 AND htBleed__mean24 high AND W32__mean24 NOT high | -0.332 |
| speed (2) | Nc above 9080 | -0.376 |
| age (2) | flights above 114 AND flights NOT high | -0.559 |
| age & pressure | flights NOT above 114 AND Ps30 NOT high | -1.055 |
| temperature (2) | T24__mean24 above 643 | -0.406 |
| pressure (2) | Ps30 high AND P30 NOT high AND P30 NOT above 553 | -0.178 |

**engines_fd003**

| group | formula | coefficient |
|---|---|---|
| age | flights NOT above 118 | +0.079 |
| flight | altitude high AND altitude NOT above 0.00325 AND mach NOT above 5e-05 | -0.006 |
| temperature | T30__mean24 NOT high | +0.754 |
| pressure | P30 NOT above 560 AND Ps30 NOT high | +0.352 |
| speed | Nf NOT high AND Nc NOT high AND NRf NOT high | -0.127 |
| flow | phi NOT above 528 AND htBleed__mean24 NOT high | -0.322 |
| flow (2) | phi above 528 AND BPR__mean24 above 8.46 AND htBleed high | -0.758 |
| age (2) | flights above 118 AND flights NOT high | -0.372 |
| speed (2) | Nc high | -0.568 |
| temperature (2) | T50 above 1410 | -0.136 |
| temperature (3) | T24 above 643 | -0.160 |
| speed (3) | Nc NOT above 9080 AND NRf NOT high AND NRc NOT above 8160 | +0.377 |
