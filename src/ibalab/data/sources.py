"""Public datasets, each turned into a :class:`Frame` with expert feature groups.

| name | domain | tasks | protocol |
|---|---|---|---|
| ``ett`` | energy: transformer, hourly 2016-18 | regression (6-h oil temp. change), binary | walk-forward |
| ``jena`` | weather: Jena station, hourly 2009-16 | regression (6-h temp. change), binary (frost) | walk-forward |
| ``skab`` | industry: Skoltech pump/valve testbed, 1 Hz | anomaly | by experiment |
| ``occupancy`` | buildings: office room sensors, per minute | binary (occupied) | two fixed test periods |
| ``crop`` | agriculture: soil and climate per field | multiclass (22 crops, balanced) | stratified CV |
| ``skippd`` | energy, multimodal: sky images + weather + PV | regression (PV 15 min ahead) | by day |
| ``dsads`` | sport, multimodal: 5 body-worn IMUs | multiclass (19 activities, balanced) | unseen people |

Second datasets per domain (``ett2``, ``beijing``, ``smd``, ``psm``, ``appliances``, ``drybean``), finance with text
(``stocknet``), the multilabel benchmarks (``emotions``, ``yeast``) and the matched pairs of the transfer study
(``ettm``, ``beijing`` with ``site``, ``smd`` with ``machine``, ``skab`` with ``subset``) follow below, then NASA's
simulated jet engines (``cmapss``), a time-to-event task by engine.

Raw files are downloaded on first use and cached in ``~/.cache/ibalab`` (``IBALAB_CACHE``).
The two multimodal frames are pre-computed (see ``scripts/build_multimodal.py``) and ship with
the package, because their embeddings come from models trained in sister projects.
"""

from __future__ import annotations

import os
import urllib.request
from collections.abc import Callable
from importlib import resources
from pathlib import Path

import numpy as np
import pandas as pd

from .frame import Frame, encode_categoricals

SOURCES: dict[str, Callable[..., Frame]] = {}


def register(name: str):
    def deco(fn):
        SOURCES[name] = fn
        return fn

    return deco


def load(name: str, **params) -> Frame:
    if name not in SOURCES:
        raise KeyError(f"unknown source {name!r}; choose from {sorted(SOURCES)}")
    return SOURCES[name](**params).check()


def cache_dir() -> Path:
    path = Path(os.environ.get("IBALAB_CACHE", Path.home() / ".cache" / "ibalab"))
    path.mkdir(parents=True, exist_ok=True)
    return path


def fetch(url: str, name: str | None = None) -> Path:
    target = cache_dir() / (name or url.rsplit("/", 1)[-1])
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_suffix(target.suffix + f".{os.getpid()}.part")  # parallel runs may fetch at once
        with urllib.request.urlopen(url, timeout=300) as r, open(tmp, "wb") as fh:  # noqa: S310
            fh.write(r.read())
        if tmp.read_bytes()[:40].startswith(b"version https://git-lfs"):
            tmp.unlink()
            raise RuntimeError(f"{url} is a Git LFS pointer, not the data file")
        tmp.replace(target)
    return target


def calendar(index: pd.DatetimeIndex, prefix: str = "") -> pd.DataFrame:
    """Hour-of-day and day-of-year as sine/cosine pairs."""
    hour = index.hour + index.minute / 60
    doy = index.dayofyear
    return pd.DataFrame(
        {
            f"{prefix}hour_sin": np.sin(2 * np.pi * hour / 24),
            f"{prefix}hour_cos": np.cos(2 * np.pi * hour / 24),
            f"{prefix}season_sin": np.sin(2 * np.pi * doy / 365.25),
            f"{prefix}season_cos": np.cos(2 * np.pi * doy / 365.25),
        },
        index=index,
    )


CAL = ["hour_sin", "hour_cos", "season_sin", "season_cos"]
CAL_DESC = {
    "hour_sin": "time of day (sine)",
    "hour_cos": "time of day (cosine)",
    "season_sin": "time of year (sine)",
    "season_cos": "time of year (cosine)",
}


# --------------------------------------------------------------------------- A. ETTh1
@register("ett")
def ett(horizon_hours: int = 6, station: str = "ETTh1", steps_per_hour: int = 1) -> Frame:
    """ETTh1 electricity transformer, hourly: oil-temperature change over the next hours.

    ``steps_per_hour`` is 1 for the hourly files (ETTh1, ETTh2) and 4 for the 15-minute files (ETTm1, ETTm2)."""
    path = fetch(
        f"https://raw.githubusercontent.com/zhouhaoyi/ETDataset/main/ETT-small/{station}.csv", f"{station}.csv"
    )
    raw = pd.read_csv(path, parse_dates=["date"]).set_index("date")
    return _ett_frame(raw, horizon_hours, station, steps_per_hour)


def _ett_frame(raw: pd.DataFrame, horizon_hours: int, station: str, steps_per_hour: int = 1) -> Frame:
    steps = horizon_hours * steps_per_hour
    df = pd.concat([raw, calendar(raw.index)], axis=1)
    future = df["OT"].shift(-steps)
    df["OT_change"] = future - df["OT"]
    df["no_change"] = 0.0
    df = df.iloc[:-steps].reset_index()
    loads = ["HUFL", "HULL", "MUFL", "MULL", "LUFL", "LULL"]
    return Frame(
        df=df,
        features=loads + ["OT"] + CAL,
        targets={"regression": "OT_change", "binary": "OT_change"},
        groups={
            "high_voltage_load": ["HUFL", "HULL"],
            "middle_voltage_load": ["MUFL", "MULL"],
            "low_voltage_load": ["LUFL", "LULL"],
            "oil_temperature": ["OT"],
            "calendar": CAL,
        },
        label_span=steps,
        descriptions={
            "HUFL": "high-voltage useful load",
            "HULL": "high-voltage useless load",
            "MUFL": "middle-voltage useful load",
            "MULL": "middle-voltage useless load",
            "LUFL": "low-voltage useful load",
            "LULL": "low-voltage useless load",
            "OT": "transformer oil temperature now",
            "OT_change": f"change of the oil temperature over the next {horizon_hours} h",
            **CAL_DESC,
        },
        meta={
            "title": f"{station} electricity transformer (Zhou et al., AAAI 2021)",
            "licence": "CC BY-ND 4.0",
            "naive_regression": "no_change",
            "url": "https://github.com/zhouhaoyi/ETDataset",
            "horizon": f"{horizon_hours} hours",
            "steps_per_hour": str(steps_per_hour),
        },
    )


