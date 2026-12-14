# Results summary

Twenty-one tasks on fifteen public datasets in all (the README's "Tasks and datasets" table says which dataset
feeds which task and experiment). The first nine tasks, on seven datasets (energy, weather, industry, buildings,
agriculture, and two multimodal sets), were used to decide the design in **development** (E0–E7). The development stage uses rolling-origin
or cross-validated splits that never touch the final hold-out. The choices were then frozen and tested once
on the **confirmation** hold-out (E8). Per-experiment reports, with paired tests on identical test rows, are
in this folder.

How to read the numbers: lower is better except PR-AUC (skab). RMSE is in the target's units: °C for ETT
and Jena, % of PV capacity for SKIPP'D. All IBA models use one formula per group (at most two literals)
under a linear model unless stated otherwise.

## Confirmation (E8): data never used in development

| task | metric | IBA (default) | IBA + search | IBA + LLM start + search | IBA, min-max predicates | raw variables, linear | raw variables, LightGBM |
|---|---|---|---|---|---|---|---|
| crop | log_loss ↓ | 0.229 | 0.228 | 0.231 | 0.195 | 0.313 | **0.146** |
| dsads | log_loss ↓ | 0.493 | 0.452 | 0.510 | 0.510 | **0.319** | 0.488 |
| ett_change | rmse ↓ | 1.471 | 1.463 | 1.434 | **1.428** | 1.622 | 2.456 |
| ett_rise | log_loss ↓ | 0.359 | **0.337** | 0.340 | 0.342 | 0.396 | 0.545 |
| jena_change | rmse ↓ | 2.635 | 2.484 | 2.525 | 2.563 | 2.340 | **1.739** |
| jena_frost | log_loss ↓ | 0.204 | 0.206 | 0.207 | 0.199 | **0.197** | 0.207 |
| occupancy | log_loss ↓ | 0.134 | 0.065 | 0.065 | **0.059** | 0.070 | 0.096 |
| skab | pr_auc ↑ | 0.361 | **0.474** | 0.366 | 0.390 | 0.367 | 0.420 |
| skippd | rmse ↓ | 3.919 | 3.805 | **3.572** | 3.713 | 3.657 | 3.663 |

- **An IBA variant is the best model on 5 of 9 tasks**: both ETT tasks, occupancy, skab and skippd. Each
  of those models has only 4–5 readable statements as inputs. The raw-variable models win on Jena
  temperature change (LightGBM, by a wide margin), on crop (LightGBM), and on dsads (linear on all 106
  variables). Jena frost is a tie within noise.
- Four IBA variants were frozen, so "the best IBA variant" involves a choice. Against the raw linear
  model, a fair single comparison:
  - IBA with search beats it on 5 of 9 tasks (crop, ETT ×2, occupancy, skab);
  - default IBA beats it on 3 of 9 (crop, ETT ×2).
- All regression models beat the naive forecast. Skill is 1 − RMSE / RMSE of the naive forecast:
  - ETT, IBA: 0.12–0.15;
  - Jena, IBA: 0.34–0.38, against 0.56 for LightGBM;
  - SKIPP'D, IBA: 0.18–0.25, against smart persistence.
- **Min-max predicates beat rank predicates on 8 of 9 confirmation tasks**, and on 6 of 9 in development
  (E3). The original IBA method scales this way. The library default stays `rank` so that the reported
  experiments reproduce exactly. The app starts with min-max, and new studies should use it.

The confirmation reports list the formulas of the final models, with their coefficients. Examples:

- **Jena frost:** "dew point NOT high" carries most of the weight (+6.9). Next come "air density high"
  (cold, dense air) and "water-vapour concentration NOT high" (dry air).
- **Occupancy:** "Light high" (+4.3) and "CO2 high" (+4.2), with "Temperature high" counting against
  occupancy (−1.7).
- **SKIPP'D:** "PV now high" and "clear-sky PV high" (+3.3, +3.1), plus "the sky image looks like
  prototype 3" (+1.6).

## Development findings (E0–E7)

