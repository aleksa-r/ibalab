# Method pilots E27-E30 (development splits)

Overview of the method pilots E27-E30 on the development splits: docs/results/METHOD_PILOTS.md (and .csv).

For every task of the first nine, the confirmed readable set-up against each change tried in E27 (more statements),
E28 (a copula as the generalized product), E29 (threshold attributes, a heavier-tailed "about") and E30 (thresholds and
grown statements together), and the comparison models tuned on the same development splits (E19). Values are means
over the search seeds where the readable set-up has a seeded search; "gain" is the improvement over the readable
set-up in % of its value (positive = better, for losses and for PR-AUC alike). Literals: per split, all statements
(all classes for per-class formulas). Stability: mean Jaccard overlap of the literal sets of the four development
splits, a cut point or typical value counted as the same literal ("x above t", "x about v").

Every variant and its readable reference were run in the same environment (the quick tasks in one, the four slow
ones on another), since library versions can move a near-tie in the formula search.

## Best change per task

| task | metric | readable | best change | value | gain | literals (readable → best) | stability (readable → best) |
|---|---|---|---|---|---|---|---|
| ett_change | rmse | 1.8565 | grow3 + cross | 1.8085 | +2.6 % | 7.0 → 10.8 | 0.70 → 0.64 |
| ett_rise | log_loss | 0.3457 | grow3 | 0.3361 | +2.8 % | 9.5 → 13.2 | 0.56 → 0.53 |
| jena_change | rmse | 2.4385 | grow3 + cross | 2.2772 | +6.6 % | 19.1 → 24.2 | 0.28 → 0.31 |
| jena_frost | log_loss | 0.1846 | grow3 | 0.1845 | +0.1 % | 18.6 → 18.8 | 0.32 → 0.32 |
| skab | pr_auc | 0.6873 | add + grow3 + cross | 0.8370 | +21.8 % | 5.5 → 13.2 | 0.58 → 0.28 |
| occupancy | log_loss | 0.0326 | thresholds, add | 0.0310 | +5.0 % | 5.0 → 6.2 | 0.83 → 0.34 |
| crop | log_loss | 0.1010 | thresholds, add | 0.0938 | +7.1 % | 130.2 → 130.2 | 0.76 → 0.64 |
| skippd | rmse | 2.8576 | empirical copula | 2.8608 | -0.1 % | 8.6 → 8.7 | 0.27 → 0.24 |
| dsads | log_loss | 0.1631 | grow3 | 0.1460 | +10.5 % | 725.2 → 845.2 | 0.36 → 0.33 |

## On the hold-out (E30, run once)

The combination chosen per task in development (E30), run once on the hold-out next to the readable set-up in the same environment, and the comparison models' E12 hold-out values (gap: + = the chosen combination better).

| task | metric | chosen in development | readable | chosen | gain | lasso | RuleFit | EBM | LightGBM | XGBoost |
|---|---|---|---|---|---|---|---|---|---|---|
| ett_change | rmse | off.grow3_cross2 | 1.4663 | 1.4466 | +1.3 % | 1.5692 (+7.8 %) | 1.4026 (-3.1 %) | 4.0341 (+64.1 %) | 1.5658 (+7.6 %) | 1.5615 (+7.4 %) |
| ett_rise | log_loss | off.grow3 | 0.3764 | 0.3764 | -0.0 % | 0.3612 (-4.2 %) | 0.4232 (+11.1 %) | 0.8445 (+55.4 %) | 0.3740 (-0.6 %) | 0.3648 (-3.2 %) |
| jena_change | rmse | off.grow3_cross2 | 2.3281 | 2.1350 | +8.3 % | 2.2000 (+3.0 %) | 1.9951 (-7.0 %) | 1.8316 (-16.6 %) | 1.6296 (-31.0 %) | 1.6102 (-32.6 %) |
| jena_frost | log_loss | off.grow3 | 0.2007 | 0.2006 | +0.0 % | 0.1956 (-2.5 %) | 0.2456 (+18.3 %) | 0.3696 (+45.7 %) | 0.1855 (-8.1 %) | 0.1852 (-8.3 %) |
| skab | pr_auc | add.grow3_cross2 | 0.3637 | 0.3614 | -0.6 % | 0.3752 (-3.7 %) | 0.6351 (-43.1 %) | 0.6130 (-41.0 %) | 0.4180 (-13.5 %) | 0.4059 (-10.9 %) |
| occupancy | log_loss | add.none | 0.0596 | 0.0553 | +7.1 % | 0.0539 (-2.7 %) | 0.0793 (+30.2 %) | 0.1291 (+57.1 %) | 0.1019 (+45.7 %) | 0.1114 (+50.3 %) |
| crop | log_loss | add.none | 0.1283 | 0.1113 | +13.3 % | 0.2444 (+54.5 %) |  | 0.1208 (+7.9 %) | 0.1485 (+25.1 %) | 0.1826 (+39.1 %) |
| skippd | rmse | off.none | 3.6366 | 3.6366 |  | 3.5599 (-2.2 %) | 3.5881 (-1.4 %) | 4.6498 (+21.8 %) | 3.5605 (-2.1 %) | 3.6530 (+0.4 %) |
| dsads | log_loss | off.grow3 | 0.3789 | 0.2843 | +25.0 % | 0.3304 (+14.0 %) |  | 0.2927 (+2.9 %) | 0.4456 (+36.2 %) | 0.5361 (+47.0 %) |

