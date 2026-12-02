---
id: TASK-14
title: Mention the Pd 0.57 help files in the app's intro text
status: Done
assignee:
  - '@claude'
created_date: '2026-11-29 20:14'
updated_date: '2026-12-02 22:17'
labels:
  - enhancement
dependencies: []
references:
  - frontend/src/components/EmptyState.tsx
  - frontend/src/App.tsx
  - sources/README.md
priority: low
ordinal: 62000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The empty-state intro in the chat app (frontend/src/components/EmptyState.tsx) says the assistant searches the Pure Data Manual, the IEM Object Reference and The Theory and Techniques of Electronic Music. Since TASK-12 the corpus also includes the Pd help patches. These are the reference entries for objects pd.iem.sh has no page for, such as snake~ and siginfo~, plus the array and wavetable example patches. They are pinned to Pd 0.57-0, the latest Pd version the corpus covers. A user reading the intro has no way to tell that current help files are covered, or which Pd version they match.

Add the Pd help files to the intro's list of sources, linked to https://github.com/pure-data/pure-data/tree/0.57-0/doc/5.reference, and name the version, for example "Pd 0.57 help files".

The footer under the chat input (frontend/src/App.tsx, "May produce incorrect answers — verify with ...") lists the same sources and should match. The README "Sources" section also says "four sources" and has no row for sources/pd_reference_help.json, which TASK-12 added.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The empty-state intro lists the Pd help files as a source, names Pd 0.57 as the latest version covered, and links to the 0.57-0 doc/5.reference folder
- [x] #2 The footer under the chat input lists the same sources as the intro
- [x] #3 The README Sources section lists the Pd 0.57 reference help patches and states the correct number of sources
- [x] #4 The frontend builds and the change is checked in the browser in light and dark mode
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Add a 'Pd 0.57 help files' link (0.57-0 doc/5.reference) to the EmptyState intro source list.
2. Add the same link to the footer under the chat input in App.tsx so both list the same four sources.
3. README Sources: 'six sources', add a row for sources/pd_reference_help.json (Pd 0.57-0 reference help patches).
4. Build the frontend; check the intro and footer in the browser in light and dark mode.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
README already had five rows (the Pd help/example patches row was there) but said 'four'; it now says six with the new pd_reference_help.json row. Footer keeps its shorter link labels (MSP Manual, Theory and Techniques...) but lists the same four sources as the intro. Validation: npm run build passes; in the preview both the intro and footer show a 'Pd 0.57 help files' link to https://github.com/pure-data/pure-data/tree/0.57-0/doc/5.reference, checked in light mode and with the .dark class (the app's dark mode is class-based, not prefers-color-scheme).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a 'Pd 0.57 help files' link (pure-data 0.57-0 doc/5.reference) to the empty-state intro (EmptyState.tsx) and to the footer under the chat input (App.tsx), so both list the same four sources and name the Pd version covered. README Sources now says six sources and has a row for the Pd 0.57 reference help patches (sources/pd_reference_help.json). Verified with npm run build and in the browser preview in light and dark mode.
<!-- SECTION:FINAL_SUMMARY:END -->
