---
id: TASK-5.39
title: Turn on patch execution in production on Modal
status: In Progress
assignee:
  - '@claude'
created_date: '2026-11-27 21:20'
updated_date: '2026-11-29 05:06'
labels:
  - agent
  - sandbox
  - deploy
dependencies: []
documentation:
  - docs/SANDBOX.md
parent_task_id: TASK-5
priority: medium
type: task
ordinal: 49000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-5.26 decided to host the sandbox on Modal and listed the steps needed before production (docs/SANDBOX.md): set MODAL_TOKEN_ID and MODAL_TOKEN_SECRET on the Railway service, set a Modal spending limit, and set PD_SANDBOX_BACKEND=modal. No task tracks those steps, and unless the backend is set the deployed app does not run patches at all. Found in the TASK-5 epic review.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The production service runs patches on Modal, shown by a successful run_patch in a production request
- [ ] #2 A spending limit is set on the Modal workspace
- [ ] #3 docs/SANDBOX.md records the production setting and how to turn it off
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Verify the Modal backend with current code (sandbox tests on modal).
2. Report patch_execution {enabled, backend} in /health so the setting can be checked without a chat.
3. Document the production setting, check and off switch in docs/SANDBOX.md.
4. User: Modal spending limit; MODAL_TOKEN_ID/SECRET and PD_SANDBOX_BACKEND=modal on the Railway service (secrets and account settings stay with the user).
5. Verify: /health, then a production chat whose run_patch tool_result is ok.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Modal backend check from a laptop with current code: PD_SANDBOX_BACKEND=modal PD_SANDBOX_REQUIRED=1 pytest -m sandbox tests/test_sandbox.py (runaway cases deselected): 26 passed, 1 skipped. Railway builds the whole repo with Nixpacks, so sandbox/Dockerfile and the modal package are in the deployed image; service variables are dashboard-managed. Railway MCP was not connected and the CLI is not installed here, so the variable changes are the user's.
<!-- SECTION:NOTES:END -->
