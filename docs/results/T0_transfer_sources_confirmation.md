# T0_transfer_sources (confirmation)

Study 2, the sources: the fixed recipe of Study 1 fitted on each source dataset's development rows (its statements and weights are then carried to the matched targets), next to the default IBA model and the linear model on the source's own hold-out.

## beijing_change_Aotizhongxin — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 2.6897 |  | 1 | 9.0 | 2 |
| raw_linear | 2.4427 |  | 1 |  | 2 |
| recipe | 2.6885 |  | 1 | 9.0 | 5 |

## beijing_frost_Aotizhongxin — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.1278 |  | 1 | 8.0 | 2 |
| raw_linear | 0.1195 |  | 1 |  | 0 |
| recipe | 0.1251 |  | 1 | 8.0 | 4 |

## etth1_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 1.4713 |  | 1 | 6.0 | 0 |
| raw_linear | 1.6223 |  | 1 |  | 0 |
| recipe | 1.4663 |  | 1 | 7.0 | 1 |

## etth1_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3592 |  | 1 | 6.0 | 0 |
| raw_linear | 0.3961 |  | 1 |  | 0 |
| recipe | 0.3285 |  | 1 | 7.0 | 1 |

## ettm1_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 1.4873 |  | 1 | 6.0 | 1 |
| raw_linear | 1.6472 |  | 1 |  | 0 |
| recipe | 1.4711 |  | 1 | 7.0 | 4 |

## ettm1_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.3605 |  | 1 | 6.0 | 1 |
| raw_linear | 0.3923 |  | 1 |  | 0 |
| recipe | 0.3246 |  | 1 | 8.0 | 3 |

## skab_valve1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.9398 |  | 1 | 6.0 | 0 |
| raw_linear | 0.9685 |  | 1 |  | 0 |
| recipe | 0.9397 |  | 1 | 5.0 | 0 |

## skab_valve2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.9382 |  | 1 | 7.0 | 0 |
| raw_linear | 0.9170 |  | 1 |  | 0 |
| recipe | 0.9369 |  | 1 | 7.0 | 0 |

## smd_machine-1-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| default_iba | 0.0014 |  | 1 | 1.0 | 3 |
| raw_linear | 0.0073 |  | 1 |  | 2 |
| recipe | 0.0916 |  | 1 | 16.0 | 5 |

## Paired comparison against `recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| beijing_change_Aotizhongxin | default_iba | 5256 | +0.00610 | +0.08 | [-0.27689, +0.28728] | 0.967 | – |
| beijing_change_Aotizhongxin | raw_linear | 5256 | -1.26155 | -17.45 | [-1.65259, -0.86513] | 0.000 | – |
| beijing_frost_Aotizhongxin | default_iba | 5256 | +0.00273 | +2.19 | [-0.00338, +0.01037] | 0.448 | – |
| beijing_frost_Aotizhongxin | raw_linear | 5256 | -0.00550 | -4.40 | [-0.01428, +0.00284] | 0.215 | – |
| etth1_change | default_iba | 2613 | +0.01487 | +0.69 | [-0.07186, +0.11281] | 0.758 | – |
| etth1_change | raw_linear | 2613 | +0.48200 | +22.42 | [+0.28617, +0.66967] | 0.000 | – |
| etth1_rise | default_iba | 2613 | +0.03069 | +9.34 | [+0.01803, +0.04348] | 0.000 | – |
| etth1_rise | raw_linear | 2613 | +0.06759 | +20.58 | [+0.04927, +0.08615] | 0.000 | – |
| ettm1_change | default_iba | 10449 | +0.04800 | +2.22 | [-0.04306, +0.14333] | 0.315 | – |
| ettm1_change | raw_linear | 10449 | +0.54914 | +25.38 | [+0.37246, +0.72939] | 0.000 | – |
| ettm1_rise | default_iba | 10449 | +0.03591 | +11.07 | [+0.02248, +0.05030] | 0.000 | – |
| ettm1_rise | raw_linear | 10449 | +0.06769 | +20.85 | [+0.05315, +0.08268] | 0.000 | – |
| skab_valve1 | default_iba | 482 | +0.08675 | +34.86 | [+0.02724, +0.17127] | 0.018 | – |
| skab_valve1 | raw_linear | 482 | -0.04843 | -19.46 | [-0.14790, +0.04106] | 0.299 | – |
| skab_valve2 | default_iba | 212 | +0.03847 | +14.69 | [-0.03415, +0.09267] | 0.303 | – |
| skab_valve2 | raw_linear | 212 | +0.14366 | +54.88 | [-0.06285, +0.40000] | 0.222 | – |
| smd_machine-1-1 | default_iba | 4272 | -0.61455 | -81.07 | [-1.06157, -0.27774] | 0.003 | – |
| smd_machine-1-1 | raw_linear | 4272 | +0.70227 | +92.65 | [+0.28434, +1.11323] | 0.001 | – |

