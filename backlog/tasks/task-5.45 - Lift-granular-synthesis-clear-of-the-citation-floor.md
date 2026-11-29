---
id: TASK-5.45
title: Lift granular-synthesis clear of the citation floor
status: In Progress
assignee:
  - '@claude'
created_date: '2026-11-28 02:48'
updated_date: '2026-11-29 03:07'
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
- [ ] #1 Two consecutive 3-trial CI runs both pass the gate
- [ ] #2 gs-007 and gs-011 answers cite excerpts that support their claims
- [ ] #3 The activation carries CI evidence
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
<!-- SECTION:NOTES:END -->
