# E28_copula (development)

Does a generalized product fitted to the training rows (their empirical copula, or a Gumbel copula per statement) do better than the product, which assumes independent attributes? Each confirmed readable set-up with each product; development splits only.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 0.1885 |  | 1 |  | 9 |
| gumbel | 0.0999 |  | 1 |  | 4 |
| readable | 0.1010 |  | 1 |  | 4 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 0.2089 |  | 1 | 973.0 | 122 |
| gumbel | 0.1754 |  | 1 | 724.8 | 43 |
| readable | 0.1631 |  | 1 | 725.2 | 30 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 1.8561 |  | 1 | 7.0 | 4 |
| gumbel | 1.8565 |  | 1 | 7.0 | 4 |
| readable | 1.8565 |  | 1 | 7.0 | 2 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 0.3511 |  | 1 | 9.0 | 2 |
| gumbel | 0.3471 |  | 1 | 9.5 | 1 |
| readable | 0.3457 |  | 1 | 9.5 | 2 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 2.4658 | 0.0070 | 3 | 18.3 | 120 |
| gumbel | 2.4409 | 0.0049 | 3 | 18.8 | 62 |
| readable | 2.4385 | 0.0055 | 3 | 19.1 | 198 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 0.1882 | 0.0039 | 3 | 16.6 | 198 |
| gumbel | 0.1889 | 0.0033 | 3 | 15.4 | 180 |
| readable | 0.1846 | 0.0020 | 3 |  | 175 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 0.0500 |  | 1 | 6.5 | 1 |
| gumbel | 0.0326 |  | 1 | 5.0 | 0 |
| readable | 0.0326 |  | 1 | 5.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 0.6805 |  | 1 | 5.8 | 0 |
| gumbel | 0.6741 |  | 1 | 5.5 | 0 |
| readable | 0.6873 |  | 1 | 5.5 | 2 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| copula | 2.8608 | 0.0190 | 3 | 8.7 | 7 |
| gumbel | 2.8696 | 0.0285 | 3 | 8.8 | 7 |
| readable | 2.8576 | 0.0071 | 3 | 8.6 | 18 |
