"""Image datasets of the expansion (MedMNIST): one frozen image encoder turns each image into an embedding.

The encoder is DINOv2 small (facebook/dinov2-small at a pinned revision, Apache 2.0), a self-supervised vision
transformer that is not trained on these images; its class-token output (384 numbers) is stored per image, and the
study reduces it to 32 components on its training rows only. Images are resized to the encoder's 224 x 224 input
(grey levels copied to three channels). The source's own test set is kept as the hold-out (``__test``).

Usage: python scripts/expansion_images.py [--cache DIR]
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from expansion_prepare import ROOT, binary_target, chk, sha256, slug

MODEL = "facebook/dinov2-small"
REVISION = "ed25f3a31f01632728cabb09d1542f84ab7b0056"
LABELS = {  # medmnist/info.py (version 3.0.2)
    "breastmnist": {0: "malignant", 1: "normal or benign"},
    "pneumoniamnist": {0: "normal", 1: "pneumonia"},
}


def embed(images: np.ndarray, batch: int = 64) -> np.ndarray:
    import torch
    from transformers import AutoImageProcessor, AutoModel

    torch.manual_seed(0)
    proc = AutoImageProcessor.from_pretrained(MODEL, revision=REVISION)
    model = AutoModel.from_pretrained(MODEL, revision=REVISION).eval()
    out = []
    with torch.no_grad():
        for i in range(0, len(images), batch):
            x = images[i : i + batch]
            rgb = np.repeat(x[..., None], 3, axis=-1) if x.ndim == 3 else x
            inp = proc(images=list(rgb), return_tensors="pt")
            out.append(model(**inp).last_hidden_state[:, 0].numpy())
            print(f"  {min(i + batch, len(images))}/{len(images)}", flush=True)
    return np.concatenate(out).astype(np.float32)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.environ.get("IBALAB_CACHE", "/tmp/ibcache") + "/expansion")
    args = ap.parse_args()
    cache = Path(args.cache)
    out = cache / "prepared"
    out.mkdir(parents=True, exist_ok=True)
    reg = pd.read_csv(ROOT / "expansion" / "registry.csv")
    reg = reg[(reg["source"] == "MedMNIST v2") & (reg["status"] == "checked")]
    rows = []
    for r in reg.to_dict("records"):
        _, path = chk.check_medmnist(r, cache)
        key = path.stem
        d = np.load(path)
        parts = ["train", "val", "test"]
        X = np.concatenate([d[f"{p}_images"] for p in parts])
        y = np.concatenate([d[f"{p}_labels"].ravel() for p in parts])
        test = np.concatenate([np.full(len(d[f"{p}_labels"]), p == "test") for p in parts])
        E = embed(X)
        names = pd.Series([LABELS[key][int(v)] for v in y])
        yb, pos = binary_target(names)
        df = pd.DataFrame(E, columns=[f"__img_{i}" for i in range(E.shape[1])])
        df["__y"] = yb.to_numpy()
        df["__test"] = test
        name = slug(r["name"])
        p = out / f"{name}.parquet"
        df.to_parquet(p, index=False)
        meta = dict(
            name=name,
            title=r["name"],
            pool=r["pool"],
            stratum=r["stratum"],
            domain=r["domain"],
            source=r["source"],
            source_ref=r["source_ref"],
            licence=r.get("licence"),
            url="https://medmnist.com",
            kind="binary",
            target="class",
            labels=[],
            inputs=[],
            categorical=[],
            grouped=False,
            time_series=False,
            time_features=False,
            entities=False,
            rows_raw=len(df),
            rows=len(df),
            rows_unique=len(df),
            cap="all rows",
            embedding=f"image embedding from {MODEL} ({E.shape[1]} numbers, reduced to 32 components per split)",
            encoder={"model": MODEL, "revision": REVISION, "input": "224 x 224, grey copied to 3 channels"},
            notes=[f"1 = {pos!r} (the less frequent class)", "the source's test images are the hold-out"],
            source_sha256=sha256(path),
            fails="",
        )
        meta["sha256"] = sha256(p)
        (out / f"{name}.json").write_text(json.dumps(meta, indent=1, default=str))
        rows.append(
            dict(
                pool=r["pool"],
                name=name,
                title=r["name"],
                kind="binary",
                rows=len(df),
                inputs=0,
                categorical=0,
                cap="all rows",
                fails="",
                sha256=meta["sha256"],
            )
        )
        print(r["pool"], name, len(df), "images;", int(test.sum()), "in the source's test set", flush=True)
    p = ROOT / "expansion" / "prepared.csv"
    old = pd.read_csv(p) if p.exists() else pd.DataFrame()
    new = pd.DataFrame(rows)
    if not old.empty:
        old = old[~old["name"].isin(new["name"])]
    pd.concat([old, new]).sort_values(["pool", "name"]).to_csv(p, index=False)


if __name__ == "__main__":
    main()
