# Readable IBA, head to head (held-out data: E12, E15, E11, E18)

Each row compares the readable IBA model (tuned in E9-E10 for the first datasets, chosen in E11 development for StockNet, the fixed recipe for the second datasets and the multilabel tasks) with one other model on every confirmation task where both ran. Gap = relative difference in the task's primary metric; search set-ups are the mean over three seeds.

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 19 | 17 | 2 | +2.2 % |
| raw linear | 19 | 10 | 9 | +0.1 % |
| lasso | 17 | 7 | 10 | -1.9 % |
| decision tree (depth 4) | 17 | 9 | 8 | +3.1 % |
| RuleFit | 14 | 6 | 8 | -1.0 % |
| symbolic regression | 14 | 9 | 5 | +1.0 % |
| EBM (light settings) | 17 | 9 | 8 | +18.5 % |
| raw LightGBM | 19 | 11 | 8 | +1.8 % |
| raw XGBoost | 8 | 3 | 5 | -10.9 % |
| linear on 'about' inputs | 3 | 1 | 2 | -3.5 % |
