"""Summarise E19: the best development setting of every comparison model on the first nine tasks.

python scripts/baseline_tuning_report.py   # reads docs/results/E19_baseline_tuning_development.csv
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "docs" / "results"
HIGHER = {"pr_auc"}


def main() -> None:
    df = pd.read_csv(RES / "E19_baseline_tuning_development.csv")
    head = df["variant"].str.rsplit(".", n=1).str[0]  # names are <model>.<setting>.<inputs>; settings hold dots
    df["inputs"] = df["variant"].str.rsplit(".", n=1).str[1]
    df["model"], df["setting"] = head.str.split(".", n=1).str[0], head.str.split(".", n=1).str[1]
    lines = [
        "# E19: the comparison models tuned on the development splits",
        "",
        "Each comparison model was run over the transformation recipes of the IBA grid (E9) and a small grid of its "
        "main hyperparameters, on the same development splits the IBA set-ups were tuned on. The best setting per "
        "task and model (below) is the one confirmed on the hold-out in E12 as `raw_<model>_tuned`. Spread = worst "
        "minus best development value over the grid, in % of the best: how much tuning could matter.",
        "",
        "| task | metric | model | best setting | inputs | development value | spread over the grid |",
        "|---|---|---|---|---|---|---|",
    ]
    rows = []
    for (ds, model), g in df.groupby(["dataset", "model"], sort=False):
        hi = g["primary"].iloc[0] in HIGHER
        g = g.sort_values("value", ascending=not hi)
        b = g.iloc[0]
        spread = 100 * abs(g["value"].iloc[-1] - b.value) / abs(b.value)
        lines.append(
            f"| {ds} | {b.primary} | {model} | `{b.setting}` | `{b.inputs}` | {b.value:.4f} | {spread:.1f} % |"
        )
        rows.append({"dataset": ds, "model": model, "setting": b.setting, "inputs": b.inputs, "value": b.value,
                     "spread_%": spread})  # fmt: skip
    (RES / "E19_baseline_tuning_summary.md").write_text("\n".join(lines) + "\n")
    pd.DataFrame(rows).to_csv(RES / "E19_baseline_tuning_summary.csv", index=False)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
