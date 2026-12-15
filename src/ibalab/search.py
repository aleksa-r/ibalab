"""Searching the space of formulas: artificial bee colony (ABC), particle swarm optimisation (PSO),
differential evolution (DE) and random search.

The fitness of a formula is its mean inner-validation loss with a linear model on the
training rows of the current split, times ``1 + penalty * number of literals`` (parsimony).
Evaluations are cached by formula, and the budget counts distinct formulas evaluated.

ABC moves between formulas directly (add, drop, flip or swap a literal). PSO and DE work on a
continuous code of a formula: one number in [-1, 1] per predicate; a predicate whose number is at
least 0.5 in size enters its group's conjunction, asserted if the number is positive and negated if
it is negative, the largest ones first up to the group's literal limit (see ``decode``).
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

import numpy as np

from .formula import PredicateSpace, Solution, limit, n_literals, random_solution


def key(sol: Solution):
    return tuple(None if s is None else tuple(sorted(s)) for s in sol)


def neighbour(space: PredicateSpace, sol: Solution, rng: np.random.Generator, max_literals: int) -> Solution:
    """One random local move: add, drop, flip or swap a literal, or switch a group on/off."""
    out = list(sol)
    g = int(rng.integers(len(out)))
    size = len(space.members[g])
    cur = out[g]
    if cur is None:
        out[g] = frozenset([(int(rng.integers(size)), bool(rng.random() < 0.5))])
        return tuple(out)
    lits = set(cur)
    used = {j for j, _ in lits}
    moves = ["flip", "off"]
    if len(lits) < min(limit(max_literals, g), size):
        moves.append("add")
    if len(lits) > 1:
        moves.append("drop")
    if len(used) < size:
        moves.append("swap")
    move = moves[int(rng.integers(len(moves)))]
    if move == "off":
        out[g] = None
        return tuple(out)
    if move == "flip":
        j, pos = sorted(lits)[int(rng.integers(len(lits)))]
        lits.remove((j, pos))
        lits.add((j, not pos))
    elif move == "add":
        free = [j for j in range(size) if j not in used]
        lits.add((int(rng.choice(free)), bool(rng.random() < 0.5)))
    elif move == "drop":
        lits.remove(sorted(lits)[int(rng.integers(len(lits)))])
    elif move == "swap":
        j, pos = sorted(lits)[int(rng.integers(len(lits)))]
        free = [k for k in range(size) if k not in used]
        lits.remove((j, pos))
        lits.add((int(rng.choice(free)), pos))
    out[g] = frozenset(lits)
    return tuple(out)


def unique_statements(space: PredicateSpace, sol: Solution) -> Solution:
    """``sol`` with every slot that repeats an earlier slot of the same group (same members and literals) emptied."""
    seen, out = set(), []
    for g, lits in enumerate(sol):
        k = None if lits is None else (tuple(space.members[g]), lits)
        if k is not None and k in seen:
            out.append(None)
            continue
        if k is not None:
            seen.add(k)
        out.append(lits)
    return tuple(out)


@dataclass
class Fitness:
    """Cached fitness of formulas on fixed inner folds."""

    space: PredicateSpace
    y: np.ndarray
    folds: Sequence[tuple[np.ndarray, np.ndarray]]
    loss_fn: Callable[[np.ndarray, np.ndarray, np.ndarray, np.ndarray], float]
    tnorm: str = "product"
    penalty: float = 0.002
    cache: dict = field(default_factory=dict)
    history: list = field(default_factory=list)
    fold_P: list | None = None  # one predicate matrix (training rows) per inner fold, cut on that fold's rows
    link: str = "identity"  # "log": score log degrees of truth, as a model with the log link sees them
    floor: float = 1e-6
    unique: bool = False  # a slot that repeats an earlier slot of its group counts as empty

    def __call__(self, sol: Solution) -> float:
        if self.unique:
            sol = unique_statements(self.space, sol)
        k = key(sol)
        if k not in self.cache:
            if self.fold_P is None:
                Z = self._link(self.space.features(sol, self.tnorm))
                losses = [self.loss_fn(Z[tr], self.y[tr], Z[va], self.y[va]) for tr, va in self.folds]
            else:
                losses = []
                for (tr, va), Pf in zip(self.folds, self.fold_P):
                    Z = PredicateSpace(
                        Pf, self.space.names, self.space.groups, self.space.members, self.space.extra, self.space.gp
                    ).features(sol, self.tnorm)
                    losses.append(self.loss_fn(Z[tr], self.y[tr], Z[va], self.y[va]))
            loss = float(np.mean(losses)) * (1 + self.penalty * n_literals(sol))
            # 9 significant digits: different CPUs and BLAS builds differ in the last bits of a sum, and without
            # rounding those bits decide comparisons in the search and send it down different paths
            self.cache[k] = float(f"{loss:.9g}")
            best = min(self.cache.values())
            self.history.append((len(self.cache), self.cache[k], best))
        return self.cache[k]

    def _link(self, Z: np.ndarray) -> np.ndarray:
        return np.log(np.clip(Z, self.floor, 1.0)) if self.link == "log" else Z

    @property
    def n_evals(self) -> int:
        return len(self.cache)


def random_search(fit: Fitness, start: Solution, budget: int, rng: np.random.Generator, max_literals: int) -> Solution:
    best, bf = start, fit(start)
    tries = 0
    while fit.n_evals < budget and tries < budget * 5:
        tries += 1
        s = random_solution(fit.space, rng, max_literals)
        f = fit(s)
        if f < bf:
            best, bf = s, f
    return best


def abc(
    fit: Fitness,
    start: Solution,
    budget: int,
    rng: np.random.Generator,
    max_literals: int,
    colony: int = 16,
    limit: int = 8,
    start_mode: str = "anchored",
) -> Solution:
    """Discrete artificial bee colony (Karaboga, 2005) over formulas.

    Employed bees each improve one food source (formula) by a neighbour move; onlookers pick
    sources in proportion to their quality; a source not improved for ``limit`` tries is
    abandoned and a scout starts a new one (near the start formula, or at random)."""
    n = max(2, colony // 2)
    sources = [start] + [
        neighbour(fit.space, start, rng, max_literals)
        if start_mode == "anchored"
        else random_solution(fit.space, rng, max_literals)
        for _ in range(n - 1)
    ]
    value = [fit(s) for s in sources]
    trials = [0] * n
    best_i = int(np.argmin(value))
    best, bf = sources[best_i], value[best_i]
    stall = 0
    while fit.n_evals < budget and stall < 200:
        before = fit.n_evals

        def try_improve(i):
            nonlocal best, bf
            cand = neighbour(fit.space, sources[i], rng, max_literals)
            f = fit(cand)
            if f < value[i]:
                sources[i], value[i], trials[i] = cand, f, 0
                if f < bf:
                    best, bf = cand, f
            else:
                trials[i] += 1

        for i in range(n):  # employed bees
            try_improve(i)
        q = 1.0 / (1.0 + np.asarray(value) - min(value))
        q = q / q.sum()
        for _ in range(n):  # onlookers
            try_improve(int(rng.choice(n, p=q)))
        for i in range(n):  # scouts
            if trials[i] > limit:
                s = start
                for _ in range(1 + int(rng.integers(3))):
                    s = neighbour(fit.space, s, rng, max_literals)
                sources[i] = s if start_mode == "anchored" else random_solution(fit.space, rng, max_literals)
                value[i], trials[i] = fit(sources[i]), 0
                if value[i] < bf:
                    best, bf = sources[i], value[i]
        stall = stall + 1 if fit.n_evals == before else 0
    return best


THRESHOLD = 0.5  # a predicate enters its group's conjunction when its code is at least this large


def decode(space: PredicateSpace, x: np.ndarray, max_literals) -> Solution:
    """Formula of a continuous code ``x`` (one number per predicate, in the order of ``space.members``)."""
    out, start = [], 0
    for g, m in enumerate(space.members):
        v = x[start : start + len(m)]
        start += len(m)
        on = [j for j in np.argsort(-np.abs(v), kind="stable") if abs(v[j]) >= THRESHOLD]
        on = on[: limit(max_literals, g)]
        out.append(frozenset((int(j), bool(v[j] > 0)) for j in on) if on else None)
    return tuple(out)


def encode(space: PredicateSpace, sol: Solution, rng: np.random.Generator) -> np.ndarray:
    """A continuous code that decodes to ``sol``: literals at +-[0.6, 1], every other predicate below 0.5."""
    parts = []
    for g, m in enumerate(space.members):
        v = rng.uniform(-0.3, 0.3, len(m))
        for j, pos in sol[g] or ():
            v[j] = (1 if pos else -1) * rng.uniform(0.6, 1.0)
        parts.append(v)
    return np.concatenate(parts) if parts else np.zeros(0)


def _initial_codes(fit: Fitness, start: Solution, n: int, rng, start_mode: str, max_literals) -> list[np.ndarray]:
    """``n`` codes: the start formula and noisy copies of it (anchored), or uniform codes (spread)."""
    x0 = encode(fit.space, start, rng)
    if start_mode != "anchored":
        return [x0] + [rng.uniform(-1, 1, len(x0)) for _ in range(n - 1)]
    return [x0] + [np.clip(x0 + rng.normal(0, 0.35, len(x0)), -1, 1) for _ in range(n - 1)]


def pso(
    fit: Fitness,
    start: Solution,
    budget: int,
    rng: np.random.Generator,
    max_literals,
    swarm: int = 16,
    start_mode: str = "anchored",
    inertia: float = 0.729,
    pull: float = 1.494,
) -> Solution:
    """Particle swarm optimisation (Kennedy and Eberhart, 1995; constriction values of Clerc and Kennedy, 2002)
    on formula codes. Each particle is pulled towards its own best code and the swarm's best code."""
    X = np.array(_initial_codes(fit, start, max(2, swarm), rng, start_mode, max_literals))
    if X.shape[1] == 0:
        return start
    V = rng.uniform(-0.2, 0.2, X.shape)
    f = np.array([fit(decode(fit.space, x, max_literals)) for x in X])
    P, pf = X.copy(), f.copy()
    gi = int(np.argmin(pf))
    stall, rounds = 0, 0
    while fit.n_evals < budget and stall < 50 and rounds < 20 * budget:
        before, rounds = fit.n_evals, rounds + 1
        r1, r2 = rng.random(X.shape), rng.random(X.shape)
        V = inertia * V + pull * r1 * (P - X) + pull * r2 * (P[gi] - X)
        V = np.clip(V, -0.5, 0.5)
        X = np.clip(X + V, -1, 1)
        for i, x in enumerate(X):
            fi = fit(decode(fit.space, x, max_literals))
            if fi < pf[i]:
                P[i], pf[i] = x, fi
        gi = int(np.argmin(pf))
        stall = stall + 1 if fit.n_evals == before else 0
    return decode(fit.space, P[gi], max_literals) if pf[gi] <= fit(start) else start


