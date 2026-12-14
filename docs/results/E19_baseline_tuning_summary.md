# E19: the comparison models tuned on the development splits

Each comparison model was run over the transformation recipes of the IBA grid (E9) and a small grid of its main hyperparameters, on the same development splits the IBA set-ups were tuned on. The best setting per task and model (below) is the one confirmed on the hold-out in E12 as `raw_<model>_tuned`. Spread = worst minus best development value over the grid, in % of the best: how much tuning could matter.

| task | metric | model | best setting | inputs | development value | spread over the grid |
|---|---|---|---|---|---|---|
| crop | log_loss | lasso | `C0.05` | `raw_log` | 0.2394 | 61.9 % |
| crop | log_loss | lightgbm | `nl7_lr0.03_n600` | `raw` | 0.1313 | 11.5 % |
| crop | log_loss | linear | `C10` | `raw_log` | 0.1374 | 458.0 % |
| crop | log_loss | tree | `d6_leaf20` | `raw` | 0.9185 | 150.0 % |
| crop | log_loss | xgboost | `d3_lr0.1_n200` | `raw` | 0.1917 | 20.9 % |
| dsads | log_loss | lasso | `C0.2` | `raw` | 0.2571 | 36.7 % |
| dsads | log_loss | lightgbm | `nl7_lr0.1_n600` | `raw` | 0.3422 | 16.0 % |
| dsads | log_loss | linear | `C0.1` | `raw` | 0.2413 | 36.3 % |
| dsads | log_loss | tree | `d6_leaf100` | `raw` | 1.3418 | 35.4 % |
| dsads | log_loss | xgboost | `d3_lr0.03_n600` | `raw` | 0.4177 | 6.8 % |
| ett_change | rmse | lasso | `default` | `raw_diff` | 1.9866 | 0.6 % |
| ett_change | rmse | lightgbm | `nl7_lr0.03_n200` | `raw_diff_z` | 1.8064 | 81.1 % |
| ett_change | rmse | linear | `default` | `raw` | 2.2012 | 6.1 % |
| ett_change | rmse | rulefit | `r30` | `raw_diff_z` | 1.7826 | 14.0 % |
| ett_change | rmse | symreg | `p0.001` | `raw` | 1.9026 | 2.1 % |
| ett_change | rmse | tree | `d3_leaf20` | `raw_diff_z` | 1.8515 | 22.8 % |
| ett_change | rmse | xgboost | `d3_lr0.03_n200` | `raw_diff_z` | 1.7811 | 93.6 % |
| ett_rise | log_loss | lasso | `C0.01` | `raw_diff_z` | 0.3456 | 30.9 % |
| ett_rise | log_loss | lightgbm | `nl7_lr0.03_n200` | `raw_diff_z` | 0.3525 | 101.2 % |
| ett_rise | log_loss | linear | `C0.1` | `raw_diff` | 0.4261 | 13.4 % |
| ett_rise | log_loss | rulefit | `r60` | `raw_diff` | 0.3648 | 11.2 % |
| ett_rise | log_loss | symreg | `p0.0005` | `raw_diff_z` | 0.3542 | 8.2 % |
| ett_rise | log_loss | tree | `d3_leaf100` | `raw_diff_z` | 0.3767 | 20.2 % |
| ett_rise | log_loss | xgboost | `d3_lr0.03_n200` | `raw_diff_z` | 0.3504 | 110.8 % |
| jena_change | rmse | lasso | `default` | `raw_diff_z` | 2.3589 | 8.0 % |
| jena_change | rmse | lightgbm | `nl31_lr0.03_n600` | `raw_diff_z` | 1.7664 | 17.1 % |
| jena_change | rmse | linear | `default` | `raw_diff_z` | 2.3501 | 8.2 % |
| jena_change | rmse | rulefit | `r60` | `raw_diff_z` | 2.1352 | 46.4 % |
| jena_change | rmse | symreg | `p0.003` | `raw` | 2.6636 | 2.4 % |
| jena_change | rmse | tree | `d6_leaf100` | `raw_diff` | 2.1844 | 18.7 % |
| jena_change | rmse | xgboost | `d6_lr0.03_n600` | `raw_diff_z` | 1.7663 | 17.6 % |
| jena_frost | log_loss | lasso | `C0.2` | `raw_diff_z` | 0.1867 | 2.6 % |
| jena_frost | log_loss | lightgbm | `nl7_lr0.03_n200` | `raw_diff` | 0.1828 | 98.9 % |
| jena_frost | log_loss | linear | `C0.1` | `raw_diff_z` | 0.1863 | 1.8 % |
| jena_frost | log_loss | rulefit | `r60` | `raw` | 0.2465 | 107.1 % |
| jena_frost | log_loss | symreg | `p0.0005` | `raw` | 0.1895 | 9.2 % |
| jena_frost | log_loss | tree | `d4_leaf20` | `raw_diff` | 0.2082 | 10.2 % |
| jena_frost | log_loss | xgboost | `d3_lr0.03_n200` | `raw_diff_z` | 0.1822 | 65.7 % |
| occupancy | log_loss | lasso | `C0.05` | `raw` | 0.0416 | 53.4 % |
| occupancy | log_loss | lightgbm | `nl31_lr0.03_n600` | `raw` | 0.0381 | 51.6 % |
| occupancy | log_loss | linear | `C10` | `raw` | 0.0392 | 82.4 % |
| occupancy | log_loss | rulefit | `r30` | `raw` | 0.0260 | 1526.1 % |
| occupancy | log_loss | symreg | `p0.0005` | `raw` | 0.0368 | 117.6 % |
| occupancy | log_loss | tree | `d3_leaf20` | `raw_diff` | 0.0846 | 48.3 % |
| occupancy | log_loss | xgboost | `d3_lr0.03_n600` | `raw_diff` | 0.0318 | 51.2 % |
| skab | pr_auc | lasso | `C0.01` | `raw` | 0.5182 | 15.4 % |
| skab | pr_auc | lightgbm | `nl7_lr0.03_n200` | `raw_std_diff` | 0.8638 | 8.3 % |
| skab | pr_auc | linear | `C0.1` | `raw` | 0.5411 | 17.2 % |
| skab | pr_auc | rulefit | `r30` | `raw_std_diff` | 0.8735 | 7.9 % |
| skab | pr_auc | symreg | `p0.003` | `raw` | 0.5314 | 25.5 % |
| skab | pr_auc | tree | `d6_leaf100` | `raw_std_diff` | 0.8231 | 10.5 % |
| skab | pr_auc | xgboost | `d3_lr0.03_n200` | `raw_std_diff` | 0.8714 | 8.0 % |
| skippd | rmse | lasso | `default` | `raw` | 3.2965 | 0.0 % |
| skippd | rmse | lightgbm | `nl7_lr0.03_n200` | `raw` | 3.0943 | 18.5 % |
| skippd | rmse | linear | `default` | `raw` | 3.8090 | 0.0 % |
| skippd | rmse | rulefit | `r30` | `raw` | 2.9006 | 108.2 % |
| skippd | rmse | symreg | `p0.001` | `raw` | 3.9985 | 163.2 % |
| skippd | rmse | tree | `d6_leaf100` | `raw` | 3.2121 | 11.0 % |
| skippd | rmse | xgboost | `d3_lr0.03_n200` | `raw` | 3.0897 | 31.3 % |
