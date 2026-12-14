# E20_search_space (development)

Stage B2: does another search algorithm (particle swarm, differential evolution), a wider search space (two statements per group) or 'about' attributes on binary tasks improve the readable set-up chosen in E10, on the same development splits?

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 0.1129 | 0.0025 | 3 |  | 144 |
| c_abc_wide | 0.1148 | 0.0074 | 3 |  | 322 |
| c_de | 0.1138 | 0.0053 | 3 |  | 159 |
| c_de_wide | 0.1135 | 0.0020 | 3 |  | 339 |
| c_pso | 0.1120 | 0.0026 | 3 |  | 61 |
| c_pso_wide | 0.1107 | 0.0092 | 3 |  | 306 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 0.1953 | 0.0112 | 3 |  | 351 |
| c_abc_wide | 0.1717 | 0.0157 | 3 |  | 740 |
| c_de | 0.2028 | 0.0100 | 3 |  | 379 |
| c_de_wide | 0.2021 | 0.0211 | 3 |  | 989 |
| c_pso | 0.1890 | 0.0080 | 3 |  | 368 |
| c_pso_wide | 0.1831 | 0.0185 | 3 |  | 841 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 1.8752 | 0.0292 | 3 | 5.4 | 6 |
| c_abc_wide | 1.8876 | 0.0570 | 3 | 7.6 | 12 |
| c_de | 1.8747 | 0.0264 | 3 | 7.2 | 7 |
| c_de_wide | 1.9087 | 0.0128 | 3 | 15.2 | 15 |
| c_pso | 1.8966 | 0.0149 | 3 | 6.4 | 7 |
| c_pso_wide | 1.9764 | 0.1619 | 3 | 11.2 | 15 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 0.3455 | 0.0018 | 3 | 8.8 | 21 |
| c_abc_wide | 0.3475 | 0.0071 | 3 | 9.9 | 49 |
| c_about | 0.3438 |  | 1 | 10.5 | 1 |
| c_about_log | 0.3686 |  | 1 | 10.5 | 1 |
| c_de | 0.3446 | 0.0096 | 3 | 12.1 | 21 |
| c_de_wide | 0.3422 | 0.0021 | 3 | 12.4 | 88 |
| c_pso | 0.3435 | 0.0049 | 3 | 10.0 | 22 |
| c_pso_wide | 0.3431 | 0.0038 | 3 | 11.9 | 54 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 2.4957 | 0.0135 | 3 | 9.4 | 24 |
| c_abc_wide | 2.4661 | 0.0057 | 3 | 13.0 | 88 |
| c_de | 2.4990 | 0.0118 | 3 | 11.1 | 24 |
| c_de_wide | 2.4481 | 0.0105 | 3 | 20.8 | 182 |
| c_pso | 2.4974 | 0.0119 | 3 | 10.4 | 25 |
| c_pso_wide | 2.4385 | 0.0055 | 3 | 19.1 | 198 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 0.1907 | 0.0022 | 3 | 8.6 | 89 |
| c_abc_wide | 0.1885 | 0.0015 | 3 | 12.0 | 460 |
| c_about | 0.1971 | 0.0013 | 3 |  | 77 |
| c_about_log | 0.2018 | 0.0091 | 3 |  | 76 |
| c_de | 0.1921 | 0.0053 | 3 | 10.9 | 172 |
| c_de_wide | 0.1846 | 0.0021 | 3 | 18.6 | 474 |
| c_pso | 0.1901 | 0.0032 | 3 | 10.3 | 140 |
| c_pso_wide | 0.1861 | 0.0028 | 3 | 15.5 | 491 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 0.0402 | 0.0071 | 3 |  | 20 |
| c_abc_wide | 0.0418 | 0.0036 | 3 |  | 46 |
| c_about | 0.1015 |  | 1 |  | 0 |
| c_about_log | 0.0504 |  | 1 |  | 0 |
| c_de | 0.0387 | 0.0030 | 3 |  | 20 |
| c_de_wide | 0.0396 | 0.0041 | 3 |  | 56 |
| c_pso | 0.0576 | 0.0339 | 3 |  | 11 |
| c_pso_wide | 0.0536 | 0.0264 | 3 |  | 47 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 0.6585 | 0.0007 | 3 |  | 18 |
| c_abc_wide | 0.6593 | 0.0081 | 3 |  | 42 |
| c_about | 0.4051 |  | 1 |  | 1 |
| c_about_log | 0.4960 |  | 1 |  | 1 |
| c_de | 0.6645 | 0.0097 | 3 |  | 13 |
| c_de_wide | 0.6722 | 0.0123 | 3 |  | 49 |
| c_pso | 0.6416 | 0.0603 | 3 |  | 3 |
| c_pso_wide | 0.6717 | 0.0116 | 3 |  | 15 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| c_abc | 2.9016 | 0.0176 | 3 |  | 6 |
| c_abc_wide | 2.8576 | 0.0071 | 3 |  | 12 |
| c_de | 2.9166 | 0.0567 | 3 |  | 6 |
| c_de_wide | 2.8966 | 0.0389 | 3 |  | 12 |
| c_pso | 2.9284 | 0.0478 | 3 |  | 5 |
| c_pso_wide | 2.8962 | 0.0211 | 3 |  | 17 |

