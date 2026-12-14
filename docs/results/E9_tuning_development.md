# E9_tuning (development)

Round 2, stage A: which IBA set-up is best for each task when the design choices are tuned jointly rather than one at a time? Every combination of predicate scaling, grouping (expert, one variable per group, or clustered by one of four methods), transformations, literal limit (fixed 2 or 3, or growing with the group's size) and the model on top (linear, LightGBM, XGBoost), without formula search, on the development splits only. The best few per task go on to stage B (E10: formula search, several seeds).

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 0.1408 |  | 1 |  | 7 |
| minmax.expert.L2.lgbm.raw_log | 0.1412 |  | 1 |  | 7 |
| minmax.expert.L2.linear.raw | 0.1724 |  | 1 |  | 1 |
| minmax.expert.L2.linear.raw_log | 0.1507 |  | 1 |  | 1 |
| minmax.expert.L2.xgb.raw | 0.2063 |  | 1 |  | 6 |
| minmax.expert.L2.xgb.raw_log | 0.2011 |  | 1 |  | 6 |
| minmax.expert.L3.lgbm.raw | 0.1475 |  | 1 |  | 7 |
| minmax.expert.L3.lgbm.raw_log | 0.1532 |  | 1 |  | 7 |
| minmax.expert.L3.linear.raw | 0.1652 |  | 1 |  | 1 |
| minmax.expert.L3.linear.raw_log | 0.1431 |  | 1 |  | 1 |
| minmax.expert.L3.xgb.raw | 0.2022 |  | 1 |  | 6 |
| minmax.expert.L3.xgb.raw_log | 0.2006 |  | 1 |  | 6 |
| minmax.expert.sqrt.lgbm.raw | 0.1408 |  | 1 |  | 7 |
| minmax.expert.sqrt.lgbm.raw_log | 0.1412 |  | 1 |  | 7 |
| minmax.expert.sqrt.linear.raw | 0.1724 |  | 1 |  | 1 |
| minmax.expert.sqrt.linear.raw_log | 0.1507 |  | 1 |  | 1 |
| minmax.expert.sqrt.xgb.raw | 0.2063 |  | 1 |  | 6 |
| minmax.expert.sqrt.xgb.raw_log | 0.2011 |  | 1 |  | 6 |
| minmax.hier.L2.lgbm.raw | 0.1347 |  | 1 |  | 9 |
| minmax.hier.L2.lgbm.raw_log | 0.1410 |  | 1 |  | 9 |
| minmax.hier.L2.linear.raw | 0.1743 |  | 1 |  | 1 |
| minmax.hier.L2.linear.raw_log | 0.1481 |  | 1 |  | 1 |
| minmax.hier.L2.xgb.raw | 0.1987 |  | 1 |  | 8 |
| minmax.hier.L2.xgb.raw_log | 0.2044 |  | 1 |  | 9 |
| minmax.hier.L3.lgbm.raw | 0.1390 |  | 1 |  | 9 |
| minmax.hier.L3.lgbm.raw_log | 0.1457 |  | 1 |  | 9 |
| minmax.hier.L3.linear.raw | 0.1697 |  | 1 |  | 1 |
| minmax.hier.L3.linear.raw_log | 0.1457 |  | 1 |  | 1 |
| minmax.hier.L3.xgb.raw | 0.2041 |  | 1 |  | 8 |
| minmax.hier.L3.xgb.raw_log | 0.2007 |  | 1 |  | 9 |
| minmax.hier.sqrt.lgbm.raw | 0.1390 |  | 1 |  | 9 |
| minmax.hier.sqrt.lgbm.raw_log | 0.1452 |  | 1 |  | 9 |
| minmax.hier.sqrt.linear.raw | 0.1697 |  | 1 |  | 1 |
| minmax.hier.sqrt.linear.raw_log | 0.1535 |  | 1 |  | 1 |
| minmax.hier.sqrt.xgb.raw | 0.2041 |  | 1 |  | 8 |
| minmax.hier.sqrt.xgb.raw_log | 0.2068 |  | 1 |  | 9 |
| minmax.kmeans.L2.lgbm.raw | 0.1419 |  | 1 |  | 14 |
| minmax.kmeans.L2.lgbm.raw_log | 0.1430 |  | 1 |  | 15 |
| minmax.kmeans.L2.linear.raw | 0.1593 |  | 1 |  | 2 |
| minmax.kmeans.L2.linear.raw_log | 0.1346 |  | 1 |  | 2 |
| minmax.kmeans.L2.xgb.raw | 0.2058 |  | 1 |  | 14 |
| minmax.kmeans.L2.xgb.raw_log | 0.2026 |  | 1 |  | 15 |
| minmax.kmeans.L3.lgbm.raw | 0.1415 |  | 1 |  | 14 |
| minmax.kmeans.L3.lgbm.raw_log | 0.1456 |  | 1 |  | 14 |
| minmax.kmeans.L3.linear.raw | 0.1585 |  | 1 |  | 2 |
| minmax.kmeans.L3.linear.raw_log | 0.1322 |  | 1 |  | 2 |
| minmax.kmeans.L3.xgb.raw | 0.2007 |  | 1 |  | 15 |
| minmax.kmeans.L3.xgb.raw_log | 0.1985 |  | 1 |  | 15 |
| minmax.kmeans.sqrt.lgbm.raw | 0.1419 |  | 1 |  | 14 |
| minmax.kmeans.sqrt.lgbm.raw_log | 0.1419 |  | 1 |  | 15 |
| minmax.kmeans.sqrt.linear.raw | 0.1593 |  | 1 |  | 1 |
| minmax.kmeans.sqrt.linear.raw_log | 0.1381 |  | 1 |  | 2 |
| minmax.kmeans.sqrt.xgb.raw | 0.2058 |  | 1 |  | 15 |
| minmax.kmeans.sqrt.xgb.raw_log | 0.2027 |  | 1 |  | 15 |
| minmax.singletons.L2.lgbm.raw | 0.1471 |  | 1 |  | 20 |
| minmax.singletons.L2.lgbm.raw_log | 0.1436 |  | 1 |  | 20 |
| minmax.singletons.L2.linear.raw | 0.1461 |  | 1 |  | 1 |
| minmax.singletons.L2.linear.raw_log | 0.1237 |  | 1 |  | 1 |
| minmax.singletons.L2.xgb.raw | 0.2049 |  | 1 |  | 21 |
| minmax.singletons.L2.xgb.raw_log | 0.2019 |  | 1 |  | 20 |
| minmax.singletons.L3.lgbm.raw | 0.1471 |  | 1 |  | 20 |
| minmax.singletons.L3.lgbm.raw_log | 0.1436 |  | 1 |  | 20 |
| minmax.singletons.L3.linear.raw | 0.1461 |  | 1 |  | 1 |
| minmax.singletons.L3.linear.raw_log | 0.1237 |  | 1 |  | 1 |
| minmax.singletons.L3.xgb.raw | 0.2049 |  | 1 |  | 21 |
| minmax.singletons.L3.xgb.raw_log | 0.2019 |  | 1 |  | 21 |
| minmax.singletons.sqrt.lgbm.raw | 0.1471 |  | 1 |  | 20 |
| minmax.singletons.sqrt.lgbm.raw_log | 0.1471 |  | 1 |  | 20 |
| minmax.singletons.sqrt.linear.raw | 0.1461 |  | 1 |  | 1 |
| minmax.singletons.sqrt.linear.raw_log | 0.1461 |  | 1 |  | 2 |
| minmax.singletons.sqrt.xgb.raw | 0.2049 |  | 1 |  | 22 |
| minmax.singletons.sqrt.xgb.raw_log | 0.2049 |  | 1 |  | 22 |
| minmax.spectral.L2.lgbm.raw | 0.1342 |  | 1 |  | 26 |
| minmax.spectral.L2.lgbm.raw_log | 0.1336 |  | 1 |  | 25 |
| minmax.spectral.L2.linear.raw | 0.1539 |  | 1 |  | 2 |
| minmax.spectral.L2.linear.raw_log | 0.1310 |  | 1 |  | 2 |
| minmax.spectral.L2.xgb.raw | 0.2008 |  | 1 |  | 29 |
| minmax.spectral.L2.xgb.raw_log | 0.2004 |  | 1 |  | 26 |
| minmax.spectral.L3.lgbm.raw | 0.1342 |  | 1 |  | 27 |
| minmax.spectral.L3.lgbm.raw_log | 0.1315 |  | 1 |  | 27 |
| minmax.spectral.L3.linear.raw | 0.1539 |  | 1 |  | 2 |
| minmax.spectral.L3.linear.raw_log | 0.1293 |  | 1 |  | 2 |
| minmax.spectral.L3.xgb.raw | 0.2008 |  | 1 |  | 30 |
| minmax.spectral.L3.xgb.raw_log | 0.1938 |  | 1 |  | 27 |
| minmax.spectral.sqrt.lgbm.raw | 0.1342 |  | 1 |  | 24 |
| minmax.spectral.sqrt.lgbm.raw_log | 0.1335 |  | 1 |  | 25 |
| minmax.spectral.sqrt.linear.raw | 0.1539 |  | 1 |  | 2 |
| minmax.spectral.sqrt.linear.raw_log | 0.1442 |  | 1 |  | 2 |
| minmax.spectral.sqrt.xgb.raw | 0.2008 |  | 1 |  | 28 |
| minmax.spectral.sqrt.xgb.raw_log | 0.2030 |  | 1 |  | 29 |
| minmax.varclus.L2.lgbm.raw | 0.1431 |  | 1 |  | 11 |
| minmax.varclus.L2.lgbm.raw_log | 0.1417 |  | 1 |  | 12 |
| minmax.varclus.L2.linear.raw | 0.1600 |  | 1 |  | 1 |
| minmax.varclus.L2.linear.raw_log | 0.1364 |  | 1 |  | 1 |
| minmax.varclus.L2.xgb.raw | 0.2031 |  | 1 |  | 15 |
| minmax.varclus.L2.xgb.raw_log | 0.1997 |  | 1 |  | 11 |
| minmax.varclus.L3.lgbm.raw | 0.1381 |  | 1 |  | 11 |
| minmax.varclus.L3.lgbm.raw_log | 0.1393 |  | 1 |  | 12 |
| minmax.varclus.L3.linear.raw | 0.1594 |  | 1 |  | 1 |
| minmax.varclus.L3.linear.raw_log | 0.1335 |  | 1 |  | 1 |
| minmax.varclus.L3.xgb.raw | 0.1996 |  | 1 |  | 15 |
| minmax.varclus.L3.xgb.raw_log | 0.2061 |  | 1 |  | 11 |
| minmax.varclus.sqrt.lgbm.raw | 0.1431 |  | 1 |  | 11 |
| minmax.varclus.sqrt.lgbm.raw_log | 0.1426 |  | 1 |  | 11 |
| minmax.varclus.sqrt.linear.raw | 0.1600 |  | 1 |  | 1 |
| minmax.varclus.sqrt.linear.raw_log | 0.1388 |  | 1 |  | 1 |
| minmax.varclus.sqrt.xgb.raw | 0.2031 |  | 1 |  | 15 |
| minmax.varclus.sqrt.xgb.raw_log | 0.1994 |  | 1 |  | 14 |
| rank.expert.L2.lgbm.raw | 0.1411 |  | 1 |  | 7 |
| rank.expert.L2.lgbm.raw_log | 0.1401 |  | 1 |  | 8 |
| rank.expert.L2.linear.raw | 0.2028 |  | 1 |  | 1 |
| rank.expert.L2.linear.raw_log | 0.1970 |  | 1 |  | 1 |
| rank.expert.L2.xgb.raw | 0.2045 |  | 1 |  | 6 |
| rank.expert.L2.xgb.raw_log | 0.2027 |  | 1 |  | 6 |
| rank.expert.L3.lgbm.raw | 0.1484 |  | 1 |  | 7 |
| rank.expert.L3.lgbm.raw_log | 0.1480 |  | 1 |  | 8 |
| rank.expert.L3.linear.raw | 0.2049 |  | 1 |  | 1 |
| rank.expert.L3.linear.raw_log | 0.1964 |  | 1 |  | 1 |
| rank.expert.L3.xgb.raw | 0.2038 |  | 1 |  | 6 |
| rank.expert.L3.xgb.raw_log | 0.2036 |  | 1 |  | 7 |
| rank.expert.sqrt.lgbm.raw | 0.1411 |  | 1 |  | 7 |
| rank.expert.sqrt.lgbm.raw_log | 0.1401 |  | 1 |  | 8 |
| rank.expert.sqrt.linear.raw | 0.2028 |  | 1 |  | 1 |
| rank.expert.sqrt.linear.raw_log | 0.1970 |  | 1 |  | 1 |
| rank.expert.sqrt.xgb.raw | 0.2045 |  | 1 |  | 6 |
| rank.expert.sqrt.xgb.raw_log | 0.2027 |  | 1 |  | 6 |
| rank.hier.L2.lgbm.raw | 0.1457 |  | 1 |  | 9 |
| rank.hier.L2.lgbm.raw_log | 0.1427 |  | 1 |  | 9 |
| rank.hier.L2.linear.raw | 0.2015 |  | 1 |  | 1 |
| rank.hier.L2.linear.raw_log | 0.1931 |  | 1 |  | 1 |
| rank.hier.L2.xgb.raw | 0.2087 |  | 1 |  | 8 |
| rank.hier.L2.xgb.raw_log | 0.2062 |  | 1 |  | 9 |
| rank.hier.L3.lgbm.raw | 0.1407 |  | 1 |  | 9 |
| rank.hier.L3.lgbm.raw_log | 0.1386 |  | 1 |  | 10 |
| rank.hier.L3.linear.raw | 0.1996 |  | 1 |  | 1 |
| rank.hier.L3.linear.raw_log | 0.1897 |  | 1 |  | 2 |
| rank.hier.L3.xgb.raw | 0.1998 |  | 1 |  | 9 |
| rank.hier.L3.xgb.raw_log | 0.1995 |  | 1 |  | 9 |
| rank.hier.sqrt.lgbm.raw | 0.1407 |  | 1 |  | 9 |
| rank.hier.sqrt.lgbm.raw_log | 0.1398 |  | 1 |  | 10 |
| rank.hier.sqrt.linear.raw | 0.1996 |  | 1 |  | 1 |
| rank.hier.sqrt.linear.raw_log | 0.1967 |  | 1 |  | 1 |
| rank.hier.sqrt.xgb.raw | 0.1998 |  | 1 |  | 8 |
| rank.hier.sqrt.xgb.raw_log | 0.2007 |  | 1 |  | 9 |
| rank.kmeans.L2.lgbm.raw | 0.1441 |  | 1 |  | 16 |
| rank.kmeans.L2.lgbm.raw_log | 0.1433 |  | 1 |  | 17 |
| rank.kmeans.L2.linear.raw | 0.1935 |  | 1 |  | 2 |
| rank.kmeans.L2.linear.raw_log | 0.1857 |  | 1 |  | 2 |
| rank.kmeans.L2.xgb.raw | 0.2069 |  | 1 |  | 16 |
| rank.kmeans.L2.xgb.raw_log | 0.2048 |  | 1 |  | 18 |
| rank.kmeans.L3.lgbm.raw | 0.1436 |  | 1 |  | 16 |
| rank.kmeans.L3.lgbm.raw_log | 0.1355 |  | 1 |  | 17 |
| rank.kmeans.L3.linear.raw | 0.1951 |  | 1 |  | 2 |
| rank.kmeans.L3.linear.raw_log | 0.1754 |  | 1 |  | 2 |
| rank.kmeans.L3.xgb.raw | 0.2046 |  | 1 |  | 16 |
| rank.kmeans.L3.xgb.raw_log | 0.2006 |  | 1 |  | 15 |
| rank.kmeans.sqrt.lgbm.raw | 0.1441 |  | 1 |  | 15 |
| rank.kmeans.sqrt.lgbm.raw_log | 0.1441 |  | 1 |  | 16 |
| rank.kmeans.sqrt.linear.raw | 0.1935 |  | 1 |  | 2 |
| rank.kmeans.sqrt.linear.raw_log | 0.1876 |  | 1 |  | 2 |
| rank.kmeans.sqrt.xgb.raw | 0.2069 |  | 1 |  | 17 |
| rank.kmeans.sqrt.xgb.raw_log | 0.2058 |  | 1 |  | 17 |
| rank.singletons.L2.lgbm.raw | 0.1461 |  | 1 |  | 20 |
| rank.singletons.L2.lgbm.raw_log | 0.1485 |  | 1 |  | 20 |
| rank.singletons.L2.linear.raw | 0.1742 |  | 1 |  | 1 |
| rank.singletons.L2.linear.raw_log | 0.1509 |  | 1 |  | 1 |
| rank.singletons.L2.xgb.raw | 0.2049 |  | 1 |  | 20 |
| rank.singletons.L2.xgb.raw_log | 0.2070 |  | 1 |  | 21 |
| rank.singletons.L3.lgbm.raw | 0.1461 |  | 1 |  | 20 |
| rank.singletons.L3.lgbm.raw_log | 0.1485 |  | 1 |  | 20 |
| rank.singletons.L3.linear.raw | 0.1742 |  | 1 |  | 1 |
| rank.singletons.L3.linear.raw_log | 0.1509 |  | 1 |  | 1 |
| rank.singletons.L3.xgb.raw | 0.2049 |  | 1 |  | 21 |
| rank.singletons.L3.xgb.raw_log | 0.2070 |  | 1 |  | 21 |
| rank.singletons.sqrt.lgbm.raw | 0.1461 |  | 1 |  | 20 |
| rank.singletons.sqrt.lgbm.raw_log | 0.1461 |  | 1 |  | 20 |
| rank.singletons.sqrt.linear.raw | 0.1742 |  | 1 |  | 1 |
| rank.singletons.sqrt.linear.raw_log | 0.1742 |  | 1 |  | 2 |
| rank.singletons.sqrt.xgb.raw | 0.2049 |  | 1 |  | 21 |
| rank.singletons.sqrt.xgb.raw_log | 0.2049 |  | 1 |  | 21 |
| rank.spectral.L2.lgbm.raw | 0.1330 |  | 1 |  | 28 |
| rank.spectral.L2.lgbm.raw_log | 0.1321 |  | 1 |  | 30 |
| rank.spectral.L2.linear.raw | 0.1820 |  | 1 |  | 3 |
| rank.spectral.L2.linear.raw_log | 0.1586 |  | 1 |  | 3 |
| rank.spectral.L2.xgb.raw | 0.2055 |  | 1 |  | 30 |
| rank.spectral.L2.xgb.raw_log | 0.2013 |  | 1 |  | 30 |
| rank.spectral.L3.lgbm.raw | 0.1330 |  | 1 |  | 30 |
| rank.spectral.L3.lgbm.raw_log | 0.1304 |  | 1 |  | 28 |
| rank.spectral.L3.linear.raw | 0.1820 |  | 1 |  | 2 |
| rank.spectral.L3.linear.raw_log | 0.1552 |  | 1 |  | 2 |
| rank.spectral.L3.xgb.raw | 0.2055 |  | 1 |  | 33 |
| rank.spectral.L3.xgb.raw_log | 0.2028 |  | 1 |  | 32 |
| rank.spectral.sqrt.lgbm.raw | 0.1330 |  | 1 |  | 37 |
| rank.spectral.sqrt.lgbm.raw_log | 0.1356 |  | 1 |  | 37 |
| rank.spectral.sqrt.linear.raw | 0.1820 |  | 1 |  | 2 |
| rank.spectral.sqrt.linear.raw_log | 0.1768 |  | 1 |  | 3 |
| rank.spectral.sqrt.xgb.raw | 0.2055 |  | 1 |  | 29 |
| rank.spectral.sqrt.xgb.raw_log | 0.2053 |  | 1 |  | 30 |
| rank.varclus.L2.lgbm.raw | 0.1453 |  | 1 |  | 11 |
| rank.varclus.L2.lgbm.raw_log | 0.1445 |  | 1 |  | 12 |
| rank.varclus.L2.linear.raw | 0.1935 |  | 1 |  | 1 |
| rank.varclus.L2.linear.raw_log | 0.1786 |  | 1 |  | 1 |
| rank.varclus.L2.xgb.raw | 0.2079 |  | 1 |  | 14 |
| rank.varclus.L2.xgb.raw_log | 0.2041 |  | 1 |  | 11 |
| rank.varclus.L3.lgbm.raw | 0.1407 |  | 1 |  | 12 |
| rank.varclus.L3.lgbm.raw_log | 0.1413 |  | 1 |  | 12 |
| rank.varclus.L3.linear.raw | 0.1930 |  | 1 |  | 1 |
| rank.varclus.L3.linear.raw_log | 0.1719 |  | 1 |  | 2 |
| rank.varclus.L3.xgb.raw | 0.2054 |  | 1 |  | 14 |
| rank.varclus.L3.xgb.raw_log | 0.2047 |  | 1 |  | 11 |
| rank.varclus.sqrt.lgbm.raw | 0.1453 |  | 1 |  | 11 |
| rank.varclus.sqrt.lgbm.raw_log | 0.1461 |  | 1 |  | 12 |
| rank.varclus.sqrt.linear.raw | 0.1935 |  | 1 |  | 1 |
| rank.varclus.sqrt.linear.raw_log | 0.1841 |  | 1 |  | 1 |
| rank.varclus.sqrt.xgb.raw | 0.2079 |  | 1 |  | 14 |
| rank.varclus.sqrt.xgb.raw_log | 0.2050 |  | 1 |  | 14 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.pca | 0.4402 |  | 1 |  | 64 |
| minmax.expert.L2.lgbm.proto | 0.4616 |  | 1 |  | 64 |
| minmax.expert.L2.linear.pca | 0.2480 |  | 1 |  | 11 |
| minmax.expert.L2.linear.proto | 0.2451 |  | 1 |  | 11 |
| minmax.expert.L2.xgb.pca | 0.4299 |  | 1 |  | 83 |
| minmax.expert.L2.xgb.proto | 0.4430 |  | 1 |  | 83 |
| minmax.expert.L3.lgbm.pca | 0.4528 |  | 1 |  | 66 |
| minmax.expert.L3.lgbm.proto | 0.4655 |  | 1 |  | 66 |
| minmax.expert.L3.linear.pca | 0.2276 |  | 1 |  | 14 |
| minmax.expert.L3.linear.proto | 0.2236 |  | 1 |  | 14 |
| minmax.expert.L3.xgb.pca | 0.4042 |  | 1 |  | 86 |
| minmax.expert.L3.xgb.proto | 0.4129 |  | 1 |  | 86 |
| minmax.expert.sqrt.lgbm.pca | 0.4536 |  | 1 |  | 67 |
| minmax.expert.sqrt.lgbm.proto | 0.4610 |  | 1 |  | 66 |
| minmax.expert.sqrt.linear.pca | 0.2260 |  | 1 |  | 14 |
| minmax.expert.sqrt.linear.proto | 0.2181 |  | 1 |  | 14 |
| minmax.expert.sqrt.xgb.pca | 0.4071 |  | 1 |  | 86 |
| minmax.expert.sqrt.xgb.proto | 0.4110 |  | 1 |  | 86 |
| minmax.hier.L2.lgbm.pca | 0.4441 |  | 1 |  | 103 |
| minmax.hier.L2.lgbm.proto | 0.4501 |  | 1 |  | 103 |
| minmax.hier.L2.linear.pca | 0.3887 |  | 1 |  | 11 |
| minmax.hier.L2.linear.proto | 0.3651 |  | 1 |  | 11 |
| minmax.hier.L2.xgb.pca | 0.4811 |  | 1 |  | 137 |
| minmax.hier.L2.xgb.proto | 0.4928 |  | 1 |  | 139 |
| minmax.hier.L3.lgbm.pca | 0.4473 |  | 1 |  | 106 |
| minmax.hier.L3.lgbm.proto | 0.4485 |  | 1 |  | 105 |
| minmax.hier.L3.linear.pca | 0.3414 |  | 1 |  | 13 |
| minmax.hier.L3.linear.proto | 0.3019 |  | 1 |  | 13 |
| minmax.hier.L3.xgb.pca | 0.4617 |  | 1 |  | 139 |
| minmax.hier.L3.xgb.proto | 0.4689 |  | 1 |  | 138 |
| minmax.hier.sqrt.lgbm.pca | 0.4142 |  | 1 |  | 105 |
| minmax.hier.sqrt.lgbm.proto | 0.4287 |  | 1 |  | 105 |
| minmax.hier.sqrt.linear.pca | 0.3823 |  | 1 |  | 12 |
| minmax.hier.sqrt.linear.proto | 0.3478 |  | 1 |  | 13 |
| minmax.hier.sqrt.xgb.pca | 0.4710 |  | 1 |  | 139 |
| minmax.hier.sqrt.xgb.proto | 0.4766 |  | 1 |  | 139 |
| minmax.kmeans.L2.lgbm.pca | 0.4896 |  | 1 |  | 86 |
| minmax.kmeans.L2.lgbm.proto | 0.5028 |  | 1 |  | 85 |
| minmax.kmeans.L2.linear.pca | 0.4311 |  | 1 |  | 11 |
| minmax.kmeans.L2.linear.proto | 0.3865 |  | 1 |  | 11 |
| minmax.kmeans.L2.xgb.pca | 0.5195 |  | 1 |  | 106 |
| minmax.kmeans.L2.xgb.proto | 0.5267 |  | 1 |  | 107 |
| minmax.kmeans.L3.lgbm.pca | 0.4420 |  | 1 |  | 88 |
| minmax.kmeans.L3.lgbm.proto | 0.4560 |  | 1 |  | 88 |
| minmax.kmeans.L3.linear.pca | 0.4167 |  | 1 |  | 14 |
| minmax.kmeans.L3.linear.proto | 0.3488 |  | 1 |  | 14 |
| minmax.kmeans.L3.xgb.pca | 0.4961 |  | 1 |  | 108 |
| minmax.kmeans.L3.xgb.proto | 0.5006 |  | 1 |  | 108 |
| minmax.kmeans.sqrt.lgbm.pca | 0.4461 |  | 1 |  | 87 |
| minmax.kmeans.sqrt.lgbm.proto | 0.4557 |  | 1 |  | 87 |
| minmax.kmeans.sqrt.linear.pca | 0.4374 |  | 1 |  | 13 |
| minmax.kmeans.sqrt.linear.proto | 0.3905 |  | 1 |  | 13 |
| minmax.kmeans.sqrt.xgb.pca | 0.4808 |  | 1 |  | 103 |
| minmax.kmeans.sqrt.xgb.proto | 0.4908 |  | 1 |  | 104 |
| minmax.spectral.L2.lgbm.pca | 0.4501 |  | 1 |  | 94 |
| minmax.spectral.L2.lgbm.proto | 0.4532 |  | 1 |  | 93 |
| minmax.spectral.L2.linear.pca | 0.3801 |  | 1 |  | 11 |
| minmax.spectral.L2.linear.proto | 0.3562 |  | 1 |  | 11 |
| minmax.spectral.L2.xgb.pca | 0.4825 |  | 1 |  | 123 |
| minmax.spectral.L2.xgb.proto | 0.4944 |  | 1 |  | 122 |
| minmax.spectral.L3.lgbm.pca | 0.3862 |  | 1 |  | 95 |
| minmax.spectral.L3.lgbm.proto | 0.4118 |  | 1 |  | 95 |
| minmax.spectral.L3.linear.pca | 0.3978 |  | 1 |  | 13 |
| minmax.spectral.L3.linear.proto | 0.3532 |  | 1 |  | 14 |
| minmax.spectral.L3.xgb.pca | 0.4423 |  | 1 |  | 124 |
| minmax.spectral.L3.xgb.proto | 0.4529 |  | 1 |  | 124 |
| minmax.spectral.sqrt.lgbm.pca | 0.4122 |  | 1 |  | 94 |
| minmax.spectral.sqrt.lgbm.proto | 0.4199 |  | 1 |  | 94 |
| minmax.spectral.sqrt.linear.pca | 0.3995 |  | 1 |  | 13 |
| minmax.spectral.sqrt.linear.proto | 0.3687 |  | 1 |  | 13 |
| minmax.spectral.sqrt.xgb.pca | 0.4664 |  | 1 |  | 124 |
| minmax.spectral.sqrt.xgb.proto | 0.4808 |  | 1 |  | 124 |
| minmax.varclus.L2.lgbm.pca | 0.4435 |  | 1 |  | 103 |
| minmax.varclus.L2.lgbm.proto | 0.4569 |  | 1 |  | 103 |
| minmax.varclus.L2.linear.pca | 0.3618 |  | 1 |  | 11 |
| minmax.varclus.L2.linear.proto | 0.3633 |  | 1 |  | 12 |
| minmax.varclus.L2.xgb.pca | 0.5260 |  | 1 |  | 136 |
| minmax.varclus.L2.xgb.proto | 0.5320 |  | 1 |  | 136 |
| minmax.varclus.L3.lgbm.pca | 0.4196 |  | 1 |  | 104 |
| minmax.varclus.L3.lgbm.proto | 0.4273 |  | 1 |  | 104 |
| minmax.varclus.L3.linear.pca | 0.3355 |  | 1 |  | 14 |
| minmax.varclus.L3.linear.proto | 0.3431 |  | 1 |  | 14 |
| minmax.varclus.L3.xgb.pca | 0.4736 |  | 1 |  | 137 |
| minmax.varclus.L3.xgb.proto | 0.4784 |  | 1 |  | 137 |
| minmax.varclus.sqrt.lgbm.pca | 0.4098 |  | 1 |  | 100 |
| minmax.varclus.sqrt.lgbm.proto | 0.4086 |  | 1 |  | 101 |
| minmax.varclus.sqrt.linear.pca | 0.3611 |  | 1 |  | 13 |
| minmax.varclus.sqrt.linear.proto | 0.3643 |  | 1 |  | 13 |
| minmax.varclus.sqrt.xgb.pca | 0.4601 |  | 1 |  | 128 |
| minmax.varclus.sqrt.xgb.proto | 0.4675 |  | 1 |  | 128 |
| rank.expert.L2.lgbm.pca | 0.3855 |  | 1 |  | 64 |
| rank.expert.L2.lgbm.proto | 0.3797 |  | 1 |  | 64 |
| rank.expert.L2.linear.pca | 0.2671 |  | 1 |  | 11 |
| rank.expert.L2.linear.proto | 0.2741 |  | 1 |  | 11 |
| rank.expert.L2.xgb.pca | 0.4672 |  | 1 |  | 77 |
| rank.expert.L2.xgb.proto | 0.4563 |  | 1 |  | 77 |
| rank.expert.L3.lgbm.pca | 0.3818 |  | 1 |  | 66 |
| rank.expert.L3.lgbm.proto | 0.3938 |  | 1 |  | 66 |
| rank.expert.L3.linear.pca | 0.2683 |  | 1 |  | 14 |
| rank.expert.L3.linear.proto | 0.2620 |  | 1 |  | 14 |
| rank.expert.L3.xgb.pca | 0.4654 |  | 1 |  | 78 |
| rank.expert.L3.xgb.proto | 0.4682 |  | 1 |  | 78 |
| rank.expert.sqrt.lgbm.pca | 0.3815 |  | 1 |  | 66 |
| rank.expert.sqrt.lgbm.proto | 0.3910 |  | 1 |  | 66 |
| rank.expert.sqrt.linear.pca | 0.2617 |  | 1 |  | 14 |
| rank.expert.sqrt.linear.proto | 0.2602 |  | 1 |  | 14 |
| rank.expert.sqrt.xgb.pca | 0.4609 |  | 1 |  | 112 |
| rank.expert.sqrt.xgb.proto | 0.4669 |  | 1 |  | 111 |
| rank.hier.L2.lgbm.pca | 0.3236 |  | 1 |  | 104 |
| rank.hier.L2.lgbm.proto | 0.3402 |  | 1 |  | 103 |
| rank.hier.L2.linear.pca | 0.2553 |  | 1 |  | 11 |
| rank.hier.L2.linear.proto | 0.2665 |  | 1 |  | 11 |
| rank.hier.L2.xgb.pca | 0.4251 |  | 1 |  | 231 |
| rank.hier.L2.xgb.proto | 0.4317 |  | 1 |  | 233 |
| rank.hier.L3.lgbm.pca | 0.3366 |  | 1 |  | 103 |
| rank.hier.L3.lgbm.proto | 0.3440 |  | 1 |  | 103 |
| rank.hier.L3.linear.pca | 0.2855 |  | 1 |  | 13 |
| rank.hier.L3.linear.proto | 0.2931 |  | 1 |  | 13 |
| rank.hier.L3.xgb.pca | 0.4352 |  | 1 |  | 210 |
| rank.hier.L3.xgb.proto | 0.4396 |  | 1 |  | 215 |
| rank.hier.sqrt.lgbm.pca | 0.3578 |  | 1 |  | 104 |
| rank.hier.sqrt.lgbm.proto | 0.3549 |  | 1 |  | 105 |
| rank.hier.sqrt.linear.pca | 0.2846 |  | 1 |  | 13 |
| rank.hier.sqrt.linear.proto | 0.2826 |  | 1 |  | 13 |
| rank.hier.sqrt.xgb.pca | 0.4778 |  | 1 |  | 221 |
| rank.hier.sqrt.xgb.proto | 0.4829 |  | 1 |  | 207 |
| rank.kmeans.L2.lgbm.pca | 0.3494 |  | 1 |  | 86 |
| rank.kmeans.L2.lgbm.proto | 0.3666 |  | 1 |  | 86 |
| rank.kmeans.L2.linear.pca | 0.2719 |  | 1 |  | 11 |
| rank.kmeans.L2.linear.proto | 0.2819 |  | 1 |  | 11 |
| rank.kmeans.L2.xgb.pca | 0.4367 |  | 1 |  | 106 |
| rank.kmeans.L2.xgb.proto | 0.4563 |  | 1 |  | 106 |
| rank.kmeans.L3.lgbm.pca | 0.3651 |  | 1 |  | 88 |
| rank.kmeans.L3.lgbm.proto | 0.3616 |  | 1 |  | 88 |
| rank.kmeans.L3.linear.pca | 0.3180 |  | 1 |  | 14 |
| rank.kmeans.L3.linear.proto | 0.3360 |  | 1 |  | 14 |
| rank.kmeans.L3.xgb.pca | 0.4183 |  | 1 |  | 108 |
| rank.kmeans.L3.xgb.proto | 0.4162 |  | 1 |  | 108 |
| rank.kmeans.sqrt.lgbm.pca | 0.3636 |  | 1 |  | 87 |
| rank.kmeans.sqrt.lgbm.proto | 0.3721 |  | 1 |  | 87 |
| rank.kmeans.sqrt.linear.pca | 0.3078 |  | 1 |  | 13 |
| rank.kmeans.sqrt.linear.proto | 0.3227 |  | 1 |  | 14 |
| rank.kmeans.sqrt.xgb.pca | 0.4298 |  | 1 |  | 108 |
| rank.kmeans.sqrt.xgb.proto | 0.4394 |  | 1 |  | 108 |
| rank.spectral.L2.lgbm.pca | 0.3283 |  | 1 |  | 94 |
| rank.spectral.L2.lgbm.proto | 0.3358 |  | 1 |  | 94 |
| rank.spectral.L2.linear.pca | 0.2881 |  | 1 |  | 11 |
| rank.spectral.L2.linear.proto | 0.2990 |  | 1 |  | 11 |
| rank.spectral.L2.xgb.pca | 0.4087 |  | 1 |  | 122 |
| rank.spectral.L2.xgb.proto | 0.4277 |  | 1 |  | 122 |
| rank.spectral.L3.lgbm.pca | 0.3956 |  | 1 |  | 95 |
| rank.spectral.L3.lgbm.proto | 0.3981 |  | 1 |  | 95 |
| rank.spectral.L3.linear.pca | 0.3363 |  | 1 |  | 14 |
| rank.spectral.L3.linear.proto | 0.3394 |  | 1 |  | 14 |
| rank.spectral.L3.xgb.pca | 0.4365 |  | 1 |  | 124 |
| rank.spectral.L3.xgb.proto | 0.4413 |  | 1 |  | 124 |
| rank.spectral.sqrt.lgbm.pca | 0.3564 |  | 1 |  | 96 |
| rank.spectral.sqrt.lgbm.proto | 0.3608 |  | 1 |  | 95 |
| rank.spectral.sqrt.linear.pca | 0.3117 |  | 1 |  | 13 |
| rank.spectral.sqrt.linear.proto | 0.3252 |  | 1 |  | 13 |
| rank.spectral.sqrt.xgb.pca | 0.4530 |  | 1 |  | 124 |
| rank.spectral.sqrt.xgb.proto | 0.4562 |  | 1 |  | 124 |
| rank.varclus.L2.lgbm.pca | 0.5272 |  | 1 |  | 104 |
| rank.varclus.L2.lgbm.proto | 0.5579 |  | 1 |  | 104 |
| rank.varclus.L2.linear.pca | 0.3016 |  | 1 |  | 11 |
| rank.varclus.L2.linear.proto | 0.2803 |  | 1 |  | 11 |
| rank.varclus.L2.xgb.pca | 0.5492 |  | 1 |  | 199 |
| rank.varclus.L2.xgb.proto | 0.5893 |  | 1 |  | 190 |
| rank.varclus.L3.lgbm.pca | 0.4410 |  | 1 |  | 104 |
| rank.varclus.L3.lgbm.proto | 0.4432 |  | 1 |  | 104 |
| rank.varclus.L3.linear.pca | 0.3161 |  | 1 |  | 13 |
| rank.varclus.L3.linear.proto | 0.3077 |  | 1 |  | 14 |
| rank.varclus.L3.xgb.pca | 0.4749 |  | 1 |  | 242 |
| rank.varclus.L3.xgb.proto | 0.4772 |  | 1 |  | 247 |
| rank.varclus.sqrt.lgbm.pca | 0.4686 |  | 1 |  | 104 |
| rank.varclus.sqrt.lgbm.proto | 0.4740 |  | 1 |  | 104 |
| rank.varclus.sqrt.linear.pca | 0.2904 |  | 1 |  | 13 |
| rank.varclus.sqrt.linear.proto | 0.2802 |  | 1 |  | 13 |
| rank.varclus.sqrt.xgb.pca | 0.5003 |  | 1 |  | 249 |
| rank.varclus.sqrt.xgb.proto | 0.5064 |  | 1 |  | 256 |

## ett_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 2.1948 |  | 1 | 5.0 | 1 |
| minmax.expert.L2.lgbm.raw_diff | 2.0578 |  | 1 | 7.0 | 1 |
| minmax.expert.L2.lgbm.raw_diff_z | 1.8796 |  | 1 | 8.0 | 1 |
| minmax.expert.L2.linear.raw | 1.9613 |  | 1 | 5.0 | 0 |
| minmax.expert.L2.linear.raw_diff | 1.9112 |  | 1 | 7.0 | 0 |
| minmax.expert.L2.linear.raw_diff_z | 1.8625 |  | 1 | 8.0 | 0 |
| minmax.expert.L2.xgb.raw | 2.1128 |  | 1 | 5.0 | 1 |
| minmax.expert.L2.xgb.raw_diff | 2.0317 |  | 1 | 7.0 | 1 |
| minmax.expert.L2.xgb.raw_diff_z | 1.8855 |  | 1 | 8.0 | 1 |
| minmax.expert.L3.lgbm.raw | 2.1948 |  | 1 | 5.0 | 1 |
| minmax.expert.L3.lgbm.raw_diff | 2.0578 |  | 1 | 7.0 | 1 |
| minmax.expert.L3.lgbm.raw_diff_z | 1.8827 |  | 1 | 8.8 | 1 |
| minmax.expert.L3.linear.raw | 1.9613 |  | 1 | 5.0 | 0 |
| minmax.expert.L3.linear.raw_diff | 1.9112 |  | 1 | 7.0 | 0 |
| minmax.expert.L3.linear.raw_diff_z | 1.8684 |  | 1 | 8.8 | 1 |
| minmax.expert.L3.xgb.raw | 2.1128 |  | 1 | 5.0 | 0 |
| minmax.expert.L3.xgb.raw_diff | 2.0317 |  | 1 | 7.0 | 1 |
| minmax.expert.L3.xgb.raw_diff_z | 1.8810 |  | 1 | 8.8 | 1 |
| minmax.expert.sqrt.lgbm.raw | 2.1948 |  | 1 | 5.0 | 1 |
| minmax.expert.sqrt.lgbm.raw_diff | 2.0578 |  | 1 | 7.0 | 1 |
| minmax.expert.sqrt.lgbm.raw_diff_z | 1.8817 |  | 1 | 7.0 | 1 |
| minmax.expert.sqrt.linear.raw | 1.9613 |  | 1 | 5.0 | 0 |
| minmax.expert.sqrt.linear.raw_diff | 1.9112 |  | 1 | 7.0 | 0 |
| minmax.expert.sqrt.linear.raw_diff_z | 1.8584 |  | 1 | 7.0 | 0 |
| minmax.expert.sqrt.xgb.raw | 2.1128 |  | 1 | 5.0 | 0 |
| minmax.expert.sqrt.xgb.raw_diff | 2.0317 |  | 1 | 7.0 | 1 |
| minmax.expert.sqrt.xgb.raw_diff_z | 1.8821 |  | 1 | 7.0 | 1 |
| minmax.hier.L2.lgbm.raw | 2.2380 |  | 1 | 7.0 | 1 |
| minmax.hier.L2.lgbm.raw_diff | 2.1416 |  | 1 | 9.0 | 1 |
| minmax.hier.L2.lgbm.raw_diff_z | 1.8886 |  | 1 | 8.8 | 1 |
| minmax.hier.L2.linear.raw | 1.9395 |  | 1 | 7.0 | 0 |
| minmax.hier.L2.linear.raw_diff | 1.9243 |  | 1 | 9.0 | 0 |
| minmax.hier.L2.linear.raw_diff_z | 1.8965 |  | 1 | 8.8 | 0 |
| minmax.hier.L2.xgb.raw | 2.2170 |  | 1 | 7.0 | 1 |
| minmax.hier.L2.xgb.raw_diff | 2.0990 |  | 1 | 9.0 | 1 |
| minmax.hier.L2.xgb.raw_diff_z | 1.8819 |  | 1 | 8.8 | 1 |
| minmax.hier.L3.lgbm.raw | 2.2380 |  | 1 | 7.0 | 1 |
| minmax.hier.L3.lgbm.raw_diff | 2.1416 |  | 1 | 9.0 | 1 |
| minmax.hier.L3.lgbm.raw_diff_z | 1.8791 |  | 1 | 9.5 | 1 |
| minmax.hier.L3.linear.raw | 1.9395 |  | 1 | 7.0 | 0 |
| minmax.hier.L3.linear.raw_diff | 1.9243 |  | 1 | 9.0 | 0 |
| minmax.hier.L3.linear.raw_diff_z | 1.8936 |  | 1 | 9.5 | 1 |
| minmax.hier.L3.xgb.raw | 2.2170 |  | 1 | 7.0 | 1 |
| minmax.hier.L3.xgb.raw_diff | 2.0990 |  | 1 | 9.0 | 1 |
| minmax.hier.L3.xgb.raw_diff_z | 1.8691 |  | 1 | 9.5 | 1 |
| minmax.hier.sqrt.lgbm.raw | 2.2380 |  | 1 | 7.0 | 1 |
| minmax.hier.sqrt.lgbm.raw_diff | 2.0422 |  | 1 | 8.5 | 1 |
| minmax.hier.sqrt.lgbm.raw_diff_z | 1.9015 |  | 1 | 8.2 | 1 |
| minmax.hier.sqrt.linear.raw | 1.9395 |  | 1 | 7.0 | 0 |
| minmax.hier.sqrt.linear.raw_diff | 1.9232 |  | 1 | 8.5 | 0 |
| minmax.hier.sqrt.linear.raw_diff_z | 1.8975 |  | 1 | 8.2 | 0 |
| minmax.hier.sqrt.xgb.raw | 2.2170 |  | 1 | 7.0 | 1 |
| minmax.hier.sqrt.xgb.raw_diff | 2.0762 |  | 1 | 8.5 | 1 |
| minmax.hier.sqrt.xgb.raw_diff_z | 1.8864 |  | 1 | 8.2 | 1 |
| minmax.kmeans.L2.lgbm.raw | 2.2212 |  | 1 | 7.5 | 1 |
| minmax.kmeans.L2.lgbm.raw_diff | 2.1269 |  | 1 | 9.5 | 2 |
| minmax.kmeans.L2.lgbm.raw_diff_z | 1.8863 |  | 1 | 9.2 | 2 |
| minmax.kmeans.L2.linear.raw | 1.9405 |  | 1 | 7.5 | 1 |
| minmax.kmeans.L2.linear.raw_diff | 1.9189 |  | 1 | 9.5 | 1 |
| minmax.kmeans.L2.linear.raw_diff_z | 1.8931 |  | 1 | 9.2 | 1 |
| minmax.kmeans.L2.xgb.raw | 2.2372 |  | 1 | 7.5 | 2 |
| minmax.kmeans.L2.xgb.raw_diff | 2.0899 |  | 1 | 9.5 | 1 |
| minmax.kmeans.L2.xgb.raw_diff_z | 1.8793 |  | 1 | 9.2 | 2 |
| minmax.kmeans.L3.lgbm.raw | 2.2212 |  | 1 | 7.5 | 2 |
| minmax.kmeans.L3.lgbm.raw_diff | 2.1269 |  | 1 | 9.5 | 2 |
| minmax.kmeans.L3.lgbm.raw_diff_z | 1.8782 |  | 1 | 10.0 | 2 |
| minmax.kmeans.L3.linear.raw | 1.9405 |  | 1 | 7.5 | 1 |
| minmax.kmeans.L3.linear.raw_diff | 1.9189 |  | 1 | 9.5 | 1 |
| minmax.kmeans.L3.linear.raw_diff_z | 1.8902 |  | 1 | 10.0 | 1 |
| minmax.kmeans.L3.xgb.raw | 2.2372 |  | 1 | 7.5 | 1 |
| minmax.kmeans.L3.xgb.raw_diff | 2.0899 |  | 1 | 9.5 | 2 |
| minmax.kmeans.L3.xgb.raw_diff_z | 1.8665 |  | 1 | 10.0 | 2 |
| minmax.kmeans.sqrt.lgbm.raw | 2.2212 |  | 1 | 7.5 | 1 |
| minmax.kmeans.sqrt.lgbm.raw_diff | 2.0420 |  | 1 | 9.0 | 1 |
| minmax.kmeans.sqrt.lgbm.raw_diff_z | 1.8959 |  | 1 | 8.8 | 2 |
| minmax.kmeans.sqrt.linear.raw | 1.9405 |  | 1 | 7.5 | 1 |
| minmax.kmeans.sqrt.linear.raw_diff | 1.9180 |  | 1 | 9.0 | 1 |
| minmax.kmeans.sqrt.linear.raw_diff_z | 1.8941 |  | 1 | 8.8 | 1 |
| minmax.kmeans.sqrt.xgb.raw | 2.2372 |  | 1 | 7.5 | 1 |
| minmax.kmeans.sqrt.xgb.raw_diff | 2.0761 |  | 1 | 9.0 | 1 |
| minmax.kmeans.sqrt.xgb.raw_diff_z | 1.8832 |  | 1 | 8.8 | 2 |
| minmax.singletons.L2.lgbm.raw | 2.5624 |  | 1 | 11.0 | 1 |
| minmax.singletons.L2.lgbm.raw_diff | 2.2428 |  | 1 | 14.8 | 1 |
| minmax.singletons.L2.lgbm.raw_diff_z | 1.8916 |  | 1 | 17.5 | 1 |
| minmax.singletons.L2.linear.raw | 2.2006 |  | 1 | 11.0 | 0 |
| minmax.singletons.L2.linear.raw_diff | 1.9361 |  | 1 | 14.8 | 0 |
| minmax.singletons.L2.linear.raw_diff_z | 1.8735 |  | 1 | 17.5 | 0 |
| minmax.singletons.L2.xgb.raw | 2.4867 |  | 1 | 11.0 | 1 |
| minmax.singletons.L2.xgb.raw_diff | 2.1246 |  | 1 | 14.8 | 1 |
| minmax.singletons.L2.xgb.raw_diff_z | 1.8670 |  | 1 | 17.5 | 1 |
| minmax.singletons.L3.lgbm.raw | 2.5624 |  | 1 | 11.0 | 1 |
| minmax.singletons.L3.lgbm.raw_diff | 2.2428 |  | 1 | 14.8 | 1 |
| minmax.singletons.L3.lgbm.raw_diff_z | 1.8528 |  | 1 | 17.8 | 1 |
| minmax.singletons.L3.linear.raw | 2.2006 |  | 1 | 11.0 | 0 |
| minmax.singletons.L3.linear.raw_diff | 1.9361 |  | 1 | 14.8 | 0 |
| minmax.singletons.L3.linear.raw_diff_z | 1.8702 |  | 1 | 17.8 | 0 |
| minmax.singletons.L3.xgb.raw | 2.4867 |  | 1 | 11.0 | 1 |
| minmax.singletons.L3.xgb.raw_diff | 2.1246 |  | 1 | 14.8 | 1 |
| minmax.singletons.L3.xgb.raw_diff_z | 1.8455 |  | 1 | 17.8 | 1 |
| minmax.singletons.sqrt.lgbm.raw | 2.5624 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.lgbm.raw_diff | 2.3803 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.lgbm.raw_diff_z | 1.8883 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.linear.raw | 2.2006 |  | 1 | 11.0 | 0 |
| minmax.singletons.sqrt.linear.raw_diff | 1.9798 |  | 1 | 11.0 | 0 |
| minmax.singletons.sqrt.linear.raw_diff_z | 1.9494 |  | 1 | 11.0 | 0 |
| minmax.singletons.sqrt.xgb.raw | 2.4867 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.xgb.raw_diff | 2.2668 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.xgb.raw_diff_z | 1.8995 |  | 1 | 11.0 | 1 |
| minmax.spectral.L2.lgbm.raw | 2.0337 |  | 1 | 5.5 | 1 |
| minmax.spectral.L2.lgbm.raw_diff | 1.9655 |  | 1 | 5.8 | 1 |
| minmax.spectral.L2.lgbm.raw_diff_z | 1.8933 |  | 1 | 5.2 | 1 |
| minmax.spectral.L2.linear.raw | 1.9509 |  | 1 | 5.5 | 0 |
| minmax.spectral.L2.linear.raw_diff | 1.9284 |  | 1 | 5.8 | 0 |
| minmax.spectral.L2.linear.raw_diff_z | 1.9067 |  | 1 | 5.2 | 1 |
| minmax.spectral.L2.xgb.raw | 2.0981 |  | 1 | 5.5 | 1 |
| minmax.spectral.L2.xgb.raw_diff | 2.0092 |  | 1 | 5.8 | 1 |
| minmax.spectral.L2.xgb.raw_diff_z | 1.8898 |  | 1 | 5.2 | 1 |
| minmax.spectral.L3.lgbm.raw | 2.0526 |  | 1 | 5.8 | 1 |
| minmax.spectral.L3.lgbm.raw_diff | 1.9686 |  | 1 | 6.8 | 1 |
| minmax.spectral.L3.lgbm.raw_diff_z | 1.9018 |  | 1 | 6.0 | 1 |
| minmax.spectral.L3.linear.raw | 1.9534 |  | 1 | 5.8 | 0 |
| minmax.spectral.L3.linear.raw_diff | 1.9303 |  | 1 | 6.8 | 0 |
| minmax.spectral.L3.linear.raw_diff_z | 1.9109 |  | 1 | 6.0 | 1 |
| minmax.spectral.L3.xgb.raw | 2.1162 |  | 1 | 5.8 | 1 |
| minmax.spectral.L3.xgb.raw_diff | 1.9852 |  | 1 | 6.8 | 1 |
| minmax.spectral.L3.xgb.raw_diff_z | 1.8920 |  | 1 | 6.0 | 1 |
| minmax.spectral.sqrt.lgbm.raw | 2.0337 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.lgbm.raw_diff | 1.9655 |  | 1 | 5.8 | 1 |
| minmax.spectral.sqrt.lgbm.raw_diff_z | 1.8923 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.linear.raw | 1.9509 |  | 1 | 5.5 | 0 |
| minmax.spectral.sqrt.linear.raw_diff | 1.9284 |  | 1 | 5.8 | 0 |
| minmax.spectral.sqrt.linear.raw_diff_z | 1.9066 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.xgb.raw | 2.0981 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.xgb.raw_diff | 2.0092 |  | 1 | 5.8 | 1 |
| minmax.spectral.sqrt.xgb.raw_diff_z | 1.8873 |  | 1 | 5.5 | 1 |
| minmax.varclus.L2.lgbm.raw | 2.0368 |  | 1 | 6.0 | 1 |
| minmax.varclus.L2.lgbm.raw_diff | 2.0251 |  | 1 | 6.5 | 1 |
| minmax.varclus.L2.lgbm.raw_diff_z | 1.8982 |  | 1 | 5.8 | 1 |
| minmax.varclus.L2.linear.raw | 1.9310 |  | 1 | 6.0 | 0 |
| minmax.varclus.L2.linear.raw_diff | 1.9145 |  | 1 | 6.5 | 0 |
| minmax.varclus.L2.linear.raw_diff_z | 1.8812 |  | 1 | 5.8 | 0 |
| minmax.varclus.L2.xgb.raw | 2.1753 |  | 1 | 6.0 | 1 |
| minmax.varclus.L2.xgb.raw_diff | 2.2048 |  | 1 | 6.5 | 1 |
| minmax.varclus.L2.xgb.raw_diff_z | 1.8934 |  | 1 | 5.8 | 1 |
| minmax.varclus.L3.lgbm.raw | 2.0368 |  | 1 | 6.0 | 1 |
| minmax.varclus.L3.lgbm.raw_diff | 1.9787 |  | 1 | 7.5 | 1 |
| minmax.varclus.L3.lgbm.raw_diff_z | 1.9039 |  | 1 | 6.5 | 1 |
| minmax.varclus.L3.linear.raw | 1.9310 |  | 1 | 6.0 | 0 |
| minmax.varclus.L3.linear.raw_diff | 1.9168 |  | 1 | 7.5 | 0 |
| minmax.varclus.L3.linear.raw_diff_z | 1.8925 |  | 1 | 6.5 | 1 |
| minmax.varclus.L3.xgb.raw | 2.1753 |  | 1 | 6.0 | 1 |
| minmax.varclus.L3.xgb.raw_diff | 2.0211 |  | 1 | 7.5 | 1 |
| minmax.varclus.L3.xgb.raw_diff_z | 1.8978 |  | 1 | 6.5 | 1 |
| minmax.varclus.sqrt.lgbm.raw | 2.0368 |  | 1 | 6.0 | 1 |
| minmax.varclus.sqrt.lgbm.raw_diff | 2.0436 |  | 1 | 6.5 | 1 |
| minmax.varclus.sqrt.lgbm.raw_diff_z | 1.9020 |  | 1 | 5.8 | 1 |
| minmax.varclus.sqrt.linear.raw | 1.9310 |  | 1 | 6.0 | 0 |
| minmax.varclus.sqrt.linear.raw_diff | 1.9162 |  | 1 | 6.5 | 0 |
| minmax.varclus.sqrt.linear.raw_diff_z | 1.8832 |  | 1 | 5.8 | 0 |
| minmax.varclus.sqrt.xgb.raw | 2.1753 |  | 1 | 6.0 | 1 |
| minmax.varclus.sqrt.xgb.raw_diff | 2.2253 |  | 1 | 6.5 | 1 |
| minmax.varclus.sqrt.xgb.raw_diff_z | 1.8946 |  | 1 | 5.8 | 1 |
| rank.expert.L2.lgbm.raw | 2.1656 |  | 1 | 5.5 | 1 |
| rank.expert.L2.lgbm.raw_diff | 2.1037 |  | 1 | 6.2 | 1 |
| rank.expert.L2.lgbm.raw_diff_z | 1.8644 |  | 1 | 6.5 | 1 |
| rank.expert.L2.linear.raw | 1.9549 |  | 1 | 5.5 | 0 |
| rank.expert.L2.linear.raw_diff | 1.9026 |  | 1 | 6.2 | 1 |
| rank.expert.L2.linear.raw_diff_z | 1.8668 |  | 1 | 6.5 | 1 |
| rank.expert.L2.xgb.raw | 2.0536 |  | 1 | 5.5 | 1 |
| rank.expert.L2.xgb.raw_diff | 1.9563 |  | 1 | 6.2 | 1 |
| rank.expert.L2.xgb.raw_diff_z | 1.8561 |  | 1 | 6.5 | 2 |
| rank.expert.L3.lgbm.raw | 2.1656 |  | 1 | 5.5 | 1 |
| rank.expert.L3.lgbm.raw_diff | 2.1608 |  | 1 | 7.5 | 1 |
| rank.expert.L3.lgbm.raw_diff_z | 1.8644 |  | 1 | 6.5 | 1 |
| rank.expert.L3.linear.raw | 1.9549 |  | 1 | 5.5 | 0 |
| rank.expert.L3.linear.raw_diff | 1.9127 |  | 1 | 7.5 | 0 |
| rank.expert.L3.linear.raw_diff_z | 1.8668 |  | 1 | 6.5 | 1 |
| rank.expert.L3.xgb.raw | 2.0536 |  | 1 | 5.5 | 1 |
| rank.expert.L3.xgb.raw_diff | 2.0053 |  | 1 | 7.5 | 1 |
| rank.expert.L3.xgb.raw_diff_z | 1.8561 |  | 1 | 6.5 | 1 |
| rank.expert.sqrt.lgbm.raw | 2.1656 |  | 1 | 5.5 | 1 |
| rank.expert.sqrt.lgbm.raw_diff | 2.1037 |  | 1 | 6.2 | 1 |
| rank.expert.sqrt.lgbm.raw_diff_z | 1.8644 |  | 1 | 6.5 | 1 |
| rank.expert.sqrt.linear.raw | 1.9549 |  | 1 | 5.5 | 0 |
| rank.expert.sqrt.linear.raw_diff | 1.9026 |  | 1 | 6.2 | 1 |
| rank.expert.sqrt.linear.raw_diff_z | 1.8668 |  | 1 | 6.5 | 1 |
| rank.expert.sqrt.xgb.raw | 2.0536 |  | 1 | 5.5 | 1 |
| rank.expert.sqrt.xgb.raw_diff | 1.9563 |  | 1 | 6.2 | 1 |
| rank.expert.sqrt.xgb.raw_diff_z | 1.8561 |  | 1 | 6.5 | 1 |
| rank.hier.L2.lgbm.raw | 2.2986 |  | 1 | 7.5 | 1 |
| rank.hier.L2.lgbm.raw_diff | 2.3321 |  | 1 | 8.8 | 1 |
| rank.hier.L2.lgbm.raw_diff_z | 1.8645 |  | 1 | 7.2 | 1 |
| rank.hier.L2.linear.raw | 2.1100 |  | 1 | 7.5 | 0 |
| rank.hier.L2.linear.raw_diff | 2.0897 |  | 1 | 8.8 | 0 |
| rank.hier.L2.linear.raw_diff_z | 1.8925 |  | 1 | 7.2 | 1 |
| rank.hier.L2.xgb.raw | 2.2772 |  | 1 | 7.5 | 1 |
| rank.hier.L2.xgb.raw_diff | 2.3421 |  | 1 | 8.8 | 1 |
| rank.hier.L2.xgb.raw_diff_z | 1.8704 |  | 1 | 7.2 | 1 |
| rank.hier.L3.lgbm.raw | 2.2964 |  | 1 | 7.8 | 1 |
| rank.hier.L3.lgbm.raw_diff | 2.4498 |  | 1 | 10.5 | 1 |
| rank.hier.L3.lgbm.raw_diff_z | 1.8753 |  | 1 | 7.8 | 1 |
| rank.hier.L3.linear.raw | 2.1096 |  | 1 | 7.8 | 0 |
| rank.hier.L3.linear.raw_diff | 2.0857 |  | 1 | 10.5 | 1 |
| rank.hier.L3.linear.raw_diff_z | 1.8918 |  | 1 | 7.8 | 1 |
| rank.hier.L3.xgb.raw | 2.2739 |  | 1 | 7.8 | 1 |
| rank.hier.L3.xgb.raw_diff | 2.3855 |  | 1 | 10.5 | 1 |
| rank.hier.L3.xgb.raw_diff_z | 1.8680 |  | 1 | 7.8 | 1 |
| rank.hier.sqrt.lgbm.raw | 2.2986 |  | 1 | 7.5 | 1 |
| rank.hier.sqrt.lgbm.raw_diff | 2.1713 |  | 1 | 8.2 | 1 |
| rank.hier.sqrt.lgbm.raw_diff_z | 1.8740 |  | 1 | 6.8 | 1 |
| rank.hier.sqrt.linear.raw | 2.1100 |  | 1 | 7.5 | 0 |
| rank.hier.sqrt.linear.raw_diff | 2.0986 |  | 1 | 8.2 | 0 |
| rank.hier.sqrt.linear.raw_diff_z | 1.8932 |  | 1 | 6.8 | 1 |
| rank.hier.sqrt.xgb.raw | 2.2772 |  | 1 | 7.5 | 1 |
| rank.hier.sqrt.xgb.raw_diff | 2.2301 |  | 1 | 8.2 | 1 |
| rank.hier.sqrt.xgb.raw_diff_z | 1.8769 |  | 1 | 6.8 | 2 |
| rank.kmeans.L2.lgbm.raw | 2.3196 |  | 1 | 7.8 | 2 |
| rank.kmeans.L2.lgbm.raw_diff | 2.3166 |  | 1 | 9.2 | 1 |
| rank.kmeans.L2.lgbm.raw_diff_z | 1.8660 |  | 1 | 7.8 | 2 |
| rank.kmeans.L2.linear.raw | 2.1160 |  | 1 | 7.8 | 0 |
| rank.kmeans.L2.linear.raw_diff | 2.0849 |  | 1 | 9.2 | 1 |
| rank.kmeans.L2.linear.raw_diff_z | 1.8887 |  | 1 | 7.8 | 1 |
| rank.kmeans.L2.xgb.raw | 2.3097 |  | 1 | 7.8 | 1 |
| rank.kmeans.L2.xgb.raw_diff | 2.3343 |  | 1 | 9.2 | 2 |
| rank.kmeans.L2.xgb.raw_diff_z | 1.8717 |  | 1 | 7.8 | 2 |
| rank.kmeans.L3.lgbm.raw | 2.3228 |  | 1 | 8.0 | 1 |
| rank.kmeans.L3.lgbm.raw_diff | 2.4113 |  | 1 | 11.0 | 2 |
| rank.kmeans.L3.lgbm.raw_diff_z | 1.8684 |  | 1 | 8.2 | 2 |
| rank.kmeans.L3.linear.raw | 2.1151 |  | 1 | 8.0 | 1 |
| rank.kmeans.L3.linear.raw_diff | 2.0812 |  | 1 | 11.0 | 1 |
| rank.kmeans.L3.linear.raw_diff_z | 1.8880 |  | 1 | 8.2 | 2 |
| rank.kmeans.L3.xgb.raw | 2.3127 |  | 1 | 8.0 | 1 |
| rank.kmeans.L3.xgb.raw_diff | 2.3693 |  | 1 | 11.0 | 2 |
| rank.kmeans.L3.xgb.raw_diff_z | 1.8682 |  | 1 | 8.2 | 2 |
| rank.kmeans.sqrt.lgbm.raw | 2.3196 |  | 1 | 7.8 | 1 |
| rank.kmeans.sqrt.lgbm.raw_diff | 2.1684 |  | 1 | 8.8 | 2 |
| rank.kmeans.sqrt.lgbm.raw_diff_z | 1.8624 |  | 1 | 7.2 | 2 |
| rank.kmeans.sqrt.linear.raw | 2.1160 |  | 1 | 7.8 | 1 |
| rank.kmeans.sqrt.linear.raw_diff | 2.0936 |  | 1 | 8.8 | 1 |
| rank.kmeans.sqrt.linear.raw_diff_z | 1.8894 |  | 1 | 7.2 | 1 |
| rank.kmeans.sqrt.xgb.raw | 2.3097 |  | 1 | 7.8 | 1 |
| rank.kmeans.sqrt.xgb.raw_diff | 2.2212 |  | 1 | 8.8 | 2 |
| rank.kmeans.sqrt.xgb.raw_diff_z | 1.8748 |  | 1 | 7.2 | 2 |
| rank.singletons.L2.lgbm.raw | 2.5487 |  | 1 | 11.0 | 1 |
| rank.singletons.L2.lgbm.raw_diff | 2.4856 |  | 1 | 13.5 | 1 |
| rank.singletons.L2.lgbm.raw_diff_z | 1.8520 |  | 1 | 13.5 | 1 |
| rank.singletons.L2.linear.raw | 2.0739 |  | 1 | 11.0 | 0 |
| rank.singletons.L2.linear.raw_diff | 1.9260 |  | 1 | 13.5 | 0 |
| rank.singletons.L2.linear.raw_diff_z | 1.8753 |  | 1 | 13.5 | 1 |
| rank.singletons.L2.xgb.raw | 2.4503 |  | 1 | 11.0 | 1 |
| rank.singletons.L2.xgb.raw_diff | 2.2770 |  | 1 | 13.5 | 1 |
| rank.singletons.L2.xgb.raw_diff_z | 1.8473 |  | 1 | 13.5 | 1 |
| rank.singletons.L3.lgbm.raw | 2.5487 |  | 1 | 11.0 | 1 |
| rank.singletons.L3.lgbm.raw_diff | 2.4856 |  | 1 | 13.5 | 1 |
| rank.singletons.L3.lgbm.raw_diff_z | 1.8471 |  | 1 | 13.8 | 1 |
| rank.singletons.L3.linear.raw | 2.0739 |  | 1 | 11.0 | 0 |
| rank.singletons.L3.linear.raw_diff | 1.9260 |  | 1 | 13.5 | 0 |
| rank.singletons.L3.linear.raw_diff_z | 1.8748 |  | 1 | 13.8 | 1 |
| rank.singletons.L3.xgb.raw | 2.4503 |  | 1 | 11.0 | 1 |
| rank.singletons.L3.xgb.raw_diff | 2.2770 |  | 1 | 13.5 | 1 |
| rank.singletons.L3.xgb.raw_diff_z | 1.8451 |  | 1 | 13.8 | 1 |
| rank.singletons.sqrt.lgbm.raw | 2.5487 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.lgbm.raw_diff | 2.3965 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.lgbm.raw_diff_z | 1.8762 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.linear.raw | 2.0739 |  | 1 | 11.0 | 0 |
| rank.singletons.sqrt.linear.raw_diff | 1.9263 |  | 1 | 11.0 | 0 |
| rank.singletons.sqrt.linear.raw_diff_z | 1.9024 |  | 1 | 11.0 | 0 |
| rank.singletons.sqrt.xgb.raw | 2.4503 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.xgb.raw_diff | 2.3039 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.xgb.raw_diff_z | 1.8523 |  | 1 | 11.0 | 1 |
| rank.spectral.L2.lgbm.raw | 1.9607 |  | 1 | 5.5 | 2 |
| rank.spectral.L2.lgbm.raw_diff | 1.9318 |  | 1 | 5.8 | 2 |
| rank.spectral.L2.lgbm.raw_diff_z | 1.9398 |  | 1 | 5.2 | 2 |
| rank.spectral.L2.linear.raw | 1.9500 |  | 1 | 5.5 | 1 |
| rank.spectral.L2.linear.raw_diff | 1.9379 |  | 1 | 5.8 | 1 |
| rank.spectral.L2.linear.raw_diff_z | 1.9163 |  | 1 | 5.2 | 1 |
| rank.spectral.L2.xgb.raw | 2.0071 |  | 1 | 5.5 | 3 |
| rank.spectral.L2.xgb.raw_diff | 1.9394 |  | 1 | 5.8 | 2 |
| rank.spectral.L2.xgb.raw_diff_z | 1.9416 |  | 1 | 5.2 | 1 |
| rank.spectral.L3.lgbm.raw | 1.9607 |  | 1 | 5.5 | 1 |
| rank.spectral.L3.lgbm.raw_diff | 1.9382 |  | 1 | 6.5 | 1 |
| rank.spectral.L3.lgbm.raw_diff_z | 1.9344 |  | 1 | 5.8 | 2 |
| rank.spectral.L3.linear.raw | 1.9500 |  | 1 | 5.5 | 0 |
| rank.spectral.L3.linear.raw_diff | 1.9398 |  | 1 | 6.5 | 1 |
| rank.spectral.L3.linear.raw_diff_z | 1.9199 |  | 1 | 5.8 | 1 |
| rank.spectral.L3.xgb.raw | 2.0071 |  | 1 | 5.5 | 1 |
| rank.spectral.L3.xgb.raw_diff | 1.9512 |  | 1 | 6.5 | 2 |
| rank.spectral.L3.xgb.raw_diff_z | 1.9308 |  | 1 | 5.8 | 2 |
| rank.spectral.sqrt.lgbm.raw | 1.9607 |  | 1 | 5.5 | 1 |
| rank.spectral.sqrt.lgbm.raw_diff | 1.9318 |  | 1 | 5.8 | 1 |
| rank.spectral.sqrt.lgbm.raw_diff_z | 1.9398 |  | 1 | 5.2 | 2 |
| rank.spectral.sqrt.linear.raw | 1.9500 |  | 1 | 5.5 | 0 |
| rank.spectral.sqrt.linear.raw_diff | 1.9379 |  | 1 | 5.8 | 1 |
| rank.spectral.sqrt.linear.raw_diff_z | 1.9163 |  | 1 | 5.2 | 1 |
| rank.spectral.sqrt.xgb.raw | 2.0071 |  | 1 | 5.5 | 1 |
| rank.spectral.sqrt.xgb.raw_diff | 1.9394 |  | 1 | 5.8 | 1 |
| rank.spectral.sqrt.xgb.raw_diff_z | 1.9416 |  | 1 | 5.2 | 2 |
| rank.varclus.L2.lgbm.raw | 1.9735 |  | 1 | 6.0 | 1 |
| rank.varclus.L2.lgbm.raw_diff | 1.9531 |  | 1 | 6.0 | 1 |
| rank.varclus.L2.lgbm.raw_diff_z | 1.8968 |  | 1 | 5.8 | 1 |
| rank.varclus.L2.linear.raw | 1.9376 |  | 1 | 6.0 | 0 |
| rank.varclus.L2.linear.raw_diff | 1.9239 |  | 1 | 6.0 | 0 |
| rank.varclus.L2.linear.raw_diff_z | 1.9185 |  | 1 | 5.8 | 1 |
| rank.varclus.L2.xgb.raw | 1.9524 |  | 1 | 6.0 | 1 |
| rank.varclus.L2.xgb.raw_diff | 1.9302 |  | 1 | 6.0 | 1 |
| rank.varclus.L2.xgb.raw_diff_z | 1.9087 |  | 1 | 5.8 | 2 |
| rank.varclus.L3.lgbm.raw | 1.9735 |  | 1 | 6.0 | 1 |
| rank.varclus.L3.lgbm.raw_diff | 1.9518 |  | 1 | 6.5 | 1 |
| rank.varclus.L3.lgbm.raw_diff_z | 1.8987 |  | 1 | 6.0 | 1 |
| rank.varclus.L3.linear.raw | 1.9376 |  | 1 | 6.0 | 0 |
| rank.varclus.L3.linear.raw_diff | 1.9232 |  | 1 | 6.5 | 1 |
| rank.varclus.L3.linear.raw_diff_z | 1.9210 |  | 1 | 6.0 | 1 |
| rank.varclus.L3.xgb.raw | 1.9524 |  | 1 | 6.0 | 1 |
| rank.varclus.L3.xgb.raw_diff | 1.9322 |  | 1 | 6.5 | 1 |
| rank.varclus.L3.xgb.raw_diff_z | 1.9104 |  | 1 | 6.0 | 2 |
| rank.varclus.sqrt.lgbm.raw | 1.9735 |  | 1 | 6.0 | 1 |
| rank.varclus.sqrt.lgbm.raw_diff | 1.9767 |  | 1 | 5.8 | 1 |
| rank.varclus.sqrt.lgbm.raw_diff_z | 1.8967 |  | 1 | 5.5 | 1 |
| rank.varclus.sqrt.linear.raw | 1.9376 |  | 1 | 6.0 | 0 |
| rank.varclus.sqrt.linear.raw_diff | 1.9242 |  | 1 | 5.8 | 0 |
| rank.varclus.sqrt.linear.raw_diff_z | 1.9190 |  | 1 | 5.5 | 1 |
| rank.varclus.sqrt.xgb.raw | 1.9524 |  | 1 | 6.0 | 1 |
| rank.varclus.sqrt.xgb.raw_diff | 1.9546 |  | 1 | 5.8 | 1 |
| rank.varclus.sqrt.xgb.raw_diff_z | 1.9103 |  | 1 | 5.5 | 1 |

## ett_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 0.4141 |  | 1 | 6.8 | 1 |
| minmax.expert.L2.lgbm.raw_diff | 0.4104 |  | 1 | 6.5 | 1 |
| minmax.expert.L2.lgbm.raw_diff_z | 0.3658 |  | 1 | 7.2 | 1 |
| minmax.expert.L2.linear.raw | 0.3925 |  | 1 | 6.8 | 0 |
| minmax.expert.L2.linear.raw_diff | 0.3800 |  | 1 | 6.5 | 0 |
| minmax.expert.L2.linear.raw_diff_z | 0.4534 |  | 1 | 7.2 | 0 |
| minmax.expert.L2.xgb.raw | 0.4047 |  | 1 | 6.8 | 0 |
| minmax.expert.L2.xgb.raw_diff | 0.4024 |  | 1 | 6.5 | 1 |
| minmax.expert.L2.xgb.raw_diff_z | 0.3634 |  | 1 | 7.2 | 1 |
| minmax.expert.L3.lgbm.raw | 0.4141 |  | 1 | 6.8 | 1 |
| minmax.expert.L3.lgbm.raw_diff | 0.4159 |  | 1 | 6.8 | 1 |
| minmax.expert.L3.lgbm.raw_diff_z | 0.3719 |  | 1 | 8.2 | 1 |
| minmax.expert.L3.linear.raw | 0.3925 |  | 1 | 6.8 | 0 |
| minmax.expert.L3.linear.raw_diff | 0.3807 |  | 1 | 6.8 | 0 |
| minmax.expert.L3.linear.raw_diff_z | 0.3874 |  | 1 | 8.2 | 0 |
| minmax.expert.L3.xgb.raw | 0.4047 |  | 1 | 6.8 | 0 |
| minmax.expert.L3.xgb.raw_diff | 0.4059 |  | 1 | 6.8 | 1 |
| minmax.expert.L3.xgb.raw_diff_z | 0.3649 |  | 1 | 8.2 | 1 |
| minmax.expert.sqrt.lgbm.raw | 0.4141 |  | 1 | 6.8 | 1 |
| minmax.expert.sqrt.lgbm.raw_diff | 0.4104 |  | 1 | 6.5 | 1 |
| minmax.expert.sqrt.lgbm.raw_diff_z | 0.3658 |  | 1 | 7.2 | 1 |
| minmax.expert.sqrt.linear.raw | 0.3925 |  | 1 | 6.8 | 0 |
| minmax.expert.sqrt.linear.raw_diff | 0.3800 |  | 1 | 6.5 | 0 |
| minmax.expert.sqrt.linear.raw_diff_z | 0.4534 |  | 1 | 7.2 | 0 |
| minmax.expert.sqrt.xgb.raw | 0.4047 |  | 1 | 6.8 | 0 |
| minmax.expert.sqrt.xgb.raw_diff | 0.4024 |  | 1 | 6.5 | 1 |
| minmax.expert.sqrt.xgb.raw_diff_z | 0.3634 |  | 1 | 7.2 | 1 |
| minmax.hier.L2.lgbm.raw | 0.4758 |  | 1 | 7.8 | 1 |
| minmax.hier.L2.lgbm.raw_diff | 0.4694 |  | 1 | 9.8 | 1 |
| minmax.hier.L2.lgbm.raw_diff_z | 0.3496 |  | 1 | 9.2 | 1 |
| minmax.hier.L2.linear.raw | 0.3735 |  | 1 | 7.8 | 0 |
| minmax.hier.L2.linear.raw_diff | 0.3665 |  | 1 | 9.8 | 0 |
| minmax.hier.L2.linear.raw_diff_z | 0.3438 |  | 1 | 9.2 | 0 |
| minmax.hier.L2.xgb.raw | 0.4519 |  | 1 | 7.8 | 1 |
| minmax.hier.L2.xgb.raw_diff | 0.4326 |  | 1 | 9.8 | 1 |
| minmax.hier.L2.xgb.raw_diff_z | 0.3467 |  | 1 | 9.2 | 1 |
| minmax.hier.L3.lgbm.raw | 0.4758 |  | 1 | 7.8 | 1 |
| minmax.hier.L3.lgbm.raw_diff | 0.4444 |  | 1 | 10.8 | 1 |
| minmax.hier.L3.lgbm.raw_diff_z | 0.3505 |  | 1 | 10.2 | 1 |
| minmax.hier.L3.linear.raw | 0.3735 |  | 1 | 7.8 | 0 |
| minmax.hier.L3.linear.raw_diff | 0.3708 |  | 1 | 10.8 | 0 |
| minmax.hier.L3.linear.raw_diff_z | 0.3425 |  | 1 | 10.2 | 0 |
| minmax.hier.L3.xgb.raw | 0.4519 |  | 1 | 7.8 | 1 |
| minmax.hier.L3.xgb.raw_diff | 0.4261 |  | 1 | 10.8 | 1 |
| minmax.hier.L3.xgb.raw_diff_z | 0.3475 |  | 1 | 10.2 | 1 |
| minmax.hier.sqrt.lgbm.raw | 0.4758 |  | 1 | 7.8 | 1 |
| minmax.hier.sqrt.lgbm.raw_diff | 0.4828 |  | 1 | 8.5 | 1 |
| minmax.hier.sqrt.lgbm.raw_diff_z | 0.3532 |  | 1 | 8.0 | 1 |
| minmax.hier.sqrt.linear.raw | 0.3735 |  | 1 | 7.8 | 0 |
| minmax.hier.sqrt.linear.raw_diff | 0.3712 |  | 1 | 8.5 | 0 |
| minmax.hier.sqrt.linear.raw_diff_z | 0.3496 |  | 1 | 8.0 | 0 |
| minmax.hier.sqrt.xgb.raw | 0.4519 |  | 1 | 7.8 | 1 |
| minmax.hier.sqrt.xgb.raw_diff | 0.4316 |  | 1 | 8.5 | 1 |
| minmax.hier.sqrt.xgb.raw_diff_z | 0.3486 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L2.lgbm.raw | 0.4795 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L2.lgbm.raw_diff | 0.4620 |  | 1 | 10.0 | 2 |
| minmax.kmeans.L2.lgbm.raw_diff_z | 0.3457 |  | 1 | 9.5 | 2 |
| minmax.kmeans.L2.linear.raw | 0.3726 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L2.linear.raw_diff | 0.3653 |  | 1 | 10.0 | 1 |
| minmax.kmeans.L2.linear.raw_diff_z | 0.3434 |  | 1 | 9.5 | 1 |
| minmax.kmeans.L2.xgb.raw | 0.4542 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L2.xgb.raw_diff | 0.4291 |  | 1 | 10.0 | 1 |
| minmax.kmeans.L2.xgb.raw_diff_z | 0.3441 |  | 1 | 9.5 | 2 |
| minmax.kmeans.L3.lgbm.raw | 0.4795 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L3.lgbm.raw_diff | 0.4395 |  | 1 | 11.0 | 2 |
| minmax.kmeans.L3.lgbm.raw_diff_z | 0.3466 |  | 1 | 10.5 | 2 |
| minmax.kmeans.L3.linear.raw | 0.3726 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L3.linear.raw_diff | 0.3697 |  | 1 | 11.0 | 1 |
| minmax.kmeans.L3.linear.raw_diff_z | 0.3422 |  | 1 | 10.5 | 1 |
| minmax.kmeans.L3.xgb.raw | 0.4542 |  | 1 | 8.0 | 1 |
| minmax.kmeans.L3.xgb.raw_diff | 0.4222 |  | 1 | 11.0 | 2 |
| minmax.kmeans.L3.xgb.raw_diff_z | 0.3443 |  | 1 | 10.5 | 2 |
| minmax.kmeans.sqrt.lgbm.raw | 0.4795 |  | 1 | 8.0 | 2 |
| minmax.kmeans.sqrt.lgbm.raw_diff | 0.4779 |  | 1 | 8.8 | 2 |
| minmax.kmeans.sqrt.lgbm.raw_diff_z | 0.3481 |  | 1 | 8.2 | 2 |
| minmax.kmeans.sqrt.linear.raw | 0.3726 |  | 1 | 8.0 | 1 |
| minmax.kmeans.sqrt.linear.raw_diff | 0.3674 |  | 1 | 8.8 | 1 |
| minmax.kmeans.sqrt.linear.raw_diff_z | 0.3464 |  | 1 | 8.2 | 1 |
| minmax.kmeans.sqrt.xgb.raw | 0.4542 |  | 1 | 8.0 | 1 |
| minmax.kmeans.sqrt.xgb.raw_diff | 0.4282 |  | 1 | 8.8 | 1 |
| minmax.kmeans.sqrt.xgb.raw_diff_z | 0.3461 |  | 1 | 8.2 | 2 |
| minmax.singletons.L2.lgbm.raw | 0.4972 |  | 1 | 11.0 | 1 |
| minmax.singletons.L2.lgbm.raw_diff | 0.4859 |  | 1 | 15.2 | 1 |
| minmax.singletons.L2.lgbm.raw_diff_z | 0.3505 |  | 1 | 17.8 | 1 |
| minmax.singletons.L2.linear.raw | 0.4528 |  | 1 | 11.0 | 0 |
| minmax.singletons.L2.linear.raw_diff | 0.4225 |  | 1 | 15.2 | 0 |
| minmax.singletons.L2.linear.raw_diff_z | 0.3391 |  | 1 | 17.8 | 0 |
| minmax.singletons.L2.xgb.raw | 0.4581 |  | 1 | 11.0 | 1 |
| minmax.singletons.L2.xgb.raw_diff | 0.4904 |  | 1 | 15.2 | 1 |
| minmax.singletons.L2.xgb.raw_diff_z | 0.3485 |  | 1 | 17.8 | 1 |
| minmax.singletons.L3.lgbm.raw | 0.4972 |  | 1 | 11.0 | 1 |
| minmax.singletons.L3.lgbm.raw_diff | 0.4859 |  | 1 | 15.2 | 1 |
| minmax.singletons.L3.lgbm.raw_diff_z | 0.3516 |  | 1 | 19.5 | 1 |
| minmax.singletons.L3.linear.raw | 0.4528 |  | 1 | 11.0 | 0 |
| minmax.singletons.L3.linear.raw_diff | 0.4225 |  | 1 | 15.2 | 0 |
| minmax.singletons.L3.linear.raw_diff_z | 0.3372 |  | 1 | 19.5 | 0 |
| minmax.singletons.L3.xgb.raw | 0.4581 |  | 1 | 11.0 | 1 |
| minmax.singletons.L3.xgb.raw_diff | 0.4904 |  | 1 | 15.2 | 1 |
| minmax.singletons.L3.xgb.raw_diff_z | 0.3457 |  | 1 | 19.5 | 1 |
| minmax.singletons.sqrt.lgbm.raw | 0.4972 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.lgbm.raw_diff | 0.5312 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.lgbm.raw_diff_z | 0.3443 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.linear.raw | 0.4528 |  | 1 | 11.0 | 0 |
| minmax.singletons.sqrt.linear.raw_diff | 0.4230 |  | 1 | 11.0 | 0 |
| minmax.singletons.sqrt.linear.raw_diff_z | 0.3601 |  | 1 | 11.0 | 0 |
| minmax.singletons.sqrt.xgb.raw | 0.4581 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.xgb.raw_diff | 0.5091 |  | 1 | 11.0 | 1 |
| minmax.singletons.sqrt.xgb.raw_diff_z | 0.3427 |  | 1 | 11.0 | 1 |
| minmax.spectral.L2.lgbm.raw | 0.3992 |  | 1 | 5.8 | 1 |
| minmax.spectral.L2.lgbm.raw_diff | 0.3944 |  | 1 | 5.8 | 1 |
| minmax.spectral.L2.lgbm.raw_diff_z | 0.3732 |  | 1 | 6.0 | 1 |
| minmax.spectral.L2.linear.raw | 0.3937 |  | 1 | 5.8 | 0 |
| minmax.spectral.L2.linear.raw_diff | 0.3723 |  | 1 | 5.8 | 0 |
| minmax.spectral.L2.linear.raw_diff_z | 0.3535 |  | 1 | 6.0 | 1 |
| minmax.spectral.L2.xgb.raw | 0.3945 |  | 1 | 5.8 | 1 |
| minmax.spectral.L2.xgb.raw_diff | 0.3849 |  | 1 | 5.8 | 1 |
| minmax.spectral.L2.xgb.raw_diff_z | 0.3629 |  | 1 | 6.0 | 1 |
| minmax.spectral.L3.lgbm.raw | 0.4183 |  | 1 | 6.5 | 1 |
| minmax.spectral.L3.lgbm.raw_diff | 0.4014 |  | 1 | 7.0 | 1 |
| minmax.spectral.L3.lgbm.raw_diff_z | 0.3709 |  | 1 | 7.5 | 2 |
| minmax.spectral.L3.linear.raw | 0.3996 |  | 1 | 6.5 | 0 |
| minmax.spectral.L3.linear.raw_diff | 0.3765 |  | 1 | 7.0 | 0 |
| minmax.spectral.L3.linear.raw_diff_z | 0.3531 |  | 1 | 7.5 | 1 |
| minmax.spectral.L3.xgb.raw | 0.4087 |  | 1 | 6.5 | 1 |
| minmax.spectral.L3.xgb.raw_diff | 0.3918 |  | 1 | 7.0 | 1 |
| minmax.spectral.L3.xgb.raw_diff_z | 0.3601 |  | 1 | 7.5 | 2 |
| minmax.spectral.sqrt.lgbm.raw | 0.4032 |  | 1 | 6.0 | 1 |
| minmax.spectral.sqrt.lgbm.raw_diff | 0.4035 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.lgbm.raw_diff_z | 0.3746 |  | 1 | 5.8 | 1 |
| minmax.spectral.sqrt.linear.raw | 0.3952 |  | 1 | 6.0 | 0 |
| minmax.spectral.sqrt.linear.raw_diff | 0.3787 |  | 1 | 5.5 | 0 |
| minmax.spectral.sqrt.linear.raw_diff_z | 0.3550 |  | 1 | 5.8 | 1 |
| minmax.spectral.sqrt.xgb.raw | 0.3983 |  | 1 | 6.0 | 1 |
| minmax.spectral.sqrt.xgb.raw_diff | 0.3901 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.xgb.raw_diff_z | 0.3653 |  | 1 | 5.8 | 1 |
| minmax.varclus.L2.lgbm.raw | 0.3831 |  | 1 | 5.8 | 1 |
| minmax.varclus.L2.lgbm.raw_diff | 0.3934 |  | 1 | 6.0 | 1 |
| minmax.varclus.L2.lgbm.raw_diff_z | 0.3631 |  | 1 | 6.8 | 1 |
| minmax.varclus.L2.linear.raw | 0.3685 |  | 1 | 5.8 | 0 |
| minmax.varclus.L2.linear.raw_diff | 0.3642 |  | 1 | 6.0 | 0 |
| minmax.varclus.L2.linear.raw_diff_z | 0.3529 |  | 1 | 6.8 | 0 |
| minmax.varclus.L2.xgb.raw | 0.3729 |  | 1 | 5.8 | 1 |
| minmax.varclus.L2.xgb.raw_diff | 0.3857 |  | 1 | 6.0 | 1 |
| minmax.varclus.L2.xgb.raw_diff_z | 0.3598 |  | 1 | 6.8 | 1 |
| minmax.varclus.L3.lgbm.raw | 0.3831 |  | 1 | 5.8 | 1 |
| minmax.varclus.L3.lgbm.raw_diff | 0.3928 |  | 1 | 6.5 | 1 |
| minmax.varclus.L3.lgbm.raw_diff_z | 0.3589 |  | 1 | 8.5 | 1 |
| minmax.varclus.L3.linear.raw | 0.3685 |  | 1 | 5.8 | 0 |
| minmax.varclus.L3.linear.raw_diff | 0.3640 |  | 1 | 6.5 | 0 |
| minmax.varclus.L3.linear.raw_diff_z | 0.3529 |  | 1 | 8.5 | 0 |
| minmax.varclus.L3.xgb.raw | 0.3729 |  | 1 | 5.8 | 1 |
| minmax.varclus.L3.xgb.raw_diff | 0.3874 |  | 1 | 6.5 | 1 |
| minmax.varclus.L3.xgb.raw_diff_z | 0.3536 |  | 1 | 8.5 | 1 |
| minmax.varclus.sqrt.lgbm.raw | 0.3831 |  | 1 | 5.8 | 1 |
| minmax.varclus.sqrt.lgbm.raw_diff | 0.3943 |  | 1 | 5.8 | 1 |
| minmax.varclus.sqrt.lgbm.raw_diff_z | 0.3622 |  | 1 | 6.8 | 1 |
| minmax.varclus.sqrt.linear.raw | 0.3685 |  | 1 | 5.8 | 0 |
| minmax.varclus.sqrt.linear.raw_diff | 0.3640 |  | 1 | 5.8 | 0 |
| minmax.varclus.sqrt.linear.raw_diff_z | 0.3511 |  | 1 | 6.8 | 0 |
| minmax.varclus.sqrt.xgb.raw | 0.3729 |  | 1 | 5.8 | 0 |
| minmax.varclus.sqrt.xgb.raw_diff | 0.3847 |  | 1 | 5.8 | 1 |
| minmax.varclus.sqrt.xgb.raw_diff_z | 0.3582 |  | 1 | 6.8 | 1 |
| rank.expert.L2.lgbm.raw | 0.4048 |  | 1 | 6.8 | 1 |
| rank.expert.L2.lgbm.raw_diff | 0.4048 |  | 1 | 7.2 | 1 |
| rank.expert.L2.lgbm.raw_diff_z | 0.3504 |  | 1 | 6.8 | 1 |
| rank.expert.L2.linear.raw | 0.4024 |  | 1 | 6.8 | 0 |
| rank.expert.L2.linear.raw_diff | 0.3841 |  | 1 | 7.2 | 0 |
| rank.expert.L2.linear.raw_diff_z | 0.3576 |  | 1 | 6.8 | 1 |
| rank.expert.L2.xgb.raw | 0.3949 |  | 1 | 6.8 | 1 |
| rank.expert.L2.xgb.raw_diff | 0.3982 |  | 1 | 7.2 | 1 |
| rank.expert.L2.xgb.raw_diff_z | 0.3470 |  | 1 | 6.8 | 1 |
| rank.expert.L3.lgbm.raw | 0.4048 |  | 1 | 6.8 | 1 |
| rank.expert.L3.lgbm.raw_diff | 0.4038 |  | 1 | 8.2 | 1 |
| rank.expert.L3.lgbm.raw_diff_z | 0.3516 |  | 1 | 7.0 | 1 |
| rank.expert.L3.linear.raw | 0.4024 |  | 1 | 6.8 | 0 |
| rank.expert.L3.linear.raw_diff | 0.3852 |  | 1 | 8.2 | 0 |
| rank.expert.L3.linear.raw_diff_z | 0.3573 |  | 1 | 7.0 | 1 |
| rank.expert.L3.xgb.raw | 0.3949 |  | 1 | 6.8 | 1 |
| rank.expert.L3.xgb.raw_diff | 0.4004 |  | 1 | 8.2 | 1 |
| rank.expert.L3.xgb.raw_diff_z | 0.3480 |  | 1 | 7.0 | 1 |
| rank.expert.sqrt.lgbm.raw | 0.4048 |  | 1 | 6.8 | 1 |
| rank.expert.sqrt.lgbm.raw_diff | 0.4035 |  | 1 | 7.0 | 1 |
| rank.expert.sqrt.lgbm.raw_diff_z | 0.3504 |  | 1 | 6.8 | 1 |
| rank.expert.sqrt.linear.raw | 0.4024 |  | 1 | 6.8 | 0 |
| rank.expert.sqrt.linear.raw_diff | 0.3851 |  | 1 | 7.0 | 0 |
| rank.expert.sqrt.linear.raw_diff_z | 0.3576 |  | 1 | 6.8 | 1 |
| rank.expert.sqrt.xgb.raw | 0.3949 |  | 1 | 6.8 | 1 |
| rank.expert.sqrt.xgb.raw_diff | 0.3987 |  | 1 | 7.0 | 1 |
| rank.expert.sqrt.xgb.raw_diff_z | 0.3470 |  | 1 | 6.8 | 1 |
| rank.hier.L2.lgbm.raw | 0.4384 |  | 1 | 7.5 | 1 |
| rank.hier.L2.lgbm.raw_diff | 0.4014 |  | 1 | 9.5 | 1 |
| rank.hier.L2.lgbm.raw_diff_z | 0.3591 |  | 1 | 8.5 | 1 |
| rank.hier.L2.linear.raw | 0.3927 |  | 1 | 7.5 | 0 |
| rank.hier.L2.linear.raw_diff | 0.3639 |  | 1 | 9.5 | 0 |
| rank.hier.L2.linear.raw_diff_z | 0.3455 |  | 1 | 8.5 | 1 |
| rank.hier.L2.xgb.raw | 0.4248 |  | 1 | 7.5 | 1 |
| rank.hier.L2.xgb.raw_diff | 0.3958 |  | 1 | 9.5 | 1 |
| rank.hier.L2.xgb.raw_diff_z | 0.3535 |  | 1 | 8.5 | 1 |
| rank.hier.L3.lgbm.raw | 0.4384 |  | 1 | 7.5 | 1 |
| rank.hier.L3.lgbm.raw_diff | 0.4754 |  | 1 | 11.5 | 1 |
| rank.hier.L3.lgbm.raw_diff_z | 0.3555 |  | 1 | 10.0 | 1 |
| rank.hier.L3.linear.raw | 0.3927 |  | 1 | 7.5 | 0 |
| rank.hier.L3.linear.raw_diff | 0.3886 |  | 1 | 11.5 | 0 |
| rank.hier.L3.linear.raw_diff_z | 0.3412 |  | 1 | 10.0 | 1 |
| rank.hier.L3.xgb.raw | 0.4248 |  | 1 | 7.5 | 1 |
| rank.hier.L3.xgb.raw_diff | 0.4441 |  | 1 | 11.5 | 1 |
| rank.hier.L3.xgb.raw_diff_z | 0.3528 |  | 1 | 10.0 | 1 |
| rank.hier.sqrt.lgbm.raw | 0.4384 |  | 1 | 7.5 | 1 |
| rank.hier.sqrt.lgbm.raw_diff | 0.4092 |  | 1 | 8.2 | 1 |
| rank.hier.sqrt.lgbm.raw_diff_z | 0.3635 |  | 1 | 7.2 | 1 |
| rank.hier.sqrt.linear.raw | 0.3927 |  | 1 | 7.5 | 0 |
| rank.hier.sqrt.linear.raw_diff | 0.3670 |  | 1 | 8.2 | 0 |
| rank.hier.sqrt.linear.raw_diff_z | 0.3503 |  | 1 | 7.2 | 1 |
| rank.hier.sqrt.xgb.raw | 0.4248 |  | 1 | 7.5 | 1 |
| rank.hier.sqrt.xgb.raw_diff | 0.3963 |  | 1 | 8.2 | 1 |
| rank.hier.sqrt.xgb.raw_diff_z | 0.3564 |  | 1 | 7.2 | 1 |
| rank.kmeans.L2.lgbm.raw | 0.4305 |  | 1 | 8.5 | 1 |
| rank.kmeans.L2.lgbm.raw_diff | 0.3941 |  | 1 | 10.0 | 2 |
| rank.kmeans.L2.lgbm.raw_diff_z | 0.3600 |  | 1 | 8.8 | 2 |
| rank.kmeans.L2.linear.raw | 0.3926 |  | 1 | 8.5 | 1 |
| rank.kmeans.L2.linear.raw_diff | 0.3634 |  | 1 | 10.0 | 1 |
| rank.kmeans.L2.linear.raw_diff_z | 0.3490 |  | 1 | 8.8 | 1 |
| rank.kmeans.L2.xgb.raw | 0.4205 |  | 1 | 8.5 | 1 |
| rank.kmeans.L2.xgb.raw_diff | 0.3883 |  | 1 | 10.0 | 2 |
| rank.kmeans.L2.xgb.raw_diff_z | 0.3512 |  | 1 | 8.8 | 2 |
| rank.kmeans.L3.lgbm.raw | 0.4305 |  | 1 | 8.5 | 2 |
| rank.kmeans.L3.lgbm.raw_diff | 0.4724 |  | 1 | 12.0 | 2 |
| rank.kmeans.L3.lgbm.raw_diff_z | 0.3549 |  | 1 | 10.0 | 2 |
| rank.kmeans.L3.linear.raw | 0.3926 |  | 1 | 8.5 | 1 |
| rank.kmeans.L3.linear.raw_diff | 0.3881 |  | 1 | 12.0 | 1 |
| rank.kmeans.L3.linear.raw_diff_z | 0.3445 |  | 1 | 10.0 | 2 |
| rank.kmeans.L3.xgb.raw | 0.4205 |  | 1 | 8.5 | 1 |
| rank.kmeans.L3.xgb.raw_diff | 0.4362 |  | 1 | 12.0 | 2 |
| rank.kmeans.L3.xgb.raw_diff_z | 0.3509 |  | 1 | 10.0 | 2 |
| rank.kmeans.sqrt.lgbm.raw | 0.4305 |  | 1 | 8.5 | 1 |
| rank.kmeans.sqrt.lgbm.raw_diff | 0.4007 |  | 1 | 8.8 | 2 |
| rank.kmeans.sqrt.lgbm.raw_diff_z | 0.3601 |  | 1 | 7.8 | 2 |
| rank.kmeans.sqrt.linear.raw | 0.3926 |  | 1 | 8.5 | 1 |
| rank.kmeans.sqrt.linear.raw_diff | 0.3661 |  | 1 | 8.8 | 1 |
| rank.kmeans.sqrt.linear.raw_diff_z | 0.3491 |  | 1 | 7.8 | 1 |
| rank.kmeans.sqrt.xgb.raw | 0.4205 |  | 1 | 8.5 | 1 |
| rank.kmeans.sqrt.xgb.raw_diff | 0.3883 |  | 1 | 8.8 | 2 |
| rank.kmeans.sqrt.xgb.raw_diff_z | 0.3525 |  | 1 | 7.8 | 2 |
| rank.singletons.L2.lgbm.raw | 0.5044 |  | 1 | 11.0 | 1 |
| rank.singletons.L2.lgbm.raw_diff | 0.4764 |  | 1 | 15.2 | 1 |
| rank.singletons.L2.lgbm.raw_diff_z | 0.3431 |  | 1 | 14.8 | 1 |
| rank.singletons.L2.linear.raw | 0.4193 |  | 1 | 11.0 | 0 |
| rank.singletons.L2.linear.raw_diff | 0.3936 |  | 1 | 15.2 | 0 |
| rank.singletons.L2.linear.raw_diff_z | 0.3499 |  | 1 | 14.8 | 1 |
| rank.singletons.L2.xgb.raw | 0.4621 |  | 1 | 11.0 | 1 |
| rank.singletons.L2.xgb.raw_diff | 0.4810 |  | 1 | 15.2 | 1 |
| rank.singletons.L2.xgb.raw_diff_z | 0.3398 |  | 1 | 14.8 | 1 |
| rank.singletons.L3.lgbm.raw | 0.5044 |  | 1 | 11.0 | 1 |
| rank.singletons.L3.lgbm.raw_diff | 0.4764 |  | 1 | 15.2 | 1 |
| rank.singletons.L3.lgbm.raw_diff_z | 0.3452 |  | 1 | 15.5 | 1 |
| rank.singletons.L3.linear.raw | 0.4193 |  | 1 | 11.0 | 0 |
| rank.singletons.L3.linear.raw_diff | 0.3936 |  | 1 | 15.2 | 0 |
| rank.singletons.L3.linear.raw_diff_z | 0.3477 |  | 1 | 15.5 | 1 |
| rank.singletons.L3.xgb.raw | 0.4621 |  | 1 | 11.0 | 1 |
| rank.singletons.L3.xgb.raw_diff | 0.4810 |  | 1 | 15.2 | 1 |
| rank.singletons.L3.xgb.raw_diff_z | 0.3401 |  | 1 | 15.5 | 1 |
| rank.singletons.sqrt.lgbm.raw | 0.5044 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.lgbm.raw_diff | 0.5349 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.lgbm.raw_diff_z | 0.3446 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.linear.raw | 0.4193 |  | 1 | 11.0 | 0 |
| rank.singletons.sqrt.linear.raw_diff | 0.4039 |  | 1 | 11.0 | 0 |
| rank.singletons.sqrt.linear.raw_diff_z | 0.3651 |  | 1 | 11.0 | 0 |
| rank.singletons.sqrt.xgb.raw | 0.4621 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.xgb.raw_diff | 0.4770 |  | 1 | 11.0 | 1 |
| rank.singletons.sqrt.xgb.raw_diff_z | 0.3397 |  | 1 | 11.0 | 1 |
| rank.spectral.L2.lgbm.raw | 0.3954 |  | 1 | 5.8 | 1 |
| rank.spectral.L2.lgbm.raw_diff | 0.3910 |  | 1 | 6.2 | 2 |
| rank.spectral.L2.lgbm.raw_diff_z | 0.3745 |  | 1 | 6.0 | 2 |
| rank.spectral.L2.linear.raw | 0.3891 |  | 1 | 5.8 | 1 |
| rank.spectral.L2.linear.raw_diff | 0.3734 |  | 1 | 6.2 | 1 |
| rank.spectral.L2.linear.raw_diff_z | 0.3617 |  | 1 | 6.0 | 1 |
| rank.spectral.L2.xgb.raw | 0.3874 |  | 1 | 5.8 | 1 |
| rank.spectral.L2.xgb.raw_diff | 0.3828 |  | 1 | 6.2 | 1 |
| rank.spectral.L2.xgb.raw_diff_z | 0.3697 |  | 1 | 6.0 | 2 |
| rank.spectral.L3.lgbm.raw | 0.4046 |  | 1 | 6.0 | 1 |
| rank.spectral.L3.lgbm.raw_diff | 0.3985 |  | 1 | 7.2 | 1 |
| rank.spectral.L3.lgbm.raw_diff_z | 0.3816 |  | 1 | 7.5 | 2 |
| rank.spectral.L3.linear.raw | 0.4063 |  | 1 | 6.0 | 0 |
| rank.spectral.L3.linear.raw_diff | 0.3871 |  | 1 | 7.2 | 1 |
| rank.spectral.L3.linear.raw_diff_z | 0.3604 |  | 1 | 7.5 | 1 |
| rank.spectral.L3.xgb.raw | 0.3944 |  | 1 | 6.0 | 1 |
| rank.spectral.L3.xgb.raw_diff | 0.3908 |  | 1 | 7.2 | 1 |
| rank.spectral.L3.xgb.raw_diff_z | 0.3746 |  | 1 | 7.5 | 2 |
| rank.spectral.sqrt.lgbm.raw | 0.4046 |  | 1 | 6.0 | 1 |
| rank.spectral.sqrt.lgbm.raw_diff | 0.4010 |  | 1 | 6.0 | 2 |
| rank.spectral.sqrt.lgbm.raw_diff_z | 0.3746 |  | 1 | 6.0 | 2 |
| rank.spectral.sqrt.linear.raw | 0.4063 |  | 1 | 6.0 | 0 |
| rank.spectral.sqrt.linear.raw_diff | 0.3898 |  | 1 | 6.0 | 1 |
| rank.spectral.sqrt.linear.raw_diff_z | 0.3608 |  | 1 | 6.0 | 1 |
| rank.spectral.sqrt.xgb.raw | 0.3944 |  | 1 | 6.0 | 1 |
| rank.spectral.sqrt.xgb.raw_diff | 0.3920 |  | 1 | 6.0 | 1 |
| rank.spectral.sqrt.xgb.raw_diff_z | 0.3685 |  | 1 | 6.0 | 2 |
| rank.varclus.L2.lgbm.raw | 0.3808 |  | 1 | 7.0 | 1 |
| rank.varclus.L2.lgbm.raw_diff | 0.3796 |  | 1 | 6.8 | 1 |
| rank.varclus.L2.lgbm.raw_diff_z | 0.3713 |  | 1 | 6.5 | 1 |
| rank.varclus.L2.linear.raw | 0.3793 |  | 1 | 7.0 | 0 |
| rank.varclus.L2.linear.raw_diff | 0.3651 |  | 1 | 6.8 | 0 |
| rank.varclus.L2.linear.raw_diff_z | 0.3622 |  | 1 | 6.5 | 1 |
| rank.varclus.L2.xgb.raw | 0.3772 |  | 1 | 7.0 | 1 |
| rank.varclus.L2.xgb.raw_diff | 0.3755 |  | 1 | 6.8 | 1 |
| rank.varclus.L2.xgb.raw_diff_z | 0.3622 |  | 1 | 6.5 | 1 |
| rank.varclus.L3.lgbm.raw | 0.3771 |  | 1 | 7.2 | 1 |
| rank.varclus.L3.lgbm.raw_diff | 0.3794 |  | 1 | 8.2 | 1 |
| rank.varclus.L3.lgbm.raw_diff_z | 0.3701 |  | 1 | 7.8 | 1 |
| rank.varclus.L3.linear.raw | 0.3787 |  | 1 | 7.2 | 0 |
| rank.varclus.L3.linear.raw_diff | 0.3649 |  | 1 | 8.2 | 0 |
| rank.varclus.L3.linear.raw_diff_z | 0.3626 |  | 1 | 7.8 | 1 |
| rank.varclus.L3.xgb.raw | 0.3737 |  | 1 | 7.2 | 1 |
| rank.varclus.L3.xgb.raw_diff | 0.3708 |  | 1 | 8.2 | 1 |
| rank.varclus.L3.xgb.raw_diff_z | 0.3620 |  | 1 | 7.8 | 1 |
| rank.varclus.sqrt.lgbm.raw | 0.3771 |  | 1 | 7.2 | 1 |
| rank.varclus.sqrt.lgbm.raw_diff | 0.3780 |  | 1 | 6.8 | 1 |
| rank.varclus.sqrt.lgbm.raw_diff_z | 0.3717 |  | 1 | 6.5 | 1 |
| rank.varclus.sqrt.linear.raw | 0.3787 |  | 1 | 7.2 | 0 |
| rank.varclus.sqrt.linear.raw_diff | 0.3641 |  | 1 | 6.8 | 0 |
| rank.varclus.sqrt.linear.raw_diff_z | 0.3614 |  | 1 | 6.5 | 1 |
| rank.varclus.sqrt.xgb.raw | 0.3737 |  | 1 | 7.2 | 1 |
| rank.varclus.sqrt.xgb.raw_diff | 0.3741 |  | 1 | 6.8 | 1 |
| rank.varclus.sqrt.xgb.raw_diff_z | 0.3617 |  | 1 | 6.5 | 1 |

## jena_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 2.3480 |  | 1 | 7.0 | 4 |
| minmax.expert.L2.lgbm.raw_diff | 2.2657 |  | 1 | 7.8 | 5 |
| minmax.expert.L2.lgbm.raw_diff_z | 2.3976 |  | 1 | 9.0 | 6 |
| minmax.expert.L2.linear.raw | 2.7502 |  | 1 | 7.0 | 2 |
| minmax.expert.L2.linear.raw_diff | 2.6808 |  | 1 | 7.8 | 4 |
| minmax.expert.L2.linear.raw_diff_z | 2.7476 |  | 1 | 9.0 | 4 |
| minmax.expert.L2.xgb.raw | 2.3572 |  | 1 | 7.0 | 3 |
| minmax.expert.L2.xgb.raw_diff | 2.2725 |  | 1 | 7.8 | 4 |
| minmax.expert.L2.xgb.raw_diff_z | 2.4083 |  | 1 | 9.0 | 6 |
| minmax.expert.L3.lgbm.raw | 2.2683 |  | 1 | 8.0 | 4 |
| minmax.expert.L3.lgbm.raw_diff | 2.2680 |  | 1 | 9.0 | 6 |
| minmax.expert.L3.lgbm.raw_diff_z | 2.3624 |  | 1 | 12.2 | 7 |
| minmax.expert.L3.linear.raw | 2.7484 |  | 1 | 8.0 | 2 |
| minmax.expert.L3.linear.raw_diff | 2.6977 |  | 1 | 9.0 | 4 |
| minmax.expert.L3.linear.raw_diff_z | 2.7026 |  | 1 | 12.2 | 6 |
| minmax.expert.L3.xgb.raw | 2.2744 |  | 1 | 8.0 | 3 |
| minmax.expert.L3.xgb.raw_diff | 2.2746 |  | 1 | 9.0 | 5 |
| minmax.expert.L3.xgb.raw_diff_z | 2.3796 |  | 1 | 12.2 | 6 |
| minmax.expert.sqrt.lgbm.raw | 2.3480 |  | 1 | 7.0 | 4 |
| minmax.expert.sqrt.lgbm.raw_diff | 2.2773 |  | 1 | 8.8 | 5 |
| minmax.expert.sqrt.lgbm.raw_diff_z | 2.3854 |  | 1 | 10.0 | 6 |
| minmax.expert.sqrt.linear.raw | 2.7502 |  | 1 | 7.0 | 2 |
| minmax.expert.sqrt.linear.raw_diff | 2.6995 |  | 1 | 8.8 | 4 |
| minmax.expert.sqrt.linear.raw_diff_z | 2.7215 |  | 1 | 10.0 | 5 |
| minmax.expert.sqrt.xgb.raw | 2.3572 |  | 1 | 7.0 | 4 |
| minmax.expert.sqrt.xgb.raw_diff | 2.2844 |  | 1 | 8.8 | 5 |
| minmax.expert.sqrt.xgb.raw_diff_z | 2.4019 |  | 1 | 10.0 | 6 |
| minmax.hier.L2.lgbm.raw | 1.9911 |  | 1 | 11.0 | 4 |
| minmax.hier.L2.lgbm.raw_diff | 2.0003 |  | 1 | 16.0 | 6 |
| minmax.hier.L2.lgbm.raw_diff_z | 2.2153 |  | 1 | 16.2 | 7 |
| minmax.hier.L2.linear.raw | 2.6035 |  | 1 | 11.0 | 3 |
| minmax.hier.L2.linear.raw_diff | 2.5631 |  | 1 | 16.0 | 4 |
| minmax.hier.L2.linear.raw_diff_z | 2.6524 |  | 1 | 16.2 | 5 |
| minmax.hier.L2.xgb.raw | 2.0074 |  | 1 | 11.0 | 4 |
| minmax.hier.L2.xgb.raw_diff | 2.0167 |  | 1 | 16.0 | 5 |
| minmax.hier.L2.xgb.raw_diff_z | 2.2508 |  | 1 | 16.2 | 7 |
| minmax.hier.L3.lgbm.raw | 1.9911 |  | 1 | 11.0 | 5 |
| minmax.hier.L3.lgbm.raw_diff | 2.0155 |  | 1 | 18.0 | 6 |
| minmax.hier.L3.lgbm.raw_diff_z | 2.2194 |  | 1 | 19.0 | 8 |
| minmax.hier.L3.linear.raw | 2.6035 |  | 1 | 11.0 | 3 |
| minmax.hier.L3.linear.raw_diff | 2.6067 |  | 1 | 18.0 | 4 |
| minmax.hier.L3.linear.raw_diff_z | 2.6433 |  | 1 | 19.0 | 6 |
| minmax.hier.L3.xgb.raw | 2.0074 |  | 1 | 11.0 | 5 |
| minmax.hier.L3.xgb.raw_diff | 2.0366 |  | 1 | 18.0 | 6 |
| minmax.hier.L3.xgb.raw_diff_z | 2.2504 |  | 1 | 19.0 | 8 |
| minmax.hier.sqrt.lgbm.raw | 1.9911 |  | 1 | 11.0 | 4 |
| minmax.hier.sqrt.lgbm.raw_diff | 2.0056 |  | 1 | 14.0 | 6 |
| minmax.hier.sqrt.lgbm.raw_diff_z | 2.2145 |  | 1 | 14.0 | 7 |
| minmax.hier.sqrt.linear.raw | 2.6035 |  | 1 | 11.0 | 3 |
| minmax.hier.sqrt.linear.raw_diff | 2.5778 |  | 1 | 14.0 | 4 |
| minmax.hier.sqrt.linear.raw_diff_z | 2.6514 |  | 1 | 14.0 | 5 |
| minmax.hier.sqrt.xgb.raw | 2.0074 |  | 1 | 11.0 | 4 |
| minmax.hier.sqrt.xgb.raw_diff | 2.0259 |  | 1 | 14.0 | 5 |
| minmax.hier.sqrt.xgb.raw_diff_z | 2.2491 |  | 1 | 14.0 | 7 |
| minmax.kmeans.L2.lgbm.raw | 1.9987 |  | 1 | 11.0 | 5 |
| minmax.kmeans.L2.lgbm.raw_diff | 2.0043 |  | 1 | 15.8 | 6 |
| minmax.kmeans.L2.lgbm.raw_diff_z | 2.2259 |  | 1 | 16.0 | 7 |
| minmax.kmeans.L2.linear.raw | 2.6065 |  | 1 | 11.0 | 3 |
| minmax.kmeans.L2.linear.raw_diff | 2.5662 |  | 1 | 15.8 | 4 |
| minmax.kmeans.L2.linear.raw_diff_z | 2.6560 |  | 1 | 16.0 | 6 |
| minmax.kmeans.L2.xgb.raw | 2.0146 |  | 1 | 11.0 | 5 |
| minmax.kmeans.L2.xgb.raw_diff | 2.0228 |  | 1 | 15.8 | 6 |
| minmax.kmeans.L2.xgb.raw_diff_z | 2.2610 |  | 1 | 16.0 | 7 |
| minmax.kmeans.L3.lgbm.raw | 1.9987 |  | 1 | 11.0 | 5 |
| minmax.kmeans.L3.lgbm.raw_diff | 2.0207 |  | 1 | 17.8 | 7 |
| minmax.kmeans.L3.lgbm.raw_diff_z | 2.2286 |  | 1 | 18.8 | 8 |
| minmax.kmeans.L3.linear.raw | 2.6065 |  | 1 | 11.0 | 3 |
| minmax.kmeans.L3.linear.raw_diff | 2.6092 |  | 1 | 17.8 | 5 |
| minmax.kmeans.L3.linear.raw_diff_z | 2.6460 |  | 1 | 18.8 | 6 |
| minmax.kmeans.L3.xgb.raw | 2.0146 |  | 1 | 11.0 | 5 |
| minmax.kmeans.L3.xgb.raw_diff | 2.0419 |  | 1 | 17.8 | 6 |
| minmax.kmeans.L3.xgb.raw_diff_z | 2.2588 |  | 1 | 18.8 | 8 |
| minmax.kmeans.sqrt.lgbm.raw | 1.9987 |  | 1 | 11.0 | 5 |
| minmax.kmeans.sqrt.lgbm.raw_diff | 2.0188 |  | 1 | 14.0 | 6 |
| minmax.kmeans.sqrt.lgbm.raw_diff_z | 2.2267 |  | 1 | 14.0 | 7 |
| minmax.kmeans.sqrt.linear.raw | 2.6065 |  | 1 | 11.0 | 3 |
| minmax.kmeans.sqrt.linear.raw_diff | 2.5783 |  | 1 | 14.0 | 4 |
| minmax.kmeans.sqrt.linear.raw_diff_z | 2.6532 |  | 1 | 14.0 | 6 |
| minmax.kmeans.sqrt.xgb.raw | 2.0146 |  | 1 | 11.0 | 5 |
| minmax.kmeans.sqrt.xgb.raw_diff | 2.0374 |  | 1 | 14.0 | 7 |
| minmax.kmeans.sqrt.xgb.raw_diff_z | 2.2637 |  | 1 | 14.0 | 8 |
| minmax.singletons.L2.lgbm.raw | 1.9522 |  | 1 | 19.0 | 5 |
| minmax.singletons.L2.lgbm.raw_diff | 1.9153 |  | 1 | 27.8 | 6 |
| minmax.singletons.L2.lgbm.raw_diff_z | 2.1268 |  | 1 | 31.0 | 8 |
| minmax.singletons.L2.linear.raw | 2.5426 |  | 1 | 19.0 | 2 |
| minmax.singletons.L2.linear.raw_diff | 2.5379 |  | 1 | 27.8 | 3 |
| minmax.singletons.L2.linear.raw_diff_z | 2.5945 |  | 1 | 31.0 | 4 |
| minmax.singletons.L2.xgb.raw | 1.9755 |  | 1 | 19.0 | 4 |
| minmax.singletons.L2.xgb.raw_diff | 1.9448 |  | 1 | 27.8 | 6 |
| minmax.singletons.L2.xgb.raw_diff_z | 2.1635 |  | 1 | 31.0 | 7 |
| minmax.singletons.L3.lgbm.raw | 1.9522 |  | 1 | 19.0 | 5 |
| minmax.singletons.L3.lgbm.raw_diff | 1.9153 |  | 1 | 27.8 | 6 |
| minmax.singletons.L3.lgbm.raw_diff_z | 2.1323 |  | 1 | 31.8 | 8 |
| minmax.singletons.L3.linear.raw | 2.5426 |  | 1 | 19.0 | 2 |
| minmax.singletons.L3.linear.raw_diff | 2.5379 |  | 1 | 27.8 | 3 |
| minmax.singletons.L3.linear.raw_diff_z | 2.5955 |  | 1 | 31.8 | 5 |
| minmax.singletons.L3.xgb.raw | 1.9755 |  | 1 | 19.0 | 5 |
| minmax.singletons.L3.xgb.raw_diff | 1.9448 |  | 1 | 27.8 | 6 |
| minmax.singletons.L3.xgb.raw_diff_z | 2.1684 |  | 1 | 31.8 | 7 |
| minmax.singletons.sqrt.lgbm.raw | 1.9522 |  | 1 | 19.0 | 5 |
| minmax.singletons.sqrt.lgbm.raw_diff | 1.8936 |  | 1 | 19.0 | 6 |
| minmax.singletons.sqrt.lgbm.raw_diff_z | 2.0530 |  | 1 | 19.0 | 6 |
| minmax.singletons.sqrt.linear.raw | 2.5426 |  | 1 | 19.0 | 2 |
| minmax.singletons.sqrt.linear.raw_diff | 2.8016 |  | 1 | 19.0 | 3 |
| minmax.singletons.sqrt.linear.raw_diff_z | 2.6120 |  | 1 | 19.0 | 3 |
| minmax.singletons.sqrt.xgb.raw | 1.9755 |  | 1 | 19.0 | 5 |
| minmax.singletons.sqrt.xgb.raw_diff | 1.9220 |  | 1 | 19.0 | 6 |
| minmax.singletons.sqrt.xgb.raw_diff_z | 2.0894 |  | 1 | 19.0 | 6 |
| minmax.spectral.L2.lgbm.raw | 2.3845 |  | 1 | 6.0 | 4 |
| minmax.spectral.L2.lgbm.raw_diff | 2.3163 |  | 1 | 8.8 | 5 |
| minmax.spectral.L2.lgbm.raw_diff_z | 2.2996 |  | 1 | 9.0 | 8 |
| minmax.spectral.L2.linear.raw | 2.7283 |  | 1 | 6.0 | 3 |
| minmax.spectral.L2.linear.raw_diff | 2.6536 |  | 1 | 8.8 | 4 |
| minmax.spectral.L2.linear.raw_diff_z | 2.7281 |  | 1 | 9.0 | 5 |
| minmax.spectral.L2.xgb.raw | 2.3898 |  | 1 | 6.0 | 4 |
| minmax.spectral.L2.xgb.raw_diff | 2.3197 |  | 1 | 8.8 | 5 |
| minmax.spectral.L2.xgb.raw_diff_z | 2.3406 |  | 1 | 9.0 | 7 |
| minmax.spectral.L3.lgbm.raw | 2.3845 |  | 1 | 6.0 | 4 |
| minmax.spectral.L3.lgbm.raw_diff | 2.2873 |  | 1 | 9.8 | 6 |
| minmax.spectral.L3.lgbm.raw_diff_z | 2.2762 |  | 1 | 10.0 | 7 |
| minmax.spectral.L3.linear.raw | 2.7283 |  | 1 | 6.0 | 3 |
| minmax.spectral.L3.linear.raw_diff | 2.6485 |  | 1 | 9.8 | 4 |
| minmax.spectral.L3.linear.raw_diff_z | 2.6806 |  | 1 | 10.0 | 6 |
| minmax.spectral.L3.xgb.raw | 2.3898 |  | 1 | 6.0 | 4 |
| minmax.spectral.L3.xgb.raw_diff | 2.2954 |  | 1 | 9.8 | 6 |
| minmax.spectral.L3.xgb.raw_diff_z | 2.3197 |  | 1 | 10.0 | 8 |
| minmax.spectral.sqrt.lgbm.raw | 2.3845 |  | 1 | 6.0 | 5 |
| minmax.spectral.sqrt.lgbm.raw_diff | 2.2452 |  | 1 | 7.0 | 6 |
| minmax.spectral.sqrt.lgbm.raw_diff_z | 2.2709 |  | 1 | 7.0 | 7 |
| minmax.spectral.sqrt.linear.raw | 2.7283 |  | 1 | 6.0 | 3 |
| minmax.spectral.sqrt.linear.raw_diff | 2.6271 |  | 1 | 7.0 | 4 |
| minmax.spectral.sqrt.linear.raw_diff_z | 2.7090 |  | 1 | 7.0 | 6 |
| minmax.spectral.sqrt.xgb.raw | 2.3898 |  | 1 | 6.0 | 4 |
| minmax.spectral.sqrt.xgb.raw_diff | 2.2506 |  | 1 | 7.0 | 6 |
| minmax.spectral.sqrt.xgb.raw_diff_z | 2.3133 |  | 1 | 7.0 | 7 |
| minmax.varclus.L2.lgbm.raw | 2.1369 |  | 1 | 8.2 | 4 |
| minmax.varclus.L2.lgbm.raw_diff | 2.1045 |  | 1 | 10.8 | 5 |
| minmax.varclus.L2.lgbm.raw_diff_z | 2.3087 |  | 1 | 10.8 | 6 |
| minmax.varclus.L2.linear.raw | 2.6685 |  | 1 | 8.2 | 2 |
| minmax.varclus.L2.linear.raw_diff | 2.5861 |  | 1 | 10.8 | 4 |
| minmax.varclus.L2.linear.raw_diff_z | 2.6870 |  | 1 | 10.8 | 4 |
| minmax.varclus.L2.xgb.raw | 2.1556 |  | 1 | 8.2 | 4 |
| minmax.varclus.L2.xgb.raw_diff | 2.1171 |  | 1 | 10.8 | 5 |
| minmax.varclus.L2.xgb.raw_diff_z | 2.3961 |  | 1 | 10.8 | 6 |
| minmax.varclus.L3.lgbm.raw | 2.1369 |  | 1 | 8.2 | 4 |
| minmax.varclus.L3.lgbm.raw_diff | 2.1048 |  | 1 | 12.2 | 6 |
| minmax.varclus.L3.lgbm.raw_diff_z | 2.2978 |  | 1 | 12.2 | 7 |
| minmax.varclus.L3.linear.raw | 2.6685 |  | 1 | 8.2 | 3 |
| minmax.varclus.L3.linear.raw_diff | 2.6042 |  | 1 | 12.2 | 4 |
| minmax.varclus.L3.linear.raw_diff_z | 2.6633 |  | 1 | 12.2 | 6 |
| minmax.varclus.L3.xgb.raw | 2.1556 |  | 1 | 8.2 | 4 |
| minmax.varclus.L3.xgb.raw_diff | 2.1196 |  | 1 | 12.2 | 6 |
| minmax.varclus.L3.xgb.raw_diff_z | 2.3903 |  | 1 | 12.2 | 7 |
| minmax.varclus.sqrt.lgbm.raw | 2.1369 |  | 1 | 8.2 | 4 |
| minmax.varclus.sqrt.lgbm.raw_diff | 2.0716 |  | 1 | 10.0 | 6 |
| minmax.varclus.sqrt.lgbm.raw_diff_z | 2.2981 |  | 1 | 10.0 | 7 |
| minmax.varclus.sqrt.linear.raw | 2.6685 |  | 1 | 8.2 | 3 |
| minmax.varclus.sqrt.linear.raw_diff | 2.5743 |  | 1 | 10.0 | 4 |
| minmax.varclus.sqrt.linear.raw_diff_z | 2.6715 |  | 1 | 10.0 | 5 |
| minmax.varclus.sqrt.xgb.raw | 2.1556 |  | 1 | 8.2 | 4 |
| minmax.varclus.sqrt.xgb.raw_diff | 2.0877 |  | 1 | 10.0 | 5 |
| minmax.varclus.sqrt.xgb.raw_diff_z | 2.3887 |  | 1 | 10.0 | 6 |
| rank.expert.L2.lgbm.raw | 2.2933 |  | 1 | 7.0 | 5 |
| rank.expert.L2.lgbm.raw_diff | 2.2895 |  | 1 | 9.0 | 7 |
| rank.expert.L2.lgbm.raw_diff_z | 2.3900 |  | 1 | 9.0 | 9 |
| rank.expert.L2.linear.raw | 2.7446 |  | 1 | 7.0 | 4 |
| rank.expert.L2.linear.raw_diff | 2.7622 |  | 1 | 9.0 | 6 |
| rank.expert.L2.linear.raw_diff_z | 2.7184 |  | 1 | 9.0 | 7 |
| rank.expert.L2.xgb.raw | 2.2975 |  | 1 | 7.0 | 6 |
| rank.expert.L2.xgb.raw_diff | 2.2956 |  | 1 | 9.0 | 7 |
| rank.expert.L2.xgb.raw_diff_z | 2.4026 |  | 1 | 9.0 | 8 |
| rank.expert.L3.lgbm.raw | 2.2369 |  | 1 | 9.0 | 5 |
| rank.expert.L3.lgbm.raw_diff | 2.2769 |  | 1 | 11.0 | 8 |
| rank.expert.L3.lgbm.raw_diff_z | 2.3669 |  | 1 | 10.0 | 10 |
| rank.expert.L3.linear.raw | 2.7266 |  | 1 | 9.0 | 3 |
| rank.expert.L3.linear.raw_diff | 2.7365 |  | 1 | 11.0 | 6 |
| rank.expert.L3.linear.raw_diff_z | 2.6904 |  | 1 | 10.0 | 8 |
| rank.expert.L3.xgb.raw | 2.2488 |  | 1 | 9.0 | 4 |
| rank.expert.L3.xgb.raw_diff | 2.2818 |  | 1 | 11.0 | 7 |
| rank.expert.L3.xgb.raw_diff_z | 2.3807 |  | 1 | 10.0 | 10 |
| rank.expert.sqrt.lgbm.raw | 2.2933 |  | 1 | 7.0 | 5 |
| rank.expert.sqrt.lgbm.raw_diff | 2.2895 |  | 1 | 9.0 | 7 |
| rank.expert.sqrt.lgbm.raw_diff_z | 2.3900 |  | 1 | 9.0 | 9 |
| rank.expert.sqrt.linear.raw | 2.7446 |  | 1 | 7.0 | 3 |
| rank.expert.sqrt.linear.raw_diff | 2.7622 |  | 1 | 9.0 | 6 |
| rank.expert.sqrt.linear.raw_diff_z | 2.7184 |  | 1 | 9.0 | 8 |
| rank.expert.sqrt.xgb.raw | 2.2975 |  | 1 | 7.0 | 5 |
| rank.expert.sqrt.xgb.raw_diff | 2.2956 |  | 1 | 9.0 | 7 |
| rank.expert.sqrt.xgb.raw_diff_z | 2.4026 |  | 1 | 9.0 | 9 |
| rank.hier.L2.lgbm.raw | 1.9825 |  | 1 | 11.0 | 6 |
| rank.hier.L2.lgbm.raw_diff | 2.0320 |  | 1 | 16.5 | 8 |
| rank.hier.L2.lgbm.raw_diff_z | 2.1965 |  | 1 | 16.5 | 10 |
| rank.hier.L2.linear.raw | 2.6705 |  | 1 | 11.0 | 4 |
| rank.hier.L2.linear.raw_diff | 2.7282 |  | 1 | 16.5 | 5 |
| rank.hier.L2.linear.raw_diff_z | 2.6669 |  | 1 | 16.5 | 8 |
| rank.hier.L2.xgb.raw | 1.9991 |  | 1 | 11.0 | 5 |
| rank.hier.L2.xgb.raw_diff | 2.0482 |  | 1 | 16.5 | 7 |
| rank.hier.L2.xgb.raw_diff_z | 2.2068 |  | 1 | 16.5 | 9 |
| rank.hier.L3.lgbm.raw | 1.9813 |  | 1 | 12.0 | 6 |
| rank.hier.L3.lgbm.raw_diff | 2.0513 |  | 1 | 17.5 | 8 |
| rank.hier.L3.lgbm.raw_diff_z | 2.1782 |  | 1 | 18.0 | 10 |
| rank.hier.L3.linear.raw | 2.6734 |  | 1 | 12.0 | 4 |
| rank.hier.L3.linear.raw_diff | 2.7313 |  | 1 | 17.5 | 6 |
| rank.hier.L3.linear.raw_diff_z | 2.6712 |  | 1 | 18.0 | 9 |
| rank.hier.L3.xgb.raw | 1.9938 |  | 1 | 12.0 | 5 |
| rank.hier.L3.xgb.raw_diff | 2.0774 |  | 1 | 17.5 | 7 |
| rank.hier.L3.xgb.raw_diff_z | 2.1924 |  | 1 | 18.0 | 10 |
| rank.hier.sqrt.lgbm.raw | 1.9813 |  | 1 | 12.0 | 5 |
| rank.hier.sqrt.lgbm.raw_diff | 2.0496 |  | 1 | 14.0 | 8 |
| rank.hier.sqrt.lgbm.raw_diff_z | 2.2078 |  | 1 | 13.0 | 10 |
| rank.hier.sqrt.linear.raw | 2.6734 |  | 1 | 12.0 | 4 |
| rank.hier.sqrt.linear.raw_diff | 2.7181 |  | 1 | 14.0 | 6 |
| rank.hier.sqrt.linear.raw_diff_z | 2.6782 |  | 1 | 13.0 | 8 |
| rank.hier.sqrt.xgb.raw | 1.9938 |  | 1 | 12.0 | 5 |
| rank.hier.sqrt.xgb.raw_diff | 2.0711 |  | 1 | 14.0 | 7 |
| rank.hier.sqrt.xgb.raw_diff_z | 2.2198 |  | 1 | 13.0 | 9 |
| rank.kmeans.L2.lgbm.raw | 1.9815 |  | 1 | 11.0 | 6 |
| rank.kmeans.L2.lgbm.raw_diff | 2.0198 |  | 1 | 16.0 | 8 |
| rank.kmeans.L2.lgbm.raw_diff_z | 2.2118 |  | 1 | 16.0 | 10 |
| rank.kmeans.L2.linear.raw | 2.6773 |  | 1 | 11.0 | 4 |
| rank.kmeans.L2.linear.raw_diff | 2.7229 |  | 1 | 16.0 | 6 |
| rank.kmeans.L2.linear.raw_diff_z | 2.6690 |  | 1 | 16.0 | 8 |
| rank.kmeans.L2.xgb.raw | 2.0034 |  | 1 | 11.0 | 5 |
| rank.kmeans.L2.xgb.raw_diff | 2.0371 |  | 1 | 16.0 | 7 |
| rank.kmeans.L2.xgb.raw_diff_z | 2.2208 |  | 1 | 16.0 | 10 |
| rank.kmeans.L3.lgbm.raw | 1.9793 |  | 1 | 12.0 | 6 |
| rank.kmeans.L3.lgbm.raw_diff | 2.0392 |  | 1 | 17.0 | 9 |
| rank.kmeans.L3.lgbm.raw_diff_z | 2.1871 |  | 1 | 17.5 | 12 |
| rank.kmeans.L3.linear.raw | 2.6805 |  | 1 | 12.0 | 4 |
| rank.kmeans.L3.linear.raw_diff | 2.7259 |  | 1 | 17.0 | 7 |
| rank.kmeans.L3.linear.raw_diff_z | 2.6693 |  | 1 | 17.5 | 9 |
| rank.kmeans.L3.xgb.raw | 1.9983 |  | 1 | 12.0 | 6 |
| rank.kmeans.L3.xgb.raw_diff | 2.0647 |  | 1 | 17.0 | 9 |
| rank.kmeans.L3.xgb.raw_diff_z | 2.2006 |  | 1 | 17.5 | 11 |
| rank.kmeans.sqrt.lgbm.raw | 1.9793 |  | 1 | 12.0 | 6 |
| rank.kmeans.sqrt.lgbm.raw_diff | 2.0550 |  | 1 | 14.0 | 8 |
| rank.kmeans.sqrt.lgbm.raw_diff_z | 2.2217 |  | 1 | 13.0 | 11 |
| rank.kmeans.sqrt.linear.raw | 2.6805 |  | 1 | 12.0 | 4 |
| rank.kmeans.sqrt.linear.raw_diff | 2.7209 |  | 1 | 14.0 | 6 |
| rank.kmeans.sqrt.linear.raw_diff_z | 2.6792 |  | 1 | 13.0 | 9 |
| rank.kmeans.sqrt.xgb.raw | 1.9983 |  | 1 | 12.0 | 6 |
| rank.kmeans.sqrt.xgb.raw_diff | 2.0770 |  | 1 | 14.0 | 8 |
| rank.kmeans.sqrt.xgb.raw_diff_z | 2.2339 |  | 1 | 13.0 | 10 |
| rank.singletons.L2.lgbm.raw | 1.9494 |  | 1 | 19.0 | 6 |
| rank.singletons.L2.lgbm.raw_diff | 2.0615 |  | 1 | 36.0 | 8 |
| rank.singletons.L2.lgbm.raw_diff_z | 2.1050 |  | 1 | 35.5 | 10 |
| rank.singletons.L2.linear.raw | 2.5846 |  | 1 | 19.0 | 3 |
| rank.singletons.L2.linear.raw_diff | 2.7305 |  | 1 | 36.0 | 5 |
| rank.singletons.L2.linear.raw_diff_z | 2.6089 |  | 1 | 35.5 | 7 |
| rank.singletons.L2.xgb.raw | 1.9723 |  | 1 | 19.0 | 6 |
| rank.singletons.L2.xgb.raw_diff | 2.0795 |  | 1 | 36.0 | 7 |
| rank.singletons.L2.xgb.raw_diff_z | 2.1270 |  | 1 | 35.5 | 9 |
| rank.singletons.L3.lgbm.raw | 1.9494 |  | 1 | 19.0 | 6 |
| rank.singletons.L3.lgbm.raw_diff | 2.0615 |  | 1 | 36.0 | 8 |
| rank.singletons.L3.lgbm.raw_diff_z | 2.0556 |  | 1 | 38.8 | 11 |
| rank.singletons.L3.linear.raw | 2.5846 |  | 1 | 19.0 | 3 |
| rank.singletons.L3.linear.raw_diff | 2.7305 |  | 1 | 36.0 | 5 |
| rank.singletons.L3.linear.raw_diff_z | 2.5983 |  | 1 | 38.8 | 8 |
| rank.singletons.L3.xgb.raw | 1.9723 |  | 1 | 19.0 | 5 |
| rank.singletons.L3.xgb.raw_diff | 2.0795 |  | 1 | 36.0 | 8 |
| rank.singletons.L3.xgb.raw_diff_z | 2.0763 |  | 1 | 38.8 | 10 |
| rank.singletons.sqrt.lgbm.raw | 1.9494 |  | 1 | 19.0 | 6 |
| rank.singletons.sqrt.lgbm.raw_diff | 1.8931 |  | 1 | 19.0 | 8 |
| rank.singletons.sqrt.lgbm.raw_diff_z | 2.0534 |  | 1 | 19.0 | 9 |
| rank.singletons.sqrt.linear.raw | 2.5846 |  | 1 | 19.0 | 3 |
| rank.singletons.sqrt.linear.raw_diff | 2.6303 |  | 1 | 19.0 | 4 |
| rank.singletons.sqrt.linear.raw_diff_z | 2.6161 |  | 1 | 19.0 | 6 |
| rank.singletons.sqrt.xgb.raw | 1.9723 |  | 1 | 19.0 | 6 |
| rank.singletons.sqrt.xgb.raw_diff | 1.9213 |  | 1 | 19.0 | 7 |
| rank.singletons.sqrt.xgb.raw_diff_z | 2.0796 |  | 1 | 19.0 | 8 |
| rank.spectral.L2.lgbm.raw | 2.3702 |  | 1 | 6.0 | 4 |
| rank.spectral.L2.lgbm.raw_diff | 2.3224 |  | 1 | 9.0 | 7 |
| rank.spectral.L2.lgbm.raw_diff_z | 2.2876 |  | 1 | 9.0 | 8 |
| rank.spectral.L2.linear.raw | 2.7583 |  | 1 | 6.0 | 4 |
| rank.spectral.L2.linear.raw_diff | 2.8176 |  | 1 | 9.0 | 6 |
| rank.spectral.L2.linear.raw_diff_z | 2.7136 |  | 1 | 9.0 | 7 |
| rank.spectral.L2.xgb.raw | 2.3588 |  | 1 | 6.0 | 4 |
| rank.spectral.L2.xgb.raw_diff | 2.3237 |  | 1 | 9.0 | 7 |
| rank.spectral.L2.xgb.raw_diff_z | 2.2961 |  | 1 | 9.0 | 9 |
| rank.spectral.L3.lgbm.raw | 2.3598 |  | 1 | 7.0 | 5 |
| rank.spectral.L3.lgbm.raw_diff | 2.3498 |  | 1 | 10.0 | 7 |
| rank.spectral.L3.lgbm.raw_diff_z | 2.2876 |  | 1 | 9.5 | 10 |
| rank.spectral.L3.linear.raw | 2.7663 |  | 1 | 7.0 | 4 |
| rank.spectral.L3.linear.raw_diff | 2.8014 |  | 1 | 10.0 | 6 |
| rank.spectral.L3.linear.raw_diff_z | 2.7143 |  | 1 | 9.5 | 8 |
| rank.spectral.L3.xgb.raw | 2.3511 |  | 1 | 7.0 | 5 |
| rank.spectral.L3.xgb.raw_diff | 2.3499 |  | 1 | 10.0 | 7 |
| rank.spectral.L3.xgb.raw_diff_z | 2.2962 |  | 1 | 9.5 | 10 |
| rank.spectral.sqrt.lgbm.raw | 2.3598 |  | 1 | 7.0 | 5 |
| rank.spectral.sqrt.lgbm.raw_diff | 2.2854 |  | 1 | 7.0 | 7 |
| rank.spectral.sqrt.lgbm.raw_diff_z | 2.2660 |  | 1 | 6.0 | 9 |
| rank.spectral.sqrt.linear.raw | 2.7663 |  | 1 | 7.0 | 4 |
| rank.spectral.sqrt.linear.raw_diff | 2.7152 |  | 1 | 7.0 | 5 |
| rank.spectral.sqrt.linear.raw_diff_z | 2.6969 |  | 1 | 6.0 | 8 |
| rank.spectral.sqrt.xgb.raw | 2.3511 |  | 1 | 7.0 | 5 |
| rank.spectral.sqrt.xgb.raw_diff | 2.2900 |  | 1 | 7.0 | 7 |
| rank.spectral.sqrt.xgb.raw_diff_z | 2.2826 |  | 1 | 6.0 | 9 |
| rank.varclus.L2.lgbm.raw | 2.0977 |  | 1 | 8.5 | 5 |
| rank.varclus.L2.lgbm.raw_diff | 2.1055 |  | 1 | 10.8 | 8 |
| rank.varclus.L2.lgbm.raw_diff_z | 2.2836 |  | 1 | 10.8 | 10 |
| rank.varclus.L2.linear.raw | 2.6981 |  | 1 | 8.5 | 4 |
| rank.varclus.L2.linear.raw_diff | 2.7544 |  | 1 | 10.8 | 6 |
| rank.varclus.L2.linear.raw_diff_z | 2.7230 |  | 1 | 10.8 | 8 |
| rank.varclus.L2.xgb.raw | 2.1103 |  | 1 | 8.5 | 4 |
| rank.varclus.L2.xgb.raw_diff | 2.1178 |  | 1 | 10.8 | 7 |
| rank.varclus.L2.xgb.raw_diff_z | 2.3033 |  | 1 | 10.8 | 9 |
| rank.varclus.L3.lgbm.raw | 2.0895 |  | 1 | 9.5 | 5 |
| rank.varclus.L3.lgbm.raw_diff | 2.1177 |  | 1 | 11.8 | 8 |
| rank.varclus.L3.lgbm.raw_diff_z | 2.2544 |  | 1 | 12.5 | 10 |
| rank.varclus.L3.linear.raw | 2.7010 |  | 1 | 9.5 | 4 |
| rank.varclus.L3.linear.raw_diff | 2.7481 |  | 1 | 11.8 | 6 |
| rank.varclus.L3.linear.raw_diff_z | 2.7223 |  | 1 | 12.5 | 9 |
| rank.varclus.L3.xgb.raw | 2.1026 |  | 1 | 9.5 | 5 |
| rank.varclus.L3.xgb.raw_diff | 2.1398 |  | 1 | 11.8 | 7 |
| rank.varclus.L3.xgb.raw_diff_z | 2.2760 |  | 1 | 12.5 | 10 |
| rank.varclus.sqrt.lgbm.raw | 2.0895 |  | 1 | 9.5 | 5 |
| rank.varclus.sqrt.lgbm.raw_diff | 2.0829 |  | 1 | 10.0 | 8 |
| rank.varclus.sqrt.lgbm.raw_diff_z | 2.2846 |  | 1 | 9.0 | 10 |
| rank.varclus.sqrt.linear.raw | 2.7010 |  | 1 | 9.5 | 4 |
| rank.varclus.sqrt.linear.raw_diff | 2.6920 |  | 1 | 10.0 | 6 |
| rank.varclus.sqrt.linear.raw_diff_z | 2.6988 |  | 1 | 9.0 | 8 |
| rank.varclus.sqrt.xgb.raw | 2.1026 |  | 1 | 9.5 | 5 |
| rank.varclus.sqrt.xgb.raw_diff | 2.1046 |  | 1 | 10.0 | 7 |
| rank.varclus.sqrt.xgb.raw_diff_z | 2.3091 |  | 1 | 9.0 | 9 |

## jena_frost — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 0.2435 |  | 1 | 6.0 | 5 |
| minmax.expert.L2.lgbm.raw_diff | 0.2435 |  | 1 | 6.0 | 5 |
| minmax.expert.L2.lgbm.raw_diff_z | 0.2381 |  | 1 | 6.2 | 6 |
| minmax.expert.L2.linear.raw | 0.2019 |  | 1 | 6.0 | 2 |
| minmax.expert.L2.linear.raw_diff | 0.2019 |  | 1 | 6.0 | 3 |
| minmax.expert.L2.linear.raw_diff_z | 0.2011 |  | 1 | 6.2 | 4 |
| minmax.expert.L2.xgb.raw | 0.2262 |  | 1 | 6.0 | 4 |
| minmax.expert.L2.xgb.raw_diff | 0.2262 |  | 1 | 6.0 | 5 |
| minmax.expert.L2.xgb.raw_diff_z | 0.2229 |  | 1 | 6.2 | 5 |
| minmax.expert.L3.lgbm.raw | 0.2403 |  | 1 | 6.8 | 5 |
| minmax.expert.L3.lgbm.raw_diff | 0.2403 |  | 1 | 6.8 | 6 |
| minmax.expert.L3.lgbm.raw_diff_z | 0.2352 |  | 1 | 7.0 | 7 |
| minmax.expert.L3.linear.raw | 0.1986 |  | 1 | 6.8 | 2 |
| minmax.expert.L3.linear.raw_diff | 0.1986 |  | 1 | 6.8 | 4 |
| minmax.expert.L3.linear.raw_diff_z | 0.1979 |  | 1 | 7.0 | 5 |
| minmax.expert.L3.xgb.raw | 0.2232 |  | 1 | 6.8 | 4 |
| minmax.expert.L3.xgb.raw_diff | 0.2232 |  | 1 | 6.8 | 4 |
| minmax.expert.L3.xgb.raw_diff_z | 0.2200 |  | 1 | 7.0 | 6 |
| minmax.expert.sqrt.lgbm.raw | 0.2435 |  | 1 | 6.0 | 4 |
| minmax.expert.sqrt.lgbm.raw_diff | 0.2435 |  | 1 | 6.0 | 6 |
| minmax.expert.sqrt.lgbm.raw_diff_z | 0.2381 |  | 1 | 6.2 | 7 |
| minmax.expert.sqrt.linear.raw | 0.2019 |  | 1 | 6.0 | 2 |
| minmax.expert.sqrt.linear.raw_diff | 0.2019 |  | 1 | 6.0 | 4 |
| minmax.expert.sqrt.linear.raw_diff_z | 0.2011 |  | 1 | 6.2 | 4 |
| minmax.expert.sqrt.xgb.raw | 0.2262 |  | 1 | 6.0 | 4 |
| minmax.expert.sqrt.xgb.raw_diff | 0.2262 |  | 1 | 6.0 | 5 |
| minmax.expert.sqrt.xgb.raw_diff_z | 0.2229 |  | 1 | 6.2 | 6 |
| minmax.hier.L2.lgbm.raw | 0.2288 |  | 1 | 10.0 | 5 |
| minmax.hier.L2.lgbm.raw_diff | 0.2296 |  | 1 | 13.5 | 6 |
| minmax.hier.L2.lgbm.raw_diff_z | 0.2151 |  | 1 | 12.8 | 7 |
| minmax.hier.L2.linear.raw | 0.1956 |  | 1 | 10.0 | 3 |
| minmax.hier.L2.linear.raw_diff | 0.1957 |  | 1 | 13.5 | 4 |
| minmax.hier.L2.linear.raw_diff_z | 0.1944 |  | 1 | 12.8 | 4 |
| minmax.hier.L2.xgb.raw | 0.2084 |  | 1 | 10.0 | 4 |
| minmax.hier.L2.xgb.raw_diff | 0.2094 |  | 1 | 13.5 | 5 |
| minmax.hier.L2.xgb.raw_diff_z | 0.2046 |  | 1 | 12.8 | 6 |
| minmax.hier.L3.lgbm.raw | 0.2288 |  | 1 | 10.0 | 5 |
| minmax.hier.L3.lgbm.raw_diff | 0.2296 |  | 1 | 13.8 | 6 |
| minmax.hier.L3.lgbm.raw_diff_z | 0.2154 |  | 1 | 13.2 | 7 |
| minmax.hier.L3.linear.raw | 0.1956 |  | 1 | 10.0 | 2 |
| minmax.hier.L3.linear.raw_diff | 0.1958 |  | 1 | 13.8 | 4 |
| minmax.hier.L3.linear.raw_diff_z | 0.1948 |  | 1 | 13.2 | 5 |
| minmax.hier.L3.xgb.raw | 0.2084 |  | 1 | 10.0 | 4 |
| minmax.hier.L3.xgb.raw_diff | 0.2092 |  | 1 | 13.8 | 4 |
| minmax.hier.L3.xgb.raw_diff_z | 0.2049 |  | 1 | 13.2 | 6 |
| minmax.hier.sqrt.lgbm.raw | 0.2288 |  | 1 | 10.0 | 7 |
| minmax.hier.sqrt.lgbm.raw_diff | 0.2310 |  | 1 | 10.0 | 9 |
| minmax.hier.sqrt.lgbm.raw_diff_z | 0.2178 |  | 1 | 10.0 | 8 |
| minmax.hier.sqrt.linear.raw | 0.1956 |  | 1 | 10.0 | 2 |
| minmax.hier.sqrt.linear.raw_diff | 0.1955 |  | 1 | 10.0 | 3 |
| minmax.hier.sqrt.linear.raw_diff_z | 0.1945 |  | 1 | 10.0 | 5 |
| minmax.hier.sqrt.xgb.raw | 0.2084 |  | 1 | 10.0 | 4 |
| minmax.hier.sqrt.xgb.raw_diff | 0.2119 |  | 1 | 10.0 | 5 |
| minmax.hier.sqrt.xgb.raw_diff_z | 0.2057 |  | 1 | 10.0 | 6 |
| minmax.kmeans.L2.lgbm.raw | 0.2307 |  | 1 | 9.8 | 7 |
| minmax.kmeans.L2.lgbm.raw_diff | 0.2312 |  | 1 | 13.2 | 7 |
| minmax.kmeans.L2.lgbm.raw_diff_z | 0.2196 |  | 1 | 12.5 | 8 |
| minmax.kmeans.L2.linear.raw | 0.1962 |  | 1 | 9.8 | 3 |
| minmax.kmeans.L2.linear.raw_diff | 0.1964 |  | 1 | 13.2 | 5 |
| minmax.kmeans.L2.linear.raw_diff_z | 0.1950 |  | 1 | 12.5 | 6 |
| minmax.kmeans.L2.xgb.raw | 0.2095 |  | 1 | 9.8 | 6 |
| minmax.kmeans.L2.xgb.raw_diff | 0.2103 |  | 1 | 13.2 | 7 |
| minmax.kmeans.L2.xgb.raw_diff_z | 0.2027 |  | 1 | 12.5 | 8 |
| minmax.kmeans.L3.lgbm.raw | 0.2307 |  | 1 | 9.8 | 6 |
| minmax.kmeans.L3.lgbm.raw_diff | 0.2312 |  | 1 | 13.5 | 7 |
| minmax.kmeans.L3.lgbm.raw_diff_z | 0.2198 |  | 1 | 13.0 | 8 |
| minmax.kmeans.L3.linear.raw | 0.1962 |  | 1 | 9.8 | 3 |
| minmax.kmeans.L3.linear.raw_diff | 0.1965 |  | 1 | 13.5 | 4 |
| minmax.kmeans.L3.linear.raw_diff_z | 0.1953 |  | 1 | 13.0 | 5 |
| minmax.kmeans.L3.xgb.raw | 0.2095 |  | 1 | 9.8 | 6 |
| minmax.kmeans.L3.xgb.raw_diff | 0.2101 |  | 1 | 13.5 | 6 |
| minmax.kmeans.L3.xgb.raw_diff_z | 0.2030 |  | 1 | 13.0 | 7 |
| minmax.kmeans.sqrt.lgbm.raw | 0.2307 |  | 1 | 9.8 | 6 |
| minmax.kmeans.sqrt.lgbm.raw_diff | 0.2358 |  | 1 | 9.8 | 6 |
| minmax.kmeans.sqrt.lgbm.raw_diff_z | 0.2222 |  | 1 | 9.8 | 8 |
| minmax.kmeans.sqrt.linear.raw | 0.1962 |  | 1 | 9.8 | 3 |
| minmax.kmeans.sqrt.linear.raw_diff | 0.1962 |  | 1 | 9.8 | 5 |
| minmax.kmeans.sqrt.linear.raw_diff_z | 0.1949 |  | 1 | 9.8 | 6 |
| minmax.kmeans.sqrt.xgb.raw | 0.2095 |  | 1 | 9.8 | 5 |
| minmax.kmeans.sqrt.xgb.raw_diff | 0.2128 |  | 1 | 9.8 | 6 |
| minmax.kmeans.sqrt.xgb.raw_diff_z | 0.2043 |  | 1 | 9.8 | 6 |
| minmax.singletons.L2.lgbm.raw | 0.2208 |  | 1 | 19.0 | 6 |
| minmax.singletons.L2.lgbm.raw_diff | 0.2228 |  | 1 | 22.5 | 7 |
| minmax.singletons.L2.lgbm.raw_diff_z | 0.2091 |  | 1 | 22.8 | 8 |
| minmax.singletons.L2.linear.raw | 0.1897 |  | 1 | 19.0 | 2 |
| minmax.singletons.L2.linear.raw_diff | 0.1902 |  | 1 | 22.5 | 3 |
| minmax.singletons.L2.linear.raw_diff_z | 0.1892 |  | 1 | 22.8 | 4 |
| minmax.singletons.L2.xgb.raw | 0.2038 |  | 1 | 19.0 | 4 |
| minmax.singletons.L2.xgb.raw_diff | 0.2016 |  | 1 | 22.5 | 6 |
| minmax.singletons.L2.xgb.raw_diff_z | 0.1978 |  | 1 | 22.8 | 6 |
| minmax.singletons.L3.lgbm.raw | 0.2208 |  | 1 | 19.0 | 6 |
| minmax.singletons.L3.lgbm.raw_diff | 0.2228 |  | 1 | 22.5 | 6 |
| minmax.singletons.L3.lgbm.raw_diff_z | 0.2091 |  | 1 | 22.8 | 7 |
| minmax.singletons.L3.linear.raw | 0.1897 |  | 1 | 19.0 | 2 |
| minmax.singletons.L3.linear.raw_diff | 0.1902 |  | 1 | 22.5 | 3 |
| minmax.singletons.L3.linear.raw_diff_z | 0.1892 |  | 1 | 22.8 | 4 |
| minmax.singletons.L3.xgb.raw | 0.2038 |  | 1 | 19.0 | 5 |
| minmax.singletons.L3.xgb.raw_diff | 0.2016 |  | 1 | 22.5 | 6 |
| minmax.singletons.L3.xgb.raw_diff_z | 0.1978 |  | 1 | 22.8 | 6 |
| minmax.singletons.sqrt.lgbm.raw | 0.2208 |  | 1 | 19.0 | 6 |
| minmax.singletons.sqrt.lgbm.raw_diff | 0.2243 |  | 1 | 19.0 | 7 |
| minmax.singletons.sqrt.lgbm.raw_diff_z | 0.2132 |  | 1 | 19.0 | 7 |
| minmax.singletons.sqrt.linear.raw | 0.1897 |  | 1 | 19.0 | 2 |
| minmax.singletons.sqrt.linear.raw_diff | 0.1899 |  | 1 | 19.0 | 3 |
| minmax.singletons.sqrt.linear.raw_diff_z | 0.1888 |  | 1 | 19.0 | 3 |
| minmax.singletons.sqrt.xgb.raw | 0.2038 |  | 1 | 19.0 | 5 |
| minmax.singletons.sqrt.xgb.raw_diff | 0.2028 |  | 1 | 19.0 | 5 |
| minmax.singletons.sqrt.xgb.raw_diff_z | 0.1996 |  | 1 | 19.0 | 6 |
| minmax.spectral.L2.lgbm.raw | 0.2493 |  | 1 | 6.0 | 6 |
| minmax.spectral.L2.lgbm.raw_diff | 0.2474 |  | 1 | 7.0 | 7 |
| minmax.spectral.L2.lgbm.raw_diff_z | 0.2224 |  | 1 | 6.2 | 8 |
| minmax.spectral.L2.linear.raw | 0.2002 |  | 1 | 6.0 | 3 |
| minmax.spectral.L2.linear.raw_diff | 0.2002 |  | 1 | 7.0 | 4 |
| minmax.spectral.L2.linear.raw_diff_z | 0.2032 |  | 1 | 6.2 | 4 |
| minmax.spectral.L2.xgb.raw | 0.2255 |  | 1 | 6.0 | 6 |
| minmax.spectral.L2.xgb.raw_diff | 0.2244 |  | 1 | 7.0 | 6 |
| minmax.spectral.L2.xgb.raw_diff_z | 0.2098 |  | 1 | 6.2 | 7 |
| minmax.spectral.L3.lgbm.raw | 0.2493 |  | 1 | 6.0 | 6 |
| minmax.spectral.L3.lgbm.raw_diff | 0.2474 |  | 1 | 7.0 | 6 |
| minmax.spectral.L3.lgbm.raw_diff_z | 0.2232 |  | 1 | 6.5 | 8 |
| minmax.spectral.L3.linear.raw | 0.2002 |  | 1 | 6.0 | 3 |
| minmax.spectral.L3.linear.raw_diff | 0.2002 |  | 1 | 7.0 | 4 |
| minmax.spectral.L3.linear.raw_diff_z | 0.2036 |  | 1 | 6.5 | 6 |
| minmax.spectral.L3.xgb.raw | 0.2255 |  | 1 | 6.0 | 6 |
| minmax.spectral.L3.xgb.raw_diff | 0.2244 |  | 1 | 7.0 | 6 |
| minmax.spectral.L3.xgb.raw_diff_z | 0.2107 |  | 1 | 6.5 | 7 |
| minmax.spectral.sqrt.lgbm.raw | 0.2493 |  | 1 | 6.0 | 5 |
| minmax.spectral.sqrt.lgbm.raw_diff | 0.2493 |  | 1 | 6.0 | 6 |
| minmax.spectral.sqrt.lgbm.raw_diff_z | 0.2256 |  | 1 | 6.2 | 7 |
| minmax.spectral.sqrt.linear.raw | 0.2002 |  | 1 | 6.0 | 3 |
| minmax.spectral.sqrt.linear.raw_diff | 0.2002 |  | 1 | 6.0 | 4 |
| minmax.spectral.sqrt.linear.raw_diff_z | 0.2038 |  | 1 | 6.2 | 5 |
| minmax.spectral.sqrt.xgb.raw | 0.2255 |  | 1 | 6.0 | 4 |
| minmax.spectral.sqrt.xgb.raw_diff | 0.2255 |  | 1 | 6.0 | 6 |
| minmax.spectral.sqrt.xgb.raw_diff_z | 0.2127 |  | 1 | 6.2 | 7 |
| minmax.varclus.L2.lgbm.raw | 0.2455 |  | 1 | 7.5 | 5 |
| minmax.varclus.L2.lgbm.raw_diff | 0.2444 |  | 1 | 8.2 | 6 |
| minmax.varclus.L2.lgbm.raw_diff_z | 0.2279 |  | 1 | 8.2 | 10 |
| minmax.varclus.L2.linear.raw | 0.2001 |  | 1 | 7.5 | 3 |
| minmax.varclus.L2.linear.raw_diff | 0.1995 |  | 1 | 8.2 | 4 |
| minmax.varclus.L2.linear.raw_diff_z | 0.1981 |  | 1 | 8.2 | 5 |
| minmax.varclus.L2.xgb.raw | 0.2268 |  | 1 | 7.5 | 4 |
| minmax.varclus.L2.xgb.raw_diff | 0.2236 |  | 1 | 8.2 | 5 |
| minmax.varclus.L2.xgb.raw_diff_z | 0.2121 |  | 1 | 8.2 | 6 |
| minmax.varclus.L3.lgbm.raw | 0.2450 |  | 1 | 7.8 | 10 |
| minmax.varclus.L3.lgbm.raw_diff | 0.2443 |  | 1 | 9.0 | 13 |
| minmax.varclus.L3.lgbm.raw_diff_z | 0.2282 |  | 1 | 9.0 | 16 |
| minmax.varclus.L3.linear.raw | 0.1992 |  | 1 | 7.8 | 3 |
| minmax.varclus.L3.linear.raw_diff | 0.1999 |  | 1 | 9.0 | 9 |
| minmax.varclus.L3.linear.raw_diff_z | 0.1983 |  | 1 | 9.0 | 10 |
| minmax.varclus.L3.xgb.raw | 0.2260 |  | 1 | 7.8 | 4 |
| minmax.varclus.L3.xgb.raw_diff | 0.2243 |  | 1 | 9.0 | 5 |
| minmax.varclus.L3.xgb.raw_diff_z | 0.2124 |  | 1 | 9.0 | 6 |
| minmax.varclus.sqrt.lgbm.raw | 0.2455 |  | 1 | 7.5 | 5 |
| minmax.varclus.sqrt.lgbm.raw_diff | 0.2483 |  | 1 | 7.8 | 7 |
| minmax.varclus.sqrt.lgbm.raw_diff_z | 0.2303 |  | 1 | 7.8 | 8 |
| minmax.varclus.sqrt.linear.raw | 0.2001 |  | 1 | 7.5 | 6 |
| minmax.varclus.sqrt.linear.raw_diff | 0.1999 |  | 1 | 7.8 | 8 |
| minmax.varclus.sqrt.linear.raw_diff_z | 0.1989 |  | 1 | 7.8 | 9 |
| minmax.varclus.sqrt.xgb.raw | 0.2268 |  | 1 | 7.5 | 4 |
| minmax.varclus.sqrt.xgb.raw_diff | 0.2255 |  | 1 | 7.8 | 5 |
| minmax.varclus.sqrt.xgb.raw_diff_z | 0.2145 |  | 1 | 7.8 | 6 |
| rank.expert.L2.lgbm.raw | 0.2437 |  | 1 | 5.8 | 6 |
| rank.expert.L2.lgbm.raw_diff | 0.2437 |  | 1 | 5.8 | 9 |
| rank.expert.L2.lgbm.raw_diff_z | 0.2437 |  | 1 | 5.8 | 12 |
| rank.expert.L2.linear.raw | 0.2090 |  | 1 | 5.8 | 3 |
| rank.expert.L2.linear.raw_diff | 0.2090 |  | 1 | 5.8 | 5 |
| rank.expert.L2.linear.raw_diff_z | 0.2090 |  | 1 | 5.8 | 7 |
| rank.expert.L2.xgb.raw | 0.2258 |  | 1 | 5.8 | 4 |
| rank.expert.L2.xgb.raw_diff | 0.2258 |  | 1 | 5.8 | 7 |
| rank.expert.L2.xgb.raw_diff_z | 0.2258 |  | 1 | 5.8 | 9 |
| rank.expert.L3.lgbm.raw | 0.2437 |  | 1 | 5.8 | 6 |
| rank.expert.L3.lgbm.raw_diff | 0.2440 |  | 1 | 6.2 | 8 |
| rank.expert.L3.lgbm.raw_diff_z | 0.2440 |  | 1 | 6.2 | 10 |
| rank.expert.L3.linear.raw | 0.2090 |  | 1 | 5.8 | 5 |
| rank.expert.L3.linear.raw_diff | 0.2104 |  | 1 | 6.2 | 7 |
| rank.expert.L3.linear.raw_diff_z | 0.2104 |  | 1 | 6.2 | 10 |
| rank.expert.L3.xgb.raw | 0.2258 |  | 1 | 5.8 | 5 |
| rank.expert.L3.xgb.raw_diff | 0.2268 |  | 1 | 6.2 | 6 |
| rank.expert.L3.xgb.raw_diff_z | 0.2268 |  | 1 | 6.2 | 9 |
| rank.expert.sqrt.lgbm.raw | 0.2437 |  | 1 | 5.8 | 6 |
| rank.expert.sqrt.lgbm.raw_diff | 0.2437 |  | 1 | 5.8 | 8 |
| rank.expert.sqrt.lgbm.raw_diff_z | 0.2437 |  | 1 | 5.8 | 10 |
| rank.expert.sqrt.linear.raw | 0.2090 |  | 1 | 5.8 | 4 |
| rank.expert.sqrt.linear.raw_diff | 0.2090 |  | 1 | 5.8 | 6 |
| rank.expert.sqrt.linear.raw_diff_z | 0.2090 |  | 1 | 5.8 | 8 |
| rank.expert.sqrt.xgb.raw | 0.2258 |  | 1 | 5.8 | 5 |
| rank.expert.sqrt.xgb.raw_diff | 0.2258 |  | 1 | 5.8 | 6 |
| rank.expert.sqrt.xgb.raw_diff_z | 0.2258 |  | 1 | 5.8 | 8 |
| rank.hier.L2.lgbm.raw | 0.2293 |  | 1 | 10.0 | 6 |
| rank.hier.L2.lgbm.raw_diff | 0.2287 |  | 1 | 13.2 | 8 |
| rank.hier.L2.lgbm.raw_diff_z | 0.2202 |  | 1 | 13.0 | 9 |
| rank.hier.L2.linear.raw | 0.1993 |  | 1 | 10.0 | 3 |
| rank.hier.L2.linear.raw_diff | 0.1992 |  | 1 | 13.2 | 5 |
| rank.hier.L2.linear.raw_diff_z | 0.1976 |  | 1 | 13.0 | 7 |
| rank.hier.L2.xgb.raw | 0.2069 |  | 1 | 10.0 | 5 |
| rank.hier.L2.xgb.raw_diff | 0.2115 |  | 1 | 13.2 | 7 |
| rank.hier.L2.xgb.raw_diff_z | 0.2067 |  | 1 | 13.0 | 9 |
| rank.hier.L3.lgbm.raw | 0.2293 |  | 1 | 10.0 | 8 |
| rank.hier.L3.lgbm.raw_diff | 0.2304 |  | 1 | 13.8 | 8 |
| rank.hier.L3.lgbm.raw_diff_z | 0.2241 |  | 1 | 13.8 | 10 |
| rank.hier.L3.linear.raw | 0.1993 |  | 1 | 10.0 | 3 |
| rank.hier.L3.linear.raw_diff | 0.2002 |  | 1 | 13.8 | 5 |
| rank.hier.L3.linear.raw_diff_z | 0.1985 |  | 1 | 13.8 | 10 |
| rank.hier.L3.xgb.raw | 0.2069 |  | 1 | 10.0 | 5 |
| rank.hier.L3.xgb.raw_diff | 0.2130 |  | 1 | 13.8 | 7 |
| rank.hier.L3.xgb.raw_diff_z | 0.2086 |  | 1 | 13.8 | 9 |
| rank.hier.sqrt.lgbm.raw | 0.2293 |  | 1 | 10.0 | 6 |
| rank.hier.sqrt.lgbm.raw_diff | 0.2315 |  | 1 | 10.0 | 8 |
| rank.hier.sqrt.lgbm.raw_diff_z | 0.2177 |  | 1 | 10.0 | 9 |
| rank.hier.sqrt.linear.raw | 0.1993 |  | 1 | 10.0 | 3 |
| rank.hier.sqrt.linear.raw_diff | 0.2000 |  | 1 | 10.0 | 6 |
| rank.hier.sqrt.linear.raw_diff_z | 0.1981 |  | 1 | 10.0 | 7 |
| rank.hier.sqrt.xgb.raw | 0.2069 |  | 1 | 10.0 | 5 |
| rank.hier.sqrt.xgb.raw_diff | 0.2113 |  | 1 | 10.0 | 6 |
| rank.hier.sqrt.xgb.raw_diff_z | 0.2056 |  | 1 | 10.0 | 8 |
| rank.kmeans.L2.lgbm.raw | 0.2321 |  | 1 | 9.8 | 7 |
| rank.kmeans.L2.lgbm.raw_diff | 0.2283 |  | 1 | 13.0 | 9 |
| rank.kmeans.L2.lgbm.raw_diff_z | 0.2192 |  | 1 | 12.8 | 11 |
| rank.kmeans.L2.linear.raw | 0.1996 |  | 1 | 9.8 | 4 |
| rank.kmeans.L2.linear.raw_diff | 0.1993 |  | 1 | 13.0 | 6 |
| rank.kmeans.L2.linear.raw_diff_z | 0.1978 |  | 1 | 12.8 | 8 |
| rank.kmeans.L2.xgb.raw | 0.2087 |  | 1 | 9.8 | 5 |
| rank.kmeans.L2.xgb.raw_diff | 0.2109 |  | 1 | 13.0 | 8 |
| rank.kmeans.L2.xgb.raw_diff_z | 0.2073 |  | 1 | 12.8 | 10 |
| rank.kmeans.L3.lgbm.raw | 0.2321 |  | 1 | 9.8 | 6 |
| rank.kmeans.L3.lgbm.raw_diff | 0.2299 |  | 1 | 13.5 | 9 |
| rank.kmeans.L3.lgbm.raw_diff_z | 0.2243 |  | 1 | 13.5 | 10 |
| rank.kmeans.L3.linear.raw | 0.1996 |  | 1 | 9.8 | 4 |
| rank.kmeans.L3.linear.raw_diff | 0.2004 |  | 1 | 13.5 | 6 |
| rank.kmeans.L3.linear.raw_diff_z | 0.1985 |  | 1 | 13.5 | 8 |
| rank.kmeans.L3.xgb.raw | 0.2087 |  | 1 | 9.8 | 6 |
| rank.kmeans.L3.xgb.raw_diff | 0.2124 |  | 1 | 13.5 | 7 |
| rank.kmeans.L3.xgb.raw_diff_z | 0.2088 |  | 1 | 13.5 | 9 |
| rank.kmeans.sqrt.lgbm.raw | 0.2321 |  | 1 | 9.8 | 6 |
| rank.kmeans.sqrt.lgbm.raw_diff | 0.2347 |  | 1 | 9.8 | 8 |
| rank.kmeans.sqrt.lgbm.raw_diff_z | 0.2210 |  | 1 | 9.8 | 10 |
| rank.kmeans.sqrt.linear.raw | 0.1996 |  | 1 | 9.8 | 4 |
| rank.kmeans.sqrt.linear.raw_diff | 0.2005 |  | 1 | 9.8 | 6 |
| rank.kmeans.sqrt.linear.raw_diff_z | 0.1986 |  | 1 | 9.8 | 8 |
| rank.kmeans.sqrt.xgb.raw | 0.2087 |  | 1 | 9.8 | 6 |
| rank.kmeans.sqrt.xgb.raw_diff | 0.2114 |  | 1 | 9.8 | 8 |
| rank.kmeans.sqrt.xgb.raw_diff_z | 0.2045 |  | 1 | 9.8 | 9 |
| rank.singletons.L2.lgbm.raw | 0.2202 |  | 1 | 19.0 | 7 |
| rank.singletons.L2.lgbm.raw_diff | 0.2209 |  | 1 | 22.8 | 9 |
| rank.singletons.L2.lgbm.raw_diff_z | 0.2139 |  | 1 | 23.2 | 11 |
| rank.singletons.L2.linear.raw | 0.1970 |  | 1 | 19.0 | 3 |
| rank.singletons.L2.linear.raw_diff | 0.1980 |  | 1 | 22.8 | 6 |
| rank.singletons.L2.linear.raw_diff_z | 0.1959 |  | 1 | 23.2 | 8 |
| rank.singletons.L2.xgb.raw | 0.2015 |  | 1 | 19.0 | 6 |
| rank.singletons.L2.xgb.raw_diff | 0.2035 |  | 1 | 22.8 | 8 |
| rank.singletons.L2.xgb.raw_diff_z | 0.2007 |  | 1 | 23.2 | 10 |
| rank.singletons.L3.lgbm.raw | 0.2202 |  | 1 | 19.0 | 7 |
| rank.singletons.L3.lgbm.raw_diff | 0.2209 |  | 1 | 22.8 | 9 |
| rank.singletons.L3.lgbm.raw_diff_z | 0.2147 |  | 1 | 23.5 | 10 |
| rank.singletons.L3.linear.raw | 0.1970 |  | 1 | 19.0 | 3 |
| rank.singletons.L3.linear.raw_diff | 0.1980 |  | 1 | 22.8 | 5 |
| rank.singletons.L3.linear.raw_diff_z | 0.1957 |  | 1 | 23.5 | 7 |
| rank.singletons.L3.xgb.raw | 0.2015 |  | 1 | 19.0 | 5 |
| rank.singletons.L3.xgb.raw_diff | 0.2035 |  | 1 | 22.8 | 7 |
| rank.singletons.L3.xgb.raw_diff_z | 0.1999 |  | 1 | 23.5 | 9 |
| rank.singletons.sqrt.lgbm.raw | 0.2202 |  | 1 | 19.0 | 6 |
| rank.singletons.sqrt.lgbm.raw_diff | 0.2242 |  | 1 | 19.0 | 8 |
| rank.singletons.sqrt.lgbm.raw_diff_z | 0.2109 |  | 1 | 19.0 | 9 |
| rank.singletons.sqrt.linear.raw | 0.1970 |  | 1 | 19.0 | 3 |
| rank.singletons.sqrt.linear.raw_diff | 0.1977 |  | 1 | 19.0 | 5 |
| rank.singletons.sqrt.linear.raw_diff_z | 0.1948 |  | 1 | 19.0 | 6 |
| rank.singletons.sqrt.xgb.raw | 0.2015 |  | 1 | 19.0 | 6 |
| rank.singletons.sqrt.xgb.raw_diff | 0.2039 |  | 1 | 19.0 | 7 |
| rank.singletons.sqrt.xgb.raw_diff_z | 0.1989 |  | 1 | 19.0 | 8 |
| rank.spectral.L2.lgbm.raw | 0.2503 |  | 1 | 6.0 | 6 |
| rank.spectral.L2.lgbm.raw_diff | 0.2464 |  | 1 | 7.0 | 8 |
| rank.spectral.L2.lgbm.raw_diff_z | 0.2338 |  | 1 | 6.8 | 10 |
| rank.spectral.L2.linear.raw | 0.2074 |  | 1 | 6.0 | 4 |
| rank.spectral.L2.linear.raw_diff | 0.2071 |  | 1 | 7.0 | 6 |
| rank.spectral.L2.linear.raw_diff_z | 0.2064 |  | 1 | 6.8 | 7 |
| rank.spectral.L2.xgb.raw | 0.2279 |  | 1 | 6.0 | 6 |
| rank.spectral.L2.xgb.raw_diff | 0.2259 |  | 1 | 7.0 | 7 |
| rank.spectral.L2.xgb.raw_diff_z | 0.2173 |  | 1 | 6.8 | 9 |
| rank.spectral.L3.lgbm.raw | 0.2503 |  | 1 | 6.0 | 6 |
| rank.spectral.L3.lgbm.raw_diff | 0.2464 |  | 1 | 7.0 | 9 |
| rank.spectral.L3.lgbm.raw_diff_z | 0.2338 |  | 1 | 6.8 | 11 |
| rank.spectral.L3.linear.raw | 0.2074 |  | 1 | 6.0 | 4 |
| rank.spectral.L3.linear.raw_diff | 0.2071 |  | 1 | 7.0 | 6 |
| rank.spectral.L3.linear.raw_diff_z | 0.2064 |  | 1 | 6.8 | 8 |
| rank.spectral.L3.xgb.raw | 0.2279 |  | 1 | 6.0 | 5 |
| rank.spectral.L3.xgb.raw_diff | 0.2259 |  | 1 | 7.0 | 8 |
| rank.spectral.L3.xgb.raw_diff_z | 0.2173 |  | 1 | 6.8 | 11 |
| rank.spectral.sqrt.lgbm.raw | 0.2503 |  | 1 | 6.0 | 8 |
| rank.spectral.sqrt.lgbm.raw_diff | 0.2503 |  | 1 | 6.0 | 15 |
| rank.spectral.sqrt.lgbm.raw_diff_z | 0.2257 |  | 1 | 6.0 | 23 |
| rank.spectral.sqrt.linear.raw | 0.2074 |  | 1 | 6.0 | 4 |
| rank.spectral.sqrt.linear.raw_diff | 0.2074 |  | 1 | 6.0 | 6 |
| rank.spectral.sqrt.linear.raw_diff_z | 0.2074 |  | 1 | 6.0 | 8 |
| rank.spectral.sqrt.xgb.raw | 0.2279 |  | 1 | 6.0 | 12 |
| rank.spectral.sqrt.xgb.raw_diff | 0.2279 |  | 1 | 6.0 | 11 |
| rank.spectral.sqrt.xgb.raw_diff_z | 0.2105 |  | 1 | 6.0 | 12 |
| rank.varclus.L2.lgbm.raw | 0.2450 |  | 1 | 7.2 | 6 |
| rank.varclus.L2.lgbm.raw_diff | 0.2422 |  | 1 | 8.2 | 8 |
| rank.varclus.L2.lgbm.raw_diff_z | 0.2337 |  | 1 | 8.5 | 9 |
| rank.varclus.L2.linear.raw | 0.2040 |  | 1 | 7.2 | 3 |
| rank.varclus.L2.linear.raw_diff | 0.2033 |  | 1 | 8.2 | 5 |
| rank.varclus.L2.linear.raw_diff_z | 0.2019 |  | 1 | 8.5 | 7 |
| rank.varclus.L2.xgb.raw | 0.2221 |  | 1 | 7.2 | 5 |
| rank.varclus.L2.xgb.raw_diff | 0.2207 |  | 1 | 8.2 | 7 |
| rank.varclus.L2.xgb.raw_diff_z | 0.2164 |  | 1 | 8.5 | 9 |
| rank.varclus.L3.lgbm.raw | 0.2450 |  | 1 | 7.2 | 6 |
| rank.varclus.L3.lgbm.raw_diff | 0.2421 |  | 1 | 8.8 | 8 |
| rank.varclus.L3.lgbm.raw_diff_z | 0.2332 |  | 1 | 8.8 | 10 |
| rank.varclus.L3.linear.raw | 0.2040 |  | 1 | 7.2 | 3 |
| rank.varclus.L3.linear.raw_diff | 0.2037 |  | 1 | 8.8 | 5 |
| rank.varclus.L3.linear.raw_diff_z | 0.2024 |  | 1 | 8.8 | 8 |
| rank.varclus.L3.xgb.raw | 0.2221 |  | 1 | 7.2 | 5 |
| rank.varclus.L3.xgb.raw_diff | 0.2216 |  | 1 | 8.8 | 7 |
| rank.varclus.L3.xgb.raw_diff_z | 0.2162 |  | 1 | 8.8 | 9 |
| rank.varclus.sqrt.lgbm.raw | 0.2450 |  | 1 | 7.2 | 6 |
| rank.varclus.sqrt.lgbm.raw_diff | 0.2466 |  | 1 | 7.8 | 8 |
| rank.varclus.sqrt.lgbm.raw_diff_z | 0.2300 |  | 1 | 8.0 | 10 |
| rank.varclus.sqrt.linear.raw | 0.2040 |  | 1 | 7.2 | 3 |
| rank.varclus.sqrt.linear.raw_diff | 0.2043 |  | 1 | 7.8 | 5 |
| rank.varclus.sqrt.linear.raw_diff_z | 0.2015 |  | 1 | 8.0 | 7 |
| rank.varclus.sqrt.xgb.raw | 0.2221 |  | 1 | 7.2 | 5 |
| rank.varclus.sqrt.xgb.raw_diff | 0.2232 |  | 1 | 7.8 | 6 |
| rank.varclus.sqrt.xgb.raw_diff_z | 0.2135 |  | 1 | 8.0 | 8 |

## occupancy — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 0.0362 |  | 1 | 4.8 | 0 |
| minmax.expert.L2.lgbm.raw_diff | 0.0463 |  | 1 | 5.0 | 0 |
| minmax.expert.L2.lgbm.raw_mean | 0.0805 |  | 1 | 5.2 | 0 |
| minmax.expert.L2.linear.raw | 0.0336 |  | 1 | 4.8 | 0 |
| minmax.expert.L2.linear.raw_diff | 0.0330 |  | 1 | 5.0 | 0 |
| minmax.expert.L2.linear.raw_mean | 0.0393 |  | 1 | 5.2 | 0 |
| minmax.expert.L2.xgb.raw | 0.0215 |  | 1 | 4.8 | 0 |
| minmax.expert.L2.xgb.raw_diff | 0.0375 |  | 1 | 5.0 | 0 |
| minmax.expert.L2.xgb.raw_mean | 0.0707 |  | 1 | 5.2 | 0 |
| minmax.expert.L3.lgbm.raw | 0.0362 |  | 1 | 4.8 | 0 |
| minmax.expert.L3.lgbm.raw_diff | 0.0463 |  | 1 | 5.0 | 0 |
| minmax.expert.L3.lgbm.raw_mean | 0.0805 |  | 1 | 5.2 | 0 |
| minmax.expert.L3.linear.raw | 0.0336 |  | 1 | 4.8 | 0 |
| minmax.expert.L3.linear.raw_diff | 0.0330 |  | 1 | 5.0 | 0 |
| minmax.expert.L3.linear.raw_mean | 0.0393 |  | 1 | 5.2 | 0 |
| minmax.expert.L3.xgb.raw | 0.0215 |  | 1 | 4.8 | 0 |
| minmax.expert.L3.xgb.raw_diff | 0.0375 |  | 1 | 5.0 | 0 |
| minmax.expert.L3.xgb.raw_mean | 0.0707 |  | 1 | 5.2 | 0 |
| minmax.expert.sqrt.lgbm.raw | 0.0362 |  | 1 | 4.8 | 0 |
| minmax.expert.sqrt.lgbm.raw_diff | 0.0463 |  | 1 | 5.0 | 0 |
| minmax.expert.sqrt.lgbm.raw_mean | 0.0805 |  | 1 | 5.2 | 0 |
| minmax.expert.sqrt.linear.raw | 0.0336 |  | 1 | 4.8 | 0 |
| minmax.expert.sqrt.linear.raw_diff | 0.0330 |  | 1 | 5.0 | 0 |
| minmax.expert.sqrt.linear.raw_mean | 0.0393 |  | 1 | 5.2 | 0 |
| minmax.expert.sqrt.xgb.raw | 0.0215 |  | 1 | 4.8 | 0 |
| minmax.expert.sqrt.xgb.raw_diff | 0.0375 |  | 1 | 5.0 | 0 |
| minmax.expert.sqrt.xgb.raw_mean | 0.0707 |  | 1 | 5.2 | 0 |
| minmax.hier.L2.lgbm.raw | 0.0863 |  | 1 | 3.0 | 0 |
| minmax.hier.L2.lgbm.raw_diff | 0.0858 |  | 1 | 3.0 | 0 |
| minmax.hier.L2.lgbm.raw_mean | 0.0824 |  | 1 | 3.2 | 0 |
| minmax.hier.L2.linear.raw | 0.0503 |  | 1 | 3.0 | 0 |
| minmax.hier.L2.linear.raw_diff | 0.0517 |  | 1 | 3.0 | 0 |
| minmax.hier.L2.linear.raw_mean | 0.0495 |  | 1 | 3.2 | 0 |
| minmax.hier.L2.xgb.raw | 0.0580 |  | 1 | 3.0 | 0 |
| minmax.hier.L2.xgb.raw_diff | 0.0566 |  | 1 | 3.0 | 0 |
| minmax.hier.L2.xgb.raw_mean | 0.0566 |  | 1 | 3.2 | 0 |
| minmax.hier.L3.lgbm.raw | 0.0863 |  | 1 | 3.0 | 0 |
| minmax.hier.L3.lgbm.raw_diff | 0.0858 |  | 1 | 3.0 | 0 |
| minmax.hier.L3.lgbm.raw_mean | 0.0824 |  | 1 | 3.2 | 0 |
| minmax.hier.L3.linear.raw | 0.0503 |  | 1 | 3.0 | 0 |
| minmax.hier.L3.linear.raw_diff | 0.0517 |  | 1 | 3.0 | 0 |
| minmax.hier.L3.linear.raw_mean | 0.0495 |  | 1 | 3.2 | 0 |
| minmax.hier.L3.xgb.raw | 0.0580 |  | 1 | 3.0 | 0 |
| minmax.hier.L3.xgb.raw_diff | 0.0566 |  | 1 | 3.0 | 0 |
| minmax.hier.L3.xgb.raw_mean | 0.0566 |  | 1 | 3.2 | 0 |
| minmax.hier.sqrt.lgbm.raw | 0.0863 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.lgbm.raw_diff | 0.0858 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.lgbm.raw_mean | 0.0825 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.linear.raw | 0.0503 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.linear.raw_diff | 0.0517 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.linear.raw_mean | 0.0483 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.xgb.raw | 0.0580 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.xgb.raw_diff | 0.0566 |  | 1 | 3.0 | 0 |
| minmax.hier.sqrt.xgb.raw_mean | 0.0558 |  | 1 | 3.0 | 0 |
| minmax.kmeans.L2.lgbm.raw | 0.0830 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L2.lgbm.raw_diff | 0.0825 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L2.lgbm.raw_mean | 0.0830 |  | 1 | 3.5 | 1 |
| minmax.kmeans.L2.linear.raw | 0.0474 |  | 1 | 3.2 | 0 |
| minmax.kmeans.L2.linear.raw_diff | 0.0487 |  | 1 | 3.2 | 0 |
| minmax.kmeans.L2.linear.raw_mean | 0.0482 |  | 1 | 3.5 | 0 |
| minmax.kmeans.L2.xgb.raw | 0.0550 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L2.xgb.raw_diff | 0.0536 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L2.xgb.raw_mean | 0.0559 |  | 1 | 3.5 | 1 |
| minmax.kmeans.L3.lgbm.raw | 0.0830 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L3.lgbm.raw_diff | 0.0825 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L3.lgbm.raw_mean | 0.0830 |  | 1 | 3.5 | 1 |
| minmax.kmeans.L3.linear.raw | 0.0474 |  | 1 | 3.2 | 0 |
| minmax.kmeans.L3.linear.raw_diff | 0.0487 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L3.linear.raw_mean | 0.0482 |  | 1 | 3.5 | 0 |
| minmax.kmeans.L3.xgb.raw | 0.0550 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L3.xgb.raw_diff | 0.0536 |  | 1 | 3.2 | 1 |
| minmax.kmeans.L3.xgb.raw_mean | 0.0559 |  | 1 | 3.5 | 1 |
| minmax.kmeans.sqrt.lgbm.raw | 0.0830 |  | 1 | 3.2 | 1 |
| minmax.kmeans.sqrt.lgbm.raw_diff | 0.0825 |  | 1 | 3.2 | 1 |
| minmax.kmeans.sqrt.lgbm.raw_mean | 0.0831 |  | 1 | 3.2 | 1 |
| minmax.kmeans.sqrt.linear.raw | 0.0474 |  | 1 | 3.2 | 0 |
| minmax.kmeans.sqrt.linear.raw_diff | 0.0487 |  | 1 | 3.2 | 0 |
| minmax.kmeans.sqrt.linear.raw_mean | 0.0471 |  | 1 | 3.2 | 1 |
| minmax.kmeans.sqrt.xgb.raw | 0.0550 |  | 1 | 3.2 | 1 |
| minmax.kmeans.sqrt.xgb.raw_diff | 0.0536 |  | 1 | 3.2 | 1 |
| minmax.kmeans.sqrt.xgb.raw_mean | 0.0551 |  | 1 | 3.2 | 1 |
| minmax.singletons.L2.lgbm.raw | 0.0449 |  | 1 | 7.8 | 0 |
| minmax.singletons.L2.lgbm.raw_diff | 0.0387 |  | 1 | 8.2 | 0 |
| minmax.singletons.L2.lgbm.raw_mean | 0.0463 |  | 1 | 9.2 | 0 |
| minmax.singletons.L2.linear.raw | 0.0350 |  | 1 | 7.8 | 0 |
| minmax.singletons.L2.linear.raw_diff | 0.0338 |  | 1 | 8.2 | 0 |
| minmax.singletons.L2.linear.raw_mean | 0.0776 |  | 1 | 9.2 | 0 |
| minmax.singletons.L2.xgb.raw | 0.0315 |  | 1 | 7.8 | 0 |
| minmax.singletons.L2.xgb.raw_diff | 0.0269 |  | 1 | 8.2 | 0 |
| minmax.singletons.L2.xgb.raw_mean | 0.0458 |  | 1 | 9.2 | 0 |
| minmax.singletons.L3.lgbm.raw | 0.0449 |  | 1 | 7.8 | 0 |
| minmax.singletons.L3.lgbm.raw_diff | 0.0387 |  | 1 | 8.2 | 0 |
| minmax.singletons.L3.lgbm.raw_mean | 0.0463 |  | 1 | 9.2 | 0 |
| minmax.singletons.L3.linear.raw | 0.0350 |  | 1 | 7.8 | 0 |
| minmax.singletons.L3.linear.raw_diff | 0.0338 |  | 1 | 8.2 | 0 |
| minmax.singletons.L3.linear.raw_mean | 0.0776 |  | 1 | 9.2 | 0 |
| minmax.singletons.L3.xgb.raw | 0.0315 |  | 1 | 7.8 | 0 |
| minmax.singletons.L3.xgb.raw_diff | 0.0269 |  | 1 | 8.2 | 0 |
| minmax.singletons.L3.xgb.raw_mean | 0.0458 |  | 1 | 9.2 | 0 |
| minmax.singletons.sqrt.lgbm.raw | 0.0449 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.lgbm.raw_diff | 0.0487 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.lgbm.raw_mean | 0.0502 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.linear.raw | 0.0350 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.linear.raw_diff | 0.0330 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.linear.raw_mean | 0.0381 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.xgb.raw | 0.0315 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.xgb.raw_diff | 0.0215 |  | 1 | 7.8 | 0 |
| minmax.singletons.sqrt.xgb.raw_mean | 0.0386 |  | 1 | 7.8 | 0 |
| minmax.spectral.L2.lgbm.raw | 0.2107 |  | 1 | 3.5 | 1 |
| minmax.spectral.L2.lgbm.raw_diff | 0.0667 |  | 1 | 4.2 | 1 |
| minmax.spectral.L2.lgbm.raw_mean | 0.1827 |  | 1 | 4.0 | 1 |
| minmax.spectral.L2.linear.raw | 0.0620 |  | 1 | 3.5 | 0 |
| minmax.spectral.L2.linear.raw_diff | 0.0373 |  | 1 | 4.2 | 0 |
| minmax.spectral.L2.linear.raw_mean | 0.0699 |  | 1 | 4.0 | 0 |
| minmax.spectral.L2.xgb.raw | 0.1145 |  | 1 | 3.5 | 0 |
| minmax.spectral.L2.xgb.raw_diff | 0.0330 |  | 1 | 4.2 | 1 |
| minmax.spectral.L2.xgb.raw_mean | 0.1387 |  | 1 | 4.0 | 1 |
| minmax.spectral.L3.lgbm.raw | 0.2107 |  | 1 | 3.5 | 1 |
| minmax.spectral.L3.lgbm.raw_diff | 0.0667 |  | 1 | 4.2 | 1 |
| minmax.spectral.L3.lgbm.raw_mean | 0.1827 |  | 1 | 4.0 | 1 |
| minmax.spectral.L3.linear.raw | 0.0620 |  | 1 | 3.5 | 0 |
| minmax.spectral.L3.linear.raw_diff | 0.0373 |  | 1 | 4.2 | 0 |
| minmax.spectral.L3.linear.raw_mean | 0.0699 |  | 1 | 4.0 | 0 |
| minmax.spectral.L3.xgb.raw | 0.1145 |  | 1 | 3.5 | 1 |
| minmax.spectral.L3.xgb.raw_diff | 0.0330 |  | 1 | 4.2 | 1 |
| minmax.spectral.L3.xgb.raw_mean | 0.1387 |  | 1 | 4.0 | 1 |
| minmax.spectral.sqrt.lgbm.raw | 0.2107 |  | 1 | 3.5 | 0 |
| minmax.spectral.sqrt.lgbm.raw_diff | 0.0667 |  | 1 | 4.2 | 1 |
| minmax.spectral.sqrt.lgbm.raw_mean | 0.1827 |  | 1 | 4.0 | 1 |
| minmax.spectral.sqrt.linear.raw | 0.0620 |  | 1 | 3.5 | 0 |
| minmax.spectral.sqrt.linear.raw_diff | 0.0373 |  | 1 | 4.2 | 0 |
| minmax.spectral.sqrt.linear.raw_mean | 0.0699 |  | 1 | 4.0 | 0 |
| minmax.spectral.sqrt.xgb.raw | 0.1145 |  | 1 | 3.5 | 0 |
| minmax.spectral.sqrt.xgb.raw_diff | 0.0330 |  | 1 | 4.2 | 0 |
| minmax.spectral.sqrt.xgb.raw_mean | 0.1387 |  | 1 | 4.0 | 0 |
| minmax.varclus.L2.lgbm.raw | 0.1000 |  | 1 | 4.0 | 0 |
| minmax.varclus.L2.lgbm.raw_diff | 0.0777 |  | 1 | 4.2 | 0 |
| minmax.varclus.L2.lgbm.raw_mean | 0.0930 |  | 1 | 4.2 | 0 |
| minmax.varclus.L2.linear.raw | 0.0434 |  | 1 | 4.0 | 0 |
| minmax.varclus.L2.linear.raw_diff | 0.0437 |  | 1 | 4.2 | 0 |
| minmax.varclus.L2.linear.raw_mean | 0.0397 |  | 1 | 4.2 | 0 |
| minmax.varclus.L2.xgb.raw | 0.0781 |  | 1 | 4.0 | 0 |
| minmax.varclus.L2.xgb.raw_diff | 0.0690 |  | 1 | 4.2 | 0 |
| minmax.varclus.L2.xgb.raw_mean | 0.0784 |  | 1 | 4.2 | 0 |
| minmax.varclus.L3.lgbm.raw | 0.1000 |  | 1 | 4.0 | 0 |
| minmax.varclus.L3.lgbm.raw_diff | 0.0777 |  | 1 | 4.2 | 0 |
| minmax.varclus.L3.lgbm.raw_mean | 0.0930 |  | 1 | 4.2 | 0 |
| minmax.varclus.L3.linear.raw | 0.0434 |  | 1 | 4.0 | 0 |
| minmax.varclus.L3.linear.raw_diff | 0.0437 |  | 1 | 4.2 | 0 |
| minmax.varclus.L3.linear.raw_mean | 0.0397 |  | 1 | 4.2 | 0 |
| minmax.varclus.L3.xgb.raw | 0.0781 |  | 1 | 4.0 | 0 |
| minmax.varclus.L3.xgb.raw_diff | 0.0690 |  | 1 | 4.2 | 0 |
| minmax.varclus.L3.xgb.raw_mean | 0.0784 |  | 1 | 4.2 | 0 |
| minmax.varclus.sqrt.lgbm.raw | 0.1000 |  | 1 | 4.0 | 0 |
| minmax.varclus.sqrt.lgbm.raw_diff | 0.0777 |  | 1 | 4.2 | 0 |
| minmax.varclus.sqrt.lgbm.raw_mean | 0.1146 |  | 1 | 4.0 | 0 |
| minmax.varclus.sqrt.linear.raw | 0.0434 |  | 1 | 4.0 | 0 |
| minmax.varclus.sqrt.linear.raw_diff | 0.0437 |  | 1 | 4.2 | 0 |
| minmax.varclus.sqrt.linear.raw_mean | 0.0434 |  | 1 | 4.0 | 0 |
| minmax.varclus.sqrt.xgb.raw | 0.0781 |  | 1 | 4.0 | 0 |
| minmax.varclus.sqrt.xgb.raw_diff | 0.0690 |  | 1 | 4.2 | 0 |
| minmax.varclus.sqrt.xgb.raw_mean | 0.0808 |  | 1 | 4.0 | 0 |
| rank.expert.L2.lgbm.raw | 0.0342 |  | 1 | 5.0 | 0 |
| rank.expert.L2.lgbm.raw_diff | 0.0342 |  | 1 | 5.0 | 0 |
| rank.expert.L2.lgbm.raw_mean | 0.0368 |  | 1 | 5.0 | 0 |
| rank.expert.L2.linear.raw | 0.0535 |  | 1 | 5.0 | 0 |
| rank.expert.L2.linear.raw_diff | 0.0535 |  | 1 | 5.0 | 0 |
| rank.expert.L2.linear.raw_mean | 0.0578 |  | 1 | 5.0 | 0 |
| rank.expert.L2.xgb.raw | 0.0220 |  | 1 | 5.0 | 0 |
| rank.expert.L2.xgb.raw_diff | 0.0220 |  | 1 | 5.0 | 0 |
| rank.expert.L2.xgb.raw_mean | 0.0262 |  | 1 | 5.0 | 0 |
| rank.expert.L3.lgbm.raw | 0.0342 |  | 1 | 5.0 | 0 |
| rank.expert.L3.lgbm.raw_diff | 0.0342 |  | 1 | 5.0 | 0 |
| rank.expert.L3.lgbm.raw_mean | 0.0368 |  | 1 | 5.0 | 0 |
| rank.expert.L3.linear.raw | 0.0535 |  | 1 | 5.0 | 0 |
| rank.expert.L3.linear.raw_diff | 0.0535 |  | 1 | 5.0 | 0 |
| rank.expert.L3.linear.raw_mean | 0.0578 |  | 1 | 5.0 | 0 |
| rank.expert.L3.xgb.raw | 0.0220 |  | 1 | 5.0 | 0 |
| rank.expert.L3.xgb.raw_diff | 0.0220 |  | 1 | 5.0 | 1 |
| rank.expert.L3.xgb.raw_mean | 0.0262 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.lgbm.raw | 0.0342 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.lgbm.raw_diff | 0.0342 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.lgbm.raw_mean | 0.0368 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.linear.raw | 0.0535 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.linear.raw_diff | 0.0535 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.linear.raw_mean | 0.0578 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.xgb.raw | 0.0220 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.xgb.raw_diff | 0.0220 |  | 1 | 5.0 | 0 |
| rank.expert.sqrt.xgb.raw_mean | 0.0262 |  | 1 | 5.0 | 0 |
| rank.hier.L2.lgbm.raw | 0.0864 |  | 1 | 3.0 | 0 |
| rank.hier.L2.lgbm.raw_diff | 0.0610 |  | 1 | 3.2 | 0 |
| rank.hier.L2.lgbm.raw_mean | 0.0848 |  | 1 | 3.2 | 0 |
| rank.hier.L2.linear.raw | 0.1527 |  | 1 | 3.0 | 0 |
| rank.hier.L2.linear.raw_diff | 0.1791 |  | 1 | 3.2 | 0 |
| rank.hier.L2.linear.raw_mean | 0.0925 |  | 1 | 3.2 | 0 |
| rank.hier.L2.xgb.raw | 0.0649 |  | 1 | 3.0 | 0 |
| rank.hier.L2.xgb.raw_diff | 0.0525 |  | 1 | 3.2 | 0 |
| rank.hier.L2.xgb.raw_mean | 0.0649 |  | 1 | 3.2 | 0 |
| rank.hier.L3.lgbm.raw | 0.0864 |  | 1 | 3.0 | 0 |
| rank.hier.L3.lgbm.raw_diff | 0.0610 |  | 1 | 3.2 | 0 |
| rank.hier.L3.lgbm.raw_mean | 0.0864 |  | 1 | 3.5 | 0 |
| rank.hier.L3.linear.raw | 0.1527 |  | 1 | 3.0 | 0 |
| rank.hier.L3.linear.raw_diff | 0.1791 |  | 1 | 3.2 | 0 |
| rank.hier.L3.linear.raw_mean | 0.0944 |  | 1 | 3.5 | 0 |
| rank.hier.L3.xgb.raw | 0.0649 |  | 1 | 3.0 | 0 |
| rank.hier.L3.xgb.raw_diff | 0.0525 |  | 1 | 3.2 | 0 |
| rank.hier.L3.xgb.raw_mean | 0.0604 |  | 1 | 3.5 | 0 |
| rank.hier.sqrt.lgbm.raw | 0.0864 |  | 1 | 3.0 | 0 |
| rank.hier.sqrt.lgbm.raw_diff | 0.0610 |  | 1 | 3.2 | 0 |
| rank.hier.sqrt.lgbm.raw_mean | 0.0851 |  | 1 | 3.0 | 0 |
| rank.hier.sqrt.linear.raw | 0.1527 |  | 1 | 3.0 | 0 |
| rank.hier.sqrt.linear.raw_diff | 0.1791 |  | 1 | 3.2 | 0 |
| rank.hier.sqrt.linear.raw_mean | 0.0984 |  | 1 | 3.0 | 0 |
| rank.hier.sqrt.xgb.raw | 0.0649 |  | 1 | 3.0 | 0 |
| rank.hier.sqrt.xgb.raw_diff | 0.0525 |  | 1 | 3.2 | 0 |
| rank.hier.sqrt.xgb.raw_mean | 0.0638 |  | 1 | 3.0 | 0 |
| rank.kmeans.L2.lgbm.raw | 0.0839 |  | 1 | 3.2 | 1 |
| rank.kmeans.L2.lgbm.raw_diff | 0.0585 |  | 1 | 3.5 | 1 |
| rank.kmeans.L2.lgbm.raw_mean | 0.0831 |  | 1 | 3.5 | 1 |
| rank.kmeans.L2.linear.raw | 0.1398 |  | 1 | 3.2 | 0 |
| rank.kmeans.L2.linear.raw_diff | 0.1662 |  | 1 | 3.5 | 1 |
| rank.kmeans.L2.linear.raw_mean | 0.0824 |  | 1 | 3.5 | 1 |
| rank.kmeans.L2.xgb.raw | 0.0551 |  | 1 | 3.2 | 0 |
| rank.kmeans.L2.xgb.raw_diff | 0.0427 |  | 1 | 3.5 | 1 |
| rank.kmeans.L2.xgb.raw_mean | 0.0562 |  | 1 | 3.5 | 1 |
| rank.kmeans.L3.lgbm.raw | 0.0839 |  | 1 | 3.2 | 1 |
| rank.kmeans.L3.lgbm.raw_diff | 0.0585 |  | 1 | 3.5 | 1 |
| rank.kmeans.L3.lgbm.raw_mean | 0.0829 |  | 1 | 3.8 | 1 |
| rank.kmeans.L3.linear.raw | 0.1398 |  | 1 | 3.2 | 0 |
| rank.kmeans.L3.linear.raw_diff | 0.1662 |  | 1 | 3.5 | 0 |
| rank.kmeans.L3.linear.raw_mean | 0.0802 |  | 1 | 3.8 | 1 |
| rank.kmeans.L3.xgb.raw | 0.0551 |  | 1 | 3.2 | 1 |
| rank.kmeans.L3.xgb.raw_diff | 0.0427 |  | 1 | 3.5 | 1 |
| rank.kmeans.L3.xgb.raw_mean | 0.0559 |  | 1 | 3.8 | 1 |
| rank.kmeans.sqrt.lgbm.raw | 0.0839 |  | 1 | 3.2 | 1 |
| rank.kmeans.sqrt.lgbm.raw_diff | 0.0585 |  | 1 | 3.5 | 1 |
| rank.kmeans.sqrt.lgbm.raw_mean | 0.0835 |  | 1 | 3.2 | 1 |
| rank.kmeans.sqrt.linear.raw | 0.1398 |  | 1 | 3.2 | 0 |
| rank.kmeans.sqrt.linear.raw_diff | 0.1662 |  | 1 | 3.5 | 1 |
| rank.kmeans.sqrt.linear.raw_mean | 0.0883 |  | 1 | 3.2 | 1 |
| rank.kmeans.sqrt.xgb.raw | 0.0551 |  | 1 | 3.2 | 1 |
| rank.kmeans.sqrt.xgb.raw_diff | 0.0427 |  | 1 | 3.5 | 1 |
| rank.kmeans.sqrt.xgb.raw_mean | 0.0551 |  | 1 | 3.2 | 1 |
| rank.singletons.L2.lgbm.raw | 0.0384 |  | 1 | 7.8 | 0 |
| rank.singletons.L2.lgbm.raw_diff | 0.0465 |  | 1 | 7.8 | 1 |
| rank.singletons.L2.lgbm.raw_mean | 0.0431 |  | 1 | 8.8 | 0 |
| rank.singletons.L2.linear.raw | 0.0582 |  | 1 | 7.8 | 0 |
| rank.singletons.L2.linear.raw_diff | 0.0805 |  | 1 | 7.8 | 0 |
| rank.singletons.L2.linear.raw_mean | 0.0760 |  | 1 | 8.8 | 0 |
| rank.singletons.L2.xgb.raw | 0.0342 |  | 1 | 7.8 | 0 |
| rank.singletons.L2.xgb.raw_diff | 0.0219 |  | 1 | 7.8 | 0 |
| rank.singletons.L2.xgb.raw_mean | 0.0306 |  | 1 | 8.8 | 0 |
| rank.singletons.L3.lgbm.raw | 0.0384 |  | 1 | 7.8 | 0 |
| rank.singletons.L3.lgbm.raw_diff | 0.0465 |  | 1 | 7.8 | 0 |
| rank.singletons.L3.lgbm.raw_mean | 0.0431 |  | 1 | 8.8 | 0 |
| rank.singletons.L3.linear.raw | 0.0582 |  | 1 | 7.8 | 0 |
| rank.singletons.L3.linear.raw_diff | 0.0805 |  | 1 | 7.8 | 0 |
| rank.singletons.L3.linear.raw_mean | 0.0760 |  | 1 | 8.8 | 0 |
| rank.singletons.L3.xgb.raw | 0.0342 |  | 1 | 7.8 | 0 |
| rank.singletons.L3.xgb.raw_diff | 0.0219 |  | 1 | 7.8 | 0 |
| rank.singletons.L3.xgb.raw_mean | 0.0306 |  | 1 | 8.8 | 0 |
| rank.singletons.sqrt.lgbm.raw | 0.0384 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.lgbm.raw_diff | 0.0465 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.lgbm.raw_mean | 0.0464 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.linear.raw | 0.0582 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.linear.raw_diff | 0.0805 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.linear.raw_mean | 0.0763 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.xgb.raw | 0.0342 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.xgb.raw_diff | 0.0219 |  | 1 | 7.8 | 0 |
| rank.singletons.sqrt.xgb.raw_mean | 0.0377 |  | 1 | 7.8 | 0 |
| rank.spectral.L2.lgbm.raw | 0.2066 |  | 1 | 3.5 | 1 |
| rank.spectral.L2.lgbm.raw_diff | 0.1458 |  | 1 | 4.2 | 1 |
| rank.spectral.L2.lgbm.raw_mean | 0.2071 |  | 1 | 3.5 | 1 |
| rank.spectral.L2.linear.raw | 0.1830 |  | 1 | 3.5 | 1 |
| rank.spectral.L2.linear.raw_diff | 0.1790 |  | 1 | 4.2 | 1 |
| rank.spectral.L2.linear.raw_mean | 0.1370 |  | 1 | 3.5 | 0 |
| rank.spectral.L2.xgb.raw | 0.1144 |  | 1 | 3.5 | 1 |
| rank.spectral.L2.xgb.raw_diff | 0.1096 |  | 1 | 4.2 | 1 |
| rank.spectral.L2.xgb.raw_mean | 0.1146 |  | 1 | 3.5 | 1 |
| rank.spectral.L3.lgbm.raw | 0.2066 |  | 1 | 3.5 | 1 |
| rank.spectral.L3.lgbm.raw_diff | 0.1458 |  | 1 | 4.2 | 1 |
| rank.spectral.L3.lgbm.raw_mean | 0.2068 |  | 1 | 3.8 | 1 |
| rank.spectral.L3.linear.raw | 0.1830 |  | 1 | 3.5 | 0 |
| rank.spectral.L3.linear.raw_diff | 0.1790 |  | 1 | 4.2 | 0 |
| rank.spectral.L3.linear.raw_mean | 0.1360 |  | 1 | 3.8 | 0 |
| rank.spectral.L3.xgb.raw | 0.1144 |  | 1 | 3.5 | 1 |
| rank.spectral.L3.xgb.raw_diff | 0.1096 |  | 1 | 4.2 | 1 |
| rank.spectral.L3.xgb.raw_mean | 0.1145 |  | 1 | 3.8 | 1 |
| rank.spectral.sqrt.lgbm.raw | 0.2066 |  | 1 | 3.5 | 1 |
| rank.spectral.sqrt.lgbm.raw_diff | 0.1458 |  | 1 | 4.2 | 1 |
| rank.spectral.sqrt.lgbm.raw_mean | 0.2071 |  | 1 | 3.5 | 1 |
| rank.spectral.sqrt.linear.raw | 0.1830 |  | 1 | 3.5 | 0 |
| rank.spectral.sqrt.linear.raw_diff | 0.1790 |  | 1 | 4.2 | 0 |
| rank.spectral.sqrt.linear.raw_mean | 0.1370 |  | 1 | 3.5 | 0 |
| rank.spectral.sqrt.xgb.raw | 0.1144 |  | 1 | 3.5 | 1 |
| rank.spectral.sqrt.xgb.raw_diff | 0.1096 |  | 1 | 4.2 | 1 |
| rank.spectral.sqrt.xgb.raw_mean | 0.1146 |  | 1 | 3.5 | 1 |
| rank.varclus.L2.lgbm.raw | 0.0862 |  | 1 | 4.0 | 0 |
| rank.varclus.L2.lgbm.raw_diff | 0.0732 |  | 1 | 4.2 | 0 |
| rank.varclus.L2.lgbm.raw_mean | 0.0660 |  | 1 | 4.2 | 0 |
| rank.varclus.L2.linear.raw | 0.0502 |  | 1 | 4.0 | 0 |
| rank.varclus.L2.linear.raw_diff | 0.0587 |  | 1 | 4.2 | 0 |
| rank.varclus.L2.linear.raw_mean | 0.0501 |  | 1 | 4.2 | 0 |
| rank.varclus.L2.xgb.raw | 0.0768 |  | 1 | 4.0 | 0 |
| rank.varclus.L2.xgb.raw_diff | 0.0672 |  | 1 | 4.2 | 0 |
| rank.varclus.L2.xgb.raw_mean | 0.0460 |  | 1 | 4.2 | 0 |
| rank.varclus.L3.lgbm.raw | 0.0862 |  | 1 | 4.0 | 0 |
| rank.varclus.L3.lgbm.raw_diff | 0.0732 |  | 1 | 4.2 | 0 |
| rank.varclus.L3.lgbm.raw_mean | 0.0652 |  | 1 | 4.5 | 0 |
| rank.varclus.L3.linear.raw | 0.0502 |  | 1 | 4.0 | 0 |
| rank.varclus.L3.linear.raw_diff | 0.0587 |  | 1 | 4.2 | 0 |
| rank.varclus.L3.linear.raw_mean | 0.0507 |  | 1 | 4.5 | 0 |
| rank.varclus.L3.xgb.raw | 0.0768 |  | 1 | 4.0 | 0 |
| rank.varclus.L3.xgb.raw_diff | 0.0672 |  | 1 | 4.2 | 0 |
| rank.varclus.L3.xgb.raw_mean | 0.0455 |  | 1 | 4.5 | 0 |
| rank.varclus.sqrt.lgbm.raw | 0.0862 |  | 1 | 4.0 | 0 |
| rank.varclus.sqrt.lgbm.raw_diff | 0.0732 |  | 1 | 4.2 | 0 |
| rank.varclus.sqrt.lgbm.raw_mean | 0.0993 |  | 1 | 4.0 | 0 |
| rank.varclus.sqrt.linear.raw | 0.0502 |  | 1 | 4.0 | 0 |
| rank.varclus.sqrt.linear.raw_diff | 0.0587 |  | 1 | 4.2 | 0 |
| rank.varclus.sqrt.linear.raw_mean | 0.0517 |  | 1 | 4.0 | 0 |
| rank.varclus.sqrt.xgb.raw | 0.0768 |  | 1 | 4.0 | 0 |
| rank.varclus.sqrt.xgb.raw_diff | 0.0672 |  | 1 | 4.2 | 0 |
| rank.varclus.sqrt.xgb.raw_mean | 0.0754 |  | 1 | 4.0 | 0 |

## skab — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.raw | 0.8018 |  | 1 | 5.8 | 1 |
| minmax.expert.L2.lgbm.raw_std | 0.8107 |  | 1 | 5.8 | 1 |
| minmax.expert.L2.lgbm.raw_std_diff | 0.8107 |  | 1 | 5.8 | 1 |
| minmax.expert.L2.linear.raw | 0.4108 |  | 1 | 5.8 | 0 |
| minmax.expert.L2.linear.raw_std | 0.4034 |  | 1 | 5.8 | 0 |
| minmax.expert.L2.linear.raw_std_diff | 0.4034 |  | 1 | 5.8 | 0 |
| minmax.expert.L2.xgb.raw | 0.8065 |  | 1 | 5.8 | 0 |
| minmax.expert.L2.xgb.raw_std | 0.8151 |  | 1 | 5.8 | 1 |
| minmax.expert.L2.xgb.raw_std_diff | 0.8151 |  | 1 | 5.8 | 1 |
| minmax.expert.L3.lgbm.raw | 0.8018 |  | 1 | 5.8 | 1 |
| minmax.expert.L3.lgbm.raw_std | 0.8114 |  | 1 | 6.5 | 1 |
| minmax.expert.L3.lgbm.raw_std_diff | 0.8112 |  | 1 | 6.5 | 1 |
| minmax.expert.L3.linear.raw | 0.4108 |  | 1 | 5.8 | 0 |
| minmax.expert.L3.linear.raw_std | 0.4008 |  | 1 | 6.5 | 0 |
| minmax.expert.L3.linear.raw_std_diff | 0.4014 |  | 1 | 6.5 | 0 |
| minmax.expert.L3.xgb.raw | 0.8065 |  | 1 | 5.8 | 0 |
| minmax.expert.L3.xgb.raw_std | 0.8151 |  | 1 | 6.5 | 1 |
| minmax.expert.L3.xgb.raw_std_diff | 0.8142 |  | 1 | 6.5 | 1 |
| minmax.expert.sqrt.lgbm.raw | 0.8018 |  | 1 | 5.8 | 1 |
| minmax.expert.sqrt.lgbm.raw_std | 0.8107 |  | 1 | 5.8 | 1 |
| minmax.expert.sqrt.lgbm.raw_std_diff | 0.8107 |  | 1 | 5.8 | 1 |
| minmax.expert.sqrt.linear.raw | 0.4108 |  | 1 | 5.8 | 0 |
| minmax.expert.sqrt.linear.raw_std | 0.4034 |  | 1 | 5.8 | 0 |
| minmax.expert.sqrt.linear.raw_std_diff | 0.4034 |  | 1 | 5.8 | 0 |
| minmax.expert.sqrt.xgb.raw | 0.8065 |  | 1 | 5.8 | 0 |
| minmax.expert.sqrt.xgb.raw_std | 0.8151 |  | 1 | 5.8 | 1 |
| minmax.expert.sqrt.xgb.raw_std_diff | 0.8151 |  | 1 | 5.8 | 1 |
| minmax.hier.L2.lgbm.raw | 0.7541 |  | 1 | 3.5 | 1 |
| minmax.hier.L2.lgbm.raw_std | 0.7380 |  | 1 | 4.2 | 1 |
| minmax.hier.L2.lgbm.raw_std_diff | 0.7380 |  | 1 | 4.2 | 1 |
| minmax.hier.L2.linear.raw | 0.3617 |  | 1 | 3.5 | 0 |
| minmax.hier.L2.linear.raw_std | 0.3244 |  | 1 | 4.2 | 0 |
| minmax.hier.L2.linear.raw_std_diff | 0.3244 |  | 1 | 4.2 | 0 |
| minmax.hier.L2.xgb.raw | 0.7677 |  | 1 | 3.5 | 1 |
| minmax.hier.L2.xgb.raw_std | 0.7569 |  | 1 | 4.2 | 1 |
| minmax.hier.L2.xgb.raw_std_diff | 0.7569 |  | 1 | 4.2 | 1 |
| minmax.hier.L3.lgbm.raw | 0.7541 |  | 1 | 3.5 | 1 |
| minmax.hier.L3.lgbm.raw_std | 0.7380 |  | 1 | 4.2 | 1 |
| minmax.hier.L3.lgbm.raw_std_diff | 0.7368 |  | 1 | 4.5 | 1 |
| minmax.hier.L3.linear.raw | 0.3617 |  | 1 | 3.5 | 0 |
| minmax.hier.L3.linear.raw_std | 0.3244 |  | 1 | 4.2 | 0 |
| minmax.hier.L3.linear.raw_std_diff | 0.3236 |  | 1 | 4.5 | 0 |
| minmax.hier.L3.xgb.raw | 0.7677 |  | 1 | 3.5 | 0 |
| minmax.hier.L3.xgb.raw_std | 0.7569 |  | 1 | 4.2 | 1 |
| minmax.hier.L3.xgb.raw_std_diff | 0.7558 |  | 1 | 4.5 | 1 |
| minmax.hier.sqrt.lgbm.raw | 0.7541 |  | 1 | 3.5 | 1 |
| minmax.hier.sqrt.lgbm.raw_std | 0.7363 |  | 1 | 3.5 | 1 |
| minmax.hier.sqrt.lgbm.raw_std_diff | 0.7363 |  | 1 | 3.5 | 1 |
| minmax.hier.sqrt.linear.raw | 0.3617 |  | 1 | 3.5 | 0 |
| minmax.hier.sqrt.linear.raw_std | 0.3260 |  | 1 | 3.5 | 0 |
| minmax.hier.sqrt.linear.raw_std_diff | 0.3260 |  | 1 | 3.5 | 0 |
| minmax.hier.sqrt.xgb.raw | 0.7677 |  | 1 | 3.5 | 0 |
| minmax.hier.sqrt.xgb.raw_std | 0.7517 |  | 1 | 3.5 | 1 |
| minmax.hier.sqrt.xgb.raw_std_diff | 0.7517 |  | 1 | 3.5 | 1 |
| minmax.kmeans.L2.lgbm.raw | 0.6828 |  | 1 | 4.2 | 1 |
| minmax.kmeans.L2.lgbm.raw_std | 0.7286 |  | 1 | 5.2 | 1 |
| minmax.kmeans.L2.lgbm.raw_std_diff | 0.7286 |  | 1 | 5.2 | 1 |
| minmax.kmeans.L2.linear.raw | 0.3754 |  | 1 | 4.2 | 0 |
| minmax.kmeans.L2.linear.raw_std | 0.4102 |  | 1 | 5.2 | 1 |
| minmax.kmeans.L2.linear.raw_std_diff | 0.4102 |  | 1 | 5.2 | 1 |
| minmax.kmeans.L2.xgb.raw | 0.6666 |  | 1 | 4.2 | 1 |
| minmax.kmeans.L2.xgb.raw_std | 0.7443 |  | 1 | 5.2 | 1 |
| minmax.kmeans.L2.xgb.raw_std_diff | 0.7443 |  | 1 | 5.2 | 1 |
| minmax.kmeans.L3.lgbm.raw | 0.6828 |  | 1 | 4.2 | 1 |
| minmax.kmeans.L3.lgbm.raw_std | 0.7307 |  | 1 | 6.0 | 1 |
| minmax.kmeans.L3.lgbm.raw_std_diff | 0.7293 |  | 1 | 6.2 | 1 |
| minmax.kmeans.L3.linear.raw | 0.3754 |  | 1 | 4.2 | 1 |
| minmax.kmeans.L3.linear.raw_std | 0.4102 |  | 1 | 6.0 | 1 |
| minmax.kmeans.L3.linear.raw_std_diff | 0.4100 |  | 1 | 6.2 | 1 |
| minmax.kmeans.L3.xgb.raw | 0.6666 |  | 1 | 4.2 | 1 |
| minmax.kmeans.L3.xgb.raw_std | 0.7464 |  | 1 | 6.0 | 1 |
| minmax.kmeans.L3.xgb.raw_std_diff | 0.7437 |  | 1 | 6.2 | 1 |
| minmax.kmeans.sqrt.lgbm.raw | 0.6828 |  | 1 | 4.2 | 1 |
| minmax.kmeans.sqrt.lgbm.raw_std | 0.7316 |  | 1 | 4.8 | 1 |
| minmax.kmeans.sqrt.lgbm.raw_std_diff | 0.7316 |  | 1 | 4.8 | 1 |
| minmax.kmeans.sqrt.linear.raw | 0.3754 |  | 1 | 4.2 | 0 |
| minmax.kmeans.sqrt.linear.raw_std | 0.4098 |  | 1 | 4.8 | 1 |
| minmax.kmeans.sqrt.linear.raw_std_diff | 0.4098 |  | 1 | 4.8 | 1 |
| minmax.kmeans.sqrt.xgb.raw | 0.6666 |  | 1 | 4.2 | 1 |
| minmax.kmeans.sqrt.xgb.raw_std | 0.7440 |  | 1 | 4.8 | 1 |
| minmax.kmeans.sqrt.xgb.raw_std_diff | 0.7440 |  | 1 | 4.8 | 1 |
| minmax.singletons.L2.lgbm.raw | 0.8018 |  | 1 | 8.0 | 1 |
| minmax.singletons.L2.lgbm.raw_std | 0.8139 |  | 1 | 10.2 | 1 |
| minmax.singletons.L2.lgbm.raw_std_diff | 0.8164 |  | 1 | 11.0 | 1 |
| minmax.singletons.L2.linear.raw | 0.6027 |  | 1 | 8.0 | 0 |
| minmax.singletons.L2.linear.raw_std | 0.4247 |  | 1 | 10.2 | 0 |
| minmax.singletons.L2.linear.raw_std_diff | 0.4226 |  | 1 | 11.0 | 0 |
| minmax.singletons.L2.xgb.raw | 0.8043 |  | 1 | 8.0 | 1 |
| minmax.singletons.L2.xgb.raw_std | 0.8084 |  | 1 | 10.2 | 1 |
| minmax.singletons.L2.xgb.raw_std_diff | 0.8111 |  | 1 | 11.0 | 1 |
| minmax.singletons.L3.lgbm.raw | 0.8018 |  | 1 | 8.0 | 1 |
| minmax.singletons.L3.lgbm.raw_std | 0.8139 |  | 1 | 10.2 | 1 |
| minmax.singletons.L3.lgbm.raw_std_diff | 0.8182 |  | 1 | 11.8 | 1 |
| minmax.singletons.L3.linear.raw | 0.6027 |  | 1 | 8.0 | 0 |
| minmax.singletons.L3.linear.raw_std | 0.4247 |  | 1 | 10.2 | 0 |
| minmax.singletons.L3.linear.raw_std_diff | 0.4199 |  | 1 | 11.8 | 0 |
| minmax.singletons.L3.xgb.raw | 0.8043 |  | 1 | 8.0 | 0 |
| minmax.singletons.L3.xgb.raw_std | 0.8084 |  | 1 | 10.2 | 1 |
| minmax.singletons.L3.xgb.raw_std_diff | 0.8109 |  | 1 | 11.8 | 1 |
| minmax.singletons.sqrt.lgbm.raw | 0.8018 |  | 1 | 8.0 | 1 |
| minmax.singletons.sqrt.lgbm.raw_std | 0.8065 |  | 1 | 8.0 | 1 |
| minmax.singletons.sqrt.lgbm.raw_std_diff | 0.8065 |  | 1 | 8.0 | 1 |
| minmax.singletons.sqrt.linear.raw | 0.6027 |  | 1 | 8.0 | 0 |
| minmax.singletons.sqrt.linear.raw_std | 0.4156 |  | 1 | 8.0 | 0 |
| minmax.singletons.sqrt.linear.raw_std_diff | 0.4156 |  | 1 | 8.0 | 0 |
| minmax.singletons.sqrt.xgb.raw | 0.8043 |  | 1 | 8.0 | 1 |
| minmax.singletons.sqrt.xgb.raw_std | 0.8127 |  | 1 | 8.0 | 1 |
| minmax.singletons.sqrt.xgb.raw_std_diff | 0.8127 |  | 1 | 8.0 | 1 |
| minmax.spectral.L2.lgbm.raw | 0.6858 |  | 1 | 4.0 | 1 |
| minmax.spectral.L2.lgbm.raw_std | 0.7263 |  | 1 | 4.5 | 1 |
| minmax.spectral.L2.lgbm.raw_std_diff | 0.7263 |  | 1 | 4.5 | 1 |
| minmax.spectral.L2.linear.raw | 0.3727 |  | 1 | 4.0 | 0 |
| minmax.spectral.L2.linear.raw_std | 0.3895 |  | 1 | 4.5 | 0 |
| minmax.spectral.L2.linear.raw_std_diff | 0.3895 |  | 1 | 4.5 | 0 |
| minmax.spectral.L2.xgb.raw | 0.6629 |  | 1 | 4.0 | 1 |
| minmax.spectral.L2.xgb.raw_std | 0.7537 |  | 1 | 4.5 | 1 |
| minmax.spectral.L2.xgb.raw_std_diff | 0.7537 |  | 1 | 4.5 | 1 |
| minmax.spectral.L3.lgbm.raw | 0.6858 |  | 1 | 4.0 | 1 |
| minmax.spectral.L3.lgbm.raw_std | 0.7316 |  | 1 | 5.2 | 1 |
| minmax.spectral.L3.lgbm.raw_std_diff | 0.7300 |  | 1 | 5.5 | 1 |
| minmax.spectral.L3.linear.raw | 0.3727 |  | 1 | 4.0 | 0 |
| minmax.spectral.L3.linear.raw_std | 0.3905 |  | 1 | 5.2 | 1 |
| minmax.spectral.L3.linear.raw_std_diff | 0.3902 |  | 1 | 5.5 | 1 |
| minmax.spectral.L3.xgb.raw | 0.6629 |  | 1 | 4.0 | 1 |
| minmax.spectral.L3.xgb.raw_std | 0.7617 |  | 1 | 5.2 | 1 |
| minmax.spectral.L3.xgb.raw_std_diff | 0.7589 |  | 1 | 5.5 | 1 |
| minmax.spectral.sqrt.lgbm.raw | 0.6858 |  | 1 | 4.0 | 1 |
| minmax.spectral.sqrt.lgbm.raw_std | 0.7298 |  | 1 | 4.2 | 1 |
| minmax.spectral.sqrt.lgbm.raw_std_diff | 0.7298 |  | 1 | 4.2 | 1 |
| minmax.spectral.sqrt.linear.raw | 0.3727 |  | 1 | 4.0 | 0 |
| minmax.spectral.sqrt.linear.raw_std | 0.3921 |  | 1 | 4.2 | 0 |
| minmax.spectral.sqrt.linear.raw_std_diff | 0.3921 |  | 1 | 4.2 | 0 |
| minmax.spectral.sqrt.xgb.raw | 0.6629 |  | 1 | 4.0 | 1 |
| minmax.spectral.sqrt.xgb.raw_std | 0.7527 |  | 1 | 4.2 | 1 |
| minmax.spectral.sqrt.xgb.raw_std_diff | 0.7527 |  | 1 | 4.2 | 1 |
| minmax.varclus.L2.lgbm.raw | 0.6768 |  | 1 | 2.5 | 1 |
| minmax.varclus.L2.lgbm.raw_std | 0.7401 |  | 1 | 3.2 | 1 |
| minmax.varclus.L2.lgbm.raw_std_diff | 0.7401 |  | 1 | 3.2 | 1 |
| minmax.varclus.L2.linear.raw | 0.4686 |  | 1 | 2.5 | 0 |
| minmax.varclus.L2.linear.raw_std | 0.4179 |  | 1 | 3.2 | 0 |
| minmax.varclus.L2.linear.raw_std_diff | 0.4179 |  | 1 | 3.2 | 0 |
| minmax.varclus.L2.xgb.raw | 0.6795 |  | 1 | 2.5 | 0 |
| minmax.varclus.L2.xgb.raw_std | 0.7540 |  | 1 | 3.2 | 1 |
| minmax.varclus.L2.xgb.raw_std_diff | 0.7540 |  | 1 | 3.2 | 1 |
| minmax.varclus.L3.lgbm.raw | 0.6768 |  | 1 | 2.5 | 1 |
| minmax.varclus.L3.lgbm.raw_std | 0.7437 |  | 1 | 3.8 | 1 |
| minmax.varclus.L3.lgbm.raw_std_diff | 0.7420 |  | 1 | 3.8 | 1 |
| minmax.varclus.L3.linear.raw | 0.4686 |  | 1 | 2.5 | 0 |
| minmax.varclus.L3.linear.raw_std | 0.4164 |  | 1 | 3.8 | 0 |
| minmax.varclus.L3.linear.raw_std_diff | 0.4170 |  | 1 | 3.8 | 0 |
| minmax.varclus.L3.xgb.raw | 0.6795 |  | 1 | 2.5 | 0 |
| minmax.varclus.L3.xgb.raw_std | 0.7577 |  | 1 | 3.8 | 1 |
| minmax.varclus.L3.xgb.raw_std_diff | 0.7573 |  | 1 | 3.8 | 1 |
| minmax.varclus.sqrt.lgbm.raw | 0.6768 |  | 1 | 2.5 | 1 |
| minmax.varclus.sqrt.lgbm.raw_std | 0.7401 |  | 1 | 3.2 | 1 |
| minmax.varclus.sqrt.lgbm.raw_std_diff | 0.7401 |  | 1 | 3.2 | 1 |
| minmax.varclus.sqrt.linear.raw | 0.4686 |  | 1 | 2.5 | 0 |
| minmax.varclus.sqrt.linear.raw_std | 0.4179 |  | 1 | 3.2 | 0 |
| minmax.varclus.sqrt.linear.raw_std_diff | 0.4179 |  | 1 | 3.2 | 0 |
| minmax.varclus.sqrt.xgb.raw | 0.6795 |  | 1 | 2.5 | 0 |
| minmax.varclus.sqrt.xgb.raw_std | 0.7540 |  | 1 | 3.2 | 1 |
| minmax.varclus.sqrt.xgb.raw_std_diff | 0.7540 |  | 1 | 3.2 | 1 |
| rank.expert.L2.lgbm.raw | 0.8100 |  | 1 | 5.5 | 1 |
| rank.expert.L2.lgbm.raw_std | 0.6598 |  | 1 | 6.5 | 1 |
| rank.expert.L2.lgbm.raw_std_diff | 0.6598 |  | 1 | 6.5 | 1 |
| rank.expert.L2.linear.raw | 0.6853 |  | 1 | 5.5 | 0 |
| rank.expert.L2.linear.raw_std | 0.5999 |  | 1 | 6.5 | 0 |
| rank.expert.L2.linear.raw_std_diff | 0.5999 |  | 1 | 6.5 | 0 |
| rank.expert.L2.xgb.raw | 0.8117 |  | 1 | 5.5 | 0 |
| rank.expert.L2.xgb.raw_std | 0.6660 |  | 1 | 6.5 | 1 |
| rank.expert.L2.xgb.raw_std_diff | 0.6660 |  | 1 | 6.5 | 1 |
| rank.expert.L3.lgbm.raw | 0.8100 |  | 1 | 5.5 | 1 |
| rank.expert.L3.lgbm.raw_std | 0.6594 |  | 1 | 7.5 | 1 |
| rank.expert.L3.lgbm.raw_std_diff | 0.6549 |  | 1 | 7.8 | 1 |
| rank.expert.L3.linear.raw | 0.6853 |  | 1 | 5.5 | 0 |
| rank.expert.L3.linear.raw_std | 0.5998 |  | 1 | 7.5 | 0 |
| rank.expert.L3.linear.raw_std_diff | 0.5998 |  | 1 | 7.8 | 0 |
| rank.expert.L3.xgb.raw | 0.8117 |  | 1 | 5.5 | 1 |
| rank.expert.L3.xgb.raw_std | 0.6656 |  | 1 | 7.5 | 1 |
| rank.expert.L3.xgb.raw_std_diff | 0.6703 |  | 1 | 7.8 | 1 |
| rank.expert.sqrt.lgbm.raw | 0.8100 |  | 1 | 5.5 | 1 |
| rank.expert.sqrt.lgbm.raw_std | 0.6598 |  | 1 | 6.5 | 1 |
| rank.expert.sqrt.lgbm.raw_std_diff | 0.6598 |  | 1 | 6.5 | 1 |
| rank.expert.sqrt.linear.raw | 0.6853 |  | 1 | 5.5 | 0 |
| rank.expert.sqrt.linear.raw_std | 0.5999 |  | 1 | 6.5 | 0 |
| rank.expert.sqrt.linear.raw_std_diff | 0.5999 |  | 1 | 6.5 | 0 |
| rank.expert.sqrt.xgb.raw | 0.8117 |  | 1 | 5.5 | 0 |
| rank.expert.sqrt.xgb.raw_std | 0.6660 |  | 1 | 6.5 | 1 |
| rank.expert.sqrt.xgb.raw_std_diff | 0.6660 |  | 1 | 6.5 | 1 |
| rank.hier.L2.lgbm.raw | 0.6659 |  | 1 | 3.8 | 1 |
| rank.hier.L2.lgbm.raw_std | 0.6622 |  | 1 | 4.8 | 1 |
| rank.hier.L2.lgbm.raw_std_diff | 0.6622 |  | 1 | 4.8 | 1 |
| rank.hier.L2.linear.raw | 0.5596 |  | 1 | 3.8 | 0 |
| rank.hier.L2.linear.raw_std | 0.5939 |  | 1 | 4.8 | 0 |
| rank.hier.L2.linear.raw_std_diff | 0.5939 |  | 1 | 4.8 | 0 |
| rank.hier.L2.xgb.raw | 0.6722 |  | 1 | 3.8 | 0 |
| rank.hier.L2.xgb.raw_std | 0.6776 |  | 1 | 4.8 | 1 |
| rank.hier.L2.xgb.raw_std_diff | 0.6776 |  | 1 | 4.8 | 1 |
| rank.hier.L3.lgbm.raw | 0.6659 |  | 1 | 3.8 | 1 |
| rank.hier.L3.lgbm.raw_std | 0.6184 |  | 1 | 5.2 | 1 |
| rank.hier.L3.lgbm.raw_std_diff | 0.6183 |  | 1 | 5.5 | 1 |
| rank.hier.L3.linear.raw | 0.5596 |  | 1 | 3.8 | 0 |
| rank.hier.L3.linear.raw_std | 0.5119 |  | 1 | 5.2 | 0 |
| rank.hier.L3.linear.raw_std_diff | 0.5120 |  | 1 | 5.5 | 1 |
| rank.hier.L3.xgb.raw | 0.6722 |  | 1 | 3.8 | 1 |
| rank.hier.L3.xgb.raw_std | 0.6337 |  | 1 | 5.2 | 1 |
| rank.hier.L3.xgb.raw_std_diff | 0.6338 |  | 1 | 5.5 | 1 |
| rank.hier.sqrt.lgbm.raw | 0.6659 |  | 1 | 3.8 | 1 |
| rank.hier.sqrt.lgbm.raw_std | 0.6206 |  | 1 | 4.2 | 1 |
| rank.hier.sqrt.lgbm.raw_std_diff | 0.6206 |  | 1 | 4.2 | 1 |
| rank.hier.sqrt.linear.raw | 0.5596 |  | 1 | 3.8 | 0 |
| rank.hier.sqrt.linear.raw_std | 0.5107 |  | 1 | 4.2 | 0 |
| rank.hier.sqrt.linear.raw_std_diff | 0.5107 |  | 1 | 4.2 | 0 |
| rank.hier.sqrt.xgb.raw | 0.6722 |  | 1 | 3.8 | 1 |
| rank.hier.sqrt.xgb.raw_std | 0.6295 |  | 1 | 4.2 | 1 |
| rank.hier.sqrt.xgb.raw_std_diff | 0.6295 |  | 1 | 4.2 | 1 |
| rank.kmeans.L2.lgbm.raw | 0.6597 |  | 1 | 4.0 | 1 |
| rank.kmeans.L2.lgbm.raw_std | 0.6567 |  | 1 | 5.8 | 1 |
| rank.kmeans.L2.lgbm.raw_std_diff | 0.6567 |  | 1 | 5.8 | 2 |
| rank.kmeans.L2.linear.raw | 0.5389 |  | 1 | 4.0 | 1 |
| rank.kmeans.L2.linear.raw_std | 0.5874 |  | 1 | 5.8 | 1 |
| rank.kmeans.L2.linear.raw_std_diff | 0.5874 |  | 1 | 5.8 | 1 |
| rank.kmeans.L2.xgb.raw | 0.6550 |  | 1 | 4.0 | 1 |
| rank.kmeans.L2.xgb.raw_std | 0.6652 |  | 1 | 5.8 | 1 |
| rank.kmeans.L2.xgb.raw_std_diff | 0.6652 |  | 1 | 5.8 | 1 |
| rank.kmeans.L3.lgbm.raw | 0.6597 |  | 1 | 4.0 | 1 |
| rank.kmeans.L3.lgbm.raw_std | 0.6183 |  | 1 | 6.8 | 1 |
| rank.kmeans.L3.lgbm.raw_std_diff | 0.6138 |  | 1 | 7.5 | 1 |
| rank.kmeans.L3.linear.raw | 0.5389 |  | 1 | 4.0 | 0 |
| rank.kmeans.L3.linear.raw_std | 0.5080 |  | 1 | 6.8 | 1 |
| rank.kmeans.L3.linear.raw_std_diff | 0.5081 |  | 1 | 7.5 | 1 |
| rank.kmeans.L3.xgb.raw | 0.6550 |  | 1 | 4.0 | 1 |
| rank.kmeans.L3.xgb.raw_std | 0.6254 |  | 1 | 6.8 | 1 |
| rank.kmeans.L3.xgb.raw_std_diff | 0.6245 |  | 1 | 7.5 | 2 |
| rank.kmeans.sqrt.lgbm.raw | 0.6597 |  | 1 | 4.0 | 1 |
| rank.kmeans.sqrt.lgbm.raw_std | 0.6180 |  | 1 | 5.5 | 1 |
| rank.kmeans.sqrt.lgbm.raw_std_diff | 0.6180 |  | 1 | 5.5 | 2 |
| rank.kmeans.sqrt.linear.raw | 0.5389 |  | 1 | 4.0 | 1 |
| rank.kmeans.sqrt.linear.raw_std | 0.5108 |  | 1 | 5.5 | 1 |
| rank.kmeans.sqrt.linear.raw_std_diff | 0.5108 |  | 1 | 5.5 | 1 |
| rank.kmeans.sqrt.xgb.raw | 0.6550 |  | 1 | 4.0 | 1 |
| rank.kmeans.sqrt.xgb.raw_std | 0.6244 |  | 1 | 5.5 | 1 |
| rank.kmeans.sqrt.xgb.raw_std_diff | 0.6244 |  | 1 | 5.5 | 1 |
| rank.singletons.L2.lgbm.raw | 0.8040 |  | 1 | 8.0 | 1 |
| rank.singletons.L2.lgbm.raw_std | 0.6324 |  | 1 | 13.0 | 1 |
| rank.singletons.L2.lgbm.raw_std_diff | 0.6364 |  | 1 | 13.0 | 1 |
| rank.singletons.L2.linear.raw | 0.7302 |  | 1 | 8.0 | 0 |
| rank.singletons.L2.linear.raw_std | 0.5893 |  | 1 | 13.0 | 0 |
| rank.singletons.L2.linear.raw_std_diff | 0.5881 |  | 1 | 13.0 | 0 |
| rank.singletons.L2.xgb.raw | 0.8036 |  | 1 | 8.0 | 1 |
| rank.singletons.L2.xgb.raw_std | 0.6533 |  | 1 | 13.0 | 1 |
| rank.singletons.L2.xgb.raw_std_diff | 0.6520 |  | 1 | 13.0 | 1 |
| rank.singletons.L3.lgbm.raw | 0.8040 |  | 1 | 8.0 | 1 |
| rank.singletons.L3.lgbm.raw_std | 0.6324 |  | 1 | 13.0 | 1 |
| rank.singletons.L3.lgbm.raw_std_diff | 0.6320 |  | 1 | 14.8 | 1 |
| rank.singletons.L3.linear.raw | 0.7302 |  | 1 | 8.0 | 0 |
| rank.singletons.L3.linear.raw_std | 0.5893 |  | 1 | 13.0 | 0 |
| rank.singletons.L3.linear.raw_std_diff | 0.5901 |  | 1 | 14.8 | 0 |
| rank.singletons.L3.xgb.raw | 0.8036 |  | 1 | 8.0 | 1 |
| rank.singletons.L3.xgb.raw_std | 0.6533 |  | 1 | 13.0 | 1 |
| rank.singletons.L3.xgb.raw_std_diff | 0.6510 |  | 1 | 14.8 | 1 |
| rank.singletons.sqrt.lgbm.raw | 0.8040 |  | 1 | 8.0 | 1 |
| rank.singletons.sqrt.lgbm.raw_std | 0.8075 |  | 1 | 8.0 | 1 |
| rank.singletons.sqrt.lgbm.raw_std_diff | 0.8075 |  | 1 | 8.0 | 1 |
| rank.singletons.sqrt.linear.raw | 0.7302 |  | 1 | 8.0 | 0 |
| rank.singletons.sqrt.linear.raw_std | 0.6379 |  | 1 | 8.0 | 0 |
| rank.singletons.sqrt.linear.raw_std_diff | 0.6379 |  | 1 | 8.0 | 0 |
| rank.singletons.sqrt.xgb.raw | 0.8036 |  | 1 | 8.0 | 1 |
| rank.singletons.sqrt.xgb.raw_std | 0.8125 |  | 1 | 8.0 | 1 |
| rank.singletons.sqrt.xgb.raw_std_diff | 0.8125 |  | 1 | 8.0 | 1 |
| rank.spectral.L2.lgbm.raw | 0.6533 |  | 1 | 4.0 | 1 |
| rank.spectral.L2.lgbm.raw_std | 0.6492 |  | 1 | 5.0 | 1 |
| rank.spectral.L2.lgbm.raw_std_diff | 0.6492 |  | 1 | 5.0 | 1 |
| rank.spectral.L2.linear.raw | 0.5517 |  | 1 | 4.0 | 1 |
| rank.spectral.L2.linear.raw_std | 0.5878 |  | 1 | 5.0 | 1 |
| rank.spectral.L2.linear.raw_std_diff | 0.5878 |  | 1 | 5.0 | 1 |
| rank.spectral.L2.xgb.raw | 0.6501 |  | 1 | 4.0 | 1 |
| rank.spectral.L2.xgb.raw_std | 0.6660 |  | 1 | 5.0 | 1 |
| rank.spectral.L2.xgb.raw_std_diff | 0.6660 |  | 1 | 5.0 | 1 |
| rank.spectral.L3.lgbm.raw | 0.6533 |  | 1 | 4.0 | 1 |
| rank.spectral.L3.lgbm.raw_std | 0.6014 |  | 1 | 6.0 | 1 |
| rank.spectral.L3.lgbm.raw_std_diff | 0.6018 |  | 1 | 6.2 | 2 |
| rank.spectral.L3.linear.raw | 0.5517 |  | 1 | 4.0 | 0 |
| rank.spectral.L3.linear.raw_std | 0.5079 |  | 1 | 6.0 | 1 |
| rank.spectral.L3.linear.raw_std_diff | 0.5079 |  | 1 | 6.2 | 1 |
| rank.spectral.L3.xgb.raw | 0.6501 |  | 1 | 4.0 | 1 |
| rank.spectral.L3.xgb.raw_std | 0.6206 |  | 1 | 6.0 | 1 |
| rank.spectral.L3.xgb.raw_std_diff | 0.6190 |  | 1 | 6.2 | 2 |
| rank.spectral.sqrt.lgbm.raw | 0.6533 |  | 1 | 4.0 | 1 |
| rank.spectral.sqrt.lgbm.raw_std | 0.6104 |  | 1 | 5.0 | 1 |
| rank.spectral.sqrt.lgbm.raw_std_diff | 0.6104 |  | 1 | 5.0 | 1 |
| rank.spectral.sqrt.linear.raw | 0.5517 |  | 1 | 4.0 | 0 |
| rank.spectral.sqrt.linear.raw_std | 0.5112 |  | 1 | 5.0 | 1 |
| rank.spectral.sqrt.linear.raw_std_diff | 0.5112 |  | 1 | 5.0 | 1 |
| rank.spectral.sqrt.xgb.raw | 0.6501 |  | 1 | 4.0 | 1 |
| rank.spectral.sqrt.xgb.raw_std | 0.6234 |  | 1 | 5.0 | 1 |
| rank.spectral.sqrt.xgb.raw_std_diff | 0.6234 |  | 1 | 5.0 | 1 |
| rank.varclus.L2.lgbm.raw | 0.6412 |  | 1 | 2.8 | 1 |
| rank.varclus.L2.lgbm.raw_std | 0.6748 |  | 1 | 4.0 | 1 |
| rank.varclus.L2.lgbm.raw_std_diff | 0.6748 |  | 1 | 4.0 | 1 |
| rank.varclus.L2.linear.raw | 0.5388 |  | 1 | 2.8 | 0 |
| rank.varclus.L2.linear.raw_std | 0.5893 |  | 1 | 4.0 | 0 |
| rank.varclus.L2.linear.raw_std_diff | 0.5893 |  | 1 | 4.0 | 0 |
| rank.varclus.L2.xgb.raw | 0.6517 |  | 1 | 2.8 | 1 |
| rank.varclus.L2.xgb.raw_std | 0.6974 |  | 1 | 4.0 | 1 |
| rank.varclus.L2.xgb.raw_std_diff | 0.6974 |  | 1 | 4.0 | 1 |
| rank.varclus.L3.lgbm.raw | 0.6412 |  | 1 | 2.8 | 1 |
| rank.varclus.L3.lgbm.raw_std | 0.6377 |  | 1 | 5.0 | 1 |
| rank.varclus.L3.lgbm.raw_std_diff | 0.6281 |  | 1 | 5.5 | 1 |
| rank.varclus.L3.linear.raw | 0.5388 |  | 1 | 2.8 | 0 |
| rank.varclus.L3.linear.raw_std | 0.5129 |  | 1 | 5.0 | 0 |
| rank.varclus.L3.linear.raw_std_diff | 0.5127 |  | 1 | 5.5 | 1 |
| rank.varclus.L3.xgb.raw | 0.6517 |  | 1 | 2.8 | 1 |
| rank.varclus.L3.xgb.raw_std | 0.6528 |  | 1 | 5.0 | 1 |
| rank.varclus.L3.xgb.raw_std_diff | 0.6435 |  | 1 | 5.5 | 1 |
| rank.varclus.sqrt.lgbm.raw | 0.6412 |  | 1 | 2.8 | 1 |
| rank.varclus.sqrt.lgbm.raw_std | 0.6408 |  | 1 | 4.2 | 1 |
| rank.varclus.sqrt.lgbm.raw_std_diff | 0.6408 |  | 1 | 4.2 | 1 |
| rank.varclus.sqrt.linear.raw | 0.5388 |  | 1 | 2.8 | 0 |
| rank.varclus.sqrt.linear.raw_std | 0.5151 |  | 1 | 4.2 | 0 |
| rank.varclus.sqrt.linear.raw_std_diff | 0.5151 |  | 1 | 4.2 | 1 |
| rank.varclus.sqrt.xgb.raw | 0.6517 |  | 1 | 2.8 | 1 |
| rank.varclus.sqrt.xgb.raw_std | 0.6584 |  | 1 | 4.2 | 1 |
| rank.varclus.sqrt.xgb.raw_std_diff | 0.6584 |  | 1 | 4.2 | 1 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| minmax.expert.L2.lgbm.pca | 3.5172 |  | 1 | 7.8 | 1 |
| minmax.expert.L2.lgbm.proto | 3.3193 |  | 1 | 7.8 | 1 |
| minmax.expert.L2.linear.pca | 2.9689 |  | 1 | 7.8 | 0 |
| minmax.expert.L2.linear.proto | 2.9303 |  | 1 | 7.8 | 0 |
| minmax.expert.L2.xgb.pca | 3.4904 |  | 1 | 7.8 | 1 |
| minmax.expert.L2.xgb.proto | 3.3541 |  | 1 | 7.8 | 1 |
| minmax.expert.L3.lgbm.pca | 3.3941 |  | 1 | 9.2 | 1 |
| minmax.expert.L3.lgbm.proto | 3.2493 |  | 1 | 9.2 | 1 |
| minmax.expert.L3.linear.pca | 2.9551 |  | 1 | 9.2 | 0 |
| minmax.expert.L3.linear.proto | 2.9735 |  | 1 | 9.2 | 1 |
| minmax.expert.L3.xgb.pca | 3.3223 |  | 1 | 9.2 | 1 |
| minmax.expert.L3.xgb.proto | 3.1492 |  | 1 | 9.2 | 1 |
| minmax.expert.sqrt.lgbm.pca | 3.4743 |  | 1 | 8.2 | 1 |
| minmax.expert.sqrt.lgbm.proto | 3.3177 |  | 1 | 8.2 | 1 |
| minmax.expert.sqrt.linear.pca | 2.9645 |  | 1 | 8.2 | 0 |
| minmax.expert.sqrt.linear.proto | 2.9144 |  | 1 | 8.2 | 1 |
| minmax.expert.sqrt.xgb.pca | 3.4217 |  | 1 | 8.2 | 1 |
| minmax.expert.sqrt.xgb.proto | 3.3438 |  | 1 | 8.2 | 1 |
| minmax.hier.L2.lgbm.pca | 3.6941 |  | 1 | 10.5 | 1 |
| minmax.hier.L2.lgbm.proto | 3.6023 |  | 1 | 10.5 | 1 |
| minmax.hier.L2.linear.pca | 3.2119 |  | 1 | 10.5 | 0 |
| minmax.hier.L2.linear.proto | 3.2344 |  | 1 | 10.5 | 1 |
| minmax.hier.L2.xgb.pca | 4.0672 |  | 1 | 10.5 | 1 |
| minmax.hier.L2.xgb.proto | 3.9522 |  | 1 | 10.5 | 1 |
| minmax.hier.L3.lgbm.pca | 3.6984 |  | 1 | 11.2 | 1 |
| minmax.hier.L3.lgbm.proto | 3.6583 |  | 1 | 11.2 | 1 |
| minmax.hier.L3.linear.pca | 3.2207 |  | 1 | 11.2 | 0 |
| minmax.hier.L3.linear.proto | 3.2442 |  | 1 | 11.2 | 1 |
| minmax.hier.L3.xgb.pca | 4.0195 |  | 1 | 11.2 | 1 |
| minmax.hier.L3.xgb.proto | 3.9917 |  | 1 | 11.2 | 1 |
| minmax.hier.sqrt.lgbm.pca | 3.6941 |  | 1 | 10.5 | 1 |
| minmax.hier.sqrt.lgbm.proto | 3.6023 |  | 1 | 10.5 | 1 |
| minmax.hier.sqrt.linear.pca | 3.2119 |  | 1 | 10.5 | 0 |
| minmax.hier.sqrt.linear.proto | 3.2344 |  | 1 | 10.5 | 1 |
| minmax.hier.sqrt.xgb.pca | 4.0672 |  | 1 | 10.5 | 1 |
| minmax.hier.sqrt.xgb.proto | 3.9522 |  | 1 | 10.5 | 1 |
| minmax.kmeans.L2.lgbm.pca | 3.5782 |  | 1 | 10.8 | 2 |
| minmax.kmeans.L2.lgbm.proto | 3.5025 |  | 1 | 10.8 | 2 |
| minmax.kmeans.L2.linear.pca | 3.2234 |  | 1 | 10.8 | 1 |
| minmax.kmeans.L2.linear.proto | 3.2307 |  | 1 | 10.8 | 1 |
| minmax.kmeans.L2.xgb.pca | 3.7880 |  | 1 | 10.8 | 2 |
| minmax.kmeans.L2.xgb.proto | 3.7663 |  | 1 | 10.8 | 2 |
| minmax.kmeans.L3.lgbm.pca | 3.5820 |  | 1 | 11.8 | 2 |
| minmax.kmeans.L3.lgbm.proto | 3.5295 |  | 1 | 11.8 | 2 |
| minmax.kmeans.L3.linear.pca | 3.2295 |  | 1 | 11.8 | 1 |
| minmax.kmeans.L3.linear.proto | 3.2355 |  | 1 | 11.8 | 1 |
| minmax.kmeans.L3.xgb.pca | 3.8377 |  | 1 | 11.8 | 2 |
| minmax.kmeans.L3.xgb.proto | 3.7943 |  | 1 | 11.8 | 2 |
| minmax.kmeans.sqrt.lgbm.pca | 3.5828 |  | 1 | 11.0 | 1 |
| minmax.kmeans.sqrt.lgbm.proto | 3.5233 |  | 1 | 11.0 | 2 |
| minmax.kmeans.sqrt.linear.pca | 3.2264 |  | 1 | 11.0 | 1 |
| minmax.kmeans.sqrt.linear.proto | 3.2299 |  | 1 | 11.0 | 1 |
| minmax.kmeans.sqrt.xgb.pca | 3.8399 |  | 1 | 11.0 | 2 |
| minmax.kmeans.sqrt.xgb.proto | 3.7706 |  | 1 | 11.0 | 2 |
| minmax.singletons.L2.lgbm.pca | 3.3962 |  | 1 | 20.0 | 1 |
| minmax.singletons.L2.lgbm.proto | 3.3125 |  | 1 | 20.0 | 1 |
| minmax.singletons.L2.linear.pca | 3.2630 |  | 1 | 20.0 | 0 |
| minmax.singletons.L2.linear.proto | 3.2460 |  | 1 | 20.0 | 0 |
| minmax.singletons.L2.xgb.pca | 3.5300 |  | 1 | 20.0 | 1 |
| minmax.singletons.L2.xgb.proto | 3.5770 |  | 1 | 20.0 | 1 |
| minmax.singletons.L3.lgbm.pca | 3.3962 |  | 1 | 20.0 | 1 |
| minmax.singletons.L3.lgbm.proto | 3.3125 |  | 1 | 20.0 | 1 |
| minmax.singletons.L3.linear.pca | 3.2630 |  | 1 | 20.0 | 0 |
| minmax.singletons.L3.linear.proto | 3.2460 |  | 1 | 20.0 | 0 |
| minmax.singletons.L3.xgb.pca | 3.5300 |  | 1 | 20.0 | 1 |
| minmax.singletons.L3.xgb.proto | 3.5770 |  | 1 | 20.0 | 1 |
| minmax.singletons.sqrt.lgbm.pca | 3.3962 |  | 1 | 20.0 | 1 |
| minmax.singletons.sqrt.lgbm.proto | 3.3125 |  | 1 | 20.0 | 1 |
| minmax.singletons.sqrt.linear.pca | 3.2630 |  | 1 | 20.0 | 0 |
| minmax.singletons.sqrt.linear.proto | 3.2460 |  | 1 | 20.0 | 0 |
| minmax.singletons.sqrt.xgb.pca | 3.5300 |  | 1 | 20.0 | 1 |
| minmax.singletons.sqrt.xgb.proto | 3.5770 |  | 1 | 20.0 | 1 |
| minmax.spectral.L2.lgbm.pca | 3.6782 |  | 1 | 8.8 | 1 |
| minmax.spectral.L2.lgbm.proto | 3.5136 |  | 1 | 8.8 | 2 |
| minmax.spectral.L2.linear.pca | 3.2502 |  | 1 | 8.8 | 1 |
| minmax.spectral.L2.linear.proto | 3.2939 |  | 1 | 8.8 | 1 |
| minmax.spectral.L2.xgb.pca | 3.6363 |  | 1 | 8.8 | 1 |
| minmax.spectral.L2.xgb.proto | 3.5633 |  | 1 | 8.8 | 2 |
| minmax.spectral.L3.lgbm.pca | 3.6818 |  | 1 | 9.8 | 1 |
| minmax.spectral.L3.lgbm.proto | 3.6175 |  | 1 | 9.8 | 2 |
| minmax.spectral.L3.linear.pca | 3.2611 |  | 1 | 9.8 | 1 |
| minmax.spectral.L3.linear.proto | 3.3080 |  | 1 | 9.8 | 1 |
| minmax.spectral.L3.xgb.pca | 3.6976 |  | 1 | 9.8 | 1 |
| minmax.spectral.L3.xgb.proto | 3.5916 |  | 1 | 9.8 | 2 |
| minmax.spectral.sqrt.lgbm.pca | 3.7035 |  | 1 | 9.0 | 1 |
| minmax.spectral.sqrt.lgbm.proto | 3.5556 |  | 1 | 9.0 | 2 |
| minmax.spectral.sqrt.linear.pca | 3.2547 |  | 1 | 9.0 | 0 |
| minmax.spectral.sqrt.linear.proto | 3.2928 |  | 1 | 9.0 | 1 |
| minmax.spectral.sqrt.xgb.pca | 3.6813 |  | 1 | 9.0 | 1 |
| minmax.spectral.sqrt.xgb.proto | 3.5709 |  | 1 | 9.0 | 2 |
| minmax.varclus.L2.lgbm.pca | 3.5130 |  | 1 | 10.5 | 1 |
| minmax.varclus.L2.lgbm.proto | 3.6219 |  | 1 | 10.5 | 1 |
| minmax.varclus.L2.linear.pca | 3.0416 |  | 1 | 10.5 | 0 |
| minmax.varclus.L2.linear.proto | 3.0576 |  | 1 | 10.5 | 1 |
| minmax.varclus.L2.xgb.pca | 3.4905 |  | 1 | 10.5 | 1 |
| minmax.varclus.L2.xgb.proto | 3.5268 |  | 1 | 10.5 | 1 |
| minmax.varclus.L3.lgbm.pca | 3.5909 |  | 1 | 11.0 | 1 |
| minmax.varclus.L3.lgbm.proto | 3.6267 |  | 1 | 11.0 | 1 |
| minmax.varclus.L3.linear.pca | 3.0366 |  | 1 | 11.0 | 0 |
| minmax.varclus.L3.linear.proto | 3.0695 |  | 1 | 11.0 | 1 |
| minmax.varclus.L3.xgb.pca | 3.5782 |  | 1 | 11.0 | 1 |
| minmax.varclus.L3.xgb.proto | 3.5083 |  | 1 | 11.0 | 1 |
| minmax.varclus.sqrt.lgbm.pca | 3.6096 |  | 1 | 10.8 | 1 |
| minmax.varclus.sqrt.lgbm.proto | 3.6169 |  | 1 | 10.8 | 1 |
| minmax.varclus.sqrt.linear.pca | 3.0362 |  | 1 | 10.8 | 0 |
| minmax.varclus.sqrt.linear.proto | 3.0723 |  | 1 | 10.8 | 1 |
| minmax.varclus.sqrt.xgb.pca | 3.5768 |  | 1 | 10.8 | 1 |
| minmax.varclus.sqrt.xgb.proto | 3.5016 |  | 1 | 10.8 | 1 |
| rank.expert.L2.lgbm.pca | 3.4195 |  | 1 | 8.0 | 1 |
| rank.expert.L2.lgbm.proto | 3.1709 |  | 1 | 8.0 | 1 |
| rank.expert.L2.linear.pca | 3.1013 |  | 1 | 8.0 | 0 |
| rank.expert.L2.linear.proto | 3.0826 |  | 1 | 8.0 | 1 |
| rank.expert.L2.xgb.pca | 3.2961 |  | 1 | 8.0 | 1 |
| rank.expert.L2.xgb.proto | 3.1595 |  | 1 | 8.0 | 1 |
| rank.expert.L3.lgbm.pca | 3.3916 |  | 1 | 10.0 | 1 |
| rank.expert.L3.lgbm.proto | 3.1544 |  | 1 | 10.0 | 1 |
| rank.expert.L3.linear.pca | 3.0330 |  | 1 | 10.0 | 0 |
| rank.expert.L3.linear.proto | 3.1313 |  | 1 | 10.0 | 1 |
| rank.expert.L3.xgb.pca | 3.3274 |  | 1 | 10.0 | 1 |
| rank.expert.L3.xgb.proto | 3.1806 |  | 1 | 10.0 | 1 |
| rank.expert.sqrt.lgbm.pca | 3.3887 |  | 1 | 9.0 | 1 |
| rank.expert.sqrt.lgbm.proto | 3.0694 |  | 1 | 9.0 | 1 |
| rank.expert.sqrt.linear.pca | 3.0840 |  | 1 | 9.0 | 0 |
| rank.expert.sqrt.linear.proto | 3.0826 |  | 1 | 9.0 | 1 |
| rank.expert.sqrt.xgb.pca | 3.2679 |  | 1 | 9.0 | 1 |
| rank.expert.sqrt.xgb.proto | 3.0976 |  | 1 | 9.0 | 1 |
| rank.hier.L2.lgbm.pca | 3.5623 |  | 1 | 11.0 | 1 |
| rank.hier.L2.lgbm.proto | 3.5715 |  | 1 | 11.0 | 1 |
| rank.hier.L2.linear.pca | 3.5953 |  | 1 | 11.0 | 0 |
| rank.hier.L2.linear.proto | 3.5826 |  | 1 | 11.0 | 1 |
| rank.hier.L2.xgb.pca | 3.7923 |  | 1 | 11.0 | 1 |
| rank.hier.L2.xgb.proto | 3.7716 |  | 1 | 11.0 | 1 |
| rank.hier.L3.lgbm.pca | 3.6443 |  | 1 | 11.5 | 1 |
| rank.hier.L3.lgbm.proto | 3.6750 |  | 1 | 11.5 | 1 |
| rank.hier.L3.linear.pca | 3.5958 |  | 1 | 11.5 | 0 |
| rank.hier.L3.linear.proto | 3.6076 |  | 1 | 11.5 | 1 |
| rank.hier.L3.xgb.pca | 3.8675 |  | 1 | 11.5 | 1 |
| rank.hier.L3.xgb.proto | 3.8626 |  | 1 | 11.5 | 1 |
| rank.hier.sqrt.lgbm.pca | 3.6181 |  | 1 | 11.2 | 1 |
| rank.hier.sqrt.lgbm.proto | 3.6610 |  | 1 | 11.2 | 1 |
| rank.hier.sqrt.linear.pca | 3.6035 |  | 1 | 11.2 | 0 |
| rank.hier.sqrt.linear.proto | 3.6025 |  | 1 | 11.2 | 1 |
| rank.hier.sqrt.xgb.pca | 3.8596 |  | 1 | 11.2 | 1 |
| rank.hier.sqrt.xgb.proto | 3.8533 |  | 1 | 11.2 | 1 |
| rank.kmeans.L2.lgbm.pca | 3.6239 |  | 1 | 11.0 | 2 |
| rank.kmeans.L2.lgbm.proto | 3.5960 |  | 1 | 11.0 | 2 |
| rank.kmeans.L2.linear.pca | 3.6384 |  | 1 | 11.0 | 1 |
| rank.kmeans.L2.linear.proto | 3.5820 |  | 1 | 11.0 | 2 |
| rank.kmeans.L2.xgb.pca | 3.8195 |  | 1 | 11.0 | 2 |
| rank.kmeans.L2.xgb.proto | 3.7858 |  | 1 | 11.0 | 2 |
| rank.kmeans.L3.lgbm.pca | 3.6799 |  | 1 | 11.8 | 2 |
| rank.kmeans.L3.lgbm.proto | 3.7217 |  | 1 | 11.8 | 2 |
| rank.kmeans.L3.linear.pca | 3.6434 |  | 1 | 11.8 | 1 |
| rank.kmeans.L3.linear.proto | 3.6048 |  | 1 | 11.8 | 2 |
| rank.kmeans.L3.xgb.pca | 3.8794 |  | 1 | 11.8 | 2 |
| rank.kmeans.L3.xgb.proto | 3.8814 |  | 1 | 11.8 | 3 |
| rank.kmeans.sqrt.lgbm.pca | 3.6540 |  | 1 | 11.5 | 2 |
| rank.kmeans.sqrt.lgbm.proto | 3.7080 |  | 1 | 11.5 | 2 |
| rank.kmeans.sqrt.linear.pca | 3.6510 |  | 1 | 11.5 | 1 |
| rank.kmeans.sqrt.linear.proto | 3.5997 |  | 1 | 11.5 | 2 |
| rank.kmeans.sqrt.xgb.pca | 3.8716 |  | 1 | 11.5 | 2 |
| rank.kmeans.sqrt.xgb.proto | 3.8722 |  | 1 | 11.5 | 2 |
| rank.singletons.L2.lgbm.pca | 3.3636 |  | 1 | 20.0 | 1 |
| rank.singletons.L2.lgbm.proto | 3.3157 |  | 1 | 20.0 | 1 |
| rank.singletons.L2.linear.pca | 3.1180 |  | 1 | 20.0 | 0 |
| rank.singletons.L2.linear.proto | 3.0050 |  | 1 | 20.0 | 0 |
| rank.singletons.L2.xgb.pca | 3.5583 |  | 1 | 20.0 | 1 |
| rank.singletons.L2.xgb.proto | 3.5747 |  | 1 | 20.0 | 1 |
| rank.singletons.L3.lgbm.pca | 3.3636 |  | 1 | 20.0 | 1 |
| rank.singletons.L3.lgbm.proto | 3.3157 |  | 1 | 20.0 | 1 |
| rank.singletons.L3.linear.pca | 3.1180 |  | 1 | 20.0 | 0 |
| rank.singletons.L3.linear.proto | 3.0050 |  | 1 | 20.0 | 1 |
| rank.singletons.L3.xgb.pca | 3.5583 |  | 1 | 20.0 | 1 |
| rank.singletons.L3.xgb.proto | 3.5747 |  | 1 | 20.0 | 1 |
| rank.singletons.sqrt.lgbm.pca | 3.3636 |  | 1 | 20.0 | 1 |
| rank.singletons.sqrt.lgbm.proto | 3.3157 |  | 1 | 20.0 | 1 |
| rank.singletons.sqrt.linear.pca | 3.1180 |  | 1 | 20.0 | 0 |
| rank.singletons.sqrt.linear.proto | 3.0050 |  | 1 | 20.0 | 0 |
| rank.singletons.sqrt.xgb.pca | 3.5583 |  | 1 | 20.0 | 1 |
| rank.singletons.sqrt.xgb.proto | 3.5747 |  | 1 | 20.0 | 1 |
| rank.spectral.L2.lgbm.pca | 3.6092 |  | 1 | 9.0 | 1 |
| rank.spectral.L2.lgbm.proto | 3.5045 |  | 1 | 9.0 | 2 |
| rank.spectral.L2.linear.pca | 3.5995 |  | 1 | 9.0 | 1 |
| rank.spectral.L2.linear.proto | 3.6450 |  | 1 | 9.0 | 2 |
| rank.spectral.L2.xgb.pca | 3.6295 |  | 1 | 9.0 | 1 |
| rank.spectral.L2.xgb.proto | 3.5208 |  | 1 | 9.0 | 2 |
| rank.spectral.L3.lgbm.pca | 3.6924 |  | 1 | 10.0 | 1 |
| rank.spectral.L3.lgbm.proto | 3.5478 |  | 1 | 10.0 | 2 |
| rank.spectral.L3.linear.pca | 3.5950 |  | 1 | 10.0 | 1 |
| rank.spectral.L3.linear.proto | 3.6734 |  | 1 | 10.0 | 1 |
| rank.spectral.L3.xgb.pca | 3.7984 |  | 1 | 10.0 | 2 |
| rank.spectral.L3.xgb.proto | 3.6141 |  | 1 | 10.0 | 2 |
| rank.spectral.sqrt.lgbm.pca | 3.6940 |  | 1 | 9.8 | 1 |
| rank.spectral.sqrt.lgbm.proto | 3.5319 |  | 1 | 9.8 | 2 |
| rank.spectral.sqrt.linear.pca | 3.6019 |  | 1 | 9.8 | 1 |
| rank.spectral.sqrt.linear.proto | 3.6705 |  | 1 | 9.8 | 1 |
| rank.spectral.sqrt.xgb.pca | 3.8052 |  | 1 | 9.8 | 1 |
| rank.spectral.sqrt.xgb.proto | 3.5983 |  | 1 | 9.8 | 2 |
| rank.varclus.L2.lgbm.pca | 3.6074 |  | 1 | 11.0 | 1 |
| rank.varclus.L2.lgbm.proto | 3.4688 |  | 1 | 11.0 | 1 |
| rank.varclus.L2.linear.pca | 3.1684 |  | 1 | 11.0 | 0 |
| rank.varclus.L2.linear.proto | 3.1448 |  | 1 | 11.0 | 1 |
| rank.varclus.L2.xgb.pca | 3.5884 |  | 1 | 11.0 | 1 |
| rank.varclus.L2.xgb.proto | 3.5045 |  | 1 | 11.0 | 1 |
| rank.varclus.L3.lgbm.pca | 3.7045 |  | 1 | 11.2 | 1 |
| rank.varclus.L3.lgbm.proto | 3.5559 |  | 1 | 11.2 | 1 |
| rank.varclus.L3.linear.pca | 3.2028 |  | 1 | 11.2 | 0 |
| rank.varclus.L3.linear.proto | 3.2030 |  | 1 | 11.2 | 1 |
| rank.varclus.L3.xgb.pca | 3.6790 |  | 1 | 11.2 | 1 |
| rank.varclus.L3.xgb.proto | 3.5920 |  | 1 | 11.2 | 1 |
| rank.varclus.sqrt.lgbm.pca | 3.6074 |  | 1 | 11.0 | 1 |
| rank.varclus.sqrt.lgbm.proto | 3.4688 |  | 1 | 11.0 | 1 |
| rank.varclus.sqrt.linear.pca | 3.1684 |  | 1 | 11.0 | 0 |
| rank.varclus.sqrt.linear.proto | 3.1448 |  | 1 | 11.0 | 1 |
| rank.varclus.sqrt.xgb.pca | 3.5884 |  | 1 | 11.0 | 1 |
| rank.varclus.sqrt.xgb.proto | 3.5045 |  | 1 | 11.0 | 1 |
