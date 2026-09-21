---
name: session-state-2026-09-04
description: "CURRENT. Boundary measurement RETIRED — the arc is now measured as a curve read beat by beat (locked). All 12 winner shapes rebuilt from their own scripts; 5 scripts held as unplaced. Prompt AND spec migrated, 166/166. ONE thing left: the per-beat curve is specified and NOT BUILT."
metadata:
  type: project
---

# Session state — 2026-09-04

Beat Evaluator. **The session's whole outcome is one locked decision and twelve rebuilt shapes.**
`beat_evaluator/model/PENDING_WORK.md` opens with the single remaining item — read that first.

## THE DECISION: the arc is measured as a CURVE, read beat by beat — not at three boundaries

The three stages remain as *description* for talking to a writer. They are no longer the measurement.
**This breaks the circular dependency that started the whole enquiry** — a curve needs no boundary, so
no shape is needed and nothing goes dark on a novel arc.

**Four boundary rules were tested and all four retired.** Do not reopen any of them:
- **position / proportion** (first third, "approximately beats 1-4") — retired; against a corpus of
  6 to 39 beats, median 19, that describes a 12-beat script and nothing else.
- **the listener-question rule** (from `phase1b_data_pipeline_retrospective.md`) — gave a
  **ZERO-LENGTH opening on 7 of 11** scripts of the shape it was tested on, because the deathbed
  hands the listener a question at beat 1 and they never start neutral.
- **"setup completes, motion begins"** (mine) — tested blind against a shape's own signal on all 11:
  **2 of 11 within one beat**, consistently 3-5 beats late. It finds where the *character* starts
  moving; the shape's signal marks where the *story* shifts register.
- **collapsing the twelve signals into one** — they share wording but point at different moments, and
  one shape has no Q1 content to divide. Would need ~216 template cells re-derived.

**The per-beat guard is part of the lock**, because Abhi asked directly whether this would collapse to
merge-only again: one recorded verdict per beat (listener rising/holding/falling, character register
widening/holding/narrowing, turn yes/no), **counted, run rejected if any beat is unjudged.** It cannot
fail merge-only — direction is computed from the beats, not looked up — but it *can* fail by going
vague, which is what the count stops.

## ALL TWELVE WINNER SHAPES REBUILT from their own scripts

55 scripts, every beat, all three columns, via the guarded renderer. Every shape's opening section now
says what its scripts do. **What it found, and the shapes were wrong in different ways:**
- **Three were already right** and only needed their scripts cited: ROF A, ROF B, **FITP T1 (all seven
  open on Damon cold and untouchable — the most consistent shape in either base)**.
- **FITP T3's claim was wrong for all three of its scripts.** It said Talia; all three open on Damon
  staging rigged Luna trials.
- **Five shapes contain a script with NO CHARACTER AT BEAT 1** — omniscient narration or an
  antagonist's interiority. Any claim of a single character state was false for those by construction.

**FIVE SCRIPTS HELD in `model/unplaced_scripts.md`**, removed for not running their shape's mechanism:
RCPI3411, JUN251355, RCPI2157 (ROF D, no forced errand anywhere), RCPI1835 (ROF C, **zero Damon-POV
beats across 23** against 8/8/4 in the others), RCPI3294 (ROF F, **no compulsion indicator at all**).
**CLOSED by Abhi — leave them held.** Not to be reassigned or grouped.

**Variance was kept, not removed.** RCPI6088/6975 build ROF F's compulsion from beats 10 and 13 rather
than beat 1; RCPI6390's indicator is prophecy not dream. The rule removes a MISSING mechanism, never a
late or unusual one — otherwise it strips every shape to its cleanest example, which is how a
description came to describe two scripts out of fourteen.

## TWO THINGS I GOT WRONG THAT ABHI CAUGHT BY ASKING

**"What criteria did the original stage division use?"** — I had written my own criterion when the
corpus already had one. Then I asserted twice from partial reading: first "thirds" from a single
path-expansion prompt, then "fixed beat numbers" after reading "~beats 1-4" and missing the state
criteria four lines below saying *"proportional, not absolute."*

**"What is actually broken here?"** — on MERGE POINT SCOPE. Nothing was. No failure entry organises
by merge point (all six files, zero hits); merge-dependence is already handled by the merge-targets
files; the very example I argued with is already scoped inside the kitchen entry. **Closed, and the
requirement marked SUPERSEDED at its source** in `base_scene_map.md` so it is not restarted.

## STATE OF THE INSTRUMENTS

`verify.py` **166/166** · `hand_mutations.py` **all killed** · `mutation_test.py` **69/69 have teeth**
· router selftest **0 failures**.

**The mutation tests caught what reading did not:** after migrating the prompt I would have reported
the job done; seven mutations survived or skipped and every one pointed at the spec still instructing
the old way. **Four guards in `verify.py` were retired and REPLACED BY THEIR INVERSE**, now protecting
the new rule; three obsolete mutations replaced, three dead ones retired explicitly because a SKIP
reads as a pass.

**A deletion destroyed 194 lines and was reverted.** I bounded a block by "the next top-level heading"
which sat 26,000 chars later, swallowing Sub-step 2B, Step 3 and the fix-scope derivation. Recovered
by `git checkout` only because the lock had been committed separately first. **Delete by exact start
AND end text, assert named survivors before writing, refuse on an oversized match.**

## ALSO THIS SESSION

**Three PS extractions analysed the wrong variant** (3 of 114 mismatched column AN). RCPI3388 was
PS 3, winner PS 1 — a different mechanism entirely. RCPI3798 was PS 1, winner PS 2 — PS 2 names her
and makes her consent the world-hinge. **RCPI5430's extraction was RIGHT and the CSV is wrong**
(AN says PS 9; the document has only PS1-3). Corrected, re-analysed, and the leak traced: **3 lines
in the knowledge base, not 15** — most apparent hits were other scripts legitimately sharing a hook.

**Full reads are enforced in code.** `tool/router/beatsource.py` is the only permitted path for a beat
table into a prompt; it verifies its own output and raises `PARTIAL READ`. Every read is logged to
`read_manifest.jsonl`. Abhi stopped the build to require this and **two partial reads existed in code
written that same day** — see [[feedback-full-reads-no-sampling]].

Related: [[session-state-2026-09-02]], [[feedback-full-reads-no-sampling]],
[[feedback-grep-dont-parse]], [[feedback-explain-in-plain-language]],
[[feedback-measure-before-concluding]], [[feedback-verify-before-claiming]],
[[feedback-correct-at-source]], [[feedback-no-story-criteria-in-prompt]],
[[user-background-tool-build]], [[reference-git-status-hangs]]
