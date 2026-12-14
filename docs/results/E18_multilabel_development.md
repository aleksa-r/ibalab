# E18_multilabel (development)

Does IBA carry over to multilabel tasks (several labels per row) with binary relevance: one formula set and one sigmoid per label? The E15 recipe, with and without search, against raw-variable models and the established interpretable models, each also fitted per label.

## emotions — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4683 |  | 1 | 94.5 | 4 |
| raw_ebm | 0.4396 |  | 1 | 0.0 | 334 |
| raw_lasso | 0.4673 |  | 1 | 0.0 | 2 |
| raw_lightgbm | 0.4880 |  | 1 | 0.0 | 10 |
| raw_linear | 0.5244 |  | 1 | 0.0 | 1 |
| raw_rulefit | 0.6534 |  | 1 | 0.0 | 80 |
| raw_symreg | 0.4946 |  | 1 | 0.0 | 300 |
| raw_tree | 0.5427 |  | 1 | 0.0 | 1 |
| raw_xgboost | 0.4524 |  | 1 | 0.0 | 9 |
| recipe | 0.4651 |  | 1 | 120.0 | 5 |
| recipe_abc | 0.4644 | 0.0012 | 3 | 90.1 | 98 |
| recipe_lgbm | 0.5611 |  | 1 | 120.0 | 8 |

## yeast — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4764 |  | 1 | 27.8 | 20 |
| raw_ebm | 0.4404 |  | 1 | 0.0 | 387 |
| raw_lasso | 0.4527 |  | 1 | 0.0 | 2 |
| raw_lightgbm | 0.4832 |  | 1 | 0.0 | 46 |
| raw_linear | 0.4708 |  | 1 | 0.0 | 1 |
| raw_rulefit | 0.6200 |  | 1 | 0.0 | 187 |
| raw_symreg | 0.4818 |  | 1 | 0.0 | 506 |
| raw_tree | 0.4921 |  | 1 | 0.0 | 4 |
| raw_xgboost | 0.4509 |  | 1 | 0.0 | 29 |
| recipe | 0.4560 |  | 1 | 606.0 | 26 |
| recipe_abc | 0.4572 | 0.0007 | 3 | 337.6 | 113 |
| recipe_lgbm | 0.4906 |  | 1 | 606.0 | 17 |

## Paired comparison against `default_iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| emotions | raw_ebm | 504 | -0.02874 | -6.14 | [-0.04068, -0.01237] | 0.000 | 0.211 |
| emotions | raw_lasso | 504 | -0.00103 | -0.22 | [-0.00971, +0.01023] | 0.846 | 0.946 |
| emotions | raw_lightgbm | 504 | +0.01964 | +4.19 | [-0.00489, +0.04421] | 0.104 | 0.104 |
| emotions | raw_linear | 504 | +0.05610 | +11.98 | [+0.02377, +0.09088] | 0.001 | 0.042 |
| emotions | raw_rulefit | 504 | +0.18504 | +39.51 | [+0.15025, +0.22268] | 0.000 | 0.021 |
| emotions | raw_symreg | 504 | +0.02623 | +5.60 | [+0.01421, +0.04449] | 0.001 | 0.177 |
| emotions | raw_tree | 504 | +0.07434 | +15.87 | [+0.05822, +0.09241] | 0.000 | 0.030 |
| emotions | raw_xgboost | 504 | -0.01592 | -3.40 | [-0.03461, +0.00444] | 0.095 | 0.182 |
| emotions | recipe | 504 | -0.00324 | -0.69 | [-0.01305, +0.00594] | 0.553 | 0.776 |
| emotions | recipe_abc | 504 | -0.00395 | -0.84 | [-0.01645, +0.01024] | 0.560 | 0.812 |
| emotions | recipe_lgbm | 504 | +0.09275 | +19.80 | [+0.07612, +0.11424] | 0.000 | 0.018 |
| yeast | recipe | 2054 | -0.02041 | -4.28 | [-0.02433, -0.01666] | 0.000 | 0.009 |
