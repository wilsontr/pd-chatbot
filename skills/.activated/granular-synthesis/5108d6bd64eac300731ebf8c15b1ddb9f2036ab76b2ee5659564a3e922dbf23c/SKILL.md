---
name: granular-synthesis
description: Use for granular synthesis and sample-chopping in Pd — grain clouds or textures, freezing or time-stretching a recording, loading a sound file into an array for grains, reading it with [tabread4~] or [tabplay~], grain windows with [cos~], grain size vs pitch, random scatter, scheduling with [metro] or [phasor~], a scratching/Doppler sound from moving the position, clicks, silence, clipping, a read index running off the array, and CPU with many grain voices.
---

# Granular synthesis in Pd

Use this when the user asks for granular synthesis, a grain cloud or texture,
time-stretching or freezing a sample, or "many short bits of a sound". Build it
from documented pieces. This file is a **procedure, not a source**: never
mention it in the answer ("the skill suggests"), and state nothing from it as
documented unless an excerpt retrieved in this answer says it.

## The grounding rule

Each statement is either **documented** — an excerpt from `search_docs` in this
answer says it; cite that excerpt's `Source:` URL, copied exactly — or **your
suggestion**, flagged in the same sentence ("my suggestion, not from the docs")
and uncited. Grain sizes, voice counts, scatter ranges and any patch you
assemble are suggestions — flag **each number** where it appears ("a 50 ms
grain, my choice"). Never cite a page for a claim it does not make.

The anchors below say what to search for and what you can expect to find.
Name a patch file (B05–B08, I07…), a figure or a mechanism from them **only
if the excerpt came back in this answer**; if it did not, search again or
leave it out. Take every inlet, outlet and argument order from the object's
own page (`search_docs` with `object_names`), never from memory.

## Ground it in the documentation first

`search_docs` before you answer. The sections that carry this topic:

- **Sampling** (Puckette, *Theory and Technique*, chapter "Wavetables and
  samplers") — defines granular synthesis as playing many small segments of a
  sample in rapid succession, and derives the looping-sampler transposition from
  the segment size and the scan rate. This is the source for the pitch maths.
- **Enveloping samplers** (same chapter) — a sampler that jumps into a sample at
  an arbitrary point clicks unless its amplitude is zero at the segment edges;
  the book shows an envelope wavetable looked up by the same sawtooth.
- **Looping samplers** (book Examples, "looping samplers", patches B05–B08) —
  the most useful single excerpt; search "looping sampler read point
  samphold". It shows the phasor scaled by the chunk size, plus 1, as the
  `[tabread4~]` index (1 is the minimum index); the `[cos~]` half-cosine
  envelope from the same phasor (multiply by 0.5, subtract 0.25); the
  momentary transposition being frequency times chunk size while chunk size
  and read point are steady; that varying them changes the transposition
  audibly (B07.sampler.scratch); and `[samphold~]` holding the read point per
  cycle to control that (B08.sampler.nodoppler). Cite it for the
  scratch/Doppler question, the window and the index.
- **Variable and fractional shifts / Pitch shifting** (book, Time shifts) —
  a changing delay or read position transposes ("This is called the Doppler
  effect").
- **Phase vocoder** (book, Fourier analysis and resynthesis > Phase, and
  Examples > Phase vocoder time bender) — the documented route to stretching
  time without changing pitch. A granular time-stretch (grains at a steady
  transposition while the read point advances slowly) follows from the
  looping-sampler transposition rule; present it as your construction built on
  that excerpt.
- **Arrays** (Pd manual, 2.9) — arrays are indexed 0 to N-1, a sound should be
  allocated and loaded before DSP starts, and a graph can hold the array.
- **Object pages** — `[tabread4~]`, `[tabplay~]`, `[soundfiler]`, `[array]`,
  `[phasor~]`, `[cos~]`, `[line~]`, `[tabwrite~]`, `[samphold~]`, `[clip~]`.

Search by object name when the user names a grain engine, and by technique when
they do not ("granular", "grain size", "transposition", "window").

## Procedure

1. **Get the sample into the patch.** `[soundfiler]` reads a file into one or
   more arrays; `[array define]` (or the graph) creates the storage. Keep the
   array name local with a `$0-` prefix when the patch can be instantiated more
   than once. Load the sound before playing it; if you say why (dropouts), cite
   the Arrays excerpt that says so or flag it as your advice.
2. **Pick the read primitive.** `[tabread4~]` reads a table with 4-point
   interpolation, which is what lets a grain play at a rate other than 1:1.
   `[tabplay~]` plays a table segment without transposition and without
   interpolation artifacts — the cheaper choice when every grain is at the
   original speed. Name the trade-off instead of reaching for one by habit.
3. **Schedule grains.** Two structures fit this project's patch tool:
   - *control-rate*: `[metro]` (or `[until]`) starts each grain by setting a read
     pointer and firing a one-grain envelope with `[line~]`;
   - *signal-rate*: one `[phasor~]` per grain stream sweeps the read position and
     a window signal shapes the amplitude — the book's looping-sampler figures
     are exactly this, with a second lookup for the envelope.
   Start deterministic (fixed rate and offset) so the run is reproducible, then
   add scatter: random position, random rate, random start, random amplitude.
4. **Window every grain.** Multiply by an envelope that is zero at both ends, or
   the entry and exit jump click (Enveloping samplers). `[cos~]` turns its input
   into a cosine, so scale a phase ramp into the range that lands on the positive
   half-cycle (the book does exactly that with a multiply and an offset), or use
   `[line~]` per grain for a control-rate ramp. `[cos~]` outputs a cosine of its
   input, not a ramp — the ramp comes from `[phasor~]`. How window shape and
   overlap interact is your reasoning unless an excerpt states it.
5. **Control the pitch deliberately.** For a looping sampler the transposition
   follows from the scan rate and the segment length together, relative to the
   sample's own sample rate; the *Sampling* section gives the relation, so quote
   it from the excerpt rather than from memory. State which factor you are
   setting: grain duration, read rate, or both. Varying the read position over
   time adds the "scratch"/Doppler effect the looping-samplers example
   describes — either embrace it or hold the read point steady per grain with
   `[samphold~]` driven by the phasor, as its B08 patch does; cite that excerpt.
6. **Mix and keep the level sane.** Sum the grains, then scale (the scale
   factor is your suggestion — flag it). `[clip~]` limits the sum and `[env~]`
   measures the level: describe them, their inlets and units only from their
   object pages. Smoothing a gain control with `[line~]` is your advice unless
   an excerpt says it.
7. **Verify.** With `run_patch` and then `analyze_audio`: audible, peak below
   clipping, no long silent gaps, no runaway loudness. If a run is not available,
   say what the patch should do and what you did not verify.

## Pitfalls that look like bugs

- **Clicks** at grain edges: the window is missing or does not reach zero. Check
  the envelope timing against the grain duration.
- **Wrong pitch**: confusion between grain duration and read rate, or forgetting
  the sample's own rate. Re-derive from the *Sampling* formulas.
- **Reading outside the array**: clamp or wrap the index explicitly; do not rely
  on unspecified behaviour at an out-of-range index.
- **Silence**: empty array (wrong `[soundfiler]` path), DSP off, a `[line~]` left
  at zero by an earlier switch, or a `[threshold~]`/trigger that never fires.
- **CPU spikes**: a signal-rate voice per grain multiplies fast. Use `[clone]`
  with a modest voice count, or a single scheduler.

## How to answer

Answer the question in prose first — what a grain is, what controls it, how the
pitch and the texture relate — then show one patch of the key signal path (this
project's patch tool caps how many boxes a diagram holds). Put every chosen number
(grain length, overlap, scatter range) in the "my suggestion, not documented"
category. Do not claim that a particular grain size or window is the documented
standard: the excerpts describe the mechanism, not a preset.
