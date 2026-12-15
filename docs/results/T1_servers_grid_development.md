# T1_servers_grid (development)

Study 2, L3 on servers: a small grid of IBA set-ups (rank or min-max attributes x two or sqrt(n) literals x the fixed or automatically chosen transformations) on each target's development splits; the best set-up per target is confirmed as L3_tuned.

## smd_machine-1-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0979 |  | 1 | 12.8 | 9 |
| minmax.L2.fixed | 0.1609 |  | 1 | 13.0 | 3 |
| minmax.sqrt.auto | 0.0756 |  | 1 | 13.0 | 9 |
| minmax.sqrt.fixed | 0.1613 |  | 1 | 14.0 | 3 |
| rank.L2.auto | 0.0687 |  | 1 | 13.8 | 12 |
| rank.L2.fixed | 0.0880 |  | 1 | 13.5 | 4 |
| rank.sqrt.auto | 0.0738 |  | 1 | 14.5 | 13 |
| rank.sqrt.fixed | 0.0759 |  | 1 | 14.8 | 4 |

## smd_machine-1-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.4685 |  | 1 | 15.5 | 8 |
| minmax.L2.fixed | 0.4795 |  | 1 | 16.2 | 1 |
| minmax.sqrt.auto | 0.4215 |  | 1 | 14.8 | 8 |
| minmax.sqrt.fixed | 0.4305 |  | 1 | 15.0 | 1 |
| rank.L2.auto | 0.3643 |  | 1 | 14.5 | 11 |
| rank.L2.fixed | 0.3476 |  | 1 | 13.0 | 2 |
| rank.sqrt.auto | 0.3578 |  | 1 | 14.5 | 12 |
| rank.sqrt.fixed | 0.3503 |  | 1 | 13.5 | 2 |

## smd_machine-1-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.2351 |  | 1 | 16.8 | 8 |
| minmax.L2.fixed | 0.2769 |  | 1 | 17.2 | 1 |
| minmax.sqrt.auto | 0.2239 |  | 1 | 15.2 | 8 |
| minmax.sqrt.fixed | 0.2684 |  | 1 | 16.2 | 1 |
| rank.L2.auto | 0.2033 |  | 1 | 15.0 | 11 |
| rank.L2.fixed | 0.1768 |  | 1 | 15.0 | 2 |
| rank.sqrt.auto | 0.1664 |  | 1 | 14.5 | 11 |
| rank.sqrt.fixed | 0.1597 |  | 1 | 14.8 | 2 |

## smd_machine-1-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1209 |  | 1 | 6.0 | 4 |
| minmax.L2.fixed | 0.0253 |  | 1 | 6.8 | 1 |
| minmax.sqrt.auto | 0.1209 |  | 1 | 6.0 | 5 |
| minmax.sqrt.fixed | 0.0254 |  | 1 | 7.0 | 1 |
| rank.L2.auto | 0.0430 |  | 1 | 5.2 | 7 |
| rank.L2.fixed | 0.0136 |  | 1 | 6.5 | 2 |
| rank.sqrt.auto | 0.0430 |  | 1 | 5.2 | 7 |
| rank.sqrt.fixed | 0.0136 |  | 1 | 6.5 | 2 |

## smd_machine-1-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1409 |  | 1 | 17.0 | 8 |
| minmax.L2.fixed | 0.2327 |  | 1 | 17.0 | 1 |
| minmax.sqrt.auto | 0.1590 |  | 1 | 18.0 | 10 |
| minmax.sqrt.fixed | 0.1962 |  | 1 | 18.5 | 1 |
| rank.L2.auto | 0.0903 |  | 1 | 16.8 | 12 |
| rank.L2.fixed | 0.0695 |  | 1 | 16.8 | 2 |
| rank.sqrt.auto | 0.0918 |  | 1 | 17.8 | 13 |
| rank.sqrt.fixed | 0.0733 |  | 1 | 17.8 | 2 |

