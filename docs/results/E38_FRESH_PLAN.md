# E38 stage 4 plan: the image form on three tasks not used before

Frozen 19 December 2026, before any image of these tasks was scored or any model fitted on them (commit of this
file). Development: stages 1-3 ([stage 2](E38_STAGE2_CONCEPTS.md), [stage 3](E38_STAGE3_READABILITY.md)).

## What is tested

**R, the image form carried forward from stage 3:** named concepts grouped by area (scored by BiomedCLIP and SigLIP,
kept by the stability rule) + class prototypes of the DINOv2-small embedding + a probe on what the concepts do not
explain, one literal per statement (`iba.recipe.*` in `make_e38.py fresh`: stage 2's 16 grid settings with
`iba.max_literals: 1`, 8 distinct, x C in {0.1, 1, 10}). Chosen per task on the non-test images by development log
loss (ties: fewer literals), then scored once on the test images (`make_e38.py holdout`).

Comparisons, chosen the same way: stage 2's concepts + class prototypes + residual probe (`concepts_cp_res`, up to
sqrt or 3 literals), probe + class prototypes (`probe_cp`), concepts alone; the linear model, lasso and LightGBM on
the embedding (`*_emb`), on concepts + embedding (`*_cemb`) and on concepts alone (`*_concepts`).

## Tasks (data: `scripts/e38_fresh.py`; concept lists written before any image or label was looked at)

| Task | Images | Classes | Hold-out |
|---|---|---|---|
| PneumoniaMNIST, paediatric chest X-ray | 5,856 | normal, pneumonia | the source's test split (624) |
| Brain tumour MRI (Cheng et al.), contrast-enhanced T1 | 3,064 | meningioma, glioma, pituitary tumour | 20 % by index, seed 0 (613) |
| Breast cancer ultrasound (BUS-BRA) | 1,875 | benign, malignant | 20 % by index, seed 0 (375) |

PathMNIST and OCTMNIST, the first choices, are on Zenodo only, which the Science machine cannot reach. The brain and
breast-cancer files give no patients, so a patient's images can fall on both sides of the hold-out; this helps
models that memorise images (the embedding models) more than concept models, so it works against R. The breast
concept list is BreastMNIST's (stage 2), unchanged.

## Claims (written before any number of these tasks exists)

Test log loss on each task's hold-out images; "share of the evidence" as in stage 3 (`e38_stage3.py faithful`).

Primary.
- **P1 (accuracy):** on at least two of the three tasks, R's test log loss is at most 1.25 x that of the linear model
  on the embedding (stage 2: 1.18 on BloodMNIST, 1.32 on BreastMNIST).
- **P2 (readability):** on at least two of the three tasks, named concepts carry at least half of R's evidence for
  the predicted class (stage 3: 0.57, 0.63).

Secondary.
- S1: on at least two tasks, R's test log loss is below both lasso's and LightGBM's on the embedding.
- S2: on at least two tasks, R has fewer literals than stage 2's `concepts_cp_res` choice and a test log loss at most
  5 % higher.
- S3: on every task at least half of the written concepts pass the stability rule.

Reported without a criterion: every comparison's log loss and accuracy, R's shares and ablations, the literals, the
concepts kept and dropped.
