# T1_servers_confirmation (confirmation)

Study 2: do the statements transfer? the statements of server machine-1-1 on the other 27 SMD machines (same 38 metrics). L0: the fixed recipe on the target; L1: the source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's statements with the weights refitted; L3: the best of a small grid on the target's development splits; plus the default IBA model and the linear model.

## smd_machine-1-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.4143 |  | 1 | 15.0 | 5 |
| L1_frozen | 0.2529 |  | 1 | 16.0 | 2 |
| L2_refit | 0.3216 |  | 1 | 16.0 | 2 |
| L3_tuned | 0.3562 |  | 1 | 14.0 | 2 |
| default_iba | 0.1037 |  | 1 | 1.0 | 2 |
| raw_linear | 0.6247 |  | 1 |  | 2 |

## smd_machine-1-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1500 |  | 1 | 14.0 | 5 |
| L1_frozen | 0.0580 |  | 1 | 16.0 | 2 |
| L2_refit | 0.4500 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0186 |  | 1 | 15.0 | 1 |
| default_iba | 0.3229 |  | 1 | 1.0 | 1 |
| raw_linear | 0.0569 |  | 1 |  | 0 |

## smd_machine-1-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7380 |  | 1 | 13.0 | 4 |
| L1_frozen | 0.1008 |  | 1 | 16.0 | 0 |
| L2_refit | 0.7442 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.8079 |  | 1 | 16.0 | 1 |
| default_iba | 0.3223 |  | 1 | 1.0 | 1 |
| raw_linear | 0.4185 |  | 1 |  | 0 |

## smd_machine-1-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.5368 |  | 1 | 13.0 | 3 |
| L1_frozen | 0.0068 |  | 1 | 16.0 | 0 |
| L2_refit | 0.5951 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.5354 |  | 1 | 12.0 | 3 |
| default_iba | 0.1479 |  | 1 | 1.0 | 1 |
| raw_linear | 0.4390 |  | 1 |  | 0 |

## smd_machine-1-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.9993 |  | 1 | 16.0 | 4 |
| L1_frozen | 0.7291 |  | 1 | 16.0 | 0 |
| L2_refit | 0.9995 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.9994 |  | 1 | 16.0 | 1 |
| default_iba | 0.9940 |  | 1 | 2.0 | 1 |
| raw_linear | 0.9994 |  | 1 |  | 0 |

## smd_machine-1-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 20.0 | 4 |
| L1_frozen | nan |  | 1 | 16.0 | 0 |
| L2_refit | nan |  | 1 | 16.0 | 0 |
| L3_tuned | nan |  | 1 | 22.0 | 1 |
| default_iba | nan |  | 1 | 2.0 | 1 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-1-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0974 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.0025 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0034 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0946 |  | 1 | 17.0 | 1 |
| default_iba | 0.1250 |  | 1 | 1.0 | 1 |
| raw_linear | 0.4588 |  | 1 |  | 0 |

## smd_machine-2-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.1843 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.1484 |  | 1 | 16.0 | 0 |
| L2_refit | 0.1678 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0974 |  | 1 | 12.0 | 1 |
| default_iba | 0.1402 |  | 1 | 2.0 | 1 |
| raw_linear | 0.1558 |  | 1 |  | 0 |

## smd_machine-2-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.6005 |  | 1 | 15.0 | 3 |
| L1_frozen | 0.1414 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3591 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.2875 |  | 1 | 15.0 | 1 |
| default_iba | 0.4274 |  | 1 | 2.0 | 1 |
| raw_linear | 0.4401 |  | 1 |  | 0 |

## smd_machine-2-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0025 |  | 1 | 17.0 | 4 |
| L1_frozen | 0.8008 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0009 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0009 |  | 1 | 14.0 | 0 |
| default_iba | 0.0014 |  | 1 | 2.0 | 1 |
| raw_linear | 0.0008 |  | 1 |  | 0 |

## smd_machine-2-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.6099 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.2466 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0896 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.6099 |  | 1 | 15.0 | 4 |
| default_iba | 0.1998 |  | 1 | 2.0 | 1 |
| raw_linear | 0.3962 |  | 1 |  | 0 |

## smd_machine-2-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.4027 |  | 1 | 23.0 | 3 |
| L1_frozen | 0.0593 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3809 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.4027 |  | 1 | 23.0 | 3 |
| default_iba | 0.0973 |  | 1 | 2.0 | 1 |
| raw_linear | 0.3098 |  | 1 |  | 0 |

## smd_machine-2-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7436 |  | 1 | 18.0 | 4 |
| L1_frozen | 0.4014 |  | 1 | 16.0 | 0 |
| L2_refit | 0.9094 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.9220 |  | 1 | 19.0 | 1 |
| default_iba | 0.2582 |  | 1 | 2.0 | 1 |
| raw_linear | 0.6658 |  | 1 |  | 0 |

## smd_machine-2-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0388 |  | 1 | 17.0 | 4 |
| L1_frozen | 0.0219 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0498 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0079 |  | 1 | 16.0 | 3 |
| default_iba | 0.0034 |  | 1 | 1.0 | 1 |
| raw_linear | 0.1224 |  | 1 |  | 0 |

## smd_machine-2-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 14.0 | 3 |
| L1_frozen | nan |  | 1 | 16.0 | 0 |
| L2_refit | nan |  | 1 | 16.0 | 0 |
| L3_tuned | nan |  | 1 | 14.0 | 2 |
| default_iba | nan |  | 1 | 1.0 | 1 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-2-9 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.4351 |  | 1 | 18.0 | 3 |
| L1_frozen | 0.0344 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0689 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0082 |  | 1 | 17.0 | 1 |
| default_iba | 0.0027 |  | 1 | 2.0 | 1 |
| raw_linear | 0.2036 |  | 1 |  | 0 |

## smd_machine-3-1 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0159 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.0671 |  | 1 | 16.0 | 0 |
| L2_refit | 0.7792 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0163 |  | 1 | 15.0 | 1 |
| default_iba | 0.0290 |  | 1 | 1.0 | 1 |
| raw_linear | 0.9037 |  | 1 |  | 0 |

## smd_machine-3-10 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.9008 |  | 1 | 12.0 | 4 |
| L1_frozen | 0.4914 |  | 1 | 15.0 | 0 |
| L2_refit | 0.9791 |  | 1 | 15.0 | 0 |
| L3_tuned | 0.9467 |  | 1 | 12.0 | 0 |
| default_iba | 0.8516 |  | 1 | 2.0 | 1 |
| raw_linear | 0.9908 |  | 1 |  | 0 |

## smd_machine-3-11 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.3279 |  | 1 | 16.0 | 3 |
| L1_frozen | 0.0355 |  | 1 | 15.0 | 0 |
| L2_refit | 0.4603 |  | 1 | 15.0 | 0 |
| L3_tuned | 0.3279 |  | 1 | 16.0 | 2 |
| default_iba | 0.4770 |  | 1 | 1.0 | 1 |
| raw_linear | 0.5669 |  | 1 |  | 0 |

## smd_machine-3-2 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0170 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.1125 |  | 1 | 16.0 | 0 |
| L2_refit | 0.5122 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.1074 |  | 1 | 14.0 | 3 |
| default_iba | 0.0076 |  | 1 | 2.0 | 1 |
| raw_linear | 0.0015 |  | 1 |  | 0 |

## smd_machine-3-3 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0928 |  | 1 | 17.0 | 4 |
| L1_frozen | 0.0332 |  | 1 | 16.0 | 0 |
| L2_refit | 0.3213 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0938 |  | 1 | 17.0 | 1 |
| default_iba | 0.0127 |  | 1 | 2.0 | 1 |
| raw_linear | 0.3083 |  | 1 |  | 0 |

## smd_machine-3-4 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 18.0 | 3 |
| L1_frozen | nan |  | 1 | 16.0 | 0 |
| L2_refit | nan |  | 1 | 16.0 | 0 |
| L3_tuned | nan |  | 1 | 18.0 | 0 |
| default_iba | nan |  | 1 | 1.0 | 1 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-3-5 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | nan |  | 1 | 16.0 | 3 |
| L1_frozen | nan |  | 1 | 15.0 | 0 |
| L2_refit | nan |  | 1 | 15.0 | 0 |
| L3_tuned | nan |  | 1 | 16.0 | 3 |
| default_iba | nan |  | 1 | 1.0 | 1 |
| raw_linear | nan |  | 1 |  | 0 |

