"""E38's extra development image tasks: MedMNIST sets in neither expansion pool, embedded like BreastMNIST.

RetinaMNIST (5 grades of diabetic retinopathy), BloodMNIST (8 blood-cell types) and OrganSMNIST (11 abdominal organs,
sagittal CT) are read from the 28 x 28 files of MedMNIST v2 (the copy expansion_check.py uses; MD5 as MedMNIST
publishes them) and embedded with the same pinned DINOv2-small class token as the expansion's image datasets
(224 x 224 input). Their own test images are the hold-out (``__test``), as for BreastMNIST. They are exploratory
development tasks for E38 only (``pool: e38``): never part of the confirmation, and not in expansion/prepared.csv.
DermaMNIST (cut from HAM10000's images) and PneumoniaMNIST (confirmation) are left out on purpose.

    python scripts/e38_images.py --raw RAW_DIR --model DINOV2_DIR --out PREPARED_DIR
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

MODEL = "facebook/dinov2-small"
REVISION = "ed25f3a31f01632728cabb09d1542f84ab7b0056"
MD5 = {
    "retinamnist": "bd4c0672f1bba3e3a89f0e4e876791e4",
    "bloodmnist": "7053d0359d879ad8a5505303e11de1dc",
    "organsmnist": "e5c39f1af030238290b9557d9503af9d",
}
LABELS = {  # medmnist/info.py
    "retinamnist": ["grade 0", "grade 1", "grade 2", "grade 3", "grade 4"],
    "bloodmnist": [
        "basophil",
        "eosinophil",
        "erythroblast",
        "immature granulocytes",
        "lymphocyte",
        "monocyte",
        "neutrophil",
        "platelet",
    ],
    "organsmnist": [
        "bladder",
        "femur-left",
        "femur-right",
        "heart",
        "kidney-left",
        "kidney-right",
        "liver",
        "lung-left",
        "lung-right",
        "pancreas",
        "spleen",
    ],
}
TITLE = {"retinamnist": "RetinaMNIST", "bloodmnist": "BloodMNIST", "organsmnist": "OrganSMNIST"}


def embed(images: np.ndarray, model_dir: str, batch: int, threads: int) -> np.ndarray:
    import torch
    from transformers import AutoImageProcessor, AutoModel

    torch.manual_seed(0)
    torch.set_num_threads(threads)
    proc = AutoImageProcessor.from_pretrained(model_dir)
    model = AutoModel.from_pretrained(model_dir).eval()
    out = []
    with torch.no_grad():
        for i in range(0, len(images), batch):
            x = images[i : i + batch]
            rgb = np.repeat(x[..., None], 3, axis=-1) if x.ndim == 3 else x
            out.append(
                model(**proc(images=list(rgb), return_tensors="pt")).last_hidden_state[:, 0].numpy().copy()
            )  # copy: a view keeps the batch's whole output alive
            if (i // batch) % 40 == 0:
                print(f"  {min(i + batch, len(images))}/{len(images)}", flush=True)
    return np.concatenate(out).astype(np.float32)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--threads", type=int, default=2)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for key in MD5:
        if (out / f"e38_{key}.json").exists():
            print(f"{key}: already embedded, skipped", flush=True)
            continue
        path = Path(a.raw) / f"{key}.npz"
        md5 = hashlib.md5(path.read_bytes()).hexdigest()
        if md5 != MD5[key]:
            raise SystemExit(f"{key}: MD5 {md5} is not MedMNIST's")
        d = np.load(path)
        parts = ["train", "val", "test"]
        X = np.concatenate([d[f"{p}_images"] for p in parts])
        y = np.concatenate([d[f"{p}_labels"].ravel() for p in parts])
        test = np.concatenate([np.full(len(d[f"{p}_labels"]), p == "test") for p in parts])
        E = embed(X, a.model, a.batch, a.threads)
        df = pd.DataFrame(E, columns=[f"__img_{i}" for i in range(E.shape[1])])
        df["__y"] = [LABELS[key][int(v)] for v in y]
        df["__test"] = test
        p = out / f"e38_{key}.parquet"
        df.to_parquet(p, index=False)
        meta = dict(
            name=f"e38_{key}",
            title=TITLE[key],
            pool="e38",
            stratum="multimodal",
            domain="medical",
            source="MedMNIST v2",
            source_ref=f"albertvillanova/medmnist-v2:data/{key}.npz",
            licence="CC BY 4.0",
            url="https://medmnist.com",
            kind="multiclass",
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
            classes={k: int(v) for k, v in df["__y"].value_counts().items()},
            embedding=f"image embedding from {MODEL} ({E.shape[1]} numbers)",
            encoder={
                "model": MODEL,
                "revision": REVISION,
                "input": "28 x 28 resized to 224 x 224, grey copied to 3 channels",
            },
            notes=["the source's test images are the hold-out", "E38 only: exploratory development task"],
            source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            fails="",
        )
        meta["sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
        (out / f"e38_{key}.json").write_text(json.dumps(meta, indent=1))
        print(key, len(df), "images,", int(test.sum()), "in the test set", flush=True)


if __name__ == "__main__":
    main()
