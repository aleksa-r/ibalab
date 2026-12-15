# Study 2: the six set-ups on each target's hold-out

Written by `scripts/transfer_report.py` from the T1–T4 confirmation results (protocol: docs/STUDY2_TRANSFER.md). L0 = the fixed recipe on the target; L1 = the source's statements and weights frozen; L2 = the source's statements, weights refitted; L3 = the best of a small grid on the target's development splits; default IBA and linear as in Study 1. Paired tests: moving-block bootstrap (block 24) and Diebold–Mariano on the pointwise loss (squared error, log loss) against L0 on identical rows.

## servers

Primary metric pr_auc (higher is better). Each cell: the set-up's value on the target's hold-out and, in brackets, how much worse than L0 in % of L0 (negative = better). **Bold** = within 10 % of L0 (the pre-registered rule); `*` = significantly worse than L0 (the 95 % block-bootstrap interval of the loss difference lies above zero), `†` = significantly better. For anomaly tasks the paired tests are on the log loss (PR-AUC has no pointwise form), so a mark can disagree with the PR-AUC.

| target | L0 | L1 | L2 | L3 | default | linear |
|---|---|---|---|---|---|---|
| smd_machine-1-2 | 0.414 | 0.253 (+39.0 %)* | 0.322 (+22.4 %) | 0.356 (+14.0 %) | 0.104 (+75.0 %)* | **0.625 (-50.8 %)** |
| smd_machine-1-3 | 0.150 | 0.058 (+61.3 %)* | **0.450 (-200.0 %)** | 0.019 (+87.6 %) | **0.323 (-115.3 %)** | 0.057 (+62.1 %)* |
| smd_machine-1-4 | 0.738 | 0.101 (+86.3 %)* | **0.744 (-0.8 %)** | **0.808 (-9.5 %)** | 0.322 (+56.3 %) | 0.418 (+43.3 %)* |
| smd_machine-1-5 | 0.537 | 0.007 (+98.7 %)* | **0.595 (-10.9 %)** | **0.535 (+0.3 %)** | 0.148 (+72.4 %) | 0.439 (+18.2 %)* |
| smd_machine-1-6 | 0.999 | 0.729 (+27.0 %)* | **0.999 (-0.0 %)** | **0.999 (-0.0 %)*** | **0.994 (+0.5 %)*** | **0.999 (-0.0 %)** |
| smd_machine-1-7 (no events) | – | –† | –† | – | – | –† |
| smd_machine-1-8 (few events) | 0.097 | 0.002 (+97.5 %)* | 0.003 (+96.5 %) | **0.095 (+2.9 %)†** | **0.125 (-28.3 %)*** | **0.459 (-370.8 %)†** |
| smd_machine-2-1 | 0.184 | 0.148 (+19.5 %)* | **0.168 (+9.0 %)** | 0.097 (+47.2 %)* | 0.140 (+24.0 %) | 0.156 (+15.5 %)* |
| smd_machine-2-2 | 0.601 | 0.141 (+76.4 %)* | 0.359 (+40.2 %)* | 0.287 (+52.1 %) | 0.427 (+28.8 %) | 0.440 (+26.7 %)* |
| smd_machine-2-3 (few events) | 0.002 | **0.801 (-32046.3 %)*** | 0.001 (+64.9 %)* | 0.001 (+64.8 %) | 0.001 (+43.5 %)* | 0.001 (+66.0 %)* |
| smd_machine-2-4 | 0.610 | 0.247 (+59.6 %) | 0.090 (+85.3 %)† | **0.610 (+0.0 %)** | 0.200 (+67.2 %)† | 0.396 (+35.0 %) |
| smd_machine-2-5 | 0.403 | 0.059 (+85.3 %)* | **0.381 (+5.4 %)** | **0.403 (+0.0 %)** | 0.097 (+75.8 %)* | 0.310 (+23.1 %) |
| smd_machine-2-6 | 0.744 | 0.401 (+46.0 %)* | **0.909 (-22.3 %)** | **0.922 (-24.0 %)†** | 0.258 (+65.3 %)* | 0.666 (+10.5 %) |
| smd_machine-2-7 | 0.039 | 0.022 (+43.6 %)* | **0.050 (-28.3 %)** | 0.008 (+79.6 %)* | 0.003 (+91.3 %) | **0.122 (-215.3 %)** |
| smd_machine-2-8 (no events) | – | –† | –† | – | –* | –† |
| smd_machine-2-9 (few events) | 0.435 | 0.034 (+92.1 %)* | 0.069 (+84.2 %) | 0.008 (+98.1 %) | 0.003 (+99.4 %) | 0.204 (+53.2 %) |
| smd_machine-3-1 | 0.016 | **0.067 (-322.7 %)*** | **0.779 (-4807.1 %)†** | **0.016 (-2.3 %)†** | **0.029 (-82.9 %)†** | **0.904 (-5591.0 %)†** |
| smd_machine-3-10 | 0.901 | 0.491 (+45.5 %)† | **0.979 (-8.7 %)†** | **0.947 (-5.1 %)†** | **0.852 (+5.5 %)†** | **0.991 (-10.0 %)†** |
| smd_machine-3-11 | 0.328 | 0.036 (+89.2 %)* | **0.460 (-40.4 %)** | **0.328 (+0.0 %)** | **0.477 (-45.5 %)** | **0.567 (-72.9 %)** |
| smd_machine-3-2 (few events) | 0.017 | **0.113 (-560.2 %)*** | **0.512 (-2905.7 %)†** | **0.107 (-530.3 %)** | 0.008 (+55.5 %)* | 0.001 (+91.3 %)* |
| smd_machine-3-3 | 0.093 | 0.033 (+64.2 %)* | **0.321 (-246.3 %)** | **0.094 (-1.1 %)** | 0.013 (+86.3 %) | **0.308 (-232.3 %)*** |
| smd_machine-3-4 (no events) | – | –* | – | – | –* | – |
| smd_machine-3-5 (no events) | – | –* | – | – | –† | –† |
| smd_machine-3-6 | 0.751 | 0.218 (+70.9 %)* | **0.718 (+4.4 %)†** | 0.584 (+22.3 %)* | 0.089 (+88.2 %)† | **0.694 (+7.6 %)†** |
| smd_machine-3-7 (few events) | 0.001 | **0.041 (-2726.8 %)** | **0.430 (-29322.9 %)** | 0.001 (+17.6 %)* | **0.055 (-3628.5 %)** | **0.084 (-5614.8 %)** |
| smd_machine-3-8 | 0.002 | **0.143 (-6085.4 %)*** | **0.003 (-28.9 %)†** | **0.002 (+0.5 %)†** | **0.005 (-95.1 %)†** | **0.003 (-10.1 %)** |
| smd_machine-3-9 | 0.933 | 0.036 (+96.1 %)* | **0.966 (-3.5 %)** | 0.026 (+97.3 %)* | 0.023 (+97.5 %)* | 0.784 (+16.0 %)* |

