"""E47: E40's generic image recipe on Mars from orbit (HiRISE landmarks v3.2, Zenodo 4002935, CC BY 4.0).
Plan: docs/results/E47_PLAN.md. The archive goes into RAW/hirise/.

    WORK=local/results/E47_mars
    python scripts/e47_mars.py embed local/raw local/models $WORK              # torch
    python scripts/e47_mars.py write $WORK
    python scripts/e47_mars.py spec experiments                                # E47_mars.yaml
    export IBALAB_EXPANSION=$WORK/prepared
    python -m ibalab.experiments run experiments/E47_mars.yaml --jobs 4 --root $WORK
    python scripts/make_e38.py holdout $WORK/E47_mars/development experiments/E47_mars.yaml OUT/E47_mars_holdout.yaml
    python -m ibalab.experiments run experiments/E47_mars_holdout.yaml --jobs 4 --root $WORK
    python scripts/e38_stage3.py faithful experiments/E47_mars_holdout.yaml $WORK/shares.csv
    python scripts/e47_mars.py report $WORK docs/results/E47
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path

import e40_images as e40
import numpy as np
import pandas as pd

ZIP, MD5, ROOT = "hirise-map-proj-v3_2.zip", "236d9c627db1a5970e77a01a8c8a035a", "hirise-map-proj-v3_2/"
AUGMENTED = re.compile(r"-(r90|r180|r270|fh|fv|brt)\.jpg$")


def tasks() -> list[str]:
    return [f"e47_mars_{s}" for s in e40.MODELS]


def landmarks(z: zipfile.ZipFile) -> pd.DataFrame:
    """The original landmarks once each: development rows by source image in the plan's order, then the test rows."""
    text = z.read(ROOT + "landmarks_map-proj-v3_2_classmap.csv").decode()
    name = {a: b for a, b in csv.reader(io.StringIO(text))}
    lines = z.read(ROOT + "labels-map-proj_v3_2_train_val_test.txt").decode().splitlines()
    rows = sorted({tuple(x.split()) for x in lines if x.strip() and not AUGMENTED.search(x.split()[0])})
    t = pd.DataFrame(rows, columns=["image", "y", "part"])
    t["y"], t["source"] = t.y.map(name), t.image.str.split("_").str[:3].str.join("_")
    t["test"] = t.part == "test"
    dev = t[~t.test]
    M = pd.crosstab(dev.source, dev.y)
    m, rng, best = M.to_numpy(), np.random.default_rng(0), None
    for _ in range(20_000):
        p = rng.permutation(len(m))
        q = np.stack([m[c].sum(0) for c in np.array_split(p, 4)])
        s = np.abs(q / m.sum(0) - 0.25).max()
        if best is None or s < best[0]:
            best = (s, p)
    order = {M.index[i]: k for k, i in enumerate(best[1])}
    t["order"] = t.source.map(order).fillna(len(order)).astype(int)
    t = t.sort_values(["test", "order", "source", "image"], kind="stable").reset_index(drop=True)
    assert len(t) == 10815 and t.test.sum() == 1793 and t.image.is_unique
    assert not set(t.source[t.test]) & set(t.source[~t.test])
    return t


def embed(raw: Path, models: Path, work: Path) -> None:
    from PIL import Image

    for d in ("embeddings", "prepared"):
        (work / d).mkdir(parents=True, exist_ok=True)
    path = raw / "hirise" / ZIP
    if hashlib.md5(path.read_bytes(), usedforsecurity=False).hexdigest() != MD5:
        raise SystemExit("not the published file")
    z = zipfile.ZipFile(path)
    t = landmarks(z)
    t.to_csv(work / "landmarks.csv", index=False)
    print(t.groupby("test").agg(n=("y", "size"), classes=("y", "nunique"), sources=("source", "nunique")), flush=True)

    def get(i):
        return Image.open(io.BytesIO(z.read(f"{ROOT}map-proj-v3_2/{t.image[i]}"))).convert("RGB")

    for size, folder in e40.MODELS.items():
        out = work / "embeddings" / f"mars_{size}.npy"
        if not out.exists():
            np.save(out, e40.encoder(models / folder)(get, len(t), f"mars {size}"))