## smd_machine-1-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1930 |  | 1 | 19.2 | 8 |
| minmax.L2.fixed | 0.1807 |  | 1 | 20.2 | 1 |
| minmax.sqrt.auto | 0.1765 |  | 1 | 18.2 | 8 |
| minmax.sqrt.fixed | 0.3711 |  | 1 | 19.0 | 1 |
| rank.L2.auto | 0.0925 |  | 1 | 20.2 | 11 |
| rank.L2.fixed | 0.1004 |  | 1 | 20.0 | 2 |
| rank.sqrt.auto | 0.0961 |  | 1 | 19.2 | 12 |
| rank.sqrt.fixed | 0.1023 |  | 1 | 19.5 | 2 |

## smd_machine-1-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.3273 |  | 1 | 13.8 | 7 |
| minmax.L2.fixed | 0.2091 |  | 1 | 13.2 | 1 |
| minmax.sqrt.auto | 0.1094 |  | 1 | 13.5 | 8 |
| minmax.sqrt.fixed | 0.3367 |  | 1 | 13.2 | 1 |
| rank.L2.auto | 0.1473 |  | 1 | 12.5 | 10 |
| rank.L2.fixed | 0.1681 |  | 1 | 11.5 | 2 |
| rank.sqrt.auto | 0.0799 |  | 1 | 12.8 | 11 |
| rank.sqrt.fixed | 0.0876 |  | 1 | 11.0 | 2 |

## smd_machine-2-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0496 |  | 1 | 14.2 | 6 |
| minmax.L2.fixed | 0.0563 |  | 1 | 14.2 | 1 |
| minmax.sqrt.auto | 0.0481 |  | 1 | 13.8 | 7 |
| minmax.sqrt.fixed | 0.0594 |  | 1 | 13.8 | 1 |
| rank.L2.auto | 0.0614 |  | 1 | 11.8 | 10 |
| rank.L2.fixed | 0.0679 |  | 1 | 12.2 | 2 |
| rank.sqrt.auto | 0.0634 |  | 1 | 11.8 | 10 |
| rank.sqrt.fixed | 0.0642 |  | 1 | 12.2 | 2 |

## smd_machine-2-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.7372 |  | 1 | 7.0 | 4 |
| minmax.L2.fixed | 0.7304 |  | 1 | 6.8 | 1 |
| minmax.sqrt.auto | 0.7260 |  | 1 | 6.5 | 4 |
| minmax.sqrt.fixed | 0.7248 |  | 1 | 6.5 | 1 |
| rank.L2.auto | 0.7267 |  | 1 | 6.2 | 7 |
| rank.L2.fixed | 0.7378 |  | 1 | 7.0 | 2 |
| rank.sqrt.auto | 0.7267 |  | 1 | 6.2 | 7 |
| rank.sqrt.fixed | 0.7409 |  | 1 | 6.8 | 2 |

## smd_machine-2-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.3021 |  | 1 | 15.2 | 7 |
| minmax.L2.fixed | 0.3205 |  | 1 | 14.5 | 1 |
| minmax.sqrt.auto | 0.3028 |  | 1 | 15.5 | 7 |
| minmax.sqrt.fixed | 0.3198 |  | 1 | 14.5 | 1 |
| rank.L2.auto | 0.2196 |  | 1 | 15.0 | 10 |
| rank.L2.fixed | 0.2488 |  | 1 | 13.5 | 2 |
| rank.sqrt.auto | 0.2234 |  | 1 | 15.0 | 10 |
| rank.sqrt.fixed | 0.2480 |  | 1 | 13.2 | 2 |

## smd_machine-2-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.5294 |  | 1 | 13.2 | 7 |
| minmax.L2.fixed | 0.5806 |  | 1 | 12.5 | 1 |
| minmax.sqrt.auto | 0.6060 |  | 1 | 13.8 | 8 |
| minmax.sqrt.fixed | 0.5834 |  | 1 | 12.5 | 1 |
| rank.L2.auto | 0.5548 |  | 1 | 12.0 | 10 |
| rank.L2.fixed | 0.5185 |  | 1 | 12.2 | 2 |
| rank.sqrt.auto | 0.5592 |  | 1 | 12.0 | 10 |
| rank.sqrt.fixed | 0.5270 |  | 1 | 12.0 | 2 |

