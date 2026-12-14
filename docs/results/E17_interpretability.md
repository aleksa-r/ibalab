# E17 interpretability, measured

Measured on the development splits only; the hold-out is not touched. Medians over tasks. Method: `scripts/interpretability.py`. Each comparison model is measured with the settings it was confirmed with: tuned in development (E19) on the first nine tasks, standard settings elsewhere (lasso penalty 0.05, tree depth 4, RuleFit 30 rules, gplearn parsimony 0.001). The csv also has the standard settings on the first nine tasks.

- **Size**: what a reader has to read (IBA: literals over all formulas, all classes or labels).
- **Stability, explanation**: mean pairwise Jaccard similarity, across the development splits, of the explanation itself: IBA's literals (group, variable, direction; "x about v" without its centre); for the baselines the inputs they use, which is all their explanation names.
- **Stability, inputs**: the same on the inputs used, for every model (IBA: the variables behind its literals). This is the like-for-like comparison.
- **Faithfulness**: Spearman correlation between a term's weight and the loss increase on the test rows when that term is replaced by its training mean; models with a linear model on top only.

| model | tasks | median size | stability, explanation | stability, inputs | faithfulness | top term agrees |
|---|---|---|---|---|---|---|
| IBA readable | 22 | 11 literals | 0.41 | 0.65 | 0.62 | 74% of splits |
| lasso | 22 | 17 inputs | 0.69 | 0.69 | 0.46 | 54% of splits |
| decision tree | 22 | 15 leaves | 0.48 | 0.48 |  |  |
| RuleFit | 19 | 30 terms | 0.56 | 0.56 |  |  |
| symbolic regression | 19 | 24 nodes | 0.50 | 0.50 |  |  |

Across the three search seeds on the same split, readable IBA's literals overlap with a median Jaccard of 0.20 (5 tasks with search).

## Per task

