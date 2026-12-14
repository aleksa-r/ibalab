# Round 2, stage A: tuned IBA set-ups per task (development splits)

Regret = how far a set-up is from the task's best set-up, in % of the metric (0 = best).

## Best set-up per task

Readable = a linear model on grouped formulas (one coefficient per group statement); the overall best may use LightGBM on top or one-variable groups.

| task | metric | default | best readable | readable set-up | best overall | overall set-up |
|---|---|---|---|---|---|---|
| crop | log_loss | 0.1970 | 0.1293 | `minmax.spectral.L3.linear.raw_log` | 0.1237 | `minmax.singletons.L3.linear.raw_log` |
| dsads | log_loss | 0.2671 | 0.2181 | `minmax.expert.sqrt.linear.proto` | 0.2181 | `minmax.expert.sqrt.linear.proto` |
| ett_change | rmse | 1.8668 | 1.8584 | `minmax.expert.sqrt.linear.raw_diff_z` | 1.8451 | `rank.singletons.L3.xgb.raw_diff_z` |
| ett_rise | log_loss | 0.3576 | 0.3412 | `rank.hier.L3.linear.raw_diff_z` | 0.3372 | `minmax.singletons.L3.linear.raw_diff_z` |
| jena_change | rmse | 2.7184 | 2.5631 | `minmax.hier.L2.linear.raw_diff` | 1.8931 | `rank.singletons.sqrt.lgbm.raw_diff` |
| jena_frost | log_loss | 0.2090 | 0.1944 | `minmax.hier.L2.linear.raw_diff_z` | 0.1888 | `minmax.singletons.sqrt.linear.raw_diff_z` |
| occupancy | log_loss | 0.0535 | 0.0330 | `minmax.expert.L3.linear.raw_diff` | 0.0215 | `minmax.expert.sqrt.xgb.raw` |
| skab | pr_auc | 0.6853 | 0.6853 | `rank.expert.L3.linear.raw` | 0.8182 | `minmax.singletons.L3.lgbm.raw_std_diff` |
| skippd | rmse | 3.0826 | 2.9144 | `minmax.expert.sqrt.linear.proto` | 2.9144 | `minmax.expert.sqrt.linear.proto` |

Default = rank predicates, expert groups, two literals, linear model (best of its transformation recipes or embedding modes).

## How much each choice matters

Mean regret (%) of every set-up that uses the option, per task: lower is better. The best option of each axis is in bold.

**scaler**

| task | minmax | rank |
|---|---|---|
| crop | **33.0** | 43.2 |
| dsads | 92.1 | **74.3** |
| ett_change | **9.5** | 10.6 |
| ett_rise | 17.8 | **15.8** |
| jena_change | **23.1** | 23.8 |
| jena_frost | **13.5** | 14.9 |
| occupancy | **196.9** | 276.8 |
| skab | **21.9** | 21.9 |
| skippd | **18.2** | 20.0 |

**groups**

| task | expert | hier | kmeans | singletons | spectral | varclus |
|---|---|---|---|---|---|---|
| crop | 41.9 | 40.8 | 38.6 | 35.8 | **33.1** | 38.4 |
| dsads | **69.7** | 78.7 | 88.9 |  | 82.2 | 96.4 |
| ett_change | 7.4 | 12.1 | 12.1 | 16.3 | **6.0** | 6.3 |
| ett_rise | 15.6 | 17.6 | 16.9 | 26.3 | 14.2 | **10.1** |
| jena_change | 29.9 | 20.0 | 20.2 | **16.8** | 29.7 | 24.0 |
| jena_frost | 18.7 | 11.4 | 12.0 | **8.2** | 17.9 | 16.9 |
| occupancy | **90.8** | 266.1 | 242.6 | 106.9 | 497.5 | 217.3 |
| skab | 16.9 | 24.9 | 25.6 | **14.2** | 25.9 | 24.0 |
| skippd | **10.1** | 25.5 | 24.2 | 15.1 | 22.5 | 17.2 |

**literals**

| task | L2 | L3 | sqrt |
|---|---|---|---|
| crop | 38.0 | **37.1** | 39.2 |
| dsads | 86.3 | **80.6** | 82.6 |
| ett_change | 10.1 | 10.1 | **10.0** |
| ett_rise | **16.2** | 17.0 | 17.1 |
| jena_change | 23.7 | 23.4 | **23.2** |
| jena_frost | **14.1** | 14.1 | 14.3 |
| occupancy | 236.0 | **235.7** | 239.0 |
| skab | **21.2** | 22.7 | 21.8 |
| skippd | **18.7** | 19.5 | 19.2 |

**model**

