"""Searching the space of formulas: artificial bee colony (ABC) and random search.

The fitness of a formula is its mean inner-validation loss with a linear model on the
training rows of the current split, times ``1 + penalty * number of literals`` (parsimony).
Evaluations are cached by formula, and the budget counts distinct formulas evaluated.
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

    def __call__(self, sol: Solution) -> float:
        k = key(sol)
        if k not in self.cache:
            Z = self.space.features(sol, self.tnorm)
            losses = [self.loss_fn(Z[tr], self.y[tr], Z[va], self.y[va]) for tr, va in self.folds]
            loss = float(np.mean(losses)) * (1 + self.penalty * n_literals(sol))
            # 9 significant digits: different CPUs and BLAS builds differ in the last bits of a sum, and without
            # rounding those bits decide comparisons in the search and send it down different paths
            self.cache[k] = float(f"{loss:.9g}")
            best = min(self.cache.values())
            self.history.append((len(self.cache), self.cache[k], best))
        return self.cache[k]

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
