"""Check and document the matched pairs of Study 2 (rule transfer): the second dataset of each pair must have the
same variables (names, meaning, units) and the same tasks as the first.

For every target dataset the script loads the frame, compares its feature columns and expert groups with the
source's, counts rows (development / hold-out of the confirmation split) and, for anomaly tasks, the anomalous
rows and events in the hold-out. The table is written to docs/results/STUDY2_pairs.{csv,md} and quoted in
docs/STUDY2_TRANSFER.md.

    IBALAB_CACHE=.cache python scripts/transfer_pairs.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ibalab.config import StudyConfig  # noqa: E402
from ibalab.data.sources import BEIJING_SITES, SMD_MACHINES, load  # noqa: E402
from ibalab.pipeline import prepare, study_splits  # noqa: E402

# pair group -> (source dataset, [target datasets]); a dataset is (label, source name, params, task kinds)
PAIRS = {
    "servers": (
        ("machine-1-1", "smd", {"machine": "machine-1-1"}, ["anomaly"]),
        [(m, "smd", {"machine": m}, ["anomaly"]) for m in SMD_MACHINES if m != "machine-1-1"],
    ),
    "weather": (
        ("Aotizhongxin", "beijing", {"site": "Aotizhongxin"}, ["regression", "binary"]),
        [(s, "beijing", {"site": s}, ["regression", "binary"]) for s in BEIJING_SITES if s != "Aotizhongxin"],
    ),
    "energy (hourly)": (
        ("ETTh1", "ett", {}, ["regression", "binary"]),
        [("ETTh2", "ett2", {}, ["regression", "binary"])],
    ),
    "energy (15 min)": (
        ("ETTm1", "ettm", {"station": "ETTm1"}, ["regression", "binary"]),
        [("ETTm2", "ettm", {"station": "ETTm2"}, ["regression", "binary"])],
    ),
    "industrial": [
        (
            ("valve1", "skab", {"subset": "valve1"}, ["anomaly"]),
            [
                ("valve2", "skab", {"subset": "valve2"}, ["anomaly"]),
                ("other", "skab", {"subset": "other"}, ["anomaly"]),
            ],
        ),
        (("valve2", "skab", {"subset": "valve2"}, ["anomaly"]), [("other", "skab", {"subset": "other"}, ["anomaly"])]),
    ],
}


def _events(y: np.ndarray) -> int:
    """Number of runs of anomalous rows."""
    y = np.asarray(y, float) > 0.5
    return int(np.sum(y[1:] & ~y[:-1]) + (1 if len(y) and y[0] else 0))


def describe(label: str, source: str, params: dict, kinds: list[str]) -> dict:
    frame = load(source, **params)
    kind = kinds[0]
    task = {"kind": kind}
    if kind == "binary":
        task["threshold_quantile"] = 0.8
    cfg = StudyConfig.from_dict({"data": {"source": source, "params": params}, "task": task})
    prep = prepare(cfg, frame)
    plan = study_splits(prep)
    cfg_c = StudyConfig.from_dict({**cfg.to_dict(), "evaluation": {"stage": "confirmation"}})
    prep_c = prepare(cfg_c, frame)
    (_, tr, te), *_ = study_splits(prep_c)
    out = {
        "label": label,
        "source": source,
        "params": params,
        "rows": len(frame.df),
        "features": list(frame.features),
        "groups": {g: list(c) for g, c in frame.groups.items()},
        "development_rows": int(len(tr)),
        "holdout_rows": int(len(te)),
        "development_splits": len(plan),
        "licence": frame.meta.get("licence", ""),
        "url": frame.meta.get("url", ""),
        "title": frame.meta.get("title", ""),
        "n_columns": int(frame.meta.get("n_metrics", len(frame.features))),
    }
    if kind == "anomaly":
        y = frame.df[frame.targets["anomaly"]].to_numpy(float)
        out["anomalous_rows"] = int(np.nansum(y))
        out["holdout_anomalous_rows"] = int(np.nansum(y[te]))
        out["holdout_events"] = _events(y[te])
        out["development_events"] = _events(y[tr])
        if frame.blocks is not None:
            out["blocks"] = int(len(np.unique(frame.blocks)))
            out["holdout_blocks"] = int(len(np.unique(frame.blocks[te])))
    return out


def _row(group: str, src: tuple, s: dict, d: dict) -> dict:
    same_features = d["features"] == s["features"]
    missing = sorted(set(s["features"]) - set(d["features"]))
    extra = sorted(set(d["features"]) - set(s["features"]))
    return {
        "pair": group,
        "source": s["label"],
        "target": d["label"],
        "tasks": "+".join(src[3]),
        "same_schema": d["n_columns"] == s["n_columns"],
        "same_features": same_features,
        "shared_features": len(set(s["features"]) & set(d["features"])),
        "source_features": len(s["features"]),
        "target_features": len(d["features"]),
        "missing_in_target": " ".join(missing),
        "extra_in_target": " ".join(extra),
        "same_groups": d["groups"] == s["groups"],
        "target_rows": d["rows"],
        "development_rows": d["development_rows"],
        "holdout_rows": d["holdout_rows"],
        "development_splits": d["development_splits"],
        "anomalous_rows": d.get("anomalous_rows", ""),
        "development_events": d.get("development_events", ""),
        "holdout_anomalous_rows": d.get("holdout_anomalous_rows", ""),
        "holdout_events": d.get("holdout_events", ""),
        "blocks": d.get("blocks", ""),
        "holdout_blocks": d.get("holdout_blocks", ""),
        "licence": d["licence"],
        "url": d["url"],
    }


def main() -> None:
    rows = []
    for group, entries in PAIRS.items():
        if isinstance(entries, tuple):  # one source in the group
            entries = [entries]
        described: dict[str, dict] = {}
        for src, targets in entries:
            s = described.get(src[0]) or describe(*src)
            described[src[0]] = s
            for t in targets:
                d = described.get(t[0]) or describe(*t)
                described[t[0]] = d
                rows.append(_row(group, src, s, d))
                print(
                    f"{group}: {s['label']} -> {d['label']}: same features {d['features'] == s['features']}, "
                    f"{d['development_rows']} / {d['holdout_rows']} rows, "
                    f"holdout events {d.get('holdout_events', '-')}",
                    flush=True,
                )
    df = pd.DataFrame(rows)
    out = ROOT / "docs" / "results" / "STUDY2_pairs"
    df.to_csv(out.with_suffix(".csv"), index=False)
    lines = [
        "# Study 2: matched pairs",
        "",
        "Written by `scripts/transfer_pairs.py` from the data. *Same variables*: the source and the target files have "
        "the same columns (names, meaning, units); a metric that is constant on one machine is left out of that "
        "machine's features (SMD), so the *features* column names the source's variables the target lacks. *Same "
        "groups*: the same expert groups (SMD has one unnamed block, so its groups are found by clustering in both). "
        "Rows are those of the confirmation split (development / hold-out); for anomaly tasks the hold-out's "
        "anomalous rows and events (runs of anomalous rows) say how much a PR-AUC there can be trusted.",
        "",
        "| pair | source → target | tasks | same variables | features | same groups | development / hold-out rows | "
        "dev. events | hold-out anomalous rows (events) | licence |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for _, r in df.iterrows():
        an = "" if r.holdout_anomalous_rows == "" else f"{r.holdout_anomalous_rows} ({r.holdout_events})"
        feats = "same" if r.same_features else f"target lacks {r.missing_in_target}" if r.missing_in_target else "same"
        if r.extra_in_target and not r.missing_in_target:
            feats = f"target has also {r.extra_in_target}"
        lines.append(
            f"| {r.pair} | {r.source} → {r.target} | {r.tasks} | {'yes' if r.same_schema else 'no'} | {feats} | "
            f"{'yes' if r.same_groups else 'no'} | {r.development_rows:,} / {r.holdout_rows:,} | "
            f"{r.development_events} | {an} | {r.licence} |"
        )
    out.with_suffix(".md").write_text("\n".join(lines) + "\n")
    print(out.with_suffix(".md"))


if __name__ == "__main__":
    main()
