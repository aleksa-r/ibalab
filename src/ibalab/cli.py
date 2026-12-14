"""Command line: ``ibalab run|exp|elicit|sources``."""

from __future__ import annotations

import argparse
import json
import sys


def main(argv: list[str] | None = None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "exp":
        from .experiments import main as exp_main

        return exp_main(argv[1:])
    if argv and argv[0] == "elicit":
        from .llm import main as llm_main

        return llm_main(argv[1:])
    ap = argparse.ArgumentParser(prog="ibalab", description="Interpretable models from IBA formulas.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run one study from a YAML config and print metrics and formulas")
    r.add_argument("config")
    r.add_argument("--stage", choices=["development", "confirmation", "rolling"])
    sub.add_parser("sources", help="list the built-in datasets")
    sub.add_parser("exp", help="experiments: ibalab exp run|report SPEC.yaml")
    sub.add_parser("elicit", help="prior formulas from a language model (needs ibalab[llm])")
    a = ap.parse_args(argv)
    if a.cmd == "sources":
        from .data.sources import SOURCES

        for name, fn in SOURCES.items():
            print(f"{name:12s} {(fn.__doc__ or '').strip().splitlines()[0]}")
        return
    from .config import StudyConfig, override
    from .pipeline import run_study

    cfg = StudyConfig.from_yaml(a.config)
    if a.stage:
        cfg = override(cfg, **{"evaluation.stage": a.stage})
    res = run_study(cfg, progress=lambda i, n, s: print(f"  split {i + 1}/{n}: {s}", file=sys.stderr))
    print(json.dumps({"metrics": res.metrics, "seconds": res.seconds}, indent=1))
    for r_ in res.splits:
        print(f"\n[{r_.info['split']}]")
        for g, f in (r_.info.get("formula") or {}).items():
            print(f"  {g:24s} {f}")


if __name__ == "__main__":
    main()