# --------------------------------------------------------------------------- B. Jena climate
@register("jena")
def jena(horizon_hours: int = 24, change_hours: int = 6) -> Frame:
    """Jena weather station, hourly: temperature change in the next hours (regression), frost within a day (binary)."""
    path = fetch(
        "https://huggingface.co/datasets/sayanroy058/Jena-Climate/resolve/main/jena_climate_2009_2016.csv",
        "jena_climate_2009_2016.csv",
    )
    raw = pd.read_csv(path)
    raw.index = pd.to_datetime(raw.pop("Date Time"), format="%d.%m.%Y %H:%M:%S")
    raw = raw[~raw.index.duplicated()].sort_index()
    for c in ("wv (m/s)", "max. wv (m/s)"):
        raw.loc[raw[c] < 0, c] = 0.0  # sensor error code -9999
    rad = np.radians(raw.pop("wd (deg)"))
    raw["wind_x"], raw["wind_y"] = raw["wv (m/s)"] * np.cos(rad), raw["wv (m/s)"] * np.sin(rad)
    hourly = raw.resample("1h").mean().interpolate(limit=3).dropna()
    hourly = hourly.asfreq("1h").interpolate(limit=6).dropna()
    rename = {
        "p (mbar)": "pressure",
        "T (degC)": "T",
        "Tpot (K)": "T_potential",
        "Tdew (degC)": "dew_point",
        "rh (%)": "rel_humidity",
        "VPmax (mbar)": "vp_max",
        "VPact (mbar)": "vp_actual",
        "VPdef (mbar)": "vp_deficit",
        "sh (g/kg)": "specific_humidity",
        "H2OC (mmol/mol)": "h2o_conc",
        "rho (g/m**3)": "air_density",
        "wv (m/s)": "wind_speed",
        "max. wv (m/s)": "wind_gust",
    }
    hourly = hourly.rename(columns=rename)
    df = pd.concat([hourly, calendar(hourly.index)], axis=1)
    fut = df["T"][::-1].rolling(horizon_hours, min_periods=horizon_hours).min()[::-1].shift(-1)
    df["T_change"] = df["T"].shift(-change_hours) - df["T"]
    df["no_change"] = 0.0
    df["frost_next_24h"] = (fut < 0).astype(float).where(fut.notna())
    df = df.dropna(subset=["T_change", "frost_next_24h"]).reset_index(names="time")
    groups = {
        "pressure": ["pressure", "air_density"],
        "temperature": ["T", "T_potential", "dew_point"],
        "humidity": ["rel_humidity", "vp_max", "vp_actual", "vp_deficit", "specific_humidity", "h2o_conc"],
        "wind": ["wind_speed", "wind_gust", "wind_x", "wind_y"],
        "calendar": CAL,
    }
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"regression": "T_change", "binary": "frost_next_24h"},
        groups=groups,
        label_span=horizon_hours,
        descriptions={
            "pressure": "air pressure",
            "air_density": "air density",
            "T": "air temperature",
            "T_potential": "potential temperature",
            "dew_point": "dew point",
            "rel_humidity": "relative humidity",
            "vp_max": "saturation vapour pressure",
            "vp_actual": "vapour pressure",
            "vp_deficit": "vapour pressure deficit (dryness)",
            "specific_humidity": "specific humidity",
            "h2o_conc": "water vapour concentration",
            "wind_speed": "wind speed",
            "wind_gust": "maximum wind speed",
            "wind_x": "wind towards the east",
            "wind_y": "wind towards the north",
            "T_change": f"temperature change over the next {change_hours} h",
            "frost_next_24h": "frost (below 0 °C) within the next 24 h",
            **CAL_DESC,
        },
        meta={
            "title": "Jena Climate, Max Planck Institute for Biogeochemistry, 2009-2016",
            "naive_regression": "no_change",
            "licence": "free for research (MPI-BGC)",
            "url": "https://www.bgc-jena.mpg.de/wetter/",
        },
    )


# --------------------------------------------------------------------------- C. SKAB
SKAB_FILES = (
    [f"valve1/{i}.csv" for i in range(16)]
    + [f"valve2/{i}.csv" for i in range(4)]
    + [f"other/{i}.csv" for i in range(1, 15)]
)
# the three series of experiments on the testbed, each with its own fault types (the SKAB documentation)
SKAB_SUBSETS = {
    "valve1": "16 experiments: the valve at the outlet of the pump is partly closed",
    "valve2": "4 experiments: the valve at the inlet of the pump is partly closed",
    "other": "14 experiments: rotor imbalance, cavitation, a heated or drained tank, water hammer and others",
}


def skab_files(subset: str = "all") -> list[str]:
    """The SKAB experiment files of one series (``valve1``, ``valve2``, ``other``) or of ``all`` 34 experiments."""
    if subset != "all" and subset not in SKAB_SUBSETS:
        raise ValueError(f"skab subset {subset!r}; choose from {sorted(SKAB_SUBSETS)} or 'all'")
    return [f for f in SKAB_FILES if subset == "all" or f.startswith(subset + "/")]


@register("skab")
def skab(resample_seconds: int = 5, subset: str = "all") -> Frame:
    """SKAB water-pump testbed: anomaly labels from valve and rotor experiments.

    ``subset`` keeps one series of experiments (``valve1``, ``valve2`` or ``other``); the experiment ids stay those
    of the full dataset, so a hold-out is the last experiments of the series."""
    parts = []
    wanted = set(skab_files(subset))
    for k, f in enumerate(SKAB_FILES):
        if f not in wanted:
            continue
        path = fetch(f"https://raw.githubusercontent.com/waico/SKAB/master/data/{f}", "skab_" + f.replace("/", "_"))
        d = pd.read_csv(path, sep=";", parse_dates=["datetime"]).set_index("datetime").sort_index()
        if resample_seconds > 1:
            d = d.resample(f"{resample_seconds}s").mean().dropna()
            d["anomaly"] = (d["anomaly"] > 0.5).astype(float)
        d["experiment"] = k
        parts.append(d.reset_index())
    df = pd.concat(parts, ignore_index=True)
    df = df.rename(
        columns={
            "Accelerometer1RMS": "vibration_1",
            "Accelerometer2RMS": "vibration_2",
            "Current": "current",
            "Voltage": "voltage",
            "Temperature": "temperature",
            "Thermocouple": "thermocouple",
            "Pressure": "pressure",
            "Volume Flow RateRMS": "flow_rate",
        }
    )
    groups = {
        "vibration": ["vibration_1", "vibration_2"],
        "electrical": ["current", "voltage"],
        "thermal": ["temperature", "thermocouple"],
        "hydraulic": ["pressure", "flow_rate"],
    }
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"anomaly": "anomaly", "binary": "anomaly"},
        groups=groups,
        blocks=df["experiment"].to_numpy(),
        descriptions={
            "vibration_1": "vibration (accelerometer 1, RMS)",
            "vibration_2": "vibration (accelerometer 2, RMS)",
            "current": "motor current",
            "voltage": "motor voltage",
            "temperature": "motor temperature",
            "thermocouple": "fluid temperature",
            "pressure": "pump outlet pressure",
            "flow_rate": "fluid flow rate",
            "anomaly": "fault present",
        },
        meta={
            "title": "SKAB: Skoltech Anomaly Benchmark (Katser & Kozitsin, 2020)"
            + ("" if subset == "all" else f", {subset} experiments"),
            "licence": "GPL-3.0",
            "url": "https://github.com/waico/SKAB",
            "subset": subset,
        },
    )