## smd_machine-3-6 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.7510 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.2183 |  | 1 | 16.0 | 0 |
| L2_refit | 0.7182 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.5836 |  | 1 | 15.0 | 1 |
| default_iba | 0.0887 |  | 1 | 1.0 | 1 |
| raw_linear | 0.6937 |  | 1 |  | 0 |

## smd_machine-3-7 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0015 |  | 1 | 15.0 | 4 |
| L1_frozen | 0.0413 |  | 1 | 16.0 | 0 |
| L2_refit | 0.4301 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0012 |  | 1 | 17.0 | 5 |
| default_iba | 0.0545 |  | 1 | 1.0 | 1 |
| raw_linear | 0.0835 |  | 1 |  | 0 |

## smd_machine-3-8 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.0023 |  | 1 | 13.0 | 3 |
| L1_frozen | 0.1427 |  | 1 | 16.0 | 0 |
| L2_refit | 0.0030 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0023 |  | 1 | 13.0 | 5 |
| default_iba | 0.0045 |  | 1 | 1.0 | 1 |
| raw_linear | 0.0025 |  | 1 |  | 0 |

## smd_machine-3-9 — anomaly, pr_auc (higher is better)

| variant | pr_auc | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| L0_recipe | 0.9326 |  | 1 | 17.0 | 5 |
| L1_frozen | 0.0363 |  | 1 | 16.0 | 0 |
| L2_refit | 0.9656 |  | 1 | 16.0 | 0 |
| L3_tuned | 0.0256 |  | 1 | 16.0 | 4 |
| default_iba | 0.0235 |  | 1 | 1.0 | 1 |
| raw_linear | 0.7838 |  | 1 |  | 0 |

