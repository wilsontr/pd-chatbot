"""Reference entries for current objects the IEM reference lacks (TASK-12)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from agent.retrieval import (
    OBJECT_ALIASES,
    SOURCE_LABELS,
    canonical_object,
    format_excerpts,
    object_names_from_question,
)
from build_pd_reference_help import COMMIT, OBJECTS, extract
from parse_pd_reference_help import SOURCE, load_source, merge, reference_help_chunks

ROOT = Path(__file__).resolve().parent.parent

#: Current vanilla objects pd.iem.sh has no page for (the TASK-12 audit).
MISSING_FROM_IEM = [
    "snake~", "siginfo~", "==~", "!=~", "<~", "<=~", ">~", ">=~", "&&~", "||~",
    "list foreach", "list join", "list unjoin", "pointer", "setsize", "tabread4",
    "bng", "tgl", "nbx", "hsl", "vsl", "hradio", "vradio", "vu", "cnv",
    "message", "floatatom", "symbolatom", "listbox",
]


def _indexed_names() -> set[str]:
    lookup = json.loads((ROOT / "parent_lookup.json").read_text())
    return {c["object_name"] for c in lookup.values() if c.get("object_name")}


def test_the_source_is_pinned_and_licensed():
    doc = load_source()
    assert doc["commit"] == COMMIT
    assert "BSD" in doc["license"]
    for section in doc["sections"]:
        assert section["url"].startswith(
            f"https://github.com/pure-data/pure-data/blob/{COMMIT}/doc/5.reference/")
        assert section["object_name"] == section["object_names"][0]


def test_the_source_matches_the_builders_object_list():
    """The JSON was written from OBJECTS; a changed list means a rebuild."""
    assert [s["object_names"] for s in load_source()["sections"]] == [list(n) for n, _, _ in OBJECTS]


def test_every_missing_object_resolves_to_an_indexed_entry():
    indexed = _indexed_names()
    for name in MISSING_FROM_IEM:
        assert canonical_object(name) in indexed, name


def test_the_snake_entry_documents_each_function():
    text = next(s["text"] for s in load_source()["sections"] if s["object_name"] == "snake~")
    for function in ("in", "out", "sum", "pick", "split"):
        assert f"[snake~ {function}] - " in text
    assert "a numeric argument sets the number of channels (defaults to 2)" in text
    assert "\\;" not in text and "\\$" not in text and "pd dsp" not in text


def test_extract_keeps_text_and_drops_patch_machinery():
    patch = (
        "#N canvas 0 0 400 300 12;\n"
        "#X obj 20 10 foo~ 3;\n"
        "#X text 90 12 - does a thing \\, really, f 30;\n"
        "#X obj 20 60 metro 200;\n"
        "#X msg 20 90 set 1 \\, bang;\n"
        "#X msg 200 90 \\; pd dsp \\$1;\n"
        "#X text 300 90 <= click;\n"
        "#X obj 0 120 cnv 2 400 2 empty empty INLETS: 8 12 0 13 #202020 #000000 0;\n"
        "#X obj 0 140 cnv 1 400 1 empty empty empty 8 12 0 13 #202020 #000000 0;\n"
        "#N canvas 0 0 300 200 detail 0;\n"
        "#X text 10 10 inner words;\n"
        "#X restore 300 10 pd detail;\n"
        "#X connect 1 0 2 0;\n"
    )
    assert extract(patch, None) == (
        "[foo~ 3] - does a thing, really\n[set 1, bang(\nINLETS:\n\n[pd detail]\ninner words")
    assert extract(patch, "detail") == "inner words"


def test_every_chunk_is_an_object_reference_entry():
    parents, children = reference_help_chunks(load_source())
    assert len(parents) == len(load_source()["sections"]) and children
    for chunk in parents + children:
        assert chunk["source"] == SOURCE
        assert chunk["content_type"] == "object_reference"
        assert chunk["object_name"]
    by_parent = {p["id"]: p for p in parents}
    for child in children:
        head = by_parent[child["parent_id"]]["text"].split("\n\n", 1)[0]
        assert child["text"].startswith(head)  # each piece names its object


def test_the_committed_corpus_holds_it_exactly_once():
    parents = json.loads((ROOT / "parent_chunks.json").read_text())
    expected, _ = reference_help_chunks(load_source())
    assert [c for c in parents if c["source"] == SOURCE] == expected
    lookup = json.loads((ROOT / "parent_lookup.json").read_text())
    assert all(lookup[p["id"]] == p for p in expected)


def test_merge_is_idempotent(tmp_path):
    for name in ("parent_chunks.json", "child_chunks.json"):
        shutil.copy(ROOT / name, tmp_path / name)
    before = (tmp_path / "parent_chunks.json").read_text()
    merge(tmp_path / "parent_chunks.json", tmp_path / "child_chunks.json", load_source())
    assert (tmp_path / "parent_chunks.json").read_text() == before


def test_excerpts_are_labelled():
    label = SOURCE_LABELS[SOURCE]
    text = format_excerpts([{"source": SOURCE, "heading_path": "h", "text": "t", "url": "u"}])
    assert f"[{label}: h]" in text


def test_aliases_point_at_indexed_entries_and_shadow_none():
    indexed = _indexed_names()
    for alias, target in OBJECT_ALIASES.items():
        assert target in indexed, (alias, target)
        assert alias not in indexed, alias  # an entry of its own must not be redirected
    assert canonical_object("t") == "trigger"
    assert canonical_object("r~") == "receive~"
    assert canonical_object("osc~") == "osc~"


def test_bracketed_operator_and_two_word_names_are_read_whole():
    question = "Do [==~], [t b b], [list foreach 2], [list 1 2] and [snake~ in 3] differ?"
    assert object_names_from_question(question) == ["==~", "t", "list foreach", "list", "snake~"]


def test_bm25_tokens_match_bracketed_names_and_skip_question_words():
    from agent.retrieval import bm25_tokens
    assert bm25_tokens("How does [line~] work with its right inlet?") == [
        "line~", "work", "right", "inlet"]
    assert bm25_tokens("[<~] vs [==~] or [*~], and [snake~ in 3]") == [
        "<~", "vs", "==~", "*~", "snake~", "3"]


def test_help_prose_does_not_crowd_out_a_named_objects_neighbours():
    """The q_004 question drew [pointer] and [hradio] help prose into its top 5
    on question words alone before BM25 trimmed and dropped them (TASK-12)."""
    from agent.retrieval import hybrid_retrieve
    chunks = hybrid_retrieve(
        "How does [line~] work and what's the gotcha with its right inlet?",
        content_type="object_reference", object_names=["line~"])
    assert chunks[0]["object_name"] == "line~"
    assert not any(c["source"] == SOURCE for c in chunks)
