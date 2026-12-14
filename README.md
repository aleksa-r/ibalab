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
| E9 | Round 2: 1,128 set-ups per task (scaling × grouping × literal limit × model × transformations) |
| E10 | Round 2: search, seeds, automatic transformations and LLM starts on the best set-ups |
| E11 | Finance with text: StockNet stocks and tweets, FinBERT and BGE embeddings |
| E12 | Round 2: the chosen set-ups on the held-out data |

### Results at a glance

Confirmation on held-out data (E8), never used while developing. The full discussion is in
[`docs/results/SUMMARY.md`](docs/results/SUMMARY.md).

| task | metric | IBA (default) | IBA + search | IBA + LLM start + search | IBA, min-max | raw, linear | raw, LightGBM |
|---|---|---|---|---|---|---|---|
| crop | log loss ↓ | 0.229 | 0.228 | 0.231 | 0.195 | 0.313 | **0.146** |
| dsads | log loss ↓ | 0.493 | 0.452 | 0.510 | 0.510 | **0.319** | 0.488 |
| ett_change | RMSE ↓ | 1.471 | 1.463 | 1.434 | **1.428** | 1.622 | 2.456 |
| ett_rise | log loss ↓ | 0.359 | **0.337** | 0.340 | 0.342 | 0.396 | 0.545 |
| jena_change | RMSE ↓ | 2.635 | 2.484 | 2.525 | 2.563 | 2.340 | **1.739** |
| jena_frost | log loss ↓ | 0.204 | 0.206 | 0.207 | 0.199 | **0.197** | 0.207 |
| occupancy | log loss ↓ | 0.134 | 0.065 | 0.065 | **0.059** | 0.070 | 0.096 |
| skab | PR-AUC ↑ | 0.361 | **0.474** | 0.366 | 0.390 | 0.367 | 0.420 |
| skippd | RMSE ↓ | 3.919 | 3.805 | **3.572** | 3.713 | 3.657 | 3.663 |

- An IBA model with 4–5 readable statements is the best model on 5 of 9 tasks.
- Gradient boosting on all raw variables keeps a clear lead on 24-h-ahead weather and crop choice.
- Correlation starts beat random ones everywhere.
- Formula search helps on most tasks.
- Language-model formulas are good starting points for the search.
- Min-max predicates beat rank predicates on 8 of 9 tasks: use `iba.scaler: minmax`. The library default
  stays `rank` only so that the reported experiments reproduce exactly.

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
