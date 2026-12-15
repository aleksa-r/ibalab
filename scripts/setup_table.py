"""Write the README's table of modelling variants: for every task, the IBA set-ups confirmed on the hold-out and the
settings of the comparison models, read from the experiment specs (so the table shows what was run).

Fills the block ``setups`` of README.md and README.sr.md.

    python scripts/setup_table.py
"""

from __future__ import annotations

import re
from pathlib import Path

from readme_blocks import fill

from ibalab.config import StudyConfig
from ibalab.experiments import expand, load_spec

ROOT = Path(__file__).resolve().parents[1]
# spec -> (readable family, overall family, default family)
SPECS = {
    "E12_confirmation": ("tuned_readable", "tuned_overall", "default_iba"),
    "E15_second_datasets_confirmation": ("recipe", "recipe_abc", "default_iba"),
    "E11_stocknet_confirmation": ("both_prototypes_abc", None, "both_prototypes"),
    "E18_multilabel_confirmation": ("recipe", "recipe_abc", "default_iba"),
}
WORDS = {
    "en": {
        "expert": "expert groups",
        "none": "one variable per group",
        "single": "one group",
        "clustered": "groups by {m}",
        "minmax": "min-max",
        "rank": "rank",
        "about": "+ 'about'",
        "lit": "≤{v} literals",
        "lit_sqrt": "≤√n literals",
        "lit_log2": "≤1+log₂n literals",
        "auto_tf": "transformations chosen per group",
        "search": "{alg} search (3 seeds)",
        "statements": "two statements per group",
        "llm": "language-model start",
        "nosearch": "no search",
        "log": "log link",
        "temperature": "temperature-calibrated",
        "per_class": "per class",
        "emb": "embeddings: {m}",
        "untuned": "standard settings",
    },
    "sr": {
        "expert": "ekspertske grupe",
        "none": "jedna promenljiva po grupi",
        "single": "jedna grupa",
        "clustered": "grupe iz klasterovanja ({m})",
        "minmax": "min-max",
        "rank": "rang",
        "about": "+ 'oko'",
        "lit": "≤{v} literala",
        "lit_sqrt": "≤√n literala",
        "lit_log2": "≤1+log₂n literala",
        "auto_tf": "transformacije se biraju po grupi",
        "search": "{alg} pretraga (3 semena)",
        "statements": "dva iskaza po grupi",
        "llm": "početak iz jezičkog modela",
        "nosearch": "bez pretrage",
        "log": "log-veza",
        "temperature": "kalibrisano temperaturom",
        "per_class": "po klasi",
        "emb": "reprezentacije: {m}",
        "untuned": "standardna podešavanja",
    },
}
TERMS_SR = {  # method, embedding mode, model and setting names in the Serbian table
    "hierarchical": "hijerarhijsko",
    "spectral": "spektralno",
    "kmeans": "k-means",
    "varclus": "VARCLUS",
    "prototype": "prototipovi",
    "probe": "pomoćni model",
    "pca": "glavne komponente",
    "raw": "sirove dimenzije",
    "linear": "linearni",
    "lasso": "laso",
    "tree": "stablo",
    "lightgbm": "LightGBM",
    "xgboost": "XGBoost",
    "random": "slučajna",
    "depth": "dubina",
    "leaf": "list",
    "leaves": "listova",
    "trees": "stabala",
    "rules": "pravila",
    "parsimony": "parsimonija",
}
SHORT = {
    "max_depth": "depth",
    "min_samples_leaf": "leaf",
    "num_leaves": "leaves",
    "learning_rate": "lr",
    "n_estimators": "trees",
    "max_rules": "rules",
    "parsimony_coefficient": "parsimony",
    "C": "C",
    "lasso_C": "C",
}


def _t(word: str, lang: str) -> str:
    return TERMS_SR.get(word, word) if lang == "sr" else word


