---
name: beat-evaluator-design
description: "Agreed design decisions for the Beat Evaluator tool (pre-script writer-facing tool, distinct from the diagnostic tool in tool_architecture.md)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 802d9f4c-7e61-4f1a-a341-cd62aa747f80
  modified: 2026-07-24T20:43:08.500Z
---

# Beat Evaluator Tool — Agreed Design (2026-07-24)

**Status:** Phase 1 in progress. Methodology and format locked 2026-07-25. Evaluation content (rules, state tracking, taxonomy, suggestion priority) explicitly Phase 2 — NOT locked. Full architecture in `beat_evaluator/model/architecture.md`.

## What this tool is

A pre-script (and post-script) writer-facing tool. Distinct from the diagnostic tool in `model/tool_architecture.md`, which is post-test and requires performance metrics.

Two input modes:
1. Writer submits a **beat plan** before writing → tool evaluates each beat → gives suggestions → writer revises before writing
2. Writer submits a **finished script** → tool auto-extracts beats → same evaluation

## Output structure (agreed)

5-column beat table + thread count + overall verdict:

| # | What happens | Underlying emotion | Listener state | Problem | Suggestion + Why |
|---|---|---|---|---|---|

Columns 1–3 = tool's read of the beat (shows its work, auditable)
Columns 4–5 = judgment and suggestion

## Features agreed

1. **Beat table** (5 columns + thread count tracker per beat) ✓
2. **Overall verdict** at the end: listener state at merge, pattern match (A/B/C/PS-only/none), failure mode (internal label), pass/fail ✓
3. **Suggestions ranked by**: signal establishment → signal survival → thread convergence → Talia posture at merge ✓

## Features deferred (need more knowledge first)

- **PS evaluation**: Deferred. Need PS pair analysis pass (same format as Q1 beat pairs) before tool can evaluate PS reliably. Add after PS knowledge base is built.
- **Q1% risk flag**: Dropped entirely.
- **Merge readiness check**: Deferred. Only 3 distinct merge points seen (ROF kitchen, ROF towel, FITP). Haven't mapped what listener state each entry point REQUIRES. Add after merge-point-specific analysis.

## Failure mode taxonomy (internal — not shown to writer)

- Type A: No hidden power — pure victimhood
- Type B: Power established but destroyed on screen
- Type C: Multiple open threads + thematic discontinuity at merge
- Type D: Power tested for and explicitly absent (new — Pair 7)
- Mechanism V: Listener-Talia posture misalignment (Pair 8)
- Mechanism W: Self-imposed silencing of power signal (Pair 8)

## Evaluation hierarchy

Signal established → signal preserved to merge → thread convergence → Talia posture at merge

## Relationship to tool_architecture.md

- `diagnostic/model/architecture.md` = Diagnostic tool (post-test, 12-lens, requires performance metrics, produces WINNER/REWORK/SCALE-WATCH/KILL) — on hold
- `beat_evaluator/model/architecture.md` = Beat Evaluator (pre-script, text-only, produces beat-by-beat guidance for writers) — active build
- These are complementary — different points in the pipeline
