# Study 2: Do the statements transfer?

Study 1 ([README §5](../README.md#5-results)) showed that the *recipe* carries over to new datasets: one IBA set-up fixed
in advance gives a readable model that is level with a linear model on most second datasets. Only one of those
datasets shared its variables with a first dataset, so only once (E22, ETTh1 → ETTh2) could the *statements*
themselves be tried elsewhere. Study 2 asks that question properly, on matched pairs: two datasets with the same
variables and the same target, where the statements learned on the first (the *source*) can be used on the second
(the *target*) unchanged.

The question has three levels. Do the statements predict on the target when **nothing** is refitted but the scaling of
the attributes (L1)? When the weights are refitted but the statements are kept (L2)? And how much is lost against a
model fitted on the target (L0), against the best of a small grid on the target (L3), against the default IBA model and
against a linear model?

**Pre-registration.** Everything up to [§8](#8-results) was written and committed before any target hold-out was
used (the data were loaded only to check the schema and to count rows and events, [§2](#2-the-pairs)). Deviations from
this protocol, if any, are listed in [§7](#7-deviations). Results are filled in below the line in §8.

## 1. Sources, targets and what is carried

A **pair** is a source dataset and a target dataset with the same variables (names, meaning, units) and the same
target definition; see the matched-pairs table ([STUDY2_pairs.md](results/STUDY2_pairs.md), written by
[`scripts/transfer_pairs.py`](../scripts/transfer_pairs.py) from the data). The **source model** is the fixed recipe of
Study 1 fitted on the source's development rows, exactly as a confirmation run fits it (spec
[`T0_transfer_sources.yaml`](../experiments/T0_transfer_sources.yaml)): min-max attributes, up to √n literals per
statement, the transformations chosen automatically from the dataset's fixed set on inner folds, the expert groups
(SMD, whose 38 metrics are one unnamed block, uses the groups found by variable clustering), the starting formula from
training correlations, a bee-colony search with a budget of 400 evaluations, one seed (0). From its final-split
record three things are carried to the target:

* the **statements** (`formula_dict`: per group, the asserted and the negated literals),
* the **groups** (which variables each statement may use),
* the **weights and the intercept** of the linear model on the statements' values (`linear_model`, recorded on the
  raw scale, so the standardisation of the statements is folded in).

E22 carried ETTh1's *tuned* statements (E12). Study 2 carries the statements of the fixed recipe for every pair, so
that the sources are treated alike; the ETTh1 → ETTh2 pair is redone under this protocol.

## 2. The pairs

| group | source → targets | tasks | target-tasks | development / hold-out rows of a target | licence |
|---|---|---|---|---|---|
| servers (T1) | SMD machine-1-1 → the other 27 machines; *near* = machine-1-2 … 1-8 (7), *far* = 2-x and 3-x (20) | anomaly (PR-AUC) | 27 | 20,133–24,431 / 3,554–4,312 | MIT |
| weather (T2) | Beijing Aotizhongxin → the other 11 stations | temperature change over 6 h (RMSE); frost within 24 h (log loss) | 22 | 29,760 / 5,256 | CC BY 4.0 |
| energy (T3) | ETTh1 → ETTh2 (hourly); ETTm1 → ETTm2 (15 min) | oil-temperature change over 6 h (RMSE); large rise, top 20 % (log loss) | 4 | ETTh2 14,795 / 2,613; ETTm2 59,183 / 10,449 | CC BY-ND 4.0 |
| industrial (T4) | SKAB valve1 → valve2; valve1 → other; valve2 → other | anomaly (PR-AUC) | 3 | valve2 710 / 212; other 2,783 / 404 | GPL-3.0 |

56 target-tasks in all. Sources: SMD from the OmniAnomaly repository (GitHub raw), Beijing multi-site air quality from
UCI (dataset 501), ETDataset from GitHub raw, SKAB from GitHub raw; the loaders are in
[`src/ibalab/data/sources.py`](../src/ibalab/data/sources.py) (`smd(machine)`, `beijing(site)`, `ett(station)`,
`ettm(station)`, `skab(subset)`) with tests in [`tests/test_sources.py`](../tests/test_sources.py).

**Schema match.** Every target has the same columns as its source. On SMD a metric that is constant on a machine is
left out of that machine's features, so most targets lack one or two of machine-1-1's 32 live metrics (m26 and m28
on most; machine-3-5 also m34 and m35, machine-3-10 also m31, machine-3-11 m12 and m24); a carried literal on such a
metric is dropped on the target ([§3](#3-protocol)). The Beijing stations have the same 17 features and 6 groups;
ETTh2 and ETTm2 the same 11 features and 5 groups as ETTh1 and ETTm1; the SKAB subsets the same 8 features and 4
groups. SKAB's subsets are the testbed's experiment files: valve1 = the 16 experiments with the outlet valve closed
step by step, valve2 = the 4 with the inlet valve, other = the 14 with rotor imbalance, cavitation and the like; the
hold-out of a subset is its last experiments (blocks), never rows of an experiment seen in training.

**15-minute energy data.** ETTm1 and ETTm2 have the same variables as the hourly transformers at 15-minute steps. So
that a carried statement means the same thing, the rolling windows and lags are set in steps of a day and an hour
(`transforms: {windows: [96], lags: [4]}`): *"compared with the last 24 hours"* and *"an hour ago"* on both.

**Anomaly hold-outs.** A PR-AUC needs anomalous rows in the hold-out. Four SMD targets have none (machine-1-7, 2-8,
3-4, 3-5): their PR-AUC is undefined and they are **excluded from the PR-AUC comparison in advance** (their log-loss
paired tests are still reported). Five more have fewer than ten anomalous hold-out rows (machine-1-8: 3, 2-3: 5, 2-9:
7, 3-7: 7, 3-2: 9); they stay in the comparison and are flagged, since a PR-AUC on so few rows is noisy. SKAB valve2's
hold-out has one anomalous event (84 rows), other's two (121 rows).

**Agriculture: no genuine pair, dropped.** The crop task needs a second dataset with N, P, K, temperature, humidity,
pH and rainfall and overlapping crop labels. Every reachable file with those seven variables and the 22 crops is a
mirror of one Kaggle dataset (A. Ingle; mirrors on Hugging Face: `jason1966/aksahaha_crop-recommendation`,
`Samarth-27/Crop-Recommendation-Parameters`, `Solshine/CollegeOfAgricultureAndForestry_Agricultural_Crop_Dataset`,
all 2,200 rows of integer N, P, K starting with the same rice row, or a subset of them). The one file with more crops,
`MuraliKrish/cropData` (cpdata.csv: 3,100 rows, 31 crops), has only temperature, humidity, pH and rainfall and
**contains all 2,200 rows of the Kaggle file** (exact match on the four shared variables, 4 decimals;
[STUDY2_crop_check.md](results/STUDY2_crop_check.md), written by
[`scripts/crop_pair_check.py`](../scripts/crop_pair_check.py)): it is the parent of the same data, not a second dataset.
The published alternatives are not matches either: Afzal et al. 2025 (Sci. Rep.) use the same 2,200 rows; the
Bangladesh SPAS dataset (Mendeley, 10.17632/cphdw4z5kw.2) has no soil nutrients or pH; the Ethiopian dataset
(Mendeley, 10.17632/8v757rr4st.1) has other variables and cereal crops only; the IEEE DataPort dataset (10.21227/3ays-5h79)
needs a login. The pair is dropped rather than run on a copy. (The check also showed that the file Study 1 used,
the `randalakab/Crop-recommendation` mirror, shares **no row** with the Kaggle file and has non-integer N, P, K:
it is a regenerated derivative of the Kaggle data with the same 22 crops and 100 rows per crop, and different per-crop
values. Study 1's crop results stand as results on that file; its README entry should say so.)

Because the one multiclass pair is dropped, the per-class rule below ([§5](#5-decision-rules)) is stated for the
record and is not applied.

## 3. Protocol

Per target-task, six set-ups, each scored **once** on the target's hold-out:

| set-up | statements | groups | weights | attribute scaling | transformations | role |
|---|---|---|---|---|---|---|
| `L0_recipe` | found on the target (fixed recipe) | target's | fitted on the target | fitted on the target | chosen on the target's inner folds | reference: the recipe on the target |
| `L1_frozen` | **source's, frozen** | source's | **source's, frozen** | fitted on the target | the source statements' | the statements and weights travel as they are |
| `L2_refit` | **source's, frozen** | source's | refitted on the target | fitted on the target | the source statements' | the statements travel, the weights are learned (what E22 did) |
| `L3_tuned` | found on the target (best of a grid) | target's | fitted on the target | fitted on the target | fixed or chosen, per the grid | upper reference: the target tuned |
| `default_iba` | found on the target (defaults) | target's | fitted on the target | fitted on the target | the dataset's fixed set | as in Study 1 |
| `raw_linear` | – | – | fitted on the target | standardised | the dataset's fixed set | as in Study 1 |

*Fitted on the target* means on the target's development rows (confirmation stage) or on the rows before each window
(rolling stage); the hold-out is never used for fitting or choosing.

**L1, frozen statements and weights.** `iba.init: manual` with the source's `formula_dict`, `groups.mode: manual`
with the source's groups, `iba.search: none`, `iba.scaler: minmax`, and the new `iba.weights: manual` with the
source's `linear_model` (weights per statement, intercept; [`src/ibalab/config.py`](../src/ibalab/config.py),
[`estimators.py`](../src/ibalab/estimators.py), [`pipeline.py`](../src/ibalab/pipeline.py); unit tests in
[`tests/test_transfer.py`](../tests/test_transfer.py) check that frozen weights reproduce the fitted model's
predictions exactly and ignore the training labels). Only the min-max ranges of the attributes are fitted, on the
target's training rows. The transformations are those the source statements use, plus the raw variables. A literal
whose variable the target lacks is dropped from its statement; a statement that loses every literal disappears and its
weight is unused (both recorded). For anomaly and binary tasks the frozen model is the logistic model's weights on the
statements' values, so its probabilities are the source's calibration on the target's rows.

**L2, frozen statements, refitted weights.** The same, with `iba.weights: fit`: RidgeCV (regression) or logistic
regression (C = 1) on the statements' values, as in Study 1.

**L3, target-tuned.** A grid of 2 × 2 × 2 = 8 set-ups on the target's development splits (specs
[`T1_servers_grid.yaml`](../experiments/T1_servers_grid.yaml) … [`T4_industrial_grid.yaml`](../experiments/T4_industrial_grid.yaml)):
rank or min-max attributes × two or √n literals × the dataset's fixed transformations or the automatic choice. The
set-up with the best mean primary metric over the four development splits (ties: the first in the grid report, alphabetical) is run once
on the hold-out as `L3_tuned`. It is the only set-up in the study chosen on the target's data; it is an upper
reference, not a competitor.

**Seeds.** One seed (0) for the formula search, as in Study 1's fixed-recipe runs (E15). Study 1 found the search's
seed to move the primary metric little (E14); a seed study is out of scope here.

## 4. Splits, metrics and tests

* **Splits** as in Study 1: the hold-out is the last 15 % of a time series (SMD, Beijing, ETT) or the last experiments
  of SKAB's subsets; four walk-forward development splits before it (SKAB: blocked by experiment). The L3 grid is
  chosen on the development splits; everything is scored on the hold-out once (`evaluation.stage: confirmation`).
* **Rolling windows** (`evaluation.stage: rolling`, `windows: 3`): the hold-out cut into three consecutive windows,
  each trained on everything before it, for all six set-ups on every target-task. A window of an anomaly task without
  anomalous rows has no PR-AUC and is left out of the window counts.
* **Primary metrics**: RMSE (regression), log loss (binary), PR-AUC (anomaly). Secondary metrics are kept as the runner
  reports them (MAE, R², skill; Brier, ROC-AUC, F1, MCC).
* **Paired tests** on identical hold-out rows against `L0_recipe`, as in Study 1 (`ibalab.experiments.paired`):
  pointwise loss = squared error (regression) or log loss (binary and anomaly; PR-AUC has no pointwise form), the
  moving-block bootstrap 95 % confidence interval of the mean loss difference (block 24) and the Diebold–Mariano test
  with HAC variance. A set-up is *significantly worse* than L0 when its interval lies above zero.
* **Statement overlap** between the carried statements (as they are on the target, after dropping unavailable
  literals) and the target's own L0 statements (final split): **literal Jaccard**, where a literal is (variable,
  transformation, polarity) and the two sets are compared regardless of group; **statement Jaccard**, where a
  statement is its group with its set of literals and two statements are equal only if the sets are. Both are in
  [0, 1]; 1 = the same statements.

## 5. Decision rules

Fixed before the runs. **X = 10 %.**

* A set-up **transfers** on a target-task when its primary metric is within 10 % of L0's: for RMSE and log loss
  (metric − L0) / L0 ≤ 0.10, for PR-AUC (L0 − metric) / L0 ≤ 0.10. Reported per level: *the statements transfer*
  (L2 within 10 %), *the statements and weights transfer* (L1 within 10 %), as **k of n** target-tasks per group and
  overall, where n excludes the four SMD targets without anomalous hold-out rows for PR-AUC.
* A stricter reading is reported next to it: the set-up is **not significantly worse** than L0 (the 95 % interval of the
  loss difference includes zero or lies below it).
* **Against the models fitted on the target**: on how many target-tasks L1 and L2 beat `default_iba` (statements
  learned on the target with the default set-up) and `raw_linear` (a linear model on all the target's raw variables).
  Carried statements that beat the default model are worth more than learning default statements on the spot.
* **Loss at each level**: the median and the range of the relative difference to L0 for L1, L2, L3, default and linear,
  per group. L3 says how much a target-tuned set-up would gain over the fixed recipe.
* **Near and far servers**: the relative differences of L1 and L2 for the seven machine-1-x targets against the twenty
  2-x/3-x targets, with a Mann–Whitney U test (descriptive; 7 against 20 has little power).
* **Rolling windows**: the number of the three windows in which L1 and L2 are within 10 % of L0, summed per group.
* **Multiclass (for the record, not applied)**: per-class formulas; a class transfers when L2's per-class log loss is
  within 10 % of L0's; reported as k of n classes.

## 6. Specs, counts and order of the runs

| step | spec | stage | studies | what it uses |
|---|---|---|---|---|
| 1 | `T0_transfer_sources` | confirmation | 27 (9 sources × recipe, default, linear) | the sources' development rows and hold-outs; gives the carried statements |
| 2 | `T1_servers_grid`, `T2_weather_grid`, `T3_energy_grid`, `T4_industrial_grid` | development | 216, 176, 32, 16 (8 per target-task) | the targets' development splits only |
| 3 | `T1_servers_confirmation` … `T4_industrial_confirmation` | confirmation | 162, 132, 24, 14 (= 332) | the targets' hold-outs, once |
| 4 | `T1_servers_rolling` … `T4_industrial_rolling` | rolling | 332 | the targets' hold-outs in three windows |

The target specs are written by [`scripts/make_transfer.py`](../scripts/make_transfer.py) from the T0 records and the
grid reports (phase `targets`), so they exist only after steps 1 and 2; the generator and the first specs are committed
with this protocol. Reports: `python -m ibalab.experiments report` per spec (tables and paired tests in
`docs/results/`), then [`scripts/transfer_report.py`](../scripts/transfer_report.py) for the per-target table, the
k-of-n counts, the overlap measures and the window counts (`docs/results/STUDY2_*.md`).

## 7. Deviations

Recorded after the runs; none changes a decision rule or a number's meaning.

* The target specs keep the grid set-up chosen for L3 in a spec-level note (`l3_from_grid`) instead of a key in each
  dataset entry, which the config loader rejected. The configurations are unchanged.
* The runner's summary and paired tests were made to tolerate a hold-out without a single event (the PR-AUC is then
  absent); the records gained `unused_weights` (the source statements a target lost). Numbers are unaffected.
* **Statement Jaccard** compares statements as sets of literals, without the group's name: SMD's groups are found by
  clustering, so the source's and the target's groups carry different names even when their statements coincide. For
  the datasets with expert groups the two readings are the same.
* **k of n** counts transfers (source → target-task); SKAB *other* has two sources, so the industrial group has 3
  transfers on 2 targets, and the L3, default and linear columns are per target. n = 52 transfers (51 targets) after
  the pre-registered exclusion of the four SMD targets without an anomalous hold-out row.
* **Rolling windows** are cut by experiment on SKAB, so valve2's hold-out (one experiment) gives one window and
  *other*'s two; the other targets have three.

---

## 8. Results

Reports: [STUDY2_summary.md](results/STUDY2_summary.md) (the counts and medians below),
[STUDY2_transfer.md](results/STUDY2_transfer.md) (every set-up on every target, paired tests, statement overlap),
[STUDY2_rolling.md](results/STUDY2_rolling.md) (the hold-out windows), the sources'
[T0 report](results/T0_transfer_sources_confirmation.md), the grid reports (`T1_servers_grid_development.md` …) and
the runner's own reports per spec (`T1_servers_confirmation_confirmation.md` …) in `docs/results/`. All written by
[`scripts/transfer_report.py`](../scripts/transfer_report.py) and `python -m ibalab.experiments report` from
`results/`.

### 8.1 In short

**The statements transfer; the weights mostly do not.** With the source's statements and the weights refitted (L2),
42 of the 52 transfers are within 10 % of the target's own recipe (L0), and 44 are not significantly worse. With
the weights frozen too (L1), 27 of 52 are within 10 % and 17 are not significantly worse. The carried statements beat
the default IBA model learned on the target on 38 of 52 transfers (L2) and the linear model on all the target's
variables on 18. Over the hold-out windows the picture is the same: L2 within 10 % of L0 in 85 of 114 windows, L1 in
67.

| group | n (targets) | L1 within 10 % | L2 within 10 % | L3 within 10 % | L1 not sig. worse | L2 not sig. worse | L2 beats default | L2 beats linear | L1 windows | L2 windows |
|---|---|---|---|---|---|---|---|---|---|---|
| servers | 23 (23) | 5 | 17 | 13 | 3 | 21 | 17 | 14 | 13/42 | 24/42 |
| weather | 22 (22) | 21 | 22 | 22 | 14 | 20 | 19 | 3 | 53/55 | 54/55 |
| energy | 4 (4) | 0 | 2 | 4 | 0 | 0 | 2 | 0 | 0/12 | 6/12 |
| industrial | 3 (2) | 1 | 1 | 2 | 0 | 3 | 0 | 1 | 1/5 | 1/5 |
| **all** | **52 (51)** | **27** | **42** | **41** | **17** | **44** | **38** | **18** | **67/114** | **85/114** |

*n* counts transfers with a defined primary metric; the four SMD targets without an anomalous hold-out row are
excluded, as pre-registered. *Windows* = hold-out windows in which the level is within 10 % of L0 in that window, of
the windows with a defined metric.

**Loss at each level**, as the median over transfers of how much worse than L0 (in % of L0; negative = better):

| group | L1 frozen | L2 refit | L3 tuned | default IBA | linear |
|---|---|---|---|---|---|
| servers (PR-AUC) | +59.6 | −3.5 | +0.5 | +55.5 | +10.5 |
| weather (RMSE, log loss) | +1.4 | +0.0 | −1.6 | +2.0 | −10.9 |
| energy (RMSE, log loss) | +47.1 | +16.5 | −2.7 | +3.7 | −3.3 |
| industrial (PR-AUC) | +34.1 | +22.0 | +0.9 | +2.3 | −9.6 |
| all | +6.6 | +0.0 | +0.0 | +2.2 | −5.7 |

So the statements carry what the recipe learns: on the target, the source's statements with new weights are as good
as statements learned there (median +0.0 %), and better than the default model's own statements (+2.2 %). The weights
are what does not travel: frozen, they cost a median of 6.6 % and, on the anomaly tasks, most of the ranking. The
target-tuned set-up (L3) gains little over the fixed recipe except on the energy tasks (−2.7 %), and on the servers
it is within 10 % of L0 on only 13 of 23 targets: on anomaly data the development splits are a poor guide to the
hold-out, as Study 1 found on PSM.

### 8.2 Per group

**Weather (Beijing, 11 stations × 2 tasks).** The statements transfer everywhere. For the 6-hour temperature change
L2 is within 0.4 % of L0 on all 11 stations (RMSE 2.62–3.03 against 2.62–3.04), and L1, with Aotizhongxin's weights
frozen, within 5.8 % on all 11 (median +2.5 %; significantly worse on 7, better on Huairou). For frost L2 equals L0 on
7 of 11 stations because the carried statements *are* the target's own (Jaccard 1.00: *"temperature is NOT high AND
dew point is NOT high"*, *"the cosine of the season is high"* and the rest come out the same at those stations); L1 is
better than L0 on 6 stations (Changping and Dingling −24 % and −26 %, significantly) and fails on Huairou (+117 %),
where Aotizhongxin's frozen weights are off (L2, the same statements with refitted weights, is within 1.1 % there). The change statements share 7 of 9 literals
with the target's own (Jaccard 0.64; 1.00 at Guanyuan and Wanshouxigong). The linear model on all 17 variables is
9–14 % better than any IBA set-up for the change task (as in Study 1) and level for frost.

**Energy (ETTh1 → ETTh2, ETTm1 → ETTm2).** The change statements transfer, the rise statements do not. For the 6-hour
oil-temperature change L2 reaches RMSE 4.076 on ETTh2 (L0 4.023, +1.3 %) and 4.085 on ETTm2 (L0 4.040, +1.1 %): within
10 %, though significantly worse by the paired test (interval [+0.03, +0.82], p = 0.03), and between the default model
(4.094, 4.095) and the target's own recipe, as E22 found with the tuned statements (4.076). For the large rise L2 is
32 % worse (0.305 against 0.230 on both), worse than the default model (0.243): the rise statements learned on
transformer 1 (*"the high-voltage useless load is high compared with the last 24 hours AND the change in the useful
load is NOT high"*, *"the sine of the hour is high AND its cosine is NOT high"*) do not describe transformer 2, whose
own recipe leans on *"the sine of the hour, an hour ago, is high"* and the loads' one-hour changes; the one statement
the two share, *"oil temperature is NOT high compared with the last 24 hours"*, carries opposite signs. For the
change task, by contrast, the two strongest statements are the same on both transformers (the oil temperature and the
calendar statement, as E22 found) and the load statements that differ matter little. The frozen weights add another 25–40 points (L1: +39 % and +38 % for the change, +57 % and
+55 % for the rise; RMSE 5.60). The 15-minute pair repeats the hourly pair almost number for number, and the source
statements are the same at both resolutions (with `z96` and `diff4` for `z24` and `diff1`). The carried statements
share only 1–2 of 7 literals with the target's own (Jaccard 0.07–0.15), yet for the change task they predict nearly
as well: different statements, the same accuracy. L3 is the one set-up that beats the fixed recipe here, on three of the four tasks (−2.0 % to −5.4 %,
significantly; two literals per statement instead of √n); for the ETTh2 rise the grid chose the recipe itself.

**Servers (SMD machine-1-1 → 27 machines).** With the weights refitted, machine-1-1's statements are at least as
good as statements learned on the target: L2 is within 10 % of L0 on 17 of the 23 scorable machines and *better* on
14 (median PR-AUC 0.430 against 0.403; significantly better by log loss on 6, worse on 2), beats the default IBA model
on 17 and the linear model on 14. The frozen weights fail: L1 is within 10 % on 5 machines (median PR-AUC 0.101) and
significantly worse by log loss on 20 of 23; the logistic weights of machine-1-1, fitted to statements that are
nearly constant there, are huge (up to 3,642 on the raw scale) and the probabilities on another machine are
extreme. The carried statements share almost nothing with the target's own (Jaccard of literals 0.11, median; of
statements 0.05): the machines' clustered groups and the statements the recipe finds differ from machine to machine,
and yet machine-1-1's statements rank the anomalies of other machines as well as their own. Near and far machines do
not differ (L2 median −0.4 % on machine-1-x against −8.7 % on 2-x/3-x, Mann–Whitney p = 0.47; L1 +74 % against +46 %,
p = 0.20). The numbers are noisy: five of the 23 scorable machines have fewer than ten anomalous hold-out rows, and the
relative differences there run into thousands of per cent (machine-3-7: L0 0.001, L2 0.430); the window counts (L2 within 10 %
in 24 of 42 windows, L1 in 13) and the medians are the better summary. L3, chosen on each machine's development
splits, is within 10 % of L0 on 13 machines and worse than L0 on 16.

**Industrial (SKAB).** From valve1 to valve2 the statements and even the weights transfer: L1 PR-AUC 0.957 against
L0 0.937 (better; the paired log-loss test says significantly worse, since the frozen calibration is off), L2 0.922
(+1.6 %). To the *other* experiments (rotor imbalance, cavitation …) nothing transfers: L1 0.21 and L2 0.24–0.25
against L0 0.32 (+22 % to +34 %), from either valve subset. There the linear model on the eight raw variables (0.39)
beats every IBA set-up, and L0 itself is weak; valve statements (*"flow rate is NOT high"*, weight +6.9) describe a
closing valve, not an unbalanced rotor. The valve1 and valve2 statements share 3 of 5–7 literals (Jaccard 0.33).

### 8.3 What is lost, level by level

| level | what travels | median loss | where it fails |
|---|---|---|---|
| L2: statements | the statements and groups; weights refitted | +0.0 % (within 10 % on 42 of 52) | the energy *rise* task (+32 %), SKAB valve → other (+22–26 %), 6 server machines |
| L1: statements and weights | everything but the attributes' scaling | +6.6 % (within 10 % on 27 of 52) | the anomaly tasks (frozen logistic weights: median PR-AUC 0.10 against 0.40 on servers), energy (+38–57 %), one frost station |
| L3 against L0 | a target-tuned set-up instead of the fixed recipe | −0.0 % overall; −2.7 % on energy | servers: worse than L0 on 16 of 23 |

### 8.4 The sources

The recipe on the sources' own hold-outs ([T0](results/T0_transfer_sources_confirmation.md)): Aotizhongxin RMSE 2.689
(default 2.690, linear 2.443) and frost log loss 0.125 (0.128, 0.120); ETTh1 RMSE 1.466 (1.471, 1.622) and rise 0.329
(0.359, 0.396); ETTm1 1.471 (1.487, 1.647) and 0.325 (0.361, 0.392); SKAB valve1 PR-AUC 0.940 (0.940, 0.969) and valve2
0.937 (0.938, 0.917); SMD machine-1-1 0.092 (0.001, 0.007), the same number as E15. The carried statements are the
formulas listed in that report.

### 8.5 What this does and does not show

* It shows that an IBA model's *statements* are portable across datasets with the same variables, far more than its
  weights: a statement like *"oil temperature is NOT high compared with the last 24 hours"* means the same thing on
  another transformer, while a weight fitted to the first transformer's scale of truth values does not. Refitting a
  handful of weights on the target (L2) is cheap and gives the target's own accuracy on 42 of 52 transfers.
* It shows where statements stop meaning the same thing: a different kind of event (valve faults → rotor faults), a
  task whose statements were specific to the source (the energy rise), a station with a different climate (Huairou).
* Every target-task was scored once on its hold-out with set-ups fixed in advance; only L3 was chosen on the target's
  development splits. One seed; the differences on the anomaly tasks rest on few events ([§2](#2-the-pairs)).
* The crop pair was not run, because no second dataset exists that is not a copy of the first
  ([§2](#2-the-pairs)); the multiclass rule stays untested.
