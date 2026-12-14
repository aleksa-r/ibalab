"""Draw the method's pipeline for the README, in English and Serbian.

python scripts/make_diagram.py      # -> docs/figures/pipeline.png, docs/figures/pipeline_sr.png
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures"
INK, MUTED = "#1f2328", "#57606a"
FILL = {"prep": "#e8f0fe", "logic": "#fff4e5", "model": "#e9f7ef"}
EDGE = {"prep": "#4a72b8", "logic": "#c77d15", "model": "#2e8b57"}

TEXT = {
    "en": {
        "boxes": [
            ("prep", "1  Data", "time series, tables,\nembeddings of images,\nmotion or text"),
            ("prep", "2  Transformations", "causal change, z-score,\nlag, rolling mean;\nfixed or chosen per group"),
            (
                "prep",
                "3  Groups G₁ … Gₘ",
                "expert groups, or found by\nclustering correlations\n(hierarchical, k-means…)",
            ),
            ("prep", "4  Attributes", '"x is high" in [0, 1]\n(rank or min-max),\n"x is about v", prototypes'),
            (
                "logic",
                "5  Statements",
                "a conjunction of literals\nper group, started from\ncorrelations or an LLM",
            ),
            ("logic", "6  Search", "ABC, PSO or DE improve\nall statements together\non inner folds"),
            ("logic", "7  Truth values", "each statement's GBP\nφₖ⊗(x) in [0, 1]\nis one model input"),
            ("model", "8  Model", "ŷ = w₀ + Σ wₖ φₖ⊗(x)\none weight per statement;\ncontributions per row"),
        ],
        "band": "Everything in steps 2–8 is learned on the training rows of a split only.\n"
        "Development splits choose the set-up; the hold-out confirms it once.",
    },
    "sr": {
        "boxes": [
            ("prep", "1  Podaci", "vremenske serije, tabele,\nugrađeni vektori slika,\npokreta ili teksta"),
            (
                "prep",
                "2  Transformacije",
                "kauzalna promena, z-skor,\nkašnjenje, klizna sredina;\nzadate ili birane po grupi",
            ),
            ("prep", "3  Grupe G₁ … Gₘ", "ekspertske grupe, ili\nklasterovanje korelacija\n(hijerarhijsko, k-means…)"),
            ("prep", "4  Atributi", '"x je visoko" u [0, 1]\n(rang ili min-max),\n"x je oko v", prototipovi'),
            (
                "logic",
                "5  Iskazi",
                "konjunkcija literala po\ngrupi; polazi od korelacija\nili jezičkog modela (LLM)",
            ),
            ("logic", "6  Pretraga", "ABC, PSO ili DE\npoboljšavaju sve iskaze\nna unutrašnjim podelama"),
            ("logic", "7  Istinitost", "GBP svakog iskaza\nφₖ⊗(x) u [0, 1]\nje jedan ulaz modela"),
            ("model", "8  Model", "ŷ = w₀ + Σ wₖ φₖ⊗(x)\njedna težina po iskazu;\ndoprinosi po redu"),
        ],
        "band": "Sve u koracima 2–8 uči se samo na redovima za učenje jedne podele.\n"
        "Razvojne podele biraju postavku; test skup je potvrđuje jednom.",
    },
}


def draw(lang: str) -> Path:
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(13, 5.6))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 5.6)
    ax.axis("off")
    w, h, gap = 2.75, 1.75, 0.45
    xs = [0.25 + i * (w + gap) for i in range(4)]
    rows = [3.45, 1.15]
    centres = []
    for i, (kind, title, body) in enumerate(t["boxes"]):
        r, c = divmod(i, 4)
        x, y = xs[c], rows[r]
        ax.add_patch(
            FancyBboxPatch(
                (x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=FILL[kind], ec=EDGE[kind], lw=1.4
            )
        )
        ax.text(x + 0.14, y + h - 0.2, title, fontsize=12.5, fontweight="bold", color=INK, va="top")
        ax.text(x + 0.14, y + h - 0.62, body, fontsize=10.8, color=INK, va="top", linespacing=1.35)
        centres.append((x, y))
    arrow = dict(arrowstyle="-|>", mutation_scale=16, lw=1.4, color=MUTED)
    for i in range(7):
        (x0, y0), (x1, y1) = centres[i], centres[i + 1]
        if i == 3:  # row break: from the end of row 1 down to the start of row 2
            path = FancyArrowPatch((x0 + w / 2, y0 - 0.02), (x0 + w / 2, y0 - 0.32), **{**arrow, "arrowstyle": "-"})
            ax.add_patch(path)
            ax.add_patch(
                FancyArrowPatch((x0 + w / 2, y0 - 0.32), (x1 + w / 2, y0 - 0.32), **{**arrow, "arrowstyle": "-"})
            )
            ax.add_patch(FancyArrowPatch((x1 + w / 2, y0 - 0.32), (x1 + w / 2, y1 + h + 0.02), **arrow))
        else:
            ax.add_patch(FancyArrowPatch((x0 + w + 0.02, y0 + h / 2), (x1 - 0.02, y1 + h / 2), **arrow))
    ax.add_patch(
        FancyBboxPatch(
            (0.25, 0.05), 12.5, 0.85, boxstyle="round,pad=0.02,rounding_size=0.1", fc="#f6f8fa", ec="#d0d7de", lw=1
        )
    )
    ax.text(6.5, 0.475, t["band"], fontsize=10.8, color=INK, ha="center", va="center", linespacing=1.4)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / ("pipeline.png" if lang == "en" else "pipeline_sr.png")
    fig.savefig(path, dpi=150, bbox_inches="tight", pad_inches=0.1, facecolor="white")
    plt.close(fig)
    return path


if __name__ == "__main__":
    for lang in TEXT:
        print(draw(lang))
