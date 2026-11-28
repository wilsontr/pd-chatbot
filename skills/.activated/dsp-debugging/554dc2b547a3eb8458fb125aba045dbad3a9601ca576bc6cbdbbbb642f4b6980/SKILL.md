---
name: dsp-debugging
description: Use when a Pd audio patch misbehaves — no sound, clicks or crackles (including from a slider or [line~]), distortion or clipping, a DC offset, CPU spikes on quiet tails, extra latency from [throw~]/[catch~] or feedback, a subpatch that goes silent after [block~] or [switch~], or an FFT patch that breaks — and to inspect signal values with [print~].
---

# Debugging DSP problems in Pd

Use this when the user says a patch is silent, clicks, crackles, distorts, has a
DC offset, uses too much CPU, or behaves differently after adding `[block~]`,
`[switch~]` or a subpatch. This file is a **procedure, not a source**: it tells
you what to check and what to search for. Nothing in it may be stated to the
user as fact unless an excerpt you retrieved in this answer says it.

## The grounding rule

For every sentence about how Pd behaves, one of these must hold:

1. An excerpt returned by `search_docs` in this answer states it — then cite
   that excerpt's `Source:` URL, copied exactly.
2. No excerpt states it — then either leave it out, or say plainly that it is
   your own suggestion / general DSP practice and attach **no** citation.

Never type a URL, section number or page from memory. Never cite an excerpt
for a claim it does not make, even if it is on the same topic. An uncited,
clearly labelled suggestion is better than a citation that does not support
the sentence. If a search for an anchor below returns nothing that states the
point, do not make the point as fact.

## Triage, in this order

Each step is a check and the search that grounds it. Run the search before
explaining the mechanism.

1. **Is it running at all?** DSP on, `[dac~]` connected, audio settings sane,
   and the run's console output (when `run_patch` is available) free of errors.
   Search: DSP on/off, `[dac~]`.
2. **Signal or control?** Is a float arriving where a signal is expected, or
   the reverse? Search: the Subpatches section and the `[inlet~]` page for what
   signal and control inlets/outlets carry.
3. **Reblocking.** Did the fault start after `[block~]`/`[switch~]`, or is it an
   FFT patch? Search: Switching and blocking, and the `[block~]` page (by
   `object_names`), for block size, overlap, how many per window, and what an
   FFT depends on. State the block-size/FFT relationship only in the words of
   the excerpt you get.
4. **Switching.** Could the silent signal come from a switched-off window,
   including a parent's? Could a click come from switching while a ramp is
   mid-way? Search: Switching and blocking.
5. **Order and feedback.** Is extra latency or a "one block short" loop due to
   sort order or block delay? Search: the `[throw~]`/`[catch~]` pages and the
   delay-line pages actually involved (`[delwrite~]`, `[delread~]`,
   `[delread4~]`, by `object_names`). Describe each delay object only from its
   own page; do not equate two objects' names or behaviour unless an excerpt
   does.
6. **Inspecting values.** To see what a signal actually holds, search the
   `[print~]` and `[bang~]` pages and describe them from those pages only.
7. **Levels.** Clipping from summed signals, or a DC offset. Search: `[clip~]`,
   `[env~]`, `[hip~]`. Using `[hip~]` at a few Hz to remove DC is general
   technique — label it so unless an excerpt says it.
8. **Quiet tails costing CPU** — see the next section.

## Not in the Pd docs: denormals and CPU on quiet tails

The Pd documentation in the index does not discuss denormal numbers. When the
symptom is CPU rising as a sound decays to silence:

- Open that part with a sentence like "The Pd documentation doesn't cover this;
  what follows is general floating-point DSP practice, not Pd-documented
  behaviour."
- Offer measures as suggestions (for example adding a tiny noise or DC floor,
  or switching off a subpatch when it is silent), with **no citation** on any
  of them, and without naming a Pd flag, object or default you have not
  retrieved.
- Only `[switch~]` itself may be cited, and only for what its excerpt says
  about switching, not for denormals.

## Anchors worth searching for

These are **search targets, not facts to repeat**. Each describes what the
excerpt is expected to contain, so you know what to look for; if the excerpt
you get says something different, follow the excerpt.

- **Switching and blocking** (manual 2.5.4): block size and overlap, switching
  windows on and off, what a switched-off window outputs, clicks when
  switching, collecting output from switched windows.
- **`[block~]` / `[switch~]` pages**: arguments (size, overlap,
  up/downsampling), how many per window, defaults, reblocking between parent
  and child.
- **Subpatches** (manual 2.8): `[inlet]`/`[outlet]` and their signal versions.
- **`[throw~]` / `[catch~]` pages**: ordering and delay.
- **Delay-line pages** and the book's order-of-execution examples: minimum
  delay times and ordering.
- **`[line~]` page**: how its ramp-time inlet behaves.
- **`[env~]` page**: what it measures and in what units.
- **`[print~]` / `[bang~]` pages**: inspecting block values.
- **Arrays** (manual 2.9): allocating and loading before playback.

## Habits that make the answer useful

- Ask for the smallest missing fact only when it changes the diagnosis: Pd
  version/flavor, block size, whether the patch was tested with a mouse.
- Name the check and what it would show: "if you see zeros from the subpatch,
  the switch is off", not just "check switch~" — and ground the mechanism in
  the excerpt.
- If you can run patches, reproduce the fault, fix it, and report what the last
  run showed; don't claim a fix you did not run.

## How to answer

Start with the most likely cause given the symptom, grounded in its excerpt,
then list the remaining checks in the order above. Prefer one or two concrete
object-level suggestions over a survey. Keep patch diagrams to the failing
path, and flag any threshold, cutoff or gain you choose as a starting point.
