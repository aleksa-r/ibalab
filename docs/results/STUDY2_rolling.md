# Study 2: the three hold-out windows

Written by `scripts/transfer_report.py`. The hold-out of each target cut into three consecutive windows, each trained on everything before it. *within 10 %* counts the windows in which the set-up is within 10 % of L0's primary metric in that window; *beats default* and *beats linear* the windows in which it is better than the default IBA model and the linear model. A window without an anomalous (or a frosty) row says nothing about a classifier and is left blank.

## smd_machine-1-2 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.9176 | 0.0531 | 0.5784 | 0.5163 | 0.4356 |  | 2/3 | 0/3 |
| L1_frozen | 0.6295 | 0.0816 | 0.3581 | 0.3564 | 0.2739 | 1/3 | 2/3 | 0/3 |
| L2_refit | 0.7370 | 0.0818 | 0.4758 | 0.4315 | 0.3299 | 1/3 | 3/3 | 0/3 |
| L3_tuned | 0.7564 | 0.1210 | 0.8779 | 0.5851 | 0.4065 | 2/3 | 3/3 | 1/3 |
| default_iba | 0.6768 | 0.0608 | 0.0186 | 0.2520 | 0.3685 | 1/3 |  | 0/3 |
| raw_linear | 0.9811 | 0.5940 | 0.8744 | 0.8165 | 0.1999 | 3/3 | 3/3 |  |

## smd_machine-1-3 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.5748 | 0.5748 |  |  | 1/1 | 1/1 |
| L1_frozen |  |  | 0.0874 | 0.0874 |  | 0/1 | 0/1 | 0/1 |
| L2_refit |  |  | 0.5574 | 0.5574 |  | 1/1 | 1/1 | 1/1 |
| L3_tuned |  |  | 0.6477 | 0.6477 |  | 1/1 | 1/1 | 1/1 |
| default_iba |  |  | 0.3784 | 0.3784 |  | 0/1 |  | 1/1 |
| raw_linear |  |  | 0.1179 | 0.1179 |  | 0/1 | 0/1 |  |

## smd_machine-1-4 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.7370 |  | 0.8924 | 0.8147 | 0.1098 |  | 2/2 | 1/2 |
| L1_frozen | 0.8476 |  | 0.0622 | 0.4549 | 0.5554 | 1/2 | 1/2 | 0/2 |
| L2_refit | 0.9241 |  | 0.8323 | 0.8782 | 0.0649 | 2/2 | 2/2 | 2/2 |
| L3_tuned | 0.7147 |  | 0.8696 | 0.7922 | 0.1095 | 2/2 | 2/2 | 1/2 |
| default_iba | 0.5586 |  | 0.3313 | 0.4449 | 0.1607 | 0/2 |  | 1/2 |
| raw_linear | 0.8496 |  | 0.3297 | 0.5897 | 0.3676 | 1/2 | 1/2 |  |

## smd_machine-1-5 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.7334 | 0.2817 |  | 0.5075 | 0.3194 |  | 2/2 | 2/2 |
| L1_frozen | 0.0260 | 0.0027 |  | 0.0143 | 0.0165 | 0/2 | 0/2 | 0/2 |
| L2_refit | 0.7405 | 0.2676 |  | 0.5040 | 0.3344 | 2/2 | 2/2 | 2/2 |
| L3_tuned | 0.7335 | 0.2817 |  | 0.5076 | 0.3195 | 2/2 | 2/2 | 2/2 |
| default_iba | 0.1534 | 0.0777 |  | 0.1155 | 0.0536 | 0/2 |  | 1/2 |
| raw_linear | 0.6058 | 0.0067 |  | 0.3063 | 0.4237 | 0/2 | 1/2 |  |

## smd_machine-1-6 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.9986 |  | 0.9986 |  |  | 1/1 | 0/1 |
| L1_frozen |  | 0.7336 |  | 0.7336 |  | 0/1 | 0/1 | 0/1 |
| L2_refit |  | 0.9972 |  | 0.9972 |  | 1/1 | 1/1 | 0/1 |
| L3_tuned |  | 0.9946 |  | 0.9946 |  | 1/1 | 0/1 | 0/1 |
| default_iba |  | 0.9949 |  | 0.9949 |  | 1/1 |  | 0/1 |
| raw_linear |  | 0.9996 |  | 0.9996 |  | 1/1 | 1/1 |  |

## smd_machine-1-7 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  |  |  |  |  | 0/0 | 0/0 |
| L1_frozen |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L2_refit |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L3_tuned |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| default_iba |  |  |  |  |  | 0/0 |  | 0/0 |
| raw_linear |  |  |  |  |  | 0/0 | 0/0 |  |

## smd_machine-1-8 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.0897 | 0.0897 |  |  | 0/1 | 0/1 |
| L1_frozen |  |  | 0.0042 | 0.0042 |  | 0/1 | 0/1 | 0/1 |
| L2_refit |  |  | 0.0079 | 0.0079 |  | 0/1 | 0/1 | 0/1 |
| L3_tuned |  |  | 0.0858 | 0.0858 |  | 1/1 | 0/1 | 0/1 |
| default_iba |  |  | 0.1250 | 0.1250 |  | 1/1 |  | 0/1 |
| raw_linear |  |  | 0.4477 | 0.4477 |  | 1/1 | 1/1 |  |

