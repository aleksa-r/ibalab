# Round 2, stage A: tuned IBA set-ups per task (development splits)

Regret = how far a set-up is from the task's best set-up, in % of the metric (0 = best).

## Best set-up per task

Readable = a linear model on grouped formulas (one coefficient per group statement); the overall best may use LightGBM on top or one-variable groups.

| task | metric | default | best readable | readable set-up | best overall | overall set-up |
|---|---|---|---|---|---|---|
| crop | log_loss | 0.1970 | 0.1335 | `minmax.varclus.L3.linear.raw_log` | 0.1237 | `minmax.singletons.L2.linear.raw_log` |
| dsads | log_loss | 0.2671 | 0.2181 | `minmax.expert.sqrt.linear.proto` | 0.2181 | `minmax.expert.sqrt.linear.proto` |
| ett_change | rmse | 1.8668 | 1.8584 | `minmax.expert.sqrt.linear.raw_diff_z` | 1.8471 | `rank.singletons.L3.lgbm.raw_diff_z` |
| ett_rise | log_loss | 0.3576 | 0.3412 | `rank.hier.L3.linear.raw_diff_z` | 0.3372 | `minmax.singletons.L3.linear.raw_diff_z` |
| jena_change | rmse | 2.7184 | 2.5631 | `minmax.hier.L2.linear.raw_diff` | 1.8931 | `rank.singletons.sqrt.lgbm.raw_diff` |
| jena_frost | log_loss | 0.2090 | 0.1944 | `minmax.hier.L2.linear.raw_diff_z` | 0.1888 | `minmax.singletons.sqrt.linear.raw_diff_z` |
| occupancy | log_loss | 0.0535 | 0.0330 | `minmax.expert.L2.linear.raw_diff` | 0.0330 | `minmax.expert.L2.linear.raw_diff` |
| skab | pr_auc | 0.6853 | 0.6853 | `rank.expert.L3.linear.raw` | 0.8182 | `minmax.singletons.L3.lgbm.raw_std_diff` |
| skippd | rmse | 3.0826 | 2.9144 | `minmax.expert.sqrt.linear.proto` | 2.9144 | `minmax.expert.sqrt.linear.proto` |

Default = rank predicates, expert groups, two literals, linear model (best of its transformation recipes or embedding modes).

## How much each choice matters

Mean regret (%) of every set-up that uses the option, per task: lower is better. The best option of each axis is in bold.

**scaler**

| task | minmax | rank |
|---|---|---|
| crop | **19.1** | 33.9 |
| dsads | 72.9 | **56.9** |
| ett_change | **9.0** | 10.1 |
| ett_rise | 18.3 | **16.1** |
| jena_change | **26.3** | 27.6 |
| jena_frost | **13.1** | 15.0 |
| occupancy | **70.3** | 110.9 |
| skab | 27.6 | **22.2** |
| skippd | **13.5** | 14.6 |

**groups**

| task | expert | hier | singletons | varclus |
|---|---|---|---|---|
| crop | 30.7 | 29.2 | **20.9** | 25.1 |
| dsads | **53.4** | 62.1 |  | 79.3 |
| ett_change | 7.1 | 10.9 | 15.2 | **5.1** |
| ett_rise | 16.2 | 16.6 | 25.6 | **10.2** |
| jena_change | 33.3 | 24.8 | **21.7** | 28.0 |
| jena_frost | 18.4 | 12.0 | **9.0** | 16.9 |
| occupancy | **36.1** | 169.2 | 54.5 | 102.6 |
| skab | 22.1 | 30.6 | **18.5** | 28.5 |
| skippd | **8.8** | 21.0 | 11.6 | 14.9 |

**literals**

| task | L2 | L3 | sqrt |
|---|---|---|---|
| crop | 26.1 | **25.7** | 27.6 |
| dsads | 68.6 | **62.5** | 63.6 |
| ett_change | **9.5** | 9.6 | 9.6 |
| ett_rise | **16.8** | 16.8 | 17.9 |
| jena_change | 27.2 | **26.8** | 26.9 |
| jena_frost | 14.0 | **14.0** | 14.2 |
| occupancy | **89.6** | 89.9 | 92.3 |
| skab | **24.5** | 25.7 | 24.6 |
| skippd | **13.9** | 14.3 | 13.9 |

**model**

| task | lgbm | linear |
|---|---|---|
| crop | **16.0** | 37.0 |
| dsads | 93.8 | **36.0** |
| ett_change | 13.7 | **5.5** |
| ett_rise | 21.5 | **12.8** |
| jena_change | **13.0** | 40.9 |
| jena_frost | 22.7 | **5.5** |
| occupancy | 93.7 | **87.5** |
| skab | **11.3** | 38.6 |
| skippd | 19.2 | **8.9** |

**last**

| task | pca | proto | raw | raw_diff | raw_diff_z | raw_log | raw_mean | raw_std | raw_std_diff |
|---|---|---|---|---|---|---|---|---|---|
| crop |  |  | 29.6 |  |  | **23.4** |  |  |  |
| dsads | **64.7** | 65.1 |  |  |  |  |  |  |  |
| ett_change |  |  | 15.5 | 11.2 | **2.0** |  |  |  |  |
| ett_rise |  |  | 23.8 | 21.2 | **6.6** |  |  |  |  |
| jena_change |  |  | **25.3** | 25.8 | 29.7 |  |  |  |  |
| jena_frost |  |  | 14.9 | 15.1 | **12.2** |  |  |  |  |
| occupancy |  |  | **87.5** | 89.6 |  |  | 94.8 |  |  |
| skab |  |  | **21.2** |  |  |  |  | 26.8 | 26.8 |
| skippd | 14.9 | **13.2** |  |  |  |  |  |  |  |