| task | lgbm | linear | xgb |
|---|---|---|---|
| crop | **14.5** | 35.3 | 64.5 |
| dsads | 90.2 | **45.8** | 113.4 |
| ett_change | 12.6 | **5.7** | 11.8 |
| ett_rise | 21.0 | **12.0** | 17.4 |
| jena_change | **14.0** | 41.2 | 15.0 |
| jena_frost | 23.3 | **5.8** | 13.5 |
| occupancy | 291.1 | 247.0 | **172.5** |
| skab | 13.3 | 40.1 | **12.3** |
| skippd | 20.7 | **12.0** | 24.6 |

**last**

| task | pca | proto | raw | raw_diff | raw_diff_z | raw_log | raw_mean | raw_std | raw_std_diff |
|---|---|---|---|---|---|---|---|---|---|
| crop |  |  | 40.5 |  |  | **35.7** |  |  |  |
| dsads | **82.7** | 83.7 |  |  |  |  |  |  |  |
| ett_change |  |  | 15.9 | 11.9 | **2.3** |  |  |  |  |
| ett_rise |  |  | 23.3 | 21.1 | **5.9** |  |  |  |  |
| jena_change |  |  | **21.9** | 21.9 | 26.6 |  |  |  |  |
| jena_frost |  |  | 15.2 | 15.4 | **12.0** |  |  |  |  |
| occupancy |  |  | 253.0 | **207.0** |  |  | 250.7 |  |  |
| skab |  |  | **20.3** |  |  |  |  | 22.7 | 22.7 |
| skippd | 19.9 | **18.2** |  |  |  |  |  |  |  |

## Top set-ups per task

**crop** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.linear.raw_log` | 0.1237 | 0.00 |  | 1 |
| `minmax.singletons.L2.linear.raw_log` | 0.1237 | 0.00 |  | 1 |
| `minmax.spectral.L3.linear.raw_log` | 0.1293 | 4.59 |  | 2 |
| `rank.spectral.L3.lgbm.raw_log` | 0.1304 | 5.40 |  | 28 |
| `minmax.spectral.L2.linear.raw_log` | 0.1310 | 5.89 |  | 2 |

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
| `minmax.singletons.L2.lgbm.raw_diff` | 1.9153 | 1.17 | 27.8 | 6 |
| `minmax.singletons.L3.lgbm.raw_diff` | 1.9153 | 1.17 | 27.8 | 6 |
| `rank.singletons.sqrt.xgb.raw_diff` | 1.9213 | 1.49 | 19.0 | 7 |

**jena_frost** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.sqrt.linear.raw_diff_z` | 0.1888 | 0.00 | 19.0 | 3 |
| `minmax.singletons.L3.linear.raw_diff_z` | 0.1892 | 0.22 | 22.8 | 4 |
| `minmax.singletons.L2.linear.raw_diff_z` | 0.1892 | 0.22 | 22.8 | 4 |
| `minmax.singletons.L2.linear.raw` | 0.1897 | 0.47 | 19.0 | 2 |
| `minmax.singletons.sqrt.linear.raw` | 0.1897 | 0.47 | 19.0 | 2 |

**occupancy** (log_loss)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.sqrt.xgb.raw` | 0.0215 | 0.00 | 4.8 | 0 |
| `minmax.expert.L2.xgb.raw` | 0.0215 | 0.00 | 4.8 | 0 |
| `minmax.expert.L3.xgb.raw` | 0.0215 | 0.00 | 4.8 | 0 |
| `minmax.singletons.sqrt.xgb.raw_diff` | 0.0215 | 0.04 | 7.8 | 0 |
| `rank.singletons.L2.xgb.raw_diff` | 0.0219 | 1.83 | 7.8 | 0 |

**skab** (pr_auc)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.singletons.L3.lgbm.raw_std_diff` | 0.8182 | 0.00 | 11.8 | 1 |
| `minmax.singletons.L2.lgbm.raw_std_diff` | 0.8164 | 0.22 | 11.0 | 1 |
| `minmax.expert.L3.xgb.raw_std` | 0.8151 | 0.38 | 6.5 | 1 |
| `minmax.expert.sqrt.xgb.raw_std_diff` | 0.8151 | 0.38 | 5.8 | 1 |
| `minmax.expert.sqrt.xgb.raw_std` | 0.8151 | 0.38 | 5.8 | 1 |

**skippd** (rmse)

| set-up | value | regret % | literals used | seconds |
|---|---|---|---|---|
| `minmax.expert.sqrt.linear.proto` | 2.9144 | 0.00 | 8.2 | 1 |
| `minmax.expert.L2.linear.proto` | 2.9303 | 0.55 | 7.8 | 0 |
| `minmax.expert.L3.linear.pca` | 2.9551 | 1.40 | 9.2 | 0 |
| `minmax.expert.sqrt.linear.pca` | 2.9645 | 1.72 | 8.2 | 0 |
| `minmax.expert.L2.linear.pca` | 2.9689 | 1.87 | 7.8 | 0 |
