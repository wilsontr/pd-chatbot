# Corpus sources stored in the repository

## `pd_file_format.json`

*Unofficial PD v0.37 fileformat specification*, by Simon Asselbergs and Tjeerd
Sietsma (Hogeschool voor de Kunsten Utrecht, 2004), as published at
<https://puredata.info/docs/developer/PdFileFormat>.

> Copyright (c) 2005 Free Software Foundation. Permission is granted to copy,
> distribute and/or modify this document under the terms of the GNU Free
> Documentation License, Version 1.2 or any later version published by the Free
> Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no
> Back-Cover Texts. A copy of the license is online at
> <https://www.gnu.org/licenses/old-licenses/fdl-1.2.html>.

Modified for this project (TASK-5.41): the wiki's link markers and navigation
were removed, and the per-widget GUI records (bng, tgl, nbx, sliders, radios,
vu, cnv) and the EBNF appendix were left out. The remaining text is unchanged,
including its original spelling. The modified version is distributed under the
same licence.

It is the only description of the `.pd` format in the corpus. The Pd manual and
the object reference do not document it, so answers about `#X connect` or
`#X restore` lines had nothing to cite. It is unofficial and dates from Pd 0.37,
and every chunk and excerpt label says so.

`python parse_file_format.py` merges it into `parent_chunks.json` and
`child_chunks.json` (idempotently), and `chunk.py` includes it in a full
rebuild.

## `pd_help_patches.json`

Comments and message boxes from five help and example patches in the Pure Data
distribution, at pure-data commit `bfa6db08d00a3eb73fb0ae37264391dc3dcad19c`:
`doc/2.control.examples/15.array.pd`, `16.more.arrays.pd`,
`doc/3.audio.examples/B01.wavetables.pd`, and the `tabosc4~` and `tabread4~`
help patches in `doc/5.reference/`. Each section links to its patch at that
commit.

Copyright Miller Puckette and others, under the Standard Improved BSD License
that covers all files of the software. The licence text is kept beside the
source in [`pd_help_patches.LICENSE.txt`](pd_help_patches.LICENSE.txt), as the
licence requires.

Modified for this project (TASK-5.44): only comments and message boxes are kept,
unescaped, in reading order; object boxes, wiring and layout are left out.
Parenthesised notes that describe the surrounding patch, and three spelling
fixes, are listed in the file's `modifications` field. Nothing is added that
the patches do not say.

The object reference names the `sinesum` and `cosinesum` array methods but never
shows their messages, the table size they produce, or how a `;` message box
reaches an array. Wavetable answers built from those facts had nothing to cite.

`python parse_pd_help.py` merges it into `parent_chunks.json` and
`child_chunks.json`, replacing its earlier chunks in place, and `chunk.py`
includes it in a full rebuild.

## `pd_reference_help.json`

Text from the Pd 0.57-0 reference help patches (`doc/5.reference/`) at pure-data
commit `f3497d41dd28d4ec1906a0601ff4c0a661c3e5d9` (tag `0.57-0`), for current
vanilla objects that the IEM object reference at pd.iem.sh has no page for:
`snake~`, `siginfo~`, the signal comparisons (`>~` `>=~` `<~` `<=~` `==~` `!=~`
`&&~` `||~`), `list foreach`, `list join`, `list unjoin`, `pointer`, `setsize`,
`tabread4`, the GUI objects (`bng`, `tgl`, `nbx`, `hsl`/`vsl`,
`hradio`/`vradio`, `vu`, `cnv`), message boxes and atom boxes. Each section
links to its patch at that commit.

Copyright Miller Puckette and others, under the same Standard Improved BSD
License as `pd_help_patches.json`; the licence text is in
[`pd_help_patches.LICENSE.txt`](pd_help_patches.LICENSE.txt).

Modified for this project (TASK-12): `build_pd_reference_help.py` keeps only
comments, message boxes, `[cnv]` labels, and the object boxes that a comment on
the same row describes, unescaped, row by row in reading order, with each
subpatch under a `[pd name]` heading. Navigation comments, the DSP on/off
switch, wiring, layout and other object boxes are left out. The file's
`modifications` field records this. Objects that share one help patch share one
entry, filed under the first name; `OBJECT_ALIASES` in `agent/retrieval.py`
maps the other names, and creation aliases such as `t` and `r~`, to it.

Unlike `pd_help_patches.json`, these chunks are object reference entries
(`content_type: object_reference`, `object_name` set), so the exact-object
lookup finds them.

    python build_pd_reference_help.py /path/to/pure-data   # checkout of the commit above
    python parse_pd_reference_help.py                      # merge into the chunk files
    python embed_and_index.py                              # re-index

`chunk.py` includes it in a full rebuild.
