# Results summary

Nine tasks on seven public datasets (energy, weather, industry, buildings, agriculture, and two multimodal
sets) were used to decide the design in **development** (E0–E7). The development stage uses rolling-origin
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

## Round 2: tuning the set-up per task (E9, E10, E12)

All design choices tuned jointly on the development splits:

- **E9:** 1,128 combinations of scaling × grouping × literal limit × model × transformations or embedding mode
  (see `E9_tuning_summary.md`).
- **E10:** the best few per task with formula search (three seeds), automatic per-group transformations and
  language-model starts.
- **E12:** the chosen set-ups run once on the hold-out.

| task | metric | default IBA | tuned readable | tuned overall | raw, linear | raw, LightGBM |
|---|---|---|---|---|---|---|
| crop | log loss ↓ | 0.229 | 0.155 | 0.152 | 0.313 | **0.146** |
| dsads | log loss ↓ | 0.493 | 0.471 | 0.471 | **0.319** | 0.488 |
| ett_change | RMSE ↓ | 1.471 | **1.466** | 1.526 | 1.622 | 2.456 |
| ett_rise | log loss ↓ | **0.359** | 0.376 | 0.365 | 0.396 | 0.545 |
| jena_change | RMSE ↓ | 2.635 | 2.392 | 1.753 | 2.340 | **1.739** |
| jena_frost | log loss ↓ | 0.204 | 0.201 | 0.201 | **0.197** | 0.207 |
| occupancy | log loss ↓ | 0.134 | **0.054** | 0.054 | 0.070 | 0.096 |
| skab | PR-AUC ↑ | 0.361 | 0.364 | 0.398 | 0.367 | **0.420** |
| skippd | RMSE ↓ | 3.919 | **3.629** | 3.629 | 3.657 | 3.663 |

"Readable" means a linear model on grouped formulas; "overall" may use LightGBM or one variable per group. The
tuned readable set-up beat the default by more than 1% on 6 of 9 tasks and lost on ETT rise.

- **Where tuning helped most.** Occupancy (−60% log loss) and crop (−32%).
- **Best model of all.** The tuned readable set-up now beats every model on occupancy, SKIPP'D and ETT change.
- **What carried over from development.** Choices with large effects carried over to the hold-out: min-max
  predicates, per-class formulas and the model on top. Small differences between set-ups did not.
- **Literal limits.** A limit that grows with group size (`iba.max_literals: sqrt`) won on the tasks with large
  groups (DSADS, SKIPP'D). Overall the limit mattered little, because under the product t-norm a long conjunction
  averages about 2⁻ᵏ and carries less signal.
- **Automatic per-group transformations.** `transforms.select: auto` matched the best fixed recipe on ETT change
  and DSADS, and lost on Jena change and occupancy.
- **Search on tuned set-ups.** The search added little once the set-up was tuned. Its spread across seeds on one
  machine was small (standard deviation ≤ 0.021); the variation comes from floating-point differences between
  machines.

## Finance with text: StockNet (E11)

The task is to forecast 88 US stocks for 2014–2015 from prices plus the last five days' tweets. The tweets enter
as counts, FinBERT sentiment shares, and FinBERT or BGE-small embeddings used as prototype predicates. Results on
the paper's test period (October–December 2015):

- **Direction.** It stays near chance for every model: log loss 0.690–0.694 and accuracy 0.50–0.54. The best MCC
  is 0.086, from a linear model on all variables, close to the StockNet paper's 0.08. LightGBM overfits.
- **Text.** It lowers the loss by 0.2–0.3% at most. BGE prototypes gave −0.2% (Diebold–Mariano p = 0.03). The
  general BGE embedder did as well as the finance-specific FinBERT.
- **Size of the move.** It is predictable from volatility, not text: skill 2–4% over the recent-volatility
  forecast. IBA with search reaches 0.035, level with the raw-variable models.
