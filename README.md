# ibalab

[![CI](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml/badge.svg)](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**Interpretable models from logical formulas.** ibalab turns groups of variables into one readable
statement per group, such as *"light is high AND CO2 is NOT high"*, and feeds those statements to a small
model. The statements are graded rather than true/false, and they are combined with **Interpolative
Boolean Algebra (IBA)**. Each one is a number between 0 and 1, so a linear model on top stays readable:
one coefficient per statement.

It works for time series and ordinary tables, for regression, binary and multiclass classification and
anomaly detection. It can also use multimodal data, where an image or motion embedding becomes a few
readable predicates such as "looks like sky type 2".

```
variables ──► groups ──► predicates "x is high" ∈ [0,1] ──► one formula per group ──► model ──► prediction
 (raw or      (expert or   (rank or min-max scaling,          (≤ 2 literals, chosen     (linear,
 transformed)  clustering)  fitted on training rows)           from correlations and     LightGBM,
                                                               optionally searched)      XGBoost)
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

## Datasets

All are public and download on first use (cached in `~/.cache/ibalab`).

| source | domain | task(s) | evaluation | licence |
|---|---|---|---|---|
| `ett` | energy: ETTh1 electricity transformer, hourly | 6-h oil-temperature change; large rise | walk-forward | CC BY-ND 4.0 |
| `jena` | weather: Jena station (MPI-BGC), hourly 2009–16 | 6-h temperature change; frost within 24 h | walk-forward | free for research |
| `skab` | industry: Skoltech pump/valve testbed | anomaly | by experiment | GPL-3.0 |
| `occupancy` | buildings: office sensors (UCI) | room occupied | two fixed test periods | CC BY 4.0 |
| `crop` | agriculture: soil nutrients and climate | 22 crops (balanced) | stratified CV | not stated by the mirror |
| `skippd` | energy, **multimodal**: sky images + weather forecast + PV | PV power 15 min ahead | by day | CC BY 4.0 |
| `dsads` | sport, **multimodal**: 5 body-worn IMUs (UCI) | 19 activities | unseen people | CC BY 4.0 |
| `stocknet` | finance, **text**: 88 US stocks, prices + tweets (Xu and Cohen, ACL 2018) | next-day up/down; size of the move | walk-forward, paper's test period | MIT |
| `csv` | your own file | any | by type | yours |

The two multimodal frames ship with the package. Their embeddings come from models trained in sister
projects: [skycast](https://github.com/aleksa-r/skycast) (a sky-image CNN) and
[motionprint](https://github.com/aleksa-r/motionprint) (a motion VAE). Both were trained only on data
outside the rows used here; see [`scripts/build_multimodal.py`](scripts/build_multimodal.py).

## What you can configure

| section | options |
|---|---|
| `transforms` | raw, causal z-score, difference, lag, rolling mean / std, log; per group, or chosen per group automatically (`select: auto`) |
| `groups` | source (expert), manual, **auto** (hierarchical, spectral, k-means on correlations, VARCLUS; k fixed or estimated by silhouette / eigengap / Kaiser), single, none; include / exclude |
| `embeddings` | prototype similarity (default), supervised probe, PCA, raw dimensions (1 − x as negation), exclude |
| `iba` | scaler rank / min-max; t-norm product / minimum; max literals (a number, or `sqrt` / `log2` of each group's size); init correlation / random / empty / manual / LLM; search none / ABC / random; per-class formulas for multiclass |
| `estimator` | linear (ridge / logistic), LightGBM, XGBoost, isolation forest (anomaly) |
| `evaluation` | walk-forward, grouped or stratified CV; a confirmation hold-out kept aside |

Benchmarks that use the same pipeline: raw variables, PCA, one PCA component per group, lasso.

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
| E11 | Finance with text: StockNet stocks and tweets, FinBERT and BGE embeddings |
| E12 | Round 2: the chosen set-ups on the held-out data, against lasso, a decision tree, RuleFit, symbolic regression and EBM |
| E13 | The confirmation set-ups over three rolling held-out windows |
| E14 | Ten seeds of the search on two machines |
| E15 | A second dataset per domain (ETTh2, Beijing air, SMD servers, Appliances energy, Dry Bean), one recipe fixed in advance |
| E16 | Multiclass tuning: "x about v" predicates and the log link |

### Results at a glance

Held-out data only, never used while choosing the set-ups: the first nine tasks with set-ups tuned in development
(E9, E10, E16 → E12), the eight marked ² with one recipe fixed before they were seen (E15). The table is written by
`scripts/results_glance.py` from the result files. "IBA readable" is one formula per group under a linear model;
"IBA overall" is the best development set-up, which may use one variable per group or a boosted model on top;
"3 windows" is the readable set-up's mean ± sd over three rolling held-out windows (E13). Bold = best in the row.

<!-- glance:start -->
| task | metric | IBA default | IBA readable | IBA overall | readable, 3 windows | best other interpretable ¹ | raw linear | raw boosted ¹ |
|---|---|---|---|---|---|---|---|---|
| crop | log loss ↓ | 0.229 | 0.132 | **0.121** | 0.125 ± 0.057 | 0.127 (EBM) | 0.313 | 0.146 (LightGBM) |
| dsads | log loss ↓ | 0.493 | 0.316 | 0.316 | 0.316 ± 0.117 | **0.304** (EBM) | 0.319 | 0.488 (LightGBM) |
| ett_change | RMSE ↓ | 1.471 | 1.466 | 1.531 | 1.456 ± 0.145 | **1.420** (RuleFit) | 1.622 | 2.456 (LightGBM) |
| ett_rise | log loss ↓ | 0.359 | 0.376 | 0.365 | 0.374 ± 0.003 | **0.322** (SR) | 0.396 | 0.545 (LightGBM) |
| jena_change | RMSE ↓ | 2.635 | 2.404 | 1.753 | 2.396 ± 0.118 | 1.995 (EBM) | 2.340 | **1.739** (LightGBM) |
| jena_frost | log loss ↓ | 0.204 | 0.203 | 0.201 | 0.204 ± 0.130 | 0.197 (lasso) | **0.197** | 0.207 (LightGBM) |
| occupancy | log loss ↓ | 0.134 | 0.059 | 0.104 | 0.078 ± 0.023 | **0.054** (lasso) | 0.070 | 0.096 (LightGBM) |
| skab | PR-AUC ↑ | 0.361 | 0.364 | 0.398 | 0.337 ± 0.145 | **0.629** (RuleFit) | 0.367 | 0.420 (LightGBM) |
| skippd | RMSE ↓ | 3.919 | 3.629 | 3.629 | 3.213 ± 1.836 | **3.560** (lasso) | 3.657 | 3.663 (LightGBM) |
| appliances_change ² | RMSE ↓ | 0.366 | 0.357 | 0.350 | 0.350 ± 0.053 | **0.318** (RuleFit) | 0.334 | 0.376 (LightGBM) |
| appliances_spike ² | log loss ↓ | 0.392 | 0.383 | 0.386 | 0.390 ± 0.053 | 0.362 (tree) | 0.384 | **0.360** (XGBoost) |
| beijing_change ² | RMSE ↓ | 2.690 | 2.688 | 2.676 | 2.674 ± 0.120 | 2.262 (EBM) | 2.443 | **2.026** (LightGBM) |
| beijing_frost ² | log loss ↓ | 0.128 | 0.125 | 0.122 | 0.186 ± 0.045 | 0.120 (lasso) | **0.120** | 0.130 (XGBoost) |
| drybean ² | log loss ↓ | 0.197 | 0.189 | 0.186 | 0.189 ± 0.001 | 0.169 (EBM) | 0.195 | **0.164** (XGBoost) |
| ett2_change ² | RMSE ↓ | 4.094 | 4.023 | 3.949 | 4.000 ± 0.436 | 3.451 (tree) | 4.011 | **2.973** (XGBoost) |
| ett2_rise ² | log loss ↓ | 0.243 | 0.230 | 0.235 | 0.229 ± 0.011 | 0.207 (SR) | 0.217 | **0.190** (XGBoost) |
| smd ² | PR-AUC ↑ | 0.001 | **0.092** | 0.057 | 0.183 ± 0.236 | 0.011 (tree) | 0.007 | 0.008 (LightGBM) |
<!-- glance:end -->

¹ The best of several models picked on the hold-out itself (lasso, tree, RuleFit, symbolic regression, EBM;
LightGBM or XGBoost), so these two columns are flattering. The head-to-head comparison, one model at a time, is in
[`docs/results/HEAD_TO_HEAD.md`](docs/results/HEAD_TO_HEAD.md).

![Confirmation on held-out data](docs/figures/confirmation.png)

- **Readable IBA is on a par with established interpretable models**, not ahead of them: against lasso, a
  depth-4 tree, RuleFit and symbolic regression it wins on 6–9 of 14–17 tasks, within a few per cent either way.
  What it adds is the form: a few statements about named groups of variables (5–18 literals for one target).
- **Tuning pays off**: the tuned or fixed-recipe readable model beats the default IBA model on 16 of 17 tasks, and
  in 41 of 51 rolling held-out windows (E13).
- **Crop**: "about" predicates with the log link take crop from 0.229 to 0.121 log loss for the best set-up,
  ahead of EBM (0.127) and gradient boosting (0.146); the readable set-up gets 0.132.
- **Where IBA loses**: targets driven by fine non-linear detail of single variables (Jena, Beijing and ETTh2
  temperature change), where readable IBA's error is 33–38% higher than the best boosted model's.
- **SMD anomalies**: IBA with clustered groups is far ahead, but the hold-out holds only about seven anomalous
  rows.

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
