# Demo: your own dataset in the app, step by step

**English** · [Srpski](DEMO.sr.md)

This walk-through builds an interpretable model on a CSV of your own in the Streamlit app, reads its logical
functions, compares them with other models and saves the set-up so that the command line can run it again.

The example file is [`examples/beijing_dingling_2015_2016.csv`](../examples/beijing_dingling_2015_2016.csv): hourly
air quality and weather at the Dingling station in Beijing, 2015–2016 (17,544 rows, from the UCI *Beijing Multi-Site
Air Quality* data). The question:

> Will PM2.5 be in its top 20 % **six hours from now**, and which readable statements about air and weather say so?

Every screenshot below comes from this file with the settings described.

---

## 0 · Install and start

```bash
git clone https://github.com/aleksa-r/ibalab && cd ibalab
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

The app opens in the browser at http://localhost:8501.

![Start](demo/0_start.png)

* **Language**: English or Serbian, at the top of the sidebar. Your choices are kept when you switch.
* The sidebar has **five numbered steps**, used top to bottom. Each has a one-line summary and an **ℹ️ Explain**
  button with the full explanation of its options; most options also have a **?** tooltip.
* The first tab, **📘 Guide**, explains the whole method: Interpolative Boolean Algebra in Radojević's notation, each
  step, and how to read the results.
* After each change the model refits, which takes a few seconds to a minute.

### What your CSV should look like

* One row per observation (an hour, a patient, a machine reading…), one column per variable.
* A **target** column: a number (regression), 0/1 (binary or anomaly) or a label (multiclass). A numeric target can
  also be turned into 0/1 with a quantile threshold (step 1).
* Optional: a **time** column (rows are sorted by it and never trained on the future) and a **group column** (a
  station, person or machine, whose rows are never split between training and testing).
* Prefix column names by theme, as in `air_PM10` and `weather_TEMP`; the app then proposes the groups for you.
  Decimal commas (`3,14`) are converted.

## 1 · Data and task

![Data and task](demo/1_data_and_task.png)

1. **Dataset** → *Your own CSV*, then drop the file into **CSV file**.
2. **Target column** → `air_PM25`.
3. **Task** → `binary`.
4. **Time column** → `time`. Evaluation becomes walk-forward: each test period comes after its training period.
5. **Forecast how many rows ahead** → `6`. With hourly rows this means six hours ahead. The current value of the
   target becomes a group of its own, `target_now`, because "it is high now" is the honest baseline any forecast has
   to beat. For a regression target you can also tick *Predict the change from now*.
6. **Turn the target into 0/1** → `0.80`: hours in the top 20 % of PM2.5 (threshold set on training rows only)
   count as 1.

## 2 · Variables and groups

![Variables and groups](demo/1b_variables_and_groups.png)

The table above the results lists every numeric column.

* **use**: untick a variable to leave it out.
* **group**: variables that describe the same thing get the same group name. **Each group becomes one logical
  function**, so groups are what you read in the end. They are guessed from the name prefix (`air`, `weather`); type
  any other name to regroup.
* **meaning**: an optional plain-language description, shown next to the variable in the app.

In the sidebar, **2 · Groups of variables** decides where groups come from:

| expert groups (your table) | clustering |
|---|---|
| ![](demo/2_groups_expert.png) | ![](demo/2b_groups_auto.png) |

* *expert groups of the dataset*: the table above. **Use these groups** drops whole groups.
* *clustering of the variables*: for wide data without obvious themes. Variables are clustered on the correlations of
  the training rows only (hierarchical, spectral, k-means or VARCLUS); you can estimate the number of groups or set it,
  and cap the largest group.
* *one group with everything* / *every variable its own group*: the two extremes, useful as a check.

This demo keeps the expert groups.

## 3 · Transformations

![Transformations](demo/3_transformations.png)

* Choose transformations by hand (difference, z-score, lag, rolling std…). All are causal: the value at time *t* only
  uses data up to *t*. **Window** and **Lag** set their length in rows.
* Or tick **Choose per group automatically**. Each group then tries raw, +difference, +z-score, +lag, +rolling std and
  +difference+z-score on the training rows and keeps the recipe whose formula scores best on inner folds; a richer
  recipe must be more than 0.5 % better.

## 4 · Attributes and formulas

![Attributes and formulas](demo/4_formulas.png)

Every variable becomes a **primary attribute** *"x is high"* with a degree of truth in [0, 1]. A group's formula is a
conjunction of a few literals (an attribute or its negation), such as `air_CO high AND weather_WSPM NOT high`; its
value for a row is the generalized Boolean polynomial (GBP) of that logical function, here `a·(1 − b)`.

* **"x is high" measured by**: *min-max* of the training values (the original IBA scaling, more often better in the
  experiments) or *rank* among them: the share of training values below x, so 0.9 means "higher than 90 % of the
  training rows". Both stay in [0.01, 0.99].
* **Generalized product ⊗**: the ordinary product (default) or the minimum.
* **Literals per formula** → *√ of group size*: a fixed number, or a cap that grows with the group (√n or 1 + log₂n).
* **Starting formula**: from training correlations (default), random, empty, or one a language model proposed
  (stored).
* **Formula search** → *artificial bee colony (ABC)*, *particle swarm (PSO)* or *differential evolution (DE)*; the
  **budget** is the number of distinct formula sets scored on inner folds, and **statements per group** = 2 allows a
  second statement in a group. *no search* keeps the starting formula and is fast.
* **"x about v" attributes** (e.g. `humidity about 82`, for a class that lives in the middle of a range): for
  multiclass targets together with *One formula set per class*, for binary ones around the event class's typical
  value. The **log link** comes with them; its **floor** bounds what one statement can add.
* **Consensus formula (more stable)**: the formula is chosen on five parts of the training rows and keeps the literals
  chosen on at least three; steadier, at five times the search time. For multilabel data, **One formula set for all
  labels** chooses the statements once and gives each label its own weights.
* **"x above t" attributes** (e.g. `Light above 341`): a soft step at the cut point that best separates the target on
  the training rows, *next to "x high"* or *instead of it*; it helps where a threshold matters (crop, occupancy).
  **Statements added to the formula** (0–6) adds statements that explain what the formula leaves unexplained, each
  kept only if it improves the inner-fold loss; **Also across groups** lets one pair literals of two groups, e.g.
  `LUFL__z24 high AND OT NOT high` (E27–E30).

The **ℹ️ Explain** button of each step opens the full explanation:

![Explanation of step 4](demo/4b_explain_popover.png)

## 5 · Model and evaluation

![Model and evaluation](demo/5_model_evaluation.png)

* **Model on top of the formulas**: *linear* is the logical aggregation of the statements, one readable weight per
  statement. *LightGBM* and *XGBoost* may combine statements non-linearly, but cannot be read as one weight each.
  Their settings appear under the choice: **C** of the logistic regression (smaller = more cautious probabilities),
  or trees, learning rate and leaves or depth.
* **Calibrate the probabilities (temperature)**, for classes: one temperature fitted inside the training rows softens
  or sharpens all probabilities without changing their order.
* **Evaluate on**: *development splits* (walk-forward or cross-validated) for choosing a set-up; switch to *held-out
  confirmation* only once you have settled it, because it scores the final part once.
* **Held-out share** and **inner folds** (used by the search) can be changed too.

## 6 · Read the results

### Guide

![Guide tab](demo/6_guide_tab.png)

The **Guide** tab explains IBA (primary attributes, atoms, structure, GBP, generalized product, logical aggregation)
and every step, so the app can be used without the README.

### Formulas

![Formulas tab](demo/6b_formulas_tab.png)

The header shows the scores on the development splits: log loss 0.258 and ROC-AUC 0.919. The table holds one statement per group in three
forms: as a sentence, as a logical function (`a ∧ ¬b`) and as its GBP (`a − a⊗b`, which under the product is
`a·(1−b)`), with the weight of the linear model; the last column says which attribute a, b, c is. Read it as: the six-hours-ahead risk of high PM2.5 rises when PM2.5 is high now (+1.98) and when the dew point is unusually high for the hour while it is neither raining nor windy (+0.60); it falls slightly when ozone is high (−0.21). *Stability* shows whether the same statements come
back in every split.

**Edit the formulas yourself**: choose the attributes that must be high (a) or must not be (¬a) in each group and
press **Evaluate my formulas**; your formulas are then scored on the same splits. *Back to automatic formulas* undoes
it.

### Performance and comparison

![Performance tab](demo/7_performance_tab.png)

**Run the comparison** fits models that see every variable of the selected groups instead of formulas, on the same
splits: by default a linear model, LightGBM and lasso (a decision tree, EBM and one principal component per group can
be added). On this file the three statements (log loss 0.258) match a linear model on all eleven variables (0.258) and come close to lasso (0.251); LightGBM on every variable (0.224) shows how much non-linear accuracy remains, which is the price of readability here. LightGBM on top of the statements (step 5) is the middle ground to try.

### Explain a prediction

![Explain tab](demo/8_explain_tab.png)

Pick a test row. For every group the app shows the logical function, the degree of truth of each literal, the
statement's value φ⊗ and its contribution to the prediction (weight × standardised value).

### Search

![Search tab](demo/9_search_tab.png)

How the search lowered the inner-fold loss, from the starting formula to the best one.

The **Data** tab lists groups, variables and meanings. **Results** shows the results of the experiments behind the
defaults (the README's §5, in the chosen language).

## 7 · Save the set-up and run it without the app

![Sidebar with the download button](demo/10_sidebar.png)

**Download this set-up (YAML)** at the bottom of the sidebar saves every choice. Edit `path:` to where your CSV lives
and run:

```bash
ibalab run beijing_dingling_2015_2016.yaml                       # development splits
ibalab run beijing_dingling_2015_2016.yaml --stage confirmation  # the held-out part, once
```

[`examples/beijing_dingling_pm25_6h.yaml`](../examples/beijing_dingling_pm25_6h.yaml) is this demo's file without the
search, so it runs in seconds. The same file works from Python:

```python
from ibalab import StudyConfig, run_study

cfg = StudyConfig.from_yaml("examples/beijing_dingling_pm25_6h.yaml")
res = run_study(cfg)
```

## Tips

* Start with *no search* and a fixed literal cap to see quickly whether the groups make sense, then switch the search
  on.
* If a group's formula stays empty or changes from split to split, the group is probably too broad: split it in the
  table.
* Judge set-ups on *development*, then run *confirmation* once. Repeated looks at the held-out part make it a
  development set.
