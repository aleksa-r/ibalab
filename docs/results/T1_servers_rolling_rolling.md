# T1_servers_rolling (rolling)

Study 2: do the statements transfer? the statements of server machine-1-1 on the other 27 SMD machines (same 38 metrics). L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model. Each scored on three consecutive hold-out windows.

## smd_machine-1-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.3127 |  | 1 | 14.0 | 12 |
| L1_frozen | 0.2665 |  | 1 | 16.0 | 2 |
| L2_refit | 0.3285 |  | 1 | 16.0 | 2 |
| L3_tuned | 0.3281 |  | 1 | 14.3 | 4 |
| default_iba | 0.2213 |  | 1 | 1.0 | 4 |
| raw_linear | 0.6421 |  | 1 |  | 2 |

## smd_machine-1-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.5016 |  | 1 | 13.7 | 12 |
| L1_frozen | 0.0583 |  | 1 | 16.0 | 2 |
| L2_refit | 0.4337 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.4911 |  | 1 | 15.0 | 2 |
| default_iba | 0.1990 |  | 1 | 1.0 | 2 |
| raw_linear | 0.0502 |  | 1 |  | 1 |

## smd_machine-1-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7914 |  | 1 | 13.3 | 10 |
| L1_frozen | 0.0989 |  | 1 | 16.0 | 0 |
| L2_refit | 0.7438 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.8122 |  | 1 | 16.3 | 2 |
| default_iba | 0.2957 |  | 1 | 1.0 | 2 |
| raw_linear | 0.5177 |  | 1 |  | 1 |

## smd_machine-1-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.5897 |  | 1 | 12.3 | 10 |
| L1_frozen | 0.0068 |  | 1 | 16.0 | 0 |
| L2_refit | 0.5766 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.5912 |  | 1 | 12.0 | 8 |
| default_iba | 0.1255 |  | 1 | 1.0 | 2 |
| raw_linear | 0.4133 |  | 1 |  | 0 |

## smd_machine-1-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.9997 |  | 1 | 14.7 | 12 |
| L1_frozen | 0.7361 |  | 1 | 16.0 | 0 |
| L2_refit | 0.9995 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.9988 |  | 1 | 13.7 | 2 |
| default_iba | 0.9952 |  | 1 | 1.3 | 2 |
| raw_linear | 0.9999 |  | 1 |  | 1 |

## smd_machine-1-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 19.7 | 11 |
| L1_frozen | nan |  | 1 | 16.0 | 0 |
| L2_refit | nan |  | 1 | 16.0 | 0 |
| L3_tuned | nan |  | 1 | 20.7 | 2 |
| default_iba | nan |  | 1 | 2.0 | 2 |
| raw_linear | nan |  | 1 |  | 1 |

## smd_machine-1-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0897 |  | 1 | 15.7 | 11 |
| L1_frozen | 0.0025 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0032 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0858 |  | 1 | 17.0 | 2 |
| default_iba | 0.1250 |  | 1 | 1.0 | 2 |
| raw_linear | 0.4444 |  | 1 |  | 1 |

## smd_machine-2-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.2545 |  | 1 | 15.0 | 12 |
| L1_frozen | 0.1484 |  | 1 | 16.0 | 0 |
| L2_refit | 0.1589 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.1973 |  | 1 | 12.3 | 2 |
| default_iba | 0.1345 |  | 1 | 2.0 | 2 |
| raw_linear | 0.2594 |  | 1 |  | 1 |

## smd_machine-2-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.4872 |  | 1 | 15.0 | 10 |
| L1_frozen | 0.1327 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3519 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.3476 |  | 1 | 13.7 | 2 |
| default_iba | 0.4126 |  | 1 | 2.0 | 2 |
| raw_linear | 0.4621 |  | 1 |  | 1 |

## smd_machine-2-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0019 |  | 1 | 16.3 | 11 |
| L1_frozen | 0.8008 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0009 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0009 |  | 1 | 13.7 | 2 |
| default_iba | 0.0042 |  | 1 | 2.0 | 2 |
| raw_linear | 0.0008 |  | 1 |  | 0 |

## smd_machine-2-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.6411 |  | 1 | 15.0 | 10 |
| L1_frozen | 0.2466 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0867 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.6411 |  | 1 | 15.0 | 10 |
| default_iba | 0.1651 |  | 1 | 2.0 | 2 |
| raw_linear | 0.3561 |  | 1 |  | 0 |

## smd_machine-2-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.3021 |  | 1 | 21.0 | 10 |
| L1_frozen | 0.0567 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3691 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.3021 |  | 1 | 21.0 | 10 |
| default_iba | 0.1059 |  | 1 | 2.0 | 2 |
| raw_linear | 0.3035 |  | 1 |  | 0 |

## smd_machine-2-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7056 |  | 1 | 18.3 | 14 |
| L1_frozen | 0.4015 |  | 1 | 16.0 | 0 |
| L2_refit | 0.9106 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.8575 |  | 1 | 19.7 | 2 |
| default_iba | 0.2245 |  | 1 | 2.0 | 2 |
| raw_linear | 0.6433 |  | 1 |  | 1 |

## smd_machine-2-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0116 |  | 1 | 17.3 | 10 |
| L1_frozen | 0.0219 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0473 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0075 |  | 1 | 18.3 | 10 |
| default_iba | 0.0036 |  | 1 | 1.0 | 2 |
| raw_linear | 0.1189 |  | 1 |  | 0 |

## smd_machine-2-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 13.7 | 8 |
| L1_frozen | nan |  | 1 | 16.0 | 0 |
| L2_refit | nan |  | 1 | 16.0 | 0 |
| L3_tuned | nan |  | 1 | 13.7 | 8 |
| default_iba | nan |  | 1 | 1.0 | 2 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-2-9 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.5740 |  | 1 | 18.3 | 11 |
| L1_frozen | 0.0348 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0565 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0096 |  | 1 | 17.7 | 3 |
| default_iba | 0.0035 |  | 1 | 1.3 | 2 |
| raw_linear | 0.2080 |  | 1 |  | 1 |

## smd_machine-3-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.6983 |  | 1 | 15.0 | 14 |
| L1_frozen | 0.0663 |  | 1 | 16.0 | 0 |
| L2_refit | 0.7021 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0422 |  | 1 | 15.3 | 2 |
| default_iba | 0.0290 |  | 1 | 1.0 | 2 |
| raw_linear | 0.8993 |  | 1 |  | 1 |

## smd_machine-3-10 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1665 |  | 1 | 12.3 | 10 |
| L1_frozen | 0.3374 |  | 1 | 15.0 | 0 |
| L2_refit | 0.9758 |  | 1 | 15.0 | 0 |
| L3_tuned | 0.0945 |  | 1 | 12.0 | 1 |
| default_iba | 0.7657 |  | 1 | 1.7 | 2 |
| raw_linear | 0.9877 |  | 1 |  | 0 |

## smd_machine-3-11 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.4231 |  | 1 | 15.0 | 8 |
| L1_frozen | 0.0355 |  | 1 | 15.0 | 0 |
| L2_refit | 0.4570 |  | 1 | 15.0 | 0 |
| L3_tuned | 0.4093 |  | 1 | 15.3 | 8 |
| default_iba | 0.4770 |  | 1 | 1.0 | 2 |
| raw_linear | 0.5644 |  | 1 |  | 0 |

## smd_machine-3-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0190 |  | 1 | 15.3 | 13 |
| L1_frozen | 0.1111 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3948 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0661 |  | 1 | 14.3 | 10 |
| default_iba | 0.0076 |  | 1 | 2.0 | 2 |
| raw_linear | 0.0015 |  | 1 |  | 1 |

## smd_machine-3-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0946 |  | 1 | 17.3 | 14 |
| L1_frozen | 0.0332 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3015 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0960 |  | 1 | 17.0 | 2 |
| default_iba | 0.0128 |  | 1 | 2.0 | 2 |
| raw_linear | 0.2670 |  | 1 |  | 1 |

