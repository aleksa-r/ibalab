# IBA, head to head (held-out data: E12, E15, E11, E18)

Each table compares an IBA set-up with the other models on every confirmation task where both ran. The readable IBA model is the set-up tuned in development for the first nine tasks (E9, E10, E16, E20), the one chosen in E11 development for StockNet, and the fixed recipe for the second datasets and the multilabel tasks. Gap = relative difference in the task's primary metric, + = IBA better; search set-ups are the mean over three seeds. On the first nine tasks the comparison models are the versions tuned on the same development splits (E19); elsewhere they keep their standard settings, as the IBA recipe does.

## 1. Readable IBA against each model

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 22 | 18 | 4 | +2.2 % |
| raw linear | 22 | 12 | 10 | +0.1 % |
| lasso | 22 | 6 | 16 | -2.8 % |
| decision tree | 22 | 11 | 11 | -0.3 % |
| RuleFit | 19 | 10 | 9 | +2.9 % |
| symbolic regression | 19 | 11 | 8 | +1.1 % |
| EBM (light settings) | 22 | 11 | 11 | +3.6 % |
| EBM (interpret defaults) | 22 | 13 | 9 | +9.3 % |
| raw LightGBM | 22 | 8 | 14 | -1.3 % |
| raw XGBoost | 22 | 9 | 13 | -4.7 % |
| linear on 'about' inputs | 3 | 1 | 2 | -0.4 % |

## 2. The best IBA set-up of any kind against each model

IBA overall is the best development set-up without the readability constraint (it may use one variable per group or a boosted model on top).

| IBA overall against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| raw linear | 22 | 12 | 10 | +0.3 % |
| lasso | 22 | 8 | 14 | -1.5 % |
| decision tree | 22 | 13 | 9 | +1.8 % |
| RuleFit | 19 | 10 | 9 | +2.9 % |
| symbolic regression | 19 | 12 | 7 | +2.1 % |
| EBM (light settings) | 22 | 11 | 11 | +3.6 % |
| EBM (interpret defaults) | 22 | 14 | 8 | +7.8 % |
| raw LightGBM | 22 | 8 | 14 | -3.3 % |
| raw XGBoost | 22 | 8 | 14 | -4.3 % |
| linear on 'about' inputs | 3 | 1 | 2 | -0.4 % |

## 3. Readable IBA by kind of task

Tasks won and median gap against the linear model, lasso, the better of LightGBM and XGBoost, and the best of the other interpretable models (the last two are picked on the hold-out, so they are flattered).

| kind of task | tasks | vs linear | vs lasso | vs best boosted | vs best other interpretable |
|---|---|---|---|---|---|
| regression | 7 | 3 of 7, -0.3 % | 2 of 7, -2.2 % | 2 of 7, -2.1 % | 0 of 7, -12.0 % |
| binary or anomaly | 10 | 5 of 10, -0.2 % | 2 of 10, -3.6 % | 4 of 10, -4.8 % | 1 of 10, -8.5 % |
| multiclass | 3 | 2 of 3, +3.2 % | 2 of 3, +3.7 % | 2 of 3, +13.6 % | 0 of 3, -14.0 % |
| multilabel | 2 | 2 of 2, +2.8 % | 0 of 2, -5.1 % | 0 of 2, -9.8 % | 0 of 2, -10.3 % |

## 4. Only the tuned tasks, and only the fixed recipe

The first nine tasks, where IBA and the comparison models were both tuned on the same splits:

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 9 | 8 | 1 | +7.2 % |
| raw linear | 9 | 6 | 3 | +1.2 % |
| lasso | 9 | 2 | 7 | -3.1 % |
| decision tree | 9 | 5 | 4 | +2.4 % |
| RuleFit | 7 | 3 | 4 | -1.4 % |
| symbolic regression | 7 | 4 | 3 | +2.1 % |
| EBM (light settings) | 9 | 5 | 4 | +18.3 % |
| EBM (interpret defaults) | 9 | 5 | 4 | +21.8 % |
| raw LightGBM | 9 | 4 | 5 | -0.6 % |
| raw XGBoost | 9 | 5 | 4 | +0.4 % |
| linear on 'about' inputs | 2 | 1 | 1 | +15.5 % |

The other 13 tasks, where IBA used one recipe fixed in advance (StockNet: its own development choice) and the comparison models their standard settings:

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 13 | 10 | 3 | +2.1 % |
| raw linear | 13 | 6 | 7 | -0.3 % |
| lasso | 13 | 4 | 9 | -1.7 % |
| decision tree | 13 | 6 | 7 | -2.1 % |
| RuleFit | 12 | 7 | 5 | +9.7 % |
| symbolic regression | 12 | 7 | 5 | +0.6 % |
| EBM (light settings) | 13 | 6 | 7 | -5.7 % |
| EBM (interpret defaults) | 13 | 8 | 5 | +7.4 % |
| raw LightGBM | 13 | 4 | 9 | -5.1 % |
| raw XGBoost | 13 | 4 | 9 | -6.5 % |
| linear on 'about' inputs | 1 | 0 | 1 | -11.8 % |

## 5. Is the difference clear? Paired tests

Moving-block bootstrap 95 % interval of the mean per-row loss difference (squared error or log loss) on identical test rows. Tasks scored by PR-AUC (SKAB, SMD, PSM) and rows copied without per-row losses are left out. Clearly better = the whole interval below zero.

