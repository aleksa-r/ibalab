# E37: confirmation on 66 unseen tasks

**On the hold-outs of 66 tasks that played no part in developing the method, the readable IBA model is better than
lasso (median gap +2.8 %, Holm-corrected Wilcoxon p = 0.0015) and worse than EBM (−3.6 %,
p = 6e-05) and LightGBM (−6.0 %, p = 4e-07).** This is the
pre-registered primary endpoint ([`expansion/analysis.yaml`](../../expansion/analysis.yaml)), with the recipe frozen
as `recipe-v1` before any confirmation dataset was used. The result matches development (E36): IBA beats the linear
models and the decision tree, and trails EBM and boosted trees.

Runs: selection on development splits ([`E37_confirmation_selection.yaml`](../../experiments/E37_confirmation_selection.yaml),
5,343 studies), then one hold-out fit per task and model ([`E37_confirmation_holdout.yaml`](../../experiments/E37_confirmation_holdout.yaml),
591 studies, settings in [`E37/chosen_settings.json`](E37/chosen_settings.json)) and the IBA-DR carry-over
([`E37_carry_over.yaml`](../../experiments/E37_carry_over.yaml)). All on the Mac (Science VM), code fdad7fd and
29e5238; analysis by [`analyse_confirmation.py`](../../scripts/analyse_confirmation.py), numbers in
[`E37/tests.json`](E37/tests.json), per task in [`E37/holdout_scores.csv`](E37/holdout_scores.csv) and
[`E37/holdout_gaps.csv`](E37/holdout_gaps.csv). No study failed.

![E37 confirmation](E37/E37_confirmation.png)

(a) Median gap of IBA to each comparison over the hold-outs, with 95 % bootstrap intervals; the grey band is the ±1 %
region of practical equivalence; numbers are tasks where IBA is better. * The model with the best development score
among the interpretable ones (linear, lasso, tree, RuleFit, EBM) or among all eight, then scored on the hold-out
(amendment 9). (b) Friedman mean ranks over the 57 tasks where all nine models have a score; the band is IBA's rank ±
the Nemenyi critical difference.

## Primary endpoint

Gap = relative difference in the primary metric (log loss, RMSE or PR-AUC), positive when IBA is better. p: two-sided
Wilcoxon signed-rank, Holm-corrected over the three. Bayes: Bayesian signed-rank test with a ±1 % region of practical
equivalence, the probabilities that IBA is better, equivalent or worse.

| IBA against | median gap [95 % CI] | IBA better on | p (Holm) | Bayes: better / equivalent / worse |
|---|---|---|---|---|
| lasso | +2.8 % [+0.6, +4.9] | 42 of 66 | 0.0015 | 1.00 / 0.00 / 0.00 |
| EBM | -3.6 % [-8.6, -2.0] | 17 of 66 | 5.8e-05 | 0.00 / 0.00 / 1.00 |
| LightGBM | -5.9 % [-14.1, -2.2] | 13 of 66 | 4.1e-07 | 0.00 / 0.00 / 1.00 |

## Secondary comparisons

p uncorrected; descriptive.

| IBA against | median gap [95 % CI] | IBA better on | p | Bayes: better / equivalent / worse |
|---|---|---|---|---|
| linear | +3.1 % [+0.8, +6.5] | 43 of 66 | 0.00062 | 1.00 / 0.00 / 0.00 |
| decision tree | +1.9 % [-0.0, +4.2] | 40 of 66 | 0.014 | 0.99 / 0.00 / 0.01 |
| RuleFit | +0.2 % [-0.3, +3.1] | 30 of 57 | 0.2 | 0.90 / 0.00 / 0.10 |
| XGBoost | -6.1 % [-14.0, -4.0] | 13 of 66 | 3.9e-08 | 0.00 / 0.00 / 1.00 |
| default IBA | +3.4 % [+1.2, +7.9] | 49 of 66 | 2.8e-05 | 1.00 / 0.00 / 0.00 |
| best interpretable, chosen on development* | -4.0 % [-7.0, -2.1] | 11 of 66 | 1.7e-07 | 0.00 / 0.00 / 1.00 |
| best of all, chosen on development* | -6.4 % [-13.4, -2.9] | 9 of 66 | 1.4e-08 | 0.00 / 0.00 / 1.00 |