## smd_machine-3-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 18.0 | 11 |
| L1_frozen | nan |  | 1 | 16.0 | 0 |
| L2_refit | nan |  | 1 | 16.0 | 0 |
| L3_tuned | nan |  | 1 | 18.0 | 2 |
| default_iba | nan |  | 1 | 1.0 | 2 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-3-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 17.3 | 11 |
| L1_frozen | nan |  | 1 | 15.0 | 0 |
| L2_refit | nan |  | 1 | 15.0 | 0 |
| L3_tuned | nan |  | 1 | 17.3 | 11 |
| default_iba | nan |  | 1 | 1.0 | 2 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-3-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7881 |  | 1 | 17.0 | 14 |
| L1_frozen | 0.2183 |  | 1 | 16.0 | 0 |
| L2_refit | 0.7595 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.7538 |  | 1 | 16.7 | 2 |
| default_iba | 0.0862 |  | 1 | 1.0 | 3 |
| raw_linear | 0.6754 |  | 1 |  | 1 |

## smd_machine-3-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0013 |  | 1 | 15.7 | 13 |
| L1_frozen | 0.0416 |  | 1 | 16.0 | 0 |
| L2_refit | 0.4301 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0013 |  | 1 | 15.7 | 15 |
| default_iba | 0.0564 |  | 1 | 1.0 | 2 |
| raw_linear | 0.0825 |  | 1 |  | 0 |

## smd_machine-3-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0023 |  | 1 | 13.0 | 11 |
| L1_frozen | 0.1393 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0026 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0023 |  | 1 | 13.0 | 15 |
| default_iba | 0.0038 |  | 1 | 1.3 | 2 |
| raw_linear | 0.0026 |  | 1 |  | 1 |