# --------------------------------------------------------------------------- D. Occupancy
@register("occupancy")
def occupancy() -> Frame:
    """Office room occupancy from temperature, humidity, light and CO2 (UCI)."""
    base = "https://raw.githubusercontent.com/LuisM78/Occupancy-detection-data/master/"
    parts = []
    for name in ("datatraining.txt", "datatest.txt", "datatest2.txt"):
        d = pd.read_csv(fetch(base + name, "occupancy_" + name), parse_dates=["date"])
        d["part"] = name.split(".")[0]
        parts.append(d)
    df = pd.concat(parts, ignore_index=True).sort_values("date").reset_index(drop=True)
    df = pd.concat(
        [df, calendar(pd.DatetimeIndex(df["date"]))[["hour_sin", "hour_cos"]].reset_index(drop=True)], axis=1
    )
    df["weekday"] = (pd.DatetimeIndex(df["date"]).dayofweek < 5).astype(float)
    groups = {
        "thermal": ["Temperature", "Humidity", "HumidityRatio"],
        "light": ["Light"],
        "air": ["CO2"],
        "calendar": ["hour_sin", "hour_cos", "weekday"],
    }
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"binary": "Occupancy"},
        groups=groups,
        fixed_test={
            "test (door closed)": (df["part"] == "datatest").to_numpy(),
            "test 2 (door open)": (df["part"] == "datatest2").to_numpy(),
        },
        descriptions={
            "Temperature": "room temperature",
            "Humidity": "relative humidity",
            "HumidityRatio": "humidity ratio (kg water / kg air)",
            "Light": "illuminance (lux)",
            "CO2": "CO2 concentration (ppm)",
            "weekday": "working day",
            "hour_sin": "time of day (sine)",
            "hour_cos": "time of day (cosine)",
            "Occupancy": "room occupied",
        },
        meta={
            "title": "Occupancy detection (Candanedo & Feldheim, Energy and Buildings 2016)",
            "licence": "CC BY 4.0 (UCI)",
            "url": "https://github.com/LuisM78/Occupancy-detection-data",
        },
    )


# --------------------------------------------------------------------------- E. Crop
@register("crop")
def crop() -> Frame:
    """Crop recommendation from soil nutrients and climate (22 crops, balanced)."""
    path = fetch(
        "https://huggingface.co/datasets/randalakab/Crop-recommendation/resolve/main/crop_recommendation.csv",
        "crop_recommendation.csv",
    )
    df = pd.read_csv(path)
    groups = {"soil": ["N", "P", "K", "ph"], "climate": ["temperature", "humidity", "rainfall"]}
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"multiclass": "label"},
        groups=groups,
        time_series=False,
        descriptions={
            "N": "soil nitrogen",
            "P": "soil phosphorus",
            "K": "soil potassium",
            "ph": "soil pH",
            "temperature": "mean temperature",
            "humidity": "relative humidity",
            "rainfall": "rainfall",
            "label": "crop best suited",
        },
        meta={
            "title": "Crop recommendation dataset (Kaggle, A. Ingle), Hugging Face mirror",
            "licence": "unspecified on the mirror; used for research only",
            "url": "https://huggingface.co/datasets/randalakab/Crop-recommendation",
        },
    )


# --------------------------------------------------------------------------- F/G. pre-computed multimodal frames
def _asset(name: str) -> pd.DataFrame:
    ref = resources.files("ibalab.data").joinpath("assets", name)
    with resources.as_file(ref) as p:
        return pd.read_parquet(p)


@register("skippd")
def skippd() -> Frame:
    """SKIPP'D solar: 15-minute PV power from history, clear sky, weather forecast and sky-image embeddings."""
    df = _asset("skippd_multimodal.parquet")
    emb_cols = [c for c in df.columns if c.startswith("sky_emb_")]
    E = df[emb_cols].to_numpy(np.float32)
    df = df.drop(columns=emb_cols)
    df["smart_persistence"] = df["k_lag0"] * df["pv_clear_target"]
    groups = {
        "power_history": ["k_lag10", "k_lag5", "k_lag0", "k_trend", "pv_now"],
        "clear_sky": ["pv_clear_now", "pv_clear_target"],
        "sun": ["cos_zenith", "sin_azimuth", "cos_azimuth"],
        "weather_forecast": [
            "gfs_dswrf",
            "gfs_cloud_cover",
            "gfs_precipitable_water",
            "gfs_humidity",
            "gfs_temperature",
            "gfs_precipitation",
            "gfs_wind_u",
            "gfs_wind_v",
        ],
    }
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"regression": "pv_target"},
        groups=groups,
        embeddings={"sky_image": E},
        blocks=df["day_id"].to_numpy(),
        descriptions={
            "k_lag10": "clear-sky index 10 min ago",
            "k_lag5": "clear-sky index 5 min ago",
            "k_lag0": "clear-sky index now",
            "k_trend": "change of the clear-sky index over 10 min",
            "pv_now": "PV power now",
            "pv_clear_now": "clear-sky power now",
            "pv_clear_target": "clear-sky power in 15 min",
            "cos_zenith": "sun height",
            "sin_azimuth": "sun direction (east-west)",
            "cos_azimuth": "sun direction (north-south)",
            "gfs_dswrf": "forecast sunshine",
            "gfs_cloud_cover": "forecast cloud cover",
            "gfs_precipitable_water": "forecast water vapour",
            "gfs_humidity": "forecast humidity",
            "gfs_temperature": "forecast temperature",
            "gfs_precipitation": "forecast precipitation",
            "gfs_wind_u": "forecast wind east-west",
            "gfs_wind_v": "forecast wind north-south",
            "pv_target": "PV power in 15 min (kW)",
            "sky_image": "fish-eye sky camera image (embedding from a sky CNN)",
        },
        meta={
            "title": "SKIPP'D test days (Nie et al., Solar Energy 2023) with sky-image embeddings from skycast",
            "naive_regression": "smart_persistence",
            "licence": "CC BY 4.0",
            "url": "https://github.com/aleksa-r/skycast",
        },
    )


