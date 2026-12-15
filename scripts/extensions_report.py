"""Summary of E23-E26 (``scripts/make_extensions.py``): what changed on the development splits and on the hold-out.

    python scripts/extensions_report.py --root results     # docs/results/EXTENSIONS.md and EXTENSIONS_*.csv

* E23: per task and family, the development value of every setting of the model on top, the chosen setting, and
  the hold-out value of the setting used so far against the chosen one.
* E24: per dataset, the development value of every floor x calibration x C, and the hold-out value of the old link,
  each remedy alone and the combination chosen in development.
* E25 and E26: size, stability of the literals (and of the inputs behind them) across development splits and across
  search seeds, the development value and the hold-out value, one formula against the consensus (E25) and one
  formula set per label against one shared (E26). Stability is measured as in E17.
"""

from __future__ import annotations

import argparse
import itertools
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.experiments import load_spec, summarise

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from interpretability import inputs_of, jaccard, literal_set  # noqa: E402

LOWER = {"regression": True, "binary": True, "multiclass": True, "anomaly": False, "multilabel": True}
METRIC = {"rmse": "RMSE", "log_loss": "log loss", "pr_auc": "PR-AUC"}


def _load(name: str, root: str) -> pd.DataFrame:
    path = ROOT / "experiments" / f"{name}.yaml"
    if not path.exists():
        return pd.DataFrame()
    df = summarise(load_spec(path), root)
    if df.empty:
        return df
    df["family"] = df.variant.str.split(".").str[0]
    df["setting"] = df.variant.str.split(".", n=1).str[1]
    return df


def _fmt(x: float) -> str:
    if x is None or not np.isfinite(x):
        return ""
    return f"{x:.4f}" if abs(x) < 10 else f"{x:.3f}"


def _gap(new: float, old: float, kind: str) -> float:
    """Relative change, + = better."""
    if not (np.isfinite(new) and np.isfinite(old)) or old == 0:
        return np.nan
    return (old - new) / abs(old) if LOWER[kind] else (new - old) / abs(old)


EXTRA: list[str] = []  # csv files of stability measured on another machine (records copied without formulas)


def stability(df: pd.DataFrame) -> pd.DataFrame:
    """Per dataset, family and setting: size, literal and input stability across splits and seeds."""
    rows = []
    for (ds, fam, setting), g in df.groupby(["dataset", "family", "setting"]):
        per_seed = []
        for _, r in g.sort_values("seed", na_position="first").iterrows():
            per_seed.append([literal_set(s) for s in r["_splits"]])
        split_j = [
            np.mean([jaccard(a, b) for a, b in itertools.combinations(sets, 2)]) for sets in per_seed if len(sets) > 1
        ]
        input_j = [
            np.mean(
                [
                    jaccard(inputs_of(sorted(a), "iba"), inputs_of(sorted(b), "iba"))
                    for a, b in itertools.combinations(sets, 2)
                ]
            )
            for sets in per_seed
            if len(sets) > 1
        ]
        seed_j = (
            np.mean(
                [
                    jaccard(a[i], b[i])
                    for a, b in itertools.combinations(per_seed, 2)
                    for i in range(min(len(a), len(b)))
                ]
            )
            if len(per_seed) > 1
            else np.nan
        )
        rows.append(
            {
                "dataset": ds,
                "family": fam,
                "setting": setting,
                "task": g.task.iloc[0],
                "value": g.value.mean(),
                "size": np.mean([len(s) for sets in per_seed for s in sets]),
                "stability_splits": np.mean(split_j) if split_j else np.nan,
                "stability_inputs": np.mean(input_j) if input_j else np.nan,
                "stability_seeds": seed_j,
            }
        )
    out = pd.DataFrame(rows)
    for path in EXTRA:
        ex = pd.read_csv(path)
        for r in ex.itertuples():
            hit = (out.dataset == r.dataset) & (out.family == r.family) & (out.setting == r.setting)
            for k in ("size", "stability_splits", "stability_inputs", "stability_seeds"):
                out.loc[hit, k] = getattr(r, k)
    return out


