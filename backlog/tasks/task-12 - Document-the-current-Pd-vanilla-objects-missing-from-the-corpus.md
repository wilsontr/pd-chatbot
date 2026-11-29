---
id: TASK-12
title: Document the current Pd vanilla objects missing from the corpus
status: Done
assignee:
  - '@claude'
created_date: '2026-11-29 18:59'
updated_date: '2026-11-29 19:23'
labels:
  - bug
dependencies: []
references:
  - 'https://github.com/pure-data/pure-data/tree/0.57-0/doc/5.reference'
priority: high
ordinal: 60000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The assistant has no reference entry for [snake~], a current vanilla object (Pd 0.54+). Its only trace in the corpus is one sentence of the Pd manual (msp_parent_40), so the exact-object lookup in agent/retrieval.py (object_name == name) matches nothing and the answer falls back on loosely related chunks.

Root cause: every object entry comes from the pd.iem.sh object reference, whose index lists the same 272 objects we index and has no page for multichannel objects (its snake~ URL redirects to a login). Comparing against the classes registered in the Pd 0.57-0 source (tag commit f3497d41dd28d4ec1906a0601ff4c0a661c3e5d9) shows these current objects with no entry under any name:

- Multichannel: snake~ (in, out, sum, pick, split), siginfo~
- Signal comparison and logic: ==~ !=~ <~ <=~ >~ >=~ &&~ ||~
- Lists: list foreach, list join, list unjoin
- Data structures and arrays: pointer, setsize, tabread4
- GUI objects: bng, tgl, nbx, hsl, vsl, hradio, vradio, vu, cnv
- Box types users ask about: message boxes and atom boxes (floatatom, symbolatom, listbox)

Separately, creation aliases are not mapped to their objects, so an exact lookup for [t b b], [f], [sel], [r~] or [del] also finds nothing even though trigger, float, select, receive~ and delay are indexed. Aliases in the 0.57 source include b, f, i, t, v, s, r, sel, del, s~, r~, vd~, vpointer, fswap, toggle, hslider, vslider, hdl, vdl, rdb, radiobut, radiobutton, my_numbox, my_canvas.

Internal classes (canvasmaker, gfxstub, clone-inlet, receive proxy, snake_*~ helpers and similar) are not user-facing and are out of scope.

The Pd distribution help patches (doc/5.reference, BSD licence) document all of these, and sources/pd_help_patches.json with parse_pd_help.py (TASK-5.44) is the existing route for adding help-patch text.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each object listed in the description has a corpus entry with object_name set to its canonical name, retrievable by the exact-object lookup
- [x] #2 Each new entry is taken from the Pd distribution help patch at a pinned pure-data commit, links to that patch, and keeps the BSD licence and modification notes
- [x] #3 Exact-object lookup resolves the listed creation aliases (for example [t b b], [f], [sel], [r~]) to the canonical object entry
- [x] #4 A question naming [snake~] retrieves the snake~ entry first, and its answer states the in, out, sum, pick and split functions from that entry
- [x] #5 Rebuilding the corpus from chunk.py keeps the new entries, and the ChromaDB index is rebuilt with them
- [x] #6 Tests cover the new source entries and alias resolution, and the existing test suite passes
- [x] #7 sources/README.md documents the added help patches and their pinned commit
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. build_pd_reference_help.py extracts comments, messages, cnv labels and described object boxes from the Pd 0.57-0 help patches (pinned commit f3497d41) into sources/pd_reference_help.json, one section per help patch section.
2. Help patches shared by several objects (8 signal comparisons, hsl/vsl, hradio/vradio, the 3 atom boxes) become one entry filed under the first name, not duplicated copies that would crowd search results.
3. parse_pd_reference_help.py turns sections into object_reference chunks (source pd_reference_help, object_name set), merged idempotently; chunk.py includes it in full rebuilds.
4. agent/retrieval.py gains OBJECT_ALIASES (creation aliases from the Pd 0.57 source plus shared-entry names) and the exact-object lookup resolves names through it.
5. Add SOURCE_LABELS and frontend Source type entries; document the source and licence in sources/README.md.
6. Re-merge chunks, rebuild ChromaDB, add tests, verify [snake~] and alias retrieval, run the suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Decision: help patches shared by several objects (8 signal comparisons, hsl/vsl, hradio/vradio, floatatom/symbolatom/listbox) are one entry filed under the first name, not copies per object, which would fill top-k results with duplicates. OBJECT_ALIASES maps the other names to it, so every listed object still resolves through the exact-object lookup.
Also fixed in object_names_from_question: bracketed operator names ([==~], [&&]) were not extracted, and two-word entries ([list foreach], [text get]) were read as their first word.
Validation: tests/test_pd_reference_help_source.py (11 tests); full suite 909 passed, 89 skipped, with one failure in test_file_format_source.py, which hard-coded the set of source labels. That test now checks every corpus source is labelled, and the three source test files pass. embed_and_index.py rebuilt ChromaDB (2844 chunks). Live hybrid_retrieve puts the new entry first for [snake~], [siginfo~], [list foreach], [==~], [vsl], and resolves [t b b] to trigger and [r~ foo] to receive~. A chunk.py full rebuild (empty parsed inputs) keeps all 18 entries. pdbot ask about [snake~] retrieved snake~-help.pd and listed in/out/sum/pick/split from it.
Frontend tsc reports 7 errors that predate this change (node types in *.test.ts, unused React import). The new pd_reference_help Source type adds none.

PR #1 CI follow-up. Generation gate failed on q_004 (line-list-order claim check). Cause: the new help-patch prose is conversational, and BM25 ranked it on question words (how, its, right) while never matching a bracketed name like [line~], so the [pointer] and [hradio] help entered q_004's top 5. bm25_tokens() now trims brackets and sentence punctuation (keeping operator characters) and drops common stopwords. Golden set: BM25-only recall@5 36.7% -> 66.1%, hybrid 75.0% unchanged, MRR 0.696 -> 0.698. Trimming punctuation alone dropped hybrid to 71.7% (q_029 lost vcf~); adding stopwords restored it.
The Evaluation workflow failed on test_the_routine_report_states_its_sample. On a pull request the workflow rewrites docs/EVAL.md as a retrieval-only report and the test required the generation form. This is the repo's first PR, so that path had never run. The test now accepts both forms that evaluate.py writes.
README and docs/EVAL_BASELINE.md still quote BM25-only at 37%. They change only with the next 3-trial baseline dispatch.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added reference entries for the 29 current vanilla objects pd.iem.sh has no page for (snake~, siginfo~, signal comparisons, list foreach/join/unjoin, pointer, setsize, tabread4, the GUI objects, message and atom boxes). They are extracted from the Pd 0.57-0 help patches by build_pd_reference_help.py into sources/pd_reference_help.json and merged as object_reference chunks by parse_pd_reference_help.py. The exact-object lookup now resolves creation aliases and shared-entry names through OBJECT_ALIASES and reads operator and two-word names from brackets. Verified with the new tests, the source test files, the full suite, live retrieval checks, a rebuilt index, and an end-to-end pdbot answer about [snake~].
<!-- SECTION:FINAL_SUMMARY:END -->
