# E17 interpretability, measured

Development splits only (the hold-out is not touched). Size = what a reader reads; stability = mean pairwise Jaccard similarity of the literals or inputs used, across the development splits (1 = the same every time); faithfulness = Spearman correlation between a term's weight and the loss increase when it is removed (models with a linear model on top). Medians over tasks. Method: `scripts/interpretability.py`.

| model | tasks | median size | median stability across splits | median faithfulness | top term agrees |
|---|---|---|---|---|---|
| IBA readable | 1.0 | 5 literals | 0.83 | 0.90 | 100% of splits |
| lasso | 1.0 | 4 inputs | 0.60 | 0.52 | 50% of splits |
| tree (depth 4) | 1.0 | 8 leaves | 0.60 |  |  |
| RuleFit | 1.0 | 28 terms | 0.65 |  |  |
| symbolic regression | 1.0 | 22 nodes | 0.60 |  |  |

## Per task

| task | model | size | formulas or terms | stability (splits) | stability (seeds) | faithfulness |
|---|---|---|---|---|---|---|
| occupancy | IBA readable | 5.0 literals | 4.0 | 0.83 |  | 0.90 |
| occupancy | lasso | 4.5 inputs | 4.5 | 0.60 |  | 0.52 |
| occupancy | RuleFit | 28.2 terms | 8.0 | 0.65 |  |  |
| occupancy | symbolic regression | 21.5 nodes | 8.0 | 0.60 |  |  |
| occupancy | tree (depth 4) | 8.0 leaves | 8.0 | 0.60 |  |  |

EBM (not refitted): one shape function per input plus ten pairwise interactions with the light settings; it uses every input on every split, so its input set is trivially stable, but each shape function is a curve to read rather than a statement.
