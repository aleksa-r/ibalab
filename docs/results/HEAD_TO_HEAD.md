# Readable IBA, head to head (held-out data: E12, E15, E11, E18)

Each row compares the readable IBA model (tuned in E9-E10 for the first datasets, chosen in E11 development for StockNet, the fixed recipe for the second datasets and the multilabel tasks) with one other model on every confirmation task where both ran. Gap = relative difference in the task's primary metric; search set-ups are the mean over three seeds.

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 21 | 18 | 3 | +2.2 % |
| raw linear | 21 | 12 | 9 | +0.2 % |
| lasso | 21 | 8 | 13 | -1.7 % |
| decision tree (depth 4) | 21 | 12 | 9 | +3.1 % |
| RuleFit | 18 | 9 | 9 | +1.3 % |
| symbolic regression | 18 | 12 | 6 | +1.0 % |
| EBM (light settings) | 21 | 11 | 10 | +7.8 % |
| EBM (interpret defaults) | 19 | 12 | 7 | +11.3 % |
| raw LightGBM | 21 | 11 | 10 | +0.9 % |
| raw XGBoost | 12 | 4 | 8 | -6.4 % |
| linear on 'about' inputs | 3 | 1 | 2 | -3.5 % |
