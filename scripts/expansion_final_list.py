"""The final dataset list, readable: expansion/registry.csv plus the named IBA-DR block -> expansion/final_list.csv.

Usage: python scripts/expansion_final_list.py
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
GRINSZTAJN_DOMAIN = {  # the Grinsztajn benchmark gives no domain; a short description of the data instead
    "visualizing_soil": "soil science",
    "delays_zurich_transport": "public transport delays (Zurich)",
    "brazilian_houses": "real estate (Brazil)",
    "nyc_taxi_green_dec_2016": "taxi trips (New York)",
    "sulfur": "chemical process (sulfur recovery)",
    "seattlecrime6": "crime statistics (Seattle)",
    "road_safety": "road accidents (UK)",
    "albert": "anonymised (AutoML challenge)",
    "california": "real estate (California census)",
    "electricity": "electricity market (Australia)",
}
MEDICAL = {"medical & healthcare", "Health and Medicine", "Healthcare", "Medicine"}
IMAGES = {
    "BreastMNIST": (
        "medicine & health (breast ultrasound)",
        "image binary classification (embeddings)",
        "image (32 embedding components)",
    ),
    "PneumoniaMNIST": (
        "medicine & health (paediatric chest X-ray)",
        "image binary classification (embeddings)",
        "image (32 embedding components)",
    ),
    "HAM10000": (
        "medicine & health (dermoscopy)",
        "image + tabular multiclass classification (embeddings)",
        "image (32 embedding components) + age, sex, site",
    ),
    "PAD-UFES-20": (
        "medicine & health (skin lesions, smartphone photos)",
        "image + tabular multiclass classification (embeddings)",
        "image (32 embedding components) + clinical features",
    ),
}
KIND = {
    "regression": "regression",
    "binary_classification": "binary classification",
    "multiclass_classification": "multiclass classification",
    "anomaly_detection": "anomaly detection",
    "multilabel_classification": "multilabel classification",
}
FORM = {
    "tab_regression": "tabular",
    "tab_binary": "tabular",
    "tab_multiclass": "tabular",
    "tab_anomaly": "tabular",
    "ts_events": "time series",
    "ts_anomaly": "time series",
    "multilabel": "tabular",
    "multimodal": "image",
}


def main() -> None:
    reg = pd.read_csv(ROOT / "expansion" / "registry.csv")
    cand = pd.read_csv(ROOT / "expansion" / "candidates.csv")
    note = cand.set_index(["stratum", "family"])["note"].to_dict() if "note" in cand else {}
    rows = []
    for r in reg.to_dict("records"):
        fam, name = r["family"], r["name"]
        dom = GRINSZTAJN_DOMAIN.get(fam) or (
            "medicine & health" if r["domain_label"] in MEDICAL else str(r["domain_label"])
        )
        prob = f"{FORM[r['stratum']]} {KIND.get(r['problem'], r['problem'])}"
        n = r["rows"]
        if r["stratum"] == "ts_anomaly":
            size = f"{int(n):,} rows, {int(r['series'])} series"
        elif pd.isna(n):
            size = ""
        else:
            size = f"{int(n):,} rows"
            if pd.notna(r.get("rows_unique")) and r["rows_unique"] < n:
                size += f" ({int(r['rows_unique']):,} unique)"
            if n > 50000:
                size += ", capped at 50,000"
        v = r.get("encoded_inputs") if pd.notna(r.get("encoded_inputs")) else r.get("inputs")
        try:
            inputs = str(int(float(v)))
        except (TypeError, ValueError):
            inputs = "" if pd.isna(v) else str(v)
        target = "anomaly label" if r["stratum"] == "tab_anomaly" else str(r["target"])
        if r["stratum"] == "multilabel" and pd.notna(r.get("labels")):
            target = f"{int(r['labels'])} labels with at least 20 cases"
        extra = note.get((r["stratum"], fam))
        if isinstance(extra, str) and extra:
            target += f" ({extra})"
        if name in IMAGES:
            dom, prob, inputs = IMAGES[name]
            size = size.replace("rows", "images") or ("10,015 images" if name == "HAM10000" else "")
        rows.append(
            dict(
                pool=r["pool"],
                group="medical" if r["domain"] == "medical" else "other",
                dataset=str(name).replace("_", " "),
                domain=dom,
                problem=prob,
                target=target,
                source=r["source"],
                size=size,
                inputs=inputs,
                licence=r["licence"],
                status=r["status"],
                replaces=r["replaces"] if isinstance(r["replaces"], str) else "",
            )
        )
    task = {
        "vol_1w": ("time series regression", "log realised variance of the next week"),
        "loss_4w": ("time series binary classification", "4-week return below the 20 % training quantile"),
    }
    named = {  # amendment 7: five asset classes a side, each confirmation series paired with a development one
        "development": [
            ("SPY", "equity, US broad", "vol_1w", "MDY"),
            ("SPY", "equity, US broad", "loss_4w", "MDY"),
            ("TLT", "US Treasury bonds", "vol_1w", "MUB"),
            ("GLD", "gold", "vol_1w", "^SPGSCI"),
            ("EFA", "equity, developed ex-US", "vol_1w", "EWD"),
            ("XLE", "US energy sector", "vol_1w", "XLK"),
        ],
        "confirmation": [
            ("MDY", "equity, US mid-cap", "vol_1w", "SPY"),
            ("MDY", "equity, US mid-cap", "loss_4w", "SPY"),
            ("MUB", "US municipal bonds", "vol_1w", "TLT"),
            ("^SPGSCI", "commodities index", "vol_1w", "GLD"),
            ("EWD", "equity, Sweden", "vol_1w", "EFA"),
            ("XLK", "US technology sector", "vol_1w", "XLE"),
        ],
    }
    for pool, items in named.items():
        for series, what, t, partner in items:
            rows.append(
                dict(
                    pool=pool,
                    group="named: IBA-DR paper",
                    dataset=f"IBA-DR weekly panel: {series} (paired with {partner})",
                    domain=f"finance ({what})",
                    problem=task[t][0],
                    target=task[t][1],
                    source="iba-interpretable @ 9d8a0aa (FRED, French library, Yahoo)",
                    size="956 weeks (2008-06 to 2026-09)",
                    inputs="32 factors in 8 groups + 3 HAR terms",
                    licence="as in iba-interpretable (public sources)",
                    status="checked: files and SHA-256 pinned in rules.yaml",
                    replaces="",
                )
            )
    # the 22 tasks (16 datasets) used in E0-E35 stay in development and never enter confirmation
    for r in pd.read_csv(ROOT / "expansion" / "development_existing.csv").to_dict("records"):
        rows.append(
            dict(
                pool="development",
                group="existing (used in E0-E35)",
                dataset=f"{r['dataset']} [{r['task']}]",
                domain=r["domain"],
                problem=r["problem"],
                target=r["target"],
                source=r["source"],
                size=r["size"],
                inputs=r["inputs"],
                licence=r["licence"],
                status="used in E0-E35; development only",
                replaces="",
            )
        )
    out = pd.DataFrame(rows)

    def at_confirmation(r) -> str:
        """Which model a study uses (expansion/recipe.yaml; amendment 7 for the IBA-DR pairs)."""
        m = re.search(r"weekly panel: (\S+) \(paired with (\S+)\)", r["dataset"])
        if r["pool"] == "development":
            if m:
                return f"tunes the recipe (sheet Recipe); its statements are carried over to {m.group(2)}"
            return "tunes the recipe (sheet Recipe)"
        if m:
            return (
                f"the recipe with its winning grid setting (sheet Recipe), and {m.group(2)}'s development statements "
                "carried over (weights refitted)"
            )
        return "the recipe (sheet Recipe) with the grid setting, G01 to G16, that wins on its own development splits"

    out["at_confirmation"] = out.apply(at_confirmation, axis=1)
    order = {"development": 0, "confirmation": 1}
    out = out.sort_values(
        ["pool", "group", "problem", "dataset"], key=lambda c: c.map(order) if c.name == "pool" else c
    ).reset_index(drop=True)
    out.to_csv(ROOT / "expansion" / "final_list.csv", index=False)
    print(out.groupby(["pool", "group"]).size().to_string())


if __name__ == "__main__":
    main()