## smd_machine-2-1 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.0565 |  | 0.5552 | 0.3059 | 0.3526 |  | 2/2 | 1/2 |
| L1_frozen | 0.1256 |  | 0.3406 | 0.2331 | 0.1520 | 1/2 | 2/2 | 1/2 |
| L2_refit | 0.1815 |  | 0.3261 | 0.2538 | 0.1022 | 1/2 | 1/2 | 1/2 |
| L3_tuned | 0.0373 |  | 0.3872 | 0.2122 | 0.2475 | 0/2 | 2/2 | 0/2 |
| default_iba | 0.0278 |  | 0.3381 | 0.1830 | 0.2194 | 0/2 |  | 0/2 |
| raw_linear | 0.0994 |  | 0.4483 | 0.2738 | 0.2467 | 1/2 | 2/2 |  |

## smd_machine-2-2 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.2779 | 0.0124 | 0.5576 | 0.2826 | 0.2726 |  | 2/3 | 1/3 |
| L1_frozen | 0.1032 | 0.1500 | 0.2490 | 0.1674 | 0.0745 | 1/3 | 2/3 | 1/3 |
| L2_refit | 0.4960 | 0.0120 | 0.4671 | 0.3250 | 0.2715 | 2/3 | 1/3 | 2/3 |
| L3_tuned | 0.0134 | 0.0181 | 0.4777 | 0.1697 | 0.2667 | 1/3 | 2/3 | 1/3 |
| default_iba | 0.0133 | 0.0152 | 0.5219 | 0.1835 | 0.2931 | 2/3 |  | 1/3 |
| raw_linear | 0.4877 | 0.0119 | 0.5790 | 0.3595 | 0.3045 | 3/3 | 2/3 |  |

## smd_machine-2-3 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.0057 |  |  | 0.0057 |  |  | 1/1 | 1/1 |
| L1_frozen | 0.8017 |  |  | 0.8017 |  | 1/1 | 1/1 | 1/1 |
| L2_refit | 0.0027 |  |  | 0.0027 |  | 0/1 | 0/1 | 1/1 |
| L3_tuned | 0.0027 |  |  | 0.0027 |  | 0/1 | 0/1 | 1/1 |
| default_iba | 0.0042 |  |  | 0.0042 |  | 0/1 |  | 1/1 |
| raw_linear | 0.0025 |  |  | 0.0025 |  | 0/1 | 0/1 |  |

## smd_machine-2-4 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.6748 | 0.7107 |  | 0.6928 | 0.0254 |  | 2/2 | 2/2 |
| L1_frozen | 0.3408 | 0.2010 |  | 0.2709 | 0.0989 | 0/2 | 2/2 | 0/2 |
| L2_refit | 0.1585 | 0.0486 |  | 0.1035 | 0.0777 | 0/2 | 0/2 | 0/2 |
| L3_tuned | 0.6748 | 0.7107 |  | 0.6928 | 0.0254 | 2/2 | 2/2 | 2/2 |
| default_iba | 0.2058 | 0.1567 |  | 0.1813 | 0.0347 | 0/2 |  | 0/2 |
| raw_linear | 0.4096 | 0.4589 |  | 0.4342 | 0.0348 | 0/2 | 2/2 |  |

## smd_machine-2-5 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.5842 | 0.4594 | 0.3830 | 0.4755 | 0.1016 |  | 3/3 | 2/3 |
| L1_frozen | 0.1516 | 0.0788 | 0.0375 | 0.0893 | 0.0577 | 0/3 | 1/3 | 0/3 |
| L2_refit | 0.2345 | 0.0620 | 0.6294 | 0.3086 | 0.2909 | 1/3 | 2/3 | 1/3 |
| L3_tuned | 0.5842 | 0.4594 | 0.3830 | 0.4755 | 0.1016 | 3/3 | 3/3 | 2/3 |
| default_iba | 0.2157 | 0.2021 | 0.0177 | 0.1452 | 0.1106 | 0/3 |  | 0/3 |
| raw_linear | 0.5797 | 0.7786 | 0.0993 | 0.4859 | 0.3493 | 2/3 | 3/3 |  |

## smd_machine-2-6 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.7885 | 0.7885 |  |  | 1/1 | 1/1 |
| L1_frozen |  |  | 0.5437 | 0.5437 |  | 0/1 | 1/1 | 0/1 |
| L2_refit |  |  | 0.9177 | 0.9177 |  | 1/1 | 1/1 | 1/1 |
| L3_tuned |  |  | 0.9184 | 0.9184 |  | 1/1 | 1/1 | 1/1 |
| default_iba |  |  | 0.4357 | 0.4357 |  | 0/1 |  | 0/1 |
| raw_linear |  |  | 0.6973 | 0.6973 |  | 0/1 | 1/1 |  |

## smd_machine-2-7 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.1059 | 0.1173 | 0.0024 | 0.0752 | 0.0633 |  | 2/3 | 0/3 |
| L1_frozen | 0.0251 | 0.0455 | 0.0337 | 0.0348 | 0.0103 | 1/3 | 3/3 | 0/3 |
| L2_refit | 0.0762 | 0.0976 | 0.0024 | 0.0587 | 0.0499 | 1/3 | 2/3 | 0/3 |
| L3_tuned | 0.0344 | 0.0590 | 0.0027 | 0.0320 | 0.0283 | 1/3 | 3/3 | 0/3 |
| default_iba | 0.0034 | 0.0042 | 0.0025 | 0.0034 | 0.0008 | 1/3 |  | 0/3 |
| raw_linear | 0.6057 | 0.7667 | 0.0493 | 0.4739 | 0.3764 | 3/3 | 3/3 |  |