def e23(root: str) -> tuple[list[str], pd.DataFrame]:
    dev, conf = _load("E23_estimator_tuning", root), _load("E23_estimator_tuning_confirmation", root)
    if dev.empty:
        return [], pd.DataFrame()
    rows = []
    for (ds, fam), g in dev.groupby(["dataset", "family"]):
        kind = g.task.iloc[0]
        m = g.groupby("setting").value.mean().sort_values(ascending=LOWER[kind])
        pick = m.index[0] if abs(m.iloc[0] - m.get("default", np.nan)) > 1e-12 else "default"
        c = conf[(conf.dataset == ds) & (conf.family == fam)] if not conf.empty else pd.DataFrame()
        old = c[c.setting == "default"].value.mean() if not c.empty else np.nan
        new = c[c.setting == pick].value.mean() if not c.empty else np.nan
        rows.append(
            {
                "dataset": ds,
                "family": fam,
                "task": kind,
                "metric": g.primary.iloc[0],
                "settings": len(m),
                "dev_default": m.get("default", np.nan),
                "dev_best": m.iloc[0],
                "chosen": pick,
                "dev_gain": _gap(m.iloc[0], m.get("default", np.nan), kind),
                "holdout_default": old,
                "holdout_chosen": new,
                "holdout_gain": _gap(new, old, kind),
            }
        )
    t = pd.DataFrame(rows)
    lines = [
        "## E23: the model on top, tuned",
        "",
        "The confirmed IBA set-ups (E12, and E21 for PSM) with the comparison models' E19 grids for the model on "
        "top: C in {0.1, 1, 10} for the logistic regression, the eight LightGBM or XGBoost settings plus the "
        "defaults. Ridge regression picks its own penalty in every fit (13 values, internal cross-validation), for "
        "IBA and the raw linear model alike, so the regression set-ups with a linear model on top are not in the "
        "grid. Chosen on the development splits (mean over seeds), run once on the hold-out. Gain: + = better than "
        "the setting used so far.",
        "",
        "| task | set-up | metric | settings | development: so far → best | chosen | hold-out: so far → chosen "
        "| gain |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in t.itertuples():
        lines.append(
            f"| {r.dataset} | {r.family} | {METRIC.get(r.metric, r.metric)} | {r.settings} | {_fmt(r.dev_default)} → "
            f"{_fmt(r.dev_best)} | {r.chosen} | {_fmt(r.holdout_default)} → {_fmt(r.holdout_chosen)} | "
            f"{'' if not np.isfinite(r.holdout_gain) else f'{100 * r.holdout_gain:+.1f} %'} |"
        )
    return lines, t


def e24(root: str) -> tuple[list[str], pd.DataFrame]:
    dev, conf = _load("E24_link_calibration", root), _load("E24_link_calibration_confirmation", root)
    if dev.empty:
        return [], pd.DataFrame()
    named = {
        "f6.raw.C1": "as before (floor 1e-6, no calibration, C = 1)",
        "f2.raw.C1": "floor 0.01",
        "f6.temp.C1": "temperature",
        "f6.raw.C0.1": "C = 0.1",
    }
    lines = [
        "## E24: bounding and calibrating the log link",
        "",
        "Per-class formulas with 'about' statements and the log link: a floor on each statement's degree before the "
        "logarithm (1e-6 as before, 1e-3, 0.01, 0.05) x a temperature fitted on out-of-fold predictions inside the "
        "training rows (whole people held out on DSADS) x the logistic penalty C (0.1, 1, 10): 24 combinations on the "
        "development splits. On the hold-out: the old link, each remedy alone, and the combination chosen in "
        "development (Dry Bean is a second dataset with a recipe fixed in advance; it is here as a check, not to be "
        "tuned). Log loss, lower is better; accuracy in brackets.",
        "",
    ]
    rows = []
    for ds, g in dev.groupby("dataset"):
        m = g.groupby("setting").value.mean().sort_values()
        pick = m.index[0]
        best3 = ", ".join(f"{k} {_fmt(v)}" for k, v in m.head(3).items())
        c = conf[conf.dataset == ds] if not conf.empty else pd.DataFrame()
        cells = []
        for s, label in [*named.items(), (pick, f"chosen ({pick})")]:
            dv = m.get(s, np.nan)
            hv = c[c.setting == s] if not c.empty else pd.DataFrame()
            hval = hv.value.mean() if len(hv) else np.nan
            acc = hv.m_accuracy.mean() if len(hv) and "m_accuracy" in hv else np.nan
            cells.append((label, dv, hval, acc))
            rows.append(
                {"dataset": ds, "setting": s, "label": label, "dev": dv, "holdout": hval, "holdout_accuracy": acc}
            )
        lines += [
            f"**{ds}** (development, best three: {best3})",
            "",
            "| variant | development | hold-out |",
            "|---|---|---|",
        ]
        for label, dv, hval, acc in cells:
            lines.append(
                f"| {label} | {_fmt(dv)} | {_fmt(hval)}{f' ({100 * acc:.1f} %)' if np.isfinite(acc) else ''} |"
            )
        lines.append("")
    return lines, pd.DataFrame(rows)


def _pair_table(name: str, a: str, b: str, root: str, title: str, intro: str) -> tuple[list[str], pd.DataFrame]:
    dev, conf = _load(name, root), _load(f"{name}_confirmation", root)
    if dev.empty:
        return [], pd.DataFrame()
    st = stability(dev)
    rows = []
    for (ds, fam), g in st.groupby(["dataset", "family"]):
        ra, rb = g[g.setting == a], g[g.setting == b]
        if ra.empty or rb.empty:
            continue
        kind = ra.task.iloc[0]
        ca = conf[(conf.dataset == ds) & (conf.family == fam) & (conf.setting == a)] if not conf.empty else conf
        cb = conf[(conf.dataset == ds) & (conf.family == fam) & (conf.setting == b)] if not conf.empty else conf
        rows.append(
            {
                "dataset": ds,
                "family": fam,
                "task": kind,
                **{
                    f"{k}_{a}": ra[k].iloc[0]
                    for k in ("size", "stability_splits", "stability_inputs", "stability_seeds", "value")
                },
                **{
                    f"{k}_{b}": rb[k].iloc[0]
                    for k in ("size", "stability_splits", "stability_inputs", "stability_seeds", "value")
                },
                f"holdout_{a}": ca.value.mean() if len(ca) else np.nan,
                f"holdout_{b}": cb.value.mean() if len(cb) else np.nan,
            }
        )
    t = pd.DataFrame(rows)
    lines = [
        f"## {title}",
        "",
        intro,
        "",
        "| task | size | literal stability, splits | seeds | input stability | development | hold-out |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in t.to_dict("records"):

        def pair(k, f=_fmt, r=r):
            return f"{f(r[f'{k}_{a}'])} → {f(r[f'{k}_{b}'])}"

        def two(x):
            return "" if not np.isfinite(x) else f"{x:.2f}"

        def one(x):
            return "" if not np.isfinite(x) else f"{x:.0f}"

        lines.append(
            f"| {r['dataset']}{'' if r['family'] in ('readable', 'recipe') else ' ' + r['family']} | "
            f"{pair('size', one)} | "
            f"{pair('stability_splits', two)} | {pair('stability_seeds', two)} | {pair('stability_inputs', two)} | "
            f"{pair('value')} | {_fmt(r[f'holdout_{a}'])} → {_fmt(r[f'holdout_{b}'])} |"
        )
    if not t.empty:
        med = lambda k: t[k].median()  # noqa: E731
        lines += [
            "",
            f"Medians: size {med(f'size_{a}'):.0f} → {med(f'size_{b}'):.0f} literals, literal stability across splits "
            f"{med(f'stability_splits_{a}'):.2f} → {med(f'stability_splits_{b}'):.2f}, input stability "
            f"{med(f'stability_inputs_{a}'):.2f} → {med(f'stability_inputs_{b}'):.2f}.",
        ]
    return lines, t


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results")
    ap.add_argument("--extra-stability", nargs="*", default=[], help="stability measured elsewhere (csv)")
    a = ap.parse_args(argv)
    EXTRA.extend(a.extra_stability)
    out = ROOT / "docs" / "results"
    lines = [
        "# E23-E26: the model on top tuned, the log link bounded, consensus formulas, formulas shared across labels",
        "",
        "Written by `scripts/extensions_report.py` from the result files; specs by `scripts/make_extensions.py`. "
        "Every choice was made on the development splits; the hold-out was used once per set-up.",
        "",
    ]
    l23, t23 = e23(a.root)
    l24, t24 = e24(a.root)
    l25, t25 = _pair_table(
        "E25_consensus",
        "single",
        "consensus",
        a.root,
        "E25: consensus formulas",
        "Each readable set-up with its formula chosen once on all training rows (→ left) or as the vote of formulas "
        "chosen on five parts of the training rows, each leaving a fifth out (whole blocks and periods), keeping the "
        "literals chosen on at least three (→ right). Stability: mean Jaccard similarity of the literal sets (and of "
        "the inputs behind them) between development splits, and between search seeds on the same split.",
    )
    l26, t26 = _pair_table(
        "E26_shared_labels",
        "per_label",
        "shared",
        a.root,
        "E26: formulas shared across labels",
        "Multilabel with the E18 recipe: one formula set per label (→ left) or one formula set shared by every label, "
        "each label with its own weights (→ right); without search (recipe) and with the bee-colony search (three "
        "seeds). Log loss, lower is better.",
    )
    for part in (l23, l24, l25, l26):
        lines += part + [""]
    (out / "EXTENSIONS.md").write_text("\n".join(lines))
    for name, t in (("E23", t23), ("E24", t24), ("E25", t25), ("E26", t26)):
        if not t.empty:
            t.to_csv(out / f"EXTENSIONS_{name}.csv", index=False)
    print(out / "EXTENSIONS.md")


if __name__ == "__main__":
    main()
