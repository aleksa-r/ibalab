"""E38 stage 4 data: three image tasks not used before, for confirming the image form chosen in stages 1-3
(docs/HISTORY.md, E38; spec experiments/E38_fresh.yaml). Same construction as stage 2 (scripts/e38_concepts.py):
named concepts scored by BiomedCLIP and SigLIP, the stability rule, the DINOv2-small class token and its residual.

The concept lists below were written on 19 December 2026 before any image or label of these tasks was looked at,
from textbook and reporting-guideline descriptions (Fleischner glossary for chest radiographs, WHO CNS tumour
imaging descriptions, BI-RADS for breast ultrasound). The breast list is stage 2's BreastMNIST list, unchanged.

Sources (CC BY 4.0), from the Enhanced-MedMNIST mirror on Hugging Face (Zenodo's MedMNIST+ record is not reachable
from the Science machine): pneumoniamnist_224.npz (MedMNIST+'s, MD5 checked against MedMNIST's),
braintumormrimnist_224.npz (T1 contrast-enhanced brain MRI, three tumour types) and breastcancermnist_224.npz
(breast ultrasound, benign against malignant). Where a file has no train/val/test split, the hold-out is a fixed 20 %
of the images, drawn by index with seed 0 before any label is read (the split does not keep a patient's images
together; the sources do not give patients).

    python scripts/e38_fresh.py --raw raw/medmnist224 --models models --out prepared [--only pneumoniamnist]
"""

from __future__ import annotations

import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from e38_concepts import STABLE, Encoders, batches, md5, spearman  # noqa: E402
from e38_concepts import TASKS as STAGE2

MD5_KNOWN = {"pneumoniamnist_224": "d6a3c71de1b945ea11211b03746c1fe1"}  # MedMNIST+'s INFO (medmnist 3.0.2)
HOLDOUT_SHARE, SPLIT_SEED = 0.2, 0

TASKS = {
    "pneumoniamnist": {
        "labels": ["normal", "pneumonia"],
        "title": "Paediatric chest X-ray: pneumonia against normal (PneumoniaMNIST, 224 px)",
        "templates": ["a chest x-ray of a child showing {}", "a paediatric chest radiograph with {}", "{}"],
        "concepts": {
            "airspace opacity": {
                "consolidation": ("a dense area of airspace consolidation in the lung", "clear, well aerated lungs"),
                "patchy opacities": (
                    "patchy or diffuse hazy opacities in both lungs",
                    "lungs without hazy opacities",
                ),
                "air bronchograms": ("air bronchograms within an opacity", "no air bronchograms"),
            },
            "interstitium": {
                "interstitial markings": (
                    "increased interstitial and peribronchial markings",
                    "normal fine lung markings",
                ),
                "perihilar opacities": ("streaky perihilar opacities", "clear perihilar regions"),
            },
            "borders and pleura": {
                "obscured borders": (
                    "the heart border or the diaphragm obscured by an opacity",
                    "sharp heart borders and diaphragm",
                ),
                "pleural effusion": (
                    "blunted costophrenic angles from a pleural effusion",
                    "sharp costophrenic angles",
                ),
            },
            "overall": {
                "hyperinflation": ("hyperinflated lungs with flattened diaphragms", "normal lung volumes"),
                "normal chest": ("a normal chest x-ray", "an abnormal chest x-ray"),
            },
        },
    },
    "braintumormrimnist": {
        # 0, 1, 2 hold 708, 1,426 and 930 images: the counts of Cheng et al.'s figshare set (meningioma, glioma,
        # pituitary tumour), which this file is
        "labels": ["meningioma", "glioma", "pituitary tumour"],
        "title": "Brain tumour type from a contrast-enhanced T1 MRI slice (Enhanced-MedMNIST Brain Tumor, 224 px)",
        "templates": ["a contrast-enhanced T1-weighted brain MRI showing {}", "a brain MRI scan with {}", "{}"],
        "concepts": {
            "location": {
                "dural-based": (
                    "a mass attached to the dura at the surface of the brain",
                    "a mass deep within the brain tissue",
                ),
                "sellar region": (
                    "a mass in the sellar or suprasellar region at the skull base",
                    "no mass near the pituitary gland",
                ),
                "white matter": ("a mass within the cerebral white matter", "no mass within the white matter"),
            },
            "enhancement": {
                "homogeneous enhancement": (
                    "a homogeneously enhancing mass",
                    "a mass with heterogeneous enhancement",
                ),
                "ring enhancement": (
                    "a ring-enhancing mass with a dark necrotic centre",
                    "a solid mass without central necrosis",
                ),
            },
            "margins and surroundings": {
                "well circumscribed": (
                    "a well circumscribed rounded mass",
                    "a mass with infiltrative, ill-defined margins",
                ),
                "oedema": ("extensive oedema around the mass", "no oedema around the mass"),
                "mass effect": ("midline shift and mass effect", "no midline shift"),
            },
            "view": {
                "sagittal view": ("a sagittal view of the head", "an axial view of the head"),
                "coronal view": ("a coronal view of the head", "an axial view of the head"),
            },
        },
    },
    "breastcancermnist": {
        # 0 and 1 hold 1,268 and 607 images: BUS-BRA's benign and malignant counts
        "labels": ["benign", "malignant"],
        "title": "Breast ultrasound: malignant against benign (Enhanced-MedMNIST Breast Cancer, 224 px)",
        "templates": STAGE2["breastmnist"]["templates"],
        "concepts": STAGE2["breastmnist"]["concepts"],
    },
}