@register("dsads")
def dsads() -> Frame:
    """Daily and sports activities (19 classes) from body-worn IMUs, with motionprint embeddings."""
    df = _asset("dsads_multimodal.parquet")
    emb_cols = [c for c in df.columns if c.startswith("motion_code_")]
    E = df[emb_cols].to_numpy(np.float32)
    df = df.drop(columns=emb_cols)
    feats = [c for c in df.columns if c not in ("activity", "person", "segment")]
    groups: dict[str, list[str]] = {}
    for c in feats:
        unit, sensor = c.split("__")[0], c.split("__")[1]
        groups.setdefault(f"{unit}_{sensor}", []).append(c)
    return Frame(
        df=df,
        features=feats,
        targets={"multiclass": "activity"},
        groups=groups,
        embeddings={"motion_code": E},
        time_series=False,
        blocks=df["person"].to_numpy(),
        fixed_test={"people 7-8": (df["person"] >= 7).to_numpy()},
        descriptions={c: c.replace("__", " ").replace("_", " ") for c in feats}
        | {"motion_code": "16-number motion code of the right-arm sensor (motionprint VAE)"},
        meta={
            "title": "Daily and Sports Activities (Altun & Barshan, UCI) with motionprint codes",
            "licence": "CC BY 4.0",
            "url": "https://github.com/aleksa-r/motionprint",
        },
    )


# --------------------------------------------------------------------------- your own data
@register("csv")
def csv(
    path: str = "",
    target: str = "",
    kind: str = "regression",
    time_column: str | None = None,
    groups: dict[str, list[str]] | None = None,
    block_column: str | None = None,
    sep: str = ",",
    features: list[str] | None = None,
    target_as_feature: bool = False,
    descriptions: dict[str, str] | None = None,
    categorical: list[str] | str | None = None,
) -> Frame:
    """Your own CSV: numeric columns become features, one column is the target; groups by prefix or clustering.

    ``features`` limits the columns used; ``target_as_feature`` adds the target's current value as a feature
    (for forecasts with ``task.horizon`` > 0 only: for a same-time target it would leak the answer).
    ``categorical`` (a list of columns, or ``"auto"`` for every text column) turns categories into "x is c"
    attributes, one per frequent level; without it text columns are left out."""
    df = pd.read_csv(path, sep=sep)
    for c in df.columns:  # numbers written as text with a decimal comma or stray spaces
        if df[c].dtype == object and c not in {target, time_column, block_column}:
            conv = pd.to_numeric(df[c].astype(str).str.replace(",", ".").str.strip(), errors="coerce")
            if conv.notna().mean() > 0.95:
                df[c] = conv
    time_series = False
    if time_column:
        df[time_column] = pd.to_datetime(df[time_column])
        df = df.sort_values(time_column).reset_index(drop=True)
        time_series = True
    skip = {time_column, block_column} | (set() if target_as_feature else {target})
    units: dict[str, list[str]] = {}
    if categorical:
        cats = (
            categorical
            if isinstance(categorical, list)
            else [c for c in df.columns if c not in skip | {target} and not pd.api.types.is_numeric_dtype(df[c])]
        )
        if features is not None:
            cats = [c for c in cats if c in features]
        df, units, cat_desc = encode_categoricals(df, cats)
        descriptions = (descriptions or {}) | cat_desc
        if features is not None:
            features = [x for c in features for x in units.get(c, [c])]
    numeric = [c for c in df.columns if c not in skip and pd.api.types.is_numeric_dtype(df[c])]
    features = [c for c in (features or numeric) if c in numeric]
    if target_as_feature and target in numeric and target not in features:
        features.append(target)
    if groups is not None:
        groups = {g: [c for c in cols if c in features] for g, cols in groups.items()}
        groups = {g: cols for g, cols in groups.items() if cols}
    if groups is None:  # columns sharing a prefix before "_" form a group; the rest are singletons
        groups = {}
        unit_of = {x: u for u, cols in units.items() for x in cols}
        for c in features:
            groups.setdefault(unit_of[c] if c in unit_of else c.split("_")[0], []).append(c)
    return Frame(
        df=df,
        features=features,
        targets={kind: target},
        groups=groups,
        time_series=time_series,
        blocks=df[block_column].to_numpy() if block_column else None,
        descriptions=descriptions or {},
        meta={"title": Path(path).name.removeprefix("ibalab_")},
        units={u: [c for c in cols if c in features] for u, cols in units.items() if set(cols) & set(features)},
    )


