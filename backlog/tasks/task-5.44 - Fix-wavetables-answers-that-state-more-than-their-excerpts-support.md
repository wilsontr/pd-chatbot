---
id: TASK-5.44
title: Fix wavetables answers that state more than their excerpts support
status: Done
assignee:
  - '@claude'
created_date: '2026-11-28 02:48'
updated_date: '2026-11-29 02:44'
labels:
  - agent
  - skills
  - wavetables
dependencies: []
parent_task_id: TASK-5
priority: medium
ordinal: 55000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Fails faithfulness (3.82, floor 4) in CI run 46095333752. The low scores come from the routes the skill prescribes: wt-003 (sinesum partials) 3/3/3, wt-005 (computed shape via the until loop) 3/3/3, wt-013 (sine without sinesum) 3/2/3, wt-015 (reading the table back) 2/3/2 - the skill's own constructions (the fill loop, the read-back check, the message syntax) are presented as documented. wt-007/008/009/010/014 never loaded the skill. Deactivating it is not an option to reach for: it is what took the p_14 patch task from 1/6 to 6/6 (TASK-5.28, docs/PATCH_EVAL.md). Evidence: skill-eval artifact of CI run 46095333752 (15+ questions x 3 trials, per-question scores and loaded_skill). Found in TASK-5.37.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Answers that use the fill loop, the read-back check or message syntax not shown in an excerpt flag them as the assistant's construction
- [x] #2 p_14 in the with-execution patch eval still passes (3 trials)
- [x] #3 The skill passes the CI gate (faithfulness >= 4) and its activation carries CI evidence
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Trigger-style description covering sinesum/cosinesum, MIDI pitch, disconnected message box, octave errors (load).
2. Grounding rule: documented vs 'my construction', flagged inline, uncited.
3. Point the ; message at manual 2.4.5 (Message boxes), which documents semicolon redirection to arrays.
4. Measure locally 15 x 2; then p_14 with-execution x3; then CI gate.

5. Index Pd's help/example patches on arrays (sinesum/cosinesum messages, table size, ; message to an array, tabread4~ index range) as source pd_help; point the skill at them.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Local 15 x 2, revision 1 (grounding rule + trigger description): faithfulness 3.80, relevance 4.77, citation 4.17, load 97% (CI baseline load ~67%, faithfulness 3.82 under the old judge).
Revision 2 (inline flags, 2.4.5 search for the ; message, guard-point offset and 515 size flagged as inference): faithfulness 3.67, relevance 4.80, citation 3.97, load 100%. No faithfulness gain beyond noise.
Diagnosis (inspected wt-005/wt-010 answers with their retrieved chunks): (a) the corpus has no description of the sinesum/cosinesum array messages - only the tabosc4~ page names them (iem_child_1278/1279) - so the argument form 'sinesum 512 1 0.5 0.33', the resulting size, and the guard-point index offset have no excerpt; these appear in most low scores (wt-003, 004, 010, 014, 015). (b) The judge (haiku-4-5) also penalises constructions the answer explicitly labels as its own (wt-005: loop under 'My own construction (not shown in the docs)' scored as 'unflagged'), despite the rubric excusing flagged claims. (c) The semicolon redirect IS documented (manual 2.4.5, msp_child_175-177) but wt-010 did not retrieve it until told to search for it. Options for the user: index the Pd array-method reference (like TASK-5.41 did for the file format), and/or make the judge honour inline flags (a measurement change that needs a re-baseline). Skill changes are uncommitted pending that decision.

User chose to index the array methods. Added sources/pd_help_patches.json (comments and message boxes of 15.array.pd, 16.more.arrays.pd, B01.wavetables.pd, tabosc4~-help.pd, tabread4~-help.pd at pure-data bfa6db0; BSD, licence text stored beside it), parse_pd_help.py (5 parents, 25 children), wired into chunk.py, SOURCE_LABELS and the frontend type. Both stored-source merges now replace a source's chunks in place (chunk.replace_source), so re-merging one no longer reorders the other. Retrieval check: sinesum/semicolon/guard-point/tabread4~ queries all return pd_help chunks in the top 5.
Local 15 x 2 with the new corpus and skill: faithfulness 4.40, relevance 4.83, citation 4.20, load 93% (from 3.67-3.80). Remaining low: wt-005/015 (the fill loop and read-back check, flagged but still docked) and wt-001 t1, where the judge wrongly says tabosc4~'s argument is a frequency.
p_14 with execution, 3 trials, SKILLS_ACTIVATION=off (working-folder skill): 3/3.

CI gate 46216402813 (15 x 3): faithfulness 4.04, relevance 4.89, citation 4.51, load 98% -> pass; activated vfa9eefae5918 with metrics.ci evidence (ba73d65). AC1 checked on the gate artifact: every answer that uses the fill loop or the read-back check (wt-005, 013, 015, all trials) labels it as the assistant's construction. Faithfulness clears the floor by 0.04: wt-015 (read-back check, 3/4/2) and wt-005/013 (fill loop) are still docked although flagged, the judge behaviour noted earlier.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Wavetables answers had nothing to cite for the sinesum message form, the resulting table size or the ; message to an array, because the corpus only named those methods. Indexed the comments and message boxes of five Pd help/example patches (BSD, pinned to pure-data bfa6db0) as the pd_help source, and rewrote the skill to cite them, flag its own constructions (fill loop, read-back check) inline without citations, and load on more wavetable questions. Stored-source merges now replace in place. Verified: CI skill gate 46216402813 faithfulness 4.04 / relevance 4.89 / citation 4.51 / load 98%, activation with CI evidence; p_14 with execution 3/3 using the working-folder skill; full test suite 959 passed.
<!-- SECTION:FINAL_SUMMARY:END -->
