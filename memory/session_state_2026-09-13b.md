---
name: session-state-2026-09-13b
description: "CURRENT. Mode 3 started. Mating Ball is now a base writers can submit, inheriting FITP's rules. winning_openings.md built — 12 winning Q1s as prose, the fifth upload file."
metadata: 
  node_type: memory
  type: project
  originSessionId: fdc1c6d8-b1db-410d-bf4c-092c4dab52f2
  modified: 2026-09-13T11:07:54.701Z
---

# Session state — 2026-09-13b (Beat Evaluator)

## What changed, in one line

**Mode 3 is started**, and it starts with a file of real prose: `winning_openings.md`, 12 winning
Q1s verbatim, each cut at its handover. **Mating Ball is now a base a writer can submit**, inheriting
FITP's rules. There are now **five upload files**. See [[session-state-2026-09-13]] for the
configuration this builds on.

## Why Mode 3 starts with a prose file

The build sequence assumed the tool would fetch winning scripts from Drive at generation time. **The
live tool is a Claude.ai Project — it cannot reach Drive.** It knows only its uploaded files, and
none of them held a single winning Q1, only descriptions and short quotes. So the first Mode 3
deliverable is the prose itself.

## The upload is now five files

`failure_signatures.md` · `winner_templates.md` · `ps_q1_mapping.md` · `base_anchors.md` ·
**`winning_openings.md`** (132 KB) — plus `system_prompt_restructured.md` in Project Instructions.
**Both `base_anchors.md` and `system_prompt_restructured.md` changed this session and must be
re-uploaded / re-pasted.**

## Mating Ball — a base, mapped onto FITP

Abhi supplied the base script (`MCPI1453`, CPI $4.28 on $287 spend) and the ad numbers. Read in full:
26 scenes, FITP restaged — same pack, same cast, same scene order, six weeks compressed into the day
and night of the ball. All eight FITP scenes have a counterpart; Sylvie↔Liseli and the suite
encounter match nearly beat for beat.

**Abhi's rule: Mating Ball inherits FITP's rules wholesale, and its merge scenes are FITP's entry
points relocated.** Written into the prompt as ONE routing rule so future FITP edits carry across
without a second edit. The dress fitting (3%) is **not** a merge scene — three scripts recorded as
handing over there merge into nothing.

**Evidence raised and overruled — recorded because it may matter later.** Three openings that win on
ROF were transplanted onto Mating Ball and all three lost: kitchen slap $3.67→$7.00/$7.75, Talia in
heat $4.86→$10.30, abandoned newborn $4.18→$10.59. Only the first pairing is Medium-confidence both
sides. Abhi's reasoning — the base is a FITP reboot and those were ROF openings — is defensible.
Proceeded as directed.

**Extended ROF is ROF.** No work needed; `JUN251355` fires 11 ROF fragments, 0 of any other base.

## TWO MEASUREMENT ERRORS — both caught by controls, neither by reasoning

1. **The opening-POV classifier read the first character NAMED in beat 1.** It PASSED its control
   (Template F's recorded 3/2/1) and was still wrong on four scripts — `RCPI6176`, `RCPI6061`,
   `RCPI3328` are narration frames naming Damon as a referent; `RCPI3798`'s beat 1 is its PS. **A
   control that passes does not make an instrument right — it only rules out the failure the control
   tests for.** All 54 opening beats were then re-read directly. **The real second opening across our
   shapes is a narration / myth prologue, not a Damon POV.**
2. **Whole-script comparison cannot detect duplicate Q1s** — every ROF script contains the same ROF
   base, so unrelated pairs scored 0.6–0.88. Measure on the Q1 only. Calibration: `RCPI2488` vs
   `RCPI3256` = 0.812 = same Q1 word for word.

## The 12 in `winning_openings.md`

ROF — RCPI2174 · RCPI2246 · RCPI3215 · RCPI6091 · RCPI5981 · RCPI2488 · RCPI3294
FITP — RCPI3962 · RCPI3931 · RCPI3249 · RCPI5761 · MCPI1032

Verified: **0 base fragments inside all 12**; highest similarity between any two is 0.392.
`RCPI3215`/`RCPI6091` kept as two by Abhi's call — different openings (0.09 in their first halves)
converging on the same handover (0.81 in their last).

## OPEN — the recorded `q1_pct` is late on at least four MORE scripts

Cutting at the recorded handover left base text inside `RCPI3215`, `RCPI6091`, `RCPI3294`,
`RCPI3931`. Fixed **in this file only**, by cutting at whichever comes first — the recorded point or
the first base fragment. **NOT fixed in the 136 beat tables or in `winner_templates.md` /
`failure_signatures.md`, which were built from them.** This is [[session-state-2026-09-13]]'s open
corpus-boundary issue, now with four more confirmed instances. Abhi has said not to spend on the
full audit.

## Method notes worth keeping

- **A link-shareable Doc costs no context:** `curl -L "https://docs.google.com/document/d/<ID>/export?format=txt"`.
  Only 1 of 9 was shareable; the rest return 401 and need the connector or a manual download.
- **`beat_evaluator/data/incoming_scripts/`** is the folder Abhi drops downloaded scripts into.
- Aliases: `RCPI1514` is the FITP base; `NCPI5913` is the Mating Ball base, cached as `MCPI1453`.

## Close checks

Tree clean. 136 beat tables / 128 Done / zero Done without a file; the 8-file gap is the writer
submissions and test fixtures (ARSHITA01, SHLOK01–05, TESTREBUILD, TESTSUB01), unchanged and by
design. Inventory: 284 Pending, 158 SKIP (Other IP), 128 Done, 15 SKIP (Short).

## NEXT SESSION — what to do first

1. **Abhi re-uploads** `base_anchors.md`, `winning_openings.md`, and re-pastes
   `system_prompt_restructured.md`. Until then Mating Ball and the prose file are built but not live.
2. **The real-writer gate** — Phase 3 Step 5, still unrun: one writer, one real submission, Abhi
   judges whether the output would genuinely help them. The build sequence puts this before Mode 3.
3. **The rest of Phase 5** — pattern-match retrieval (find the closest openings to a writer's agreed
   beats) and the generation prompt that reads `winning_openings.md`.

Commits: `c2da350` (Mating Ball anchors), `23a7e2a` (prompt routing), `3d9e9f0` (upload folder +
classifier correction), `d1f27e3` (winning_openings.md), CHANGELOG `[2026-09-13b]`.
