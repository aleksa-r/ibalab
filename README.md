# ibalab

[![CI](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml/badge.svg)](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**English** · [Srpski](README.sr.md)

**Interpretable models from logical formulas.** ibalab builds prediction models whose inputs are a few logical
statements about groups of variables, such as *"dew point is NOT high AND air density is high"*. Each statement holds
to a degree between 0 and 1, computed with Radojević's **Interpolative Boolean Algebra (IBA)**, and a linear model
weighs the statements: one statement per group, one weight per statement. The toolkit handles regression, binary,
multiclass and multilabel classification and anomaly detection, on time series and ordinary tables, including
multimodal data (images, motion, text) through embeddings.

This document describes the method (§1), every configuration option (§2), the 21 tasks on 15 public datasets and how
each was modelled (§3), the experiments (§4) and their final results (§5). How the method was developed, experiment by
experiment, is recorded separately in [docs/HISTORY.md](docs/HISTORY.md).

SUMMARY_TODO

**Contents:** [1 Method](#1-method) · [2 Configuration](#2-configuration) · [3 Data and tasks](#3-data-and-tasks) ·
[4 Experiments](#4-experiments) · [5 Results](#5-results) · [6 Using ibalab](#6-using-ibalab) ·
[7 Repository](#7-repository) · [8 References](#8-references)

## 1. Method

```
 data ─► transformations ─► groups G₁…Gₘ ─► primary attributes aᵢ ∈ [0,1] ─► one logical function φₖ per group ─► model
        (causal: diff,     (expert, or      ("xᵢ is high", min-max or rank;   (a conjunction of literals; its GBP   (logical aggregation:
         z-score, lag…)     clustering)      "xᵢ is about v" per class;        φₖ⊗ ∈ [0,1] is one input; found     ŷ = w₀ + Σ wₖ φₖ⊗,
                                             embeddings → prototypes)          from correlations and by search)     or a boosted model)
 everything learned (scaling, groups, formulas, search, model) is learned on the training rows of each split only
```

### 1.1 Interpolative Boolean Algebra

IBA is a real-valued realisation of a finite Boolean algebra that keeps all Boolean laws (Radojević, 2000, 2008). In
Radojević's notation:

* $\Omega=\{a_1,\dots,a_n\}$ is a finite set of **primary attributes** and $BA(\Omega)$ the Boolean algebra they
  generate. Every attribute has a value $a_i(x)\in[0,1]$ for an object $x$ (here: a row of data).
* Every element $\varphi\in BA(\Omega)$ (a **logical function** of the attributes) is a disjunction of **atoms**
  $\alpha(S)=\bigwedge_{a_i\in S}a_i\wedge\bigwedge_{a_j\in\Omega\setminus S}\neg a_j$, $S\subseteq\Omega$. Which
  atoms it contains is its **structure** $\sigma_\varphi(S)\in\{0,1\}$. The structure does not depend on values,
  which is why every Boolean law (excluded middle, contradiction, De Morgan…) holds for any values in $[0,1]$.
* The value of $\varphi$ is its **generalized Boolean polynomial** (GBP), below, with a **generalized product**
  $\otimes$: a t-norm under which every atom stays non-negative. The ordinary product $a\otimes b=ab$ suits attributes
  treated as independent; $a\otimes b=\min(a,b)$ suits attributes that measure the same quantity.

```math
\varphi^{\otimes}(x)=\sum_{S\subseteq\Omega}\sigma_\varphi(S)\,\alpha^{\otimes}(S)(x),\qquad \alpha^{\otimes}(S)(x)=\sum_{K\subseteq\Omega\setminus S}(-1)^{|K|}\bigotimes_{a_i\in S\cup K}a_i(x)
```

* In practice $(\varphi\wedge\psi)^{\otimes}=\varphi^{\otimes}\otimes\psi^{\otimes}$,
  $(\neg\varphi)^{\otimes}=1-\varphi^{\otimes}$ and
  $(\varphi\vee\psi)^{\otimes}=\varphi^{\otimes}+\psi^{\otimes}-(\varphi\wedge\psi)^{\otimes}$; for example
  $(a\wedge\neg b)^{\otimes}=a-a\otimes b$, which under the product is $a(1-b)$.
* **Logical aggregation** combines several logical functions into one value,
  $\mathrm{LA}=\sum_i w_i\,\varphi_i^{\otimes}$ with $w_i\ge0$, $\sum_i w_i=1$.

### 1.2 From data to primary attributes

Each variable $x$ (raw or transformed, §1.6) becomes the primary attribute $a$ = *"x is high"*, scaled to
$[0.01, 0.99]$ on the training rows only:

* **min-max**: linear between the training minimum and maximum (the scaling of the original IBA method);
* **rank**: the share of training values below $x$ (robust to outliers).

For classes, a variable can also give *"x is about v"*: a bell-shaped attribute around the class's training median
$v$, with the class's robust spread as width. It describes classes that live in a band of a variable ("pH is about
6.5"), which "x is high" cannot. An **embedding** (a learned vector per row: a sky image, body motion, tweets) is
summarised into a few attributes with a meaning before it enters a formula: cosine similarity to $k$ prototypes
(k-means centres of the training embeddings, "the sky looks like prototype 2"), a supervised probe's score, or
principal components. Its raw dimensions with $1-x$ as negation are available as an ablation; they are valid algebra
but say nothing a reader can use.

### 1.3 One logical function per group

The variables are arranged in **groups** $G_1,\dots,G_m$ (temperature, humidity, the motor's electrical state…), each
with its own attributes $\Omega_k$. Groups come with each dataset (expert groups) or are found by clustering the
Spearman correlations of the training rows (hierarchical, spectral, k-means or VARCLUS; groups larger than a limit are
split again). For every group the method chooses one logical function $\varphi_k\in BA(\Omega_k)$ of a readable form:
a **conjunction of at most $L$ literals** on different attributes, where a literal is an attribute $a$ or its
negation $\neg a$. With asserted attributes $A_k$ and negated attributes $N_k$ its GBP is

```math
\varphi_k^{\otimes}=\sum_{K\subseteq N_k}(-1)^{|K|}\bigotimes_{a\in A_k\cup K}a \;\overset{\otimes=\cdot}{=}\;\prod_{a\in A_k}a\prod_{b\in N_k}(1-b)
```

For example *"vapour pressure deficit is high AND wind speed is NOT high"* has the value $a(1-b)$. A group can also be
switched off ($\varphi_k$ absent). The limit $L$ is a fixed number or grows with the group's number of variables $n$
($\lceil\sqrt n\rceil$ or $1+\lfloor\log_2 n\rfloor$). Conjunctions keep the statements short; under the product a long
conjunction has values near $2^{-L}$ and carries little signal, so $L$ stays small.

### 1.4 Finding the formulas

* **Starting formula from training correlations**: per group, the literal most associated with the target (Spearman
  correlation; the correlation ratio for classes), then further literals while the association of the conjunction
  grows by at least 2 %.
* **Search**: a discrete **artificial bee colony** (ABC; Karaboga, 2005) improves the formulas of all groups at once.
  Employed bees try one move per formula set (add, drop, negate or swap a literal, or switch a group on or off),
  onlookers concentrate on the better sets, scouts restart sets that stopped improving near the start. A formula set is
  scored by the loss of the linear model on **inner folds of the training rows**, times
  $(1+\lambda\cdot\text{number of literals})$, $\lambda=0.002$; the budget counts distinct formula sets (400 by
  default). Random search with the same budget is the control.
* Other starts: random, empty (the search builds the formulas), manual, or formulas proposed by a language model from
  the variable descriptions only (never the data), stored once in [`priors/`](priors).
* **Several classes**: each class gets its own formula set (that class against the rest). **Several labels**
  (multilabel): each label is a binary model with its own formula set, on the same splits.

### 1.5 The model on top: logical aggregation

The readable model is a linear model on the GBP values,

```math
\hat y=w_0+\sum_{k=1}^{m}w_k\,\varphi_k^{\otimes}(x)
```

(ridge regression for numbers, logistic regression for classes, one score per class for several classes). It is a
generalised logical aggregation: the weights are free and signed rather than convex, so a statement can raise or lower
the prediction, and a weight whose sign contradicts the meaning of its statement is visible. The **contribution** of a
statement to one prediction is $w_k$ times its standardised value. With the **log link** the model sees
$\log\varphi_k^{\otimes}$: a product of literals becomes a sum of log-degrees, which the linear model weighs like a
naive-Bayes score. LightGBM or XGBoost can replace the linear model; they predict a little better on some tasks but
cannot be read as one weight per statement.

### 1.6 Transformations and evaluation without leakage

* **Transformations** are computed causally (row $t$ uses rows up to $t$ only) and never across a block (an
  experiment, a day, a stock): change over `lag` rows, z-score against the last `window` rows, lagged value, rolling
  mean or standard deviation, $\log(1+x)$. A derived variable stays in its variable's group. The recipe can be fixed
  or chosen per group on inner folds.
* **Hold-out.** The final part of every dataset is kept aside: the last 15 % of a time series, the last blocks of a
  blocked dataset, a stratified 15 % of a table, or the dataset's own test set. It is used once per set-up
  (**confirmation**).
* **Development splits** of the rest decide everything else: expanding-window walk-forward for time series, with a gap
  of as many rows as the label looks ahead (purge), whole blocks for blocked data, stratified folds for tables.
  **Inner folds** follow the same rules inside the training rows and serve the search and the transformation choice
  only. **Rolling windows** cut the hold-out into three consecutive windows, each trained on everything before it.
* **Paired tests** compare two set-ups on identical test rows: moving-block bootstrap confidence intervals,
  Diebold–Mariano tests with HAC variance, and Nadeau–Bengio corrected t-tests over development splits.

## 2. Configuration

One YAML file describes a complete study; every option has a default, so a minimal study needs only `data` and
`task`. The app writes the same file.

```yaml
name: jena-frost
data: {source: jena}
task: {kind: binary}                              # frost within 24 h
transforms: {default: [raw, diff], select: auto}  # recipe chosen per group
groups: {mode: auto, method: hierarchical}        # clustered groups
iba: {scaler: minmax, max_literals: 2, init: correlation, search: abc, budget: 400}
estimator: {name: linear}
evaluation: {stage: development, n_splits: 4}
```

| option | values (default first) | meaning |
|---|---|---|
| `data.source` | `occupancy`, `jena`, `ett`, `ett2`, `beijing`, `skab`, `smd`, `appliances`, `crop`, `drybean`, `skippd`, `dsads`, `stocknet`, `emotions`, `yeast`, `csv` | built-in dataset, or your own CSV (`params: {path, target, kind, time_column, block_column, …}`) |
| `data.max_rows` | none / number | keep the last rows (time series) or a stratified sample |
| `task.kind` | `regression`, `binary`, `multiclass`, `anomaly`, `multilabel` | what is predicted; metric RMSE, log loss, log loss, PR-AUC, mean log loss over labels |
| `task.target` | the dataset's default | target column |
| `task.horizon` | 0 | predict the target this many rows ahead (time series) |
| `task.target_transform` | `level`, `change` | predict the value or its change from now |
| `task.threshold_quantile` | none / 0–1 | binary task from a numeric target: 1 above this training quantile |
| `task.labels` | the dataset's labels | the 0/1 columns of a multilabel task |
| `transforms.default` | `[raw]`; any of `raw`, `diff`, `zscore`, `lag`, `rolling_mean`, `rolling_std`, `log` | derived variables for every column |
| `transforms.windows`, `lags` | `[24]`, `[1]` | window of z-score and rolling statistics; lag of `lag` and `diff` |
| `transforms.per_group` | `{}` | a recipe for named groups |
| `transforms.select` | none, `auto` | each group picks its recipe from `candidates` on inner folds |
| `groups.mode` | `source`, `manual`, `auto`, `single`, `none` | expert groups, your own, clustering, one group, one variable per group |
| `groups.method` | `hierarchical`, `spectral`, `kmeans`, `varclus` | clustering of the training correlations |
| `groups.k`, `k_range` | `auto`, `[2, 12]` | number of groups, or its range for silhouette / eigengap / Kaiser estimation |
| `groups.max_group_size` | 8 | larger clusters are split again |
| `groups.include`, `exclude` | all | groups (and `emb:<name>` embeddings) to use or leave out |
| `embeddings.mode` | `prototype`, `probe`, `pca`, `raw`, `exclude` | how an embedding becomes attributes |
| `embeddings.n_components` | 4 | prototypes / components |
| `iba.scaler` | `rank`, `minmax` | how "x is high" is measured |
| `iba.tnorm` | `product`, `minimum` | the generalized product ⊗ |
| `iba.max_literals` | 2; a number, `sqrt`, `log2` | literal limit $L$ per formula |
| `iba.init` | `correlation`, `random`, `empty`, `manual`, `llm` | starting formula (`manual_formula`, `llm_formula_file`) |
| `iba.search` | `none`, `abc`, `random` | formula search |
| `iba.budget`, `colony`, `literal_penalty` | 400, 16, 0.002 | distinct formula sets evaluated, colony size, $\lambda$ |
| `iba.per_class` | false | one formula set per class (multiclass) |
| `iba.about` | false | add "x is about v" attributes per class |
| `iba.link` | `identity`, `log` | formula values or their logarithms enter the model |
| `iba.seed` | 0 | seed of the start, the search and the clustering |
| `iba.representation` | `iba`; `raw`, `lasso`, `pca`, `group_pca`, `raw_about` | IBA formulas, or a comparison representation (below) |
| `estimator.name` | `linear`; `lightgbm`, `xgboost`, `isolation_forest`, `ebm`, `ebm_full`, `tree`, `rulefit`, `symreg` | model on top; `params` passes its settings |
| `evaluation.stage` | `development`, `confirmation`, `rolling` | splits of the development part, the hold-out, or the hold-out in `windows` windows |
| `evaluation.n_splits`, `repeats`, `inner_splits` | 4, 1, 3 | development splits, repeats of stratified folds, inner folds |
| `evaluation.test_fraction`, `seed` | 0.15, 0 | hold-out share (unless the source has its own test set); seed of the splits |

**Comparison models** run through the same pipeline, on the same splits and the same variables (the selected groups'
columns with their transformations, and the embeddings as raw dimensions): `iba.representation: raw` with a linear
model, LightGBM, XGBoost, an Explainable Boosting Machine (`ebm`: 4 bags and 10 interactions; `ebm_full`: interpret's
defaults), a decision tree (`tree`), RuleFit (`rulefit`) or symbolic regression (`symreg`, gplearn); `lasso`
(L1 selection, then the linear model); `pca` and `group_pca` (one component per group); and for multiclass `raw_about`
(a linear model on the same "about" attributes the formulas use, without formulas). Install them with
`pip install -e ".[baselines]"`.

## 3. Data and tasks

### 3.1 Tasks

Twenty-one tasks on fifteen public datasets. Each domain has a **first dataset**, on which the set-ups were tuned, and
where one was available a **second dataset** that played no part in choosing anything (ETTh1 → ETTh2, Jena → Beijing,
SKAB → SMD, occupancy → appliances, crop → Dry Bean). StockNet (finance with tweets) and the two multilabel datasets
were added as separate tests. The task id is the name used in every results table. The table is generated from the
data by [`scripts/task_table.py`](scripts/task_table.py).

<!-- tasks:start -->
| task | domain | dataset | predicts | metric | development / hold-out rows | inputs (groups) | held out by | experiments |
|---|---|---|---|---|---|---|---|---|
| ett_change | energy | ETTh1 transformer | oil temperature change over 6 h | RMSE ↓ | 14,795 / 2,613 | 11 (5) | last period | E0–E10, E12–E14, E17, E19 |
| ett_rise | energy | ETTh1 transformer | large oil-temperature rise (top 20%) | log loss ↓ | 14,795 / 2,613 | 11 (5) | last period | E0–E10, E12–E14, E17, E19 |
| ett2_change | energy | ETTh2 transformer | oil temperature change over 6 h | RMSE ↓ | 14,795 / 2,613 | 11 (5) | last period | E13, E15, E17 |
| ett2_rise | energy | ETTh2 transformer | large oil-temperature rise (top 20%) | log loss ↓ | 14,795 / 2,613 | 11 (5) | last period | E13, E15, E17 |
| jena_change | weather | Jena station | temperature change over 6 h | RMSE ↓ | 59,505 / 10,506 | 19 (5) | last period | E0–E10, E12–E14, E17, E19 |
| jena_frost | weather | Jena station | frost within 24 h | log loss ↓ | 59,505 / 10,506 | 19 (5) | last period | E0–E10, E12–E14, E17, E19 |
| beijing_change | weather | Beijing Aotizhongxin | temperature change over 6 h | RMSE ↓ | 29,760 / 5,256 | 17 (6) | last period | E13, E15, E17 |
| beijing_frost | weather | Beijing Aotizhongxin | frost within 24 h | log loss ↓ | 29,760 / 5,256 | 17 (6) | last period | E13, E15, E17 |
| skab | industrial anomalies | SKAB pump and valve testbed | anomalous reading | PR-AUC ↑ | 6,751 / 1,178 | 8 (4) | unseen experiments | E0–E10, E12–E14, E17, E19 |
| smd | industrial anomalies | SMD server machine-1-1 | anomalous reading | PR-AUC ↑ | 24,207 / 4,272 | 32 (1) | last period | E13, E15, E17 |
| occupancy | buildings | Office occupancy (UCI) | room occupied | log loss ↓ | 8,143 / 12,417 | 8 (4) | two fixed test periods | E0–E10, E12–E14, E17, E19 |
| appliances_change | buildings | Appliances energy (UCI) | change in appliance energy next hour | RMSE ↓ | 16,759 / 2,959 | 30 (12) | last period | E13, E15, E17 |
| appliances_spike | buildings | Appliances energy (UCI) | large rise in appliance energy (top 20%) | log loss ↓ | 16,759 / 2,959 | 30 (12) | last period | E13, E15, E17 |
| crop | agriculture | Crop recommendation | which of 22 crops suits the field | log loss ↓ | 1,870 / 330 | 7 (2) | stratified sample | E0–E10, E12–E14, E17, E19, E16 |
| drybean | agriculture | Dry Bean (UCI) | which of 7 bean varieties | log loss ↓ | 11,569 / 2,042 | 16 (3) | stratified sample | E13, E15, E17 |
| dsads | human activity, multimodal | DSADS, 5 body-worn IMUs + motion embedding | which of 19 activities | log loss ↓ | 6,840 / 2,280 | 90 + 16 embedding (15 + emb) | unseen people | E0–E10, E12–E14, E17, E19, E16 |
| skippd | solar energy, multimodal | SKIPP'D sky images + weather | PV power 15 min ahead | RMSE ↓ | 10,616 / 1,773 | 18 + 64 embedding (4 + emb) | unseen days | E0–E10, E12–E14, E17, E19 |
| stocknet_up | finance, text | StockNet: 88 US stocks + tweets | stock closes up next day | log loss ↓ | 22,883 / 3,720 | 14 + 32 embedding (7 + emb) | the paper's test period | E11, E17 |
| stocknet_size | finance, text | StockNet: 88 US stocks + tweets | size of next day's move | RMSE ↓ | 37,834 / 5,568 | 14 + 32 embedding (7 + emb) | the paper's test period | E11, E17 |
| emotions | multilabel | Emotions in music (MULAN) | which of 6 emotions a song carries (several) | log loss ↓ | 504 / 89 | 72 (9) | stratified sample | E17, E18 |
| yeast | multilabel | Yeast genes (MULAN) | which of 14 gene functions (several) | log loss ↓ | 2,054 / 363 | 103 (1) | stratified sample | E17, E18 |
<!-- tasks:end -->

| source | dataset | licence |
|---|---|---|
| `ett`, `ett2` | [ETDataset](https://github.com/zhouhaoyi/ETDataset) electricity transformers, hourly (Zhou et al., AAAI 2021) | CC BY-ND 4.0 |
| `jena` | Jena climate station (MPI-BGC), hourly 2009–16 | free for research |
| `beijing` | [Beijing multi-site air quality](https://archive.ics.uci.edu/dataset/501) (UCI), Aotizhongxin site | CC BY 4.0 |
| `skab` | [SKAB](https://github.com/waico/SKAB) Skoltech pump and valve testbed | GPL-3.0 |
| `smd` | [Server Machine Dataset](https://github.com/NetManAIOps/OmniAnomaly) (OmniAnomaly), machine-1-1 | MIT |
| `occupancy` | [Occupancy detection](https://archive.ics.uci.edu/dataset/357) (UCI) | CC BY 4.0 |
| `appliances` | [Appliances energy prediction](https://archive.ics.uci.edu/dataset/374) (UCI) | CC BY 4.0 |
| `crop` | Crop recommendation (soil nutrients and climate), Hugging Face mirror | not stated by the mirror |
| `drybean` | [Dry Bean](https://archive.ics.uci.edu/dataset/602) (UCI) | CC BY 4.0 |
| `dsads` | [Daily and sports activities](https://archive.ics.uci.edu/dataset/256) (UCI) + motion embedding | CC BY 4.0 |
| `skippd` | SKIPP'D (Stanford) sky images + PV + weather forecast, via [skycast](https://github.com/aleksa-r/skycast) | CC BY 4.0 |
| `stocknet` | [StockNet](https://github.com/yumoxu/stocknet-dataset) prices and tweets (Xu and Cohen, ACL 2018) + FinBERT / BGE embeddings | MIT |
| `emotions`, `yeast` | [MULAN multilabel benchmarks](https://mulan.sourceforge.net/datasets-mlc.html) | research use |
| `csv` | your own file | yours |

All download on first use (cached in `~/.cache/ibalab`) except the multimodal and StockNet frames, which ship with the
package. The sky-image and motion embeddings come from models trained in the sister projects
[skycast](https://github.com/aleksa-r/skycast) (a sky-image CNN) and [motionprint](https://github.com/aleksa-r/motionprint)
(a motion VAE), only on data outside the rows used here ([`scripts/build_multimodal.py`](scripts/build_multimodal.py));
the tweet embeddings are FinBERT and BGE-small sentence vectors reduced by principal components fitted before the test
period ([`scripts/build_stocknet.py`](scripts/build_stocknet.py)).

### 3.2 How each task was modelled

Every task is modelled the same way, with three IBA set-ups and the comparison models, all on the same splits:

* **IBA default**: rank attributes, expert groups, at most two literals, no search, linear model.
* **IBA readable**: one formula per group under the linear model. On the first nine tasks it was **tuned** in
  development (E9, E10, E16: every combination of attribute scaling, grouping, literal limit, transformations, model on
  top and search); on the second datasets and the multilabel tasks it is **one recipe fixed in advance** (min-max
  attributes, literal limit $\lceil\sqrt n\rceil$, transformations chosen per group, per-class formulas with "about"
  attributes and the log link for classes, clustered groups where a dataset has no named groups); on StockNet it is the
  set-up chosen in its own development (E11).
* **IBA overall**: the best development set-up of any kind; it may use one variable per group or a boosted model on
  top, so it is not always readable.
* **Comparison models** on the same variables. On the first nine tasks they were tuned on the same development splits
  (E19: transformation recipe × main hyperparameters); elsewhere they keep standard settings, as the IBA recipe does.

The table lists what was confirmed on the hold-out ([`scripts/setup_table.py`](scripts/setup_table.py) reads it from
the experiment specs).

<!-- setups:start -->
<!-- setups:end -->

## 4. Experiments

Every experiment is a YAML spec in [`experiments/`](experiments) that expands to datasets × variants × seeds; the
runner runs them in parallel, resumes after an interruption and skips finished studies by their configuration
fingerprint. Each has a report in [`docs/results/`](docs/results) with paired tests on identical test rows.

```bash
python -m ibalab.experiments run experiments/E12_confirmation.yaml --jobs 4
python -m ibalab.experiments report experiments/E12_confirmation.yaml   # -> docs/results/E12_confirmation_confirmation.md
```

The final results rest on these experiments:

| id | stage | what it does | report |
|---|---|---|---|
| E9, E16 | development | Tune the IBA set-up per task on the first nine tasks: every combination of attribute scaling (2) × grouping (expert, one per variable, four clustering methods) × literal limit (3) × model on top (3) × transformations or embedding mode; for multiclass also "about" attributes and the log link | [E9](docs/results/E9_tuning_summary.md), [E16](docs/results/E16_multiclass_tuning_development.md) |
| E10 | development | Take the three best readable set-ups and the best overall per task; add the bee-colony search (3 seeds), transformations chosen per group and the language-model start | [E10](docs/results/E10_search_development.md) |
| E19 | development | Tune the comparison models on the same splits: transformation recipe × main hyperparameters | [E19](docs/results/E19_baseline_tuning_summary.md) |
| E12 | confirmation | The chosen IBA set-ups and the comparison models (tuned and standard) on the hold-out of the first nine tasks | [E12](docs/results/E12_confirmation_confirmation.md) |
| E15 | development, confirmation | Second datasets (ETTh2, Beijing, SMD, appliances, Dry Bean): one recipe fixed before they were seen | [E15](docs/results/E15_second_datasets_confirmation_confirmation.md) |
| E11 | development, confirmation | StockNet: prices and tweets (counts, FinBERT sentiment, FinBERT and BGE embeddings as prototypes) | [E11](docs/results/E11_stocknet_confirmation.md), [baselines](docs/results/E11_stocknet_baselines_confirmation.md) |
| E18 | development, confirmation | Multilabel tasks (Emotions, Yeast) by binary relevance | [E18](docs/results/E18_multilabel_confirmation_confirmation.md) |
| E13 | rolling | The confirmed set-ups over three consecutive hold-out windows instead of one | [E13](docs/results/E13_rolling_summary.md) |
| E14 | confirmation | Ten seeds of the search, on two machines | [E14](docs/results/E14_seeds_confirmation.md) |
| E17 | development | Interpretability measured: size, stability across splits and seeds, faithfulness | [E17](docs/results/E17_interpretability.md) |

Experiments E0–E8 decided the first design one choice at a time and are described, with their results, in
[docs/HISTORY.md](docs/HISTORY.md).

## 5. Results

<!-- results:start -->
RESULTS_TODO
<!-- results:end -->

## 6. Using ibalab

### Install

```bash
git clone https://github.com/aleksa-r/ibalab && cd ibalab
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[app]"         # add ,baselines for the comparison models, ,llm for language-model priors, ,dev for tests
```

### Python

```python
from ibalab import StudyConfig, run_study

cfg = StudyConfig.from_dict({
    "data": {"source": "occupancy"},
    "task": {"kind": "binary"},
    "iba": {"scaler": "minmax", "search": "abc", "budget": 200},
})
res = run_study(cfg)
print(res.metrics)                       # log_loss, roc_auc, ...
print(res.splits[-1].info["formula"])    # {'light': 'Light high', 'air': 'CO2 high', ...}
```

### Command line

```bash
ibalab sources                                   # the built-in datasets
ibalab run configs/studies/occupancy.yaml        # metrics and formulas per split
ibalab run configs/studies/occupancy.yaml --stage confirmation
```

### The app

```bash
streamlit run app/streamlit_app.py
```

The app builds a model step by step (data and task, groups, transformations, attributes and formulas, model and
evaluation), explains every option behind an ℹ️ button and the whole method in its *Guide* tab, and is available in
English and Serbian (switch at the top of the sidebar). It shows each group's statement as a sentence, as a logical
function and as its GBP, explains single predictions, compares the set-up with other models and exports it as YAML.
[docs/DEMO.md](docs/DEMO.md) walks through it on a CSV of your own ([Serbian](docs/DEMO.sr.md)).

### Language-model priors (optional)

```bash
pip install -e ".[llm]"
echo "ANTHROPIC_API_KEY=..." > .env            # never committed
ibalab elicit --source jena --kind binary --out priors/jena_frost.yaml
```

The model receives only the dataset title, the target and each variable's description, never any values. The answer
is stored with its prompt hash and token usage, and `iba.init: llm` starts from it; the experiments read the stored
files and never call the API.

### Tests

```bash
pip install -e ".[dev,baselines]"
ruff check . && pytest -q
```

## 7. Repository

| path | contents |
|---|---|
| [`src/ibalab/`](src/ibalab) | the library: `algebra.py` (attributes, GBPs), `formula.py`, `search.py` (ABC), `grouping.py`, `features.py` (transformations), `embeddings.py`, `estimators.py`, `evaluation.py` (splits, metrics, tests), `pipeline.py`, `experiments.py`, `data/sources.py` |
| [`app/`](app) | the Streamlit app and its English / Serbian texts |
| [`experiments/`](experiments) | the experiment specs |
| [`docs/results/`](docs/results) | one report per experiment, [head to head](docs/results/HEAD_TO_HEAD.md) |
| [`docs/HISTORY.md`](docs/HISTORY.md) | how the method was developed (E0–E19) |
| [`docs/DESIGN.md`](docs/DESIGN.md) | software design |
| [`docs/DEMO.md`](docs/DEMO.md) | the app on your own CSV, step by step |
| [`scripts/`](scripts) | spec generators, table and figure scripts, data builders |
| [`configs/studies/`](configs/studies) | example study files |
| [`priors/`](priors) | stored language-model formulas |

## 8. References

- D. Radojević, *[0,1]-valued logic: A natural generalization of Boolean logic*, Yugoslav Journal of Operations
  Research 10(2), 185–216, 2000.
- D. Radojević, *Interpolative realization of Boolean algebra as a consistent frame for gradation and/or fuzziness*,
  in Forging New Frontiers: Fuzzy Pioneers II, Springer, 2008.
- D. Radojević, *Logical aggregation based on interpolative Boolean algebra*, Mathware & Soft Computing 15(1),
  125–141, 2008.
- D. Karaboga, *An idea based on honey bee swarm for numerical optimization*, Technical report TR06, Erciyes
  University, 2005.
- This package generalises the method of [iba-interpretable](https://github.com/aleksa-r/iba-interpretable), which
  applied IBA formulas to financial forecasting.

## Licence

Apache-2.0. The datasets keep their own licences (§3.1).
