# E41–E42 plan: data sets where the target is not a plain number or class

Written 29 December 2026, before any model was fitted on these data for this purpose. Frozen when committed; the
settings come from development folds only.

**Change, 29 December 2026:** E43 (PetFinder) and E44 (fibre ropes) are dropped. No data were downloaded and nothing was
fitted, so this does not depend on any result. E41 and E42 are unchanged.

**Question.** The recipe's rule is "the model on top of the IBA statements is the regression that matches the target".
Does the matching regression do better than ridge on the same statements, and how far is it from LightGBM?

**The same for both.** One fixed IBA setting (G04 of recipe-v1: rank scaling, at most √n literals per statement,
cut points, growth), not a grid. The statements are the same under ridge and under the matching regression. Every model
predicts the expected value of the target, so one metric compares them all: **RMSE**. No text, no named signs.

| | Data | Target | Model on top | Rows that stay together | Second metric |
|---|---|---|---|---|---|
| **E41** | NASA C-MAPSS jet engines | flights left until failure, up to 125 | Cox | engine | concordance |
| **E42** | Seoul bikes | bikes rented per hour | Poisson | time order | Poisson deviance |

Compared with: ridge on the same statements; ridge, lasso and the matching regression on the plain inputs; LightGBM.

## E41 Jet engines (first)

- FD001: 100 training engines that run until they fail, 100 test engines that stop earlier. FD003: the same numbers,
  with a second kind of fault. Both fly under one operating condition. FD002 and FD004 (six conditions) are left out:
  their sensors would first have to be corrected for the condition.
- An engine with 125 or more flights left counts as "still running after 125", and Cox reads that as a censored time.
  A cap near 125 is common in published work. Here it also applies to the test engines (26 of the 200 are at the
  cap), so the RMSE is not to be compared with published numbers without checking how they treat the cap.
- Settings are chosen on FD001's training engines (4 folds, whole engines). Every model may also use the mean and spread
  of each sensor over the last 24 flights. Then one score on NASA's test engines, at each engine's last recorded
  flight. FD003 is refitted with the settings of FD001.
- **Primary claim:** Cox on the statements has a lower RMSE than ridge on the same statements over the 200 test
  engines, with the 95 % interval (resampling engines) below zero.
- **Reported without a claim:** the gap to every other model, literals, and each engine set on its own.
- These engines are simulated, so the result says nothing about real engines.

## E42 Seoul bikes

- Exploratory. E37 has already scored this hold-out, so only the development folds are used and no claim is made.
- LightGBM also runs with its own Poisson objective, so that it gets the same help.
- Added 29 December 2026, before the first score. **Main comparison:** Poisson with C = 1 (the middle value, fixed here)
  against ridge on the same statements: difference in RMSE over the four development windows, 95 % interval from
  resampling whole weeks. The Poisson deviance is reported next to it.
- Every other model has several settings. For each window it uses the setting with the lowest RMSE on the other three
  windows, so that a model with more settings gains nothing from having them.
- The rental service was closed for some hours, which count as zero bikes, and the prepared data do not say which. The
  scores are therefore also given without the hours that have zero bikes.
- The data cover one year, and every window lies after its training rows, so each window brings weather the model has
  hardly seen.

## Order and state

| | Data in hand | Code | Runs |
|---|---|---|---|
| E41 | public download from NASA (12 MB), no account; loader checked on the real file | ready | first, after the image test |
| E42 | on the Mac since E37 | ready | right after E41 |

## Sources

- C-MAPSS: [NASA](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data), marked public, "License not
  specified". Cite Saxena, Goebel, Simon and Eklund, PHM 2008.
- Seoul bikes: UCI data set 560, prepared for E37 (`expansion/prepared.csv`).