1. **Formulas vs raw variables (E0).** With a linear model on top, IBA formulas beat the same model on all
   raw variables on 5 of 9 tasks:
   - ETT change 1.90 vs 2.21;
   - ETT rise 0.384 vs 0.446;
   - SKIPP'D 3.08 vs 3.81;
   - crop 0.20 vs 0.32;
   - skab PR-AUC 0.60 vs 0.45.

   Gradient boosting on raw variables remains clearly better on Jena temperature change, dsads and skab.
   On IBA features, a linear model was usually as good as LightGBM or XGBoost. The exceptions were crop,
   Jena change, occupancy and skab, where a nonlinear combination of the formulas helped.
2. **Initial state (E1).** A formula chosen greedily from training correlations beat random formulas on
   all 9 tasks, often by a lot (for example SKIPP'D 3.08 vs 4.70, crop 0.20 vs 1.81). With no search, the
   starting state is the model.
3. **Search (E2).** The artificial bee colony, scored on inner time-ordered folds, improved the formula on:
   - Jena change (RMSE 2.76 → 2.64) and Jena frost (0.209 → 0.196);
   - skab (PR-AUC 0.60 → 0.66);
   - SKIPP'D (3.08 → 3.00);
   - dsads (0.628 → 0.584).

   It did not help on crop, and it overfit in development on occupancy (0.053 → 0.105) and ETT change. With search, the
   starting state matters much less. On confirmation, search improved on the default for 8 of 9 tasks (on crop and ETT change by under 1%).
4. **Language-model priors (E7).** The model received only the variable descriptions, never any data, and
   gave three draws per task. Used as they are, draw-0 formulas were weaker than correlation starts on
   8 of 9 tasks. As starting points for search they were the best or near-best variant: Jena change
   2.61, ETT rise 0.369, skab 0.73, SKIPP'D 2.92. On confirmation, the LLM start plus search gave the best
   SKIPP'D model of all (RMSE 3.57 vs 3.92 for default IBA). Draws were stable: on 8 of 9 tasks at least
   two of the three draws gave the same model.
5. **Design (E3).** Min-max predicates helped on 6 of 9 tasks. The minimum t-norm (except on occupancy, where it hurt) and the
   number of literals (1, 2 or 3) made little difference, so two literals is a good default for readability.
6. **Groups (E4).** Groups found automatically by clustering training correlations (hierarchical, k-means,
   spectral, VARCLUS) were as good as the expert groups on most tasks, and better on dsads (0.30–0.42 vs
   0.63). They were clearly worse on SKIPP'D and occupancy (except VARCLUS), and hierarchical and k-means
   grouping were worse on ETT change. Treating every variable as its own group
   was also competitive. Grouping mainly serves readability, so it costs little accuracy. A single group
   for everything was usually worst.
7. **Embeddings (E5).** Adding the sky-image embedding improved SKIPP'D by 5% (3.26 → 3.08 with
   prototypes). Prototype similarity, PCA and raw dimensions scored about the same. Raw dimensions with
   1 − x as negation work numerically but give unreadable predicates, so prototypes are the default.
8. **Multiclass (E6).** One formula per class (one against the rest) was far better than one shared
   formula per group: crop 0.20 vs 1.47, dsads 0.27 vs 0.63. It is the default in the app.

## Caveats

- One dataset per domain. The ranking of models varies by task, and four datasets carry most of the wins.
- Confirmation is a single hold-out per task: the last 15% of each time series, the last experiments of
  skab, the last days of SKIPP'D, the fixed occupancy test periods, people 7–8 of dsads, and a stratified
  15% of crop. The paired tests in `E8_confirmation_confirmation.md` treat rows within that hold-out
  as the unit, so they say nothing about variation across periods.
- Search improved confirmation results more often than development results predicted (for example
  occupancy). Read it as "usually helps" rather than a rule.
- Language-model draws were made once, with `claude-opus-5-5`, and stored in `priors/` with their prompt
  hashes. Rerunning the elicitation may give different formulas.

## Where things stand (final, December 2026)

Read this section first; the sections after it record how the project got here. Every number below is on
held-out data that played no part in choosing the set-ups, and all tables are generated from the result files
(`scripts/results_glance.py`, `scripts/rolling_report.py`).

