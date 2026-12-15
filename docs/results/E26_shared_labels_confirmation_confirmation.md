# E26_shared_labels_confirmation (confirmation)

E26 on the hold-out: one formula set per label against one shared formula set.

## emotions — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| recipe.per_label | 0.4247 |  | 1 | 116.0 | 1 |
| recipe.shared | 0.4360 |  | 1 |  | 1 |
| recipe_abc.per_label | 0.4181 | 0.0087 | 3 | 78.3 | 19 |
| recipe_abc.shared | 0.4251 | 0.0108 | 3 |  | 9 |

## yeast — multilabel, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| recipe.per_label | 0.4502 |  | 1 | 592.0 | 3 |
| recipe.shared | 0.4491 |  | 1 |  | 2 |
| recipe_abc.per_label | 0.4532 | 0.0019 | 3 | 325.7 | 60 |
| recipe_abc.shared | 0.4567 | 0.0026 | 3 |  | 29 |
