# E38 stage 4: the image form on three tasks not used before

Run 19 December 2026 on the Mac (code 53f52b8, `--jobs 2`), under the plan frozen beforehand in
[E38_FRESH_PLAN](E38_FRESH_PLAN.md). Data: [`e38_fresh.py`](../../scripts/e38_fresh.py); specs: `make_e38.py fresh`
then `make_e38.py holdout`; readability: `e38_stage3.py faithful`. Tables: [`E38_fresh/`](E38_fresh/).

**Result: both primary claims hold (two of three tasks each); of the secondary claims S2 and S3 hold and S1 fails.**
The concept form is the most accurate model of all on chest X-rays, within 2 % of the linear model on breast
ultrasound, and 29 % behind it on brain MRI, where its named concepts also carry less than half of the evidence.

## Data

| Task | Images (test) | Concepts kept of written | Concepts' share of the embedding's variance |
|---|---|---|---|
| PneumoniaMNIST, paediatric chest X-ray | 5,856 (624, the source's test split) | 7 of 9 | 15.5 % |
| Brain tumour MRI (meningioma, glioma, pituitary) | 3,064 (613, 20 % by index) | 6 of 10 | 24.3 % |
| Breast cancer ultrasound, BUS-BRA (benign, malignant) | 1,875 (375, 20 % by index) | 12 of 13 | 17.1 % |

Dropped by the stability rule: on chest X-rays "obscured borders" and "hyperinflation"; on brain MRI "dural-based",
"homogeneous enhancement", "oedema" and "mass effect" (two of the four kept are the slice's view, sagittal or
coronal); on breast ultrasound "spiculated", as on BreastMNIST. Per-task metadata: [`E38_fresh/`](E38_fresh/).

## Test log loss (each model's development choice, scored once; [`holdout_scores.csv`](E38_fresh/holdout_scores.csv))

| Model | Chest X-ray | Brain MRI | Breast ultrasound |
|---|---|---|---|
| **R: concepts + class prototypes + residual probe, 1 literal per statement** | **0.214** (11 literals) | 0.249 (40) | 0.457 (10) |
| Stage 2's concepts + class prototypes + residual probe | 0.228 (17) | 0.245 (52) | 0.460 (13) |
| IBA probe + class prototypes | 0.363 (3) | 0.205 (25) | 0.471 (4) |
| IBA concepts alone | 0.283 (14) | 0.815 (28) | 0.572 (9) |
| Linear model on the embedding | 0.281 | **0.194** | 0.447 |
| Linear model on concepts + embedding | 0.256 | 0.190 | 0.442 |
| Lasso on the embedding | 0.359 | 0.258 | 0.434 |
| Lasso on concepts + embedding | 0.275 | 0.262 | **0.428** |
| LightGBM on the embedding | 0.304 | 0.249 | 0.468 |
| Linear model on concepts alone | 0.283 | 0.890 | 0.560 |

Accuracy: R 92.6 %, 89.1 %, 76.5 %; the linear model on the embedding 91.3 %, 92.5 %, 79.5 %.

## Readability of R ([`faithfulness_fresh.csv`](E38_fresh/faithfulness_fresh.csv))

| Task | Share: concepts | prototypes | probe | Loss without concepts | without prototypes | without probe |
|---|---|---|---|---|---|---|
| Chest X-ray | 0.72 | 0.06 | 0.22 | 1.186 | 0.210 | 0.313 |
| Brain MRI | 0.42 | 0.32 | 0.25 | 0.418 | 0.302 | 0.536 |
| Breast ultrasound | 0.63 | 0.09 | 0.28 | 0.515 | 0.470 | 0.554 |

(Losses here are before temperature calibration: R's are 0.214, 0.251 and 0.457.) Probe + class prototypes is
82-94 % probe on all three tasks, as on the development tasks.

## Claims

| Claim | Chest X-ray | Brain MRI | Breast ultrasound | Verdict |
|---|---|---|---|---|
| P1: R's loss at most 1.25 x the linear model on the embedding | 0.76 | 1.29 | 1.02 | **holds** (2 of 3) |
| P2: concepts carry at least half of R's evidence | 0.72 | 0.42 | 0.63 | **holds** (2 of 3) |
| S1: R below both lasso and LightGBM on the embedding | yes | no (LightGBM 0.2487 against 0.2490) | no (lasso 0.434) | **fails** (1 of 3) |
| S2: fewer literals than stage 2's form, loss at most 5 % higher | 11 < 17, -6 % | 40 < 52, +1.6 % | 10 < 13, -0.7 % | **holds** (3 of 3) |
| S3: at least half of the written concepts kept | 7/9 | 6/10 | 12/13 | **holds** (3 of 3) |

## Reading

- **Where the concepts describe what decides the class, the concept form is as good as the opaque models or better.**
  On chest X-rays R is the best model of all (0.214 against 0.281 for the linear model on the embedding), with named
  concepts such as consolidation and patchy opacities carrying 72 % of the evidence; without them the loss rises to
  1.19. PneumoniaMNIST's test set differs from its training images (37 % normal against 26 %), and the concept model
  held up better than the embedding models.
- **Where the written concepts fail the stability rule, the form falls back on prototypes and the probe.** On brain
  MRI four of the eight clinical concepts were dropped, two of the six kept describe the slice's view, and R trails
  the linear model by 29 %; the probe + class prototype form (0.205) is the better IBA model there.
- **One literal per statement keeps its stage-3 promise:** 20-35 % fewer literals than stage 2's form at the same
  loss on all three tasks.
- The breast concept list, written for BreastMNIST, transferred to a different breast ultrasound collection: 12 of 13
  concepts kept, concepts 63 % of the evidence, R within 2 % of the linear model.

## Limits

- Three tasks; each claim's "two of three" is a weak test, and none of the differences has an interval.
- On brain MRI and breast ultrasound a patient's images can be on both sides of the hold-out (the files give no
  patients), which favours the models that memorise images.
- PathMNIST and OCTMNIST, the planned tasks, could not be downloaded on the Science machine.