**The comparison.** Readable IBA (one formula per group, linear model on top) against established interpretable
models on the same raw variables: lasso, a depth-4 decision tree, RuleFit (30 rules), symbolic regression
(gplearn) and an Explainable Boosting Machine (EBM), plus raw linear, LightGBM and XGBoost. Twenty-one tasks: the
nine first tasks with set-ups tuned in development (E9, E10, E16 → E12), eight second-dataset tasks with one
recipe fixed before seeing them (E15), the two StockNet tasks (E11) and the two multilabel tasks (E18).

<!-- h2h:start -->
| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |
|---|---|---|---|---|
| IBA default | 21 | 18 | 3 | +2.2 % |
| raw linear | 21 | 12 | 9 | +0.2 % |
| lasso | 21 | 8 | 13 | -1.7 % |
| decision tree (depth 4) | 21 | 12 | 9 | +3.1 % |
| RuleFit | 18 | 9 | 9 | +1.3 % |
| symbolic regression | 18 | 12 | 6 | +1.0 % |
| EBM (light settings) | 21 | 11 | 10 | +7.8 % |
| EBM (interpret defaults) | 20 | 12 | 8 | +9.3 % |
| raw LightGBM | 21 | 11 | 10 | +0.9 % |
| raw XGBoost | 12 | 4 | 8 | -6.4 % |
| linear on 'about' inputs | 3 | 1 | 2 | -3.5 % |
<!-- h2h:end -->

![Confirmation on held-out data](../figures/confirmation.png)

**What this says.**

- **Readable IBA is on a par with the established interpretable models, not ahead of them.** Against each of
  lasso, the tree, RuleFit and symbolic regression it wins on roughly half the tasks, and the median gap is
  within a few per cent either way. Against EBM it wins on about half too, but the median gap is large because
  EBM is badly calibrated on some shifted time-series hold-outs (ETT, Appliances), with interpret's default
  settings as with the lighter ones; where the hold-out looks like the training data (crop, DSADS, Dry Bean,
  multilabel) EBM is better. IBA's advantage is the form of the model, not its accuracy: a handful of statements
  about named groups of variables (median 8 literals for a single target, measured in E17; 136 for 22 crop
  classes), each a truth value in [0, 1].
- **It beats untuned gradient boosting on raw variables more often than not** (LightGBM), and loses to it where
  the target depends on fine non-linear detail of single variables (Jena and Beijing temperature change, ETTh2).
- **Tuning the set-up pays off over the default** (better on 18 of 21 tasks; median 2.2%). Large-effect choices
  carry over to the hold-out (min-max predicates, per-class formulas with "about" predicates and the log link,
  the model on top); small differences between set-ups do not.
- **Crop.** The new options take crop from 0.229 (default) to 0.132 (readable, three seeds) and 0.121 (tuned
  overall) log loss, ahead of EBM (0.127) and raw LightGBM (0.146). A linear model fed the same "about" inputs
  without formulas reaches 0.128, so most of the gain comes from the "about" representation; the formulas give it
  in about six literals per class instead of 161 dense inputs.
- **Anomalies (SMD servers).** The recipe with clustered groups reaches PR-AUC 0.09 where every raw-variable
  model stays near 0.01, but the hold-out window holds only about seven anomalous rows: treat it as a hint.
- **StockNet** stays near chance for direction with every model (the depth-4 tree is best at 0.680 log loss;
  boosted models and EBM are worse than a coin flip), and readable IBA is within 1% of the best model on move
  size.
- **Multilabel (E18)** works with one binary IBA model per label, but EBM and XGBoost are 6–13% better on both
  sets, and the formulas add up to 120 (Emotions) and 606 (Yeast) literals.
- **Over rolling held-out windows (E13)** the readable set-up beats the default IBA model in 41 of 51 windows and
  the best raw-variable model of the window in 14 (`E13_rolling_summary.md` has every window).

**Caveats specific to this comparison.**

- The "best other interpretable" and "raw boosted" columns of the README table take the best of several models
  on the hold-out itself, so they flatter those columns; the head-to-head table above does not.
