"""E38 stage 2 data: named concepts for two development image tasks at 224 x 224 (MedMNIST+), scored by two
contrastive image-text models, plus the DINOv2 embedding of stage 1 and its residual. See docs/HISTORY.md, E38.

Each concept is a pair of descriptions, present against absent, each put into three phrasings. Its score for an
image under one encoder and one phrasing is cos(image, present) - cos(image, absent). The six scores (3 phrasings x
BiomedCLIP and SigLIP) are standardised on the non-test images and averaged. The stability rule is fixed here,
before any label is looked at: a concept is kept if the mean pairwise Spearman correlation of its six scores over
the non-test images is at least STABLE. Kept concepts become inputs, grouped by area (``source_groups``).

Also written: ``__img_*``, the DINOv2-small class token (stage 1's embedding, now from 224-pixel images), and
``__res_*``, what of it the kept concepts do not explain (a ridge regression of the embedding on the concepts,
fitted on the non-test images; no labels are used).

Sources: bloodmnist_224.npz (MD5 equal to MedMNIST's) and breastmnist_224.npz from the Enhanced-MedMNIST mirror on
Hugging Face. The BreastMNIST file holds the 780 images and labels in one array; its MD5 differs from MedMNIST's,
but at every position the image matches the official 28-pixel image (r >= 0.997 after resizing) and the label is
the same, so its order is MedMNIST's train, val, test (546, 78, 156).

    python scripts/e38_concepts.py --raw raw/medmnist224 --models models --out prepared [--only breastmnist]
"""

from __future__ import annotations

import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

STABLE = 0.3
MD5 = {"bloodmnist_224": "b718ff6835fcbdb22ba9eacccd7b2601", "breastmnist_224": "ffff8e06cd7852dd3b31e1ae35db16ae"}
SPLIT_SIZES = {"breastmnist": (546, 78, 156)}

# {task: {"labels": [...], "templates": [...], "concepts": {area: {name: (present, absent)}}}}
TASKS = {
    "breastmnist": {
        "labels": ["malignant", "normal or benign"],
        "title": "Breast ultrasound: malignant against normal or benign (BreastMNIST, 224 px)",
        "templates": ["a breast ultrasound image of {}", "an ultrasound scan showing {}", "{}"],
        "concepts": {
            "shape and orientation": {
                "irregular shape": ("a mass with an irregular shape", "a mass with an oval or round shape"),
                "taller than wide": (
                    "a mass taller than it is wide, not parallel to the skin",
                    "a mass wider than it is tall, parallel to the skin",
                ),
            },
            "margin": {
                "not circumscribed": (
                    "a mass with indistinct, angular or microlobulated margins",
                    "a mass with smooth, well circumscribed margins",
                ),
                "spiculated": ("a mass with spiculated margins", "a mass without spiculation"),
                "echogenic rim": ("a mass surrounded by a thick echogenic halo", "a mass without an echogenic halo"),
            },
            "echo pattern": {
                "hypoechoic": ("a markedly hypoechoic solid mass", "an isoechoic or hyperechoic mass"),
                "heterogeneous": (
                    "a mass with a heterogeneous internal echo pattern",
                    "a mass with a homogeneous internal echo pattern",
                ),
                "anechoic cyst": ("an anechoic fluid-filled cyst", "a solid mass"),
            },
            "posterior features": {
                "shadowing": ("posterior acoustic shadowing behind the mass", "no posterior acoustic shadowing"),
                "enhancement": ("posterior acoustic enhancement behind the mass", "no posterior acoustic enhancement"),
            },
            "associated features": {
                "calcifications": ("microcalcifications within the mass", "no calcifications"),
                "distortion": ("architectural distortion of the surrounding tissue", "normal surrounding tissue"),
                "no mass": ("normal breast tissue without any mass", "a breast mass"),
            },
        },
    },
    "bloodmnist": {
        "labels": [
            "basophil",
            "eosinophil",
            "erythroblast",
            "immature granulocytes",
            "lymphocyte",
            "monocyte",
            "neutrophil",
            "platelet",
        ],
        "title": "Blood cell type from a smear image (BloodMNIST, 224 px)",
        "templates": [
            "a microscopy image of a blood cell with {}",
            "a peripheral blood smear showing a cell with {}",
            "{}",
        ],
        "concepts": {
            "nucleus shape": {
                "segmented nucleus": (
                    "a nucleus segmented into three or more lobes",
                    "a single round unsegmented nucleus",
                ),
                "two lobes": ("a nucleus with two lobes", "a nucleus that is not two-lobed"),
                "kidney-shaped nucleus": ("a kidney-shaped or folded nucleus", "a round nucleus"),
            },
            "nucleus and chromatin": {
                "high nucleus ratio": (
                    "a large nucleus filling most of the cell with a thin rim of cytoplasm",
                    "a small nucleus with abundant cytoplasm",
                ),
                "dense chromatin": ("dense, dark, condensed chromatin", "fine, open, pale chromatin"),
                "no nucleus": ("no nucleus, a small anucleate fragment", "a clearly visible nucleus"),
            },
            "granules": {
                "orange-red granules": (
                    "cytoplasm packed with large orange-red granules",
                    "cytoplasm without coarse granules",
                ),
                "dark purple granules": (
                    "large dark purple granules that obscure the nucleus",
                    "no dark granules over the nucleus",
                ),
                "fine pink granules": ("pale pink cytoplasm with fine granules", "agranular cytoplasm"),
            },
            "cytoplasm colour": {
                "deep blue cytoplasm": ("deep blue basophilic cytoplasm", "pale or pink cytoplasm"),
                "vacuolated cytoplasm": ("grey-blue cytoplasm with vacuoles", "cytoplasm without vacuoles"),
            },
            "size": {
                "very small": (
                    "a very small object, much smaller than a red blood cell",
                    "a cell larger than the surrounding red blood cells",
                ),
                "large cell": ("a large cell", "a small cell"),
            },
        },
    },
}


