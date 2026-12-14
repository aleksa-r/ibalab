"""Write E20 (stage B2): the readable set-up chosen for each tuned task, searched again with each search algorithm,
in the standard space and in a wider one, and (binary and anomaly tasks) with "about" attributes.

Per task, the base is the readable set-up chosen in E10 (``tuned_readable`` of E12, without its search settings):

* ``c_abc``, ``c_pso``, ``c_de``: artificial bee colony, particle swarm, differential evolution; one statement per
  group, 400 distinct formulas per search;
* ``c_abc_wide``, ``c_pso_wide``, ``c_de_wide``: the same with up to two statements per group and 800 formulas;
* ``c_about``, ``c_about_log`` (binary and anomaly tasks): the base with "x about v" attributes around the event
  class's typical value, with the identity and the log link (the base's own search, if it had one).

Every search runs with three seeds. ``scripts/make_confirmation.py`` then chooses the readable set-up from E10 and
E20 together, on the same development splits.

    python scripts/make_search_space.py
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (0, 1, 2)


def main() -> None:
    e10 = yaml.safe_load((ROOT / "experiments" / "E10_search.yaml").read_text())
    e12 = yaml.safe_load((ROOT / "experiments" / "E12_confirmation.yaml").read_text())
    picks = {
        d["id"]: d["variants"].get("tuned_readable") or d["variants"]["tuned_readable_s0"] for d in e12["datasets"]
    }
    datasets = []
    for ds in e10["datasets"]:
        pick = dict(picks[ds["id"]])
        base = {k: v for k, v in pick.items() if k not in ("iba.search", "iba.seed", "iba.budget")}
        variants = {}
        for alg in ("abc", "pso", "de"):
            for wide in (False, True):
                name = f"c_{alg}{'_wide' if wide else ''}"
                extra = {"iba.statements": 2, "iba.budget": 800} if wide else {}
                for seed in SEEDS:
                    variants[f"{name}_s{seed}"] = {**base, "iba.search": alg, **extra, "iba.seed": seed}
        if ds["task"]["kind"] in ("binary", "anomaly"):
            for link in ("identity", "log"):
                name = "c_about" + ("_log" if link == "log" else "")
                ov = {**pick, "iba.about": True, "iba.link": link}
                if pick.get("iba.search", "none") != "none":
                    for seed in SEEDS:
                        variants[f"{name}_s{seed}"] = {**ov, "iba.seed": seed}
                else:
                    variants[name] = ov
        entry = {k: v for k, v in ds.items() if k != "variants"}
        entry["variants"] = variants
        datasets.append(entry)
    spec = {
        "name": "E20_search_space",
        "stage": "development",
        "question": "Stage B2: does another search algorithm (particle swarm, differential evolution), a wider "
        "search space (two statements per group) or 'about' attributes on binary tasks improve the readable "
        "set-up chosen in E10, on the same development splits?",
        "base": e10["base"],
        "datasets": datasets,
        "reference": "c_abc",
    }
    out = ROOT / "experiments" / "E20_search_space.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
