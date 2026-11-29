---
id: TASK-5.48
title: >-
  Raise the patch box cap to 25 and make the over-limit error say how much to
  cut
status: In Progress
assignee:
  - '@claude'
created_date: '2026-11-29 17:57'
updated_date: '2026-11-29 18:04'
labels:
  - agent
dependencies: []
references:
  - pd_schema.py
  - agent/tools/patch.py
  - agent/prompt.py
parent_task_id: TASK-5
priority: low
type: enhancement
ordinal: 59000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A saved patch may hold at most 15 boxes (`PdPatch.objects` in pd_schema.py). When a user asks the agent to keep growing a patch (for example turning a simple drone into a more complex one), the agent overshoots, and the patch tool rejects the save with the raw Pydantic message "objects: List should have at most 15 items after validation, not 16". The agent recovers by cutting the patch down, but that costs a tool call, and the user ends up with a simpler patch than they asked for. 15 is tighter than needed, since the viewer and the download path (`PdPatchDownload`) already accept up to 200 boxes.

Raise the cap to 25. Also replace the raw validation message for this case with one that states the box count, the limit, and how many boxes to remove or merge, so the retry is reliable. Every place the 15 limit is stated to the model has to change with it: the patch tool description, the agent and pipeline system prompts in agent/prompt.py, and the granular-synthesis skill text. Note that pd_schema.py mirrors frontend/src/types.ts, and tests/test_pd_schema.py compares the two.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A patch with 25 boxes is saved by the patch tool; a patch with 26 is rejected
- [x] #2 The rejection for too many boxes states the submitted count, the limit of 25, and how many boxes to remove, instead of the raw Pydantic message
- [x] #3 Other validation failures (bad types, unknown connection ids, duplicate ids) are reported as before
- [ ] #4 No prompt, tool description or active skill still tells the model the limit is 15
- [x] #5 Tests cover the 25/26 boundary and the wording of the over-limit error
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Add MAX_PATCH_OBJECTS = 25 in pd_schema.py and use it for PdPatch.objects.
2. Use the constant in write_patch's maxItems and description, and in both system prompts.
3. In write_patch, translate Pydantic's too_long error on objects into a message giving the count, the limit and how many boxes to remove; leave other errors as they are.
4. Reword the granular-synthesis skill so it no longer states a number (a new skill version that the skill gate must activate).
5. Update tests: 25/26 boundary, over-limit wording, other errors unchanged, no prompt says 15.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Added MAX_PATCH_OBJECTS = 25 in pd_schema.py; PdPatch, write_patch (maxItems and description) and both system prompts read it, so the number lives in one place. write_patch now turns the too_long error on objects into "it has N boxes and a patch holds at most 25; remove or merge K boxes, or write only the key signal path..."; other errors keep their old text. granular-synthesis SKILL.md no longer states a number, so later cap changes do not need a new skill version. Evaluation prompt variants under evaluation/prompt_variants still say 15; left alone as historical eval inputs. Validation: full pytest suite 899 passed, 89 skipped; python -m evaluation.skills --verify passes. AC #4 open: the served granular-synthesis snapshot still says 15 until the skill gate activates the edited version (runs on a PR touching skills/, or manually from Actions, about $0.60).
<!-- SECTION:NOTES:END -->
