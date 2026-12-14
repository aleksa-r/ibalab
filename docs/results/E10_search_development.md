# E10_search (development)

Round 2, stage B: on the best set-ups of stage A (E9; E16 for crop and dsads), does the formula search help, how much does it vary with the seed, and do automatic per-group transformations or the language-model start add anything? Development splits only.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| r1_abc | 0.1129 | 0.0025 | 3 |  | 282 |
| r1_autotf | 0.1075 |  | 1 |  | 4 |
| r1_autotf_abc | 0.1130 |  | 1 |  | 274 |
| r1_none | 0.1075 |  | 1 |  | 3 |
| r2_abc | 0.1142 | 0.0039 | 3 |  | 462 |
| r2_none | 0.1076 |  | 1 |  | 3 |
| r3_abc | 0.1152 | 0.0035 | 3 |  | 506 |
| r3_none | 0.1080 |  | 1 |  | 4 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| r1_abc | 0.1953 | 0.0112 | 3 |  | 608 |
| r1_autotf | 0.1710 |  | 1 |  | 72 |
| r1_autotf_abc | 0.1900 |  | 1 |  | 392 |
| r1_none | 0.1710 |  | 1 |  | 67 |
| r2_abc | 0.1889 | 0.0229 | 3 |  | 371 |
| r2_none | 0.1720 |  | 1 |  | 26 |
| r3_abc | 0.1875 | 0.0345 | 3 |  | 367 |
| r3_none | 0.1763 |  | 1 |  | 25 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| best_abc | 1.9305 | 0.0144 | 3 | 9.6 | 4 |
| best_none | 1.8451 |  | 1 | 13.8 | 1 |
| r1_abc | 1.9318 | 0.0159 | 3 | 5.3 | 3 |
| r1_autotf | 1.8565 |  | 1 | 7.0 | 2 |
| r1_autotf_abc | 1.9088 |  | 1 | 4.8 | 4 |
| r1_llm_abc | 1.9130 |  | 1 | 5.5 | 2 |
| r1_none | 1.8584 |  | 1 | 7.0 | 1 |
| r2_abc | 1.8884 | 0.0279 | 3 | 6.0 | 3 |
| r2_llm_abc | 1.9120 |  | 1 | 5.0 | 2 |
| r2_none | 1.8625 |  | 1 | 8.0 | 0 |
| r3_abc | 1.8863 | 0.0172 | 3 | 5.5 | 3 |
| r3_llm_abc | 1.9421 |  | 1 | 5.8 | 2 |
| r3_none | 1.8668 |  | 1 | 6.5 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| best_abc | 0.3447 | 0.0040 | 3 | 11.3 | 17 |
| best_none | 0.3372 |  | 1 | 19.5 | 0 |
| r1_abc | 0.3420 | 0.0029 | 3 | 8.6 | 13 |
| r1_autotf | 0.3518 |  | 1 | 8.2 | 3 |
| r1_autotf_abc | 0.3727 |  | 1 | 7.5 | 15 |
| r1_none | 0.3412 |  | 1 | 10.0 | 1 |
| r2_abc | 0.3460 | 0.0040 | 3 | 8.4 | 26 |
| r2_none | 0.3422 |  | 1 | 10.5 | 2 |
| r3_abc | 0.3478 | 0.0032 | 3 | 8.1 | 23 |
| r3_none | 0.3425 |  | 1 | 10.2 | 1 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| best_abc | 1.9045 | 0.0114 | 3 | 14.2 | 47 |
| best_none | 1.8931 |  | 1 | 19.0 | 7 |
| r1_abc | 2.5221 | 0.0051 | 3 | 9.8 | 27 |
| r1_autotf | 2.6616 |  | 1 | 13.8 | 12 |
| r1_autotf_abc | 2.5665 |  | 1 | 10.2 | 35 |
| r1_none | 2.5631 |  | 1 | 16.0 | 4 |
| r2_abc | 2.5259 | 0.0025 | 3 |  | 15 |
| r2_none | 2.5662 |  | 1 |  | 4 |
| r3_abc | 2.4957 | 0.0135 | 3 |  | 14 |
| r3_none | 2.5743 |  | 1 |  | 4 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| best_abc | 0.1859 | 0.0013 | 3 | 12.4 | 194 |
| best_none | 0.1888 |  | 1 | 19.0 | 3 |
| r1_abc | 0.1905 | 0.0002 | 3 | 9.5 | 103 |
| r1_autotf | 0.2009 |  | 1 | 11.8 | 14 |
| r1_autotf_abc | 0.1885 |  | 1 | 9.0 | 96 |
| r1_none | 0.1944 |  | 1 | 12.8 | 4 |
| r2_abc | 0.1891 | 0.0014 | 3 | 8.7 | 157 |
| r2_none | 0.1945 |  | 1 | 10.0 | 4 |
| r3_abc | 0.1922 | 0.0011 | 3 | 10.5 | 103 |
| r3_none | 0.1948 |  | 1 | 13.2 | 4 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| best_abc | 0.0605 | 0.0111 | 3 | 5.1 | 18 |
| best_llm_abc | 0.0549 |  | 1 | 5.2 | 16 |
| best_none | 0.0215 |  | 1 | 4.8 | 1 |
| r1_abc | 0.0402 | 0.0071 | 3 | 5.8 | 16 |
| r1_autotf | 0.0409 |  | 1 | 6.8 | 2 |
| r1_autotf_abc | 0.0381 |  | 1 | 7.0 | 18 |
| r1_llm_abc | 0.0409 |  | 1 | 5.8 | 18 |
| r1_none | 0.0330 |  | 1 | 5.0 | 1 |
| r2_abc | 0.0390 | 0.0033 | 3 | 5.2 | 17 |
| r2_llm_abc | 0.0423 |  | 1 | 5.8 | 17 |
| r2_none | 0.0330 |  | 1 | 5.0 | 0 |
| r3_abc | 0.0383 | 0.0025 | 3 | 4.2 | 17 |
| r3_llm_abc | 0.0342 |  | 1 | 4.8 | 19 |
| r3_none | 0.0330 |  | 1 | 5.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| best_abc | 0.4587 | 0.0433 | 3 | 6.1 | 12 |
| best_none | 0.8182 |  | 1 | 11.8 | 1 |
| r1_abc | 0.6585 | 0.0007 | 3 | 4.2 | 8 |
| r1_autotf | 0.6012 |  | 1 | 6.2 | 2 |
| r1_autotf_abc | 0.6819 |  | 1 | 4.0 | 10 |
| r1_llm_abc | 0.6575 |  | 1 | 3.5 | 8 |
| r1_none | 0.6853 |  | 1 | 5.5 | 0 |
| r2_abc | 0.6585 | 0.0007 | 3 | 4.2 | 8 |
| r2_llm_abc | 0.6575 |  | 1 | 3.5 | 8 |
| r2_none | 0.6853 |  | 1 | 5.5 | 0 |
| r3_abc | 0.6585 | 0.0007 | 3 | 4.2 | 8 |
| r3_llm_abc | 0.6575 |  | 1 | 3.5 | 8 |
| r3_none | 0.6853 |  | 1 | 5.5 | 0 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| r1_abc | 2.9382 | 0.0231 | 3 | 6.7 | 4 |
| r1_autotf | 2.9718 |  | 1 | 9.0 | 4 |
| r1_autotf_abc | 2.8924 |  | 1 | 6.5 | 7 |
| r1_llm_abc | 2.8888 |  | 1 | 6.8 | 4 |
| r1_none | 2.9144 |  | 1 | 8.2 | 1 |
| r2_abc | 2.9041 | 0.0135 | 3 | 6.7 | 4 |
| r2_llm_abc | 2.8813 |  | 1 | 6.5 | 4 |
| r2_none | 2.9303 |  | 1 | 7.8 | 1 |
| r3_abc | 2.9426 | 0.0392 | 3 | 6.5 | 4 |
| r3_llm_abc | 2.9398 |  | 1 | 6.5 | 3 |
| r3_none | 2.9551 |  | 1 | 9.2 | 0 |
