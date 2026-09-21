---
name: session-state-2026-08-19b
description: "CURRENT. Session 14: gate verdicts -> three finding registers, no-match routes carried into prompt, check_output.py (first harness reading a run's output). Three of my diagnoses retracted, all caught by Abhi. Nothing committed is run-verified."
metadata: 
  node_type: memory
  type: project
  originSessionId: 6ab2c55b-6635-433d-8a0b-a69ef6fdd23f
  modified: 2026-08-19T11:44:27.198Z
---

# Session state — 2026-08-19 (session 14)

Beat Evaluator session. Six commits. No pair analysis, no extraction. Two live runs of the tool were read and checked against the corpus.

## THE ONE THING THE NEXT SESSION MUST KNOW

**Nothing committed this session has been verified against a run.** The prompt went 766 → 884 lines across four commits, all reasoned, none tested.

**First actions, in order:**
1. Paste `beat_evaluator/tool/system_prompt.md` (884 lines) into Claude.ai Project Instructions
2. Replace **all 15** files from `beat_evaluator/model/knowledge_base/` — `rof_merge_targets.md` changed this session, and the project's actual state cannot be verified from the repo
3. Run the fixture `beat_evaluator/tool/test_inputs/rof_13beat_dream_prophecy.md` in a **FRESH conversation**
4. Check the output with `python3 beat_evaluator/tool/check_output.py <run.txt> --submission beat_evaluator/tool/test_inputs/rof_13beat_dream_prophecy.md`

**Do not evaluate the run by reading it.** That is how three wrong diagnoses happened this session.

## WHAT WAS BUILT

- **THE GATE VERDICTS** (`2e868b0`) — 8 gates, each requirement (quoted) + `DELIVERED`/`NOT DELIVERED` + deciding beat. Root cause: all 25 worksheet slots ask the tool to QUOTE what the corpus requires; **none asks whether the arc delivers it**.
- **THE THREE FINDING REGISTERS** (`1966b7e`) — merge gates · stage signatures · PS rules. Replaced my own too-narrow rule that made merge gates the only finding source. Plus THE PASS RULE: all three registers clean, and `PASS` + a fix may never co-occur.
- **THE THREE NO-MATCH ROUTES** (`74e8563`) — sub-paths A/B/C carried into the prompt with their prescribed outputs. Sub-path C (partial match) was **entirely absent** and is the case all three runs actually hit.
- **§6 EVIDENCE BLOCK + `check_output.py`** (`a8acb76`) — the first harness that reads a run's output. `NOT READ` is a blameless verdict, without which the quote rule becomes pressure to fabricate.
- **`mutation_test.py`** (`78ed77f`) — checks that verify.py's checks can fail. Built because a check looked correct and had **no teeth**.

## HARNESS STATE

| Command | Checks | State |
|---|---|---|
| `verify.py` | the rules exist in the prompt | **88/88** |
| `mutation_test.py` | those checks can actually fail | **62/62 have teeth** |
| `check_output.py` | a real run's output | **11/11 selftest** |

## THREE RETRACTIONS — read before repeating any of them

1. **"Runs are answering from the prompt, not the corpus."** Evidenced by KB filenames mentioned, then by "Viewed N files" narration. **A Claude Project retrieves knowledge files with no visible trace** — both metrics measured how chatty a run was. Unfalsifiable from a transcript. I was one step from cutting ~800 prompt lines on it; **cancelled, not deferred.**
2. **"Three runs used three different prompt versions (per-person copies)."** Wrong twice over: the evidence was a case-sensitive grep for `Gate` that missed lowercase, and as project owner Abhi's instructions are shared — there are no per-person copies.
3. **"One output contradicts itself on the gap rule."** It was three people disagreeing — Abhi PASS, Arshita FAIL, Suryansh FAIL. Rules 3 and 5 test different subjects and can legitimately split. **No prompt change made**, on Abhi's instruction.

See [[feedback-measure-before-concluding]].

## WHAT THE LIVE RUNS ESTABLISHED (verified by script, not reading)

- **Fabrication class is gone.** No invented figures, codes, or attributed corpus text in runs 2 and 3. Run 1's `$9.40–$12.37` band was constructed — `RCPI2201` is `$8.26` in the corpus.
- **Three people, one prompt, three PS labels.** All three agreed on substance (FAIL, PS opens from outside, merge ROF-D/E). The **route** was decided silently each time.
- **Memory contamination varies per person** (9/14/1 references). One run cited a "grand hall" absent from the submission. **Runs after the first are primed** — hence the fresh-conversation rule.

## SETTLED, DO NOT REOPEN

- **ROF needs no residual PS cluster.** All 59 ROF PS scripts fit one of seven clusters. The 6 extracted-but-unclustered scripts are `mating_ball` (5) and `extended_rof` (1) — out of scope. An RW8 would have **zero members**. The no-match rules were never base-specific; ROF has always had them.
- **Prompt size is not the problem.** Verbatim corpus overlap is 1.6%. The shrink-the-prompt plan is cancelled.
- **KNOWN_ISSUES sweeps** — still abandoned (last session's decision), now recorded in `PENDING_WORK.md` under a CLOSED heading.

## OPEN, HONESTLY

- **The translation layer is unverifiable.** We can prove a fix quotes the corpus. We cannot prove the plain-English sentence is faithful to it. Every remaining defect has lived here.
- **8 of 13 ROF `TEMPLATE NOTE` fields are degraded.** Where they are good the tool barely composes; where degraded it invents wording. Filling those 8 would shrink the risky layer more than any prompt rule.
- **One candidate prompt defect, deliberately not fixed (n=1).** The PS_primary bullet lists "naming Talia's power, showing mate-recognition, answering the identity mystery" — and one run enumerated exactly those three to pass the gap rule instead of asking rule 5's actual question. If a second run does the same, the fix is a one-clause change. Watch, do not pre-fix.
- **Signal 2 on ROF-D/E cannot be settled from a beat summary** — needs the prose. Ask the writer.

## REFERENCE

- Routing map artifact (what the tool reads, when): https://claude.ai/code/artifact/04ef3d44-ee0b-40ac-bf72-c1cd942516da

Related: [[session-state-2026-08-19]], [[feedback-verify-before-claiming]], [[feedback-tool-output-for-writers]]
