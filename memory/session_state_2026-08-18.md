---
name: session-state-2026-08-18
description: Output architecture rework complete (commit 54a89d0). Tool found NOT REPRODUCIBLE — 3 root causes fixed. All R1-R6 + 8 new issues resolved. system_prompt.md STILL not in Claude.ai Project Instructions; reproducibility re-test NOT yet run.
metadata: 
  node_type: memory
  type: project
  originSessionId: 7f6a5564-5750-4891-956e-157c589d3e22
  modified: 2026-08-18T08:42:39.070Z
---

## What was done this session

Beat Evaluator session. No pair analysis, no extraction. One large evidence-grounded rework.

**Method:** Abhi supplied 8 Google Docs of real tool output (3 distinct submissions). One 8-beat cold-start ROF submission had been run **5 separate times** — that made a comparison possible that no single output could reveal. Full synthesis published as artifact "Five Runs, Five Answers".

**Critical finding — the tool was not reproducible.** Five runs, same 8 beats:
- Beat 2: run 1 said *cut it*, runs 2/3/4 said *amplify it*, run 5 said clean. Same merge point (ROF-A). Opposite instructions.
- Opening stage: 2 PASS, 3 FAIL. Template: 5 different answers. Failure match: novel / "CONFIRMED" / theoretical / theoretical / never reached.

**Three root causes, all fixed (commit `54a89d0`):**
1. **Duplicate merge point detection** — system_prompt.md had TWO: R1 (menu + confirm, added `f1f0b55`) and a second auto-detect inside Sub-step 2A that said "run this FIRST" and never asked. `f1f0b55` added R1 but never removed the old block. Deleted; R1 is now the single source with a hard gate.
2. **Pipeline order changed the diagnosis** — runs that marked beats clean before the boundary checks reached "Opening: PASS", making the correct diagnosis unreachable. Fixed by explicit order discipline: beats → boundaries → pattern → verdict → suggestions → table.
3. **Fix scope was never defined** — old rule let a matched signature override the 2A reading; one run followed it, one overrode it. I initially recommended "reasoning wins" and **withdrew it** on re-reading: in the disputed case the signature was right. Real defect was conflating symptom spread with change count. New rule: **fix scope counts the beats the writer must CHANGE, never the beats displaying the symptom.**

**Output reordered to six sections:** §0 Before we start → §1 Confirm merge point → §2 The verdict → §3 What to fix → §4 Beat table → §5 Why. Verdict and fixes precede evidence. Table sits below the fixes.

**Other changes:** beat table restored to 5 columns (the 6th was drift against Locked Decision #7, producing 600–700 word cells); suggestion scope added (Beat/Pattern/Stage, Pattern writes one suggestion + conversion list); six-part suggestion → four parts with a 5-field constraint block (delivers depth without breaking the no-new-beat-content rule); PS section rebuilt (one rubric, a verdict, losing PS quoted and led with, and a fix — previously it had none of these); "what's working" mandatory on failing arcs; fixes ordered by dependency with Decision/One beat/Rebuild effort tags; writer-facing language ban list; CONFIDENCE RULE; thread counts must be real numbers with a legend; script codes kept but paired with a reason to read them.

**All 6 original rework issues resolved + 8 new (R-NEW-1..8).** R5 was *overturned* — the tracker had recommended removing the ask behaviour; corpus evidence proved always-confirm is correct. R6 resolved as a Class A structural flag ("Incomplete arc submission") rather than a new failure signature — no KB file changes needed.

## What next session should do FIRST

1. Read this session state.
2. **Update Claude.ai Project Instructions** with `beat_evaluator/tool/system_prompt.md`. It now carries THREE sessions of change not yet in production: R2/R3 decoupling (`3fb892e`), R1 menu (`f1f0b55`), and this rework (`54a89d0`).
3. **Run the reproducibility acceptance test — this is the gate for session 12's work and it has NOT been run.** Submit one identical set of beats three times in fresh chats and confirm the diagnoses match on: beats flagged, stage pass/fail, template match, failure match, fix scope. If they diverge, the root causes were incomplete.
4. Only after 3 passes: test the new §0–§5 output format with a real writer submission and check for reading fatigue.

## Current file state

- `beat_evaluator/tool/system_prompt.md` — 448 lines (was 374). Substantially rewritten. **NOT in Claude.ai Project Instructions.**
- `beat_evaluator/tool/rework_tracker.md` — 170 lines. R1–R6 resolved, R-NEW-1..8 added and resolved.
- `beat_evaluator/model/architecture.md` — Sections 4A–4E revised, **Locked Decision #20** added, 5C fix-scope override rule superseded.
- `beat_evaluator/model/knowledge_base/` — 13 files, **unchanged** this session.
- `data/CHANGELOG.md` — session 12 entry committed.

## Inventory (unchanged from session 11)

beat_tables 128 | Done in inventory 128 | no mismatches.
284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 20 Done — Pair variants. Total 585.

## Reference

Artifact — "Five Runs, Five Answers": https://claude.ai/code/artifact/1c79c8b6-ac73-4805-8b88-0106ae407b2c
Contains the 5-run comparison matrix, the verbatim contradictory quotes, and the full proposed format with worked examples. See [[feedback-tool-output-for-writers]].