- EBM runs twice: with four bags and ten pairwise interactions, and with interpret's default settings (14 bags,
  automatic interactions; 15–20 minutes and more per fit on the larger sets, run on four cores). The defaults help
  on some tasks and hurt on others (Yeast 0.438 against 0.423; the appliances_change run is still going) (EBM full vs light in `E12_confirmation_confirmation.md` and
  `E15_second_datasets_confirmation_confirmation.md`). Symbolic regression fits on at most 5,000 training rows, 20 generations of 1,000 programs.
  PySR could not be installed here (it needs Julia) and is left for later.
- The boosted models use fixed, sensible hyperparameters rather than per-task tuning; IBA's set-ups were tuned.

## Interpretability, measured (E17)

Readable IBA gives the smallest explanations and the most faithful ranking of its terms, but its formulas are less
stable than the inputs they use. Measured on the development splits of all 21 tasks
(`E17_interpretability.md`; method in `scripts/interpretability.py`):

<!-- interp:start -->
| model | tasks | median size | stability of the explanation | stability of the inputs | faithfulness |
|---|---|---|---|---|---|
| IBA readable | 21 | 9 literals | 0.40 | 0.66 | 0.61 |
| lasso | 21 | 13 inputs | 0.66 | 0.66 | 0.52 |
| decision tree (depth 4) | 21 | 15 leaves | 0.59 | 0.59 |  |
| RuleFit | 18 | 29 rules and terms | 0.63 | 0.63 |  |
| symbolic regression | 18 | 21 nodes | 0.50 | 0.50 |  |
<!-- interp:end -->

- **Size.** For a single target, readable IBA reads as 1–20 literals (median 8), against a median of 13 inputs for
  lasso, 15 leaves for the tree, 29 rules and terms for RuleFit and 21 nodes for symbolic regression. With one
  formula set per class or label it grows with the classes: 31 literals for Dry Bean, 136 for crop, 120 for
  Emotions, 606 for Yeast and 794 for DSADS, which is no longer a short read.
- **Stability.** IBA uses the same variables about as consistently as the baselines (Jaccard 0.66 against 0.66 for
  lasso, 0.59 for the tree, 0.63 for RuleFit), but it recombines them into different literals from split to split
  (0.40), and the three search seeds agree at 0.32. The formula a reader sees on one split is therefore one of
  several near-equivalent formulas. Consensus formulas across splits and seeds, or a stability term in the search,
  are the natural next step.
- **Faithfulness.** The formula the model weighs most is the one whose removal hurts most in 79% of splits, and the
  rank correlation is 0.61 (lasso: 62%, 0.52). It is low where the model weighs hundreds of formulas (DSADS 0.02,
  Yeast 0.15).
- EBM was not refitted for E17; it keeps one shape function per input plus its interactions.

## Round 2: tuning the set-up per task (E9, E10, E16, E12)

All design choices tuned jointly on the development splits:

- **E9:** 1,692 combinations of scaling × grouping × literal limit × model on top (linear, LightGBM, XGBoost) ×
  transformations or embedding mode (`E9_tuning_summary.md`).
- **E16:** for the multiclass tasks, the same grid plus "about" predicates and the log link.
- **E10:** the best few per task with formula search (three seeds), automatic per-group transformations and
  language-model starts.
- **E12:** the chosen set-ups run once on the hold-out, next to the baselines (README table).

![Mean regret per design choice](../figures/tuning_regret.png)

Findings from the tuning:

- **XGBoost on top of the formulas** rarely helps: it is the best model on top only on ETT change and occupancy
  in development, and on occupancy it overfits the hold-out (0.104 against 0.059 for the readable set-up).
- **"About" predicates and the log link** are the largest single gain of round 2 (crop 0.124 → 0.110, DSADS
  0.218 → 0.197 in development).
