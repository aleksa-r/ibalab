# E27_statement_growth (development)

Do more statements than one conjunction per group help? Each confirmed readable set-up as it is, grown by up to three statements chosen on the residual (within groups, or also across groups), or replaced by up to ten statements read off a lasso path over many candidate statements; development splits only.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 0.1045 |  | 1 |  | 26 |
| grow3_cross2 | 0.1043 |  | 1 |  | 28 |
| readable | 0.1010 |  | 1 |  | 4 |
| sparse10 | 0.1132 |  | 1 |  | 27 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 0.1460 |  | 1 | 845.2 | 88 |
| grow3_cross2 | 0.1587 |  | 1 | 841.5 | 94 |
| readable | 0.1631 |  | 1 |  | 32 |
| sparse10 | 0.3557 |  | 1 | 284.0 | 138 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 1.8245 |  | 1 | 11.0 | 5 |
| grow3_cross2 | 1.8085 |  | 1 | 10.8 | 4 |
| readable | 1.8565 |  | 1 | 7.0 | 2 |
| sparse10 | 1.9297 |  | 1 | 19.0 | 4 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 0.3361 |  | 1 | 13.2 | 3 |
| grow3_cross2 | 0.3374 |  | 1 | 13.8 | 3 |
| readable | 0.3457 |  | 1 | 9.5 | 2 |
| sparse10 | 0.3563 |  | 1 | 24.2 | 4 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 2.4266 | 0.0135 | 3 | 20.0 | 35 |
| grow3_cross2 | 2.2772 | 0.0134 | 3 | 24.2 | 36 |
| readable | 2.4385 | 0.0055 | 3 | 19.1 | 198 |
| sparse10 | 2.4829 |  | 1 | 19.2 | 5 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 0.1845 | 0.0021 | 3 | 18.8 | 176 |
| grow3_cross2 | 0.1845 | 0.0021 | 3 | 18.8 | 176 |
| readable | 0.1846 | 0.0020 | 3 |  | 175 |
| sparse10 | 0.2002 |  | 1 | 18.8 | 16 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 0.0341 |  | 1 | 10.2 | 2 |
| grow3_cross2 | 0.0451 |  | 1 | 9.8 | 2 |
| readable | 0.0326 |  | 1 | 5.0 | 0 |
| sparse10 | 0.0474 |  | 1 | 24.2 | 1 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 0.7407 |  | 1 | 8.2 | 2 |
| grow3_cross2 | 0.7480 |  | 1 | 9.0 | 1 |
| readable | 0.6873 |  | 1 | 5.5 | 2 |
| sparse10 | 0.7454 |  | 1 | 17.8 | 1 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| grow3 | 2.8652 | 0.0047 | 3 | 8.9 | 6 |
| grow3_cross2 | 2.8675 | 0.0027 | 3 | 9.8 | 6 |
| readable | 2.8576 | 0.0071 | 3 | 8.6 | 18 |
| sparse10 | 3.6464 |  | 1 | 17.8 | 1 |