## Every change, gain over the readable set-up (%)

| task | grow3 | grow3 + cross | sparse, 10 | Gumbel copula | empirical copula | thresholds, add | thresholds, replace | Cauchy about | add + grow3 | add + grow3 + cross | replace + grow3 | replace + grow3 + cross |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ett_change | +1.7 | +2.6 | -3.9 | -0.0 | +0.0 | -0.4 | -2.5 |  | +2.1 | +2.1 | -1.0 | -1.0 |
| ett_rise | +2.8 | +2.4 | -3.1 | -0.4 | -1.6 | -4.3 | -10.3 |  | -7.0 | -6.6 | -10.2 | -10.3 |
| jena_change | +0.5 | +6.6 | -1.8 | -0.1 | -1.1 | -0.4 | -8.0 |  | +2.3 | +3.7 | -6.6 | -5.3 |
| jena_frost | +0.1 | +0.1 | -8.5 | -2.4 | -2.0 | -3.8 | -27.6 |  | -2.1 | -2.2 | -27.1 | -28.0 |
| skab | +7.8 | +8.8 | +8.5 | -1.9 | -1.0 | +9.6 | +17.0 |  | +19.6 | +21.8 | +17.6 | +20.7 |
| occupancy | -4.5 | -38.2 | -45.4 | +0.0 | -53.2 | +5.0 | +1.7 |  | +4.1 | -62.7 | -17.3 | -21.2 |
| crop | -3.5 | -3.2 | -12.1 | +1.1 | -86.6 | +7.1 | -11.4 | -5.4 | +1.8 | +2.2 | -14.2 | -14.6 |
| skippd | -0.3 | -0.3 | -27.6 | -0.4 | -0.1 | -1.3 | -18.2 |  | -1.5 | -1.6 | -17.2 | -17.4 |
| dsads | +10.5 | +2.7 | -118.1 | -7.5 | -28.1 | -5.8 | -28.3 | +1.6 | -8.9 | -6.5 | -0.4 | -3.1 |

## Against the comparison models (development values; tuned in E19, possibly in another environment)

| task | metric | readable | best change | lasso | rulefit | lightgbm | xgboost |
|---|---|---|---|---|---|---|---|
| ett_change | rmse | 1.8565 | 1.8085 | 1.9866 | 1.7826 | 1.8064 | 1.7811 |
| ett_rise | log_loss | 0.3457 | 0.3361 | 0.3456 | 0.3648 | 0.3525 | 0.3504 |
| jena_change | rmse | 2.4385 | 2.2772 | 2.3589 | 2.1352 | 1.7664 | 1.7663 |
| jena_frost | log_loss | 0.1846 | 0.1845 | 0.1867 | 0.2465 | 0.1828 | 0.1822 |
| skab | pr_auc | 0.6873 | 0.8370 | 0.5182 | 0.8735 | 0.8638 | 0.8714 |
| occupancy | log_loss | 0.0326 | 0.0310 | 0.0416 | 0.0260 | 0.0381 | 0.0318 |
| crop | log_loss | 0.1010 | 0.0938 | 0.2394 |  | 0.1313 | 0.1917 |
| skippd | rmse | 2.8576 | 2.8608 | 3.2965 | 2.9006 | 3.0943 | 3.0897 |
| dsads | log_loss | 0.1631 | 0.1460 | 0.2571 |  | 0.3422 | 0.4177 |

