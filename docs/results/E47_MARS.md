# E47: the image recipe on Mars from orbit

Exploratory, run 29 December 2026 on the Mac under the [plan](E47_PLAN.md) written before any score. Data: HiRISE
landmarks v3.2 ([Zenodo 4002935](https://zenodo.org/records/4002935), CC BY 4.0), the 10,815 original landmarks in eight
classes without the augmented copies. The published split keeps source images apart: 9,022 landmarks from 202 images for
development, 1,793 from 30 others for the test. [E40](E40_IMAGE_RECIPE.md)'s recipe, unchanged.

**IBA keeps up with DINOv2-large and not with DINOv2-small**, by the plan's rule (at most 10 % of log loss and 2 points of
balanced accuracy behind the best reference).

| Model | Log loss, small | large | Balanced accuracy, small | large |
|---|---|---|---|---|
| **IBA** | 0.200 | 0.188 | 75.4 % | **80.5 %** |
| Linear | **0.186** | **0.184** | 77.5 % | 77.9 % |
| Lasso | 0.217 | 0.294 | **77.7 %** | 74.5 % |
| LightGBM | 0.253 | 0.285 | 64.0 % | 56.5 % |

- **With large it is a tie with the linear model, not a win.** One of the 7 impact-ejecta images is worth 1.8 points of
  balanced accuracy. The log-loss difference is +0.004, 95 % interval [-0.019, +0.022] over source images (a check added
  after the scores).
- **Large against small** is not clear for IBA: -0.012 [-0.038, +0.018].
- **Always answering "other"** gives 82.7 % accuracy and 12.5 % balanced accuracy; IBA with large has 94.2 % accuracy.
- **Craters are hard for every model** (recall 0.47 to 0.60); IBA and linear find nearly all bright dunes and
  swiss cheese ([`recall.csv`](E47/recall.csv)).
- **How readable:** 43 literals with large, and as in E40 the image score carries 73 % of the evidence. Two of the
  three statements for slope streaks: the image score for slope streak is high; it looks like typical slope streak 2.

## Limits

- Rare classes come from few source images (one holds 54 % of the development bright dunes), and 7 to 16 test images say
  little about a class alone.
- Lasso chose the smallest C of its grid, so it may be undertuned; linear had smaller values to choose from.

Rerun: [`e47_mars.py`](../../scripts/e47_mars.py), specs [`E47_mars.yaml`](../../experiments/E47_mars.yaml) and
[`E47_mars_holdout.yaml`](../../experiments/E47_mars_holdout.yaml). Scores: [`scores.csv`](E47/scores.csv).