**Statement overlap** between the carried statements (as they are on the target) and the target's own L0 statements: literals (variable, transformation, polarity) and whole statements; *carried / source* = the source's literals that exist on the target; *unused weights* = source statements that lost every literal.

| target | source | literals carried / source | shared with L0 | L0 literals | Jaccard literals | Jaccard statements | unused weights |
|---|---|---|---|---|---|---|---|
| smd_machine-1-2 | smd_machine-1-1 | 16 / 16 | 3 | 15 | 0.11 | 0.04 | 0 |
| smd_machine-1-3 | smd_machine-1-1 | 16 / 16 | 4 | 14 | 0.15 | 0.09 | 0 |
| smd_machine-1-4 | smd_machine-1-1 | 16 / 16 | 2 | 13 | 0.07 | 0.10 | 0 |
| smd_machine-1-5 | smd_machine-1-1 | 16 / 16 | 5 | 13 | 0.21 | 0.05 | 0 |
| smd_machine-1-6 | smd_machine-1-1 | 16 / 16 | 2 | 16 | 0.07 | 0.00 | 0 |
| smd_machine-1-7 | smd_machine-1-1 | 16 / 16 | 6 | 20 | 0.20 | 0.12 | 0 |
| smd_machine-1-8 | smd_machine-1-1 | 16 / 16 | 4 | 15 | 0.15 | 0.05 | 0 |
| smd_machine-2-1 | smd_machine-1-1 | 16 / 16 | 4 | 15 | 0.15 | 0.05 | 0 |
| smd_machine-2-2 | smd_machine-1-1 | 16 / 16 | 6 | 15 | 0.24 | 0.14 | 0 |
| smd_machine-2-3 | smd_machine-1-1 | 16 / 16 | 3 | 17 | 0.10 | 0.00 | 0 |
| smd_machine-2-4 | smd_machine-1-1 | 16 / 16 | 3 | 15 | 0.11 | 0.00 | 0 |
| smd_machine-2-5 | smd_machine-1-1 | 16 / 16 | 5 | 23 | 0.15 | 0.07 | 0 |
| smd_machine-2-6 | smd_machine-1-1 | 16 / 16 | 1 | 18 | 0.03 | 0.04 | 0 |
| smd_machine-2-7 | smd_machine-1-1 | 16 / 16 | 5 | 17 | 0.18 | 0.13 | 0 |
| smd_machine-2-8 | smd_machine-1-1 | 16 / 16 | 3 | 14 | 0.11 | 0.09 | 0 |
| smd_machine-2-9 | smd_machine-1-1 | 16 / 16 | 3 | 18 | 0.10 | 0.04 | 0 |
| smd_machine-3-1 | smd_machine-1-1 | 16 / 16 | 1 | 15 | 0.03 | 0.00 | 0 |
| smd_machine-3-10 | smd_machine-1-1 | 15 / 16 | 2 | 12 | 0.08 | 0.06 | 1 |
| smd_machine-3-11 | smd_machine-1-1 | 15 / 16 | 8 | 16 | 0.35 | 0.17 | 0 |
| smd_machine-3-2 | smd_machine-1-1 | 16 / 16 | 4 | 15 | 0.15 | 0.05 | 0 |
| smd_machine-3-3 | smd_machine-1-1 | 16 / 16 | 2 | 17 | 0.06 | 0.00 | 0 |
| smd_machine-3-4 | smd_machine-1-1 | 16 / 16 | 4 | 18 | 0.13 | 0.04 | 0 |
| smd_machine-3-5 | smd_machine-1-1 | 15 / 16 | 2 | 16 | 0.07 | 0.00 | 1 |
| smd_machine-3-6 | smd_machine-1-1 | 16 / 16 | 4 | 15 | 0.15 | 0.09 | 0 |
| smd_machine-3-7 | smd_machine-1-1 | 16 / 16 | 2 | 15 | 0.07 | 0.00 | 0 |
| smd_machine-3-8 | smd_machine-1-1 | 16 / 16 | 7 | 13 | 0.32 | 0.20 | 0 |
| smd_machine-3-9 | smd_machine-1-1 | 16 / 16 | 2 | 17 | 0.06 | 0.00 | 0 |

