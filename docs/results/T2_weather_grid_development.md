# T2_weather_grid (development)

Study 2, L3 on weather: a small grid of IBA set-ups (rank or min-max attributes x two or sqrt(n) literals x the fixed or automatically chosen transformations) on each target's development splits; the best set-up per target is confirmed as L3_tuned.

## beijing_change_Changping — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.8599 |  | 1 | 8.8 | 9 |
| minmax.L2.fixed | 2.9488 |  | 1 | 9.0 | 3 |
| minmax.sqrt.auto | 2.8595 |  | 1 | 8.0 | 9 |
| minmax.sqrt.fixed | 2.9388 |  | 1 | 8.0 | 3 |
| rank.L2.auto | 2.8367 |  | 1 | 8.0 | 12 |
| rank.L2.fixed | 2.9295 |  | 1 | 9.0 | 4 |
| rank.sqrt.auto | 2.8367 |  | 1 | 8.0 | 11 |
| rank.sqrt.fixed | 2.8913 |  | 1 | 8.0 | 3 |

## beijing_change_Dingling — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.8678 |  | 1 | 9.8 | 8 |
| minmax.L2.fixed | 2.9602 |  | 1 | 9.5 | 1 |
| minmax.sqrt.auto | 2.8676 |  | 1 | 9.0 | 8 |
| minmax.sqrt.fixed | 2.9497 |  | 1 | 8.8 | 1 |
| rank.L2.auto | 2.8529 |  | 1 | 8.0 | 10 |
| rank.L2.fixed | 2.9311 |  | 1 | 9.8 | 2 |
| rank.sqrt.auto | 2.8529 |  | 1 | 8.0 | 10 |
| rank.sqrt.fixed | 2.9028 |  | 1 | 8.8 | 2 |

## beijing_change_Dongsi — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.9497 |  | 1 | 8.5 | 7 |
| minmax.L2.fixed | 3.0315 |  | 1 | 10.0 | 1 |
| minmax.sqrt.auto | 2.9487 |  | 1 | 8.2 | 8 |
| minmax.sqrt.fixed | 3.0190 |  | 1 | 8.0 | 1 |
| rank.L2.auto | 2.9077 |  | 1 | 8.0 | 10 |
| rank.L2.fixed | 2.9655 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 2.9077 |  | 1 | 8.0 | 10 |
| rank.sqrt.fixed | 2.9242 |  | 1 | 8.0 | 2 |

## beijing_change_Guanyuan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 3.0786 |  | 1 | 8.2 | 8 |
| minmax.L2.fixed | 3.1399 |  | 1 | 10.0 | 1 |
| minmax.sqrt.auto | 3.0786 |  | 1 | 8.2 | 8 |
| minmax.sqrt.fixed | 3.3178 |  | 1 | 8.0 | 1 |
| rank.L2.auto | 3.0282 |  | 1 | 8.0 | 10 |
| rank.L2.fixed | 3.1244 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 3.0282 |  | 1 | 8.0 | 10 |
| rank.sqrt.fixed | 3.1175 |  | 1 | 8.0 | 2 |

## beijing_change_Gucheng — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.9067 |  | 1 | 9.0 | 8 |
| minmax.L2.fixed | 3.0242 |  | 1 | 9.8 | 1 |
| minmax.sqrt.auto | 2.8995 |  | 1 | 9.5 | 9 |
| minmax.sqrt.fixed | 3.1353 |  | 1 | 8.2 | 1 |
| rank.L2.auto | 2.8895 |  | 1 | 8.2 | 10 |
| rank.L2.fixed | 2.9934 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 2.9039 |  | 1 | 8.5 | 10 |
| rank.sqrt.fixed | 2.9766 |  | 1 | 8.0 | 2 |

## beijing_change_Huairou — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 3.1975 |  | 1 | 9.0 | 8 |
| minmax.L2.fixed | 3.3179 |  | 1 | 9.2 | 1 |
| minmax.sqrt.auto | 3.1981 |  | 1 | 9.2 | 9 |
| minmax.sqrt.fixed | 3.5581 |  | 1 | 7.5 | 1 |
| rank.L2.auto | 3.2401 |  | 1 | 8.2 | 10 |
| rank.L2.fixed | 3.3936 |  | 1 | 9.2 | 2 |
| rank.sqrt.auto | 3.2414 |  | 1 | 8.5 | 10 |
| rank.sqrt.fixed | 3.3734 |  | 1 | 8.5 | 2 |

## beijing_change_Nongzhanguan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.9357 |  | 1 | 8.8 | 8 |
| minmax.L2.fixed | 3.0201 |  | 1 | 9.0 | 1 |
| minmax.sqrt.auto | 2.9310 |  | 1 | 9.0 | 8 |
| minmax.sqrt.fixed | 3.0087 |  | 1 | 7.0 | 1 |
| rank.L2.auto | 2.8826 |  | 1 | 8.8 | 10 |
| rank.L2.fixed | 2.9564 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 2.8826 |  | 1 | 8.8 | 10 |
| rank.sqrt.fixed | 2.9162 |  | 1 | 8.0 | 2 |