## smd_machine-2-8 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  |  |  |  |  | 0/0 | 0/0 |
| L1_frozen |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L2_refit |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L3_tuned |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| default_iba |  |  |  |  |  | 0/0 |  | 0/0 |
| raw_linear |  |  |  |  |  | 0/0 | 0/0 |  |

## smd_machine-2-9 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.6677 | 0.5008 | 0.5057 | 0.5581 | 0.0950 |  | 3/3 | 3/3 |
| L1_frozen | 0.0789 | 0.0173 | 0.0360 | 0.0441 | 0.0316 | 0/3 | 3/3 | 1/3 |
| L2_refit | 0.0829 | 0.0381 | 0.0570 | 0.0593 | 0.0225 | 0/3 | 3/3 | 1/3 |
| L3_tuned | 0.3381 | 0.0020 | 0.0014 | 0.1138 | 0.1942 | 0/3 | 3/3 | 0/3 |
| default_iba | 0.0079 | 0.0014 | 0.0014 | 0.0036 | 0.0038 | 0/3 |  | 0/3 |
| raw_linear | 0.4884 | 0.0114 | 0.1167 | 0.2055 | 0.2506 | 0/3 | 3/3 |  |

## smd_machine-3-1 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.7982 | 0.7982 |  |  | 1/1 | 0/1 |
| L1_frozen |  |  | 0.1370 | 0.1370 |  | 0/1 | 1/1 | 0/1 |
| L2_refit |  |  | 0.8027 | 0.8027 |  | 1/1 | 1/1 | 0/1 |
| L3_tuned |  |  | 0.0970 | 0.0970 |  | 0/1 | 1/1 | 0/1 |
| default_iba |  |  | 0.0871 | 0.0871 |  | 0/1 |  | 0/1 |
| raw_linear |  |  | 0.9059 | 0.9059 |  | 1/1 | 1/1 |  |

## smd_machine-3-10 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.9668 |  | 0.9668 |  |  | 1/1 | 0/1 |
| L1_frozen |  | 0.6954 |  | 0.6954 |  | 0/1 | 0/1 | 0/1 |
| L2_refit |  | 0.9904 |  | 0.9904 |  | 1/1 | 1/1 | 0/1 |
| L3_tuned |  | 0.8538 |  | 0.8538 |  | 0/1 | 0/1 | 0/1 |
| default_iba |  | 0.9141 |  | 0.9141 |  | 1/1 |  | 0/1 |
| raw_linear |  | 0.9931 |  | 0.9931 |  | 1/1 | 1/1 |  |

## smd_machine-3-11 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.4876 | 0.4876 |  |  | 0/1 | 0/1 |
| L1_frozen |  |  | 0.1031 | 0.1031 |  | 0/1 | 0/1 | 0/1 |
| L2_refit |  |  | 0.4814 | 0.4814 |  | 1/1 | 0/1 | 0/1 |
| L3_tuned |  |  | 0.4598 | 0.4598 |  | 1/1 | 0/1 | 0/1 |
| default_iba |  |  | 0.5099 | 0.5099 |  | 1/1 |  | 0/1 |
| raw_linear |  |  | 0.5943 | 0.5943 |  | 1/1 | 1/1 |  |

## smd_machine-3-2 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.0457 |  | 0.0027 | 0.0242 | 0.0304 |  | 2/2 | 2/2 |
| L1_frozen | 0.1176 |  | 0.1000 | 0.1088 | 0.0125 | 2/2 | 2/2 | 2/2 |
| L2_refit | 0.5337 |  | 0.0814 | 0.3075 | 0.3198 | 2/2 | 2/2 | 2/2 |
| L3_tuned | 0.0981 |  | 0.0040 | 0.0511 | 0.0665 | 2/2 | 2/2 | 2/2 |
| default_iba | 0.0309 |  | 0.0018 | 0.0164 | 0.0206 | 0/2 |  | 1/2 |
| raw_linear | 0.0030 |  | 0.0024 | 0.0027 | 0.0004 | 0/2 | 1/2 |  |

## smd_machine-3-3 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.1739 | 0.1008 | 0.1557 | 0.1435 | 0.0381 |  | 3/3 | 0/3 |
| L1_frozen | 0.0421 | 0.1538 | 0.0398 | 0.0785 | 0.0652 | 1/3 | 3/3 | 0/3 |
| L2_refit | 0.1730 | 0.0842 | 0.6747 | 0.3107 | 0.3184 | 2/3 | 3/3 | 1/3 |
| L3_tuned | 0.0321 | 0.0732 | 0.1506 | 0.0853 | 0.0602 | 1/3 | 3/3 | 0/3 |
| default_iba | 0.0190 | 0.0267 | 0.0109 | 0.0189 | 0.0079 | 0/3 |  | 0/3 |
| raw_linear | 0.2902 | 0.2652 | 0.4084 | 0.3213 | 0.0765 | 3/3 | 3/3 |  |

## smd_machine-3-4 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  |  |  |  |  | 0/0 | 0/0 |
| L1_frozen |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L2_refit |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L3_tuned |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| default_iba |  |  |  |  |  | 0/0 |  | 0/0 |
| raw_linear |  |  |  |  |  | 0/0 | 0/0 |  |

