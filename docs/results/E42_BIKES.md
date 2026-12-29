# E42: bikes rented per hour in Seoul

Exploratory, development windows only ([plan](E41_E44_PLAN.md)). 8,760 hours from December 2017 to November 2018; the
last 15 % stay out, because E37 has already scored them. Four windows follow each other from 4 March to 7 October 2018
(5,213 hours), each predicted from the hours before it. Mean 887 bikes, standard deviation 689.

**The count model on top of the IBA statements is not clearly better than ridge:** RMSE 539 against 549 bikes,
difference −10 (95 % interval −23 to +4, resampling weeks).

| Model | RMSE | Without the 199 zero hours |
|---|---|---|
| LightGBM, Poisson objective | 421 | 372 |
| LightGBM | 441 | 396 |
| **IBA + Poisson** | **539** | 523 |
| IBA + ridge | 549 | 531 |
| Lasso, plain inputs | 615 | 604 |
| Ridge, plain inputs | 621 | 612 |
| Poisson, plain inputs | 713 | 712 |

| Difference in RMSE (below zero = first is better) | | 95 % interval |
|---|---|---|
| IBA + Poisson − IBA + ridge (**main comparison**) | −10 | −23 to +4 |
| IBA + ridge − ridge on plain inputs | −72 | −113 to −35 |
| IBA + Poisson − Poisson on plain inputs | −174 | −330 to −25 |
| IBA + Poisson − LightGBM with Poisson objective | +118 | +80 to +158 |

- **The IBA statements help both regressions:** the error is lower than with the same regression on the plain inputs.
- **LightGBM is clearly better**, by about a fifth.
- **Poisson on the plain inputs breaks down in summer.** In the window from 20 June to 13 August it predicts 1,729 bikes
  on average where 990 were rented. The same regression on the statements predicts 1,078: a statement's degree lies
  between 0 and 1, so it cannot run away with the temperature.
- The Poisson deviance points the same way: 342 for IBA + Poisson, 376 for IBA + ridge (no interval computed).
- IBA used 8 statements in that summer window, for example "Temperature high and not Snowfall high" with the
  temperature also high for its last 24 hours, and "Hour high and Hour above 6.5".

**Checked after the first scores.** C between 0.1 and 10 hardly penalises counts in the hundreds, so the count models
were refitted with penalties up to 100,000 times stronger (`experiments/E42_bikes_stronger_penalty.yaml`). IBA + Poisson
does not get better (best 539), and Poisson on the plain inputs stays above 660.

**Limits.** One city and one year, so every window has a season the model has not seen. The rental service was closed
for some hours, which count as zero bikes. The intervals treat the fitted models as given.

Files: [scores per window](E42/scores.csv), [differences](E42/differences.csv), [settings used](E42/settings_used.csv).
