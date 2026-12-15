# E23-E26: the model on top tuned, the log link bounded, consensus formulas, formulas shared across labels

Written by `scripts/extensions_report.py` from the result files; specs by `scripts/make_extensions.py`. Every choice was made on the development splits; the hold-out was used once per set-up.

## E23: the model on top, tuned

The confirmed IBA set-ups (E12, and E21 for PSM) with the comparison models' E19 grids for the model on top: C in {0.1, 1, 10} for the logistic regression, the eight LightGBM or XGBoost settings plus the defaults. Ridge regression picks its own penalty in every fit (13 values, internal cross-validation), for IBA and the raw linear model alike, so the regression set-ups with a linear model on top are not in the grid. Chosen on the development splits (mean over seeds), run once on the hold-out. Gain: + = better than the setting used so far.

| task | set-up | metric | settings | development: so far → best | chosen | hold-out: so far → chosen | gain |
|---|---|---|---|---|---|---|---|
| crop | readable | log loss | 3 | 0.1075 → 0.1075 | default | 0.1278 → 0.1278 | +0.0 % |
| dsads | readable | log loss | 3 | 0.1710 → 0.1710 | default | 0.5121 → 0.5121 | +0.0 % |
| ett_change | overall | RMSE | 9 | 1.8451 → 1.8099 | d3_lr0.03_n200 | 1.5312 → 1.4781 | +3.5 % |
| ett_rise | overall | log loss | 3 | 0.3372 → 0.3363 | C10 | 0.3654 → 0.3654 | -0.0 % |
| ett_rise | readable | log loss | 3 | 0.3412 → 0.3412 | default | 0.3761 → 0.3761 | +0.0 % |
| jena_change | overall | RMSE | 9 | 1.8931 → 1.8641 | nl31_lr0.03_n600 | 1.7528 → 1.7086 | +2.5 % |
| jena_frost | readable | log loss | 3 | 0.1846 → 0.1846 | C10 | 0.2008 → 0.2007 | +0.1 % |
| occupancy | overall | log loss | 9 | 0.0215 → 0.0199 | d3_lr0.1_n200 | 0.1039 → 0.1185 | -14.1 % |
| occupancy | readable | log loss | 3 | 0.0330 → 0.0326 | C10 | 0.0594 → 0.0596 | -0.2 % |
| psm | overall | PR-AUC | 9 | 0.7494 → 0.7494 | default | 0.4502 → 0.4502 | +0.0 % |
| psm | readable | PR-AUC | 3 | 0.5006 → 0.5015 | C0.1 | 0.3861 → 0.3864 | +0.1 % |
| skab | overall | PR-AUC | 9 | 0.8182 → 0.8222 | nl31_lr0.1_n600 | 0.3982 → 0.3956 | -0.7 % |
| skab | readable | PR-AUC | 3 | 0.6853 → 0.6873 | C0.1 | 0.3637 → 0.3637 | +0.0 % |

## E24: bounding and calibrating the log link

Per-class formulas with 'about' statements and the log link: a floor on each statement's degree before the logarithm (1e-6 as before, 1e-3, 0.01, 0.05) x a temperature fitted on out-of-fold predictions inside the training rows (whole people held out on DSADS) x the logistic penalty C (0.1, 1, 10): 24 combinations on the development splits. On the hold-out: the old link, each remedy alone, and the combination chosen in development (Dry Bean is a second dataset with a recipe fixed in advance; it is here as a check, not to be tuned). Log loss, lower is better; accuracy in brackets.

**crop** (development, best three: f6.temp.C1 0.1010, f6.temp.C0.1 0.1025, f3.temp.C0.1 0.1027)

| variant | development | hold-out |
|---|---|---|
| as before (floor 1e-6, no calibration, C = 1) | 0.1075 | 0.1278 (96.4 %) |
| floor 0.01 | 0.1134 | 0.1346 (96.1 %) |
| temperature | 0.1010 | 0.1283 (96.4 %) |
| C = 0.1 | 0.1733 | 0.1760 (95.8 %) |
| chosen (f6.temp.C1) | 0.1010 | 0.1283 (96.4 %) |

**drybean** (development, best three: f6.raw.C10 0.2199, f6.temp.C10 0.2199, f3.temp.C10 0.2206)

| variant | development | hold-out |
|---|---|---|
| as before (floor 1e-6, no calibration, C = 1) | 0.2224 | 0.1887 (92.8 %) |
| floor 0.01 | 0.2280 | 0.1986 (92.3 %) |
| temperature | 0.2224 | 0.1881 (92.8 %) |
| C = 0.1 | 0.2314 | 0.2025 (92.6 %) |
| chosen (f6.raw.C10) | 0.2199 | 0.1837 (92.9 %) |