# --------------------------------------------------------------------------- finance + text
@register("stocknet")
def stocknet(text: bool = True) -> Frame:
    """StockNet: next-day moves of 88 US stocks (2014-15) from prices and tweets with text embeddings."""
    df = _asset("stocknet_text.parquet")
    df["date"] = pd.to_datetime(df["date"])
    small = (df["move"] > -0.005) & (df["move"] < 0.0055)  # the paper drops these small moves
    df["up"] = (df["move"] > 0).astype(float).where(~small)
    df["abs_move"] = df["move"].abs()
    df["weekday"] = df["date"].dt.dayofweek.astype(float)
    df["naive_abs_move"] = df["vol_20d"] * np.sqrt(2 / np.pi)  # E|r| under a normal with the recent volatility
    groups = {
        "momentum": ["ret_1d", "ret_5d", "ret_20d"],
        "volatility": ["vol_5d", "vol_20d", "abs_ret_1d"],
        "volume": ["volume_vs_20d"],
        "market": ["market_ret_1d", "market_vol_20d"],
        "calendar": ["weekday"],
    }
    if text:
        groups["attention"] = ["tweets_1d", "tweets_5d"]
        groups["sentiment"] = ["share_positive", "share_negative"]
    emb = {}
    if text:
        for name in ("finbert", "bge"):
            cols = [c for c in df.columns if c.startswith(f"emb_{name}_")]
            emb[f"tweets_{name}"] = df[cols].to_numpy(np.float64)
    df = df.drop(columns=[c for c in df.columns if c.startswith("emb_")])
    n_stocks = df["symbol"].nunique()
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"binary": "up", "regression": "abs_move"},
        groups=groups,
        embeddings=emb,
        time_series=True,
        entities=df["symbol"].to_numpy(),
        fixed_test={"paper test period (Oct-Dec 2015)": (df["date"] >= "2015-10-01").to_numpy()},
        label_span=n_stocks,  # rows are (date, stock): one trading day of rows between train and test
        descriptions={
            "ret_1d": "the stock's return yesterday",
            "ret_5d": "return over the last 5 days",
            "ret_20d": "return over the last 20 days",
            "vol_5d": "volatility over the last 5 days",
            "vol_20d": "volatility over the last 20 days",
            "abs_ret_1d": "size of yesterday's move",
            "volume_vs_20d": "yesterday's trading volume against its 20-day average",
            "market_ret_1d": "the market's (88 stocks') return yesterday",
            "market_vol_20d": "the market's volatility over the last 20 days",
            "weekday": "day of the week (0 = Monday)",
            "tweets_1d": "number of tweets about the stock yesterday (log)",
            "tweets_5d": "number of tweets about the stock in the last 5 days (log)",
            "share_positive": "share of the last 5 days' tweets that FinBERT reads as positive",
            "share_negative": "share of the last 5 days' tweets that FinBERT reads as negative",
            "up": "the stock closes higher today than yesterday (moves under 0.5% left out)",
            "abs_move": "size of today's move (absolute return)",
        },
        meta={
            "title": "StockNet: 88 US stocks, prices and tweets, 2014-2015 (Xu and Cohen, ACL 2018)",
            "licence": "MIT",
            "url": "https://github.com/yumoxu/stocknet-dataset",
            "naive_regression": "naive_abs_move",
        },
    )


# --------------------------------------------------------------------------- second datasets per domain
@register("ett2")
def ett2(horizon_hours: int = 6) -> Frame:
    """ETTh2: a second electricity transformer (another county), same variables and tasks as ETTh1."""
    return ett(horizon_hours, station="ETTh2")


@register("ettm")
def ettm(horizon_hours: int = 6, station: str = "ETTm1") -> Frame:
    """ETTm1 / ETTm2: the same two transformers every 15 minutes; the same variables and tasks as the hourly data,
    with the horizon in hours (``horizon_hours`` x 4 rows)."""
    return ett(horizon_hours, station=station, steps_per_hour=4)


# the twelve stations of the Beijing multi-site data; Aotizhongxin is the first dataset of the weather domain
BEIJING_SITES = [
    "Aotizhongxin",
    "Changping",
    "Dingling",
    "Dongsi",
    "Guanyuan",
    "Gucheng",
    "Huairou",
    "Nongzhanguan",
    "Shunyi",
    "Tiantan",
    "Wanliu",
    "Wanshouxigong",
]
BEIJING = (
    "https://media.githubusercontent.com/media/hfzdzakii/Dicoding-AirQualityAnalysisData/main/dataset/"
    "PRSA_Data_{site}_20130301-20170228.csv"
)
WIND_DIR = {
    d: i * 22.5
    for i, d in enumerate(
        ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
    )
}


@register("beijing")
def beijing(site: str = "Aotizhongxin", horizon_hours: int = 24, change_hours: int = 6) -> Frame:
    """Beijing weather and air quality, hourly 2013-17 (one site): temperature change, frost within a day."""
    path = fetch(BEIJING.format(site=site), f"beijing_{site}.csv")
    raw = pd.read_csv(path)
    raw.index = pd.to_datetime(raw[["year", "month", "day", "hour"]])
    num = ["PM2.5", "PM10", "SO2", "NO2", "CO", "O3", "TEMP", "PRES", "DEWP", "RAIN", "WSPM"]
    df = raw[num].interpolate(limit=6, limit_direction="both")
    rad = np.deg2rad(raw["wd"].map(WIND_DIR))
    df["wind_u"] = df["WSPM"] * np.sin(rad).fillna(0)
    df["wind_v"] = df["WSPM"] * np.cos(rad).fillna(0)
    df = df.rename(columns={"PM2.5": "PM25"})
    df = pd.concat([df, calendar(df.index)], axis=1)
    df["T_change"] = df["TEMP"].shift(-change_hours) - df["TEMP"]
    fut_min = df["TEMP"][::-1].rolling(horizon_hours, min_periods=horizon_hours).min()[::-1].shift(-1)
    df["frost_next_24h"] = (fut_min < 0).astype(float).where(fut_min.notna())
    df["no_change"] = 0.0
    df = df.dropna(subset=["T_change", "frost_next_24h", "TEMP", "DEWP", "PRES"]).reset_index(names="time")
    groups = {
        "temperature": ["TEMP", "DEWP"],
        "pressure": ["PRES"],
        "wind": ["WSPM", "wind_u", "wind_v"],
        "rain": ["RAIN"],
        "air_quality": ["PM25", "PM10", "SO2", "NO2", "CO", "O3"],
        "calendar": CAL,
    }
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"regression": "T_change", "binary": "frost_next_24h"},
        groups=groups,
        label_span=horizon_hours,
        descriptions={
            "TEMP": "air temperature (degC)",
            "DEWP": "dew point (degC)",
            "PRES": "air pressure (hPa)",
            "WSPM": "wind speed (m/s)",
            "wind_u": "east-west wind component",
            "wind_v": "north-south wind component",
            "RAIN": "precipitation (mm)",
            "PM25": "PM2.5 concentration",
            "PM10": "PM10 concentration",
            "SO2": "SO2 concentration",
            "NO2": "NO2 concentration",
            "CO": "CO concentration",
            "O3": "ozone concentration",
            "T_change": f"temperature change over the next {change_hours} h",
            "frost_next_24h": "temperature falls below 0 degC within the next 24 h",
            **CAL_DESC,
        },
        meta={
            "title": f"Beijing multi-site air quality, site {site} (Zhang et al., 2017; UCI)",
            "licence": "CC BY 4.0",
            "naive_regression": "no_change",
            "url": "https://archive.ics.uci.edu/dataset/501",
        },
    )


SMD = "https://raw.githubusercontent.com/NetManAIOps/OmniAnomaly/master/ServerMachineDataset/{part}/{machine}.txt"
# the 28 machines in three groups; machine-1-1 is the first dataset of the server-anomaly domain
SMD_MACHINES = [f"machine-1-{i}" for i in range(1, 9)] + [f"machine-2-{i}" for i in range(1, 10)]
SMD_MACHINES += [f"machine-3-{i}" for i in range(1, 12)]


