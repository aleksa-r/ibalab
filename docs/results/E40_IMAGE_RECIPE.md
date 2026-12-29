# E40: one image recipe for any field, with or without tabular data

Exploratory, run 29 December 2026 on the Mac under the [plan](E40_PLAN.md) written before any score. The image always
enters IBA as the same two groups of attributes made from a frozen DINOv2 embedding: a score per class (or a predicted
value) from the regression that fits the target, and the similarity to 32 typical images. Tabular variables, if there
are any, keep their own groups beside them. The image score's regularisation is tuned inside the training rows on folds
that keep days or other blocks whole (`embeddings.probe: tuned`, new, off by default).

**Without tabular data the recipe does not keep up with a linear model on the same embedding.** By the plan's rule (at
most 1 point of accuracy and 10 % of log loss behind the best reference) it misses on EuroSAT and on CIFAR-10, with both
encoders. **With tabular data the images help:** on SKIPP'D they lower IBA's error by 2.9 %.

## Image sets alone

Test images, scored once ([`scores.csv`](E40/scores.csv)). Log loss, with accuracy in brackets:

| Set | Encoder | IBA | Linear | Lasso | LightGBM |
|---|---|---|---|---|---|
| EuroSAT (satellite, 10 classes) | small | 0.157 (94.2 %) | **0.130 (95.6 %)** | 0.159 (94.9 %) | 0.178 (93.9 %) |
| | large | 0.162 (94.2 %) | **0.121 (96.0 %)** | 0.154 (96.0 %) | 0.171 (94.4 %) |
| CIFAR-10 (everyday objects, 10) | small | 0.140 (95.1 %) | **0.118 (96.1 %)** | 0.149 (95.5 %) | 0.159 (95.3 %) |
| | large | 0.059 (98.5 %) | **0.035** (98.9 %) | 0.038 (98.9 %) | 0.037 (**99.1 %**) |
| DTD (textures, 47) | small | 0.703 (78.1 %) | **0.681 (80.7 %)** | 0.869 (79.8 %) | 0.838 (77.7 %) |
| | large | 0.595 (82.3 %) | **0.570 (84.1 %)** | 0.662 (83.9 %) | 0.787 (78.9 %) |

- **The gap** to the best reference is 0.6 to 1.8 points of accuracy and 18 to 70 % of log loss on EuroSAT and CIFAR-10;
  on DTD 1.8 to 2.6 points and 3 to 4 %.
- **DINOv2-large against small**, IBA's log loss, 95 % paired bootstrap interval: CIFAR-10 -0.081 [-0.108, -0.053] and
  DTD -0.109 [-0.154, -0.064] are clearly lower; EuroSAT +0.005 [-0.023, +0.036] is not.
- **How readable:** the image score carries 66 to 79 % of the evidence, the typical images the rest. The score is a
  linear model of the embedding, readable as a claim ("the image indicates a forest") but not as a reason, so on images
  alone the model is mostly a linear probe with readable additions. Models have 52 to 55 literals with 10 classes and
  about 200 with 47.

## Images beside tabular data

SKIPP'D, PV power 15 minutes ahead, development splits only ([`solar.csv`](E40/solar.csv)); each row is the best of the
same 16 settings, chosen and compared on the same 4 splits, so all numbers are somewhat optimistic:

| IBA's input | RMSE (kW) | Literals |
|---|---|---|
| Tabular groups | 2.930 | 13 |
| + sky images, 4 prototypes (the form used since E5) | 2.849 | 15 |
| + sky images, this recipe | **2.846** | 17 |

The gain holds on 3 of 4 splits, which meets the plan's rule. The recipe is no better than the 4 prototypes here; what it
adds is one form for every task. The best reference on these splits is LightGBM with the image, 3.094.

## What follows

DINOv2-large becomes the default encoder of this recipe (never clearly worse than small), small stays an option.
recipe-v1 and all earlier results are unchanged. [E47](E47_MARS.md) repeats the image-only test on Mars from orbit.

## Limits

- EuroSAT has no official split; the random one may put neighbouring patches on both sides, for every model alike.
- DTD is among the sets used to select DINOv2's training images, so it was reported apart from the main question.
- SKIPP'D's stored embedding comes from a network trained on sky images, not from DINOv2.
- EuroSAT and CIFAR-10 are subsampled to 4,000 development and 2,000 test images. LightGBM on DTD ran with 200 trees
  only: a study with 600 took 846 s, over the plan's 10 minutes.

Rerun: [`e40_images.py`](../../scripts/e40_images.py), specs [`E40_images.yaml`](../../experiments/E40_images.yaml),
[`E40_solar.yaml`](../../experiments/E40_solar.yaml) and [`E40_holdout.yaml`](../../experiments/E40_holdout.yaml).
