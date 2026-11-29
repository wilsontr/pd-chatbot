---
id: TASK-5.46
title: Fix pd-flavors relevance so its grown golden set can be activated
status: In Progress
assignee:
  - '@claude'
created_date: '2026-11-28 02:48'
updated_date: '2026-11-29 04:14'
labels:
  - agent
  - skills
dependencies: []
parent_task_id: TASK-5
priority: low
ordinal: 57000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The version with the 15-question golden set fails relevance (4.38, floor 4.5) in CI run 46095333752; the earlier CI-gated version keeps serving, so main's skills check passes for this skill. Relevance drops on questions about forks the docs do not cover: flavor-010 (Purr Data preferences) 2/3/2, flavor-009 (Pd-L2Ork vs Purr Data) 3/4/3, flavor-001 3/3/4 - the skill's hedging ('the docs cover Vanilla') crowds out a useful answer. flavor-011 ([mtof~]) never loads and cites 2/2/2. flavor-005 returns no context in 2 of 3 trials. Evidence: skill-eval artifact of CI run 46095333752 (15+ questions x 3 trials, per-question scores and loaded_skill). Found in TASK-5.37.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Answers about uncovered forks still give the user something actionable (where to look, what to check) alongside the caveat
- [ ] #2 No golden question returns no context in most trials
- [ ] #3 The new version passes the CI gate and its activation carries CI evidence
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Trigger-style description (mtof~, expr, cyclone, ELSE/zexy, DAW plugin, old Pd-extended patches).
2. Always search (1.4 Other flavors + the Vanilla topic); caveat is one sentence, followed by the mechanism that applies and concrete checks.
3. Direct test for 'does X work in fork Y' (create the box, read the console).
4. Flagged general-knowledge background on Pd-L2Ork/Purr Data and PlugData's bundled libraries, nothing further.
5. Local 15 x 2, then CI gate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Retrieval check: flavor-005-style and fork queries all return context (manual 1.4, Externals 4.1, 3.3 audio, the mtof~ page), so the earlier no-context trials were the agent not searching.
Local 15 x 2: revision 1 (description, always-search, actionable checks) vfd77c5: faithfulness 4.90, relevance 4.53, citation 4.70, load 100%; low relevance on flavor-009 (what Pd-L2Ork is), 001, 013. Revision 2 (+ create-the-box test, flagged fork background) vb7dca30: faithfulness 4.77, relevance 4.77, citation 4.67, load 100%; every answer retrieved context. Remaining 3s: flavor-010 (Purr Data's Preferences menu, which no source covers) and flavor-001 t1.
<!-- SECTION:NOTES:END -->
