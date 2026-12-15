# E24_link_calibration (development)

Can the overconfidence of 'about' statements under the log link be bounded or calibrated? The readable set-ups with per-class 'about' formulas and the log link (crop, DSADS; Dry Bean's fixed recipe as a check): a floor on each statement's degree before the logarithm x a temperature fitted on out-of-fold predictions inside the training rows x the logistic penalty C.

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.f05.raw.C0.1 | 0.1795 |  | 1 |  | 2 |
| readable.f05.raw.C1 | 0.1268 |  | 1 |  | 3 |
| readable.f05.raw.C10 | 0.1593 |  | 1 |  | 3 |
| readable.f05.temp.C0.1 | 0.1261 |  | 1 |  | 4 |
| readable.f05.temp.C1 | 0.1249 |  | 1 |  | 4 |
| readable.f05.temp.C10 | 0.1461 |  | 1 |  | 3 |
| readable.f2.raw.C0.1 | 0.1672 |  | 1 |  | 2 |
| readable.f2.raw.C1 | 0.1134 |  | 1 |  | 2 |
| readable.f2.raw.C10 | 0.1351 |  | 1 |  | 3 |
| readable.f2.temp.C0.1 | 0.1091 |  | 1 |  | 3 |
| readable.f2.temp.C1 | 0.1101 |  | 1 |  | 4 |
| readable.f2.temp.C10 | 0.1288 |  | 1 |  | 5 |
| readable.f3.raw.C0.1 | 0.1691 |  | 1 |  | 2 |
| readable.f3.raw.C1 | 0.1097 |  | 1 |  | 3 |
| readable.f3.raw.C10 | 0.1378 |  | 1 |  | 3 |
| readable.f3.temp.C0.1 | 0.1027 |  | 1 |  | 4 |
| readable.f3.temp.C1 | 0.1048 |  | 1 |  | 4 |
| readable.f3.temp.C10 | 0.1292 |  | 1 |  | 4 |
| readable.f6.raw.C0.1 | 0.1733 |  | 1 |  | 3 |
| readable.f6.raw.C1 | 0.1075 |  | 1 |  | 1 |
| readable.f6.raw.C10 | 0.1253 |  | 1 |  | 3 |
| readable.f6.temp.C0.1 | 0.1025 |  | 1 |  | 3 |
| readable.f6.temp.C1 | 0.1010 |  | 1 |  | 4 |
| readable.f6.temp.C10 | 0.1214 |  | 1 |  | 4 |

## drybean — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.f05.raw.C0.1 | 0.2530 |  | 1 |  | 4 |
| readable.f05.raw.C1 | 0.2378 |  | 1 |  | 4 |
| readable.f05.raw.C10 | 0.2338 |  | 1 |  | 5 |
| readable.f05.temp.C0.1 | 0.2513 |  | 1 |  | 5 |
| readable.f05.temp.C1 | 0.2377 |  | 1 |  | 5 |
| readable.f05.temp.C10 | 0.2337 |  | 1 |  | 6 |
| readable.f2.raw.C0.1 | 0.2395 |  | 1 |  | 4 |
| readable.f2.raw.C1 | 0.2280 |  | 1 |  | 4 |
| readable.f2.raw.C10 | 0.2243 |  | 1 |  | 5 |
| readable.f2.temp.C0.1 | 0.2381 |  | 1 |  | 5 |
| readable.f2.temp.C1 | 0.2279 |  | 1 |  | 5 |
| readable.f2.temp.C10 | 0.2243 |  | 1 |  | 6 |
| readable.f3.raw.C0.1 | 0.2327 |  | 1 |  | 4 |
| readable.f3.raw.C1 | 0.2231 |  | 1 |  | 4 |
| readable.f3.raw.C10 | 0.2207 |  | 1 |  | 5 |
| readable.f3.temp.C0.1 | 0.2314 |  | 1 |  | 5 |
| readable.f3.temp.C1 | 0.2230 |  | 1 |  | 5 |
| readable.f3.temp.C10 | 0.2206 |  | 1 |  | 6 |
| readable.f6.raw.C0.1 | 0.2314 |  | 1 |  | 4 |
| readable.f6.raw.C1 | 0.2224 |  | 1 |  | 4 |
| readable.f6.raw.C10 | 0.2199 |  | 1 |  | 4 |
| readable.f6.temp.C0.1 | 0.2301 |  | 1 |  | 5 |
| readable.f6.temp.C1 | 0.2224 |  | 1 |  | 5 |
| readable.f6.temp.C10 | 0.2199 |  | 1 |  | 6 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| readable.f05.raw.C0.1 | 0.2268 |  | 1 |  | 28 |
| readable.f05.raw.C1 | 0.2185 |  | 1 |  | 28 |
| readable.f05.raw.C10 | 0.2631 |  | 1 |  | 28 |
| readable.f05.temp.C0.1 | 0.2140 |  | 1 |  | 30 |
| readable.f05.temp.C1 | 0.2204 |  | 1 |  | 30 |
| readable.f05.temp.C10 | 0.2243 |  | 1 |  | 29 |
| readable.f2.raw.C0.1 | 0.1980 |  | 1 |  | 29 |
| readable.f2.raw.C1 | 0.1926 |  | 1 |  | 28 |
| readable.f2.raw.C10 | 0.2558 |  | 1 |  | 28 |
| readable.f2.temp.C0.1 | 0.1834 |  | 1 |  | 31 |
| readable.f2.temp.C1 | 0.1944 |  | 1 |  | 30 |
| readable.f2.temp.C10 | 0.2115 |  | 1 |  | 30 |
| readable.f3.raw.C0.1 | 0.1930 |  | 1 |  | 28 |
| readable.f3.raw.C1 | 0.1860 |  | 1 |  | 28 |
| readable.f3.raw.C10 | 0.2367 |  | 1 |  | 28 |
| readable.f3.temp.C0.1 | 0.1799 |  | 1 |  | 31 |
| readable.f3.temp.C1 | 0.1888 |  | 1 |  | 30 |
| readable.f3.temp.C10 | 0.2045 |  | 1 |  | 30 |
| readable.f6.raw.C0.1 | 0.1788 |  | 1 |  | 29 |
| readable.f6.raw.C1 | 0.1710 |  | 1 |  | 28 |
| readable.f6.raw.C10 | 0.2364 |  | 1 |  | 29 |
| readable.f6.temp.C0.1 | 0.1631 |  | 1 |  | 32 |
| readable.f6.temp.C1 | 0.1711 |  | 1 |  | 30 |
| readable.f6.temp.C10 | 0.1878 |  | 1 |  | 30 |
