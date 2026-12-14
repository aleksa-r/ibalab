# E14_seeds (confirmation)

Ten seeds of each formula-search set-up chosen in E12, on the hold-out, run on two machines with the same package versions: the Apple-silicon VM on the Mac and an x86 cloud machine. Fitness values are rounded to 9 significant digits before the search compares them (since commit df62e95).

| task | set-up | metric | mean (Mac) | sd over seeds | min | max | mean (cloud) | seeds identical on both machines | largest difference |
|---|---|---|---|---|---|---|---|---|---|
| crop | tuned_readable | log_loss | 0.1539 | 0.0014 | 0.1514 | 0.1564 | 0.1539 | 2 of 10 | 0.00042 |
| jena_change | tuned_readable | rmse | 2.4021 | 0.0150 | 2.3723 | 2.4215 | 2.4021 | 10 of 10 | 0.00000 |
| jena_frost | tuned_overall | log_loss | 0.2018 | 0.0013 | 0.1999 | 0.2033 | 0.2018 | 10 of 10 | 0.00000 |
| jena_frost | tuned_readable | log_loss | 0.2038 | 0.0032 | 0.2002 | 0.2099 | 0.2038 | 10 of 10 | 0.00000 |
| occupancy | tuned_readable | log_loss | 0.0559 | 0.0057 | 0.0514 | 0.0709 | 0.0559 | 10 of 10 | 0.00000 |
| skippd | tuned_readable | rmse | 3.6465 | 0.0586 | 3.5790 | 3.7185 | 3.6465 | 10 of 10 | 0.00000 |

Before the rounding, the same DSADS search gave log loss 0.584 on the Mac and 0.523 in the cloud; after it, 0.6137 on both (development splits, E2 set-up).