| readable IBA against | tasks tested | IBA clearly better | no clear difference | IBA clearly worse |
|---|---|---|---|---|
| IBA default | 15 | 5 | 9 | 1 |
| raw linear | 15 | 4 | 6 | 5 |
| lasso | 15 | 2 | 6 | 7 |
| decision tree | 15 | 5 | 5 | 5 |
| RuleFit | 12 | 5 | 3 | 4 |
| symbolic regression | 12 | 4 | 5 | 3 |
| EBM (light settings) | 11 | 5 | 2 | 4 |
| EBM (interpret defaults) | 10 | 6 | 2 | 2 |
| raw LightGBM | 15 | 2 | 7 | 6 |
| raw XGBoost | 15 | 4 | 4 | 7 |
| linear on 'about' inputs | 3 | 0 | 2 | 1 |

## 6. Task by task

Gap of readable IBA to each model, in % (+ = IBA better).

| task | default | linear | lasso | tree | RuleFit | SR | EBM | EBM full | LightGBM | XGBoost |
|---|---|---|---|---|---|---|---|---|---|---|
| crop | +44.0 | +23.7 | +47.5 | +79.5 |  |  | -0.6 | -6.2 | +13.6 | +29.8 |
| dsads | +23.2 | -44.2 | -14.7 | +76.3 |  |  | -24.7 | -29.5 | +15.0 | +29.3 |
| ett_change | +0.3 | +12.3 | +6.6 | +2.4 | -4.5 | +2.9 | +36.4 | +63.7 | +6.4 | +6.1 |
| ett_rise | -4.8 | +4.7 | -4.1 | -5.6 | +11.1 | -11.4 | +66.5 | +55.5 | -0.6 | -3.1 |
| jena_change | +11.6 | -5.9 | -5.8 | -13.0 | -16.7 | +5.4 | -16.7 | -27.1 | -42.9 | -44.6 |
| jena_frost | +1.5 | -2.8 | -2.6 | +3.6 | +18.3 | +2.1 | +40.0 | +45.7 | -8.1 | -8.3 |
| occupancy | +55.7 | +22.6 | -10.5 | -11.0 | +24.9 | -11.6 | +42.0 | +53.9 | +41.5 | +46.5 |
| skab | +0.6 | +1.2 | -3.1 | -6.3 | -42.7 | -8.7 | -41.5 | -40.7 | -13.0 | -10.4 |
| skippd | +7.2 | +0.6 | -2.2 | +7.4 | -1.4 | +21.0 | +18.3 | +21.8 | -2.1 | +0.4 |
| appliances_change ² | +2.6 | -6.7 | -6.9 | -6.6 | -12.0 | +1.5 | +56.7 | +53.7 | +5.1 | +17.7 |
| appliances_spike ² | +2.2 | +0.2 | +0.2 | -5.9 | +22.7 | -3.2 | +78.5 | +78.2 | -5.1 | -6.5 |
| beijing_change ² | +0.1 | -10.1 | -10.1 | -3.3 | -12.5 | +3.3 | -18.8 | -18.9 | -32.7 | -29.1 |
| beijing_frost ² | +2.1 | -4.6 | -4.4 | +32.2 | +18.2 | +1.1 | +60.4 | +56.9 | +12.4 | +3.5 |
| drybean ² | +4.3 | +3.2 | +3.7 | +56.4 |  |  | -11.3 | -14.0 | -11.2 | -15.2 |
| ett2_change ² | +1.7 | -0.3 | -0.4 | -16.6 | -12.8 | -7.5 | -9.0 | +11.3 | -34.5 | -35.3 |
| ett2_rise ² | +5.3 | -6.1 | -6.1 | -3.9 | +16.4 | -11.1 | -5.7 | +2.9 | -20.8 | -21.2 |
| psm ² | -48.7 | -50.4 | -50.4 | -42.6 | -48.5 | -37.5 | -42.3 | -43.3 | -44.8 | -46.3 |
| smd ² | +6661.2 | +1190.6 | +1234.6 | +727.2 | +1250.3 | +1869.7 | +732.2 | +851.4 | +1059.5 | +1607.1 |
| stocknet_size ³ | +1.2 | +0.1 | +0.1 | +1.4 | -0.2 | +8.3 | +7.8 | +7.4 | -0.1 | -0.7 |
| stocknet_up ³ | -0.5 | -0.6 | -0.6 | -2.1 | +2.9 | +0.1 | +29.6 | +28.2 | +9.3 | +10.0 |
| emotions ⁴ | -3.1 | +3.8 | -8.5 | +11.2 | +20.1 | -1.0 | -14.2 | -8.4 | -6.2 | -13.3 |
| yeast ⁴ | +6.2 | +1.8 | -1.7 | +7.4 | +26.6 | +6.2 | -6.4 | -2.7 | -0.2 | -6.3 |

## 7. Against the untuned comparison models

Standard settings everywhere (depth-4 tree, 30 RuleFit rules, library defaults of the boosted models).

| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 22 | 18 | 4 | +2.2 % |
| raw linear | 22 | 12 | 10 | +0.1 % |
| lasso | 22 | 8 | 14 | -1.4 % |
| decision tree | 22 | 12 | 10 | +2.8 % |
| RuleFit | 19 | 10 | 9 | +2.3 % |
| symbolic regression | 19 | 12 | 7 | +1.1 % |
| EBM (light settings) | 22 | 11 | 11 | +3.6 % |
| EBM (interpret defaults) | 22 | 13 | 9 | +9.3 % |
| raw LightGBM | 22 | 11 | 11 | +0.3 % |
| raw XGBoost | 13 | 4 | 9 | -6.5 % |
| linear on 'about' inputs | 3 | 1 | 2 | -0.4 % |
