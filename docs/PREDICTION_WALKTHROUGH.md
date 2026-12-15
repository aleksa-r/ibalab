# One prediction, step by step: from raw inputs to the reported result

[Srpski](PREDICTION_WALKTHROUGH.sr.md)

Every number below comes from the fitted readable model of the **occupancy** task (is the office occupied?), the configuration confirmed in E12: expert groups, min-max attributes, at most three literals per statement, raw values and their changes, the start from training correlations without search, logistic regression on top (C = 10, chosen in development, E23). It was fitted on the 8,143 development rows and is applied to one row of the hold-out (Monday 2015-02-16 12:04; 12,417 hold-out rows in all). The script that writes this page is [`scripts/prediction_walkthrough.py`](../scripts/prediction_walkthrough.py).

## 1. Raw inputs

The variables that the final statements use, for this row (time features as sine and cosine of the hour, so cos = −1 is noon):

| variable | x |
|---|---|
| Temperature | 21.500 |
| Light | 454.000 |
| CO2 | 949.333 |
| hour_cos | −1.000 |
| weekday | 1.000 |

## 2. Primary attributes: *"x is high"*

Each variable becomes a degree of truth with the min-max scaling fitted on the development rows: a(x) = 0.01 + 0.98 · (x − min) / (max − min), clipped to [0.01, 0.99].

| variable | training min | training max | a(x) |
|---|---|---|---|
| Temperature | 19.000 | 23.180 | 0.596 |
| Light | 0.000 | 1,546.333 | 0.298 |
| CO2 | 412.750 | 2,028.500 | 0.335 |
| hour_cos | −1.000 | 1.000 | 0.010 |
| weekday | 0.000 | 1.000 | 0.990 |

## 3. One statement per group: its generalized Boolean polynomial

A statement is a conjunction of literals; under the product its value is the product of the literal values, with 1 − a for a negated literal (¬). This is the degree to which the whole statement holds.

| group | statement | GBP under the product | value φ⊗ |
|---|---|---|---|
| thermal | Temperature high | 0.596 | 0.596 |
| light | Light high | 0.298 | 0.298 |
| air | CO2 high | 0.335 | 0.335 |
| calendar | weekday high AND hour_cos NOT high | 0.990 · (1 − 0.010) | 0.980 |

## 4. The model on top: logical aggregation

The logistic regression sees each statement standardised on the development rows, z = (φ⊗ − mean) / sd, and adds the weighted values to its intercept: logit = w₀ + Σ wₖ zₖ. The contribution of a statement is wₖ zₖ.

| group | φ⊗ | training mean | training sd | z | weight w | contribution w·z |
|---|---|---|---|---|---|---|
| thermal | 0.596 | 0.390 | 0.238 | 0.87 | −1.03 | −0.89 |
| light | 0.298 | 0.086 | 0.123 | 1.72 | 3.36 | 5.77 |
| air | 0.335 | 0.128 | 0.191 | 1.09 | 1.41 | 1.54 |
| calendar | 0.980 | 0.300 | 0.348 | 1.95 | 0.74 | 1.45 |
| intercept w₀ |  |  |  |  |  | −4.23 |
| **logit** |  |  |  |  |  | **3.64** |

## 5. The prediction

p = 1 / (1 + e^(−logit)) = 1 / (1 + e^(−3.641)) = **0.974**. The room was occupied.

## 6. From predictions to the reported result

The same steps give a probability pᵢ for every hold-out row, and the log loss reported in the README is their mean penalty, −(1/n) Σ [yᵢ log pᵢ + (1 − yᵢ) log(1 − pᵢ)] = **0.0596** over the 12,417 rows (ROC-AUC 0.9954). A second row, Monday 2015-02-16 03:00: the statements give thermal 0.336, light 0.010, air 0.284, calendar 0.152, logit −5.21, p = 0.005 (the room was empty).

## How to read it

Here the light statement contributes most. A statement's value is a degree of truth, not a probability, and the model compares it with the statement's usual level (z): a value above the training mean pushes the prediction in the direction of the weight's sign, a value below it pushes the other way.
