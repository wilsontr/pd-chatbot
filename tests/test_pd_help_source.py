"""Pd's help and example patches on arrays in the corpus (TASK-5.44)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from agent.retrieval import SOURCE_LABELS, format_excerpts
from parse_pd_help import SOURCE, help_chunks, load_source, merge

ROOT = Path(__file__).resolve().parent.parent


def test_the_source_carries_its_licence_and_pinned_urls():
    doc = load_source()
    assert "BSD" in doc["license"]
    assert (ROOT / "sources" / "pd_help_patches.LICENSE.txt").read_text().startswith(
        "This software is copyrighted by Miller Puckette and others.")
    for section in doc["sections"]:
        assert section["url"].startswith(
            f"https://github.com/pure-data/pure-data/blob/{doc['commit']}/doc/")


def test_it_documents_what_the_wavetable_answers_lacked():
    text = "\n".join(s["text"] for s in load_source()["sections"])
    assert "sinesum 4096 0.2 0.2 0.2 0.2" in text      # the message form
    assert "Fourier synthesis (resizes table)" in text
    assert "256+3=259" in text                           # the resulting size
    assert "from 1 to (size-2)" in text                  # tabread4~ index range
    assert "[; wave1 sinesum 512 1 1 1 1, normalize" in text
    assert "\;" not in text and "\\$" not in text        # unescaped


def test_every_chunk_names_the_source():
    parents, children = help_chunks(load_source())
    assert len(parents) == len(load_source()["sections"]) and children
    for chunk in parents + children:
        assert chunk["source"] == SOURCE
        assert chunk["heading_path"].startswith("Pd help patches > ")
    assert {c["parent_id"] for c in children} <= {p["id"] for p in parents}


def test_the_committed_corpus_holds_it_exactly_once():
    parents = json.loads((ROOT / "parent_chunks.json").read_text())
    expected, _ = help_chunks(load_source())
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
    assert SOURCE_LABELS[SOURCE] == "Pd help patches"
    text = format_excerpts([{"source": SOURCE, "heading_path": "h", "text": "t", "url": "u"}])
    assert "[Pd help patches: h]" in text
