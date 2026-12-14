# Readable IBA, head to head (held-out data: E12, E15, E11, E18)

Each row compares the readable IBA model (tuned in E9-E10 for the first datasets, chosen in E11 development for StockNet, the fixed recipe for the second datasets and the multilabel tasks) with one other model on every confirmation task where both ran. Gap = relative difference in the task's primary metric; search set-ups are the mean over three seeds.

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 19 | 17 | 2 | +2.2 % |
| raw linear | 19 | 10 | 9 | +0.1 % |
| lasso | 19 | 8 | 11 | -0.6 % |
| decision tree (depth 4) | 19 | 10 | 9 | +1.4 % |
| RuleFit | 16 | 7 | 9 | -0.5 % |
| symbolic regression | 16 | 11 | 5 | +1.0 % |
| EBM (light settings) | 19 | 11 | 8 | +18.5 % |
| EBM (interpret defaults) | 2 | 2 | 0 | +17.8 % |
| raw LightGBM | 19 | 11 | 8 | +1.8 % |
| raw XGBoost | 10 | 4 | 6 | -3.6 % |
| linear on 'about' inputs | 3 | 1 | 2 | -3.5 % |
