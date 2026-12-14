"""Fill generated blocks of README.md (English) and README.sr.md (Serbian) between ``<!-- name:start -->`` and
``<!-- name:end -->``, so the documents cannot drift from the result files."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READMES = {"en": ROOT / "README.md", "sr": ROOT / "README.sr.md"}


def fill(name: str, texts: dict[str, str]) -> None:
    """Replace the block ``name`` in every README that has it with the text of that README's language."""
    a, b = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    for lang, path in READMES.items():
        if not path.exists() or lang not in texts:
            continue
        doc = path.read_text(encoding="utf-8")
        if a not in doc or b not in doc:
            print(f"warning: {path.name} has no block '{name}'", file=sys.stderr)
            continue
        i, j = doc.index(a) + len(a), doc.index(b)
        path.write_text(doc[:i] + "\n" + texts[lang].strip("\n") + "\n" + doc[j:], encoding="utf-8")
