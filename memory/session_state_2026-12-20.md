---
name: session-state-2026-12-20
description: "CURRENT. Both tools' build processes saved show-agnostic (pipeline/beat_evaluator, pipeline/ideas_tool, /build-show command, shared library). BOAD arcs in the standard layout with checklists + illustrative paths; BOAD ideas tool built, tested, loaded by Abhi. Loser reading dropped (losers only test faults). Next: Lunar Curse via /build-show."
metadata:
  node_type: memory
  type: project
  originSessionId: a7b3b289-05ca-436b-acab-1bd89466df7f
  modified: 2026-12-19T19:20:39.578Z
---

# Session state — 2026-12-13 (later) → 2026-12-20 (Beat Evaluator → multi-show)

## What was done
1. **Loser reading dropped** from the pipeline (Abhi). Losers only test faults — see [[project-multi-show-tool]].
2. **Standard arc layout for every show** (BOAD's layout as base). BOAD `09_opening_shapes.md`: five shapes, each with "what every winner does", "where winners differ", per-stage illustrative paths; borrowed items told in BOAD's world, sourced, "not yet run here"; scent/recognition moves listed as not carried over; statuses name what every TAB winner had that BOAD changes.
3. **BOAD prompt** routes fixes to illustrative paths and reports the checklist as description. Dry run 3: 8818 PASS, 8612 PASS + truth warning.
4. **Ideas tool** for BOAD (`shows/boad/ideas/tool/`): doors SHOW/TELL/ARC/NEAR/COMP/WRITER, map of 72 promos tried, 45 distinct ideas, blind test passed. Abhi loaded it in Claude.
5. **Processes saved show-agnostic**: `pipeline/ideas_tool/PROCESS.md`, `pipeline/beat_evaluator/PROCESS.md` (+ LESSONS, FILES, briefs, templates, shared scripts), `pipeline/library/README.md`, `.claude/commands/build-show.md`. A fresh review against both conversations found 10 problems; all fixed.

## Decisions Abhi made
Intake = base script + first 100 chapters + ad sheet CSV + landing episode per base. Near-misses need $100+. Borrowing CUTS moves pointing at what the new show holds back, for every show. Competitor data = Meta Ad Library only (team uses BigSpy but cannot export).

## Current state of key files
- `pipeline/` — README, beat_evaluator/, ideas_tool/, library/, briefs/ (story bible), tools/.
- `shows/boad/` — knowledge/ (13 files, live), ideas/ (map, sources, tool), show.json, intake.json.
- BOAD team issues to raise: brother Myron vs Soren; Drakovia vs Dracovia.

## Next session — first thing
Run **Lunar Curse** through `/build-show` (the process's first real test). Needs from the team: base script, first 100 chapters, ad sheet CSV, landing episode per base. Known: sheet 1kZvhBUT50J7gAzJSZJTNATuyyqdcAMApSmSJ8fsZ5cU tabs LC, LC_, "Lunar Curse all ads" — but the intake asks for a CSV export; chapters possibly in `~/Documents/Show Scripts/`. Start at Step 0 (make `shows/<short>/`, fill show.json, run check_intake.py).
