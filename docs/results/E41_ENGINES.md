# E41: flights left until failure, NASA's simulated jet engines

Run 29 December 2026 on one machine (a Linux cloud container, not the Mac), under the plan written before any score
([plan](E41_E44_PLAN.md)). Settings chosen on FD001's training engines ([development](E41_engines_development.md)),
frozen, then scored once on NASA's 200 test engines, at each engine's last recorded flight.

**The primary claim fails.** Cox regression on the IBA statements is not clearly better than ridge on the same
statements: RMSE 18.92 against 19.21, difference -0.29 flights, 95 % interval [-1.02, +0.43] (resampling engines).

| Model | FD001 | FD003 | Both | Both, minus IBA + Cox [95 % interval] |
|---|---|---|---|---|
| LightGBM | 15.96 | 16.20 | **16.08** | -2.84 [-4.76, -1.01] |
| Cox on the plain inputs | 16.77 | 17.34 | 17.06 | -1.86 [-3.68, -0.03] |
| Lasso | 18.85 | 18.90 | 18.88 | -0.04 [-1.59, +1.55] |
| Ridge on the plain inputs | 18.87 | 18.89 | 18.88 | -0.04 [-1.56, +1.56] |
| **IBA + Cox** | 18.48 | 19.35 | **18.92** | |
| IBA + ridge | 19.12 | 19.30 | 19.21 | +0.29 [-0.43, +1.02] |

RMSE in flights, lower is better; 100 engines per set. The target is the number of flights left, at most 125.

- **IBA trails LightGBM by 2.8 flights (18 %)** and is level with lasso and ridge on the plain inputs.
- **Cox helps the plain inputs more than the statements.** On the plain inputs the test RMSE is 17.06 with Cox and
  18.88 with ridge. This comparison was not planned as a claim and has no interval of its own.
- IBA uses 12 statements with 23 literals per set. The plain models read 75 inputs (each sensor, its mean and its
  spread over 24 flights).
- Some statements read directly as wear. On FD001, "core speed above 9080" (`Nc`) and "mean temperature at the
  low-pressure compressor outlet above 643" (`T24`) both shorten the predicted life. Others overlap and partly cancel:
  "flights NOT high" lengthens it while "flights NOT above 114 AND `Ps30` NOT high" shortens it, so single weights
  must not be read alone.

Limits: simulated engines, one flight condition, one fixed IBA setting against a tuned LightGBM. The cap also applies
to the test engines, so these numbers are not to be compared with published ones without checking how they treat it.