## smd_machine-3-5 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  |  |  |  |  | 0/0 | 0/0 |
| L1_frozen |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L2_refit |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| L3_tuned |  |  |  |  |  | 0/0 | 0/0 | 0/0 |
| default_iba |  |  |  |  |  | 0/0 |  | 0/0 |
| raw_linear |  |  |  |  |  | 0/0 | 0/0 |  |

## smd_machine-3-6 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.0081 | 0.0567 | 0.9095 | 0.3247 | 0.5070 |  | 1/3 | 2/3 |
| L1_frozen | 0.1065 | 0.4192 | 0.2594 | 0.2617 | 0.1564 | 2/3 | 1/3 | 1/3 |
| L2_refit | 0.0031 | 0.0421 | 0.8993 | 0.3148 | 0.5066 | 1/3 | 1/3 | 2/3 |
| L3_tuned | 0.0050 | 0.0597 | 0.9179 | 0.3276 | 0.5120 | 2/3 | 1/3 | 2/3 |
| default_iba | 0.1750 | 0.4557 | 0.2070 | 0.2792 | 0.1536 | 2/3 |  | 2/3 |
| raw_linear | 0.0014 | 0.4372 | 0.7357 | 0.3915 | 0.3693 | 1/3 | 1/3 |  |

## smd_machine-3-7 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.0038 |  |  | 0.0038 |  |  | 0/1 | 0/1 |
| L1_frozen | 0.0956 |  |  | 0.0956 |  | 1/1 | 1/1 | 1/1 |
| L2_refit | 0.4314 |  |  | 0.4314 |  | 1/1 | 1/1 | 1/1 |
| L3_tuned | 0.0035 |  |  | 0.0035 |  | 1/1 | 0/1 | 0/1 |
| default_iba | 0.0564 |  |  | 0.0564 |  | 1/1 |  | 0/1 |
| raw_linear | 0.0843 |  |  | 0.0843 |  | 1/1 | 1/1 |  |

## smd_machine-3-8 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.0086 | 0.0086 |  |  | 0/1 | 0/1 |
| L1_frozen |  |  | 0.2249 | 0.2249 |  | 1/1 | 1/1 | 1/1 |
| L2_refit |  |  | 0.0121 | 0.0121 |  | 1/1 | 1/1 | 0/1 |
| L3_tuned |  |  | 0.0079 | 0.0079 |  | 1/1 | 0/1 | 0/1 |
| default_iba |  |  | 0.0114 | 0.0114 |  | 1/1 |  | 0/1 |
| raw_linear |  |  | 0.0135 | 0.0135 |  | 1/1 | 1/1 |  |

## smd_machine-3-9 (servers) — pr_auc (higher is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  |  | 0.8887 | 0.8887 |  |  | 1/1 | 1/1 |
| L1_frozen |  |  | 0.1050 | 0.1050 |  | 0/1 | 1/1 | 0/1 |
| L2_refit |  |  | 0.9696 | 0.9696 |  | 1/1 | 1/1 | 1/1 |
| L3_tuned |  |  | 0.0663 | 0.0663 |  | 0/1 | 0/1 | 0/1 |
| default_iba |  |  | 0.0704 | 0.0704 |  | 0/1 |  | 0/1 |
| raw_linear |  |  | 0.7905 | 0.7905 |  | 0/1 | 1/1 |  |

## beijing_change_Changping (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.5507 | 2.6044 | 2.7882 | 2.6478 | 0.1246 |  | 2/3 | 0/3 |
| L1_frozen | 2.6913 | 2.7459 | 2.9545 | 2.7972 | 0.1389 | 3/3 | 0/3 | 0/3 |
| L2_refit | 2.5523 | 2.6212 | 2.7939 | 2.6558 | 0.1244 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.5435 | 2.5259 | 2.7447 | 2.6047 | 0.1216 | 3/3 | 2/3 | 0/3 |
| default_iba | 2.5333 | 2.6946 | 2.8608 | 2.6963 | 0.1637 | 3/3 |  | 0/3 |
| raw_linear | 2.2542 | 2.2987 | 2.3726 | 2.3085 | 0.0598 | 3/3 | 3/3 |  |

## beijing_change_Dingling (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.5481 | 2.6243 | 2.7958 | 2.6561 | 0.1268 |  | 2/3 | 0/3 |
| L1_frozen | 2.6607 | 2.7222 | 2.9177 | 2.7668 | 0.1342 | 3/3 | 0/3 | 0/3 |
| L2_refit | 2.5507 | 2.6439 | 2.8025 | 2.6657 | 0.1273 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.5449 | 2.5602 | 2.7519 | 2.6190 | 0.1153 | 3/3 | 2/3 | 0/3 |
| default_iba | 2.5262 | 2.6697 | 2.8375 | 2.6778 | 0.1558 | 3/3 |  | 0/3 |
| raw_linear | 2.2778 | 2.3172 | 2.4284 | 2.3411 | 0.0781 | 3/3 | 3/3 |  |

## beijing_change_Dongsi (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.4975 | 2.6183 | 2.7707 | 2.6288 | 0.1369 |  | 2/3 | 0/3 |
| L1_frozen | 2.5956 | 2.6994 | 2.8214 | 2.7054 | 0.1130 | 3/3 | 2/3 | 0/3 |
| L2_refit | 2.5035 | 2.6242 | 2.7693 | 2.6323 | 0.1331 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.4226 | 2.5703 | 2.6945 | 2.5624 | 0.1361 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.4233 | 2.7463 | 2.8480 | 2.6725 | 0.2217 | 3/3 |  | 0/3 |
| raw_linear | 2.3207 | 2.2852 | 2.3591 | 2.3217 | 0.0370 | 3/3 | 3/3 |  |

