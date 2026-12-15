"""Build the eligible candidate list for the dataset expansion.

Writes expansion/candidates.csv: one row per candidate dataset with its stratum, task, source,
the source's own domain label, size, licence and the eligibility verdict. The draw
(scripts/expansion_draw.py) reads this file and expansion/rules.yaml; nothing here is random.

Sources (all public):
  BeyondArena (Hugging Face, TabArena/BeyondArena) - tabular, with domain labels and task metadata
  Grinsztajn et al. tabular benchmark (Hugging Face, inria-soda/tabular-benchmark)
  ADBench classical datasets (table of the ADBench repository)
  mTSBench (Hugging Face, PLAN-Lab/mTSBench), domain labels and licences from TSB-AD
  Multi-label port (Hugging Face, imodels/multitask-tabular-datasets), domains from its README
  UCI Machine Learning Repository (API), subject area "Health and Medicine" for medical
  Medical image sets: PAD-UFES-20, HAM10000, MedMNIST (PneumoniaMNIST, BreastMNIST)
  PTB-XL+ (PhysioNet)

Usage: python scripts/expansion_candidates.py [--cache DIR]
"""

from __future__ import annotations

import argparse
import json
import os
import time
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "expansion" / "candidates.csv"

BA_TREE = "https://huggingface.co/api/datasets/TabArena/BeyondArena/tree/main/"
BA_FILE = "https://huggingface.co/datasets/TabArena/BeyondArena/resolve/main/"
GR_TREE = "https://huggingface.co/api/datasets/inria-soda/tabular-benchmark/tree/main/"
GR_FILE = "https://huggingface.co/datasets/inria-soda/tabular-benchmark/resolve/main/"

# Families already used in ibalab (E0-E30, Study 2): never drawn again.
USED = {
    "ett",
    "jena",
    "beijing",
    "appliances",
    "occupancy",
    "crop",
    "drybean",
    "dsads",
    "skab",
    "smd",
    "psm",
    "emotions",
    "yeast",
    "skippd",
    "stocknet",
}

# One family across sources (name as normalised by norm()).
FAMILY = {
    "diabetes130us": "diabetes_130_us",
    "diabetes_130_us": "diabetes_130_us",
    "uci296": "diabetes_130_us",
    "superconduct": "superconductivity",
    "superconductivity": "superconductivity",
    "bank-marketing": "bank_marketing",
    "bank_marketing": "bank_marketing",
    "campaign": "bank_marketing",
    "covertype": "covertype",
    "cover": "covertype",
    "credit": "give_me_some_credit",
    "give_me_some_credit": "give_me_some_credit",
    "default-of-credit-card-clients": "credit_card_clients_default",
    "credit_card_clients_default": "credit_card_clients_default",
    "bioresponse": "bioresponse",
    "miamihousing2016": "miami_housing",
    "miami_housing": "miami_housing",
    "allstate_claims_severity": "allstate_claims_severity",
    "mercedes_benz_greener_manufacturing": "mercedes_benz_greener_manufacturing",
    "magictelescope": "magic_gamma",
    "magic.gamma": "magic_gamma",
    "wine_quality": "wine_quality",
    "houses": "houses",
    "diamonds": "diamonds",
    "heloc": "heloc",
    "fraud": "creditcard_fraud",
    "creditcard": "creditcard_fraud",
    "http": "kddcup99",
    "smtp": "kddcup99",
    "satellite": "statlog_landsat",
    "satimage-2": "statlog_landsat",
    "landsat": "statlog_landsat",
    "cardiotocography": "ctg",
    "cardio": "ctg",
    "uci193": "ctg",
    "annthyroid": "thyroid",
    "thyroid": "thyroid",
    "thyroid_discordant": "thyroid",
    "breastw": "wisconsin_breast",
    "wbc": "wisconsin_breast",
    "wdbc": "wisconsin_breast",
    "wpbc": "wisconsin_breast",
    "uci17": "wisconsin_breast",
    "pima": "pima",
    "musk": "musk",
    "yeast": "yeast",
    "emotions": "emotions",
    "indian_liver_patient_dataset": "ilpd",
    "uci225": "ilpd",
    "maternal_health_risk": "maternal_health_risk",
    "uci863": "maternal_health_risk",
    "hepatitis_c_prediction": "hcv",
    "uci571": "hcv",
    "sepsis_survival_minimal_clinical_records": "sepsis_survival",
    "uci827": "sepsis_survival",
    "regensburg_pediatric_appendicitis": "appendicitis_regensburg",
    "uci938": "appendicitis_regensburg",
    "mic": "mi_complications",
    "uci579": "mi_complications",
    "metro": "metro_traffic",
    "uci492": "metro_traffic",
    "room-occupancy": "room_occupancy",
    "uci864": "room_occupancy",
    "calit2": "calit2",
    "daphnet": "daphnet",
    "uci245": "daphnet",
    "bike_sharing_demand": "bike_sharing_dc",
    "uci275": "bike_sharing_dc",
    "telemonitoring_parkinsons_biomedical_voice_measurements": "parkinsons_telemonitoring",
    "uci189": "parkinsons_telemonitoring",
    "support2": "support2",
    "uci880": "support2",
}