## Paired comparison against `L0_recipe` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| smd_machine-1-2 | L1_frozen | 3555 | +2.12430 | +1630.52 | [+1.81086, +2.42460] | 0.000 | – |
| smd_machine-1-2 | L2_refit | 3555 | +0.02320 | +17.81 | [-0.01611, +0.08147] | 0.325 | – |
| smd_machine-1-2 | L3_tuned | 3555 | -0.01060 | -8.14 | [-0.04563, +0.01676] | 0.509 | – |
| smd_machine-1-2 | default_iba | 3555 | +0.03462 | +26.57 | [+0.00655, +0.07356] | 0.037 | – |
| smd_machine-1-2 | raw_linear | 3555 | -0.00246 | -1.89 | [-0.09663, +0.08661] | 0.957 | – |
| smd_machine-1-3 | L1_frozen | 3556 | +22.73963 | +15716.91 | [+21.80522, +23.59332] | 0.000 | – |
| smd_machine-1-3 | L2_refit | 3556 | +0.02842 | +19.64 | [-0.03493, +0.08872] | 0.356 | – |
| smd_machine-1-3 | L3_tuned | 3556 | +0.08464 | +58.50 | [-0.01015, +0.23169] | 0.178 | – |
| smd_machine-1-3 | default_iba | 3556 | -0.03556 | -24.58 | [-0.08832, +0.00574] | 0.163 | – |
| smd_machine-1-3 | raw_linear | 3556 | +0.34084 | +235.58 | [+0.03635, +0.78796] | 0.081 | – |
| smd_machine-1-4 | L1_frozen | 3557 | +12.08844 | +20813.89 | [+10.78425, +13.40920] | 0.000 | – |
| smd_machine-1-4 | L2_refit | 3557 | +0.05120 | +88.15 | [-0.00108, +0.13502] | 0.153 | – |
| smd_machine-1-4 | L3_tuned | 3557 | +0.00306 | +5.28 | [-0.00960, +0.01928] | 0.685 | – |
| smd_machine-1-4 | default_iba | 3557 | +0.02978 | +51.27 | [-0.00793, +0.07914] | 0.186 | – |
| smd_machine-1-4 | raw_linear | 3557 | +0.35020 | +602.97 | [+0.04700, +0.85025] | 0.095 | – |
| smd_machine-1-5 | L1_frozen | 3556 | +5.83389 | +36755.55 | [+5.02609, +6.74358] | 0.000 | – |
| smd_machine-1-5 | L2_refit | 3556 | +0.01743 | +109.84 | [-0.00606, +0.06079] | 0.323 | – |
| smd_machine-1-5 | L3_tuned | 3556 | +0.00002 | +0.15 | [-0.00031, +0.00052] | 0.916 | – |
| smd_machine-1-5 | default_iba | 3556 | +0.01902 | +119.81 | [-0.00397, +0.06199] | 0.282 | – |
| smd_machine-1-5 | raw_linear | 3556 | +0.10064 | +634.04 | [+0.00337, +0.24838] | 0.110 | – |
| smd_machine-1-6 | L1_frozen | 3554 | +13.55123 | +35131.78 | [+11.49553, +15.54209] | 0.000 | – |
| smd_machine-1-6 | L2_refit | 3554 | -0.00460 | -11.93 | [-0.02113, +0.00885] | 0.554 | – |
| smd_machine-1-6 | L3_tuned | 3554 | +0.01251 | +32.44 | [+0.00715, +0.01905] | 0.000 | – |
| smd_machine-1-6 | default_iba | 3554 | +0.31259 | +810.40 | [+0.24849, +0.37388] | 0.000 | – |
| smd_machine-1-6 | raw_linear | 3554 | -0.00689 | -17.85 | [-0.02559, +0.00957] | 0.436 | – |
| smd_machine-1-7 | L1_frozen | 3555 | -0.11506 | -75.42 | [-0.17566, -0.06013] | 0.000 | – |
| smd_machine-1-7 | L2_refit | 3555 | -0.14623 | -95.85 | [-0.20373, -0.09465] | 0.000 | – |
| smd_machine-1-7 | L3_tuned | 3555 | +0.01005 | +6.59 | [-0.00117, +0.02436] | 0.147 | – |
| smd_machine-1-7 | default_iba | 3555 | -0.03148 | -20.64 | [-0.09162, +0.03207] | 0.320 | – |
| smd_machine-1-7 | raw_linear | 3555 | -0.14342 | -94.01 | [-0.19649, -0.09554] | 0.000 | – |
| smd_machine-1-8 | L1_frozen | 3555 | +0.38683 | +5022.76 | [+0.25280, +0.54864] | 0.000 | – |
| smd_machine-1-8 | L2_refit | 3555 | -0.00105 | -13.58 | [-0.00401, +0.00480] | 0.659 | – |
| smd_machine-1-8 | L3_tuned | 3555 | -0.00285 | -37.02 | [-0.00452, -0.00071] | 0.002 | – |
| smd_machine-1-8 | default_iba | 3555 | +0.00587 | +76.20 | [+0.00416, +0.00700] | 0.000 | – |
| smd_machine-1-8 | raw_linear | 3555 | -0.00455 | -59.08 | [-0.00559, -0.00384] | 0.000 | – |
| smd_machine-2-1 | L1_frozen | 3555 | +4.06661 | +905.16 | [+3.58832, +4.62537] | 0.000 | – |
| smd_machine-2-1 | L2_refit | 3555 | +0.00386 | +0.86 | [-0.03624, +0.03402] | 0.834 | – |
| smd_machine-2-1 | L3_tuned | 3555 | +0.15603 | +34.73 | [+0.07618, +0.24550] | 0.001 | – |
| smd_machine-2-1 | default_iba | 3555 | -0.01776 | -3.95 | [-0.05665, +0.01597] | 0.352 | – |
| smd_machine-2-1 | raw_linear | 3555 | +0.44708 | +99.51 | [+0.16873, +0.80926] | 0.008 | – |
| smd_machine-2-2 | L1_frozen | 3555 | +1.09749 | +333.15 | [+0.70403, +1.55541] | 0.000 | – |
| smd_machine-2-2 | L2_refit | 3555 | +0.08626 | +26.18 | [+0.05204, +0.13295] | 0.000 | – |
| smd_machine-2-2 | L3_tuned | 3555 | -0.01020 | -3.10 | [-0.14581, +0.07263] | 0.852 | – |
| smd_machine-2-2 | default_iba | 3555 | -0.05644 | -17.13 | [-0.20675, +0.02945] | 0.348 | – |
| smd_machine-2-2 | raw_linear | 3555 | +0.13243 | +40.20 | [+0.08053, +0.19929] | 0.000 | – |
| smd_machine-2-3 | L1_frozen | 3554 | +7.94895 | +67626.55 | [+7.77534, +8.10480] | 0.000 | – |
| smd_machine-2-3 | L2_refit | 3554 | +0.03044 | +258.96 | [+0.00440, +0.08003] | 0.194 | – |
| smd_machine-2-3 | L3_tuned | 3554 | +0.00237 | +20.17 | [-0.00071, +0.00604] | 0.192 | – |
| smd_machine-2-3 | default_iba | 3554 | +0.00659 | +56.10 | [+0.00146, +0.00970] | 0.005 | – |
| smd_machine-2-3 | raw_linear | 3554 | +0.02874 | +244.54 | [+0.00273, +0.06554] | 0.096 | – |
| smd_machine-2-4 | L1_frozen | 3554 | -0.11523 | -34.84 | [-0.32572, +0.13837] | 0.316 | – |
| smd_machine-2-4 | L2_refit | 3554 | -0.13111 | -39.64 | [-0.21425, -0.06741] | 0.001 | – |
| smd_machine-2-4 | L3_tuned | 3554 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-2-4 | default_iba | 3554 | -0.25848 | -78.15 | [-0.37142, -0.16622] | 0.000 | – |
| smd_machine-2-4 | raw_linear | 3554 | +0.06703 | +20.27 | [-0.01523, +0.16272] | 0.156 | – |
| smd_machine-2-5 | L1_frozen | 3554 | +0.74360 | +1346.48 | [+0.32965, +1.27625] | 0.003 | – |
| smd_machine-2-5 | L2_refit | 3554 | -0.00471 | -8.53 | [-0.02374, +0.01888] | 0.660 | – |
| smd_machine-2-5 | L3_tuned | 3554 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-2-5 | default_iba | 3554 | +0.02766 | +50.09 | [+0.00605, +0.05055] | 0.015 | – |
| smd_machine-2-5 | raw_linear | 3554 | +0.00953 | +17.25 | [-0.01735, +0.05217] | 0.623 | – |
| smd_machine-2-6 | L1_frozen | 4312 | +0.65666 | +1481.22 | [+0.42355, +0.94807] | 0.000 | – |
| smd_machine-2-6 | L2_refit | 4312 | -0.02267 | -51.14 | [-0.05587, +0.00045] | 0.131 | – |
| smd_machine-2-6 | L3_tuned | 4312 | -0.02272 | -51.24 | [-0.05040, -0.00294] | 0.069 | – |
| smd_machine-2-6 | default_iba | 4312 | +0.04312 | +97.27 | [+0.00698, +0.09109] | 0.047 | – |
| smd_machine-2-6 | raw_linear | 4312 | +0.08769 | +197.80 | [-0.03152, +0.29098] | 0.310 | – |
| smd_machine-2-7 | L1_frozen | 3555 | +1.85024 | +3939.34 | [+0.98294, +2.64130] | 0.000 | – |
| smd_machine-2-7 | L2_refit | 3555 | -0.00911 | -19.39 | [-0.03702, +0.00823] | 0.449 | – |
| smd_machine-2-7 | L3_tuned | 3555 | +0.00265 | +5.65 | [+0.00018, +0.00692] | 0.128 | – |
| smd_machine-2-7 | default_iba | 3555 | -0.01507 | -32.09 | [-0.07355, +0.01464] | 0.562 | – |
| smd_machine-2-7 | raw_linear | 3555 | +0.13423 | +285.78 | [-0.05113, +0.45774] | 0.323 | – |
| smd_machine-2-8 | L1_frozen | 3556 | -0.00053 | -99.93 | [-0.00059, -0.00047] | 0.000 | – |
| smd_machine-2-8 | L2_refit | 3556 | -0.00047 | -89.34 | [-0.00053, -0.00042] | 0.000 | – |
| smd_machine-2-8 | L3_tuned | 3556 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-2-8 | default_iba | 3556 | +0.00101 | +190.94 | [+0.00094, +0.00106] | 0.000 | – |
| smd_machine-2-8 | raw_linear | 3556 | -0.00051 | -97.71 | [-0.00058, -0.00046] | 0.000 | – |
| smd_machine-2-9 | L1_frozen | 4309 | +6.73520 | +5189.91 | [+6.29170, +7.15472] | 0.000 | – |
| smd_machine-2-9 | L2_refit | 4309 | +0.05038 | +38.82 | [-0.07585, +0.17425] | 0.442 | – |
| smd_machine-2-9 | L3_tuned | 4309 | -0.05519 | -42.53 | [-0.15942, +0.01862] | 0.218 | – |
| smd_machine-2-9 | default_iba | 4309 | -0.05589 | -43.06 | [-0.15909, +0.01031] | 0.195 | – |
| smd_machine-2-9 | raw_linear | 4309 | -0.05156 | -39.73 | [-0.15098, +0.01631] | 0.232 | – |
| smd_machine-3-1 | L1_frozen | 4305 | +6.41401 | +1478.02 | [+5.01767, +7.87724] | 0.000 | – |
| smd_machine-3-1 | L2_refit | 4305 | -0.35978 | -82.91 | [-0.69438, -0.08186] | 0.024 | – |
| smd_machine-3-1 | L3_tuned | 4305 | -0.00300 | -0.69 | [-0.00672, -0.00043] | 0.062 | – |
| smd_machine-3-1 | default_iba | 4305 | -0.26876 | -61.93 | [-0.52693, -0.05885] | 0.025 | – |
| smd_machine-3-1 | raw_linear | 4305 | -0.32694 | -75.34 | [-0.70034, -0.01080] | 0.073 | – |
| smd_machine-3-10 | L1_frozen | 3554 | -1.68600 | -57.58 | [-2.37639, -1.07835] | 0.000 | – |
| smd_machine-3-10 | L2_refit | 3554 | -2.68234 | -91.61 | [-3.73894, -1.72087] | 0.000 | – |
| smd_machine-3-10 | L3_tuned | 3554 | -2.72192 | -92.96 | [-3.83342, -1.74747] | 0.000 | – |
| smd_machine-3-10 | default_iba | 3554 | -1.82985 | -62.49 | [-2.55346, -1.18464] | 0.000 | – |
| smd_machine-3-10 | raw_linear | 3554 | -2.81025 | -95.97 | [-3.95090, -1.80224] | 0.000 | – |
| smd_machine-3-11 | L1_frozen | 4305 | +24.68788 | +17139.92 | [+23.88498, +25.35386] | 0.000 | – |
| smd_machine-3-11 | L2_refit | 4305 | -0.02299 | -15.96 | [-0.08394, +0.02723] | 0.414 | – |
| smd_machine-3-11 | L3_tuned | 4305 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-3-11 | default_iba | 4305 | -0.01902 | -13.20 | [-0.10452, +0.05709] | 0.632 | – |
| smd_machine-3-11 | raw_linear | 4305 | +0.06992 | +48.54 | [-0.07617, +0.24930] | 0.394 | – |
| smd_machine-3-2 | L1_frozen | 3556 | +0.74027 | +3747.31 | [+0.26331, +1.34668] | 0.008 | – |
| smd_machine-3-2 | L2_refit | 3556 | -0.01028 | -52.04 | [-0.02141, -0.00214] | 0.052 | – |
| smd_machine-3-2 | L3_tuned | 3556 | +0.00038 | +1.92 | [-0.00589, +0.00518] | 0.898 | – |
| smd_machine-3-2 | default_iba | 3556 | +0.01177 | +59.56 | [+0.00318, +0.01781] | 0.003 | – |
| smd_machine-3-2 | raw_linear | 3556 | +0.08206 | +415.41 | [+0.01049, +0.18192] | 0.064 | – |
| smd_machine-3-3 | L1_frozen | 3556 | +4.54175 | +3832.78 | [+3.80451, +5.31913] | 0.000 | – |
| smd_machine-3-3 | L2_refit | 3556 | -0.04708 | -39.73 | [-0.15366, +0.01876] | 0.316 | – |
| smd_machine-3-3 | L3_tuned | 3556 | +0.00382 | +3.22 | [-0.00542, +0.01622] | 0.494 | – |
| smd_machine-3-3 | default_iba | 3556 | -0.01128 | -9.52 | [-0.12367, +0.06010] | 0.813 | – |
| smd_machine-3-3 | raw_linear | 3556 | +0.05301 | +44.73 | [+0.00644, +0.10789] | 0.043 | – |
| smd_machine-3-4 | L1_frozen | 3554 | +1.50866 | +12077.57 | [+0.94035, +2.13068] | 0.000 | – |
| smd_machine-3-4 | L2_refit | 3554 | +0.00085 | +6.80 | [-0.00403, +0.00566] | 0.714 | – |
| smd_machine-3-4 | L3_tuned | 3554 | +0.00165 | +13.23 | [-0.00003, +0.00443] | 0.175 | – |
| smd_machine-3-4 | default_iba | 3554 | +0.02031 | +162.62 | [+0.00896, +0.02824] | 0.000 | – |
| smd_machine-3-4 | raw_linear | 3554 | +0.00212 | +16.99 | [-0.00415, +0.01400] | 0.676 | – |
| smd_machine-3-5 | L1_frozen | 3554 | +22.33326 | +57998.75 | [+22.06508, +22.58253] | 0.000 | – |
| smd_machine-3-5 | L2_refit | 3554 | -0.00759 | -19.71 | [-0.01510, +0.00085] | 0.072 | – |
| smd_machine-3-5 | L3_tuned | 3554 | +0.00000 | +0.00 | [+0.00000, +0.00000] | 1.000 | – |
| smd_machine-3-5 | default_iba | 3554 | -0.01997 | -51.85 | [-0.03693, -0.00572] | 0.019 | – |
| smd_machine-3-5 | raw_linear | 3554 | -0.03826 | -99.35 | [-0.05510, -0.02411] | 0.000 | – |
| smd_machine-3-6 | L1_frozen | 4309 | +3.46220 | +531.25 | [+2.91870, +4.05080] | 0.000 | – |
| smd_machine-3-6 | L2_refit | 4309 | -0.48532 | -74.47 | [-0.68591, -0.30140] | 0.000 | – |
| smd_machine-3-6 | L3_tuned | 4309 | +0.31997 | +49.10 | [+0.20304, +0.44500] | 0.000 | – |
| smd_machine-3-6 | default_iba | 4309 | -0.51081 | -78.38 | [-0.77460, -0.24594] | 0.000 | – |
| smd_machine-3-6 | raw_linear | 4309 | -0.39437 | -60.51 | [-0.68392, -0.06040] | 0.017 | – |
| smd_machine-3-7 | L1_frozen | 4306 | +0.02593 | +136.51 | [-0.01009, +0.09665] | 0.436 | – |
| smd_machine-3-7 | L2_refit | 4306 | -0.00355 | -18.67 | [-0.00993, +0.00802] | 0.457 | – |
| smd_machine-3-7 | L3_tuned | 4306 | +0.01484 | +78.15 | [+0.01084, +0.01928] | 0.000 | – |
| smd_machine-3-7 | default_iba | 4306 | +0.00177 | +9.32 | [-0.00704, +0.01057] | 0.688 | – |
| smd_machine-3-7 | raw_linear | 4306 | -0.00184 | -9.69 | [-0.01001, +0.01320] | 0.791 | – |
| smd_machine-3-8 | L1_frozen | 4306 | +8.61904 | +2920.85 | [+7.61016, +9.54327] | 0.000 | – |
| smd_machine-3-8 | L2_refit | 4306 | -0.05638 | -19.10 | [-0.09849, -0.01884] | 0.004 | – |
| smd_machine-3-8 | L3_tuned | 4306 | -0.07051 | -23.89 | [-0.16473, -0.01223] | 0.080 | – |
| smd_machine-3-8 | default_iba | 4306 | -0.14822 | -50.23 | [-0.30956, -0.05030] | 0.032 | – |
| smd_machine-3-8 | raw_linear | 4306 | +0.05579 | +18.91 | [-0.02566, +0.16466] | 0.246 | – |
| smd_machine-3-9 | L1_frozen | 4307 | +19.39724 | +74848.72 | [+17.78219, +20.77061] | 0.000 | – |
| smd_machine-3-9 | L2_refit | 4307 | -0.00803 | -31.00 | [-0.02678, +0.00722] | 0.370 | – |
| smd_machine-3-9 | L3_tuned | 4307 | +0.17844 | +688.57 | [+0.03445, +0.36998] | 0.042 | – |
| smd_machine-3-9 | default_iba | 4307 | +0.10210 | +393.97 | [+0.02285, +0.20778] | 0.037 | – |
| smd_machine-3-9 | raw_linear | 4307 | +0.17834 | +688.18 | [+0.01602, +0.42179] | 0.105 | – |