## beijing_change_Guanyuan (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.5619 | 2.6785 | 2.8067 | 2.6824 | 0.1225 |  | 2/3 | 0/3 |
| L1_frozen | 2.5471 | 2.6906 | 2.8327 | 2.6901 | 0.1428 | 3/3 | 2/3 | 0/3 |
| L2_refit | 2.5619 | 2.6838 | 2.8061 | 2.6839 | 0.1221 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.4933 | 2.5882 | 2.7459 | 2.6091 | 0.1276 | 3/3 | 2/3 | 1/3 |
| default_iba | 2.4752 | 2.7379 | 2.8661 | 2.6931 | 0.1993 | 3/3 |  | 1/3 |
| raw_linear | 2.5213 | 2.3079 | 2.4217 | 2.4169 | 0.1068 | 3/3 | 2/3 |  |

## beijing_change_Gucheng (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.6810 | 2.8717 | 2.8603 | 2.8044 | 0.1070 |  | 2/3 | 0/3 |
| L1_frozen | 2.7298 | 2.8739 | 2.9058 | 2.8365 | 0.0938 | 3/3 | 1/3 | 0/3 |
| L2_refit | 2.6864 | 2.8459 | 2.8451 | 2.7925 | 0.0919 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.6730 | 2.7810 | 2.8066 | 2.7535 | 0.0709 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.6805 | 2.9125 | 2.8805 | 2.8245 | 0.1257 | 3/3 |  | 0/3 |
| raw_linear | 2.4635 | 2.5157 | 2.5243 | 2.5011 | 0.0329 | 3/3 | 3/3 |  |

## beijing_change_Huairou (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.8146 | 2.9746 | 3.2865 | 3.0252 | 0.2400 |  | 3/3 | 0/3 |
| L1_frozen | 2.7454 | 2.8709 | 3.2983 | 2.9716 | 0.2899 | 3/3 | 3/3 | 0/3 |
| L2_refit | 2.8155 | 2.9594 | 3.2722 | 3.0157 | 0.2335 | 3/3 | 3/3 | 0/3 |
| L3_tuned | 2.8146 | 2.9746 | 3.2865 | 3.0252 | 0.2400 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.8918 | 3.1416 | 3.3735 | 3.1356 | 0.2409 | 3/3 |  | 0/3 |
| raw_linear | 2.4703 | 2.5645 | 2.7694 | 2.6014 | 0.1529 | 3/3 | 3/3 |  |

## beijing_change_Nongzhanguan (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.4883 | 2.6055 | 2.7515 | 2.6151 | 0.1318 |  | 2/3 | 0/3 |
| L1_frozen | 2.5671 | 2.6864 | 2.8160 | 2.6899 | 0.1245 | 3/3 | 2/3 | 0/3 |
| L2_refit | 2.4933 | 2.6102 | 2.7486 | 2.6174 | 0.1278 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.4226 | 2.5854 | 2.6798 | 2.5626 | 0.1301 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.4285 | 2.7286 | 2.8361 | 2.6644 | 0.2112 | 3/3 |  | 0/3 |
| raw_linear | 2.3450 | 2.2873 | 2.3619 | 2.3314 | 0.0391 | 3/3 | 3/3 |  |

## beijing_change_Shunyi (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.5090 | 2.5686 | 2.7951 | 2.6243 | 0.1509 |  | 2/3 | 0/3 |
| L1_frozen | 2.5230 | 2.5668 | 2.8161 | 2.6353 | 0.1581 | 3/3 | 2/3 | 0/3 |
| L2_refit | 2.5183 | 2.5631 | 2.7848 | 2.6220 | 0.1427 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.4236 | 2.5333 | 2.7302 | 2.5624 | 0.1554 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.4702 | 2.6492 | 2.8845 | 2.6680 | 0.2077 | 3/3 |  | 0/3 |
| raw_linear | 2.2115 | 2.2481 | 2.3785 | 2.2794 | 0.0878 | 3/3 | 3/3 |  |

## beijing_change_Tiantan (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.5040 | 2.6137 | 2.7690 | 2.6289 | 0.1331 |  | 2/3 | 0/3 |
| L1_frozen | 2.6308 | 2.7679 | 2.9426 | 2.7805 | 0.1562 | 3/3 | 0/3 | 0/3 |
| L2_refit | 2.5010 | 2.6231 | 2.7675 | 2.6305 | 0.1334 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.4140 | 2.6011 | 2.7139 | 2.5763 | 0.1515 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.4238 | 2.7332 | 2.8547 | 2.6706 | 0.2222 | 3/3 |  | 0/3 |
| raw_linear | 2.2928 | 2.2924 | 2.3859 | 2.3237 | 0.0538 | 3/3 | 3/3 |  |