- **Literal limits.** A limit that grows with group size (`iba.max_literals: sqrt`) won on the tasks with large
  groups (DSADS, SKIPP'D). Overall the limit mattered little, because under the product t-norm a long conjunction
  averages about 2⁻ᵏ and carries less signal.
- **Automatic per-group transformations** (`transforms.select: auto`) were chosen in development for ETT change and DSADS.
- **Search on tuned set-ups** added little once the set-up was tuned. Rounding the search's fitness to nine
  significant digits made it reproducible across machines (E14: ten seeds identical on both machines on four of
  five tasks; on crop the two differ by at most 0.0004).

![Ten seeds on two machines](../figures/seeds.png)

## Finance with text: StockNet (E11)

The task is to forecast 88 US stocks for 2014–2015 from prices plus the last five days' tweets. The tweets enter
as counts, FinBERT sentiment shares, and FinBERT or BGE-small embeddings used as prototype predicates. Results on
the paper's test period (October–December 2015):

- **Direction.** It stays near chance for every model: log loss 0.690–0.694 and accuracy 0.50–0.54. The best MCC
  is 0.086, from a linear model on all variables, close to the StockNet paper's 0.08. LightGBM overfits.
- **Text.** It lowers the loss by 0.2–0.3% at most. BGE prototypes gave −0.2% (Diebold–Mariano p = 0.03). The
  general BGE embedder did as well as the finance-specific FinBERT.
- **Size of the move.** It is predictable from volatility, not text: skill 2–4% over the recent-volatility
  forecast. IBA with search reaches a skill of 3.5%, level with the raw-variable models.

**The interpretable baselines on StockNet** (`E11_stocknet_baselines_confirmation.md`, same test period, all raw
variables including both tweet embeddings):

| model | direction: log loss ↓ (chance 0.693) | move size: RMSE ↓ (yesterday's move 0.01134) |
|---|---|---|
| IBA readable (search, three seeds) | 0.694 | 0.01094 |
| IBA default | 0.691 | 0.01108 |
| raw linear / lasso | 0.690 / 0.690 | 0.01095 / 0.01095 |
| decision tree (depth 4) | **0.680** | 0.01109 |
| RuleFit | 0.714 | 0.01091 |
| symbolic regression | 0.694 | 0.01193 |
| EBM light / default settings | 0.985 / 0.966 | 0.01187 / 0.01181 |
| LightGBM / XGBoost | 0.765 / 0.771 | 0.01093 / **0.01087** |

The depth-4 tree is the only model clearly better than chance on direction (accuracy 0.605, MCC 0.22), from a
few price and volatility splits rather than text. The flexible models overfit the 2014–2015 training period and
are worse than a coin flip. On move size every sensible model lands within 1% of each other.

## Multilabel (E18)

Two standard multilabel sets from the MULAN repository: Emotions (593 music clips, 72 audio features in nine
groups, six moods) and Yeast (2,417 genes, 103 expression features, 14 functional classes). Each label gets its
own binary model on shared, label-stratified splits (binary relevance); the metric is log loss averaged over the
labels, with macro ROC-AUC, Hamming loss and micro-F1 alongside (`E18_multilabel_confirmation_confirmation.md`).

| model | Emotions: log loss ↓ | macro AUC ↑ | Yeast: log loss ↓ | macro AUC ↑ |
|---|---|---|---|---|
| IBA default | 0.412 | 0.858 | 0.480 | 0.629 |
| IBA readable (E15 recipe) | 0.425 | 0.847 | 0.450 | 0.698 |
| IBA recipe + search (mean of three seeds) | 0.418 | 0.847 | 0.453 | 0.683 |
| lasso | 0.391 | 0.869 | 0.443 | 0.703 |
| EBM light | **0.372** | 0.889 | **0.423** | 0.737 |
| XGBoost | 0.375 | 0.889 | 0.424 | **0.740** |
| LightGBM | 0.400 | **0.897** | 0.449 | 0.738 |

- Binary relevance with IBA works out of the box, but on these two sets IBA is a mid-table model: better than the
  tree and RuleFit, level with symbolic regression (worse on Emotions, better on Yeast), worse than lasso, EBM and
  boosting.
- The recipe fixed in E15 helps on Yeast and not on Emotions, where the default IBA model is better.
- Readability suffers most here: one formula set per label means 120 literals for Emotions and 606 for Yeast
  (E17). A shared set of formulas across labels is the natural extension.

