"""One prediction, step by step: a hold-out row of the occupancy task, from raw inputs to the predicted probability
and on to the reported log loss, with every number computed by the fitted readable model (the E12 configuration).
Writes docs/PREDICTION_WALKTHROUGH.md (English) and docs/PREDICTION_WALKTHROUGH.sr.md (Serbian).

    python scripts/prediction_walkthrough.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.config import override
from ibalab.experiments import expand, load_spec
from ibalab.pipeline import _impute, prepare, run_study

ROOT = Path(__file__).resolve().parents[1]

TXT = {
    "en": {
        "title": "One prediction, step by step: from raw inputs to the reported result",
        "other": "[Srpski](PREDICTION_WALKTHROUGH.sr.md)",
        "intro": (
            "Every number below comes from the fitted readable model of the **occupancy** task (is the office "
            "occupied?), the configuration confirmed in E12: {setup}. It was fitted on the {ntrain} development "
            "rows and is applied to one row of the hold-out ({when}; {ntest} hold-out rows in all). The script that "
            "writes this page is [`scripts/prediction_walkthrough.py`](../scripts/prediction_walkthrough.py)."
        ),
        "s1": "1. Raw inputs",
        "s1t": "The variables that the final statements use, for this row (time features as sine and cosine of the "
        "hour, so cos = −1 is noon):",
        "cols0": "| variable | x |",
        "s2": '2. Primary attributes: *"x is high"*',
        "s2t": (
            "Each variable becomes a degree of truth with the min-max scaling fitted on the development rows: "
            "a(x) = 0.01 + 0.98 · (x − min) / (max − min), clipped to [0.01, 0.99]."
        ),
        "cols1": "| variable | training min | training max | a(x) |",
        "s3": "3. One statement per group: its generalized Boolean polynomial",
        "s3t": (
            "A statement is a conjunction of literals; under the product its value is the product of the literal "
            "values, with 1 − a for a negated literal (¬). This is the degree to which the whole statement holds."
        ),
        "cols3": "| group | statement | GBP under the product | value φ⊗ |",
        "s4": "4. The model on top: logical aggregation",
        "s4t": (
            "The logistic regression sees each statement standardised on the development rows, "
            "z = (φ⊗ − mean) / sd, and adds the weighted values to its intercept: "
            "logit = w₀ + Σ wₖ zₖ. The contribution of a statement is wₖ zₖ."
        ),
        "cols4": "| group | φ⊗ | training mean | training sd | z | weight w | contribution w·z |",
        "intercept": "intercept w₀",
        "logit": "logit",
        "s5": "5. The prediction",
        "s5t": "p = 1 / (1 + e^(−logit)) = 1 / (1 + e^(−{logit})) = **{p}**. The room was {truth}.",
        "occ": ["empty", "occupied"],
        "s6": "6. From predictions to the reported result",
        "s6t": (
            "The same steps give a probability pᵢ for every hold-out row, and the log loss reported in the README is "
            "their mean penalty, −(1/n) Σ [yᵢ log pᵢ + (1 − yᵢ) log(1 − pᵢ)] = **{ll}** over the {ntest} rows "
            "(ROC-AUC {auc}). A second row, {when2}: the statements give {vals2}, logit {logit2}, "
            "p = {p2} (the room was {truth2})."
        ),
        "s7": "How to read it",
        "s7t": (
            "Here the light statement contributes most. A statement's value is a degree of truth, not a probability, "
            "and the model compares it with the statement's usual level (z): a value above the training mean pushes "
            "the prediction in the direction of the weight's sign, a value below it pushes the other way."
        ),
    },
    "sr": {
        "title": "Jedno predviđanje, korak po korak: od sirovih ulaza do prijavljenog rezultata",
        "other": "[English](PREDICTION_WALKTHROUGH.md)",
        "intro": (
            "Svaki broj ispod daje naučeni čitljivi model zadatka **occupancy** (da li je kancelarija zauzeta?), u "
            "konfiguraciji potvrđenoj u E12: {setup}. Model je naučen na {ntrain} razvojnih redova i primenjen na "
            "jedan red test skupa ({when}; test skup ima ukupno {ntest} redova). Ovu stranu piše skripta "
            "[`scripts/prediction_walkthrough.py`](../scripts/prediction_walkthrough.py)."
        ),
        "s1": "1. Sirovi ulazi",
        "s1t": "Promenljive koje koriste konačni iskazi, za ovaj red (sat je zapisan kao sinus i kosinus, pa je "
        "cos = −1 podne):",
        "cols0": "| promenljiva | x |",
        "s2": '2. Primarni atributi: *"x je visoko"*',
        "s2t": (
            "Svaka promenljiva postaje stepen istinitosti, min-max skaliranjem naučenim na razvojnim redovima: "
            "a(x) = 0,01 + 0,98 · (x − min) / (max − min), odsečeno na [0,01, 0,99]."
        ),
        "cols1": "| promenljiva | min na učenju | max na učenju | a(x) |",
        "s3": "3. Jedan iskaz po grupi: njegov generalizovani Bulov polinom",
        "s3t": (
            "Iskaz je konjunkcija literala; pod proizvodom njegova vrednost je proizvod vrednosti literala, sa "
            "1 − a za negirani literal (¬). To je stepen u kome ceo iskaz važi."
        ),
        "cols3": "| grupa | iskaz | GBP pod proizvodom | vrednost φ⊗ |",
        "s4": "4. Model iznad formula: logička agregacija",
        "s4t": (
            "Logistička regresija vidi svaki iskaz standardizovan na razvojnim redovima, z = (φ⊗ − prosek) / sd, i "
            "dodaje ponderisane vrednosti slobodnom članu: logit = w₀ + Σ wₖ zₖ. Doprinos iskaza je wₖ zₖ."
        ),
        "cols4": "| grupa | φ⊗ | prosek na učenju | sd na učenju | z | težina w | doprinos w·z |",
        "intercept": "slobodni član w₀",
        "logit": "logit",
        "s5": "5. Predviđanje",
        "s5t": "p = 1 / (1 + e^(−logit)) = 1 / (1 + e^(−{logit})) = **{p}**. Prostorija je bila {truth}.",
        "occ": ["prazna", "zauzeta"],
        "s6": "6. Od predviđanja do prijavljenog rezultata",
        "s6t": (
            "Isti koraci daju verovatnoću pᵢ za svaki red test skupa, a log-gubitak iz README-a je njihova prosečna "
            "kazna, −(1/n) Σ [yᵢ log pᵢ + (1 − yᵢ) log(1 − pᵢ)] = **{ll}** na {ntest} redova (ROC-AUC "
            "{auc}). Drugi red, {when2}: iskazi daju {vals2}, logit {logit2}, p = {p2} (prostorija je "
            "bila {truth2})."
        ),
        "s7": "Kako se čita",
        "s7t": (
            "Ovde najviše doprinosi iskaz o osvetljenosti. Vrednost iskaza je stepen istinitosti, a ne verovatnoća, "
            "i model je poredi sa uobičajenim nivoom iskaza (z): vrednost iznad proseka na učenju gura predviđanje u "
            "smeru znaka težine, a vrednost ispod proseka u suprotnom smeru."
        ),
    },
}


def num(x: float, lang: str, d: int = 3) -> str:
    s = f"{x:,.{d}f}".replace("-", "−")
    return s.translate(str.maketrans(",.", ".,")) if lang == "sr" else s


def main() -> None:
    spec = load_spec(ROOT / "experiments" / "E12_confirmation.yaml")
    cfg = dict(expand(spec))["occupancy/tuned_readable"]
    cfg = override(cfg, **{"evaluation.stage": "confirmation"})
    prep = prepare(cfg)
    res = run_study(cfg, prep=prep)
    r = res.splits[-1]
    est, Z = r.model
    info, space, sol, train = r.info, r.info["_space"], r.info["_solution"], r.info["_train"]
    X_full = _impute(prep.X, train)
    cols = list(prep.X.columns)
    std, lin = est.model_[0], est._final()
    w0, w = float(lin.intercept_[0]), lin.coef_[0]
    active = [g for g, s in enumerate(sol) if s is not None]
    when_of = pd.DatetimeIndex(pd.to_datetime(prep.frame.df["date"]))
    test, p_all, y_all = r.test, r.pred, r.y
    p1 = p_all[:, 1] if p_all.ndim == 2 else p_all

    def row_at(want: int, hour_range) -> int:
        idx = when_of[test]
        ok = (y_all == want) & np.isin(idx.hour, hour_range) & (idx.dayofweek < 5)
        return int(np.flatnonzero(ok)[len(np.flatnonzero(ok)) // 2])

    k1, k2 = row_at(1, range(10, 16)), row_at(0, range(1, 5))
    days = {
        "en": "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(),
        "sr": "ponedeljak utorak sreda četvrtak petak subota nedelja".split(),
    }

    def when(i: int, lang: str) -> str:
        t = when_of[i]
        return f"{days[lang][t.dayofweek]} {t:%Y-%m-%d %H:%M}"

    ll = res.metrics["log_loss"]  # over every hold-out row (occupancy has two test periods, scored as two splits)
    n_test = sum(len(sp.test) for sp in res.splits)
    for lang, T in TXT.items():
        row = test[k1]
        used = sorted({space.members[g][j] for g in active for j, _ in sol[g]})
        lines = [f"# {T['title']}", "", T["other"], ""]
        c_val = cfg.estimator.params.get("C", 1.0)
        setup = (
            "expert groups, min-max attributes, at most three literals per statement, raw values and their changes, "
            f"the start from training correlations without search, logistic regression on top (C = {c_val:g}, "
            "chosen in development, E23)"
            if lang == "en"
            else "ekspertske grupe, min-max atributi, najviše tri literala po iskazu, izvorne vrednosti i njihove "
            f"promene, početak iz korelacija na učenju bez pretrage, logistička regresija iznad formula (C = "
            f"{num(c_val, lang, 0)}, izabrano u razvoju, E23)"
        )
        lines += [
            T["intro"].format(
                setup=setup, ntrain=num(len(train), lang, 0), ntest=num(n_test, lang, 0), when=when(row, lang)
            ),
            "",
            f"## {T['s1']}",
            "",
            T["s1t"],
            "",
            T["cols0"],
            "|---|---|",
        ]
        lines += [f"| {space.names[i]} | {num(X_full[row, cols.index(space.names[i])], lang)} |" for i in used]
        lines += ["", f"## {T['s2']}", "", T["s2t"], "", T["cols1"], "|---|---|---|---|"]
        for i in used:
            c = cols.index(space.names[i])
            lo, hi = np.nanmin(X_full[train, c]), np.nanmax(X_full[train, c])
            lines.append(f"| {space.names[i]} | {num(lo, lang)} | {num(hi, lang)} | {num(space.P[row, i], lang)} |")
        lines += ["", f"## {T['s3']}", "", T["s3t"], "", T["cols3"], "|---|---|---|---|"]
        vals = {}
        for k, g in enumerate(active):
            lits = sorted(sol[g], key=lambda t: (not t[1], t[0]))
            terms = [
                f"{num(space.P[row, space.members[g][j]], lang)}"
                if pos
                else f"(1 − {num(space.P[row, space.members[g][j]], lang)})"
                for j, pos in lits
            ]
            stmt = info["formula"][space.groups[g]]
            vals[g] = Z[row, k]
            lines.append(f"| {space.groups[g]} | {stmt} | {' · '.join(terms)} | {num(Z[row, k], lang)} |")
        lines += ["", f"## {T['s4']}", "", T["s4t"], "", T["cols4"], "|---|---|---|---|---|---|---|"]
        z = (Z[row] - std.mean_) / std.scale_
        for k, g in enumerate(active):
            lines.append(
                f"| {space.groups[g]} | {num(Z[row, k], lang)} | {num(std.mean_[k], lang)} | "
                f"{num(std.scale_[k], lang)} | {num(z[k], lang, 2)} | {num(w[k], lang, 2)} | "
                f"{num(w[k] * z[k], lang, 2)} |"
            )
        logit = w0 + float(w @ z)
        lines += [
            f"| {T['intercept']} |  |  |  |  |  | {num(w0, lang, 2)} |",
            f"| **{T['logit']}** |  |  |  |  |  | **{num(logit, lang, 2)}** |",
            "",
            f"## {T['s5']}",
            "",
        ]
        p = 1 / (1 + np.exp(-logit))
        assert abs(p - p1[k1]) < 1e-6, (p, p1[k1])
        lines.append(T["s5t"].format(logit=num(logit, lang), p=num(p, lang), truth=T["occ"][int(y_all[k1])]))
        row2 = test[k2]
        z2 = (Z[row2] - std.mean_) / std.scale_
        logit2 = w0 + float(w @ z2)
        vals2 = ", ".join(f"{space.groups[g]} {num(Z[row2, k], lang)}" for k, g in enumerate(active))
        s6 = T["s6t"].format(
            ll=num(ll, lang, 4),
            ntest=num(n_test, lang, 0),
            auc=num(res.metrics["roc_auc"], lang, 4),
            when2=when(row2, lang),
            vals2=vals2,
            logit2=num(logit2, lang, 2),
            p2=num(1 / (1 + np.exp(-logit2)), lang),
            truth2=T["occ"][int(y_all[k2])],
        )
        lines += ["", f"## {T['s6']}", "", s6, "", f"## {T['s7']}", "", T["s7t"], ""]
        name = "PREDICTION_WALKTHROUGH.md" if lang == "en" else "PREDICTION_WALKTHROUGH.sr.md"
        (ROOT / "docs" / name).write_text("\n".join(lines), encoding="utf-8")
        print(ROOT / "docs" / name)
    print(pd.Series(vals))


if __name__ == "__main__":
    main()