## smd_machine-3-9 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7463 |  | 1 | 18.7 | 14 |
| L1_frozen | 0.0373 |  | 1 | 16.0 | 0 |
| L2_refit | 0.9618 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0206 |  | 1 | 18.3 | 12 |
| default_iba | 0.0235 |  | 1 | 1.0 | 2 |
| raw_linear | 0.7856 |  | 1 |  | 1 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| smd_machine-1-2 | L1_frozen | 3555 | +2.40513 | +1623.98 | [+2.04772, +2.73801] | 0.000 | 0.404 |
| smd_machine-1-2 | L2_refit | 3555 | +0.01103 | +7.45 | [-0.00937, +0.03719] | 0.340 | 0.472 |
| smd_machine-1-2 | L3_tuned | 3555 | -0.01977 | -13.35 | [-0.06537, +0.01403] | 0.317 | 0.775 |
| smd_machine-1-2 | default_iba | 3555 | +0.00090 | +0.61 | [-0.04632, +0.05138] | 0.970 | 0.416 |
| smd_machine-1-2 | raw_linear | 3555 | -0.01443 | -9.74 | [-0.11492, +0.06597] | 0.754 | 0.302 |
| smd_machine-1-3 | L1_frozen | 3556 | +22.67902 | +15421.48 | [+21.75255, +23.52868] | 0.000 | – |
| smd_machine-1-3 | L2_refit | 3556 | +0.01903 | +12.94 | [-0.01067, +0.04874] | 0.213 | – |
| smd_machine-1-3 | L3_tuned | 3556 | +0.00537 | +3.65 | [-0.02503, +0.05096] | 0.793 | – |
| smd_machine-1-3 | default_iba | 3556 | -0.03658 | -24.87 | [-0.10268, +0.01837] | 0.240 | – |
| smd_machine-1-3 | raw_linear | 3556 | +0.37461 | +254.73 | [+0.03732, +0.89071] | 0.082 | – |
| smd_machine-1-4 | L1_frozen | 3557 | +12.01853 | +15732.92 | [+10.71522, +13.32727] | 0.000 | – |
| smd_machine-1-4 | L2_refit | 3557 | +0.03672 | +48.07 | [-0.01075, +0.10714] | 0.239 | – |
| smd_machine-1-4 | L3_tuned | 3557 | -0.00440 | -5.76 | [-0.02500, +0.01477] | 0.664 | – |
| smd_machine-1-4 | default_iba | 3557 | +0.01175 | +15.38 | [-0.04330, +0.06865] | 0.678 | – |
| smd_machine-1-4 | raw_linear | 3557 | +0.24518 | +320.96 | [+0.01445, +0.67371] | 0.162 | – |
| smd_machine-1-5 | L1_frozen | 3556 | +5.83247 | +33716.31 | [+5.02985, +6.73617] | 0.000 | – |
| smd_machine-1-5 | L2_refit | 3556 | +0.01599 | +92.44 | [-0.00851, +0.05691] | 0.362 | – |
| smd_machine-1-5 | L3_tuned | 3556 | -0.00009 | -0.50 | [-0.00026, +0.00009] | 0.336 | – |
| smd_machine-1-5 | default_iba | 3556 | +0.01698 | +98.15 | [-0.01049, +0.06069] | 0.353 | – |
| smd_machine-1-5 | raw_linear | 3556 | +0.08720 | +504.10 | [+0.00317, +0.22427] | 0.123 | – |
| smd_machine-1-6 | L1_frozen | 3554 | +13.45202 | +57870.29 | [+11.40372, +15.42765] | 0.000 | – |
| smd_machine-1-6 | L2_refit | 3554 | +0.00701 | +30.16 | [-0.00220, +0.01687] | 0.162 | – |
| smd_machine-1-6 | L3_tuned | 3554 | +0.00885 | +38.08 | [-0.00047, +0.02167] | 0.141 | – |
| smd_machine-1-6 | default_iba | 3554 | +0.29333 | +1261.90 | [+0.23237, +0.35639] | 0.000 | – |
| smd_machine-1-6 | raw_linear | 3554 | -0.00936 | -40.27 | [-0.01727, -0.00249] | 0.013 | – |
| smd_machine-1-7 | L1_frozen | 3555 | -0.04461 | -54.34 | [-0.08309, -0.01119] | 0.016 | – |
| smd_machine-1-7 | L2_refit | 3555 | -0.07604 | -92.62 | [-0.10821, -0.04824] | 0.000 | – |
| smd_machine-1-7 | L3_tuned | 3555 | +0.01246 | +15.17 | [-0.00138, +0.03142] | 0.157 | – |
| smd_machine-1-7 | default_iba | 3555 | +0.03707 | +45.15 | [-0.00750, +0.08937] | 0.126 | – |
| smd_machine-1-7 | raw_linear | 3555 | -0.07352 | -89.54 | [-0.10204, -0.04910] | 0.000 | – |
| smd_machine-1-8 | L1_frozen | 3555 | +0.38738 | +5418.59 | [+0.25351, +0.54917] | 0.000 | – |
| smd_machine-1-8 | L2_refit | 3555 | -0.00050 | -7.00 | [-0.00498, +0.00617] | 0.855 | – |
| smd_machine-1-8 | L3_tuned | 3555 | -0.00032 | -4.42 | [-0.00184, +0.00194] | 0.748 | – |
| smd_machine-1-8 | default_iba | 3555 | +0.00578 | +80.88 | [+0.00370, +0.00704] | 0.000 | – |
| smd_machine-1-8 | raw_linear | 3555 | -0.00388 | -54.32 | [-0.00677, -0.00217] | 0.001 | – |
| smd_machine-2-1 | L1_frozen | 3555 | +4.10153 | +989.84 | [+3.62459, +4.65551] | 0.000 | – |
| smd_machine-2-1 | L2_refit | 3555 | +0.06115 | +14.76 | [+0.02027, +0.10421] | 0.005 | – |
| smd_machine-2-1 | L3_tuned | 3555 | +0.04606 | +11.12 | [-0.00584, +0.10021] | 0.104 | – |
| smd_machine-2-1 | default_iba | 3555 | +0.02269 | +5.48 | [-0.01137, +0.05913] | 0.214 | – |
| smd_machine-2-1 | raw_linear | 3555 | +0.26906 | +64.93 | [+0.08743, +0.51296] | 0.017 | – |
| smd_machine-2-2 | L1_frozen | 3555 | +1.04316 | +306.10 | [+0.64546, +1.50013] | 0.000 | 0.637 |
| smd_machine-2-2 | L2_refit | 3555 | +0.05191 | +15.23 | [+0.02483, +0.08768] | 0.002 | 0.797 |
| smd_machine-2-2 | L3_tuned | 3555 | -0.03564 | -10.46 | [-0.18575, +0.05467] | 0.553 | 0.465 |
| smd_machine-2-2 | default_iba | 3555 | -0.07540 | -22.13 | [-0.23501, +0.01367] | 0.236 | 0.531 |
| smd_machine-2-2 | raw_linear | 3555 | +0.12739 | +37.38 | [+0.03166, +0.28542] | 0.042 | 0.542 |
| smd_machine-2-3 | L1_frozen | 3554 | +7.93446 | +66027.29 | [+7.76098, +8.08662] | 0.000 | – |
| smd_machine-2-3 | L2_refit | 3554 | +0.02890 | +240.51 | [+0.00299, +0.07842] | 0.218 | – |
| smd_machine-2-3 | L3_tuned | 3554 | +0.00194 | +16.16 | [-0.00086, +0.00525] | 0.229 | – |
| smd_machine-2-3 | default_iba | 3554 | +0.00584 | +48.56 | [+0.00074, +0.00893] | 0.013 | – |
| smd_machine-2-3 | raw_linear | 3554 | +0.02475 | +205.97 | [+0.00166, +0.05924] | 0.126 | – |
| smd_machine-2-4 | L1_frozen | 3554 | +0.00087 | +0.40 | [-0.18149, +0.24101] | 0.994 | – |
| smd_machine-2-4 | L2_refit | 3554 | -0.06120 | -28.51 | [-0.11275, -0.01726] | 0.012 | – |
| smd_machine-2-4 | L3_tuned | 3554 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-2-4 | default_iba | 3554 | -0.14406 | -67.12 | [-0.22066, -0.08173] | 0.000 | – |
| smd_machine-2-4 | raw_linear | 3554 | +0.04665 | +21.73 | [-0.02405, +0.13290] | 0.257 | – |
| smd_machine-2-5 | L1_frozen | 3554 | +0.72218 | +1356.79 | [+0.32108, +1.23019] | 0.003 | 0.011 |
| smd_machine-2-5 | L2_refit | 3554 | -0.00146 | -2.74 | [-0.01830, +0.01975] | 0.880 | 0.661 |
| smd_machine-2-5 | L3_tuned | 3554 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | 1.000 |
| smd_machine-2-5 | default_iba | 3554 | +0.02795 | +52.51 | [+0.00629, +0.05067] | 0.014 | 0.029 |
| smd_machine-2-5 | raw_linear | 3554 | +0.01340 | +25.18 | [-0.01432, +0.05903] | 0.514 | 0.973 |
| smd_machine-2-6 | L1_frozen | 4312 | +0.64464 | +1139.00 | [+0.41622, +0.93548] | 0.000 | – |
| smd_machine-2-6 | L2_refit | 4312 | -0.03561 | -62.92 | [-0.07508, -0.00575] | 0.043 | – |
| smd_machine-2-6 | L3_tuned | 4312 | -0.02477 | -43.77 | [-0.05995, +0.00085] | 0.106 | – |
| smd_machine-2-6 | default_iba | 4312 | +0.03209 | +56.69 | [+0.00324, +0.07004] | 0.072 | – |
| smd_machine-2-6 | raw_linear | 4312 | +0.08042 | +142.09 | [-0.03369, +0.28014] | 0.339 | – |
| smd_machine-2-7 | L1_frozen | 3555 | +1.84782 | +3741.20 | [+0.98156, +2.63745] | 0.000 | 0.551 |
| smd_machine-2-7 | L2_refit | 3555 | -0.01052 | -21.29 | [-0.03410, +0.00356] | 0.306 | 0.355 |
| smd_machine-2-7 | L3_tuned | 3555 | +0.00635 | +12.86 | [-0.00043, +0.01875] | 0.259 | 0.341 |
| smd_machine-2-7 | default_iba | 3555 | -0.01815 | -36.74 | [-0.07645, +0.01175] | 0.485 | 0.335 |
| smd_machine-2-7 | raw_linear | 3555 | +0.13179 | +266.84 | [-0.05112, +0.45167] | 0.331 | 0.299 |
| smd_machine-2-8 | L1_frozen | 3556 | -0.00027 | -99.86 | [-0.00033, -0.00022] | 0.000 | – |
| smd_machine-2-8 | L2_refit | 3556 | -0.00022 | -79.35 | [-0.00027, -0.00017] | 0.000 | – |
| smd_machine-2-8 | L3_tuned | 3556 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-2-8 | default_iba | 3556 | +0.00119 | +435.00 | [+0.00114, +0.00124] | 0.000 | – |
| smd_machine-2-8 | raw_linear | 3556 | -0.00026 | -95.97 | [-0.00032, -0.00021] | 0.000 | – |
| smd_machine-2-9 | L1_frozen | 4309 | +6.72152 | +7084.65 | [+6.29141, +7.12911] | 0.000 | 0.013 |
| smd_machine-2-9 | L2_refit | 4309 | +0.03718 | +39.19 | [-0.02098, +0.11300] | 0.307 | 0.018 |
| smd_machine-2-9 | L3_tuned | 4309 | -0.02784 | -29.35 | [-0.05995, +0.00873] | 0.108 | 0.039 |
| smd_machine-2-9 | default_iba | 4309 | -0.02164 | -22.81 | [-0.04983, +0.01092] | 0.149 | 0.022 |
| smd_machine-2-9 | raw_linear | 4309 | -0.03597 | -37.91 | [-0.06366, -0.00645] | 0.016 | 0.135 |
| smd_machine-3-1 | L1_frozen | 4305 | +6.79690 | +5306.25 | [+5.46997, +8.23901] | 0.000 | – |
| smd_machine-3-1 | L2_refit | 4305 | -0.03160 | -24.67 | [-0.06722, -0.00527] | 0.046 | – |
| smd_machine-3-1 | L3_tuned | 4305 | +0.23233 | +181.38 | [+0.05472, +0.45792] | 0.026 | – |
| smd_machine-3-1 | default_iba | 4305 | +0.04058 | +31.68 | [+0.00523, +0.09051] | 0.073 | – |
| smd_machine-3-1 | raw_linear | 4305 | -0.02165 | -16.90 | [-0.14147, +0.10058] | 0.733 | – |
| smd_machine-3-10 | L1_frozen | 3554 | -1.81756 | -58.93 | [-2.56641, -1.15764] | 0.000 | – |
| smd_machine-3-10 | L2_refit | 3554 | -2.83277 | -91.85 | [-3.95960, -1.81560] | 0.000 | – |
| smd_machine-3-10 | L3_tuned | 3554 | -1.43161 | -46.42 | [-2.00335, -0.92531] | 0.000 | – |
| smd_machine-3-10 | default_iba | 3554 | -1.96012 | -63.55 | [-2.73839, -1.26725] | 0.000 | – |
| smd_machine-3-10 | raw_linear | 3554 | -2.97816 | -96.56 | [-4.17389, -1.92344] | 0.000 | – |
| smd_machine-3-11 | L1_frozen | 4305 | +24.58052 | +9777.64 | [+23.69925, +25.27096] | 0.000 | – |
| smd_machine-3-11 | L2_refit | 4305 | -0.12851 | -51.12 | [-0.37095, +0.01867] | 0.211 | – |
| smd_machine-3-11 | L3_tuned | 4305 | -0.00659 | -2.62 | [-0.01993, +0.00249] | 0.245 | – |
| smd_machine-3-11 | default_iba | 4305 | -0.12452 | -49.53 | [-0.36732, +0.01770] | 0.221 | – |
| smd_machine-3-11 | raw_linear | 4305 | -0.03623 | -14.41 | [-0.18345, +0.06434] | 0.588 | – |
| smd_machine-3-2 | L1_frozen | 3556 | +0.75970 | +3707.39 | [+0.28691, +1.36298] | 0.006 | – |
| smd_machine-3-2 | L2_refit | 3556 | -0.01012 | -49.39 | [-0.02511, +0.00014] | 0.139 | – |
| smd_machine-3-2 | L3_tuned | 3556 | -0.00098 | -4.78 | [-0.00728, +0.00357] | 0.735 | – |
| smd_machine-3-2 | default_iba | 3556 | +0.01010 | +49.28 | [-0.00263, +0.01953] | 0.088 | – |
| smd_machine-3-2 | raw_linear | 3556 | +0.05558 | +271.23 | [+0.00249, +0.14142] | 0.141 | – |
| smd_machine-3-3 | L1_frozen | 3556 | +4.53411 | +3591.34 | [+3.79841, +5.31791] | 0.000 | 0.559 |
| smd_machine-3-3 | L2_refit | 3556 | -0.05630 | -44.60 | [-0.17741, +0.01649] | 0.290 | 0.609 |
| smd_machine-3-3 | L3_tuned | 3556 | +0.00299 | +2.37 | [-0.00686, +0.01504] | 0.592 | 0.476 |
| smd_machine-3-3 | default_iba | 3556 | -0.02108 | -16.70 | [-0.14890, +0.05554] | 0.692 | 0.090 |
| smd_machine-3-3 | raw_linear | 3556 | +0.04845 | +38.38 | [-0.00271, +0.12234] | 0.151 | 0.106 |
| smd_machine-3-4 | L1_frozen | 3554 | +1.50913 | +12730.86 | [+0.94094, +2.13133] | 0.000 | – |
| smd_machine-3-4 | L2_refit | 3554 | +0.00087 | +7.32 | [-0.00405, +0.00563] | 0.711 | – |
| smd_machine-3-4 | L3_tuned | 3554 | +0.00420 | +35.43 | [+0.00108, +0.00949] | 0.075 | – |
| smd_machine-3-4 | default_iba | 3554 | +0.01971 | +166.30 | [+0.00867, +0.02750] | 0.000 | – |
| smd_machine-3-4 | raw_linear | 3554 | +0.00276 | +23.25 | [-0.00400, +0.01553] | 0.615 | – |
| smd_machine-3-5 | L1_frozen | 3554 | +22.39086 | +74808.17 | [+22.12481, +22.64008] | 0.000 | – |
| smd_machine-3-5 | L2_refit | 3554 | -0.00177 | -5.91 | [-0.00943, +0.00814] | 0.704 | – |
| smd_machine-3-5 | L3_tuned | 3554 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-3-5 | default_iba | 3554 | -0.01239 | -41.40 | [-0.02904, +0.00222] | 0.143 | – |
| smd_machine-3-5 | raw_linear | 3554 | -0.02975 | -99.41 | [-0.04641, -0.01511] | 0.000 | – |
| smd_machine-3-6 | L1_frozen | 4309 | +3.79893 | +1206.07 | [+3.18366, +4.47095] | 0.000 | 0.907 |
| smd_machine-3-6 | L2_refit | 4309 | -0.22460 | -71.31 | [-0.31951, -0.13437] | 0.000 | 0.151 |
| smd_machine-3-6 | L3_tuned | 4309 | -0.25368 | -80.54 | [-0.36393, -0.14973] | 0.000 | 0.645 |
| smd_machine-3-6 | default_iba | 4309 | -0.17250 | -54.76 | [-0.31634, -0.00868] | 0.030 | 0.939 |
| smd_machine-3-6 | raw_linear | 4309 | -0.06790 | -21.56 | [-0.28860, +0.25068] | 0.638 | 0.821 |
| smd_machine-3-7 | L1_frozen | 4306 | +0.02389 | +113.60 | [-0.01201, +0.09482] | 0.473 | – |
| smd_machine-3-7 | L2_refit | 4306 | -0.00559 | -26.58 | [-0.01196, +0.00564] | 0.242 | – |
| smd_machine-3-7 | L3_tuned | 4306 | +0.00508 | +24.17 | [+0.00183, +0.00844] | 0.003 | – |
| smd_machine-3-7 | default_iba | 4306 | -0.00078 | -3.71 | [-0.00957, +0.00810] | 0.859 | – |
| smd_machine-3-7 | raw_linear | 4306 | -0.00388 | -18.43 | [-0.01194, +0.01114] | 0.578 | – |
| smd_machine-3-8 | L1_frozen | 4306 | +7.37096 | +2954.03 | [+6.42696, +8.26800] | 0.000 | – |
| smd_machine-3-8 | L2_refit | 4306 | -0.04141 | -16.60 | [-0.07666, -0.01031] | 0.010 | – |
| smd_machine-3-8 | L3_tuned | 4306 | -0.07188 | -28.81 | [-0.15657, -0.02015] | 0.048 | – |
| smd_machine-3-8 | default_iba | 4306 | -0.13470 | -53.98 | [-0.24639, -0.06269] | 0.006 | – |
| smd_machine-3-8 | raw_linear | 4306 | +0.04099 | +16.43 | [-0.03201, +0.14641] | 0.368 | – |
| smd_machine-3-9 | L1_frozen | 4307 | +18.56097 | +32989.90 | [+16.88659, +19.99757] | 0.000 | – |
| smd_machine-3-9 | L2_refit | 4307 | -0.04194 | -74.54 | [-0.09204, -0.00303] | 0.073 | – |
| smd_machine-3-9 | L3_tuned | 4307 | +0.17367 | +308.68 | [+0.03623, +0.35792] | 0.040 | – |
| smd_machine-3-9 | default_iba | 4307 | +0.07408 | +131.67 | [+0.01705, +0.14855] | 0.032 | – |
| smd_machine-3-9 | raw_linear | 4307 | +0.15517 | +275.79 | [-0.01501, +0.40047] | 0.170 | – |