## Paired comparison against `c_abc` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| ett_change | c_abc_wide | 10361 | +0.04811 | +1.37 | [+0.00267, +0.09591] | 0.051 | 0.758 |
| ett_change | c_de | 10361 | -0.00223 | -0.06 | [-0.02778, +0.02536] | 0.874 | 0.966 |
| ett_change | c_de_wide | 10361 | +0.12633 | +3.59 | [+0.02446, +0.24132] | 0.021 | 0.300 |
| ett_change | c_pso | 10361 | +0.08013 | +2.28 | [+0.03534, +0.12662] | 0.001 | 0.671 |
| ett_change | c_pso_wide | 10361 | +0.40671 | +11.56 | [+0.31253, +0.51267] | 0.000 | 0.574 |
| ett_rise | c_abc_wide | 10361 | +0.00205 | +0.59 | [-0.00038, +0.00457] | 0.101 | 0.293 |
| ett_rise | c_about | 10361 | -0.00165 | -0.48 | [-0.00651, +0.00326] | 0.523 | 0.918 |
| ett_rise | c_about_log | 10361 | +0.02314 | +6.70 | [+0.01254, +0.03356] | 0.000 | 0.549 |
| ett_rise | c_de | 10361 | -0.00086 | -0.25 | [-0.00318, +0.00164] | 0.493 | 0.897 |
| ett_rise | c_de_wide | 10361 | -0.00324 | -0.94 | [-0.00578, -0.00056] | 0.019 | 0.725 |
| ett_rise | c_pso | 10361 | -0.00195 | -0.56 | [-0.00645, +0.00265] | 0.425 | 0.853 |
| ett_rise | c_pso_wide | 10361 | -0.00239 | -0.69 | [-0.00471, +0.00016] | 0.064 | 0.593 |
| jena_change | c_abc_wide | 41671 | -0.14715 | -2.36 | [-0.18494, -0.11323] | 0.000 | 0.029 |
| jena_change | c_de | 41671 | +0.01655 | +0.27 | [-0.01863, +0.05150] | 0.360 | 0.840 |
| jena_change | c_de_wide | 41671 | -0.23542 | -3.78 | [-0.28940, -0.18636] | 0.000 | 0.030 |
| jena_change | c_pso | 41671 | +0.00847 | +0.14 | [-0.03077, +0.04511] | 0.664 | 0.900 |
| jena_change | c_pso_wide | 41671 | -0.28217 | -4.53 | [-0.33715, -0.23136] | 0.000 | 0.029 |
| jena_frost | c_abc_wide | 41671 | -0.00222 | -1.17 | [-0.00488, +0.00055] | 0.110 | 0.722 |
| jena_frost | c_de | 41671 | +0.00137 | +0.72 | [-0.00018, +0.00287] | 0.090 | 0.557 |
| jena_frost | c_de_wide | 41671 | -0.00608 | -3.19 | [-0.00825, -0.00380] | 0.000 | 0.123 |
| jena_frost | c_pso | 41671 | -0.00063 | -0.33 | [-0.00235, +0.00106] | 0.483 | 0.722 |
| jena_frost | c_pso_wide | 41671 | -0.00461 | -2.42 | [-0.00685, -0.00236] | 0.000 | 0.320 |

## Formulas of `c_abc` (final split)

**ett_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 NOT high | +0.195 |
| middle_voltage_load | MULL__z24 high AND MUFL NOT high | +0.224 |
| low_voltage_load | LUFL__z24 NOT high | -0.249 |
| oil_temperature | OT__z24 NOT high | +0.539 |
| calendar | hour_sin__lag1 NOT high | -0.968 |

**ett_rise**

| group | formula | coefficient |
|---|---|---|
| around_MUFL | MUFL__diff1 NOT high | +0.187 |
| around_HULL | HULL__z24 high | +0.318 |
| around_LUFL | LULL high | +0.070 |
| around_OT | OT__z24 NOT high | +0.512 |
| around_hour_sin | hour_sin high AND hour_sin__z24 high AND hour_sin__diff1 NOT high | +0.976 |
| around_season_sin | season_sin high AND season_sin__z24 NOT high | +0.224 |

**jena_change**

| group | formula | coefficient |
|---|---|---|
| around_h2o_conc | T_potential__diff1 high AND vp_max NOT high | +1.148 |
| around_hour_sin | hour_sin high AND pressure NOT high | -0.784 |
| around_rel_humidity | rel_humidity high AND vp_deficit NOT high | +1.129 |
| around_wind_gust | hour_cos__diff1 NOT high | +2.955 |
| around_wind_x | wind_y high AND wind_x NOT high | +0.601 |
| around_season_cos | season_cos high | -1.244 |

**jena_frost**

| group | formula | coefficient |
|---|---|---|
| around_h2o_conc | h2o_conc NOT high | +5.808 |
| around_rel_humidity | vp_deficit NOT high AND vp_deficit__std24 NOT high | +1.463 |
| around_wind_speed | wind_gust high AND wind_gust__std24 NOT high | -0.433 |
| around_wind_x | wind_x high AND wind_y__std24 NOT high | +0.417 |
| around_hour_sin | hour_sin high | -0.243 |
| around_hour_cos | hour_cos high | -0.284 |
| around_season_sin | season_sin__z24 high | +0.327 |
