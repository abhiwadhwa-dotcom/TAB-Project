---
name: session-state-2026-09-19c
description: "CURRENT. Mode 3 is already written into the live prompt and has never been run. Its example library covers 5 of the 14 arcs the router can name. Prose layer verified clean, 66/66. Nothing was changed except the record."
metadata:
  node_type: memory
  type: project
---

# Session state — 2026-09-19c (Beat Evaluator)

## What changed, in one line

**Nothing in the tool. This session measured the state of Mode 3** — because the proposed next step was
to build it, and it turns out to be written already.

## THE CORRECTION THAT MATTERS

I claimed mid-session that `winning_openings.md` is filed under labels the evaluator no longer uses.
**Withdrawn.** `winner_templates.md`'s own TOC and rosters still say `Template A … Template G` and
`T1 … V2`; `arc_routing.md` says `ROF-A … ROF-G`; the letters map 1:1 and the prompt itself already
mixes both forms. **The defect is arc MEMBERSHIP, not naming.** Abhi caught this by refusing the first
answer and asking for a verified one — the same move that has caught three wrong diagnoses before.
See [[feedback-verify-before-claiming]] and [[feedback-measure-before-concluding]].

## MODE 3 IS WRITTEN AND UNRUN

`system_prompt_v2.md` lines 363–435 carry the entire writing section — when it runs, settling beats
first, choosing an entry by shape and handover, what the entry supplies, `characters.md`, the PS route,
`tab_prose.md` as the target, four things to produce. **No writing run has ever happened.** So the build
question was never "write Mode 3". It is whether the library it writes from can answer.

## THE EIGHT UPLOADS ARE IN ORDER

`system_prompt_v2.md` names exactly eight knowledge files; all eight exist; each is named both in the
file list and at a read step. The retired failure file is referenced nowhere. **Not verified from here:
what the Claude.ai project itself holds** — only the folder the prompt points at was checked. Ask Abhi.

## THE PROSE LAYER IS CLEAN — verified for the first time

All twelve openings checked fragment by fragment against `script_cache/`: **66 of 66 prose fragments
verbatim**. No fabrication. The thirteenth case, RCPI2246, has one stage-direction line and says in its
own entry that it hands over at 0.3% with "no opening of its own to learn from."

## COVERAGE — the number that blocks the run

The router can name **14 arcs**. Against the rosters in `winner_templates.md`:
**5 arcs have a verified member** (ROF-A, ROF-D ×2, ROF-E, FITP-T1, FITP-T4) · **1 declares itself
unusable** (ROF-C) · **2 have an untested label** (ROF-G, FITP-T2) · **2 entries belong to no arc**
(RCPI3294 removed from both ROF-F halves; MCPI1032 absent from inventory) · **1 is unreachable**
(RCPI5761, and no submission routes to T5) · **6 arcs have no opening at all** (ROF-B, ROF-F1, ROF-F2,
FITP-T3, FITP-V1, FITP-V2).

**For 9 of 14 arcs a writer would get prose modelled on nothing, on another arc's script, or on an entry
that says it has nothing to teach.**

## THREE OF THE FIVE WERE DELIBERATE

`data/incoming_scripts/README.md` records RCPI2488 and MCPI1032 as "scaled — never read / not in our
data" and RCPI3931 as "your pick over RCPI3963", and the openings file's header states the rule:
a script that scaled in production was preferred over a cheaper one that only tested well. **So those
three are deliberate choices whose SHAPE LABELS no beat table has ever tested** — none of the three has
one. The consequence is what is recorded, not the choice. RCPI3294 is the one plain error.

## WHERE THE RECORD LIVES

`data/CHANGELOG.md` [2026-09-19c] · `beat_evaluator/model/architecture.md` (new "Phase 5 — build state"
block at the end, which also supersedes Phase 5 steps 9 and 11: they assume live Drive fetch, and the
live tool cannot reach Drive). **Nothing was written into `winning_openings.md`** — a knowledge file
states its subject, never its own edit history. See [[feedback-no-edit-history-in-knowledge]].

## NEXT SESSION — in this order

1. **Repair `winning_openings.md`.** ROF-F1 (RCPI5956, RCPI6370), ROF-F2 (RCPI6088, RCPI6975, RCPI6390),
   ROF-G (RCPI2470, RCPI3256), FITP-T2 (RCPI3963, RCPI4013, RCPI4093) and FITP-T3 (RCPI4397, RCPI4907,
   RCPI5030) can all be supplied from members already in the corpus with beat tables. Decide separately
   what to do with RCPI2488 / RCPI3931 / MCPI1032 — they scaled, which is why Abhi chose them; the
   options are to place them by reading their beats, or to keep them unlabelled.
2. **ROF-B, FITP-V1, FITP-V2 are judgements, not gaps.** ROF-B's winners run 0.1–0.5% of the script as
   story; V1 and V2 rest on one script each and are observed variants, not templates.
3. **Then run the writing mode** on an arc that has a verified opening.
4. Carried: the real-writer gate (open since 2026-09-13) · the writer's line finding from 19b
   (RCPI3223 b8/b19 verbatim) still to be taken to the writer · ROF-F1's four faults with no remedy ·
   JUN251355 at $2.87 belongs to no arc · `check_output.py` points at the shelved knowledge base ·
   `tool/restore_2026_08_13/README.md` is stale and `mode3_readfile_test.md` predates the section it
   tests for.