@register("smd")
def smd(machine: str = "machine-1-1") -> Frame:
    """Server Machine Dataset (OmniAnomaly): 38 unnamed server metrics, labelled anomalies (test part)."""
    x = pd.read_csv(fetch(SMD.format(part="test", machine=machine), f"smd_{machine}_test.txt"), header=None)
    y = pd.read_csv(fetch(SMD.format(part="test_label", machine=machine), f"smd_{machine}_label.txt"), header=None)
    x.columns = [f"m{i:02d}" for i in range(x.shape[1])]
    keep = [c for c in x.columns if x[c].std() > 0]
    df = x[keep].copy()
    df["anomaly"] = y[0].astype(float).to_numpy()
    return Frame(
        df=df,
        features=keep,
        targets={"anomaly": "anomaly", "binary": "anomaly"},
        groups={"all_metrics": keep},  # no names: use automatic groups
        descriptions={c: f"server metric {c[1:]} (scaled 0-1)" for c in keep},
        meta={
            "title": f"Server Machine Dataset {machine} (Su et al., KDD 2019)",
            "licence": "MIT",
            "url": "https://github.com/NetManAIOps/OmniAnomaly",
            "n_metrics": str(x.shape[1]),  # the same 38 metrics on every machine; constant ones are left out
        },
    )


PSM = "https://raw.githubusercontent.com/eBay/RANSynCoders/main/data/{part}.csv"


@register("psm")
def psm() -> Frame:
    """Pooled Server Metrics (eBay): 25 unnamed server metrics per minute, labelled anomalies (test part)."""
    x = pd.read_csv(fetch(PSM.format(part="test"), "psm_test.csv"))
    y = pd.read_csv(fetch(PSM.format(part="test_label"), "psm_test_label.csv"))
    x = x.sort_values("timestamp_(min)").reset_index(drop=True)
    y = y.set_index("timestamp_(min)").reindex(x["timestamp_(min)"])
    x.columns = [c if c.startswith("timestamp") else f"f{int(c.split('_')[1]):02d}" for c in x.columns]
    feats = [c for c in x.columns if not c.startswith("timestamp") and x[c].std() > 0]
    df = x[feats].astype(float).copy()
    df["anomaly"] = y["label"].astype(float).to_numpy()
    return Frame(
        df=df,
        features=feats,
        targets={"anomaly": "anomaly", "binary": "anomaly"},
        groups={"all_metrics": feats},  # no names: use automatic groups
        descriptions={c: f"server metric {c[1:]} (anonymised, scaled)" for c in feats},
        meta={
            "title": "Pooled Server Metrics, eBay (Abdulaal et al., KDD 2021)",
            "licence": "BSD-3-Clause",
            "url": "https://github.com/eBay/RANSynCoders",
        },
    )


APPLIANCES = (
    "https://raw.githubusercontent.com/LuisM78/Appliances-energy-prediction-data/master/energydata_complete.csv"
)


@register("appliances")
def appliances(horizon_steps: int = 6) -> Frame:
    """Appliance energy of a Belgian house, 10-min, 2016: energy in the next hour from room sensors and weather."""
    raw = pd.read_csv(fetch(APPLIANCES, "energydata_complete.csv"), parse_dates=["date"]).set_index("date")
    df = raw.drop(columns=["rv1", "rv2"]).copy()
    df["log_use"] = np.log1p(df["Appliances"])
    nxt = df["Appliances"][::-1].rolling(horizon_steps).sum()[::-1].shift(-1)
    df["log_next_hour"] = np.log1p(nxt)
    df["log_last_hour"] = np.log1p(df["Appliances"].rolling(horizon_steps).sum())
    df["change_next_hour"] = df["log_next_hour"] - df["log_last_hour"]
    df["no_change"] = 0.0
    df = pd.concat([df, calendar(df.index)], axis=1)
    df["weekend"] = (df.index.dayofweek >= 5).astype(float)
    df = df.dropna(subset=["change_next_hour", "log_last_hour"]).reset_index(names="time")
    rooms = {
        1: "kitchen",
        2: "living_room",
        3: "laundry",
        4: "office",
        5: "bathroom",
        7: "ironing_room",
        8: "teenager_room",
        9: "parents_room",
    }
    groups = {name: [f"T{i}", f"RH_{i}"] for i, name in rooms.items()}
    groups["outside_north"] = ["T6", "RH_6"]
    groups["weather"] = ["T_out", "Press_mm_hg", "RH_out", "Windspeed", "Visibility", "Tdewpoint"]
    groups["recent_use"] = ["log_use", "log_last_hour", "lights"]
    groups["calendar"] = ["hour_sin", "hour_cos", "weekend"]
    desc = {f"T{i}": f"temperature in the {n.replace('_', ' ')}" for i, n in rooms.items()}
    desc.update({f"RH_{i}": f"humidity in the {n.replace('_', ' ')}" for i, n in rooms.items()})
    desc.update(
        {
            "T6": "temperature outside (north side)",
            "RH_6": "humidity outside (north side)",
            "T_out": "outdoor temperature (weather station)",
            "Press_mm_hg": "air pressure",
            "RH_out": "outdoor humidity",
            "Windspeed": "wind speed",
            "Visibility": "visibility",
            "Tdewpoint": "dew point",
            "log_use": "appliance energy in the last 10 min (log)",
            "log_last_hour": "appliance energy in the last hour (log)",
            "lights": "lights energy (Wh)",
            "weekend": "weekend day",
            "hour_sin": CAL_DESC["hour_sin"],
            "hour_cos": CAL_DESC["hour_cos"],
            "change_next_hour": "change of appliance energy, next hour vs last hour (log)",
        }
    )
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"regression": "change_next_hour", "binary": "change_next_hour"},
        groups=groups,
        label_span=horizon_steps,
        descriptions=desc,
        meta={
            "title": "Appliances energy, a low-energy house in Belgium (Candanedo et al., 2017; UCI)",
            "licence": "CC BY 4.0",
            "naive_regression": "no_change",
            "url": "https://github.com/LuisM78/Appliances-energy-prediction-data",
        },
    )


DRY_BEAN = (
    "https://raw.githubusercontent.com/rasbt/stat451-machine-learning-fs21/main/hw02-starter/dataset/"
    "DryBeanDataset/Dry_Bean_Dataset.xlsx"
)


