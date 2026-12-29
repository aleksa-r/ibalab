# ibalab: software design

`ibalab` generalises the IBA reduction of [iba-interpretable](https://github.com/aleksa-r/iba-interpretable)
(Radojević's Interpolative Boolean Algebra applied to groups of factors) from financial index forecasting to any
tabular or time-series prediction problem. `iba-interpretable` stays the frozen code of its paper; ibalab reuses its
algebra and search ideas and replaces everything finance-specific. The method itself is described in the
[README](../README.md) (§1); this document describes the code.

## 1. Requirements

**Functional**

- One study = one YAML file: data source, task, horizon, groups, transformations, IBA options, starting formula,
  search, model on top, evaluation stage. The app writes the same file.
- Tasks: regression, binary, multiclass and multilabel classification (binary relevance: one formula set and one
  sigmoid per label, all labels on the same splits), anomaly detection (rare events, judged by PR-AUC).
- Data: time series (rows in time order, optionally in blocks or entities) and ordinary tables.
- Groups: declared by the dataset or by hand, or found by clustering with a fixed or estimated number of groups.
- Embeddings (multimodal data): a learned vector per row becomes a few attributes in [0, 1].
- Starting formula: correlation-based, random, empty, manual, or stored language-model formulas.
- Search over formulas: none, artificial bee colony (ABC), particle swarm (PSO), differential evolution (DE), random
  search with the same budget; optionally two or three statements per group.
- Models on top of the formula values: linear (ridge, logistic, multinomial), LightGBM, XGBoost; isolation forest
  for anomalies; the comparison models through the same pipeline.
- Every reported number is out of sample, with paired tests against a reference.

**Non-functional**

- Leakage-safe by construction: everything learned from data (attribute scaling, clusters, prototypes, transformation
  choice, correlations, the formula, the search, the model) is fitted on the training rows of the split it is used
  in; time-series splits leave a gap of as many rows as the label looks ahead.
- Reproducible: seeds, frozen specs, cached downloads, every result stored with the fingerprint of its configuration;
  the search's fitness is rounded to nine significant digits so that different CPUs make the same comparisons.
- Runs on a 4-core laptop VM in hours, the app in seconds to a minute per change.

## 2. Structure

```
            study.yaml ──► StudyConfig (validated dataclasses, config.py)
                                 │
   data/sources.py registry ─► load(name) ─► Frame: DataFrame, features, groups, embeddings,
                                 │           time order / blocks / entities, own test sets, label span
                                 │
            pipeline.prepare: target (shifted by the horizon), transformations (features.py, causal)
                                 │
            pipeline.study_splits: hold-out (evaluation.holdout_mask); development splits (walk-forward,
                                 │ grouped or stratified); confirmation; rolling windows
                                 │   for every split, on its TRAINING rows only (pipeline.run_split):
     ┌───────────────────────────┼─────────────────────────────────────────────────────────────┐
     │ groups          source │ manual │ clustering (grouping.py) │ single │ none                 │
     │ transformations fixed recipe, or chosen per group on inner folds (select_transforms)     │
     │ attributes      PredicateScaler (min-max │ rank); "about" (class / event); embeddings.py  │
     │ formulas        correlation_init │ random │ empty │ manual │ LLM (formula.py)             │
     │ search          none │ ABC │ PSO │ DE │ random (search.py; fitness = inner-fold loss)    │
     │ GBP values      PredicateSpace.features → algebra.conjunction (product │ minimum)        │
     │ model           estimators.Estimator (linear │ LightGBM │ XGBoost │ comparison models)   │
     └───────────────────────────┼─────────────────────────────────────────────────────────────┘
                                 │ predictions on the split's TEST rows
              evaluation.metrics; per-row losses for paired tests (block bootstrap, DM, corrected t)
                                 │
     experiments.py: results/<experiment>/<stage>/<task>/<variant>.json (+ .parquet of per-row losses)
                                 │
              reports (docs/results/*.md), README tables (scripts/), Streamlit app (live runs)
```

**Main interfaces**

- `load(name, **params) -> Frame` (`data/sources.py`; `Frame` in `data/frame.py`).
- `prepare(cfg, frame) -> Prepared` (target, design matrix, eligible rows, purge gap).
- `auto_groups(X_train, method, k, k_range, max_group_size, seed) -> {name: [columns]}`.
- `PredicateScaler(method).fit(X_train).transform(X)`; `EmbeddingPredicates(mode, k, task, seed)`.
- `PredicateSpace(P, names, groups, members).features(solution, tnorm)`: one GBP value per active group.
- `Estimator(name, task, params, seed).fit(Z, y).predict(Z)`; `contributions(Z)` for the linear model.
- `run_split(prep, train, test) -> SplitResult`; `run_study(cfg) -> StudyResult` (metrics, per-split metrics,
  predictions with per-row losses).

## 3. Details

**Formula semantics.** A primary attribute is "x is high" in [0.01, 0.99]; a literal is the attribute or its
negation 1 − x; a group's formula is a conjunction of at most L literals on different attributes, valued by its GBP
(`algebra.conjunction`: the product form, or inclusion–exclusion over the negated literals for the minimum); a group
without a formula is off. The model sees one number per active group (per class, for per-class formulas). An "about"
attribute of a class is a Gaussian membership around the class's training median with its robust spread; with the
log link the model sees log(formula).

**Clustering** (`grouping.py`), on the Spearman correlations of the training rows:

| method | distance / affinity | number of groups when `k: auto` |
|---|---|---|
| `hierarchical` | 1 − abs(ρ), average linkage | best silhouette over `k_range` |
| `spectral` | abs(ρ) affinity | largest eigengap of the normalised Laplacian |
| `kmeans` | rows of the abs(ρ) matrix as points | best silhouette over `k_range` |
| `varclus` | split a cluster while its second eigenvalue exceeds 1 | Kaiser rule (built in) |

Groups larger than `max_group_size` are split again hierarchically; a group is named after its most central column.

**Embeddings** (`embeddings.py`), fitted on training rows: `prototype` (cosine similarity to k-means centres, rank
scaled), `probe` (linear or logistic probe; its training-row values are out-of-fold predictions), `pca` (leading
components), `raw` (each dimension min-max scaled: the 1 − x ablation). `embeddings.probe: tuned` (E40, off by default) chooses
the probe's regularisation inside the training rows, on folds that keep blocks such as days whole.

**Starting formula** (`formula.correlation_init`): per group, the literal with the largest absolute Spearman
correlation with the target (correlation ratio for classes), polarity from its sign; then further literals while the
conjunction's association grows by at least 2 % (relative), up to the literal limit.

**Search** (`search.py`): discrete ABC with employed, onlooker and scout bees over the moves add, drop, negate, swap a
literal, switch a group on or off; scouts restart near the start formula (or at random for a random start). PSO and
DE (DE/rand/1/bin) search a continuous code of the formulas, one number in [−1, 1] per attribute: an attribute whose
number is at least 0.5 in size enters its group's conjunction, negated if the number is negative, the largest first up
to the literal limit (`search.decode`; `search.encode` maps the start formula into the swarm or population). With
`iba.statements: k` each group has k statement slots (`PredicateSpace.with_statements`); the extra slots start empty.
Random search with the same budget is the control. The fitness is the mean inner-fold loss of a fast model (closed-form
ridge; L2-logistic regression; least squares on one-hot classes scored by the Brier score for multiclass) times
(1 + λ · literals); evaluations are cached by formula and the budget counts distinct formula sets. Because the search
scores formulas with this fixed fast model, the settings of the model on top (`estimator.params`) change the weights,
not the formulas.

**Consensus formulas** (`pipeline.choose_formula`, `iba.consensus: k`): the start and the search run on k parts of the
training rows, each leaving one part out (whole blocks, contiguous periods for time series, stratified folds
otherwise; `consensus_parts`), and `vote` keeps a group whose statement appears in at least `consensus_share` of
them, with the literals chosen that often (never a literal and its negation), up to the literal limit.

**Grown statements** (`sparse.grow`, `iba.add_statements: k`; E27). After the formula is chosen, up to k more
statements are added one at a time. Candidates (`sparse.candidates`): per group every single attribute (and its
negation with the log link), all pairs of the group's eight strongest attributes in every polarity, and longer
conjunctions grown by a beam of 16 up to the group's literal limit, at most 40 per group; with `iba.cross_groups: m`
also pairs of literals from two groups (each group's m strongest literals), the only statements that can express an
interaction between groups. Each step fits the fast search model on the current statements, ranks the candidates by
their correlation with its residual, scores the eight best on the inner folds with the statements already there, and
keeps the best if it lowers the score (inner-fold loss × (1 + λ · literals)) by at least `add_min_gain` (0.5 %).
The chosen formula's own statements are never changed. `iba.selection: sparse` instead reads up to
`max_statements` statements off a lasso path over the candidates (RuleFit's recipe with IBA statements as the
rules; `sparse.select`), the path point chosen on the inner folds.

**Threshold attributes** (`pipeline.with_thresholds`, `iba.thresholds: add | replace`; E29). For every variable, the
cut point t that most reduces the squared error of the target on the training rows (as a decision stump would choose
it, among the 5 %–95 % quantiles; per class for per-class formulas), rounded to three significant digits, and the
attribute "x above t" = a logistic step at t that rises from 0.1 to 0.9 across the 10 % of training rows around t.
`add` puts it next to "x high", `replace` instead of it. "x about v" can also take a heavier-tailed shape
(`iba.about_shape: cauchy`, 1 / (1 + z²)).

Options added for E45, off by default: `iba.cuts: k` gives a variable up to k cut points, found as a regression tree on
that variable alone, best split first. `iba.cut_rounding: spread` rounds a cut to about 1 % of the variable's spread;
three significant digits can push the cut of a variable that moves little around a large value out of its range (2388.15
becomes 2390). `iba.about_levels: k` adds "x about v" for a numeric target, v the typical value at each of k levels of it.

**Copula products** (`algebra.CopulaProduct`, `iba.tnorm: copula | gumbel`; E28). The generalized product fitted to
the training rows of each split. With rank attributes every attribute is uniform, and a generalized product that is a
copula gives each statement a probability reading: "x high AND y high" = the share of training rows at or below the
row in both attributes, "x high AND NOT y high" = the share below in x and above in y. `copula`: the empirical copula
of the statement's attributes on a grid (at most 2¹⁸ cells, read by multilinear interpolation, so the
inclusion-exclusion of negations stays in [0, 1]); `gumbel`: a Gumbel copula per statement with θ = 1 / (1 − τ),
τ the mean pairwise Kendall tau of its attributes (the product at τ ≤ 0, close to the minimum as τ → 1). A space
carries its fitted product (`PredicateSpace.gp`) through the search and the growth.

**Log link and calibration.** With `iba.link: log` the model on top sees log(max(φ, `link_floor`)), so one statement
adds at most log(`link_floor`). With `estimator.calibration: temperature` the model on top is refitted on the inner
folds of the training rows, and one temperature T (searched on log scale in [1/20, 20]) minimises the log loss of the
out-of-fold predictions; the test probabilities are rescaled to softmax(log p / T) (`fit_temperature`,
`apply_temperature`). The ranking of the rows does not change.

**Counts, ordered grades, time to an event** (`families`, `estimator.family`, off by default). For a numeric target the
model on top can be Poisson regression, a proportional-odds model or Cox's proportional hazards (Breslow's baseline)
instead of ridge. The statements are chosen exactly as for ridge; only the weights and the link change. All predict
the expected value of the target; for Cox that is E[min(T, h)], the area under the survival curve up to the horizon
h, with times of h or more censored at h. A row censored at a time of its own is not supported. Checked against
statsmodels (`PHReg` with Breslow ties, `OrderedModel`): the same coefficients to four decimals.

**Multiclass and multilabel.** Shared formulas with a multinomial model, or per-class formulas (one class against
the rest; the default in the app). Multilabel tasks run one binary study per label on shared splits that are
stratified on the number of labels per row, or with `iba.shared_labels` one formula set for all labels
(`pipeline._shared_split`: `formula.correlation_init_shared` takes a literal's mean absolute association over the
labels, the search the mean inner-fold loss over the labels, `estimators.shared_quick_loss`), with one logistic
regression per label on the shared statements.

**Error handling.** A configuration is validated when it is read (unknown sections, options and values raise). In an
experiment a failing study writes `<variant>.error.txt` next to the results and the run continues.

## 4. Scale

Sizes per task are in the README (§3.1). A study without search takes seconds on the smaller sets and up to a minute
on Jena (70k rows); the bee-colony search (400 formula sets × 3 inner folds) adds one to ten minutes; per-class
formulas multiply this by the number of classes, whose searches can run in parallel (environment variable
`IBALAB_CLASS_JOBS`). Studies run as
independent processes with `OMP_NUM_THREADS=1`; a result file is written when its study ends, so an interrupted
experiment resumes where it stopped. The slowest comparison model is EBM with interpret's defaults (up to 1.5 hours per
fit on the larger sets).

