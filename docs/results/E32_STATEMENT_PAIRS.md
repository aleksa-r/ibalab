# E32: grown statements that combine two of the formula's own statements (development)

**Question.** Logical aggregation allows a Boolean polynomial over the group statements, not only a weighted sum. E32
adds two kinds of candidates to E31's growth: "A AND B" (all literals of two statements of different groups) and
"A AND NOT B", where NOT B negates B's whole conjunction (`iba.statement_pairs: true`). B enters as one attribute,
"[its statement]", and counts with all its literals in the literal penalty. Growth as in E31: every inner fold and the
penalised mean must improve; at most one statement per group; literal pairs across groups.

**Set-up.** The first nine tasks, development splits, E12's confirmed readable set-ups (spec
`experiments/E32_statement_pairs.yaml`); records of the same environment (container: crop, ETT, occupancy, SKAB;
Mac: DSADS, Jena, SKIPP'D), seeds averaged.

**Gain against the readable set-up, % of the primary metric (positive = better):**

| task | E31 growth | + statement pairs | difference (points) |
|---|---|---|---|
| crop | −2.4 | −1.0 | +1.4 |
| DSADS | +2.7 | +3.9 | +1.2 |
| ETT change | +1.8 | +1.8 | 0 (none kept) |
| ETT rise | +3.1 | +3.1 | 0 (none kept) |
| Jena change | +7.2 | +8.2 | +1.0 |
| Jena frost | +0.1 | +0.3 | +0.2 |
| occupancy | +10.2 | −29.2 | −39.4 |
| SKAB | +6.3 | +6.3 | 0 (none kept) |
| SKIPP'D | −0.7 | −0.3 | +0.4 |
| **median / better / worse / worst** | +2.7 / 7 / 2 / −2.4 | +1.8 / 6 / 3 / −29.2 | |

**Reading.** Where a pair statement was kept it helped by 0.2 to 1.4 points on five tasks (most on Jena change, where
"A AND NOT B" statements were kept in every split), but on occupancy the pairs passed every inner fold and still cost
39 points on the test folds, the failure E31 had removed. Statement pairs stay an option and are **not** part of the
frozen recipe; E31's growth stays the default.

Per-task gains: `docs/results/E32_gains.csv`.
