# E18_multilabel_confirmation (confirmation)

Does IBA carry over to multilabel tasks (several labels per row) with binary relevance: one formula set and one sigmoid per label? The E15 recipe, with and without search, against raw-variable models and the established interpretable models, each also fitted per label.

## emotions — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4121 |  | 1 | 94.0 | 1 |
| raw_ebm | 0.3718 |  | 1 | 0.0 | 61 |
| raw_ebm_full | 0.3920 |  | 1 | 0.0 | 1372 |
| raw_lasso | 0.3914 |  | 1 | 0.0 | 0 |
| raw_lightgbm | 0.3999 |  | 1 | 0.0 | 2 |
| raw_linear | 0.4415 |  | 1 | 0.0 | 0 |
| raw_rulefit | 0.5315 |  | 1 | 0.0 | 17 |
| raw_symreg | 0.4206 |  | 1 | 0.0 | 60 |
| raw_tree | 0.4781 |  | 1 | 0.0 | 0 |
| raw_xgboost | 0.3748 |  | 1 | 0.0 | 5 |
| recipe | 0.4247 |  | 1 | 116.0 | 1 |
| recipe_abc | 0.4181 | 0.0087 | 3 | 78.3 | 19 |
| recipe_lgbm | 0.4305 |  | 1 | 116.0 | 1 |

## yeast — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.4800 |  | 1 | 28.0 | 2 |
| raw_ebm | 0.4230 |  | 1 | 0.0 | 267 |
| raw_ebm_full | 0.4382 |  | 1 | 0.0 | 6105 |
| raw_lasso | 0.4426 |  | 1 | 0.0 | 1 |
| raw_lightgbm | 0.4491 |  | 1 | 0.0 | 18 |
| raw_linear | 0.4585 |  | 1 | 0.0 | 0 |
| raw_rulefit | 0.6135 |  | 1 | 0.0 | 92 |
| raw_symreg | 0.4801 |  | 1 | 0.0 | 166 |
| raw_tree | 0.4860 |  | 1 | 0.0 | 2 |
| raw_xgboost | 0.4237 |  | 1 | 0.0 | 18 |
| recipe | 0.4502 |  | 1 | 592.0 | 3 |
| recipe_abc | 0.4532 | 0.0019 | 3 | 325.7 | 60 |
| recipe_lgbm | 0.4699 |  | 1 | 592.0 | 7 |

## Paired comparison against `default_iba` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| emotions | raw_ebm | 89 | -0.04023 | -9.76 | [-0.07633, -0.01539] | 0.008 | – |
| emotions | raw_ebm_full | 89 | -0.02007 | -4.87 | [-0.08286, +0.02431] | 0.470 | – |
| emotions | raw_lasso | 89 | -0.02061 | -5.00 | [-0.04419, -0.00299] | 0.076 | – |
| emotions | raw_lightgbm | 89 | -0.01213 | -2.94 | [-0.06176, +0.02219] | 0.594 | – |
| emotions | raw_linear | 89 | +0.02941 | +7.14 | [-0.01458, +0.07121] | 0.308 | – |
| emotions | raw_rulefit | 89 | +0.11944 | +28.99 | [+0.06446, +0.15075] | 0.000 | – |
| emotions | raw_symreg | 89 | +0.00857 | +2.08 | [-0.02941, +0.03920] | 0.581 | – |
| emotions | raw_tree | 89 | +0.06601 | +16.02 | [+0.00822, +0.09580] | 0.004 | – |
| emotions | raw_xgboost | 89 | -0.03725 | -9.04 | [-0.07150, -0.00479] | 0.023 | – |
| emotions | recipe | 89 | +0.01267 | +3.08 | [-0.01377, +0.02787] | 0.273 | – |
| emotions | recipe_abc | 89 | +0.00606 | +1.47 | [-0.02652, +0.02855] | 0.671 | – |
| emotions | recipe_lgbm | 89 | +0.01842 | +4.47 | [-0.00361, +0.05847] | 0.266 | – |
| yeast | raw_ebm | 363 | -0.05698 | -11.87 | [-0.06579, -0.04225] | 0.000 | – |
| yeast | raw_ebm_full | 363 | -0.04187 | -8.72 | [-0.05467, -0.01871] | 0.000 | – |
| yeast | raw_lasso | 363 | -0.03744 | -7.80 | [-0.04840, -0.02203] | 0.000 | – |
| yeast | raw_lightgbm | 363 | -0.03088 | -6.43 | [-0.04523, -0.01333] | 0.000 | – |
| yeast | raw_linear | 363 | -0.02149 | -4.48 | [-0.03294, -0.00536] | 0.003 | – |
| yeast | raw_rulefit | 363 | +0.13344 | +27.80 | [+0.11124, +0.16147] | 0.000 | – |
| yeast | raw_symreg | 363 | +0.00005 | +0.01 | [-0.00607, +0.00720] | 0.988 | – |
| yeast | raw_tree | 363 | +0.00598 | +1.25 | [-0.00565, +0.02257] | 0.417 | – |
| yeast | raw_xgboost | 363 | -0.05635 | -11.74 | [-0.06613, -0.04258] | 0.000 | – |
| yeast | recipe | 363 | -0.02984 | -6.22 | [-0.03808, -0.01875] | 0.000 | – |
| yeast | recipe_abc | 363 | -0.02682 | -5.59 | [-0.03475, -0.01565] | 0.000 | – |
| yeast | recipe_lgbm | 363 | -0.01012 | -2.11 | [-0.02688, +0.00673] | 0.224 | – |
