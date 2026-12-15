# E23_estimator_tuning_confirmation (confirmation)

E23 on the hold-out: each IBA set-up with the setting of its model on top chosen in development, next to the setting used so far.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.default | 0.1278 |  | 1 |  | 2 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.default | 0.5121 |  | 1 |  | 24 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.d3_lr0.03_n200 | 1.4781 |  | 1 | 14.0 | 1 |
| overall.default | 1.5312 |  | 1 | 14.0 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.C10 | 0.3654 |  | 1 | 18.0 | 0 |
| overall.default | 0.3654 |  | 1 | 18.0 | 0 |
| readable.default | 0.3761 |  | 1 | 9.0 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.default | 1.7528 |  | 1 | 19.0 | 3 |
| overall.nl31_lr0.03_n600 | 1.7086 |  | 1 | 19.0 | 6 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.C10 | 0.2007 | 0.0013 | 3 |  | 85 |
| readable.default | 0.2008 | 0.0012 | 3 | 17.3 | 132 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.d3_lr0.1_n200 | 0.1185 |  | 1 | 5.0 | 0 |
| overall.default | 0.1039 |  | 1 | 5.0 | 0 |
| readable.C10 | 0.0596 |  | 1 | 5.0 | 0 |
| readable.default | 0.0594 |  | 1 | 5.0 | 1 |

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.default | 0.4502 |  | 1 | 13.0 | 5 |
| readable.C0.1 | 0.3864 |  | 1 | 17.0 | 2 |
| readable.default | 0.3861 |  | 1 | 17.0 | 2 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.default | 0.3982 |  | 1 | 12.0 | 0 |
| overall.nl31_lr0.1_n600 | 0.3956 |  | 1 | 12.0 | 1 |
| readable.C0.1 | 0.3637 |  | 1 | 6.0 | 0 |
| readable.default | 0.3637 |  | 1 | 6.0 | 1 |