## Formulas of `L0_recipe` (final split)

**smd_machine-1-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m19 high AND m21 NOT high AND m30 NOT high | +0.093 |
| around_m02 | m03__lag1 high AND m04 NOT high AND m04__lag1 NOT high | +0.595 |
| around_m10 | m12 high | +0.562 |
| around_m06 | m06 high | +0.465 |
| around_m17 | m17 high | +0.091 |
| around_m08 | m08 high | -0.033 |
| around_m23 | m23 high | +0.205 |
| around_m32 | m32 high AND m33 high | -0.013 |
| around_m34 | m34 high | +0.114 |
| around_m16 | m16 high | +0.045 |
| around_m22 | m22 NOT high | +0.263 |

**smd_machine-1-3**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m21__std24 high | +0.350 |
| around_m08 | m12__std24 high | +0.783 |
| around_m00 | m02 high | +0.443 |
| around_m25 | m05 high AND m05__std24 high | +0.121 |
| around_m10 | m09 NOT high | +0.060 |
| around_m04 | m29__std24 high | +0.424 |
| around_m32 | m32__std24 high AND m33__std24 high | +0.306 |
| around_m01 | m01 high | +0.225 |
| around_m06 | m06 NOT high | +0.258 |
| around_m22 | m22 high | -0.499 |
| around_m24 | m24__std24 high | +0.200 |

**smd_machine-1-4**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m21 high | +0.183 |
| around_m08 | m12__std24 high | -1.348 |
| around_m00 | m02 high | +0.513 |
| around_m23 | m05__std24 high AND m23 high | +0.046 |
| around_m06 | m06 NOT high | +0.327 |
| around_m09 | m09 NOT high | -0.003 |
| around_m32 | m32 high AND m32__std24 high | +0.830 |
| around_m01 | m01 high | +0.132 |
| around_m04 | m04 high | +0.743 |
| around_m15 | m15__std24 high | +2.125 |
| around_m18 | m18 high | -0.181 |
| around_m24 | m24__std24 high | +0.524 |

**smd_machine-1-5**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m20 high | +0.155 |
| around_m14 | m13 high AND m15 high | +0.078 |
| around_m23 | m02 high | +0.310 |
| around_m05 | m06__lag1 high AND m31 high | +1.351 |
| around_m09 | m10 high | +0.177 |
| around_m34 | m34 high | -1.730 |
| around_m00 | m00 high | +1.286 |
| around_m03 | m03 high | +0.069 |
| around_m22 | m22__std24 high | +1.051 |
| around_m32 | m32 NOT high | +0.066 |

**smd_machine-1-6**

| group | formula | coefficient |
|---|---|---|
| around_m12 | m15__std24 high | +1.329 |
| around_m30 | m31__std24 high AND m34__std24 high AND m29 NOT high | +1.610 |
| around_m00 | m02 high | +1.756 |
| around_m05 | m23__lag1 high AND m23 NOT high | -1.255 |
| around_m33 | m25__std24 high | +0.274 |
| around_m19 | m20 high AND m19 NOT high | -0.277 |
| around_m09 | m10__std24 high | +0.299 |
| around_m32 | m32 high | +0.185 |
| around_m36 | m36 high | +0.060 |