## Formulas of `L0_recipe` (final split)

**smd_machine-1-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m19 high AND m19__z24 NOT high | +0.123 |
| around_m02 | m03__std24 high | +0.377 |
| around_m10 | m12 high | +0.396 |
| around_m25 | m04__z24 NOT high | +0.321 |
| around_m06 | m05 high AND m24__std24 high | +0.736 |
| around_m31 | m16 high AND m16__z24 NOT high | +0.026 |
| around_m08 | m08 high | -0.005 |
| around_m32 | m32 high AND m33 high | -0.087 |
| around_m34 | m34 high | +0.096 |
| around_m00 | m00__z24 NOT high | +0.185 |
| around_m17 | m17__std24 high | +0.350 |

**smd_machine-1-3**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m21 high AND m21__std24 high | +0.538 |
| around_m08 | m12__std24 high | +0.879 |
| around_m00 | m02 high | +0.052 |
| around_m23 | m05 high AND m05__std24 high | +0.138 |
| around_m06 | m06 NOT high | +0.168 |
| around_m09 | m09 NOT high | +0.087 |
| around_m32 | m32 high AND m32__z24 NOT high | +0.523 |
| around_m01 | m01 high | +0.118 |
| around_m04 | m04 high | +0.750 |
| around_m22 | m22 high | +0.049 |
| around_m24 | m24__std24 high | +0.103 |

**smd_machine-1-4**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m21 high AND m21__std24 high | +0.094 |
| around_m08 | m15__std24 high AND m13__std24 NOT high | +0.863 |
| around_m05 | m23 high | +0.481 |
| around_m00 | m02 high | +0.691 |
| around_m10 | m09 NOT high | +0.032 |
| around_m32 | m32 high AND m32__std24 high | +0.725 |
| around_m01 | m01 high | +0.048 |
| around_m06 | m06 NOT high | +0.460 |
| around_m22 | m22 high | -0.664 |
| around_m24 | m24__std24 high | +0.354 |

**smd_machine-1-5**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m20 high | +0.755 |
| around_m02 | m03 high | +0.722 |
| around_m14 | m15 high AND m13 NOT high AND m15__diff1 NOT high | -0.172 |
| around_m05 | m06 high AND m31 high | +1.584 |
| around_m09 | m10 high | +0.435 |
| around_m34 | m34 high AND m34__std24 high | -1.679 |
| around_m00 | m00__std24 high | -0.651 |
| around_m22 | m22__std24 high | +1.880 |
| around_m32 | m32 NOT high | +0.088 |

**smd_machine-1-6**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m00 high AND m30__std24 high AND m27 NOT high | +2.015 |
| around_m12 | m08 high AND m15__std24 high | +0.985 |
| around_m02 | m02 high AND m03__std24 high | +0.611 |
| around_m06 | m05 NOT high | +1.037 |
| around_m33 | m25__std24 high AND m33__std24 high | +0.265 |
| around_m19 | m20 high AND m19 NOT high | -0.230 |
| around_m09 | m09 high | +0.225 |
| around_m17 | m36 high | +0.041 |
| around_m22 | m24__std24 high | +0.131 |
| around_m32 | m32 high | +0.102 |

