---
id: TASK-5.39
title: Turn on patch execution in production on Modal
status: Done
assignee:
  - '@claude'
created_date: '2026-11-27 21:20'
updated_date: '2026-11-29 05:12'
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
- [x] #1 The production service runs patches on Modal, shown by a successful run_patch in a production request
- [x] #2 A spending limit is set on the Modal workspace
- [x] #3 docs/SANDBOX.md records the production setting and how to turn it off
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

User set the Modal spending limit, MODAL_TOKEN_ID/MODAL_TOKEN_SECRET and PD_SANDBOX_BACKEND=modal on the Railway service (2026-11-29); the spending limit is recorded on the user's confirmation, as it is not visible from here. After the f015106 deploy, https://pd-chatbot.vercel.app/api/health returns patch_execution {enabled: true, backend: modal}. Production chat on the live site ('Build a patch that plays a 440 Hz sine at a low level, run it, and tell me what the run showed'): write_patch ok, run_patch ok ('ran sine-440-low: clean', status ok, no errors, 2162 ms - in Modal's measured range, Docker is ~0.24 s and Railway has no Docker), analyze_audio 440.0 Hz peak 0.1. Modal app pd-sandbox is deployed with 0 tasks left running.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Turned on patch execution in production on Modal. Verified the Modal backend with the current code (sandbox tests 26 passed), added patch_execution {enabled, backend} to /health so the setting can be checked without a chat, and documented the production variables, spending limit, check and off switch in docs/SANDBOX.md. The user set the Modal spending limit and the three Railway variables. Verified with production /health (enabled, modal) and a live chat whose run_patch returned ok and analyze_audio measured the expected 440 Hz tone.
<!-- SECTION:FINAL_SUMMARY:END -->