**smd_machine-1-7**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m18__std24 high AND m24__std24 NOT high | -0.111 |
| around_m14 | m11 high AND m12__std24 high | +2.564 |
| around_m09 | m10 high | +0.095 |
| around_m34 | m35__std24 high AND m34 NOT high | +0.186 |
| around_m02 | m03 high | +0.107 |
| around_m04 | m29 high AND m04 NOT high | +0.539 |
| around_m06 | m23 high | -1.064 |
| around_m17 | m17__std24 high AND m28__std24 high | +0.146 |
| around_m32 | m32 high | +2.321 |
| around_m00 | m00__std24 high | -0.760 |
| around_m01 | m01 high | +0.120 |
| around_m13 | m13__std24 high | +0.836 |
| around_m15 | m15__std24 high | -0.098 |
| around_m16 | m16 high | +0.062 |
| around_m25 | m25 high | +0.697 |

**smd_machine-1-8**

| group | formula | coefficient |
|---|---|---|
| around_m31 | m24__z24 NOT high | +0.311 |
| around_m27 | m18__lag1 high AND m18 NOT high AND m27__lag1 NOT high | +0.488 |
| around_m02 | m00__std24 high AND m03__std24 high | +0.490 |
| around_m05 | m05__std24 high AND m13__std24 high | +0.373 |
| around_m08 | m08__std24 high | +0.037 |
| around_m15 | m12__std24 high | +0.522 |
| around_m09 | m33 high AND m33__z24 NOT high | +0.276 |
| around_m23 | m23__lag1 high AND m23 NOT high | -1.496 |
| around_m22 | m22 NOT high | -1.180 |
| around_m32 | m32__std24 NOT high | +0.221 |

**smd_machine-2-1**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m19 high AND m27 NOT high AND m34 NOT high | +0.328 |
| around_m08 | m05 high AND m08 high | +0.056 |
| around_m02 | m03 high | -0.021 |
| around_m20 | m18 high AND m18__std24 high | +0.189 |
| around_m29 | m06 high AND m32 high | +0.055 |
| around_m16 | m17 high | +0.347 |
| around_m09 | m09 high | -0.141 |
| around_m11 | m12 high | +0.184 |
| around_m23 | m25 high | +0.353 |
| around_m31 | m31 high | +0.088 |

**smd_machine-2-2**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m35 high AND m24 NOT high | +0.990 |
| around_m14 | m15 high AND m13__z24 NOT high AND m15__z24 NOT high | +0.316 |
| around_m02 | m03 high | +0.475 |
| around_m25 | m25 high AND m06 NOT high | -2.445 |
| around_m09 | m09 high | +0.102 |
| around_m17 | m33 high AND m33__diff1 NOT high | -0.056 |
| around_m00 | m00 high | +0.053 |
| around_m05 | m05 high | +7.424 |
| around_m22 | m22 high | -0.128 |
| around_m31 | m31 high | +1.673 |
| around_m32 | m32__z24 NOT high | -0.015 |

**smd_machine-2-3**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m31 high AND m19__z24 NOT high | +0.654 |
| around_m34 | m03 high AND m35 NOT high | +0.023 |
| around_m14 | m12 high | +0.211 |
| around_m22 | m00__std24 high | +0.406 |
| around_m01 | m01__std24 high AND m05__std24 high | +0.069 |
| around_m10 | m15__std24 high AND m10__std24 NOT high | +0.084 |
| around_m28 | m28 high AND m28__z24 NOT high | +0.040 |
| around_m06 | m06__std24 high | +0.231 |
| around_m23 | m23 high AND m23__diff1 high | +1.136 |
| around_m09 | m09 high | +1.915 |

**smd_machine-2-4**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m29 NOT high | -1.232 |
| around_m02 | m00__std24 high | +0.755 |
| around_m08 | m08__lag1 high AND m09 high | +5.398 |
| around_m35 | m34 high AND m31 NOT high | -0.444 |
| around_m25 | m23 NOT high AND m23__std24 NOT high | +0.994 |
| around_m06 | m06 high AND m33__std24 NOT high | +0.860 |
| around_m10 | m10 high AND m15__std24 high | +0.509 |
| around_m13 | m13 high AND m13__z24 NOT high | +1.067 |
| around_m32 | m32 NOT high | -0.043 |

**smd_machine-2-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m18 high AND m18__std24 NOT high AND m21 NOT high | +0.569 |
| around_m34 | m22 high AND m24 NOT high | -1.248 |
| around_m14 | m14 high AND m14__z24 NOT high | +0.554 |
| around_m12 | m12__std24 high | +0.556 |
| around_m02 | m02 high AND m03__z24 high | +0.794 |
| around_m05 | m29__z24 high | +0.051 |
| around_m10 | m15 high AND m10 NOT high | +0.543 |
| around_m23 | m23 high | +0.940 |
| around_m28 | m28 high AND m28__z24 NOT high | +0.063 |
| around_m00 | m00__std24 high | +0.723 |
| around_m01 | m01__std24 high | -0.115 |
| around_m06 | m06 high | +0.318 |
| around_m31 | m31__std24 high | +2.865 |
| around_m32 | m32__diff1 high | -0.033 |

**smd_machine-2-6**

| group | formula | coefficient |
|---|---|---|
| around_m24 | m35 high AND m19 NOT high AND m19__std24 NOT high | -1.649 |
| around_m08 | m13 high AND m13__z24 NOT high | +0.438 |
| around_m10 | m10__std24 high AND m10 NOT high | +0.498 |
| around_m00 | m09 high | +0.075 |
| around_m02 | m03__diff1 high | +0.200 |
| around_m20 | m20 high AND m27 NOT high | -0.820 |
| around_m23 | m23__diff1 NOT high AND m25 NOT high | -0.111 |
| around_m32 | m32__std24 high | +0.114 |
| around_m01 | m01__diff1 high | -0.152 |
| around_m05 | m05 NOT high | -0.418 |
| around_m18 | m18 NOT high | -0.741 |
| around_m22 | m22 NOT high | -1.144 |
| around_m29 | m29__z24 high | +0.096 |

**smd_machine-2-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m21__std24 high | -1.724 |
| around_m08 | m11 high | +0.215 |
| around_m34 | m24__lag1 high | +0.142 |
| around_m13 | m29 high AND m29__lag1 NOT high | +0.751 |
| around_m02 | m03 high | +1.023 |
| around_m05 | m05 high AND m33 high | +0.311 |
| around_m10 | m15__std24 high | +1.566 |
| around_m23 | m23__std24 high AND m23 NOT high | -0.170 |
| around_m00 | m00 high | +1.355 |
| around_m01 | m01 high | +1.061 |
| around_m06 | m06 high | +0.182 |
| around_m28 | m28 high | +0.096 |
| around_m31 | m31__lag1 high | -0.886 |
| around_m32 | m32 high | +0.075 |

**smd_machine-2-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m00 high AND m18 NOT high | +0.111 |
| around_m08 | m13__std24 high | +1.325 |
| around_m32 | m16 high | +0.089 |
| around_m06 | m29__std24 high | +0.608 |
| around_m02 | m03 high | +1.104 |
| around_m05 | m24 high | +1.560 |
| around_m09 | m10 high | -0.018 |
| around_m17 | m28__std24 high | +0.081 |
| around_m23 | m23 high | -0.194 |
| around_m01 | m01 high | -0.650 |
| around_m19 | m19__std24 high | +1.154 |
| around_m22 | m22 high | +0.432 |

**smd_machine-2-9**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m18__std24 NOT high | -0.049 |
| around_m12 | m08 high AND m08__z24 NOT high | +1.288 |
| around_m05 | m06 high AND m05 NOT high | +0.530 |
| around_m09 | m09 high | +5.071 |
| around_m10 | m15 high | +0.028 |
| around_m22 | m22 high AND m31 high | -0.070 |
| around_m23 | m25__std24 high AND m25 NOT high | +0.415 |
| around_m24 | m24 high AND m32 high | -0.062 |
| around_m29 | m33 NOT high | +0.057 |
| around_m34 | m35 high AND m34 NOT high | -0.733 |
| around_m00 | m00 high | +1.096 |
| around_m01 | m01__std24 high | +0.052 |
| around_m13 | m13__std24 high | +0.184 |

