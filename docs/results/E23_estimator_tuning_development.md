# E23_estimator_tuning (development)

Is the model on top of the IBA statements handicapped by fixed settings? The confirmed IBA set-ups with the comparison models' E19 grids for their model on top (C for the logistic regression, eight LightGBM or XGBoost settings plus the defaults; ridge regression already picks its own penalty), on the same development splits.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.C0.1 | 0.1733 |  | 1 |  | 2 |
| readable.C10 | 0.1253 |  | 1 |  | 3 |
| readable.default | 0.1075 |  | 1 |  | 1 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.C0.1 | 0.1788 |  | 1 |  | 52 |
| readable.C10 | 0.2364 |  | 1 |  | 51 |
| readable.default | 0.1710 |  | 1 |  | 28 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.d3_lr0.03_n200 | 1.8099 |  | 1 | 13.8 | 4 |
| overall.d3_lr0.03_n600 | 1.8223 |  | 1 | 13.8 | 5 |
| overall.d3_lr0.1_n200 | 1.8429 |  | 1 | 13.8 | 2 |
| overall.d3_lr0.1_n600 | 1.9000 |  | 1 | 13.8 | 3 |
| overall.d6_lr0.03_n200 | 1.8378 |  | 1 | 13.8 | 2 |
| overall.d6_lr0.03_n600 | 1.8919 |  | 1 | 13.8 | 4 |
| overall.d6_lr0.1_n200 | 1.9211 |  | 1 | 13.8 | 2 |
| overall.d6_lr0.1_n600 | 2.0028 |  | 1 | 13.8 | 4 |
| overall.default | 1.8451 |  | 1 | 13.8 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.C0.1 | 0.3407 |  | 1 | 19.5 | 1 |
| overall.C10 | 0.3363 |  | 1 | 19.5 | 1 |
| overall.default | 0.3372 |  | 1 | 19.5 | 0 |
| readable.C0.1 | 0.3475 |  | 1 | 9.5 | 2 |
| readable.C10 | 0.3454 |  | 1 | 9.5 | 1 |
| readable.default | 0.3412 |  | 1 | 10.0 | 1 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.default | 1.8931 |  | 1 | 19.0 | 7 |
| overall.nl31_lr0.03_n200 | 1.8861 |  | 1 | 19.0 | 7 |
| overall.nl31_lr0.03_n600 | 1.8641 |  | 1 | 19.0 | 13 |
| overall.nl31_lr0.1_n200 | 1.8798 |  | 1 | 19.0 | 7 |
| overall.nl31_lr0.1_n600 | 1.9069 |  | 1 | 19.0 | 12 |
| overall.nl7_lr0.03_n200 | 2.0424 |  | 1 | 19.0 | 7 |
| overall.nl7_lr0.03_n600 | 1.9443 |  | 1 | 19.0 | 10 |
| overall.nl7_lr0.1_n200 | 1.9422 |  | 1 | 19.0 | 7 |
| overall.nl7_lr0.1_n600 | 1.9069 |  | 1 | 19.0 | 9 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.C0.1 | 0.1850 | 0.0021 | 3 |  | 175 |
| readable.C10 | 0.1846 | 0.0020 | 3 |  | 175 |
| readable.default | 0.1846 | 0.0021 | 3 | 18.6 | 474 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.d3_lr0.03_n200 | 0.0232 |  | 1 | 4.8 | 0 |
| overall.d3_lr0.03_n600 | 0.0206 |  | 1 | 4.8 | 1 |
| overall.d3_lr0.1_n200 | 0.0199 |  | 1 | 4.8 | 0 |
| overall.d3_lr0.1_n600 | 0.0267 |  | 1 | 4.8 | 1 |
| overall.d6_lr0.03_n200 | 0.0273 |  | 1 | 4.8 | 0 |
| overall.d6_lr0.03_n600 | 0.0229 |  | 1 | 4.8 | 1 |
| overall.d6_lr0.1_n200 | 0.0216 |  | 1 | 4.8 | 0 |
| overall.d6_lr0.1_n600 | 0.0261 |  | 1 | 4.8 | 1 |
| overall.default | 0.0215 |  | 1 | 4.8 | 1 |
| readable.C0.1 | 0.0390 |  | 1 | 5.0 | 1 |
| readable.C10 | 0.0326 |  | 1 | 5.0 | 0 |
| readable.default | 0.0330 |  | 1 | 5.0 | 1 |

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.default | 0.7494 |  | 1 |  | 9 |
| overall.nl31_lr0.03_n200 | 0.6959 |  | 1 | 19.0 | 12 |
| overall.nl31_lr0.03_n600 | 0.7095 |  | 1 | 19.0 | 19 |
| overall.nl31_lr0.1_n200 | 0.6936 |  | 1 | 19.0 | 11 |
| overall.nl31_lr0.1_n600 | 0.6969 |  | 1 | 19.0 | 18 |
| overall.nl7_lr0.03_n200 | 0.6070 |  | 1 | 19.0 | 10 |
| overall.nl7_lr0.03_n600 | 0.7148 |  | 1 | 19.0 | 14 |
| overall.nl7_lr0.1_n200 | 0.7076 |  | 1 | 19.0 | 10 |
| overall.nl7_lr0.1_n600 | 0.7240 |  | 1 | 19.0 | 14 |
| readable.C0.1 | 0.5015 |  | 1 | 19.2 | 8 |
| readable.C10 | 0.5005 |  | 1 | 19.2 | 6 |
| readable.default | 0.5006 |  | 1 |  | 3 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| overall.default | 0.8182 |  | 1 | 11.8 | 1 |
| overall.nl31_lr0.03_n200 | 0.8190 |  | 1 | 11.8 | 1 |
| overall.nl31_lr0.03_n600 | 0.8181 |  | 1 | 11.8 | 2 |
| overall.nl31_lr0.1_n200 | 0.8215 |  | 1 | 11.8 | 1 |
| overall.nl31_lr0.1_n600 | 0.8222 |  | 1 | 11.8 | 3 |
| overall.nl7_lr0.03_n200 | 0.8218 |  | 1 | 11.8 | 1 |
| overall.nl7_lr0.03_n600 | 0.8149 |  | 1 | 11.8 | 2 |
| overall.nl7_lr0.1_n200 | 0.8121 |  | 1 | 11.8 | 1 |
| overall.nl7_lr0.1_n600 | 0.8063 |  | 1 | 11.8 | 1 |
| readable.C0.1 | 0.6873 |  | 1 | 5.5 | 1 |
| readable.C10 | 0.6851 |  | 1 | 5.5 | 0 |
| readable.default | 0.6853 |  | 1 | 5.5 | 0 |