## weather

Primary metric rmse (lower is better). Each cell: the set-up's value on the target's hold-out and, in brackets, how much worse than L0 in % of L0 (negative = better). **Bold** = within 10 % of L0 (the pre-registered rule); `*` = significantly worse than L0 (the 95 % block-bootstrap interval of the loss difference lies above zero), `†` = significantly better. For anomaly tasks the paired tests are on the log loss (PR-AUC has no pointwise form), so a mark can disagree with the PR-AUC.

| target | L0 | L1 | L2 | L3 | default | linear |
|---|---|---|---|---|---|---|
| beijing_change_Changping | 2.653 | **2.806 (+5.8 %)*** | **2.661 (+0.3 %)*** | **2.607 (-1.7 %)†** | **2.704 (+1.9 %)*** | **2.314 (-12.8 %)†** |
| beijing_change_Dingling | 2.662 | **2.775 (+4.3 %)*** | **2.671 (+0.4 %)*** | **2.622 (-1.5 %)†** | **2.684 (+0.8 %)** | **2.349 (-11.7 %)†** |
| beijing_change_Dongsi | 2.635 | **2.707 (+2.7 %)*** | **2.638 (+0.1 %)** | **2.569 (-2.5 %)†** | **2.688 (+2.0 %)*** | **2.327 (-11.7 %)†** |
| beijing_change_Guanyuan | 2.696 | **2.693 (-0.1 %)** | **2.696 (+0.0 %)** | **2.618 (-2.9 %)†** | **2.708 (+0.5 %)** | **2.429 (-9.9 %)†** |
| beijing_change_Gucheng | 2.808 | **2.852 (+1.5 %)*** | **2.797 (-0.4 %)** | **2.755 (-1.9 %)†** | **2.829 (+0.7 %)** | **2.503 (-10.9 %)†** |
| beijing_change_Huairou | 3.037 | **2.981 (-1.8 %)†** | **3.027 (-0.3 %)** | **3.037 (+0.0 %)** | **3.148 (+3.6 %)*** | **2.611 (-14.0 %)†** |
| beijing_change_Nongzhanguan | 2.621 | **2.692 (+2.7 %)*** | **2.624 (+0.1 %)** | **2.571 (-1.9 %)†** | **2.678 (+2.1 %)*** | **2.337 (-10.9 %)†** |
| beijing_change_Shunyi | 2.633 | **2.639 (+0.2 %)** | **2.631 (-0.1 %)** | **2.571 (-2.4 %)†** | **2.681 (+1.8 %)*** | **2.290 (-13.0 %)†** |
| beijing_change_Tiantan | 2.633 | **2.785 (+5.8 %)*** | **2.637 (+0.2 %)** | **2.586 (-1.8 %)†** | **2.686 (+2.0 %)*** | **2.331 (-11.4 %)†** |
| beijing_change_Wanliu | 3.003 | **3.014 (+0.4 %)** | **3.011 (+0.3 %)** | **3.003 (+0.0 %)** | **3.113 (+3.7 %)*** | **2.634 (-12.3 %)†** |
| beijing_change_Wanshouxigong | 2.642 | **2.709 (+2.5 %)*** | **2.642 (+0.0 %)** | **2.574 (-2.6 %)†** | **2.699 (+2.2 %)*** | **2.401 (-9.1 %)†** |
| beijing_frost_Changping | 0.168 | **0.127 (-24.3 %)†** | **0.136 (-19.1 %)†** | **0.168 (+0.0 %)** | **0.173 (+3.2 %)** | **0.133 (-20.7 %)†** |
| beijing_frost_Dingling | 0.172 | **0.127 (-25.9 %)†** | **0.136 (-20.6 %)†** | **0.172 (+0.0 %)** | **0.173 (+1.0 %)** | **0.134 (-22.2 %)†** |
| beijing_frost_Dongsi | 0.117 | **0.126 (+7.5 %)** | **0.117 (+0.0 %)** | **0.128 (+8.9 %)** | **0.129 (+9.7 %)** | 0.134 (+14.0 %) |
| beijing_frost_Guanyuan | 0.126 | **0.125 (-0.3 %)†** | **0.126 (+0.0 %)** | **0.122 (-2.5 %)†** | **0.128 (+1.7 %)** | **0.122 (-2.7 %)** |
| beijing_frost_Gucheng | 0.120 | **0.113 (-6.2 %)** | **0.119 (-0.6 %)** | **0.120 (+0.0 %)** | **0.121 (+1.0 %)** | **0.122 (+1.6 %)** |
| beijing_frost_Huairou | 0.079 | 0.171 (+117.0 %)* | **0.080 (+1.1 %)** | **0.079 (+0.8 %)*** | **0.079 (+0.4 %)** | **0.074 (-5.5 %)** |
| beijing_frost_Nongzhanguan | 0.126 | **0.128 (+1.9 %)** | **0.126 (+0.0 %)** | **0.125 (-0.6 %)** | **0.130 (+2.9 %)** | **0.122 (-3.1 %)** |
| beijing_frost_Shunyi | 0.116 | **0.111 (-4.0 %)** | **0.116 (+0.0 %)** | **0.114 (-1.6 %)** | **0.109 (-5.3 %)** | **0.102 (-11.6 %)** |
| beijing_frost_Tiantan | 0.127 | **0.128 (+1.2 %)** | **0.127 (+0.0 %)** | **0.125 (-1.7 %)** | **0.129 (+2.0 %)** | **0.125 (-1.1 %)** |
| beijing_frost_Wanliu | 0.117 | **0.108 (-8.0 %)†** | **0.117 (+0.0 %)** | **0.117 (-0.1 %)** | **0.116 (-0.5 %)** | **0.118 (+0.7 %)** |
| beijing_frost_Wanshouxigong | 0.125 | **0.129 (+2.6 %)** | **0.125 (+0.0 %)** | **0.126 (+0.2 %)** | **0.130 (+3.7 %)** | **0.121 (-3.4 %)** |

