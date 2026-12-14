"""Write the README's task table: every task id used in the results, its dataset, domain, target, metric and size.

Sizes come from the data (development rows and hold-out rows of the confirmation split), so the table cannot drift
from what was run. Replaces the text between <!-- tasks:start --> and <!-- tasks:end --> in README.md.

    python scripts/task_table.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from ibalab.config import override
from ibalab.evaluation import PRIMARY
from ibalab.experiments import expand, load_spec
from ibalab.pipeline import prepare, study_splits

ROOT = Path(__file__).resolve().parents[1]

# task id -> (domain, dataset, what is predicted, held out by); first datasets, then their second dataset
TASKS = {
    "ett_change": ("energy", "ETTh1 transformer", "oil temperature change over 6 h", "last period"),
    "ett_rise": ("energy", "ETTh1 transformer", "large oil-temperature rise (top 20%)", "last period"),
    "ett2_change": ("energy", "ETTh2 transformer", "oil temperature change over 6 h", "last period"),
    "ett2_rise": ("energy", "ETTh2 transformer", "large oil-temperature rise (top 20%)", "last period"),
    "jena_change": ("weather", "Jena station", "temperature change over 6 h", "last period"),
    "jena_frost": ("weather", "Jena station", "frost within 24 h", "last period"),
    "beijing_change": ("weather", "Beijing Aotizhongxin", "temperature change over 6 h", "last period"),
    "beijing_frost": ("weather", "Beijing Aotizhongxin", "frost within 24 h", "last period"),
    "skab": ("industrial anomalies", "SKAB pump and valve testbed", "anomalous reading", "unseen experiments"),
    "smd": ("industrial anomalies", "SMD server machine-1-1", "anomalous reading", "last period"),
    "occupancy": ("buildings", "Office occupancy (UCI)", "room occupied", "two fixed test periods"),
    "appliances_change": (
        "buildings",
        "Appliances energy (UCI)",
        "change in appliance energy next hour",
        "last period",
    ),
    "appliances_spike": (
        "buildings",
        "Appliances energy (UCI)",
        "large rise in appliance energy (top 20%)",
        "last period",
    ),
    "crop": ("agriculture", "Crop recommendation", "which of 22 crops suits the field", "stratified sample"),
    "drybean": ("agriculture", "Dry Bean (UCI)", "which of 7 bean varieties", "stratified sample"),
    "dsads": (
        "human activity, multimodal",
        "DSADS, 5 body-worn IMUs + motion embedding",
        "which of 19 activities",
        "unseen people",
    ),
    "skippd": ("solar energy, multimodal", "SKIPP'D sky images + weather", "PV power 15 min ahead", "unseen days"),
    "stocknet_up": (
        "finance, text",
        "StockNet: 88 US stocks + tweets",
        "stock closes up next day",
        "the paper's test period",
    ),
    "stocknet_size": (
        "finance, text",
        "StockNet: 88 US stocks + tweets",
        "size of next day's move",
        "the paper's test period",
    ),
    "emotions": (
        "multilabel",
        "Emotions in music (MULAN)",
        "which of 6 emotions a song carries (several)",
        "stratified sample",
    ),
    "yeast": ("multilabel", "Yeast genes (MULAN)", "which of 14 gene functions (several)", "stratified sample"),
}
SPECS = {  # where each task's confirmation is
    "E12_confirmation": "E12",
    "E15_second_datasets_confirmation": "E15",
    "E11_stocknet_confirmation": "E11",
    "E18_multilabel_confirmation": "E18",
}
METRIC = {"rmse": "RMSE ↓", "log_loss": "log loss ↓", "pr_auc": "PR-AUC ↑"}


def table() -> str:
    found = {}
    for spec, tag in SPECS.items():
        for sid, cfg in expand(load_spec(ROOT / "experiments" / f"{spec}.yaml")):
            task = sid.split("/")[0]
            found.setdefault(task, (cfg, tag))
    lines = [
        "| task | domain | dataset | predicts | metric | development / hold-out rows | inputs (groups) | "
        "held out by | experiments |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for task, (domain, dataset, what, held) in TASKS.items():
        cfg, tag = found[task]
        c = override(cfg, **{"evaluation.stage": "confirmation"})
        if c.task.kind == "multilabel":
            c1 = override(c, **{"task.kind": "binary", "task.target": None, "task.labels": None})
            from ibalab.data.sources import load

            fr = load(c.data.source)
            c1 = override(c1, **{"task.target": fr.meta["labels"][0]})
            prep = prepare(c1, fr)
        else:
            prep = prepare(c)
        plan = study_splits(prep)
        tr, te = plan[0][1], np.concatenate([p[2] for p in plan])
        n_in, n_g = prep.frame.features, prep.frame.groups
        emb = sum(E.shape[1] for E in prep.frame.embeddings.values())
        inputs = f"{len(n_in)}{f' + {emb} embedding' if emb else ''} ({len(n_g)}{' + emb' if emb else ''})"
        exps = {"E12": "E0–E14, E17", "E15": "E13, E15, E17", "E11": "E11, E17", "E18": "E17, E18"}[tag]
        lines.append(
            f"| {task} | {domain} | {dataset} | {what} | {METRIC[PRIMARY[c.task.kind]]} | "
            f"{len(tr):,} / {len(te):,} | {inputs} | {held} | {exps} |"
        )
    return "\n".join(lines)


def main() -> None:
    t = table()
    readme = ROOT / "README.md"
    text = readme.read_text()
    a, b = "<!-- tasks:start -->", "<!-- tasks:end -->"
    i, j = text.index(a) + len(a), text.index(b)
    readme.write_text(text[:i] + "\n" + t + "\n" + text[j:])
    print(t)


if __name__ == "__main__":
    main()
