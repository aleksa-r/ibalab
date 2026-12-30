"""E40: one generic image recipe for IBA, without tabular data (EuroSAT, CIFAR-10, DTD) and with it (SKIPP'D).
Plan: docs/results/E40_PLAN.md. The archives come from their official sites (see URL below) into RAW/<set>/.

    WORK=local/results/E40_nonmedical
    python scripts/e40_images.py check local/raw local/models local/prepared   # torch; E38's embedding reproduced
    python scripts/e40_images.py embed local/raw local/models $WORK            # torch
    python scripts/e40_images.py write $WORK
    python scripts/e40_images.py spec experiments                              # E40_images.yaml and E40_solar.yaml
    export IBALAB_EXPANSION=$WORK/prepared
    python -m ibalab.experiments run experiments/E40_images.yaml experiments/E40_solar.yaml --jobs 4 --root $WORK
    python scripts/make_e38.py holdout $WORK/E40_nonmedical/development experiments/E40_images.yaml OUT/E40_holdout.yaml
    python -m ibalab.experiments run experiments/E40_holdout.yaml --jobs 4 --root $WORK
    python scripts/e38_stage3.py faithful experiments/E40_holdout.yaml $WORK/shares.csv
    python scripts/e40_images.py solar $WORK docs/results/E40
    python scripts/e40_images.py report $WORK docs/results/E40
"""

from __future__ import annotations

import hashlib
import io
import json
import pickle
import sys
import tarfile
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

MODELS = {"small": "dinov2-small-ed25f3a", "large": "dinov2-large-47b73ee"}
FILES = {
    "eurosat": ("EuroSAT_RGB.zip", 94658721, "f46e308c4d50d4bf32fedad2d3d62f3b"),
    "cifar10": ("cifar-10-python.tar.gz", 170498071, "c58f30108f718f92721af3b95e74349a"),
    "dtd": ("dtd-r1.0.1.tar.gz", 625239812, None),  # Oxford publishes no checksum
}
TITLE = {"eurosat": "EuroSAT", "cifar10": "CIFAR-10", "dtd": "DTD"}
LICENCE = {"eurosat": "MIT", "cifar10": "none stated", "dtd": "research use"}
URL = {
    "eurosat": "https://zenodo.org/records/7711810",
    "cifar10": "https://www.cs.toronto.edu/~kriz/cifar.html",
    "dtd": "https://www.robots.ox.ac.uk/~vgg/data/dtd/",
}


def sample(y: np.ndarray, n: int, seed: int = 0) -> np.ndarray:
    """Stratified sample of n positions, the same number per class."""
    rng, classes = np.random.default_rng(seed), np.unique(y)
    per = n // len(classes)
    return np.sort(np.concatenate([rng.permutation(np.flatnonzero(y == c))[:per] for c in classes]))


def images(raw: Path, key: str):
    """(name, label, is_test) per image and a function returning image i. Archives are read in place, never unpacked."""
    from PIL import Image

    path = raw / key / FILES[key][0]
    if key == "eurosat":
        z = zipfile.ZipFile(path)
        names = sorted(n for n in z.namelist() if n.lower().endswith(".jpg"))
        y = np.array([n.split("/")[-2] for n in names])
        test = sample(y, 2000)
        rest = np.setdiff1d(np.arange(len(y)), test)
        dev = rest[sample(y[rest], 4000)]
        idx = np.concatenate([dev, test])
        rows = [(names[i], y[i], k >= len(dev)) for k, i in enumerate(idx)]
        return rows, lambda k: Image.open(io.BytesIO(z.read(rows[k][0]))).convert("RGB")
    t = tarfile.open(path)
    if key == "cifar10":

        class Plain(pickle.Unpickler):  # the batches are pickles: allow numpy arrays only
            def find_class(self, module, name):
                if (module.split(".")[0], name) in {
                    ("numpy", "_reconstruct"),
                    ("numpy", "ndarray"),
                    ("numpy", "dtype"),
                    ("_codecs", "encode"),
                }:
                    return super().find_class(module, name)
                raise pickle.UnpicklingError(f"{module}.{name} not allowed")

        def batch(name):
            return Plain(t.extractfile(f"cifar-10-batches-py/{name}"), encoding="bytes").load()

        labels = [c.decode() for c in batch("batches.meta")[b"label_names"]]
        X, rows = [], []
        train = [f"data_batch_{i}" for i in range(1, 6)]
        for part, files, n in (("train", train, 4000), ("test", ["test_batch"], 2000)):
            bs = [batch(f) for f in files]
            D, y = np.concatenate([b[b"data"] for b in bs]), np.concatenate([b[b"labels"] for b in bs])
            pick = sample(y, n)
            X.append(D[pick].reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1))
            rows += [(f"{part}/{i}", labels[y[i]], part == "test") for i in pick]
        X = np.concatenate(X)
        return rows, lambda k: Image.fromarray(X[k])
    rows, blobs = [], {}
    for m in t:  # one pass over the archive
        if m.isfile() and (m.name.endswith(".jpg") or "/labels/" in m.name):
            blobs[m.name] = t.extractfile(m).read()
    for part in ("train1", "val1", "test1"):
        for line in blobs[f"dtd/labels/{part}.txt"].decode().split():
            rows.append((f"dtd/images/{line}", line.split("/")[0], part == "test1"))
    return rows, lambda k: Image.open(io.BytesIO(blobs[rows[k][0]])).convert("RGB")


