# E6_multiclass (development)

Multiclass: one shared formula per group (few features, same for all classes) or one formula per class (one against the rest; more features, class-specific readings)?

## crop — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| shared | 1.4655 |  | 1 | 2.0 | 0 |
| per_class | 0.2028 |  | 1 |  | 1 |
| shared_lightgbm | 1.5458 |  | 1 | 2.0 | 4 |
| per_class_lightgbm | 0.1411 |  | 1 |  | 7 |

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| shared | 0.6281 |  | 1 | 17.0 | 3 |
| per_class | 0.2741 |  | 1 |  | 11 |
| shared_lightgbm | 0.7966 |  | 1 | 17.0 | 10 |
| per_class_lightgbm | 0.3797 |  | 1 |  | 61 |

## Paired comparison against `shared` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| crop | per_class | 1870 | -1.26275 | -86.16 | [-1.29558, -1.23491] | 0.000 | 0.000 |
| crop | per_class_lightgbm | 1870 | -1.32439 | -90.37 | [-1.36424, -1.29067] | 0.000 | 0.000 |
| crop | shared_lightgbm | 1870 | +0.08026 | +5.48 | [+0.01121, +0.14044] | 0.013 | 0.196 |
| dsads | per_class | 6840 | -0.35408 | -56.37 | [-0.47069, -0.24558] | 0.000 | 0.050 |
| dsads | per_class_lightgbm | 6840 | -0.24844 | -39.55 | [-0.34899, -0.14661] | 0.000 | 0.051 |
| dsads | shared_lightgbm | 6840 | +0.16847 | +26.82 | [+0.06173, +0.27957] | 0.003 | 0.660 |

## Formulas of `shared` (final split)

**crop**

| group | formula | coefficient |
|---|---|---|
| soil | P high |  |
| climate | humidity high |  |

**dsads**

| group | formula | coefficient |
|---|---|---|
| torso_acc | torso__acc__x_std high |  |
| torso_gyro | torso__gyro__y_std high |  |
| torso_mag | torso__mag__z_std high |  |
| right_arm_acc | right_arm__acc__x_std high |  |
| right_arm_gyro | right_arm__gyro__y_std high |  |
| right_arm_mag | right_arm__mag__x_std high |  |
| left_arm_acc | left_arm__acc__x_std high |  |
| left_arm_gyro | left_arm__gyro__z_std high |  |
| left_arm_mag | left_arm__mag__x_std high |  |
| right_leg_acc | right_leg__acc__y_std high |  |
| right_leg_gyro | right_leg__gyro__z_std high |  |
| right_leg_mag | right_leg__mag__y_std high |  |
| left_leg_acc | left_leg__acc__y_std high |  |
| left_leg_gyro | left_leg__gyro__z_std high |  |
| left_leg_mag | left_leg__mag__y_std high |  |
| emb:motion_code | emb:motion_code:like_prototype_4 high |  |
