"""Extract reference text for objects the IEM reference lacks (TASK-12).

The object reference in the corpus is scraped from pd.iem.sh, which has no page
for the multichannel objects ([snake~], [siginfo~]), the signal comparison
operators, the newer [list] functions, the GUI objects and a few others. The
help patches shipped with Pd document all of them. This script reads those
patches from a pure-data checkout and writes their text to
``sources/pd_reference_help.json``, one section per object:

    python build_pd_reference_help.py /path/to/pure-data   # checkout of COMMIT

Only what a reader of the help patch sees as text is kept: comments, message
boxes, the labels drawn on [cnv] boxes ("INLETS:", "1st:", ...), and an object
box when a comment beside it describes it ("[snake~ sum] - sum ..."). Items are
laid out row by row in reading order, and each subpatch follows under its own
heading. Wiring, layout and the example patches' other object boxes are left
out, as are navigation comments such as "<= click".

``parse_pd_reference_help.py`` turns the JSON into corpus chunks.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

#: pure-data tag 0.57-0.
COMMIT = "f3497d41dd28d4ec1906a0601ff4c0a661c3e5d9"
PD_VERSION = "0.57-0"
OUT = Path(__file__).parent / "sources" / "pd_reference_help.json"

#: (objects documented, help patch in doc/5.reference, subpatch or None). One
#: entry per help patch section: the binary signal comparisons, the two sliders,
#: the two radios and the three atom boxes each share one patch, so they share
#: one entry, filed under the first name; the retriever resolves the others to
#: it (agent/retrieval.py OBJECT_ALIASES). A subpatch is named when one patch
#: documents several objects in separate subpatches; None reads the whole patch.
OBJECTS: list[tuple[tuple[str, ...], str, str | None]] = [
    (("snake~",), "snake~-help.pd", None),
    (("siginfo~",), "siginfo~-help.pd", None),
    ((">~", ">=~", "<~", "<=~", "==~", "!=~", "&&~", "||~"), "binops-other-tilde-help.pd", None),
    (("list foreach",), "list-help.pd", "foreach"),
    (("list join",), "list-help.pd", "join"),
    (("list unjoin",), "list-help.pd", "unjoin"),
    (("pointer",), "pointer-help.pd", None),
    (("setsize",), "setsize-help.pd", None),
    (("tabread4",), "tabread4-help.pd", None),
    (("bng",), "bng-help.pd", None),
    (("tgl",), "toggle-help.pd", None),
    (("nbx",), "nbx-help.pd", None),
    (("hsl", "vsl"), "sliders-help.pd", None),
    (("hradio", "vradio"), "radio-help.pd", None),
    (("vu",), "vu-help.pd", None),
    (("cnv",), "cnv-help.pd", None),
    (("message",), "message-help.pd", None),
    (("floatatom", "symbolatom", "listbox"), "gui-boxes-help.pd", None),
]

#: Comments that only steer a reader around the patch.
_NOISE = re.compile(
    r"^(<= ?click.*|click (for details|to open).*|DSP on/off|"
    r"updated for Pd version .*|open:?|<= .*|.*=> ?)$",
    re.IGNORECASE,
)
_DSP_SWITCH = re.compile(r"^; ?pd dsp \$?\d$")
_WIDTH = re.compile(r", f \d+$")
_GUI_CLASSES = {"bng", "tgl", "nbx", "hsl", "vsl", "hradio", "vradio", "vu", "cnv"}
_ROW = 8  # items whose y differs by at most this many pixels share a line


@dataclass
class Item:
    x: int
    y: int
    kind: str  # "text", "msg", "label", "obj", "sub"
    text: str = ""
    sub: Canvas | None = None


@dataclass
class Canvas:
    name: str | None
    items: list[Item] = field(default_factory=list)


def unescape(body: str) -> str:
    body = _WIDTH.sub("", body.strip())
    body = body.replace("\\;", ";").replace("\\,", ",").replace("\\$", "$")
    body = re.sub(r" ([;,])", r"\1", body)
    return re.sub(r"\s+", " ", body).strip()


def _records(source: str) -> list[str]:
    """Pd records end at an unescaped semicolon and may span lines."""
    return [r.strip() for r in re.split(r"(?<!\\);\s*\n", source) if r.strip()]


def parse(source: str) -> Canvas:
    stack: list[Canvas] = []
    root: Canvas | None = None
    for rec in _records(source):
        if rec.startswith("#N canvas"):
            canvas = Canvas(None)
            if root is None:
                root = canvas
            stack.append(canvas)
            continue
        if not stack:
            continue
        here = stack[-1]
        if rec.startswith("#X restore"):
            done = stack.pop()
            m = re.match(r"#X restore (-?\d+) (-?\d+) pd (.*)", rec)
            if m and stack:
                done.name = unescape(m.group(3))
                stack[-1].items.append(Item(int(m.group(1)), int(m.group(2)), "sub", sub=done))
            continue
        m = re.match(r"#X (text|msg) (-?\d+) (-?\d+) ?(.*)", rec, re.DOTALL)
        if m:
            here.items.append(Item(int(m.group(2)), int(m.group(3)), m.group(1), unescape(m.group(4))))
            continue
        m = re.match(r"#X obj (-?\d+) (-?\d+) (.*)", rec, re.DOTALL)
        if m:
            x, y, body = int(m.group(1)), int(m.group(2)), unescape(m.group(3))
            fields = body.split(" ")
            if fields[0] == "cnv" and len(fields) > 6 and fields[6] != "empty":
                here.items.append(Item(x, y, "label", fields[6]))
            elif fields[0] == "cnv":
                pass  # an unlabelled [cnv] is decoration
            elif fields[0] in _GUI_CLASSES:
                # A GUI box's arguments are its saved properties, not text.
                here.items.append(Item(x, y, "obj", fields[0]))
            elif fields[0] not in ("cnv", "set-dsp-tgl"):
                here.items.append(Item(x, y, "obj", body))
    assert root is not None, "no canvas in patch"
    return root


def find(canvas: Canvas, name: str) -> Canvas:
    for item in canvas.items:
        if item.sub is not None:
            if item.sub.name == name:
                return item.sub
            try:
                return find(item.sub, name)
            except KeyError:
                pass
    raise KeyError(name)


def _described(obj: Item, items: list[Item]) -> bool:
    """An object box is kept when a comment on its row describes it ("- ...")
    or introduces it ("see also:")."""
    return any(i.kind == "text" and abs(i.y - obj.y) <= _ROW and (
        (i.x > obj.x and i.text.startswith("-")) or (i.x < obj.x and i.text.endswith(":")))
        for i in items)


def render(canvas: Canvas, depth: int = 0) -> list[str]:
    items = [i for i in canvas.items
             if i.kind in ("text", "msg", "label", "sub")
             or (i.kind == "obj" and _described(i, canvas.items))]
    items = [i for i in items if not (i.kind == "text" and _NOISE.match(i.text))
             and not (i.kind == "msg" and _DSP_SWITCH.match(i.text))]
    items.sort(key=lambda i: (i.y, i.x))
    # Subpatches follow the canvas body, so one never splits a row of it.
    subs = [i for i in items if i.kind == "sub"]
    items = [i for i in items if i.kind != "sub"] + subs
    lines: list[str] = []
    row: list[Item] = []

    def flush() -> None:
        if row:
            parts = []
            for i in sorted(row, key=lambda i: i.x):
                parts.append({"msg": f"[{i.text}(", "obj": f"[{i.text}]"}.get(i.kind, i.text))
            lines.append(" ".join(p for p in parts if p))
            row.clear()

    for item in items:
        if item.kind == "sub":
            flush()
            body = render(item.sub, depth + 1)
            if body:
                lines.append("")
                lines.append(f"[pd {item.sub.name}]")
                lines.extend(body)
                lines.append("")
            continue
        if row and abs(item.y - row[0].y) > _ROW:
            flush()
        row.append(item)
    flush()
    return lines


def extract(patch_text: str, subpatch: str | None) -> str:
    canvas = parse(patch_text)
    if subpatch:
        canvas = find(canvas, subpatch)
    text = "\n".join(render(canvas))
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def build(checkout: Path) -> dict:
    ref = checkout / "doc" / "5.reference"
    sections = []
    for names, patch, subpatch in OBJECTS:
        text = extract((ref / patch).read_text(encoding="utf-8"), subpatch)
        title = f"{patch}" + (f" > {subpatch}" if subpatch else "")
        sections.append({
            "object_name": names[0],
            "object_names": list(names),
            "title": title,
            "text": text,
            "url": f"https://github.com/pure-data/pure-data/blob/{COMMIT}/doc/5.reference/{patch}",
        })
    return {
        "title": "Pd reference help patches",
        "authors": "Miller Puckette and others (Pure Data distribution)",
        "url": f"https://github.com/pure-data/pure-data/tree/{COMMIT}/doc/5.reference",
        "commit": COMMIT,
        "pd_version": PD_VERSION,
        "license": "Standard Improved BSD License (pure-data LICENSE.txt), which applies to all "
                   "files associated with the software. "
                   "https://github.com/pure-data/pure-data/blob/master/LICENSE.txt",
        "copyright": "Copyright Miller Puckette and others.",
        "modifications": "Extracted for pd-chatbot (TASK-12) by build_pd_reference_help.py: only "
                         "comments, message boxes (shown as [text( ), [cnv] labels, and object "
                         "boxes that a comment on the same row describes (shown as [text]) are "
                         "kept, unescaped, row by row in reading order, with each subpatch under "
                         "a [pd name] heading. Navigation comments, wiring, layout and the other "
                         "object boxes are omitted.",
        "applies_to": f"Pd vanilla {PD_VERSION} help patches; help patch wording changes "
                      "between releases.",
        "sections": sections,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python build_pd_reference_help.py /path/to/pure-data-checkout")
    doc = build(Path(sys.argv[1]))
    OUT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(doc['sections'])} sections to {OUT}")
