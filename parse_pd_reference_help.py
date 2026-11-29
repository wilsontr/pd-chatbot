"""Add reference entries for objects the IEM reference lacks (TASK-12).

``sources/pd_reference_help.json`` holds the text of the Pd help patches for
current vanilla objects that pd.iem.sh has no page for ([snake~], [siginfo~],
the signal comparisons, [list foreach] and the GUI objects, among others). It
is written by ``build_pd_reference_help.py`` from a pinned pure-data commit.

Unlike ``pd_help`` (example patches, filed as conceptual), these are object
reference entries: each carries ``object_name`` so the retriever's exact-object
lookup finds it. A section that documents several objects (the eight signal
comparisons share one help patch) is one entry, filed under its first name; the
retriever resolves the other names to it through ``OBJECT_ALIASES``.

Like ``parse_pd_help.py``, this merges straight into the committed chunk files,
idempotently:

    python parse_pd_reference_help.py  # rewrites parent_chunks.json / child_chunks.json
    python embed_and_index.py          # then re-index as usual
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from chunk import replace_source, split_text

SOURCE = "pd_reference_help"
SOURCE_FILE = Path(__file__).parent / "sources" / "pd_reference_help.json"
LABEL = "Pd help patches"


def load_source(path: Path = SOURCE_FILE) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def entry_text(section: dict[str, Any], applies_to: str) -> str:
    names = section["object_names"]
    head = f"Object: {names[0]}"
    if len(names) > 1:
        head = "Objects: " + ", ".join(names)
    return f"{head}\n\n{section['text']}\n\n({applies_to})"


def reference_help_chunks(doc: dict[str, Any]) -> tuple[list[dict], list[dict]]:
    """Parent and child chunks, one parent per section, shaped like IEM entries."""
    parents: list[dict] = []
    children: list[dict] = []
    for section in doc["sections"]:
        parent_id = f"pdref_parent_{len(parents)}"
        full_text = entry_text(section, doc["applies_to"])
        base = {
            "source": SOURCE,
            "content_type": "object_reference",
            "object_name": section["object_name"],
            "heading_path": f"{LABEL} > {section['title']}",
            "url": section["url"],
        }
        parents.append({"id": parent_id, "parent_id": parent_id, "text": full_text, **base})
        pieces = split_text(full_text)
        # Every child but the first starts mid-text, so it is told which object
        # it belongs to, as long IEM entries are.
        prefix = full_text.split("\n\n", 1)[0] + "\n\n"
        for i, piece in enumerate(pieces):
            children.append({"id": f"pdref_child_{len(children)}", "parent_id": parent_id,
                             "text": piece if i == 0 else prefix + piece, **base})
    return parents, children


def merge(parents_path: Path, children_path: Path, doc: dict[str, Any]) -> tuple[int, int]:
    new_parents, new_children = reference_help_chunks(doc)
    for path, new in ((parents_path, new_parents), (children_path, new_children)):
        chunks = replace_source(json.loads(path.read_text()), SOURCE, new)
        path.write_text(json.dumps(chunks, indent=2))
    return len(new_parents), len(new_children)


if __name__ == "__main__":
    root = Path(__file__).parent
    added = merge(root / "parent_chunks.json", root / "child_chunks.json", load_source())
    print(f"{SOURCE}: {added[0]} parent and {added[1]} child chunks")