| task | model | size | inputs on top (IBA: formulas) | stability, explanation | stability, inputs | stability across seeds | faithfulness |
|---|---|---|---|---|---|---|---|
| appliances_change | IBA readable | 19.8 literals | 12.0 | 0.39 | 0.39 |  | 0.62 |
| appliances_change | lasso | 12.8 inputs | 12.8 | 0.68 | 0.68 |  | 0.76 |
| appliances_change | RuleFit | 28.5 terms | 30.0 | 0.52 | 0.52 |  |  |
| appliances_change | symbolic regression | 5.5 nodes | 30.0 | 0.75 | 0.75 |  |  |
| appliances_change | decision tree | 15.0 leaves | 30.0 | 0.65 | 0.65 |  |  |
| appliances_spike | IBA readable | 17.5 literals | 12.0 | 0.41 | 0.41 |  | 0.60 |
| appliances_spike | lasso | 19.2 inputs | 19.2 | 0.64 | 0.64 |  | 0.66 |
| appliances_spike | RuleFit | 26.8 terms | 30.0 | 0.50 | 0.50 |  |  |
| appliances_spike | symbolic regression | 11.5 nodes | 30.0 | 0.25 | 0.25 |  |  |
| appliances_spike | decision tree | 13.8 leaves | 30.0 | 0.48 | 0.48 |  |  |
| beijing_change | IBA readable | 8.8 literals | 6.0 | 0.66 | 0.66 |  | 0.36 |
| beijing_change | lasso | 28.8 inputs | 28.8 | 0.77 | 0.77 |  | 0.63 |
| beijing_change | RuleFit | 29.8 terms | 34.0 | 0.65 | 0.65 |  |  |
| beijing_change | symbolic regression | 24.5 nodes | 34.0 | 0.40 | 0.40 |  |  |
| beijing_change | decision tree | 16.0 leaves | 34.0 | 0.46 | 0.46 |  |  |
| beijing_frost | IBA readable | 7.8 literals | 6.0 | 0.94 | 0.94 |  | 0.64 |
| beijing_frost | lasso | 11.2 inputs | 11.2 | 0.88 | 0.88 |  | 0.23 |
| beijing_frost | RuleFit | 29.5 terms | 17.0 | 0.65 | 0.65 |  |  |
| beijing_frost | symbolic regression | 37.5 nodes | 17.0 | 0.78 | 0.78 |  |  |
| beijing_frost | decision tree | 15.0 leaves | 17.0 | 0.60 | 0.60 |  |  |
| crop | IBA readable | 130.2 literals | 71.5 | 0.70 | 1.00 |  | 0.63 |
| crop | lasso | 7.0 inputs | 7.0 | 1.00 | 1.00 |  | 0.95 |
| crop | lasso, tuned | 14.0 inputs | 14.0 | 1.00 | 1.00 |  | 0.77 |
| crop | decision tree | 6.5 leaves | 7.0 | 1.00 | 1.00 |  |  |
| crop | decision tree, tuned | 16.0 leaves | 7.0 | 1.00 | 1.00 |  |  |
| drybean | IBA readable | 31.2 literals | 21.0 | 0.88 | 1.00 |  | 0.84 |
| drybean | lasso | 12.0 inputs | 12.0 | 1.00 | 1.00 |  | 0.33 |
| drybean | decision tree | 15.2 leaves | 16.0 | 0.66 | 0.66 |  |  |
| dsads | IBA readable | 725.2 literals | 418.0 | 0.20 | 0.98 |  | 0.05 |
| dsads | lasso | 82.2 inputs | 82.2 | 0.85 | 0.85 |  | 0.13 |
| dsads | lasso, tuned | 96.2 inputs | 96.2 | 0.92 | 0.92 |  | 0.14 |
| dsads | decision tree | 9.8 leaves | 106.0 | 0.29 | 0.29 |  |  |
| dsads | decision tree, tuned | 15.2 leaves | 106.0 | 0.31 | 0.31 |  |  |
| emotions | IBA readable | 120.0 literals | 54.0 | 0.52 | 0.53 |  | 0.36 |
| emotions | lasso | 60.5 inputs | 60.5 | 0.49 | 0.49 |  | 0.32 |
| emotions | RuleFit | 166.2 terms | 432.0 | 0.44 | 0.44 |  |  |
| emotions | symbolic regression | 155.0 nodes | 432.0 | 0.36 | 0.36 |  |  |
| emotions | decision tree | 32.8 leaves | 432.0 | 0.17 | 0.17 |  |  |
| ett2_change | IBA readable | 7.8 literals | 5.0 | 0.73 | 0.73 |  | 0.92 |
| ett2_change | lasso | 12.8 inputs | 12.8 | 0.76 | 0.76 |  | 0.77 |
| ett2_change | RuleFit | 29.8 terms | 22.0 | 0.76 | 0.76 |  |  |
| ett2_change | symbolic regression | 63.0 nodes | 22.0 | 0.40 | 0.40 |  |  |
| ett2_change | decision tree | 15.8 leaves | 22.0 | 0.64 | 0.64 |  |  |
| ett2_rise | IBA readable | 8.0 literals | 5.0 | 0.65 | 0.65 |  | 0.65 |
| ett2_rise | lasso | 10.5 inputs | 10.5 | 0.52 | 0.52 |  | 0.82 |
| ett2_rise | RuleFit | 28.8 terms | 22.0 | 0.56 | 0.56 |  |  |
| ett2_rise | symbolic regression | 20.5 nodes | 22.0 | 0.53 | 0.53 |  |  |
| ett2_rise | decision tree | 13.8 leaves | 22.0 | 0.61 | 0.61 |  |  |
| ett_change | IBA readable | 7.0 literals | 5.0 | 0.70 | 0.70 |  | 0.33 |
| ett_change | lasso | 6.2 inputs | 6.2 | 0.55 | 0.55 |  | 0.26 |
| ett_change | lasso, tuned | 6.2 inputs | 6.2 | 0.55 | 0.55 |  | 0.26 |
| ett_change | RuleFit | 29.5 terms | 22.0 | 0.66 | 0.66 |  |  |
| ett_change | RuleFit, tuned | 29.8 terms | 33.0 | 0.55 | 0.55 |  |  |
| ett_change | symbolic regression | 1.5 nodes | 22.0 | 1.00 | 1.00 |  |  |
| ett_change | symbolic regression, tuned | 8.0 nodes | 11.0 | 0.46 | 0.46 |  |  |
| ett_change | decision tree | 15.5 leaves | 22.0 | 0.58 | 0.58 |  |  |
| ett_change | decision tree, tuned | 8.0 leaves | 33.0 | 0.92 | 0.92 |  |  |
| ett_rise | IBA readable | 10.0 literals | 6.0 | 0.38 | 0.67 |  | 0.58 |
| ett_rise | lasso | 13.2 inputs | 13.2 | 0.62 | 0.62 |  | 0.08 |
| ett_rise | lasso, tuned | 9.8 inputs | 9.8 | 0.48 | 0.48 |  | 0.43 |
| ett_rise | RuleFit | 29.2 terms | 22.0 | 0.63 | 0.63 |  |  |
| ett_rise | RuleFit, tuned | 57.2 terms | 22.0 | 0.86 | 0.86 |  |  |
| ett_rise | symbolic regression | 14.5 nodes | 22.0 | 0.37 | 0.37 |  |  |
| ett_rise | symbolic regression, tuned | 29.0 nodes | 33.0 | 0.49 | 0.49 |  |  |
| ett_rise | decision tree | 14.5 leaves | 22.0 | 0.62 | 0.62 |  |  |
| ett_rise | decision tree, tuned | 7.8 leaves | 33.0 | 0.48 | 0.48 |  |  |
| jena_change | IBA readable | 16.8 literals | 10.2 | 0.10 | 0.42 | 0.20 | 0.98 |
| jena_change | lasso | 30.0 inputs | 30.0 | 1.00 | 1.00 |  | 0.97 |
| jena_change | lasso, tuned | 40.8 inputs | 40.8 | 0.87 | 0.87 |  | 0.98 |
| jena_change | RuleFit | 27.5 terms | 38.0 | 0.85 | 0.85 |  |  |
| jena_change | RuleFit, tuned | 59.5 terms | 57.0 | 0.75 | 0.75 |  |  |
| jena_change | symbolic regression | 7.0 nodes | 38.0 | 0.75 | 0.75 |  |  |
| jena_change | symbolic regression, tuned | 21.0 nodes | 19.0 | 0.62 | 0.62 |  |  |
| jena_change | decision tree | 16.0 leaves | 38.0 | 0.92 | 0.92 |  |  |
| jena_change | decision tree, tuned | 62.2 leaves | 38.0 | 0.68 | 0.68 |  |  |
| jena_frost | IBA readable | 19.0 literals | 13.0 | 0.16 | 0.47 | 0.17 | 0.63 |
| jena_frost | lasso | 11.2 inputs | 11.2 | 0.82 | 0.82 |  | 0.65 |
| jena_frost | lasso, tuned | 48.2 inputs | 48.2 | 0.78 | 0.78 |  | 0.50 |
| jena_frost | RuleFit | 27.0 terms | 19.0 | 0.81 | 0.81 |  |  |
| jena_frost | RuleFit, tuned | 56.2 terms | 19.0 | 0.83 | 0.83 |  |  |
| jena_frost | symbolic regression | 25.0 nodes | 19.0 | 0.83 | 0.83 |  |  |
| jena_frost | symbolic regression, tuned | 24.5 nodes | 19.0 | 0.67 | 0.67 |  |  |
| jena_frost | decision tree | 16.0 leaves | 19.0 | 0.64 | 0.64 |  |  |
| jena_frost | decision tree, tuned | 16.0 leaves | 38.0 | 0.52 | 0.52 |  |  |
| occupancy | IBA readable | 5.0 literals | 4.0 | 0.83 | 0.83 |  | 0.90 |
| occupancy | lasso | 4.5 inputs | 4.5 | 0.60 | 0.60 |  | 0.52 |
| occupancy | lasso, tuned | 4.5 inputs | 4.5 | 0.60 | 0.60 |  | 0.52 |
| occupancy | RuleFit | 28.2 terms | 8.0 | 0.65 | 0.65 |  |  |
| occupancy | RuleFit, tuned | 27.2 terms | 8.0 | 0.65 | 0.65 |  |  |
| occupancy | symbolic regression | 21.5 nodes | 8.0 | 0.60 | 0.60 |  |  |
| occupancy | symbolic regression, tuned | 26.5 nodes | 8.0 | 0.52 | 0.52 |  |  |
| occupancy | decision tree | 8.0 leaves | 8.0 | 0.60 | 0.60 |  |  |
| occupancy | decision tree, tuned | 5.5 leaves | 16.0 | 0.58 | 0.58 |  |  |
| psm | IBA readable | 12.5 literals | 9.0 | 0.12 | 0.33 |  | 0.11 |
| psm | lasso | 42.5 inputs | 42.5 | 0.78 | 0.78 |  | 0.17 |
| psm | RuleFit | 28.8 terms | 50.0 | 0.50 | 0.50 |  |  |
| psm | symbolic regression | 22.5 nodes | 50.0 | 0.50 | 0.50 |  |  |
| psm | decision tree | 14.0 leaves | 50.0 | 0.35 | 0.35 |  |  |
| skab | IBA readable | 5.5 literals | 4.0 | 0.58 | 0.75 |  | 0.30 |
| skab | lasso | 10.0 inputs | 10.0 | 0.54 | 0.54 |  | 0.53 |
| skab | lasso, tuned | 3.0 inputs | 3.0 | 0.75 | 0.75 |  | 1.00 |
| skab | RuleFit | 28.8 terms | 16.0 | 0.73 | 0.73 |  |  |
| skab | RuleFit, tuned | 26.5 terms | 24.0 | 0.56 | 0.56 |  |  |
| skab | symbolic regression | 11.5 nodes | 16.0 | 0.35 | 0.35 |  |  |
| skab | symbolic regression, tuned | 25.0 nodes | 8.0 | 1.00 | 1.00 |  |  |
| skab | decision tree | 11.0 leaves | 16.0 | 0.54 | 0.54 |  |  |
| skab | decision tree, tuned | 14.5 leaves | 24.0 | 0.40 | 0.40 |  |  |
| skippd | IBA readable | 8.8 literals | 7.2 | 0.19 | 0.46 | 0.25 | 0.88 |
| skippd | lasso | 13.0 inputs | 13.0 | 0.44 | 0.44 |  | 0.56 |
| skippd | lasso, tuned | 13.0 inputs | 13.0 | 0.44 | 0.44 |  | 0.56 |
| skippd | RuleFit | 29.2 terms | 82.0 | 0.42 | 0.42 |  |  |
| skippd | RuleFit, tuned | 29.2 terms | 82.0 | 0.42 | 0.42 |  |  |
| skippd | symbolic regression | 108.0 nodes | 82.0 | 0.20 | 0.20 |  |  |
| skippd | symbolic regression, tuned | 108.0 nodes | 82.0 | 0.20 | 0.20 |  |  |
| skippd | decision tree | 16.0 leaves | 82.0 | 0.29 | 0.29 |  |  |
| skippd | decision tree, tuned | 40.0 leaves | 82.0 | 0.43 | 0.43 |  |  |
| smd | IBA readable | 16.0 literals | 13.0 | nan | nan |  | 0.49 |
| smd | lasso | 32.0 inputs | 32.0 | nan | nan |  | 0.42 |
| smd | RuleFit | 32.0 terms | 64.0 | nan | nan |  |  |
| smd | symbolic regression | 45.0 nodes | 64.0 | nan | nan |  |  |
| smd | decision tree | 10.0 leaves | 64.0 | nan | nan |  |  |
| stocknet_size | IBA readable | 3.5 literals | 3.5 | 0.34 | 0.57 | 0.33 | 0.75 |
| stocknet_size | lasso | 26.2 inputs | 26.2 | 0.48 | 0.48 |  | 0.42 |
| stocknet_size | RuleFit | 35.8 terms | 46.0 | 0.60 | 0.60 |  |  |
| stocknet_size | symbolic regression | 3.0 nodes | 46.0 | 1.00 | 1.00 |  |  |
| stocknet_size | decision tree | 15.0 leaves | 46.0 | 0.46 | 0.46 |  |  |
| stocknet_up | IBA readable | 1.0 literals | 1.0 | 0.17 | 0.17 | 0.19 |  |
| stocknet_up | lasso | 33.8 inputs | 33.8 | 0.69 | 0.69 |  | -0.04 |
| stocknet_up | RuleFit | 26.8 terms | 46.0 | 0.28 | 0.28 |  |  |
| stocknet_up | symbolic regression | 1.5 nodes | 46.0 | 0.50 | 0.50 |  |  |
| stocknet_up | decision tree | 14.5 leaves | 46.0 | 0.40 | 0.40 |  |  |
| yeast | IBA readable | 606.0 literals | 336.0 | 0.13 | 0.45 |  | 0.15 |
| yeast | lasso | 351.2 inputs | 351.2 | 0.51 | 0.51 |  | 0.24 |
| yeast | RuleFit | 383.0 terms | 1442.0 | 0.37 | 0.37 |  |  |
| yeast | symbolic regression | 202.0 nodes | 1442.0 | 0.34 | 0.34 |  |  |
| yeast | decision tree | 140.5 leaves | 1442.0 | 0.15 | 0.15 |  |  |

EBM (not refitted): one shape function per input plus ten pairwise interactions with the light settings; it uses every input on every split, so its input set is trivially stable, but each shape function is a curve to read rather than a statement.
