# Study 2: summary of the transfer

Written by `scripts/transfer_report.py` from the confirmation and rolling results (pre-registered rules in docs/STUDY2_TRANSFER.md §5; X = 10 %). *n* = transfers (source → target-task) with a defined primary metric on the hold-out; the four SMD targets without an anomalous hold-out row are excluded, as pre-registered. The L3, default and linear columns are per target-task (a target with two sources counts once; *targets*).

## k of n: how often a level is within X of the target's own recipe (L0)

| group | n (targets) | L1 within 10 % | L2 within 10 % | L3 within 10 % | L1 not sig. worse | L2 not sig. worse | L1 beats default | L2 beats default | L1 beats linear | L2 beats linear | L1 windows within | L2 windows within |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| servers | 23 (23) | 5 | 17 | 13 | 3 | 21 | 13 | 17 | 4 | 14 | 13/42 | 24/42 |
| weather | 22 (22) | 21 | 22 | 22 | 14 | 20 | 13 | 19 | 5 | 3 | 53/55 | 54/55 |
| energy | 4 (4) | 0 | 2 | 4 | 0 | 0 | 0 | 2 | 0 | 0 | 0/12 | 6/12 |
| industrial | 3 (2) | 1 | 1 | 2 | 0 | 3 | 1 | 0 | 1 | 1 | 1/5 | 1/5 |
| all | 52 (51) | 27 | 42 | 41 | 17 | 44 | 27 | 38 | 10 | 18 | 67/114 | 85/114 |

## Loss at each level: how much worse than L0, in % of L0 (median [min, max] over target-tasks)

| group | L1 frozen | L2 refit | L3 tuned | default IBA | linear |
|---|---|---|---|---|---|
| servers | +59.6 [-32046.3, +98.7] | -3.5 [-29322.9, +96.5] | +0.5 [-530.3, +98.1] | +55.5 [-3628.5, +99.4] | +10.5 [-5614.8, +91.3] |
| weather | +1.4 [-25.9, +117.0] | +0.0 [-20.6, +1.1] | -1.6 [-2.9, +8.9] | +2.0 [-5.3, +9.7] | -10.9 [-22.2, +14.0] |
| energy | +47.1 [+38.4, +56.6] | +16.5 [+1.1, +32.3] | -2.7 [-5.4, +0.0] | +3.7 [+1.4, +5.6] | -3.3 [-6.2, -0.3] |
| industrial | +34.1 [-2.1, +34.4] | +22.0 [+1.6, +26.2] | +0.9 [+0.0, +1.8] | +2.3 [-0.1, +4.8] | -9.6 [-21.3, +2.1] |
| all | +6.6 [-32046.3, +117.0] | +0.0 [-29322.9, +96.5] | +0.0 [-530.3, +98.1] | +2.2 [-3628.5, +99.4] | -5.7 [-5614.8, +91.3] |

## The primary metric itself: median over target-tasks, and the median absolute difference to L0

A relative difference is unstable when L0 is near zero (PR-AUC on servers), so the metric and the absolute difference are given too.

| group | metric | L0 own recipe | L1 frozen | L2 refit | L3 tuned | default IBA | linear |
|---|---|---|---|---|---|---|---|
| servers | pr_auc | 0.403 | 0.101 (-0.270) | 0.430 (+0.006) | 0.107 (-0.000) | 0.104 (-0.049) | 0.418 (-0.016) |
| weather | rmse | 2.653 | 2.775 (+0.067) | 2.661 (+0.002) | 2.607 (-0.051) | 2.699 (+0.053) | 2.349 (-0.308) |
| weather | log_loss | 0.125 | 0.127 (-0.000) | 0.125 (+0.000) | 0.125 (+0.000) | 0.129 (+0.002) | 0.122 (-0.004) |
| energy | rmse | 4.031 | 5.595 (+1.563) | 4.081 (+0.049) | 3.924 (-0.108) | 4.095 (+0.063) | 4.009 (-0.022) |
| energy | log_loss | 0.231 | 0.360 (+0.129) | 0.305 (+0.074) | 0.225 (-0.006) | 0.244 (+0.013) | 0.217 (-0.014) |
| industrial | pr_auc | 0.629 | 0.212 (-0.110) | 0.251 (-0.071) | 0.621 (-0.008) | 0.622 (-0.007) | 0.653 (+0.024) |

## Servers: near (machine-1-x) against far (machine-2-x, 3-x) targets

| level | near: n, median worse % | far: n, median worse % | Mann–Whitney U p |
|---|---|---|---|
| L1 frozen | 6, +73.8 % | 17, +46.0 % | 0.201 |
| L2 refit | 6, -0.4 % | 17, -8.7 % | 0.473 |

## Statement overlap with the target's own statements (median [min, max])

| group | literals carried / source | Jaccard literals | Jaccard statements | unused weights (targets with ≥ 1) |
|---|---|---|---|---|
| servers | 429 / 432 | 0.11 [0.03, 0.35] | 0.05 [0.00, 0.20] | 2 of 27 |
| weather | 187 / 187 | 0.64 [0.50, 1.00] | 0.71 [0.50, 1.00] | 0 of 22 |
| energy | 29 / 29 | 0.12 [0.07, 0.15] | 0.18 [0.11, 0.25] | 0 of 4 |
| industrial | 17 / 17 | 0.33 [0.25, 0.33] | 0.14 [0.00, 0.14] | 0 of 3 |
| all | 662 / 665 | 0.22 [0.03, 1.00] | 0.14 [0.00, 1.00] | 2 of 56 |
