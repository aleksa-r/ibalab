# E30_combined_confirmation (confirmation)

E30 on the hold-out: the combination chosen in development next to the readable set-up.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.none | 0.1113 |  | 1 |  | 2 |
| off.none | 0.1283 |  | 1 |  | 1 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| off.grow3 | 0.2843 |  | 1 | 843.0 | 27 |
| off.none | 0.3789 |  | 1 | 704.0 | 10 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| off.grow3_cross2 | 1.4466 |  | 1 | 11.0 | 2 |
| off.none | 1.4663 |  | 1 | 7.0 | 2 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| off.grow3 | 0.3764 |  | 1 | 9.0 | 1 |
| off.none | 0.3764 |  | 1 | 9.0 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| off.grow3_cross2 | 2.1350 | 0.0240 | 3 | 25.0 | 16 |
| off.none | 2.3281 | 0.0293 | 3 | 19.7 | 15 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| off.grow3 | 0.2006 | 0.0014 | 3 | 18.0 | 80 |
| off.none | 0.2007 | 0.0013 | 3 | 17.3 | 81 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.none | 0.0553 |  | 1 | 6.0 | 0 |
| off.none | 0.0596 |  | 1 | 5.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3_cross2 | 0.3614 |  | 1 | 9.0 | 0 |
| off.none | 0.3637 |  | 1 | 6.0 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| off.none | 3.6366 | 0.0236 | 3 | 7.0 | 2 |
