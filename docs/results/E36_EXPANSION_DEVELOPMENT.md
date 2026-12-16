# E36: the expansion's development run

**On the 42 development tasks, the readable IBA model beats each interpretable comparison model on most tasks, but
the best interpretable model of each task beats it on 32 of 42 (median gap −2.4 %) and the best of all models on 35
(−3.2 %).** E36 chose each task's setting from the candidate recipe's 16 and settled the recipe's open items with an
add-on (E36b); the recipe is frozen as `recipe-v1`. All numbers are means over each task's 4 development splits, not
hold-out scores, and come from one machine (the Mac, Science VM, code 0ac6665 and 53dea12 for E36b).

Spec: [`E36_expansion_development.yaml`](../../experiments/E36_expansion_development.yaml)
([generator](../../scripts/make_expansion_development.py)), 4,212 studies;
[`E36b_expansion_addon.yaml`](../../experiments/E36b_expansion_addon.yaml)
([generator](../../scripts/make_expansion_addon.py)), 76 studies. Per-task numbers:
[`E36_development_selection.csv`](E36_development_selection.csv), [`E36b_addon_gains.csv`](E36b_addon_gains.csv).

## IBA against the tuned comparison models

Gap = relative difference in the primary metric (log loss, RMSE or PR-AUC); + means IBA is better.

| IBA against | median gap | IBA ahead on |
|---|---|---|
| decision tree | +5.9 % | 33 of 42 |
| linear | +3.8 % | 31 of 42 |
| EBM (4 bags, 10 interactions) | +2.4 % | 25 of 42 |
| lasso | +2.2 % | 28 of 42 |
| RuleFit | +1.5 % | 24 of 38 |
| LightGBM | −1.0 % | 20 of 42 |
| XGBoost | −2.0 % | 15 of 42 |
| best interpretable model of each task | −2.4 % | 10 of 42 |
| best of all models of each task | −3.2 % | 7 of 42 |

The best model of a task is LightGBM on 13 tasks, XGBoost on 11, lasso on 9, EBM on 4, RuleFit on 3 and the linear
model and the tree on one each. By task kind, the median gap to the best interpretable model is +0.5 % for
multiclass (4 tasks), −2.4 % for anomaly (7) and regression (16), −3.5 % for binary (13) and −3.7 % for multilabel
(2). The winning formulas have a median of 15 literals (multiclass not counted: per-class fits did not record their
count until 53dea12).

## Which settings win

- **Growth** (the folds stopping rule with pairs across groups) wins on 37 of 42 tasks. The best setting with growth
  beats the best without by a median 3.1 % and is ahead on 34 tasks; PSM loses most (−13 %).
- **Min-max scaling** wins on 28 tasks, rank scaling on 14; **a limit of 3 literals** on 27, √ of the group size on 15.
- **Threshold attributes** win on 21 tasks, with a median effect of +0.04 %. On visualizing_soil they are far worse
  (RMSE 0.95 against 0.24 for the same setting without them), so the per-task choice matters.
- **C** = 0.1 wins on 15 of 26 classification tasks, 1 on 7, 10 on 4.
- The most common winners are G11 (min-max, √, growth, no thresholds; 10 tasks) and G16 (min-max, 3, growth,
  thresholds; 9). One setting for every task would cost a median 1.5 % (G16, the best single choice) with very large
  losses on single tasks, so all 16 stay.

## E36b: the open items

Each change was run on every task's E36 winner. The rule, stated in the spec before the run: adopted for a task kind
when it lowers the median, helps at least half the tasks and makes none more than 5 % worse.

| task kinds | change | median | helps | worst | adopted |
|---|---|---|---|---|---|
| binary, anomaly (20) | "x about v" added | −0.41 % | 7 | −30.4 % (beijing_frost) | no |
| binary, anomaly (20) | temperature calibration | −0.03 % | 5 | −18.9 % (PSM) | no |
| binary, anomaly (20) | log link | −0.10 % | 8 | −11.5 % (diabetic retinopathy) | no |
| multiclass (4) | no temperature | −5.1 % | 1 | −52.9 % (crop) | no |
| multiclass (4) | identity link | −24.7 % | 0 | −105 % (DSADS) | no |
| multiclass (4) | log-link floor 0.01 | −6.9 % | 1 | −33.5 % (DSADS) | no |
| multilabel (2) | temperature calibration | −1.1 % | 0 | −2.2 % (emotions) | no |
| multilabel (2) | log link | +0.01 % | 1 | −0.3 % (emotions) | yes |

The multiclass choices of the candidate (about, log link with floor 1e-6, temperature) are confirmed. The log link
for multilabel passes the rule by a margin of no practical size; it is adopted because the rule was fixed first.

## The frozen recipe

