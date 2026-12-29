# ibalab

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**English** · [Srpski](README.sr.md)

**Interpretable models from logical formulas.** ibalab builds prediction models whose inputs are a few logical
statements about groups of variables, such as *"dew point is NOT high AND air density is high"*. Each statement holds
to a degree between 0 and 1, computed with Radojević's **Interpolative Boolean Algebra (IBA)**, and a linear model
weighs the statements: one statement per group, one weight per statement. The toolkit handles regression, binary,
multiclass and multilabel classification and anomaly detection, on time series and ordinary tables, including
multimodal data (images, motion, text) through embeddings.

**Everything is configurable, in a YAML file or in the app.** Every step below (transformations, groups, attributes,
literal limit, search algorithm, model on top) is an option ([§2](#2-configuration)), and the Streamlit app sets each
one with a short explanation, in English or Serbian, on your own CSV file:
[a step-by-step demo](docs/DEMO.md) ([srpski](docs/DEMO.sr.md)). How one prediction is computed, number by number,
is shown in [docs/PREDICTION_WALKTHROUGH.md](docs/PREDICTION_WALKTHROUGH.md).

This document describes the method ([§1](#1-method)), every configuration option ([§2](#2-configuration)), the 22
tasks on 16 public datasets and how each was modelled ([§3](#3-data-and-tasks)), the experiments
([§4](#4-experiments)) and their final results ([§5](#5-results)). How the method was developed, experiment by
experiment, is recorded separately in [docs/HISTORY.md](docs/HISTORY.md).

**In short.**

* **The method.** Each group of variables gets one short logical statement, a conjunction of a few literals such as
  *"x is high"*, *"x is NOT high"* or *"x is about v"*, whose degree of truth in [0, 1] is its generalized Boolean
  polynomial; a linear model weighs the statements ([§1](#1-method)). A prediction is explained by a handful of
  statements and their weights.
* **Accuracy on 22 held-out tasks** ([§5](#5-results)). The readable model is about as accurate as a linear model on
  all the variables (better on 12 tasks, worse on 10, median gap +0.1 %) and better than the untuned IBA model on 18,
  with its model on top tuned like the comparison models (E23). It is level with a tuned decision tree (11 of 22) and
  ahead of RuleFit, symbolic regression and EBM on half of the tasks or more; lasso and boosted trees are more accurate
  by a median of 1–5 %, and by much more where the signal lies in thresholds and interactions.
* **Readability, measured** ([§5.4](#54-interpretability-measured)). For one target the readable model reads as a
  median of 9 literals, fewer than the inputs, leaves, rules or nodes of the other interpretable models (15–30), and
  the statement it weighs most is the one it relies on most in 74 % of the splits. With one formula set per class it grows long (130 literals on
  crop).
* **Weak spots** ([§5.6](#56-findings), [§5.7](#57-limitations)). With "about" attributes and the log link it is
  overconfident on people it has not seen (DSADS; a stronger penalty chosen in development cuts its log loss from 0.51
  to 0.38, still behind the linear model's 0.26); a recipe fixed in advance trails a linear model on new datasets;
  on PSM, the larger anomaly test, its statements did not carry over from the earlier anomalies to the later ones;
  and its formulas change from one split to the next more than the variables they use (consensus formulas help only
  where a search caused it, E25). A wider search (particle swarm, differential evolution, two statements per group;
  E20) helped only where a search already helped. For several labels, one shared formula set (E26) is 7–15 times
  shorter at about the same accuracy.
* **The statements transfer, the weights do not** (Study 2, [§5.8](#58-study-2-do-the-statements-transfer)). On 52
  matched transfers (other SMD machines, other Beijing stations, ETTh2 and ETTm2, other SKAB experiments) the source's
  statements with refitted weights are within 10 % of the target's own recipe on 42 and beat the default IBA model on
  38; with the weights frozen too, on 27.

**Contents:** [1 Method](#1-method) · [2 Configuration](#2-configuration) · [3 Data and tasks](#3-data-and-tasks) ·
[4 Experiments](#4-experiments) · [5 Results](#5-results) · [6 Using ibalab](#6-using-ibalab) ·
[7 Repository](#7-repository) · [8 References](#8-references)

## 1. Method

![The pipeline: data, transformations, groups, attributes, one statement per group, search, truth values, model](docs/figures/pipeline.png)

### 1.1 Interpolative Boolean Algebra

IBA is a real-valued realisation of a finite Boolean algebra that keeps all Boolean laws (Radojević, 2000, 2008). In
Radojević's notation:

* **Primary attributes** Ω = {a₁, …, aₙ} generate the Boolean algebra BA(Ω). Each attribute has a value
  aᵢ(x) ∈ [0, 1] for an object x (here: a row of data).
* Every element φ ∈ BA(Ω), a **logical function** of the attributes, is a disjunction of **atoms**. The atom α(S),
  one for each subset S ⊆ Ω, says that exactly the attributes in S hold: it is the conjunction of every aᵢ in S and
  every ¬aⱼ outside S. Which atoms φ contains is its **structure** σᵩ(S) ∈ {0, 1}. The structure does not depend on
  the values, which is why every Boolean law (excluded middle, contradiction, De Morgan…) holds for any values in
  [0, 1].
* The value of φ is its **generalized Boolean polynomial** (GBP), φ⊗, computed with a **generalized product** ⊗: a
  t-norm under which every atom stays non-negative. The ordinary product a ⊗ b = ab suits attributes treated as
  independent; a ⊗ b = min(a, b) suits attributes that measure the same quantity.

![GBP of a logical function: the sum of its atoms' values](docs/figures/eq/gbp.png)

* In practice the rules below follow; for example (a ∧ ¬b)⊗ = a − a ⊗ b, which under the product is a(1 − b).

![Rules for conjunction, negation and disjunction](docs/figures/eq/rules.png)

* **Logical aggregation** combines several logical functions into one value:

![Logical aggregation: a convex combination of GBPs](docs/figures/eq/la.png)

### 1.2 From data to primary attributes

Each variable x (raw or transformed, [§1.6](#16-transformations-and-evaluation-without-leakage)) becomes the primary
attribute a = *"x is high"*, a number in [0.01, 0.99] fitted on the training rows only. Two scalings are available:

![Min-max and rank scaling](docs/figures/eq/scaling.png)

* **min-max** is linear between the training minimum and maximum, as in the original IBA method; one extreme value
  squeezes all others together.
* **rank** is the share of training values below x (ties count half): the empirical distribution function. It is
  also between 0.01 and 0.99, but evenly spread, so *"x is high"* reads as *"x is in the upper part of its usual
  range"* (0.9 = higher than 90 % of the training rows), and an outlier is simply the highest rank. A new value above
  every training value gets 0.99.

**"x is about v"** describes a class that lives in a band of a variable (*"pH is about 6.5"*), which *"x is high"*
cannot. For class c the attribute is a bell around the class's typical value: v is the median of x over the training
rows of class c (the median, because it is robust to the class's outliers), and the width s is the class's robust
spread. It is 1 at v and falls to about 0.6 at one width away:

![The 'about' attribute](docs/figures/eq/about.png)

For several classes each class gets its own "about" attributes; for a binary or anomaly task they can be taken around
the event class, but E20 found that this does not help: an event such as frost sits at one end of a variable, which
*"x is high"* already describes. Like every attribute, it stays in [0.01, 0.99], so the algebra on top
is unchanged.

An **embedding** is a learned vector per row (a sky image, a window of body motion, the day's tweets) whose single
dimensions mean nothing to a reader. Before it enters a formula it is summarised into a few attributes with a meaning:

* **prototypes** (the default): k-means on the training embeddings finds k typical cases, the *prototypes*, and the
  attribute *"looks like prototype j"* is the cosine similarity to the j-th one. "Prototype" is not a dataset term: it
  is a typical example the reader can look at, by the rows closest to it. On SKIPP'D a prototype is a typical sky
  (clear, broken cloud, overcast); on StockNet a typical day of tweets about a stock; in finance generally it could
  be a typical news story (an earnings beat, a downgrade) or a typical order-book shape.
* a **probe**: the out-of-fold prediction of a small model trained on the embedding (*"the text predicts a rise"*);
* **principal components** of the embedding.

### 1.3 One logical function per group

The variables are arranged in **groups** G₁, …, Gₘ (temperature, humidity, the motor's electrical state…), each with
its own attributes Ωₖ. Groups come with each dataset (expert groups) or are found by clustering the Spearman
correlations of the training rows (hierarchical, spectral, k-means or VARCLUS; groups larger than a limit are split
again). For every group the method chooses one logical function φₖ ∈ BA(Ωₖ) of a readable form: a **conjunction of at
most L literals** on different attributes, where a literal is an attribute a or its negation ¬a. With asserted
attributes Aₖ and negated attributes Nₖ its GBP is

![GBP of a conjunction of literals](docs/figures/eq/conj.png)

For example *"vapour pressure deficit is high AND wind speed is NOT high"* has the value a(1 − b): 0.9 × 0.8 = 0.72
when the air is dry and calm, 0.9 × 0.1 = 0.09 when it is dry but windy. The value is a degree of truth, not a
probability, and a product shrinks with every literal (two literals at 0.5 give 0.25), so a value is read against
the statement's usual level; the model on top uses it standardised on the training rows ([§1.5](#15-the-model-on-top-logical-aggregation)). A group can
also be switched off. The limit L is a fixed number or grows with the group's number of variables n (⌈√n⌉ or 1 + ⌊log₂ n⌋).
Conjunctions keep the statements short; under the product a long conjunction has values near 2⁻ᴸ and carries little
signal, so L stays small. Optionally a group may hold **two statements**, each a conjunction with its own weight
(`iba.statements: 2`); in E20 this helped only where a search already helped, and the readable set-ups of Jena
change, Jena frost and SKIPP'D use it.

### 1.4 Finding the formulas

* **Starting formula from training correlations**: per group, the literal most associated with the target (Spearman
  correlation; the correlation ratio for classes), then further literals while the association of the conjunction
  grows by at least 2 %.
* **Search** improves the statements of all groups at once. A set of statements is scored by the loss of the linear
  model on **inner folds of the training rows**, times (1 + λ · number of literals), λ = 0.002; the budget counts
  distinct sets of statements (400 by default). Three algorithms are available:
    * **artificial bee colony** (ABC; Karaboga, 2005) moves between statements directly: employed bees try one move
      per set (add, drop, negate or swap a literal, switch a group on or off), onlookers concentrate on the better
      sets, scouts restart sets that stopped improving;
    * **particle swarm optimisation** (PSO; Kennedy and Eberhart, 1995) and **differential evolution** (DE/rand/1/bin;
      Storn and Price, 1997) work on a code of a set of statements: one number in [−1, 1] per attribute; an attribute
      whose number is at least 0.5 in size enters its group's conjunction, asserted if positive and negated if
      negative, the largest first up to the literal limit.
  Random search with the same budget is the control.
* Other starts: random, empty (the search builds the formulas), manual, or formulas proposed by a language model from
  the variable descriptions only (never the data), stored once in [`priors/`](priors).
* **Several classes**: each class gets its own formula set (that class against the rest). **Several labels**
  (multilabel): each label is a binary model with its own formula set, on the same splits.

### 1.5 The model on top: logical aggregation

The readable model is a linear model on the GBP values (ridge regression for numbers, logistic regression for classes,
one score per class for several classes):

![The model on top: a weighted sum of the statements' truth values](docs/figures/eq/model.png)

It is a generalised logical aggregation: the weights are free and signed rather than convex, so a statement can raise
or lower the prediction, and a weight whose sign contradicts the meaning of its statement is visible. The
**contribution** of a statement to one prediction is wₖ times its standardised value. With the **log link** the model
sees log φₖ⊗: a product of literals becomes a sum of log-degrees, which the linear model weighs like a naive-Bayes
score. LightGBM or XGBoost can replace the linear model; they predict a little better on some tasks but cannot be read
as one weight per statement.

**One prediction, step by step.** [docs/PREDICTION_WALKTHROUGH.md](docs/PREDICTION_WALKTHROUGH.md) follows one row
of the occupancy task with real numbers: raw inputs → primary attributes → statements → standardised values →
weighted sum → probability, and from the probabilities of all hold-out rows to the log loss reported in §5.

### 1.6 Transformations and evaluation without leakage

* **Transformations** are computed causally (row t uses rows up to t only) and never across a block (an experiment, a
  day, a stock): change over `lag` rows, z-score against the last `window` rows, lagged value, rolling mean or
  standard deviation, log(1 + x). A derived variable stays in its variable's group. The recipe can be fixed or chosen
  per group on inner folds.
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
| `data.source` | `occupancy`, `jena`, `ett`, `ett2`, `beijing`, `skab`, `smd`, `psm`, `appliances`, `crop`, `drybean`, `skippd`, `dsads`, `stocknet`, `emotions`, `yeast`, `cmapss`, `csv` | built-in dataset, or your own CSV (`params: {path, target, kind, time_column, block_column, …}`) |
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
| `iba.tnorm` | `product`, `minimum`; `copula`, `gumbel` | the generalized product ⊗; `copula` and `gumbel` are fitted to the training rows, so a statement reads as a share of them (E28) |
| `iba.max_literals` | 2; a number, `sqrt`, `log2` | literal limit L per statement |
| `iba.init` | `correlation`, `random`, `empty`, `manual`, `llm` | starting formula (`manual_formula`, `llm_formula_file`) |
| `iba.search` | `none`, `abc`, `pso`, `de`, `random` | formula search: bee colony, particle swarm, differential evolution, random |
| `iba.budget`, `colony`, `literal_penalty` | 400, 16, 0.002 | distinct sets of statements evaluated, colony (swarm, population) size, λ |
| `iba.statements` | 1; 2, 3 | statements per group (a wider search space) |
| `iba.per_class` | false | one formula set per class (multiclass) |
| `iba.about` | false | add "x is about v" attributes (per class; for binary and anomaly tasks around the event class) |
| `iba.link` | `identity`, `log` | formula values or their logarithms enter the model |
| `iba.link_floor` | 1e-6 | the log link's floor: one statement adds at most log(floor) (0.01 bounds it at −4.6) |
| `iba.consensus`, `consensus_share` | 0, 0.5 | consensus formula: chosen on this many parts of the training rows (each leaving one part out), keeping literals chosen on at least this share (E25) |
| `iba.shared_labels` | false | multilabel: one formula set shared by all labels, each label with its own weights (E26) |
| `iba.add_statements`, `cross_groups`, `add_min_gain` | 0, 0, 0.005 | grow the chosen formula by up to this many statements, each the candidate that best explains what the formula leaves unexplained, kept only if it improves the inner-fold score by this share; with `cross_groups` = k a statement may pair literals of two groups (each group's k strongest) (E27) |
| `iba.thresholds` | `off`; `add`, `replace` | "x above t", a soft step at each variable's best cut point on the training rows, next to "x high" or instead of it (E29) |
| `iba.about_shape` | `gaussian`; `cauchy` | the shape of "x about v" (E29) |
| `iba.cuts`, `cut_rounding` | 1, `digits`; `spread` | how many "x above t" cut points a variable may get; the cut rounded to three significant digits, or to about 1 % of the variable's spread |
| `iba.about_levels` | 0; 2–5 | regression: "x is about v" for the typical value at each of this many levels of the target |
| `iba.selection`, `max_statements`, `sparse_choice` | `search`, 0, `1se`; `sparse` | `sparse`: statements read off a lasso path over many candidate statements instead of one formula per group (E27) |
| `iba.seed` | 0 | seed of the start, the search and the clustering |
| `iba.representation` | `iba`; `raw`, `lasso`, `pca`, `group_pca`, `raw_about` | IBA formulas, or a comparison representation (below) |
| `estimator.name` | `linear`; `lightgbm`, `xgboost`, `isolation_forest`, `ebm`, `ebm_full`, `tree`, `rulefit`, `symreg` | model on top; `params` passes its settings |
| `estimator.params` | `{}` | the model's settings, e.g. `C` (logistic regression), `lasso_C` (penalty of `representation: lasso` for classes), `max_depth`, `min_samples_leaf` (tree), `num_leaves`, `max_depth`, `learning_rate`, `n_estimators` (LightGBM, XGBoost), `max_rules` (RuleFit), `parsimony_coefficient` (SR) |
| `estimator.calibration` | `none`, `temperature` | classes: one temperature fitted on out-of-fold predictions inside the training rows rescales the probabilities (E24) |
| `estimator.family` | `auto`; `poisson`, `ordinal`, `cox` | the linear model on top for a numeric target: ridge; counts; ordered grades; time to an event (`params: {C, horizon}`: times of `horizon` or more are censored there). Every family predicts the expected value, so RMSE compares them |
| `evaluation.stage` | `development`, `confirmation`, `rolling` | splits of the development part, the hold-out, or the hold-out in `windows` windows |
| `evaluation.n_splits`, `repeats`, `inner_splits` | 4, 1, 3 | development splits, repeats of stratified folds, inner folds |
| `evaluation.test_fraction`, `seed` | 0.15, 0 | hold-out share (unless the source has its own test set); seed of the splits |
| `evaluation.extra_metrics` | `[]`; `poisson_deviance`, `weighted_kappa`, `concordance` | regression: reported next to RMSE |

**Comparison models** run through the same pipeline, on the same splits and the same variables (the selected groups'
columns with their transformations, and the embeddings as raw dimensions): `iba.representation: raw` with a linear
model, LightGBM, XGBoost, an Explainable Boosting Machine (`ebm`: 4 bags and 10 interactions; `ebm_full`: interpret's
defaults), a decision tree (`tree`; depth 4 and 50 rows per leaf unless tuned), RuleFit (`rulefit`; 30 rules unless
tuned) or symbolic regression (`symreg`: gplearn, 1,000 programs over 20 generations, fitted on at most 5,000 training
rows); `lasso` (L1 selection, then the linear model); `pca` and `group_pca` (one component per group); and for
multiclass `raw_about` (a linear model on the same "about" attributes the formulas use, without formulas). Install them
with `pip install -e ".[baselines]"`.

## 3. Data and tasks

### 3.1 Tasks

Twenty-two tasks on sixteen public datasets. Each domain has a **first dataset**, on which the set-ups were tuned, and
where one was available a **second dataset** that played no part in choosing anything (ETTh1 → ETTh2, Jena → Beijing,
SKAB → SMD and PSM, occupancy → appliances, crop → Dry
Bean). StockNet (finance with tweets) and the two multilabel datasets
were added as separate tests. The task id is the name used in every results table. The table is generated from the
data by [`scripts/task_table.py`](scripts/task_table.py).

<!-- tasks:start -->
| task | domain | dataset | predicts | metric | development / hold-out rows | inputs (groups) | held out by | experiments |
|---|---|---|---|---|---|---|---|---|
| ett_change | energy | ETTh1 transformer | oil temperature change over 6 h | RMSE ↓ | 14,795 / 2,613 | 11 (5) | last period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| ett_rise | energy | ETTh1 transformer | large oil-temperature rise (top 20%) | log loss ↓ | 14,795 / 2,613 | 11 (5) | last period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| ett2_change | energy | ETTh2 transformer | oil temperature change over 6 h | RMSE ↓ | 14,795 / 2,613 | 11 (5) | last period | E13, E15, E17, E22 |
| ett2_rise | energy | ETTh2 transformer | large oil-temperature rise (top 20%) | log loss ↓ | 14,795 / 2,613 | 11 (5) | last period | E13, E15, E17, E22 |
| jena_change | weather | Jena station | temperature change over 6 h | RMSE ↓ | 59,505 / 10,506 | 19 (5) | last period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| jena_frost | weather | Jena station | frost within 24 h | log loss ↓ | 59,505 / 10,506 | 19 (5) | last period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| beijing_change | weather | Beijing Aotizhongxin | temperature change over 6 h | RMSE ↓ | 29,760 / 5,256 | 17 (6) | last period | E13, E15, E17 |
| beijing_frost | weather | Beijing Aotizhongxin | frost within 24 h | log loss ↓ | 29,760 / 5,256 | 17 (6) | last period | E13, E15, E17 |
| skab | industrial anomalies | SKAB pump and valve testbed | anomalous reading | PR-AUC ↑ | 6,751 / 1,178 | 8 (4) | unseen experiments | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| smd | industrial anomalies | SMD server machine-1-1 | anomalous reading | PR-AUC ↑ | 24,207 / 4,272 | 32 (1) | last period | E13, E15, E17 |
| psm | industrial anomalies | PSM pooled server metrics (eBay) | anomalous reading | PR-AUC ↑ | 74,664 / 13,177 | 25 (1) | last period | E13, E15, E17, E21, E23, E25 |
| occupancy | buildings | Office occupancy (UCI) | room occupied | log loss ↓ | 8,143 / 12,417 | 8 (4) | two fixed test periods | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| appliances_change | buildings | Appliances energy (UCI) | change in appliance energy next hour | RMSE ↓ | 16,759 / 2,959 | 30 (12) | last period | E13, E15, E17 |
| appliances_spike | buildings | Appliances energy (UCI) | large rise in appliance energy (top 20%) | log loss ↓ | 16,759 / 2,959 | 30 (12) | last period | E13, E15, E17 |
| crop | agriculture | Crop recommendation | which of 22 crops suits the field | log loss ↓ | 1,870 / 330 | 7 (2) | stratified sample | E0–E10, E12–E14, E16, E17, E19, E20, E23–E25 |
| drybean | agriculture | Dry Bean (UCI) | which of 7 bean varieties | log loss ↓ | 11,569 / 2,042 | 16 (3) | stratified sample | E13, E15, E17, E24 |
| dsads | human activity, multimodal | DSADS, 5 body-worn IMUs + motion embedding | which of 19 activities | log loss ↓ | 6,840 / 2,280 | 90 + 16 embedding (15 + emb) | unseen people | E0–E10, E12–E14, E16, E17, E19, E20, E23–E25 |
| skippd | solar energy, multimodal | SKIPP'D sky images + weather | PV power 15 min ahead | RMSE ↓ | 10,616 / 1,773 | 18 + 64 embedding (4 + emb) | unseen days | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| stocknet_up | finance, text | StockNet: 88 US stocks + tweets | stock closes up next day | log loss ↓ | 22,883 / 3,720 | 14 + 32 embedding (7 + emb) | the paper's test period | E11, E17 |
| stocknet_size | finance, text | StockNet: 88 US stocks + tweets | size of next day's move | RMSE ↓ | 37,834 / 5,568 | 14 + 32 embedding (7 + emb) | the paper's test period | E11, E17 |
| emotions | multilabel | Emotions in music (MULAN) | which of 6 emotions a song carries (several) | log loss ↓ | 504 / 89 | 72 (9) | stratified sample | E17, E18, E26 |
| yeast | multilabel | Yeast genes (MULAN) | which of 14 gene functions (several) | log loss ↓ | 2,054 / 363 | 103 (1) | stratified sample | E17, E18, E26 |
<!-- tasks:end -->

| source | dataset | licence |
|---|---|---|
| `ett`, `ett2` | [ETDataset](https://github.com/zhouhaoyi/ETDataset) electricity transformers, hourly (Zhou et al., AAAI 2021) | CC BY-ND 4.0 |
| `jena` | Jena climate station (MPI-BGC), hourly 2009–16 | free for research |
| `beijing` | [Beijing multi-site air quality](https://archive.ics.uci.edu/dataset/501) (UCI), Aotizhongxin site | CC BY 4.0 |
| `skab` | [SKAB](https://github.com/waico/SKAB) Skoltech pump and valve testbed | GPL-3.0 |
| `smd` | [Server Machine Dataset](https://github.com/NetManAIOps/OmniAnomaly) (OmniAnomaly), machine-1-1 | MIT |
| `psm` | [Pooled Server Metrics](https://github.com/eBay/RANSynCoders) (eBay; Abdulaal et al., KDD 2021), test part | BSD-3-Clause |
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
  development (E9, E10, E16, E20: every combination of attribute scaling, grouping, literal limit, transformations, model on
  top and search); on the second datasets and the multilabel tasks it is **one recipe fixed in advance** (min-max
  attributes, literal limit ⌈√n⌉, transformations chosen per group, per-class formulas with "about"
  attributes and the log link for classes, clustered groups where a dataset has no named groups); on StockNet it is the
  set-up chosen in its own development (E11).
* **IBA overall**: the best development set-up of any kind; it may use one variable per group or a boosted model on
  top, so it is not always readable.
* **Comparison models** on the same variables. On the first nine tasks they were tuned on the same development splits
  (E19: transformation recipe × main hyperparameters); elsewhere they keep standard settings, as the IBA recipe does.

The table lists what was confirmed on the hold-out ([`scripts/setup_table.py`](scripts/setup_table.py) reads it from
the experiment specs).

<!-- setups:start -->
| task | readable IBA (confirmed) | best IBA overall (confirmed) | comparison models |
|---|---|---|---|
| ett_change | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | one variable per group; rank; ≤3 literals; raw+diff+zscore; no search; XGBoost (depth 3, lr 0.03, trees 200) | lasso (raw+diff); LightGBM (raw+diff+zscore; leaves 7, lr 0.03, trees 200); linear (raw); RuleFit (raw+diff+zscore; rules 30); SR (raw; parsimony 0.001); tree (raw+diff+zscore; depth 3, leaf 20); XGBoost (raw+diff+zscore; depth 3, lr 0.03, trees 200) |
| ett_rise | groups by hierarchical; rank; ≤3 literals; raw+diff+zscore; no search; linear | one variable per group; min-max; ≤3 literals; raw+diff+zscore; no search; linear (C 10) | lasso (raw+diff+zscore; C 0.01); LightGBM (raw+diff+zscore; leaves 7, lr 0.03, trees 200); linear (raw+diff; C 0.1); RuleFit (raw+diff; rules 60); SR (raw+diff+zscore; parsimony 0.0005); tree (raw+diff+zscore; depth 3, leaf 100); XGBoost (raw+diff+zscore; depth 3, lr 0.03, trees 200) |
| jena_change | groups by varclus; min-max; ≤√n literals; raw+diff; PSO search (3 seeds); two statements per group; linear | one variable per group; rank; ≤√n literals; raw+diff; no search; LightGBM (leaves 31, lr 0.03, trees 600) | lasso (raw+diff+zscore); LightGBM (raw+diff+zscore; leaves 31, lr 0.03, trees 600); linear (raw+diff+zscore); RuleFit (raw+diff+zscore; rules 60); SR (raw; parsimony 0.003); tree (raw+diff; depth 6, leaf 100); XGBoost (raw+diff+zscore; depth 6, lr 0.03, trees 600) |
| jena_frost | groups by hierarchical; min-max; ≤2 literals; transformations chosen per group; DE search (3 seeds); two statements per group; linear (C 10) | groups by hierarchical; min-max; ≤2 literals; transformations chosen per group; DE search (3 seeds); two statements per group; linear (C 10) | lasso (raw+diff+zscore; C 0.2); LightGBM (raw+diff; leaves 7, lr 0.03, trees 200); linear (raw+diff+zscore; C 0.1); RuleFit (raw; rules 60); SR (raw; parsimony 0.0005); tree (raw+diff; depth 4, leaf 20); XGBoost (raw+diff+zscore; depth 3, lr 0.03, trees 200) |
| skab | expert groups; rank; ≤3 literals; raw; no search; linear (C 0.1) | one variable per group; min-max; ≤3 literals; raw+rolling_std+diff; no search; LightGBM (leaves 31, lr 0.1, trees 600) | lasso (raw; C 0.01); LightGBM (raw+rolling_std+diff; leaves 7, lr 0.03, trees 200); linear (raw; C 0.1); RuleFit (raw+rolling_std+diff; rules 30); SR (raw; parsimony 0.003); tree (raw+rolling_std+diff; depth 6, leaf 100); XGBoost (raw+rolling_std+diff; depth 3, lr 0.03, trees 200) |
| occupancy | expert groups; min-max; ≤3 literals; raw+diff; no search; linear (C 10) | expert groups; min-max; ≤√n literals; raw; no search; XGBoost (depth 3, lr 0.1, trees 200) | lasso (raw; C 0.05); LightGBM (raw; leaves 31, lr 0.03, trees 600); linear (raw; C 10); RuleFit (raw; rules 30); SR (raw; parsimony 0.0005); tree (raw+diff; depth 3, leaf 20); XGBoost (raw+diff; depth 3, lr 0.03, trees 600) |
| crop | groups by kmeans; min-max + 'about'; ≤4 literals; raw; per class; no search; linear, log link, temperature-calibrated | groups by kmeans; min-max + 'about'; ≤4 literals; raw; per class; no search; linear, log link, temperature-calibrated | lasso (raw+log; C 0.05); LightGBM (raw; leaves 7, lr 0.03, trees 600); linear (raw+log; C 10); tree (raw; depth 6, leaf 20); XGBoost (raw; depth 3, lr 0.1, trees 200) |
| skippd | expert groups; min-max; ≤2 literals; raw; embeddings: prototype; ABC search (3 seeds); two statements per group; language-model start; linear | expert groups; min-max; ≤2 literals; raw; embeddings: prototype; ABC search (3 seeds); two statements per group; language-model start; linear | lasso (raw); LightGBM (raw; leaves 7, lr 0.03, trees 200); linear (raw); RuleFit (raw; rules 30); SR (raw; parsimony 0.001); tree (raw; depth 6, leaf 100); XGBoost (raw; depth 3, lr 0.03, trees 200) |
| dsads | groups by kmeans; min-max + 'about'; ≤√n literals; raw; embeddings: prototype; per class; no search; linear (C 0.1), log link, temperature-calibrated | groups by kmeans; min-max + 'about'; ≤√n literals; raw; embeddings: prototype; per class; no search; linear (C 0.1), log link, temperature-calibrated | lasso (raw; C 0.2); LightGBM (raw; leaves 7, lr 0.1, trees 600); linear (raw; C 0.1); tree (raw; depth 6, leaf 100); XGBoost (raw; depth 3, lr 0.03, trees 600) |
| ett2_change | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | expert groups; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| ett2_rise | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | expert groups; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| beijing_change | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | expert groups; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| beijing_frost | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | expert groups; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| smd | groups by varclus; min-max; ≤√n literals; transformations chosen per group; no search; linear | groups by varclus; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| psm | groups by varclus; min-max; ≤√n literals; transformations chosen per group; no search; linear | groups by varclus; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| appliances_change | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | expert groups; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| appliances_spike | expert groups; min-max; ≤√n literals; transformations chosen per group; no search; linear | expert groups; min-max; ≤√n literals; transformations chosen per group; ABC search (3 seeds); linear | standard settings |
| drybean | expert groups; min-max + 'about'; ≤√n literals; raw; per class; no search; linear, log link | expert groups; min-max + 'about'; ≤√n literals; raw; per class; ABC search (3 seeds); linear, log link | standard settings |
| stocknet_up | expert groups; min-max; ≤2 literals; raw; embeddings: prototype; ABC search (3 seeds); linear | – | standard settings |
| stocknet_size | expert groups; min-max; ≤2 literals; raw; embeddings: prototype; ABC search (3 seeds); linear | – | standard settings |
| emotions | expert groups; min-max; ≤√n literals; raw; no search; linear | expert groups; min-max; ≤√n literals; raw; ABC search (3 seeds); linear | standard settings |
| yeast | groups by varclus; min-max; ≤√n literals; raw; no search; linear | groups by varclus; min-max; ≤√n literals; raw; ABC search (3 seeds); linear | standard settings |
<!-- setups:end -->

In the last column each comparison model is listed with the transformation recipe and settings it was tuned to;
EBM runs at its two fixed settings everywhere ([§2](#2-configuration)).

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
| E20 | development | A wider search space for the chosen readable set-up: ABC, PSO and DE (3 seeds each), two statements per group with twice the budget, and "about" attributes for binary tasks | [E20](docs/results/E20_search_space_development.md) |
| E19 | development | Tune the comparison models on the same splits: transformation recipe × main hyperparameters | [E19](docs/results/E19_baseline_tuning_summary.md) |
| E23 | development, confirmation | Tune the model on top of the chosen IBA set-ups with the comparison models' grids (C of the logistic regression; LightGBM and XGBoost settings) | [E23–E26](docs/results/EXTENSIONS.md#e23-the-model-on-top-tuned) |
| E24 | development, confirmation | Bound and calibrate the log link of the per-class "about" models: a floor on each statement × a temperature × C | [E24](docs/results/EXTENSIONS.md#e24-bounding-and-calibrating-the-log-link) |
| E12 | confirmation | The chosen IBA set-ups and the comparison models (tuned and standard) on the hold-out of the first nine tasks | [E12](docs/results/E12_confirmation_confirmation.md) |
| E15 | development, confirmation | Second datasets (ETTh2, Beijing, SMD, PSM, appliances, Dry Bean): one recipe fixed before they were seen | [E15](docs/results/E15_second_datasets_confirmation_confirmation.md) |
| E11 | development, confirmation | StockNet: prices and tweets (counts, FinBERT sentiment, FinBERT and BGE embeddings as prototypes) | [E11](docs/results/E11_stocknet_confirmation.md), [baselines](docs/results/E11_stocknet_baselines_confirmation.md) |
| E21 | development, confirmation | PSM tuned (added after the fixed recipe failed there): IBA grid and comparison models tuned on PSM's development splits, then the hold-out once | [E21](docs/results/E21_psm_tuning_confirmation_confirmation.md) |
| E22 | confirmation | ETTh1's confirmed statements used unchanged on ETTh2 (same variables), only the scaling and the weights refitted | [E22](docs/results/E22_rule_transfer_confirmation.md) |
| T0–T4 | development, confirmation, rolling | Study 2, pre-registered: the fixed recipe's statements carried from one dataset to another with the same variables (SMD machine-1-1 → 27 machines, Beijing Aotizhongxin → 11 stations, ETTh1 → ETTh2, ETTm1 → ETTm2, SKAB valve1 → valve2 → other), with frozen or refitted weights, against the target's own recipe, a target-tuned grid, the default IBA model and the linear model | [Study 2](docs/STUDY2_TRANSFER.md), [summary](docs/results/STUDY2_summary.md) |
| E18 | development, confirmation | Multilabel tasks (Emotions, Yeast) by binary relevance | [E18](docs/results/E18_multilabel_confirmation_confirmation.md) |
| E13 | rolling | The confirmed set-ups over three consecutive hold-out windows instead of one | [E13](docs/results/E13_rolling_summary.md) |
| E14 | confirmation | Ten seeds of the search, on two machines | [E14](docs/results/E14_seeds_confirmation.md) |
| E17 | development | Interpretability measured: size, stability across splits and seeds, faithfulness | [E17](docs/results/E17_interpretability.md) |
| E25 | development, confirmation | Consensus formulas: the vote of formulas chosen on five parts of the training rows, for stability | [E25](docs/results/EXTENSIONS.md#e25-consensus-formulas) |
| E26 | development, confirmation | Multilabel with one formula set shared by all labels, each label with its own weights | [E26](docs/results/EXTENSIONS.md#e26-formulas-shared-across-labels) |
| E27 | development | More statements than one conjunction per group: grown on the residual (within groups or across them), or read off a lasso path | [E27](docs/results/E27_statement_growth_development.md), [overview](docs/results/METHOD_PILOTS.md) |
| E28 | development | A copula fitted to the training rows as the generalized product | [E28](docs/results/E28_copula_development.md) |
| E29 | development | "x above t" soft steps at learned cut points; a heavier-tailed "about" | [E29](docs/results/E29_attribute_shapes_development.md) |
| E30 | development, confirmation | Threshold attributes × grown statements, the best per task run once on the hold-out | [E30](docs/results/METHOD_PILOTS.md#on-the-hold-out-e30-run-once) |

Experiments E0–E8 decided the first design one choice at a time and are described, with their results, in
[docs/HISTORY.md](docs/HISTORY.md).

## 5. Results

<!-- results:start -->
Every number in this section comes from data held out from all choices ([§1.6](#16-transformations-and-evaluation-without-leakage)): each task's hold-out, used once per
set-up. The tables are written from the result files by [`scripts/results_glance.py`](scripts/results_glance.py), so
they cannot drift from the reports in [`docs/results/`](docs/results).

**How the comparison was kept fair.** All models see the same rows, the same splits and the same variables (the
columns of the selected groups with their transformations; embeddings as their raw dimensions). On the first nine
tasks the IBA set-ups were chosen from a large development grid (E9, E10, E16, E20), so the comparison models were tuned on
the same development splits too (E19: transformation recipe × main hyperparameters, 702 runs), and the tuned version
is the one in the tables below. The model on top of the IBA statements was then tuned with the same grids (E23: C in
{0.1, 1, 10} for the logistic regression, the same eight LightGBM or XGBoost settings; ridge regression picks its own
penalty for IBA and the raw linear model alike), and for the per-class "about" models also its log link (E24), all on
the development splits; the tables use those settings. The IBA grid was still larger (about 250 to 1,100 development
runs per task, against 1 to 24 settings per comparison model; ridge and lasso regression choose their penalty
internally), and EBM runs at two fixed settings (interpret's defaults and a lighter one), since one fit with the
defaults takes up to 1.5 hours. On the second datasets and the multilabel tasks nothing was tuned: one IBA recipe
fixed in advance against the comparison models at standard settings.

### 5.1 Held-out results per task

**IBA default** is the untuned model ([§3.2](#32-how-each-task-was-modelled)), **IBA readable** one formula per group under a linear model as chosen in
development, **IBA overall** the best development set-up of any kind, and **readable, 3 windows** the readable model
over three hold-out windows (E13, mean ± standard deviation; [§5.5](#55-robustness)). **Best other interpretable ¹** is the best of
lasso, decision tree, RuleFit, symbolic regression and the two EBM settings; **raw linear** a linear model on the same
variables; **raw boosted ¹** the better of LightGBM and XGBoost. The best value of each row is in bold.

<!-- glance:start -->
| task | metric | IBA default | IBA readable | IBA overall | readable, 3 windows | best other interpretable ¹ | raw linear | raw boosted ¹ |
|---|---|---|---|---|---|---|---|---|
| crop | log loss ↓ | 0.229 | 0.128 | 0.128 | 0.128 ± 0.049 | **0.121** (EBM full) | 0.168 | 0.148 (LightGBM) |
| dsads | log loss ↓ | 0.493 | 0.379 | 0.379 | 0.379 ± 0.191 | 0.293 (EBM full) | **0.263** | 0.446 (LightGBM) |
| ett_change | RMSE ↓ | 1.471 | 1.466 | 1.478 | 1.456 ± 0.145 | **1.403** (RuleFit) | 1.671 | 1.562 (XGBoost) |
| ett_rise | log loss ↓ | 0.359 | 0.376 | 0.365 | 0.374 ± 0.003 | **0.338** (SR) | 0.395 | 0.365 (XGBoost) |
| jena_change | RMSE ↓ | 2.635 | 2.328 | 1.709 | 2.322 ± 0.121 | 1.832 (EBM full) | 2.199 | **1.610** (XGBoost) |
| jena_frost | log loss ↓ | 0.204 | 0.201 | 0.201 | 0.198 ± 0.125 | 0.196 (lasso) | 0.195 | **0.185** (XGBoost) |
| occupancy | log loss ↓ | 0.134 | 0.05955 | 0.119 | 0.07831 ± 0.02226 | **0.05335** (SR) | 0.07697 | 0.102 (LightGBM) |
| skab | PR-AUC ↑ | 0.361 | 0.364 | 0.396 | 0.337 ± 0.145 | **0.635** (RuleFit) | 0.360 | 0.418 (LightGBM) |
| skippd | RMSE ↓ | 3.919 | 3.637 | 3.637 | 3.298 ± 1.838 | **3.560** (lasso) | 3.657 | 3.560 (LightGBM) |
| appliances_change ² | RMSE ↓ | 0.366 | 0.357 | 0.350 | 0.350 ± 0.053 | **0.318** (RuleFit) | 0.334 | 0.376 (LightGBM) |
| appliances_spike ² | log loss ↓ | 0.392 | 0.383 | 0.386 | 0.390 ± 0.053 | 0.362 (tree) | 0.384 | **0.360** (XGBoost) |
| beijing_change ² | RMSE ↓ | 2.690 | 2.688 | 2.676 | 2.674 ± 0.120 | 2.261 (EBM full) | 2.443 | **2.026** (LightGBM) |
| beijing_frost ² | log loss ↓ | 0.128 | 0.125 | 0.122 | 0.186 ± 0.045 | 0.120 (lasso) | **0.120** | 0.130 (XGBoost) |
| drybean ² | log loss ↓ | 0.197 | 0.189 | 0.186 | 0.189 ± 0.001 | 0.166 (EBM full) | 0.195 | **0.164** (XGBoost) |
| ett2_change ² | RMSE ↓ | 4.094 | 4.023 | 3.949 | 4.000 ± 0.436 | 3.451 (tree) | 4.011 | **2.973** (XGBoost) |
| ett2_rise ² | log loss ↓ | 0.243 | 0.230 | 0.235 | 0.229 ± 0.011 | 0.207 (SR) | 0.217 | **0.190** (XGBoost) |
| psm ² | PR-AUC ↑ | 0.543 | 0.279 | 0.304 | 0.385 ± 0.308 | **0.562** (lasso) | 0.562 | 0.519 (XGBoost) |
| smd ² | PR-AUC ↑ | 0.001355 | **0.09162** | 0.0572 | 0.183 ± 0.236 | 0.01108 (tree) | 0.007099 | 0.007901 (LightGBM) |
| stocknet_size ³ | RMSE ↓ | 0.01108 | 0.01094 | 0.01094 |  | 0.01091 (RuleFit) | 0.01095 | **0.01087** (XGBoost) |
| stocknet_up ³ | log loss ↓ | 0.691 | 0.694 | 0.694 |  | **0.680** (tree) | 0.690 | 0.765 (LightGBM) |
| emotions ⁴ | log loss ↓ | 0.412 | 0.425 | 0.418 |  | **0.372** (EBM) | 0.441 | 0.375 (XGBoost) |
| yeast ⁴ | log loss ↓ | 0.480 | 0.450 | 0.453 |  | **0.423** (EBM) | 0.459 | 0.424 (XGBoost) |
<!-- glance:end -->

¹ The best of several models, picked on the hold-out itself, so these columns are flattered; every IBA column was
chosen before the hold-out was used. EBM full = interpret's default settings, EBM = the lighter setting, SR = symbolic
regression. ² Second datasets: the IBA recipe was fixed before the data were seen (E15).
³ StockNet: the set-ups chosen in its own development (E11). ⁴ Multilabel: mean log loss over the labels (E18).

![Held-out results: each model against the best raw-variable model](docs/figures/confirmation.png)

### 5.2 Readable IBA against each model

For each other model: on how many held-out tasks the readable IBA model is better or worse, and the median relative
gap (+ = IBA better). [HEAD_TO_HEAD.md](docs/results/HEAD_TO_HEAD.md) adds the other comparisons: the best IBA set-up
against each model, by kind of task, the tuned tasks and the fixed-recipe tasks separately, paired tests on identical
test rows, the gaps task by task, and the untuned comparison models.

<!-- h2h:start -->
| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 22 | 18 | 4 | +2.2 % |
| raw linear | 22 | 12 | 10 | +0.1 % |
| lasso | 22 | 6 | 16 | -2.8 % |
| decision tree | 22 | 11 | 11 | -0.3 % |
| RuleFit | 19 | 10 | 9 | +2.9 % |
| symbolic regression | 19 | 11 | 8 | +1.1 % |
| EBM (light settings) | 22 | 11 | 11 | +3.6 % |
| EBM (interpret defaults) | 22 | 13 | 9 | +9.3 % |
| raw LightGBM | 22 | 8 | 14 | -1.3 % |
| raw XGBoost | 22 | 9 | 13 | -4.7 % |
| linear on 'about' inputs | 3 | 1 | 2 | -0.4 % |
<!-- h2h:end -->

### 5.3 What the readable models say

A readable model is a handful of weighted statements, one per group. Two examples, as fitted on all development rows and
confirmed on the hold-out; each weight applies to the statement's standardised value, so weights are comparable within a
model. All tasks' formulas are listed in the [E12
report](docs/results/E12_confirmation_confirmation.md#formulas-of-tuned_readable-final-split).

**Occupancy** (is the office occupied; log loss 0.059 on the hold-out):

| group | statement | weight |
|---|---|---|
| light | light is high | +3.25 |
| air | CO₂ is high | +1.33 |
| calendar | it is a weekday AND the cosine of the hour is NOT high (not night) | +0.80 |
| thermal | temperature is high | −0.94 |

The first three read as expected. The negative weight of temperature, once light and CO₂ are known, is the kind of
finding a reader can check against the building instead of taking it on trust.

**SKIPP'D** (solar power 15 minutes ahead from a sky camera, weather forecasts and recent power; RMSE 3.64 on the
hold-out, the mean over three search seeds; the statements are seed 0's). This set-up allows two statements per group
(E20):

| group | statement | weight |
|---|---|---|
| clear sky | clear-sky power in 15 minutes is high | +4.69 |
| clear sky (2) | clear-sky power now is high | −1.86 |
| power history | power now is high | +3.07 |
| power history (2) | the clear-sky index has NOT risen over the last 10 minutes | +0.30 |
| sky image | the sky does NOT look like prototype 2 | +0.85 |
| sky image (2) | the sky does NOT look like prototype 3 | −0.97 |
| sun | the cosine of the sun's azimuth is NOT high | +0.44 |

The two clear-sky statements, with weights of opposite sign, together say how much the clear-sky power will change
in the next 15 minutes. The sky image enters as statements about which of four learned sky prototypes it resembles;
the app describes each prototype by the rows closest to it. The search started from the formula a language model
proposed from the variable descriptions (E10).

### 5.4 Interpretability, measured

Readability was measured rather than assumed (E17, on the development splits): **size** is what a reader has to read
(literals over all formulas; inputs, leaves, rules or program nodes for the other models), **stability** is the mean
Jaccard similarity of the explanation, and of the inputs it uses, between development splits (1 = the same every
time), and **faithfulness** is the rank correlation between the weight of a term and the loss increase when the term
is removed (models with a linear model on top). Each comparison model is measured with the settings it was confirmed
with. Medians over the tasks:

<!-- interp:start -->
| model | tasks | median size | stability of the explanation | stability of the inputs | faithfulness |
|---|---|---|---|---|---|
| IBA readable | 22 | 11 literals | 0.41 | 0.65 | 0.61 |
| lasso | 22 | 17 inputs | 0.69 | 0.69 | 0.46 |
| decision tree | 22 | 15 leaves | 0.48 | 0.48 |  |
| RuleFit | 19 | 30 rules and terms | 0.56 | 0.56 |  |
| symbolic regression | 19 | 24 nodes | 0.50 | 0.50 |  |
<!-- interp:end -->

* **Short for one target.** On a single target the readable model reads as 1–20 literals (median 9), against a median
  of 17 inputs for lasso, 15 leaves for the decision tree, about 30 rules and terms for RuleFit and 24 nodes for
  symbolic regression. With one formula set per class or label it grows long: Dry Bean 31 literals, Emotions 120, crop
  130, Yeast 606 and DSADS 725, each set short but many sets to read.
* **Faithful.** The statement the model weighs most is also the one whose removal hurts most in 74 % of the splits
  (lasso: 54 %), and the rank correlation between weights and removal losses has a median of 0.61 (lasso 0.46).
* **Less stable in its literals than in its variables.** It uses the same variables about as consistently as the
  other models (input stability 0.65, against 0.48–0.69), but recombines them into different literals from one split
  to the next (0.41) and from one search seed to the next (0.20). Two statements per group and PSM's shifting
  anomalies make this worse (Jena change 0.10, PSM 0.12). Consensus formulas, or a stability term in the
  search, are the next step. EBM is not in the table: it keeps one shape function per input plus its interactions,
  a curve to read for every input rather than a statement.

### 5.5 Robustness

* **Three held-out windows (E13).** Every confirmed set-up was run again on three windows of the hold-out (time series:
  consecutive windows, each trained on everything before it; other data: three parts of the hold-out); the column
  *readable, 3 windows* in [§5.1](#51-held-out-results-per-task) gives the mean and standard deviation. The windows differ a lot: the readable model's
  standard deviation across windows is a median 20 % of its mean, so differences of a few per cent between models lie
  within the variation from one period to the next. Averaged over the windows, the readable model beats the default IBA
  model on 16 of the 18 tasks with windows, and the linear model on 5 (9 on the single hold-out) ([E13
  report](docs/results/E13_rolling_summary.md)).
* **Seeds and machines (E14).** Ten seeds of the formula search, on the hold-out, on two machines: the standard
  deviation over seeds is 1–2 % of the metric (10 % on occupancy, whose log loss is very small). Since the search
  rounds its fitness to nine significant digits, the Apple-silicon VM and the x86 cloud machine give the same result
  for every seed on five of six set-ups (on crop they differ by at most 0.0004). This was measured on the set-ups of an
  earlier selection round; crop, Jena change and occupancy have different set-ups now.
* **How much each choice matters (E9, E16).** The figure shows, per task, how far the set-ups using each option are on
  average from the task's best set-up (regret). The literal limit hardly matters (each row is almost constant across L2,
  L3 and √n) and the scaling matters little; the grouping and the model on top matter most, and differently per task. On
  average the expert groups are best on DSADS, occupancy and SKIPP'D, a clustering method on crop and the two ETT tasks,
  and one variable per group on Jena and SKAB; a linear model on top is best on average on five of the nine tasks.

![Mean regret per design option and task](docs/figures/tuning_regret.png)

### 5.6 Findings

1. **About as accurate as a linear model on all variables, and readable.** On the 22 held-out tasks the readable
   model is better than a linear model on the same variables on 12 and worse on 10 (median gap +0.1 %), and better
   than the untuned IBA model on 18. Each of its inputs is a statement a reader can check, and the statement it weighs
   most is usually the one it relies on most ([§5.4](#54-interpretability-measured)).
2. **Against other interpretable models** it is level with the tuned decision tree (better on 11 of 22 tasks) and
   better than RuleFit on 10 of 19, symbolic regression on 11 of 19 and the two EBM settings on 11 of 22 and 13 of 22,
   but behind lasso on 16 of 22 (median gap −2.8 %): an L1-selected linear model on the raw variables is a strong,
   simple baseline.
3. **Boosted trees stay more accurate**, by a median of 1.3 % (tuned LightGBM, better on 14 of 22 tasks) and 4.7 %
   (XGBoost, 13 of 22), and by much more where the signal lies in thresholds and interactions: the SKAB anomalies
   (PR-AUC 0.36 against 0.64 for RuleFit), temperature change in Jena (RMSE 2.33 against 1.61) and in Beijing and
   ETTh2. On Jena change the best development set-up overall put a boosted model on top of the formulas (IBA overall,
   1.71 with its tuned settings), which closes most of that gap.
4. **Classes that live in bands of a variable (crop).** With "about" attributes and the log link the readable model
   reaches log loss 0.128 and 96 % accuracy on crop, ahead of the tuned linear model (0.168) and LightGBM (0.149) and
   close to EBM (0.121). A linear model on the same "about" attributes without formulas does as well (0.128): the
   accuracy comes from the attributes, the formulas add the reading.
5. **Overconfidence on new people (DSADS).** The DSADS hold-out consists of people not seen in training. Under the log
   link a product of "about" statements behaves like a naive-Bayes score, which becomes very confident when a new
   person's movement falls outside the training people's ranges: with the set-up first chosen the readable model
   classified 88 % of the windows correctly (tuned linear model 92 %) at a log loss of 0.51 against 0.26, and the
   development splits, which also hold out people, did not show it (0.17). A stronger penalty on the model on top,
   chosen in development together with a temperature (E24), brings it to 0.38 at 89 % accuracy; the temperature itself
   comes out near 1, since the people inside the training rows look calibrated to one another, and a floor on the log
   link helps less ([§5.9](#59-the-model-on-top-tuned-the-log-link-bounded-consensus-and-shared-formulas-e23e26)). The
   linear model stays ahead on unseen people.
6. **A recipe fixed in advance (second datasets).** On the nine tasks of the six second datasets the fixed recipe
   improves on the default IBA model on eight (all but PSM), but beats the linear model only on three (Appliances
   spike, Dry Bean, SMD): without tuning, the readable model is a little less accurate than a linear model.
7. **Anomalies: promising on SMD, not on PSM.** On SMD the readable model ranks all seven anomalous hold-out rows
   among its 73 highest-risk rows out of 4,272 (two at the very top), while every other model places its first anomaly
   at rank 167 or lower; but the seven rows come from three anomaly events. PSM was added as a larger test (5,194
   anomalous rows in eight events in its hold-out, 64 events in development). In development the readable model is
   level with the linear model there (PR-AUC 0.39 against 0.39; LightGBM 0.71), but on the hold-out every model drops
   (LightGBM to 0.51, the linear model to 0.56) and the readable model falls to 0.28, below the share of anomalous
   rows (0.39), in each of the three hold-out windows: the statements learned on the earlier anomalies point the wrong
   way on the later ones. Tuning on PSM's own development splits (E21, added after this result, IBA and the
   comparison models alike) lifts the readable model only to 0.39, the share of anomalous rows, while the tuned
   comparison models reach 0.41–0.54. So the SMD result does not carry over, and the anomaly tasks are where IBA is
   weakest.
8. **Do the statements travel? (ETTh1 → ETTh2, E22.)** ETTh1 and ETTh2 are two transformers with the same eleven
   variables, so ETTh1's statements can be used on ETTh2 unchanged, refitting only the scaling and the weights. For
   the 6-hour change they reach RMSE 4.08 on ETTh2's hold-out, between the default model (4.09) and ETTh2's own
   recipe (4.02), and the two strongest statements of each model are the same (*"oil temperature is NOT high compared
   with the last 24 hours"*, *"the sine of the hour, an hour ago, is high"*); for the large rise they are worse than the default model
   (0.249 against 0.243). The other second datasets share no variables with their first dataset, so they test the
   recipe, not the statements (table below). Study 2 ([§5.8](#58-study-2-do-the-statements-transfer)) asks the question
   on 52 matched transfers.
9. **Text and several labels.** On StockNet the direction of a stock's next move is close to chance for every model
   (accuracy 47–55 %). The one exception, a decision tree at 60 %, splits only on the previous day's market return and
   market volatility, which all 88 stocks share on a day, so its hold-out holds just 64 independent days. The size of
   the move is predictable from volatility rather than from tweets, and the readable model is level with the others. On
   the two multilabel tasks it beats the linear model (Yeast 0.450 against 0.459, Emotions 0.425 against 0.441) and
   trails EBM and XGBoost (0.37–0.42).
10. **A wider search space (E20).** Particle swarm optimisation and differential evolution do as well as the bee
    colony, not better (median +0.1 % in development). Two statements per group improved the chosen set-up only where
    a search was already part of it (Jena change −2.3 %, Jena frost −3.2 %, SKIPP'D −1.5 % in development; on the
    hold-out Jena change 2.40 → 2.33, Jena frost 0.203 → 0.201, SKIPP'D 3.63 → 3.64), at about twice the literals.
    "About" attributes do not help binary tasks, whose events sit at one end of a variable rather than in a band
    ([HISTORY.md](docs/HISTORY.md#a-wider-search-space-e20)).
11. **Tuning the comparison models** made them better on the hold-out where their standard setting was poor and
    sometimes worse elsewhere ([§5](#5-results), fairness;
    [HISTORY.md](docs/HISTORY.md#round-2-e9-e10-e16-tuning-the-set-up-per-task)). Against their untuned versions the
    readable model's record changes by at most three tasks per model ([HEAD_TO_HEAD.md](docs/results/HEAD_TO_HEAD.md)).

| first dataset → second | shared variables | what the second dataset tests |
|---|---|---|
| ETTh1 → ETTh2 | all eleven, same names, units and tasks | the recipe, and the statements themselves (E22) |
| Jena → Beijing | the same two tasks; temperature, dew point, pressure and wind under other names, no humidity variables | the recipe |
| SKAB → SMD, PSM | none (pump sensors against anonymous server metrics) | the recipe |
| occupancy → appliances | the hour only; a different target | the recipe |
| crop → Dry Bean | none | the recipe |

### 5.7 Limitations

* **One hold-out per task.** Each confirmation number comes from one held-out period or sample. The three rolling
  windows (E13) and the paired tests in the reports show how much it moves; differences of a few per cent between
  models are often within that range.
* **Few independent events.** SMD's hold-out has 7 anomalous rows from 3 events, PSM's 8 events, and Emotions 89
  test rows, so their numbers are noisy. Anomaly detection is framed here as supervised prediction of labelled
  anomalies; an unsupervised isolation forest on the same variables reaches PR-AUC 0.54 on PSM, 0.03 on SMD and 0.48
  on SKAB (not part of the tables).
* **Second datasets test the recipe.** Only ETTh1 → ETTh2 shares its variables with its first dataset, so among them
  only there can the statements themselves be tried (finding 8); Study 2 ([§5.8](#58-study-2-do-the-statements-transfer))
  does it on matched pairs built for the purpose.
* **The best-of columns flatter the comparison models** (footnote ¹); the head-to-head table ([§5.2](#52-readable-iba-against-each-model)) compares one model
  with one model.
* **Tuning budgets differ.** The IBA set-ups had a larger development grid than the comparison models ([§5](#5-results), fairness);
  EBM was not tuned, and symbolic regression ran with gplearn only (PySR needs Julia, which was not available),
  fitted on at most 5,000 training rows.
* **Language-model starts** were drawn once per task and stored; their variance over draws is not measured.
* **No cointegration.** Every target here is stationary and so are almost all inputs; only two pairs of inputs are
  cointegrated, each measuring one thing twice, so the correlation start stays. For price-level data a cointegration
  spread would enter as a transformation ([HISTORY.md](docs/HISTORY.md#should-cointegration-join-correlation-checked-not-added)).
* **Long per-class formulas.** With one formula set per class, a 19-class task has 19 sets of statements; each is
  short, but together they are long to read. For several labels one shared formula set (E26) reads as 18–40 literals
  instead of 120–606; for classes this is not yet tried.
* **Literal stability.** The variables a readable model uses come back across splits more reliably than the exact
  literals ([§5.4](#54-interpretability-measured)); a single formula should be read as one good description, not the
  only one. Consensus formulas (E25) raise the stability only where a search made the formulas unstable.
* **Data.** The Jena record has two gaps; 12 of its 70,035 rows (0.02 %) have a 6-hour change computed across a gap
  ([DESIGN.md](docs/DESIGN.md)). Seed and cross-machine reproducibility (E14) was measured on the set-ups of an earlier
  selection round.

### 5.8 Study 2: do the statements transfer?

Study 1 showed that the *recipe* carries over to new datasets. Study 2 ([docs/STUDY2_TRANSFER.md](docs/STUDY2_TRANSFER.md);
protocol pre-registered and committed before any target hold-out was used) asks whether the *statements* do: on
52 matched transfers between datasets with the same variables and the same target (SMD machine-1-1 → the 23 other
machines with anomalies in their hold-out, Beijing Aotizhongxin → 11 stations × 2 tasks, ETTh1 → ETTh2 and
ETTm1 → ETTm2 × 2 tasks, SKAB valve1 → valve2, valve1 → other, valve2 → other) the source's statements were scored
once on the target's hold-out with the weights frozen (L1) or refitted on the target (L2), against the fixed recipe
fitted on the target (L0), the best of a small grid on the target's development splits (L3), the default IBA model
and the linear model ([summary](docs/results/STUDY2_summary.md), [per target](docs/results/STUDY2_transfer.md),
[windows](docs/results/STUDY2_rolling.md)).

| | within 10 % of L0 | not significantly worse than L0 | beats the default IBA model | beats the linear model | median loss against L0 |
|---|---|---|---|---|---|
| L2: statements carried, weights refitted | 42 of 52 | 44 of 52 | 38 of 52 | 18 of 52 | +0.0 % |
| L1: statements and weights carried | 27 of 52 | 17 of 52 | 27 of 52 | 10 of 52 | +6.6 % |
| L3: target-tuned set-up (reference) | 41 of 51 | – | – | – | +0.0 % |

* **The statements transfer.** With new weights they are within 10 % of the target's own recipe on all 22 weather
  transfers (median +0.0 %; for frost they *are* the target's own statements on 7 of 11 stations), on 17 of 23 server
  machines (better than the machine's own on 14; median PR-AUC 0.43 against 0.40) and on the energy *change* task
  (+1.3 % and +1.1 %, as E22 found), and they beat statements learned on the target with the default set-up on 38 of
  52 transfers. They do not transfer where the statements were specific to the source: the energy *rise* task (+32 %),
  valve faults → other faults on SKAB (+22 % to +34 %), and 6 server machines.
* **The weights do not.** Frozen, they cost a median of 6.6 %; on the anomaly tasks the source's logistic weights
  give extreme probabilities on another machine (L1 within 10 % on 5 of 23 servers, median PR-AUC 0.10 against 0.40),
  on the energy tasks 38–57 %. On the weather tasks even the weights carry (21 of 22 within 10 %), and from SKAB
  valve1 to valve2 the frozen model is better than the target's own (PR-AUC 0.957 against 0.937).
* **Different statements, the same accuracy.** The carried statements share few literals with the target's own
  (Jaccard 0.11 on the servers, 0.07–0.15 on energy, 0.64 on weather), yet predict about as well: on these data several
  statement sets describe the target equally well, so a formula should be read as one good description
  ([§5.4](#54-interpretability-measured)).
* **A target-tuned set-up gains little** over the fixed recipe (median +0.0 %; −2.7 % on energy) and on the servers is
  worse than the recipe on 16 of 23 machines: on anomaly data the development splits are a poor guide to the hold-out.
* **No second crop dataset exists.** Every reachable candidate is a copy or the parent of the Kaggle file, so the
  multiclass pair was dropped; the check also found that the crop file used here (a Hugging Face mirror) is a
  regenerated derivative of the Kaggle data, not the original ([details](docs/STUDY2_TRANSFER.md#2-the-pairs)).

### 5.9 The model on top tuned, the log link bounded, consensus and shared formulas (E23–E26)

Four follow-ups, each chosen on the development splits and run once on the hold-out
([EXTENSIONS.md](docs/results/EXTENSIONS.md)). E23 and E24 changed the confirmed set-ups, so the tables above already
use their settings; E25 and E26 are options, reported here and not adopted.

| follow-up | tasks | hold-out |
|---|---|---|
| E23: the model on top tuned with the comparison models' grids | first nine, PSM | logistic regression on top: within 0.3 % of C = 1 on every task; boosted model on top: ETT change 1.531 → 1.478, Jena change 1.753 → 1.709, occupancy 0.104 → 0.119 |
| E24: a floor on the log link × a temperature × C | crop, DSADS | DSADS log loss 0.512 → 0.379 (accuracy 88.2 → 88.8 %); crop unchanged (0.128) |
| E25: consensus formulas (vote over five parts of the training rows) | first nine, PSM | literal stability across splits, median 0.39 → 0.41 (Jena change 0.13 → 0.30); accuracy within 1 % on seven of ten tasks |
| E26: one formula set shared by all labels | Emotions, Yeast | literals 120 → 18 and 606 → 40; log loss 0.425 → 0.436 and 0.450 → 0.449 |

* **The fixed penalty was not a handicap.** Tuning C of the logistic regression on top of the statements (the grid the
  raw linear model had) moved the hold-out by at most 0.3 % on every task: with a handful of standardised statements
  and thousands of rows, C = 1 hardly regularises. Tuning the boosted model on top helped where it was weakest (ETT
  change −3.5 %, Jena change −2.5 %) and hurt occupancy (+14 %), as tuning did for some comparison models. With
  these settings the readable model's record (§5.2) is unchanged, except that on DSADS it now beats the default IBA
  model and LightGBM.
* **DSADS: the penalty helps, the calibration does not.** A temperature fitted inside the training rows, with whole
  people held out, comes out at 1.07: the training people look calibrated to one another, and the new people of the
  hold-out are what is different. What helps is a stronger penalty: development chose C = 0.1 with the temperature
  (0.379 on the hold-out); C = 0.1 alone gives 0.352, a floor of 0.01 on each statement 0.476. The readable model is
  still behind the linear model on unseen people (0.263). On crop and Dry Bean nothing changes by more than 3 %.
* **Consensus formulas stabilise only what the search made unstable.** Where two statements per group and a search
  produced different formulas from one split or seed to the next, the vote helps (Jena change: 0.13 → 0.30 across
  splits, 0.20 → 0.38 across seeds, at RMSE 2.33 → 2.37; PSM 0.41 → 0.49); on the set-ups without a search, whose
  formulas come from correlations, stability moves by a few hundredths. Hold-out accuracy is within 1 % on seven of
  ten tasks, worse on PSM (0.386 → 0.313) and better on DSADS (0.512 → 0.450). Available as `iba.consensus`.
* **Shared formulas make multilabel models short.** One formula set for all labels, each label with its own weights,
  reads as 18–40 literals instead of 120–606, at a log loss within 3 % of one set per label (better on Yeast without
  search, 0.449 against 0.450). The inputs it uses vary more between splits (0.80 → 0.34), since one set must serve
  every label. Available as `iba.shared_labels`.
### 5.10 Changes to the method: grown statements, threshold attributes, copulas (E27–E30)

Three changes to the method itself, each tried on the development splits of the first nine tasks against the
confirmed readable set-up, and the best combination per task run once on the hold-out
([METHOD_PILOTS.md](docs/results/METHOD_PILOTS.md), [history](docs/HISTORY.md#changes-to-the-method-itself-e27e30)).
The confirmed set-ups above are unchanged; these are options.

| task | chosen in development | readable | with the change | hold-out change |
|---|---|---|---|---|
| DSADS (log loss) | grown statements | 0.379 | 0.284 | −25.0 % |
| crop (log loss) | "x above t" added | 0.128 | 0.111 | −13.3 % |
| Jena change (RMSE) | grown, across groups | 2.328 | 2.135 | −8.3 % |
| occupancy (log loss) | "x above t" added | 0.0596 | 0.0553 | −7.1 % |
| ETT change (RMSE) | grown, across groups | 1.466 | 1.447 | −1.3 % |
| ETT rise, Jena frost | grown statements | 0.376, 0.2007 | 0.376, 0.2006 | ±0 |
| SKAB (PR-AUC) | both | 0.364 | 0.361 | −0.6 % |

* **Grown statements carry what one conjunction per group cannot.** After the formula is chosen, up to three more
  statements are added, each the candidate most correlated with what the formula leaves unexplained, kept only if
  it lowers the inner-fold score by at least 0.5 %. A cross-group statement (on ETT change "LUFL__z24 high AND OT
  NOT high": the low-voltage useful load high against its last 24 hours while the oil is not hot) expresses an
  interaction that a linear model over one statement per group cannot. Growth helped five of nine tasks in
  development; of the five it was chosen for, it improved three on the hold-out, by up to 25 % (DSADS), and left two
  unchanged, at a few more literals. With it, readable IBA beats lasso on Jena change and DSADS too (four of these
  nine tasks instead of two) and, on DSADS, EBM with interpret's defaults.
* **"x above t" helps where a threshold matters.** A soft step at the cut point a decision stump would choose, next to
  "x high", lowered crop's hold-out log loss by 13 % and occupancy's by 7 %; instead of "x high" it hurt seven of nine
  tasks in development. Its cut points move between splits, so the literals are less stable.
* **The copula reads well and predicts no better.** With rank attributes a copula as the generalized product makes
  "x high AND y high" the share of training rows below the row in both. A Gumbel copula per statement stayed within
  2 % of the product on seven tasks and lost on two; the empirical copula was worse on eight. Available, not
  recommended for accuracy.
* **Choosing many statements by a lasso path did not work.** Up to ten statements read off a lasso path over the
  candidates (RuleFit's recipe with IBA statements) was worse on eight of nine tasks: on time-ordered inner folds the
  path's choice is noisy.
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

### Language-model formulas (optional)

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
| [`src/ibalab/`](src/ibalab) | the library: `algebra.py` (attributes, GBPs), `formula.py`, `search.py` (ABC, PSO, DE), `grouping.py`, `features.py` (transformations), `embeddings.py`, `estimators.py`, `evaluation.py` (splits, metrics, tests), `pipeline.py`, `experiments.py`, `data/sources.py` |
| [`app/`](app) | the Streamlit app and its English / Serbian texts |
| [`experiments/`](experiments) | the experiment specs |
| [`docs/results/`](docs/results) | one report per experiment, [head to head](docs/results/HEAD_TO_HEAD.md), [E23–E26](docs/results/EXTENSIONS.md), [E27–E30](docs/results/METHOD_PILOTS.md) |
| [`docs/HISTORY.md`](docs/HISTORY.md) | how the method was developed (E0–E30, Study 2) |
| [`docs/STUDY2_TRANSFER.md`](docs/STUDY2_TRANSFER.md) | Study 2: do the statements transfer? Pre-registration, protocol and results on matched pairs |
| [`docs/DESIGN.md`](docs/DESIGN.md) | software design |
| [`docs/DEMO.md`](docs/DEMO.md) | the app on your own CSV, step by step |
| [`docs/PREDICTION_WALKTHROUGH.md`](docs/PREDICTION_WALKTHROUGH.md) | one prediction computed by hand, from raw inputs to the reported result |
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
- J. Kennedy, R. Eberhart, *Particle swarm optimization*, Proceedings of ICNN'95, 1942–1948, 1995.
- R. Storn, K. Price, *Differential evolution – a simple and efficient heuristic for global optimization over
  continuous spaces*, Journal of Global Optimization 11, 341–359, 1997.
- This package generalises the method of [iba-interpretable](https://github.com/aleksa-r/iba-interpretable), which
  applied IBA formulas to financial forecasting.

## Licence

Apache-2.0. The datasets keep their own licences ([§3.1](#31-tasks)).
