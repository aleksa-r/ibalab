# E40: one generic way to use an image embedding with IBA (plan, written before any real score)

29 December 2026. Exploratory. The code was tried on made-up images only.
Frozen before the first score. For the repository only the experiment number, file paths and notes on how the run was
agreed were edited.

## The recipe

One frozen encoder, no training on the task. The embedding always enters IBA as the same two groups of attributes, made
on the training rows only:

| Group | Classification | Regression |
|---|---|---|
| Image score | logistic (two classes) or multinomial logistic regression: "the image indicates <class>" | ridge regression: "the image indicates a high value" |
| Similarity to typical images | 32 prototypes found within the classes: "looks like a typical <class>" | 32 prototypes found without the target: "looks like typical image 3" |

- **Without tabular data** these two groups are the whole input.
- **With tabular data** every tabular group stays as it is and the two image groups are added next to them.
- The image score's regularisation is tuned inside the training rows (C in 0.001 to 10, ridge penalty 0.1 to 1e6) on
  three inner folds that keep blocks such as days whole; the same folds give the training rows their out-of-fold scores
  (new option `embeddings.probe: tuned`; the old fixed probe stays the default, so earlier results do not change).
- No named signs, no text, no language model.

## Question

1. Without tabular data: does the recipe keep up with models
   that read the whole embedding on images that are not medical?
2. Does DINOv2-large help over DINOv2-small?
3. With tabular data: does adding the two image groups to the tabular groups lower IBA's error?

## Data

| Set | Field | Development | Test | Split |
|---|---|---|---|---|
| EuroSAT RGB (10 classes) | satellite | 4,000 | 2,000 | no official one: stratified random, seed 0 |
| CIFAR-10 (10 classes) | everyday objects | 4,000 of the 50,000 training images | 2,000 of the 10,000 test images | official; stratified subsample, seed 0 |
| DTD (47 classes) | textures | 3,760 (train1 + val1) | 1,880 (test1) | official split 1 |
| SKIPP'D (regression, with tabular data) | solar power, sky images | development splits only | none | days kept whole |

DTD's train1 is one of the sets used to select DINOv2's training images (LVD-142M, Table 15), and DTD is one of
DINOv2's evaluation sets, so it is reported separately and does not count towards question 1. EuroSAT and CIFAR-10
are not in that table. EuroSAT patches can be neighbours on the ground, so a random split may flatter every model alike.
SKIPP'D's stored image embedding comes from a sky CNN, not DINOv2, so it tests the recipe with tabular data but says
nothing about DINOv2. Its final test rows are not touched.

## Embeddings

Frozen class token of DINOv2-small (ed25f3a, 384 numbers) and DINOv2-large (47b73ee, 1,024 numbers), with the model's
own preprocessing (short side to 256, centre 224), as in E38 stage 1. Check first: the code must reproduce E38's stored
RetinaMNIST embedding.

## Models

- IBA with the recipe: the 32 class prototypes give 3 per class with 10 classes and 1 with 47; the frozen recipe's 16
  grid settings x C in {0.1, 1, 10} of the regression on top.
- Linear, lasso, LightGBM on the raw embedding with E38's grids; linear also gets C = 0.001 and 0.01, the image score's
  range, so that both are tuned over the same values.
- If one LightGBM study on DTD takes more than 10 minutes, DTD keeps only its four settings with 200 trees.
- Each picks its setting on the 4 development splits by log loss (fewer literals on a tie), then is fitted once on all
  development images and scored once on the test images. Nothing is changed after the first test score.
- SKIPP'D: IBA with the tabular groups alone, with today's form (4 prototypes) added, and with the recipe's two image
  groups added, the same 16 settings each; linear, lasso and LightGBM with and without the raw embedding. All chosen and
  compared on the same 4 development splits, so every number there is somewhat optimistic.

## Reported

Log loss, accuracy, literals, and the share of the evidence carried by the probe (E38 stage 3's measure: absolute
contributions to the predicted class's log-odds, mean over the test images).

## Reading, fixed now

- IBA **keeps up** on a set if its test accuracy is at most 1 point below the best reference and its test log loss at
  most 10 % above the best reference's. With DINOv2-small and -large judged separately.
- It **generalizes** (question 1) if it keeps up on both EuroSAT and CIFAR-10 with at least one of the two embeddings;
  if on one set only, the answer is mixed.
- Large **helps** on a set if the 95 % paired bootstrap interval of IBA's test log loss, large less small, is below 0.
- The image **adds** something on SKIPP'D if the two image groups lower IBA's development error (RMSE, best setting
  each) against the tabular groups alone on average and on at least 3 of the 4 splits.
- If the probe carries more than half of the evidence, the model is described as mostly a linear probe with readable
  additions, not as a readable image model.

## Limits on the run

At most 4 cores (4 jobs x 1 thread).