def encoder(folder: Path):
    import torch
    from transformers import AutoImageProcessor, AutoModel

    device = "mps" if torch.backends.mps.is_available() else "cpu"
    torch.set_num_threads(2)
    proc = AutoImageProcessor.from_pretrained(folder)
    model = AutoModel.from_pretrained(folder, dtype=torch.float32).eval().to(device)

    @torch.no_grad()
    def run(get, n, what):
        t0, E = time.time(), []
        for i in range(0, n, 16):
            x = proc(images=[get(j) for j in range(i, min(i + 16, n))], return_tensors="pt")["pixel_values"]
            E.append(model(x.to(device)).last_hidden_state[:, 0].cpu().numpy())
        E = np.concatenate(E).astype(np.float32)
        assert np.isfinite(E).all() and len(E) == n
        print(what, E.shape, f"{time.time() - t0:.0f}s on {device}", flush=True)
        return E

    return run


def check(raw: Path, models: Path, prepared: Path) -> None:
    from PIL import Image

    d = np.load(raw / "medmnist" / "retinamnist.npz")
    X = d["train_images"][:200]
    old = pd.read_parquet(prepared / "e38_retinamnist.parquet").filter(regex="^__img_").to_numpy()[:200]
    new = encoder(models / MODELS["small"])(lambda i: Image.fromarray(X[i]), len(X), "retinamnist")
    cos = (old * new).sum(1) / np.linalg.norm(old, axis=1) / np.linalg.norm(new, axis=1)
    print("largest difference", np.abs(old - new).max(), "lowest cosine", cos.min())


def embed(raw: Path, models: Path, work: Path) -> None:
    for d in ("raw_lists", "embeddings", "prepared"):
        (work / d).mkdir(parents=True, exist_ok=True)
    for key, (name, size, md5) in FILES.items():
        path = raw / key / name
        h = {a: hashlib.new(a, usedforsecurity=False) for a in ("md5", "sha256")}
        with path.open("rb") as f:
            while b := f.read(1 << 22):
                [v.update(b) for v in h.values()]
        if path.stat().st_size != size or (md5 and h["md5"].hexdigest() != md5):
            raise SystemExit(f"{key}: not the published file")
        rows, _ = images(raw, key)
        t = pd.DataFrame(rows, columns=["image", "y", "test"])
        t.to_csv(work / "raw_lists" / f"{key}.csv", index=False)
        (work / "raw_lists" / f"{key}.sha256").write_text(h["sha256"].hexdigest())
        print(key, t.groupby("test").y.agg(["size", "nunique"]).to_dict(), flush=True)
    for size, folder in MODELS.items():
        run = encoder(models / folder)
        for key in FILES:
            out = work / "embeddings" / f"{key}_{size}.npy"
            if not out.exists():
                rows, get = images(raw, key)
                np.save(out, run(get, len(rows), f"{key} {size}"))


