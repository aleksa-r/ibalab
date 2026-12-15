# T4_industrial_grid (development)

Study 2, L3 on industrial: a small grid of IBA set-ups (rank or min-max attributes x two or sqrt(n) literals x the fixed or automatically chosen transformations) on each target's development splits; the best set-up per target is confirmed as L3_tuned.

## skab_other — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.7488 |  | 1 | 5.8 | 1 |
| minmax.L2.fixed | 0.6695 |  | 1 | 6.0 | 0 |
| minmax.sqrt.auto | 0.7488 |  | 1 | 5.8 | 1 |
| minmax.sqrt.fixed | 0.6695 |  | 1 | 6.0 | 0 |
| rank.L2.auto | 0.5502 |  | 1 | 6.8 | 1 |
| rank.L2.fixed | 0.5029 |  | 1 | 6.0 | 0 |
| rank.sqrt.auto | 0.5502 |  | 1 | 6.8 | 1 |
| rank.sqrt.fixed | 0.5029 |  | 1 | 6.0 | 0 |

## skab_valve2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.9345 |  | 1 | 6.0 | 2 |
| minmax.L2.fixed | 0.9392 |  | 1 | 7.0 | 2 |
| minmax.sqrt.auto | 0.9345 |  | 1 | 6.0 | 2 |
| minmax.sqrt.fixed | 0.9392 |  | 1 | 7.0 | 2 |
| rank.L2.auto | 0.9238 |  | 1 | 6.7 | 2 |
| rank.L2.fixed | 0.9218 |  | 1 | 6.7 | 2 |
| rank.sqrt.auto | 0.9238 |  | 1 | 6.7 | 2 |
| rank.sqrt.fixed | 0.9218 |  | 1 | 6.7 | 2 |
