# ibalab design

`ibalab` generalises the IBA reduction of `iba-interpretable` (Radojević's Interpolative Boolean
Algebra applied to feature groups) from financial index forecasting to any tabular or
time-series prediction problem. `iba-interpretable` stays the frozen code of the paper; ibalab
copies its algebra and search ideas and replaces everything finance-specific.

## 1. Requirements

**Functional**

- One study = one YAML file: data source, target, task, horizon, feature groups, transformations,
  IBA options, initial formula, search, estimator, evaluation protocol. The app writes the same file.
- Tasks: regression, binary classification, multiclass classification, anomaly detection
  (binary, imbalanced, judged by ranking measures), multilabel classification (binary relevance:
  one formula set and one sigmoid per label, all labels on the same splits).
- Data: time series (fixed frequency, forecast horizon h) and ordinary tables (rows exchangeable).
- Feature groups: declared by hand, or found automatically by clustering with a fixed or
  estimated number of groups.
- Embedding groups (multimodal data): an embedding vector becomes a few predicates in [0, 1]
  (prototype similarity, probe score, principal components, or raw dimensions as an ablation).
- Initial formula: correlation-based, random, empty, manual, or elicited from a language model.
- Search over formulas: none, artificial bee colony (ABC), random search with the same budget.
- Estimators on top of the formula values: linear (ridge, logistic, multinomial), LightGBM,
  XGBoost; Isolation Forest as an anomaly baseline.
- Every number is out of sample, with paired statistical tests against baselines.

**Non-functional**

- Leakage-safe by construction: everything learned from data (scalers, clusters, prototypes,
  correlations, the formula, the estimator) is fitted on the training rows of the split it is
  used in; time-series splits are purged by the horizon.
- Reproducible: seeds, frozen specs, cached downloads, results with the config hash.
- Runs on a 4-core laptop VM in hours, the app on a 1-CPU free host in seconds per click.

**Constraints:** one developer; Python 3.10+; scikit-learn, LightGBM, XGBoost, pandas; Streamlit.

## 2. High-level design

```
            study.yaml ──► StudyConfig (validated dataclasses)
                                 │
   sources registry ─► load ─► Frame: DataFrame [+ time index] [+ embedding blocks]
                                 │
                       Problem: target y (shifted by h), task, row eligibility
                                 │
                 Splitter: walk-forward (purged) │ stratified K-fold │ final hold-out
                                 │  for every outer split, on its TRAINING rows only:
     ┌───────────────────────────┼────────────────────────────────────────────┐
     │ Transformer   per-group transformations (z-score, lags, diffs, rolling) │
     │ Grouper       manual │ hierarchical │ spectral │ k-means │ varclus      │
     │ Predicates    min-max │ rank scaling to [eps, 1-eps]; embeddings → preds │
     │ Formula init  correlation │ random │ empty │ manual │ LLM                 │
     │ Search        none │ ABC │ random   (fitness = inner-CV loss, linear)     │
     │ IBA reducer   one GBP per active group (product │ minimum t-norm)       │
     │ Estimator     linear │ LightGBM │ XGBoost                               │
     └───────────────────────────┼────────────────────────────────────────────┘
                                 │ predictions on the split's TEST rows
                    Evaluator: metrics, block bootstrap, DM / corrected t-test
                                 │
          results/<study>/<config-hash>/: predictions.parquet, formula.json, metrics.json
                                 │
                 reports (Markdown tables) ── Streamlit app (live runs + stored results)
```

**Interfaces (all fit/transform, sklearn-like):**

- `Source.load() -> Frame` — `Frame(df, time_col|None, target, groups, embeddings, meta)`.
- `Grouper.fit(X_train) -> groups: dict[str, list[str]]`.
- `PredicateMap.fit(X_train, groups) -> transform(X) -> P` (columns in [eps, 1-eps]).
- `Formula`: `{group: (asserted, negated)}`; `IBAReducer(formula, tnorm).transform(P) -> Z`.
- `Estimator.fit(Z, y) / predict(Z)` returning values, probabilities or scores by task.
- `run_split(config, frame, train_idx, test_idx) -> SplitResult`; `run_study(config) -> StudyResult`.

**Storage:** downloads cached under `~/.cache/ibalab`; results as Parquet + JSON per configuration;
an append-only `registry.jsonl` of every evaluated configuration (as in iba-interpretable).

## 3. Deep dive

**Formula semantics.** As in the paper: predicate = "attribute is high" in [0, 1]; literal = the
predicate or its negation 1 − x; one conjunction (generalized Boolean polynomial under the
product, or minimum) of at most L literals per group; an empty group is off. The estimator sees
one number per active group (plus one per class for per-class formulas). For multiclass tasks a
class's literals can also be "x about v": a Gaussian membership around the class's training median v
with width from its spread, so a class that lives in the middle of a range can be described; with the
log link the model on top sees log(formula), a sum of log-literals.

**Automatic groups.** Columns are clustered by their training-row correlation:

| method | distance / affinity | k estimation |
|---|---|---|
| `hierarchical` | 1 − abs(ρ), average linkage | largest gap in merge heights, or silhouette |
| `spectral` | abs(ρ) affinity | eigengap of the normalised Laplacian |
| `kmeans` | rows of the abs(ρ) matrix as points | silhouette |
| `varclus` | split while the 2nd eigenvalue > 1 | Kaiser rule (built in) |

Groups larger than `max_group_size` are split again; names come from the most central column.

**Embeddings.** An embedding block (n × d) is turned into predicates on training rows:
`prototype` (cosine similarity to k-means or class centroids, rank-scaled), `probe`
(logistic/linear probe probability, fitted with inner folds to avoid optimism), `pca`
(leading components, rank-scaled), `raw` (each dimension min-max scaled: the 1 − x ablation).

**Initial formulas.**

- `correlation`: per group, the predicate with the largest abs(Spearman ρ) (or mutual information)
  with the target, polarity = sign; a second literal if it raises the inner-CV score.
- `random`: random literals per group (seeded).
- `llm`: the model gets a generic manual, the group and column descriptions (never data) and
  returns literals with rationales; draws are stored.

**Search.** Discrete ABC from iba-interpretable (employed / onlooker / scout bees over the
"neighbour" moves: add, drop, flip, swap a literal, switch a group off/on), and random search
with the same budget as the control. Fitness is the mean inner-CV loss of a fast closed-form
model (ridge, a few logistic iterations, or one-hot least squares), plus a small penalty per
literal. Fitness evaluations are cached by formula.

**Multiclass.** Shared formulas + multinomial model (library default), or per-class formulas (one
against the rest). Experiment E6 found per-class formulas far better, so the app and the
confirmation stage use them. Inside the search, multiclass fitness is the Brier score of a
closed-form least-squares fit on one-hot classes: about 50 times faster than a multinomial fit, and
it ranks formulas the same way.

**Error handling.** Configs are validated before any computation (unknown columns, groups,
estimators); a failing configuration is recorded in the registry with its exception and the
run continues.

## 4. Scale and reliability

| dataset | rows used | splits | cost per configuration (4 cores) |
|---|---|---|---|
| ETTh1 | 17k hourly | 4 walk-forward | seconds (linear) to ~1 min (search) |
| Jena | 70k hourly | 4 walk-forward | ~1–3 min with search |
| SKAB | ~37k s (downsampled to 5 s) | 4 grouped by experiment file | ~1 min |
| Occupancy | 20k minutes | 2 fixed test sets | seconds |
| Crop | 2.2k | 5-fold × 2 | seconds |
| SKIPP'D | 50k (5-min) | 4 walk-forward | ~1–2 min |
| DSADS | 9k windows | leave-people-out ×4 | ~1 min |

Budgets: ABC 400 evaluations × inner 3-fold linear fits. Studies run as independent processes
(one per dataset × experiment) with `joblib`, `OMP_NUM_THREADS=1`, so 4 cores ≈ 4× speed-up;
results written atomically so an interrupted run resumes where it stopped.

## 5. Trade-offs

- **Formula chosen once per outer split, not per forecast:** cheaper and more interpretable
  (one formula per period); misses fast regime changes. Revisit with per-block re-selection.
- **Linear fitness inside search, any estimator outside:** search stays affordable; a formula
  tuned for a linear model may not be best for boosted trees (E3 measures this).
- **Clustering on correlation only:** fast and transparent; misses nonlinear dependence.
  Revisit with mutual-information distance.
- **Results as files, not a database:** zero setup, git-friendly reports; fine at this scale.

**Revisit as it grows:** a job queue for the app's long runs; mutual-information grouping;
graded (weighted) literals from iba-interpretable; GPU embeddings for new image/audio sources.

## 7. How the experiments were run (December 2026)

- **Machine.** The 4-core VM on the author's Mac (Python 3.10, scikit-learn 1.7, LightGBM 4.7,
  XGBoost 3.2). Commands there run for at most three minutes, so the runner has `--max-seconds`.
  It stops starting new studies after that time, and the next call resumes where it stopped:
  finished studies are skipped by their configuration fingerprint.
- **Language-model priors.** Elicited once (`scripts/elicit_priors.sh`) and stored in `priors/`.
  The experiments read the stored files and never call the API.
- **Order.** Development E0–E7 first. The confirmation variants (E8) were then frozen from those
  results and run once. Round 2 tuned the set-up per task in development (E9, E10, E16) and confirmed
  it once on the same hold-outs (E12), then over rolling windows (E13), with seeds on two machines
  (E14) and on second datasets with a recipe fixed in advance (E15). E17 measures interpretability on
  the development splits; E18 adds multilabel tasks.
- **Long runs.** EBM with interpret's defaults and the slow interpretability refits ran in a
  long-running Python environment on the same Mac and in a 2-core cloud container; results from
  there were copied in as records (metrics per split) without per-row losses, so those rows have no
  paired test in the reports.