**smd_machine-1-7**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m22 high AND m30 NOT high | +0.154 |
| around_m14 | m11 high AND m12__std24 high | +2.673 |
| around_m09 | m10 high | +0.054 |
| around_m06 | m32 high | +0.744 |
| around_m34 | m35__std24 high AND m34 NOT high | +0.010 |
| around_m02 | m03 high | +0.113 |
| around_m04 | m33 high AND m04 NOT high | +1.405 |
| around_m17 | m28 high AND m28__diff1 NOT high | +0.021 |
| around_m00 | m00__std24 high | -0.709 |
| around_m01 | m01 high | +0.813 |
| around_m13 | m13__std24 high | +1.193 |
| around_m15 | m15__std24 high | -0.507 |
| around_m16 | m16__z24 NOT high | -0.061 |
| around_m25 | m25 high | +0.036 |
| around_m29 | m29 high | +0.208 |

**smd_machine-1-8**

| group | formula | coefficient |
|---|---|---|
| around_m31 | m24__z24 NOT high | +0.330 |
| around_m27 | m18__lag1 high AND m18 NOT high AND m27__lag1 NOT high | +0.402 |
| around_m02 | m00__std24 high AND m03__std24 high | +0.531 |
| around_m05 | m05__lag1 high AND m05 NOT high | -0.269 |
| around_m08 | m08__std24 high | -0.022 |
| around_m15 | m12__std24 high | +1.062 |
| around_m09 | m09__std24 high | -0.002 |
| around_m23 | m23__lag1 high AND m23 NOT high | -1.370 |
| around_m22 | m22 NOT high | -0.902 |
| around_m32 | m32__std24 NOT high | +0.242 |

**smd_machine-2-1**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m19 high AND m27 NOT high AND m34 NOT high | -0.483 |
| around_m20 | m18 high AND m20 NOT high | +1.335 |
| around_m02 | m03 high AND m00__std24 NOT high | +0.158 |
| around_m08 | m08 high | +0.076 |
| around_m09 | m06 high AND m09__std24 high | +0.092 |
| around_m16 | m17 high | +0.341 |
| around_m23 | m25 high AND m32 high | +0.195 |
| around_m11 | m12 high | -0.026 |
| around_m31 | m31 high | +0.042 |

**smd_machine-2-2**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m35 high AND m24 NOT high | +1.153 |
| around_m14 | m15 high AND m15__diff1 NOT high AND m15__z24 NOT high | +0.371 |
| around_m25 | m01 high AND m06 NOT high | +0.309 |
| around_m03 | m03 high | +0.496 |
| around_m29 | m29 high | +0.026 |
| around_m09 | m09__std24 high | +0.277 |
| around_m00 | m00 high | -0.394 |
| around_m05 | m05 high | +12.823 |
| around_m22 | m22 high | -0.046 |
| around_m31 | m31 high | +0.106 |
| around_m32 | m32 high | -0.008 |

**smd_machine-2-3**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m31 high AND m19__z24 NOT high | +0.705 |
| around_m02 | m03 high AND m35 NOT high | +0.056 |
| around_m22 | m00__std24 high | +0.432 |
| around_m14 | m11 high | +0.229 |
| around_m10 | m15__std24 high AND m10__std24 NOT high | +0.044 |
| around_m28 | m28 high AND m32__z24 NOT high | +0.018 |
| around_m05 | m05__std24 high AND m12__std24 high | +0.223 |
| around_m06 | m06__std24 high | +0.205 |
| around_m09 | m09__std24 high AND m13__std24 high | +0.133 |
| around_m23 | m23__lag1 NOT high AND m25__lag1 NOT high | -0.093 |

**smd_machine-2-4**

| group | formula | coefficient |
|---|---|---|
| around_m19 | m31 high AND m19 NOT high AND m29 NOT high | -1.725 |
| around_m27 | m18 high AND m20 NOT high AND m27 NOT high | -0.247 |
| around_m02 | m00__std24 high | +1.211 |
| around_m14 | m08__lag1 high | +2.991 |
| around_m05 | m06 high AND m33__std24 NOT high | +0.955 |
| around_m09 | m09 high AND m09__lag1 high | +3.354 |
| around_m10 | m10 high AND m15__std24 high | +0.059 |
| around_m22 | m22__std24 NOT high | -8.187 |

**smd_machine-2-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m18 high AND m18__std24 NOT high AND m21 NOT high | +0.654 |
| around_m34 | m22 high AND m24 NOT high | -1.480 |
| around_m14 | m14 high AND m14__z24 NOT high | +0.406 |
| around_m02 | m02 high AND m03__z24 high | +0.871 |
| around_m05 | m33 high AND m33__diff1 high | +0.104 |
| around_m09 | m12__std24 high | +0.585 |
| around_m10 | m15 high AND m10 NOT high | +0.643 |
| around_m23 | m25 high | +1.226 |
| around_m00 | m00__std24 high | +0.834 |
| around_m01 | m01__std24 high | -0.146 |
| around_m06 | m06 high | +0.163 |
| around_m13 | m13 high | +0.527 |
| around_m28 | m28 high | +0.062 |
| around_m29 | m29__z24 high | +0.016 |
| around_m31 | m31__std24 high | +2.999 |
| around_m32 | m32__z24 NOT high | -0.025 |

**smd_machine-2-6**

| group | formula | coefficient |
|---|---|---|
| around_m08 | m13 high AND m13__z24 NOT high | +0.415 |
| around_m21 | m27 high AND m19 NOT high AND m20 NOT high | -1.833 |
| around_m15 | m10__std24 high AND m10 NOT high | +0.659 |
| around_m35 | m34 NOT high AND m35__z24 NOT high | +0.817 |
| around_m00 | m09 high | +0.088 |
| around_m02 | m03__diff1 high | +0.323 |
| around_m23 | m23__diff1 NOT high AND m25 NOT high | -0.074 |
| around_m32 | m32 high | +0.104 |
| around_m01 | m01__diff1 high | -0.258 |
| around_m18 | m18 NOT high | -0.462 |
| around_m22 | m22 NOT high | -1.087 |
| around_m29 | m29__z24 high | +0.526 |

**smd_machine-2-7**

| group | formula | coefficient |
|---|---|---|
| around_m08 | m08 high AND m12__z24 high AND m08__z24 NOT high | +0.193 |
| around_m27 | m21__std24 high | -1.849 |
| around_m34 | m24 high | +0.179 |
| around_m02 | m03 high | +1.052 |
| around_m05 | m05 high AND m33 high | +0.357 |
| around_m10 | m15__std24 high | +1.693 |
| around_m23 | m23__std24 high AND m23 NOT high | -0.144 |
| around_m28 | m28 high | +0.091 |
| around_m00 | m00 high | +1.522 |
| around_m01 | m01 high | +1.029 |
| around_m06 | m06 high | +0.354 |
| around_m31 | m31__lag1 high | -0.950 |
| around_m32 | m32 high | +0.111 |

**smd_machine-2-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m00 high AND m18 NOT high | +0.782 |
| around_m08 | m11 high | +0.323 |
| around_m29 | m16 high | +0.070 |
| around_m09 | m10 high | -0.109 |
| around_m02 | m03 high | +2.179 |
| around_m04 | m04 NOT high | +0.820 |
| around_m17 | m17 high AND m28 high | +0.022 |
| around_m23 | m23 high | -0.081 |
| around_m01 | m01 high | -0.755 |
| around_m19 | m19 high | +0.202 |
| around_m22 | m22 high | +0.390 |
| around_m24 | m24 high | +1.797 |

**smd_machine-2-9**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m18 high AND m03 NOT high AND m19 NOT high | -4.569 |
| around_m05 | m05__std24 high AND m06 high | +0.283 |
| around_m12 | m08 high | +1.173 |
| around_m09 | m09 high | +3.282 |
| around_m10 | m15 high | +0.015 |
| around_m13 | m13 high | -1.075 |
| around_m22 | m22 high AND m31 high | -0.351 |
| around_m23 | m25 NOT high | +1.291 |
| around_m24 | m24 high AND m32 high | +0.754 |
| around_m34 | m35 high AND m34 NOT high | +0.650 |
| around_m00 | m00 high | +7.140 |
| around_m01 | m01 NOT high | +0.234 |