## beijing_change_Shunyi — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.8769 |  | 1 | 9.2 | 8 |
| minmax.L2.fixed | 2.9750 |  | 1 | 9.5 | 1 |
| minmax.sqrt.auto | 2.8768 |  | 1 | 9.0 | 8 |
| minmax.sqrt.fixed | 3.1352 |  | 1 | 7.8 | 1 |
| rank.L2.auto | 2.8642 |  | 1 | 8.0 | 10 |
| rank.L2.fixed | 2.9611 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 2.8642 |  | 1 | 8.0 | 10 |
| rank.sqrt.fixed | 2.9384 |  | 1 | 8.0 | 2 |

## beijing_change_Tiantan — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 2.9385 |  | 1 | 9.0 | 8 |
| minmax.L2.fixed | 3.0212 |  | 1 | 9.0 | 1 |
| minmax.sqrt.auto | 2.9322 |  | 1 | 9.5 | 8 |
| minmax.sqrt.fixed | 3.0103 |  | 1 | 7.0 | 1 |
| rank.L2.auto | 2.8753 |  | 1 | 9.0 | 10 |
| rank.L2.fixed | 2.9599 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 2.8753 |  | 1 | 9.0 | 11 |
| rank.sqrt.fixed | 2.9213 |  | 1 | 8.0 | 2 |

## beijing_change_Wanliu — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 3.1575 |  | 1 | 8.2 | 8 |
| minmax.L2.fixed | 3.2649 |  | 1 | 9.8 | 1 |
| minmax.sqrt.auto | 3.1575 |  | 1 | 8.2 | 8 |
| minmax.sqrt.fixed | 3.4242 |  | 1 | 8.0 | 1 |
| rank.L2.auto | 3.1583 |  | 1 | 8.2 | 10 |
| rank.L2.fixed | 3.2464 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 3.1852 |  | 1 | 8.5 | 10 |
| rank.sqrt.fixed | 3.2215 |  | 1 | 8.0 | 2 |

## beijing_change_Wanshouxigong — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 3.0181 |  | 1 | 8.2 | 8 |
| minmax.L2.fixed | 3.2202 |  | 1 | 8.8 | 1 |
| minmax.sqrt.auto | 3.0181 |  | 1 | 8.2 | 8 |
| minmax.sqrt.fixed | 3.2196 |  | 1 | 7.8 | 1 |
| rank.L2.auto | 2.9855 |  | 1 | 8.0 | 10 |
| rank.L2.fixed | 3.0627 |  | 1 | 9.0 | 2 |
| rank.sqrt.auto | 2.9855 |  | 1 | 8.0 | 10 |
| rank.sqrt.fixed | 3.0574 |  | 1 | 8.0 | 2 |

## beijing_frost_Changping — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1141 |  | 1 | 8.8 | 6 |
| minmax.L2.fixed | 0.1179 |  | 1 | 8.8 | 0 |
| minmax.sqrt.auto | 0.1138 |  | 1 | 9.8 | 7 |
| minmax.sqrt.fixed | 0.1182 |  | 1 | 9.8 | 0 |
| rank.L2.auto | 0.1144 |  | 1 | 8.8 | 8 |
| rank.L2.fixed | 0.1181 |  | 1 | 8.5 | 1 |
| rank.sqrt.auto | 0.1144 |  | 1 | 8.8 | 9 |
| rank.sqrt.fixed | 0.1179 |  | 1 | 8.8 | 1 |

## beijing_frost_Dingling — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1140 |  | 1 | 8.8 | 6 |
| minmax.L2.fixed | 0.1176 |  | 1 | 8.8 | 0 |
| minmax.sqrt.auto | 0.1152 |  | 1 | 9.8 | 7 |
| minmax.sqrt.fixed | 0.1178 |  | 1 | 9.8 | 0 |
| rank.L2.auto | 0.1144 |  | 1 | 8.8 | 8 |
| rank.L2.fixed | 0.1180 |  | 1 | 8.5 | 1 |
| rank.sqrt.auto | 0.1142 |  | 1 | 8.8 | 9 |
| rank.sqrt.fixed | 0.1181 |  | 1 | 8.8 | 1 |

## beijing_frost_Dongsi — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0837 |  | 1 | 8.0 | 6 |
| minmax.L2.fixed | 0.0822 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.0837 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.0822 |  | 1 | 9.0 | 0 |
| rank.L2.auto | 0.0833 |  | 1 | 8.5 | 8 |
| rank.L2.fixed | 0.0850 |  | 1 | 8.0 | 1 |
| rank.sqrt.auto | 0.0833 |  | 1 | 8.5 | 9 |
| rank.sqrt.fixed | 0.0843 |  | 1 | 9.0 | 1 |

