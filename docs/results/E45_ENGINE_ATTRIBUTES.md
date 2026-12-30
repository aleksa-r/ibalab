# E45: finer cuts, several cuts and "about" on the jet engines

## Plan (written 29 December 2026, before any of these variants was scored)

Exploratory: it follows from E41's result. Only the training engines of FD001 and FD003 are used (4 folds, whole
engines). NASA's test engines were scored in E41 and stay closed.

**A flaw found while preparing this.** A cut point is rounded to three significant digits. For a sensor that moves
little around a large value, that moves the cut: the best cut of the fan speed `Nf` is 2388.15 (81 % of rows below) but
2390 is used, which lies above every row, so the attribute carries nothing.

IBA with E41's setting (G04, Cox with C = 0.1, horizon 125), one change at a time:

| Variant | Change | Compared with |
|---|---|---|
| `base` | as in E41 | |
| `no_cuts` | no "x above t" | `base` |
| `fine` | cut points rounded to the variable's own spread instead of three digits | `base` |
| `cuts3` | up to three cut points per variable, each the next best split | `fine` |
| `about` | "x about v", v = the typical value of rows with a short, a middling and a long time left | `fine` |
| `cuts3_about` | both | `fine` |

**Rule.** A change helps if the RMSE is lower on both sets and the 95 % interval of the pooled difference (resampling
the 200 training engines) lies below zero. The intervals are not corrected for the number of comparisons. Literals are
reported next to the error. LightGBM and Cox on the plain inputs, with E41's settings, give the distance left.
Whatever helps still needs a data set it has not seen: FD002 and FD004 are untouched.

## Result (29 December 2026)

**Nothing passes the rule. The recipe keeps one cut point per variable, as it was.** RMSE in flights, all flights of the
training engines, out of fold ([scores](E45/scores.csv), [differences](E45/differences.csv)):

| Variant | FD001 | FD003 | Both | Literals (FD001 / FD003) |
|---|---|---|---|---|
| `no_cuts` | 18.63 | 18.85 | 18.75 | 20.5 / 16.8 |
| **`base`** | 18.19 | 17.52 | **17.83** | 21.8 / 19.8 |
| `fine` | 18.65 | 17.62 | 18.10 | 20.8 / 20.3 |
| `cuts3` | 18.64 | 17.24 | 17.89 | 15.8 / 21.3 |
| `about` | 19.45 | 18.52 | 18.95 | 14.5 / 16.8 |
| `cuts3_about` | 19.14 | 16.79 | 17.90 | 14.8 / 20.3 |
| Cox, plain inputs | 17.88 | 16.12 | 16.94 | |
| LightGBM | 16.31 | 14.07 | 15.13 | |

| Difference (below zero = better) | Both sets | 95 % interval |
|---|---|---|
| no cuts − one cut | +0.92 | +0.49 to +1.34 |
| finer rounding − three digits | +0.27 | −0.01 to +0.55 |
| three cuts − one cut (both finer) | −0.21 | −0.55 to +0.14 |
| "about" − without it | +0.85 | +0.44 to +1.26 |
| three cuts and "about" − one cut | −0.20 | −0.69 to +0.28 |

- **The one cut point the recipe already has is worth keeping:** without it the error is higher on both sets, clearly so
  on FD003.
- **More cut points make no clear difference**, on either set.
- **"About" makes it worse on both sets.** Together with three cuts the sets disagree: worse on FD001, better on FD003.
- **The rounding flaw is real but costs nothing here.** Cuts that stay inside a sensor's range did not lower the error.
- IBA stays behind LightGBM by 2.70 flights (1.81 to 3.59), about the gap of E41's test engines (2.84).

The options stay in the library, off by default. These are development folds of two simulated engine sets, and the
interval treats the fitted models as given. Why "about" hurts was not looked into.