**smd_machine-3-1**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m19__std24 high AND m18 NOT high AND m27 NOT high | +0.081 |
| around_m34 | m34__std24 high AND m06 NOT high | +0.488 |
| around_m08 | m12 NOT high AND m13 NOT high | -0.218 |
| around_m09 | m05 high AND m05__std24 NOT high | +1.002 |
| around_m26 | m26__std24 high | +0.631 |
| around_m02 | m03 high AND m02 NOT high | +1.128 |
| around_m23 | m23__std24 high | +0.170 |
| around_m01 | m01 NOT high | +1.647 |
| around_m22 | m22 high | +0.436 |

**smd_machine-3-10**

| group | formula | coefficient |
|---|---|---|
| around_m02 | m02__std24 high AND m22__std24 NOT high | +0.418 |
| around_m20 | m30__std24 high AND m34__std24 high AND m18 NOT high | +1.046 |
| around_m12 | m13 high AND m13__lag1 high | +2.241 |
| around_m06 | m06 high | +6.446 |
| around_m11 | m09 high AND m14 NOT high | +0.096 |
| around_m29 | m29 high | +0.310 |
| around_m32 | m32 high | +0.041 |

**smd_machine-3-11**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m18 high AND m27 NOT high | +1.787 |
| around_m05 | m04 NOT high | +1.643 |
| around_m10 | m10 high AND m31 high | +1.642 |
| around_m15 | m15 NOT high | +0.175 |
| around_m02 | m02 high | -0.165 |
| around_m22 | m22 NOT high | +0.360 |
| around_m29 | m29 high | +0.152 |
| around_m00 | m00 high | +0.662 |
| around_m01 | m01 high | +0.799 |
| around_m08 | m08 NOT high | +0.359 |
| around_m14 | m14 high | +0.237 |
| around_m23 | m23 high | -0.234 |
| around_m32 | m32 NOT high | +0.677 |
| around_m36 | m36 NOT high | +1.685 |

**smd_machine-3-2**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m20 high AND m20__lag1 high | +0.308 |
| around_m02 | m01 NOT high AND m03__std24 NOT high | +0.540 |
| around_m25 | m06 high AND m33 high AND m23 NOT high | +0.726 |
| around_m08 | m08 high | +0.084 |
| around_m13 | m13 high AND m22 high | -0.029 |
| around_m24 | m31 high AND m24 NOT high | -0.033 |
| around_m09 | m10 high | +0.034 |
| around_m16 | m16__std24 high | +0.349 |
| around_m34 | m35__std24 NOT high | +0.250 |

**smd_machine-3-3**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m30__std24 high AND m30 NOT high | +1.092 |
| around_m36 | m36__std24 high AND m35 NOT high | -0.300 |
| around_m08 | m14__std24 high | +0.769 |
| around_m02 | m03__std24 high AND m03 NOT high | +0.813 |
| around_m05 | m05__std24 high | +0.301 |
| around_m09 | m10 high AND m09 NOT high | +0.318 |
| around_m16 | m16 high | +0.066 |
| around_m32 | m32 NOT high | +0.095 |
| around_m06 | m06__std24 high | +0.140 |
| around_m11 | m11__std24 high | -0.084 |
| around_m23 | m23 NOT high | +0.053 |
| around_m25 | m25 NOT high | +0.160 |
| around_m29 | m29 NOT high | +0.140 |

**smd_machine-3-4**

| group | formula | coefficient |
|---|---|---|
| around_m21 | m27__std24 high AND m20__std24 NOT high AND m24 NOT high | -0.979 |
| around_m03 | m06 NOT high | +0.079 |
| around_m12 | m11__std24 high AND m14__std24 NOT high | +0.002 |
| around_m35 | m35__std24 high AND m34__std24 NOT high | +0.011 |
| around_m32 | m33 high | +0.165 |
| around_m09 | m09__std24 high AND m13__std24 NOT high | +0.223 |
| around_m10 | m15 NOT high | -0.103 |
| around_m23 | m25 high AND m25__z24 NOT high | +0.166 |
| around_m00 | m00 high | +0.297 |
| around_m01 | m01__std24 high | +0.682 |
| around_m05 | m05 NOT high | +9.341 |
| around_m22 | m22 high | -1.337 |

**smd_machine-3-5**

| group | formula | coefficient |
|---|---|---|
| around_m20 | m27 high | +1.335 |
| around_m09 | m10 high AND m05 NOT high AND m11 NOT high | +0.045 |
| around_m16 | m17 high | +0.381 |
| around_m02 | m01 high AND m03 NOT high | -1.107 |
| around_m08 | m08 high AND m08__z24 NOT high | -0.154 |
| around_m22 | m22 high AND m22__std24 high | +1.886 |
| around_m19 | m21 high AND m19__z24 NOT high | +0.297 |
| around_m23 | m23__z24 NOT high AND m25 NOT high | +0.274 |
| around_m24 | m31__std24 high | +0.049 |

**smd_machine-3-6**

| group | formula | coefficient |
|---|---|---|
| around_m15 | m00 high | +1.972 |
| around_m08 | m12__std24 high | +0.160 |
| around_m30 | m20 high AND m21 NOT high | -0.059 |
| around_m34 | m24 high AND m31 NOT high | -0.423 |
| around_m02 | m03 high AND m03__lag1 NOT high | +0.529 |
| around_m23 | m25 NOT high | -0.166 |
| around_m28 | m28 high | +2.423 |
| around_m01 | m01 NOT high | +0.079 |
| around_m06 | m06__lag1 NOT high | -0.825 |
| around_m09 | m09__std24 high | +0.293 |
| around_m18 | m18 NOT high | +0.958 |
| around_m22 | m22 NOT high | +0.776 |

**smd_machine-3-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m18__std24 high AND m34 high | -0.248 |
| around_m25 | m05 NOT high | +0.665 |
| around_m14 | m11 high AND m11__z24 NOT high | +1.951 |
| around_m12 | m12 high AND m16 high | +0.013 |
| around_m04 | m09 high | +0.297 |
| around_m00 | m00 high AND m19__std24 high | +0.491 |
| around_m02 | m02__std24 high AND m03 high | +0.169 |
| around_m01 | m01__std24 high | +0.478 |
| around_m06 | m06__std24 high | +3.353 |
| around_m31 | m31__std24 high | +0.593 |

**smd_machine-3-8**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m00 high | -0.574 |
| around_m08 | m11__std24 high AND m13__std24 high | +0.174 |
| around_m24 | m24 high | +0.028 |
| around_m02 | m03 high | +0.919 |
| around_m05 | m05 high AND m06 high | +0.868 |
| around_m10 | m15 high | +0.130 |
| around_m22 | m31 high | +0.501 |
| around_m23 | m23 high | +8.036 |
| around_m28 | m29 high | +0.053 |
| around_m34 | m34 high | +0.752 |
| around_m01 | m01 high | +0.044 |

**smd_machine-3-9**

| group | formula | coefficient |
|---|---|---|
| around_m30 | m27 high AND m18 NOT high AND m30 NOT high | -0.676 |
| around_m11 | m09 high AND m33 high AND m33__lag1 high | +0.146 |
| around_m25 | m05 high AND m05__z24 NOT high | +0.502 |
| around_m02 | m02__std24 high AND m03 NOT high | +0.429 |
| around_m06 | m24 high AND m06 NOT high | +1.457 |
| around_m10 | m10 NOT high | +0.067 |
| around_m26 | m26__std24 high | -0.116 |
| around_m01 | m01 NOT high | -1.338 |
| around_m22 | m22 high | -0.108 |
| around_m32 | m32__std24 high | +0.670 |

## Formulas of `L2_refit` (final split)

**smd_machine-1-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.121 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.101 |
| around_m28 | m06 high | +0.178 |
| around_m02 | m02 high | +0.675 |
| around_m09 | m09__std24 high AND m29 high | +0.920 |
| around_m10 | m10 high | +0.319 |
| around_m23 | m25 high | +0.190 |
| around_m24 | m31 high | -0.004 |
| around_m32 | m33 high AND m32 NOT high | +0.062 |
| around_m00 | m00 high | +0.104 |
| around_m01 | m01 high | -0.639 |
| around_m05 | m05 high | +0.621 |
| around_m22 | m22 NOT high | +0.364 |