def differential_evolution(
    fit: Fitness,
    start: Solution,
    budget: int,
    rng: np.random.Generator,
    max_literals,
    population: int = 16,
    start_mode: str = "anchored",
    scale: float = 0.6,
    crossover: float = 0.9,
) -> Solution:
    """Differential evolution, DE/rand/1/bin (Storn and Price, 1997), on formula codes: a trial code mixes a
    member with the scaled difference of two others, and replaces the member if its formula is no worse."""
    X = np.array(_initial_codes(fit, start, max(4, population), rng, start_mode, max_literals))
    if X.shape[1] == 0:
        return start
    n, d = X.shape
    f = np.array([fit(decode(fit.space, x, max_literals)) for x in X])
    stall, rounds = 0, 0
    while fit.n_evals < budget and stall < 50 and rounds < 20 * budget:
        before, rounds = fit.n_evals, rounds + 1
        for i in range(n):
            a, b, c = rng.choice([k for k in range(n) if k != i], size=3, replace=False)
            mutant = X[a] + scale * (X[b] - X[c])
            cross = rng.random(d) < crossover
            cross[int(rng.integers(d))] = True
            trial = np.clip(np.where(cross, mutant, X[i]), -1, 1)
            ft = fit(decode(fit.space, trial, max_literals))
            if ft <= f[i]:
                X[i], f[i] = trial, ft
        stall = stall + 1 if fit.n_evals == before else 0
    i = int(np.argmin(f))
    return decode(fit.space, X[i], max_literals) if f[i] <= fit(start) else start
