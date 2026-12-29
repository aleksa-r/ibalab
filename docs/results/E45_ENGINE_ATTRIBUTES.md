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
