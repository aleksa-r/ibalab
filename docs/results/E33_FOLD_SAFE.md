# E33: cut points of "x above t" chosen inside each inner fold (development)

**Question.** "x above t" takes its cut point t from all training rows, so the inner folds that score formulas (the
search's fitness and the growth's fold rule) have seen the labels that chose t. With `iba.fold_safe: true` each inner
fold cuts again on its own training part; the final formula still uses the cut chosen on all training rows.

**Set-up.** The first nine tasks, development splits, E12's confirmed readable set-ups with thresholds added
(`iba.thresholds: add`), without and with E31's growth (spec `experiments/E33_fold_safe.yaml`). Only Jena change, Jena
frost and SKIPP'D run a formula search; on the other six the readable formula is the correlation start, so fold-safe
cuts act only through growth.

**Gain against the readable set-up, % of the primary metric (positive = better):**

| task | thresholds | + fold-safe | thresholds + growth | + fold-safe |
|---|---|---|---|---|
| crop | +7.1 | +7.1 | +1.7 | +2.0 |
| DSADS | −5.8 | −5.8 | −7.5 | −1.6 |
| ETT change | −0.4 | −0.4 | +1.3 | +1.2 |
| ETT rise | −4.3 | −4.3 | −7.2 | −7.1 |
| Jena change | −0.4 | −0.3 | +5.1 | +4.5 |
| Jena frost | −3.8 | −5.5 | −3.3 | −4.7 |
| occupancy | +5.0 | +5.0 | +2.5 | −5.6 |
| SKAB | +9.6 | +9.6 | +19.2 | +15.7 |
| SKIPP'D | −1.3 | −2.0 | −1.5 | −1.6 |
| **median / better / worse** | −0.4 / 3 / 6 | −0.4 / 3 / 6 | +1.3 / 5 / 4 | −1.6 / 4 / 5 |

**Reading.** Honest inner folds did not help. In the search (Jena, SKIPP'D) fold-safe cuts were equal or worse
(Jena frost −1.7 points, SKIPP'D −0.7); with growth they helped DSADS (+5.9 points) but cost occupancy (−8.1) and SKAB
(−3.5). The leak is real but did not inflate choices in a way that hurt the test folds; recomputing the cut per fold
adds noise instead. `iba.fold_safe` stays an option, off by default, and is not part of the frozen recipe.

Side result: thresholds with E31's growth give SKAB +19.2 %, its best development result so far, and Jena change
+5.1 %, but cost DSADS 7.5 % and ETT rise 7.2 %; whether thresholds are used stays a per-dataset choice in the grid.

Per-task gains: `docs/results/E33_gains.csv`.