**Statement overlap** between the carried statements (as they are on the target) and the target's own L0 statements: literals (variable, transformation, polarity) and whole statements; *carried / source* = the source's literals that exist on the target; *unused weights* = source statements that lost every literal.

| target | source | literals carried / source | shared with L0 | L0 literals | Jaccard literals | Jaccard statements | unused weights |
|---|---|---|---|---|---|---|---|
| beijing_change_Changping | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Dingling | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Dongsi | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Guanyuan | beijing_change_Aotizhongxin | 9 / 9 | 9 | 9 | 1.00 | 1.00 | 0 |
| beijing_change_Gucheng | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Huairou | beijing_change_Aotizhongxin | 9 / 9 | 8 | 9 | 0.80 | 0.71 | 0 |
| beijing_change_Nongzhanguan | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Shunyi | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Tiantan | beijing_change_Aotizhongxin | 9 / 9 | 7 | 10 | 0.58 | 0.50 | 0 |
| beijing_change_Wanliu | beijing_change_Aotizhongxin | 9 / 9 | 7 | 9 | 0.64 | 0.71 | 0 |
| beijing_change_Wanshouxigong | beijing_change_Aotizhongxin | 9 / 9 | 9 | 9 | 1.00 | 1.00 | 0 |
| beijing_frost_Changping | beijing_frost_Aotizhongxin | 8 / 8 | 5 | 7 | 0.50 | 0.50 | 0 |
| beijing_frost_Dingling | beijing_frost_Aotizhongxin | 8 / 8 | 5 | 7 | 0.50 | 0.50 | 0 |
| beijing_frost_Dongsi | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |
| beijing_frost_Guanyuan | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |
| beijing_frost_Gucheng | beijing_frost_Aotizhongxin | 8 / 8 | 6 | 8 | 0.60 | 0.71 | 0 |
| beijing_frost_Huairou | beijing_frost_Aotizhongxin | 8 / 8 | 7 | 10 | 0.64 | 0.50 | 0 |
| beijing_frost_Nongzhanguan | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |
| beijing_frost_Shunyi | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |
| beijing_frost_Tiantan | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |
| beijing_frost_Wanliu | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |
| beijing_frost_Wanshouxigong | beijing_frost_Aotizhongxin | 8 / 8 | 8 | 8 | 1.00 | 1.00 | 0 |