**smd_machine-3-1**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m18 NOT high | -0.162 |
| around_m34 | m24 high | +0.165 |
| around_m08 | m12__std24 NOT high AND m13 NOT high | -0.113 |
| around_m09 | m05 high AND m05__std24 NOT high | +1.081 |
| around_m02 | m03 NOT high | +0.640 |
| around_m29 | m33 high AND m33__lag1 high | -0.039 |
| around_m01 | m01 NOT high | -1.071 |
| around_m22 | m22 high | -0.533 |
| around_m25 | m25 NOT high | +1.663 |
| around_m26 | m26__std24 high | +0.555 |
| around_m32 | m32 high | +0.845 |

**smd_machine-3-10**

| group | formula | coefficient |
|---|---|---|
| around_m10 | m18__std24 high AND m22 high | +0.895 |
| around_m20 | m21__std24 high AND m30 high | +3.414 |
| around_m02 | m02__std24 high | -0.233 |
| around_m25 | m08__std24 high AND m25__std24 high | +0.208 |
| around_m35 | m29__z24 high | -0.011 |
| around_m06 | m06__z24 high AND m05__z24 NOT high | -0.225 |
| around_m11 | m14 NOT high | -0.223 |
| around_m13 | m13__std24 high | +0.590 |

**smd_machine-3-11**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m35__std24 high AND m19 NOT high | -1.897 |
| around_m05 | m06__std24 high | +2.144 |
| around_m15 | m15 NOT high | +1.101 |
| around_m25 | m31__std24 high | -0.241 |
| around_m02 | m03__std24 high | +3.894 |
| around_m09 | m10 high | +1.033 |
| around_m22 | m22 NOT high | -0.026 |
| around_m29 | m29__std24 high | -0.483 |
| around_m00 | m00__std24 high | +2.632 |
| around_m01 | m01__std24 high | -3.092 |
| around_m08 | m08 NOT high | +0.360 |
| around_m14 | m14 high | +0.133 |
| around_m36 | m36 NOT high | +0.027 |

**smd_machine-3-2**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m20 high AND m20__lag1 high | +0.501 |
| around_m02 | m02 NOT high AND m03__std24 NOT high | +1.458 |
| around_m25 | m06 high AND m33 high AND m23 NOT high | +0.753 |
| around_m08 | m08 high | +0.053 |
| around_m24 | m31 high AND m24 NOT high | +0.022 |
| around_m09 | m09 high AND m10__z24 NOT high | -0.010 |
| around_m16 | m16__std24 high | +0.335 |
| around_m34 | m35__std24 NOT high | +0.224 |
| around_m22 | m22 high | -0.252 |

**smd_machine-3-3**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m30__std24 high AND m30 NOT high | +1.034 |
| around_m36 | m36__std24 high AND m35 NOT high | -0.305 |
| around_m08 | m14__std24 high | +0.827 |
| around_m02 | m03__std24 high AND m03 NOT high | +0.842 |
| around_m05 | m05__std24 high AND m17 high | +0.303 |
| around_m09 | m10 high AND m09 NOT high | +0.328 |
| around_m16 | m16 high | +0.063 |
| around_m32 | m32 NOT high | +0.110 |
| around_m06 | m06__std24 high | +0.159 |
| around_m11 | m11__std24 high | -0.179 |
| around_m23 | m23 NOT high | -0.036 |
| around_m25 | m25 NOT high | +0.174 |
| around_m29 | m29__std24 NOT high | +0.093 |

**smd_machine-3-4**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m27__std24 high AND m20__std24 NOT high AND m24 NOT high | -0.981 |
| around_m03 | m06 NOT high | +0.018 |
| around_m12 | m11__std24 high AND m14__std24 NOT high | -0.007 |
| around_m35 | m35__std24 high AND m34__std24 NOT high | +0.041 |
| around_m32 | m33 high | +0.144 |
| around_m09 | m09__std24 high AND m13__std24 NOT high | +0.229 |
| around_m10 | m15 NOT high | -0.088 |
| around_m23 | m23 high AND m23__z24 NOT high | +0.194 |
| around_m00 | m00 high | +0.272 |
| around_m01 | m01__std24 high | +0.658 |
| around_m05 | m05 NOT high | +9.310 |
| around_m22 | m22 high | -1.372 |

**smd_machine-3-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m27 high AND m27__z24 NOT high | +0.209 |
| around_m01 | m15 high AND m03 NOT high | +0.112 |
| around_m09 | m11__z24 high AND m11 NOT high | +0.550 |
| around_m30 | m30 high AND m30__z24 NOT high | +1.304 |
| around_m25 | m22__std24 high AND m23 high | +0.253 |
| around_m13 | m14 high AND m14__std24 high | -0.641 |
| around_m16 | m17 high | +0.241 |
| around_m24 | m24 high AND m24__z24 NOT high | +0.075 |
| around_m31 | m31 high AND m31__diff1 NOT high | +0.073 |
| around_m29 | m29 high | +0.404 |

**smd_machine-3-6**

| group | formula | coefficient |
|---|---|---|
| around_m24 | m31 high AND m24 NOT high AND m34__std24 NOT high | -0.976 |
| around_m08 | m12__std24 high | +0.297 |
| around_m02 | m03 high AND m03__lag1 NOT high | +0.618 |
| around_m10 | m10 NOT high | +0.053 |
| around_m20 | m27 high AND m20 NOT high | +0.404 |
| around_m23 | m25 NOT high | -0.432 |
| around_m28 | m28 high | +2.432 |
| around_m00 | m00 high | +1.567 |
| around_m01 | m01 NOT high | -0.063 |
| around_m05 | m05 NOT high | -3.207 |
| around_m06 | m06__lag1 NOT high | -0.587 |
| around_m09 | m09__std24 high | +0.245 |
| around_m18 | m18 NOT high | +0.898 |
| around_m22 | m22 NOT high | +1.181 |
| around_m29 | m29 NOT high | +0.090 |
| around_m33 | m33 NOT high | -0.090 |

**smd_machine-3-7**

| group | formula | coefficient |
|---|---|---|
| around_m25 | m05__std24 high AND m24 high | +0.173 |
| around_m27 | m18__std24 high AND m34 high | +0.163 |
| around_m14 | m11 high AND m11__z24 NOT high | +2.815 |
| around_m12 | m16 high AND m16__diff1 NOT high | -0.006 |
| around_m00 | m00 high AND m19__std24 high | +0.277 |
| around_m02 | m02__std24 high AND m03 high | -0.029 |
| around_m09 | m09 high | +1.886 |
| around_m29 | m29 high | +1.094 |
| around_m01 | m01__std24 high | +0.450 |
| around_m31 | m31__std24 high | +0.637 |

**smd_machine-3-8**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m00 high | -0.645 |
| around_m08 | m09 high | +0.140 |
| around_m31 | m31 high | +0.474 |
| around_m02 | m03 high | +0.878 |
| around_m05 | m06 high AND m06__std24 high | +0.245 |
| around_m10 | m15 high | +0.090 |
| around_m23 | m23 high | +7.276 |
| around_m28 | m28 high | +0.004 |
| around_m32 | m32 high | -0.170 |
| around_m34 | m34 high | +0.493 |
| around_m01 | m01 high | +0.054 |

**smd_machine-3-9**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m00__std24 high AND m18 NOT high AND m27 NOT high | +0.345 |
| around_m08 | m10__std24 high AND m12__std24 NOT high AND m13 NOT high | +0.102 |
| around_m23 | m23__z24 high AND m23 NOT high | +0.178 |
| around_m02 | m02__std24 high AND m03 NOT high | +0.248 |
| around_m05 | m05 high AND m15__std24 high | +0.570 |
| around_m06 | m24 high AND m06 NOT high | +1.349 |
| around_m26 | m26__std24 high | +0.013 |
| around_m01 | m01__lag1 NOT high | -1.540 |
| around_m22 | m22 high | +0.072 |
| around_m31 | m31__std24 high | -0.032 |
| around_m32 | m32__std24 high | +0.073 |
| around_m33 | m33__std24 high | +0.319 |

## Formulas of `L2_refit` (final split)