def norm(name: str) -> str:
    return str(name).strip().lower()


def family(name: str) -> str:
    return FAMILY.get(norm(name), norm(name).replace("-", "_"))


def get_json(url: str):
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception as e:  # rate limits on the Hugging Face API
            err = e
            time.sleep(8 * (attempt + 1))
    raise err


def download(url: str, dest: Path) -> Path:
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(6):
        try:
            urllib.request.urlretrieve(url, dest)
            return dest
        except Exception as e:
            err = e
            time.sleep(4 * (attempt + 1))
    raise err


def profile(df: pd.DataFrame, target: str | list[str], drop: list[str], problem: str) -> dict:
    """Size and eligibility facts of one table (target excluded from the inputs)."""
    targets = [target] if isinstance(target, str) else list(target)
    X = df.drop(columns=[c for c in targets + drop if c in df.columns])
    cat = [c for c in X.columns if X[c].dtype == object or str(X[c].dtype) in ("category", "bool", "string", "str")]
    text = [c for c in cat if X[c].astype(str).str.len().median() > 30 and X[c].nunique() > 50]
    enc = (X.shape[1] - len(cat)) + sum(min(X[c].nunique(), 10) for c in cat if c not in text)
    out = dict(
        rows=len(df),
        rows_unique=len(df.drop_duplicates()),
        inputs=X.shape[1],
        categorical=len(cat),
        text_cols=len(text),
        encoded_inputs=enc,
    )
    if "class" in problem and len(targets) == 1:
        vc = df[targets[0]].value_counts()
        out.update(classes=len(vc), min_class=int(vc.min()))
    return out


BIG = 60_000_000  # bytes; larger BeyondArena files are profiled from their parquet footer


def _open(req, timeout=120):
    for attempt in range(6):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except Exception as e:
            err = e
            time.sleep(8 * (attempt + 1))
    raise err


class _HttpFile:
    """Seekable read-only file over HTTP range requests (enough for a parquet footer)."""

    def __init__(self, url: str):
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method="HEAD")
        with _open(req) as r:
            self.size = int(r.headers["Content-Length"])

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        end = self.size if n is None or n < 0 else min(self.size, self.pos + n)
        if end <= self.pos:
            return b""
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{end - 1}"})
        with _open(req) as r:
            data = r.read()
        self.pos += len(data)
        return data

    def seekable(self):
        return True

    def readable(self):
        return True

    @property
    def closed(self):
        return False

    def close(self):
        pass


