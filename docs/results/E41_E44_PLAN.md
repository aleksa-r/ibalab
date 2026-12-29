# E41–E44 plan: four data sets where the target is not a plain number or class

Written 29 December 2026, before any model was fitted on these data for this purpose. Frozen when committed; the
settings come from development folds only.

**Question.** The recipe's rule is "the model on top of the IBA statements is the regression that matches the target".
Does the matching regression do better than ridge on the same statements, and how far is it from LightGBM?

**The same for all four.** One fixed IBA setting (G04 of recipe-v1: rank scaling, at most √n literals per statement,
cut points, growth), not a grid. The statements are the same under ridge and under the matching regression. Every model
predicts the expected value of the target, so one metric compares them all: **RMSE**. No text, no named signs.

| | Data | Target | Model on top | Rows that stay together | Second metric |
|---|---|---|---|---|---|
| **E41** | NASA C-MAPSS jet engines | flights left until failure, up to 125 | Cox | engine | concordance |
| **E42** | Seoul bikes | bikes rented per hour | Poisson | time order | Poisson deviance |
| **E43** | PetFinder | adoption speed, 5 ordered groups | proportional odds | rescuer | quadratic weighted kappa |
| **E44** | Fibre ropes | bending cycles left until failure, up to 500 | Cox | rope | concordance |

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

## E43 PetFinder

- One photo per pet as the generic recipe has it (score and typical images, frozen DINOv2), and the tabular data as
  their own groups. No description text.
- 15 % of the rescuers are kept aside and scored once. A rescuer's pets are alike, so they never fall on both sides.
- **Primary claim:** the photo lowers the RMSE of IBA with the proportional-odds model, 95 % interval (resampling
  rescuers) below zero. **Second:** proportional odds against ridge on the same statements, judged in the same way.
- Before it starts: the data description is read, and the target's groups and the number of pets are checked against it.

## E44 Fibre ropes

- 11 ropes at 7 loads, about 34,700 photos in bursts of ten. A burst is one row (its ten embeddings averaged); load and
  cycles so far are the tabular data. Leave one rope out, 11 times; settings fixed in advance, nothing tuned.
- The unit is the rope, so there are 11 results, not 34,700. **Claim, only if** the model with photos beats the same
  model without photos on at least 10 of the 11 ropes (two-sided sign test p = 0.012). Otherwise it is a case study.
- Every rope ran until it broke, so the only censoring is the 500-cycle horizon. The shortest rope lasted 695 cycles.

## Order and state

| | Data in hand | Code | Runs |
|---|---|---|---|
| E41 | public download from NASA (12 MB), no account; loader checked on the real file | ready | first, after the image test |
| E42 | on the Mac since E37 | ready | right after E41 |
| E43 | needs a Kaggle account and the competition's rules accepted | model ready, loader not written | when the data are in |
| E44 | on Kaggle; licence and size to be read there | model ready, loader not written | when the data are in |

## Sources

- C-MAPSS: [NASA](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data), marked public, "License not
  specified". Cite Saxena, Goebel, Simon and Eklund, PHM 2008.
- Seoul bikes: UCI data set 560, prepared for E37 (`expansion/prepared.csv`).
- PetFinder: [Kaggle competition](https://www.kaggle.com/c/petfinder-adoption-prediction).
- Ropes: [arXiv 2605.04262](https://arxiv.org/abs/2605.04262),
  [Kaggle](https://www.kaggle.com/datasets/anu6942/imagery-dataset-for-rul-estimation-of-fibre-ropes),
  DOI 10.34740/kaggle/dsv/16105762.
