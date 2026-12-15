"""Specs for E23-E26, four follow-ups to the confirmed results.

* **E23 estimator tuning.** The comparison models' hyperparameters were tuned on the development splits (E19);
  the model on top of the IBA statements ran at fixed settings (logistic regression at C = 1, LightGBM and XGBoost
  at their defaults; ridge regression always picks its own penalty). E23 gives the chosen IBA set-ups the same
  grids: C in {0.1, 1, 10} for the logistic regression, the eight LightGBM or XGBoost settings of E19 (plus the
  defaults), chosen on the development splits and run once on the hold-out.
* **E24 bounded and calibrated log link.** Against the overconfidence of "about" statements under the log link on
  unseen people (DSADS): a floor on each statement's degree before the logarithm (1e-6 as before, 1e-3, 0.01,
  0.05), a temperature fitted on out-of-fold predictions inside the training rows, and the penalty C, crossed.
* **E25 consensus formulas.** Against unstable literals: each formula is the vote of formulas chosen on five
  parts of the training rows (each leaving a fifth out; whole blocks, whole periods), keeping the literals chosen
  on at least three of them.
* **E26 formulas shared across labels.** Multilabel with one formula set for all labels, each label with its own
  weights, against one formula set per label.

    python scripts/make_extensions.py development            # experiments/E23-E26 development specs
    python scripts/make_extensions.py confirmation           # hold-out specs from docs/results/E2x_*_development.csv
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_baseline_tuning import grids, tag  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
DOCS = ROOT / "docs" / "results"
BASE = {"iba": {"init": "correlation", "budget": 400}}
RETUNE_KEYS = ("estimator.params", "estimator.calibration", "iba.link_floor")
LOWER_IS_BETTER = {"regression": True, "binary": True, "multiclass": True, "anomaly": False, "multilabel": True}


def _spec(name: str) -> dict:
    return yaml.safe_load((EXP / f"{name}.yaml").read_text())


def _entry(ds: dict) -> dict:
    return {k: v for k, v in ds.items() if k not in ("variants", "grid")}


def chosen_setups() -> list[tuple[dict, dict[str, dict]]]:
    """(dataset entry, {family[_sN]: overrides}) for the confirmed IBA set-ups: E12's first nine tasks and E21's PSM.
    A family identical to the readable one (the same set-up won both) is kept once, as readable."""
    out = []
    for spec in ("E12_confirmation", "E21_psm_tuning_confirmation"):
        for ds in _spec(spec)["datasets"]:
            fams: dict[str, dict] = {}
            for v, ov in ds["variants"].items():
                for fam in ("tuned_readable", "tuned_overall"):
                    if v == fam or v.startswith(fam + "_s"):
                        # the set-up as chosen before E23/E24 (whose own choices are merged into E12 afterwards)
                        fams[v.replace("tuned_", "")] = {k: x for k, x in ov.items() if k not in RETUNE_KEYS}
            readable = {k.replace("readable", ""): v for k, v in fams.items() if k.startswith("readable")}
            fams = {
                k: v for k, v in fams.items() if k.startswith("readable") or readable.get(k.replace("overall", "")) != v
            }
            out.append((_entry(ds), fams))
    return out


def estimator_grid(kind: str, name: str) -> dict[str, dict]:
    """Settings of the model on top: the comparison models' E19 grids; '' = the setting used so far."""
    clf = kind != "regression"
    if name == "linear":
        if not clf:
            return {}  # ridge picks its own penalty (internal cross-validation), as the raw linear model does
        return {"C0.1": {"C": 0.1}, "default": {}, "C10": {"C": 10.0}}
    if name in ("lightgbm", "xgboost"):
        out = {"default": {}}
        for s in grids(kind)[name]:
            out[tag(s["estimator.params"])] = s["estimator.params"]
        return out
    return {}


def _seeded(fam: str) -> tuple[str, str]:
    """'readable_s1' -> ('readable', '_s1')."""
    if "_s" in fam and fam.rsplit("_s", 1)[1].isdigit():
        f, s = fam.rsplit("_s", 1)
        return f, f"_s{s}"
    return fam, ""


