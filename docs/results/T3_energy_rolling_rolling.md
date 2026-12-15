# T3_energy_rolling (rolling)

Study 2: do the statements transfer? the statements of ETTh1 on ETTh2 and of ETTm1 on ETTm2 (same variables, both tasks). L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model. Each scored on three consecutive hold-out windows.

## etth2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 4.0156 |  | 1 | 8.0 | 6 |
| L1_frozen | 5.5993 |  | 1 | 7.0 | 2 |
| L2_refit | 4.0684 |  | 1 | 7.0 | 2 |
| L3_tuned | 3.9366 |  | 1 | 9.0 | 6 |
| default_iba | 4.0817 |  | 1 | 6.0 | 3 |
| raw_linear | 3.9720 |  | 1 |  | 2 |

## etth2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.2288 |  | 1 | 7.0 | 5 |
| L1_frozen | 0.3582 |  | 1 | 7.0 | 2 |
| L2_refit | 0.3013 |  | 1 | 7.0 | 0 |
| L3_tuned | 0.2288 |  | 1 | 7.0 | 3 |
| default_iba | 0.2406 |  | 1 | 8.0 | 0 |
| raw_linear | 0.2143 |  | 1 |  | 0 |

## ettm2_change — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 4.0324 |  | 1 | 8.0 | 12 |
| L1_frozen | 5.5906 |  | 1 | 7.0 | 0 |
| L2_refit | 4.0764 |  | 1 | 7.0 | 0 |
| L3_tuned | 3.8959 |  | 1 | 9.0 | 12 |
| default_iba | 4.0823 |  | 1 | 6.3 | 2 |
| raw_linear | 3.9686 |  | 1 |  | 0 |

## ettm2_rise — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.2262 |  | 1 | 8.0 | 9 |
| L1_frozen | 0.3557 |  | 1 | 8.0 | 0 |
| L2_refit | 0.3022 |  | 1 | 8.0 | 0 |
| L3_tuned | 0.2181 |  | 1 | 8.0 | 1 |
| default_iba | 0.2437 |  | 1 | 8.0 | 2 |
| raw_linear | 0.2161 |  | 1 |  | 0 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| etth2_change | L1_frozen | 2613 | +15.22719 | +94.43 | [+11.84972, +18.44824] | 0.000 | 0.011 |
| etth2_change | L2_refit | 2613 | +0.42644 | +2.64 | [+0.01883, +0.82488] | 0.039 | 0.556 |
| etth2_change | L3_tuned | 2613 | -0.62848 | -3.90 | [-0.79575, -0.46005] | 0.000 | 0.024 |
| etth2_change | default_iba | 2613 | +0.53507 | +3.32 | [-0.16237, +1.19728] | 0.122 | 0.283 |
| etth2_change | raw_linear | 2613 | -0.34854 | -2.16 | [-1.72075, +1.03144] | 0.627 | 0.813 |
| etth2_rise | L1_frozen | 2613 | +0.12936 | +56.53 | [+0.10913, +0.14747] | 0.000 | 0.003 |
| etth2_rise | L2_refit | 2613 | +0.07247 | +31.67 | [+0.05284, +0.09199] | 0.000 | 0.007 |
| etth2_rise | L3_tuned | 2613 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| etth2_rise | default_iba | 2613 | +0.01175 | +5.14 | [+0.00432, +0.01918] | 0.001 | 0.038 |
| etth2_rise | raw_linear | 2613 | -0.01452 | -6.34 | [-0.02275, -0.00575] | 0.001 | 0.103 |
| ettm2_change | L1_frozen | 10449 | +14.99494 | +92.22 | [+12.59742, +17.34033] | 0.000 | 0.009 |
| ettm2_change | L2_refit | 10449 | +0.35719 | +2.20 | [+0.02934, +0.68728] | 0.036 | 0.613 |
| ettm2_change | L3_tuned | 10449 | -1.08213 | -6.66 | [-1.36909, -0.80949] | 0.000 | 0.021 |
| ettm2_change | default_iba | 10449 | +0.40477 | +2.49 | [-0.27560, +1.08369] | 0.222 | 0.358 |
| ettm2_change | raw_linear | 10449 | -0.51006 | -3.14 | [-1.66001, +0.72928] | 0.407 | 0.765 |
| ettm2_rise | L1_frozen | 10449 | +0.12958 | +57.30 | [+0.10882, +0.15159] | 0.000 | 0.003 |
| ettm2_rise | L2_refit | 10449 | +0.07606 | +33.63 | [+0.05708, +0.09684] | 0.000 | 0.004 |
| ettm2_rise | L3_tuned | 10449 | -0.00807 | -3.57 | [-0.01708, +0.00101] | 0.081 | 0.608 |
| ettm2_rise | default_iba | 10449 | +0.01759 | +7.78 | [+0.00940, +0.02566] | 0.000 | 0.220 |
| ettm2_rise | raw_linear | 10449 | -0.01003 | -4.43 | [-0.01838, -0.00118] | 0.030 | 0.038 |