## beijing_change_Wanliu (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.8871 | 3.0301 | 3.0780 | 2.9984 | 0.0993 |  | 3/3 | 0/3 |
| L1_frozen | 2.9082 | 3.0001 | 3.0848 | 2.9977 | 0.0884 | 3/3 | 3/3 | 0/3 |
| L2_refit | 2.9096 | 3.0339 | 3.0737 | 3.0058 | 0.0856 | 3/3 | 3/3 | 0/3 |
| L3_tuned | 2.8871 | 3.0301 | 3.0780 | 2.9984 | 0.0993 | 3/3 | 3/3 | 0/3 |
| default_iba | 2.9378 | 3.1962 | 3.1759 | 3.1033 | 0.1437 | 3/3 |  | 0/3 |
| raw_linear | 2.5931 | 2.6637 | 2.6374 | 2.6314 | 0.0357 | 3/3 | 3/3 |  |

## beijing_change_Wanshouxigong (weather) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 2.5245 | 2.6331 | 2.7509 | 2.6362 | 0.1133 |  | 2/3 | 0/3 |
| L1_frozen | 2.5724 | 2.6941 | 2.8424 | 2.7030 | 0.1352 | 3/3 | 2/3 | 0/3 |
| L2_refit | 2.5245 | 2.6331 | 2.7509 | 2.6362 | 0.1133 | 3/3 | 2/3 | 0/3 |
| L3_tuned | 2.4468 | 2.5665 | 2.6889 | 2.5674 | 0.1210 | 3/3 | 3/3 | 1/3 |
| default_iba | 2.4512 | 2.7461 | 2.8502 | 2.6825 | 0.2070 | 3/3 |  | 1/3 |
| raw_linear | 2.4626 | 2.2800 | 2.4260 | 2.3895 | 0.0966 | 3/3 | 2/3 |  |

## beijing_frost_Changping (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2556 | 0.2400 | 0.2478 | 0.0110 |  | 1/2 | 0/2 |
| L1_frozen |  | 0.2171 | 0.1635 | 0.1903 | 0.0379 | 2/2 | 2/2 | 1/2 |
| L2_refit |  | 0.2131 | 0.1883 | 0.2007 | 0.0176 | 2/2 | 1/2 | 1/2 |
| L3_tuned |  | 0.2556 | 0.2400 | 0.2478 | 0.0110 | 2/2 | 1/2 | 0/2 |
| default_iba |  | 0.2864 | 0.1830 | 0.2347 | 0.0731 | 1/2 |  | 0/2 |
| raw_linear |  | 0.2382 | 0.1591 | 0.1986 | 0.0559 | 2/2 | 2/2 |  |

## beijing_frost_Dingling (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2616 | 0.2439 | 0.2527 | 0.0126 |  | 1/2 | 0/2 |
| L1_frozen |  | 0.2169 | 0.1640 | 0.1905 | 0.0374 | 2/2 | 2/2 | 1/2 |
| L2_refit |  | 0.2133 | 0.1883 | 0.2008 | 0.0176 | 2/2 | 1/2 | 1/2 |
| L3_tuned |  | 0.2616 | 0.2439 | 0.2527 | 0.0126 | 2/2 | 1/2 | 0/2 |
| default_iba |  | 0.3000 | 0.1863 | 0.2431 | 0.0804 | 1/2 |  | 0/2 |
| raw_linear |  | 0.2432 | 0.1563 | 0.1998 | 0.0615 | 2/2 | 2/2 |  |

## beijing_frost_Dongsi (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2178 | 0.1350 | 0.1764 | 0.0586 |  | 2/2 | 2/2 |
| L1_frozen |  | 0.2200 | 0.1447 | 0.1824 | 0.0533 | 2/2 | 1/2 | 1/2 |
| L2_refit |  | 0.2178 | 0.1350 | 0.1764 | 0.0586 | 2/2 | 2/2 | 2/2 |
| L3_tuned |  | 0.2190 | 0.1546 | 0.1868 | 0.0456 | 1/2 | 1/2 | 1/2 |
| default_iba |  | 0.2181 | 0.1703 | 0.1942 | 0.0338 | 1/2 |  | 2/2 |
| raw_linear |  | 0.2190 | 0.1846 | 0.2018 | 0.0243 | 1/2 | 0/2 |  |

## beijing_frost_Guanyuan (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2189 | 0.1540 | 0.1864 | 0.0459 |  | 1/2 | 0/2 |
| L1_frozen |  | 0.2184 | 0.1567 | 0.1875 | 0.0437 | 2/2 | 1/2 | 0/2 |
| L2_refit |  | 0.2189 | 0.1540 | 0.1864 | 0.0459 | 2/2 | 1/2 | 0/2 |
| L3_tuned |  | 0.2152 | 0.1511 | 0.1831 | 0.0453 | 2/2 | 1/2 | 2/2 |
| default_iba |  | 0.2148 | 0.1680 | 0.1914 | 0.0332 | 2/2 |  | 1/2 |
| raw_linear |  | 0.2152 | 0.1515 | 0.1833 | 0.0451 | 2/2 | 1/2 |  |

## beijing_frost_Gucheng (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2195 | 0.1373 | 0.1784 | 0.0581 |  | 2/2 | 1/2 |
| L1_frozen |  | 0.2180 | 0.1198 | 0.1689 | 0.0694 | 2/2 | 2/2 | 2/2 |
| L2_refit |  | 0.2199 | 0.1365 | 0.1782 | 0.0590 | 2/2 | 2/2 | 1/2 |
| L3_tuned |  | 0.2195 | 0.1373 | 0.1784 | 0.0581 | 2/2 | 2/2 | 1/2 |
| default_iba |  | 0.2224 | 0.1391 | 0.1807 | 0.0589 | 2/2 |  | 1/2 |
| raw_linear |  | 0.2341 | 0.1306 | 0.1823 | 0.0732 | 2/2 | 1/2 |  |

