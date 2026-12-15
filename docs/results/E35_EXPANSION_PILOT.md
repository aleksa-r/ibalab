# E35: pilot on the expansion's development pool

**All 20 new development datasets run end to end on the Mac (40 studies, 256 s of model time), so the expansion's
data layer works:** categorical attributes, grouped splits, image embeddings, multi-series anomaly data and the IBA-DR
panel. With one fixed set of settings, nothing tuned, growth lowers the loss on 13 of 20 datasets (median +1.4 %).
Development splits only; spec `experiments/E35_expansion_pilot.yaml`; values in `E35_summary.csv`.

## Settings

Both studies use rank scaling, automatic groups (hierarchical) or the panel's own groups (IBA-DR), literal limit
sqrt, the linear model on top, transformations chosen per group (time-based ones only for series), no search, and
E34's fixes. Multiclass data get one formula per class. **grown** adds E31's growth (one statement per group, the
folds stopping rule, pairs across groups).

## Results

| Dataset | Kind | Metric | Readable | Grown | Gain | Statements with "x is c" | Seconds (grown) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| cicids | anomaly (series) | PR-AUC | 0.589 | 0.910 | +54.6 % | 0 | 49.7 |
| visualizing soil | regression | RMSE | 1.620 | 1.071 | +33.9 % | 0 | 0.2 |
| Diabetic Retinopathy Debrecen | binary | log loss | 0.638 | 0.564 | +11.6 % | 0 | 0.8 |
| mammography | anomaly | PR-AUC | 0.545 | 0.607 | +11.4 % | 0 | 1.6 |
| backdoor | anomaly | PR-AUC | 0.883 | 0.966 | +9.3 % | 0 | 67.8 |
| IBA-DR SPY volatility | regression | RMSE | 1.056 | 0.979 | +7.3 % | 0 | 1.3 |
| road safety | binary | log loss | 0.595 | 0.556 | +6.5 % | 0 | 9.4 |
| hepatitis C | multiclass | log loss | 0.267 | 0.256 | +4.3 % | 15 | 2.1 |
| bad customer detection | binary | log loss | 0.319 | 0.313 | +1.8 % | 26 | 0.9 |
| amazon employee access | binary | log loss | 0.216 | 0.212 | +1.5 % | 36 | 19.0 |
| IBA-DR SPY 4-week loss | binary | log loss | 0.480 | 0.473 | +1.4 % | 0 | 2.0 |
| SpamBase | anomaly | PR-AUC | 0.958 | 0.966 | +0.8 % | 0 | 3.4 |
| delays Zurich | regression | RMSE | 3.094 | 3.092 | +0.1 % | 0 | 1.6 |
| BreastMNIST | binary (images) | log loss | 0.565 | 0.565 | −0.1 % | 0 | 0.2 |
| IBA-DR XLE volatility | regression | RMSE | 0.915 | 0.919 | −0.4 % | 0 | 1.3 |
| sat11 runtime | regression | RMSE | 2.804 | 2.817 | −0.4 % | 0 | 2.8 |
| IBA-DR EFA volatility | regression | RMSE | 1.034 | 1.046 | −1.1 % | 0 | 1.2 |
| IBA-DR GLD volatility | regression | RMSE | 0.923 | 0.935 | −1.2 % | 0 | 1.2 |
| Parkinson's telemonitoring | regression | RMSE | 12.99 | 13.59 | −4.6 % | 5 | 0.2 |
| IBA-DR TLT volatility | regression | RMSE | 0.852 | 0.908 | −6.6 % | 0 | 1.3 |

"Statements with "x is c"" counts the grown model's statements, over its four splits, that use a categorical level.

## What it shows and what it changed

- **Categorical attributes are used** where the data have categories: amazon employee access, bad customer
  detection, hepatitis C and Parkinson's telemonitoring.
- **Two fixes came out of the pilot.** Growth scored every pair of groups at once, which on backdoor (140 groups,
  39,000 pairs) ran out of memory: pairs are now scored in blocks, with the same scores. Growth on one formula shared
  by all classes had no numeric target: it is now skipped with a note, and multiclass data get one formula per class.
- **BreastMNIST barely moves:** its only input is the image embedding, reduced to 4 components by default. The
  development grid will use the 32 components the plan names.
- **Compute is small for IBA itself.** The cost of the expansion will sit in the comparison models (lasso,
  LightGBM, XGBoost, EBM) and the grid of about 12 settings, which the next run measures.