**smd_machine-1-3**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.002 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.923 |
| around_m28 | m06 high | -0.664 |
| around_m02 | m02 high | -0.192 |
| around_m09 | m09__std24 high AND m29 high | +0.056 |
| around_m10 | m10 high | -0.029 |
| around_m23 | m25 high | -0.015 |
| around_m24 | m31 high | -1.463 |
| around_m32 | m33 high AND m32 NOT high | +0.424 |
| around_m00 | m00 high | +2.895 |
| around_m01 | m01 high | -0.409 |
| around_m05 | m05 high | +0.912 |
| around_m22 | m22 NOT high | -1.944 |

**smd_machine-1-4**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.559 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.842 |
| around_m28 | m06 high | -0.707 |
| around_m02 | m02 high | +0.036 |
| around_m09 | m09__std24 high AND m29 high | +0.137 |
| around_m10 | m10 high | -0.015 |
| around_m23 | m25 high | +0.207 |
| around_m24 | m31 high | -0.708 |
| around_m32 | m33 high AND m32 NOT high | +0.245 |
| around_m00 | m00 high | +1.604 |
| around_m01 | m01 high | -0.158 |
| around_m05 | m05 high | +1.084 |
| around_m22 | m22 NOT high | -1.724 |

**smd_machine-1-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.529 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.335 |
| around_m28 | m06 high | +0.286 |
| around_m02 | m02 high | +1.099 |
| around_m09 | m09__std24 high AND m29 high | -0.245 |
| around_m10 | m10 high | -0.037 |
| around_m23 | m25 high | +0.093 |
| around_m24 | m31 high | +0.495 |
| around_m32 | m33 high AND m32 NOT high | -0.207 |
| around_m00 | m00 high | +1.857 |
| around_m01 | m01 high | +0.300 |
| around_m05 | m05 high | -0.112 |
| around_m22 | m22 NOT high | -0.171 |

**smd_machine-1-6**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.558 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.119 |
| around_m28 | m06 high | -0.392 |
| around_m02 | m02 high | +1.966 |
| around_m09 | m09__std24 high AND m29 high | +0.258 |
| around_m10 | m10 high | +0.124 |
| around_m23 | m25 high | -0.713 |
| around_m24 | m31 high | -0.458 |
| around_m32 | m33 high AND m32 NOT high | -0.006 |
| around_m00 | m00 high | +2.307 |
| around_m01 | m01 high | -0.441 |
| around_m05 | m05 high | -1.159 |
| around_m22 | m22 NOT high | -0.545 |

**smd_machine-1-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.118 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.802 |
| around_m28 | m06 high | -1.130 |
| around_m02 | m02 high | +0.241 |
| around_m09 | m09__std24 high AND m29 high | -0.082 |
| around_m10 | m10 high | -0.089 |
| around_m23 | m25 high | +0.822 |
| around_m24 | m31 high | +1.364 |
| around_m32 | m33 high AND m32 NOT high | +2.327 |
| around_m00 | m00 high | +2.240 |
| around_m01 | m01 high | -0.023 |
| around_m05 | m05 high | +1.131 |
| around_m22 | m22 NOT high | +0.862 |

**smd_machine-1-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.095 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.371 |
| around_m28 | m06 high | -2.301 |
| around_m02 | m02 high | +1.705 |
| around_m09 | m09__std24 high AND m29 high | -0.055 |
| around_m10 | m10 high | +0.096 |
| around_m23 | m25 high | -1.030 |
| around_m24 | m31 high | +0.018 |
| around_m32 | m33 high AND m32 NOT high | +0.348 |
| around_m00 | m00 high | +0.477 |
| around_m01 | m01 high | -1.197 |
| around_m05 | m05 high | +1.146 |
| around_m22 | m22 NOT high | -1.416 |

**smd_machine-2-1**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.957 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.114 |
| around_m28 | m06 high | +0.870 |
| around_m02 | m02 high | +0.433 |
| around_m09 | m09__std24 high AND m29 high | +0.269 |
| around_m10 | m10 high | +0.033 |
| around_m23 | m25 high | +0.434 |
| around_m24 | m31 high | +0.616 |
| around_m32 | m33 high AND m32 NOT high | +0.034 |
| around_m00 | m00 high | -0.135 |
| around_m01 | m01 high | -0.077 |
| around_m05 | m05 high | -0.398 |
| around_m22 | m22 NOT high | -0.188 |

**smd_machine-2-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.756 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.164 |
| around_m28 | m06 high | -0.199 |
| around_m02 | m02 high | +0.504 |
| around_m09 | m09__std24 high AND m29 high | +0.091 |
| around_m10 | m10 high | +0.061 |
| around_m23 | m25 high | -3.452 |
| around_m24 | m31 high | +2.384 |
| around_m32 | m33 high AND m32 NOT high | -0.086 |
| around_m00 | m00 high | -0.522 |
| around_m01 | m01 high | +2.669 |
| around_m05 | m05 high | +13.281 |
| around_m22 | m22 NOT high | +0.103 |

**smd_machine-2-3**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.736 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.308 |
| around_m28 | m06 high | +0.328 |
| around_m02 | m02 high | +3.996 |
| around_m09 | m09__std24 high AND m29 high | -0.313 |
| around_m10 | m10 high | -0.163 |
| around_m23 | m25 high | +0.098 |
| around_m24 | m31 high | +1.015 |
| around_m32 | m33 high AND m32 NOT high | -1.194 |
| around_m00 | m00 high | -0.512 |
| around_m01 | m01 high | +0.752 |
| around_m05 | m05 high | -0.723 |
| around_m22 | m22 NOT high | -0.512 |

**smd_machine-2-4**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +1.151 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.365 |
| around_m28 | m06 high | +0.606 |
| around_m02 | m02 high | -2.033 |
| around_m09 | m09__std24 high AND m29 high | +0.581 |
| around_m10 | m10 high | +0.056 |
| around_m23 | m25 high | -0.569 |
| around_m24 | m31 high | -3.327 |
| around_m32 | m33 high AND m32 NOT high | -0.814 |
| around_m00 | m00 high | +1.806 |
| around_m01 | m01 high | -0.663 |
| around_m05 | m05 high | -0.471 |
| around_m22 | m22 NOT high | -6.827 |

**smd_machine-2-5**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.530 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.367 |
| around_m28 | m06 high | +1.656 |
| around_m02 | m02 high | +7.060 |
| around_m09 | m09__std24 high AND m29 high | +0.220 |
| around_m10 | m10 high | +0.926 |
| around_m23 | m25 high | +0.754 |
| around_m24 | m31 high | +4.547 |
| around_m32 | m33 high AND m32 NOT high | +0.140 |
| around_m00 | m00 high | +0.805 |
| around_m01 | m01 high | -1.868 |
| around_m05 | m05 high | -0.108 |
| around_m22 | m22 NOT high | +2.517 |

**smd_machine-2-6**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.807 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.194 |
| around_m28 | m06 high | +0.530 |
| around_m02 | m02 high | -0.293 |
| around_m09 | m09__std24 high AND m29 high | +0.146 |
| around_m10 | m10 high | -0.874 |
| around_m23 | m25 high | +0.420 |
| around_m24 | m31 high | +2.862 |
| around_m32 | m33 high AND m32 NOT high | +0.136 |
| around_m00 | m00 high | +0.539 |
| around_m01 | m01 high | +0.095 |
| around_m05 | m05 high | +0.163 |
| around_m22 | m22 NOT high | +1.854 |

**smd_machine-2-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.912 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.399 |
| around_m28 | m06 high | +0.746 |
| around_m02 | m02 high | +3.215 |
| around_m09 | m09__std24 high AND m29 high | +0.052 |
| around_m10 | m10 high | +1.476 |
| around_m23 | m25 high | -1.324 |
| around_m24 | m31 high | -0.718 |
| around_m32 | m33 high AND m32 NOT high | +0.230 |
| around_m00 | m00 high | +0.342 |
| around_m01 | m01 high | +0.094 |
| around_m05 | m05 high | +0.225 |
| around_m22 | m22 NOT high | +0.277 |