def parquet_footer(url: str, target: str, drop: list[str]) -> dict:
    import pyarrow.parquet as pq

    meta = pq.ParquetFile(_HttpFile(url)).metadata
    schema = meta.schema.to_arrow_schema()
    cols = [f for f in schema if f.name not in [target] + drop and not f.name.startswith("__")]
    cat = [f for f in cols if str(f.type) in ("string", "large_string", "bool") or "dictionary" in str(f.type)]
    # upper bound: every categorical column at the 10-level cap
    return dict(
        rows=meta.num_rows,
        rows_unique=None,
        inputs=len(cols),
        categorical=len(cat),
        encoded_inputs=len(cols) - len(cat) + 10 * len(cat),
        footer_only=True,
    )


def beyondarena(cache: Path) -> list[dict]:
    names = [x["path"] for x in get_json(BA_TREE + "?limit=1000") if x["type"] == "directory"]
    rows = []
    for n in names:
        mpath = cache / "beyondarena" / f"{n}.meta.json"
        if mpath.exists():  # tree and metadata of an earlier run (the Hugging Face API rate-limits)
            tree, dm, tm = json.loads(mpath.read_text())
        else:
            tree = get_json(BA_TREE + n + "?recursive=true")
            files = [x["path"] for x in tree if x["type"] == "file"]
            dm = get_json(BA_FILE + [f for f in files if "dataset_metadata" in f][-1])
            tm = get_json(BA_FILE + [f for f in files if "task_metadata" in f][-1])
            mpath.parent.mkdir(parents=True, exist_ok=True)
            mpath.write_text(json.dumps([tree, dm, tm]))
        files = [x["path"] for x in tree if x["type"] == "file"]
        pq = [f for f in files if f.endswith("dataset.parquet")][-1]
        size = [x.get("size", 0) for x in tree if x["path"] == pq][0]
        problem = tm["problem_type"]
        drop = [c for c in [tm.get("group_on"), tm.get("time_on")] if c]
        if size > BIG:  # read the parquet footer only; class sizes and text are checked at download
            prof = parquet_footer(BA_FILE + pq, tm["target_column_name"], drop)
        else:
            df = pd.read_parquet(download(BA_FILE + pq, cache / "beyondarena" / f"{n}.parquet"))
            prof = profile(df, tm["target_column_name"], drop, problem)
        stratum = {
            "regression": "tab_regression",
            "binary_classification": "tab_binary",
            "multiclass_classification": "tab_multiclass",
        }[problem]
        med = dm.get("domain_str") == "medical & healthcare"
        if n == "sepsis_prediction":  # hourly ICU records per patient: a time-series event task
            stratum = "ts_events"
        rows.append(
            dict(
                name=n,
                family=family(n),
                source="BeyondArena",
                source_ref=f"TabArena/BeyondArena:{pq}",
                stratum=stratum,
                problem=problem,
                target=tm["target_column_name"],
                group_on=tm.get("group_on"),
                time_on=tm.get("time_on"),
                domain_label=dm.get("domain_str"),
                medical=med,
                licence=dm.get("license"),
                tags=",".join(dm.get("data_tags") or []),
                file_mb=round(size / 1e6, 1),
                **prof,
            )
        )
        time.sleep(0.4)
    return rows


def grinsztajn(cache: Path) -> list[dict]:
    files = {}
    for sub in ["clf_cat", "clf_num", "reg_cat", "reg_num"]:  # *_cat first: keeps categorical columns
        for x in get_json(GR_TREE + sub):
            files.setdefault(x["path"].split("/")[-1][:-4], (sub, x["path"], x.get("size", 0)))
    rows = []
    for n, (sub, path, size) in sorted(files.items()):
        problem = "binary_classification" if sub.startswith("clf") else "regression"
        if size > BIG:  # first 5 MB only: columns and types; rows are far above the 50,000 cap
            req = urllib.request.Request(GR_FILE + path, headers={"Range": "bytes=0-5000000"})
            with _open(req) as r:
                head = r.read().decode("utf-8", "replace").rsplit("\n", 1)[0]
            import io

            df = pd.read_csv(io.StringIO(head))
        else:
            df = pd.read_csv(download(GR_FILE + path, cache / "grinsztajn" / f"{sub}__{n}.csv"))
        target = df.columns[-1]  # the benchmark's convention: target is the last column
        prof = profile(df, target, [], problem)
        prof["file_mb"] = round(size / 1e6, 1)
        if size > BIG:
            prof["rows"] = prof["rows_unique"] = None
            prof["footer_only"] = True
        rows.append(
            dict(
                name=n,
                family=family(n),
                source="Grinsztajn et al.",
                source_ref=f"inria-soda/tabular-benchmark:{path}",
                stratum="tab_binary" if problem.startswith("binary") else "tab_regression",
                problem=problem,
                target=target,
                domain_label=None,
                medical=False,
                licence="per original source (benchmark on Hugging Face)",
                tags=sub,
                **prof,
            )
        )
    return rows


