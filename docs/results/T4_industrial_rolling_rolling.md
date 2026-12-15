# T4_industrial_rolling (rolling)

Study 2: do the statements transfer? the statements of the SKAB valve1 experiments on valve2 and on the other experiments, and of valve2 on the others. L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model. Each scored on three consecutive hold-out windows.

## skab_other — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.3212 |  | 1 | 5.0 | 2 |
| L1_frozen_valve1 | 0.2116 |  | 1 | 5.0 | 2 |
| L1_frozen_valve2 | 0.2108 |  | 1 | 7.0 | 0 |
| L2_refit_valve1 | 0.2371 |  | 1 | 5.0 | 0 |
| L2_refit_valve2 | 0.2507 |  | 1 | 7.0 | 0 |
| L3_tuned | 0.3212 |  | 1 | 5.0 | 0 |
| default_iba | 0.3058 |  | 1 | 6.0 | 0 |
| raw_linear | 0.3896 |  | 1 |  | 0 |

## skab_valve2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.9369 |  | 1 | 7.0 | 2 |
| L1_frozen | 0.9567 |  | 1 | 5.0 | 2 |
| L2_refit | 0.9218 |  | 1 | 5.0 | 2 |
| L3_tuned | 0.9201 |  | 1 | 7.0 | 2 |
| default_iba | 0.9382 |  | 1 | 7.0 | 2 |
| raw_linear | 0.9170 |  | 1 |  | 2 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| skab_other | L1_frozen_valve1 | 404 | +4.00173 | +589.53 | [+0.45186, +7.46093] | 0.043 | 0.364 |
| skab_other | L1_frozen_valve2 | 404 | +3.01470 | +444.12 | [+0.93473, +4.80244] | 0.004 | 0.363 |
| skab_other | L2_refit_valve1 | 404 | +0.04082 | +6.01 | [-0.09411, +0.15640] | 0.530 | 0.266 |
| skab_other | L2_refit_valve2 | 404 | +0.08989 | +13.24 | [-0.09944, +0.26810] | 0.357 | 0.054 |
| skab_other | L3_tuned | 404 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| skab_other | default_iba | 404 | +0.12820 | +18.89 | [-0.03639, +0.29030] | 0.126 | 0.719 |
| skab_other | raw_linear | 404 | +2.82804 | +416.62 | [-0.28560, +5.93917] | 0.119 | 0.737 |
| skab_valve2 | L1_frozen | 212 | +0.53278 | +203.52 | [+0.04241, +0.95462] | 0.032 | – |
| skab_valve2 | L2_refit | 212 | +0.02781 | +10.62 | [-0.01550, +0.06361] | 0.245 | – |
| skab_valve2 | L3_tuned | 212 | +0.03043 | +11.62 | [-0.00222, +0.06231] | 0.070 | – |
| skab_valve2 | default_iba | 212 | +0.03847 | +14.69 | [-0.03415, +0.09267] | 0.303 | – |
| skab_valve2 | raw_linear | 212 | +0.14366 | +54.88 | [-0.06285, +0.40000] | 0.222 | – |

## Formulas of `L0_recipe` (final split)

**skab_other**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_2 high | +1.290 |
| electrical | current high AND voltage NOT high | -0.603 |
| thermal | temperature NOT high | +0.439 |
| hydraulic | flow_rate__std24 high | +0.125 |

**skab_valve2**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_1__std24 high AND vibration_2__std24 high | +0.903 |
| electrical | current high AND voltage NOT high | +0.233 |
| thermal | temperature NOT high AND thermocouple NOT high | -0.193 |
| hydraulic | flow_rate NOT high | +5.635 |

## Formulas of `L2_refit` (final split)

**skab_valve2**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_1__std24 NOT high | -0.788 |
| electrical | voltage NOT high | +0.080 |
| thermal | temperature__diff1 high AND temperature NOT high | +0.198 |
| hydraulic | flow_rate NOT high | +5.440 |

## Formulas of `L2_refit_valve1` (final split)

**skab_other**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_1__std24 NOT high | -0.390 |
| electrical | voltage NOT high | +0.059 |
| thermal | temperature__diff1 high AND temperature NOT high | +0.370 |
| hydraulic | flow_rate NOT high | +0.389 |

## Formulas of `L2_refit_valve2` (final split)

**skab_other**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_1__std24 high AND vibration_2__std24 high | +0.212 |
| electrical | current high AND voltage NOT high | +0.358 |
| thermal | temperature NOT high AND thermocouple NOT high | -0.104 |
| hydraulic | flow_rate NOT high | +0.606 |
