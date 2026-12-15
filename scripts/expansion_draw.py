"""Seeded draw of the development and confirmation pools (see expansion/rules.yaml).

Reads expansion/candidates.csv and expansion/rules.yaml; writes expansion/draw.csv with one row per
eligible family and cell: its rank in the cell's seeded order and its assignment (development,
confirmation or reserve). Deterministic: the same inputs give the same file.

Usage: python scripts/expansion_draw.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    rules = yaml.safe_load((ROOT / "expansion" / "rules.yaml").read_text())
    cand = pd.read_csv(ROOT / "expansion" / "candidates.csv")
    ok = cand[cand["ineligible"].isna() | (cand["ineligible"] == "")].copy()
    ok["domain"] = np.where(ok["medical"].astype(bool), "medical", "other")

    cells = []
    for stratum, pools in rules["strata"].items():
        for domain in ("medical", "other"):
            need = pools["development"][domain] + pools["confirmation"][domain]
            fams = sorted(ok.loc[(ok["stratum"] == stratum) & (ok["domain"] == domain), "family"].unique())
            if need or fams:
                cells.append((len(fams) - need, stratum, domain, fams, pools))
    cells.sort(key=lambda c: (c[0], c[1], c[2]))

    rng = np.random.default_rng(rules["seed"])
    taken: set[str] = set()
    rows = []
    for spare, stratum, domain, fams, pools in cells:
        order = list(rng.permutation(fams)) if fams else []
        n_dev, n_conf = pools["development"][domain], pools["confirmation"][domain]
        k = 0
        for rank, fam in enumerate(order, 1):
            if fam in taken:
                assign = "taken elsewhere"
            elif k < n_dev:
                assign, k = "development", k + 1
                taken.add(fam)
            elif k < n_dev + n_conf:
                assign, k = "confirmation", k + 1
                taken.add(fam)
            else:
                assign = "reserve"
            rows.append(dict(stratum=stratum, domain=domain, spare=spare, rank=rank, family=fam, assign=assign))
        if k < n_dev + n_conf:
            raise SystemExit(f"{stratum}/{domain}: only {k} of {n_dev + n_conf} families available")

    draw = pd.DataFrame(rows)
    keep = ok.drop_duplicates(["stratum", "family"])[["stratum", "family", "name", "source", "source_ref"]]
    draw = draw.merge(keep, on=["stratum", "family"], how="left")
    draw.to_csv(ROOT / "expansion" / "draw.csv", index=False)

    # Named block: one confirmation series per asset class of the IBA-DR panel, same seed.
    named = rules["named"]["iba_dr_weekly"]["confirmation"]
    rng2 = np.random.default_rng([rules["seed"], 1])
    picks = {ac: str(rng2.choice(sorted(v["candidates"]))) for ac, v in sorted(named.items())}
    pd.Series(picks, name="series").rename_axis("asset_class").to_csv(ROOT / "expansion" / "named_confirmation.csv")

    print(
        draw[draw["assign"].isin(["development", "confirmation"])]
        .groupby(["assign", "stratum", "domain"])
        .size()
        .to_string()
    )
    print("named confirmation series:", picks)


if __name__ == "__main__":
    main()
