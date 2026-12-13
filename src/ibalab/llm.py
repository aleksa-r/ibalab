"""Prior formulas from a language model (optional; needs ``pip install ibalab[llm]`` and ANTHROPIC_API_KEY).

The model sees only what a domain expert would see before looking at the data: the dataset title, the
target, the groups and each column's plain-language description. No values, statistics or results are
sent, so a prior elicited this way can be used as an initial state without leaking the test period.

    python -m ibalab.llm --source occupancy --kind binary --out priors/occupancy_binary.yaml

The stored file holds the answer, the rationale per group, the model, the prompt hash and token usage, and
is read by ``iba.init: llm`` with ``iba.llm_formula_file``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

import yaml

from .data.frame import Frame
from .data.sources import load

MODEL = "claude-opus-5-5"

MANUAL = """\
# IBA formula manual

You propose ONE logical statement per group of input variables, used as the input of a small model.

- A predicate is "variable V is high". It is graded: V is mapped to [0, 1] by its rank in the training
  sample (1 = as high as it gets, 0 = as low as it gets).
- A literal is a predicate or its negation ("V is NOT high", value 1 - x).
- A group's formula is a conjunction of at most {max_literals} literals on different variables of that group.
  Its value is the product of the literal values (Interpolative Boolean Algebra), so it is close to 1 only
  when every literal holds strongly.
- A group may be left EMPTY when none of its variables should carry information about the target.

The model learns the sign and size of each group's effect from data. A formula therefore does not have to
say whether its state raises or lowers the target: it should describe the STATE OF THE GROUP that says most
about the target, with the polarity that makes the conjunction a recognisable physical, biological or
operational state. Two literals are worth it only when their combination says more than either alone.