**smd_machine-1-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.126 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.166 |
| around_m28 | m06 high | +0.118 |
| around_m02 | m02 high | +1.058 |
| around_m09 | m09__std24 high AND m29 high | +1.386 |
| around_m10 | m10 high | +0.355 |
| around_m23 | m25 high | +0.174 |
| around_m24 | m31 high | +0.024 |
| around_m32 | m33 high AND m32 NOT high | +0.044 |
| around_m00 | m00 high | -0.530 |
| around_m01 | m01 high | -0.111 |
| around_m05 | m05 high | +0.518 |
| around_m22 | m22 NOT high | +0.428 |

**smd_machine-1-3**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.058 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.753 |
| around_m28 | m06 high | -0.440 |
| around_m02 | m02 high | -0.074 |
| around_m09 | m09__std24 high AND m29 high | +0.031 |
| around_m10 | m10 high | -0.051 |
| around_m23 | m25 high | +0.052 |
| around_m24 | m31 high | -1.401 |
| around_m32 | m33 high AND m32 NOT high | +0.510 |
| around_m00 | m00 high | +2.854 |
| around_m01 | m01 high | -0.387 |
| around_m05 | m05 high | +0.273 |
| around_m22 | m22 NOT high | -1.621 |

**smd_machine-1-4**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.832 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.878 |
| around_m28 | m06 high | -0.647 |
| around_m02 | m02 high | +0.068 |
| around_m09 | m09__std24 high AND m29 high | +0.178 |
| around_m10 | m10 high | -0.015 |
| around_m23 | m25 high | +0.167 |
| around_m24 | m31 high | -0.696 |
| around_m32 | m33 high AND m32 NOT high | +0.300 |
| around_m00 | m00 high | +1.762 |
| around_m01 | m01 high | -0.159 |
| around_m05 | m05 high | +0.780 |
| around_m22 | m22 NOT high | -1.651 |

**smd_machine-1-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.607 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.234 |
| around_m28 | m06 high | +0.392 |
| around_m02 | m02 high | +0.553 |
| around_m09 | m09__std24 high AND m29 high | -0.064 |
| around_m10 | m10 high | +0.024 |
| around_m23 | m25 high | +0.128 |
| around_m24 | m31 high | +0.430 |
| around_m32 | m33 high AND m32 NOT high | -0.220 |
| around_m00 | m00 high | +1.586 |
| around_m01 | m01 high | -0.624 |
| around_m05 | m05 high | +0.159 |
| around_m22 | m22 NOT high | -0.497 |

**smd_machine-1-6**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.565 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.071 |
| around_m28 | m06 high | -0.517 |
| around_m02 | m02 high | +2.210 |
| around_m09 | m09__std24 high AND m29 high | +0.231 |
| around_m10 | m10 high | +0.130 |
| around_m23 | m25 high | -0.714 |
| around_m24 | m31 high | -0.568 |
| around_m32 | m33 high AND m32 NOT high | -0.004 |
| around_m00 | m00 high | +3.247 |
| around_m01 | m01 high | -0.541 |
| around_m05 | m05 high | -1.171 |
| around_m22 | m22 NOT high | -0.644 |

**smd_machine-1-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.091 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.760 |
| around_m28 | m06 high | -1.200 |
| around_m02 | m02 high | +0.241 |
| around_m09 | m09__std24 high AND m29 high | -0.077 |
| around_m10 | m10 high | -0.084 |
| around_m23 | m25 high | +0.819 |
| around_m24 | m31 high | +1.408 |
| around_m32 | m33 high AND m32 NOT high | +2.233 |
| around_m00 | m00 high | +2.191 |
| around_m01 | m01 high | -0.049 |
| around_m05 | m05 high | +1.083 |
| around_m22 | m22 NOT high | +0.934 |

**smd_machine-1-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.098 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.352 |
| around_m28 | m06 high | -2.317 |
| around_m02 | m02 high | +1.646 |
| around_m09 | m09__std24 high AND m29 high | -0.050 |
| around_m10 | m10 high | +0.097 |
| around_m23 | m25 high | -1.068 |
| around_m24 | m31 high | +0.043 |
| around_m32 | m33 high AND m32 NOT high | +0.339 |
| around_m00 | m00 high | +0.462 |
| around_m01 | m01 high | -1.159 |
| around_m05 | m05 high | +1.215 |
| around_m22 | m22 NOT high | -1.368 |

**smd_machine-2-1**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.026 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.112 |
| around_m28 | m06 high | +0.719 |
| around_m02 | m02 high | +0.497 |
| around_m09 | m09__std24 high AND m29 high | +0.290 |
| around_m10 | m10 high | +0.046 |
| around_m23 | m25 high | +0.432 |
| around_m24 | m31 high | +0.665 |
| around_m32 | m33 high AND m32 NOT high | +0.034 |
| around_m00 | m00 high | -0.088 |
| around_m01 | m01 high | -0.069 |
| around_m05 | m05 high | -0.290 |
| around_m22 | m22 NOT high | -0.168 |

**smd_machine-2-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.644 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.180 |
| around_m28 | m06 high | -0.252 |
| around_m02 | m02 high | +0.569 |
| around_m09 | m09__std24 high AND m29 high | +0.096 |
| around_m10 | m10 high | +0.079 |
| around_m23 | m25 high | -2.446 |
| around_m24 | m31 high | +1.975 |
| around_m32 | m33 high AND m32 NOT high | -0.089 |
| around_m00 | m00 high | -0.028 |
| around_m01 | m01 high | +1.508 |
| around_m05 | m05 high | +7.407 |
| around_m22 | m22 NOT high | +0.074 |

**smd_machine-2-3**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.836 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.309 |
| around_m28 | m06 high | +0.342 |
| around_m02 | m02 high | +4.147 |
| around_m09 | m09__std24 high AND m29 high | -0.244 |
| around_m10 | m10 high | -0.117 |
| around_m23 | m25 high | +0.142 |
| around_m24 | m31 high | +0.984 |
| around_m32 | m33 high AND m32 NOT high | +0.345 |
| around_m00 | m00 high | -0.496 |
| around_m01 | m01 high | +0.805 |
| around_m05 | m05 high | -0.711 |
| around_m22 | m22 NOT high | -0.529 |

**smd_machine-2-4**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.998 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.350 |
| around_m28 | m06 high | +0.278 |
| around_m02 | m02 high | -1.960 |
| around_m09 | m09__std24 high AND m29 high | +0.629 |
| around_m10 | m10 high | +0.030 |
| around_m23 | m25 high | -0.427 |
| around_m24 | m31 high | -2.822 |
| around_m32 | m33 high AND m32 NOT high | -0.680 |
| around_m00 | m00 high | +1.350 |
| around_m01 | m01 high | -0.676 |
| around_m05 | m05 high | -0.120 |
| around_m22 | m22 NOT high | -6.003 |

**smd_machine-2-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.678 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.338 |
| around_m28 | m06 high | +1.587 |
| around_m02 | m02 high | +6.715 |
| around_m09 | m09__std24 high AND m29 high | +0.214 |
| around_m10 | m10 high | +0.842 |
| around_m23 | m25 high | +0.710 |
| around_m24 | m31 high | +4.446 |
| around_m32 | m33 high AND m32 NOT high | +0.131 |
| around_m00 | m00 high | +0.786 |
| around_m01 | m01 high | -1.895 |
| around_m05 | m05 high | -0.084 |
| around_m22 | m22 NOT high | +2.242 |

**smd_machine-2-6**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.161 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.200 |
| around_m28 | m06 high | +0.478 |
| around_m02 | m02 high | -0.016 |
| around_m09 | m09__std24 high AND m29 high | +0.142 |
| around_m10 | m10 high | -0.915 |
| around_m23 | m25 high | +0.372 |
| around_m24 | m31 high | +1.829 |
| around_m32 | m33 high AND m32 NOT high | +0.133 |
| around_m00 | m00 high | +0.529 |
| around_m01 | m01 high | -0.034 |
| around_m05 | m05 high | +0.144 |
| around_m22 | m22 NOT high | +1.895 |

**smd_machine-2-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.976 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.400 |
| around_m28 | m06 high | +0.590 |
| around_m02 | m02 high | +3.154 |
| around_m09 | m09__std24 high AND m29 high | +0.046 |
| around_m10 | m10 high | +1.438 |
| around_m23 | m25 high | -1.101 |
| around_m24 | m31 high | -0.819 |
| around_m32 | m33 high AND m32 NOT high | +0.194 |
| around_m00 | m00 high | +0.339 |
| around_m01 | m01 high | +0.030 |
| around_m05 | m05 high | +0.135 |
| around_m22 | m22 NOT high | +0.092 |