## smd_machine-2-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.4237 |  | 1 | 18.5 | 7 |
| minmax.L2.fixed | 0.3732 |  | 1 | 18.5 | 1 |
| minmax.sqrt.auto | 0.5769 |  | 1 | 16.8 | 7 |
| minmax.sqrt.fixed | 0.4211 |  | 1 | 16.5 | 1 |
| rank.L2.auto | 0.4556 |  | 1 | 18.5 | 11 |
| rank.L2.fixed | 0.3475 |  | 1 | 19.0 | 2 |
| rank.sqrt.auto | 0.4891 |  | 1 | 17.2 | 10 |
| rank.sqrt.fixed | 0.4605 |  | 1 | 17.0 | 2 |

## smd_machine-2-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0381 |  | 1 | 18.0 | 9 |
| minmax.L2.fixed | 0.1034 |  | 1 | 16.5 | 1 |
| minmax.sqrt.auto | 0.0438 |  | 1 | 15.8 | 10 |
| minmax.sqrt.fixed | 0.0697 |  | 1 | 15.5 | 2 |
| rank.L2.auto | 0.0588 |  | 1 | 14.0 | 13 |
| rank.L2.fixed | 0.0842 |  | 1 | 13.5 | 2 |
| rank.sqrt.auto | 0.0504 |  | 1 | 14.2 | 14 |
| rank.sqrt.fixed | 0.0673 |  | 1 | 14.0 | 2 |

## smd_machine-2-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1693 |  | 1 | 20.0 | 8 |
| minmax.L2.fixed | 0.1334 |  | 1 | 19.5 | 1 |
| minmax.sqrt.auto | 0.0483 |  | 1 | 17.5 | 8 |
| minmax.sqrt.fixed | 0.1463 |  | 1 | 17.2 | 1 |
| rank.L2.auto | 0.0259 |  | 1 | 19.8 | 11 |
| rank.L2.fixed | 0.0376 |  | 1 | 19.5 | 2 |
| rank.sqrt.auto | 0.0304 |  | 1 | 18.8 | 12 |
| rank.sqrt.fixed | 0.0352 |  | 1 | 18.5 | 2 |

## smd_machine-2-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0114 |  | 1 | 0.0 | 2 |
| minmax.L2.fixed | 0.0114 |  | 1 | 0.0 | 1 |
| minmax.sqrt.auto | 0.0114 |  | 1 | 0.0 | 2 |
| minmax.sqrt.fixed | 0.0114 |  | 1 | 0.0 | 1 |
| rank.L2.auto | 0.0114 |  | 1 | 0.0 | 5 |
| rank.L2.fixed | 0.0114 |  | 1 | 0.0 | 1 |
| rank.sqrt.auto | 0.0114 |  | 1 | 0.0 | 5 |
| rank.sqrt.fixed | 0.0114 |  | 1 | 0.0 | 1 |

## smd_machine-2-9 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.6102 |  | 1 | 7.2 | 5 |
| minmax.L2.fixed | 0.6522 |  | 1 | 7.2 | 1 |
| minmax.sqrt.auto | 0.6089 |  | 1 | 7.5 | 6 |
| minmax.sqrt.fixed | 0.6661 |  | 1 | 6.8 | 1 |
| rank.L2.auto | 0.6386 |  | 1 | 7.5 | 8 |
| rank.L2.fixed | 0.6934 |  | 1 | 6.8 | 2 |
| rank.sqrt.auto | 0.6012 |  | 1 | 7.8 | 9 |
| rank.sqrt.fixed | 0.6973 |  | 1 | 6.8 | 2 |

