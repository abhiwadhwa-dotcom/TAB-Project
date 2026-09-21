---
name: session-state-2026-09-19
description: "CURRENT. system_prompt_v2.md — three of eight knowledge files were doing no work and four output fields asked for findings from tests that no longer run. relationships.md now read per-arc and reported in a named field. I added 22 prohibitions while auditing for exactly that, and Abhi caught it. Nothing run-verified."
metadata:
  node_type: memory
  type: project
  originSessionId: faeb5ad0-a59d-47e3-b0b6-0166bde57d2f
  modified: 2026-09-19T08:54:04.923Z
---

# Session state — 2026-09-19 (Beat Evaluator)

## What changed, in one line

**A candidate prompt, `system_prompt_v2.md`, in which every one of the eight knowledge files has a
place it is read and a place its product lands in the output.** Continues
[[session-state-2026-09-15b]], which built the eight-file set but wired only five of them.

## THE QUESTION THAT STARTED IT

Abhi had run two Q1s and got a relationship read on one and not the other. He asked what
`relationships.md` is for and whether it reaches the writer. Counting every file reference by zone of
the prompt:

- **`relationships.md` (450 KB)** — named in the file list and in one sentence saying to read it, with
  nothing saying what to take from it. **Before this session it was in the file list alone** — the
  largest per-arc file after the templates, uploaded and never reached.
- **`tab_prose.md`** — named once, in the file list, with its job stated inside its own description.
- **The OUTPUT FORMAT named no file at all**, across six sections and a hundred lines.

**That is the whole explanation for the inconsistent output.** The four relationship checks ran and had
nowhere to land, so whether they reached the writer depended on whether the model volunteered them.
A missing output slot, exactly like the four things removed on 2026-09-10.

## THE FIX, AND WHY IT IS PER-ARC

The four relationship checks were reading `characters.md` — the general rules for the whole show. **The
arcs do not share one arrangement.** In ROF-A the rival never touches the heroine; in ROF-F1 her hand
never lands on the page. So "is the Alpha promised to the woman who holds power over Talia" is simply
wrong for ROF-A, and **a general rule run against an arc that withholds that leg manufactures a fault**
— the same class of error as ROF-F's fault list being handed to the wrong half. The checks now read the
named arc's own section, report which legs the arc runs and which it withholds, and land in a named
field in PART 4. **Output stays at six sections.**

**`tab_prose.md` cannot be a check** — its own first line says six habits measured in the winning
openings, no losing comparison. A habit winners have says nothing about whether a loser lacks it.
Grading against it would repeat the promotional-spot mistake exactly. Wired into the writing mode only.

## FOUR DEAD OUTPUT FIELDS REMOVED

Fields that asked for findings from tests that no longer exist: "PS fixes — for each failed rule from
PART 1" (Step 1 has zero rules); the independent-diagnosis rule citing a spot failure; PART 5 renaming
the winner template twice over; and **PART 3's demand for "one failing script from the knowledge base"
for every flagged beat — impossible for five of fifteen arcs**, so the tool had to invent one or borrow
a neighbour's. That is the defect the 15 September rework removed at source.

## THEN I DID THE THING I WAS AUDITING FOR

Abhi asked me to check. Counting negative instructions: **the live prompt carries 103; my first v2
carried 122. I had added 22** while rewriting the file to cure that disease. Six passages rewritten as
descriptions of what to produce. **I had also put story content in the prompt** — ROF-A's omega
collective and ROF-F1's ring-shaped bruise, as illustrations — which the standing rule forbids because
anything named in the prompt comes back out in the output.

A full pass over every negative then found four genuine duplications, the worst being the
spot-is-not-graded point made in **four separate places**. Most negatives were kept: the four
definitions of what forward-lean is not ARE the reference the tool classifies against. **Final: 96
against the live prompt's 103** (counted as instructions carrying a negative, one per instruction — the
word-occurrence grep reads 57 against 62, same direction, different scale), while carrying two jobs the live prompt does not have.

## ONE REAL DIRECTION ERROR, FOUND BY COUNTING LABELS PER ARC

The stage checks assume every arc has an "Opening Stage:" section. Measured: all 8 ROF arcs do, all 5
FITP templates do, and **FITP-V1 and FITP-V2 have neither that nor a merge-target entry** — they are
single scripts. An arc routed to a variant sent the tool looking for something absent. The cold-start
instruction already handled both by name; the stage checks did not. One sentence added.

## A CHECKER WAS CONSIDERED AND DECLINED

Abhi asked whether a final agent should verify every file was referred to and every analysis appears in
the output. **Not built.** It would catch only a model ignoring a clear instruction — a failure with no
evidence behind it here, where every output problem traced to the prompt. Three harnesses already exist
and the line that follows them in this record is "nothing committed is run-verified." Run the prompt
first; build the instrument when there is a failure to aim it at. **Noted for whoever picks it up:
`check_output.py` points at `model/knowledge_base`, the shelved sixteen-file architecture, rather than
the live eight — a real defect, deliberately left.**

## THE LIVE TOOL — UNCHANGED

**`system_prompt_sandbox_mode3.md` (429 lines) is still the live prompt and was not touched this
session.** `system_prompt_v2.md` (447 lines) is a candidate sitting beside it. **Neither has been run
against a submission on the current routing.** The eight upload files are unchanged from 15 September.

## NEXT SESSION — in this order

1. **RUN THE TOOL.** Unchanged from last session and now two sessions old. Run the live prompt on a
   submission, then v2 on the same submission, and compare. Everything else waits behind this.
2. **Decide v2 against live on evidence from that run**, not on the audit. The audit says v2 is better
   specified; only a run says it produces better output.
3. **The real-writer gate.** Open since 2026-09-13.
4. Carried from [[session-state-2026-09-15b]] and still open: ROF-F1's four faults with a diagnosis and
   no remedy · ROF-F2 has no tested loss · ROF-F1's per-fault winner tallies are mixture counts ·
   FITP-T5's four re-placements need confirming · JUN251355 at $2.87 belongs to no arc.
5. `check_output.py` points at the shelved knowledge base — fix or retire it.

## Close checks

git clean · 136 beat tables / 128 Done, the 8 extra are the known test submissions (ARSHITA01,
SHLOK01–05, TESTREBUILD, TESTSUB01), nothing Done without a table · inventory unchanged at 284 Pending
/ 158 SKIP Other IP / 59 Done Loser / 53 Done Winner / 15 SKIP Short / 16 pair entries.

## Method note worth keeping

**Counting is what found all three defects.** Three files with no job, four dead fields, and my own 22
added prohibitions were each found by counting occurrences per zone of the file — not by reading it
through. Reading a 429-line prompt end to end does not reveal that a file is named once in a list and
nowhere else; a count does it in a second. Same for the FITP-V1/V2 gap, found by counting stage labels
per arc. See [[feedback-no-prohibitions-in-format]] for the count as a standing health metric.