# ADBench classical datasets: samples x features and category as published in the ADBench repository
# (github.com/Minqi824/ADBench, table "Datasets"); healthcare per its category column.
ADBENCH = """ALOI,49534,27,Image;annthyroid,7200,6,Healthcare;backdoor,95329,196,Network;breastw,683,9,Healthcare;
campaign,41188,62,Finance;cardio,1831,21,Healthcare;Cardiotocography,2114,21,Healthcare;celeba,202599,39,Image;
census,299285,500,Sociology;cover,286048,10,Botany;donors,619326,10,Sociology;fault,1941,27,Physical;
fraud,284807,29,Finance;glass,214,7,Forensic;Hepatitis,80,19,Healthcare;http,567498,3,Web;InternetAds,1966,1555,Image;
Ionosphere,351,32,Oryctognosy;landsat,6435,36,Astronautics;letter,1600,32,Image;Lymphography,148,18,Healthcare;
magic.gamma,19020,10,Physical;mammography,11183,6,Healthcare;mnist,7603,100,Image;musk,3062,166,Chemistry;
optdigits,5216,64,Image;PageBlocks,5393,10,Document;pendigits,6870,16,Image;Pima,768,8,Healthcare;
satellite,6435,36,Astronautics;satimage-2,5803,36,Astronautics;shuttle,49097,9,Astronautics;skin,245057,3,Image;
smtp,95156,3,Web;SpamBase,4207,57,Document;speech,3686,400,Linguistics;Stamps,340,9,Document;thyroid,3772,6,Healthcare;
vertebral,240,6,Biology;vowels,1456,12,Linguistics;Waveform,3443,21,Physics;WBC,223,9,Healthcare;WDBC,367,30,Healthcare;
Wilt,4819,5,Botany;wine,129,13,Chemistry;WPBC,198,33,Healthcare;yeast,1484,8,Biology"""


def adbench() -> list[dict]:
    rows = []
    for item in ADBENCH.replace("\n", "").split(";"):
        n, m, d, cat = item.split(",")
        rows.append(
            dict(
                name=n,
                family=family(n),
                source="ADBench",
                source_ref=f"ADBench/datasets/Classical:{n}",
                stratum="tab_anomaly",
                problem="anomaly_detection",
                target="y",
                domain_label=cat,
                medical=cat == "Healthcare",
                licence="per original source (ADBench, BSD-2 code)",
                rows=int(m),
                rows_unique=None,
                inputs=int(d),
                encoded_inputs=int(d),
            )
        )
    return rows


# mTSBench datasets (Hugging Face PLAN-Lab/mTSBench); domain and licence from the TSB-AD dataset page
# where it lists the dataset, else from the original source.
MTSB = [
    ("CalIt2", "building entries and exits", "CC BY 4.0 (UCI)", False),
    ("Daphnet", "Medical: freezing of gait in Parkinson's disease", "CC BY 4.0", True),
    ("Exathlon", "Spark cluster", "Apache-2.0", False),
    ("GECCO", "drinking water quality", "CC BY 4.0", False),
    ("GHL", "industrial control (reservoir)", "none stated", False),
    ("Genesis", "pick-and-place demonstrator", "CC BY-NC-SA 4.0", False),
    ("GutenTAG", "synthetic", "MIT", False),
    ("MITDB", "Medical: ECG", "ODC-By 1.0", True),
    ("MSL", "Mars rover telemetry", "Caltech", False),
    ("OPPORTUNITY", "activity recognition, body sensors", "CC BY 4.0", False),
    ("PSM", "server nodes", "CC 4.0", False),
    ("SMAP", "satellite telemetry", "Caltech", False),
    ("SMD", "server machines", "MIT", False),
    ("SVDB", "Medical: ECG", "ODC-By 1.0", True),
    ("cicids", "network intrusion (CIC-IDS2017)", "UNB licence, research use", False),
    ("creditcard", "card transactions (ULB)", "ODbL", False),
    ("metro", "road traffic (UCI)", "CC BY 4.0", False),
    ("room-occupancy", "room occupancy sensors (UCI)", "CC BY 4.0", False),
    ("swan", "solar flares (SWAN-SF)", "CC BY 4.0", False),
]