@register("drybean")
def drybean() -> Frame:
    """Dry beans: 7 varieties from 16 shape measurements of grain images (agriculture, balanced-ish)."""
    df = pd.read_excel(fetch(DRY_BEAN, "Dry_Bean_Dataset.xlsx"))  # needs openpyxl
    df = df.rename(columns={"AspectRation": "AspectRatio", "roundness": "Roundness"})
    groups = {
        "size": ["Area", "Perimeter", "MajorAxisLength", "MinorAxisLength", "ConvexArea", "EquivDiameter"],
        "shape": ["AspectRatio", "Eccentricity", "Extent", "Solidity", "Roundness", "Compactness"],
        "shape_factors": ["ShapeFactor1", "ShapeFactor2", "ShapeFactor3", "ShapeFactor4"],
    }
    return Frame(
        df=df,
        features=[c for g in groups.values() for c in g],
        targets={"multiclass": "Class"},
        groups=groups,
        time_series=False,
        descriptions={c: f"bean {c} from the grain image" for g in groups.values() for c in g},
        meta={
            "title": "Dry Bean dataset (Koklu and Ozkan, 2020; UCI)",
            "licence": "CC BY 4.0",
            "url": "https://archive.ics.uci.edu/dataset/602",
        },
    )


# ----------------------------------------------------------------------------- multilabel (MULAN benchmarks)
MULAN = "https://raw.githubusercontent.com/tsoumakas/mulan/master/data/multi-label/{0}/{0}.arff"


def _arff(path: Path) -> pd.DataFrame:
    from scipy.io import arff

    data, _ = arff.loadarff(path)
    df = pd.DataFrame(data)
    for c in df.columns:
        if df[c].dtype == object:  # nominal {0,1} labels come back as bytes
            df[c] = df[c].str.decode("utf-8").astype(int)
    return df


@register("emotions")
def emotions() -> Frame:
    """Music emotions: 593 songs, 72 rhythm and timbre features, 6 emotion labels a song can carry together."""
    df = _arff(fetch(MULAN.format("emotions"), "emotions.arff"))
    labels = ["amazed-suprised", "happy-pleased", "relaxing-calm", "quiet-still", "sad-lonely", "angry-aggresive"]
    rename = {}
    groups: dict[str, list[str]] = {"rhythm": []}
    for c in df.columns:
        if c in labels:
            continue
        if c.startswith("BH"):
            rename[c] = c.lower()
            groups["rhythm"].append(c.lower())
            continue
        # Mean|Std _Acc1298_ Mean|Std _Mem40_ <feature>: statistic over the clip, then within 40-frame windows
        over, _, within, _, feat = c.split("_", 4)
        short = f"{feat.lower()}_{over[0].lower()}{within[0].lower()}"
        kind = "mfcc" if feat.startswith("MFCC") else "spectral"
        rename[c] = short
        groups.setdefault(f"{kind}_{over.lower()}_of_{within.lower()}", []).append(short)
    df = df.rename(columns=rename)
    tidy = {
        lab: lab.replace("-", "_").replace("suprised", "surprised").replace("aggresive", "aggressive") for lab in labels
    }
    df = df.rename(columns=tidy)
    labels = list(tidy.values())
    feats = [c for g in groups.values() for c in g]
    desc = {
        c: "rhythm histogram feature"
        if c in groups["rhythm"]
        else f"{c.rsplit('_', 1)[0]} ({'mean' if c[-2] == 'm' else 'std'} over the clip of the window "
        f"{'mean' if c[-1] == 'm' else 'std'})"
        for c in feats
    }
    return Frame(
        df=df,
        features=feats,
        targets={"multilabel": "labels"},
        groups=groups,
        time_series=False,
        descriptions=desc,
        meta={
            "title": "Emotions in music (Trohidis et al., ISMIR 2008; MULAN)",
            "labels": labels,
            "licence": "research use (MULAN repository)",
            "url": "https://mulan.sourceforge.net/datasets-mlc.html",
        },
    )


@register("yeast")
def yeast() -> Frame:
    """Yeast genes: 2,417 genes, 103 expression and phylogenetic features, 14 functional classes (multilabel)."""
    df = _arff(fetch(MULAN.format("yeast"), "yeast.arff"))
    labels = [c for c in df.columns if c.startswith("Class")]
    feats = [c for c in df.columns if c.startswith("Att")]
    df = df.rename(columns={c: c.lower() for c in labels + feats})
    labels, feats = [c.lower() for c in labels], [c.lower() for c in feats]
    return Frame(
        df=df,
        features=feats,
        targets={"multilabel": "labels"},
        groups={"all_features": feats},
        time_series=False,
        descriptions={c: "gene expression / phylogenetic profile feature (unnamed in the source)" for c in feats},
        meta={
            "title": "Yeast gene functions (Elisseeff and Weston, NIPS 2001; MULAN)",
            "labels": labels,
            "licence": "research use (MULAN repository)",
            "url": "https://mulan.sourceforge.net/datasets-mlc.html",
        },
    )


# ----------------------------------------------------------------------------- jet engines run to failure
CMAPSS_URL = "https://data.nasa.gov/docs/legacy/CMAPSSData.zip"
CMAPSS = {  # column: (group, meaning), in file order after the engine and its cycle count (Saxena et al., 2008)
    "altitude": ("flight", "flight altitude setting"),
    "mach": ("flight", "flight speed (Mach number) setting"),
    "throttle": ("flight", "throttle resolver angle setting"),
    "T2": ("temperature", "total temperature at the fan inlet"),
    "T24": ("temperature", "total temperature at the low-pressure compressor outlet"),
    "T30": ("temperature", "total temperature at the high-pressure compressor outlet"),
    "T50": ("temperature", "total temperature at the low-pressure turbine outlet"),
    "P2": ("pressure", "pressure at the fan inlet"),
    "P15": ("pressure", "total pressure in the bypass duct"),
    "P30": ("pressure", "total pressure at the high-pressure compressor outlet"),
    "Nf": ("speed", "physical fan speed"),
    "Nc": ("speed", "physical core speed"),
    "epr": ("pressure", "engine pressure ratio"),
    "Ps30": ("pressure", "static pressure at the high-pressure compressor outlet"),
    "phi": ("flow", "ratio of fuel flow to Ps30"),
    "NRf": ("speed", "corrected fan speed"),
    "NRc": ("speed", "corrected core speed"),
    "BPR": ("flow", "bypass ratio"),
    "farB": ("flow", "burner fuel-air ratio"),
    "htBleed": ("flow", "bleed enthalpy"),
    "Nf_dmd": ("speed", "demanded fan speed"),
    "PCNfR_dmd": ("speed", "demanded corrected fan speed"),
    "W31": ("flow", "high-pressure turbine coolant bleed"),
    "W32": ("flow", "low-pressure turbine coolant bleed"),
}


