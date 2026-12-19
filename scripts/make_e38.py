"""Specs for E38, image embeddings (docs/HISTORY.md, "Planned: E38"), stage 1: which form of an image embedding lets
IBA reason about images. Exploratory, development tasks only: BreastMNIST and the extra MedMNIST sets of
scripts/e38_images.py; never a confirmation task.

Forms, each its own IBA study family over the recipe's 16 grid settings (with C for classification):
  proto32      the recipe: 32 prototypes (k-means of the training embeddings), one group
  proto8       8 prototypes, one group
  classproto   32 prototypes found within the classes ("looks like a typical <class> case"), one group
  pca32x8      32 principal components in 4 groups of 8: a capacity check only, the attributes mean nothing
  probe        a probe's score per class ("the image indicates <class>"), out-of-fold on the training rows
  probe_cp     the probe and the class prototypes, each its own group
References on the 384 raw numbers (the comparison models always read the whole embedding), as in E36/E37:
linear, lasso and LightGBM with E19's grids.

    IBALAB_EXPANSION=<prepared> python scripts/make_e38.py selection OUT
    IBALAB_EXPANSION=<prepared> python scripts/make_e38.py stage2 OUT
    python scripts/make_e38.py holdout SELECTION_DIR SELECTION_SPEC OUT
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
import yaml
from make_expansion_development import BASE, FIXED, GRID, MULTICLASS, comparison_grids, tag

TASKS = ["breastmnist", "e38_retinamnist", "e38_bloodmnist", "e38_organsmnist"]
FORMS = {
    "proto32": {"embeddings.mode": "prototype", "embeddings.n_components": 32},
    "proto8": {"embeddings.mode": "prototype", "embeddings.n_components": 8},
    "classproto": {"embeddings.mode": "class_prototype", "embeddings.n_components": 32},
    "pca32x8": {"embeddings.mode": "pca", "embeddings.n_components": 32, "embeddings.group_size": 8},
    "probe": {"embeddings.mode": "probe", "embeddings.n_components": 32},
    "probe_cp": {"embeddings.mode": "probe+class_prototype", "embeddings.n_components": 32},
}
CS = (0.1, 1.0, 10.0)
PRIMARY = {"binary": "log_loss", "multiclass": "log_loss"}


def selection(out: Path) -> None:
    prepared = Path(os.environ["IBALAB_EXPANSION"])
    datasets = []
    for name in TASKS:
        kind = json.loads((prepared / f"{name}.json").read_text())["kind"]
        fixed = {**FIXED, **(MULTICLASS if kind == "multiclass" else {})}
        variants = {}
        for form, emb in FORMS.items():
            for i, setting in enumerate(GRID, 1):
                for c in CS:
                    variants[f"iba.{form}.G{i:02d}.C{c:g}"] = {**fixed, **emb, **setting, "estimator.params": {"C": c}}
        grids = comparison_grids(kind)
        for model in ("linear", "lasso", "lightgbm"):
            for params in grids[model]:
                variants[f"{model}.{tag(params)}.raw"] = {
                    "transforms.default": ["raw"],
                    "iba.representation": "lasso" if model == "lasso" else "raw",
                    "estimator.name": "linear" if model == "lasso" else model,
                    **({"estimator.params": params} if params else {}),
                }
        datasets.append(
            {
                "id": name,
                "data": {"source": "expansion", "params": {"dataset": name}},
                "task": {"kind": kind},
                "variants": variants,
            }
        )
    spec = {
        "name": "E38_image_embeddings",
        "stage": "development",
        "question": "E38 stage 1: which form of an image embedding (prototypes, class prototypes, a probe, both, or "
        "components in several groups) lets IBA reason about images? Development image tasks only.",
        "base": BASE,
        "datasets": datasets,
    }
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, len(datasets), "tasks,", sum(len(d["variants"]) for d in datasets), "studies")


STAGE2_TASKS = ["e38c_breastmnist", "e38c_bloodmnist"]


def stage2_forms(concept_groups: list[str]) -> dict[str, dict]:
    """Stage 2 (named concepts) and stage 1's forms on the same 224-pixel embedding. Concepts are inputs grouped by
    area; "residual" is the embedding less what the concepts explain (scripts/e38_concepts.py)."""
    no_c = list(concept_groups)
    return {
        "proto32": {
            "embeddings.mode": "prototype",
            "embeddings.n_components": 32,
            "groups.exclude": no_c + ["emb:residual"],
        },
        "probe": {"embeddings.mode": "probe", "embeddings.n_components": 32, "groups.exclude": no_c + ["emb:residual"]},
        "probe_cp": {
            "embeddings.mode": "probe+class_prototype",
            "embeddings.n_components": 32,
            "groups.exclude": no_c + ["emb:residual"],
        },
        "concepts": {"embeddings.mode": "exclude"},
        "concepts_cp": {
            "embeddings.mode": "class_prototype",
            "embeddings.n_components": 32,
            "groups.exclude": ["emb:residual"],
        },
        "concepts_res": {"embeddings.mode": "probe", "embeddings.n_components": 32, "groups.exclude": ["emb:image"]},
        "concepts_cp_res": {
            "embeddings.mode": "class_prototype",
            "embeddings.n_components": 32,
            "embeddings.block_modes": {"residual": "probe"},
        },
    }


def stage2(out: Path) -> None:
    prepared = Path(os.environ["IBALAB_EXPANSION"])
    datasets = []
    for name in STAGE2_TASKS:
        meta = json.loads((prepared / f"{name}.json").read_text())
        kind, cgroups = meta["kind"], list(meta["source_groups"])
        fixed = {**FIXED, **(MULTICLASS if kind == "multiclass" else {})}
        variants = {}
        for form, emb in stage2_forms(cgroups).items():
            for i, setting in enumerate(GRID, 1):
                for c in CS:
                    variants[f"iba.{form}.G{i:02d}.C{c:g}"] = {**fixed, **emb, **setting, "estimator.params": {"C": c}}
        grids = comparison_grids(kind)
        inputs = {
            "emb": {"groups.exclude": cgroups + ["emb:residual"]},  # the embedding alone, as stage 1
            "cemb": {"groups.exclude": ["emb:residual"]},  # concepts and the embedding
            "concepts": {"embeddings.mode": "exclude"},  # concepts alone
        }
        for model in ("linear", "lasso", "lightgbm"):
            for what, sel in inputs.items():
                if model == "lightgbm" and what != "emb":
                    continue
                for params in grids[model]:
                    variants[f"{model}_{what}.{tag(params)}"] = {
                        "transforms.default": ["raw"],
                        "iba.representation": "lasso" if model == "lasso" else "raw",
                        "estimator.name": "linear" if model == "lasso" else model,
                        **sel,
                        **({"estimator.params": params} if params else {}),
                    }
        datasets.append(
            {
                "id": name,
                "data": {"source": "expansion", "params": {"dataset": name}},
                "task": {"kind": kind},
                "variants": variants,
            }
        )
    spec = {
        "name": "E38_concepts",
        "stage": "development",
        "question": "E38 stage 2: do named concepts from two contrastive image-text models, alone or with class "
        "prototypes and a probe on what they miss, let IBA reason about images? Development image tasks at 224 px.",
        "base": BASE,
        "datasets": datasets,
    }
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, len(datasets), "tasks,", sum(len(d["variants"]) for d in datasets), "studies")


FRESH_TASKS = ["e38f_pneumoniamnist", "e38f_braintumormrimnist", "e38f_breastcancermnist"]


def fresh(out: Path) -> None:
    """E38 stage 4: the image form carried forward from stage 3 (named concepts + class prototypes + a probe on the
    residual, one literal per statement) on three tasks not used before, with stage 2's comparisons. Development
    selection on the non-test images, then `holdout` as in stage 2. Plan and claims: docs/results/E38_FRESH_PLAN.md."""
    prepared = Path(os.environ["IBALAB_EXPANSION"])
    forms_all = None
    datasets = []
    for name in FRESH_TASKS:
        meta = json.loads((prepared / f"{name}.json").read_text())
        kind, cgroups = meta["kind"], list(meta["source_groups"])
        fixed = {**FIXED, **(MULTICLASS if kind == "multiclass" else {})}
        forms_all = stage2_forms(cgroups)
        variants = {}
        # the carried-forward form: every grid setting with one literal per statement (8 distinct settings)
        one = []
        for setting in GRID:
            s1 = {**setting, "iba.max_literals": 1}
            if s1 not in one:
                one.append(s1)
        for i, setting in enumerate(one, 1):
            for c in CS:
                variants[f"iba.recipe.L{i:02d}.C{c:g}"] = {
                    **fixed,
                    **forms_all["concepts_cp_res"],
                    **setting,
                    "estimator.params": {"C": c},
                }
        for form in ("concepts_cp_res", "probe_cp", "concepts"):  # stage 2's forms, for comparison
            for i, setting in enumerate(GRID, 1):
                for c in CS:
                    variants[f"iba.{form}.G{i:02d}.C{c:g}"] = {
                        **fixed,
                        **forms_all[form],
                        **setting,
                        "estimator.params": {"C": c},
                    }
        grids = comparison_grids(kind)
        inputs = {
            "emb": {"groups.exclude": cgroups + ["emb:residual"]},
            "cemb": {"groups.exclude": ["emb:residual"]},
            "concepts": {"embeddings.mode": "exclude"},
        }
        for model in ("linear", "lasso", "lightgbm"):
            for what, sel in inputs.items():
                if model == "lightgbm" and what != "emb":
                    continue
                for params in grids[model]:
                    variants[f"{model}_{what}.{tag(params)}"] = {
                        "transforms.default": ["raw"],
                        "iba.representation": "lasso" if model == "lasso" else "raw",
                        "estimator.name": "linear" if model == "lasso" else model,
                        **sel,
                        **({"estimator.params": params} if params else {}),
                    }
        datasets.append(
            {
                "id": name,
                "data": {"source": "expansion", "params": {"dataset": name}},
                "task": {"kind": kind},
                "variants": variants,
            }
        )
    spec = {
        "name": "E38_fresh",
        "stage": "development",
        "question": "E38 stage 4: does the image form chosen in stages 1-3 (named concepts + class prototypes + a probe "
        "on the residual, one literal per statement) hold on three image tasks not used before?",
        "base": BASE,
        "datasets": datasets,
    }
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, len(datasets), "tasks,", sum(len(d["variants"]) for d in datasets), "studies")


def holdout(sel_dir: Path, sel_spec: Path, out: Path) -> None:
    """Each form's and each reference's development choice, scored once on the source's test images."""
    spec = yaml.safe_load(sel_spec.read_text())
    datasets, chosen = [], {}
    for d in spec["datasets"]:
        best: dict[str, tuple] = {}
        for p in (sel_dir / d["id"]).glob("*.json"):
            j = json.loads(p.read_text())
            v = j["id"].split("/", 1)[1]
            fam = ".".join(v.split(".")[:2]) if v.startswith("iba.") else v.split(".")[0]
            val = j["metrics"].get(PRIMARY[j["config"]["task"]["kind"]], np.nan)
            lits = np.mean([s.get("n_literals", 0) for s in j.get("splits", []) if isinstance(s, dict)] or [0])
            key = (val, lits, list(d["variants"]).index(v))
            if np.isfinite(val) and (fam not in best or key < best[fam][0]):
                best[fam] = (key, v)
        chosen[d["id"]] = {f: v for f, (_, v) in best.items()}
        datasets.append(
            {
                **{k: x for k, x in d.items() if k != "variants"},
                "variants": {v: d["variants"][v] for _, v in best.values()},
            }
        )
    out.write_text(
        yaml.safe_dump(
            {**{k: v for k, v in spec.items() if k != "datasets"}, "stage": "confirmation", "datasets": datasets},
            sort_keys=False,
            width=120,
        )
    )
    (out.parent / (out.stem + "_chosen.json")).write_text(json.dumps(chosen, indent=1))
    print(out.name, sum(len(d["variants"]) for d in datasets), "hold-out studies")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    mode, *a = sys.argv[1:]
    {
        "selection": lambda: selection(Path(a[0])),
        "stage2": lambda: stage2(Path(a[0])),
        "fresh": lambda: fresh(Path(a[0])),
        "holdout": lambda: holdout(*map(Path, a)),
    }[mode]()
