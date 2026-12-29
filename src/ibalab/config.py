"""Study configuration: one YAML file describes a complete, reproducible study.

Every section has defaults, so a minimal study needs only ``data`` and ``task``::

    name: occupancy-iba
    data: {source: occupancy}
    task: {kind: binary, target: Occupancy}
    groups: {mode: source}                 # or: {mode: auto, method: hierarchical, k: auto}
    iba: {init: correlation, search: abc, budget: 400}
    estimator: {name: linear}
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path
from typing import Any

TASKS = ("regression", "binary", "multiclass", "anomaly", "multilabel")
TRANSFORMS = ("raw", "zscore", "diff", "lag", "rolling_mean", "rolling_std", "log")
GROUP_MODES = ("source", "manual", "auto", "single", "none")
CLUSTER_METHODS = ("hierarchical", "spectral", "kmeans", "varclus")
EMBEDDING_MODES = ("prototype", "class_prototype", "probe", "pca", "raw", "exclude")
INITS = ("correlation", "random", "empty", "manual", "llm")
SEARCHES = ("none", "abc", "pso", "de", "random")
ESTIMATORS = ("linear", "lightgbm", "xgboost", "isolation_forest", "ebm", "ebm_full", "tree", "rulefit", "symreg")
FAMILIES = ("auto", "poisson", "ordinal", "cox")
EXTRA_METRICS = ("poisson_deviance", "weighted_kappa", "concordance")
LITERAL_RULES = ("sqrt", "log2")
REPRESENTATIONS = ("iba", "raw", "raw_about", "pca", "group_pca", "lasso")
# IBA options added after the first results: at these values they are left out of the fingerprint, so that studies
# recorded before an option existed keep their fingerprint
LATER_IBA_DEFAULTS = {
    "link_floor": 1e-6,
    "consensus": 0,
    "consensus_share": 0.5,
    "shared_labels": False,
    "selection": "search",
    "max_statements": 0,
    "cross_groups": 0,
    "sparse_choice": "1se",
    "add_statements": 0,
    "add_min_gain": 0.005,
    "add_rule": "gain",
    "add_fold_slack": 0,
    "statement_pairs": False,
    "fold_safe": False,
    "search_link": False,
    "unique_statements": False,
    "stable_ties": False,
    "about_shape": "gaussian",
    "thresholds": "off",
    "cuts": 1,
    "cut_rounding": "digits",
    "about_levels": 0,
    "fixed_statements": {},
}


@dataclass
class DataConfig:
    source: str = "occupancy"
    params: dict[str, Any] = field(default_factory=dict)  # source-specific options (e.g. resample)
    max_rows: int | None = None  # keep the last rows (time series) or a stratified sample


@dataclass
class TaskConfig:
    kind: str = "regression"
    target: str | None = None  # default: the source's default target for this kind
    horizon: int = 0  # time series: predict the target h steps ahead (0 = now / nowcast)
    target_transform: str = "level"  # level | change (y[t+h] - y[t]) — regression only
    threshold_quantile: float | None = None  # binary from a numeric target: y > training quantile
    labels: list[str] | None = None  # multilabel: the 0/1 label columns (default: the source's list)


@dataclass
class TransformConfig:
    """Per-group transformation recipe; ``per_group`` overrides the default for named groups."""

    default: list[str] = field(default_factory=lambda: ["raw"])
    windows: list[int] = field(default_factory=lambda: [24])  # for zscore / rolling_*
    lags: list[int] = field(default_factory=lambda: [1])  # for lag / diff
    per_group: dict[str, list[str]] = field(default_factory=dict)
    # "auto": every group picks one recipe from `candidates`, scored on inner folds of the training rows
    select: str | None = None
    candidates: list[list[str]] = field(
        default_factory=lambda: [
            ["raw"],
            ["raw", "diff"],
            ["raw", "zscore"],
            ["raw", "lag"],
            ["raw", "rolling_std"],
            ["raw", "diff", "zscore"],
        ]
    )


@dataclass
class GroupConfig:
    mode: str = "source"  # source groups | manual | auto (clustering) | single | none (1 col = 1 group)
    manual: dict[str, list[str]] = field(default_factory=dict)
    method: str = "hierarchical"
    k: int | str = "auto"  # number of groups or "auto"
    k_range: list[int] = field(default_factory=lambda: [2, 12])
    max_group_size: int = 8
    include: list[str] = field(default_factory=list)  # empty = all
    exclude: list[str] = field(default_factory=list)


@dataclass
class EmbeddingConfig:
    mode: str = "prototype"  # one mode, or several joined by "+" ("probe+class_prototype"), each its own group
    n_components: int = 4  # prototypes / principal components / raw dimensions kept
    group_size: int = 0  # >0: an embedding's predicates are split into groups of this many (0: one group)
    block_modes: dict = field(default_factory=dict)  # per embedding block ("residual": "probe"), over ``mode``
    # "fixed": the probe of E5 and E38 (C = 0.5; inner folds of shuffled rows). "tuned": its regularisation is chosen on
    # inner folds of the training rows that keep blocks (days, patients) whole and time in order
    probe: str = "fixed"


@dataclass
class IBAConfig:
    representation: str = "iba"  # iba | raw | raw_about | pca | group_pca | lasso (benchmarks)
    scaler: str = "rank"
    # generalized product: "product" (independent attributes), "minimum" (one quantity measured twice), or fitted to
    # the training rows: "copula" (their empirical copula) or "gumbel" (a Gumbel copula per statement); see
    # algebra.CopulaProduct
    tnorm: str = "product"
    max_literals: int | str = 2  # literals per formula: a number, or "sqrt" / "log2" of each group's size
    init: str = "correlation"
    manual_formula: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    llm_formula_file: str | None = None
    search: str = "none"
    budget: int = 400
    colony: int = 16
    literal_penalty: float = 0.002  # relative fitness penalty per literal (parsimony)
    # statements per group: 1 = one conjunction per group; 2 lets the search add a second conjunction of the same
    # group's attributes, with its own weight (a wider search space; each statement stays a conjunction)
    statements: int = 1
    per_class: bool = False  # multiclass: one formula per class (one against the rest)
    # "x about v": closeness to the class's typical value v (training rows only); per-class formulas use the class,
    # a binary task its event class
    about: bool = False
    about_shape: str = "gaussian"  # "x about v" as exp(-z^2 / 2) or, with heavier tails, "cauchy": 1 / (1 + z^2)
    # "x above t": a soft step at each variable's best cut point t on the training rows (see pipeline.with_thresholds);
    # "add" next to "x high", "replace" instead of it, "off" not at all
    thresholds: str = "off"
    # up to ``cuts`` cut points per variable, each the split that most reduces the error left by the earlier ones
    cuts: int = 1
    # the cut point in the text is the one computed, so it is rounded: "digits" = to three significant digits, which can
    # push the cut of a variable that moves little around a large value out of its range (2388.15 -> 2390);
    # "spread" = to about 1 % of the variable's own spread on the training rows
    cut_rounding: str = "digits"
    # numeric targets: "x about v" for v = the variable's typical value among the training rows in each of this many
    # levels of the target (3: low, middle, high), for raw variables and their rolling means; 0 = off
    about_levels: int = 0
    # how formula values enter the model: as degrees of truth, or as their logarithm ("log": a product of literals
    # becomes a sum of log-degrees, which a linear model can weigh like a naive-Bayes score)
    link: str = "identity"
    # the log link's floor: a statement's degree is raised to at least this before the logarithm, so that one
    # statement can add at most log(link_floor) of evidence (1e-6 = practically unbounded; 0.01 bounds it at -4.6)
    link_floor: float = 1e-6
    # consensus formulas: the formula is chosen on ``consensus`` parts of the training rows (each leaving one part
    # out; with a search, each part on its own seed), and a literal is kept when it is chosen on at least
    # ``consensus_share`` of them (stability selection). 0 = one formula from all training rows
    consensus: int = 0
    consensus_share: float = 0.5
    # multilabel: one formula set per label (False) or one formula set shared by all labels, each label with its own
    # weights on the shared statements (True), so the explanation does not grow with the number of labels
    shared_labels: bool = False
    # how the statements are chosen: "search" = one conjunction per group (or ``statements`` of them) from the start
    # formula and the search; "sparse" = many candidate conjunctions per group, a few chosen by a lasso path scored on
    # inner folds (see ibalab.sparse), at most ``max_statements`` of them (0 = no cap); ``cross_groups`` = k adds
    # pairs of literals from two groups (each group's k strongest), the statements that express interactions
    selection: str = "search"
    max_statements: int = 0
    cross_groups: int = 0
    # sparse: which point of the path: "1se" = the sparsest within one standard error of the best inner-fold score,
    # "cv" = the best score, "cap" = as many statements as max_statements allows (the cap is then the setting tuned)
    sparse_choice: str = "1se"
    # grow the chosen formula: up to ``add_statements`` more statements (within a group, or across groups with
    # ``cross_groups``), each the candidate that best explains what the formula leaves unexplained and kept only if
    # it improves the inner-fold score (see ibalab.sparse.grow); 0 = off
    add_statements: int = 0
    add_min_gain: float = 0.005  # the relative improvement of the inner-fold score a grown statement must bring
    # which grown statements stay: "gain" = the mean inner-fold score improves by ``add_min_gain``; "folds" = the loss
    # improves on every inner fold but ``add_fold_slack`` of them AND the mean score, literal penalty included,
    # improves (no fixed threshold). ``add_statements: -1`` caps the growth at one statement per group
    add_rule: str = "gain"
    add_fold_slack: int = 0
    # E32: grown candidates also combine two of the formula's own statements, "A AND B" and "A AND NOT B"
    statement_pairs: bool = False
    # E33: "x above t" cut again inside each inner fold, so the folds that score formulas never saw the labels
    # that chose the cut (the final formula still uses the cut chosen on all training rows)
    fold_safe: bool = False
    # statements carried over from another fit, as its ``formula_dict`` ({statement: {asserted, negated}}):
    # used as they are (groups, literals, grown statements, the cut points of "x above t"); only the attribute
    # scaling and the soft steps' widths are refitted on the training rows, and no statement is chosen or grown
    fixed_statements: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    # fixes before the expansion (off by default so earlier results keep their fingerprints):
    # the search scores formulas through the model's link (log link: log degrees of truth, as the model sees them)
    search_link: bool = False
    # a group's second statement slot may not repeat its first statement (a repeat counts as an empty slot)
    unique_statements: bool = False
    # near-ties in the automatic grouping resolve the same way with any library version
    stable_ties: bool = False
    # "fit": the model on top learns its weights on the training rows; "manual": the statements' weights and the
    # intercept are given (``manual_weights`` = {statement's group: weight}, on the statements' values as the linear
    # model sees them), so that statements and weights learned elsewhere can be scored as they are (rule transfer)
    weights: str = "fit"
    manual_weights: dict[str, float] = field(default_factory=dict)
    manual_intercept: float = 0.0
    seed: int = 0


@dataclass
class EstimatorConfig:
    name: str = "linear"
    params: dict[str, Any] = field(default_factory=dict)
    # classification only: "temperature" rescales the predicted probabilities by one temperature fitted on
    # out-of-fold predictions inside the training rows (inner folds, blocks kept whole), against overconfidence
    calibration: str = "none"
    # the regression family of the linear model on top, for a numeric target (task.kind: regression): "auto" = ridge;
    # "poisson" = counts, "ordinal" = ordered grades, "cox" = time to an event (params: C, and for cox ``horizon``).
    # Every family predicts the expected value of the target, so all models are scored alike (see ibalab.families)
    family: str = "auto"


@dataclass
class EvalConfig:
    # the protocol follows from the data: walk-forward for time series, whole blocks for blocked data, stratified folds
    # for tables, the source's own test sets where it has them; "auto" is the only value (kept for old result files)
    protocol: str = "auto"
    n_splits: int = 4
    repeats: int = 1
    test_fraction: float = 0.15  # confirmation hold-out kept aside (never used in development)
    stage: str = "development"  # development | confirmation | rolling (the hold-out cut into `windows`)
    windows: int = 3
    inner_splits: int = 3
    seed: int = 0  # fixes the hold-out and the folds (kept apart from iba.seed so that
    # seeds of a randomised method are compared on identical splits)
    extra_metrics: list[str] = field(default_factory=list)  # regression only: reported next to RMSE, never optimised


@dataclass
class StudyConfig:
    name: str = "study"
    data: DataConfig = field(default_factory=DataConfig)
    task: TaskConfig = field(default_factory=TaskConfig)
    transforms: TransformConfig = field(default_factory=TransformConfig)
    groups: GroupConfig = field(default_factory=GroupConfig)
    embeddings: EmbeddingConfig = field(default_factory=EmbeddingConfig)
    iba: IBAConfig = field(default_factory=IBAConfig)
    estimator: EstimatorConfig = field(default_factory=EstimatorConfig)
    evaluation: EvalConfig = field(default_factory=EvalConfig)

    def validate(self) -> StudyConfig:
        checks = [
            (self.task.kind, TASKS, "task.kind"),
            (self.groups.mode, GROUP_MODES, "groups.mode"),
            (self.groups.method, CLUSTER_METHODS, "groups.method"),
            (self.iba.init, INITS, "iba.init"),
            (self.iba.search, SEARCHES, "iba.search"),
            (self.iba.representation, REPRESENTATIONS, "iba.representation"),
            (self.estimator.name, ESTIMATORS, "estimator.name"),
            (self.embeddings.probe, ("fixed", "tuned"), "embeddings.probe"),
        ]
        for value, allowed, name in checks:
            if value not in allowed:
                raise ValueError(f"{name} = {value!r}; choose from {allowed}")
        if self.transforms.select not in (None, "auto"):
            raise ValueError("transforms.select must be null or 'auto'")
        for m in self.embeddings.mode.split("+"):
            if m not in EMBEDDING_MODES:
                raise ValueError(f"embeddings.mode: unknown mode {m!r}")
        for m in "+".join(self.embeddings.block_modes.values()).split("+") if self.embeddings.block_modes else []:
            if m not in EMBEDDING_MODES:
                raise ValueError(f"embeddings.block_modes: unknown mode {m!r}")
        if self.embeddings.group_size < 0:
            raise ValueError("embeddings.group_size must be 0 or positive")
        if self.iba.fixed_statements and (self.iba.per_class or self.task.kind == "multiclass"):
            raise ValueError("iba.fixed_statements takes one formula: not for multiclass tasks")
        recipes = [*self.transforms.per_group.values(), *self.transforms.candidates]
        for t in self.transforms.default + [t for v in recipes for t in v]:
            if t not in TRANSFORMS:
                raise ValueError(f"unknown transformation {t!r}; choose from {TRANSFORMS}")
        if self.evaluation.protocol != "auto":
            raise ValueError("evaluation.protocol must be 'auto': the split protocol follows from the data")
        if self.evaluation.stage not in ("development", "confirmation", "rolling"):
            raise ValueError("evaluation.stage must be 'development', 'confirmation' or 'rolling'")
        if self.iba.tnorm not in ("product", "minimum", "copula", "gumbel"):
            raise ValueError("iba.tnorm must be 'product', 'minimum', 'copula' or 'gumbel'")
        if self.iba.scaler not in ("rank", "minmax"):
            raise ValueError("iba.scaler must be 'rank' or 'minmax'")
        if self.iba.about and self.task.kind == "regression":
            raise ValueError("iba.about needs classes: a binary, anomaly or multiclass task")
        if self.iba.statements not in (1, 2, 3):
            raise ValueError("iba.statements must be 1, 2 or 3")
        if self.iba.link not in ("identity", "log"):
            raise ValueError("iba.link must be 'identity' or 'log'")
        if not 0 < float(self.iba.link_floor) < 0.5:
            raise ValueError("iba.link_floor must lie between 0 and 0.5")
        if self.iba.consensus == 1 or self.iba.consensus < 0:
            raise ValueError("iba.consensus must be 0 (off) or at least 2 parts")
        if not 0 < float(self.iba.consensus_share) <= 1:
            raise ValueError("iba.consensus_share must lie in (0, 1]")
        if self.iba.shared_labels and self.task.kind != "multilabel":
            raise ValueError("iba.shared_labels needs a multilabel task")
        if self.iba.selection not in ("search", "sparse"):
            raise ValueError("iba.selection must be 'search' or 'sparse'")
        if self.iba.selection == "sparse" and (self.iba.shared_labels or self.iba.consensus):
            raise ValueError("iba.selection 'sparse' does not combine with shared_labels or consensus")
        if self.iba.selection == "sparse" and self.task.kind == "multiclass" and not self.iba.per_class:
            raise ValueError("iba.selection 'sparse' for multiclass needs iba.per_class")
        if self.iba.sparse_choice not in ("1se", "cv", "cap"):
            raise ValueError("iba.sparse_choice must be '1se', 'cv' or 'cap'")
        if self.iba.sparse_choice == "cap" and self.iba.selection == "sparse" and not self.iba.max_statements:
            raise ValueError("iba.sparse_choice 'cap' needs iba.max_statements")
        if min(int(self.iba.max_statements), int(self.iba.cross_groups)) < 0 or int(self.iba.add_statements) < -1:
            raise ValueError("iba.max_statements and iba.cross_groups must be >= 0, iba.add_statements >= -1")
        if self.iba.add_rule not in ("gain", "folds") or int(self.iba.add_fold_slack) < 0:
            raise ValueError("iba.add_rule must be gain or folds, iba.add_fold_slack >= 0")
        if self.iba.add_statements and (self.iba.shared_labels or self.iba.consensus):
            raise ValueError("iba.add_statements does not combine with shared_labels or consensus")
        if self.iba.about_shape not in ("gaussian", "cauchy"):
            raise ValueError("iba.about_shape must be 'gaussian' or 'cauchy'")
        if self.iba.thresholds not in ("off", "add", "replace"):
            raise ValueError("iba.thresholds must be 'off', 'add' or 'replace'")
        if int(self.iba.cuts) < 1 or self.iba.cut_rounding not in ("digits", "spread"):
            raise ValueError("iba.cuts must be >= 1 and iba.cut_rounding 'digits' or 'spread'")
        if self.iba.fold_safe and (self.iba.cuts > 1 or self.iba.cut_rounding != "digits"):
            raise ValueError("iba.fold_safe supports one cut point per variable, rounded to digits")
        if self.iba.about_levels and (self.task.kind != "regression" or not 2 <= int(self.iba.about_levels) <= 5):
            raise ValueError("iba.about_levels is 0 or 2 to 5 and needs a regression task")
        if self.iba.thresholds != "off" and self.task.kind == "multiclass" and not self.iba.per_class:
            raise ValueError("iba.thresholds for multiclass needs iba.per_class (a cut point per class)")
        if self.iba.thresholds != "off" and self.task.kind == "multilabel" and self.iba.shared_labels:
            raise ValueError("iba.thresholds does not combine with shared_labels")
        if self.estimator.calibration not in ("none", "temperature"):
            raise ValueError("estimator.calibration must be 'none' or 'temperature'")
        if self.estimator.calibration != "none" and self.task.kind == "regression":
            raise ValueError("estimator.calibration needs a classification task")
        if self.estimator.family not in FAMILIES:
            raise ValueError(f"estimator.family must be one of {FAMILIES}")
        if self.estimator.family != "auto" and (
            self.task.kind != "regression" or self.estimator.name != "linear" or self.iba.weights == "manual"
        ):
            raise ValueError("estimator.family needs task.kind 'regression' and a fitted linear estimator")
        if self.evaluation.extra_metrics and self.task.kind != "regression":
            raise ValueError("evaluation.extra_metrics needs task.kind 'regression'")
        for m in self.evaluation.extra_metrics:
            if m not in EXTRA_METRICS:
                raise ValueError(f"evaluation.extra_metrics: {m!r}; choose from {EXTRA_METRICS}")
        if self.iba.weights not in ("fit", "manual"):
            raise ValueError("iba.weights must be 'fit' or 'manual'")
        if self.iba.weights == "manual" and (self.iba.representation != "iba" or self.task.kind == "multiclass"):
            raise ValueError(
                "iba.weights 'manual' needs the IBA representation and a regression, binary or anomaly task"
            )
        ml = self.iba.max_literals
        if isinstance(ml, str) and ml not in LITERAL_RULES or not isinstance(ml, str) and int(ml) < 1:
            raise ValueError(f"iba.max_literals must be a whole number >= 1 or one of {LITERAL_RULES}")
        return self

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def fingerprint(self) -> str:
        """Short hash of everything that affects results (not the name)."""
        d = self.to_dict()
        d.pop("name")
        if d["transforms"]["select"] is None:  # options added later leave older fingerprints unchanged
            d["transforms"].pop("select")
            d["transforms"].pop("candidates")
        if d["task"]["labels"] is None:
            d["task"].pop("labels")
        if d["evaluation"]["stage"] != "rolling":
            d["evaluation"].pop("windows")
        if not d["iba"]["about"]:
            d["iba"].pop("about")
        if d["embeddings"]["group_size"] == 0:
            d["embeddings"].pop("group_size")
        if not d["embeddings"]["block_modes"]:
            d["embeddings"].pop("block_modes")
        if d["embeddings"]["probe"] == "fixed":
            d["embeddings"].pop("probe")
        if d["iba"]["link"] == "identity":
            d["iba"].pop("link")
        if d["iba"]["statements"] == 1:
            d["iba"].pop("statements")
        for k, v in LATER_IBA_DEFAULTS.items():
            if d["iba"][k] == v:
                d["iba"].pop(k)
        if d["estimator"]["calibration"] == "none":
            d["estimator"].pop("calibration")
        if d["estimator"]["family"] == "auto":
            d["estimator"].pop("family")
        if not d["evaluation"]["extra_metrics"]:
            d["evaluation"].pop("extra_metrics")
        if d["iba"]["weights"] == "fit":
            for k in ("weights", "manual_weights", "manual_intercept"):
                d["iba"].pop(k)
        return hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> StudyConfig:
        sections = {f.name: f.type for f in fields(cls)}
        kwargs: dict[str, Any] = {}
        for key, value in (d or {}).items():
            if key not in sections:
                raise KeyError(f"unknown config section {key!r}")
            if key == "name":
                kwargs[key] = value
                continue
            sub = {f.name: f for f in fields(cls)}[key].default_factory()  # type: ignore[misc]
            for k, v in (value or {}).items():
                if not hasattr(sub, k):
                    raise KeyError(f"unknown option {key}.{k}")
                setattr(sub, k, v)
            kwargs[key] = sub
        return cls(**kwargs).validate()

    @classmethod
    def from_yaml(cls, path: str | Path) -> StudyConfig:
        import yaml

        return cls.from_dict(yaml.safe_load(Path(path).read_text(encoding="utf-8")))

    def to_yaml(self) -> str:
        import yaml

        return yaml.safe_dump(self.to_dict(), sort_keys=False)


def override(cfg: StudyConfig, **dotted: Any) -> StudyConfig:
    """Copy of ``cfg`` with options changed by dotted names, e.g. ``override(c, **{"iba.init": "random"})``."""
    d = cfg.to_dict()
    for key, value in dotted.items():
        section, option = key.split(".", 1)
        d[section][option] = value
    return StudyConfig.from_dict(d)