Friedman test over the nine models on 57 tasks: p = 2e-25; mean ranks lightgbm 2.8, xgboost 2.9, ebm 3.5, IBA 5.2, linear 5.8, lasso 5.9, rulefit 6.2, tree 6.4, default_iba 6.4; Nemenyi critical difference
1.59. IBA is significantly behind LightGBM, XGBoost and EBM and not separable from linear, lasso,
RuleFit, the tree or the default IBA model. The best interpretable model chosen on development splits was EBM on most
tasks; IBA was better than it on 11 of 66.

## Medical tasks (18), Bayesian test only

| IBA against | median gap | Bayes: better / equivalent / worse |
|---|---|---|
| lasso | +0.5 % | 0.60 / 0.00 / 0.40 |
| EBM | -2.7 % | 0.12 / 0.00 / 0.88 |
| LightGBM | -5.4 % | 0.00 / 0.00 / 1.00 |
| linear | +2.4 % | 0.66 / 0.00 / 0.34 |
| tree | +1.6 % | 0.88 / 0.00 / 0.11 |
| RuleFit | +14.6 % | 0.98 / 0.00 / 0.02 |
| XGBoost | -4.5 % | 0.00 / 0.00 / 1.00 |
| best interpretable* | -3.6 % | 0.00 / 0.00 / 1.00 |

On medical tasks IBA is clearly better than RuleFit, probably worse than EBM, worse than the boosted trees, and
undecided against lasso.

## By stratum (descriptive)

| stratum | tasks | lasso | EBM | LightGBM | best interpretable* |
|---|---|---|---|---|---|
| multilabel | 4 | +3.8 % | -2.8 % | -3.6 % | -2.8 % |
| multimodal | 2 | -31.9 % | -45.3 % | -37.7 % | -43.0 % |
| named: IBA-DR paper | 6 | -2.9 % | +1.8 % | +0.2 % | +0.8 % |
| tab_anomaly | 14 | +2.0 % | -2.1 % | -3.3 % | -3.4 % |
| tab_binary | 12 | +4.3 % | -5.5 % | -6.3 % | -5.2 % |
| tab_multiclass | 8 | +4.2 % | -0.9 % | -5.2 % | -2.6 % |
| tab_regression | 12 | +5.9 % | -22.5 % | -33.6 % | -22.5 % |
| ts_events | 8 | +0.7 % | -2.5 % | -18.1 % | -4.5 % |

IBA holds up best on the IBA-DR series, where it is level with or ahead of EBM and LightGBM, and is weakest on
regression tables (EBM 22 % better) and on the two image tasks (planned E38).

## IBA-DR carry-over

The development partner's statements, fitted on its own development weeks and used unchanged, with only the scaling
and the model on top refitted on the confirmation series:

| series | IBA fitted on the series | partner's statements carried over | gap |
|---|---|---|---|
| iba_dr_ewd_vol_1w | 0.9106 | 0.8658 | -5.2 % |
| iba_dr_mdy_loss_4w | 0.5259 | 0.5274 | +0.3 % |
| iba_dr_mdy_vol_1w | 0.8426 | 0.8302 | -1.5 % |
| iba_dr_mub_vol_1w | 1.0548 | 1.0526 | -0.2 % |
| iba_dr_spgsci_vol_1w | 0.8930 | 0.8563 | -4.3 % |
| iba_dr_xlk_vol_1w | 0.9924 | 0.9535 | -4.1 % |

The carried-over statements do better than the series' own IBA model on 5 of 6 series (median 2.8 %; Bayes 0.82
that the series' own model is worse): statements found on one asset transfer to its partner.

## Interpretability

