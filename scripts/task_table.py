"""Write the README's task table: every task id used in the results, its dataset, domain, target, metric and size.

Sizes come from the data (development rows and hold-out rows of the confirmation split), so the table cannot drift
from what was run. Fills the block ``tasks`` of README.md and README.sr.md.

    python scripts/task_table.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from readme_blocks import fill

from ibalab.config import override
from ibalab.evaluation import PRIMARY
from ibalab.experiments import expand, load_spec
from ibalab.pipeline import prepare, study_splits

ROOT = Path(__file__).resolve().parents[1]

# task id -> (domain, dataset, what is predicted, held out by); first datasets, then their second dataset
TASKS = {
    "ett_change": ("energy", "ETTh1 transformer", "oil temperature change over 6 h", "last period"),
    "ett_rise": ("energy", "ETTh1 transformer", "large oil-temperature rise (top 20%)", "last period"),
    "ett2_change": ("energy", "ETTh2 transformer", "oil temperature change over 6 h", "last period"),
    "ett2_rise": ("energy", "ETTh2 transformer", "large oil-temperature rise (top 20%)", "last period"),
    "jena_change": ("weather", "Jena station", "temperature change over 6 h", "last period"),
    "jena_frost": ("weather", "Jena station", "frost within 24 h", "last period"),
    "beijing_change": ("weather", "Beijing Aotizhongxin", "temperature change over 6 h", "last period"),
    "beijing_frost": ("weather", "Beijing Aotizhongxin", "frost within 24 h", "last period"),
    "skab": ("industrial anomalies", "SKAB pump and valve testbed", "anomalous reading", "unseen experiments"),
    "smd": ("industrial anomalies", "SMD server machine-1-1", "anomalous reading", "last period"),
    "psm": ("industrial anomalies", "PSM pooled server metrics (eBay)", "anomalous reading", "last period"),
    "occupancy": ("buildings", "Office occupancy (UCI)", "room occupied", "two fixed test periods"),
    "appliances_change": (
        "buildings",
        "Appliances energy (UCI)",
        "change in appliance energy next hour",
        "last period",
    ),
    "appliances_spike": (
        "buildings",
        "Appliances energy (UCI)",
        "large rise in appliance energy (top 20%)",
        "last period",
    ),
    "crop": ("agriculture", "Crop recommendation", "which of 22 crops suits the field", "stratified sample"),
    "drybean": ("agriculture", "Dry Bean (UCI)", "which of 7 bean varieties", "stratified sample"),
    "dsads": (
        "human activity, multimodal",
        "DSADS, 5 body-worn IMUs + motion embedding",
        "which of 19 activities",
        "unseen people",
    ),
    "skippd": ("solar energy, multimodal", "SKIPP'D sky images + weather", "PV power 15 min ahead", "unseen days"),
    "stocknet_up": (
        "finance, text",
        "StockNet: 88 US stocks + tweets",
        "stock closes up next day",
        "the paper's test period",
    ),
    "stocknet_size": (
        "finance, text",
        "StockNet: 88 US stocks + tweets",
        "size of next day's move",
        "the paper's test period",
    ),
    "emotions": (
        "multilabel",
        "Emotions in music (MULAN)",
        "which of 6 emotions a song carries (several)",
        "stratified sample",
    ),
    "yeast": ("multilabel", "Yeast genes (MULAN)", "which of 14 gene functions (several)", "stratified sample"),
}
SPECS = {  # where each task's confirmation is
    "E12_confirmation": "E12",
    "E15_second_datasets_confirmation": "E15",
    "E11_stocknet_confirmation": "E11",
    "E18_multilabel_confirmation": "E18",
}
METRIC = {"rmse": "RMSE ↓", "log_loss": "log loss ↓", "pr_auc": "PR-AUC ↑"}


TASKS_SR = {
    "ett_change": ("energetika", "transformator ETTh1", "promena temperature ulja za 6 h", "poslednji period"),
    "ett_rise": ("energetika", "transformator ETTh1", "veliki rast temperature ulja (gornjih 20%)", "poslednji period"),
    "ett2_change": ("energetika", "transformator ETTh2", "promena temperature ulja za 6 h", "poslednji period"),
    "ett2_rise": (
        "energetika",
        "transformator ETTh2",
        "veliki rast temperature ulja (gornjih 20%)",
        "poslednji period",
    ),
    "jena_change": ("meteorologija", "meteorološka stanica Jena", "promena temperature za 6 h", "poslednji period"),
    "jena_frost": ("meteorologija", "meteorološka stanica Jena", "mraz u narednih 24 h", "poslednji period"),
    "beijing_change": ("meteorologija", "Peking, Aotizhongxin", "promena temperature za 6 h", "poslednji period"),
    "beijing_frost": ("meteorologija", "Peking, Aotizhongxin", "mraz u narednih 24 h", "poslednji period"),
    "skab": ("industrijske anomalije", "SKAB, pumpa i ventili", "anomalno očitavanje", "eksperimenti van učenja"),
    "smd": ("industrijske anomalije", "SMD, server machine-1-1", "anomalno očitavanje", "poslednji period"),
    "psm": ("industrijske anomalije", "PSM, metrike servera (eBay)", "anomalno očitavanje", "poslednji period"),
    "occupancy": ("zgrade", "Zauzetost kancelarije (UCI)", "prostorija je zauzeta", "dva zadata perioda"),
    "appliances_change": ("zgrade", "Potrošnja uređaja (UCI)", "promena potrošnje u narednom satu", "poslednji period"),
    "appliances_spike": (
        "zgrade",
        "Potrošnja uređaja (UCI)",
        "veliki rast potrošnje (gornjih 20%)",
        "poslednji period",
    ),
    "crop": ("poljoprivreda", "Preporuka useva", "koji od 22 useva odgovara parceli", "stratifikovani uzorak"),
    "drybean": ("poljoprivreda", "Dry Bean (UCI)", "koja od 7 sorti pasulja", "stratifikovani uzorak"),
    "dsads": (
        "aktivnost, multimodalno",
        "DSADS, 5 inercijalnih senzora na telu + reprezentacija pokreta",
        "koja od 19 aktivnosti",
        "osobe van učenja",
    ),
    "skippd": (
        "solarna energija, multimodalno",
        "SKIPP'D, slike neba + vremenska prognoza",
        "snaga panela 15 min unapred",
        "dani van učenja",
    ),
    "stocknet_up": (
        "finansije, tekst",
        "StockNet: 88 akcija + tvitovi",
        "akcija sutra zatvara više",
        "test period iz rada",
    ),
    "stocknet_size": (
        "finansije, tekst",
        "StockNet: 88 akcija + tvitovi",
        "veličina sutrašnje promene",
        "test period iz rada",
    ),
    "emotions": (
        "više oznaka",
        "Emocije u muzici (MULAN)",
        "koje od 6 emocija pesma izaziva (više njih)",
        "stratifikovani uzorak",
    ),
    "yeast": ("više oznaka", "Geni kvasca (MULAN)", "koje od 14 funkcija gen ima (više njih)", "stratifikovani uzorak"),
}
METRIC_SR = {"rmse": "RMSE ↓", "log_loss": "log-gubitak ↓", "pr_auc": "PR-AUC ↑"}
EXPERIMENTS = {
    "E12": "E0–E10, E12–E14, E17, E19, E20, E23, E25",
    "E15": "E13, E15, E17",
    "E11": "E11, E17",
    "E18": "E17, E18, E26",
}


def table() -> dict[str, str]:
    found = {}
    for spec, tag in SPECS.items():
        for sid, cfg in expand(load_spec(ROOT / "experiments" / f"{spec}.yaml")):
            task = sid.split("/")[0]
            found.setdefault(task, (cfg, tag))
    head = {
        "en": "| task | domain | dataset | predicts | metric | development / hold-out rows | inputs (groups) | "
        "held out by | experiments |",
        "sr": "| zadatak | domen | skup podataka | predviđa | metrika | redova razvoj / test | ulazi (grupe) | "
        "test skup čine | eksperimenti |",
    }
    lines = {k: [v, "|---|---|---|---|---|---|---|---|---|"] for k, v in head.items()}
    for task in TASKS:
        cfg, tag = found[task]
        c = override(cfg, **{"evaluation.stage": "confirmation"})
        if c.task.kind == "multilabel":
            from ibalab.data.sources import load

            fr = load(c.data.source)
            c1 = override(c, **{"task.kind": "binary", "task.target": fr.meta["labels"][0], "task.labels": None})
            prep = prepare(c1, fr)
        else:
            prep = prepare(c)
        plan = study_splits(prep)
        tr, te = plan[0][1], np.concatenate([p[2] for p in plan])
        n_in, n_g = prep.frame.features, prep.frame.groups
        emb = sum(E.shape[1] for E in prep.frame.embeddings.values())
        exps = EXPERIMENTS[tag]
        if task in ("crop", "dsads"):  # the multiclass tuning grid, and the bounded or calibrated log link
            exps = exps.replace("E14, E17", "E14, E16, E17").replace("E23, E25", "E23–E25")
        if task == "drybean":  # the log link checked on the fixed recipe
            exps += ", E24"
        if task in ("ett2_change", "ett2_rise"):  # ETTh1's statements on ETTh2
            exps += ", E22"
        if task == "psm":  # tuned after the fixed recipe failed there
            exps = exps.replace("E15, E17", "E15, E17, E21, E23, E25")
        for lang, names, metric, emb_word in (
            ("en", TASKS, METRIC, "embedding"),
            ("sr", TASKS_SR, METRIC_SR, "embedding"),
        ):
            domain, dataset, what, held = names[task]
            inputs = f"{len(n_in)}{f' + {emb} {emb_word}' if emb else ''} ({len(n_g)}{' + emb' if emb else ''})"
            rows = f"{len(tr):,} / {len(te):,}"
            if lang == "sr":
                rows = rows.replace(",", ".")
            lines[lang].append(
                f"| {task} | {domain} | {dataset} | {what} | {metric[PRIMARY[c.task.kind]]} | {rows} | {inputs} | "
                f"{held} | {exps} |"
            )
    return {k: "\n".join(v) for k, v in lines.items()}


def main() -> None:
    t = table()
    fill("tasks", t)
    print(t["en"])


if __name__ == "__main__":
    main()