def md5(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


def load(raw: Path, key: str):
    """Images (uint8, N x 224 x 224 [x 3]), labels and the test flag, in MedMNIST's train, val, test order."""
    path = raw / f"{key}_224.npz"
    got = md5(path)
    if got != MD5[f"{key}_224"]:
        raise SystemExit(f"{path.name}: MD5 {got} is not the one checked")
    d = np.load(path)
    if "images" in d.files:  # the mirror's one-array form (BreastMNIST)
        X, y = d["images"], d["labels"].ravel()
        n = SPLIT_SIZES[key]
        test = np.r_[np.zeros(n[0] + n[1], bool), np.ones(n[2], bool)]
        return X, y, test
    parts = ["train", "val", "test"]
    return (
        [d[f"{p}_images"] for p in parts],
        np.concatenate([d[f"{p}_labels"].ravel() for p in parts]),
        np.concatenate([np.full(len(d[f"{p}_labels"]), p == "test") for p in parts]),
    )


def batches(X, size: int):
    """RGB uint8 batches over one array or a list of split arrays, without joining them in memory."""
    for part in X if isinstance(X, list) else [X]:
        for i in range(0, len(part), size):
            x = part[i : i + size]
            yield np.repeat(x[..., None], 3, axis=-1) if x.ndim == 3 else x


class Encoders:
    def __init__(self, models: Path, threads: int):
        import open_clip
        import torch
        from transformers import AutoImageProcessor, AutoModel, AutoProcessor, SiglipModel

        torch.manual_seed(0)
        torch.set_num_threads(threads)
        self.torch = torch
        self.dino_proc = AutoImageProcessor.from_pretrained(models / "dinov2-small-ed25f3a")
        self.dino = AutoModel.from_pretrained(models / "dinov2-small-ed25f3a").eval()
        # BiomedCLIP from its downloaded folder: register its config with open_clip, load the checkpoint
        bm = models / "biomedclip"
        cfg = json.loads((bm / "open_clip_config.json").read_text())
        from open_clip.factory import _MODEL_CONFIGS

        _MODEL_CONFIGS["biomedclip-local"] = cfg["model_cfg"]
        pre = {f"image_{k}": v for k, v in cfg.get("preprocess_cfg", {}).items() if k in ("mean", "std")}
        self.bm, _, self.bm_pre = open_clip.create_model_and_transforms(
            "biomedclip-local", pretrained=str(bm / "open_clip_pytorch_model.bin"), **pre
        )
        self.bm.eval()
        from open_clip.tokenizer import HFTokenizer

        self.bm_tok = HFTokenizer(str(bm), context_length=256)
        self.sg = SiglipModel.from_pretrained(models / "siglip-base-224").eval()
        self.sg_proc = AutoProcessor.from_pretrained(models / "siglip-base-224")

    def images(self, rgb: np.ndarray):
        from PIL import Image

        torch = self.torch
        pil = [Image.fromarray(x) for x in rgb]
        with torch.no_grad():
            d = self.dino(**self.dino_proc(images=pil, return_tensors="pt")).last_hidden_state[:, 0].numpy().copy()
            b = self.bm.encode_image(torch.stack([self.bm_pre(p) for p in pil]), normalize=True).numpy().copy()
            s = self.sg.get_image_features(**self.sg_proc(images=pil, return_tensors="pt"))
            s = torch.nn.functional.normalize(s, dim=-1).numpy().copy()
        return d, b, s

    def texts(self, texts: list[str]):
        torch = self.torch
        with torch.no_grad():
            b = self.bm.encode_text(self.bm_tok(texts), normalize=True).numpy()
            t = self.sg_proc(text=texts, padding="max_length", return_tensors="pt")
            s = torch.nn.functional.normalize(self.sg.get_text_features(**t), dim=-1).numpy()
        return b, s


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    ra, rb = pd.Series(a).rank().to_numpy(), pd.Series(b).rank().to_numpy()
    return float(np.corrcoef(ra, rb)[0, 1])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--models", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only")
    ap.add_argument("--limit", type=int, default=0, help="first N images only (a dry run; nothing is written)")
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    raw, out = Path(a.raw), Path(a.out)
    enc = Encoders(Path(a.models), a.threads)
    for key, spec in TASKS.items():
        if a.only and key != a.only:
            continue
        name = f"e38c_{key}"
        if not a.limit and (out / f"{name}.json").exists():
            print(f"{key}: already prepared, skipped", flush=True)
            continue
        X, y, test = load(raw, key)
        n = len(y) if not a.limit else a.limit
        D, Bi, Si = [], [], []
        done = 0
        for rgb in batches(X, a.batch):
            d, b, s = enc.images(rgb)
            D.append(d), Bi.append(b), Si.append(s)
            done += len(rgb)
            if (done // a.batch) % 20 == 0:
                print(f"  {key} {done}/{len(y)}", flush=True)
            if done >= n:
                break
        D, Bi, Si = (np.concatenate(v)[:n].astype(np.float32) for v in (D, Bi, Si))
        y, test = y[:n], test[:n]
        fit = ~test
        # concept scores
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
        # residual of the embedding on the kept concepts (no labels)
        from sklearn.linear_model import Ridge

        Z = (C - C[fit].mean()) / C[fit].std()
        res = D - Ridge(alpha=1.0).fit(Z[fit], D[fit]).predict(Z)
        r2 = 1 - ((res[fit] - res[fit].mean(0)) ** 2).sum() / ((D[fit] - D[fit].mean(0)) ** 2).sum()
        print(key, f"concepts explain {r2:.1%} of the embedding's variance (non-test images)", flush=True)
        if a.limit:
            continue
        df = pd.concat(
            [
                C,
                pd.DataFrame(D, columns=[f"__img_{i}" for i in range(D.shape[1])]),
                pd.DataFrame(res.astype(np.float32), columns=[f"__res_{i}" for i in range(res.shape[1])]),
            ],
            axis=1,
        )
        # binary as in prepared/breastmnist: 1 = malignant, the less frequent class (MedMNIST's label 0)
        df["__y"] = (y == 0).astype(int) if len(spec["labels"]) == 2 else [spec["labels"][int(v)] for v in y]
        df["__test"] = test
        df.to_parquet(out / f"{name}.parquet", index=False)
        meta = dict(
            name=name,
            title=spec["title"],
            pool="e38",
            stratum="multimodal",
            domain="medical",
            source="MedMNIST+ (224 px)",
            source_ref=f"convergedmachine/Enhanced-MedMNIST:{key}_224.npz",
            licence="CC BY 4.0",
            url="https://medmnist.com",
            kind="binary" if len(spec["labels"]) == 2 else "multiclass",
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
            notes=(["1 = 'malignant' (the less frequent class)"] if len(spec["labels"]) == 2 else [])
            + ["the source's test images are the hold-out"],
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