## energy

Primary metric rmse (lower is better). Each cell: the set-up's value on the target's hold-out and, in brackets, how much worse than L0 in % of L0 (negative = better). **Bold** = within 10 % of L0 (the pre-registered rule); `*` = significantly worse than L0 (the 95 % block-bootstrap interval of the loss difference lies above zero), `†` = significantly better. For anomaly tasks the paired tests are on the log loss (PR-AUC has no pointwise form), so a mark can disagree with the PR-AUC.

| target | L0 | L1 | L2 | L3 | default | linear |
|---|---|---|---|---|---|---|
| etth2_change | 4.023 | 5.599 (+39.2 %)* | **4.076 (+1.3 %)*** | **3.944 (-2.0 %)†** | **4.094 (+1.8 %)** | **4.011 (-0.3 %)** |
| etth2_rise | 0.230 | 0.361 (+56.6 %)* | 0.305 (+32.3 %)* | **0.230 (+0.0 %)** | **0.243 (+5.6 %)*** | **0.217 (-5.7 %)†** |
| ettm2_change | 4.040 | 5.591 (+38.4 %)* | **4.085 (+1.1 %)*** | **3.904 (-3.4 %)†** | **4.095 (+1.4 %)** | **4.008 (-0.8 %)** |
| ettm2_rise | 0.232 | 0.359 (+54.9 %)* | 0.306 (+31.8 %)* | **0.219 (-5.4 %)†** | **0.245 (+5.6 %)*** | **0.218 (-6.2 %)†** |

