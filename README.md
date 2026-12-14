# ibalab

[![CI](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml/badge.svg)](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**Interpretable models from logical formulas.** ibalab turns groups of variables into one readable
statement per group, such as *"light is high AND CO2 is NOT high"*, and feeds those statements to a small
model. The statements are graded rather than true/false, and they are combined with **Interpolative
Boolean Algebra (IBA)**. Each one is a number between 0 and 1, so a linear model on top stays readable:
one coefficient per statement.

It works for time series and ordinary tables, for regression, binary, multiclass and multilabel
classification and anomaly detection. It can also use multimodal data, where an image or motion embedding becomes a few
readable predicates such as "looks like sky type 2".

```
variables ──► groups ──► predicates "x is high" ∈ [0,1] ──► one formula per group ──► model ──► prediction
 (raw or      (expert or   (rank or min-max scaling, or       (a few literals, chosen   (linear,
 transformed)  clustering)  "x about v" per class; fitted on   from correlations and     LightGBM,
                            training rows)                     optionally searched)      XGBoost)
```

## Why

Black-box models are hard to defend in front of domain experts. Linear models on hundreds of variables
are not much better. IBA keeps the model small and its inputs meaningful:

- **One feature per group.** Each feature is a logical statement about that group, for example
  "temperature is NOT high AND humidity is high". An expert can read it and argue with it.
- **Graded logic.** Interpolative Boolean Algebra (Radojević) is a consistent [0,1]-valued Boolean
  algebra. Negation is 1 − x, conjunction is the generalized product, and the Boolean laws still hold.
- **Leak-free by construction.** Scalers, groups, formulas and models are fitted on the training rows of
  each split only. Time series use walk-forward splits with a purge gap.

## Install

```bash
git clone https://github.com/aleksa-r/ibalab && cd ibalab
python -m venv .venv && source .venv/bin/activate
pip install -e ".[app]"        # add ,llm for language-model priors, ,dev for tests
```

## Quick start

```python
from ibalab import StudyConfig, run_study

cfg = StudyConfig.from_dict(
    {
        "data": {"source": "occupancy"},
        "task": {"kind": "binary"},
        "iba": {"init": "correlation", "search": "abc", "budget": 200},
    }
)
res = run_study(cfg)
print(res.metrics)  # log_loss, roc_auc, ...
print(res.splits[-1].info["formula"])  # {'light': 'Light NOT high', 'air': 'CO2 NOT high', ...}
```

Or from the command line with a YAML study file (see [`configs/studies`](configs/studies)):

```bash
ibalab sources                                   # list the built-in datasets
ibalab run configs/studies/occupancy.yaml        # metrics and formulas per split
streamlit run app/streamlit_app.py               # the configurable app
```

**Your own data:** [docs/DEMO.md](docs/DEMO.md) walks through the app step by step on a CSV of hourly air
quality (forecasting high PM2.5 six hours ahead), with screenshots: upload, groups, transformations, formulas,
benchmarks, explanations and exporting the set-up to YAML.

## Tasks and datasets

Twenty-one tasks on fifteen public datasets. Each domain has a first dataset, used to develop and tune the method
(E0–E14), and where one was available a second dataset that played no part in choosing anything (E15): ETTh1 ↔
ETTh2, Jena ↔ Beijing, SKAB ↔ SMD, occupancy ↔ appliances, crop ↔ Dry Bean. DSADS, SKIPP'D and StockNet have no
second dataset; the two multilabel datasets (E18) are a pair of their own. The task id is the name used in every
results table. The table is written by `scripts/task_table.py` from the data.

<!-- tasks:start -->
| task | domain | dataset | predicts | metric | development / hold-out rows | inputs (groups) | held out by | experiments |
|---|---|---|---|---|---|---|---|---|
| ett_change | energy | ETTh1 transformer | oil temperature change over 6 h | RMSE ↓ | 14,795 / 2,613 | 11 (5) | last period | E0–E14, E17 |
| ett_rise | energy | ETTh1 transformer | large oil-temperature rise (top 20%) | log loss ↓ | 14,795 / 2,613 | 11 (5) | last period | E0–E14, E17 |
| ett2_change | energy | ETTh2 transformer | oil temperature change over 6 h | RMSE ↓ | 14,795 / 2,613 | 11 (5) | last period | E13, E15, E17 |
| ett2_rise | energy | ETTh2 transformer | large oil-temperature rise (top 20%) | log loss ↓ | 14,795 / 2,613 | 11 (5) | last period | E13, E15, E17 |
| jena_change | weather | Jena station | temperature change over 6 h | RMSE ↓ | 59,505 / 10,506 | 19 (5) | last period | E0–E14, E17 |
| jena_frost | weather | Jena station | frost within 24 h | log loss ↓ | 59,505 / 10,506 | 19 (5) | last period | E0–E14, E17 |
| beijing_change | weather | Beijing Aotizhongxin | temperature change over 6 h | RMSE ↓ | 29,760 / 5,256 | 17 (6) | last period | E13, E15, E17 |
| beijing_frost | weather | Beijing Aotizhongxin | frost within 24 h | log loss ↓ | 29,760 / 5,256 | 17 (6) | last period | E13, E15, E17 |
| skab | industrial anomalies | SKAB pump and valve testbed | anomalous reading | PR-AUC ↑ | 6,751 / 1,178 | 8 (4) | unseen experiments | E0–E14, E17 |
| smd | industrial anomalies | SMD server machine-1-1 | anomalous reading | PR-AUC ↑ | 24,207 / 4,272 | 32 (1) | last period | E13, E15, E17 |
| occupancy | buildings | Office occupancy (UCI) | room occupied | log loss ↓ | 8,143 / 12,417 | 8 (4) | two fixed test periods | E0–E14, E17 |
| appliances_change | buildings | Appliances energy (UCI) | change in appliance energy next hour | RMSE ↓ | 16,759 / 2,959 | 30 (12) | last period | E13, E15, E17 |
| appliances_spike | buildings | Appliances energy (UCI) | large rise in appliance energy (top 20%) | log loss ↓ | 16,759 / 2,959 | 30 (12) | last period | E13, E15, E17 |
| crop | agriculture | Crop recommendation | which of 22 crops suits the field | log loss ↓ | 1,870 / 330 | 7 (2) | stratified sample | E0–E14, E17 |
| drybean | agriculture | Dry Bean (UCI) | which of 7 bean varieties | log loss ↓ | 11,569 / 2,042 | 16 (3) | stratified sample | E13, E15, E17 |
| dsads | human activity, multimodal | DSADS, 5 body-worn IMUs + motion embedding | which of 19 activities | log loss ↓ | 6,840 / 2,280 | 90 + 16 embedding (15 + emb) | unseen people | E0–E14, E17 |
| skippd | solar energy, multimodal | SKIPP'D sky images + weather | PV power 15 min ahead | RMSE ↓ | 10,616 / 1,773 | 18 + 64 embedding (4 + emb) | unseen days | E0–E14, E17 |
| stocknet_up | finance, text | StockNet: 88 US stocks + tweets | stock closes up next day | log loss ↓ | 22,883 / 3,720 | 14 + 32 embedding (7 + emb) | the paper's test period | E11, E17 |
| stocknet_size | finance, text | StockNet: 88 US stocks + tweets | size of next day's move | RMSE ↓ | 37,834 / 5,568 | 14 + 32 embedding (7 + emb) | the paper's test period | E11, E17 |
| emotions | multilabel | Emotions in music (MULAN) | which of 6 emotions a song carries (several) | log loss ↓ | 504 / 89 | 72 (9) | stratified sample | E17, E18 |
| yeast | multilabel | Yeast genes (MULAN) | which of 14 gene functions (several) | log loss ↓ | 2,054 / 363 | 103 (1) | stratified sample | E17, E18 |
<!-- tasks:end -->

| source | dataset | licence |
|---|---|---|
| `ett`, `ett2` | [ETDataset](https://github.com/zhouhaoyi/ETDataset) electricity transformers, hourly | CC BY-ND 4.0 |
| `jena` | Jena climate station (MPI-BGC), hourly 2009–16 | free for research |
| `beijing` | [Beijing multi-site air quality](https://archive.ics.uci.edu/dataset/501) (UCI), Aotizhongxin site | CC BY 4.0 |
| `skab` | [SKAB](https://github.com/waico/SKAB) Skoltech pump and valve testbed | GPL-3.0 |
| `smd` | [Server Machine Dataset](https://github.com/NetManAIOps/OmniAnomaly) (OmniAnomaly), machine-1-1 | MIT |
| `occupancy` | [Occupancy detection](https://archive.ics.uci.edu/dataset/357) (UCI) | CC BY 4.0 |
| `appliances` | [Appliances energy prediction](https://archive.ics.uci.edu/dataset/374) (UCI) | CC BY 4.0 |
| `crop` | Crop recommendation (soil nutrients and climate) | not stated by the mirror |
| `drybean` | [Dry Bean](https://archive.ics.uci.edu/dataset/602) (UCI) | CC BY 4.0 |
| `dsads` | [Daily and sports activities](https://archive.ics.uci.edu/dataset/256) (UCI) + motion embedding | CC BY 4.0 |
| `skippd` | SKIPP'D (Stanford) sky images + PV + weather forecast, via [skycast](https://github.com/aleksa-r/skycast) | CC BY 4.0 |
| `stocknet` | [StockNet](https://github.com/yumoxu/stocknet-dataset) prices and tweets (Xu and Cohen, ACL 2018) + FinBERT / BGE embeddings | MIT |
| `emotions`, `yeast` | [MULAN multilabel benchmarks](https://mulan.sourceforge.net/datasets-mlc.html) | research use |
| `csv` | your own file | yours |

All download on first use (cached in `~/.cache/ibalab`) except the multimodal and StockNet frames, which ship with
the package. The multimodal embeddings come from models trained in sister
projects: [skycast](https://github.com/aleksa-r/skycast) (a sky-image CNN) and
[motionprint](https://github.com/aleksa-r/motionprint) (a motion VAE). Both were trained only on data
outside the rows used here; see [`scripts/build_multimodal.py`](scripts/build_multimodal.py).

## What you can configure

| section | options |
|---|---|
| `transforms` | raw, causal z-score, difference, lag, rolling mean / std, log; per group, or chosen per group automatically (`select: auto`) |
| `groups` | source (expert), manual, **auto** (hierarchical, spectral, k-means on correlations, VARCLUS; k fixed or estimated by silhouette / eigengap / Kaiser), single, none; include / exclude |
| `embeddings` | prototype similarity (default), supervised probe, PCA, raw dimensions (1 − x as negation), exclude |
| `task` | regression, binary (or a numeric target above a training quantile), multiclass, anomaly, multilabel (one formula set and one sigmoid per label); forecast horizon, predict the change |
| `iba` | scaler rank / min-max; t-norm product / minimum; max literals (a number, or `sqrt` / `log2` of each group's size); init correlation / random / empty / manual / LLM; search none / ABC / random; per-class formulas for multiclass, with "x about v" predicates and a log link |
| `estimator` | linear (ridge / logistic), LightGBM, XGBoost, isolation forest (anomaly) |
| `evaluation` | walk-forward, grouped or stratified CV; a confirmation hold-out kept aside, as one window or several rolling windows |

Benchmarks that use the same pipeline and splits (`iba.representation` / `estimator.name`): raw variables under
linear, LightGBM or XGBoost; PCA; one PCA component per group; lasso; a depth-4 decision tree; RuleFit; symbolic
regression (gplearn); Explainable Boosting Machines (light settings and interpret's defaults); and, for multiclass,
a linear model on the same "about" inputs the formulas use. Install them with `pip install -e ".[baselines]"`.

### Embeddings: why not just 1 − x per dimension?

IBA negation needs a predicate whose value means "how much does the statement hold". A single
dimension of a learned embedding has no such meaning, so "dimension 17 is NOT high" is valid algebra
but says nothing. By default ibalab clusters the training embeddings into a few prototypes and uses
cosine similarity to each prototype. That gives predicates like "the sky looks like prototype 2", and
the app describes each prototype by the training rows closest to it. Raw dimensions remain available as an ablation (experiment E5).

## Experiments

The specs live in [`experiments/`](experiments) and expand to datasets × variants × seeds. They run in
parallel and resume after an interruption. The report has paired tests on identical test rows
(moving-block bootstrap, Diebold–Mariano, Nadeau–Bengio corrected t):

```bash
python -m ibalab.experiments run experiments/E1_init.yaml --jobs 4
python -m ibalab.experiments report experiments/E1_init.yaml   # -> docs/results/E1_init_development.md
```

| id | question |
|---|---|
| E0 | How close do IBA formulas come to models on all raw variables (linear, LightGBM, XGBoost, PCA, lasso)? |
| E1 | Initial state: formulas from correlations vs random formulas |
| E2 | Does searching the formula space (artificial bee colony) improve on the start? |
| E3 | Design: rank vs min-max scaling, product vs minimum t-norm, 1 / 2 / 3 literals |
| E4 | Groups found by clustering vs expert groups |
| E5 | How embeddings should enter (prototype, probe, PCA, raw dims) |
| E6 | Multiclass: shared vs per-class formulas |
| E7 | Formulas proposed by a language model from variable descriptions only |
| E8 | Confirmation of the frozen variants on held-out data |
| E9 | Round 2: 1,692 set-ups per task (scaling × grouping × literal limit × model on top × transformations) |
| E10 | Round 2: search, seeds, automatic transformations and LLM starts on the best set-ups |
| E11 | Finance with text: StockNet stocks and tweets, FinBERT and BGE embeddings; the interpretable baselines on its test period |
| E12 | Round 2: the chosen set-ups on the held-out data, against lasso, a decision tree, RuleFit, symbolic regression and EBM |
| E13 | The confirmation set-ups over three rolling held-out windows |
| E14 | Ten seeds of the search on two machines |
| E15 | A second dataset per domain (ETTh2, Beijing air, SMD servers, Appliances energy, Dry Bean), one recipe fixed in advance |
| E16 | Multiclass tuning: "x about v" predicates and the log link |
| E17 | Interpretability measured: size, stability across splits and seeds, faithfulness |
| E18 | Multilabel tasks (Emotions, Yeast) by binary relevance |

### Results at a glance

Held-out data only, never used while choosing the set-ups: the first nine tasks with set-ups tuned in development
(E9, E10, E16 → E12), the eight marked ² with one recipe fixed before they were seen (E15), the two StockNet tasks ³
(E11) and the two multilabel tasks ⁴ (E18). The table is written by `scripts/results_glance.py` from the result
files. "IBA readable" is one formula per group under a linear model; "IBA overall" is the best development set-up,
which may use one variable per group or a boosted model on top; "3 windows" is the readable set-up's mean ± sd over
three rolling held-out windows (E13). Bold = best in the row.

<!-- glance:start -->
| task | metric | IBA default | IBA readable | IBA overall | readable, 3 windows | best other interpretable ¹ | raw linear | raw boosted ¹ |
|---|---|---|---|---|---|---|---|---|
| crop | log loss ↓ | 0.229 | 0.132 | 0.121 | 0.125 ± 0.057 | **0.121** (EBM full) | 0.313 | 0.146 (LightGBM) |
| dsads | log loss ↓ | 0.493 | 0.316 | 0.316 | 0.316 ± 0.117 | **0.293** (EBM full) | 0.319 | 0.488 (LightGBM) |
| ett_change | RMSE ↓ | 1.471 | 1.466 | 1.531 | 1.456 ± 0.145 | **1.420** (RuleFit) | 1.622 | 2.456 (LightGBM) |
| ett_rise | log loss ↓ | 0.359 | 0.376 | 0.365 | 0.374 ± 0.003 | **0.322** (SR) | 0.396 | 0.545 (LightGBM) |
| jena_change | RMSE ↓ | 2.635 | 2.404 | 1.753 | 2.396 ± 0.118 | 1.832 (EBM full) | 2.340 | **1.739** (LightGBM) |
| jena_frost | log loss ↓ | 0.204 | 0.203 | 0.201 | 0.204 ± 0.130 | 0.197 (lasso) | **0.197** | 0.207 (LightGBM) |
| occupancy | log loss ↓ | 0.134 | 0.05942 | 0.104 | 0.078 ± 0.023 | **0.05389** (lasso) | 0.06962 | 0.09568 (LightGBM) |
| skab | PR-AUC ↑ | 0.361 | 0.364 | 0.398 | 0.337 ± 0.145 | **0.629** (RuleFit) | 0.367 | 0.420 (LightGBM) |
| skippd | RMSE ↓ | 3.919 | 3.629 | 3.629 | 3.213 ± 1.836 | **3.560** (lasso) | 3.657 | 3.663 (LightGBM) |
| appliances_change ² | RMSE ↓ | 0.366 | 0.357 | 0.350 | 0.350 ± 0.053 | **0.318** (RuleFit) | 0.334 | 0.376 (LightGBM) |
| appliances_spike ² | log loss ↓ | 0.392 | 0.383 | 0.386 | 0.390 ± 0.053 | 0.362 (tree) | 0.384 | **0.360** (XGBoost) |
| beijing_change ² | RMSE ↓ | 2.690 | 2.688 | 2.676 | 2.674 ± 0.120 | 2.261 (EBM full) | 2.443 | **2.026** (LightGBM) |
| beijing_frost ² | log loss ↓ | 0.128 | 0.125 | 0.122 | 0.186 ± 0.045 | 0.120 (lasso) | **0.120** | 0.130 (XGBoost) |
| drybean ² | log loss ↓ | 0.197 | 0.189 | 0.186 | 0.189 ± 0.001 | 0.166 (EBM full) | 0.195 | **0.164** (XGBoost) |
| ett2_change ² | RMSE ↓ | 4.094 | 4.023 | 3.949 | 4.000 ± 0.436 | 3.451 (tree) | 4.011 | **2.973** (XGBoost) |
| ett2_rise ² | log loss ↓ | 0.243 | 0.230 | 0.235 | 0.229 ± 0.011 | 0.207 (SR) | 0.217 | **0.190** (XGBoost) |
| smd ² | PR-AUC ↑ | 0.001355 | **0.09162** | 0.0572 | 0.183 ± 0.236 | 0.01108 (tree) | 0.007099 | 0.007901 (LightGBM) |
| stocknet_size ³ | RMSE ↓ | 0.01108 | 0.01094 | 0.01094 |  | 0.01091 (RuleFit) | 0.01095 | **0.01087** (XGBoost) |
| stocknet_up ³ | log loss ↓ | 0.691 | 0.694 | 0.694 |  | **0.680** (tree) | 0.690 | 0.765 (LightGBM) |
| emotions ⁴ | log loss ↓ | 0.412 | 0.425 | 0.418 |  | **0.372** (EBM) | 0.441 | 0.375 (XGBoost) |
| yeast ⁴ | log loss ↓ | 0.480 | 0.450 | 0.453 |  | **0.423** (EBM) | 0.459 | 0.424 (XGBoost) |
<!-- glance:end -->

¹ The best of several models picked on the hold-out itself (lasso, tree, RuleFit, symbolic regression, EBM with
light and with default settings; LightGBM or XGBoost), so these two columns are flattering. The head-to-head
comparison, one model at a time, is in [`docs/results/HEAD_TO_HEAD.md`](docs/results/HEAD_TO_HEAD.md).
² Second dataset of its domain, one recipe fixed before it was seen (E15).
³ StockNet (E11): "IBA readable" is the set-up chosen in E11 development (formula search over prices, tweet
statistics and both tweet-embedding prototypes, three seeds); "IBA default" is the same inputs without search; the
raw models see every input including both raw embeddings.
⁴ Multilabel (E18): one binary model per label. "IBA readable" is the E15 recipe, "IBA overall" the recipe with
formula search (mean of three seeds); metric = log loss averaged over the labels.

![Confirmation on held-out data](docs/figures/confirmation.png)

- **Readable IBA is on a par with established interpretable models**, not ahead of them: against lasso, a
  depth-4 tree, RuleFit and symbolic regression it is better on 8–12 of 18–21 tasks, with median gaps between −2% and
  +3% ([head to head](docs/results/HEAD_TO_HEAD.md)). What it adds is the form: a few statements about named groups
  of variables (E17 below).
- **Tuning pays off**: the tuned or fixed-recipe readable model beats the default IBA model on 18 of 21 tasks, and
  in 41 of 51 rolling held-out windows (E13).
- **Crop**: "about" predicates with the log link take crop from 0.229 to 0.121 log loss for the best set-up,
  ahead of the light EBM (0.127) and gradient boosting (0.146); EBM with interpret's default settings ties at 0.121,
  and the readable set-up gets 0.132.
- **EBM** is the strongest interpretable baseline where the hold-out looks like the training data (crop, DSADS,
  Dry Bean, both multilabel tasks), but on time-series hold-outs that drift it is badly calibrated, so readable IBA
  is better on 11–12 of 20–21 tasks with a median gap of 8–9%. Interpret's default settings (much slower) do not
  change this; that run is still missing for appliances_change.
- **Where IBA loses**: targets driven by fine non-linear detail of single variables (Jena, Beijing and ETTh2
  temperature change), where readable IBA's error is 33–38% higher than the best boosted model's.
- **StockNet** ³: tweets and prices predict next-day direction barely better than chance (the best models reach log loss
  0.68–0.69 against 0.693 for a coin flip; the depth-4 tree is best, boosted models and EBM are worse than chance), and next-day move size only about 4% better
  than yesterday's move (XGBoost best, IBA within 1%).
- **Multilabel** ⁴: binary relevance works, and the recipe beats default IBA on Yeast (0.450 against 0.480), but
  not on Emotions, and EBM and XGBoost are about 6–13% better on both. Formulas per label add up (120 and 606
  literals).
- **SMD anomalies**: IBA with clustered groups is far ahead, but the hold-out holds only about seven anomalous
  rows.

### Interpretability, measured (E17)

Interpretability is measured, not only claimed, on the development splits of every task
([`docs/results/E17_interpretability.md`](docs/results/E17_interpretability.md)): **size** (what a reader reads),
**stability** (whether the same explanation comes back across splits, as the Jaccard similarity of its literals or
of the inputs it uses) and **faithfulness** (whether the terms the model weighs most are the ones whose removal
hurts most, as a Spearman correlation; models with a linear model on top).

<!-- interp:start -->
| model | tasks | median size | stability of the explanation | stability of the inputs | faithfulness |
|---|---|---|---|---|---|
| IBA readable | 21 | 9 literals | 0.40 | 0.66 | 0.61 |
| lasso | 21 | 13 inputs | 0.66 | 0.66 | 0.52 |
| decision tree (depth 4) | 21 | 15 leaves | 0.59 | 0.59 |  |
| RuleFit | 18 | 29 rules and terms | 0.63 | 0.63 |  |
| symbolic regression | 18 | 21 nodes | 0.50 | 0.50 |  |
<!-- interp:end -->

- **Smallest model**: for one target, readable IBA reads as 1–20 literals (median 8), against 13 inputs for lasso,
  15 leaves for the tree, 29 terms for RuleFit and 21 nodes for symbolic regression. With one formula set per class
  or label it gets long (Dry Bean 31, crop 136, Emotions 120, Yeast 606, DSADS 794 literals).
- **Most faithful**: the formula it weighs most is the one whose removal hurts most in 79% of splits (lasso: 62%).
- **Least stable at the level of literals**: it picks the same variables about as consistently as the baselines
  (0.66), but recombines them differently from split to split (0.40) and from search seed to seed (0.32). Consensus
  formulas, or a stability term in the search, are the next step.

All reports are in [`docs/results`](docs/results), and the design is in [`docs/DESIGN.md`](docs/DESIGN.md).

## Language-model priors (optional)

```bash
pip install -e ".[llm]"
echo "ANTHROPIC_API_KEY=..." > .env            # never committed
ibalab elicit --source jena --kind binary --out priors/jena_frost.yaml
```

The model receives only the dataset title, the target and each variable's description, never any
values. The answer is stored with the prompt hash and token usage, and `iba.init: llm` starts from it.

## Development

```bash
pip install -e ".[dev]"
ruff check . && pytest -q
```

## Background

This package is a generic rewrite of the methods in
[iba-interpretable](https://github.com/aleksa-r/iba-interpretable), which applied IBA formulas to
financial forecasting.

- D. Radojević, *Interpolative realization of Boolean algebra as a consistent frame for gradation and/or
  fuzziness*, in Forging New Frontiers: Fuzzy Pioneers II, Springer, 2008.

## Licence

Apache-2.0. The datasets keep their own licences (table above).