The chosen formulas have a median of 17 literals. Multilabel and some multiclass tasks
are much larger (one formula per label or class; up to several hundred literals), which the write-up must state.

## Per task

Settings: grid setting and C. Gaps as above.

| task | stratum | metric | IBA setting | literals | IBA | lasso | EBM | LightGBM | best interpretable* |
|---|---|---|---|---|---|---|---|---|---|
| chd_49 | multilabel | log loss | G09.C0.1 | 127 | 0.666 | -1.0 % | +1.7 % | +1.3 % | -1.0 % |
| image | multilabel | log loss | G06.C0.1 | 522 | 0.391 | +11.1 % | -7.0 % | -11.7 % | -7.0 % |
| myocardial_infarction_complications | multilabel | log loss | G09.C0.1 | 599 | 0.220 | +1.1 % | -3.6 % | -5.2 % | -3.6 % |
| water_quality | multilabel | log loss | G03.C0.1 | 157 | 0.547 | +6.5 % | -2.0 % | -2.0 % | -2.0 % |
| pneumoniamnist | multimodal | log loss | G03.C0.1 | 4 | 0.552 | -42.9 % | -56.8 % | -48.3 % | -52.0 % |
| ham10000 | multimodal | log loss | G11.C1 | 71 | 0.759 | -20.8 % | -33.9 % | -27.2 % | -33.9 % |
| iba_dr_mdy_loss_4w | named: IBA-DR paper | log loss | G09.C0.1 | 17 | 0.526 | +1.7 % | +13.9 % | +6.2 % | +1.7 % |
| iba_dr_ewd_vol_1w | named: IBA-DR paper | RMSE | G16 | 25 | 0.911 | -5.9 % | -4.0 % | -2.2 % | -5.9 % |
| iba_dr_mdy_vol_1w | named: IBA-DR paper | RMSE | G11 | 15 | 0.843 | -2.4 % | +3.6 % | -1.6 % | +3.6 % |
| iba_dr_mub_vol_1w | named: IBA-DR paper | RMSE | G09 | 13 | 1.055 | -0.2 % | -0.0 % | +2.9 % | -0.2 % |
| iba_dr_spgsci_vol_1w | named: IBA-DR paper | RMSE | G16 | 25 | 0.893 | -3.4 % | +6.9 % | +2.0 % | +3.1 % |
| iba_dr_xlk_vol_1w | named: IBA-DR paper | RMSE | G16 | 31 | 0.992 | -5.6 % | -15.9 % | -10.4 % | -5.6 % |
| aloi | tab_anomaly | PR-AUC | G04.C10 | 18 | 0.063 | -10.9 % | -65.2 % | -89.4 % | -65.2 % |
| annthyroid | tab_anomaly | PR-AUC | G16.C1 | 10 | 0.899 | +9.8 % | -4.4 % | -7.0 % | -4.4 % |
| donors | tab_anomaly | PR-AUC | G16.C1 | 17 | 1.000 | +0.0 % | -0.0 % | -0.0 % | +0.0 % |
| fault | tab_anomaly | PR-AUC | G12.C10 | 20 | 0.631 | -1.4 % | -21.9 % | -22.3 % | -21.9 % |
| http | tab_anomaly | PR-AUC | G09.C0.1 | 2 | 1.000 | +0.0 % | +0.1 % | +0.0 % | +0.0 % |
| landsat | tab_anomaly | PR-AUC | G07.C10 | 27 | 0.600 | +24.6 % | -32.2 % | -36.1 % | -32.2 % |
| magic_gamma | tab_anomaly | PR-AUC | G03.C10 | 15 | 0.877 | +13.7 % | -3.9 % | -5.5 % | -3.9 % |
| mnist | tab_anomaly | PR-AUC | G11.C0.1 | 55 | 0.950 | +3.2 % | -2.9 % | -4.3 % | -2.9 % |
| optdigits | tab_anomaly | PR-AUC | G07.C0.1 | 45 | 0.997 | +2.7 % | -0.3 % | +0.3 % | -0.3 % |
| pendigits | tab_anomaly | PR-AUC | G11.C10 | 17 | 0.997 | +1.4 % | -0.3 % | -0.3 % | -0.3 % |
| pima | tab_anomaly | PR-AUC | G12.C0.1 | 7 | 0.734 | -4.1 % | -0.8 % | -0.0 % | -4.1 % |
| shuttle | tab_anomaly | PR-AUC | G03.C10 | 7 | 0.987 | +0.7 % | -1.3 % | -1.3 % | -1.3 % |
| skin | tab_anomaly | PR-AUC | G08.C10 | 7 | 0.844 | +24.3 % | -15.5 % | -15.5 % | -15.5 % |
| wilt | tab_anomaly | PR-AUC | G04.C1 | 13 | 0.883 | +43.0 % | +5.6 % | -2.2 % | +5.6 % |
| albert | tab_binary | log loss | G04.C0.1 | 27 | 0.621 | +3.4 % | -2.1 % | -2.2 % | -2.1 % |
| aps_failure | tab_binary | log loss | G04.C0.1 | 87 | 0.030 | +20.0 % | -25.7 % | -33.2 % | -25.7 % |
| bank_customer_churn | tab_binary | log loss | G12.C10 | 17 | 0.333 | +19.3 % | -5.5 % | -6.1 % | -5.5 % |
| blood_transfusion | tab_binary | log loss | G09.C1 | 3 | 0.455 | +1.8 % | +3.2 % | +3.8 % | +1.9 % |
| california | tab_binary | log loss | G04.C10 | 15 | 0.361 | +4.4 % | -51.2 % | -68.0 % | -51.2 % |
| cervical_cancer_risk_factors | tab_binary | log loss | G05.C0.1 | 15 | 0.215 | +5.7 % | +1.4 % | +3.0 % | +1.5 % |
| electricity | tab_binary | log loss | G04.C10 | 18 | 0.449 | +12.8 % | -65.8 % | -129.4 % | -65.8 % |
| glioma_grading_clinical_and_mutation_features | tab_binary | log loss | G11.C0.1 | 15 | 0.411 | -3.6 % | -3.4 % | -0.2 % | -3.4 % |
| mammographic_mass | tab_binary | log loss | G07.C1 | 7 | 0.456 | -4.9 % | -5.6 % | -6.6 % | -4.9 % |
| polish_companies_bankruptcy | tab_binary | log loss | G08.C0.1 | 31 | 0.178 | +29.6 % | -63.7 % | -59.2 % | -63.7 % |
| regensburg_pediatric_appendicitis | tab_binary | log loss | G03.C0.1 | 31 | 0.253 | -10.8 % | -16.9 % | -16.6 % | -16.9 % |
| seismic_bumps | tab_binary | log loss | G01.C0.1 | 9 | 0.208 | +4.1 % | +0.0 % | +1.8 % | +4.1 % |
| asp_potassco_classification | tab_multiclass | log loss | G16.C0.1 | 730 | 2.349 | +2.9 % | +8.1 % | +12.1 % | +7.6 % |
| cardiotocography | tab_multiclass | log loss | G12.C0.1 | 64 | 0.280 | +46.5 % | +5.8 % | -30.7 % | +5.8 % |
| contraceptive_method_choice | tab_multiclass | log loss | G11.C0.1 | 35 | 0.900 | +3.3 % | -3.7 % | -4.8 % | -3.7 % |
| covertype | tab_multiclass | log loss | G13.C0.1 | 30 | 0.727 | +74.9 % | +82.1 % | +4.0 % | -15.1 % |
| ghanas_indigenous_intel | tab_multiclass | log loss | G16.C0.1 | 47 | 0.105 | +5.0 % | +0.1 % | -3.5 % | +7.0 % |
| national_poll_on_healthy_aging_npha | tab_multiclass | log loss | G01.C0.1 | 32 | 1.033 | -1.6 % | -2.0 % | -5.6 % | -1.6 % |
| sdss_17 | tab_multiclass | log loss | G15.C10 | 45 | 0.110 | +27.6 % | -34.3 % | -32.0 % | -34.3 % |
| splice | tab_multiclass | log loss | G07.C0.1 | 255 | 0.130 | -4.3 % | -15.5 % | -25.0 % | -15.5 % |
| airfoil_self_noise | tab_regression | RMSE | G12 | 11 | 4.542 | +14.0 % | -127.4 % | -224.9 % | -127.4 % |
| brazilian_houses | tab_regression | RMSE | G08 | 16 | 0.144 | +75.4 % | -50.5 % | -43.8 % | -50.5 % |
| cooking_time | tab_regression | RMSE | G12 | 69 | 0.484 | +7.2 % | -1.2 % | -1.3 % | -1.2 % |
| healthcare_insurance_expenses | tab_regression | RMSE | G16 | 10 | 0.359 | +15.2 % | -10.2 % | -5.8 % | -3.6 % |
| houses | tab_regression | RMSE | G16 | 17 | 0.317 | +3.0 % | -44.5 % | -52.2 % | -44.5 % |
| mutual_funds_india | tab_regression | RMSE | G12 | 17 | 6.656 | -1.6 % | -7.0 % | -8.9 % | -7.0 % |
| nyc_taxi_green_dec_2016 | tab_regression | RMSE | G04 | 15 | 0.470 | +4.7 % | -29.2 % | -23.5 % | -29.2 % |
| rossmann_store_sales | tab_regression | RMSE | G15 | 21 | 2692.971 | -0.1 % | -52.8 % | -94.5 % | -52.8 % |
| seattlecrime6 | tab_regression | RMSE | G08 | 6 | 385.800 | +1.9 % | -2.2 % | -2.2 % | -2.2 % |
| sulfur | tab_regression | RMSE | G12 | 13 | 0.035 | +24.0 % | -15.8 % | -52.0 % | -15.8 % |
| support2 | tab_regression | RMSE | G11 | 24 | 11.323 | -0.2 % | +0.5 % | +2.6 % | -0.2 % |
| video_game_fps_prediction | tab_regression | RMSE | G16 | 44 | 0.024 | +34.2 % | -883.0 % | -255.8 % | -883.0 % |
| eeg_eye_state | ts_events | log loss | G01.C0.1 | 7 | 0.652 | +2.2 % | +50.7 % | +2.0 % | -63.8 % |
| ozone_level_detection | ts_events | log loss | G08.C0.1 | 32 | 0.104 | -17.2 % | -11.6 % | -29.0 % | -13.0 % |
| sepsis_prediction | ts_events | log loss | G08.C0.1 | 29 | 0.060 | +12.0 % | +20.7 % | -23.5 % | -1.6 % |
| air_quality | ts_events | RMSE | G11 | 8 | 0.468 | -1.4 % | -2.0 % | -12.8 % | -2.0 % |
| individual_household_electric_power_consumption | ts_events | RMSE | G11 | 7 | 0.039 | -0.8 % | -46.2 % | -29.8 % | -0.6 % |
| metro_interstate_traffic_volume | ts_events | RMSE | G07 | 14 | 1667.368 | +7.4 % | -3.0 % | -8.6 % | -6.9 % |
| seoul_bike_sharing_demand | ts_events | RMSE | G04 | 17 | 528.273 | -13.5 % | +2.2 % | +31.5 % | +0.8 % |
| steel_industry_energy_consumption | ts_events | RMSE | G11 | 10 | 6.830 | +23.7 % | -317.1 % | -579.7 % | -317.1 % |

## Caveats

- EBM runs with 4 bags and 10 interactions, not interpret's defaults; RuleFit has no multiclass tasks (9 missing).
- The confirmation pool's strata have 2–14 tasks each, too few for tests by stratum.
- One machine (the Mac); compare with other runs only on the Mac.