def e23() -> dict:
    datasets = []
    for entry, fams in chosen_setups():
        kind = entry["task"]["kind"]
        variants = {}
        for fam, ov in fams.items():
            f, sfx = _seeded(fam)
            for t, params in estimator_grid(kind, ov.get("estimator.name", "linear")).items():
                variants[f"{f}.{t}{sfx}"] = {**ov, **({"estimator.params": params} if params else {})}
        if variants:
            datasets.append({**entry, "variants": variants})
    return {
        "name": "E23_estimator_tuning",
        "stage": "development",
        "question": "Is the model on top of the IBA statements handicapped by fixed settings? The confirmed IBA "
        "set-ups with the comparison models' E19 grids for their model on top (C for the logistic regression, eight "
        "LightGBM or XGBoost settings plus the defaults; ridge regression already picks its own penalty), on the same "
        "development splits.",
        "base": BASE,
        "datasets": datasets,
    }


FLOORS = {"f6": 1e-6, "f3": 1e-3, "f2": 0.01, "f05": 0.05}
CALIB = {"raw": "none", "temp": "temperature"}
PENALTY = {"C0.1": {"C": 0.1}, "C1": {}, "C10": {"C": 10.0}}


def e24() -> dict:
    datasets = []
    setups = {e["id"]: (e, f["readable"]) for e, f in chosen_setups() if e["id"] in ("crop", "dsads")}
    drybean = next(d for d in _spec("E15_second_datasets_confirmation")["datasets"] if d["id"] == "drybean")
    setups["drybean"] = (_entry(drybean), drybean["variants"]["recipe"])
    for entry, ov in setups.values():
        variants = {}
        for (fn, floor), (cn, cal), (pn, params) in itertools.product(FLOORS.items(), CALIB.items(), PENALTY.items()):
            variants[f"readable.{fn}.{cn}.{pn}"] = {
                **ov,
                "iba.link_floor": floor,
                "estimator.calibration": cal,
                **({"estimator.params": params} if params else {}),
            }
        datasets.append({**entry, "variants": variants})
    return {
        "name": "E24_link_calibration",
        "stage": "development",
        "question": "Can the overconfidence of 'about' statements under the log link be bounded or calibrated? The "
        "readable set-ups with per-class 'about' formulas and the log link (crop, DSADS; Dry Bean's fixed recipe as a "
        "check): a floor on each statement's degree before the logarithm x a temperature fitted on out-of-fold "
        "predictions inside the training rows x the logistic penalty C.",
        "base": BASE,
        "datasets": datasets,
    }


def e25() -> dict:
    datasets = []
    entries = [(e, {k: v for k, v in f.items() if k.startswith("readable")}) for e, f in chosen_setups()]
    for entry, fams in entries:
        variants = {}
        for fam, ov in fams.items():
            f, sfx = _seeded(fam)
            variants[f"{f}.single{sfx}"] = ov
            variants[f"{f}.consensus{sfx}"] = {**ov, "iba.consensus": 5}
        datasets.append({**entry, "variants": variants})
    return {
        "name": "E25_consensus",
        "stage": "development",
        "question": "Do consensus formulas make the explanation more stable? Each readable set-up with its formula "
        "chosen once on all training rows, or as the vote of formulas chosen on five parts of the training rows (each "
        "leaving a fifth out, whole blocks and periods kept), keeping literals chosen on at least three; literal "
        "stability across development splits and seeds, and accuracy.",
        "base": BASE,
        "datasets": datasets,
    }


