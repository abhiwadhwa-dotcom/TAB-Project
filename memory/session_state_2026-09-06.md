---
name: session-state-2026-09-06
description: "CURRENT. The tool was REBUILT AS A LOOKUP and RUNS END TO END — kb.py + pick.py + write.py. Root cause of years of failure found: 2.13 MB of KB was handed over whole. Routing recalibrated 41%→60%. Three of four questions verified good; the FAILURE step is measured unfit for writers and two fixes for it are already dead."
metadata: 
  node_type: memory
  type: project
  originSessionId: d017cc17-b888-4181-ae7c-56a0b5d19e4a
  modified: 2026-09-06T04:59:11.328Z
---

# Session state — 2026-09-06

Beat Evaluator. **The tool now runs end to end and produces a writer brief.** Everything below
is measured; nothing is asserted from reading.

## THE DIAGNOSIS THAT CHANGED THE BUILD

Abhi: *"we have everything but we are not able to build."* Cause found and measured: **the whole
2.13 MB knowledge base — about 510,000 tokens — was being handed over in one go, and the model was
asked to find the right paragraph AND write the answer.** That is the source of the generic output,
the same finding on unrelated arcs, and wrong entries cited.

**Fix: never put the knowledge base in the prompt. Put an index in, look up the 3–4 entries the
diagnosis names, hand over only those.** One complete brief = 39,632 chars against 2,039,738 — **51x
smaller**. Explicitly **not a Claude Project**: a Project can only attach every file at once and
cannot look one entry up, which is the exact mismatch.

## BUILT, COMMITTED, RUNNING

`tool/kb.py` — index + whole-field fetch · `tool/pick.py` — four independent questions ·
`tool/write.py` — the brief · on top of the existing router. First full run on RCPI3251: **arc D
correct, handover Towel Delivery correct (quoted from beat 13), hook correctly reported absent.**
Brief published at https://claude.ai/code/artifact/1dccc6ea-5f1b-4010-8fe3-c313e769afba

**The four questions run INDEPENDENTLY.** The old design chained them — an arc looked up only if the
beats passed, a failure only if they did not — so a writer whose arc was broken was never told what
they had been *reaching for*. Supported by the corpus itself: **15 of 26 TEMPLATE NOTE fields say the
losing script was ATTEMPTING a named winner arc.** A loser is a winner shape executed wrong.

## NO PARTIAL CONTEXT — and my first claim of it was FALSE

`kb.fetch` returns a field whole or not at all, verifies it verbatim, logs every read. I reported
"0 chars unreachable" and **that was wrong** — the check excused any gap that *contained* a heading.
Fixed, it reported **91,219 unreachable characters**: every arc writes CHARACTER ARC / LISTENER ARC
**once per stage** and only the first was indexed; FITP stage headings carry a bracketed description
so no stage was detected in that file at all; and a seventh heading shape (`(1) WHAT THE WRITER
DOES:`, 68 instances). **Seven heading shapes exist, not four.** Now genuinely 0, asserted every run.

## ROUTING — MEASURED FOR THE FIRST TIME, AND THE INSTRUMENT WAS INVERTED

On 58 known scripts: **24 correct (41%)**, 11 confidently wrong, 16 dead-ends. **The four questions
weighted 3 and given elimination power were the four carrying the LEAST information.** `beat1_pov`
carries 12% in ROF, caused 58 of the eliminations, and is **wrong about the shape it defines** —
Damon at beat 1 is true for 2 of 6 in ROF and 0 of 3 in FITP. `q1_story_content` carries **zero** in
FITP and could still eliminate.

`router/calibrate_questions.py` now derives weights from measured information and lets a question
eliminate only if informative AND near-unanimous in its own scripts — **not one of the nine passes**,
so elimination is off. **41% → 60% correct**, confidently wrong 11 → 4, dead-ends 16 → 4, true shape
in the top two **79%**. Profile repair alone gave only 41% → 43%.

**Abhi's correction tested and part-confirmed:** beat 1 should not decide — right; but measuring the
same thing across every beat was **no better (20% vs 21%)**. POV does not separate ROF shapes at all
(six of seven open on Talia). **What separates them is what the arc DOES** — what the first beat
performs, how she reaches the handover (~36% each).

