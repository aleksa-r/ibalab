#!/usr/bin/env bash
# Prior formulas from a language model for every task of the standard experiment set (3 draws each).
# Needs ANTHROPIC_API_KEY in the environment or in .env. Outputs go to priors/ (kept in git).
set -euo pipefail
DRAWS=${DRAWS:-3}
run() { ibalab elicit --draws "$DRAWS" "$@" & }
run --source ett --kind regression --out priors/ett_change.yaml
run --source ett --kind binary --target OT_change \
    --target-text "a large rise of the oil temperature over the next 6 h (top fifth of past rises)" --out priors/ett_rise.yaml
run --source jena --kind regression --out priors/jena_change.yaml
run --source jena --kind binary --out priors/jena_frost.yaml
run --source skab --kind anomaly --out priors/skab.yaml
run --source occupancy --kind binary --out priors/occupancy.yaml
run --source crop --kind multiclass --target-text "which of 22 crops suits the field" --out priors/crop.yaml
run --source skippd --kind regression --out priors/skippd.yaml
run --source dsads --kind multiclass --target-text "which of 19 daily or sports activities the person performs" \
    --out priors/dsads.yaml
wait
