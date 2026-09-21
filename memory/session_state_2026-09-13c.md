---
name: session-state-2026-09-13c
description: "CURRENT. The winner corpus read in full — relationships.md, characters.md, winning_openings.md, tab_prose.md. The failure file's root cause found: losers were compared to each other, never to the shape they aimed at."
metadata: 
  node_type: memory
  type: project
  originSessionId: fdc1c6d8-b1db-410d-bf4c-092c4dab52f2
  modified: 2026-09-13T15:46:34.793Z
---

# Session state — 2026-09-13c (Beat Evaluator)

## What changed, in one line

**All 54 winners read in full, twice.** Four new knowledge files; the upload is now **seven files**.
And the failure file's root cause is found and verified. Builds on [[session-state-2026-09-13b]].

## The upload — seven files

`winner_templates.md` (997 KB, now carries per-shape requirements + a pointer per template) ·
`failure_signatures.md` (989 KB, **known to be grouped wrong — see below**) · **`relationships.md`**
(452 KB, NEW) · **`winning_openings.md`** (131 KB, NEW) · `base_anchors.md` (24 KB) ·
`ps_q1_mapping.md` (17 KB) · **`characters.md`** (6 KB, NEW) · **`tab_prose.md`** (3 KB, NEW).
Prompt: `system_prompt_sandbox_mode3.md` (sandbox, seven files, Mode 3 + four relationship checks).

**NONE OF IT HAS BEEN UPLOADED OR RUN.** The sandbox project has not been created.

## THE METHOD — Abhi corrected me three times and was right every time

1. **Requirements are decided inside a shape, never as a global percentage.** A global average of
   twelve shapes describes none of them. "Marcy beats Talia" is 100% in ten shapes and **0%** in the
   myth-birth shape.
2. **The winner-to-loser gap does not decide what a writer must build** — prevalence in winners does.
   The gap only says which requirements get forgotten.
3. **Find the qualifications by reading; do not propose them and check.** My first pass asked seven
   Marcy questions and got Marcy-shaped answers. Its last line read as *"it does not matter whether
   Marcy is in a scene"* when the rule is **"do not draw that relationship."**

## The headline finding

**"Does the arc have the triangle" is the wrong question.** Every shape runs it differently; several
not at all. Myth-birth doesn't run it (vertical petition, Damon dispatched behind it). PS-ellipsis
runs it wholly inside the PS. FITP-T2 never closes it and each winner drops a *different* leg.
FITP-T5 builds the third leg **to fail**. Two variants have no Damon in the Q1 at all and won.

**What matters is which legs run, which are withheld, and what carries the withheld one** — a dream,
an heirloom, a dish, a prophecy, a wolf's body, or the listener alone.

**Confirmed by hand, 16/16: Talia and Damon never exchange a word inside the Q1.** The central
relationship is between the listener and a fact, not between two people.

## The failure file — root cause, verified in the pipeline

**The signatures were built by comparing losers to each other, never to the shape each was trying to
be.** `5b3_phase2_clustering.js` reads loser scripts only. Not a mistake at the time — the baseline
did not exist until today.

Everything follows: clusters span different target shapes (4 of 5 tested, one spans four); a named
fault can be true of winners too; **one mechanism under six names — the Q1 finishes something the
base needs still burning.**

**P8: all five FITP templates have ZERO stage-level wrong moves.** ROF has six each.
**A tool acting on the current file would tell writers to rebuild sound scripts** — 4 of 7 in
`power_destroyed`, 2 of 4 in `structural_constraint_early`, 2 of 8 in `ROF — altitude_collapse`.

Full working: `model/failure_file_diagnosis.md`. All 13 problems + plan: `model/failure_file_plan.md`.

## FIVE INSTRUMENT FAILURES — every one caught by a control, none by reasoning

An opening-POV classifier that **passed its control and was still wrong on four scripts**. Whole-script
comparison for duplicates (every ROF script contains the same base). A keyword test returning 21% of
winners on something the full read says never happens. A speech-proximity test giving only false
positives. A loser-to-shape parser that pulled winners in.

**Standing lesson: a control that passes rules out only the failure it tests for.** Three separate
extractor bugs also came from assuming a heading format.

## THE RULE TEST — RAN AND FINISHED. This is the session's most important result.

**580 rules tested across 6 signatures and ~30 losers. Half do not discriminate.**

