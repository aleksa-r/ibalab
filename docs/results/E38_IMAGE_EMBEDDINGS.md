# E38 stage 1: how IBA should read an image embedding

Exploratory, on development tasks only, 17 December 2026. Plan: [HISTORY, E38](../HISTORY.md#e38-image-embeddings).
Specs: [`E38_image_embeddings.yaml`](../../experiments/E38_image_embeddings.yaml) (1,208 studies) and
[`E38_holdout.yaml`](../../experiments/E38_holdout.yaml) (36), made by [`make_e38.py`](../../scripts/make_e38.py);
library at 7122ee4, run on the Mac (Science VM, `--jobs 2`). Tables: [`E38/`](E38/).

## Question

E37 found IBA far behind on image-only tasks. The recipe turns a DINOv2-small embedding (384 numbers) into its
similarity to 32 prototypes, k-means centres found without the labels, as one group, while the comparison models read
all 384 numbers. E38 asks which form of the same embedding lets IBA reason about an image.

## Design

- **Tasks:** BreastMNIST (development pool) and three MedMNIST sets in neither pool: RetinaMNIST (5 grades),
  BloodMNIST (8 cell types), OrganSMNIST (11 organs), embedded with the pinned DINOv2-small
  ([`e38_images.py`](../../scripts/e38_images.py); MD5s match MedMNIST's).
- **IBA forms**, each choosing over the recipe's 16 settings × C ∈ {0.1, 1, 10}:

  | Form | Attributes |
  |---|---|
  | proto32 (the recipe) | similarity to 32 prototypes, one group |
  | proto8 | 8 prototypes, one group |
  | classproto | 32 prototypes found within the classes ("looks like a typical neutrophil"), one group |
  | pca32x8 | 32 principal components in 4 groups of 8 (a capacity check only, unreadable) |
  | probe | a linear probe's score per class, out-of-fold on the training rows |
  | probe_cp | the probe and the class prototypes, two groups |

- **References** on the 384 raw numbers with E19's grids: linear, lasso, LightGBM.
- Each form and reference picks its setting on the 4 development splits (log loss, fewer literals on a tie), then
  that choice is fitted once on all development rows and scored once on the source's test images.

## Results on the test images

Log loss (lower is better; [`holdout_scores.csv`](E38/holdout_scores.csv)):

| Model | BreastMNIST | RetinaMNIST | BloodMNIST | OrganSMNIST |
|---|---|---|---|---|
| IBA proto32 (recipe) | 0.489 | 1.264 | 0.795 | 1.086 |
| IBA proto8 | 0.508 | 1.292 | 0.823 | 1.238 |
| IBA classproto | 0.496 | 1.260 | 0.702 | 0.938 |
| IBA pca32x8 | 0.461 | **1.158** | 0.402 | 0.856 |
| IBA probe | 0.418 | 1.204 | 0.246 | 0.685 |
| **IBA probe_cp** | 0.414 | 1.195 | 0.242 | **0.666** |
| Linear | 0.407 | 1.398 | **0.219** | 0.724 |
| Lasso | 0.454 | 1.203 | 0.276 | 0.862 |
| LightGBM | **0.384** | 1.213 | 0.280 | 0.734 |

Accuracy:

| Model | BreastMNIST | RetinaMNIST | BloodMNIST | OrganSMNIST |
|---|---|---|---|---|
| IBA proto32 (recipe) | 0.801 | 0.518 | 0.717 | 0.589 |
| IBA probe_cp | 0.801 | 0.520 | 0.928 | 0.743 |
| Linear | 0.840 | 0.512 | 0.933 | 0.742 |
| Lasso | 0.840 | 0.515 | 0.918 | 0.728 |
| LightGBM | 0.814 | 0.520 | 0.914 | 0.740 |

1. **The recipe's form was the bottleneck.** Against proto32, probe_cp lowers test log loss by 15 % (BreastMNIST),
   5 % (RetinaMNIST), 70 % (BloodMNIST) and 39 % (OrganSMNIST); BloodMNIST accuracy rises from 72 % to 93 %.
2. **probe_cp is the best readable IBA form on all four tasks**, and the best IBA form overall on three; on
   RetinaMNIST the unreadable pca32x8 is better.
3. **Against the references**, probe_cp beats lasso on all four tasks (by 1–23 %), is best of all on OrganSMNIST and
   ahead of every reference on RetinaMNIST, and trails the best reference on BreastMNIST (LightGBM, by 8 %) and
   BloodMNIST (linear, by 10 %).
4. **Prototypes found without labels do not work**: 8 instead of 32 is worse everywhere; prototypes within the
   classes help on the multiclass tasks but alone stay far behind the probe.
5. The development ranking mostly held on the test images ([`development_best.csv`](E38/development_best.csv)):
   probe_cp was the best IBA form on all four tasks there, and only on RetinaMNIST did pca32x8 overtake it on the
   test images.

## What the probe_cp models say

Literals in the chosen models (first development split's fit, as stored):

| Task | Literals | from the probe | from the class prototypes |
|---|---|---|---|
| BreastMNIST | 2 | 1 | 1 |
| RetinaMNIST | 35 | 17 | 18 |
| BloodMNIST | 53 | 30 | 23 |
| OrganSMNIST | 59 | 35 | 24 |

In BloodMNIST, for example, the basophil class has four weighted statements: the probe's basophil score is high; the
image looks like typical basophil 3; the immature-granulocyte score is high and the basophil score is not; the basophil
score is not high. About 40–50 % of the
literals come from the class prototypes, so the models do use the readable "looks like" evidence, which can be shown
as each prototype's nearest training images. This counts literals; it is not E17's attribution share, which was not
computed here.

## Limits

- **The probe is a linear model of the embedding.** A "probe score high" literal is readable as a claim ("the image
  indicates a basophil") but not as a reason: the reason sits inside the probe. probe_cp is therefore a readable
  combination of one opaque piece and readable prototypes, not a fully interpretable image model.
- Exploratory: four tasks, one embedding model, no correction for choosing among six forms. RetinaMNIST, BloodMNIST
  and OrganSMNIST were not drawn by `expansion/rules.yaml`; a form adopted from here needs fresh image tasks to be
  confirmed, and the recipe-v1 results (E37) are unchanged.
- 28 × 28 images, upscaled to 224 for DINOv2; results on full-resolution images may differ.

## Next

Stage 2 (named concepts from BiomedCLIP and SigLIP, combined with the class prototypes and a probe on what the
concepts miss) is worth running, since stage 1 shows the form matters far more than the model's capacity. It needs
at least one higher-resolution development image task, where concepts such as texture or borders survive.
