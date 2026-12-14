"""Publication figures from the result tables in docs/results (PNG and PDF in docs/figures).

    python scripts/make_figures.py

1. tuning_regret.png   — how much each design choice matters (E9 + E16 grids, mean regret per option and task)
2. confirmation.png    — every confirmation task: readable IBA, the best other interpretable model, raw linear and
                         the best boosted model, relative to the best raw-variable model (clipped at ±60%)
3. seeds.png           — spread of the search over ten seeds on both machines (E14)
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "docs" / "results"
OUT = ROOT / "docs" / "figures"
HIGHER = {"pr_auc", "roc_auc", "accuracy", "balanced_accuracy", "macro_f1", "f1", "skill", "r2"}

# validated categorical order (blue, orange, aqua, yellow) and inks of the reference palette
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
SEQ = ["#ffffff", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.edgecolor": AXIS,
        "axes.labelcolor": INK2,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "axes.titlecolor": INK,
        "axes.titlesize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
    }
)


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(OUT / f"{name}.png")


TXT = {
    "en": {
        "axis": {"scaler": "scaler", "groups": "groups", "literals": "literals", "model": "model"},
        "opt": {},
        "cbar": "mean regret, % (clipped at 100)",
        "regret_title": "How much each choice matters: mean distance from the task's best set-up (lower is better)",
        "series": ["IBA, readable", "best other interpretable", "raw linear", "best boosted (raw)"],
        "xlabel": "% better (+) or worse (−) than the best raw-variable model, held-out data",
        "conf_title": "Confirmation on held-out data (SMD left out: ~7 anomalous rows in its hold-out)",
        "models": {"ebm_full": "EBM full", "ebm": "EBM", "rulefit": "RuleFit", "symreg": "SR"},
        "metric": {"log_loss": "log loss", "rmse": "RMSE", "pr_auc": "PR-AUC"},
    },
    "sr": {
        "axis": {"scaler": "skaliranje", "groups": "grupe", "literals": "literali", "model": "model"},
        "opt": {
            "rank": "rang",
            "expert": "ekspertske",
            "hier": "hijer.",
            "spectral": "spektr.",
            "singletons": "pojedin.",
            "linear": "linearni",
        },
        "cbar": "srednji zaostatak, % (odsečeno na 100)",
        "regret_title": "Koliko je koji izbor važan: srednja udaljenost od najbolje konfiguracije zadatka "
        "(manje je bolje)",
        "series": ["IBA, čitljivi", "najbolji drugi interpretabilni", "linearni", "najbolji boosting"],
        "xlabel": "% bolje (+) ili lošije (−) od najboljeg modela nad sirovim promenljivama, test skup",
        "conf_title": "Potvrda na test skupu (SMD izostavljen: ~7 anomalnih redova u njegovom test skupu)",
        "models": {"lasso": "laso", "tree": "stablo", "rulefit": "RuleFit", "symreg": "SR", "ebm_full": "EBM podraz."},
        "metric": {"log_loss": "log-gubitak", "rmse": "RMSE", "pr_auc": "PR-AUC"},
    },
}
SUFFIX = {"en": "", "sr": "_sr"}


def tuning_regret(lang: str = "en") -> None:
    from matplotlib.colors import LinearSegmentedColormap

    T = TXT[lang]

    e9 = pd.read_csv(RES / "E9_tuning_summary.csv")
    axes = {
        "scaler": ["rank", "minmax"],
        "groups": ["expert", "hier", "spectral", "kmeans", "varclus", "singletons"],
        "literals": ["L2", "L3", "sqrt"],
        "model": ["linear", "lgbm", "xgb"],
    }
    cols, mats = [], []
    tasks = list(dict.fromkeys(e9["dataset"]))
    for axis, opts in axes.items():
        m = e9.groupby(["dataset", axis])["regret_%"].mean().unstack()
        for o in opts:
            cols.append((axis, o))
            mats.append(m[o].reindex(tasks) if o in m else pd.Series(np.nan, index=tasks))
    M = np.column_stack(mats)
    # each task's row relative to its best option on every axis would hide the scale; clip for readability
    fig, ax = plt.subplots(figsize=(9.6, 3.6))
    cmap = LinearSegmentedColormap.from_list("seq", SEQ)
    shown = np.clip(M, 0, 100)
    im = ax.imshow(shown, cmap=cmap, aspect="auto", vmin=0, vmax=100)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if np.isfinite(M[i, j]):
                ax.text(
                    j,
                    i,
                    f"{M[i, j]:.0f}",
                    ha="center",
                    va="center",
                    fontsize=7,
                    color="white" if shown[i, j] > 55 else INK,
                )
    ax.set_xticks(range(len(cols)), [T["opt"].get(o, o) for _, o in cols], rotation=0, fontsize=7.5)
    ax.set_yticks(range(len(tasks)), tasks)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    start = 0
    for axis, opts in axes.items():
        ax.text(start + (len(opts) - 1) / 2, -0.9, T["axis"][axis], ha="center", va="bottom", fontsize=8.5, color=INK)
        if start:
            ax.axvline(start - 0.5, color="white", lw=3)
        start += len(opts)
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cb.set_label(T["cbar"], color=INK2)
    cb.outline.set_visible(False)
    ax.set_title(T["regret_title"], loc="left", pad=22)
    save(fig, "tuning_regret" + SUFFIX[lang])


def _confirmation_table() -> pd.DataFrame:
    """The README table's results (E12, E15, E11 StockNet, E18 multilabel), one row per task and set-up family."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("results_glance", Path(__file__).with_name("results_glance.py"))
    glance = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(glance)
    try:
        return glance.results().drop(columns="source")
    except ValueError:  # no result files
        return pd.DataFrame()


