# T3_energy_grid (development)

Study 2, L3 on energy: a small grid of IBA set-ups (rank or min-max attributes x two or sqrt(n) literals x the fixed or automatically chosen transformations) on each target's development splits; the best set-up per target is confirmed as L3_tuned.

## etth2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 3.7112 |  | 1 | 8.8 | 4 |
| minmax.L2.fixed | 3.9736 |  | 1 | 7.0 | 2 |
| minmax.sqrt.auto | 3.7948 |  | 1 | 7.8 | 4 |
| minmax.sqrt.fixed | 3.9736 |  | 1 | 7.0 | 2 |
| rank.L2.auto | 3.7511 |  | 1 | 6.5 | 5 |
| rank.L2.fixed | 3.9682 |  | 1 | 6.5 | 2 |
| rank.sqrt.auto | 3.8293 |  | 1 | 5.5 | 5 |
| rank.sqrt.fixed | 4.0123 |  | 1 | 5.5 | 2 |

## etth2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.2348 |  | 1 | 9.0 | 2 |
| minmax.L2.fixed | 0.2310 |  | 1 | 8.0 | 0 |
| minmax.sqrt.auto | 0.2293 |  | 1 | 8.0 | 2 |
| minmax.sqrt.fixed | 0.2310 |  | 1 | 8.0 | 0 |
| rank.L2.auto | 0.2463 |  | 1 | 6.8 | 3 |
| rank.L2.fixed | 0.2424 |  | 1 | 7.0 | 0 |
| rank.sqrt.auto | 0.2462 |  | 1 | 5.8 | 3 |
| rank.sqrt.fixed | 0.2424 |  | 1 | 7.0 | 0 |

## ettm2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 3.7032 |  | 1 | 8.8 | 9 |
| minmax.L2.fixed | 3.9446 |  | 1 | 7.2 | 1 |
| minmax.sqrt.auto | 3.7892 |  | 1 | 7.8 | 9 |
| minmax.sqrt.fixed | 3.9446 |  | 1 | 7.2 | 1 |
| rank.L2.auto | 3.7171 |  | 1 | 6.5 | 11 |
| rank.L2.fixed | 3.9513 |  | 1 | 6.5 | 2 |
| rank.sqrt.auto | 3.8123 |  | 1 | 5.5 | 11 |
| rank.sqrt.fixed | 3.9946 |  | 1 | 5.5 | 2 |

## ettm2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.2296 |  | 1 | 9.0 | 7 |
| minmax.L2.fixed | 0.2223 |  | 1 | 8.0 | 1 |
| minmax.sqrt.auto | 0.2277 |  | 1 | 8.0 | 6 |
| minmax.sqrt.fixed | 0.2223 |  | 1 | 8.0 | 1 |
| rank.L2.auto | 0.2487 |  | 1 | 7.5 | 10 |
| rank.L2.fixed | 0.2428 |  | 1 | 7.5 | 2 |
| rank.sqrt.auto | 0.2483 |  | 1 | 6.5 | 9 |
| rank.sqrt.fixed | 0.2428 |  | 1 | 7.5 | 2 |