## Formulas of `L0_recipe` (final split)

**etth2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | -0.543 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.244 |
| low_voltage_load | LUFL__diff1 NOT high AND LULL__diff1 NOT high | +0.061 |
| oil_temperature | OT__z24 NOT high | +1.158 |
| calendar | hour_sin__lag1 high | +3.999 |

**etth2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff1 high AND HUFL__z24 NOT high | +0.267 |
| middle_voltage_load | MUFL__diff1 high AND MUFL__z24 NOT high | -0.463 |
| low_voltage_load | LUFL__diff1 NOT high | +0.032 |
| oil_temperature | OT__z24 NOT high | -0.270 |
| calendar | hour_sin__lag1 high | +4.723 |

**ettm2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff4 high AND HUFL__z96 NOT high | -0.454 |
| middle_voltage_load | MUFL__diff4 high AND MUFL__z96 NOT high | -0.229 |
| low_voltage_load | LUFL__diff4 NOT high AND LULL__diff4 NOT high | +0.028 |
| oil_temperature | OT__z96 NOT high | +1.080 |
| calendar | hour_sin__lag4 high | +4.000 |

**ettm2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HUFL__diff4 high AND HUFL__z96 NOT high | +0.198 |
| middle_voltage_load | MUFL__diff4 high AND MUFL__z96 NOT high | -0.392 |
| low_voltage_load | LUFL__diff4 NOT high AND LULL__diff4 NOT high | +0.033 |
| oil_temperature | OT__z96 NOT high | -0.339 |
| calendar | hour_sin__lag4 high | +4.849 |

## Formulas of `L2_refit` (final split)

**etth2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | +0.178 |
| middle_voltage_load | MULL__z24 high AND MUFL__diff1 NOT high | -0.275 |
| low_voltage_load | LULL__z24 high | +0.142 |
| oil_temperature | OT__z24 NOT high | +1.011 |
| calendar | hour_sin__lag1 high | +3.646 |

**etth2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z24 high AND HUFL__diff1 NOT high | -0.057 |
| middle_voltage_load | MUFL__diff1 NOT high | -0.012 |
| low_voltage_load | LULL__z24 high | +0.227 |
| oil_temperature | OT__z24 NOT high | +0.759 |
| calendar | hour_sin high AND hour_cos NOT high | +1.839 |

**ettm2_change**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z96 high AND HUFL__diff4 NOT high | +0.097 |
| middle_voltage_load | MULL__z96 high AND MUFL__diff4 NOT high | -0.233 |
| low_voltage_load | LULL__z96 high | +0.154 |
| oil_temperature | OT__z96 NOT high | +0.967 |
| calendar | hour_sin__lag4 high | +3.663 |

**ettm2_rise**

| group | formula | coefficient |
|---|---|---|
| high_voltage_load | HULL__z96 high AND HUFL__diff4 NOT high | -0.022 |
| middle_voltage_load | MULL__z96 high AND MUFL__diff4 NOT high | +0.003 |
| low_voltage_load | LULL__z96 high | +0.216 |
| oil_temperature | OT__z96 NOT high | +0.697 |
| calendar | hour_sin high AND hour_cos NOT high | +1.868 |
