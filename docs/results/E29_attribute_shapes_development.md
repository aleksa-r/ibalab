# E29_attribute_shapes (development)

Do other attribute shapes help? Each confirmed readable set-up with 'x above t' soft steps at learned cut points added to or replacing 'x high', and (with 'about' attributes) a heavier-tailed 'about'; development splits only.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| cauchy | 0.1065 |  | 1 |  | 3 |
| readable | 0.1010 |  | 1 |  | 4 |
| thr_add | 0.0938 |  | 1 |  | 4 |
| thr_replace | 0.1125 |  | 1 |  | 2 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| cauchy | 0.1605 |  | 1 | 828.2 | 36 |
| readable | 0.1631 |  | 1 | 725.2 | 32 |
| thr_add | 0.1726 |  | 1 | 795.2 | 52 |
| thr_replace | 0.2093 |  | 1 | 722.2 | 18 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 1.8565 |  | 1 | 7.0 | 2 |
| thr_add | 1.8637 |  | 1 | 7.5 | 4 |
| thr_replace | 1.9031 |  | 1 | 7.5 | 4 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 0.3457 |  | 1 | 9.5 | 2 |
| thr_add | 0.3605 |  | 1 | 13.5 | 2 |
| thr_replace | 0.3812 |  | 1 | 13.0 | 1 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 2.4385 | 0.0055 | 3 | 19.1 | 34 |
| thr_add | 2.4481 | 0.0136 | 3 | 30.6 | 43 |
| thr_replace | 2.6347 | 0.0026 | 3 | 18.3 | 32 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 0.1846 | 0.0020 | 3 | 18.6 | 175 |
| thr_add | 0.1917 | 0.0053 | 3 | 26.8 | 171 |
| thr_replace | 0.2356 | 0.0036 | 3 | 17.8 | 127 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 0.0326 |  | 1 | 5.0 | 0 |
| thr_add | 0.0310 |  | 1 | 6.2 | 0 |
| thr_replace | 0.0321 |  | 1 | 5.5 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 0.6873 |  | 1 | 5.5 | 2 |
| thr_add | 0.7534 |  | 1 | 8.0 | 0 |
| thr_replace | 0.8043 |  | 1 | 5.5 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable | 2.8576 | 0.0071 | 3 | 8.6 | 12 |
| thr_add | 2.8959 | 0.0968 | 3 | 9.1 | 6 |
| thr_replace | 3.3784 | 0.0232 | 3 | 9.7 | 6 |