Base every choice on a mechanism or a well-documented regularity of the domain, stated in one or two
sentences. Use only the variable names listed for each group. You are not shown any data.
"""


def _schema(groups: dict[str, list[str]], max_literals: int) -> dict[str, Any]:
    """JSON schema of the answer. Variable names are constrained to each group's list when the lists are
    short; with many variables the constraint grammar becomes too large and ``validate`` checks names instead."""
    strict = sum(len(c) for c in groups.values()) <= 60
    literal = {
        "type": "object",
        "properties": {"variable": {"type": "string"}, "state": {"type": "string", "enum": ["high", "not_high"]}},
        "required": ["variable", "state"],
        "additionalProperties": False,
    }
    if not strict:  # compact form: a list of {group, literals, rationale}, turned into the dict form by _unflatten
        item = {
            "type": "object",
            "properties": {
                "group": {"type": "string", "enum": list(groups)},
                "literals": {"type": "array", "items": literal},
                "rationale": {"type": "string"},
            },
            "required": ["group", "literals", "rationale"],
            "additionalProperties": False,
        }
        return {
            "type": "object",
            "properties": {"formulas": {"type": "array", "items": item}},
            "required": ["formulas"],
            "additionalProperties": False,
        }
    group_props = {}
    for g, cols in groups.items():
        group_props[g] = {
            "type": "object",
            "properties": {
                "literals": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "variable": {"type": "string", "enum": cols},
                            "state": {"type": "string", "enum": ["high", "not_high"]},
                        },
                        "required": ["variable", "state"],
                        "additionalProperties": False,
                    },
                },
                "rationale": {"type": "string"},
            },
            "required": ["literals", "rationale"],
            "additionalProperties": False,
        }
    return {"type": "object", "properties": group_props, "required": list(groups), "additionalProperties": False}


def build_prompt(
    frame: Frame,
    kind: str,
    target: str,
    groups: dict[str, list[str]],
    max_literals: int = 2,
    target_text: str | None = None,
) -> tuple[str, str]:
    system = MANUAL.format(max_literals=max_literals)
    lines = [
        f"Dataset: {frame.meta.get('title', 'unnamed')}",
        f"Task: {kind}. Target: {target_text or frame.descriptions.get(target, target)}",
        "",
        "Groups:",
    ]
    for g, cols in groups.items():
        lines.append(f"- {g}:")
        lines += [f"    {c}: {frame.descriptions.get(c, c)}" for c in cols]
    lines.append("\nAnswer with one formula per group, following the manual.")
    return system, "\n".join(lines)


def _unflatten(answer: dict[str, Any], groups: dict[str, list[str]]) -> dict[str, Any]:
    if "formulas" not in answer:
        return answer
    out = {g: {"literals": [], "rationale": ""} for g in groups}
    for f in answer["formulas"]:
        out[f["group"]] = {"literals": f["literals"], "rationale": f["rationale"]}
    return out


def validate(answer: dict[str, Any], groups: dict[str, list[str]], max_literals: int) -> list[str]:
    bad = []
    for g, cols in groups.items():
        lits = answer.get(g, {}).get("literals", [])
        names = [x["variable"] for x in lits]
        if len(lits) > max_literals or len(set(names)) != len(names) or any(n not in cols for n in names):
            bad.append(f"{g}: {lits}")
    if not any(answer.get(g, {}).get("literals") for g in groups):
        bad.append("every group empty")
    return bad


def to_formula(answer: dict[str, Any]) -> dict[str, dict[str, list[str]]]:
    """Answer -> the ``{group: {asserted, negated}}`` dictionary used by ``iba.manual_formula``."""
    out = {}
    for g, v in answer.items():
        if v["literals"]:
            out[g] = {
                "asserted": [x["variable"] for x in v["literals"] if x["state"] == "high"],
                "negated": [x["variable"] for x in v["literals"] if x["state"] == "not_high"],
            }
    return out


def api_key(env_file: str | os.PathLike | None = None) -> str | None:
    """ANTHROPIC_API_KEY from the environment, else from a ``.env`` file (current folder by default)."""
    if os.environ.get("ANTHROPIC_API_KEY"):
        return os.environ["ANTHROPIC_API_KEY"]
    path = Path(env_file or ".env")
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip().startswith("ANTHROPIC_API_KEY"):
                return line.split("=", 1)[1].strip().strip("'\"")
    return None


def elicit(
    frame: Frame,
    kind: str,
    target: str,
    groups: dict[str, list[str]] | None = None,
    max_literals: int = 2,
    model: str = MODEL,
    retries: int = 2,
    client=None,
    target_text: str | None = None,
) -> dict[str, Any]:
    """One elicitation (re-asked at most ``retries`` times when the answer breaks the manual)."""
    groups = groups or {g: [c for c in cols if c in frame.features] for g, cols in frame.groups.items()}
    if client is None:
        import anthropic

        client = anthropic.Anthropic(api_key=api_key())
    system, user = build_prompt(frame, kind, target, groups, max_literals, target_text)
    record: dict[str, Any] = {
        "source": frame.meta.get("title"),
        "kind": kind,
        "target": target,
        "model": model,
        "target_text": target_text,
        "prompt_sha256": hashlib.sha256((system + user).encode()).hexdigest(),
        "groups": groups,
        "attempts": [],
    }
    for _ in range(retries + 1):
        with client.messages.stream(
            model=model,
            max_tokens=16000,
            system=system,
            messages=[{"role": "user", "content": user}],
            thinking={"type": "adaptive"},
            output_config={"format": {"type": "json_schema", "schema": _schema(groups, max_literals)}},
        ) as stream:
            resp = stream.get_final_message()
        att = {
            "id": resp.id,
            "stop_reason": resp.stop_reason,
            "usage": {"input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens},
        }
        if resp.stop_reason == "end_turn":
            answer = _unflatten(json.loads(next(b.text for b in resp.content if b.type == "text")), groups)
            att["problems"] = validate(answer, groups, max_literals)
            record["attempts"].append(att)
            if not att["problems"]:
                record["answer"] = answer
                record["formula"] = to_formula(answer)
                return record
        else:
            att["problems"] = [f"stop_reason {resp.stop_reason}"]
            record["attempts"].append(att)
    record["answer"] = None
    record["formula"] = {}
    return record


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--source", required=True)
    ap.add_argument("--kind", required=True)
    ap.add_argument("--target")
    ap.add_argument("--target-text", help="plain-language target, e.g. for a binary target made from a threshold")
    ap.add_argument("--max-literals", type=int, default=2)
    ap.add_argument("--draws", type=int, default=1)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    frame = load(a.source)
    target = a.target or frame.targets[a.kind]
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    for d in range(a.draws):
        rec = elicit(frame, a.kind, target, max_literals=a.max_literals, target_text=a.target_text)
        path = out if a.draws == 1 else out.with_name(f"{out.stem}_draw{d}{out.suffix}")
        path.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True))
        print(path, json.dumps(rec["formula"]))


if __name__ == "__main__":
    main()
