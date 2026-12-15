# E34: fixes before the expansion

**The three fixes change nothing on seven of the nine development tasks and move the other two by less than a point:
the median gain over the readable model stays at +2.7 %.** They are kept on in the recipe for the expansion: the
search scores formulas through the model's link, no group repeats a statement, and the grouping breaks near-ties
the same way with any library version. Development splits only; spec `experiments/E34_fixes.yaml`.

## What was compared

| Study | Settings |
| --- | --- |
| readable | each task's tuned readable model (E12) |
| folds_g_cross2 | readable + E31's growth (one statement per group, the folds stopping rule, pairs across groups) |
| fixes | folds_g_cross2 + `iba.search_link`, `iba.unique_statements`, `iba.stable_ties` |

The baselines are reused from E31 on the same machine (matched by configuration fingerprint): crop, ETT change,
ETT rise, occupancy and SKAB in the cloud; DSADS, Jena change, Jena frost and SKIPP'D on the Mac. Gains are the
relative change of the primary metric against readable (RMSE, log loss; PR-AUC with the sign flipped), averaged
over the three seeds where a task has them.

## Results

| Task | Machine | Metric | Growth | Growth + fixes | Difference (points) |
| --- | --- | --- | ---: | ---: | ---: |
| crop | cloud | log loss | −2.4 % | −2.4 % | 0.0 |
| DSADS | Mac | log loss | +2.7 % | +2.7 % | 0.0 |
| ETT change | cloud | RMSE | +1.8 % | +1.8 % | 0.0 |
| ETT rise | cloud | log loss | +3.1 % | +3.1 % | 0.0 |
| Jena change | Mac | RMSE | +7.2 % | +7.2 % | 0.0 |
| Jena frost | Mac | log loss | +0.1 % | +0.4 % | +0.3 |
| occupancy | cloud | log loss | +10.2 % | +10.2 % | 0.0 |
| SKAB | cloud | PR-AUC | +6.3 % | +6.3 % | 0.0 |
| SKIPP'D | Mac | RMSE | −0.7 % | −1.2 % | −0.5 |
| **Median** | | | **+2.7 %** | **+2.7 %** | |

Per-task values: `E34_gains.csv`.

- **Link-consistent search** only acts where the model on top uses the log link and a search runs. Crop and DSADS use
  the log link but no search, so nothing changes there.
- **No repeated statements** is what moves Jena frost (+0.3 points), where the search had put the same conjunction in
  both slots of a group, and SKIPP'D (−0.5 points). Both use the identity link, so the link fix plays no part.
- **Stable ties in the grouping:** ETT rise was run on both machines. The groups now agree in all four splits, so the
  scikit-learn near-tie behind the 0.341 vs 0.346 difference is fixed. The two machines still pick slightly
  different statements in two of the four splits (the correlation start and the grown statements), so the log loss
  differs: 0.3389 on the Mac, 0.3349 in the cloud. **Comparisons stay within one machine**, as before, and the whole
  expansion runs on the Mac.

## Decision

All three fixes go into the recipe that the expansion's development pool tunes from. They cost nothing on average,
remove duplicate statements from the formulas, and make the grouping reproducible.
