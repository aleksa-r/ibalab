# T3_energy_confirmation (confirmation)

Study 2: do the statements transfer? the statements of ETTh1 on ETTh2 and of ETTm1 on ETTm2 (same variables, both tasks). L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model.

## etth2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 4.0232 |  | 1 | 8.0 | 3 |
| L1_frozen | 5.5993 |  | 1 | 7.0 | 2 |
| L2_refit | 4.0763 |  | 1 | 7.0 | 2 |
| L3_tuned | 3.9442 |  | 1 | 9.0 | 3 |
| default_iba | 4.0940 |  | 1 | 6.0 | 2 |
| raw_linear | 4.0113 |  | 1 |  | 2 |

## etth2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.2302 |  | 1 | 7.0 | 3 |
| L1_frozen | 0.3605 |  | 1 | 7.0 | 2 |
| L2_refit | 0.3045 |  | 1 | 7.0 | 0 |
| L3_tuned | 0.2302 |  | 1 | 7.0 | 1 |
| default_iba | 0.2431 |  | 1 | 8.0 | 0 |
| raw_linear | 0.2170 |  | 1 |  | 0 |

## ettm2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 4.0398 |  | 1 | 8.0 | 4 |
| L1_frozen | 5.5906 |  | 1 | 7.0 | 0 |
| L2_refit | 4.0847 |  | 1 | 7.0 | 0 |
| L3_tuned | 3.9037 |  | 1 | 9.0 | 4 |
| default_iba | 4.0955 |  | 1 | 6.0 | 1 |
| raw_linear | 4.0076 |  | 1 |  | 0 |

## ettm2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.2320 |  | 1 | 8.0 | 3 |
| L1_frozen | 0.3594 |  | 1 | 8.0 | 0 |
| L2_refit | 0.3056 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.2195 |  | 1 | 8.0 | 0 |
| default_iba | 0.2450 |  | 1 | 8.0 | 1 |
| raw_linear | 0.2176 |  | 1 |  | 0 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| etth2_change | L1_frozen | 2613 | +15.16630 | +93.70 | [+11.79853, +18.32426] | 0.000 | – |
| etth2_change | L2_refit | 2613 | +0.43050 | +2.66 | [+0.03072, +0.82198] | 0.033 | – |
| etth2_change | L3_tuned | 2613 | -0.62884 | -3.89 | [-0.79243, -0.46307] | 0.000 | – |
| etth2_change | default_iba | 2613 | +0.57525 | +3.55 | [-0.12000, +1.23321] | 0.094 | – |
| etth2_change | raw_linear | 2613 | -0.09546 | -0.59 | [-1.59132, +1.35552] | 0.899 | – |
| etth2_rise | L1_frozen | 2613 | +0.13032 | +56.60 | [+0.11056, +0.14809] | 0.000 | – |
| etth2_rise | L2_refit | 2613 | +0.07427 | +32.26 | [+0.05434, +0.09397] | 0.000 | – |
| etth2_rise | L3_tuned | 2613 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| etth2_rise | default_iba | 2613 | +0.01283 | +5.57 | [+0.00534, +0.02023] | 0.000 | – |
| etth2_rise | raw_linear | 2613 | -0.01319 | -5.73 | [-0.02093, -0.00559] | 0.001 | – |
| ettm2_change | L1_frozen | 10449 | +14.93486 | +91.51 | [+12.57818, +17.23675] | 0.000 | – |
| ettm2_change | L2_refit | 10449 | +0.36508 | +2.24 | [+0.04398, +0.68701] | 0.028 | – |
| ettm2_change | L3_tuned | 10449 | -1.08103 | -6.62 | [-1.36159, -0.81403] | 0.000 | – |
| ettm2_change | default_iba | 10449 | +0.45282 | +2.77 | [-0.22283, +1.12717] | 0.169 | – |
| ettm2_change | raw_linear | 10449 | -0.25907 | -1.59 | [-1.45966, +1.03763] | 0.683 | – |
| ettm2_rise | L1_frozen | 10449 | +0.12743 | +54.94 | [+0.10650, +0.14866] | 0.000 | – |
| ettm2_rise | L2_refit | 10449 | +0.07366 | +31.76 | [+0.05393, +0.09468] | 0.000 | – |
| ettm2_rise | L3_tuned | 10449 | -0.01248 | -5.38 | [-0.02186, -0.00251] | 0.014 | – |
| ettm2_rise | default_iba | 10449 | +0.01304 | +5.62 | [+0.00505, +0.02133] | 0.001 | – |
| ettm2_rise | raw_linear | 10449 | -0.01431 | -6.17 | [-0.02300, -0.00531] | 0.002 | – |

## Formulas of `L0_recipe` (final split)

**etth2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | -0.516 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.231 |
| low_voltage_load | LUFL__diff1 NOT high AND LULL__diff1 NOT high | +0.033 |
| oil_temperature | OT__z24 NOT high | +1.160 |
| calendar | hour_sin__lag1 high | +3.871 |

**etth2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | +0.215 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.429 |
| low_voltage_load | LUFL__diff1 NOT high | +0.008 |
| oil_temperature | OT__z24 NOT high | -0.234 |
| calendar | hour_sin__lag1 high | +4.640 |

**ettm2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff4 high AND HUFL__z96 NOT high | -0.405 |
| middle_voltage_load | MUFL__diff4 high AND MUFL__z96 NOT high | -0.228 |
| low_voltage_load | LUFL__diff4 NOT high AND LULL__diff4 NOT high | +0.002 |
| oil_temperature | OT__z96 NOT high | +1.081 |
| calendar | hour_sin__lag4 high | +3.867 |

**ettm2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff4 high AND HUFL__z96 NOT high | +0.160 |
| middle_voltage_load | MUFL__diff4 high AND MUFL__z96 NOT high | -0.349 |
| low_voltage_load | LUFL__z96 NOT high AND LULL__z96 NOT high | +0.015 |
| oil_temperature | OT__z96 NOT high | -0.307 |
| calendar | hour_sin__lag4 high | +4.760 |

## Formulas of `L2_refit` (final split)

**etth2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | +0.187 |
| middle_voltage_load | MULL__z24 high AND MUFL__diff1 NOT high | -0.265 |
| low_voltage_load | LULL__z24 high | +0.151 |
| oil_temperature | OT__z24 NOT high | +1.008 |
| calendar | hour_sin__lag1 high | +3.544 |

**etth2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | -0.068 |
| middle_voltage_load | MUFL__diff1 NOT high | -0.024 |
| low_voltage_load | LULL__z24 high | +0.214 |
| oil_temperature | OT__z24 NOT high | +0.781 |
| calendar | hour_sin high AND hour_cos NOT high | +1.821 |

**ettm2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z96 high AND HUFL__diff4 NOT high | +0.081 |
| middle_voltage_load | MULL__z96 high AND MUFL__diff4 NOT high | -0.211 |
| low_voltage_load | LULL__z96 high | +0.175 |
| oil_temperature | OT__z96 NOT high | +0.961 |
| calendar | hour_sin__lag4 high | +3.558 |

**ettm2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z96 high AND HUFL__diff4 NOT high | -0.050 |
| middle_voltage_load | MULL__z96 high AND MUFL__diff4 NOT high | +0.015 |
| low_voltage_load | LULL__z96 high | +0.210 |
| oil_temperature | OT__z96 NOT high | +0.718 |
| calendar | hour_sin high AND hour_cos NOT high | +1.851 |