def write(work: Path) -> None:
    for key in FILES:
        t = pd.read_csv(work / "raw_lists" / f"{key}.csv")
        for size, folder in MODELS.items():
            if not (work / "embeddings" / f"{key}_{size}.npy").exists():
                print(key, size, "not embedded yet")
                continue
            E = np.load(work / "embeddings" / f"{key}_{size}.npy")
            assert len(E) == len(t)
            df = pd.DataFrame(E, columns=[f"__img_{i}" for i in range(E.shape[1])])
            df["__y"], df["__test"] = t.y, t.test
            name = f"e40_{key}_{size}"
            p = work / "prepared" / f"{name}.parquet"
            df.to_parquet(p, index=False)
            meta = dict(
                name=name, title=TITLE[key], pool="e40", stratum="multimodal", domain="images", source=TITLE[key],
                licence=LICENCE[key], url=URL[key], kind="multiclass", target="class", labels=[], inputs=[],
                categorical=[], grouped=False, time_series=False, time_features=False, entities=False, rows=len(df),
                embedding=f"{folder} class token ({E.shape[1]} numbers)",
                source_sha256=(work / "raw_lists" / f"{key}.sha256").read_text(),
                sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
            )  # fmt: skip
            (work / "prepared" / f"{name}.json").write_text(json.dumps(meta, indent=1))
            print(name, df.shape, int(df["__test"].sum()), "test")


def tasks() -> list[str]:
    return [f"e40_{k}_{s}" for k in FILES for s in MODELS]


def spec(folder: Path) -> None:
    """Development studies: 6 image tasks (3 sets x 2 encoders) and SKIPP'D with and without the image."""
    import yaml
    from make_expansion_development import BASE, CS, FIXED, GRID, MULTICLASS, OWN_GROUPS, comparison_grids, tag

    def raw(model, params, extra):
        return {
            "transforms.default": ["raw"],
            "iba.representation": "lasso" if model == "lasso" else "raw",
            "estimator.name": "linear" if model == "lasso" else model,
            **({"estimator.params": params} if params else {}),
            **extra,
        }

    recipe = {"embeddings.n_components": 32, "embeddings.probe": "tuned"}
    datasets = []
    for name in tasks():
        v = {}
        for i, setting in enumerate(GRID, 1):
            for c in CS:
                v[f"iba.recipe.G{i:02d}.C{c:g}"] = {
                    **FIXED, **MULTICLASS, **recipe, "embeddings.mode": "probe+class_prototype", **setting,
                    "estimator.params": {"C": c},
                }  # fmt: skip
        grids = comparison_grids("multiclass")
        for model, sets in (
            ("linear", [{"C": c} for c in (0.001, 0.01, *CS)]),
            ("lasso", grids["lasso"]),
            ("lightgbm", grids["lightgbm"]),
        ):
            if model == "lightgbm" and "_dtd_" in name:  # 47 classes: one study with 600 trees took 846 s (plan)
                sets = [p for p in sets if p["n_estimators"] == 200]
            v |= {f"{model}.{tag(p)}": raw(model, p, {}) for p in sets}
        source = {"source": "expansion", "params": {"dataset": name}}
        datasets.append({"id": name, "data": source, "task": {"kind": "multiclass"}, "variants": v})
    v = {}
    for form, emb in {
        "tabular": {"embeddings.mode": "exclude"},
        "today": {},
        "recipe": {**recipe, "embeddings.mode": "probe+prototype"},
    }.items():
        v |= {f"iba.{form}.G{i:02d}": {**FIXED, **OWN_GROUPS, **emb, **g} for i, g in enumerate(GRID, 1)}
    for model in ("linear", "lasso", "lightgbm"):
        for p in comparison_grids("regression")[model]:
            v[f"{model}_tabular.{tag(p)}"] = raw(model, p, {"embeddings.mode": "exclude"})
            v[f"{model}_both.{tag(p)}"] = raw(model, p, {})
    datasets.append({"id": "skippd", "data": {"source": "skippd"}, "task": {"kind": "regression"}, "variants": v})
    question = "One generic image recipe for IBA: does it hold on non-medical images, with and without tables?"
    # two files, because the hold-out step reads only the image sets: SKIPP'D's final test rows stay untouched
    for file, ds in (("E40_images.yaml", datasets[:-1]), ("E40_solar.yaml", datasets[-1:])):
        out = {"name": "E40_nonmedical", "stage": "development", "question": question, "base": BASE, "datasets": ds}
        (folder / file).write_text(yaml.safe_dump(out, sort_keys=False, width=120))
        print(file, sum(len(d["variants"]) for d in ds), "studies")


