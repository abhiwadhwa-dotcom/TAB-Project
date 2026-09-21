---
name: session-state-2026-08-19
description: "CURRENT. KB repaired to 15 files, prompt rebuilt on field binding (55/55), verify.py harness built (50/50), first live run exposed 5 defects incl. fixes being composed not delivered. Tool NEVER RUN with current prompt."
metadata:
  type: project
---

# Session state — 2026-08-19 (session 13, spans 08-18 → 08-19)

Beat Evaluator session. Nine commits. Began as a knowledge base audit, ended with the tool's deepest architectural defect found and fixed. No pair analysis, no extraction.

## THE ONE THING THE NEXT SESSION MUST KNOW

**The tool has never been run with the current prompt.** Every change from `ad2d490` onward is unverified against real output. Do not treat any of it as working.

**First actions, in order:**
1. Upload all 15 files from `beat_evaluator/model/knowledge_base/` — replace the whole set, several changed
2. Paste `beat_evaluator/tool/system_prompt.md` into Claude.ai Project Instructions (was 6 sessions behind; the one live run this session confirmed the *previous* version had landed)
3. Re-run the same 13-beat ROF submission **three times** (beats are in the 2026-08-19 conversation; dream-prophecy PS, merge ROF-D/E)

**What to look for in those runs — in priority order:**
- Do the three runs **agree**? (reproducibility, still never tested)
- Do fixes contain the **corpus's own phrasing** and point at **single beats**? (the `61a1153` change — most likely to show visibly)
- Is there a **fabricated CPI band**? Should be gone.
- Does it still say **FAIL**? Correct answer for this arc is roughly: 2 PS line-fixes + 1 Q1 fix at beat 11.

## STATE OF THE FILES

- **Knowledge base: 15 files** (`beat_evaluator/model/knowledge_base/`). `base_verbatim_extracts.md` and `ps_q1_mapping.md` were both historically outside the upload set — both now in.
- **`system_prompt.md`: ~740 lines.** Field binding (55/55 fields named), 25-slot extraction worksheet, six precedence rules, THE CPI RULE, THE ZERO-FINDING PATH, corpus-delivery rule for fixes.
- **`beat_evaluator/tool/verify.py`: NEW. 50/50 passing.** Run it before stating anything about completeness: `python3 beat_evaluator/tool/verify.py`
- **`KNOWN_ISSUES.md`: reliability measured and low** — 1 of 5 sampled items survived. Marked a smoke detector, not a work list. **Decision: no further sweeps.** Do not reopen this.
- Inventory clean: beat_tables 128/128 matched, statuses consistent.

## THE FIVE DEFECTS FROM THE LIVE RUN (all fixed, none verified)

1. **Fabricated CPI band** — claimed 5 scripts at $9.40–$12.37; actual $8.26–$10.29 with 3 below the floor. Cause was a self-contradiction in the prompt. → THE CPI RULE
2. **Attribution failure** — quoted base text back as the writer's own beat, then diagnosed them for it → attribution guard
3. **PS non-match read as failure** — force-matched a signature it had rejected twice; told the writer to cut the one image making their PS work → non-match guard. *Mirror image of the Mate bug.*
4. **No PASS path** — "no fixes needed" appeared zero times in 700+ lines, so the tool must produce fixes and generates them when the corpus is silent → THE ZERO-FINDING PATH
5. **Fixes composed, not delivered** — the deepest one. Field binding made the tool *read* fields; nothing made it *use* their content. → four-step corpus delivery + anti-paraphrase test

## STANDING RULE ESTABLISHED

**Verify before claiming.** No completeness claim without `verify.py` output. Four claims this session were wrong, all caught by Abhi, none by me — the pattern was measuring against something I generated. New defect class → new check, not a paragraph. See [[feedback-verify-before-claiming]] and [[feedback-findings-before-validation]].

## OPEN, DELIBERATELY NOT DONE

- Q1 evaluation has no step forcing `THE DIAGNOSTIC TEST` to be run and its result reported — it was skipped in the live run and Signal 2's unconditional failure was missed
- Nothing stops a finding surfaced in reasoning from vanishing before output (happened twice in one run)
- `KNOWN_ISSUES` severity-2/3 items and five unswept files — deliberately abandoned, not pending
- `rof_merge_targets.md` carries a stale PS-library ToC from the 2026-08-14 split (harmless)

Related: [[session-state-2026-08-18]], [[feedback-tool-output-for-writers]]
