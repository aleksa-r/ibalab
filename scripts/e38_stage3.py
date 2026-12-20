"""E38 stage 3: how readable the stage-2 image models are, and what reading them costs (docs/HISTORY.md, E38).
Exploratory, development image tasks only (BreastMNIST and BloodMNIST at 224 px, the tasks of stage 2).

  faithful   For each IBA form's stage-2 choice, refitted on the training images and read on the source's test images:
             the share of each prediction carried by each kind of statement (named concepts; class prototypes,
             "looks like a typical <class> case"; probe scores, "the image indicates <class>", on the embedding or on
             what the concepts miss), and the loss when one kind is replaced by its training mean (ablation).
             Shares: the statements' contributions to the predicted class's log-odds against the other classes
             (|weight x standardised value|, the weight centred over the classes), divided by their sum; the mean
             over the test images.
  sizecap    Each IBA form's development choice among the settings whose model has at most CAP literals per class
             (per formula for a binary task), from stage 2's development results; written as a hold-out spec, run
             with `ibalab exp run`.
  onelit     Development studies for the concept forms with one literal per statement (iba.max_literals 1), from
             each form's stage-2 choice with C in {0.1, 1, 10}: the forms stage 2 chose are too large for the cap on
             BloodMNIST (no grid setting has 8 or fewer literals per class); `sizecap` then chooses among them too.
  pictures   For the class prototypes that the chosen concept + prototype models use, the training images closest to
             each prototype, in one picture per task, so a reader can see what "looks like a typical <class> case"
             means.

    IBALAB_EXPANSION=<prepared> python scripts/e38_stage3.py faithful HOLDOUT_SPEC OUT.csv
    python scripts/e38_stage3.py onelit SELECTION_SPEC CHOSEN_JSON OUT.yaml
    python scripts/e38_stage3.py sizecap SELECTION_DIR SELECTION_SPEC CAP OUT.yaml
    IBALAB_EXPANSION=<prepared> python scripts/e38_stage3.py pictures HOLDOUT_SPEC RAW_DIR OUT_DIR
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from ibalab.evaluation import pointwise_loss
from ibalab.experiments import expand, load_spec
from ibalab.pipeline import run_study

KINDS = ("concept", "prototype", "probe")


def kind_of(group: str, variant: str) -> str:
    """What a statement's group is, for the form of ``variant`` (stage 2's forms, scripts/make_e38.py)."""
    if not group.startswith("emb:"):
        return "concept"
    if "residual" in group or ":probe" in group:
        return "probe"
    if "class_prototype" in group:
        return "prototype"
    form = variant.split(".")[1]
    if form == "probe":
        return "probe"
    return "prototype"  # emb:image in proto32 (prototypes found without labels) and in the concept + prototype forms


def _standardised(est, Z):
    m = est.model_
    return m[:-1].transform(Z) if hasattr(m, "steps") and len(m.steps) > 1 else Z


def faithful(spec_path: Path, out: Path) -> None:
    rows = []
    for sid, cfg in expand(load_spec(spec_path)):
        task_id, variant = sid.split("/")
        if not variant.startswith("iba."):
            continue
        res = run_study(cfg)
        for s in res.splits:
            est, Z = s.model
            names = s.info.get("feature_names", [])
            if est.name != "linear" or est.constant_ or len(names) != Z.shape[1]:
                print(sid, "skipped: no linear model on top", flush=True)
                continue
            kinds = np.array([kind_of(n.split(": ", 1)[-1].split(" (")[0], variant) for n in names])
            train, test = s.info["_train"], s.test
            Zs = _standardised(est, Z)
            centre = Zs[train].mean(0)
            coef = np.atleast_2d(est._final().coef_)
            task = cfg.task.kind
            classes = s.info.get("classes")
            P = est.predict(Z[test])
            if coef.shape[0] == 1:  # binary: one log-odds
                contrib = (Zs[test] - centre) * coef[0]
            else:  # multiclass: the predicted class's log-odds against the mean over the classes
                k = np.argmax(P, axis=1)
                W = coef - coef.mean(0, keepdims=True)
                contrib = (Zs[test] - centre) * W[k]
            a = np.abs(contrib)
            tot = a.sum(1, keepdims=True) + 1e-12
            base = float(np.mean(pointwise_loss(task, s.y, P, *([classes] if classes else []))))
            rec = {
                "task": task_id.replace("e38c_", ""),
                "model": ".".join(variant.split(".")[:2]),
                "variant": variant,
                "log_loss": base,
                "statements": int(Z.shape[1]),
                "literals": int(s.info.get("n_literals", 0)),
            }
            for kd in KINDS:
                sel = kinds == kd
                rec[f"n_{kd}"] = int(sel.sum())
                rec[f"share_{kd}"] = float((a[:, sel].sum(1, keepdims=True) / tot).mean()) if sel.any() else 0.0
                if sel.any():  # ablation: this kind at its training mean, the rest as fitted
                    Za = Z[test].copy()
                    Za[:, sel] = Z[train][:, sel].mean(0)
                    Pa = est.predict(Za)
                    rec[f"ablate_{kd}"] = float(
                        np.mean(pointwise_loss(task, s.y, Pa, *([classes] if classes else [])))
                    )
                else:
                    rec[f"ablate_{kd}"] = np.nan
            rows.append(rec)
            print(
                f"{rec['task']:12s} {rec['model']:22s} loss {base:.3f} | share concept {rec['share_concept']:.2f}"
                f" prototype {rec['share_prototype']:.2f} probe {rec['share_probe']:.2f}",
                flush=True,
            )
    pd.DataFrame(rows).to_csv(out, index=False)
    print("wrote", out)


def sizecap(sel_dirs: str, sel_specs: str, cap: int, out: Path) -> None:
    """SELECTION_DIR and SELECTION_SPEC may each be a comma-separated list (stage 2's runs and the onelit runs)."""
    specs = [yaml.safe_load(Path(p).read_text()) for p in sel_specs.split(",")]
    spec = specs[0]
    for extra in specs[1:]:  # merge the variants of the same datasets
        for d, e in zip(spec["datasets"], extra["datasets"]):
            assert d["id"] == e["id"]
            d["variants"] = {**d["variants"], **e["variants"]}
    datasets, chosen, table = [], {}, []
    for d in spec["datasets"]:
        best: dict[str, tuple] = {}
        paths = [p for sd in sel_dirs.split(",") for p in sorted((Path(sd) / d["id"]).glob("iba.*.json"))]
        for p in paths:
            j = json.loads(p.read_text())
            v = j["id"].split("/", 1)[1]
            fam = ".".join(v.split(".")[:2])
            if v not in d["variants"]:
                continue
            val = j["metrics"].get("log_loss", np.nan)
            splits = [s for s in j.get("splits", []) if isinstance(s, dict)]
            lits = float(np.mean([s.get("n_literals", 0) for s in splits] or [0]))
            ncls = max([len(s.get("formula_per_class") or {}) for s in splits] or [0]) or 1
            if lits > cap * ncls or not np.isfinite(val):
                continue
            key = (val, lits, list(d["variants"]).index(v))
            if fam not in best or key < best[fam][0]:
                best[fam] = (key, v)
        chosen[d["id"]] = {f: v for f, (_, v) in best.items()}
        table += [
            {"task": d["id"], "model": f, "variant": v, "dev_log_loss": k[0], "dev_literals": k[1]}
            for f, (k, v) in sorted(best.items())
        ]
        datasets.append(
            {
                **{k: x for k, x in d.items() if k != "variants"},
                "variants": {v: d["variants"][v] for _, v in best.values()},
            }
        )
    out.write_text(
        yaml.safe_dump(
            {
                **{k: v for k, v in spec.items() if k != "datasets"},
                "name": f"{spec['name']}_cap{cap}",
                "stage": "confirmation",
                "datasets": datasets,
            },
            sort_keys=False,
            width=120,
        )
    )
    (out.parent / (out.stem + "_chosen.json")).write_text(json.dumps(chosen, indent=1))
    pd.DataFrame(table).to_csv(out.parent / (out.stem + "_development.csv"), index=False)
    print(out.name, sum(len(d["variants"]) for d in datasets), "hold-out studies; cap", cap, "literals per class")


def onelit(sel_spec: Path, chosen_path: Path, out: Path) -> None:
    spec = yaml.safe_load(sel_spec.read_text())
    chosen = json.loads(chosen_path.read_text())
    datasets = []
    for d in spec["datasets"]:
        variants = {}
        for fam, v in chosen[d["id"]].items():
            if not fam.startswith("iba.concepts"):
                continue
            base = {k: x for k, x in d["variants"][v].items()}
            for c in (0.1, 1.0, 10.0):
                variants[f"{fam}.L1.{v.split('.')[2]}.C{c:g}"] = {
                    **base,
                    "iba.max_literals": 1,
                    "estimator.params": {**base.get("estimator.params", {}), "C": c},
                }
        datasets.append({**{k: x for k, x in d.items() if k != "variants"}, "variants": variants})
    out.write_text(
        yaml.safe_dump(
            {
                **{k: v for k, v in spec.items() if k != "datasets"},
                "name": f"{spec['name']}_onelit",
                "datasets": datasets,
            },
            sort_keys=False,
            width=120,
        )
    )
    print(out.name, sum(len(d["variants"]) for d in datasets), "development studies")


def _proto_name(lit: str) -> str:
    """'emb:image:like_immature granulocytes_2 NOT high' -> 'like_immature granulocytes_2'."""
    import re

    lit = lit.strip().split("emb:image:", 1)[-1]
    return re.sub(r" (NOT high|high|about -?[0-9.e+-]+)$", "", lit)


def _label(name: str, task_id: str) -> str:
    name = name.removeprefix("like_")
    if task_id == "e38c_breastmnist":  # 1 = malignant (scripts/e38_concepts.py)
        name = name.replace("1.0_", "malignant ").replace("0.0_", "benign ")
    return name.replace("_", " ")


def pictures(spec_path: Path, raw: Path, out_dir: Path, per_proto: int = 6) -> None:
    """Training images nearest to each class prototype used by the concept + prototype models."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    from ibalab.embeddings import EmbeddingPredicates
    from ibalab.pipeline import prepare

    out_dir.mkdir(parents=True, exist_ok=True)
    for sid, cfg in expand(load_spec(spec_path)):
        task_id, variant = sid.split("/")
        if not variant.startswith("iba.concepts_cp."):
            continue
        prep = prepare(cfg)
        res = run_study(cfg, prep=prep)
        s = res.splits[0]
        train = s.info["_train"]
        used = sorted(
            {
                _proto_name(lit)
                for fs in (s.info.get("formula_per_class") or {"": s.info.get("formula") or {}}).values()
                for g, f in fs.items()
                if g.startswith("emb:image")
                for lit in f.split(" AND ")
            }
        )
        from ibalab.pipeline import _binary_labels

        E = prep.frame.embeddings["image"]  # rows of the prepared frame: MedMNIST's train, val, test order
        y_all = _binary_labels(prep, train) if prep.task in ("binary", "anomaly") else prep.y_raw
        ep = EmbeddingPredicates("class_prototype", cfg.embeddings.n_components, prep.task, cfg.iba.seed)
        ep.fit(E[train], y_all[train])  # as the pipeline fits the block (same rows, labels and seed)
        names = list(ep.names_)
        En = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-12)
        sys.path.insert(0, str(Path(__file__).parent))
        from e38_concepts import load

        X, _, _ = load(raw, task_id.replace("e38c_", ""))
        imgs = np.concatenate(X) if isinstance(X, list) else X
        if len(imgs) != len(E):
            raise SystemExit(f"{task_id}: {len(imgs)} images for {len(E)} rows")
        fig, axes = plt.subplots(len(used), per_proto, figsize=(per_proto * 1.3, len(used) * 1.45), squeeze=False)
        for r, name in enumerate(used):
            c = ep.centres_[names.index(name)]
            sim = En[train] @ c
            for col, i in enumerate(np.argsort(-sim)[:per_proto]):
                ax = axes[r, col]
                ax.imshow(imgs[train[i]], cmap="gray" if imgs.ndim == 3 else None)
                ax.set_xticks([])
                ax.set_yticks([])
                if col == 0:
                    ax.set_ylabel(_label(name, task_id), fontsize=7, rotation=0, ha="right")
        title = f"{task_id.replace('e38c_', '')}: training images closest to each class prototype used"
        fig.suptitle(title, fontsize=9)
        fig.tight_layout(rect=(0, 0, 1, 1 - 0.35 / fig.get_figheight()))  # room for the title
        p = out_dir / f"{task_id}_prototypes.png"
        fig.savefig(p, dpi=110)
        plt.close(fig)
        print("wrote", p, "prototypes:", ", ".join(used))


if __name__ == "__main__":
    mode, *a = sys.argv[1:]
    {
        "faithful": lambda: faithful(Path(a[0]), Path(a[1])),
        "sizecap": lambda: sizecap(a[0], a[1], int(a[2]), Path(a[3])),
        "onelit": lambda: onelit(Path(a[0]), Path(a[1]), Path(a[2])),
        "pictures": lambda: pictures(Path(a[0]), Path(a[1]), Path(a[2])),
    }[mode]()
