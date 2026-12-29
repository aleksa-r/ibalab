# E47: the generic image recipe on Mars from orbit (plan, written before any score)

29 December 2026, written before E40's test images were scored. Exploratory.
Frozen before the first score. For the repository only the experiment number, file paths and notes on how the run was
agreed were edited.

**Question.** Does E40's generic recipe, unchanged, keep up with models that read the whole embedding on a scientific
image set with rare classes and very uneven class sizes?

**Data.** Mars orbital image (HiRISE) labelled data v3.2, Zenodo 4002935, CC BY 4.0, MD5 as published. Eight classes:
other, crater, dark dune, slope streak, bright dune, impact ejecta, swiss cheese, spider.
- Only the 10,815 original landmarks; the augmented copies and the repeated (upsampled) rows are left out.
- The published split: train + val = 9,022 landmarks from 202 source images for development, test = 1,793 landmarks
  from 30 source images. Checked: no source image and no landmark crosses the split.
- Development splits and inner folds keep a source image whole. The source images are put in the order, among 20,000
  random ones (seed 0), whose four quarters share the classes most evenly; only development labels are used for this.
- One source image holds 54 % of the bright dunes and 47 % of the spiders, so rare classes stay uneven across folds.

**Models.** As E40: DINOv2-small and -large, IBA with the image score and 32 class prototypes (4 per class), 16 settings
x C in {0.1, 1, 10}; linear (C 0.001 to 10), lasso and LightGBM on the raw embedding. Each picks its setting on the 4
development splits by log loss, then is scored once on the test images.

**Reported.** Log loss, accuracy, balanced accuracy, recall per class with the number of test images, literals, share of
the evidence from the image score. Always answering "other" gives 82.7 % accuracy and 12.5 % balanced accuracy on the
test images, so accuracy alone says little.

**Reading, fixed now.** IBA keeps up if its test log loss is at most 10 % above the best reference's and its balanced
accuracy at most 2 points below the best reference's, for each embedding. Large helps if the 95 % bootstrap interval of
IBA's test log loss, large less small, drawn over source images, is below 0. Impact ejecta has 7 test images and bright
dune 16, so their recall is shown but nothing is claimed about them alone.
