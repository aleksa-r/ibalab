"""ibalab app: build an interpretable IBA model on a public dataset or your own CSV, read its formulas,
explain single predictions and compare it with models that see every raw variable.

    streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st
import yaml

from ibalab import SOURCES, StudyConfig, load, prepare, run_study
from ibalab.config import CLUSTER_METHODS, TRANSFORMS
from ibalab.evaluation import HIGHER_IS_BETTER, PRIMARY

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="ibalab · interpretable models from logical formulas", page_icon="🔣", layout="wide")

DATASETS = {
    "occupancy": ("Office occupancy (buildings)", ["binary"]),
    "jena": ("Jena weather station", ["binary", "regression"]),
    "ett": ("Electricity transformer (energy)", ["regression", "binary"]),
    "skab": ("Water pump testbed (industry)", ["anomaly"]),
    "crop": ("Crop recommendation (agriculture)", ["multiclass"]),
    "skippd": ("Solar power + sky images (multimodal)", ["regression"]),
    "dsads": ("Sport activities from body sensors (multimodal)", ["multiclass"]),
    "stocknet": ("Stocks + tweets (finance, text)", ["binary", "regression"]),
    "ett2": ("Electricity transformer 2 (energy, second dataset)", ["regression", "binary"]),
    "beijing": ("Beijing weather (second weather dataset)", ["binary", "regression"]),
    "smd": ("Server machine metrics (second anomaly dataset)", ["anomaly"]),
    "appliances": ("Household appliances energy (second buildings dataset)", ["regression", "binary"]),
    "drybean": ("Dry bean varieties (second agriculture dataset)", ["multiclass"]),
}
TASK_TEXT = {
    ("jena", "binary"): "frost within the next 24 h",
    ("jena", "regression"): "temperature change over the next 6 h",
    ("ett", "regression"): "oil-temperature change over the next 6 h",
    ("ett", "binary"): "large rise of the oil temperature (top fifth)",
    ("occupancy", "binary"): "is the room occupied?",
    ("skab", "anomaly"): "is the pump in an anomalous state?",
    ("crop", "multiclass"): "which of 22 crops suits the field",
    ("skippd", "regression"): "PV power 15 minutes ahead",
    ("dsads", "multiclass"): "which of 19 activities",
    ("stocknet", "binary"): "does the stock close up tomorrow?",
    ("stocknet", "regression"): "size of tomorrow's move",
    ("ett2", "regression"): "oil-temperature change over the next 6 h",
    ("ett2", "binary"): "large rise of the oil temperature (top fifth)",
    ("beijing", "binary"): "frost within the next 24 h",
    ("beijing", "regression"): "temperature change over the next 6 h",
    ("smd", "anomaly"): "is the server in an anomalous state?",
    ("appliances", "regression"): "change in appliance energy over the next hour",
    ("appliances", "binary"): "large rise in appliance energy (top fifth)",
    ("drybean", "multiclass"): "which of 7 bean varieties",
}
PRIOR_ID = {
    ("ett", "regression"): "ett_change",
    ("ett", "binary"): "ett_rise",
    ("jena", "regression"): "jena_change",
    ("jena", "binary"): "jena_frost",
}
PRESETS = {  # sensible starting points found in the experiments (docs/results)
    ("ett", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("ett", "binary"): {"transforms": {"default": ["raw", "diff"]}, "task": {"threshold_quantile": 0.8}},
    ("jena", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("skab", "anomaly"): {"transforms": {"default": ["raw", "rolling_std"]}},
    ("ett2", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("ett2", "binary"): {"transforms": {"default": ["raw", "diff"]}, "task": {"threshold_quantile": 0.8}},
    ("beijing", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("smd", "anomaly"): {"transforms": {"default": ["raw", "rolling_std"]}},
    ("appliances", "binary"): {"task": {"threshold_quantile": 0.8}},
}


# ----------------------------------------------------------------------------- cached work
@st.cache_resource(show_spinner="Loading the dataset (first time: download)…")
def get_frame(source: str, params_json: str = "{}"):
    return load(source, **json.loads(params_json))


@st.cache_resource(show_spinner="Fitting… (formulas, model, evaluation)", max_entries=8)
def get_result(cfg_json: str, source: str, params_json: str):
    cfg = StudyConfig.from_dict(json.loads(cfg_json))
    frame = get_frame(source, params_json)
    prep = prepare(cfg, frame)
    return prep, run_study(cfg, prep=prep)


def fmt_metric(name: str, v: float) -> str:
    return f"{v:.4f}" if abs(v) < 100 else f"{v:,.1f}"


main_top = st.container()  # the upload's variable table goes here, above the results

# ----------------------------------------------------------------------------- sidebar
st.sidebar.title("🔣 ibalab")
st.sidebar.caption("Interpretable models from Interpolative Boolean Algebra formulas")

with st.sidebar.expander("1 · Data and task", expanded=True):
    choice = st.selectbox(
        "Dataset",
        [*DATASETS, "upload"],
        format_func=lambda s: DATASETS[s][0] if s in DATASETS else "📄 Your own CSV",
    )
    params: dict = {}
    if choice == "upload":
        up = st.file_uploader("CSV file", type=["csv"], help="One row per observation, one column per variable.")
        if up is None:
            st.info("Upload a CSV with numeric columns and a target column. See docs/DEMO.md for a walk-through.")
            st.stop()
        tmp = Path(tempfile.gettempdir()) / f"ibalab_{up.name}"
        tmp.write_bytes(up.getvalue())
        head = pd.read_csv(tmp, nrows=500)
        cols = list(head.columns)
        target = st.selectbox("Target column (what to predict)", cols, index=len(cols) - 1)
        kind = st.selectbox(
            "Task",
            ["regression", "binary", "multiclass", "anomaly"],
            help="regression: a number · binary: 0/1 · multiclass: a label · anomaly: rare 0/1 events",
        )
        tcol = st.selectbox(
            "Time column (optional)",
            ["(none)", *cols],
            help="Rows are sorted by it and evaluated walk-forward: never trained on the future.",
        )
        bcol = st.selectbox(
            "Group column (optional)",
            ["(none)", *cols],
            help="E.g. a station, machine or person: its rows are never split between train and test.",
        )
        params = {"path": str(tmp), "target": target, "kind": kind}
        upload_task: dict = {}
        if tcol != "(none)":
            params["time_column"] = tcol
            horizon = st.number_input("Forecast how many rows ahead (0 = explain the current value)", 0, 10_000, 0)
            if horizon:
                upload_task["horizon"] = int(horizon)
                params["target_as_feature"] = True
                if kind == "regression" and st.checkbox("Predict the change from now", value=True):
                    upload_task["target_transform"] = "change"
        if bcol != "(none)":
            params["block_column"] = bcol
        if kind in ("binary", "anomaly") and pd.api.types.is_numeric_dtype(head[target]) and head[target].nunique() > 2:
            q = st.slider("Turn the target into 0/1: above which quantile counts as 1?", 0.5, 0.99, 0.8)
            upload_task["threshold_quantile"] = float(q)
        skip = {target, tcol, bcol}
        numeric = [
            c
            for c in cols
            if c not in skip
            and pd.api.types.is_numeric_dtype(
                pd.to_numeric(head[c].astype(str).str.replace(",", "."), errors="coerce").dropna()
            )
        ]
        with main_top.expander("Your variables and groups (edit, then the model refits)", expanded=True):
            st.markdown(
                "Untick a variable to leave it out. Variables that describe the same thing get the same "
                "**group** name: each group becomes one readable formula. Groups are guessed from name "
                "prefixes (`air_...`, `weather_...`); choose *automatic* in **2 · Groups** to cluster instead."
            )
            table = pd.DataFrame(
                {
                    "variable": numeric,
                    "use": True,
                    "group": [c.split("_")[0] for c in numeric],
                    "meaning (optional)": "",
                }
            )
            edited = st.data_editor(
                table, hide_index=True, disabled=["variable"], key=f"groups_{up.name}", width="stretch"
            )
        used = edited[edited["use"]]
        params["features"] = used["variable"].tolist()
        params["groups"] = {g: list(v) for g, v in used.groupby("group", sort=False)["variable"]}
        if params.get("target_as_feature"):
            params["groups"]["target_now"] = [target]
        params["descriptions"] = {
            r.variable: r["meaning (optional)"] for _, r in used.iterrows() if r["meaning (optional)"]
        }
        source = "csv"
    else:
        source = choice
        kind = st.radio(
            "Task", DATASETS[source][1], horizontal=True, format_func=lambda k: f"{k}: {TASK_TEXT[(source, k)]}"
        )

frame = get_frame(source, json.dumps(params, sort_keys=True))
preset = PRESETS.get((source, kind), {})
if choice == "upload":
    preset = {"task": upload_task}
group_names = list(frame.groups) + [f"emb:{e}" for e in frame.embeddings]

with st.sidebar.expander("2 · Groups of variables", expanded=True):
    gmode = st.selectbox(
        "Where groups come from",
        ["source", "auto", "single", "none"],
        format_func={
            "source": "expert groups of the dataset",
            "auto": "automatic: cluster the variables",
            "single": "one group with everything",
            "none": "every variable its own group",
        }.get,
    )
    gcfg: dict = {"mode": gmode}
    if gmode == "auto":
        gcfg["method"] = st.selectbox("Clustering method", CLUSTER_METHODS, help="On training correlations only.")
        auto_k = st.checkbox("Estimate the number of groups", value=True)
        gcfg["k"] = "auto" if auto_k else st.slider("Number of groups", 2, 20, 4)
        gcfg["max_group_size"] = st.slider("Largest group", 2, 20, 8)
    if gmode == "source" and len(group_names) > 1:
        keep = st.multiselect("Use these groups", group_names, default=group_names)
        gcfg["exclude"] = [g for g in group_names if g not in keep]
    if frame.embeddings:
        emb_mode = st.selectbox(
            "Embeddings enter as",
            ["prototype", "probe", "pca", "raw", "exclude"],
            format_func={
                "prototype": "similarity to prototypes (recommended)",
                "probe": "a supervised probe score",
                "pca": "principal components",
                "raw": "raw dimensions (1 − x as negation)",
                "exclude": "left out",
            }.get,
        )
        n_comp = st.slider("Prototypes / components", 2, 8, 4)
    else:
        emb_mode, n_comp = "prototype", 4

with st.sidebar.expander("3 · Transformations"):
    default_tf = preset.get("transforms", {}).get("default", ["raw"])
    tfs = st.multiselect(
        "Transformations of every variable",
        TRANSFORMS,
        default=default_tf,
        help="All causal: a value at time t uses only data up to t.",
    )
    auto_tf = st.checkbox(
        "Choose per group automatically",
        help="Each group tries raw, +difference, +z-score, +lag, +rolling std and +difference+z-score on the "
        "training rows and keeps the recipe whose formula scores best on inner folds.",
    )
    window = st.number_input("Window (z-score, rolling)", 2, 500, 24)
    lag = st.number_input("Lag (lag, difference)", 1, 500, 1)

with st.sidebar.expander("4 · Formulas", expanded=True):
    init = st.selectbox(
        "Initial state",
        ["correlation", "random", "empty", "llm"],
        format_func={
            "correlation": "from training correlations",
            "random": "random formula",
            "empty": "empty (search builds it)",
            "llm": "language-model prior (stored)",
        }.get,
    )
    prior_file = None
    if init == "llm":
        priors = sorted((ROOT / "priors").glob(f"{PRIOR_ID.get((source, kind), source)}_draw*.yaml"))
        if not priors:
            st.warning("No stored prior for this dataset; using correlations.")
            init = "correlation"
        else:
            prior_file = str(st.selectbox("Prior", priors, format_func=lambda p: p.stem))
    search = st.selectbox(
        "Search",
        ["none", "abc", "random"],
        format_func={"none": "no search", "abc": "artificial bee colony", "random": "random search"}.get,
    )
    budget = st.slider("Search budget (formulas evaluated)", 50, 1000, 200, 50) if search != "none" else 200
    max_lit = st.selectbox(
        "Literals per formula",
        [2, 1, 3, 4, "sqrt", "log2"],
        format_func=lambda v: {"sqrt": "√ of group size", "log2": "1 + log₂ of group size"}.get(v, str(v)),
        help="A fixed number for every group, or a limit that grows with the number of variables in each group.",
    )
    scaler = st.radio(
        "Predicate scaling",
        ["minmax", "rank"],
        horizontal=True,
        help="How 'x is high' is measured: min-max between the training extremes (better in the experiments) "
        "or rank among training values (robust to outliers).",
    )
    tnorm = st.radio("Conjunction (t-norm)", ["product", "minimum"], horizontal=True)
    per_class = kind == "multiclass" and st.checkbox("One formula per class", value=True)
    about = per_class and st.checkbox(
        "Also 'x about v' predicates",
        value=True,
        help="Per class, each variable also gets 'x is about its typical value for this class' (a bell-shaped "
        "degree of truth fitted on that class's training rows).",
    )
    link = st.radio(
        "Formula values enter the model as",
        ["identity", "log"],
        horizontal=True,
        format_func={"identity": "degrees of truth", "log": "log degrees (naive-Bayes-like)"}.get,
    )
    seed = st.number_input("Seed", 0, 10_000, 0)

with st.sidebar.expander("5 · Model and evaluation"):
    estimator = st.selectbox(
        "Model on top of the formulas",
        ["linear", "lightgbm", "xgboost"] + (["isolation_forest"] if kind == "anomaly" else []),
    )
    stage = st.radio(
        "Evaluate on",
        ["development", "confirmation"],
        horizontal=True,
        help="Development: rolling / cross-validated splits. Confirmation: the held-out final part.",
    )
    n_splits = st.slider("Splits (development)", 2, 6, 4)

cfg_dict = {
    "name": "app",
    "data": {"source": source, "params": params},
    "task": {"kind": kind, **preset.get("task", {})},
    "transforms": {
        "default": tfs or ["raw"],
        "windows": [int(window)],
        "lags": [int(lag)],
        "select": "auto" if auto_tf else None,
    },
    "groups": gcfg,
    "embeddings": {"mode": emb_mode, "n_components": n_comp},
    "iba": {
        "init": init,
        "llm_formula_file": prior_file,
        "search": search,
        "budget": budget,
        "max_literals": max_lit,
        "scaler": scaler,
        "tnorm": tnorm,
        "per_class": per_class,
        "seed": int(seed),
        "about": bool(about),
        "link": link,
    },
    "estimator": {"name": estimator},
    "evaluation": {"stage": stage, "n_splits": n_splits},
}

manual = st.session_state.get("manual_formula")
if manual:
    cfg_dict["iba"].update(init="manual", manual_formula=manual, search="none")
    st.sidebar.info("Using the formula from the editor. Clear it in the Formulas tab.")

try:
    cfg = StudyConfig.from_dict(cfg_dict)
except (ValueError, KeyError) as e:
    st.error(str(e))
    st.stop()

export = json.loads(json.dumps(cfg_dict, default=str))
if choice == "upload":
    export["data"]["params"]["path"] = up.name  # the temp copy is not portable; point at your own file
export["name"] = Path(up.name).stem if choice == "upload" else source
st.sidebar.download_button(
    "⬇ Download this set-up (YAML)",
    yaml.safe_dump(export, sort_keys=False, allow_unicode=True),
    file_name=f"{export['name']}.yaml",
    help="Run it again without the app: ibalab run <file>.yaml",
)

# ----------------------------------------------------------------------------- header
st.title(frame.meta.get("title", source))
st.caption(
    f"Task: **{kind}** — {TASK_TEXT.get((source, kind), frame.targets.get(kind, ''))} · "
    f"{len(frame.df):,} rows · {len(frame.features)} variables in {len(frame.groups)} groups"
    + (f" · embeddings: {', '.join(frame.embeddings)}" if frame.embeddings else "")
)

try:
    prep, res = get_result(
        json.dumps(cfg.to_dict(), sort_keys=True, default=str), source, json.dumps(params, sort_keys=True)
    )
except Exception as e:  # show the problem instead of a stack trace
    st.error(f"Could not fit this configuration: {e}")
    st.stop()

last = res.splits[-1]
prim = PRIMARY[kind]
cols = st.columns(5)
cols[0].metric(
    prim.replace("_", " "),
    fmt_metric(prim, res.metrics[prim]),
    help="higher is better" if prim in HIGHER_IS_BETTER else "lower is better",
)
extra = [m for m in ("skill", "r2", "roc_auc", "accuracy", "balanced_accuracy", "pr_auc", "f1") if m in res.metrics]
for c, m in zip(cols[1:4], [m for m in extra if m != prim][:3]):
    c.metric(
        m.replace("_", " "),
        fmt_metric(m, res.metrics[m]),
        help="skill = 1 − RMSE / RMSE of the naive forecast" if m == "skill" else None,
    )
cols[4].metric("seconds", f"{res.seconds:.1f}")

tabs = st.tabs(["🧾 Formulas", "📈 Performance", "🔍 Explain a prediction", "🐝 Search", "🗂 Data", "📚 Results"])

# ----------------------------------------------------------------------------- formulas
with tabs[0]:
    if cfg.iba.representation != "iba":
        st.info("This configuration does not use formulas.")
    elif "formula_per_class" in last.info:
        st.subheader("One formula per group, for each class (one against the rest)")
        fpc = last.info["formula_per_class"]
        cls = st.selectbox("Class", list(fpc))
        st.table(pd.DataFrame({"group": list(fpc[cls]), "formula": list(fpc[cls].values())}))
    else:
        st.subheader(f"Formulas of the final split ({last.info.get('split')})")
        coef = last.info.get("coefficients", {})
        rows = [{"group": g, "formula": f, "coefficient": coef.get(g, np.nan)} for g, f in last.info["formula"].items()]
        st.dataframe(
            pd.DataFrame(rows),
            hide_index=True,
            width="stretch",
            column_config={"coefficient": st.column_config.NumberColumn(format="%.3f")},
        )
        st.caption(
            "Each formula is a number between 0 and 1 for every row: how strongly the statement holds. "
            "The coefficient (linear model, standardised) says how the prediction moves when it holds."
        )
        with st.expander("Stability: formulas in every split"):
            stab = pd.DataFrame({s.info["split"]: s.info.get("formula", {}) for s in res.splits}).fillna("—")
            st.dataframe(stab, width="stretch")

        st.subheader("✏️ Edit the formulas yourself")
        space = last.info["_space"]
        sol = last.info["_solution"]
        edited = {}
        ecols = st.columns(2)
        for gi, gname in enumerate(space.groups):
            names = [space.names[i] for i in space.members[gi]]
            cur = sol[gi] or frozenset()
            with ecols[gi % 2]:
                st.markdown(f"**{gname}**")
                a = st.multiselect(
                    "is high", names, default=[names[j] for j, p in cur if p], key=f"a_{cfg.fingerprint()}_{gname}"
                )
                n = st.multiselect(
                    "is NOT high",
                    [x for x in names if x not in a],
                    default=[names[j] for j, p in cur if not p and names[j] not in a],
                    key=f"n_{cfg.fingerprint()}_{gname}",
                )
                if a or n:
                    edited[gname] = {"asserted": a, "negated": n}
        b1, b2 = st.columns(2)
        if b1.button("Evaluate my formulas", type="primary"):
            st.session_state["manual_formula"] = edited
            st.rerun()
        if manual and b2.button("Back to automatic formulas"):
            st.session_state.pop("manual_formula", None)
            st.rerun()

# ----------------------------------------------------------------------------- performance
with tabs[1]:
    st.subheader("Metrics per split")
    st.dataframe(pd.DataFrame(res.split_metrics).set_index("split").round(4), width="stretch")
    pred = res.predictions.copy()
    if kind == "regression":
        show = pred.tail(1500)
        long = show.melt(
            id_vars=["row"],
            value_vars=[c for c in ("y", "pred", "naive") if c in show],
            var_name="series",
            value_name="value",
        )
        long["series"] = long["series"].map({"y": "actual", "pred": "IBA model", "naive": "naive"})
        st.altair_chart(
            alt.Chart(long)
            .mark_line(strokeWidth=1)
            .encode(x=alt.X("row:Q", title="row (time order)"), y="value:Q", color="series:N"),
            width="stretch",
        )
    elif kind in ("binary", "anomaly"):
        pred["bucket"] = pd.cut(pred["pred"], np.linspace(0, 1, 11), include_lowest=True).astype(str)
        cal = (
            pred.groupby("bucket", observed=True)
            .agg(predicted=("pred", "mean"), observed=("y", "mean"), n=("y", "size"))
            .reset_index()
        )
        st.markdown("**Calibration**: predicted probability vs how often it happened")
        line = (
            alt.Chart(pd.DataFrame({"x": [0, 1], "y": [0, 1]}))
            .mark_line(strokeDash=[4, 4], color="gray")
            .encode(x="x:Q", y="y:Q")
        )
        pts = (
            alt.Chart(cal)
            .mark_circle()
            .encode(
                x=alt.X("predicted:Q", scale=alt.Scale(domain=[0, 1])),
                y=alt.Y("observed:Q", scale=alt.Scale(domain=[0, 1])),
                size="n:Q",
                tooltip=["predicted", "observed", "n"],
            )
        )
        st.altair_chart(line + pts, width="stretch")
    else:
        cm = pd.crosstab(pred["y"], pred["pred"], normalize="index").round(2)
        st.markdown("**Confusion matrix** (rows: true class, share of each row)")
        st.dataframe(cm.style.background_gradient(axis=None, cmap="Blues"), width="stretch")

    st.subheader("Compare with models that see every raw variable")
    if st.button("Run the benchmarks (same splits)"):
        out = []
        for name, rep, est in [
            ("IBA (this configuration)", None, None),
            ("raw variables · linear", "raw", "linear"),
            ("raw variables · LightGBM", "raw", "lightgbm"),
            ("one PCA per group", "group_pca", "linear"),
        ]:
            if rep is None:
                out.append({"model": name, **res.metrics})
                continue
            d = json.loads(json.dumps(cfg.to_dict(), default=str))
            d["iba"]["representation"], d["estimator"]["name"] = rep, est
            _, r = get_result(json.dumps(d, sort_keys=True), source, json.dumps(params, sort_keys=True))
            out.append({"model": name, **r.metrics})
        st.dataframe(pd.DataFrame(out).set_index("model").round(4), width="stretch")

# ----------------------------------------------------------------------------- explain
with tabs[2]:
    if cfg.iba.representation != "iba" or "_space" not in last.info:
        st.info("Explanations are available for IBA formulas.")
    else:
        est, Z = last.model
        space = last.info["_space"]
        test_rows = last.test
        pos = st.slider("Test row of the final split", 0, len(test_rows) - 1, len(test_rows) // 2)
        r = int(test_rows[pos])
        st.markdown(f"Row **{r}** · actual: **{last.y[pos]}** · predicted: **{np.round(last.pred[pos], 3)}**")
        contrib = est.contributions(Z[[r]])
        feats = last.info.get("feature_names", [])
        if "_solution" in last.info:
            rows = []
            for gi, lits in enumerate(last.info["_solution"]):
                if lits is None:
                    continue
                gname = space.groups[gi]
                k = feats.index(gname)
                parts = [
                    f"{space.names[space.members[gi][j]]} {'high' if p else 'NOT high'} = "
                    f"{(space.P[r, space.members[gi][j]] if p else 1 - space.P[r, space.members[gi][j]]):.2f}"
                    for j, p in sorted(lits)
                ]
                rows.append(
                    {
                        "group": gname,
                        "literals (degree of truth)": " · ".join(parts),
                        "formula value": Z[r, k],
                        "contribution": None
                        if contrib is None
                        else float(np.ravel(contrib[0])[k])
                        if contrib.ndim == 2
                        else None,
                    }
                )
            df = pd.DataFrame(rows)
            st.dataframe(
                df,
                hide_index=True,
                width="stretch",
                column_config={
                    "formula value": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f")
                },
            )
            if contrib is not None and contrib.ndim == 2:
                st.altair_chart(
                    alt.Chart(df)
                    .mark_bar()
                    .encode(
                        x=alt.X("contribution:Q", title="contribution to the prediction (standardised)"),
                        y=alt.Y("group:N", sort="-x"),
                        color=alt.condition("datum.contribution > 0", alt.value("#2b8a3e"), alt.value("#c92a2a")),
                    ),
                    width="stretch",
                )
            st.caption(
                "A literal 'x high' is the rank of x among training values (0…1); 'NOT high' is 1 − that. "
                "A formula's value is the product of its literals."
            )
        else:
            st.info("Per-class formulas: see the Formulas tab for each class's statements.")

# ----------------------------------------------------------------------------- search
with tabs[3]:
    hist = last.info.get("_history", []) if "_history" in last.info else []
    if not hist:
        st.info("No search in this configuration. Choose 'artificial bee colony' in the sidebar to search formulas.")
    else:
        h = pd.DataFrame(hist, columns=["evaluated", "fitness", "best so far"])
        st.altair_chart(
            alt.Chart(h.melt("evaluated"))
            .mark_line()
            .encode(
                x="evaluated:Q",
                y=alt.Y("value:Q", title="inner-fold loss (lower is better)", scale=alt.Scale(zero=False)),
                color="variable:N",
            ),
            width="stretch",
        )
        s = last.info["search"]
        st.write(
            {
                "starting formula": s.get("start"),
                "evaluations": s.get("evaluations"),
                "start fitness": s.get("start_fitness"),
                "best fitness": s.get("best_fitness"),
            }
        )

# ----------------------------------------------------------------------------- data
with tabs[4]:
    st.subheader("Groups")
    st.dataframe(
        pd.DataFrame(
            [
                {"group": g, "variables": ", ".join(c), "meaning": "; ".join(frame.descriptions.get(x, x) for x in c)}
                for g, c in (last.info.get("groups") or frame.groups).items()
            ]
        ),
        hide_index=True,
        width="stretch",
    )
    st.subheader("First rows")
    st.dataframe(frame.df.head(200), width="stretch")
    if frame.embeddings and emb_mode == "prototype":
        from ibalab.embeddings import EmbeddingPredicates

        st.subheader("What the embedding prototypes look like")
        st.caption(
            "Training rows of the final split most similar to each prototype, summarised by their "
            "tabular variables (prototype k here is predicate 'like_prototype_k' in the formulas)."
        )
        for name, E in frame.embeddings.items():
            train = last.info["_train"]
            ep = EmbeddingPredicates("prototype", n_comp, kind, cfg.iba.seed)
            S = ep.fit(E[train], None).transform(E)
            summary = {}
            for k in range(S.shape[1]):
                top = train[np.argsort(-S[train, k])[:200]]
                summary[f"prototype {k + 1}"] = frame.df.iloc[top][frame.features[:8]].mean()
                tcol = frame.targets.get(kind)
                if tcol in frame.df and pd.api.types.is_numeric_dtype(frame.df[tcol]):
                    summary[f"prototype {k + 1}"][f"target: {tcol}"] = frame.df.iloc[top][tcol].mean()
            st.markdown(f"**{name}**")
            st.dataframe(pd.DataFrame(summary).round(3), width="stretch")

# ----------------------------------------------------------------------------- results
with tabs[5]:
    st.markdown("Experiments run with `python -m ibalab.experiments` (see the README).")
    summary = ROOT / "docs" / "results" / "SUMMARY.md"
    if summary.exists():
        st.markdown(summary.read_text())
    reports = sorted((ROOT / "docs" / "results").glob("E*_*.md"))
    if reports:
        pick = st.selectbox("Full report", reports, format_func=lambda p: p.stem)
        st.markdown(pick.read_text())

st.sidebar.divider()
st.sidebar.caption(
    f"Datasets available: {', '.join(s for s in SOURCES if s != 'csv')}. Source: github.com/aleksa-r/ibalab"
)