## beijing_frost_Huairou (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.1857 | 0.0430 | 0.1143 | 0.1009 |  | 1/2 | 1/2 |
| L1_frozen |  | 0.3373 | 0.1755 | 0.2564 | 0.1144 | 0/2 | 0/2 | 0/2 |
| L2_refit |  | 0.1850 | 0.0487 | 0.1169 | 0.0964 | 1/2 | 1/2 | 1/2 |
| L3_tuned |  | 0.1873 | 0.0428 | 0.1151 | 0.1022 | 2/2 | 1/2 | 1/2 |
| default_iba |  | 0.1932 | 0.0387 | 0.1159 | 0.1092 | 2/2 |  | 0/2 |
| raw_linear |  | 0.1876 | 0.0344 | 0.1110 | 0.1083 | 2/2 | 2/2 |  |

## beijing_frost_Nongzhanguan (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2166 | 0.1586 | 0.1876 | 0.0410 |  | 2/2 | 0/2 |
| L1_frozen |  | 0.2192 | 0.1545 | 0.1869 | 0.0458 | 2/2 | 1/2 | 0/2 |
| L2_refit |  | 0.2166 | 0.1586 | 0.1876 | 0.0410 | 2/2 | 2/2 | 0/2 |
| L3_tuned |  | 0.2181 | 0.1554 | 0.1867 | 0.0444 | 2/2 | 2/2 | 0/2 |
| default_iba |  | 0.2184 | 0.1704 | 0.1944 | 0.0339 | 2/2 |  | 0/2 |
| raw_linear |  | 0.2141 | 0.1493 | 0.1817 | 0.0458 | 2/2 | 2/2 |  |

## beijing_frost_Shunyi (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.3000 | 0.1231 | 0.2116 | 0.1251 |  | 0/2 | 0/2 |
| L1_frozen |  | 0.2162 | 0.1158 | 0.1660 | 0.0710 | 2/2 | 1/2 | 0/2 |
| L2_refit |  | 0.2191 | 0.1231 | 0.1711 | 0.0679 | 2/2 | 0/2 | 0/2 |
| L3_tuned |  | 0.2907 | 0.1152 | 0.2030 | 0.1241 | 2/2 | 0/2 | 0/2 |
| default_iba |  | 0.2166 | 0.1105 | 0.1635 | 0.0750 | 2/2 |  | 0/2 |
| raw_linear |  | 0.2061 | 0.0995 | 0.1528 | 0.0753 | 2/2 | 2/2 |  |

## beijing_frost_Tiantan (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2190 | 0.1570 | 0.1880 | 0.0438 |  | 1/2 | 1/2 |
| L1_frozen |  | 0.2203 | 0.1520 | 0.1862 | 0.0483 | 2/2 | 1/2 | 1/2 |
| L2_refit |  | 0.2190 | 0.1570 | 0.1880 | 0.0438 | 2/2 | 1/2 | 1/2 |
| L3_tuned |  | 0.2184 | 0.1537 | 0.1861 | 0.0458 | 2/2 | 2/2 | 1/2 |
| default_iba |  | 0.2186 | 0.1702 | 0.1944 | 0.0342 | 2/2 |  | 0/2 |
| raw_linear |  | 0.2136 | 0.1606 | 0.1871 | 0.0374 | 2/2 | 2/2 |  |

## beijing_frost_Wanliu (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2400 | 0.1033 | 0.1717 | 0.0967 |  | 1/2 | 1/2 |
| L1_frozen |  | 0.2268 | 0.0956 | 0.1612 | 0.0927 | 2/2 | 2/2 | 2/2 |
| L2_refit |  | 0.2400 | 0.1033 | 0.1717 | 0.0967 | 2/2 | 1/2 | 1/2 |
| L3_tuned |  | 0.2461 | 0.0992 | 0.1726 | 0.1039 | 2/2 | 0/2 | 1/2 |
| default_iba |  | 0.2417 | 0.0992 | 0.1704 | 0.1008 | 2/2 |  | 1/2 |
| raw_linear |  | 0.2557 | 0.0977 | 0.1767 | 0.1117 | 2/2 | 1/2 |  |

## beijing_frost_Wanshouxigong (weather) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe |  | 0.2156 | 0.1560 | 0.1858 | 0.0422 |  | 1/2 | 0/2 |
| L1_frozen |  | 0.2196 | 0.1561 | 0.1879 | 0.0449 | 2/2 | 1/2 | 0/2 |
| L2_refit |  | 0.2156 | 0.1560 | 0.1858 | 0.0422 | 2/2 | 1/2 | 0/2 |
| L3_tuned |  | 0.2158 | 0.1587 | 0.1872 | 0.0404 | 2/2 | 1/2 | 0/2 |
| default_iba |  | 0.2150 | 0.1748 | 0.1949 | 0.0285 | 1/2 |  | 0/2 |
| raw_linear |  | 0.2106 | 0.1510 | 0.1808 | 0.0421 | 2/2 | 2/2 |  |