def solar(work: Path, out: Path) -> None:
    """SKIPP'D, development splits: each form's best setting (RMSE), and the image's gain split by split."""
    best, rows = {}, []
    for p in sorted((work / "E40_nonmedical" / "development" / "skippd").glob("*.json")):
        j = json.loads(p.read_text())
        fam = ".".join(p.stem.split(".")[:2]) if p.stem.startswith("iba.") else p.stem.split(".")[0]
        lits = np.mean([x.get("n_literals", 0) for x in j["splits"]])
        r = (j["metrics"]["rmse"], lits, p.stem, [x["rmse"] for x in j["split_metrics"]])
        if fam not in best or r[:2] < best[fam][:2]:
            best[fam] = r
    for fam, (rmse, lits, name, per) in best.items():
        base = best["iba.tabular" if fam.startswith("iba.") else fam.split("_")[0] + "_tabular"]
        won = sum(a < b for a, b in zip(per, base[3], strict=True))
        rows.append(dict(setting=name, rmse=rmse, literals=lits, against_tabular=rmse / base[0] - 1, splits_better=won))
        print(f"{name:42s} RMSE {rmse:.3f} literals {lits:5.1f} against tabular {rmse / base[0] - 1:+.1%}, "
              f"better on {won} of {len(per)}", np.round(per, 2))  # fmt: skip
    pd.DataFrame(rows).round(4).to_csv(out / "solar.csv", index=False)


def report(work: Path, out: Path) -> None:
    home, rows, loss = work / "E40_nonmedical" / "confirmation", [], {}
    share = pd.read_csv(work / "shares.csv").set_index("task")
    for task in tasks():
        for p in sorted((home / task).glob("*.json")):
            j = json.loads(p.read_text())
            fam = "IBA" if p.stem.startswith("iba.") else p.stem.split(".")[0]
            loss[task, fam] = pd.read_parquet(p.with_suffix(".parquet")).set_index("row").sort_index().loss
            m, iba = j["metrics"], fam == "IBA"
            rows.append(
                dict(task=task[4:], model=fam, setting=p.stem, log_loss=m["log_loss"], accuracy=m["accuracy"],
                     literals=j["splits"][0].get("n_literals") if iba else None,
                     probe_share=share.share_probe[task] if iba else None)
            )  # fmt: skip
    t = pd.DataFrame(rows)
    t.round(4).to_csv(out / "scores.csv", index=False)
    print(t.round(4).to_string(index=False), "\n")
    for task, d in t.groupby("task", sort=False):
        a, r = d[d.model == "IBA"].iloc[0], d[d.model != "IBA"]
        gap, worse = r.accuracy.max() - a.accuracy, a.log_loss / r.log_loss.min() - 1
        print(f"{task}: accuracy {100 * gap:+.1f} points behind, log loss {worse:+.1%};",
              "keeps up" if gap <= 0.01 and worse <= 0.10 else "does not keep up")  # fmt: skip
    for key in FILES:
        for fam in ("IBA", "linear"):
            a, b = loss[f"e40_{key}_large", fam], loss[f"e40_{key}_small", fam]
            assert a.index.equals(b.index)
            g, rng = (a - b).to_numpy(), np.random.default_rng(0)
            lo, hi = np.quantile([g[rng.integers(0, len(g), len(g))].mean() for _ in range(10_000)], [0.025, 0.975])
            print(f"{key} {fam}: large less small {g.mean():+.4f} [{lo:+.4f}, {hi:+.4f}]")


if __name__ == "__main__":
    mode, *a = sys.argv[1:]
    {"check": check, "embed": embed, "write": write, "spec": spec, "solar": solar, "report": report}[mode](
        *map(Path, a)
    )
