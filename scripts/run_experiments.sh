#!/usr/bin/env bash
# Runs the experiment specs one after another (each uses JOBS processes), then writes the reports.
# Interrupted runs resume: finished studies are skipped.  Usage: scripts/run_experiments.sh [E1 E3 ...]
set -uo pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
JOBS=${JOBS:-4}
SPECS=("$@")
[ ${#SPECS[@]} -eq 0 ] && SPECS=(E1 E3 E4 E5 E6 E0 E2 E7)
for e in "${SPECS[@]}"; do
  for f in experiments/${e}_*.yaml; do
    [ -e "$f" ] || continue
    echo "=== $f $(date -u +%H:%M:%S)"
    python -m ibalab.experiments run "$f" --jobs "$JOBS"
    python -m ibalab.experiments report "$f"
  done
done
echo "=== done $(date -u +%H:%M:%S)"