def describe(cfg: StudyConfig, lang: str, has_emb: bool) -> str:
    w = WORDS[lang]
    g = cfg.groups
    parts = [
        w[g.mode]
        if g.mode in ("none", "single")
        else w["expert"]
        if g.mode == "source"
        else w["clustered"].format(m=_t(g.method, lang))
    ]
    attr = w[cfg.iba.scaler] + (f" {w['about']}" if cfg.iba.about else "")
    parts.append(attr)
    ml = cfg.iba.max_literals
    parts.append(w[f"lit_{ml}"] if isinstance(ml, str) else w["lit"].format(v=ml))
    tf = "+".join(cfg.transforms.default)
    parts.append(w["auto_tf"] if cfg.transforms.select == "auto" else tf)
    if has_emb:
        parts.append(w["emb"].format(m=_t(cfg.embeddings.mode, lang)))
    if cfg.task.kind == "multiclass" and cfg.iba.per_class:
        parts.append(w["per_class"])
    alg = {"abc": "ABC", "pso": "PSO", "de": "DE", "random": _t("random", lang)}.get(cfg.iba.search)
    parts.append(w["search"].format(alg=alg) if alg else w["nosearch"])
    if cfg.iba.statements > 1:
        parts.append(w["statements"])
    if cfg.iba.init == "llm":
        parts.append(w["llm"])
    est = {"lightgbm": "LightGBM", "xgboost": "XGBoost"}.get(cfg.estimator.name) or _t(cfg.estimator.name, lang)
    params = ", ".join(f"{_t(SHORT.get(k, k), lang)} {_num(v, lang)}" for k, v in cfg.estimator.params.items())
    model = est + (f" ({params})" if params else "") + (f", {w['log']}" if cfg.iba.link == "log" else "")
    if cfg.iba.link == "log" and cfg.iba.link_floor != 1e-6:
        model += f" ≥ {_num(cfg.iba.link_floor, lang)}"
    if cfg.estimator.calibration == "temperature":
        model += f", {w['temperature']}"
    parts.append(model)
    return "; ".join(parts)


def _num(v: float, lang: str) -> str:
    return f"{v:g}".replace(".", ",") if lang == "sr" else f"{v:g}"


def tuned_text(cfgs: dict[str, StudyConfig], lang: str) -> str:
    out = []
    for fam, cfg in sorted(cfgs.items()):
        m = re.match(r"raw_(\w+)_tuned$", fam)
        if not m:
            continue
        name = {"rulefit": "RuleFit", "symreg": "SR", "lightgbm": "LightGBM", "xgboost": "XGBoost"}.get(m.group(1))
        name = name or _t(m.group(1), lang)
        p = ", ".join(f"{_t(SHORT.get(k, k), lang)} {_num(v, lang)}" for k, v in cfg.estimator.params.items())
        out.append(f"{name} ({'+'.join(cfg.transforms.default)}{'; ' + p if p else ''})")
    return "; ".join(out) if out else WORDS[lang]["untuned"]


def table() -> dict[str, str]:
    head = {
        "en": "| task | readable IBA (confirmed) | best IBA overall (confirmed) | comparison models |\n"
        "|---|---|---|---|",
        "sr": "| zadatak | čitljivi IBA (potvrđen) | najbolji IBA ukupno (potvrđen) | modeli za poređenje |\n"
        "|---|---|---|---|",
    }
    lines = {k: [v] for k, v in head.items()}
    for spec, (readable, overall, _default) in SPECS.items():
        studies = expand(load_spec(ROOT / "experiments" / f"{spec}.yaml"))
        by_task: dict[str, dict[str, StudyConfig]] = {}
        for sid, cfg in studies:
            task, var = sid.split("/")
            by_task.setdefault(task, {})[re.sub(r"_s\d+$", "", var)] = cfg
        for task, cfgs in by_task.items():
            from ibalab.data.sources import load

            has_emb = bool(load(cfgs[readable].data.source).embeddings)
            for lang in ("en", "sr"):
                r = describe(cfgs[readable], lang, has_emb)
                o = describe(cfgs[overall], lang, has_emb) if overall and overall in cfgs else "–"
                lines[lang].append(f"| {task} | {r} | {o} | {tuned_text(cfgs, lang)} |")
    return {k: "\n".join(v) for k, v in lines.items()}


def main() -> None:
    t = table()
    fill("setups", t)
    print(t["en"])


if __name__ == "__main__":
    main()
