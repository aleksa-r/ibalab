"""HAM10000 (confirmation pool, medical images with patient data): the archive downloaded by hand becomes one
prepared dataset, like the others in expansion/prepared.csv.

The archive is not reachable from a session (its terms are accepted by hand, amendment 3 of expansion/rules.yaml),
so this script reads the downloaded zip: ``HAM10000_metadata.csv`` and the 10,015 dermatoscopic photographs.

* target: ``dx``, the lesion type (7 classes);
* inputs: the image, as an embedding from the same frozen encoder as the MedMNIST datasets (DINOv2 small at the
  revision pinned in expansion_images.py, class token, 384 numbers; the study reduces it to 32 components on its
  training rows), plus age, sex and the body site. These are 600 x 450 photographs, so the encoder's own
  preprocessing applies in full: shortest side to 256, centre crop of 224 x 224;
* dropped: ``dx_type`` (how the diagnosis was confirmed, decided together with the target), the identifiers
  ``image_id`` and ``lesion_id``, and ``dataset`` (the collecting clinic) where the file has it;
* images of one lesion are one group (``lesion_id``): the hold-out and the folds are sets of whole lesions, in the
  seeded order of amendment 5.

No model is fitted on the labels here; they are only counted for the eligibility checks.

    python scripts/expansion_ham10000.py --zip ARCHIVE.zip --model DINOV2_DIR --out PREPARED_DIR
    python scripts/expansion_ham10000.py --register PREPARED_DIR/ham10000.json     # its row in expansion/prepared.csv
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SEED = 712279371  # expansion/rules.yaml
MODEL = "facebook/dinov2-small"
REVISION = "ed25f3a31f01632728cabb09d1542f84ab7b0056"
NAME = "ham10000"
INPUTS = ["age", "sex", "localization"]
CATEGORICAL = ["sex", "localization"]
DROPPED = {
    "dx_type": "how the diagnosis was confirmed: decided together with the target",
    "image_id": "identifier",
    "lesion_id": "identifier (the group for splits)",
    "dataset": "the collecting clinic: an identifier of the source",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def embed(z: zipfile.ZipFile, members: list[str], model_dir: str, batch: int, threads: int) -> np.ndarray:
    import torch
    from PIL import Image
    from transformers import AutoImageProcessor, AutoModel

    torch.manual_seed(0)
    torch.set_num_threads(threads)
    proc = AutoImageProcessor.from_pretrained(model_dir)
    model = AutoModel.from_pretrained(model_dir).eval()
    out = []
    with torch.no_grad():
        for i in range(0, len(members), batch):
            imgs = [Image.open(io.BytesIO(z.read(m))).convert("RGB") for m in members[i : i + batch]]
            inp = proc(images=imgs, return_tensors="pt")
            out.append(model(**inp).last_hidden_state[:, 0].numpy())
            if (i // batch) % 20 == 0:
                print(f"  {min(i + batch, len(members))}/{len(members)}", flush=True)
    return np.concatenate(out).astype(np.float32)


def prepare(zip_path: Path, model_dir: str, out: Path, batch: int, threads: int, limit: int | None) -> None:
    z = zipfile.ZipFile(zip_path)
    names = z.namelist()
    meta_name = next(n for n in names if n.rsplit("/", 1)[-1] == "HAM10000_metadata.csv")
    meta_bytes = z.read(meta_name)
    df = pd.read_csv(io.BytesIO(meta_bytes))
    # the archive holds every image twice (two spellings of the folder names): the first copy of each is used
    member: dict[str, str] = {}
    for n in sorted(names):
        if n.lower().endswith(".jpg"):
            member.setdefault(n.rsplit("/", 1)[-1][:-4], n)
    missing = [i for i in df["image_id"] if i not in member]
    if missing:
        raise SystemExit(f"{len(missing)} images of the metadata are not in the archive, e.g. {missing[:3]}")
    rows_raw = len(df)
    df["__group"] = df["lesion_id"].astype(str)
    groups = df["__group"].drop_duplicates().to_numpy()
    rng = np.random.default_rng(SEED)  # groups in seeded random order, as in expansion_prepare.py
    rank = dict(zip(groups[rng.permutation(len(groups))], range(len(groups)), strict=True))
    df = df.iloc[np.argsort(df["__group"].map(rank).to_numpy(), kind="stable")].reset_index(drop=True)
    if limit:
        df = df.iloc[:limit].copy()
    df["__y"] = df["dx"].astype(str)
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    for c in CATEGORICAL:
        df[c] = df[c].astype("string")
    E = embed(z, [member[i] for i in df["image_id"]], model_dir, batch, threads)
    keep = df[INPUTS + ["__y", "__group"]].copy()
    emb = pd.DataFrame(E, columns=[f"__img_{i}" for i in range(E.shape[1])])
    keep = pd.concat([keep, emb], axis=1)
    fails = []
    vc = keep["__y"].value_counts()
    if len(keep) < 500:
        fails.append(f"{len(keep)} rows (under 500)")
    if vc.min() < 20:
        fails.append(f"smallest class {int(vc.min())} rows (under 20)")
    out.mkdir(parents=True, exist_ok=True)
    p = out / f"{NAME}.parquet"
    keep.to_parquet(p, index=False)
    meta = dict(
        name=NAME,
        title="HAM10000",
        pool="confirmation",
        stratum="multimodal",
        domain="medical",
        source="Harvard Dataverse",
        source_ref="doi:10.7910/DVN/DBW86T",
        licence="CC BY-NC 4.0, terms accepted at download",
        url="https://doi.org/10.7910/DVN/DBW86T",
        kind="multiclass",
        target="dx",
        labels=[],
        inputs=INPUTS,
        categorical=CATEGORICAL,
        grouped=True,
        group_on="lesion_id",
        time_series=False,
        time_features=False,
        entities=False,
        rows_raw=rows_raw,
        rows=len(keep),
        rows_unique=len(keep),
        cap="all rows",
        classes={str(k): int(v) for k, v in vc.items()},
        lesions=int(keep["__group"].nunique()),
        embedding=f"image embedding from {MODEL} ({E.shape[1]} numbers, reduced to 32 components per split)",
        encoder={"model": MODEL, "revision": REVISION, "input": "shortest side to 256, centre crop 224 x 224"},
        dropped={c: why for c, why in DROPPED.items() if c in df.columns},
        notes=[
            "read from the archive downloaded by hand (the copy on Kaggle of the Dataverse files: the metadata "
            "file and both image folders)",
            f"{int(keep['age'].isna().sum())} rows without an age",
        ],
        source_sha256={"HAM10000_metadata.csv": hashlib.sha256(meta_bytes).hexdigest(), "archive": sha256(zip_path)},
        fails="; ".join(fails),
    )
    meta["sha256"] = sha256(p)
    (out / f"{NAME}.json").write_text(json.dumps(meta, indent=1, default=str))
    print(
        NAME, len(keep), "images of", meta["lesions"], "lesions; classes", meta["classes"], "; fails:", fails or "none"
    )


def register(meta_path: Path) -> None:
    m = json.loads(meta_path.read_text())
    row = dict(
        pool=m["pool"],
        name=m["name"],
        title=m["title"],
        kind=m["kind"],
        rows=m["rows"],
        inputs=len(m["inputs"]),
        categorical=len(m["categorical"]),
        cap=m["cap"],
        fails=m["fails"],
        sha256=m["sha256"],
    )
    p = ROOT / "expansion" / "prepared.csv"
    old = pd.read_csv(p)
    old = old[old["name"] != row["name"]]
    pd.concat([old, pd.DataFrame([row])]).sort_values(["pool", "name"]).to_csv(p, index=False)
    print("expansion/prepared.csv:", row)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip")
    ap.add_argument("--model", help="folder with the encoder's files at the pinned revision")
    ap.add_argument("--out")
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--limit", type=int, help="only the first rows (a dry run)")
    ap.add_argument("--register", help="a prepared ham10000.json: write its row to expansion/prepared.csv")
    a = ap.parse_args()
    if a.register:
        register(Path(a.register))
    else:
        prepare(Path(a.zip), a.model, Path(a.out), a.batch, a.threads, a.limit)


if __name__ == "__main__":
    main()