**Statement overlap** between the carried statements (as they are on the target) and the target's own L0 statements: literals (variable, transformation, polarity) and whole statements; *carried / source* = the source's literals that exist on the target; *unused weights* = source statements that lost every literal.

| target | source | literals carried / source | shared with L0 | L0 literals | Jaccard literals | Jaccard statements | unused weights |
|---|---|---|---|---|---|---|---|
| etth2_change | etth1_change | 7 / 7 | 2 | 8 | 0.15 | 0.25 | 0 |
| etth2_rise | etth1_rise | 7 / 7 | 1 | 7 | 0.08 | 0.11 | 0 |
| ettm2_change | ettm1_change | 7 / 7 | 2 | 8 | 0.15 | 0.25 | 0 |
| ettm2_rise | ettm1_rise | 8 / 8 | 1 | 8 | 0.07 | 0.11 | 0 |

## industrial

Primary metric pr_auc (higher is better). Each cell: the set-up's value on the target's hold-out and, in brackets, how much worse than L0 in % of L0 (negative = better). **Bold** = within 10 % of L0 (the pre-registered rule); `*` = significantly worse than L0 (the 95 % block-bootstrap interval of the loss difference lies above zero), `†` = significantly better. For anomaly tasks the paired tests are on the log loss (PR-AUC has no pointwise form), so a mark can disagree with the PR-AUC.

| target | L0 | L1 (valve1) | L1 (valve2) | L2 (valve1) | L2 (valve2) | L3 | default | linear |
|---|---|---|---|---|---|---|---|---|
| skab_other | 0.321 | 0.212 (+34.1 %)* | 0.211 (+34.4 %)* | 0.237 (+26.2 %) | 0.251 (+22.0 %) | **0.321 (+0.0 %)** | **0.306 (+4.8 %)** | **0.390 (-21.3 %)** |
| skab_valve2 | 0.937 | **0.957 (-2.1 %)*** |  | **0.922 (+1.6 %)** |  | **0.920 (+1.8 %)** | **0.938 (-0.1 %)** | **0.917 (+2.1 %)** |

**Statement overlap** between the carried statements (as they are on the target) and the target's own L0 statements: literals (variable, transformation, polarity) and whole statements; *carried / source* = the source's literals that exist on the target; *unused weights* = source statements that lost every literal.

| target | source | literals carried / source | shared with L0 | L0 literals | Jaccard literals | Jaccard statements | unused weights |
|---|---|---|---|---|---|---|---|
| skab_other | skab_valve1 | 5 / 5 | 2 | 5 | 0.25 | 0.00 | 0 |
| skab_other | skab_valve2 | 7 / 7 | 3 | 5 | 0.33 | 0.14 | 0 |
| skab_valve2 | skab_valve1 | 5 / 5 | 3 | 7 | 0.33 | 0.14 | 0 |