[`expansion/recipe.yaml`](../../expansion/recipe.yaml), status frozen, tag `recipe-v1`: the fixed settings, the 16-setting
grid with C for classification, the selection rule, the comparison models and the IBA-DR carry-over, with E36's and
E36b's decisions recorded. The confirmation run on the 66 confirmation tasks uses exactly this.

## Per task

Settings: scaler / literal limit / growth / thresholds. PR-AUC is higher-better, the others lower-better.

| task | metric | IBA setting | C | literals | IBA | best interpretable | best of all | gap to best interpretable | gap to best |
|---|---|---|---|---|---|---|---|---|---|
| backdoor | PR-AUC | G07 (rank/3/grow/–) | 1 | 121.5 | 0.967 | ebm 0.993 | lightgbm 0.995 | -2.7 % | -2.9 % |
| cicids | PR-AUC | G08 (rank/3/grow/thr) | 1 | 35.5 | 0.969 | rulefit 0.992 | xgboost 0.995 | -2.4 % | -2.6 % |
| mammography | PR-AUC | G11 (minmax/√/grow/–) | 1 | 9.8 | 0.657 | ebm 0.728 | lightgbm 0.749 | -9.7 % | -12.3 % |
| psm | PR-AUC | G02 (rank/√/–/thr) | 10 | 3.0 | 0.474 | rulefit 0.592 | lightgbm 0.697 | -19.9 % | -32.0 % |
| skab | PR-AUC | G08 (rank/3/grow/thr) | 10 | 11.8 | 0.838 | rulefit 0.848 | lightgbm 0.852 | -1.1 % | -1.6 % |
| smd | PR-AUC | G11 (minmax/√/grow/–) | 0.1 | 0.2 | 0.290 | lasso 0.288 | lasso 0.288 | +0.7 % | +0.7 % |
| spambase | PR-AUC | G07 (rank/3/grow/–) | 0.1 | 54.0 | 0.966 | ebm 0.970 | lightgbm 0.977 | -0.4 % | -1.0 % |
| amazon_employee_access | log loss | G11 (minmax/√/grow/–) | 0.1 | 12.8 | 0.212 | ebm 0.208 | lightgbm 0.202 | -2.1 % | -5.1 % |
| appliances_spike | log loss | G16 (minmax/3/grow/thr) | 0.1 | 37.5 | 0.362 | tree 0.372 | xgboost 0.342 | +2.7 % | -5.8 % |
| bad_customer_detection | log loss | G07 (rank/3/grow/–) | 0.1 | 14.8 | 0.312 | ebm 0.314 | ebm 0.314 | +0.7 % | +0.7 % |
| beijing_frost | log loss | G15 (minmax/3/grow/–) | 10 | 11.5 | 0.085 | lasso 0.085 | lasso 0.085 | -0.1 % | -0.1 % |
| breastmnist | log loss | G11 (minmax/√/grow/–) | 0.1 | 5.0 | 0.531 | ebm 0.482 | lightgbm 0.437 | -10.2 % | -21.4 % |
| diabetic_retinopathy_debrecen | log loss | G16 (minmax/3/grow/thr) | 10 | 16.8 | 0.541 | linear 0.501 | linear 0.501 | -8.1 % | -8.1 % |
| ett2_rise | log loss | G16 (minmax/3/grow/thr) | 1 | 14.2 | 0.223 | tree 0.215 | xgboost 0.205 | -3.9 % | -8.7 % |
| ett_rise | log loss | G15 (minmax/3/grow/–) | 0.1 | 10.8 | 0.344 | lasso 0.346 | lasso 0.346 | +0.6 % | +0.6 % |
| iba_dr_spy_loss_4w | log loss | G13 (minmax/3/–/–) | 0.1 | 20.0 | 0.441 | lasso 0.426 | lasso 0.426 | -3.5 % | -3.5 % |
| jena_frost | log loss | G16 (minmax/3/grow/thr) | 1 | 13.5 | 0.196 | linear 0.186 | xgboost 0.182 | -5.1 % | -7.6 % |
| occupancy | log loss | G15 (minmax/3/grow/–) | 1 | 10.2 | 0.037 | rulefit 0.026 | rulefit 0.026 | -41.5 % | -41.5 % |
| road_safety | log loss | G04 (rank/√/grow/thr) | 0.1 | 27.5 | 0.539 | ebm 0.497 | lightgbm 0.437 | -8.4 % | -23.3 % |
| stocknet_up | log loss | G11 (minmax/√/grow/–) | 0.1 | 12.0 | 0.702 | lasso 0.708 | lasso 0.708 | +0.9 % | +0.9 % |
| crop | log loss | G12 (minmax/√/grow/thr) | 0.1 | – | 0.098 | ebm 0.090 | ebm 0.090 | -9.0 % | -9.0 % |
| drybean | log loss | G07 (rank/3/grow/–) | 1 | – | 0.196 | ebm 0.193 | ebm 0.193 | -1.5 % | -1.5 % |
| dsads | log loss | G04 (rank/√/grow/thr) | 0.1 | – | 0.166 | ebm 0.223 | ebm 0.223 | +25.8 % | +25.8 % |
| hepatitis_c_prediction | log loss | G12 (minmax/√/grow/thr) | 0.1 | – | 0.185 | ebm 0.190 | xgboost 0.184 | +2.5 % | -0.8 % |
| emotions | log loss | G16 (minmax/3/grow/thr) | 0.1 | 184.0 | 0.450 | ebm 0.440 | xgboost 0.425 | -2.3 % | -5.8 % |
| yeast | log loss | G11 (minmax/√/grow/–) | 0.1 | 94.2 | 0.463 | ebm 0.440 | xgboost 0.432 | -5.1 % | -7.1 % |
| appliances_change | RMSE | G11 (minmax/√/grow/–) | – | 27.8 | 0.374 | rulefit 0.365 | lightgbm 0.364 | -2.3 % | -2.8 % |
| beijing_change | RMSE | G08 (rank/3/grow/thr) | – | 16.5 | 2.923 | rulefit 2.669 | lightgbm 2.402 | -9.5 % | -21.7 % |
| delays_zurich_transport | RMSE | G08 (rank/3/grow/thr) | – | 10.8 | 3.031 | ebm 2.981 | lightgbm 2.977 | -1.7 % | -1.8 % |
| ett2_change | RMSE | G16 (minmax/3/grow/thr) | – | 16.5 | 3.296 | rulefit 2.979 | xgboost 2.952 | -10.6 % | -11.6 % |
| ett_change | RMSE | G11 (minmax/√/grow/–) | – | 9.0 | 1.823 | rulefit 1.783 | xgboost 1.781 | -2.3 % | -2.4 % |
| iba_dr_efa_vol_1w | RMSE | G11 (minmax/√/grow/–) | – | 17.0 | 0.991 | lasso 0.958 | lasso 0.958 | -3.5 % | -3.5 % |
| iba_dr_gld_vol_1w | RMSE | G13 (minmax/3/–/–) | – | 12.5 | 0.890 | lasso 0.894 | lasso 0.894 | +0.4 % | +0.4 % |
| iba_dr_spy_vol_1w | RMSE | G08 (rank/3/grow/thr) | – | 22.5 | 0.958 | rulefit 0.921 | lightgbm 0.921 | -3.9 % | -4.0 % |
| iba_dr_tlt_vol_1w | RMSE | G13 (minmax/3/–/–) | – | 16.0 | 0.828 | lasso 0.823 | lasso 0.823 | -0.7 % | -0.7 % |
| iba_dr_xle_vol_1w | RMSE | G16 (minmax/3/grow/thr) | – | 23.0 | 0.904 | lasso 0.879 | lasso 0.879 | -2.9 % | -2.9 % |
| jena_change | RMSE | G16 (minmax/3/grow/thr) | – | 20.8 | 2.362 | ebm 2.075 | xgboost 1.766 | -13.9 % | -33.7 % |
| sat11_hand_algo_runtime | RMSE | G16 (minmax/3/grow/thr) | – | 85.2 | 2.562 | rulefit 2.352 | lightgbm 2.147 | -8.9 % | -19.3 % |
| skippd | RMSE | G08 (rank/3/grow/thr) | – | 14.5 | 2.849 | rulefit 2.885 | rulefit 2.885 | +1.3 % | +1.3 % |
| stocknet_size | RMSE | G11 (minmax/√/grow/–) | – | 15.5 | 0.010 | rulefit 0.010 | rulefit 0.010 | -0.7 % | -0.7 % |
| telemonitoring_parkinsons_biomedical_voice_measurements | RMSE | G06 (rank/3/–/thr) | – | 11.2 | 12.504 | tree 12.196 | tree 12.196 | -2.5 % | -2.5 % |
| visualizing_soil | RMSE | G15 (minmax/3/grow/–) | – | 6.5 | 0.245 | tree 0.390 | xgboost 0.193 | +37.2 % | -26.8 % |

## Caveats

- Development scores only: each task chose its setting on these same splits, so IBA's numbers here are optimistic
  in the same way as every comparison model's. The confirmation run gives the unbiased comparison.
- EBM runs in the lighter setting (interpret's defaults take up to 1.5 hours a fit); RuleFit is not run on
  multiclass tasks.
- Compare with other runs only on the Mac: ETT rise still differs slightly between machines (E34).
