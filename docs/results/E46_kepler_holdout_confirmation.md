# E46_kepler_holdout (confirmation)

Each model's setting chosen on the development stars, fitted on all of them and scored once on the held-out stars.

## kepler — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| ebm.default.raw | 0.3627 |  | 1 |  | 15 |
| iba.G04.C1 | 0.3925 |  | 1 | 24.0 | 4 |
| lasso.C0.2.raw | 0.4437 |  | 1 |  | 2 |
| lightgbm.nl31_lr0.03_n200.raw | 0.3139 |  | 1 |  | 2 |
| linear.C10.raw | 0.4362 |  | 1 |  | 0 |
