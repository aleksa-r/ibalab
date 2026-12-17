# E38 stage 2: named concepts from two image-text models

Exploratory, development tasks only, 17 December 2026. Plan: [HISTORY, E38](../HISTORY.md#e38-image-embeddings);
stage 1: [E38_IMAGE_EMBEDDINGS](E38_IMAGE_EMBEDDINGS.md). Specs: [`E38_concepts.yaml`](../../experiments/E38_concepts.yaml)
(724 studies), [`E38_concepts_holdout.yaml`](../../experiments/E38_concepts_holdout.yaml) (28); data:
[`e38_concepts.py`](../../scripts/e38_concepts.py); code 47a93b3, run on the Mac (`--jobs 2`). Tables:
[`E38_concepts/`](E38_concepts/).

## Design

- **Tasks:** BreastMNIST and BloodMNIST at 224 x 224 (MedMNIST+). BloodMNIST's file has MedMNIST's MD5; the
  BreastMNIST mirror file does not, but every image matches its official 28-pixel image (r >= 0.997 after resizing)
  with the same label, in MedMNIST's order and split.
- **Concepts:** 13 per task, each a present/absent pair of descriptions (BI-RADS ultrasound terms; blood-cell
  morphology, no class names), three phrasings, scored by BiomedCLIP and SigLIP as cos(present) - cos(absent),
  standardised and averaged. Rule fixed before any label: keep a concept if its six scores agree (mean pairwise
  Spearman >= 0.3 on the non-test images). Kept: 10 of 13 (BreastMNIST; dropped "taller than wide", "spiculated",
  "echogenic rim"), 12 of 13 (BloodMNIST; dropped "two lobes"). Concepts are inputs grouped by clinical area.
- **Residual:** the DINOv2 embedding less its ridge fit on the kept concepts (no labels); the concepts explain 21 %
  (BreastMNIST) and 22 % (BloodMNIST) of its variance.
- **IBA forms**, each over the recipe's 16 settings x C: concepts alone; concepts + class prototypes; concepts + a
  probe on the residual; all three; and stage 1's forms (32 prototypes, probe, probe + class prototypes) on the
  224-pixel embedding. **References:** linear, lasso and LightGBM on the embedding; linear and lasso on the concepts
  alone and on concepts + embedding.

## Results on the test images

Log loss (lower is better; [`stage2_holdout_scores.csv`](E38_concepts/stage2_holdout_scores.csv)):

| Model | BreastMNIST | BloodMNIST |
|---|---|---|
| IBA, recipe (32 prototypes) | 0.481 | 0.467 |
| IBA, concepts alone | 0.479 | 0.603 |
| IBA, concepts + class prototypes | 0.433 | 0.142 |
| IBA, concepts + residual probe | 0.377 | 0.079 |
| IBA, concepts + class prototypes + residual probe | 0.360 | **0.071** |
| IBA, probe | 0.315 | 0.078 |
| IBA, probe + class prototypes (stage 1's form) | **0.311** | 0.076 |
| Linear, concepts alone | 0.483 | 0.655 |
| Lasso, concepts alone | 0.488 | 0.655 |
| Linear, embedding | 0.272 | 0.063 |
| Linear, concepts + embedding | **0.265** | **0.059** |
| Lasso, embedding | 0.386 | 0.082 |
| Lasso, concepts + embedding | 0.379 | 0.080 |
| LightGBM, embedding | 0.347 | 0.085 |

1. **Resolution matters more than anything else.** At 224 pixels every model is far better than at 28 (stage 1):
   probe + class prototypes on BloodMNIST 0.076 against 0.242, on BreastMNIST 0.311 against 0.414.
2. **Concepts help where the cells are textbook, not on ultrasound.** On BloodMNIST all three groups together are the
   best IBA model (0.071, 7 % below probe + class prototypes, accuracy 97.7 %), and most of its statements are named
   morphology ("orange-red granules high AND dark purple granules high AND fine pink granules NOT high"). On
   BreastMNIST, with 546 training images, the concept forms are worse than stage 1's form (0.360 against 0.311).
3. **Concepts alone carry part of the signal.** IBA on the concepts alone is level with a linear model or lasso on
   them (BreastMNIST 0.479 against 0.483; BloodMNIST 0.603 against 0.655, IBA better), and level with the recipe on
   BreastMNIST; on BloodMNIST they reach 78 % accuracy, far behind the embedding.
4. **Against the references:** the best IBA form beats lasso and LightGBM on both tasks and trails the linear model
   on the whole embedding by 13-20 %. Concepts improve the linear model a little (0.272 -> 0.265, 0.063 -> 0.059).
5. **Size:** the BloodMNIST concept models are large (183 literals over 8 classes, against 51 for probe + class
   prototypes); the BreastMNIST forms are 4 to 23 literals.

## Reading and limits

The best readable image model now depends on the data: named concepts plus class prototypes plus a residual probe
where the concepts describe the classes well (BloodMNIST), probe + class prototypes where they do not or the sample
is small (BreastMNIST). The residual probe keeps the opaque part explicit and small. Exploratory: two tasks, both
used in stage 1, no correction for the forms compared, concept lists written by us before any label was seen but
not validated by clinicians. Recipe-v1 and E37 are unchanged; a recipe-v2 image form would need fresh image tasks.