def confirmation(lang: str = "en") -> None:
    T = TXT[lang]
    df = _confirmation_table()
    if df.empty:
        return
    roll = pd.read_csv(RES / "E13_rolling_summary.csv") if (RES / "E13_rolling_summary.csv").exists() else None
    readable = ["tuned_readable", "recipe"]
    interp = ["raw_lasso", "raw_ebm", "raw_ebm_full", "raw_tree", "raw_rulefit", "raw_symreg"]
    boosted = ["raw_lightgbm", "raw_xgboost"]
    rows = []
    for ds, g in df.groupby("dataset", sort=False):
        if ds == "smd":  # about seven anomalous rows in its hold-out: relative PR-AUC differences are meaningless
            continue
        v = dict(zip(g.family, g.value))
        prim = g.primary.iloc[0]
        hi = prim in HIGHER
        raws = [v[k] for k in ["raw_linear", *boosted] if k in v]
        if not raws:
            continue
        best_raw = max(raws) if hi else min(raws)

        def rel(x, best_raw=best_raw, hi=hi):  # % better (+) or worse (-) than the best raw-variable model
            return 100 * ((x - best_raw) / abs(best_raw) if hi else (best_raw - x) / abs(best_raw))

        def sd(fam, ds=ds, best_raw=best_raw):
            if roll is None:
                return np.nan
            r = roll[(roll.dataset == ds) & (roll.variant == fam)]
            return 100 * float(r["sd"].iloc[0]) / abs(best_raw) if len(r) else np.nan

        ra = next((k for k in readable if k in v), None)
        ints = {k: v[k] for k in interp if k in v}
        bi = (max if hi else min)(ints, key=ints.get) if ints else None
        bb = [k for k in boosted if k in v]
        bb = (max if hi else min)(bb, key=v.get) if bb else None
        rows.append(
            {
                "task": f"{ds} ({T['metric'].get(prim, prim)})",
                "readable": (rel(v[ra]), sd(ra)) if ra else (np.nan, np.nan),
                "interp": (rel(v[bi]), sd(bi)) if bi else (np.nan, np.nan),
                "linear": (rel(v["raw_linear"]), sd("raw_linear")) if "raw_linear" in v else (np.nan, np.nan),
                "boosted": (rel(v[bb]), sd(bb)) if bb else (np.nan, np.nan),
                "_bi": bi,
            }
        )
    series = list(zip(["readable", "interp", "linear", "boosted"], T["series"], [BLUE, ORANGE, AQUA, YELLOW], "oDs^"))
    n = len(rows)
    fig, ax = plt.subplots(figsize=(7.4, 0.42 * n + 1.4))
    ax.axvline(0, color=AXIS, lw=1)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for k, (key, name, col, mk) in enumerate(series):
        y = np.arange(n) + (k - 1.5) * 0.16
        x = np.array([r[key][0] for r in rows])
        # the window-to-window spread (E13) mixes level shifts between windows, so it is not drawn as an error bar
        xc = np.clip(x, -60, 60)
        ax.plot(xc, y, mk, color=col, ms=5.5, mec="white", mew=0.8, label=name, ls="none")
        for xi, xci, yi in zip(x, xc, y):
            if np.isfinite(xi) and xi != xci:
                ax.annotate(
                    f"{xi:+.0f}%",
                    (xci, yi),
                    xytext=(-4 if xci > 0 else 4, 5),
                    textcoords="offset points",
                    fontsize=6,
                    color=INK2,
                    va="center",
                    ha="right" if xci > 0 else "left",
                )
    for i, r in enumerate(rows):
        if r["_bi"]:
            ax.annotate(
                T["models"].get(r["_bi"].replace("raw_", ""), r["_bi"].replace("raw_", "")),
                (r["interp"][0], i - 0.08),
                xytext=(6, -1),
                textcoords="offset points",
                fontsize=6.5,
                color=INK2,
                va="center",
            )
    ax.set_yticks(range(n), [r["task"] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(-66, 66)
    ax.set_xlabel(T["xlabel"])
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=4, fontsize=7.5, handletextpad=0.3)
    ax.set_title(T["conf_title"], loc="left", pad=24)
    ax.tick_params(axis="y", length=0)
    save(fig, "confirmation" + SUFFIX[lang])


def seeds() -> None:
    f = RES / "E14_seeds_confirmation.csv"
    if not f.exists():
        return
    df = pd.read_csv(f)
    df["family"] = df["variant"].str.replace(r"_s\d+$", "", regex=True)
    groups = list(df.groupby(["dataset", "family"]))
    fig, axs = plt.subplots(1, len(groups), figsize=(1.55 * len(groups), 2.4))
    for ax, ((ds, fam), g) in zip(np.atleast_1d(axs), groups):
        x = g["value"].to_numpy()
        ax.scatter(
            np.zeros_like(x) + np.random.default_rng(0).uniform(-0.12, 0.12, len(x)),
            x,
            s=14,
            color=BLUE,
            edgecolor="white",
            lw=0.6,
        )
        ax.set_xticks([])
        ax.set_title(f"{ds}\n{fam}", fontsize=7.5, loc="left")
        ax.grid(axis="y", color=GRID, lw=0.6)
        ax.set_xlim(-0.5, 0.5)
        ax.tick_params(labelsize=7)
        ax.set_ylabel(g["primary"].iloc[0], fontsize=7)
    fig.suptitle(
        "Search results over ten seeds, each run on both machines (held-out data)",
        x=0.01,
        ha="left",
        fontsize=10,
        color=INK,
    )
    fig.tight_layout()
    save(fig, "seeds")


if __name__ == "__main__":
    for lang in ("en", "sr"):
        tuning_regret(lang)
        confirmation(lang)
    seeds()
