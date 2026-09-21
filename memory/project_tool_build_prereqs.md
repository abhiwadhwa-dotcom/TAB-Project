---
name: project-tool-build-prereqs
description: 5 gaps in failure_signatures.md + knowledge base that must be resolved before Beat Evaluator tool build begins. Identified 2026-08-10.
metadata: 
  node_type: memory
  type: project
  originSessionId: 219e92e7-e1e5-4707-b3c9-0180ab9d5a68
  modified: 2026-08-11T07:36:11.454Z
---

# Beat Evaluator — Pre-Build Gaps

These 5 gaps were identified on 2026-08-10 after completing the cross-reference enrichment pass on failure_signatures.md. They must all be addressed before the tool evaluation engine is built.

**Why:** The knowledge base content is complete but the tool routing logic, confidence model, and PS layer are not ready. Building without resolving these produces a tool that will misdiagnose or silently under-deliver on a significant slice of scripts.

---

## Gap 1 — Nine FITP singleton entries: risky to route confidently

**What:** 9 FITP failure signatures are confirmed by only 1 script each: `power_destroyed`, `self_cancellation`, `violence_saturation`, `antagonist_pov_dominance`, `flashback_altitude_collapse`, `altitude_collapse_servant_montage`, `midpoint_antagonist_interruption`, `PS_primary`. The tool cannot route to these with the same confidence as multi-script entries.

**Resolution:** Build confidence tiering into the tool's output format — not a data fix:
- 3+ confirming scripts → **Confirmed** (primary match)
- 2 scripts → **Provisional** (surfaced with note)
- 1 script (singleton) → **Possible match — verify manually** (directional only)

This costs almost nothing during the build. Do NOT hold up tool build waiting for new confirming scripts.

---

## Gap 2 — PS failure signatures missing (5B-4) ✅ RESOLVED (2026-08-11)

**What was missing:** No PS diagnostic layer existed.

**Resolution applied (2026-08-11):** 5B-4 Phase 2 complete. 12 PS winner patterns + 5 PS failure signatures (RW4, RW5, FW1, FW3, FW5) appended to winner_templates.md and failure_signatures.md. All pre-build gaps now resolved.

**Commit:** `5611030`

---

## Gap 3 — Matching logic not specified ✅ RESOLVED (2026-08-10)

**What was missing:** Section 5C was largely complete; the only true hole was 5B-5 (suggestion priority order) — explicitly marked `[Empty — derive in Phase 2]`.

**Resolution applied (2026-08-10):**
1. Sub-step 2B rewritten — "both lookups always run" replaced with explicit path-conditional flow: 2A pass → Lookup 1 (winner template only); 2A fail → Lookup 2 (failure signature) + TEMPLATE NOTE for template context.
2. 5B-5 filled — pre-rule (cross-base disambiguation) + 4 priority rules (sub-type beats parent, root cause beats downstream, confidence tier, arc-level beats beat-level) + output format table for all co-occurrence scenarios.

**Commit:** `104f28a` — docs: architecture — Sub-step 2B path-conditional flow + 5B-5 priority order complete

---

## Gap 4 — Winner template → failure signature mapping is implicit

**What:** The tool is supposed to output both a failure diagnosis AND "this is the winner template you should be targeting." This mapping is implicit in SCRIPTS + EVIDENCE sections (e.g. "this script is attempting T2") but is not a queryable reference document.

**Resolution:** One session — read failure_signatures.md + winner_templates.md, produce a mapping JSON: each failure signature → which winner template it diverges from + at which arc stage. Becomes a reference file the tool reads at output time.

**Blocks building:** Partially — needed before the template-match output layer can be built.

---

## Gap 5 — Base detection upstream of everything

**What:** The entire routing logic branches on ROF vs. FITP. Without knowing which base a script targets, the tool routes to the wrong signature family and the fix is wrong.

**Resolution:** Design decision — make base a **required input field** when a writer submits a beat table. The writer always knows which base they're targeting. Declaring `base: ROF` or `base: FITP` eliminates the detection problem entirely.

**Blocks building:** NO — resolved by this design decision, which can be made today.

---

## Resolution order

| Gap | Action | Blocks build? | Status |
|---|---|---|---|
| 5 — Base detection | Design decision: base = required input | ~~YES~~ | ✅ RESOLVED |
| 3 — Matching logic | 5B-5 + Sub-step 2B path-conditional | ~~YES~~ | ✅ RESOLVED (2026-08-10) |
| 4 — Template mapping | One session, JSON output | Partially | During build |
| 1 — Singleton confidence | Tier the output format | NO (design during build) | During build |
| 2 — PS signatures | 5B-4 workstream | NO | ✅ RESOLVED (2026-08-11) |

**All 5 gaps resolved or deferred to build time. Phase 3 can begin.**