## smd_machine-3-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0235 |  | 1 | 18.0 | 9 |
| minmax.L2.fixed | 0.2473 |  | 1 | 18.5 | 1 |
| minmax.sqrt.auto | 0.0337 |  | 1 | 17.5 | 10 |
| minmax.sqrt.fixed | 0.2603 |  | 1 | 18.8 | 2 |
| rank.L2.auto | 0.0146 |  | 1 | 17.8 | 13 |
| rank.L2.fixed | 0.0104 |  | 1 | 17.8 | 2 |
| rank.sqrt.auto | 0.0062 |  | 1 | 16.5 | 14 |
| rank.sqrt.fixed | 0.0148 |  | 1 | 17.5 | 2 |

## smd_machine-3-10 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0691 |  | 1 | 14.8 | 7 |
| minmax.L2.fixed | 0.0860 |  | 1 | 14.2 | 1 |
| minmax.sqrt.auto | 0.0759 |  | 1 | 16.0 | 8 |
| minmax.sqrt.fixed | 0.0608 |  | 1 | 14.8 | 1 |
| rank.L2.auto | 0.0370 |  | 1 | 13.5 | 9 |
| rank.L2.fixed | 0.0663 |  | 1 | 12.8 | 2 |
| rank.sqrt.auto | 0.0526 |  | 1 | 13.8 | 10 |
| rank.sqrt.fixed | 0.0272 |  | 1 | 13.8 | 2 |

## smd_machine-3-11 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0039 |  | 1 | 0.0 | 2 |
| minmax.L2.fixed | 0.0039 |  | 1 | 0.0 | 1 |
| minmax.sqrt.auto | 0.0039 |  | 1 | 0.0 | 2 |
| minmax.sqrt.fixed | 0.0039 |  | 1 | 0.0 | 1 |
| rank.L2.auto | 0.0039 |  | 1 | 0.0 | 5 |
| rank.L2.fixed | 0.0039 |  | 1 | 0.0 | 1 |
| rank.sqrt.auto | 0.0039 |  | 1 | 0.0 | 5 |
| rank.sqrt.fixed | 0.0039 |  | 1 | 0.0 | 1 |

## smd_machine-3-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0379 |  | 1 | 14.5 | 7 |
| minmax.L2.fixed | 0.0187 |  | 1 | 14.5 | 1 |
| minmax.sqrt.auto | 0.0352 |  | 1 | 15.5 | 8 |
| minmax.sqrt.fixed | 0.0202 |  | 1 | 15.5 | 1 |
| rank.L2.auto | 0.0135 |  | 1 | 14.0 | 10 |
| rank.L2.fixed | 0.0112 |  | 1 | 13.0 | 2 |
| rank.sqrt.auto | 0.0106 |  | 1 | 14.5 | 11 |
| rank.sqrt.fixed | 0.0103 |  | 1 | 13.8 | 2 |

## smd_machine-3-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.2580 |  | 1 | 21.2 | 9 |
| minmax.L2.fixed | 0.1119 |  | 1 | 19.8 | 1 |
| minmax.sqrt.auto | 0.1113 |  | 1 | 20.0 | 10 |
| minmax.sqrt.fixed | 0.2816 |  | 1 | 19.8 | 2 |
| rank.L2.auto | 0.0958 |  | 1 | 19.5 | 13 |
| rank.L2.fixed | 0.1389 |  | 1 | 17.8 | 2 |
| rank.sqrt.auto | 0.0805 |  | 1 | 18.5 | 15 |
| rank.sqrt.fixed | 0.1102 |  | 1 | 19.0 | 2 |

## smd_machine-3-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.2738 |  | 1 | 18.2 | 7 |
| minmax.L2.fixed | 0.4575 |  | 1 | 19.2 | 1 |
| minmax.sqrt.auto | 0.2955 |  | 1 | 17.2 | 8 |
| minmax.sqrt.fixed | 0.4771 |  | 1 | 18.5 | 1 |
| rank.L2.auto | 0.0095 |  | 1 | 16.2 | 10 |
| rank.L2.fixed | 0.0203 |  | 1 | 17.0 | 2 |
| rank.sqrt.auto | 0.0093 |  | 1 | 16.5 | 11 |
| rank.sqrt.fixed | 0.0202 |  | 1 | 16.2 | 2 |

