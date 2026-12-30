"""E46: planet candidate or false positive, on NASA's Kepler Objects of Interest (Q1-Q17 DR25), with recipe-v1.

The plan, with every column left out and why, is docs/results/E46_KEPLER_PLAN.md. The table comes from the NASA
Exoplanet Archive (table q1_q17_dr25_koi, DOI 10.26133/NEA5):

    https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+q1_q17_dr25_koi&format=csv

    python scripts/e46_kepler.py prepare RAW_CSV PREPARED_DIR      # the inputs, stars in seeded random order
    python scripts/e46_kepler.py spec                              # experiments/E46_kepler.yaml (development)
    IBALAB_EXPANSION=PREPARED_DIR python -m ibalab.experiments run experiments/E46_kepler.yaml --root RESULTS
    python scripts/e46_kepler.py freeze RESULTS                    # the check with the test columns, and the hold-out
    python scripts/e46_kepler.py report RESULTS PREPARED_DIR RAW_CSV OUT_CSV     # hold-out table, resampling stars
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
SEED = 712279371  # expansion/rules.yaml
MODELS = ("linear", "lasso", "ebm", "lightgbm")

# archive column -> (name in the formulas, description); koi_smet left out by the amendment in the plan
INPUTS = {
    "koi_period": ("orbital_period", "days between transits"),
    "koi_duration": ("transit_duration", "length of a transit, hours"),
    "koi_depth": ("transit_depth", "light lost at mid-transit, parts per million"),
    "koi_num_transits": ("n_transits", "number of transits expected in the data"),
    "koi_max_mult_ev": ("detection_strength", "multiple-event statistic: how strongly the search found the signal"),
    "koi_model_snr": ("transit_snr", "transit depth over its noise"),
    "koi_tce_plnt_num": ("detection_order", "1 = the first signal the search found on this star"),
    "koi_quarters": ("quarters_searched", "number of Kepler quarters searched for this star"),
    "koi_prad": ("planet_radius", "fitted radius, Earth radii"),
    "koi_sma": ("orbit_size", "semi-major axis, astronomical units"),
    "koi_dor": ("orbit_over_star_radius", "distance to the star over the star's radius, from the fit"),
    "koi_teq": ("planet_temperature", "equilibrium temperature, kelvin"),
    "koi_insol": ("starlight_received", "insolation, Earth = 1"),
    "koi_srho": ("fitted_star_density", "stellar density implied by the transit, g/cm3"),
    "koi_steff": ("star_temperature", "kelvin"),
    "koi_slogg": ("star_gravity", "log10 cm/s2"),
    "koi_srad": ("star_radius", "solar radii"),
    "koi_smass": ("star_mass", "solar masses"),
    "koi_kepmag": ("magnitude_kepler", "Kepler band; a higher magnitude is a fainter star"),
    **{f"koi_{b}mag": (f"magnitude_{b}", f"{b} band") for b in "grizjhk"},
}
# measurements that a test of the Robovetter (NASA's rule that sets the label) reads directly
TESTED = {
    "koi_ror": ("radius_ratio", "planet radius over star radius (V-shape test)"),
    "koi_impact": ("impact_parameter", "how far from the star's centre the transit passes (V-shape test)"),
    "koi_incl": ("inclination", "gives the impact parameter back"),
    "koi_max_sngle_ev": ("strongest_single_event", "single-event statistic (single-event test)"),
    "koi_bin_oedp_sig": ("odd_even_agreement", "odd and even transits equally deep (odd-even test)"),
    "koi_fwm_stat_sig": ("centroid_agreement", "flux-weighted centroid does not move"),
    "koi_fwm_srao": ("centroid_fw_ra", "flux-weighted offset"),
    "koi_fwm_sdeco": ("centroid_fw_dec", "flux-weighted offset"),
    "koi_fwm_prao": ("centroid_shift_ra", "flux-weighted shift in transit"),
    "koi_fwm_pdeco": ("centroid_shift_dec", "flux-weighted shift in transit"),
    "koi_dicco_mra": ("centroid_oot_ra", "difference-image offset"),
    "koi_dicco_mdec": ("centroid_oot_dec", "difference-image offset"),
    "koi_dicco_msky": ("centroid_oot_distance", "difference-image offset from the out-of-transit image"),
    "koi_dikco_mra": ("centroid_kic_ra", "difference-image offset"),
    "koi_dikco_mdec": ("centroid_kic_dec", "difference-image offset"),
    "koi_dikco_msky": ("centroid_kic_distance", "difference-image offset from the catalogue position"),
}
SETS = {"kepler": INPUTS, "kepler_with_tests": INPUTS | TESTED}


def prepare(raw: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(raw, low_memory=False, dtype={"koi_quarters": str})
    if set(df["koi_pdisposition"]) != {"CANDIDATE", "FALSE POSITIVE"} or df["koi_delivname"].nunique() != 1:
        raise ValueError("not the uniform DR25 table")
    df["koi_quarters"] = df["koi_quarters"].str.count("1")
    stars = np.sort(df["kepid"].unique())
    rank = dict(zip(np.random.default_rng(SEED).permutation(stars), range(len(stars)), strict=True))
    df = df.iloc[np.lexsort((df["kepoi_name"].to_numpy(str), df["kepid"].map(rank).to_numpy()))]
    for name, cols in SETS.items():
        d = df[list(cols)].astype(float).rename(columns={c: n for c, (n, _) in cols.items()}).reset_index(drop=True)
        inputs = list(d.columns)
        d["__group"] = df["kepid"].astype(str).to_numpy()
        d["__y"] = (df["koi_pdisposition"] == "CANDIDATE").astype(float).to_numpy()
        d.to_parquet(out / f"{name}.parquet", index=False)
        meta = {
            "name": name, "title": "Kepler Objects of Interest, Q1-Q17 DR25", "kind": "binary", "pool": "E46",
            "inputs": inputs, "categorical": [], "time_series": False, "grouped": True,
            "source": "NASA Exoplanet Archive",
            "url": "https://doi.org/10.26133/NEA5", "descriptions": {n: t for n, t in cols.values()},
            "sha256": hashlib.sha256(raw.read_bytes()).hexdigest(),
        }  # fmt: skip
        (out / f"{name}.json").write_text(json.dumps(meta, indent=1))
        print(name, d.shape, "candidates", int(d["__y"].sum()), "stars", d["__group"].nunique())


def _generator():
    s = importlib.util.spec_from_file_location("mk", ROOT / "scripts" / "make_expansion_development.py")
    mk = importlib.util.module_from_spec(s)
    s.loader.exec_module(mk)
    return mk


def _dataset(name: str, variants: dict) -> dict:
    data = {"source": "expansion", "params": {"dataset": name}}
    return {"id": name, "data": data, "task": {"kind": "binary"}, "variants": variants}


def _write(name: str, stage: str, question: str, datasets: list[dict]) -> None:
    spec = {"name": name, "stage": stage, "question": question, "base": _generator().BASE, "datasets": datasets}
    out = ROOT / "experiments" / f"{name}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


def spec() -> None:
    mk = _generator()
    v = mk.variants("binary", mk.AUTO_GROUPS, False, {})
    v = {k: x for k, x in v.items() if k.split(".")[0] in ("iba", *MODELS)}
    _write("E46_kepler", "development", "Planet candidate or false positive (Kepler DR25): recipe-v1's grid and the "
           "comparison models' grids on the development stars.", [_dataset("kepler", v)])  # fmt: skip


def freeze(results: Path) -> None:
    s = importlib.util.spec_from_file_location("mh", ROOT / "scripts" / "make_confirmation_holdout.py")
    mh = importlib.util.module_from_spec(s)
    s.loader.exec_module(mh)
    ds = yaml.safe_load((ROOT / "experiments" / "E46_kepler.yaml").read_text())["datasets"][0]
    done = len(list((results / "E46_kepler" / "development" / "kepler").glob("*.json")))
    if done != len(ds["variants"]):
        raise SystemExit(f"{done} of {len(ds['variants'])} development studies are done")
    ch = mh.chosen(results / "E46_kepler" / "development", ds)
    print(ch)
    v = {k: ds["variants"][k] for k in ch.values()}
    _write("E46_kepler_with_tests", "development", "The same settings when the models may also read the measurements "
           "that NASA's tests use.", [_dataset("kepler_with_tests", v)])  # fmt: skip
    _write("E46_kepler_holdout", "confirmation", "Each model's setting chosen on the development stars, fitted on all "
           "of them and scored once on the held-out stars.", [_dataset("kepler", v)])  # fmt: skip


def _table(d: Path, name: str, prepared: Path) -> pd.DataFrame:
    """Per-signal probabilities (from the stored log losses), the label and the star, one column per model."""
    f = pd.read_parquet(prepared / f"{name}.parquet")
    out = {}
    for p in sorted(d.glob("*.parquet")):
        r = pd.read_parquet(p).set_index("row")["loss"]
        y = f["__y"].to_numpy()[r.index]
        out[p.name.split(".")[0]] = pd.Series(np.where(y == 1, np.exp(-r), 1 - np.exp(-r)), index=r.index)
    t = pd.DataFrame(out)
    return t.assign(__y=f["__y"].to_numpy()[t.index], __group=f["__group"].to_numpy()[t.index])


def _loss(y: np.ndarray, p: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -np.log(np.where(y == 1, p, 1 - p))


def report(results: Path, prepared: Path, raw: Path, out: Path) -> None:
    from sklearn import metrics as M

    t = _table(results / "E46_kepler_holdout" / "confirmation" / "kepler", "kepler", prepared)
    y, star = t["__y"].to_numpy(), pd.factorize(t["__group"])[0]
    loss = {m: _loss(y, t[m].to_numpy()) for m in ("iba", *MODELS)}
    # signals later confirmed as planets, in the prepared table's row order
    df = pd.read_csv(raw, low_memory=False).set_index("kepoi_name")
    f = pd.read_parquet(prepared / "kepler.parquet")
    key = {(str(k), p): d for k, p, d in zip(df["kepid"], df["koi_period"], df["koi_disposition"], strict=True)}
    disp = np.array([key[(g, p)] for g, p in zip(f["__group"], f["orbital_period"], strict=True)])[t.index]
    w = np.random.default_rng(SEED).multinomial(star.max() + 1, np.full(star.max() + 1, 1 / (star.max() + 1)), 10_000)
    size = np.bincount(star)
    rows = []
    for m, lo in loss.items():
        p = t[m].to_numpy()
        diff = (w @ np.bincount(star, loss["iba"] - lo)) / (w @ size)
        rows.append({
            "model": m, "log_loss": lo.mean(), "iba_minus_model": loss["iba"].mean() - lo.mean(),
            "low": np.quantile(diff, 0.025), "high": np.quantile(diff, 0.975), "roc_auc": M.roc_auc_score(y, p),
            "average_precision": M.average_precision_score(y, p), "accuracy": np.mean((p > 0.5) == (y == 1)),
            "brier": np.mean((p - y) ** 2), "confirmed_called_candidate": np.mean(p[disp == "CONFIRMED"] > 0.5),
        })  # fmt: skip
    res = pd.DataFrame(rows).round(4)
    res.to_csv(out, index=False)
    print(res.to_string(), "\nconfirmed in the hold-out:", int((disp == "CONFIRMED").sum()), "signals:", len(t))


if __name__ == "__main__":
    mode, *a = sys.argv[1:]
    {"prepare": prepare, "spec": spec, "freeze": freeze, "report": report}[mode](*map(Path, a))
