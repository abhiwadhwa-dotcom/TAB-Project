---
name: session-state-2026-09-13
description: "CURRENT. The live tool now accepts a written script (Mode 2). base_anchors.md is a new fourth upload file. The handover is found by reading the base's scenes, not matching its words."
metadata: 
  node_type: memory
  type: project
  originSessionId: 23e0d54c-30bc-4e6f-842e-e586f0fd1327
  modified: 2026-09-13T08:49:45.309Z
---

# Session state — 2026-09-13 (Beat Evaluator)

## What changed, in one line

**The live Beat Evaluator now takes a finished script, not only a beat plan** — and there is a
**fourth knowledge file to upload**, `base_anchors.md`. `system_prompt_restructured.md` must be
re-pasted into Project Instructions.

Live tool is still `beat_evaluator/tool/restore_2026_08_13/`. Nothing in the evaluation changed; the
beat-plan path behaves exactly as it did. See [[session-state-2026-09-10]] for the configuration
itself.

## The one rule that came out of this session

**If the scenes read the same even when rewritten, that is the merge point** (Abhi, 2026-09-13).

`base_anchors.md` Method 2 first described a rewritten scene as *"the same characters doing the same
thing in the same place."* A blind reader took that literally: it recognised a six-scene chain
running in base order to the end of a document, then **rejected it** because Nora, Maya, Layla and
Anna were absent and the writer had used their own cast — and reported *no handover*, which would
have handed back 47% of base as the writer's Q1. The file now says a rewritten scene keeps its
**shape**, not its wording, and that **order alone** confirms a handover. Re-read with the corrected
file, the same script cut at the base's arrival scene and reported the chain.

My wording caused the defect. Worth remembering: a phrase in a knowledge file that *sounds*
descriptive ("the same characters") becomes a test the tool applies.

## Why the scene sequence is the primary method, and fragments the fast path

Route v1 pointed the tool at the base-side quotations inside `winner_templates.md` MERGE TARGETS —
complete sentences. On five cached scripts: right scene on three, two missed by up to 9,000
characters. Shortening them to fragments fixed those two, then **failed on a held-out five** (right
on one, 3 points late on one, 9 and 12 late on two, nothing found on the fifth). Writers reword the
base as they merge into it. Blind test on the held-out five with both methods: all five gave a
boundary checkable by eye, scene reading found four.

## What the upload is now

Four files: `failure_signatures.md`, `winner_templates.md`, `ps_q1_mapping.md`, **`base_anchors.md`**
— plus `system_prompt_restructured.md` in Project Instructions (three small changes: knowledge list
3→4, submission section 1 shape→3, one section routing a written submission).

## Verified this session

- **Beat reading matches ours.** Blind table for RCPI4488 vs the stored one: 25 beats vs 27, **24 of
  our 27 with a clear counterpart, in the same order.** Differences sit at the boundary.
- **The Q1's span is now explicit in the file:** first line of the story body → the boundary, one
  unbroken stretch, and the whole of what the beat table is built from. The earlier instruction to
  evaluate a post-base tail "with the Q1" is gone — the tail is reported separately.
- **Close checks:** 136 beat tables / 128 Done / zero Done without a file; the 8-file gap is the
  writer submissions and test fixtures (ARSHITA01, SHLOK01–05, TESTREBUILD, TESTSUB01), by design.
  Inventory: 128 Done, 284 Pending, 173 SKIP. Tree clean.

## OPEN — the corpus boundary data (set aside by Abhi, not closed)

Three of the held-out five disagree with their recorded `q1_pct`: **RCPI2470 by 15 points** (verified
by hand — the base's scenes do run in order from the reader's cut), **RCPI1626 by 11**, and
**RCPI3295**, recorded as FITP starting at 6%, which a reader reads as ROF with no verbatim base
anywhere. **RCPI3676** is late by 3.3. Every one of the 136 beat tables was cut at these numbers, and
`winner_templates.md` / `failure_signatures.md` were written from those tables — so where a boundary
is late, base beats sit inside a table we treated as the writer's craft. A deterministic audit
(does base wording appear *above* the recorded cut?) was scoped and **Abhi said not to spend on it.**

Also learned: some recorded cuts came from a **Tier-3 agent reading**, not a phrase match
(`tools/detect_bases.py` falls back to Claude when probes fail or return >50%). Those numbers are
judgements, not measurements.

## NEXT SESSION — what to do first

1. **Abhi uploads** `base_anchors.md` and re-pastes `system_prompt_restructured.md`. Until then the
   written-script mode is built but not live.
2. **The real-writer gate** — Phase 3 Step 5 in `architecture.md`, still unrun: one writer, one real
   submission, Abhi judges whether the output would genuinely help them. This is the gate the build
   sequence puts before Mode 3, and the plan says Mode 3 needs a validated evaluator.
3. **Then Phase 5 / Mode 3** — the tool writing the Q1 with the writer once beats are agreed. Known
   open problem: it needs winning scripts' actual prose as examples, and a Claude.ai Project carries
   only its uploaded files — no live Drive fetch. Solve that before building.

## Method note worth keeping

Seven agent runs cost ~312k tokens in the main thread, mostly because each returned its full beat
table **twice** (prose + JSON). The last run was set up correctly: **agent writes its table to a file
and returns only the cut and the count; compare the tables with a script, never in context.** Use
that shape for every future agent that produces a large artefact.

Commits: `7afff41` (mode + file), `a01ceca` (rewritten-scene rule), `86bbb09` (clean upload file),
`7299ca2` (prompt said three files while listing four), `bdb1ab4` (CHANGELOG).
