# E46: which Kepler signals look like planets

Run 29 December 2026 in a Linux cloud container (not the Mac), under the [plan](E46_KEPLER_PLAN.md) written before any
score. Data: NASA Exoplanet Archive, Kepler Objects of Interest, Q1-Q17 DR25 (DOI 10.26133/NEA5): 8,054 signals on
6,923 stars, half candidates and half false positives. Recipe-v1 unchanged. Settings chosen on the development stars,
frozen, then scored once on 1,206 signals from 1,038 stars that no model had seen.

**The one claim holds.** IBA has a lower log loss than lasso: 0.393 against 0.444, difference -0.051, 95 % interval
[-0.077, -0.026] (resampling stars).

| Model | Log loss | IBA minus model [95 % interval] | ROC AUC | Accuracy |
|---|---|---|---|---|
| LightGBM | **0.314** | +0.079 [+0.057, +0.101] | 0.939 | 87.0 % |
| EBM | 0.363 | +0.030 [+0.010, +0.050] | 0.923 | 85.2 % |
| **IBA** | **0.393** | | 0.907 | 84.4 % |
| Linear (logistic) | 0.436 | -0.044 [-0.068, -0.019] | 0.886 | 82.3 % |
| Lasso | 0.444 | -0.051 [-0.077, -0.026] | 0.881 | 82.2 % |

- **IBA sits between the linear models and the two stronger ones.** Its log loss is 25 % above LightGBM's and 8 % above
  EBM's, both clear of zero; in accuracy it gives up 2.6 and 0.7 points.
- **Of the 395 held-out signals later confirmed as planets**, IBA calls 94.7 % candidates (LightGBM 95.9 %, EBM 95.4 %,
  linear 95.2 %, lasso 94.9 %).

## The rule

13 statements, 24 literals, 16 of the 26 inputs. The strongest, by standardised weight:

| Weight | Statement | Candidates where it holds | In words |
|---|---|---|---|
| -1.23 | depth above 5,250 ppm AND planet radius high AND above 13.9 Earth radii | 4 % of 1,210 | a deep signal from something larger than Jupiter: probably a star |
| +0.74 | detection strength high AND depth NOT above 5,250 AND radius NOT above 13.9 |  | clear, shallow, planet-sized |
| -0.69 | more than 452 transits | 23 % of 1,710 | a very short orbit |
| +0.67 | orbit over star radius above 4.91 | 63 % of 5,085 | not skimming its star |
| +0.43 | radius NOT above 13.9 AND star temperature NOT high |  | planet-sized, around a cooler star |
| +0.41 | star gravity above 3.9 AND star mass above 1.42 AND star temperature NOT high |  | fires rarely; do not read much into it |
| -0.38 | depth high AND signal-to-noise NOT above 124 AND radius NOT above 13.9 |  | weakens the second statement for deep but noisy signals |
| -0.36 | transit longer than 12 hours | 21 % of 511 | too long for most planets in this table |
| +0.29 | not the first signal found on its star | 78 % of 1,111 | stars with several signals are mostly planetary systems |

The third column counts the development signals that pass the statement's cut points; it is left empty where a graded
"high" does most of the work. Half of all signals are candidates. The words on the right are a reading, not something
the data prove. Statements overlap, so a single weight must not be read alone.

Eleven inputs appear in the formulas of all 4 development folds, among them planet radius, depth, detection strength,
number of transits, orbit over star radius, transit duration and star temperature.

## What the label is, and what was left out

- **The label is NASA's automatic rule (the Robovetter), not the truth.** The task is to imitate that rule from the
  general measurements. All columns set with the label were left out, and so were the measurements its tests read
  directly (transit shape, single event, odd-even depths, position shifts); the [plan](E46_KEPLER_PLAN.md) lists them.
- **Those test columns carry a lot.** On the development stars, adding them back moves the log loss of IBA from 0.385
  to 0.270 (LightGBM 0.319 to 0.213, EBM 0.354 to 0.246, linear 0.441 to 0.328, lasso 0.445 to 0.323). The order of
  IBA, EBM and LightGBM stays the same.
- **A hidden leak was found and removed before the hold-out was opened:** star metallicity. Its value partly shows which
  stars astronomers had already followed up as promising (details in the plan's amendment). Without it the log loss on
  the development stars is 0.003 (LightGBM) to 0.015 (lasso) higher, 0.005 for IBA. Published work that
  keeps this column may be flattered by it.

## Limits

- One release and one random split by star; IBA uses its fixed recipe, no part of it was adapted to these data.
- Other star measurements (temperature, gravity, radius, mass) partly come from the same follow-up, so a small leak
  through them cannot be ruled out.
- The solver behind lasso stopped before full convergence in some fits. A separately fitted, converged logistic
  regression on the development stars gave 0.447 on the plain inputs and 0.468 on rank-scaled inputs (IBA 0.385), so
  neither that nor the rank scaling explains IBA's gain.