| | rules | disc | partly | **NOT disc** | untested |
|---|---|---|---|---|---|
| **TOTAL** | **580** | **189** | **77** | **290** | **24** |

**290 of 580 rules are followed exactly by the losers.** True of winners, true of losers. One agent:
*"a tool grading an arc against those lists passes every script in this signature."*

**And the 189 do not survive their own scrutiny.** All 37 in one signature are n=1; 21 of 26 in
another; of 39 in a third "only five survive"; 12 of 19 in a fourth fire only because a character is
*absent*. Counting inflates further — one agent found 8 of its 14 partial rows were the same fault
scored 8 times under 8 headings.

**Honest total: ~15–20 real findings out of 580 rules.**

**EXACTLY ONE RULE REPLICATED** across two independent agents, different scripts, different
signatures: **ROF-E — do not ask the listener to pity present-day Damon.** All four oracle-shape
losers read as shared suffering where winners read as curiosity.

**Three corrections forced, one of them mine to Abhi:** RCPI6087 b14 is NOT a fault — the pilot called
it "the sharpest divergence in the five scripts" and `rel_ROF-F.md` §8 permits Marcy's interiority at
exactly that beat. Withdrawn. RCPI6372 contributes zero evidence (assigned to no shape). RCPI3562's
leg (a) is absent until b23, a fault the diagnosis named only for RCPI5954.

**WHAT IT MEANS.** The relationship rules are **sound as build requirements and weak as diagnostics** —
exactly the distinction Abhi drew earlier in the day, which I measured one half of and assumed gave me
the other. Full result: `model/sweep/RULETEST_RESULT.md`.

**CONSEQUENCE: Stage 3 of `failure_file_plan.md` must NOT proceed as written.** Regrouping the failure
file on these rules would build entries that fire on winners too.

## ABHI'S DECISION AT CLOSE

I proposed adding a reliability warning to the top of `failure_signatures.md` — that entries may group
scripts writing different stories, that matching an entry does not mean the arc is broken as described,
that half the underlying rules are also true of winners.

**Abhi declined: "instead of writing this we should solve this."** Do not add the warning. Fix the file
properly next session. A note saying a knowledge file is unreliable is a worse artefact than the file.

## NEXT SESSION — in this order

1. **FIX THE FAILURE FILE — Abhi's call, taken at close.** The test is done; the diagnosis is done;
   the plan is written. What changes from `failure_file_plan.md`: Stage 3 cannot rebuild on the
   relationship rules, because half of them pass every loser. Rebuild instead on the **~15–20 findings
   that survived the test** (listed in `RULETEST_RESULT.md`), plus whatever the other 23 signatures
   yield if tested. Start by deciding whether to test the remaining 23 first or rebuild on the six.
   **Do not add a reliability warning to the file — Abhi declined that; solve it.**
2. **Abhi creates the sandbox project** — copy of the live one, seven files, sandbox prompt. Then run
   the eight-beat naming-law plan through it. Watch: do the four relationship checks fire, does it
   use `characters.md`, and does the prose move on dialogue (draft 1 had **zero**, winners run 2–35
   per 1,000 words) and internal questions (draft 1 had **zero**, winners median 8).
3. **The data fixes** — P5 (`power_destroyed`'s disagreeing script lists), P10 (`RCPI3381` b14
   column), P13 (three unplaced winners), P9 (ROF-B's thin wrong-move set).
4. **The regrouping** (Stage 3 of the plan) — assign every loser to the shape it aimed at, by
   reading. Then fix targets, requalify non-discriminating faults, state the shared mechanism once.
5. **P8** — build FITP's five templates' stage-level wrong moves.
6. **Still unrun:** the real-writer gate. Waiting on a person, not on us.

## Method notes

- Agents: one per shape or per signature, capped at 20 tool calls, each writing to its own file and
  returning one line. Worked well across 32 agents today.
- `tools/sweep_compare.py` compares the per-shape files; `tools/prose_scan.py` measures any draft
  against the winners. Both read their baseline live, so they update themselves.
- `model/sweep/_shape_summary.md` (3 KB) is the cheap shape-identification aid for agents.
- Drive: a link-shareable doc can be pulled with
  `curl -L "https://docs.google.com/document/d/<ID>/export?format=txt"` at zero context cost.

Commits: `0bcf8be` `93419c9` `06ac4ae` `db397dc` `f0b3287` `1a6ef53` `40093b7` `c24bbaa` + CHANGELOG
`[2026-09-13c]`.
