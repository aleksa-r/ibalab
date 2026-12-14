# Readable IBA, head to head (held-out data: E12, E15, E11, E18)

Each row compares the readable IBA model (tuned in E9-E10 for the first datasets, chosen in E11 development for StockNet, the fixed recipe for the second datasets and the multilabel tasks) with one other model on every confirmation task where both ran. Gap = relative difference in the task's primary metric; search set-ups are the mean over three seeds.

## Against the comparison models as used in the README

On the first nine tasks the comparison models were tuned on the development splits (E19); elsewhere they keep their standard settings, as the IBA recipe does.

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 21 | 17 | 4 | +2.1 % |
| raw linear | 21 | 12 | 9 | +0.2 % |
| lasso | 21 | 6 | 15 | -3.1 % |
| decision tree | 21 | 11 | 10 | +1.4 % |
| RuleFit | 18 | 10 | 8 | +7.0 % |
| symbolic regression | 18 | 11 | 7 | +1.0 % |
| EBM (light settings) | 21 | 11 | 10 | +7.8 % |
| EBM (interpret defaults) | 21 | 13 | 8 | +11.3 % |
| raw LightGBM | 21 | 7 | 14 | -1.9 % |
| raw XGBoost | 21 | 9 | 12 | -3.1 % |
| linear on 'about' inputs | 3 | 1 | 2 | 0.0 % |

## Against the untuned comparison models

Standard settings everywhere (depth-4 tree, 30 RuleFit rules, library defaults of the boosted models).

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 21 | 17 | 4 | +2.1 % |
| raw linear | 21 | 11 | 10 | +0.1 % |
| lasso | 21 | 7 | 14 | -1.9 % |
| decision tree | 21 | 12 | 9 | +3.1 % |
| RuleFit | 18 | 9 | 9 | +1.3 % |
| symbolic regression | 18 | 12 | 6 | +1.0 % |
| EBM (light settings) | 21 | 11 | 10 | +7.8 % |
| EBM (interpret defaults) | 21 | 13 | 8 | +11.3 % |
| raw LightGBM | 21 | 10 | 11 | -0.1 % |
| raw XGBoost | 12 | 4 | 8 | -6.4 % |
| linear on 'about' inputs | 3 | 1 | 2 | 0.0 % |
