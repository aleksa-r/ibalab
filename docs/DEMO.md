# Demo: your own dataset in the app, step by step

This walk-through builds an interpretable model on a CSV of your own in the Streamlit app. It then reads the
formulas, compares them with black-box benchmarks and saves the set-up so the command line can run it again.

The example file is `examples/beijing_dingling_2015_2016.csv`: hourly air quality and weather at the Dingling
station in Beijing, 2015–2016 (17,544 rows, from the UCI *Beijing Multi-Site Air Quality* data). The question:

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

The app opens in the browser at http://localhost:8501. The sidebar has five numbered sections, used top to
bottom. After each change the model refits, which takes a few seconds to a minute.

### What your CSV should look like

* One row per observation (an hour, a patient, a machine reading…), one column per variable.
* A **target** column: a number (regression), 0/1 (binary or anomaly) or a label (multiclass). A numeric
  target can also be turned into 0/1 with a quantile threshold (step 1).
* Optional: a **time** column (rows are sorted by it and never trained on the future) and a **group column**
  (a station, person or machine, whose rows are never split between training and testing).
* Prefix column names by theme, as in `air_PM10` and `weather_TEMP`. The app then proposes the groups for you.
  Decimal commas (`3,14`) are converted.

## 1 · Data and task

![Data and task](demo/1_data_and_task.png)

1. **Dataset** → *Your own CSV*, then drop the file into **CSV file**.
2. **Target column** → `air_PM25`.
3. **Task** → `binary`.
4. **Time column** → `time`. Evaluation becomes walk-forward: each test period comes after its training period.
5. **Forecast how many rows ahead** → `6`. With hourly rows this means 6 hours ahead. The current value of the
   target becomes a feature group of its own, `target_now`, because "it is high now" is the honest baseline any
   forecast has to beat. For a regression target you can also tick *Predict the change from now*.
6. **Turn the target into 0/1** → `0.80`: hours in the top 20 % of PM2.5 (threshold set on training rows) count as 1.

## 2 · Variables and groups

![Variables and groups](demo/1b_variables_and_groups.png)

The table above the results lists every numeric column.

* **use**: untick a variable to leave it out.
* **group**: variables that describe the same thing get the same group name. **Each group becomes one formula**,
  so groups are what you read in the end. They are guessed from the name prefix (`air`, `weather`); type any
  other name to regroup.
* **meaning**: an optional plain-language description, shown next to the variable in the app.

In the sidebar, **2 · Groups of variables** decides where groups come from:

| expert groups (your table) | automatic clustering |
|---|---|
| ![](demo/2_groups_expert.png) | ![](demo/2b_groups_auto.png) |

* *expert groups of the dataset*: the table above. Use **Use these groups** to drop whole groups.
* *automatic: cluster the variables*: for wide data without obvious themes. Variables are clustered on training
  correlations only. You can estimate the number of groups or set it, and cap the largest group.
* *one group with everything* / *every variable its own group*: the two extremes, useful as a check.

This demo keeps the expert groups.

## 3 · Transformations

![Transformations](demo/3_transformations.png)

* Choose transformations by hand (difference, z-score, lag, rolling std…). All are causal: the value at time
  *t* only uses data up to *t*. **Window** and **Lag** set their length in rows.
* Or tick **Choose per group automatically**. Each group then tries raw, +difference, +z-score, +lag,
  +rolling std and +difference+z-score on the training rows and keeps the recipe whose formula scores best on
  inner folds. A simpler recipe is kept unless a richer one is clearly (>0.5 %) better. Here the weather group
  picked z-scores over 24 h (`weather_DEWP__z24`): dew point *unusually high for the time of day*.

## 4 · Formulas

![Formulas](demo/4_formulas.png)

A formula is a conjunction of statements such as `air_CO high AND weather_WSPM NOT high`. Each statement is a
number between 0 and 1 for every row, so the formula is a soft truth value as well.

