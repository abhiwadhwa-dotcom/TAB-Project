---
name: session-state-2026-09-19b
description: "CURRENT. The tool was RUN, twice, on a real submission — first time in three sessions. Run 1's headline was an artefact of the submission format. The real yield: the writer's central line is verbatim from two losing scripts. Fix 2 never fired; instructions waiting for the tool to admit a negative state get walked around."
metadata: 
  node_type: memory
  type: project
  modified: 2026-09-19T10:03:06.971Z
  originSessionId: 3a8a086c-d902-4072-b675-29b58095670b
---

# Session state — 2026-09-19b (Beat Evaluator)

## What changed, in one line

**The tool was run — twice, on a real submission — for the first time in three sessions**, which is what
every session state since [[session-state-2026-09-13]] has said to do first. Nothing was merged and no
prompt was made final.

## THE SUBMISSION

`IU577_Burning Q1 Experiment - V2`, a rework of RCPI1219's Q1, declared base Mating Ball (→ FITP).
**Run 1 was `system_prompt_v2.md`. Run 2 was a two-fix candidate built from mode3.** I had this the
wrong way round for most of the session; Abhi corrected it, and the outputs prove it twice — run 1 carries
a section headed "The arrangement between the people" (v2's field, absent from mode3) and puts the winner
before the loser in Part 6 (v2's ordering; mode3 asks for the failing script first, which run 2 does).

## RUN 1 (v2): THE HEADLINE WAS AN ARTEFACT OF THE SUBMISSION FORMAT

It reported *"no handover — this is a self-contained promotional trailer, not a Q1"* and called the
Pocket FM close *"a promotional CTA for a different show entirely."* **The Alpha's Bride IS the show**,
and that close ends **63 of the 84 scripts in `script_cache/`**. The document is a Q1 on its own; its own
production note says the base is a separate file.

Root cause, in the prompt: line 26 admits a written Q1 ending where the base takes over, and **line 49
then asserts the base text IS present in a written submission, and supersedes the other way of finding
the handover**. The pass/fail gate reads the handover beat — so the output said the gate *"cannot even be
run"* and failed the script anyway.

## THE TWO FIXES, AND WHAT THEY DID

`system_prompt_mode3_twofix.md` (commit 4d4ccef) — the live prompt plus exactly two passages, so a
re-run isolates them. **Fix 1 worked:** the different-show error is gone and the gate ran (beat 12 read as
the would-be handover). **Fix 2 never fired.** Its trigger is *"where 2A named no arc"*, and the tool
**invented a family name — "the pyre / death-vision arc" — rather than admit no match**, so the branch
stood down and it read faults from another arc's list anyway.

**Still broken after fix 1:** the header says "Handover — None" while the body grades beat 12. This shape
has no winners, so there is no recorded handover for the new lookup to return.

## THE FINDING WORTH KEEPING — NOT A PROMPT CHANGE

Run 2 found **RCPI3223**, which run 1 missed entirely. The submission's vision line — *"Daughter of the
Moon. Burn for me. Like I burn for you"* — is **verbatim in the corpus at RCPI3223 b8/b19, and
near-verbatim at RCPI3381 b7 ("As I burn for you")**. Both losers. Five occurrences across
`winner_templates.md`. A writer's central beat is a line two losing scripts already used. **Take this to
the writer.**

## THE CORPUS LAYER IS CLEAN — verified for the first time

Every code cited in both runs exists in `inventory.json` with the label the output gave it (losers:
RCPI3449, RCPI3381, RCPI3223, RCPI6786; winners: RCPI4093, RCPI3963, RCPI5956, RCPI2122, RCPI4488).
Every verbatim quote is in the knowledge files. Every fault count is exact. No fabrication in either run.
This layer had never been checked before — see [[feedback-verify-before-claiming]].

## TWO THINGS STILL OPEN FROM THE RUNS

- **Cross-base evidence.** Run 2 graded a Mating Ball (→FITP) submission with three of four principal
  citations being ROF scripts. The match is sound (RCPI3223 really is the twin); the question is whether
  a ROF script's requirements should grade a FITP submission. Same mechanism as ROF-F's fault list going
  to the wrong half, one level up. See [[feedback-body-not-handover-decides-arc]].
- **Invented arc names.** The tool names something outside the corpus rather than saying no match.

## THE LESSON ABHI DREW, AND IT IS RIGHT

**An instruction that waits for the tool to admit a negative state gets walked around by the tool naming
something.** True of my new gate AND of the existing *"where the named arc has no tested loss — ROF-B,
ROF-F2 and ROF-G"* line: both would have stood down this morning. So restoring that line into v2 would
add a line and protect nothing. **Stop adding lines; run what exists.** The merged prompt was proposed and
declined.

## v2 vs mode3 — MEASURED

**14 differing places, 14 lines removed, 32 added.** v2 adds the two halves `relationships.md` was
missing (a read step at the named arc's own section, and a PART 4 output field called *"the arrangement
between the people"*) and wires `tab_prose.md` into the writing mode; it removes four output demands that
cannot be answered. **Correction to [[session-state-2026-09-19]]: that session's de-duplication removed
BOTH copies of the no-tested-loss line, not one — v2 has zero, mode3 has one.** v2 also lacks the handover
fix.

**The coin-toss claim is WITHDRAWN.** The relationship section appeared in run 1 and not run 2 because run
1 was v2, which has the field, and run 2 was built on mode3, which has none — deterministic, not variance.
**v2's field is confirmed working across two runs.** Consequence: **the two fixes were built on the wrong
base file**, so `system_prompt_mode3_twofix.md` is a regression from v2 on everything v2 added.

## NEXT SESSION — in this order

1. **`system_prompt_v2.md` IS FINAL, UNCHANGED. Abhi's decision, 2026-09-19.** Its relationship field is
   confirmed working across two runs. **Three changes were offered and all three declined** — do not
   re-propose them without new evidence: the handover fix, the cross-family evidence search, and the
   arc gate. `system_prompt_mode3_twofix.md` is superseded and should not be run.
2. **Two accepted consequences of that decision**, both demonstrated in v2's own run — record them, do
   not silently re-raise them: a Q1 submitted without its base text is told it has no handover (and the
   pass/fail gate then has no beat to read); and failing-script evidence stays inside the declared
   family, so a twin filed under the other base — RCPI3223 here — is not surfaced.
3. v2's run MISSED RCPI3223, which the mode3-based run found. One run each, so not attributable.
4. **The real-writer gate.** Open since 2026-09-13.
5. Carried and still open: ROF-F1's four faults with a diagnosis and no remedy · ROF-F2 has no tested
   loss · FITP-T5's four re-placements need confirming · JUN251355 at $2.87 belongs to no arc ·
   `check_output.py` points at the shelved knowledge base.

## Close checks

git clean, nothing untracked · 136 beat tables / 128 Done, the 8 extra are the known test submissions
(ARSHITA01, SHLOK01–05, TESTREBUILD, TESTSUB01), nothing Done without a table · inventory unchanged at
284 Pending / 158 SKIP Other IP / 59 Done Loser / 53 Done Winner / 15 SKIP Short / 16 pair entries.

Three private artifact pages published this session: the two-fix prompt, the 14-difference comparison,
and v2 ready to paste.