## beijing_frost_Guanyuan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0861 |  | 1 | 8.0 | 6 |
| minmax.L2.fixed | 0.0853 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.0862 |  | 1 | 8.2 | 6 |
| minmax.sqrt.fixed | 0.0854 |  | 1 | 9.0 | 0 |
| rank.L2.auto | 0.0915 |  | 1 | 9.8 | 8 |
| rank.L2.fixed | 0.0899 |  | 1 | 8.8 | 1 |
| rank.sqrt.auto | 0.0916 |  | 1 | 9.0 | 9 |
| rank.sqrt.fixed | 0.0890 |  | 1 | 9.2 | 1 |

## beijing_frost_Gucheng — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0995 |  | 1 | 7.5 | 5 |
| minmax.L2.fixed | 0.0995 |  | 1 | 9.0 | 0 |
| minmax.sqrt.auto | 0.1003 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.0996 |  | 1 | 10.0 | 0 |
| rank.L2.auto | 0.1084 |  | 1 | 8.0 | 8 |
| rank.L2.fixed | 0.1022 |  | 1 | 8.2 | 1 |
| rank.sqrt.auto | 0.1084 |  | 1 | 8.0 | 9 |
| rank.sqrt.fixed | 0.1031 |  | 1 | 9.0 | 1 |

## beijing_frost_Huairou — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0807 |  | 1 | 8.8 | 5 |
| minmax.L2.fixed | 0.0819 |  | 1 | 8.5 | 0 |
| minmax.sqrt.auto | 0.0813 |  | 1 | 9.8 | 6 |
| minmax.sqrt.fixed | 0.0818 |  | 1 | 9.5 | 0 |
| rank.L2.auto | 0.0868 |  | 1 | 10.0 | 8 |
| rank.L2.fixed | 0.0860 |  | 1 | 9.0 | 1 |
| rank.sqrt.auto | 0.0843 |  | 1 | 9.2 | 9 |
| rank.sqrt.fixed | 0.0854 |  | 1 | 9.5 | 1 |

## beijing_frost_Nongzhanguan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0838 |  | 1 | 8.0 | 6 |
| minmax.L2.fixed | 0.0822 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.0838 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.0824 |  | 1 | 9.0 | 0 |
| rank.L2.auto | 0.0839 |  | 1 | 9.0 | 8 |
| rank.L2.fixed | 0.0844 |  | 1 | 8.0 | 1 |
| rank.sqrt.auto | 0.0839 |  | 1 | 9.0 | 9 |
| rank.sqrt.fixed | 0.0841 |  | 1 | 8.5 | 1 |

## beijing_frost_Shunyi — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0898 |  | 1 | 8.0 | 5 |
| minmax.L2.fixed | 0.0878 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.0898 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.0878 |  | 1 | 9.0 | 0 |
| rank.L2.auto | 0.0892 |  | 1 | 9.0 | 8 |
| rank.L2.fixed | 0.0898 |  | 1 | 8.0 | 1 |
| rank.sqrt.auto | 0.0892 |  | 1 | 9.0 | 9 |
| rank.sqrt.fixed | 0.0901 |  | 1 | 8.8 | 1 |

## beijing_frost_Tiantan — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0837 |  | 1 | 8.0 | 6 |
| minmax.L2.fixed | 0.0820 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.0837 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.0821 |  | 1 | 9.0 | 0 |
| rank.L2.auto | 0.0828 |  | 1 | 9.0 | 8 |
| rank.L2.fixed | 0.0844 |  | 1 | 8.0 | 1 |
| rank.sqrt.auto | 0.0828 |  | 1 | 9.0 | 9 |
| rank.sqrt.fixed | 0.0843 |  | 1 | 8.2 | 1 |

## beijing_frost_Wanliu — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0873 |  | 1 | 7.5 | 6 |
| minmax.L2.fixed | 0.0861 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.0873 |  | 1 | 7.5 | 6 |
| minmax.sqrt.fixed | 0.0864 |  | 1 | 9.0 | 0 |
| rank.L2.auto | 0.0954 |  | 1 | 9.8 | 8 |
| rank.L2.fixed | 0.0913 |  | 1 | 9.0 | 1 |
| rank.sqrt.auto | 0.0916 |  | 1 | 9.0 | 9 |
| rank.sqrt.fixed | 0.0909 |  | 1 | 9.2 | 1 |

## beijing_frost_Wanshouxigong — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0931 |  | 1 | 8.0 | 5 |
| minmax.L2.fixed | 0.0905 |  | 1 | 9.0 | 0 |
| minmax.sqrt.auto | 0.0931 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.0906 |  | 1 | 10.0 | 0 |
| rank.L2.auto | 0.0990 |  | 1 | 9.0 | 8 |
| rank.L2.fixed | 0.0943 |  | 1 | 9.0 | 1 |
| rank.sqrt.auto | 0.0976 |  | 1 | 8.5 | 8 |
| rank.sqrt.fixed | 0.0943 |  | 1 | 9.0 | 1 |
