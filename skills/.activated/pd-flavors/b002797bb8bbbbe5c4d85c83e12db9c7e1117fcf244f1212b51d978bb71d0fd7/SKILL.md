---
name: pd-flavors
description: Use when a question names a Pd flavor or distribution (Vanilla, Purr Data, Pd-L2Ork, PlugData, Pd-extended), asks which Pd to install or whether Pd runs in a DAW, asks whether an object such as [expr], [mtof~] or a [cyclone] object is built in or an external, how to install a library like ELSE or zexy, or why a patch works on one machine or an old Pd-extended patch shows objects that couldn't be created.
---

# Pd flavors: Vanilla, Purr Data, Pd-L2Ork, PlugData, Pd-extended

Use this when the user names a Pd flavor or distribution, asks whether an object
or feature works "in Pd", follows a tutorial that assumes a library, or has a
patch that works on one machine and not another. The excerpts cover **Pd
Vanilla**; everything about another flavor has to be framed that way.

## The documented starting point

The manual states that it covers the official Pure Data distribution by Miller
Puckette — "Pd Vanilla" — and that:

- forks ("flavors") mainly change the GUI and pre-install externals; PlugData
  additionally runs Pd as a plugin in a DAW;
- **Pd-extended** was a historically important flavor with a large external
  collection, discontinued in 2014; many tutorials are based on it, and they can
  still be followed if the needed libraries are installed, but they are outdated;
- the currently active main flavors are listed on the front page of
  puredata.info; some forks introduce incompatibilities and lag behind Vanilla;
- for forks that are fully compatible, the manual mostly applies.

Purr Data and Pd-L2Ork are forks of Pd. If you name them, present that as
context: the excerpts do not describe their internals, their menus, or which
objects they bundle.

## Always search, then answer usefully

Run `search_docs` on every flavor question — at least "Pd flavors forks
Vanilla" (manual 1.4, Other flavors) plus the Vanilla topic the question is
really about (an object by `object_names`, externals and libraries, paths,
audio settings). Never answer from this file alone.

The caveat "the docs I have cover Vanilla" is **one sentence**, never the
answer. Every answer about a fork the docs don't cover must also give the user
something to do:

- **The mechanism that does apply.** Forks mainly change the GUI and bundle
  externals (1.4), so most problems are a missing external, a search path, or a
  GUI difference. Explain the Vanilla side from its excerpts: the Externals
  chapter (4.1, libraries; 4.4.2 `[declare]`), Path and startup (3.4), Testing
  and configuring audio and MIDI (3.3), the object's reference page.
- **What to check, in order:** the Pd window/console for "couldn't create"
  lines naming the missing objects; whether each one has a page in the object
  reference (Vanilla) or comes from a library; the library's install and path;
  then the fork's own documentation, help menu or community for its menus.
- **For a fork's menu or setting** (Purr Data preferences, PlugData's plugin
  setup): say what that setting controls in Vanilla, with its excerpt (audio
  device, sample rate, block size in 3.3), and that the fork's menu location
  may differ — without naming a menu path you have not retrieved.

- **"Does object X work in flavor Y?"** Answer with the direct test: put
  `[X]` in an object box in that flavor and look at whether it creates (a
  dashed border and a "couldn't create" line in the Pd window mean it did not).
  Then say what the docs establish: whether X has a Vanilla reference page, and
  that forks track Vanilla at their own pace (1.4), so a fork may lack an
  object Vanilla added recently.

## Well-known background you may give, flagged

The docs only call these forks. When the user asks what a fork *is*, give this
background, saying in the same sentence that it is general knowledge, not from
the Pd documentation, and attach no citation to it:

- **Pd-L2Ork** was a fork of Pd-extended made at Virginia Tech for its laptop
  orchestra (L2Ork). **Purr Data** began as Pd-L2Ork 2.0: the same lineage with
  a rewritten, cross-platform GUI built on web technology (nw.js). So Purr Data
  is the successor of Pd-L2Ork, and both inherit Pd-extended's bundled
  libraries rather than tracking Vanilla release by release.
- **PlugData** bundles external libraries, notably ELSE and cyclone. A PlugData
  patch opens in Vanilla when it uses only Vanilla objects, or when those
  libraries are installed in Vanilla and on its path.

Do not go beyond these points — no version numbers, menu paths or object lists
for a fork.

## Procedure

1. **Identify the flavor when it changes the answer.** Ask how they installed Pd,
   or what the title bar / About box says — once, not as a questionnaire. If the
   question is flavor-independent (e.g. what a tilde object is), answer it and
   skip the identification.
2. **If the flavor is unknown**, give the Vanilla answer and add a short caveat
   that another flavor may differ; do not turn the answer into a survey.
3. **Check whether an object is documented as Vanilla.** Search the object name
   with `search_docs`. The IEM object reference documents the objects that ship
   with Pd Vanilla, so **an object with a page there is built into Vanilla** —
   say so plainly ("[clone] is a Vanilla object"), and never call it an
   external or "not built in". If there is no page, say that the reference
   does not cover it — it may be an external that has to be installed and loaded
   (the manual's Externals chapter covers libraries) — rather than asserting it
   is or is not built in. Do not assume a library object behaves like a
   similarly named Vanilla one.
4. **For fork-specific GUI, menus, preferences or bundled externals**, say the
   documentation you have covers Vanilla and you cannot verify that flavor's
   behaviour; point to its own documentation and community. Never invent an
   object, menu item or default for a fork.
5. **For tutorials that predate Vanilla updates**, name the library the tutorial
   relies on and say what has to be installed. If you translate to Vanilla
   objects, flag the translation as your suggestion — "equivalent" is a claim
   about behaviour, and library objects are not guaranteed to match.

## Typical bugs

- Answering a Purr Data question with features from the Vanilla manual as if they
  were verified there (or the reverse).
- Assuming an object is built in because it appeared in a tutorial; the object
  reference is the check.
- Calling Pd-extended current, or implying its objects ship with Vanilla.
- Claiming a GUI feature exists in "Pd" when the manual describes Vanilla's
  interface only.

## How to answer

Answer the question directly in the first sentence — yes/no, which to pick and
why, or the most likely cause. Then give the documented support, then the
checks above. Put the flavor caveat in one sentence where it applies, and mark
only the fork-specific part as unverified. Never invent a fork's menu, object
or default, but never stop at "check its docs" either: say what to look for
when they do.