## All values

| task | variant | value | seeds | literals | stability | gain |
|---|---|---|---|---|---|---|
| ett_change | readable | 1.8565 | 4 | 7.0 | 0.70 | -0.0 % |
| ett_change | grow3 | 1.8245 | 1 | 11.0 | 0.64 | +1.7 % |
| ett_change | grow3 + cross | 1.8085 | 1 | 10.8 | 0.64 | +2.6 % |
| ett_change | sparse, 10 | 1.9297 | 1 | 19.0 | 0.41 | -3.9 % |
| ett_change | Gumbel copula | 1.8565 | 1 | 7.0 | 0.70 | -0.0 % |
| ett_change | empirical copula | 1.8561 | 1 | 7.0 | 0.70 | +0.0 % |
| ett_change | thresholds, add | 1.8637 | 1 | 7.5 | 0.58 | -0.4 % |
| ett_change | thresholds, replace | 1.9031 | 1 | 7.5 | 0.65 | -2.5 % |
| ett_change | add + grow3 | 1.8182 | 1 | 12.5 | 0.61 | +2.1 % |
| ett_change | add + grow3 + cross | 1.8182 | 1 | 12.5 | 0.61 | +2.1 % |
| ett_change | replace + grow3 | 1.8755 | 1 | 10.5 | 0.45 | -1.0 % |
| ett_change | replace + grow3 + cross | 1.8755 | 1 | 10.5 | 0.45 | -1.0 % |
| ett_rise | readable | 0.3457 | 4 | 9.5 | 0.56 | -0.0 % |
| ett_rise | grow3 | 0.3361 | 1 | 13.2 | 0.53 | +2.8 % |
| ett_rise | grow3 + cross | 0.3374 | 1 | 13.8 | 0.51 | +2.4 % |
| ett_rise | sparse, 10 | 0.3563 | 1 | 24.2 | 0.31 | -3.1 % |
| ett_rise | Gumbel copula | 0.3471 | 1 | 9.5 | 0.56 | -0.4 % |
| ett_rise | empirical copula | 0.3511 | 1 | 9.0 | 0.50 | -1.6 % |
| ett_rise | thresholds, add | 0.3605 | 1 | 13.5 | 0.73 | -4.3 % |
| ett_rise | thresholds, replace | 0.3812 | 1 | 13.0 | 0.65 | -10.3 % |
| ett_rise | add + grow3 | 0.3700 | 1 | 17.8 | 0.58 | -7.0 % |
| ett_rise | add + grow3 + cross | 0.3685 | 1 | 17.2 | 0.55 | -6.6 % |
| ett_rise | replace + grow3 | 0.3811 | 1 | 16.8 | 0.58 | -10.2 % |
| ett_rise | replace + grow3 + cross | 0.3812 | 1 | 17.2 | 0.58 | -10.3 % |
| jena_change | readable | 2.4385 | 12 | 19.1 | 0.28 | -0.0 % |
| jena_change | grow3 | 2.4266 | 3 | 20.0 | 0.29 | +0.5 % |
| jena_change | grow3 + cross | 2.2772 | 3 | 24.2 | 0.31 | +6.6 % |
| jena_change | sparse, 10 | 2.4829 | 1 | 19.2 | 0.35 | -1.8 % |
| jena_change | Gumbel copula | 2.4409 | 3 | 18.8 | 0.34 | -0.1 % |
| jena_change | empirical copula | 2.4658 | 3 | 18.3 | 0.39 | -1.1 % |
| jena_change | thresholds, add | 2.4481 | 3 | 30.6 | 0.22 | -0.4 % |
| jena_change | thresholds, replace | 2.6347 | 3 | 18.3 | 0.31 | -8.0 % |
| jena_change | add + grow3 | 2.3819 | 3 | 35.6 | 0.23 | +2.3 % |
| jena_change | add + grow3 + cross | 2.3473 | 3 | 35.3 | 0.24 | +3.7 % |
| jena_change | replace + grow3 | 2.5990 | 3 | 21.4 | 0.36 | -6.6 % |
| jena_change | replace + grow3 + cross | 2.5673 | 3 | 22.8 | 0.34 | -5.3 % |
| jena_frost | readable | 0.1846 | 12 | 18.6 | 0.32 | -0.0 % |
| jena_frost | grow3 | 0.1845 | 3 | 18.8 | 0.32 | +0.1 % |
| jena_frost | grow3 + cross | 0.1845 | 3 | 18.8 | 0.32 | +0.1 % |
| jena_frost | sparse, 10 | 0.2002 | 1 | 18.8 | 0.52 | -8.5 % |
| jena_frost | Gumbel copula | 0.1889 | 3 | 15.4 | 0.32 | -2.4 % |
| jena_frost | empirical copula | 0.1882 | 3 | 16.6 | 0.34 | -2.0 % |
| jena_frost | thresholds, add | 0.1917 | 3 | 26.8 | 0.20 | -3.8 % |
| jena_frost | thresholds, replace | 0.2356 | 3 | 17.8 | 0.22 | -27.6 % |
| jena_frost | add + grow3 | 0.1884 | 3 | 28.6 | 0.22 | -2.1 % |
| jena_frost | add + grow3 + cross | 0.1887 | 3 | 28.5 | 0.21 | -2.2 % |
| jena_frost | replace + grow3 | 0.2347 | 3 | 18.3 | 0.23 | -27.1 % |
| jena_frost | replace + grow3 + cross | 0.2362 | 3 | 18.7 | 0.24 | -28.0 % |
| skab | readable | 0.6873 | 4 | 5.5 | 0.58 | +0.0 % |
| skab | grow3 | 0.7407 | 1 | 8.2 | 0.45 | +7.8 % |
| skab | grow3 + cross | 0.7480 | 1 | 9.0 | 0.57 | +8.8 % |
| skab | sparse, 10 | 0.7454 | 1 | 17.8 | 0.83 | +8.5 % |
| skab | Gumbel copula | 0.6741 | 1 | 5.5 | 0.58 | -1.9 % |
| skab | empirical copula | 0.6805 | 1 | 5.8 | 0.54 | -1.0 % |
| skab | thresholds, add | 0.7534 | 1 | 8.0 | 0.32 | +9.6 % |
| skab | thresholds, replace | 0.8043 | 1 | 5.5 | 0.51 | +17.0 % |
| skab | add + grow3 | 0.8221 | 1 | 12.0 | 0.26 | +19.6 % |
| skab | add + grow3 + cross | 0.8370 | 1 | 13.2 | 0.28 | +21.8 % |
| skab | replace + grow3 | 0.8079 | 1 | 7.8 | 0.46 | +17.6 % |
| skab | replace + grow3 + cross | 0.8294 | 1 | 9.5 | 0.42 | +20.7 % |
| occupancy | readable | 0.0326 | 4 | 5.0 | 0.83 | -0.0 % |
| occupancy | grow3 | 0.0341 | 1 | 10.2 | 0.55 | -4.5 % |
| occupancy | grow3 + cross | 0.0451 | 1 | 9.8 | 0.62 | -38.2 % |
| occupancy | sparse, 10 | 0.0474 | 1 | 24.2 | 0.64 | -45.4 % |
| occupancy | Gumbel copula | 0.0326 | 1 | 5.0 | 0.83 | +0.0 % |
| occupancy | empirical copula | 0.0500 | 1 | 6.5 | 0.75 | -53.2 % |
| occupancy | thresholds, add | 0.0310 | 1 | 6.2 | 0.34 | +5.0 % |
| occupancy | thresholds, replace | 0.0321 | 1 | 5.5 | 0.74 | +1.7 % |
| occupancy | add + grow3 | 0.0313 | 1 | 10.5 | 0.36 | +4.1 % |
| occupancy | add + grow3 + cross | 0.0531 | 1 | 11.5 | 0.44 | -62.7 % |
| occupancy | replace + grow3 | 0.0383 | 1 | 9.8 | 0.56 | -17.3 % |
| occupancy | replace + grow3 + cross | 0.0395 | 1 | 9.5 | 0.60 | -21.2 % |
| crop | readable | 0.1010 | 4 | 130.2 | 0.76 | -0.0 % |
| crop | grow3 | 0.1045 | 1 | 289.8 | 0.66 | -3.5 % |
| crop | grow3 + cross | 0.1043 | 1 | 280.8 | 0.65 | -3.2 % |
| crop | sparse, 10 | 0.1132 | 1 | 457.2 | 0.69 | -12.1 % |
| crop | Gumbel copula | 0.0999 | 1 | 130.5 | 0.77 | +1.1 % |
| crop | empirical copula | 0.1885 | 1 | 175.0 | 0.77 | -86.6 % |
| crop | thresholds, add | 0.0938 | 1 | 130.2 | 0.64 | +7.1 % |
| crop | thresholds, replace | 0.1125 | 1 | 122.0 | 0.89 | -11.4 % |
| crop | Cauchy about | 0.1065 | 1 | 144.8 | 0.80 | -5.4 % |
| crop | add + grow3 | 0.0992 | 1 | 301.8 | 0.57 | +1.8 % |
| crop | add + grow3 + cross | 0.0988 | 1 | 297.8 | 0.56 | +2.2 % |
| crop | replace + grow3 | 0.1153 | 1 | 219.8 | 0.75 | -14.2 % |
| crop | replace + grow3 + cross | 0.1158 | 1 | 230.5 | 0.75 | -14.6 % |
| skippd | readable | 2.8576 | 12 | 8.6 | 0.27 | -0.0 % |
| skippd | grow3 | 2.8652 | 3 | 8.9 | 0.25 | -0.3 % |
| skippd | grow3 + cross | 2.8675 | 3 | 9.8 | 0.25 | -0.3 % |
| skippd | sparse, 10 | 3.6464 | 1 | 17.8 | 0.30 | -27.6 % |
| skippd | Gumbel copula | 2.8696 | 3 | 8.8 | 0.23 | -0.4 % |
| skippd | empirical copula | 2.8608 | 3 | 8.7 | 0.24 | -0.1 % |
| skippd | thresholds, add | 2.8959 | 3 | 9.1 | 0.18 | -1.3 % |
| skippd | thresholds, replace | 3.3784 | 3 | 9.7 | 0.20 | -18.2 % |
| skippd | add + grow3 | 2.8994 | 3 | 11.8 | 0.19 | -1.5 % |
| skippd | add + grow3 + cross | 2.9022 | 3 | 11.8 | 0.18 | -1.6 % |
| skippd | replace + grow3 | 3.3487 | 3 | 12.2 | 0.23 | -17.2 % |
| skippd | replace + grow3 + cross | 3.3560 | 3 | 12.4 | 0.24 | -17.4 % |
| dsads | readable | 0.1631 | 4 | 725.2 | 0.36 | -0.0 % |
| dsads | grow3 | 0.1460 | 1 | 845.2 | 0.33 | +10.5 % |
| dsads | grow3 + cross | 0.1587 | 1 | 841.5 | 0.33 | +2.7 % |
| dsads | sparse, 10 | 0.3557 | 1 | 284.0 | 0.21 | -118.1 % |
| dsads | Gumbel copula | 0.1754 | 1 | 724.8 | 0.35 | -7.5 % |
| dsads | empirical copula | 0.2089 | 1 | 973.0 | 0.37 | -28.1 % |
| dsads | thresholds, add | 0.1726 | 1 | 795.2 | 0.29 | -5.8 % |
| dsads | thresholds, replace | 0.2093 | 1 | 722.2 | 0.38 | -28.3 % |
| dsads | Cauchy about | 0.1605 | 1 | 828.2 | 0.38 | +1.6 % |
| dsads | add + grow3 | 0.1777 | 1 | 913.8 | 0.28 | -8.9 % |
| dsads | add + grow3 + cross | 0.1736 | 1 | 902.8 | 0.28 | -6.5 % |
| dsads | replace + grow3 | 0.1637 | 1 | 834.0 | 0.37 | -0.4 % |
| dsads | replace + grow3 + cross | 0.1682 | 1 | 832.2 | 0.37 | -3.1 % |