def mtsbench() -> list[dict]:
    return [
        dict(
            name=n,
            family=family(n),
            source="mTSBench",
            source_ref=f"PLAN-Lab/mTSBench:{n}",
            stratum="ts_anomaly",
            problem="anomaly_detection",
            target="is_anomaly",
            domain_label=dom,
            medical=med,
            licence=lic,
            synthetic=(n == "GutenTAG"),
        )
        for n, dom, lic, med in MTSB
    ]


# Multi-label port (imodels/multitask-tabular-datasets): m rows, d inputs, q labels, domain from its README.
MULTI = """3s-bbc1000,352,1000,6,Text;3s-guardian1000,302,1000,6,Text;3s-inter3000,169,3000,6,Text;
3s-reuters1000,294,1000,6,Text;birds,645,260,19,Audio;cal500,502,68,174,Music;chd_49,555,49,6,Medicine;corel16k001,13770,500,153,Image;corel5k,5000,499,374,Image;
emotions,593,72,6,Music;flags,194,19,7,Image;foodtruck,407,21,12,Recommend.;genbase,662,1186,27,Biology;image,2000,294,5,Image;
mediamill,43910,120,101,Video;scene,2407,294,6,Image;stackex_chemistry,6961,540,175,Text;stackex_chess,1675,585,227,Text;
stackex_cooking,10490,577,400,Text;stackex_cs,9270,635,274,Text;water-quality,1060,16,14,Chemistry;yeast,2417,103,14,Biology;
yelp,10810,671,5,Text"""


def multilabel() -> list[dict]:
    rows = []
    for item in MULTI.replace("\n", "").split(";"):
        n, m, d, q, dom = item.split(",")
        rows.append(
            dict(
                name=n,
                family=family(n if not n.startswith("corel16k") else "corel16k"),
                source="MLC port",
                source_ref=f"imodels/multitask-tabular-datasets:{n}.csv",
                stratum="multilabel",
                problem="multilabel_classification",
                target=f"{q} labels (*__target)",
                domain_label=dom,
                medical=dom == "Medicine",
                licence="MIT (port); per original source",
                rows=int(m),
                rows_unique=None,
                inputs=int(d),
                encoded_inputs=int(d),
                labels=int(q),
            )
        )
    rows += [
        dict(
            name="Myocardial infarction complications",
            family="mi_complications",
            source="UCI",
            source_ref="uci:579",
            stratum="multilabel",
            problem="multilabel_classification",
            target="11 complications with at least 20 cases",
            domain_label="Health and Medicine",
            medical=True,
            licence="CC BY 4.0",
            rows=1700,
            inputs=111,
            encoded_inputs=111,
            labels=11,
        ),
        dict(
            name="PTB-XL+ (12SL features, 5 diagnostic superclasses)",
            family="ptb_xl",
            source="PhysioNet",
            source_ref="physionet:ptb-xl-plus/1.0.1 + ptb-xl/1.0.3",
            stratum="multilabel",
            problem="multilabel_classification",
            target="NORM, MI, STTC, CD, HYP",
            domain_label="PhysioNet ECG",
            medical=True,
            licence="CC BY 4.0",
            rows=None,
            inputs=None,
            labels=5,
        ),
    ]
    return rows