## 5. Trade-offs

- **One formula set per split, not per forecast:** cheaper and more readable; misses fast regime changes.
- **A linear fitness inside the search, any model outside:** keeps the search affordable; a formula tuned for a
  linear model may not be the best input for boosted trees.
- **Clustering on correlation only:** fast and transparent; misses nonlinear dependence.
- **Results as files, not a database:** no set-up, reviewable reports; fine at this scale. A result is identified by
  the fingerprint of its configuration, not of the code, so a change in the code that changes results needs the
  affected studies to be run again.

## 6. How the experiments were run (December 2026)

- **Machines.** A 4-core Apple-silicon VM (Python 3.10, scikit-learn 1.7, LightGBM 4.7, XGBoost 3.2, interpret 0.7,
  imodels 3.0, gplearn 0.4) and a 2-core x86 cloud container with the same package versions. Commands on the VM run
  for at most three minutes, so the runner has `--max-seconds`; long jobs (EBM with interpret's defaults, the
  interpretability refits, the tuning grids) ran in a long-running Python process on the same VM. Results from there
  were copied in as records (metrics per split) without per-row losses, so those rows have no paired test in the
  reports. In December 2026 this applied to the DSADS and Jena-change search stage (E10), RuleFit and symbolic
  regression tuned on the two Jena tasks (E19), and the hold-out, rolling and interpretability runs of the tuned
  RuleFit on Jena change; studies that ran on both machines gave identical numbers.