def load(raw: Path, key: str):
    """Images, labels, the hold-out flag, the file's MD5 and how the hold-out was made."""
    path = raw / f"{key}_224.npz"
    got = md5(path)
    if key + "_224" in MD5_KNOWN and got != MD5_KNOWN[key + "_224"]:
        raise SystemExit(f"{path.name}: MD5 {got} is not MedMNIST's")
    d = np.load(path)
    parts = [p for p in ("train", "val", "test") if f"{p}_images" in d.files]
    if parts == ["train", "val", "test"]:
        X = [d[f"{p}_images"] for p in parts]
        y = np.concatenate([d[f"{p}_labels"].ravel() for p in parts])
        test = np.concatenate([np.full(len(d[f"{p}_labels"]), p == "test") for p in parts])
        return X, y, test, got, "the source's test split"
    img = [k for k in d.files if "image" in k]
    lab = [k for k in d.files if "label" in k]
    if len(img) != 1 or len(lab) != 1:
        raise SystemExit(f"{path.name}: arrays {d.files}, expected one image and one label array")
    X, y = d[img[0]], d[lab[0]].ravel()
    rng = np.random.default_rng(SPLIT_SEED)
    test = np.zeros(len(y), bool)
    test[rng.permutation(len(y))[: int(round(HOLDOUT_SHARE * len(y)))]] = True
    return X, y, test, got, f"{HOLDOUT_SHARE:.0%} of the images drawn by index (seed {SPLIT_SEED})"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--models", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only")
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    raw, out = Path(a.raw), Path(a.out)
    enc = Encoders(Path(a.models), a.threads)
    for key, spec in TASKS.items():
        if a.only and key != a.only:
            continue
        name = f"e38f_{key}"
        if (out / f"{name}.json").exists():
            print(f"{key}: already prepared, skipped", flush=True)
            continue
        X, y, test, got, split = load(raw, key)
        D, Bi, Si, done = [], [], [], 0
        for rgb in batches(X, a.batch):
            if rgb.dtype != np.uint8:
                rgb = np.clip(rgb, 0, 255).astype(np.uint8)
            d, b, s = enc.images(rgb)
            D.append(d), Bi.append(b), Si.append(s)
            done += len(rgb)
            if (done // a.batch) % 20 == 0:
                print(f"  {key} {done}/{len(y)}", flush=True)
        D, Bi, Si = (np.concatenate(v).astype(np.float32) for v in (D, Bi, Si))
        fit = ~test
        cols, groups, desc, stability, dropped = {}, {}, {}, {}, []
        for area, cs in spec["concepts"].items():
            for cname, (present, absent) in cs.items():
                runs = []
                for tpl in spec["templates"]:
                    tb, ts = enc.texts([tpl.format(present), tpl.format(absent)])
                    runs += [Bi @ (tb[0] - tb[1]), Si @ (ts[0] - ts[1])]
                runs = [(r - r[fit].mean()) / (r[fit].std() + 1e-12) for r in runs]
                rho = float(np.mean([spearman(r1[fit], r2[fit]) for r1, r2 in combinations(runs, 2)]))
                stability[cname] = round(rho, 3)
                if rho < STABLE:
                    dropped.append(cname)
                    continue
                cols[cname] = np.mean(runs, axis=0)
                groups.setdefault(area, []).append(cname)
                desc[cname] = f"{present} (against: {absent})"
        C = pd.DataFrame(cols)
        print(key, "stability", stability, "dropped", dropped, flush=True)
        from sklearn.linear_model import Ridge

        Z = (C - C[fit].mean()) / C[fit].std()
        res = D - Ridge(alpha=1.0).fit(Z[fit], D[fit]).predict(Z)
        r2 = 1 - ((res[fit] - res[fit].mean(0)) ** 2).sum() / ((D[fit] - D[fit].mean(0)) ** 2).sum()
        print(key, f"concepts explain {r2:.1%} of the embedding's variance (non-test images)", flush=True)
        df = pd.concat(
            [
                C,
                pd.DataFrame(D, columns=[f"__img_{i}" for i in range(D.shape[1])]),
                pd.DataFrame(res.astype(np.float32), columns=[f"__res_{i}" for i in range(res.shape[1])]),
            ],
            axis=1,
        )
        classes = np.unique(y)
        labels = spec["labels"]
        if len(classes) == 2:  # binary as in stage 2: 1 = the less frequent class among the non-test images
            minor = classes[np.argmin([np.sum(y[fit] == c) for c in classes])]
            df["__y"] = (y == minor).astype(int)
            notes = [f"1 = '{labels[list(classes).index(minor)]}' (the less frequent class)"]
        else:
            df["__y"] = [labels[list(classes).index(v)] for v in y]
            notes = []
        df["__test"] = test
        df.to_parquet(out / f"{name}.parquet", index=False)
        meta = dict(
            name=name,
            title=spec["title"],
            pool="e38",
            stratum="multimodal",
            domain="medical",
            source="Enhanced-MedMNIST (224 px)",
            source_ref=f"convergedmachine/Enhanced-MedMNIST:{key}_224.npz",
            md5=got,
            licence="CC BY 4.0",
            url="https://huggingface.co/datasets/convergedmachine/Enhanced-MedMNIST",
            kind="binary" if len(classes) == 2 else "multiclass",
            target="class",
            labels=[],
            inputs=list(C.columns),
            categorical=[],
            source_groups=groups,
            descriptions=desc,
            grouped=False,
            time_series=False,
            time_features=False,
            entities=False,
            classes={str(k): int(v) for k, v in df["__y"].value_counts().items()},
            notes=notes + [f"hold-out: {split}"],
            embedding="DINOv2-small (facebook/dinov2-small ed25f3a) class token of the 224-pixel image",
            residual="the DINOv2 embedding less its ridge fit on the kept concepts (non-test images, no labels)",
            concepts=dict(
                encoders=[
                    "microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 9f341de",
                    "google/siglip-base-patch16-224 7fd15f0",
                ],
                templates=spec["templates"],
                pairs={c: list(p) for cs in spec["concepts"].values() for c, p in cs.items()},
                stability_rule=f"mean pairwise Spearman of the 6 scores on non-test images >= {STABLE}",
                stability=stability,
                dropped=dropped,
                embedding_variance_explained=round(float(r2), 4),
            ),
            n_rows=int(len(df)),
            n_test=int(test.sum()),
        )
        (out / f"{name}.json").write_text(json.dumps(meta, indent=1))
        print(f"{key} {len(df)} images, {int(test.sum())} in the test set, {len(C.columns)} concepts kept", flush=True)


if __name__ == "__main__":
    main()