# UCI candidates with a task fixed here, before the draw.  (id, name, stratum, problem, target, note)
UCI = [
    (891, "CDC Diabetes Health Indicators", "tab_binary", "binary_classification", "Diabetes_binary", ""),
    (890, "AIDS Clinical Trials Group Study 175", "tab_binary", "binary_classification", "cid", ""),
    (759, "Glioma Grading Clinical and Mutation Features", "tab_binary", "binary_classification", "Grade", ""),
    (329, "Diabetic Retinopathy Debrecen", "tab_binary", "binary_classification", "Class", ""),
    (383, "Cervical Cancer (Risk Factors)", "tab_binary", "binary_classification", "Biopsy", ""),
    (161, "Mammographic Mass", "tab_binary", "binary_classification", "Severity", ""),
    (17, "Breast Cancer Wisconsin (Diagnostic)", "tab_binary", "binary_classification", "Diagnosis", ""),
    (880, "SUPPORT2", "tab_regression", "regression", "slos", "hospital length of stay, days"),
    (30, "Contraceptive Method Choice", "tab_multiclass", "multiclass_classification", "contraceptive_method", ""),
    (
        936,
        "National Poll on Healthy Aging (NPHA)",
        "tab_multiclass",
        "multiclass_classification",
        "Number_of_Doctors_Visited",
        "",
    ),
    (264, "EEG Eye State", "ts_events", "binary_classification", "eyeDetection", "eye closed, per 7.8 ms sample"),
    (360, "Air Quality", "ts_events", "regression", "CO(GT)", "next hour"),
    (492, "Metro Interstate Traffic Volume", "ts_events", "regression", "traffic_volume", "next hour"),
    (
        235,
        "Individual Household Electric Power Consumption",
        "ts_events",
        "regression",
        "Global_active_power",
        "hourly mean, next hour",
    ),
    (560, "Seoul Bike Sharing Demand", "ts_events", "regression", "Rented Bike Count", "next hour"),
    (551, "Gas Turbine CO and NOx Emission", "ts_events", "regression", "NOX", "same hour, walk-forward"),
    (
        849,
        "Power Consumption of Tetouan City",
        "ts_events",
        "regression",
        "Zone 1 Power Consumption",
        "next 10 minutes",
    ),
    (851, "Steel Industry Energy Consumption", "ts_events", "regression", "Usage_kWh", "next 15 minutes"),
    (172, "Ozone Level Detection", "ts_events", "binary_classification", "eight-hour ozone day", "same day"),
    (321, "ElectricityLoadDiagrams20112014", "ts_events", "regression", "total load", "hourly sum, next hour"),
]


def uci() -> list[dict]:
    rows = []
    for i, n, stratum, problem, target, note in UCI:
        d = get_json(f"https://archive.ics.uci.edu/api/dataset?id={i}")["data"]
        area = d.get("area")
        rows.append(
            dict(
                name=n,
                family=family(f"uci{i}") if f"uci{i}" in FAMILY else norm(n).replace(" ", "_"),
                source="UCI",
                source_ref=f"uci:{i}",
                stratum=stratum,
                problem=problem,
                target=target,
                note=note,
                domain_label=area,
                medical=area == "Health and Medicine",
                licence="CC BY 4.0",
                rows=d.get("num_instances"),
                inputs=d.get("num_features"),
            )
        )
    return rows