- **Language-model priors.** Elicited once (`scripts/elicit_priors.sh`, Claude Opus 5.5) and stored in `priors/`; the
  experiments read the stored files and never call the API.
- **Order.** Round 1 (E0–E7 development, E8 confirmation) and round 2 (E9, E10, E16 development, E12 confirmation,
  E13 rolling windows, E14 seeds), then the second datasets with a recipe fixed in advance (E15), StockNet (E11),
  interpretability (E17), multilabel tasks (E18), and the tuning of the comparison models (E19, added to E12). The
  specs that choose set-ups from earlier results are written by scripts (`make_round2.py`, `make_confirmation.py`,
  `make_rolling.py`, `make_second_datasets.py`, `make_multilabel.py`, `make_baseline_tuning.py`).
- **Known data note.** The Jena record has two gaps; 12 of its 70,035 rows (0.02 %) have a 6-hour temperature change
  computed across a gap. This is too small to change any result and is left as it is, so that every Jena result stays
  comparable.

## 7. Code review (December 2026)

Before the final results, the code was reviewed for anything that could give a wrong number without an error. Every
finding was fixed (tests in `tests/`); the last column says whether any result reported before the fix was affected.

| finding | effect | fix | reported results affected |
|---|---|---|---|
| Reports read every result file in an experiment's folder | a study removed from a spec, or changed and not rerun, would still be reported | reports and the E17 measurements take only files whose configuration fingerprint matches the current spec, and warn about the rest | no: every regenerated report matched the committed one |
| Log loss computed in the model's float type | XGBoost returns float32, where `1 − 1e-12` rounds to 1, so a confident prediction gave `0·log 0` = NaN | probabilities cast to float64 before clipping | no: three E19 tuning studies (Jena frost, XGBoost depth 6, 600 trees), found before they were reported, rerun |
| Raw variables standardised with `sd + 1e-9` | a variable constant on the training rows but not later would be multiplied by 10⁹ | such a variable is only centred | no such variable in any task |
| Inner folds of blocked data needed at least as many blocks as folds | with fewer blocks they fell back to ordinary folds, which could split a block | whole blocks whenever there are two or more | no: never triggered |
| Transformation of a column read from any `__` in its name | a raw column named like `a__b` would be taken as a derived one | only the exact suffixes the transformations write | no column of the datasets has such a name |
| Unknown values of `evaluation.protocol`, `stage`, `iba.tnorm`, `iba.scaler` were silently ignored | a typo would run the default | the configuration is rejected | no: all 5,492 spec studies validate |
| L1-logistic penalty fixed at 0.05 | the lasso baseline could not be tuned | `estimator.params.lasso_C` (0.05 unless set) | no: default unchanged |

Checked and found correct: every fitted step (scaling, clustering, transformation choice, formulas, search, model)
sees the training rows of its split only; the purge gap of time-series splits equals the label's horizon; the hold-out
is touched only at `stage: confirmation` and `rolling`; paired tests use identical test rows; the GBP code keeps the
Boolean laws for graded values (tests in `tests/test_algebra.py`).
