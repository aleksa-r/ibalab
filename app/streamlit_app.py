"""ibalab app: build an interpretable IBA model on a public dataset or your own CSV, read its logical functions,
explain single predictions and compare it with other models. English or Serbian.

    streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
from itertools import combinations
from pathlib import Path

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from i18n import DATASETS, GUIDE, LANGS, TASK_KIND, TASK_TEXT, text  # noqa: E402

from ibalab import SOURCES, StudyConfig, load, prepare, run_study  # noqa: E402
from ibalab.config import CLUSTER_METHODS, TRANSFORMS  # noqa: E402
from ibalab.evaluation import HIGHER_IS_BETTER, PRIMARY  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="ibalab · IBA", page_icon="🔣", layout="wide")

PRIOR_ID = {
    ("ett", "regression"): "ett_change",
    ("ett", "binary"): "ett_rise",
    ("jena", "regression"): "jena_change",
    ("jena", "binary"): "jena_frost",
}
REPO = "https://github.com/aleksa-r/ibalab"
PRESETS = {  # starting points found in the experiments (README, "Results")
    ("ett", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("ett", "binary"): {"transforms": {"default": ["raw", "diff"]}, "task": {"threshold_quantile": 0.8}},
    ("jena", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("skab", "anomaly"): {"transforms": {"default": ["raw", "rolling_std"]}},
    ("ett2", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("ett2", "binary"): {"transforms": {"default": ["raw", "diff"]}, "task": {"threshold_quantile": 0.8}},
    ("beijing", "regression"): {"transforms": {"default": ["raw", "diff"]}},
    ("smd", "anomaly"): {"transforms": {"default": ["raw", "rolling_std"]}, "groups": {"mode": "auto"}},
    ("psm", "anomaly"): {"transforms": {"default": ["raw", "rolling_std"]}, "groups": {"mode": "auto"}},
    ("appliances", "binary"): {"task": {"threshold_quantile": 0.8}},
    ("yeast", "multilabel"): {"groups": {"mode": "auto"}},
}

# ----------------------------------------------------------------------------- language
lang = st.sidebar.radio("🌐", list(LANGS), format_func=LANGS.get, horizontal=True, key="lang")


def T(key: str, **kw) -> str:
    return text(key, lang, **kw)


def guide(key: str) -> str:
    return GUIDE[key][lang]


def step(title_key: str, caption_key: str, guide_key: str, expanded: bool = False):
    """A sidebar step: an expander with a one-line caption and an ℹ️ button holding the full explanation."""
    box = st.sidebar.expander(T(title_key), expanded=expanded)
    c1, c2 = box.columns([3, 1.3])
    c1.caption(T(caption_key))
    with c2.popover(T("more")):
        st.markdown(guide(guide_key))
    return box


# ----------------------------------------------------------------------------- cached work
@st.cache_resource(show_spinner=False)
def get_frame(source: str, params_json: str = "{}"):
    return load(source, **json.loads(params_json))


@st.cache_resource(show_spinner=False, max_entries=8)
def get_result(cfg_json: str, source: str, params_json: str):
    cfg = StudyConfig.from_dict(json.loads(cfg_json))
    frame = get_frame(source, params_json)
    if cfg.task.kind == "multilabel":
        return None, run_study(cfg, frame)
    prep = prepare(cfg, frame)
    return prep, run_study(cfg, prep=prep)


METRIC_SR = {
    "log loss": "log gubitak",
    "accuracy": "tačnost",
    "balanced accuracy": "uravnotežena tačnost",
    "skill": "veština",
    "roc auc": "ROC-AUC",
    "pr auc": "PR-AUC",
    "macro roc auc": "makro ROC-AUC",
}


def metric_name(m: str) -> str:
    name = m.replace("_", " ")
    return METRIC_SR.get(name, name) if lang == "sr" else name


def say(statement: str) -> str:
    """A formula as the library writes it ('x high AND y NOT high'), in the chosen language."""
    if lang != "sr" or not statement:
        return statement
    out = statement.replace(" NOT about ", " NIJE oko ").replace(" about ", " oko ")
    out = out.replace(" NOT above ", " NIJE iznad ").replace(" above ", " iznad ")
    out = out.replace(" NOT high", " NIJE visoko").replace(" high", " visoko").replace(" AND ", " I ")
    return out


def fmt_metric(v: float) -> str:
    return "–" if v is None or not np.isfinite(v) else (f"{v:.4f}" if abs(v) < 100 else f"{v:,.1f}")


# ----------------------------------------------------------------------------- logical functions and GBPs
SYMBOLS = "abcdefghijklmnopqrstuvwxyz"


def logic_and_gbp(names: list[str], lits, tnorm: str) -> tuple[str, str, str]:
    """A conjunction of literals as a logical function (a ∧ ¬b), its GBP (a − a⊗b; with the ordinary product also
    factorised, a·(1 − b)) and the legend of the symbols (a = first attribute, …), so that long variable names do
    not make the expressions unreadable."""
    order = sorted(lits, key=lambda x: (not x[1], x[0]))
    sym = {j: SYMBOLS[i] for i, (j, _) in enumerate(order)}
    asserted = [sym[j] for j, p in order if p]
    negated = [sym[j] for j, p in order if not p]
    logic = " ∧ ".join(asserted + [f"¬{n}" for n in negated])
    terms = []
    for r in range(len(negated) + 1):
        for K in combinations(negated, r):
            factors = asserted + list(K)
            body = "⊗".join(factors) if factors else "1"
            terms.append(("− " if r % 2 else "+ ") + body)
    gbp = " ".join(terms).lstrip("+ ").strip()
    if len(terms) > 8:
        gbp = f"Σ (−1)^|K| ⊗ … ({len(terms)} terms)"
    if tnorm == "product" and negated:
        prod = "·".join(asserted + [f"(1−{n})" for n in negated])
        gbp = f"{gbp} = {prod}" if len(terms) <= 4 else prod
    legend = ", ".join(f"{sym[j]} = {names[j]}" for j, _ in order)
    return logic, gbp, legend


# ----------------------------------------------------------------------------- sidebar
st.sidebar.title("🔣 ibalab")
st.sidebar.caption(T("app_caption"))
st.sidebar.caption(T("steps_intro"))
main_top = st.container()  # the upload's variable table goes here, above the results

# step 1 ------------------------------------------------------------------------------------------------
with step("s1", "s1_cap", "s1", expanded=True):
    choice = st.selectbox(
        T("dataset"),
        [*DATASETS, "upload"],
        format_func=lambda s: DATASETS[s][0][lang] if s in DATASETS else T("own_csv"),
        key="w_dataset",
    )
    params: dict = {}
    upload_task: dict = {}
    up = None
    if choice == "upload":
        up = st.file_uploader(T("csv_file"), type=["csv"], help=T("csv_file_help"), key="w_csv")
        if up is None:
            st.info(T("csv_wait"))
            st.stop()
        tmp = Path(tempfile.gettempdir()) / f"ibalab_{up.name}"
        tmp.write_bytes(up.getvalue())
        head = pd.read_csv(tmp, nrows=500)
        cols = list(head.columns)
        target = st.selectbox(T("target_col"), cols, index=len(cols) - 1, key="w_target")
        kind = st.selectbox(
            T("task"),
            ["regression", "binary", "multiclass", "anomaly"],
            help=T("task_help"),
            format_func=lambda k: TASK_KIND[k][lang],
            key="w_kind_csv",
        )
        tcol = st.selectbox(T("time_col"), ["(none)", *cols], help=T("time_col_help"), key="w_tcol")
        bcol = st.selectbox(T("block_col"), ["(none)", *cols], help=T("block_col_help"), key="w_bcol")
        params = {"path": str(tmp), "target": target, "kind": kind}
        if tcol != "(none)":
            params["time_column"] = tcol
            horizon = st.number_input(T("horizon"), 0, 10_000, 0, key="w_horizon")
            if horizon:
                upload_task["horizon"] = int(horizon)
                params["target_as_feature"] = True
                if kind == "regression" and st.checkbox(T("change"), value=True, key="w_change"):
                    upload_task["target_transform"] = "change"
        if bcol != "(none)":
            params["block_column"] = bcol
        if kind in ("binary", "anomaly") and pd.api.types.is_numeric_dtype(head[target]) and head[target].nunique() > 2:
            upload_task["threshold_quantile"] = float(st.slider(T("quantile"), 0.5, 0.99, 0.8, key="w_quantile"))
        skip = {target, tcol, bcol}
        numeric = [
            c
            for c in cols
            if c not in skip
            and pd.api.types.is_numeric_dtype(
                pd.to_numeric(head[c].astype(str).str.replace(",", "."), errors="coerce").dropna()
            )
        ]
        with main_top.expander(T("vars_title"), expanded=False):
            st.markdown(T("vars_text"))
            table = pd.DataFrame(
                {"variable": numeric, "use": True, "group": [c.split("_")[0] for c in numeric], "meaning": ""}
            )
            edited = st.data_editor(
                table,
                hide_index=True,
                disabled=["variable"],
                key=f"groups_{up.name}",
                width="stretch",
                column_config={
                    "variable": T("col_variable"),
                    "use": T("col_use"),
                    "group": T("col_group"),
                    "meaning": T("col_meaning"),
                },
            )
        used = edited[edited["use"]]
        params["features"] = used["variable"].tolist()
        params["groups"] = {g: list(v) for g, v in used.groupby("group", sort=False)["variable"]}
        if params.get("target_as_feature"):
            params["groups"]["target_now"] = [target]
        params["descriptions"] = {r.variable: r["meaning"] for _, r in used.iterrows() if r["meaning"]}
        source = "csv"
    else:
        source = choice
        kind = st.radio(
            T("task"),
            DATASETS[source][1],
            format_func=lambda k: f"{TASK_KIND[k][lang]}: {TASK_TEXT[(source, k)][lang]}",
            key=f"w_kind_{source}",
        )

with st.spinner(T("loading")):
    frame = get_frame(source, json.dumps(params, sort_keys=True))
preset = {"task": upload_task} if choice == "upload" else PRESETS.get((source, kind), {})
group_names = list(frame.groups) + [f"emb:{e}" for e in frame.embeddings]

# step 2 ------------------------------------------------------------------------------------------------
with step("s2", "s2_cap", "s2", expanded=True):
    modes = ["source", "auto", "single", "none"]
    gmode = st.selectbox(
        T("gmode"),
        modes,
        index=modes.index(preset.get("groups", {}).get("mode", "source")),
        format_func=lambda m: T(f"gmode_{m}"),
        key=f"w_gmode_{source}_{kind}",
    )
    gcfg: dict = {"mode": gmode}
    if gmode == "auto":
        gcfg["method"] = st.selectbox(T("cluster_method"), CLUSTER_METHODS, help=T("cluster_help"), key="w_cmethod")
        auto_k = st.checkbox(T("auto_k"), value=True, key="w_autok")
        gcfg["k"] = "auto" if auto_k else st.slider(T("n_groups"), 2, 20, 4, key="w_k")
        gcfg["max_group_size"] = st.slider(T("largest_group"), 2, 20, 8, key="w_maxg")
    if gmode == "source" and len(group_names) > 1:
        keep = st.multiselect(T("use_groups"), group_names, default=group_names, key=f"w_keep_{source}")
        gcfg["exclude"] = [g for g in group_names if g not in keep]
    if frame.embeddings:
        emb_mode = st.selectbox(
            T("emb_mode"),
            ["prototype", "probe", "pca", "raw", "exclude"],
            format_func=lambda m: T(f"emb_{m}"),
            key="w_emb",
        )
        n_comp = st.slider(T("n_comp"), 2, 8, 4, key="w_ncomp")
    else:
        emb_mode, n_comp = "prototype", 4

# step 3 ------------------------------------------------------------------------------------------------
with step("s3", "s3_cap", "s3"):
    tfs = st.multiselect(
        T("tfs"),
        TRANSFORMS,
        default=preset.get("transforms", {}).get("default", ["raw"]),
        help=T("tfs_help"),
        key=f"w_tfs_{source}_{kind}",
    )
    auto_tf = st.checkbox(T("auto_tf"), help=T("auto_tf_help"), key="w_autotf")
    window = st.number_input(T("window"), 2, 500, 24, key="w_window")
    lag = st.number_input(T("lag"), 1, 500, 1, key="w_lag")

# step 4 ------------------------------------------------------------------------------------------------
with step("s4", "s4_cap", "s4", expanded=True):
    scaler = st.radio(
        T("scaler"),
        ["minmax", "rank"],
        horizontal=True,
        help=T("scaler_help"),
        format_func=lambda s: T(f"scaler_{s}"),
        key="w_scaler",
    )
    tnorm = st.radio(
        T("tnorm"),
        ["product", "minimum"],
        horizontal=True,
        help=T("tnorm_help"),
        format_func={"product": "a·b", "minimum": "min(a, b)"}.get,
        key="w_tnorm",
    )
    max_lit = st.selectbox(
        T("max_lit"),
        [2, 1, 3, 4, "sqrt", "log2"],
        help=T("max_lit_help"),
        format_func=lambda v: {"sqrt": T("lit_sqrt"), "log2": T("lit_log2")}.get(v, str(v)),
        key="w_maxlit",
    )
    per_class = kind == "multiclass" and st.checkbox(T("per_class"), value=True, key="w_perclass")
    about = (per_class or kind in ("binary", "anomaly")) and st.checkbox(
        T("about"), value=per_class, help=T("about_help"), key="w_about"
    )
    init = st.selectbox(
        T("init"), ["correlation", "random", "empty", "llm"], format_func=lambda i: T(f"init_{i}"), key="w_init"
    )
    prior_file = None
    if init == "llm":
        priors = sorted((ROOT / "priors").glob(f"{PRIOR_ID.get((source, kind), source)}_draw*.yaml"))
        if not priors:
            st.warning(T("no_prior"))
            init = "correlation"
        else:
            prior_file = str(st.selectbox(T("prior"), priors, format_func=lambda p: p.stem, key="w_prior"))
    search = st.selectbox(
        T("search"),
        ["none", "abc", "pso", "de", "random"],
        format_func=lambda s: T(f"search_{s}"),
        help=T("search_help"),
        key="w_search",
    )
    budget, colony, penalty, statements = 200, 16, 0.002, 1
    if search != "none":
        budget = st.slider(T("budget"), 50, 1000, 200, 50, key="w_budget")
        if search in ("abc", "pso", "de"):
            colony = st.slider(T("colony"), 4, 40, 16, 2, key="w_colony")
        statements = st.radio(T("statements"), [1, 2], horizontal=True, help=T("statements_help"), key="w_statements")
        penalty = st.number_input(
            T("penalty"), 0.0, 0.1, 0.002, 0.001, format="%.3f", help=T("penalty_help"), key="w_penalty"
        )
    link = st.radio(T("link"), ["identity", "log"], horizontal=True, format_func=lambda v: T(f"link_{v}"), key="w_link")
    link_floor = 1e-6
    if link == "log":
        link_floor = st.selectbox(
            T("link_floor"), [1e-6, 1e-3, 0.01, 0.05], help=T("link_floor_help"), format_func=str, key="w_floor"
        )
    consensus = st.checkbox(T("consensus"), value=False, help=T("consensus_help"), key="w_consensus")
    shared = kind == "multilabel" and st.checkbox(T("shared"), value=False, help=T("shared_help"), key="w_shared")
    thresholds = "off"
    if not shared and (kind != "multiclass" or per_class):
        thresholds = st.radio(
            T("thresholds"),
            ["off", "add", "replace"],
            horizontal=True,
            format_func=lambda v: T(f"thr_{v}"),
            help=T("thresholds_help"),
            key="w_thr",
        )
    grow, cross = 0, False
    if not (shared or consensus):
        grow = st.slider(T("grow"), 0, 6, 0, help=T("grow_help"), key="w_grow")
        cross = grow > 0 and st.checkbox(T("cross"), value=False, help=T("cross_help"), key="w_cross")
    seed = st.number_input(T("seed"), 0, 10_000, 0, key="w_seed")

# step 5 ------------------------------------------------------------------------------------------------
with step("s5", "s5_cap", "s5"):
    est_options = ["linear", "lightgbm", "xgboost"] + (["isolation_forest"] if kind == "anomaly" else [])
    estimator = st.selectbox(
        T("estimator"), est_options, format_func=lambda e: T("est_linear") if e == "linear" else e, key="w_est"
    )
    est_params: dict = {}
    if estimator == "linear" and kind != "regression":
        c_value = st.select_slider(
            T("est_C"), [0.01, 0.1, 1.0, 10.0, 100.0], value=1.0, help=T("est_C_help"), key="w_C"
        )
        if c_value != 1.0:
            est_params["C"] = float(c_value)
    elif estimator in ("lightgbm", "xgboost"):
        c1, c2, c3 = st.columns(3)
        n_est = c1.select_slider(T("est_trees"), [100, 200, 300, 600, 1000], value=300, key="w_trees")
        lr = c2.select_slider(T("est_lr"), [0.01, 0.03, 0.05, 0.1, 0.2], value=0.05, key="w_lr")
        if estimator == "lightgbm":
            est_params["num_leaves"] = int(c3.select_slider(T("est_leaves"), [7, 15, 31, 63], value=15, key="w_leaves"))
        else:
            est_params["max_depth"] = int(c3.select_slider(T("est_depth"), [2, 3, 4, 6, 8], value=4, key="w_depth"))
        est_params.update({"n_estimators": int(n_est), "learning_rate": float(lr)})
    calibration = "none"
    if kind not in ("regression", "multilabel") and estimator != "isolation_forest":
        calibration = "temperature" if st.checkbox(T("calibrate"), help=T("calibrate_help"), key="w_calib") else "none"
    stage = st.radio(
        T("stage"),
        ["development", "confirmation"],
        help=T("stage_help"),
        format_func=lambda s: T(f"stage_{s}"),
        key="w_stage",
    )
    n_splits = st.slider(T("n_splits"), 2, 6, 4, key="w_splits")
    test_fraction = st.slider(T("test_fraction"), 0.1, 0.3, 0.15, 0.05, key="w_testfrac")
    inner_splits = st.slider(T("inner_splits"), 2, 5, 3, key="w_inner")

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
        "colony": colony,
        "statements": int(statements),
        "literal_penalty": float(penalty),
        "max_literals": max_lit,
        "scaler": scaler,
        "tnorm": tnorm,
        "per_class": per_class,
        "seed": int(seed),
        "about": bool(about),
        "link": link,
        "link_floor": float(link_floor),
        "consensus": 5 if consensus else 0,
        "shared_labels": bool(shared),
        "thresholds": thresholds,
        "add_statements": int(grow),
        "cross_groups": 2 if cross else 0,
    },
    "estimator": {"name": estimator, "params": est_params, "calibration": calibration},
    "evaluation": {
        "stage": stage,
        "n_splits": n_splits,
        "test_fraction": float(test_fraction),
        "inner_splits": inner_splits,
    },
}

manual = st.session_state.get("manual_formula")
if manual and kind not in ("multiclass", "multilabel"):
    cfg_dict["iba"].update(init="manual", manual_formula=manual, search="none")
    st.sidebar.info(T("manual_on"))

try:
    cfg = StudyConfig.from_dict(cfg_dict)
except (ValueError, KeyError) as e:
    st.error(str(e))
    st.stop()

export = json.loads(json.dumps(cfg_dict, default=str))
if choice == "upload":
    export["data"]["params"]["path"] = up.name  # the temporary copy is not portable: point at your own file
export["name"] = Path(up.name).stem if choice == "upload" else source
st.sidebar.download_button(
    T("download"),
    yaml.safe_dump(export, sort_keys=False, allow_unicode=True),
    file_name=f"{export['name']}.yaml",
    help=T("download_help"),
)

# ----------------------------------------------------------------------------- header and fit
task_text = TASK_TEXT.get((source, kind), {}).get(lang, frame.targets.get(kind, ""))
st.title(frame.meta.get("title", source))
st.caption(
    T(
        "header_caption",
        kind=TASK_KIND[kind][lang],
        text=task_text,
        rows=len(frame.df),
        nvars=len(frame.features),
        ngroups=len(frame.groups),
    )
    + (f" · embeddings: {', '.join(frame.embeddings)}" if frame.embeddings else "")
)

try:
    with st.spinner(T("fitting")):
        prep, res = get_result(
            json.dumps(cfg.to_dict(), sort_keys=True, default=str), source, json.dumps(params, sort_keys=True)
        )
except Exception as e:  # show the problem instead of a stack trace
    st.error(f"{T('fit_error')}: {e}")
    st.stop()

last = res.splits[-1]
prim = PRIMARY[kind]
cols = st.columns(5)
cols[0].metric(
    metric_name(prim),
    fmt_metric(res.metrics[prim]),
    help=T("higher_better") if prim in HIGHER_IS_BETTER else T("lower_better"),
)
extra = [
    m
    for m in ("skill", "r2", "roc_auc", "macro_roc_auc", "accuracy", "balanced_accuracy", "pr_auc", "micro_f1", "f1")
    if m in res.metrics and m != prim
]
for c, m in zip(cols[1:4], extra[:3]):
    c.metric(metric_name(m), fmt_metric(res.metrics[m]), help=T("skill_help") if m == "skill" else None)
cols[4].metric(T("seconds"), f"{res.seconds:.1f}")


def views(split) -> dict:
    """The fitted parts of a split to read: one per label for multilabel tasks, else the split itself."""
    if kind == "multilabel":
        labels = list(frame.meta.get("labels") or [])
        return dict(zip(labels, split.info["_per_label"]))
    return {None: split}


tabs = st.tabs(
    [
        T("tab_guide"),
        T("tab_formulas"),
        T("tab_perf"),
        T("tab_explain"),
        T("tab_search"),
        T("tab_data"),
        T("tab_results"),
    ]
)

# ----------------------------------------------------------------------------- guide
with tabs[0]:
    st.markdown(guide("overview"))
    with st.expander(
        "Σ " + ("Interpolative Boolean Algebra" if lang == "en" else "Interpolativna Bulova algebra"), True
    ):
        st.markdown(guide("iba"))
    for key in ("s1", "s2", "s3", "s4", "s5"):
        with st.expander(T(key)):
            st.markdown(guide(key))
    with st.expander("🧭 " + ("Reading the results" if lang == "en" else "Čitanje rezultata")):
        st.markdown(guide("reading"))

# ----------------------------------------------------------------------------- formulas
with tabs[1]:
    if cfg.iba.representation != "iba":
        st.info(T("no_formulas"))
    elif "formula_per_class" in last.info:
        st.subheader(T("per_class_title"))
        spaces, sols = last.info["_spaces"], last.info["_solutions"]
        cls = st.selectbox(T("class"), list(sols))
        sp, sol = spaces[cls], sols[cls]
        rows = []
        for g, lits in enumerate(sol):
            if lits is None:
                continue
            names = [sp.names[i] for i in sp.members[g]]
            logic, gbp, legend = logic_and_gbp(names, lits, cfg.iba.tnorm)
            statement = say(last.info["formula_per_class"][cls][sp.groups[g]])
            rows.append({T("col_group"): sp.groups[g], T("col_formula"): statement, T("col_logic"): logic,
                         T("col_gbp"): gbp, T("col_legend"): legend})  # fmt: skip
        st.table(pd.DataFrame(rows).set_index(T("col_group")))  # a static table wraps long statements
        st.caption(T("formulas_caption"))
    else:
        view = views(last)
        key = st.selectbox(T("label"), list(view)) if kind == "multilabel" else None
        v = view[key]
        st.subheader(T("formulas_title", split=last.info.get("split")))
        coef = v.info.get("coefficients", {})
        space, sol = v.info["_space"], v.info["_solution"]
        rows = []
        for g, lits in enumerate(sol):
            if lits is None:
                continue
            names = [space.names[i] for i in space.members[g]]
            logic, gbp, legend = logic_and_gbp(names, lits, cfg.iba.tnorm)
            gname = space.groups[g]
            rows.append(
                {
                    T("col_group"): gname,
                    T("col_coef"): f"{coef[gname]:+.3f}" if gname in coef else "",
                    T("col_formula"): say(v.info["formula"][gname]),
                    T("col_logic"): logic,
                    T("col_gbp"): gbp,
                    T("col_legend"): legend,
                }
            )
        st.table(pd.DataFrame(rows).set_index(T("col_group")))  # a static table wraps long statements
        st.caption(T("formulas_caption"))
        with st.expander(T("stability")):
            per_split = {
                s.info["split"]: {g: say(f) for g, f in views(s)[key].info.get("formula", {}).items()}
                for s in res.splits
            }
            st.dataframe(pd.DataFrame(per_split).fillna("—"), width="stretch")

        if kind != "multilabel":
            st.subheader(T("editor"))
            st.caption(T("editor_text"))
            edited = {}
            ecols = st.columns(2)
            for gi, gname in enumerate(space.groups):
                names = [space.names[i] for i in space.members[gi]]
                cur = sol[gi] or frozenset()
                with ecols[gi % 2]:
                    st.markdown(f"**{gname}**")
                    a = st.multiselect(
                        T("is_high"),
                        names,
                        default=[names[j] for j, p in cur if p],
                        key=f"a_{cfg.fingerprint()}_{gname}",
                        placeholder=T("choose"),
                    )
                    n = st.multiselect(
                        T("is_not_high"),
                        [x for x in names if x not in a],
                        default=[names[j] for j, p in cur if not p and names[j] not in a],
                        key=f"n_{cfg.fingerprint()}_{gname}",
                        placeholder=T("choose"),
                    )
                    if a or n:
                        edited[gname] = {"asserted": a, "negated": n}
            b1, b2 = st.columns(2)
            if b1.button(T("evaluate_mine"), type="primary"):
                st.session_state["manual_formula"] = edited
                st.rerun()
            if manual and b2.button(T("back_auto")):
                st.session_state.pop("manual_formula", None)
                st.rerun()

# ----------------------------------------------------------------------------- performance
with tabs[2]:
    st.subheader(T("metrics_split"))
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
        long["series"] = long["series"].map({"y": T("actual"), "pred": T("iba_model"), "naive": T("naive")})
        st.altair_chart(
            alt.Chart(long)
            .mark_line(strokeWidth=1)
            .encode(x=alt.X("row:Q", title=T("row_time")), y="value:Q", color="series:N"),
            width="stretch",
        )
    elif kind in ("binary", "anomaly"):
        pred["bucket"] = pd.cut(pred["pred"], np.linspace(0, 1, 11), include_lowest=True).astype(str)
        cal = (
            pred.groupby("bucket", observed=True)
            .agg(predicted=("pred", "mean"), observed=("y", "mean"), n=("y", "size"))
            .reset_index()
        )
        st.markdown(T("calibration"))
        line = alt.Chart(pd.DataFrame({"x": [0, 1], "y": [0, 1]})).mark_line(strokeDash=[4, 4], color="gray")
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
        st.altair_chart(line.encode(x="x:Q", y="y:Q") + pts, width="stretch")
    elif kind == "multiclass":
        cm = pd.crosstab(pred["y"], pred["pred"], normalize="index").round(2)
        st.markdown(T("confusion"))
        st.dataframe(cm.style.background_gradient(axis=None, cmap="Blues"), width="stretch")
    else:  # multilabel: one row per label
        from sklearn.metrics import log_loss, roc_auc_score

        labels = list(frame.meta.get("labels") or [])
        Y = np.vstack([s.y for s in res.splits])
        P = np.vstack([s.pred for s in res.splits])
        rows = []
        for j, lab in enumerate(labels):
            y, p = Y[:, j], np.clip(P[:, j], 1e-6, 1 - 1e-6)
            rows.append(
                {
                    T("label"): lab,
                    "share": y.mean(),
                    "log loss": log_loss(y, p, labels=[0, 1]),
                    "ROC-AUC": roc_auc_score(y, p) if 0 < y.mean() < 1 else np.nan,
                }
            )
        st.markdown(T("per_label"))
        st.dataframe(pd.DataFrame(rows).round(3), hide_index=True, width="stretch")

    st.subheader(T("bench_title"))
    st.caption(T("bench_text"))
    bench = {
        "raw · linear": ("raw", "linear"),
        "raw · LightGBM": ("raw", "lightgbm"),
        "lasso": ("lasso", "linear"),
        "decision tree (depth 4)": ("raw", "tree"),
        "EBM (light)": ("raw", "ebm"),
        "one PCA per group": ("group_pca", "linear"),
    }
    picked = st.multiselect(T("bench_pick"), list(bench), default=["raw · linear", "raw · LightGBM", "lasso"])
    if st.button(T("bench_run")):
        out = [{"model": T("this_config"), **res.metrics}]
        for name in picked:
            rep, est = bench[name]
            d = json.loads(json.dumps(cfg.to_dict(), default=str))
            d["iba"]["representation"], d["estimator"]["name"] = rep, est
            with st.spinner(name):
                _, r = get_result(json.dumps(d, sort_keys=True), source, json.dumps(params, sort_keys=True))
            out.append({"model": name, **r.metrics})
        st.dataframe(pd.DataFrame(out).set_index("model").round(4), width="stretch")

# ----------------------------------------------------------------------------- explain
with tabs[3]:
    view = views(last)
    key = st.selectbox(T("label"), list(view), key="explain_label") if kind == "multilabel" else None
    v = view[key]
    model = getattr(v, "model", None)
    readable = cfg.iba.representation == "iba" and cfg.estimator.name == "linear" and model is not None
    if not readable or ("_space" not in v.info and "_spaces" not in v.info):
        st.info(T("explain_na"))
    else:
        est, Z = model
        test_rows = v.test
        pos = st.slider(T("test_row"), 0, len(test_rows) - 1, len(test_rows) // 2)
        r = int(test_rows[pos])
        pv = np.round(v.pred[pos], 3)
        st.markdown(T("row_line", r=r, y=v.y[pos], p=pv if np.ndim(pv) == 0 else dict(zip(est.classes_, pv))))
        contrib = est.contributions(Z[[r]])
        feats = v.info.get("feature_names", [])
        if "_spaces" in v.info:  # one formula set per class: explain one class's score
            classes = list(est.classes_)
            default = int(np.argmax(v.pred[pos])) if np.ndim(v.pred[pos]) else 0
            cls = st.selectbox(T("explain_class"), classes, index=default)
            space, sol = v.info["_spaces"][str(cls)], v.info["_solutions"][str(cls)]
            ci = classes.index(cls)
            prefix = f"{cls}: "
        else:
            space, sol, ci, prefix = v.info["_space"], v.info["_solution"], None, ""
        rows = []
        for gi, lits in enumerate(sol):
            if lits is None:
                continue
            gname = space.groups[gi]
            k = feats.index(prefix + gname)
            names = [space.names[i] for i in space.members[gi]]
            logic, _, legend = logic_and_gbp(names, lits, cfg.iba.tnorm)
            order = sorted(lits, key=lambda x: (not x[1], x[0]))  # the symbols' order in logic_and_gbp
            parts = [
                f"{'' if p else '¬'}{SYMBOLS[i]} = "
                f"{(space.P[r, space.members[gi][j]] if p else 1 - space.P[r, space.members[gi][j]]):.2f}"
                for i, (j, p) in enumerate(order)
            ]
            value = Z[r, k]
            if cfg.iba.link == "log":
                value = float(np.exp(value))
            c = None
            if contrib is not None:
                c = float(contrib[0, k]) if contrib.ndim == 2 else float(contrib[0, k, ci])
            rows.append({T("col_group"): gname, T("col_logic"): logic, T("col_literals"): " · ".join(parts),
                         T("col_value"): value, T("col_contrib"): c, T("col_legend"): legend})  # fmt: skip
        df = pd.DataFrame(rows)
        st.dataframe(
            df,
            hide_index=True,
            width="stretch",
            column_config={T("col_value"): st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f")},
        )
        if df[T("col_contrib")].notna().any():
            st.altair_chart(
                alt.Chart(df.rename(columns={T("col_contrib"): "c"}))
                .mark_bar()
                .encode(
                    x=alt.X("c:Q", title=T("contrib_axis")),
                    y=alt.Y(f"{T('col_group')}:N", sort="-x"),
                    color=alt.condition("datum.c > 0", alt.value("#2b8a3e"), alt.value("#c92a2a")),
                ),
                width="stretch",
            )
        scaler_txt = {"minmax": T("scaler_minmax"), "rank": T("scaler_rank")}[cfg.iba.scaler]
        st.caption(
            T("explain_caption", scaler=scaler_txt, tnorm={"product": "a·b", "minimum": "min(a, b)"}[cfg.iba.tnorm])
        )

# ----------------------------------------------------------------------------- search
with tabs[4]:
    v = next(iter(views(last).values()))
    hist = v.info.get("_history", [])
    if not hist:
        st.info(T("no_search"))
    else:
        h = pd.DataFrame(hist, columns=["evaluated", "fitness", "best so far"])
        st.altair_chart(
            alt.Chart(h.melt("evaluated"))
            .mark_line()
            .encode(
                x=alt.X("evaluated:Q", title=T("evaluated")),
                y=alt.Y("value:Q", title=T("search_axis"), scale=alt.Scale(zero=False)),
                color="variable:N",
            ),
            width="stretch",
        )
        s = v.info["search"]
        st.write(
            {
                T("start_formula"): s.get("start"),
                T("evaluated"): s.get("evaluations"),
                T("start_fitness"): s.get("start_fitness"),
                T("best_fitness"): s.get("best_fitness"),
            }
        )

# ----------------------------------------------------------------------------- data
with tabs[5]:
    st.subheader(T("groups_title"))
    g0 = next(iter(views(last).values())).info.get("groups") or frame.groups
    st.dataframe(
        pd.DataFrame(
            [
                {
                    T("col_group"): g,
                    T("variables"): ", ".join(c),
                    T("meaning"): "; ".join(frame.descriptions.get(x, x) for x in c),
                }
                for g, c in g0.items()
            ]
        ),
        hide_index=True,
        width="stretch",
    )
    st.subheader(T("first_rows"))
    st.dataframe(frame.df.head(200), width="stretch")
    if frame.embeddings and emb_mode == "prototype" and kind != "multilabel":
        from ibalab.embeddings import EmbeddingPredicates

        st.subheader(T("prototypes"))
        st.caption(T("prototypes_text"))
        train = last.info["_train"]
        for name, E in frame.embeddings.items():
            ep = EmbeddingPredicates("prototype", n_comp, kind, cfg.iba.seed)
            S = ep.fit(E[train], None).transform(E)
            summary = {}
            tcol = frame.targets.get(kind)
            for k in range(S.shape[1]):
                top = train[np.argsort(-S[train, k])[:200]]
                col = frame.df.iloc[top][frame.features[:8]].mean()
                if tcol in frame.df and pd.api.types.is_numeric_dtype(frame.df[tcol]):
                    col[f"target: {tcol}"] = frame.df.iloc[top][tcol].mean()
                summary[f"prototype {k + 1}"] = col
            st.markdown(f"**{name}**")
            st.dataframe(pd.DataFrame(summary).round(3), width="stretch")

# ----------------------------------------------------------------------------- results
with tabs[6]:
    st.caption(T("results_text"))
    readme = ROOT / ("README.sr.md" if lang == "sr" else "README.md")
    if readme.exists():
        txt = readme.read_text(encoding="utf-8")
        a, b = "<!-- results:start -->", "<!-- results:end -->"
        if a in txt and b in txt:
            body = txt[txt.index(a) + len(a) : txt.index(b)]
            for part in re.split(r"(!\[[^\]]*\]\([^)]+\))", body):  # draw the figures, the markdown around them
                m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", part)
                if m:
                    img = ROOT / m.group(2)
                    if img.exists():
                        st.image(str(img), caption=m.group(1))
                elif part.strip():  # repository links point to GitHub, since the app has no file browser
                    st.markdown(re.sub(r"\]\((?!https?://|#)([^)]+)\)", rf"]({REPO}/blob/main/\1)", part))
    reports = sorted((ROOT / "docs" / "results").glob("E*_*.md"))
    if reports:
        with st.expander(T("full_report")):
            pick = st.selectbox(T("full_report"), reports, format_func=lambda p: p.stem, label_visibility="collapsed")
            st.markdown(pick.read_text())

st.sidebar.divider()
st.sidebar.caption(T("footer", names=", ".join(s for s in SOURCES if s != "csv")))