## etth2_change (energy) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 4.4365 | 3.9988 | 3.5640 | 3.9998 | 0.4363 |  | 3/3 | 1/3 |
| L1_frozen | 6.0774 | 5.7188 | 4.9415 | 5.5792 | 0.5807 | 0/3 | 0/3 | 0/3 |
| L2_refit | 4.5327 | 4.0839 | 3.5257 | 4.0474 | 0.5045 | 3/3 | 2/3 | 1/3 |
| L3_tuned | 4.3476 | 3.9158 | 3.5008 | 3.9214 | 0.4234 | 3/3 | 3/3 | 1/3 |
| default_iba | 4.4461 | 4.1046 | 3.6559 | 4.0688 | 0.3963 | 3/3 |  | 1/3 |
| raw_linear | 4.6920 | 3.8125 | 3.2832 | 3.9292 | 0.7116 | 3/3 | 2/3 |  |

## etth2_rise (energy) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.2395 | 0.2287 | 0.2183 | 0.2288 | 0.0106 |  | 3/3 | 0/3 |
| L1_frozen | 0.3631 | 0.3558 | 0.3557 | 0.3582 | 0.0043 | 0/3 | 0/3 | 0/3 |
| L2_refit | 0.3197 | 0.2961 | 0.2881 | 0.3013 | 0.0165 | 0/3 | 0/3 | 0/3 |
| L3_tuned | 0.2395 | 0.2287 | 0.2183 | 0.2288 | 0.0106 | 3/3 | 3/3 | 0/3 |
| default_iba | 0.2484 | 0.2411 | 0.2322 | 0.2406 | 0.0081 | 3/3 |  | 0/3 |
| raw_linear | 0.2294 | 0.2079 | 0.2056 | 0.2143 | 0.0131 | 3/3 | 3/3 |  |

## ettm2_change (energy) — rmse (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 4.4393 | 4.0318 | 3.5802 | 4.0171 | 0.4297 |  | 2/3 | 1/3 |
| L1_frozen | 6.0646 | 5.7037 | 4.9450 | 5.5711 | 0.5715 | 0/3 | 0/3 | 0/3 |
| L2_refit | 4.5393 | 4.0882 | 3.5403 | 4.0559 | 0.5003 | 3/3 | 2/3 | 1/3 |
| L3_tuned | 4.2874 | 3.8879 | 3.4693 | 3.8815 | 0.4091 | 3/3 | 3/3 | 1/3 |
| default_iba | 4.4358 | 4.1088 | 3.6654 | 4.0700 | 0.3867 | 3/3 |  | 1/3 |
| raw_linear | 4.6799 | 3.8086 | 3.2928 | 3.9271 | 0.7011 | 3/3 | 2/3 |  |

## ettm2_rise (energy) — log_loss (lower is better)

| set-up | window 1 | window 2 | window 3 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|---|
| L0_recipe | 0.2407 | 0.2162 | 0.2216 | 0.2262 | 0.0129 |  | 3/3 | 0/3 |
| L1_frozen | 0.3625 | 0.3543 | 0.3504 | 0.3557 | 0.0061 | 0/3 | 0/3 | 0/3 |
| L2_refit | 0.3207 | 0.2946 | 0.2914 | 0.3022 | 0.0161 | 0/3 | 0/3 | 0/3 |
| L3_tuned | 0.2160 | 0.2191 | 0.2192 | 0.2181 | 0.0018 | 3/3 | 3/3 | 1/3 |
| default_iba | 0.2469 | 0.2441 | 0.2402 | 0.2437 | 0.0034 | 2/3 |  | 0/3 |
| raw_linear | 0.2296 | 0.2087 | 0.2101 | 0.2161 | 0.0117 | 3/3 | 3/3 |  |

## skab_other (industrial) — pr_auc (higher is better)

| set-up | window 1 | window 2 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|---|
| L0_recipe | 0.3062 | 0.4161 | 0.3612 | 0.0777 |  | 1/2 | 1/2 |
| L1_frozen_valve1 | 0.2038 | 0.1927 | 0.1982 | 0.0078 | 0/2 | 0/2 | 0/2 |
| L1_frozen_valve2 | 0.2051 | 0.1959 | 0.2005 | 0.0065 | 0/2 | 0/2 | 0/2 |
| L2_refit_valve1 | 0.2165 | 0.2643 | 0.2404 | 0.0338 | 0/2 | 0/2 | 0/2 |
| L2_refit_valve2 | 0.2157 | 0.3162 | 0.2660 | 0.0710 | 0/2 | 0/2 | 0/2 |
| L3_tuned | 0.3062 | 0.4161 | 0.3612 | 0.0777 | 2/2 | 1/2 | 1/2 |
| default_iba | 0.3145 | 0.3334 | 0.3240 | 0.0133 | 1/2 |  | 1/2 |
| raw_linear | 0.2367 | 0.9217 | 0.5792 | 0.4844 | 1/2 | 1/2 |  |

## skab_valve2 (industrial) — pr_auc (higher is better)

| set-up | window 1 | mean | sd | within 10 % of L0 | beats default | beats linear |
|---|---|---|---|---|---|---|
| L0_recipe | 0.9369 | 0.9369 |  |  | 0/1 | 1/1 |
| L1_frozen | 0.9567 | 0.9567 |  | 1/1 | 1/1 | 1/1 |
| L2_refit | 0.9218 | 0.9218 |  | 1/1 | 0/1 | 1/1 |
| L3_tuned | 0.9201 | 0.9201 |  | 1/1 | 0/1 | 1/1 |
| default_iba | 0.9382 | 0.9382 |  | 1/1 |  | 1/1 |
| raw_linear | 0.9170 | 0.9170 |  | 1/1 | 0/1 |  |