## Formulas of `recipe` (final split)

**beijing_change_Aotizhongxin**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP__diff1 high AND TEMP__z24 NOT high | +1.221 |
| pressure | PRES__z24 high | -0.187 |
| wind | wind_v__z24 high AND WSPM NOT high | +0.262 |
| rain | RAIN high | +0.017 |
| air_quality | O3__diff1 high AND O3__z24 NOT high | +0.400 |
| calendar | hour_sin high | +3.179 |

**beijing_frost_Aotizhongxin**

| group | formula | coefficient |
|---|---|---|
| temperature | TEMP NOT high AND DEWP NOT high | +4.774 |
| pressure | PRES high | -0.021 |
| wind | wind_v high AND wind_v__z24 NOT high | -0.072 |
| rain | RAIN__std24 NOT high | -0.631 |
| air_quality | O3__std24 NOT high | +0.287 |
| calendar | season_cos high | +2.836 |

**etth1_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | +0.222 |
| middle_voltage_load | MULL__z24 high AND MUFL__diff1 NOT high | +0.057 |
| low_voltage_load | LULL__z24 high | +0.149 |
| oil_temperature | OT__z24 NOT high | +0.460 |
| calendar | hour_sin__lag1 high | +0.796 |

**etth1_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | +0.376 |
| middle_voltage_load | MUFL__diff1 NOT high | -0.067 |
| low_voltage_load | LULL__z24 high | +0.030 |
| oil_temperature | OT__z24 NOT high | +0.570 |
| calendar | hour_sin high AND hour_cos NOT high | +0.945 |

**ettm1_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z96 high AND HUFL__diff4 NOT high | +0.255 |
| middle_voltage_load | MULL__z96 high AND MUFL__diff4 NOT high | +0.037 |
| low_voltage_load | LULL__z96 high | +0.153 |
| oil_temperature | OT__z96 NOT high | +0.458 |
| calendar | hour_sin__lag4 high | +0.801 |

**ettm1_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z96 high AND HUFL__diff4 NOT high | +0.080 |
| middle_voltage_load | MULL__z96 high AND MUFL__diff4 NOT high | +0.212 |
| low_voltage_load | LULL__z96 high | +0.074 |
| oil_temperature | OT__z96 NOT high | +0.577 |
| calendar | hour_sin high AND hour_cos NOT high | +0.934 |

**skab_valve1**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_1__std24 NOT high | +0.207 |
| electrical | voltage NOT high | +0.048 |
| thermal | temperature__diff1 high AND temperature NOT high | -0.079 |
| hydraulic | flow_rate NOT high | +6.923 |

**skab_valve2**

| group | formula | coefficient |
|---|---|---|
| vibration | vibration_1__std24 high AND vibration_2__std24 high | +0.903 |
| electrical | current high AND voltage NOT high | +0.233 |
| thermal | temperature NOT high AND thermocouple NOT high | -0.193 |
| hydraulic | flow_rate NOT high | +5.635 |

**smd_machine-1-1**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.326 |
| around_m08 | m08__std24 high AND m12__std24 high | +4.190 |
| around_m28 | m06 high | +1.589 |
| around_m02 | m02 high | -1.618 |
| around_m09 | m09__std24 high AND m29 high | +8.992 |
| around_m10 | m10 high | +0.061 |
| around_m23 | m25 high | -1.460 |
| around_m24 | m31 high | +1.026 |
| around_m32 | m33 high AND m32 NOT high | +1.945 |
| around_m00 | m00 high | +2.486 |
| around_m01 | m01 high | +0.225 |
| around_m05 | m05 high | +0.118 |
| around_m22 | m22 NOT high | -0.405 |
