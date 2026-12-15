# E25_consensus (development)

Do consensus formulas make the explanation more stable? Each readable set-up with its formula chosen once on all training rows, or as the vote of formulas chosen on five parts of the training rows (each leaving a fifth out, whole blocks and periods kept), keeping literals chosen on at least three; literal stability across development splits and seeds, and accuracy.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.1076 |  | 1 |  | 8 |
| readable.single | 0.1075 |  | 1 |  | 1 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.1674 |  | 1 |  | 152 |
| readable.single | 0.1710 |  | 1 |  | 28 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 1.8565 |  | 1 | 7.0 | 7 |
| readable.single | 1.8565 |  | 1 | 7.0 | 2 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.3456 |  | 1 | 8.5 | 4 |
| readable.single | 0.3412 |  | 1 | 10.0 | 1 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 2.4957 | 0.0241 | 3 |  | 120 |
| readable.single | 2.4385 | 0.0055 | 3 | 19.1 | 198 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.1953 | 0.0053 | 3 |  | 690 |
| readable.single | 0.1846 | 0.0021 | 3 | 18.6 | 474 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.0336 |  | 1 | 4.8 | 1 |
| readable.single | 0.0330 |  | 1 | 5.0 | 1 |

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.6270 |  | 1 | 17.8 | 11 |
| readable.single | 0.5006 |  | 1 | 19.2 | 6 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 0.6914 |  | 1 | 5.2 | 0 |
| readable.single | 0.6853 |  | 1 | 5.5 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.consensus | 2.8333 | 0.0141 | 3 | 8.2 | 62 |
| readable.single | 2.8576 | 0.0071 | 3 | 8.6 | 18 |
