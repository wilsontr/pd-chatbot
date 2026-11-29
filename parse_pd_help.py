"""Add Pd's own help and example patches on arrays to the corpus (TASK-5.44).

The manual and object reference in the corpus name the ``sinesum`` and
``cosinesum`` array methods but never show their messages, the size they give a
table, or how to send a message to an array from a box with ``;``. Those are
documented in the help and example patches shipped with Pd. Their comments and
message boxes are stored, with the BSD licence, in
``sources/pd_help_patches.json`` (one section per patch, each with its own URL
pinned to a pure-data commit).

Like ``parse_file_format.py``, this merges straight into the committed chunk
files, idempotently:

    python parse_pd_help.py            # rewrites parent_chunks.json / child_chunks.json
    python embed_and_index.py          # then re-index as usual
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from chunk import replace_source, split_text

SOURCE = "pd_help"
SOURCE_FILE = Path(__file__).parent / "sources" / "pd_help_patches.json"
LABEL = "Pd help patches"


def load_source(path: Path = SOURCE_FILE) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def help_chunks(doc: dict[str, Any]) -> tuple[list[dict], list[dict]]:
    """Parent and child chunks, one parent per patch."""
    parents: list[dict] = []
    children: list[dict] = []
    for section in doc["sections"]:
        heading = f"{LABEL} > {section['title']}"
        full_text = f"{heading}\n\n{section['text']}\n\n({doc['applies_to']})"
        parent_id = f"pdhelp_parent_{len(parents)}"
        base = {
            "source": SOURCE,
            "content_type": "conceptual",
            "object_name": None,
            "heading_path": heading,
            "url": section["url"],
        }
        parents.append({"id": parent_id, "text": full_text, **base})
        for child_text in split_text(full_text):
            children.append({"id": f"pdhelp_child_{len(children)}", "parent_id": parent_id,
                             "text": child_text, **base})
    return parents, children


def merge(parents_path: Path, children_path: Path, doc: dict[str, Any]) -> tuple[int, int]:
    new_parents, new_children = help_chunks(doc)
    for path, new in ((parents_path, new_parents), (children_path, new_children)):
        chunks = replace_source(json.loads(path.read_text()), SOURCE, new)
        path.write_text(json.dumps(chunks, indent=2))
    return len(new_parents), len(new_children)


if __name__ == "__main__":
    root = Path(__file__).parent
    added = merge(root / "parent_chunks.json", root / "child_chunks.json", load_source())
    print(f"pd_help: {added[0]} parent and {added[1]} child chunks")
