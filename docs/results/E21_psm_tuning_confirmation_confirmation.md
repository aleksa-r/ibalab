# E21_psm_tuning_confirmation (confirmation)

PSM tuned: the set-ups chosen on PSM's development splits, run once on the hold-out.

## psm — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| raw_lasso_tuned | 0.5187 |  | 1 |  | 30 |
| raw_lightgbm_tuned | 0.5262 |  | 1 |  | 4 |
| raw_linear_tuned | 0.5177 |  | 1 |  | 1 |
| raw_rulefit_tuned | 0.5414 |  | 1 |  | 97 |
| raw_symreg_tuned | 0.4092 |  | 1 |  | 13 |
| raw_tree_tuned | 0.4358 |  | 1 |  | 2 |
| raw_xgboost_tuned | 0.5019 |  | 1 |  | 8 |
| tuned_overall | 0.4502 |  | 1 | 13.0 | 5 |
| tuned_readable | 0.3861 |  | 1 | 17.0 | 2 |

## Paired comparison against `tuned_readable` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| psm | raw_lasso_tuned | 13177 | +0.27805 | +27.31 | [+0.19586, +0.35679] | 0.000 | – |
| psm | raw_lightgbm_tuned | 13177 | +1.61100 | +158.25 | [+1.39955, +1.81634] | 0.000 | – |
| psm | raw_linear_tuned | 13177 | +0.29226 | +28.71 | [+0.21245, +0.36810] | 0.000 | – |
| psm | raw_rulefit_tuned | 13177 | +1.31649 | +129.32 | [+1.14423, +1.48409] | 0.000 | – |
| psm | raw_symreg_tuned | 13177 | +0.17026 | +16.72 | [+0.12774, +0.21285] | 0.000 | – |
| psm | raw_tree_tuned | 13177 | +0.12660 | +12.44 | [+0.07934, +0.17329] | 0.000 | – |
| psm | raw_xgboost_tuned | 13177 | +1.29599 | +127.30 | [+1.12377, +1.46540] | 0.000 | – |
| psm | tuned_overall | 13177 | +0.10522 | +10.34 | [+0.06208, +0.14917] | 0.000 | – |

## Formulas of `tuned_readable` (final split)

**psm**

| group | formula | coefficient |
|---|---|---|
| around_f09 | f10 high | -0.741 |
| around_f12 | f13__std24 high AND f19 NOT high | +0.025 |
| around_f00 | f01 high | +0.155 |
| around_f03 | f03__std24 NOT high | -0.151 |
| around_f06 | f06 high AND f06__std24 high | +0.656 |
| around_f11 | f11__std24 NOT high | +0.397 |
| around_f15 | f15__std24 high | +1.659 |
| around_f18 | f18 high | +1.205 |
| around_f20 | f20__std24 NOT high | +0.048 |
| around_f21 | f21 high AND f21__std24 NOT high | +0.317 |
| around_f22 | f22 high AND f22__std24 high | +0.248 |
| around_f24 | f24 high AND f24__std24 high | +0.203 |
