# Round 2, stage A: tuned IBA set-ups per task (development splits)

Regret = how far a set-up is from the task's best set-up, in % of the metric (0 = best).

## Best set-up per task

Readable = a linear model on grouped formulas (one coefficient per group statement); the overall best may use LightGBM on top or one-variable groups.

| task | metric | default | best readable | readable set-up | best overall | overall set-up |
|---|---|---|---|---|---|---|
| crop | log_loss | 0.1970 | 0.1335 | `minmax.varclus.L3.linear.raw_log` | 0.1237 | `minmax.singletons.L3.linear.raw_log` |
| dsads | log_loss | 0.2671 | 0.2181 | `minmax.expert.sqrt.linear.proto` | 0.2181 | `minmax.expert.sqrt.linear.proto` |
| ett_change | rmse | 1.8668 | 1.8584 | `minmax.expert.sqrt.linear.raw_diff_z` | 1.8451 | `rank.singletons.L3.xgb.raw_diff_z` |
| ett_rise | log_loss | 0.3576 | 0.3412 | `rank.hier.L3.linear.raw_diff_z` | 0.3372 | `minmax.singletons.L3.linear.raw_diff_z` |
| jena_change | rmse | 2.7184 | 2.5631 | `minmax.hier.L2.linear.raw_diff` | 1.8931 | `rank.singletons.sqrt.lgbm.raw_diff` |
| jena_frost | log_loss | 0.2090 | 0.1944 | `minmax.hier.L2.linear.raw_diff_z` | 0.1888 | `minmax.singletons.sqrt.linear.raw_diff_z` |
| occupancy | log_loss | 0.0535 | 0.0330 | `minmax.expert.L2.linear.raw_diff` | 0.0215 | `minmax.expert.L2.xgb.raw` |
| skab | pr_auc | 0.6853 | 0.6853 | `rank.expert.L3.linear.raw` | 0.8182 | `minmax.singletons.L3.lgbm.raw_std_diff` |
| skippd | rmse | 3.0826 | 2.9144 | `minmax.expert.sqrt.linear.proto` | 2.9144 | `minmax.expert.sqrt.linear.proto` |

Default = rank predicates, expert groups, two literals, linear model (best of its transformation recipes or embedding modes).

## How much each choice matters

Mean regret (%) of every set-up that uses the option, per task: lower is better. The best option of each axis is in bold.

**scaler**

| task | minmax | rank |
|---|---|---|
| crop | **34.1** | 44.3 |
| dsads | 85.7 | **77.4** |
| ett_change | **10.3** | 10.7 |
| ett_rise | 18.5 | **16.3** |
| jena_change | **22.3** | 23.0 |
| jena_frost | **13.1** | 14.5 |
| occupancy | **155.2** | 185.4 |
| skab | 20.1 | **19.9** |
| skippd | **17.0** | 17.0 |

**groups**

| task | expert | hier | singletons | varclus |
|---|---|---|---|---|
| crop | 41.9 | 40.8 | **35.8** | 38.4 |
| dsads | **69.7** | 78.7 |  | 96.4 |
| ett_change | 7.4 | 12.1 | 16.3 | **6.3** |
| ett_rise | 15.6 | 17.6 | 26.3 | **10.1** |
| jena_change | 29.9 | 20.0 | **16.8** | 24.0 |
| jena_frost | 18.7 | 11.4 | **8.2** | 16.9 |
| occupancy | **90.8** | 266.1 | 106.9 | 217.3 |
| skab | 16.9 | 24.9 | **14.2** | 24.0 |
| skippd | **10.1** | 25.5 | 15.1 | 17.2 |

**literals**

| task | L2 | L3 | sqrt |
|---|---|---|---|
| crop | 39.1 | **38.5** | 40.0 |
| dsads | 86.6 | **77.9** | 80.2 |
| ett_change | 10.5 | **10.5** | 10.6 |
| ett_rise | **17.1** | 17.3 | 17.9 |
| jena_change | 22.9 | 22.5 | **22.5** |
| jena_frost | 13.8 | **13.7** | 14.0 |
| occupancy | 168.9 | **168.8** | 173.2 |
| skab | 19.7 | 20.8 | **19.5** |
| skippd | **16.8** | 17.2 | 16.9 |

**model**

| task | lgbm | linear | xgb |
|---|---|---|---|
| crop | **16.0** | 37.0 | 64.7 |
| dsads | 93.8 | **36.0** | 114.9 |
| ett_change | 13.8 | **5.6** | 12.2 |
| ett_rise | 21.5 | **12.8** | 17.9 |
| jena_change | **13.0** | 40.9 | 14.1 |
| jena_frost | 22.7 | **5.5** | 13.3 |
| occupancy | 197.2 | 187.7 | **126.0** |
| skab | 11.3 | 38.6 | **10.1** |
| skippd | 19.2 | **8.9** | 22.8 |

**last**

