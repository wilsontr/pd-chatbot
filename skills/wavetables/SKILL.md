---
name: wavetables
description: Use for any Pd wavetable question — filling a table or array with a waveform (sinesum or cosinesum, harmonics, a hand-drawn or computed shape), table size and guard points, a [sinesum( message box that does nothing, changing the wave while [tabosc4~] plays, setting its pitch (Hz or a MIDI note), [phasor~] into [tabread4~] and its scaling (wrong octave), a silent wavetable patch, and checking the table holds the wave.
---

# Wavetable oscillators in Pd

Use this when the user asks for a wavetable oscillator, to fill a table or array
with a waveform (one cycle of a sine, a sum of partials, a drawn or computed
shape), or to play a table back at a pitch. This file is a **procedure, not a
source**: nothing in it may be told to the user as documented unless an excerpt
you retrieved in this answer says it.

## The grounding rule

Every sentence about Pd is one of two kinds, and the answer must make clear
which:

1. **Documented** — an excerpt returned by `search_docs` in this answer states
   it. Cite that excerpt's `Source:` URL, copied exactly.
2. **My construction** — the fill loop, the read-back check and any formula
   or threshold you add are this assistant's recipes. When no excerpt shows one, flag it **in the sentence itself**, not
   only in a heading: "I'd fill it with a counter loop (my own construction —
   the docs don't show this patch)", "the `+ 1` offset is my reading of the
   guard-point layout". Attach **no** citation to it. If you retrieved the
   `[until]`, `[trigger]` or `[tabwrite]` page, cite it only for what that page
   says, and do not add details (formulas, sizes, timings) without flagging
   each as yours.

Never cite a page for a claim it does not make because it is on the same
topic, and never type a URL or section number from memory.

## Ground it in the documentation first

`search_docs` with `object_names` set to the objects you will use (add `mtof`
for a MIDI pitch, `until`/`trigger`/`tabwrite` for a fill loop). These are
**search targets** — what you expect to find, not facts to repeat; if the
excerpt says something different, follow the excerpt:

- **`[tabosc4~]` page** — the wavetable oscillator: frequency in Hz in the left
  inlet, a table of a power of two points **plus three guard points**, and the
  `sinesum` / `cosinesum` array methods that write the guard points for you. It
  also says not to send new `sinesum` messages while the table is playing.
- **Pd help patches** (source label "Pd help patches") — Pd's own example and
  help patches, which show the messages the reference pages only name. Search
  for `sinesum` / "messages to arrays" and expect:
  - *Messages to arrays (15.array.pd)*: the message boxes
    `[; array99 sinesum 4096 0.2 0.2 0.2 0.2(` and `cosinesum`, labelled
    "Fourier synthesis (resizes table)", plus `resize`, `const`, `normalize`;
    each starts with `;` so it goes to the array by name.
  - *Wavetables with tabosc4~ (B01.wavetables.pd)*: a power of two plus three
    points (64+3=67, 128+3=131, 256+3=259), and that sinesum and cosinesum
    create the table with these extra points worked out.
  - *tabosc4~ help patch*: `[; wave1 sinesum 512 1 1 1 1, normalize(` and
    switching tables with `set`.
  - *tabread4~ help patch*: the index must be in the range 1 to (size-2) for
    the 4-point interpolation.
- **`[tabread4~]` page** — 4-point interpolated lookup with a signal index.
- **`[table]` / `[array]` pages and Arrays (manual 2.9)** — named storage,
  indexed 0 to N-1, allocated and filled before DSP needs it.
- **Wavetables and samplers** (Puckette, *Theory and Technique*) — wavetable
  lookup in general and why the index is scaled to the table size.

## Pick the route — the documented one first

1. **A sine or a sum of partials: `sinesum` + `[tabosc4~]`.** This is the
   shortest correct patch; take the facts about `sinesum`, the table size and
   the guard points from the `[tabosc4~]`/array excerpts you retrieved.

   ```
   [loadbang]
   |
   [; wave sinesum 512 1(        [table wave 515]

   [sig~ 220]
   |
   [tabosc4~ wave]               <- the argument is the table name, not a pitch
   |
   [*~ 0.2]
   |
   [dac~]
   ```

   The message box starts with `;`, so it is sent to the receiver named `wave`
   (the table) rather than out of its outlet — it needs no wire into the table.
   `sinesum 512 1` is Fourier synthesis into a 512-point table, which it
   resizes with the three guard points worked out (515 points); each further
   number is another partial's amplitude. Cite the help-patch excerpts for the
   message form and the size. The frequency goes into the left inlet, as a
   float or a signal such as `[sig~ 220]`;
   the creation argument is the table name.

   A message box that starts with `;` sends what follows to the receiver it
   names, here the array — so it needs no wire, and a `[sinesum 512 1(` box
   *without* the `;` just sends out of its own outlet. Cite the 15.array help
   patch and the manual's Message boxes section (2.4.5), which says a semicolon
   redirects the next message to a named destination and that arrays can be
   sent messages this way; search for "message box semicolon destination" if
   neither came back.

2. **`[phasor~]` into `[tabread4~]`** when the user asks for that structure.
   `[phasor~ 220]` ramps 0 to 1, so scale it to the table length with `[*~ N]`
   before `[tabread4~]`. With a `sinesum` table (N + 3 points) the cycle sits at
   indices 1 to N — the `[tabosc4~]` page puts one guard point at the
   beginning, and the `[tabread4~]` help patch says the index must stay in 1 to
   (size-2). Cite those two and present the `+ 1` as what follows from them. So
   add 1 (`[+~ 1]`) after the scaling; with a table you fill
   yourself at indices 0 to N-1, scale by N and leave the offset out.

3. **A shape `sinesum` cannot make** (a computed curve, a ramp, a window): fill
   the table with a counter loop, and get these four things right — each one,
   wrong, gives a patch that runs cleanly and is silent:

   ```
   [loadbang]
   |
   [512(                       <- the count goes to [until]'s LEFT inlet
   |
   [until]                     <- a float N means "bang N times"; 0 means none
   |
   [f]x[+ 1]                   <- [until]'s outlet must drive [f]
   |
   [t f f]                     <- right outlet fires first: index, then value
   |     \
   |      [tabwrite wave] right inlet (index)
   [expr sin($f1 * 2 * 3.14159265 / 512)]
   |
   [tabwrite wave] left inlet (value — writes at the index just set)
   ```

   - Send the **count** (`512`) to `[until]`. A `0` or a reset value sent to
     `[until]` runs the loop zero times. A bare `bang` loops until something
     sends `[until]` a bang in its **right** inlet, so it needs a stop condition.
   - Wire **`[until]` → `[f]`**. Without that wire the counter never steps.
   - `[f]` starts at 0, so a fill that runs once on load needs no reset. If it
     can run again, reset `[f]` through its right inlet with its own `[0(`,
     sent before the count (`[t b b]`), never with the message that starts
     `[until]`.
   - Use **`[t f f]`** so the index reaches `[tabwrite]`'s right inlet before the
     value reaches its left inlet. Fanning one outlet out to both inlets leaves
     the order to the order the wires were made, and the table comes out shifted
     by one sample.

   Unless an excerpt shows this loop, say in the answer that it is your own
   construction, and keep the four points above uncited.

## Check that the table holds the wave

When you can run patches, a clean run that is **silent** usually means the
table is still all zeros, not that the read side is wrong. Check the fill on its
own before changing the playback chain: add `[loadbang]` → `[delay 10]` →
`[128(` → `[tabread wave]` → `[print]` (128 is a quarter cycle of 512, so a
filled sine prints about 1; index 129 for a `sinesum` table). Present this as
your own check, uncited — the docs do not describe it. A `0` means the
fill never ran — fix the loop, then take the check out again and re-run with
`analyze_audio` to confirm the pitch.

## How to answer

Lead with the route you used and why, then walk the patch: what fills the table,
when, and what plays it at the asked pitch. Keep the level modest (`[*~ 0.2]`)
and say so. Mention the guard points whenever `[tabosc4~]` is in the patch,
citing the excerpt that states them. End with a one-line note of which parts are
documented and which are your construction.