## THE FAILURE STEP IS NOT FIT FOR A WRITER — and two fixes are already dead

8 winners + 8 losers, read twice: **losers caught 16/16 with the corpus's own pattern among the
findings every time**, but **a failure fired on 11 of 16 winner readings (69%)**, and **only 4 of 12
scripts gave the same finding count on a re-read.**

- **One pattern per call** — tested, exactly as unstable. Batching was never the cause.
- **Three reads, keep unanimous** — tested, **made it worse**: winners 69%→62% but losers 100%→75%
  and right-pattern 16/16 → 6/8, with two losers returning nothing. **Reverted to one read.**

**What that proves:** a clean signal would have survived repetition. It did not, so **the signal
itself is weak** — the judgements are near coin-flips and no repetition rescues them. Both dead ends
are recorded at `FAILURE_REPEATS` in `pick.py` so nobody rebuilds them.

**RUNNING AT SESSION END: `tool/pattern_audit.py`** — the per-pattern version of what fixed routing.
For each of the 28 patterns: fire rate on winners, on losers, and **on its own recorded scripts**. A
pattern that misses its own scripts has a broken test. Read `pattern_audit_result.json` first.

## NO DETERMINISM CONTROL — `seed` IS THE TRAP

`temperature` and `top_p` are rejected with a 400. **`seed` is ACCEPTED AND IGNORED** — same prompt,
same seed, two different answers. Code setting a seed reads as reproducible and is not. `llm.ask`
now raises on it, and rejects unknown kwargs rather than dropping them silently.

## A FINDING WITHDRAWN

I reported the tool fabricated 2 of 15 quotes. **That was my checker's bug** — it stripped punctuation
to spaces without collapsing them, so a quote containing a comma could never match. Real evidence was
being discarded as invented, and it is why the handover kept reporting "no match" having already
quoted the right beat. Fixed; **the fabrication rate must be re-measured before it is cited again.**

## FOUR PRE-EXISTING BUGS THAT HAD NEVER FIRED BECAUSE THE TOOL HAD NEVER BEEN RUN

`classify.py` tripped its own blindness check on **every** real submission (the beat header names the
script). A 1,500-token allowance returned an EMPTY completion with `finish_reason=length` — the reader
spends its allowance reasoning before writing, so refusal and "never got to speak" look identical.
The handover question asked whether the handover scene was *present* in the beats — it never is.
`Base` in the PS field means no hook was used and was being tested as hook text.

## PROCESS

**Asked to WRITE DOWN four agreed pointers, I wrote them into the live tool files.** Reverted; they
live in `model/stage_division_proposal.md` with a closing log, all four still open. **Agreement in
conversation is not approval to edit a live file** — [[feedback-discuss-one-at-a-time]].

**Stage division measured, not applied.** Abhi proposed 25/75/95. Against each shape's own signal on
50 scripts: the opening ends at a **median 70%** of the plan, a 25% cut lands within one beat on 8 of
50, and the best possible single cut (87%) reaches only 20 of 50. **The stages are not thirds** —
~70% / ~22% / ~8%. But **ROF's last upstream boundary yields to a count: 94% lands within one beat on
28 of 29.** In `router/boundary_position_test.py`.

## NEXT SESSION, IN ORDER

1. **Read `pattern_audit_result.json`** — it decides whether the failure step is salvageable.
2. Retire or down-weight the patterns that fire on winners; a pattern missing its own scripts is broken.
3. Re-measure the fabrication rate with the fixed checker.
4. The four pointers in `stage_division_proposal.md` are still open and unapplied.
5. `NOVEL_THRESHOLD` in `router/route.py` is still uncalibrated.

Related: [[session-state-2026-09-04]], [[feedback-discuss-one-at-a-time]],
[[feedback-explain-in-plain-language]], [[feedback-measure-before-concluding]],
[[feedback-verify-before-claiming]], [[feedback-full-reads-no-sampling]],
[[user-background-tool-build]]