| task | pca | proto | raw | raw_diff | raw_diff_z | raw_log | raw_mean | raw_std | raw_std_diff |
|---|---|---|---|---|---|---|---|---|---|
| crop |  |  | 41.4 |  |  | **37.0** |  |  |  |
| dsads | **80.9** | 82.3 |  |  |  |  |  |  |  |
| ett_change |  |  | 17.1 | 12.5 | **2.0** |  |  |  |  |
| ett_rise |  |  | 23.8 | 22.5 | **5.9** |  |  |  |  |
| jena_change |  |  | **20.6** | 21.0 | 26.4 |  |  |  |  |
| jena_frost |  |  | 14.6 | 14.8 | **12.0** |  |  |  |  |
| occupancy |  |  | 166.8 | **162.0** |  |  | 182.0 |  |  |
| skab |  |  | **16.9** |  |  |  |  | 21.5 | 21.6 |
| skippd | 17.9 | **16.1** |  |  |  |  |  |  |  |

## Top set-ups per task

**crop** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.linear.raw_log` | 0.1237 | 0.00 |  | 1 |
| `minmax.singletons.L2.linear.raw_log` | 0.1237 | 0.00 |  | 1 |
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
| `rank.singletons.L3.xgb.raw_diff_z` | 1.8451 | 0.00 | 13.8 | 1 |
| `minmax.singletons.L3.xgb.raw_diff_z` | 1.8455 | 0.02 | 17.8 | 1 |
| `rank.singletons.L3.lgbm.raw_diff_z` | 1.8471 | 0.11 | 13.8 | 1 |
| `rank.singletons.L2.xgb.raw_diff_z` | 1.8473 | 0.12 | 13.5 | 1 |
| `rank.singletons.L2.lgbm.raw_diff_z` | 1.8520 | 0.37 | 13.5 | 1 |

**ett_rise** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.linear.raw_diff_z` | 0.3372 | 0.00 | 19.5 | 0 |
| `minmax.singletons.L2.linear.raw_diff_z` | 0.3391 | 0.58 | 17.8 | 0 |
| `rank.singletons.sqrt.xgb.raw_diff_z` | 0.3397 | 0.75 | 11.0 | 1 |
| `rank.singletons.L2.xgb.raw_diff_z` | 0.3398 | 0.79 | 14.8 | 1 |
| `rank.singletons.L3.xgb.raw_diff_z` | 0.3401 | 0.88 | 15.5 | 1 |

**jena_change** (rmse)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `rank.singletons.sqrt.lgbm.raw_diff` | 1.8931 | 0.00 | 19.0 | 8 |
| `minmax.singletons.sqrt.lgbm.raw_diff` | 1.8936 | 0.02 | 19.0 | 6 |
| `minmax.singletons.L3.lgbm.raw_diff` | 1.9153 | 1.17 | 27.8 | 6 |
| `minmax.singletons.L2.lgbm.raw_diff` | 1.9153 | 1.17 | 27.8 | 6 |
| `rank.singletons.sqrt.xgb.raw_diff` | 1.9213 | 1.49 | 19.0 | 7 |

**jena_frost** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.sqrt.linear.raw_diff_z` | 0.1888 | 0.00 | 19.0 | 3 |
| `minmax.singletons.L2.linear.raw_diff_z` | 0.1892 | 0.22 | 22.8 | 4 |
| `minmax.singletons.L3.linear.raw_diff_z` | 0.1892 | 0.22 | 22.8 | 4 |
| `minmax.singletons.L2.linear.raw` | 0.1897 | 0.47 | 19.0 | 2 |
| `minmax.singletons.L3.linear.raw` | 0.1897 | 0.47 | 19.0 | 2 |

**occupancy** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.L2.xgb.raw` | 0.0215 | 0.00 | 4.8 | 0 |
| `minmax.expert.L3.xgb.raw` | 0.0215 | 0.00 | 4.8 | 0 |
| `minmax.expert.sqrt.xgb.raw` | 0.0215 | 0.00 | 4.8 | 0 |
| `minmax.singletons.sqrt.xgb.raw_diff` | 0.0215 | 0.04 | 7.8 | 0 |
| `rank.singletons.sqrt.xgb.raw_diff` | 0.0219 | 1.83 | 7.8 | 0 |

**skab** (pr_auc)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.lgbm.raw_std_diff` | 0.8182 | 0.00 | 11.8 | 1 |
| `minmax.singletons.L2.lgbm.raw_std_diff` | 0.8164 | 0.22 | 11.0 | 1 |
| `minmax.expert.L3.xgb.raw_std` | 0.8151 | 0.38 | 6.5 | 1 |
| `minmax.expert.L2.xgb.raw_std` | 0.8151 | 0.38 | 5.8 | 1 |
| `minmax.expert.sqrt.xgb.raw_std_diff` | 0.8151 | 0.38 | 5.8 | 1 |

**skippd** (rmse)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.sqrt.linear.proto` | 2.9144 | 0.00 | 8.2 | 1 |
| `minmax.expert.L2.linear.proto` | 2.9303 | 0.55 | 7.8 | 0 |
| `minmax.expert.L3.linear.pca` | 2.9551 | 1.40 | 9.2 | 0 |
| `minmax.expert.sqrt.linear.pca` | 2.9645 | 1.72 | 8.2 | 0 |
| `minmax.expert.L2.linear.pca` | 2.9689 | 1.87 | 7.8 | 0 |