**smd_machine-2-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.462 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.446 |
| around_m28 | m06 high | +0.650 |
| around_m02 | m02 high | +0.941 |
| around_m09 | m09__std24 high AND m29 high | +0.097 |
| around_m10 | m10 high | +0.051 |
| around_m23 | m25 high | -0.175 |
| around_m24 | m31 high | +1.956 |
| around_m32 | m33 high AND m32 NOT high | +0.117 |
| around_m00 | m00 high | +0.830 |
| around_m01 | m01 high | -0.018 |
| around_m05 | m05 high | -1.028 |
| around_m22 | m22 NOT high | -1.261 |

**smd_machine-2-9**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.626 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.471 |
| around_m28 | m06 high | +0.310 |
| around_m02 | m02 high | -0.323 |
| around_m09 | m09__std24 high AND m29 high | +1.331 |
| around_m10 | m10 high | +0.040 |
| around_m23 | m25 high | -0.637 |
| around_m24 | m31 high | +0.203 |
| around_m32 | m33 high AND m32 NOT high | -0.059 |
| around_m00 | m00 high | +2.151 |
| around_m01 | m01 high | -0.552 |
| around_m05 | m05 high | -0.158 |
| around_m22 | m22 NOT high | +0.398 |

**smd_machine-3-1**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.003 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.083 |
| around_m28 | m06 high | -0.779 |
| around_m02 | m02 high | -0.302 |
| around_m09 | m09__std24 high AND m29 high | +0.124 |
| around_m10 | m10 high | -0.082 |
| around_m23 | m25 high | -1.506 |
| around_m24 | m31 high | +0.414 |
| around_m32 | m33 high AND m32 NOT high | +0.704 |
| around_m00 | m00 high | +1.931 |
| around_m01 | m01 high | +0.192 |
| around_m05 | m05 high | +0.635 |
| around_m22 | m22 NOT high | +0.307 |

**smd_machine-3-10**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.653 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.587 |
| around_m28 | m06 high | -0.349 |
| around_m02 | m02 high | +4.408 |
| around_m09 | m09__std24 high AND m29 high | +0.276 |
| around_m10 | m10 high | +2.937 |
| around_m23 | m25 high | +1.661 |
| around_m32 | m33 high AND m32 NOT high | +0.397 |
| around_m00 | m00 high | -1.693 |
| around_m01 | m01 high | -2.181 |
| around_m05 | m05 high | +0.271 |
| around_m22 | m22 NOT high | +0.228 |

**smd_machine-3-11**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -3.534 |
| around_m08 | m08__std24 high | -0.327 |
| around_m28 | m06 high | -7.339 |
| around_m02 | m02 high | -0.797 |
| around_m09 | m09__std24 high AND m29 high | +0.113 |
| around_m10 | m10 high | +0.366 |
| around_m23 | m25 high | +0.956 |
| around_m24 | m31 high | -0.441 |
| around_m32 | m33 high AND m32 NOT high | +0.110 |
| around_m00 | m00 high | +2.911 |
| around_m01 | m01 high | +1.138 |
| around_m05 | m05 high | -0.363 |
| around_m22 | m22 NOT high | +0.422 |

**smd_machine-3-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.032 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.449 |
| around_m28 | m06 high | +2.057 |
| around_m02 | m02 high | -0.792 |
| around_m09 | m09__std24 high AND m29 high | +0.163 |
| around_m10 | m10 high | +0.402 |
| around_m23 | m25 high | -3.205 |
| around_m24 | m31 high | +0.025 |
| around_m32 | m33 high AND m32 NOT high | +0.295 |
| around_m00 | m00 high | -0.764 |
| around_m01 | m01 high | +0.246 |
| around_m05 | m05 high | +0.078 |
| around_m22 | m22 NOT high | -0.004 |

**smd_machine-3-3**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -6.164 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.357 |
| around_m28 | m06 high | +0.739 |
| around_m02 | m02 high | +1.171 |
| around_m09 | m09__std24 high AND m29 high | +0.017 |
| around_m10 | m10 high | +0.331 |
| around_m23 | m25 high | -0.522 |
| around_m24 | m31 high | +0.951 |
| around_m32 | m33 high AND m32 NOT high | +0.452 |
| around_m00 | m00 high | +1.323 |
| around_m01 | m01 high | -0.457 |
| around_m05 | m05 high | -0.482 |
| around_m22 | m22 NOT high | -2.808 |

**smd_machine-3-4**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.877 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.826 |
| around_m28 | m06 high | -0.203 |
| around_m02 | m02 high | +2.191 |
| around_m09 | m09__std24 high AND m29 high | +0.682 |
| around_m10 | m10 high | +0.136 |
| around_m23 | m25 high | +0.146 |
| around_m24 | m31 high | +0.585 |
| around_m32 | m33 high AND m32 NOT high | +0.128 |
| around_m00 | m00 high | +0.191 |
| around_m01 | m01 high | -0.534 |
| around_m05 | m05 high | -9.391 |
| around_m22 | m22 NOT high | +0.408 |

**smd_machine-3-5**

| group | formula | coefficient |
|---|---|---|
| around_m08 | m08__std24 high AND m12__std24 high | +0.658 |
| around_m28 | m06 high | -0.216 |
| around_m02 | m02 high | -1.471 |
| around_m09 | m09__std24 high AND m29 high | +0.066 |
| around_m10 | m10 high | +0.574 |
| around_m23 | m25 high | +0.158 |
| around_m24 | m31 high | +0.159 |
| around_m32 | m33 high AND m32 NOT high | -0.016 |
| around_m00 | m00 high | +1.034 |
| around_m01 | m01 high | -1.070 |
| around_m05 | m05 high | -0.126 |
| around_m22 | m22 NOT high | -0.260 |

**smd_machine-3-6**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.674 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.040 |
| around_m28 | m06 high | +0.295 |
| around_m02 | m02 high | +1.306 |
| around_m09 | m09__std24 high AND m29 high | +0.225 |
| around_m10 | m10 high | -0.048 |
| around_m23 | m25 high | +0.302 |
| around_m24 | m31 high | -1.205 |
| around_m32 | m33 high AND m32 NOT high | +0.266 |
| around_m00 | m00 high | +1.502 |
| around_m01 | m01 high | -0.091 |
| around_m05 | m05 high | +0.680 |
| around_m22 | m22 NOT high | +1.160 |

**smd_machine-3-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.391 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.084 |
| around_m28 | m06 high | +2.865 |
| around_m02 | m02 high | +3.440 |
| around_m09 | m09__std24 high AND m29 high | +2.755 |
| around_m10 | m10 high | +0.139 |
| around_m23 | m25 high | +1.754 |
| around_m24 | m31 high | +0.060 |
| around_m32 | m33 high AND m32 NOT high | -0.185 |
| around_m00 | m00 high | -2.525 |
| around_m01 | m01 high | +0.083 |
| around_m05 | m05 high | -3.012 |
| around_m22 | m22 NOT high | +0.153 |

**smd_machine-3-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +1.010 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.585 |
| around_m28 | m06 high | +0.216 |
| around_m02 | m02 high | +0.916 |
| around_m09 | m09__std24 high AND m29 high | -0.028 |
| around_m10 | m10 high | +0.083 |
| around_m23 | m25 high | +10.414 |
| around_m24 | m31 high | +0.487 |
| around_m32 | m33 high AND m32 NOT high | -0.017 |
| around_m00 | m00 high | -0.600 |
| around_m01 | m01 high | -0.223 |
| around_m05 | m05 high | -0.011 |
| around_m22 | m22 NOT high | -3.777 |

**smd_machine-3-9**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.058 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.227 |
| around_m28 | m06 high | -0.808 |
| around_m02 | m02 high | +0.784 |
| around_m09 | m09__std24 high AND m29 high | +0.433 |
| around_m10 | m10 high | +0.043 |
| around_m23 | m25 high | -1.292 |
| around_m24 | m31 high | +1.011 |
| around_m32 | m33 high AND m32 NOT high | +0.652 |
| around_m00 | m00 high | -0.581 |
| around_m01 | m01 high | +1.351 |
| around_m05 | m05 high | +1.488 |
| around_m22 | m22 NOT high | +0.203 |