## Top set-ups per task

**crop** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L2.linear.raw_log` | 0.1237 | 0.00 |  | 1 |
| `minmax.singletons.L3.linear.raw_log` | 0.1237 | 0.00 |  | 1 |
| `minmax.varclus.L3.linear.raw_log` | 0.1335 | 7.91 |  | 1 |
| `minmax.hier.L2.lgbm.raw` | 0.1347 | 8.93 |  | 9 |
| `minmax.varclus.L2.linear.raw_log` | 0.1364 | 10.32 |  | 1 |

**dsads** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.sqrt.linear.proto` | 0.2181 | 0.00 |  | 14 |
| `minmax.expert.L3.linear.proto` | 0.2236 | 2.52 |  | 14 |
| `minmax.expert.sqrt.linear.pca` | 0.2260 | 3.60 |  | 14 |
| `minmax.expert.L3.linear.pca` | 0.2276 | 4.34 |  | 14 |
| `minmax.expert.L2.linear.proto` | 0.2451 | 12.39 |  | 11 |

**ett_change** (rmse)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `rank.singletons.L3.lgbm.raw_diff_z` | 1.8471 | 0.00 | 13.8 | 1 |
| `rank.singletons.L2.lgbm.raw_diff_z` | 1.8520 | 0.26 | 13.5 | 1 |
| `minmax.singletons.L3.lgbm.raw_diff_z` | 1.8528 | 0.31 | 17.8 | 1 |
| `minmax.expert.sqrt.linear.raw_diff_z` | 1.8584 | 0.61 | 7.0 | 0 |
| `minmax.expert.L2.linear.raw_diff_z` | 1.8625 | 0.83 | 8.0 | 0 |

**ett_rise** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.linear.raw_diff_z` | 0.3372 | 0.00 | 19.5 | 0 |
| `minmax.singletons.L2.linear.raw_diff_z` | 0.3391 | 0.58 | 17.8 | 0 |
| `rank.hier.L3.linear.raw_diff_z` | 0.3412 | 1.20 | 10.0 | 1 |
| `minmax.hier.L3.linear.raw_diff_z` | 0.3425 | 1.58 | 10.2 | 0 |
| `rank.singletons.L2.lgbm.raw_diff_z` | 0.3431 | 1.76 | 14.8 | 1 |

**jena_change** (rmse)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `rank.singletons.sqrt.lgbm.raw_diff` | 1.8931 | 0.00 | 19.0 | 8 |
| `minmax.singletons.sqrt.lgbm.raw_diff` | 1.8936 | 0.02 | 19.0 | 6 |
| `minmax.singletons.L3.lgbm.raw_diff` | 1.9153 | 1.17 | 27.8 | 6 |
| `minmax.singletons.L2.lgbm.raw_diff` | 1.9153 | 1.17 | 27.8 | 6 |
| `rank.singletons.L3.lgbm.raw` | 1.9494 | 2.98 | 19.0 | 6 |

**jena_frost** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.sqrt.linear.raw_diff_z` | 0.1888 | 0.00 | 19.0 | 3 |
| `minmax.singletons.L3.linear.raw_diff_z` | 0.1892 | 0.22 | 22.8 | 4 |
| `minmax.singletons.L2.linear.raw_diff_z` | 0.1892 | 0.22 | 22.8 | 4 |
| `minmax.singletons.L2.linear.raw` | 0.1897 | 0.47 | 19.0 | 2 |
| `minmax.singletons.L3.linear.raw` | 0.1897 | 0.47 | 19.0 | 2 |

**occupancy** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.L2.linear.raw_diff` | 0.0330 | 0.00 | 5.0 | 0 |
| `minmax.expert.L3.linear.raw_diff` | 0.0330 | 0.00 | 5.0 | 0 |
| `minmax.expert.sqrt.linear.raw_diff` | 0.0330 | 0.00 | 5.0 | 0 |
| `minmax.singletons.sqrt.linear.raw_diff` | 0.0330 | 0.07 | 7.8 | 0 |
| `minmax.expert.sqrt.linear.raw` | 0.0336 | 1.83 | 4.8 | 0 |

**skab** (pr_auc)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.lgbm.raw_std_diff` | 0.8182 | 0.00 | 11.8 | 1 |
| `minmax.singletons.L2.lgbm.raw_std_diff` | 0.8164 | 0.22 | 11.0 | 1 |
| `minmax.singletons.L3.lgbm.raw_std` | 0.8139 | 0.53 | 10.2 | 1 |
| `minmax.singletons.L2.lgbm.raw_std` | 0.8139 | 0.53 | 10.2 | 1 |
| `minmax.expert.L3.lgbm.raw_std` | 0.8114 | 0.83 | 6.5 | 1 |

**skippd** (rmse)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.sqrt.linear.proto` | 2.9144 | 0.00 | 8.2 | 1 |
| `minmax.expert.L2.linear.proto` | 2.9303 | 0.55 | 7.8 | 0 |
| `minmax.expert.L3.linear.pca` | 2.9551 | 1.40 | 9.2 | 0 |
| `minmax.expert.sqrt.linear.pca` | 2.9645 | 1.72 | 8.2 | 0 |
| `minmax.expert.L2.linear.pca` | 2.9689 | 1.87 | 7.8 | 0 |
