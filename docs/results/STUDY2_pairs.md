# Study 2: matched pairs

Written by `scripts/transfer_pairs.py` from the data. *Same variables*: the source and the target files have the same columns (names, meaning, units); a metric that is constant on one machine is left out of that machine's features (SMD), so the *features* column names the source's variables the target lacks. *Same groups*: the same expert groups (SMD has one unnamed block, so its groups are found by clustering in both). Rows are those of the confirmation split (development / hold-out); for anomaly tasks the hold-out's anomalous rows and events (runs of anomalous rows) say how much a PR-AUC there can be trusted.

| pair | source → target | tasks | same variables | features | same groups | development / hold-out rows | dev. events | hold-out anomalous rows (events) | licence |
|---|---|---|---|---|---|---|---|---|---|
| servers | machine-1-1 → machine-1-2 | anomaly | yes | target lacks m26 m28 | no | 20,139 / 3,555 | 7 | 130 (3) | MIT |
| servers | machine-1-1 → machine-1-3 | anomaly | yes | target lacks m26 | no | 20,147 / 3,556 | 11 | 97 (1) | MIT |
| servers | machine-1-1 → machine-1-4 | anomaly | yes | target lacks m26 | no | 20,150 / 3,557 | 9 | 89 (3) | MIT |
| servers | machine-1-1 → machine-1-5 | anomaly | yes | target lacks m26 m28 | no | 20,150 / 3,556 | 5 | 16 (2) | MIT |
| servers | machine-1-1 → machine-1-6 | anomaly | yes | target lacks m26 m28 | no | 20,135 / 3,554 | 28 | 1637 (3) | MIT |
| servers | machine-1-1 → machine-1-7 | anomaly | yes | target lacks m26 | no | 20,142 / 3,555 | 13 | 0 (0) | MIT |
| servers | machine-1-1 → machine-1-8 | anomaly | yes | target lacks m26 m28 | no | 20,144 / 3,555 | 19 | 3 (1) | MIT |
| servers | machine-1-1 → machine-2-1 | anomaly | yes | target lacks m26 m28 | no | 20,139 / 3,555 | 10 | 421 (3) | MIT |
| servers | machine-1-1 → machine-2-2 | anomaly | yes | target lacks m26 m28 | no | 20,145 / 3,555 | 5 | 247 (6) | MIT |
| servers | machine-1-1 → machine-2-3 | anomaly | yes | same | yes | 20,135 / 3,554 | 9 | 5 (1) | MIT |
| servers | machine-1-1 → machine-2-4 | anomaly | yes | target lacks m26 m28 | no | 20,135 / 3,554 | 18 | 20 (2) | MIT |
| servers | machine-1-1 → machine-2-5 | anomaly | yes | target lacks m26 | no | 20,135 / 3,554 | 18 | 40 (3) | MIT |
| servers | machine-1-1 → machine-2-6 | anomaly | yes | target lacks m26 m28 | no | 24,431 / 4,312 | 7 | 97 (1) | MIT |
| servers | machine-1-1 → machine-2-7 | anomaly | yes | target lacks m26 | no | 20,141 / 3,555 | 17 | 12 (3) | MIT |
| servers | machine-1-1 → machine-2-8 | anomaly | yes | target lacks m26 | no | 20,147 / 3,556 | 1 | 0 (0) | MIT |
| servers | machine-1-1 → machine-2-9 | anomaly | yes | target lacks m26 m28 | no | 24,413 / 4,309 | 7 | 7 (3) | MIT |
| servers | machine-1-1 → machine-3-1 | anomaly | yes | target lacks m28 | no | 24,395 / 4,305 | 3 | 125 (1) | MIT |
| servers | machine-1-1 → machine-3-2 | anomaly | yes | target lacks m26 m28 | no | 20,147 / 3,556 | 8 | 9 (2) | MIT |
| servers | machine-1-1 → machine-3-3 | anomaly | yes | target lacks m28 | no | 20,147 / 3,556 | 22 | 45 (4) | MIT |
| servers | machine-1-1 → machine-3-4 | anomaly | yes | target lacks m26 m28 | no | 20,133 / 3,554 | 8 | 0 (0) | MIT |
| servers | machine-1-1 → machine-3-5 | anomaly | yes | target lacks m26 m28 m34 m35 | no | 20,137 / 3,554 | 11 | 0 (0) | MIT |
| servers | machine-1-1 → machine-3-6 | anomaly | yes | target lacks m26 | no | 24,417 / 4,309 | 8 | 95 (3) | MIT |
| servers | machine-1-1 → machine-3-7 | anomaly | yes | target lacks m26 m28 | no | 24,399 / 4,306 | 4 | 7 (1) | MIT |
| servers | machine-1-1 → machine-3-8 | anomaly | yes | target lacks m26 | no | 24,398 / 4,306 | 5 | 17 (1) | MIT |
| servers | machine-1-1 → machine-3-9 | anomaly | yes | target lacks m28 | no | 24,406 / 4,307 | 3 | 101 (1) | MIT |
| servers | machine-1-1 → machine-3-10 | anomaly | yes | target lacks m26 m28 m31 | no | 20,139 / 3,554 | 11 | 529 (2) | MIT |
| servers | machine-1-1 → machine-3-11 | anomaly | yes | target lacks m12 m24 m26 m28 | no | 24,391 / 4,305 | 1 | 132 (2) | MIT |
| weather | Aotizhongxin → Changping | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Dingling | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Dongsi | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Guanyuan | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Gucheng | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Huairou | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Nongzhanguan | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Shunyi | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Tiantan | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Wanliu | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| weather | Aotizhongxin → Wanshouxigong | regression+binary | yes | same | yes | 29,760 / 5,256 |  |  | CC BY 4.0 |
| energy (hourly) | ETTh1 → ETTh2 | regression+binary | yes | same | yes | 14,795 / 2,613 |  |  | CC BY-ND 4.0 |
| energy (15 min) | ETTm1 → ETTm2 | regression+binary | yes | same | yes | 59,183 / 10,449 |  |  | CC BY-ND 4.0 |
| industrial | valve1 → valve2 | anomaly | yes | same | yes | 710 / 212 | 3 | 84 (1) | GPL-3.0 |
| industrial | valve1 → other | anomaly | yes | same | yes | 2,783 / 404 | 12 | 121 (2) | GPL-3.0 |
| industrial | valve2 → other | anomaly | yes | same | yes | 2,783 / 404 | 12 | 121 (2) | GPL-3.0 |