* **Initial state**: where the search starts. Options are training correlations (default), random, empty, or a
  stored language-model prior.
* **Search** → *artificial bee colony*, with **Search budget** set to the number of candidate formulas scored on
  inner folds. *no search* keeps the initial formula, which is fast.
* **Literals per formula** → *√ of group size*. The cap can be a fixed number or grow with the group:
  √n, or 1 + log₂n. Fewer literals give shorter formulas.
* **Predicate scaling**: *minmax* (better in the experiments) or *rank* (robust to outliers) defines what "high"
  means.
* **Conjunction**: product (default) or minimum.
* For **multiclass** targets you also get *One formula per class*, *"x about v" predicates* (e.g.
  `humidity about 82`, useful when a class lives in the middle of a range) and a **log link**. Together these
  gave the best crop-recommendation results.

## 5 · Model and evaluation

![Model and evaluation](demo/5_model_evaluation.png)

* **Model on top of the formulas**: *linear* keeps one readable coefficient per formula. *LightGBM* and
  *XGBoost* may combine formulas non-linearly, but the inputs stay the readable formulas.
* **Evaluate on**: *development* uses rolling (time) or cross-validated splits; adjust anything you like here.
  Switch to *confirmation* only once you have settled the set-up: it scores the held-out final part once.

## 6 · Read the results

### Formulas

![Formulas tab](demo/6_formulas_tab.png)

The header shows the scores; here log loss 0.258 and ROC-AUC 0.919 on the development splits. The table holds
one formula per group with its coefficient. Read it as: the 6-hours-ahead risk of high PM2.5 rises when PM2.5
is high now (+1.98) and when dew point is unusually high for the hour while it is dry and calm (+0.60). It falls
slightly when ozone is high (−0.21). *Stability* shows whether the same formulas come back in every split.

**Edit the formulas yourself**: add or remove variables under *is high* / *is NOT high* and press
**Evaluate my formulas**. Your formula is then scored on the same splits. Clear it to go back to the search.

### Performance and benchmarks

![Performance tab](demo/7_performance_tab.png)

**Run the benchmarks (same splits)** fits models that see every raw variable on the same splits: raw linear,
raw LightGBM, and one principal component per group. On this file the formulas (log loss 0.258) match raw
linear on all eleven variables (0.258). One principal component per group is slightly better (0.251) but gives
no readable statements. Raw LightGBM (0.223) shows how much non-linear accuracy remains; that gap is the price
of readability here. *LightGBM on top of the formulas* (step 5) is the middle ground to try.

### Explain a prediction

![Explain tab](demo/8_explain_tab.png)

Pick a test row. The app shows how true each formula was for it and how much each pushed the prediction.

### Search

![Search tab](demo/9_search_tab.png)

How the bee-colony search improved the inner-fold score, and which formulas it visited.

The **Data** tab lists groups, variables and meanings. **Results** shows the project's experiment reports.

## 7 · Save the set-up and run it without the app

![Download](demo/10_download_setup.png)

**Download this set-up (YAML)** at the bottom of the sidebar saves every choice you made. Edit `path:` to where
your CSV lives and run:

```bash
ibalab run beijing_dingling_2015_2016.yaml                       # development splits
ibalab run beijing_dingling_2015_2016.yaml --stage confirmation  # the held-out part, once
```

`examples/beijing_dingling_pm25_6h.yaml` is this demo's file (without the search, so it runs in seconds). The
same file works from Python:

```python
from ibalab import StudyConfig, run_study

cfg = StudyConfig.from_yaml("examples/beijing_dingling_pm25_6h.yaml")
res = run_study(cfg)
```

## Tips

* Start with *no search* and a fixed literal cap to see quickly whether the groups make sense, then switch the
  search on.
* If a group's formula stays empty or unstable across splits, the group is probably too broad. Split it in the
  table.
* Judge set-ups on *development*, then run *confirmation* once. Repeated looks at the held-out part make it a
  development set.