IMAGES = [
    dict(
        name="PAD-UFES-20",
        family="pad_ufes_20",
        source="Mendeley Data",
        source_ref="doi:10.17632/zr7vgbcyr2.1",
        stratum="multimodal",
        problem="multiclass_classification",
        target="diagnostic (6 lesion types)",
        domain_label="clinical images and patient data",
        medical=True,
        licence="CC BY 4.0",
        rows=2298,
        group_on="patient_id",
        note="smartphone photos + clinical features; 1,373 patients",
    ),
    dict(
        name="HAM10000",
        family="ham10000",
        source="Harvard Dataverse",
        source_ref="doi:10.7910/DVN/DBW86T",
        stratum="multimodal",
        problem="multiclass_classification",
        target="dx (7 lesion types)",
        domain_label="dermatoscopic images",
        medical=True,
        licence="CC BY-NC 4.0, terms accepted at download",
        rows=10015,
        group_on="lesion_id",
        note="dermoscopic images + age, sex, site",
    ),
    dict(
        name="PneumoniaMNIST",
        family="pneumonia_cxr",
        source="MedMNIST v2",
        source_ref="zenodo:10519652/pneumoniamnist.npz",
        stratum="multimodal",
        problem="binary_classification",
        target="pneumonia",
        domain_label="biomedical images",
        medical=True,
        licence="CC BY 4.0",
        rows=5856,
        note="paediatric chest X-rays",
    ),
    dict(
        name="BreastMNIST",
        family="breast_ultrasound",
        source="MedMNIST v2",
        source_ref="zenodo:10519652/breastmnist.npz",
        stratum="multimodal",
        problem="binary_classification",
        target="malignant",
        domain_label="biomedical images",
        medical=True,
        licence="CC BY 4.0",
        rows=780,
        note="breast ultrasound",
    ),
]


def eligibility(r: dict) -> str:
    """Empty string = eligible; otherwise the first failed rule."""
    if r["family"] in USED or norm(r["name"]) in USED:
        return "already used in ibalab"
    if r.get("synthetic") is True:
        return "synthetic"
    lic = str(r.get("licence") or "")
    if "Competition" in lic:
        return "competition-only terms"
    if lic in ("", "None", "nan", "IID"):
        return "no licence stated"
    if r["stratum"] in ("tab_regression", "tab_binary", "tab_multiclass", "tab_anomaly", "multilabel"):
        n = r.get("rows_unique") if pd.notna(r.get("rows_unique")) else r.get("rows")
        if n is not None and pd.notna(n) and n < 500:
            return "under 500 rows (after duplicates)"
        if pd.notna(r.get("min_class")) and r.get("min_class") < 20:
            return "smallest class under 20"
        enc = r.get("inputs") if r.get("footer_only") is True else r.get("encoded_inputs")
        if enc is not None and pd.notna(enc) and enc > 300:  # footer only: lower bound, rest checked at download
            return "over 300 inputs after encoding"
        if pd.notna(r.get("text_cols")) and r.get("text_cols", 0) > 0:
            return "free-text columns"
    if r["stratum"] == "multimodal" and r["family"] in ("dermamnist",):
        return "copy of HAM10000"
    return ""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.environ.get("IBALAB_CACHE", "/tmp/ibcache") + "/expansion")
    args = ap.parse_args()
    cache = Path(args.cache)
    rows = beyondarena(cache) + grinsztajn(cache) + adbench() + mtsbench() + multilabel() + uci() + IMAGES
    df = pd.DataFrame(rows)
    df["ineligible"] = [eligibility(r) for r in df.to_dict("records")]
    # The same family offered by several sources in one stratum: keep the curated version
    # (BeyondArena > Grinsztajn > UCI > others); the others are marked duplicates.
    rank = {"BeyondArena": 0, "Grinsztajn et al.": 1, "UCI": 2}
    df["_r"] = df["source"].map(rank).fillna(3)
    df = df.sort_values(["stratum", "family", "_r"])
    dup = df.duplicated(["stratum", "family"], keep="first")
    df.loc[dup & (df["ineligible"] == ""), "ineligible"] = "same family, other source kept"
    # A family that any source labels medical counts as medical in every stratum.
    medfam = set(df.loc[df["medical"] == True, "family"])  # noqa: E712
    df["medical"] = df["family"].isin(medfam)
    df = df.drop(columns="_r").sort_values(["stratum", "medical", "family"])
    OUT.parent.mkdir(exist_ok=True)
    df.to_csv(OUT, index=False)
    ok = df[df["ineligible"] == ""]
    print(ok.groupby(["stratum", "medical"]).size().to_string())


if __name__ == "__main__":
    main()