def write(work: Path) -> None:
    t = pd.read_csv(work / "landmarks.csv")
    for size, folder in e40.MODELS.items():
        E = np.load(work / "embeddings" / f"mars_{size}.npy")
        df = pd.DataFrame(E, columns=[f"__img_{i}" for i in range(E.shape[1])])
        df["__y"], df["__test"], df["__group"] = t.y, t.test, t.source
        p = work / "prepared" / f"e47_mars_{size}.parquet"
        df.to_parquet(p, index=False)
        meta = dict(
            name=p.stem, title="Mars orbital images (HiRISE v3.2)", pool="e47", stratum="multimodal", domain="science",
            source="Zenodo 4002935", licence="CC BY 4.0", url="https://zenodo.org/records/4002935", kind="multiclass",
            target="class", labels=[], inputs=[], categorical=[], grouped=True, group_on="source image",
            time_series=False, time_features=False, entities=False, rows=len(df),
            embedding=f"{folder} class token ({E.shape[1]} numbers)",
            sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
        )  # fmt: skip
        p.with_suffix(".json").write_text(json.dumps(meta, indent=1))
        print(p.stem, df.shape)


def spec(folder: Path) -> None:
    e40.tasks = tasks
    with tempfile.TemporaryDirectory() as tmp:
        e40.spec(Path(tmp))
        s = (Path(tmp) / "E40_images.yaml").read_text()
    s = s.replace("name: E40_nonmedical", "name: E47_mars", 1)
    (folder / "E47_mars.yaml").write_text(s)


def report(work: Path, out: Path) -> None:
    from sklearn.metrics import balanced_accuracy_score, recall_score

    import ibalab.pipeline as pl
    from ibalab.experiments import expand, load_spec

    t = pd.read_csv(work / "landmarks.csv")
    share = pd.read_csv(work / "shares.csv").set_index("task").share_probe
    y, source = t.y[t.test].to_numpy(), t.source[t.test].to_numpy()
    rows, recall, loss = [], {}, {}
    for sid, cfg in expand(load_spec(Path("experiments/E47_mars_holdout.yaml"))):
        task, v = sid.split("/")
        fam = "IBA" if v.startswith("iba.") else v.split(".")[0]
        res = pl.run_study(cfg)  # the same fit as the recorded one: checked below
        r = res.splits[0]
        est, Z = r.model
        P = est.predict(Z[r.test])
        pred = np.array(est.classes_)[P.argmax(1)]
        old = json.loads((work / "E47_mars" / "confirmation" / f"{sid}.json").read_text())["metrics"]
        assert list(r.test) == list(np.flatnonzero(t.test)) and abs(old["log_loss"] - res.metrics["log_loss"]) < 1e-6
        ba = balanced_accuracy_score(y, pred)
        assert abs(ba - old["balanced_accuracy"]) < 1e-9, (ba, old)
        loss[task, fam] = res.predictions.set_index("row").sort_index().loss.to_numpy()
        rows.append((task[9:], fam, v, old["log_loss"], old["accuracy"], ba, r.info.get("n_literals"),
                     share[task] if fam == "IBA" else None))  # fmt: skip
        recall[task[9:], fam] = pd.Series(recall_score(y, pred, average=None, labels=sorted(set(y))), sorted(set(y)))
    d = pd.DataFrame(
        rows, columns=["size", "model", "setting", "log_loss", "acc", "bal_acc", "literals", "score_share"]
    )
    d.round(4).to_csv(out / "scores.csv", index=False)
    print(d.round(4).to_string(index=False), "\n")
    n = pd.Series(y).value_counts().rename("test images")
    r = pd.DataFrame({" ".join(k): v for k, v in recall.items()}).round(3).join(n).rename_axis("class")
    r.to_csv(out / "recall.csv")
    print(r.round(2).to_string(), "\n")
    for size, g in d.groupby("size", sort=False):
        a, r = g[g.model == "IBA"].iloc[0], g[g.model != "IBA"]
        gap, worse = r.bal_acc.max() - a.bal_acc, a.log_loss / r.log_loss.min() - 1
        print(f"{size}: balanced accuracy {100 * gap:+.1f} points behind, log loss {worse:+.1%};",
              "keeps up" if gap <= 0.02 and worse <= 0.10 else "does not keep up")  # fmt: skip
    groups = [np.flatnonzero(source == s) for s in np.unique(source)]
    for fam in ("IBA", "linear"):
        g, rng = loss["e47_mars_large", fam] - loss["e47_mars_small", fam], np.random.default_rng(0)
        draws = [g[np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))])].mean()
                 for _ in range(10_000)]  # fmt: skip
        lo, hi = np.quantile(draws, [0.025, 0.975])
        print(f"{fam}: large less small {g.mean():+.4f} [{lo:+.4f}, {hi:+.4f}] over source images")


if __name__ == "__main__":
    mode, *a = sys.argv[1:]
    {"embed": embed, "write": write, "spec": spec, "report": report}[mode](*map(Path, a))
