"""Is there a genuine second crop-recommendation dataset? Compare the candidates with the file used in Study 1.

Every reachable file with the seven variables (N, P, K, temperature, humidity, pH, rainfall) and the 22 crops is a
mirror of one Kaggle dataset (A. Ingle, "Crop Recommendation Dataset"). The one reachable file with more crops,
``MuraliKrish/cropData`` on Hugging Face (cpdata.csv, 31 crops), has four of the seven variables. This script matches
rows across the files on the four shared variables (rounded to 4 decimals), compares the distributions and writes
docs/results/STUDY2_crop_check.md and .csv. A copy, a parent or a derivative is not a second dataset.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ibalab.data.sources import fetch  # noqa: E402

HF = "https://huggingface.co/datasets/"
FILES = {
    "study1": (HF + "randalakab/Crop-recommendation/resolve/main/crop_recommendation.csv", "crop_recommendation.csv"),
    "kaggle": (
        HF + "Samarth-27/Crop-Recommendation-Parameters/resolve/main/Crop_recommendation.csv",
        "crop_kaggle.csv",
    ),
    "cpdata": (HF + "MuraliKrish/cropData/resolve/main/cpdata.csv", "cpdata.csv"),
}
LABELS = {
    "study1": "Study 1's file (randalakab mirror)",
    "kaggle": "Kaggle file (Samarth-27 mirror)",
    "cpdata": "candidate cpdata.csv (MuraliKrish)",
}
SHARED = ["temperature", "humidity", "ph", "rainfall"]
NPK = ["N", "P", "K"]


def _keys(df: pd.DataFrame, dec: int = 4) -> set[tuple]:
    return set(map(tuple, df[SHARED].round(dec).to_numpy()))


def main() -> None:
    fr = {k: pd.read_csv(fetch(url, name)) for k, (url, name) in FILES.items()}
    for df in fr.values():
        df["label"] = df["label"].str.strip().str.lower().str.replace(" ", "")
    facts = []
    for k, df in fr.items():
        has_npk = all(c in df.columns for c in NPK)
        integer = all((df[c] == df[c].round()).all() for c in NPK) if has_npk else None
        facts.append(
            {
                "file": LABELS[k],
                "rows": len(df),
                "crops": df["label"].nunique(),
                "variables": ", ".join(c for c in df.columns if c != "label"),
                "N, P, K integers": {True: "yes", False: "no", None: "absent"}[integer],
            }
        )
    names = list(fr)
    overlap = pd.DataFrame(
        [[sum(t in _keys(fr[b]) for t in map(tuple, fr[a][SHARED].round(4).to_numpy())) for b in names] for a in names],
        index=[LABELS[a] for a in names],
        columns=[LABELS[b] for b in names],
    )
    shared_labels = {
        f"{LABELS[a]} ∩ {LABELS[b]}": len(set(fr[a]["label"]) & set(fr[b]["label"]))
        for a, b in (("study1", "kaggle"), ("study1", "cpdata"), ("kaggle", "cpdata"))
    }
    dist = []
    for c in NPK + SHARED:
        row = {"variable": c}
        for k, df in fr.items():
            row[LABELS[k]] = f"{df[c].mean():.2f} ± {df[c].std():.2f}" if c in df.columns else "–"
        if c in fr["kaggle"].columns and c in fr["study1"].columns:
            ks = stats.ks_2samp(fr["kaggle"][c], fr["study1"][c])
            row["KS Kaggle vs Study 1"] = f"{ks.statistic:.3f} (p {ks.pvalue:.2g})"
        else:
            row["KS Kaggle vs Study 1"] = "–"
        dist.append(row)
    # per-crop means of the four shared variables: Kaggle against Study 1 (same crops, different rows?)
    per_crop = []
    for crop in sorted(set(fr["kaggle"]["label"]) & set(fr["study1"]["label"])):
        a, b = fr["kaggle"].query("label == @crop"), fr["study1"].query("label == @crop")
        per_crop.append(
            {
                "crop": crop,
                **{f"{c} Kaggle": f"{a[c].mean():.1f}" for c in SHARED},
                **{f"{c} Study 1": f"{b[c].mean():.1f}" for c in SHARED},
            }
        )
    out = ROOT / "docs" / "results" / "STUDY2_crop_check"
    overlap.to_csv(out.with_suffix(".csv"))
    lines = [
        "# Study 2: is there a second crop-recommendation dataset?",
        "",
        "Written by `scripts/crop_pair_check.py`. Rows are matched across files on the four variables all of them "
        "share (temperature, humidity, pH, rainfall), rounded to 4 decimals. Files: "
        + "; ".join(f"{LABELS[k]}: `{url}`" for k, (url, _) in FILES.items())
        + ".",
        "",
        "## The files",
        "",
        "| file | rows | crops | variables | N, P, K integers |",
        "|---|---|---|---|---|",
        *[f"| {f['file']} | {f['rows']} | {f['crops']} | {f['variables']} | {f['N, P, K integers']} |" for f in facts],
        "",
        "## Rows of the file in the row found in the file in the column",
        "",
        "| | " + " | ".join(overlap.columns) + " |",
        "|---|" + "---|" * len(overlap.columns),
        *[f"| {i} | " + " | ".join(str(v) for v in r) + " |" for i, r in zip(overlap.index, overlap.to_numpy())],
        "",
        "Shared crop labels (names normalised): " + "; ".join(f"{k}: {v}" for k, v in shared_labels.items()) + ".",
        "",
        "## Distributions (mean ± sd)",
        "",
        "| " + " | ".join(dist[0].keys()) + " |",
        "|" + "---|" * len(dist[0]),
        *["| " + " | ".join(str(v) for v in d.values()) + " |" for d in dist],
        "",
        "## Per-crop means of the shared variables, Kaggle file against Study 1's file",
        "",
        "| " + " | ".join(per_crop[0].keys()) + " |",
        "|" + "---|" * len(per_crop[0]),
        *["| " + " | ".join(str(v) for v in d.values()) + " |" for d in per_crop],
        "",
    ]
    out.with_suffix(".md").write_text("\n".join(lines))
    print("\n".join(lines[:40]))
    print(np.round(overlap.to_numpy() / np.array([len(fr[a]) for a in names])[:, None], 3))


if __name__ == "__main__":
    main()