@register("cmapss")
def cmapss(subset: str = "FD001", horizon: int = 125) -> Frame:
    """NASA C-MAPSS simulated jet engines: flights left until failure, from settings and sensors after each flight.

    The target is min(flights left, ``horizon``): beyond the horizon an engine only counts as "still running", which a
    time-to-event model reads as censored there (``estimator.family: cox`` with the same ``horizon``). An engine is one
    block. The training engines run until they fail. The test engines stop earlier, and NASA gives how many flights
    each had left: as in the published benchmark, only their last flight is scored (the fixed test set); their earlier
    flights carry no target and serve only the time-based transformations."""
    import zipfile

    with zipfile.ZipFile(fetch(CMAPSS_URL, "CMAPSSData.zip")) as z:
        files = {Path(n).name: n for n in z.namelist()}

        def table(name: str) -> pd.DataFrame:
            with z.open(files[name]) as fh:
                return pd.read_csv(fh, sep=r"\s+", header=None)

        train, test, left = (table(f"{part}_{subset}.txt") for part in ("train", "test", "RUL"))
    return _cmapss_frame(train, test, left[0].to_numpy(), subset, horizon)


def _cmapss_frame(train: pd.DataFrame, test: pd.DataFrame, left: np.ndarray, subset: str, horizon: int) -> Frame:
    names = ["engine", "flights", *CMAPSS]
    train, test = train.set_axis(names, axis=1), test.set_axis(names, axis=1)
    if test["engine"].nunique() != len(left):
        raise ValueError(f"{subset}: {test['engine'].nunique()} test engines but {len(left)} remaining lives")
    train["left"] = train.groupby("engine")["flights"].transform("max") - train["flights"]
    last = (test.groupby("engine")["flights"].transform("max") == test["flights"]).to_numpy()
    test["left"] = np.nan
    test.loc[last, "left"] = left  # one value per engine, in the order of the engines
    df = pd.concat([train, test], ignore_index=True)
    is_test = np.arange(len(df)) >= len(train)
    df["left"] = df["left"].clip(upper=horizon)
    groups: dict[str, list[str]] = {"age": ["flights"]}
    for c, (g, _) in CMAPSS.items():
        groups.setdefault(g, []).append(c)
    df[["flights", *CMAPSS]] = df[["flights", *CMAPSS]].astype(float)
    return Frame(
        df=df,
        features=["flights", *CMAPSS],
        targets={"regression": "left"},
        groups=groups,
        blocks=np.where(is_test, "test ", "train ") + df["engine"].astype(int).astype(str).to_numpy(dtype=object),
        fixed_test={"official test engines": is_test & df["left"].notna().to_numpy()},
        descriptions={"flights": "flights since the start of the record"} | {c: d for c, (_, d) in CMAPSS.items()},
        meta={
            "title": f"NASA C-MAPSS turbofan engine degradation simulation, {subset} (Saxena et al., PHM 2008)",
            "licence": "public access; NASA's portal states no licence",
            "url": "https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data",
        },
    )


# --------------------------------------------------------------------------- the dataset expansion
EMBEDDING_PREFIXES = {"__img_": "image", "__res_": "residual"}


@register("expansion")
def expansion(dataset: str = "", root: str | None = None) -> Frame:
    """A dataset of the expansion pools, prepared by scripts/expansion_prepare.py (or expansion_images.py) into
    ``<cache>/expansion/prepared/<dataset>.parquet`` and ``.json`` (or the folder in ``IBALAB_EXPANSION``);
    expansion/prepared.csv lists them with their SHA-256.

    Categorical inputs become "x is c" attributes; rows that share a patient, subject or instance are one block
    (splits keep it whole); series of a multi-series set are entities; images come as embedding columns."""
    import json

    base = Path(root or os.environ.get("IBALAB_EXPANSION") or cache_dir() / "expansion" / "prepared")
    meta = json.loads((base / f"{dataset}.json").read_text())
    df = pd.read_parquet(base / f"{dataset}.parquet")
    # embedding blocks: "__img_<i>" the image's embedding, "__res_<i>" what of it named concepts do not explain (E38)
    blocks = {name: [c for c in df.columns if c.startswith(prefix)] for prefix, name in EMBEDDING_PREFIXES.items()}
    embeddings = {name: df[c].to_numpy(np.float32) for name, c in blocks.items() if c}
    emb_cols = [c for cols in blocks.values() for c in cols]
    fixed = {"source test set": df["__test"].to_numpy(bool)} if "__test" in df.columns else {}
    df = df.drop(columns=emb_cols + (["__test"] if fixed else []))
    df, units, desc = encode_categoricals(df, meta["categorical"])
    unit_of = {c: u for u, cols in units.items() for c in cols}
    feats = [x for c in meta["inputs"] for x in units.get(c, [c])]
    groups: dict[str, list[str]] = {}
    for c in feats:
        groups.setdefault(unit_of.get(c, c), []).append(c)
    if meta.get("source_groups"):  # expert groups that come with the data (the IBA-DR panel)
        groups = {g: [x for c in cols for x in units.get(c, [c])] for g, cols in meta["source_groups"].items()}
    kind = meta["kind"]
    targets = {"multilabel": "labels"} if kind == "multilabel" else {kind: "__y"}
    m = {
        "title": meta["title"],
        "licence": meta.get("licence") or "",
        "url": meta.get("url") or "",
        "source": meta["source"],
        "pool": meta["pool"],
        "sha256": meta.get("sha256", ""),
        "threshold_quantile": meta.get("threshold_quantile"),
    }
    if kind == "multilabel":
        m["labels"] = meta["labels"]
    return Frame(
        df=df,
        features=feats,
        targets=targets,
        groups=groups,
        embeddings=embeddings,
        time_series=bool(meta["time_series"]),
        blocks=df["__group"].to_numpy() if meta.get("grouped") else None,
        entities=df["__entity"].to_numpy() if meta.get("entities") else None,
        fixed_test=fixed,
        label_span=int(meta.get("label_span", 0)),
        descriptions=desc
        | meta.get("descriptions", {})
        | ({"image": meta["embedding"]} if "image" in embeddings else {})
        | ({"residual": meta.get("residual", "")} if "residual" in embeddings else {}),
        meta=m,
        units=units,
        time_features=bool(meta.get("time_features", True)),
    )
