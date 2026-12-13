# E5_embeddings (development)

How should an embedding (sky-image CNN features, motion VAE codes) enter an IBA model? As predicates "similar to prototype k" (default), a supervised probe score, principal components, raw dimensions with 1 - x as negation, or not at all.

## dsads — multiclass, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| exclude | 0.6426 |  | 1 | 16.0 | 3 |
| prototype | 0.6281 |  | 1 | 17.0 | 3 |
| probe | 0.6745 |  | 1 | 17.5 | 4 |
| pca | 0.6049 |  | 1 | 17.5 | 3 |
| raw_dims | 0.6246 |  | 1 | 17.5 | 3 |
| raw_model_lightgbm | 0.3637 |  | 1 |  | 28 |

## skippd — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| exclude | 3.2559 |  | 1 | 6.0 | 1 |
| prototype | 3.0826 |  | 1 | 8.0 | 1 |
| probe | 3.1994 |  | 1 | 7.0 | 1 |
| pca | 3.1013 |  | 1 | 8.0 | 1 |
| raw_dims | 3.0913 |  | 1 | 8.0 | 1 |
| raw_model_lightgbm | 3.5077 |  | 1 |  | 2 |

## Paired comparison against `exclude` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| dsads | pca | 6840 | -0.03765 | -5.86 | [-0.07084, -0.01001] | 0.013 | 0.068 |
| dsads | probe | 6840 | +0.03194 | +4.97 | [-0.00180, +0.06770] | 0.072 | 0.608 |
| dsads | prototype | 6840 | -0.01442 | -2.24 | [-0.03326, +0.00463] | 0.125 | 0.433 |
| dsads | raw_dims | 6840 | -0.01795 | -2.79 | [-0.02885, -0.00747] | 0.001 | 0.547 |
| dsads | raw_model_lightgbm | 6840 | -0.27890 | -43.41 | [-0.38360, -0.17743] | 0.000 | 0.059 |
| skippd | pca | 10616 | -0.98285 | -9.27 | [-1.43043, -0.57006] | 0.000 | 0.398 |
| skippd | probe | 10616 | -0.36487 | -3.44 | [-1.09911, +0.30109] | 0.314 | 0.748 |
| skippd | prototype | 10616 | -1.09842 | -10.36 | [-1.57861, -0.66111] | 0.000 | 0.235 |
| skippd | raw_dims | 10616 | -1.04467 | -9.85 | [-1.54976, -0.59090] | 0.000 | 0.275 |
| skippd | raw_model_lightgbm | 10616 | +1.70281 | +16.06 | [+0.00622, +3.57093] | 0.065 | 0.436 |

## Formulas of `exclude` (final split)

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

**skippd**

| group | formula | coefficient |
|---|---|---|
| power_history | pv_now high | +4.219 |
| clear_sky | pv_clear_target high | +3.046 |
| sun | cos_zenith high AND sin_azimuth NOT high | -0.700 |
| weather_forecast | gfs_wind_u high AND gfs_precipitation NOT high | +0.391 |
