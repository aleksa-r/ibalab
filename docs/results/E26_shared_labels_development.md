# E26_shared_labels (development)

Can one formula set serve every label? Multilabel with the E18 recipe, with and without the bee-colony search: one formula set per label (binary relevance) or one shared by all labels, each label with its own weights on the shared statements; size, stability and accuracy.

## emotions — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| recipe.per_label | 0.4651 |  | 1 | 120.0 | 5 |
| recipe.shared | 0.4796 |  | 1 | 18.0 | 4 |
| recipe_abc.per_label | 0.4644 | 0.0012 | 3 | 90.1 | 98 |
| recipe_abc.shared | 0.4643 | 0.0089 | 3 | 12.0 | 146 |

## yeast — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| recipe.per_label | 0.4560 |  | 1 | 606.0 | 26 |
| recipe.shared | 0.4597 |  | 1 | 39.8 | 10 |
| recipe_abc.per_label | 0.4572 | 0.0007 | 3 | 337.6 | 499 |
| recipe_abc.shared | 0.4648 | 0.0008 | 3 | 19.5 | 365 |
