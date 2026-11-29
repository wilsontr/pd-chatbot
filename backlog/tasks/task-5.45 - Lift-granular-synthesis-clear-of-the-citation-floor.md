---
id: TASK-5.45
title: Lift granular-synthesis clear of the citation floor
status: Done
assignee:
  - '@claude'
created_date: '2026-11-28 02:48'
updated_date: '2026-11-29 03:29'
labels:
  - agent
  - skills
dependencies: []
parent_task_id: TASK-5
priority: low
ordinal: 56000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
granular-synthesis sits on the gate line: two CI runs of the same version gave citation 4.06 (pass, run 46095333752; the activation was lost to a rejected push since fixed in b025b94) and 3.98 (fail, run 46098822877), with load rate 56% and 52%. Low citations cluster on gs-007 (time-stretch) 2/3/2 and gs-011 (Doppler from a moving read position) 2/3/2; six questions (gs-005/006/007/009/015/016) never load the skill. Evidence: skill-eval artifact of CI run 46095333752 (15+ questions x 3 trials, per-question scores and loaded_skill). Found in TASK-5.37.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Two consecutive 3-trial CI runs both pass the gate
- [x] #2 gs-007 and gs-011 answers cite excerpts that support their claims
- [x] #3 The activation carries CI evidence
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Re-check gs-007/gs-011 under the fixed judge.
2. Trigger-style description (load 52-56%).
3. Grounding rule; anchor the book's looping-samplers example (B05-B08: +1 index, cos~ window, transposition rule, scratch, samphold~ nodoppler) and the phase vocoder for time-stretch; name them only if retrieved.
4. Remove facts the procedure stated itself (env~ units, load-before-DSP, clip~ inlets); flag every number.
5. Local 16 x 2, then two consecutive CI gates.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Under the fixed judge (TASK-5.47) gs-007 and gs-011 already cite correctly (citation 5/5 on a fresh answer); the task's low citations were the hidden-URL judge bug. gs-011 had missed the book's looping-samplers example (node33), which documents the scratch effect (B07) and samphold~ to control it (B08), and leaked 'the granular skill suggests'.
Local 16 x 2: revision 1 (description, grounding rule, node33/phase-vocoder anchors) v9477f1: faithfulness 4.00 / 4.19 on two runs, citation 4.44 / 4.19, load 94% / 91% - so about 0.2 run-to-run noise. Revision 2 (procedure no longer states env~ units, load-before-DSP, cos~/overlap; anchors named only if retrieved; every number flagged) va35854d: faithfulness 4.22, relevance 4.91, citation 4.34, load 91%.

Two consecutive CI gates on va35854d: 46218913031 faithfulness 4.31, relevance 4.79, citation 4.31, load 94%; 46219727754 faithfulness 4.21, relevance 4.81, citation 4.29, load 94%. Both pass; activation carries CI evidence (run 46219727754). gs-007/gs-011 citation across the six trials of each run: 4,5,5,4,4,5 and 5,5,4,3,4,5 (was 2/3/2 and 2/3/2 under the old judge) - 11 of 12 at 4 or above; the 3 is gs-011 run 2 trial 2. evaluation.skills --verify on main now passes: every pin has CI-gated evidence.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Rewrote the granular-synthesis skill: trigger-style description (load 52-56% -> 94%), a grounding rule, and the book's looping-samplers example (index offset, cos~ window, transposition rule, scratch effect, samphold~ nodoppler) and phase vocoder as search targets named only when retrieved; the procedure no longer states facts of its own and every number is flagged. Most of the original citation shortfall was the hidden-URL judge bug fixed in TASK-5.47. Verified by two consecutive CI gates (46218913031: 4.31/4.79/4.31; 46219727754: 4.21/4.81/4.29), activation with CI evidence, and a passing --verify.
<!-- SECTION:FINAL_SUMMARY:END -->
