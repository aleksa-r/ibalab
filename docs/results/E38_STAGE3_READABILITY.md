# E38 stage 3: how much of the image models is readable, and what reading them costs

Exploratory, development tasks only, 19 December 2026. Plan: [HISTORY, E38](../HISTORY.md#e38-image-embeddings);
stage 2: [E38_STAGE2_CONCEPTS](E38_STAGE2_CONCEPTS.md). Script: [`e38_stage3.py`](../../scripts/e38_stage3.py) (at
cd87142; library code as in stage 2, 47a93b3); one-literal spec: [`E38_concepts_onelit.yaml`](../../experiments/E38_concepts_onelit.yaml);
run on the Mac (`--jobs 2`). Tables and pictures: [`E38_stage3/`](E38_stage3/).

Three questions about stage 2's models on BreastMNIST and BloodMNIST at 224 pixels:

1. **Faithfulness:** does a model's accuracy come from the readable statements (named concepts, class prototypes)
   or from the probe scores, which only claim a class?
2. **Size:** how small can the concept models be made, and at what cost?
3. **Prototype pictures:** what does "looks like a typical <class> case" look like?

## How it was measured

- **Share of the evidence:** each IBA model has a linear model on its statements. For every test image, each
  statement's contribution to the predicted class's log-odds against the other classes is |weight x standardised
  value| (the weight centred over the classes); a kind's share is its part of the sum, averaged over the test images.
  Kinds: *concepts* (named concepts by clinical area), *prototypes* (class prototypes, "looks like a typical <class>
  case"; in `proto32` prototypes found without labels), *probe* (a probe's score per class, on the embedding or on
  what the concepts miss).
- **Ablation:** the test log loss when every statement of one kind is set to its training mean, the rest as fitted.
- Losses here are before the temperature calibration, so they differ from stage 2's by up to 0.001.
- **Size cap:** each form's development choice among the settings whose model has at most CAP literals per class
  (per formula for BreastMNIST), from stage 2's 724 development studies and 24 new ones with one literal per
  statement (`iba.max_literals: 1`, the concept forms' stage-2 settings, C in {0.1, 1, 10}); scored once on the test
  images. CAP = 8 and 16, set before the runs.

## 1. Faithfulness (stage 2's choices, test images)

| Task | Model | Log loss | Literals | Share: concepts | prototypes | probe | Loss without concepts | without prototypes | without probe |
|---|---|---|---|---|---|---|---|---|---|
| BreastMNIST | probe + class prototypes | 0.311 | 4 | — | 0.18 | 0.82 | — | 0.317 | 0.588 |
| BreastMNIST | concepts + class prototypes + residual probe | 0.360 | 18 | 0.63 | 0.17 | 0.21 | 0.437 | 0.358 | 0.431 |
| BreastMNIST | concepts + residual probe | 0.377 | 14 | 0.83 | — | 0.17 | 0.467 | — | 0.519 |
| BreastMNIST | concepts + class prototypes | 0.433 | 19 | 0.83 | 0.17 | — | 0.524 | 0.464 | — |
| BloodMNIST | probe + class prototypes | 0.077 | 51 | — | 0.09 | 0.91 | — | 0.083 | 1.874 |
| BloodMNIST | concepts + class prototypes + residual probe | 0.072 | 183 | 0.58 | 0.15 | 0.27 | 0.497 | 0.090 | 0.341 |
| BloodMNIST | concepts + residual probe | 0.080 | 156 | 0.67 | — | 0.33 | 0.899 | — | 0.457 |
| BloodMNIST | concepts + class prototypes | 0.141 | 141 | 0.42 | 0.58 | — | 1.200 | 1.491 | — |

([`faithfulness.csv`](E38_stage3/faithfulness.csv); concepts alone, the probe alone and `proto32` are 100 % one kind.)

- **The concept models are readable where it counts.** In the best BloodMNIST model the named concepts carry 58 % of
  the evidence for the predicted class, and without them the loss rises from 0.072 to 0.497; without the residual
  probe it rises to 0.341. The accuracy is not hidden in the probe. On BreastMNIST the concepts carry 63 %, and
  removing either the concepts or the probe costs about the same (0.437, 0.431).
- **Probe + class prototypes is accurate but mostly opaque.** The probe carries 82-91 % of the evidence, and the
  class prototypes add almost nothing once it is there (without them: 0.311 -> 0.317, 0.077 -> 0.083). Stage 1's best
  form is, in effect, the probe.
- Class prototypes matter when there is no probe (BloodMNIST concepts + class prototypes: 58 % of the evidence;
  without them 1.491).

## 2. Size

Development choice under a cap, scored once on the test images ([`cap16_holdout_development.csv`](E38_stage3/cap16_holdout_development.csv),
[`faithfulness_cap16.csv`](E38_stage3/faithfulness_cap16.csv), [`faithfulness_cap8.csv`](E38_stage3/faithfulness_cap8.csv)):

| Task | Model | Stage 2: literals, test loss | Cap 16 per class: literals, test loss | Cap 8 per class |
|---|---|---|---|---|
| BloodMNIST | concepts + class prototypes + residual probe | 183, 0.072 | 125, 0.074 | none fits |
| BloodMNIST | concepts + residual probe | 156, 0.080 | 108, 0.081 | none fits |
| BloodMNIST | concepts + class prototypes | 141, 0.141 | 98, 0.151 | none fits |
| BloodMNIST | concepts alone | 131, 0.603 | 88, 0.606 | none fits |
| BreastMNIST | concepts + class prototypes + residual probe | 18, 0.360 | 18, 0.360 (same choice) | none fits |
| BreastMNIST | concepts + residual probe | 14, 0.377 | 14, 0.377 (same choice) | 7, 0.358 |

- **One literal per statement cuts the BloodMNIST concept models by about a third at almost no cost** (183 -> 125
  literals, test loss 0.072 -> 0.074; development loss 0.085 for both). The faithfulness shares stay as they were
  (concepts 57 %, prototypes 13 %, probe 30 %).
- **About 11 literals per class is the floor** with the current library: every class gets a statement for every
  group, so eight classes x five concept groups plus the embedding groups make 88-125 literals even with one literal
  each. A smaller BloodMNIST model needs a way to drop statements per class (not in the library).
- On BreastMNIST the cap of 8 picked a smaller concepts + residual model (7 literals) that was better on the test
  images (0.358 against 0.377); with 156 test images and 546 training images this difference is within noise.

## 3. What the class prototypes look like

The six training images closest to each class prototype that the concept + class prototype models use:

![BreastMNIST prototypes](E38_stage3/breastmnist_prototypes.jpg)

![BloodMNIST prototypes](E38_stage3/bloodmnist_prototypes.jpg)

- **BreastMNIST:** the benign prototype is a dark, oval, well-defined mass; the two malignant prototypes are irregular
  masses with a dark shadow below them. Both match the BI-RADS descriptions the concepts were written from.
- **BloodMNIST:** each prototype is a coherent kind of cell (basophils with dense dark granules, eosinophils with two
  lobes and orange granules, erythroblasts with a round dense nucleus), so a literal such as "like eosinophil 2 high"
  can be shown to a reader as a row of pictures.
- Several BreastMNIST neighbours are the same lesion cut slightly differently (the source keeps several images of a
  lesion). A check on the DINOv2 embeddings: no two training images are near-identical (cosine >= 0.999), and 10 of
  156 test images have a training image at cosine >= 0.99 (7 of them with the same label); on BloodMNIST 8 of 3,421.
  A small overlap, but it should be stated when BreastMNIST's test numbers are quoted.

## Reading and limits

- For images, the form to carry forward is **concepts + class prototypes + residual probe, with one literal per
  statement**: the most accurate IBA model on BloodMNIST, mostly carried by named concepts, about a third smaller than
  stage 2's, with every prototype shown as pictures. On BreastMNIST (small sample, ultrasound concepts that describe
  the classes less well) probe + class prototypes stays more accurate, but it is the probe.
- Faithfulness and size were measured on the same two development tasks used to choose the forms; nothing here is a
  confirmation. A recipe-v2 image form would be frozen from this and tested on fresh image tasks with their own concept
  lists, written before any label is seen.
- Not done: BreastMNIST at 128 pixels (a point between stage 1's 28 and stage 2's 224 pixels).
