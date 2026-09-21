---
name: session-state-2026-08-01
description: "Beat Evaluator session — 5B-2 Merge Targets complete (2438 lines), 3 permanent agent accuracy rules added. 5B-3 failure signatures next — plan first."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-02T09:39:56.254Z
  originSessionId: 10cf2939-4ec5-4558-b253-fde018a883ea
---

## What was done this session

### 1. Workflow scripts refactored
- 10 `.js` files moved from `beat_evaluator/tools/` → new `beat_evaluator/workflows/` folder.
- `beat_evaluator/tools/` now holds Python utilities only.
- Commit: `refactor: move workflow scripts to beat_evaluator/workflows/`

### 2. 5B-2 Merge Targets complete
Appended `## MERGE TARGETS` section to `winner_templates.md`. Three entries:

| Entry | Key verbatim anchor | Wrong arrivals documented |
|---|---|---|
| ROF Kitchen | "Her jeweled hand cracked across Talia's face" (Marcy) | Grief frame / Survival-dread / Hope-crush plan |
| ROF Towel | "There was Marcy. On her knees. Between Damon's legs." | Altitude collapse / Avoidance state / Pre-framed discovery |
| FITP Hospital | "constant soft beeps are soothing" | Premature awareness / Closed loop / Altitude collapse |

Each entry: 8 sections per the plan. Format: *Construction mistake / What the listener holds / What the base moment does / Failure type* sub-labels in Section 7 (all three entries, confirmed).

Commits:
- `analysis: 5B-2 merge targets — ROF kitchen, ROF towel, FITP hospital gates complete`
- `fix: 5B-2 — Marcy/Anna error corrected + Section 7 sub-structure restored across all 3 merge entries`

### 4. 5B-2 retrospective created
- `beat_evaluator/workflows/5b2_merge_targets_retrospective.md` — show-agnostic, follows RETROSPECTIVE_TEMPLATE.md.
- Covers: 8-section format rationale, 3-agent parallel structure, 3 confirmed failure modes, reusable agent prompt Pattern A (with FINAL AUDIT), Pattern B (post-commit grep verification), translation to 5B-3.
- Commit: `docs: 5B-2 workflow retrospective — execution record, agent prompts, break points, 5B-3 translation guide`

### 5. 5B-3 workflow script already exists
- `beat_evaluator/workflows/5b3_failure_signatures.js` — full 7-phase workflow (Data prep → Cluster → Validate → Write → Consolidate → Review → Fix). 30 ROF + 23 FITP loser codes hardcoded. Already incorporates the 3 agent accuracy rules.
- **Next session must review this file with the user before running** — per PHASE START RULE and WORKFLOW AGENT DESIGN RULE.

### 3. Three permanent agent accuracy rules established
Precedent: ROF Towel Section 6 said "Anna's jeweled hand" — agent reconstructed the kitchen slap from memory instead of quoting source text, and got the character wrong (Anna = errand-assigner; Marcy = slapper).

Rules added to CLAUDE.md (standing rules) and architecture.md Section 5B (copy-paste implementation):
- **Rule 1 — Character-action grounding:** Verbatim source text for any scene whose character-actions the agent will write must be in the prompt.
- **Rule 2 — Cross-entry reference anchoring:** Any scene referenced in passing (not the primary topic) must also have its verbatim text provided in the prompt, labeled as cross-reference.
- **Rule 3 — Character-action final audit:** Mandatory final-pass instruction in every synthesis prompt: agent re-reads output, verifies every [Character]+[action] pairing against provided source text, fixes before returning.

Commit: `docs: CLAUDE.md + architecture.md — agent synthesis accuracy rules (3 permanent rules, 2026-08-01)`

---

## Current state of key files

| File | State |
|---|---|
| `beat_evaluator/model/winner_templates.md` | **2438 lines** — ROF (A-G) + FITP (T1-T5) + MERGE TARGETS (3 entries). Complete. |
| `beat_evaluator/model/architecture.md` | Updated: AGENT PROMPT ACCURACY REQUIREMENTS block added to Section 5B DATA SOURCES. |
| `CLAUDE.md` | Updated: AGENT SYNTHESIS ACCURACY RULES added to STANDING RULES. |
| `beat_evaluator/workflows/` | 10 Phase 1 `.js` workflow files + `5b2_merge_targets_retrospective.md` + `5b3_failure_signatures.js` (already authored). |
| `beat_evaluator/data/inventory.json` | 284 Pending / 59 Done—Loser / 53 Done—Winner / 173 SKIP / 16 pair entries. |
| `beat_evaluator/data/beat_tables/` | 128 files. Beat table cross-check: CLEAN. |

---

## What the next session should do first

### 5B-3: Failure signatures — PLAN FIRST, then execute

User direction: "plan first, right way to do 5B-3."

**What 5B-3 is:** Build `beat_evaluator/model/failure_signatures.md` from 59 loser beat tables, grouped by base (ROF vs FITP) and failure mode. Per Locked Decision 15, this file also receives the "WHAT WRONG ARRIVAL LOOKS LIKE" sections from winner_templates.md (the 5B-2 failure halves) once both are complete.

**Sources:**
- `beat_evaluator/data/beat_tables/` — all files with `Done — Loser Pass` status in inventory.json (59 files)
- `beat_evaluator/model/winner_templates.md` MERGE TARGETS Section 7 entries — the 9 named wrong arrival states (3 per base entry) provide the failure mode taxonomy to cluster losers into

**Format spec:** architecture.md Section 5B, workstream 3 (5B-3 entry format).

**Critical: `5b3_failure_signatures.js` already exists in `beat_evaluator/workflows/`.** Read it with the user before planning. It is a full 7-phase workflow (Data prep / Cluster / Validate / Write / Consolidate / Review / Fix) with 30 ROF + 23 FITP codes hardcoded and all 3 agent accuracy rules already embedded. The next session's planning task is to review this script, not write one from scratch.

**Questions to cover in the review:**
1. Does the script's cluster seeding approach (using 5B-2 Section 7 proto-seeds) match what the user wants?
2. Is the failure signature format spec in `FORMAT_SPEC` (line ~180) aligned with architecture.md 5B-3?
3. Are the hardcoded script counts (30 ROF + 23 FITP = 53) correct against current inventory?
4. Are the MISSING_PS codes current?
5. Does `failure_signatures.md` exist with the placeholder structure the consolidation agent expects?

**Read before the review:**
- `beat_evaluator/workflows/5b3_failure_signatures.js` — the full workflow
- `beat_evaluator/workflows/5b2_merge_targets_retrospective.md` Section 6 (translation to 5B-3)
- `beat_evaluator/model/architecture.md` Section 5B workstream 3 (format spec authority)

---

## Beat table cross-check (3b)
- beat_tables/ files: 128
- Done in inventory: 128
- MISMATCH: none
- **Result: CLEAN**

## Inventory status (3c)
- 284 Pending
- 158 SKIP (Other IP)
- 59 Done — Loser Pass
- 53 Done — Winner Pass
- 15 SKIP (Short)
- 16 individual pair entries
- Total: 585
- **Result: CLEAN — no unexpected statuses**
