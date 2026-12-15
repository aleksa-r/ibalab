# E31: a stopping rule for grown statements (development)

**Question.** E27 grew the confirmed readable formula by up to three statements, each kept if it lowered the mean
inner-fold score by 0.5 %. With cross-group pairs that rule let occupancy lose 38 % in log loss. E31 keeps a grown
statement only if it lowers the loss on **every** inner fold and the mean inner-fold score, literal penalty included,
still goes down; at most one statement per group (`iba.add_statements: -1`, `iba.add_rule: folds`).

**Set-up.** The first nine tasks, development splits, E12's confirmed readable set-ups (spec
`experiments/E31_stopping_rule.yaml`). Readable and E27 records are from the same environment as each E31 run
(container: crop, ETT change, ETT rise, occupancy, SKAB; Mac: DSADS, Jena change, Jena frost, SKIPP'D; seeds averaged
where the set-up has three).

**Gain against the readable set-up, % of the primary metric** (log loss, RMSE or PR-AUC; positive = better):

| task | grow3 (E27) | grow3_cross2 (E27) | folds_g | folds_g_cross2 |
|---|---|---|---|---|
| crop | −3.5 | −3.2 | −2.5 | −2.4 |
| DSADS | +10.5 | +2.7 | +2.2 | +2.7 |
| ETT change | +1.7 | +2.6 | +1.7 | +1.8 |
| ETT rise | +2.8 | +2.4 | +3.6 | +3.1 |
| Jena change | +0.5 | +6.6 | +0.5 | +7.2 |
| Jena frost | +0.1 | +0.1 | +0.1 | +0.1 |
| occupancy | −4.5 | −38.2 | −11.4 | +10.2 |
| SKAB | +7.8 | +8.8 | +0.9 | +6.3 |
| SKIPP'D | −0.3 | −0.3 | −0.3 | −0.7 |
| **median** | +0.5 | +2.4 | +0.5 | **+2.7** |
| better / worse | 6 / 3 | 6 / 3 | 6 / 3 | **7 / 2** |
| worst | −4.5 | −38.2 | −11.4 | **−2.4** |

**Reading.** With cross-group pairs the stopping rule keeps the gains (Jena change +7.2 %, SKAB +6.3 %) and removes the
collapse on occupancy (−38.2 % → +10.2 %): the best median, the most tasks improved and the smallest worst case of the
four. Within groups only, it is no better than the fixed gate (occupancy −11.4 %). DSADS gains most from E27's grow3
(+10.5 %), which the stricter rule gives up (+2.7 %). `folds_g_cross2` replaces grow3 / grow3_cross2 as the growth
candidate for the frozen recipe; the hold-out is not opened here.

Per-task gains: `docs/results/E31_gains.csv`.
