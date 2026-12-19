# How the method was developed: experiment history

The [README](../README.md) reports the final method and its final results. This document records how the project
got there: the first round of development experiments (E0–E7) and their confirmation (E8), the second round that
tuned the set-up per task (E9, E10, E16), the development of the StockNet task (E11), the larger anomaly test on
PSM and its tuning (E15, E21), the wider search space (E20), the first test of whether the statements themselves
transfer (E22), Study 2, which tests it on matched pairs (T0–T4), and four follow-ups (E23–E26): the model on top
tuned like the comparison models, the log link bounded and calibrated, consensus formulas and formulas shared across
labels, changes to the method itself (E27–E30): grown statements, threshold attributes and copula products, their
follow-ups (E31–E34): a stopping rule for grown statements, statement pairs, fold-safe cut points and three fixes,
and the dataset expansion (E35, E36). [Where each idea ended up](#where-each-idea-ended-up) lists every idea tried
and whether it is part of the recipe, an option or dropped.
Numbers here describe
earlier set-ups and are kept for the record; the README's tables supersede them. Every experiment has a spec in
[`experiments/`](../experiments) and a report in [`docs/results/`](results).

## Experiment index

| id | stage | question | report |
|---|---|---|---|
| E0 | development | How close do IBA formulas come to models on all raw variables (linear, LightGBM, XGBoost, PCA, lasso)? | [E0](results/E0_benchmark_development.md) |
| E1 | development | Starting formula: from training correlations or random? | [E1](results/E1_init_development.md) |
| E2 | development | Does the artificial bee colony search improve on the start? | [E2](results/E2_search_development.md) |
| E3 | development | Design: rank or min-max attributes, product or minimum ⊗, 1 / 2 / 3 literals | [E3](results/E3_design_development.md) |
| E4 | development | Groups found by clustering against expert groups | [E4](results/E4_groups_development.md) |
| E5 | development | How embeddings should enter (prototype, probe, PCA, raw dimensions) | [E5](results/E5_embeddings_development.md) |
| E6 | development | Multiclass: shared or per-class formulas | [E6](results/E6_multiclass_development.md) |
| E7 | development | Formulas proposed by a language model from variable descriptions only | [E7](results/E7_llm_prior_development.md) |
| E8 | confirmation | The frozen round-1 variants on the hold-out | [E8](results/E8_confirmation_confirmation.md) |
| E9 | development | Round 2: every combination of scaling, grouping, literal limit, model on top and transformations | [E9](results/E9_tuning_summary.md) |
| E16 | development | Round 2, multiclass: the same grid plus "about" attributes and the log link | [E16](results/E16_multiclass_tuning_development.csv) |
| E10 | development | Round 2: search, seeds, automatic transformations and language-model starts on the best set-ups | [E10](results/E10_search_development.md) |
| E19 | development | Tuning the comparison models on the same development splits | [E19](results/E19_baseline_tuning_summary.md) |
| E12 | confirmation | The tuned set-ups and the comparison models on the hold-out (first nine tasks) | [E12](results/E12_confirmation_confirmation.md) |
| E13 | rolling | The confirmation set-ups over three held-out windows | [E13](results/E13_rolling_summary.md) |
| E14 | confirmation | Ten seeds of the search on two machines | [E14](results/E14_seeds_confirmation.md) |
| E15 | development, confirmation | A second dataset per domain, one recipe fixed in advance | [E15](results/E15_second_datasets_confirmation_confirmation.md) |
| E11 | development, confirmation | Finance with text: StockNet prices and tweets | [E11](results/E11_stocknet_confirmation.md) |
| E17 | development | Interpretability measured: size, stability, faithfulness | [E17](results/E17_interpretability.md) |
| E18 | development, confirmation | Multilabel tasks by binary relevance | [E18](results/E18_multilabel_confirmation_confirmation.md) |
| E20 | development | A wider search space: PSO and DE next to ABC, two statements per group, "about" attributes for binary tasks | [E20](results/E20_search_space_development.md) |
| E21 | development, confirmation | PSM tuned, after the fixed recipe failed there | [E21](results/E21_psm_tuning_confirmation_confirmation.md) |
| E22 | confirmation | Do the statements travel? ETTh1's statements on ETTh2 | [E22](results/E22_rule_transfer_confirmation.md) |
| E23 | development, confirmation | The model on top of the chosen IBA set-ups tuned with the comparison models' grids | [E23](results/EXTENSIONS.md#e23-the-model-on-top-tuned), [development](results/E23_estimator_tuning_development.md), [hold-out](results/E23_estimator_tuning_confirmation_confirmation.md) |
| E24 | development, confirmation | The log link of the per-class "about" models: a floor × a temperature × C | [E24](results/EXTENSIONS.md#e24-bounding-and-calibrating-the-log-link), [development](results/E24_link_calibration_development.md), [hold-out](results/E24_link_calibration_confirmation_confirmation.md) |
| E25 | development, confirmation | Consensus formulas: the vote of formulas chosen on five parts of the training rows | [E25](results/EXTENSIONS.md#e25-consensus-formulas), [development](results/E25_consensus_development.md), [hold-out](results/E25_consensus_confirmation_confirmation.md) |
| E26 | development, confirmation | Multilabel with one formula set shared by all labels | [E26](results/EXTENSIONS.md#e26-formulas-shared-across-labels), [development](results/E26_shared_labels_development.md), [hold-out](results/E26_shared_labels_confirmation_confirmation.md) |
| E27 | development | More statements than one conjunction per group: grown on the residual (within groups, or across groups), or read off a lasso path | [E27](results/E27_statement_growth_development.md), [overview](results/METHOD_PILOTS.md) |
| E28 | development | The generalized product fitted to the training rows: the empirical copula, a Gumbel copula per statement | [E28](results/E28_copula_development.md), [overview](results/METHOD_PILOTS.md) |
| E29 | development | Attribute shapes: "x above t" soft steps at learned cut points, a heavier-tailed "about" | [E29](results/E29_attribute_shapes_development.md), [overview](results/METHOD_PILOTS.md) |
| E30 | development, confirmation | Threshold attributes × grown statements, the best per task run once on the hold-out | [overview](results/METHOD_PILOTS.md), [development](results/E30_combined_development.md), [hold-out](results/E30_combined_confirmation_confirmation.md) |
| E31 | development | A stopping rule for grown statements: every inner fold and the penalised mean must improve, at most one per group | [E31](results/E31_STOPPING_RULE.md) |
| E32 | development | Grown candidates that combine two of the formula's statements ("A AND B", "A AND NOT B") | [E32](results/E32_STATEMENT_PAIRS.md) |
| E33 | development | Cut points of "x above t" chosen again inside each inner fold | [E33](results/E33_FOLD_SAFE.md) |
| E34 | development | Three fixes before the expansion: link-consistent search, no repeated statements, stable ties in the grouping | [E34](results/E34_FIXES.md) |
| E35 | development | Pilot on the expansion's 20 new development datasets: does each run end to end, and how long does it take? | [E35](results/E35_EXPANSION_PILOT.md) |
| E36 | development | The expansion's development run: the candidate recipe's 16 settings and the tuned comparison models on all 42 development tasks; E36b settles about, link and calibration; recipe frozen (recipe-v1) | [E36](results/E36_EXPANSION_DEVELOPMENT.md) |
| E37 | confirmation | The pre-registered confirmation on 66 unseen tasks with the frozen recipe: selection on development splits, one hold-out score per model, the IBA-DR carry-over | [E37](results/E37_CONFIRMATION.md) |
| E38 | development | Image embeddings: class prototypes, a probe, both, or principal components in several groups, instead of the recipe's 32 prototypes as one group; exploratory, on development tasks only, after the confirmation | stage 1: the probe with class prototypes is the best IBA form on all four tasks and beats lasso on all four; the recipe's prototypes were the bottleneck ([report](results/E38_IMAGE_EMBEDDINGS.md)); stage 2: at 224 pixels named concepts + class prototypes + residual probe are best on BloodMNIST, probe + class prototypes on BreastMNIST ([report](results/E38_STAGE2_CONCEPTS.md)); stage 3: the concept model's accuracy is mostly carried by named concepts, one literal per statement makes it a third smaller ([report](results/E38_STAGE3_READABILITY.md)); stage 4, three fresh tasks: both primary claims hold on two of three, best model of all on chest X-rays ([report](results/E38_STAGE4_FRESH.md)) |
| T0 | confirmation | Study 2, the sources: the fixed recipe on each source dataset; its statements and weights are carried | [T0](results/T0_transfer_sources_confirmation.md) |
| T1–T4 grids | development | Study 2, L3: a small grid per target (scaling × literals × transformations) | [T1](results/T1_servers_grid_development.md), [T2](results/T2_weather_grid_development.md), [T3](results/T3_energy_grid_development.md), [T4](results/T4_industrial_grid_development.md) |
| T1–T4 | confirmation, rolling | Study 2: the source's statements with frozen (L1) or refitted (L2) weights on each target's hold-out, against L0, L3, the default and the linear model | [Study 2](STUDY2_TRANSFER.md), [summary](results/STUDY2_summary.md), [per target](results/STUDY2_transfer.md), [windows](results/STUDY2_rolling.md) |

## Round 1 (E0–E8): the first design

The first nine tasks, on seven datasets, were used to decide the design on development splits (E0–E7). Four
variants were then frozen and run once on the hold-out (E8). All IBA models of round 1 use one formula per group,
at most two literals, rank attributes and a linear model on top unless stated otherwise.

### Development findings (E0–E7)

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

### Confirmation of round 1 (E8)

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

### Caveats of round 1

- One dataset per domain. The ranking of models varies by task, and four datasets carry most of the wins.
- Confirmation is a single hold-out per task: the last 15% of each time series, the last experiments of
  skab, the last days of SKIPP'D, the fixed occupancy test periods, people 7–8 of dsads, and a stratified
  15% of crop. The paired tests in `E8_confirmation_confirmation.md` treat rows within that hold-out
  as the unit, so they say nothing about variation across periods.
- Search improved confirmation results more often than development results predicted (for example
  occupancy). Read it as "usually helps" rather than a rule.
- Language-model draws were made once, with `claude-opus-5-5`, and stored in `priors/` with their prompt
  hashes. Rerunning the elicitation may give different formulas.

## Round 2 (E9, E10, E16): tuning the set-up per task

Round 1 changed one design choice at a time. Round 2 tuned all of them jointly, per task, on the development
splits only, and confirmed the chosen set-ups once on the same hold-outs (E12).

- **E9** crossed predicate scaling (rank, min-max) × grouping (expert, one variable per group, and clustering by
  hierarchical, VARCLUS, spectral and k-means methods) × literal limit (2, 3, √ of the group size) × model on top
  (linear, LightGBM, XGBoost) × transformation recipe or embedding mode ([summary](results/E9_tuning_summary.md)).
  Spectral and k-means grouping were added to the grid in December 2026, after round 1 had shown them competitive
  in E4.
- **E16** did the same for the multiclass tasks, adding "x about v" attributes and the log link.
- **E10** took the three best readable set-ups and the best set-up overall per task and ran each with the bee-colony
  search (three seeds), with transformations chosen per group automatically, and with the language-model start.
- **E19** gave the comparison models a tuning grid of their own on the same splits (December 2026), so that the
  hold-out comparison (E12) does not set tuned IBA against untuned baselines. How much a model's setting matters
  varies widely: the worst setting of a logistic regression on crop has 5.6 times the log loss of the best, while
  ridge regression is nearly insensitive ([summary](results/E19_baseline_tuning_summary.md)). On the hold-out the
  tuning helped most where the standard setting was poor (LightGBM on ETT change, RMSE 2.46 → 1.57; the decision tree
  on crop, log loss 1.42 → 0.62), but a setting chosen in development was sometimes worse on the hold-out (RuleFit on
  ETT rise 0.365 → 0.423; symbolic regression on SKAB, PR-AUC 0.50 → 0.40). The README reports the tuned versions;
  [HEAD_TO_HEAD.md](results/HEAD_TO_HEAD.md) has both.

![Mean regret per design choice](figures/tuning_regret.png)

Findings from the tuning:

- **Clustered groups** give the best readable set-up on five of the nine tasks: k-means on crop (log loss 0.1075
  against 0.1204 with the expert groups) and DSADS (0.171 against 0.209), hierarchical clustering on ETT rise, Jena
  change and Jena frost. The expert groups stay best on ETT change, occupancy, SKAB and SKIPP'D, where they follow
  the physics of the system (the transformer's load levels, a room's light, CO₂ and humidity, the pump's sensors, the
  sky camera and the forecast). Spectral and k-means grouping were added to the grid in December 2026; they changed
  the candidates carried into the search stage (E10) on crop and DSADS (k-means instead of VARCLUS) and on ETT rise
  and Jena change (a k-means set-up as the second candidate).
- **XGBoost on top of the formulas** rarely helps: it is the best model on top only on ETT change and occupancy
  in development, and on occupancy it overfits the hold-out (0.104 against 0.059 for the readable set-up).
- **"About" predicates and the log link** together are the largest single gain in development (best readable set-up
  without them → with them: crop 0.129 → 0.108, DSADS 0.218 → 0.171); either one alone gains little. On DSADS the
  gain did not carry to the hold-out (unseen people), where the log link made a few predictions very confident and
  very wrong (README §5.6).
- **Literal limits.** A limit that grows with group size (`iba.max_literals: sqrt`) won on the tasks with large
  groups (DSADS, SKIPP'D). Overall the limit mattered little, because under the product t-norm a long conjunction
  averages about 2⁻ᵏ and carries less signal.
- **Automatic per-group transformations** (`transforms.select: auto`) were chosen in development for ETT change and DSADS.
- **Search on tuned set-ups** added little once the set-up was tuned. Rounding the search's fitness to nine
  significant digits made it reproducible across machines (E14: ten seeds identical on both machines on four of
  five tasks; on crop the two differ by at most 0.0004).

![Ten seeds on two machines](figures/seeds.png)

## StockNet development (E11)

The task is to forecast 88 US stocks for 2014–2015 from prices plus the last five days' tweets. The tweets enter
as counts, FinBERT sentiment shares, and FinBERT or BGE-small embeddings used as prototype predicates. Results on
the paper's test period (October–December 2015):

- **Direction.** It stays near chance for every model: log loss 0.690–0.694 and accuracy 0.50–0.54. The best MCC
  is 0.086, from a linear model on all variables, close to the StockNet paper's 0.08. LightGBM overfits.
- **Text.** It lowers the loss by 0.2–0.3% at most. BGE prototypes gave −0.2% (Diebold–Mariano p = 0.03). The
  general BGE embedder did as well as the finance-specific FinBERT.
- **Size of the move.** It is predictable from volatility, not text: skill 2–4% over the recent-volatility
  forecast. IBA with search reaches a skill of 3.5%, level with the raw-variable models.

## PSM: a larger anomaly test, and tuning it (E15, E21)

SMD's hold-out has seven anomalous rows from three events, too few to judge the readable model's strong result there
(it ranks all seven among its 73 highest-risk rows of 4,272). PSM (eBay's Pooled Server Metrics, 25 anonymous
metrics per minute) was added with the same fixed recipe: 64 anomaly events in development, 8 in the hold-out
(5,194 anomalous rows of 13,177).

- **Development showed no warning.** On PSM's four development splits the readable recipe reaches PR-AUC 0.39, level
  with the linear model (0.39), with LightGBM at 0.71 ([E15 development](results/E15_second_datasets_development.md)).
- **The hold-out fell for every model, most for the readable one**: 0.28 against a base rate of 0.39, below chance
  in each of the three hold-out windows; the linear model 0.56, LightGBM 0.51, an unsupervised isolation forest
  0.54. The statements learned on the earlier events point the wrong way on the later ones.
- **Tuning (E21)** was added after this result, so it is reported apart: a grid of 96 IBA set-ups and 68
  comparison-model settings on PSM's development splits ([development](results/E21_psm_tuning_development.md)), each
  model's best run once on the hold-out ([confirmation](results/E21_psm_tuning_confirmation_confirmation.md)). The
  tuned readable model (min-max, hierarchical groups, three literals, raw values and rolling spread) reaches 0.39
  (development 0.50), the best IBA set-up overall (LightGBM on top) 0.45, and the tuned comparison models 0.41–0.54
  (development up to 0.72). Tuning narrows the gap but does not close it. Measured by log loss instead, the tuned
  readable model is the best of them, because the others are confidently wrong on the later events.

## A wider search space (E20)

E20 asked whether the readable set-up chosen in E10 could be improved by another search algorithm, a wider search
space or "about" attributes on binary tasks. For each of the first nine tasks it took the chosen set-up and ran, on
the same development splits ([E20 report](results/E20_search_space_development.md)):

- the bee colony (ABC), particle swarm optimisation (PSO) and differential evolution (DE), three seeds each, with the
  same budget of 400 formula sets;
- the same three with **two statements per group** and twice the budget (800);
- for the four binary and anomaly tasks, **"about" attributes** around the event class, with and without the log link.

Relative to one-statement ABC (median over the nine tasks; + = worse):

| change | median | best case | worst case |
|---|---|---|---|
| PSO instead of ABC | +0.1 % | DSADS −3.2 % | occupancy +43 % (one seed) |
| DE instead of ABC | +0.1 % | occupancy −3.8 % | DSADS +3.9 % |
| two statements, PSO | −2.0 % | DSADS −6.2 % | occupancy +33 % |
| two statements, DE | −0.9 % | Jena frost −3.2 % | DSADS +3.5 % |
| two statements, ABC | −0.1 % | DSADS −12.1 % | occupancy +3.8 % |
| "about" attributes (binary) | +21 % | ETT rise −0.5 % | occupancy +152 % |
| "about" with the log link | +16 % | – | ETT rise +6.7 % |

- **The search algorithm matters little.** PSO and DE are as good as ABC on the median and no better on any task by
  more than a few per cent; PSO varies most between seeds (one PSO seed on occupancy lost 43 %).
- **Two statements per group help where the search already helped.** They improved on the chosen set-up only on the
  three tasks whose chosen set-up already used a search: Jena change (PSO, 2.4385 against 2.4957, −2.3 %), Jena frost
  (DE, 0.1846 against 0.1907 for the same set-up with one statement and three seeds, −3.2 %) and SKIPP'D (ABC, 2.8576
  against 2.9016, −1.5 %). The price is length: about twice the literals (Jena change 19 against 9). On the six tasks
  whose chosen set-up had no search, adding any search, with one statement or two, did not beat it in development,
  as in E10.
- **"About" attributes do not help binary tasks.** They describe a class that sits in a band of a variable; the
  event classes here (frost, a rise, an anomaly, an occupied room) sit at one end of their variables, where
  *"x is high"* already says it. They stay a multiclass tool (crop, DSADS, Dry Bean).
- **Selection.** The confirmation spec (E12) now chooses the readable set-up from E10 and E20 together, on development
  results only; an E10 family that E20 repeats with three seeds (the same configurations) is judged on all three. The
  choice changed on Jena change, Jena frost and SKIPP'D, which were confirmed again on the hold-out (E12), over the
  three windows (E13) and for interpretability (E17).
- **A bug found on the way.** The first E20 runs started the second statement of a group as a copy of the first, and
  per-class models with two statements failed; both were fixed and all two-statement runs repeated before these
  results.

## Do the statements travel? (E22)

ETTh1 and ETTh2 are two transformers with the same eleven variables and tasks, the one pair in the project where the
learned statements themselves can be tried on a second dataset. ETTh1's confirmed statements were used on ETTh2
unchanged, with only the attribute scaling and the weights refitted on ETTh2's development rows
([E22](results/E22_rule_transfer_confirmation.md)).

| task (ETTh2 hold-out) | ETTh1's statements | ETTh2's own recipe | default IBA | linear |
|---|---|---|---|---|
| oil temperature change over 6 h, RMSE | 4.076 | 4.023 | 4.094 | 4.011 |
| large oil-temperature rise, log loss | 0.249 | 0.230 | 0.243 | 0.217 |

For the change task the transferred statements land between the default model and ETTh2's own, and the two strongest
statements of each are the same (*"oil temperature is NOT high compared with the last 24 hours"* and *"the sine of
the hour, an hour ago, is high"*); the statements about the loads differ. For the rise task they do worse than the
default model. The other second datasets share no variables with their first dataset, so they test the recipe only;
the study on matched pairs that this called for is Study 2, below.

## Study 2: do the statements transfer? (T0–T4)

Pre-registered in [STUDY2_TRANSFER.md](STUDY2_TRANSFER.md) (pairs, protocol, decision rules, committed before any
target hold-out was used), then run once. Matched pairs: SMD machine-1-1 → the other 27 machines, Beijing Aotizhongxin
→ the other 11 stations (two tasks), ETTh1 → ETTh2 and ETTm1 → ETTm2 (two tasks each), SKAB valve1 → valve2 → other;
the crop task has no genuine second dataset (every candidate is a copy or the parent of the Kaggle file) and was
dropped. The source model is the fixed recipe of Study 1 fitted on the source (T0); on each target, scored once on
its hold-out: the source's statements and weights frozen (L1), the statements with the weights refitted (L2), the
recipe on the target (L0), the best of an 8-set-up grid on the target's development splits (L3), the default IBA
model and the linear model; three hold-out windows for all; paired tests on identical rows; Jaccard overlap between
the carried statements and the target's own.

The statements transfer (L2 within 10 % of L0 on 42 of 52 transfers, better than the default IBA model on 38), the
weights mostly do not (L1 within 10 % on 27 of 52; on the anomaly tasks the frozen logistic weights give extreme
probabilities). What does not transfer: the energy *rise* statements (+32 %), SKAB's valve statements on rotor and
cavitation faults (+22 % to +34 %), and the frozen weights on one frost station (+117 %). The carried statements share
few literals with the target's own (median Jaccard 0.11 on servers, 0.64 on weather) and predict about as well: on
these data several statement sets describe a target equally well. A target-tuned set-up gains little over the fixed
recipe and, on the servers, is worse than it on 16 of 23 machines. Results and the per-target tables:
[STUDY2_TRANSFER.md §8](STUDY2_TRANSFER.md#8-results), [STUDY2_summary.md](results/STUDY2_summary.md),
[STUDY2_transfer.md](results/STUDY2_transfer.md), [STUDY2_rolling.md](results/STUDY2_rolling.md).

## The model on top, the log link, consensus and shared formulas (E23–E26)

Four follow-ups to the confirmed results, asked for after them, each chosen on the development splits and run once on
the hold-out; specs by [`scripts/make_extensions.py`](../scripts/make_extensions.py), summary by
[`scripts/extensions_report.py`](../scripts/extensions_report.py) in [EXTENSIONS.md](results/EXTENSIONS.md).

- **E23, the model on top tuned.** The comparison models' hyperparameters had been tuned on the development splits
  (E19), the model on top of the IBA statements had not: the logistic regression ran at C = 1 and the boosted models at
  their defaults (ridge regression picks its own penalty in every fit, for IBA and the raw linear model alike). E23
  gave the confirmed set-ups (E12, and E21 for PSM) the same grids: C in {0.1, 1, 10}, and the eight LightGBM or
  XGBoost settings plus the defaults. For the logistic regression the choice moved the hold-out by at most 0.3 % (C
  stayed 1 on crop, DSADS and ETT rise; C = 10 on occupancy and Jena frost, 0.1 on SKAB and PSM): with a handful of
  standardised statements and thousands of rows, C = 1 hardly regularises. For the boosted models on top (IBA overall)
  it helped ETT change (1.531 → 1.478) and Jena change (1.753 → 1.709) and hurt occupancy (0.104 → 0.119), as tuning
  did for some comparison models in E12.
- **E24, the log link bounded and calibrated.** For the per-class "about" models with the log link (crop, DSADS, and
  Dry Bean's fixed recipe as a check): a floor on each statement's degree before the logarithm (1e-6 as before, 1e-3,
  0.01, 0.05) × a temperature fitted on out-of-fold predictions inside the training rows (whole people held out on
  DSADS) × C (0.1, 1, 10), 24 combinations. Development chose the temperature with C = 0.1 for DSADS (0.163 against
  0.171) and the temperature alone for crop; on the hold-out DSADS fell from 0.512 to 0.379 (accuracy 88.2 → 88.8 %)
  and crop stayed at 0.128. The hold-out runs of each remedy alone, named before the hold-out was used, show where the
  gain comes from: C = 0.1 alone gives 0.352, a floor of 0.01 0.476, the temperature alone 0.492. The temperature
  fitted inside the training rows is 1.07: the training people look calibrated to one another, and only new people
  reveal the overconfidence, so a calibration fitted on them cannot find it; a stronger penalty, which shrinks every
  weight, can.
- **The confirmed set-ups take E23's and E24's choices.** [`make_confirmation.py`](../scripts/make_confirmation.py)
  merges them into E12 (and [`make_psm_tuning.py`](../scripts/make_psm_tuning.py) into E21), E13 and E17 were rerun for
  the changed set-ups, and the README's tables use them. The readable model's record against each comparison model is
  unchanged, except that on DSADS it now beats the default IBA model and LightGBM (the default 17 → 18 tasks,
  LightGBM 7 → 8); the formulas themselves are unchanged, since the search scores formulas with its own fixed model.
- **E25, consensus formulas.** Against the instability of the literals (E17), each formula was chosen on five parts of
  the training rows, each leaving a fifth out (whole blocks and periods), and the literals chosen on at least three
  were kept. Literal stability across splits moved from a median of 0.39 to 0.41: it rose where a search with two
  statements per group made formulas unstable (Jena change 0.13 → 0.30 across splits and 0.20 → 0.38 across seeds;
  PSM 0.41 → 0.49) and stayed within a few hundredths on the set-ups without a search, whose formulas come from
  correlations. Hold-out accuracy was within 1 % on seven of ten tasks, worse on Jena change (2.33 → 2.37) and PSM
  (0.386 → 0.313), better on DSADS (0.512 → 0.450). Kept as the option `iba.consensus`, not adopted.
- **E26, formulas shared across labels.** For multilabel, one formula set chosen on all labels together (mean
  association for the start, mean inner-fold loss for the search), each label with its own weights. It reads as 18 and
  40 literals instead of 120 and 606 (Emotions, Yeast; with the search 12 and 20 instead of 90 and 338), at a hold-out
  log loss within 3 % of one formula set per label (Emotions 0.425 → 0.436, Yeast 0.450 → 0.449 without search).
  Kept as the option `iba.shared_labels`.

## Changes to the method itself (E27–E30)

Asked for after the follow-ups: can the method itself do better? Each change was built on its own branch
(`method/sparse-statements`, `method/copula-product`, `method/attribute-shapes`, together in `method/combined`), tried
on the development splits of the first nine tasks against the confirmed readable set-up of each task, and the best
combination per task was run once on the hold-out. Specs by
[`make_statement_growth.py`](../scripts/make_statement_growth.py), [`make_copula.py`](../scripts/make_copula.py),
[`make_attribute_shapes.py`](../scripts/make_attribute_shapes.py) and [`make_combined.py`](../scripts/make_combined.py);
overview by [`method_pilots_report.py`](../scripts/method_pilots_report.py) in
[METHOD_PILOTS.md](results/METHOD_PILOTS.md). Every variant and its readable reference ran in the same environment: two
library versions (scikit-learn 1.7 and 1.10) moved one ETT rise split's formula through a near-tie of the correlation
start, and with it that task's development log loss from 0.341 to 0.346, more than some of the effects measured here.

- **E27, more statements.** One conjunction per group compresses a group into one statement, and a linear model on
  top cannot combine two groups. *Growth* keeps the chosen formula and adds up to three statements, each the candidate
  most correlated with what the formula leaves unexplained (conjunctions within a group, up to its literal limit; with
  cross-group candidates also pairs of literals from two groups), kept only if it lowers the inner-fold score by at
  least 0.5 %. On development it helped five tasks (DSADS −10.5 % log loss, Jena change −6.6 % RMSE with
  cross-group statements, SKAB +8.8 % PR-AUC, ETT rise −2.8 %, ETT change −2.6 %), left Jena frost and SKIPPD as they
  were (the gate rarely let a statement in), and hurt occupancy (+4.5 %, +38 % with cross-group statements) and crop
  (+3.5 %), at up to five more literals per split on the single-formula tasks. *Sparse selection* — up to ten
  statements read off a lasso path over the same candidates, RuleFit's recipe with IBA statements as the rules —
  helped only SKAB (+8.5 %) and was worse elsewhere, badly on DSADS and SKIPPD: on time-ordered inner folds the path's
  choice is noisy, and many correlated candidates invite statements that fit the training period only.
- **E28, a copula as the generalized product.** With rank attributes every attribute is uniform, and a generalized
  product that is a copula reads as a probability: "x high AND y high" is the share of training rows below the row in
  both. The empirical copula and a Gumbel copula per statement (θ from the statements' Kendall tau) replaced the
  product, which assumes independent attributes even inside groups clustered for their correlation. Accuracy did not
  follow the theory: the Gumbel copula stayed within 2 % of the product on seven tasks and lost 2.4 % on Jena frost
  and 7.5 % on DSADS; the empirical copula was worse on eight of nine tasks, by up to 87 % (crop, where its grid is
  coarse for four-literal "about" statements), and two to four times slower. The probability reading is available
  (`iba.tnorm: copula`, `gumbel`) at no gain in accuracy.
- **E29, attribute shapes.** "x high" is a ramp from the training minimum to the maximum, or the rank; a threshold
  ("frost below 0 °C") needs a step. "x above t" is a soft step at the cut point a decision stump would choose on the
  training rows (per class for per-class formulas), next to "x high" or instead of it. Added, it helped SKAB (+9.6 %),
  crop (−7.1 % log loss) and occupancy (−5.0 %); instead of "x high" it helped SKAB more (+17 %), occupancy a little
  (+1.7 %), and hurt the other seven tasks (up to +28 % on Jena frost). The cut points move between splits,
  so literal stability (counting "x above t" as one literal whatever t) fell, e.g. occupancy 0.83 → 0.34. A
  heavier-tailed "about" (1 / (1 + z²)) helped DSADS a little (−1.6 %) and hurt crop (+5.4 %).
- **E30, together and on the hold-out.** Attributes (as chosen, thresholds added, thresholds instead) × statements (as
  chosen, grown, grown across groups) per task; the best combination in development (mean over seeds, ties to the
  simpler) was run once on the hold-out next to the readable set-up. Development chose growth for DSADS, ETT rise and
  Jena frost, growth across groups for Jena change and ETT change, thresholds for crop and occupancy, both for SKAB,
  and nothing for SKIPPD. On the hold-out:

| task | chosen | readable | chosen | change |
|---|---|---|---|---|
| DSADS (log loss) | grown statements | 0.379 | 0.284 | −25.0 % |
| crop (log loss) | thresholds added | 0.128 | 0.111 | −13.3 % |
| Jena change (RMSE) | grown, across groups | 2.328 | 2.135 | −8.3 % |
| occupancy (log loss) | thresholds added | 0.0596 | 0.0553 | −7.1 % |
| ETT change (RMSE) | grown, across groups | 1.466 | 1.447 | −1.3 % |
| ETT rise (log loss) | grown statements | 0.376 | 0.376 | no statement added |
| Jena frost (log loss) | grown statements | 0.2007 | 0.2006 | ±0 |
| SKAB (PR-AUC) | thresholds added, grown across groups | 0.364 | 0.361 | −0.6 % |

  Five of eight improved, two were unchanged, and on SKAB the +21.8 % of development did not carry over. Against the
  comparison models tuned in E19, the chosen set-ups now beat lasso on Jena change (2.135 against 2.200) and DSADS
  (0.284 against 0.330), and on DSADS also EBM with interpret's defaults (0.293): of the nine tasks, readable IBA beats
  lasso on four instead of two. The confirmed set-ups of the README are not changed; adopting E30's choices would mean
  rerunning E13 and E17 for the changed set-ups, as was done for E23 and E24.

## A stopping rule, statement pairs, fold-safe cuts and fixes (E31–E34)

Four follow-ups to E27–E30 on the same nine tasks and development splits, each against the confirmed readable set-up
of its task, with every comparison made between records of one machine.

- **E31, a stopping rule for grown statements.** E27 kept a grown statement when it lowered the mean inner-fold
  score by 0.5 %; with pairs across groups that rule cost occupancy 38 % in log loss. E31 keeps a statement only if
  the loss falls on every inner fold and the mean score, literal penalty included, still falls, with at most one
  statement per group (`iba.add_statements: -1`, `iba.add_rule: folds`, `iba.cross_groups: 2`). With pairs across
  groups the median gain is +2.7 % and the worst task loses 2.4 % (crop), against +2.4 % and −38.2 % for E27's rule
  ([E31](results/E31_STOPPING_RULE.md)). This is the growth rule of the recipe.
- **E32, statement pairs.** Candidates that combine two of the formula's own statements helped five tasks by 0.2 to
  1.4 points and cost occupancy 39 points on the test folds, the failure E31 had removed. An option, off by default
  (`iba.statement_pairs`; [E32](results/E32_STATEMENT_PAIRS.md)).
- **E33, fold-safe cut points.** Choosing the cut point of "x above t" again inside each inner fold did not help. An
  option, off by default (`iba.fold_safe`; [E33](results/E33_FOLD_SAFE.md)).
- **E34, three fixes.** The search scores formulas through the model's link, a group's second statement may not
  repeat its first, and near-ties in the automatic grouping resolve the same way with any library version. Seven of
  the nine tasks did not move and the other two moved by under a point (Jena frost +0.3, SKIPP'D −0.5); the median
  gain of growth stays at +2.7 %. On ETT rise the groups now agree between the two machines in all four splits; the
  two machines still pick slightly different statements there (log loss 0.3389 on the Mac, 0.3349 in the cloud), so
  comparisons stay within one machine. The fixes are on in the recipe ([E34](results/E34_FIXES.md)).

## The dataset expansion (E35, E36)

The results up to E34 rest on 22 tasks from 16 datasets, all of them used during development. The expansion adds
datasets drawn by rules written down before the draw ([`expansion/rules.yaml`](../expansion/rules.yaml), eight
amendments, each made before any model was run on a drawn dataset) and splits them into two pools
([`expansion/final_list.csv`](../expansion/final_list.csv)):

- **development, 42 tasks:** the 22 existing tasks, 14 drawn datasets and 6 tasks on 5 series of the IBA-DR weekly
  panel. The recipe is tuned here.
- **confirmation, 66 tasks:** 60 drawn datasets (18 medical) and 6 IBA-DR tasks. They stay closed until the recipe is
  frozen and tagged; each IBA-DR confirmation series also gets its development partner's statements with the
  weights refitted ([`expansion/named_pairs.csv`](../expansion/named_pairs.csv)).

New in the method for these data: categorical attributes "x is c" (the 10 most frequent levels and "other"), splits
by patient or group, image inputs as a frozen DINOv2-small embedding, and a data source for the prepared datasets.

- **E35, the pilot.** All 20 new development datasets ran end to end on the Mac with untuned settings (40 studies,
  256 s). Growth lowered the loss on 13 of 20 (median +1.4 %). Two fixes came out of it: pairs across groups are
  scored in blocks (backdoor has 39,000 pairs), and growth is skipped for one formula shared by all classes
  ([E35](results/E35_EXPANSION_PILOT.md)).
- **E36, the development run** (4,212 studies) and **E36b**, its add-on on the open items (76 studies). Every task
  chose its setting from the 16 on its own development splits. Growth wins on 37 of 42 tasks, thresholds on 21. IBA
  beats each interpretable comparison model on most tasks (tree 33, linear 31, lasso 28, EBM 25 of 42; RuleFit 24
  of 38), but the best interpretable model of each task beats it on 32 of 42 (median −2.4 %) and the best of all
  models on 35 (−3.2 %). E36b keeps "x about v", temperature and the log link off for binary and anomaly tasks,
  confirms the multiclass choices and adopts the log link for multilabel. The recipe is frozen as 
  ([E36](results/E36_EXPANSION_DEVELOPMENT.md)).

## The confirmation (E37)

The 66 confirmation tasks (60 drawn, 18 of them medical, and 6 IBA-DR series) were opened only after the recipe was
frozen (`recipe-v1`) and the analysis written down (amendment 9). Each model chose its setting on the task's
development splits and was scored once on the hold-out. **IBA is better than lasso (median +2.8 %, Holm p = 0.0015)
and worse than EBM (−3.6 %, p < 0.001) and LightGBM (−6.0 %, p < 0.001)**, as in development. It is ahead of the linear
model, the tree and the default IBA model, level with RuleFit, and behind XGBoost and the best interpretable model
chosen on development splits (−4.0 %, mostly EBM). On the IBA-DR series it is level with the boosted models, and the
partner's statements carried over unchanged beat the series' own IBA model on 5 of 6 series. It is weakest on
regression tables and image tasks ([E37](results/E37_CONFIRMATION.md)).

## E38, image embeddings

E37's selection run (development splits of the confirmation pool, 16 December 2026) showed IBA far behind on the
image-only tasks: PneumoniaMNIST −171 % against the linear model and −127 % against LightGBM, HAM10000 −27 % and
−24 %; in E36 BreastMNIST was −2 % and −21 %. The recipe turns an image's DINOv2 embedding (384 numbers) into its
similarity to 32 prototypes, the k-means centres of the training embeddings, found without the labels, as one group (the recipe file and the prepared datasets' notes call them "32 components": the default
embedding mode, prototypes, was not stated); one or two short statements of at most 6 of those similarities must carry the whole image. The comparison models
read all 384 numbers. In SKIPP'D, DSADS and StockNet the embedding sits next to strong tabular inputs, and E5 found its
form mattered little there; those tasks say nothing about images as the only input.

E38 asks which form lets IBA reason about images, in two stages, exploratory, after the confirmation hold-outs are
scored:

1. **Attributes from the embedding** (DINOv2 as now), each over the recipe's grid: the recipe's 32 prototypes; 8
   prototypes; 32 prototypes found within the classes ("looks like a typical <class> case"); a probe's score per
   class ("the image indicates <class>"), out-of-fold on the training rows; the probe and the class prototypes as two
   groups; and 32 principal components in 4 groups of 8 (a capacity check only, unreadable). References: linear, lasso
   and LightGBM on the 384 numbers. Each form's development choice is then scored once on the source's test images.
2. **Named concepts, combined to tame their noise:** zero-shot concept scores from contrastive image-text models
   are noisy, so each concept's attribute is built to average the noise out and is paired with parts that carry what
   the concepts miss.
   - *One concept, many views:* each concept is a pair of descriptions, present against absent ("irregular pigment
     network" / "regular pigment network"), each written several ways; its score is the mean difference of the two
     similarities over the phrasings and over two encoders (a medical one, BiomedCLIP or MONET for skin, and SigLIP,
     whose sigmoid scores suit concepts that are present or absent independently of each other).
   - *Rank scaling* (the recipe's rank scaler) makes the score's scale and offset irrelevant; a concept whose ranking
     changes much between phrasings or encoders is dropped before any label is seen.
   - *Groups:* concepts by clinical area, the class prototypes of stage 1, and a residual probe score (a probe on the
     part of the embedding the concepts do not explain, as in hybrid post-hoc concept bottlenecks), each its own group.
   - *Compared:* concepts alone; concepts and prototypes; concepts and the residual; all three; the plain probe as the
     accuracy reference. Next to accuracy, the share of each prediction carried by the readable groups (E17's
     faithfulness measure), so an accurate model whose weight sits in the residual is reported as such.

Tasks: development only, never PneumoniaMNIST or HAM10000: BreastMNIST, and RetinaMNIST, BloodMNIST and OrganSMNIST,
which are in neither pool ([`e38_images.py`](../scripts/e38_images.py); DermaMNIST is cut from HAM10000's images, so it
is excluded). A form
that wins here needs its own fresh image tasks to be confirmed.

**Stage 1 result (17 December 2026, [report](results/E38_IMAGE_EMBEDDINGS.md)).** All 1,208 development studies and
36 test-image fits ran without error. On the test images the probe with class prototypes was the best readable IBA
form on all four tasks; against the recipe's 32 prototypes it lowered log loss by 5–70 % (BloodMNIST accuracy 72 % →
93 %). It beat lasso on all four tasks, was ahead of every reference on RetinaMNIST and OrganSMNIST, and trailed
LightGBM on BreastMNIST (8 %) and the linear model on BloodMNIST (10 %). About 40–50 % of its literals are class
prototypes. Prototypes found without labels were the problem; fewer of them made it worse. The probe's literals are
claims, not reasons, so the model is readable only in part. Nothing changes in recipe-v1: a form adopted from here
needs fresh image tasks. Stage 2 stays open and needs a higher-resolution development image task.

**Stage 2 result (17 December 2026, [report](results/E38_STAGE2_CONCEPTS.md)).** BreastMNIST and BloodMNIST at 224
pixels; 13 named concepts per task scored by BiomedCLIP and SigLIP (10 and 12 kept by the agreement rule), with class
prototypes and a probe on what the concepts leave of the embedding. Resolution mattered most (every model far better
than at 28 pixels). On BloodMNIST concepts, class prototypes and the residual probe together were the best IBA model
(test log loss 0.071 against 0.076 for probe + class prototypes), with mostly named morphology in its statements; on
BreastMNIST (546 training images) the concept forms were worse (0.360 against 0.311). The best IBA form beat lasso and
LightGBM on both tasks and trailed the linear model on the embedding by 13-20 %. Nothing changes in recipe-v1.

**Stage 3 result (19 December 2026, [report](results/E38_STAGE3_READABILITY.md)).** How readable stage 2's models are.
In the best BloodMNIST model (concepts + class prototypes + residual probe) the named concepts carry 58 % of the
evidence for the predicted class and removing them raises test log loss from 0.072 to 0.497 (removing the probe:
0.341); on BreastMNIST they carry 63 %. Probe + class prototypes, the most accurate BreastMNIST form, is 82-91 % probe.
One literal per statement makes the BloodMNIST concept models about a third smaller at almost no cost (183 -> 125
literals, 0.072 -> 0.074); about 11 literals per class is the floor, since every class gets a statement per group.
The class prototypes, shown as their nearest training images, are coherent kinds of cells and lesions. The form to
carry forward for images: concepts + class prototypes + residual probe with one literal per statement, to be frozen
and tested on fresh image tasks. Nothing changes in recipe-v1.

**Stage 4 result (19 December 2026, [plan](results/E38_FRESH_PLAN.md), [report](results/E38_STAGE4_FRESH.md)).** The
form carried forward (concepts + class prototypes + residual probe, one literal per statement) on three image tasks
not used before, claims frozen first. Both primary claims hold on two of three tasks: its test log loss is within
1.25 x the linear model on the embedding (chest X-ray 0.76 x, the best model of all; breast ultrasound 1.02 x; brain
MRI 1.29 x) and named concepts carry at least half of its evidence (0.72, 0.63; brain MRI 0.42, where four of eight
clinical concepts failed the stability rule). It is 20-35 % smaller than stage 2's form at the same loss; it does not
beat lasso and LightGBM on two tasks (S1 fails). The image form stands where the concepts describe what decides the
class; it depends on concept lists that the encoders can score.

## Where each idea ended up

The state of every idea tried, as of the frozen recipe of 16 December 2026 (recipe-v1). "Recipe" = fixed for every expansion
study; "grid" = one of the 16 settings a dataset chooses from on its own development splits; "option" = in the
library, off by default, not used in the expansion.

| idea | tried in | state |
|---|---|---|
| Start formula from training correlations | E1 | recipe |
| One formula per class, "x about v" and the log link for multiclass | E6, E16 | recipe |
| Log link bounded and a temperature fitted on inner folds | E24, E36b | recipe for multiclass (floor 1e-6, temperature on); log link for multilabel; neither for binary and anomaly |
| "About" attributes, temperature or the log link for binary and anomaly tasks | E20, E36b | off; did not help |
| Groups by hierarchical clustering where the data bring none | E4, E9 | recipe |
| Transformations chosen per group on inner folds | E10 | recipe (time-based ones only for series) |
| Product as the generalized product | E3, E28 | recipe |
| Growth with the folds stopping rule and pairs across groups | E27, E31 | recipe (the rule); grid (on or off) |
| Link-consistent search, no repeated statements, stable ties | E34 | recipe |
| Categorical attributes "x is c", grouped splits, image embeddings | E35 | recipe |
| Rank or min-max scaling | E3, E8, E9 | grid |
| Literal limit: √ of the group size or 3 | E3, E9 | grid |
| Threshold attributes "x above t" added | E29, E30 | grid (added or off) |
| C of the logistic regression on top | E23 | grid, classification (0.1, 1, 10) |
| Formula search: bee colony, particle swarm, differential evolution | E2, E10, E14, E20 | option (`iba.search`) |
| Start formulas from a language model | E7, E10 | option (`iba.init: llm`) |
| Two statements per group | E20 | option (`iba.statements: 2`) |
| LightGBM or XGBoost on top of the statements | E0, E9, E23 | option (`estimator.name`) |
| Other groupings: expert only, k-means, spectral, VARCLUS, one variable per group | E4, E9 | option (`groups`) |
| Minimum as the generalized product | E3 | option (`iba.tnorm: minimum`) |
| Consensus formulas | E25 | option (`iba.consensus`) |
| One formula set shared by all labels | E26 | option (`iba.shared_labels`) |
| Statements read off a lasso path | E27 | option (`iba.selection: sparse`); worse on most tasks |
| Growth with the fixed 0.5 % gain rule | E27 | superseded by E31's rule (`iba.add_rule: gain` remains) |
| Empirical or Gumbel copula as the generalized product | E28 | option (`iba.tnorm: copula`, `gumbel`); no gain |
| Thresholds instead of "x high"; a heavier-tailed "about" | E29 | option (`iba.thresholds: replace`, `iba.about_shape: cauchy`) |
| Statement pairs "A AND B", "A AND NOT B" | E32 | option (`iba.statement_pairs`); cost occupancy 39 points |
| Fold-safe cut points | E33 | option (`iba.fold_safe`); did not help |
| Embedding modes: prototypes, probe, PCA, raw dimensions | E5 | prototypes by default; the others options |
| Cointegration next to correlation | below | checked, not added |
| PySR as a further baseline; a stability term in the search; formulas shared across classes | – | not started |

## Should cointegration join correlation? (checked, not added)

Cointegration is a property of pairs of non-stationary series that share a long-run equilibrium; it matters when the
levels of such series are forecast, through the spread between them (prices of related stocks, for example).
[`scripts/stationarity.py`](../scripts/stationarity.py) checked the development part of every time-series dataset with
an augmented Dickey–Fuller test (5 %) and, for pairs of non-stationary inputs within a group, the Engle–Granger test
([stationarity.csv](results/stationarity.csv)):

- **Every target is stationary.** The tasks predict changes, events or classes, and even the levels behind them (oil
  temperature, air temperature, appliance energy) reject a unit root (ADF t between −3.7 and −19.2).
- **22 of 158 inputs look non-stationary**, and most of them are artefacts of the test rather than trends: daily and
  yearly cycles (the sun's azimuth, the hour), weather forecasts that change in steps once per forecast run (SKIPP'D)
  and slow drifts within one short experiment (SKAB).
- **Two pairs are cointegrated within a group**, and each pair measures one thing twice (humidity and humidity ratio
  in the office; five-day volatility and the absolute return on StockNet).

The starting formula looks for literals associated with a stationary target, for which a rank correlation is the right
measure, so cointegration has nothing to add there. It would matter for price-level data; its natural place is then a
transformation, the spread of a cointegrating regression fitted on the training rows, which becomes an attribute like
any other (*"the spread is high"*). That is left for future work.
