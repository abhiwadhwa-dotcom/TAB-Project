---
name: beat-pair-workflow-design
description: "LOCKED plan. Phase 1 COMPLETE — 128 beat tables (62 winners + 66 losers). Phase 2 (synthesis per base) is NEXT."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5e24e5aa-4a3f-490d-9cb8-a6aa1cc98809
  modified: 2026-07-28T17:35:28.446Z
---

# Winner Beat Analysis — LOCKED PLAN (2026-07-26)

**Status: LOCKED. Do not change without user confirmation.**

## Current Phase Status (update this block at the start of every session)

| Phase | Status | Progress |
|---|---|---|
| Phase 1 — Beat Extraction | **COMPLETE** | 128 tables total: 52 Winner Pass + 59 Loser Pass + 16 legacy pairs + RCPI2122. 61 winners, 67 losers. No gaps. |
| Phase 2 — Synthesis per base | **ACTIVE** | Approach confirmed 2026-07-27. See Phase 2 plan below. Beat tables in `beat_evaluator/data/beat_tables/`. |
| Phase 3 — Output (winner templates) | Not started | Blocked on Phase 2 completion |

**Next session must start here:** (1) Resolve RCPI2122. (2) Discuss Phase 2 structure (per-base synthesis, loser pattern library, merge-point listener state targets).

---

## Winner Pool — LOCKED

**49 scripts total (Q1% < 45%, ROF/FITP/Extended ROF, Long, Spend > $100):**
- 31 clean winners: CPI < $5 (CPI+CTR pass)
- 18 borderline winners: CTR*CTI > 0.004 AND CPI $5–$6
- Scripts with CTR*CTI > 0.004 AND CPI > $6 → EXCLUDED
- Group 2 (Q1% >= 45%, 13 winners) → NOT included, separate analysis later

**Includes all pair analysis winners:** 10 pairs were done in earlier sessions. All 9 pair winners (JUN251355, RCPI3793, RCPI4488, RCPI5761, RCPI7000, RCPI3251, RCPI2325, RCPI2246, RCPI3256) are in the pool and already marked Done in inventory.json. They do NOT need re-extraction.

---

## Skip Rule — MANDATORY (never re-evaluate already-done scripts)

Before building the agent list for any beat extraction run, filter inventory.json:
- **Skip any script where `status` starts with `"Done"`** — these have already been evaluated
- Done statuses include: `"Done — Pair N (Winner)"`, `"Done — Winner Pass"`, any future `"Done — *"` variant
- The workflow must read inventory.json at runtime and exclude these — do NOT hardcode the full 49 list
- After filtering, log how many are skipped vs. how many will run — so the user can verify
- When a script completes successfully, immediately update its status to `"Done — Winner Pass"` in inventory.json and upload the sheet — this way a crashed/resumed workflow never re-runs completed scripts

---

## PHASE 1 — Beat Extraction

**Goal:** Extract 3-column Q1 beat table from every winner in the pool.

**How to run:**
- Build a Workflow (JS) that reads inventory.json at runtime, filters to the 49-script winner pool, skips Done scripts, runs one agent per remaining script in parallel batches of 5
- Each agent: fetch from Drive → read PS (column AN) → calculate Q1 boundary (Q1% × story content length) → extract ONLY Q1 → build 3-column beat table → save to `/tmp/beats_{CODE}.json`
- After each agent completes: update inventory.json status → upload sheet (so resume never re-runs)

**Per-agent steps:**
1. Fetch script from Google Drive using file_id from inventory.json
2. Read winning PS from column AN ("PS Number") in TAB Final Script Data CSV
   - If PS = "Base" → no PS, story starts at line 1
   - If PS = "PS 1", "PS 2" etc → find that numbered PS in script, read it fully (PS full-read rule), then story content starts after it
3. Calculate Q1 character boundary: Q1% × total story content length
4. Extract ONLY the Q1 (up to the boundary) — do NOT go beyond it
5. Read the Q1 text TWICE before building the table
6. Build 3-column beat table
7. Return structured output

**Quality guardrails (MANDATORY in every agent prompt):**
1. Extract EVERY distinct emotional shift — minimum 10 beats per Q1, do not compress
2. "What happens" = the literal story beat (one sentence, specific)
3. "Underlying emotion" = specific internal state the CHARACTER feels (e.g. "shame at her own weakness" not "she feels bad")
4. "Listener state" = what the listener is being pulled toward emotionally (e.g. "lean-in curiosity — will she fight back?")
5. If a beat is vague (e.g. "she sees him") — break it into 2–3 sub-beats
6. Never collapse two emotional shifts into one beat
7. After completing, count beats — if fewer than 10, go back and break apart what was compressed

**Test run:** COMPLETE (2026-07-26). RCPI3251, RCPI3793, RCPI3676 — quality validated.

---

## PHASE 2 — Synthesis per Base

**Goal:** Find the common beat sequence across all winners per base → write the winning beat template.

**How to run (after Phase 1 complete):**
- ROF synthesis agent: reads all `/tmp/beats_*.json` files for ROF winners → finds recurring beat positions, emotional arcs, listener state progressions → writes ROF winner template
- FITP synthesis agent: same for FITP winners
- Extended ROF: fold into ROF (only 2–3 winners, insufficient for standalone template)

**Output:** One winner beat template per base (ROF + FITP) with:
- Canonical beat sequence (numbered, with expected emotional register at each position)
- Common listener state arc from beat 1 through Q1 end
- Flagged variations (e.g. PS vs. no-PS, early vs. late Damon arrival)

---

## PHASE 3 — Output (Winner Templates → Beat Evaluator Rubric)

**Goal:** Translate Phase 2 templates into the Beat Evaluator's scoring rubric.

**How to run (after Phase 2 complete):**
- Write winner templates to `beat_evaluator/model/winner_templates.md`
- Update `beat_evaluator/model/architecture.md` to reference the templates
- Define scoring logic: how a new script's beat table is compared against the template (beat coverage, emotional register match, listener state arc)

---

## PS and Merge Rules (carried from existing skill)
- Always read winning PS from column AN → script document. Never use column AO (confirmed wrong).
- Always read COMPLETE PS text before analysis — no partial reads
- Always show merge scene text with Q1 boundary
- Check all 6 bases when bucketing