**smd_machine-2-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.509 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.465 |
| around_m28 | m06 high | +0.673 |
| around_m02 | m02 high | +0.976 |
| around_m09 | m09__std24 high AND m29 high | +0.100 |
| around_m10 | m10 high | +0.056 |
| around_m23 | m25 high | -0.208 |
| around_m24 | m31 high | +2.034 |
| around_m32 | m33 high AND m32 NOT high | +0.129 |
| around_m00 | m00 high | +0.891 |
| around_m01 | m01 high | -0.027 |
| around_m05 | m05 high | -1.090 |
| around_m22 | m22 NOT high | -1.304 |

**smd_machine-2-9**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.724 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.950 |
| around_m28 | m06 high | +0.478 |
| around_m02 | m02 high | -0.233 |
| around_m09 | m09__std24 high AND m29 high | +1.051 |
| around_m10 | m10 high | +0.037 |
| around_m23 | m25 high | -0.503 |
| around_m24 | m31 high | +0.184 |
| around_m32 | m33 high AND m32 NOT high | -0.051 |
| around_m00 | m00 high | +2.183 |
| around_m01 | m01 high | -0.617 |
| around_m05 | m05 high | -0.128 |
| around_m22 | m22 NOT high | +0.420 |

**smd_machine-3-1**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.001 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.090 |
| around_m28 | m06 high | -0.758 |
| around_m02 | m02 high | -0.038 |
| around_m09 | m09__std24 high AND m29 high | +0.107 |
| around_m10 | m10 high | -0.086 |
| around_m23 | m25 high | -1.490 |
| around_m24 | m31 high | +0.460 |
| around_m32 | m33 high AND m32 NOT high | +0.732 |
| around_m00 | m00 high | +1.713 |
| around_m01 | m01 high | +0.210 |
| around_m05 | m05 high | +0.591 |
| around_m22 | m22 NOT high | +0.306 |

**smd_machine-3-10**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -1.384 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.606 |
| around_m28 | m06 high | -0.406 |
| around_m02 | m02 high | +3.633 |
| around_m09 | m09__std24 high AND m29 high | +0.330 |
| around_m10 | m10 high | +3.677 |
| around_m23 | m25 high | +4.079 |
| around_m32 | m33 high AND m32 NOT high | +0.363 |
| around_m00 | m00 high | -1.869 |
| around_m01 | m01 high | -1.232 |
| around_m05 | m05 high | -1.534 |
| around_m22 | m22 NOT high | +1.754 |

**smd_machine-3-11**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -3.467 |
| around_m08 | m08__std24 high | -0.395 |
| around_m28 | m06 high | -6.935 |
| around_m02 | m02 high | -0.718 |
| around_m09 | m09__std24 high AND m29 high | +0.095 |
| around_m10 | m10 high | +0.368 |
| around_m23 | m25 high | +1.120 |
| around_m24 | m31 high | -0.511 |
| around_m32 | m33 high AND m32 NOT high | +0.139 |
| around_m00 | m00 high | +2.925 |
| around_m01 | m01 high | +0.985 |
| around_m05 | m05 high | +0.395 |
| around_m22 | m22 NOT high | +0.401 |

**smd_machine-3-2**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.032 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.461 |
| around_m28 | m06 high | +2.047 |
| around_m02 | m02 high | -0.433 |
| around_m09 | m09__std24 high AND m29 high | +0.051 |
| around_m10 | m10 high | +0.064 |
| around_m23 | m25 high | -3.229 |
| around_m24 | m31 high | +0.028 |
| around_m32 | m33 high AND m32 NOT high | +0.299 |
| around_m00 | m00 high | -0.578 |
| around_m01 | m01 high | +0.136 |
| around_m05 | m05 high | +0.125 |
| around_m22 | m22 NOT high | +0.002 |

**smd_machine-3-3**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -6.124 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.372 |
| around_m28 | m06 high | +0.764 |
| around_m02 | m02 high | +1.242 |
| around_m09 | m09__std24 high AND m29 high | +0.013 |
| around_m10 | m10 high | +0.324 |
| around_m23 | m25 high | -0.683 |
| around_m24 | m31 high | +1.276 |
| around_m32 | m33 high AND m32 NOT high | +0.516 |
| around_m00 | m00 high | +1.177 |
| around_m01 | m01 high | -0.396 |
| around_m05 | m05 high | -0.532 |
| around_m22 | m22 NOT high | -2.572 |

**smd_machine-3-4**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.946 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.876 |
| around_m28 | m06 high | -0.219 |
| around_m02 | m02 high | +2.268 |
| around_m09 | m09__std24 high AND m29 high | +0.721 |
| around_m10 | m10 high | +0.165 |
| around_m23 | m25 high | +0.140 |
| around_m24 | m31 high | +0.579 |
| around_m32 | m33 high AND m32 NOT high | +0.126 |
| around_m00 | m00 high | +0.234 |
| around_m01 | m01 high | -0.580 |
| around_m05 | m05 high | -9.509 |
| around_m22 | m22 NOT high | +0.346 |

**smd_machine-3-5**

| group | formula | coefficient |
|---|---|---|
| around_m08 | m08__std24 high AND m12__std24 high | +0.587 |
| around_m28 | m06 high | -0.206 |
| around_m02 | m02 high | -0.778 |
| around_m09 | m09__std24 high AND m29 high | +0.069 |
| around_m10 | m10 high | +0.549 |
| around_m23 | m25 high | +0.060 |
| around_m24 | m31 high | +0.134 |
| around_m32 | m33 high AND m32 NOT high | -0.009 |
| around_m00 | m00 high | +1.009 |
| around_m01 | m01 high | -0.662 |
| around_m05 | m05 high | -0.131 |
| around_m22 | m22 NOT high | -0.520 |

**smd_machine-3-6**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -0.648 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.065 |
| around_m28 | m06 high | +0.402 |
| around_m02 | m02 high | +0.801 |
| around_m09 | m09__std24 high AND m29 high | +0.216 |
| around_m10 | m10 high | +0.014 |
| around_m23 | m25 high | +0.232 |
| around_m24 | m31 high | -1.204 |
| around_m32 | m33 high AND m32 NOT high | +0.306 |
| around_m00 | m00 high | +1.667 |
| around_m01 | m01 high | +0.003 |
| around_m05 | m05 high | +0.637 |
| around_m22 | m22 NOT high | +0.874 |

**smd_machine-3-7**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | -2.340 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.106 |
| around_m28 | m06 high | +2.607 |
| around_m02 | m02 high | +3.430 |
| around_m09 | m09__std24 high AND m29 high | +4.719 |
| around_m10 | m10 high | +0.105 |
| around_m23 | m25 high | +1.751 |
| around_m24 | m31 high | +0.030 |
| around_m32 | m33 high AND m32 NOT high | -0.196 |
| around_m00 | m00 high | -2.409 |
| around_m01 | m01 high | +0.000 |
| around_m05 | m05 high | -2.919 |
| around_m22 | m22 NOT high | +0.092 |

**smd_machine-3-8**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +1.364 |
| around_m08 | m08__std24 high AND m12__std24 high | +0.552 |
| around_m28 | m06 high | +0.380 |
| around_m02 | m02 high | +0.966 |
| around_m09 | m09__std24 high AND m29 high | +0.001 |
| around_m10 | m10 high | +0.134 |
| around_m23 | m25 high | +10.774 |
| around_m24 | m31 high | +0.462 |
| around_m32 | m33 high AND m32 NOT high | +0.007 |
| around_m00 | m00 high | -0.595 |
| around_m01 | m01 high | -0.230 |
| around_m05 | m05 high | +0.390 |
| around_m22 | m22 NOT high | -3.988 |

**smd_machine-3-9**

| group | formula | coefficient |
|---|---|---|
| around_m27 | m34 high | +0.636 |
| around_m08 | m08__std24 high AND m12__std24 high | -0.178 |
| around_m28 | m06 high | -0.830 |
| around_m02 | m02 high | +1.104 |
| around_m09 | m09__std24 high AND m29 high | +0.415 |
| around_m10 | m10 high | +0.040 |
| around_m23 | m25 high | -1.397 |
| around_m24 | m31 high | +1.080 |
| around_m32 | m33 high AND m32 NOT high | +0.640 |
| around_m00 | m00 high | -0.830 |
| around_m01 | m01 high | +1.298 |
| around_m05 | m05 high | +1.487 |
| around_m22 | m22 NOT high | +0.155 |