## smd_machine-3-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.1392 |  | 1 | 14.8 | 7 |
| minmax.L2.fixed | 0.0979 |  | 1 | 13.8 | 1 |
| minmax.sqrt.auto | 0.1395 |  | 1 | 14.2 | 7 |
| minmax.sqrt.fixed | 0.0993 |  | 1 | 13.5 | 1 |
| rank.L2.auto | 0.0150 |  | 1 | 14.0 | 10 |
| rank.L2.fixed | 0.0153 |  | 1 | 13.5 | 2 |
| rank.sqrt.auto | 0.0162 |  | 1 | 13.8 | 10 |
| rank.sqrt.fixed | 0.0158 |  | 1 | 13.0 | 2 |

## smd_machine-3-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.5497 |  | 1 | 20.0 | 10 |
| minmax.L2.fixed | 0.6889 |  | 1 | 19.5 | 1 |
| minmax.sqrt.auto | 0.5248 |  | 1 | 18.8 | 10 |
| minmax.sqrt.fixed | 0.6897 |  | 1 | 18.2 | 1 |
| rank.L2.auto | 0.5589 |  | 1 | 20.8 | 14 |
| rank.L2.fixed | 0.5408 |  | 1 | 17.2 | 2 |
| rank.sqrt.auto | 0.5802 |  | 1 | 17.5 | 14 |
| rank.sqrt.fixed | 0.5952 |  | 1 | 17.0 | 2 |

## smd_machine-3-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0221 |  | 1 | 12.2 | 6 |
| minmax.L2.fixed | 0.0505 |  | 1 | 15.5 | 1 |
| minmax.sqrt.auto | 0.0274 |  | 1 | 13.8 | 8 |
| minmax.sqrt.fixed | 0.0537 |  | 1 | 14.2 | 1 |
| rank.L2.auto | 0.0548 |  | 1 | 13.2 | 10 |
| rank.L2.fixed | 0.0235 |  | 1 | 15.8 | 2 |
| rank.sqrt.auto | 0.0356 |  | 1 | 14.5 | 10 |
| rank.sqrt.fixed | 0.0239 |  | 1 | 14.0 | 2 |

## smd_machine-3-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.4561 |  | 1 | 6.0 | 5 |
| minmax.L2.fixed | 0.4034 |  | 1 | 6.2 | 1 |
| minmax.sqrt.auto | 0.4561 |  | 1 | 6.0 | 5 |
| minmax.sqrt.fixed | 0.4034 |  | 1 | 6.2 | 1 |
| rank.L2.auto | 0.6048 |  | 1 | 5.8 | 8 |
| rank.L2.fixed | 0.6021 |  | 1 | 6.0 | 2 |
| rank.sqrt.auto | 0.6032 |  | 1 | 6.2 | 9 |
| rank.sqrt.fixed | 0.6021 |  | 1 | 6.0 | 2 |

## smd_machine-3-9 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.L2.auto | 0.0045 |  | 1 | 18.0 | 9 |
| minmax.L2.fixed | 0.0043 |  | 1 | 17.5 | 1 |
| minmax.sqrt.auto | 0.0029 |  | 1 | 17.0 | 10 |
| minmax.sqrt.fixed | 0.0041 |  | 1 | 16.8 | 2 |
| rank.L2.auto | 0.0015 |  | 1 | 17.8 | 13 |
| rank.L2.fixed | 0.0015 |  | 1 | 16.0 | 2 |
| rank.sqrt.auto | 0.0017 |  | 1 | 17.5 | 14 |
| rank.sqrt.fixed | 0.0015 |  | 1 | 16.5 | 2 |
