# E11_stocknet_baselines (confirmation)

The interpretable baselines of E12 and E15 (lasso, a depth-4 tree, RuleFit, symbolic regression, EBM with light and with full settings) and XGBoost on StockNet's test period, on the same inputs as raw_linear_all in E11 (all price and tweet features plus both raw tweet embeddings), so that StockNet joins the main comparison.

## stocknet_size — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| raw_lasso | 0.0109 |  | 1 |  | 0 |
| raw_tree | 0.0111 |  | 1 |  | 0 |
| raw_rulefit | 0.0109 |  | 1 |  | 82 |
| raw_symreg | 0.0119 |  | 1 |  | 8 |
| raw_ebm | 0.0119 |  | 1 |  | 27 |
| raw_ebm_full | 0.0118 |  | 1 |  | 172 |
| raw_xgboost | 0.0109 |  | 1 |  | 1 |

## stocknet_up — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| raw_lasso | 0.6899 |  | 1 |  | 0 |
| raw_tree | 0.6799 |  | 1 |  | 0 |
| raw_rulefit | 0.7145 |  | 1 |  | 16 |
| raw_symreg | 0.6944 |  | 1 |  | 10 |
| raw_ebm | 0.9851 |  | 1 |  | 353 |
| raw_ebm_full | 0.9659 |  | 1 |  | 1739 |
| raw_xgboost | 0.7709 |  | 1 |  | 1 |