**dsads** (development, best three: f6.temp.C0.1 0.1631, f6.raw.C1 0.1710, f6.temp.C1 0.1711)

| variant | development | hold-out |
|---|---|---|
| as before (floor 1e-6, no calibration, C = 1) | 0.1710 | 0.5121 (88.2 %) |
| floor 0.01 | 0.1926 | 0.4756 (86.8 %) |
| temperature | 0.1711 | 0.4917 (88.2 %) |
| C = 0.1 | 0.1788 | 0.3515 (88.8 %) |
| chosen (f6.temp.C0.1) | 0.1631 | 0.3789 (88.8 %) |


## E25: consensus formulas

Each readable set-up with its formula chosen once on all training rows (→ left) or as the vote of formulas chosen on five parts of the training rows, each leaving a fifth out (whole blocks and periods), keeping the literals chosen on at least three (→ right). Stability: mean Jaccard similarity of the literal sets (and of the inputs behind them) between development splits, and between search seeds on the same split.

| task | size | literal stability, splits | seeds | input stability | development | hold-out |
|---|---|---|---|---|---|---|
| crop | 130 → 130 | 0.70 → 0.72 |  →  | 1.00 → 1.00 | 0.1075 → 0.1076 | 0.1278 → 0.1279 |
| dsads | 725 → 703 | 0.20 → 0.19 |  →  | 0.98 → 0.96 | 0.1710 → 0.1674 | 0.5121 → 0.4501 |
| ett_change | 7 → 7 | 0.70 → 0.70 |  →  | 0.70 → 0.70 | 1.8565 → 1.8565 | 1.4663 → 1.4663 |
| ett_rise | 10 → 8 | 0.38 → 0.33 |  →  | 0.67 → 0.66 | 0.3412 → 0.3456 | 0.3761 → 0.3764 |
| jena_change | 19 → 14 | 0.13 → 0.30 | 0.20 → 0.38 | 0.45 → 0.57 | 2.4385 → 2.4957 | 2.3281 → 2.3708 |
| jena_frost | 19 → 13 | 0.19 → 0.22 | 0.17 → 0.26 | 0.49 → 0.39 | 0.1846 → 0.1953 | 0.2008 → 0.2021 |
| occupancy | 5 → 5 | 0.83 → 0.90 |  →  | 0.83 → 0.90 | 0.0330 → 0.0336 | 0.0594 → 0.0594 |
| psm | 19 → 18 | 0.41 → 0.49 |  →  | 0.47 → 0.56 | 0.5006 → 0.6270 | 0.3861 → 0.3125 |
| skab | 6 → 5 | 0.58 → 0.60 |  →  | 0.75 → 0.67 | 0.6853 → 0.6914 | 0.3637 → 0.3637 |
| skippd | 9 → 8 | 0.20 → 0.19 | 0.25 → 0.24 | 0.43 → 0.40 | 2.8576 → 2.8333 | 3.6366 → 3.6611 |

Medians: size 14 → 11 literals, literal stability across splits 0.39 → 0.41, input stability 0.69 → 0.66.

## E26: formulas shared across labels

Multilabel with the E18 recipe: one formula set per label (→ left) or one formula set shared by every label, each label with its own weights (→ right); without search (recipe) and with the bee-colony search (three seeds). Log loss, lower is better.

| task | size | literal stability, splits | seeds | input stability | development | hold-out |
|---|---|---|---|---|---|---|
| emotions | 120 → 18 | 0.52 → 0.41 |  →  | 0.72 → 0.52 | 0.4651 → 0.4796 | 0.4247 → 0.4360 |
| emotions recipe_abc | 90 → 12 | 0.20 → 0.21 | 0.33 → 0.36 | 0.60 → 0.28 | 0.4644 → 0.4643 | 0.4181 → 0.4251 |
| yeast | 606 → 40 | 0.13 → 0.10 |  →  | 0.96 → 0.40 | 0.4560 → 0.4597 | 0.4502 → 0.4491 |
| yeast recipe_abc | 338 → 20 | 0.06 → 0.04 | 0.35 → 0.27 | 0.88 → 0.23 | 0.4572 → 0.4648 | 0.4532 → 0.4567 |

Medians: size 229 → 19 literals, literal stability across splits 0.17 → 0.16, input stability 0.80 → 0.34.
