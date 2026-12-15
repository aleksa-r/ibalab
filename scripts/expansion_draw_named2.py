"""Amendment 7: draw the confirmation series of the two asset classes added to the IBA-DR block.

A second stream of the committed seed, numpy default_rng([seed, 2]), over the added classes sorted by name, so the
three earlier picks (default_rng([seed, 1])) stay as they were. Appends to expansion/named_confirmation.csv and
writes the development-confirmation pairs to expansion/named_pairs.csv.

    python scripts/expansion_draw_named2.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    rules = yaml.safe_load((ROOT / "expansion" / "rules.yaml").read_text())
    added = rules["amendments"][-1]["classes"]
    rng = np.random.default_rng([rules["seed"], 2])
    picks = {ac: str(rng.choice(sorted(v["candidates"]))) for ac, v in sorted(added.items())}
    path = ROOT / "expansion" / "named_confirmation.csv"
    old = pd.read_csv(path)
    old = old[~old["asset_class"].isin(picks)]
    new = pd.DataFrame({"asset_class": list(picks), "series": list(picks.values())})
    pd.concat([old, new]).to_csv(path, index=False)
    named = rules["named"]["iba_dr_weekly"]
    dev = {"equity_us_broad": "SPY", "bonds_gov_ig": "TLT", "commodities": "GLD"}
    dev |= {ac: v["development"] for ac, v in added.items()}
    conf = dict(zip(*pd.read_csv(path).T.values, strict=True))
    tasks = {ac: v["tasks"] for ac, v in named["confirmation"].items()} | {ac: v["tasks"] for ac, v in added.items()}
    pairs = [
        dict(asset_class=ac, development=dev[ac], confirmation=conf[ac], tasks=" ".join(tasks[ac]))
        for ac in sorted(dev)
    ]
    pd.DataFrame(pairs).to_csv(ROOT / "expansion" / "named_pairs.csv", index=False)
    print(pd.DataFrame(pairs).to_string(index=False))


if __name__ == "__main__":
    main()
