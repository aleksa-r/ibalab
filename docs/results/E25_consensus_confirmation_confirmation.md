# E25_consensus_confirmation (confirmation)

E25 on the hold-out: one formula against the consensus formula.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.1279 |  | 1 |  | 3 |
| readable.single | 0.1278 |  | 1 |  | 2 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.4501 |  | 1 |  | 58 |
| readable.single | 0.5121 |  | 1 |  | 24 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 1.4663 |  | 1 | 7.0 | 4 |
| readable.single | 1.4663 |  | 1 | 7.0 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.3764 |  | 1 | 9.0 | 3 |
| readable.single | 0.3761 |  | 1 | 9.0 | 0 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 2.3708 | 0.0209 | 3 |  | 54 |
| readable.single | 2.3281 | 0.0293 | 3 | 19.7 | 27 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.2021 | 0.0007 | 3 |  | 394 |
| readable.single | 0.2008 | 0.0012 | 3 | 17.3 | 132 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.0594 |  | 1 | 5.0 | 1 |
| readable.single | 0.0594 |  | 1 | 5.0 | 1 |

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.3125 |  | 1 | 16.0 | 6 |
| readable.single | 0.3861 |  | 1 | 17.0 | 2 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.3637 |  | 1 | 6.0 | 0 |
| readable.single | 0.3637 |  | 1 | 6.0 | 1 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 3.6611 | 0.0557 | 3 | 8.3 | 25 |
| readable.single | 3.6366 | 0.0236 | 3 | 7.0 | 4 |
