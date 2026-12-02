---
id: TASK-13
title: Point Vercel preview deployments at a backend built from the PR branch
status: To Do
assignee: []
created_date: '2026-11-29 19:42'
labels:
  - enhancement
dependencies: []
references:
  - frontend/vercel.json
  - .railway/railway.ts
priority: medium
ordinal: 61000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Vercel preview deployments cannot show backend changes. frontend/vercel.json rewrites /api/* to the production Railway backend (pd-chatbot-production-b767.up.railway.app) for every deployment, previews included. So a preview runs the PR's frontend against main's backend: its corpus, retrieval, prompts and tools.

Found on PR wilsontr/pd-chatbot#1 (TASK-12). In the preview, "What does snake~ do?" got the old answer built from one manual sentence, even though the branch retrieves the new snake~ reference entry and answers fully when run locally. A reviewer reading that preview would wrongly conclude the PR does not work.

Previews also currently send their traffic to production: each preview question is stored as a run and its feedback in the production Postgres database, and it costs money on the production API keys.

Things to settle:
- How a PR gets a backend. Options include Railway PR environments, a shared staging service, or a manual deploy.
- How the preview finds that backend's URL. A static rewrite in vercel.json cannot vary per PR, so this may need a Vercel environment variable, an edge rewrite or middleware.
- Which variables and secrets the PR backend needs, such as DATABASE_URL (a separate database, not production's), the API keys and VITE_CHAT_API_KEY. Also what a PR backend costs, and how it is torn down when the PR closes.

The Railway MCP server did not connect in the session that found this, so nothing has been checked against the Railway project yet.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A Vercel preview for a pull request sends /api/* to a backend built from that pull request's branch, not production
- [ ] #2 Questions asked in a preview do not write runs or feedback to the production database
- [ ] #3 Production deployments still send /api/* to the production backend
- [ ] #4 The PR backend is torn down or idled when the pull request closes, and its cost per PR is written down
- [ ] #5 The README deployment section describes how previews reach their backend
<!-- AC:END -->
