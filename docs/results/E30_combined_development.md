# E30_combined (development)

Do threshold attributes and grown statements add up? Each confirmed readable set-up with its attributes as chosen, with 'x above t' added or instead of 'x high', crossed with its statements as chosen, grown within groups, or grown within and across groups; development splits only.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 0.0992 |  | 1 |  | 29 |
| add.grow3_cross2 | 0.0988 |  | 1 |  | 32 |
| add.none | 0.0938 |  | 1 |  | 4 |
| off.grow3 | 0.1045 |  | 1 |  | 26 |
| off.grow3_cross2 | 0.1043 |  | 1 |  | 28 |
| off.none | 0.1010 |  | 1 |  | 4 |
| replace.grow3 | 0.1153 |  | 1 |  | 27 |
| replace.grow3_cross2 | 0.1158 |  | 1 |  | 27 |
| replace.none | 0.1125 |  | 1 |  | 2 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 0.1777 |  | 1 | 913.8 | 124 |
| add.grow3_cross2 | 0.1736 |  | 1 | 902.8 | 135 |
| add.none | 0.1726 |  | 1 | 795.2 | 52 |
| off.grow3 | 0.1460 |  | 1 | 845.2 | 88 |
| off.grow3_cross2 | 0.1587 |  | 1 | 841.5 | 94 |
| off.none | 0.1631 |  | 1 | 725.2 | 32 |
| replace.grow3 | 0.1637 |  | 1 | 834.0 | 56 |
| replace.grow3_cross2 | 0.1682 |  | 1 | 832.2 | 60 |
| replace.none | 0.2093 |  | 1 | 722.2 | 18 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 1.8182 |  | 1 | 12.5 | 6 |
| add.grow3_cross2 | 1.8182 |  | 1 | 12.5 | 6 |
| add.none | 1.8637 |  | 1 | 7.5 | 4 |
| off.grow3 | 1.8245 |  | 1 | 11.0 | 5 |
| off.grow3_cross2 | 1.8085 |  | 1 | 10.8 | 4 |
| off.none | 1.8565 |  | 1 | 7.0 | 2 |
| replace.grow3 | 1.8755 |  | 1 | 10.5 | 3 |
| replace.grow3_cross2 | 1.8755 |  | 1 | 10.5 | 4 |
| replace.none | 1.9031 |  | 1 | 7.5 | 4 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 0.3700 |  | 1 | 17.8 | 4 |
| add.grow3_cross2 | 0.3685 |  | 1 | 17.2 | 7 |
| add.none | 0.3605 |  | 1 | 13.5 | 2 |
| off.grow3 | 0.3361 |  | 1 | 13.2 | 3 |
| off.grow3_cross2 | 0.3374 |  | 1 | 13.8 | 3 |
| off.none | 0.3457 |  | 1 | 9.5 | 2 |
| replace.grow3 | 0.3811 |  | 1 | 16.8 | 3 |
| replace.grow3_cross2 | 0.3812 |  | 1 | 17.2 | 3 |
| replace.none | 0.3812 |  | 1 | 13.0 | 1 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 2.3819 | 0.0112 | 3 | 35.6 | 50 |
| add.grow3_cross2 | 2.3473 | 0.0073 | 3 | 35.3 | 49 |
| add.none | 2.4481 | 0.0136 | 3 | 30.6 | 43 |
| off.grow3 | 2.4266 | 0.0135 | 3 | 20.0 | 35 |
| off.grow3_cross2 | 2.2772 | 0.0134 | 3 | 24.2 | 36 |
| off.none | 2.4385 | 0.0055 | 3 | 19.1 | 34 |
| replace.grow3 | 2.5990 | 0.0068 | 3 | 21.4 | 36 |
| replace.grow3_cross2 | 2.5673 | 0.0191 | 3 | 22.8 | 36 |
| replace.none | 2.6347 | 0.0026 | 3 | 18.3 | 32 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 0.1884 | 0.0023 | 3 | 28.6 | 178 |
| add.grow3_cross2 | 0.1887 | 0.0018 | 3 | 28.5 | 179 |
| add.none | 0.1917 | 0.0053 | 3 | 26.8 | 171 |
| off.grow3 | 0.1845 | 0.0021 | 3 | 18.8 | 176 |
| off.grow3_cross2 | 0.1845 | 0.0021 | 3 | 18.8 | 176 |
| off.none | 0.1846 | 0.0020 | 3 | 18.6 | 175 |
| replace.grow3 | 0.2347 | 0.0026 | 3 | 18.3 | 131 |
| replace.grow3_cross2 | 0.2362 | 0.0073 | 3 | 18.7 | 131 |
| replace.none | 0.2356 | 0.0036 | 3 | 17.8 | 127 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 0.0313 |  | 1 | 10.5 | 3 |
| add.grow3_cross2 | 0.0531 |  | 1 | 11.5 | 2 |
| add.none | 0.0310 |  | 1 | 6.2 | 0 |
| off.grow3 | 0.0341 |  | 1 | 10.2 | 2 |
| off.grow3_cross2 | 0.0451 |  | 1 | 9.8 | 2 |
| off.none | 0.0326 |  | 1 | 5.0 | 0 |
| replace.grow3 | 0.0383 |  | 1 | 9.8 | 2 |
| replace.grow3_cross2 | 0.0395 |  | 1 | 9.5 | 2 |
| replace.none | 0.0321 |  | 1 | 5.5 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 0.8221 |  | 1 | 12.0 | 2 |
| add.grow3_cross2 | 0.8370 |  | 1 | 13.2 | 2 |
| add.none | 0.7534 |  | 1 | 8.0 | 0 |
| off.grow3 | 0.7407 |  | 1 | 8.2 | 2 |
| off.grow3_cross2 | 0.7480 |  | 1 | 9.0 | 1 |
| off.none | 0.6873 |  | 1 | 5.5 | 2 |
| replace.grow3 | 0.8079 |  | 1 | 7.8 | 2 |
| replace.grow3_cross2 | 0.8294 |  | 1 | 9.5 | 2 |
| replace.none | 0.8043 |  | 1 | 5.5 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| add.grow3 | 2.8994 | 0.0708 | 3 | 11.8 | 6 |
| add.grow3_cross2 | 2.9022 | 0.0725 | 3 | 11.8 | 6 |
| add.none | 2.8959 | 0.0968 | 3 | 9.1 | 6 |
| off.grow3 | 2.8652 | 0.0047 | 3 | 8.9 | 6 |
| off.grow3_cross2 | 2.8675 | 0.0027 | 3 | 9.8 | 6 |
| off.none | 2.8576 | 0.0071 | 3 | 8.6 | 12 |
| replace.grow3 | 3.3487 | 0.0641 | 3 | 12.2 | 6 |
| replace.grow3_cross2 | 3.3560 | 0.0574 | 3 | 12.4 | 6 |
| replace.none | 3.3784 | 0.0232 | 3 | 9.7 | 6 |