def e26() -> dict:
    datasets = []
    for ds in _spec("E18_multilabel_confirmation")["datasets"]:
        variants = {}
        for v in ("recipe", "recipe_abc_s0", "recipe_abc_s1", "recipe_abc_s2"):
            f, sfx = _seeded(v)
            ov = ds["variants"][v]
            variants[f"{f}.per_label{sfx}"] = ov
            variants[f"{f}.shared{sfx}"] = {**ov, "iba.shared_labels": True}
        datasets.append({**_entry(ds), "variants": variants})
    return {
        "name": "E26_shared_labels",
        "stage": "development",
        "question": "Can one formula set serve every label? Multilabel with the E18 recipe, with and without the "
        "bee-colony search: one formula set per label (binary relevance) or one shared by all labels, each label with "
        "its own weights on the shared statements; size, stability and accuracy.",
        "base": BASE,
        "datasets": datasets,
    }


# ---------------------------------------------------------------------------------------------------- confirmation
def _dev(name: str) -> pd.DataFrame:
    df = pd.read_csv(DOCS / f"{name}_development.csv")
    df["family"] = df.variant.str.split(".").str[0]
    df["setting"] = df.variant.str.split(".", n=1).str[1]
    return df


def _best(g: pd.DataFrame) -> str:
    """Setting with the best mean value over seeds; ties go to the setting used so far ('default', 'C1', ...)."""
    kind = g.task.iloc[0]
    m = g.groupby("setting").value.mean()
    m = m.sort_values(ascending=LOWER_IS_BETTER[kind])
    best = m.index[0]
    for d in ("default", "f6.raw.C1", "single", "per_label"):
        if d in m.index and abs(m[d] - m.iloc[0]) <= 1e-12:
            return d
    return best


def _confirm(dev_spec: dict, picks: dict[str, dict[str, str]], extra: dict[str, list[str]], name: str, q: str) -> dict:
    datasets = []
    for ds in dev_spec["datasets"]:
        variants = {}
        for v, ov in ds["variants"].items():
            f, sfx = _seeded(v)
            fam, setting = f.split(".", 1)
            keep = setting == picks.get(ds["id"], {}).get(fam) or setting in extra.get(ds["id"], extra.get("*", []))
            if keep:
                variants[v] = ov
        if variants:
            datasets.append({**{k: v for k, v in ds.items() if k != "variants"}, "variants": variants})
    return {
        "name": name,
        "stage": "confirmation",
        "question": q,
        "chosen_in_development": picks,
        "base": BASE,
        "datasets": datasets,
    }


def confirmation_specs() -> list[dict]:
    out = []
    for dev_name, defaults, q in (
        (
            "E23_estimator_tuning",
            ["default"],
            "E23 on the hold-out: each IBA set-up with the setting of its model on "
            "top chosen in development, next to the setting used so far.",
        ),
        (
            "E24_link_calibration",
            ["f6.raw.C1", "f2.raw.C1", "f6.temp.C1", "f6.raw.C0.1"],
            "E24 on the hold-out: the "
            "combination chosen in development, next to the old link and each remedy alone (floor 0.01, temperature, "
            "C = 0.1), named before the hold-out was used.",
        ),
        ("E25_consensus", ["single", "consensus"], "E25 on the hold-out: one formula against the consensus formula."),
        (
            "E26_shared_labels",
            ["per_label", "shared"],
            "E26 on the hold-out: one formula set per label against one shared formula set.",
        ),
    ):
        if not (DOCS / f"{dev_name}_development.csv").exists():
            continue
        dev = _dev(dev_name)
        picks = {ds: {fam: _best(g2) for fam, g2 in g.groupby("family")} for ds, g in dev.groupby("dataset")}
        spec = yaml.safe_load((EXP / f"{dev_name}.yaml").read_text())
        out.append(_confirm(spec, picks, {"*": defaults}, f"{dev_name}_confirmation", q))
    return out


def main() -> None:
    stage = sys.argv[1] if len(sys.argv) > 1 else "development"
    specs = [e23(), e24(), e25(), e26()] if stage == "development" else confirmation_specs()
    for spec in specs:
        if len(sys.argv) > 2 and not any(spec["name"].startswith(x) for x in sys.argv[2].split(",")):
            continue
        out = EXP / f"{spec['name']}.yaml"
        out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
        print(out.name, sum(len(d["variants"]) for d in spec["datasets"]), "studies")


if __name__ == "__main__":
    main()
