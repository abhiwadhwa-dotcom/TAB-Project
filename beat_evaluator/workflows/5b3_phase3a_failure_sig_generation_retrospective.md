# 5B-3 Phase 3a — Failure Signature Generation (Write Phase) Retrospective

**Rule:** This file follows the WORKFLOW RETROSPECTIVE RULE (CLAUDE.md, 2026-07-31).
**Workstream:** 5B-3, Phase 3a
**Status at close:** COMPLETE (pending confirmation of current run). Output: `beat_evaluator/data/5b3_[base]_generation_output.json` per base.
**Sessions:** 2026-08-09

---

## PIPELINE-ONLY GATE

> Does this workstream's output file get read DIRECTLY by a Phase 2 synthesis workflow or by the tool itself?

**YES.** `5b3_[base]_generation_output.json` is read directly by the Phase 3b depth enrichment workflow (`5b3_[base]_depth_enrichment.js`), which is a direct pipeline dependency. Gate passes.

---

## WHAT THIS FILE CONTAINS — AND WHAT IT DOES NOT

Contains:
- The final working approach only
- Confirmed failure modes — especially the batch aggregation trap that cost two workflow runs
- Show-agnostic agent prompt patterns
- Explicit parameterization boundary: what changes per show vs. what stays the same

Does not contain:
- Abandoned batch aggregation approach
- Show-specific cluster names, script codes, character names, or template titles
- Version history or interim iterations

---

## 1. WHAT THIS WORKSTREAM PRODUCES

**Output:** `beat_evaluator/data/5b3_[base]_generation_output.json`

Structure:
```json
{
  "summary": {"total": N, "passed": N, "flagged": N, "singletons": N, "generated_at": "..."},
  "passed": [{"cluster": "...", "singleton": bool, "entry": "...", "sub_groups_found": [], "template_note_included": bool}],
  "flagged": [{"cluster": "...", ..., "flag_reason": "..."}]
}
```

**Why it is needed:** The depth enrichment workflow (Phase 3b) reads each entry from this file, runs automated quality checks (Check A: beat evidence delta, Check B: sub-group stress test, Check C: structural fix actionability), and enriches failing sections before writing to `failure_signatures.md`. Without this file, Phase 3b has no input.

**Depth requirement:** Each `entry` field must contain all 16 required section headers at minimum sentence counts (see `architecture.md` FORMAT_SPEC). An entry with correct headers but single-sentence content is not usable — Phase 3b enrichment will not catch structural absence. The writing agent must meet section minimums before saving.

**Entry format:** See `architecture.md` Section 5B-3 FORMAT_SPEC. Read the FORMAT_SPEC before writing any agent prompt. The sections are:
BEAT PATTERN SIGNATURE / BASE SCOPE / SEVERITY RANGE / FIX SCOPE / WHAT THIS FAILURE IS / PS CONTRIBUTION / EARLY WARNING SIGNAL / WHERE IT BREAKS / CHARACTER STATE CHAIN / LISTENER STATE CHAIN / RECOVERY WINDOW / WHY THIS STATE FAILS AT MERGE / SCRIPTS + EVIDENCE / STRUCTURAL FIX / TEMPLATE NOTE / RELATED FAILURES

---

## 2. INPUT DATA: FORMAT AND HOW TO READ IT

**Data sources:**
- Beat tables: `beat_evaluator/data/beat_tables/[ID].json` — one file per script/episode
- PS extractions: `beat_evaluator/data/ps_extractions/[ID].json` — one file per script/episode

**Beat table structure:**
```json
{
  "code": "[unique identifier]",
  "base": "[base category — groups files into analysis pools]",
  "q1_pct": [float — percentage of total script this Q1 represents],
  "ps": "[PS variant identifier]",
  "beats": [
    {"what_happens": "...", "underlying_emotion": "...", "listener_state": "..."}
  ]
}
```

**PS extraction structure:**
```json
{
  "code": "[unique identifier]",
  "base": "[base category]",
  "ps_number": "[PS variant identifier]",
  "moves": [
    {"move_number": N, "verbatim_text": "...", "psychological_move": "...", "pov": "...", "question": "...", "listener_state": "..."}
  ]
}
```

**What each column tells you:**

| Column | Content | Use in failure signature |
|---|---|---|
| `what_happens` | The story event | Identify beat TYPE — what structural role this beat plays |
| `underlying_emotion` | Character's internal state | Track CHARACTER STATE CHAIN evolution beat by beat |
| `listener_state` | What listener holds and experiences | Track LISTENER STATE CHAIN — forward-lean, question accumulation, break point |
| `moves[last].listener_state` | Listener state at PS exit | PS CONTRIBUTION section — what arrival state the PS delivers |
| `beats` (full array) | Complete beat sequence | SCRIPTS + EVIDENCE — quote specific beats for WHAT HAPPENED AT BREAK |

**Identifying stage boundaries (proportion-based):** — **RETIRED 2026-09-04, DO NOT REUSE.** Stage division is now the single winner rule, locked in `architecture.md` and `tool_spec.md`: read `listener_state` beat by beat and use its transitions, never proportions or fixed beat numbers. The proportions below are kept only as the record of how the existing failure-signature stage labels were produced, and those labels are therefore not authoritative until re-derived.
- Opening Stage: roughly first 30–40% of beats — ends when the central character situation is established
- Midpoint Stage: middle 30–40% — ends when the arc's central conflict escalates
- Pre-merge Stage: final 20–30% of beats — ends at `boundary_marker` (last beat before the base merge point)

**How to identify the break point in a loser script:**
1. Read `listener_state` beat by beat
2. Find the beat where listener shifts from active/forward-leaning to passive/processing/closed
3. Read `what_happens` for that beat — this is the structural break point
4. Read subsequent beats to confirm whether the damage is permanent (state does not recover)

---

## 3. METHODOLOGY THAT WORKED

### 3A. Cluster assignments — use confirmed Phase 2 output, do not re-cluster

Phase 2 produces `beat_evaluator/data/phase2_cluster_map.json` with confirmed cluster assignments, script lists, CPIs, and beat evidence. **Do not re-cluster in Phase 3a.** Use the confirmed assignments directly.

This is critical: re-clustering from scratch adds uncertainty and risks re-discovering the same clusters via different agent reads, producing inconsistent groupings that contradict the confirmed Phase 2 analysis.

**How to use `phase2_cluster_map.json` in the workflow:**
- Hardcode the confirmed clusters as a `CLUSTERS` array in the workflow script
- Include `scripts[]`, `cpis{}`, `singleton` flag, `breaksAt`, `severity`, `beatEvidence` (verbatim quotes from clustering) for each cluster
- The `beatEvidence` field contains quotes already identified during clustering — pass these directly to writing agents as confirmed starting evidence

### 3B. Workflow structure (3 phases — confirmed working)

**Phase 1 — Context (1 sequential agent):**
- Reads `winner_templates.md` (extracts winner template entries for this base)
- Reads `failure_signatures.md` (extracts merge target entry + proto-seeds for this base)
- Returns structured object: `{winner_templates, merge_targets, seeds}`
- Uses `CONTEXT_SCHEMA` for structured output
- Runs before Write phase — writing agents receive context inline in their prompts

**Phase 2 — Write (N parallel agents, one per cluster):**
- Each agent is completely self-contained — it reads its own beat and PS files directly
- No batch aggregation, no shared data bundle, no intermediary agents
- Each agent receives: cluster data (hardcoded), beat/PS file paths, context (inline from Phase 1), FORMAT_SPEC, ACCURACY_RULES
- Each agent writes its output to an individual file: `5b3_[base]_entry_[cluster_name].json`
- Tool call limit: 20 per agent

**Phase 3 — Collect (1 sequential agent):**
- Reads all N individual entry files
- Classifies passed/flagged based on section header presence
- Writes combined `5b3_[base]_generation_output.json`
- Tool call limit: 20

### 3C. The direct-file-read principle (critical — see Section 4 on batch failure)

**Each writing agent reads its own source files using Read tool calls.** The agent is given the exact file paths for its cluster's scripts. It reads those files as its first steps before writing anything.

The pattern in the writing agent prompt:
```
STEP 1 — READ YOUR BEAT TABLE FILES
Read each of these files using your Read tool:
  - [data_dir]/beat_tables/[ID1].json
  - [data_dir]/beat_tables/[ID2].json

STEP 2 — READ YOUR PS EXTRACTION FILES
Read each of these files using your Read tool:
  - [data_dir]/ps_extractions/[ID1].json
  - [data_dir]/ps_extractions/[ID2].json

STEP 3 — WRITE THE FAILURE SIGNATURE
...

STEP 4 — SAVE YOUR OUTPUT AS JSON
Write to: [data_dir]/5b3_[base]_entry_[cluster_name].json
```

This pattern ensures each agent has exactly the data it needs — no more, no less. A 3-script cluster reads 6 files (3 beat + 3 PS). A singleton reads 2 files. Total tool calls per agent: file reads + 1 write = well within 20.

### 3D. Individual output files → collect, not large consolidated prompts

Writing agents save individual JSON files rather than returning large text blocks. This avoids the problem of passing 15 × 30k-char entries as arguments or prompt content. The collect agent reads 15 small files sequentially, which is within the 20 tool call budget (15 reads + 1 write = 16 calls).

This pattern is reusable any time workflow output is too large to pass between agents as prompt content.

---

## 4. CONFIRMED FAILURE MODES (AND FIXES)

### Failure: Batch aggregation — agents return empty strings

**What happened:** Batch read agents (each assigned 7–8 scripts to read and format into a bundle) returned empty strings consistently. Writing agents then received no source data.

**Root cause:** Batch agents timed out or hit an internal context limit when trying to read 7–8 files sequentially, concatenate them, and format the output — all within one agent context. The task was too large for reliable execution.

**Fix:** Eliminate batch aggregation entirely. Each writing agent reads its own files directly. The total tool calls per writing agent (1-3 beat reads + 1-3 PS reads + 1 write) is 3–7 calls — far within the 20-call budget.

**Signal to watch for:** Any workflow that uses an intermediary "batch read" agent to aggregate multiple source files into a bundle before passing to writing agents. This pattern is fragile and should be replaced with direct-file-read.

---

### Failure: `5b3_failure_signatures.js` was copied as a starting point but never actually worked

**What happened:** When building the FITP Phase 3a workflow, `5b3_failure_signatures.js` was used as the reference for "how ROF did it." But this file uses batch aggregation — and ROF's actual generation output was produced by a different workflow (or manual process) using direct file reads. The working approach was only visible implicitly in `5b3_rof_depth_enrichment.js` (where `beat_paths` arrays appear in agent prompts).

**Root cause:** The working approach was never explicitly documented. `5b3_failure_signatures.js` is a design artifact — it was the intended architecture, not the executed one. The executed architecture (direct file reads) lived in depth enrichment workflows, not in any methodology document.

**Fix:** Document the direct-file-read pattern explicitly (this retrospective). Do not use `5b3_failure_signatures.js` as a template for new shows — use this retrospective and `5b3_fitp_write.js` as the confirmed working template.

**Signal to watch for:** Any time you look at `5b3_failure_signatures.js` for methodology guidance — check this retrospective first. That file's batch architecture does not work.

---

### Failure: FORMAT_SPEC contained sections that were removed from final entries

**What happened:** The writing agent FORMAT_SPEC included two sections (HOW THE TOOL EXPLAINS, ARC TYPE) that were removed from final entries during ROF quality work. FITP writing agents would have produced entries with sections that don't exist in `failure_signatures.md`.

**Root cause:** FORMAT_SPEC in `5b3_fitp_write.js` was copied from an earlier version before the section removals. No one verified FORMAT_SPEC against the actual final ROF entries before running.

**Fix:** Before running any generation workflow, read two complete final entries from `failure_signatures.md` and verify that every section in FORMAT_SPEC appears in those entries, and no section in the final entries is absent from FORMAT_SPEC.

**Canonical FORMAT_SPEC (16 sections, verified 2026-08-09 against final ROF entries):**
BEAT PATTERN SIGNATURE / BASE SCOPE / SEVERITY RANGE / FIX SCOPE / WHAT THIS FAILURE IS / PS CONTRIBUTION / EARLY WARNING SIGNAL / WHERE IT BREAKS / CHARACTER STATE CHAIN / LISTENER STATE CHAIN / RECOVERY WINDOW / WHY THIS STATE FAILS AT MERGE / SCRIPTS + EVIDENCE / STRUCTURAL FIX / TEMPLATE NOTE / RELATED FAILURES

---

### Failure: Cross-reference character-action errors in synthesis agents

**What happened:** A synthesis agent writing Entry A referenced a character's action in Entry B incorrectly — it named the wrong character because it was focused on Entry A and reconstructed Entry B from memory.

**Root cause:** The agent did not have verbatim source text for the scene it was referencing in passing.

**Fix (mandatory in all synthesis agents):**
```
FINAL AUDIT (mandatory before returning output):
Re-read your complete output. For every sentence of the form "[Character] did/said/felt [X]",
confirm that pairing against the verbatim source text provided in this prompt.
Correct any character-action pairing you cannot directly verify before returning. Do not flag it — fix it.
```

Include verbatim source text for every scene any agent will reference, even as a passing cross-reference. Cross-references are highest risk because the agent is not focused on verifying them.

---

## 5. REUSABLE AGENT PROMPT PATTERNS

### Pattern A: Writing agent (failure signature, direct file read)

```
You are a failure signature writing agent.

YOUR TASK: Write ONE complete failure signature entry for the cluster below, then save it as a JSON file.

Your entry must be precise enough that the tool can recognize this failure pattern in any new submission.

[PROVISIONAL NOTE if singleton: label entry PROVISIONAL, waive RELATED FAILURES]
[VARIANT ISOLATION NOTE if one of N sub-variants of a named pattern: write ONLY for this variant's scripts]

=== YOUR CLUSTER ===
Cluster: [name]
Base: [base]
Scripts: [ID1 ($CPI), ID2 ($CPI)]
Singleton: Yes/No
Breaks at: [stage]
Beat pattern type: [description from Phase 2 cluster map]
Key beat evidence (verbatim from clustering — use in SCRIPTS + EVIDENCE):
[verbatim quotes]
=== END CLUSTER ===

STEP 1 — READ YOUR BEAT TABLE FILES
  - [beat_tables/ID1.json]
  - [beat_tables/ID2.json]

STEP 2 — READ YOUR PS EXTRACTION FILES
  - [ps_extractions/ID1.json]
  - [ps_extractions/ID2.json]

STEP 3 — WRITE THE FAILURE SIGNATURE
[FORMAT_SPEC — full 16-section spec]

[ACCURACY_RULES — 3 rules including final audit]

=== REFERENCE: WINNER TEMPLATES ===
[ctx.winner_templates — passed inline from context agent]

=== REFERENCE: MERGE TARGET ===
[ctx.merge_targets — passed inline from context agent]

=== REFERENCE: PROTO-SEEDS ===
[ctx.seeds — passed inline from context agent]

STEP 4 — SAVE YOUR OUTPUT AS JSON
Write to: [data_dir]/5b3_[base]_entry_[cluster_name].json
JSON: {"cluster": "...", "singleton": bool, "entry": "...", "sub_groups_found": [], "template_note_included": bool}

TOOL CALL LIMIT: 20. Minimum: [N beat reads] + [N PS reads] + 1 write = [M]. Budget remaining for re-reads.
If tool calls exhausted before saving, return entry text prefixed "UNSAVED ENTRY:" for recovery.
```

### Pattern B: Context agent (read reference files, return structured object)

```
TASK: Extract specific sections from two files for [base] analysis.

FILE 1: [winner_templates.md]
Extract: All content for Templates [T1 through TN] — full entries, verbatim

FILE 2: [failure_signatures.md]
Extract: Merge target entry for [base merge point] + all seed entries under "[base] — Wrong Arrival Types"

Return as three fields: winner_templates / merge_targets / seeds.
Preserve all formatting and line breaks exactly as in source files.

TOOL CALL LIMIT: 10. Reading 2 files — well within limit.
```

### Pattern C: Collect agent (combine individual entry files)

```
TASK: Read [N] individual entry files and combine them into one generation output JSON.

STEP 1 — READ ALL ENTRY FILES:
[data_dir]/5b3_[base]_entry_[cluster1].json
[data_dir]/5b3_[base]_entry_[cluster2].json
...

STEP 2 — CLASSIFY PASSED / FLAGGED:
PASSED: entry field non-empty AND contains 10+ of the 16 required section headers
FLAGGED: file not readable, entry empty, or fewer than 10 section headers

STEP 3 — WRITE: [data_dir]/5b3_[base]_generation_output.json
{
  "summary": {"total": N, "passed": N, "flagged": N, "singletons": N, "generated_at": "..."},
  "passed": [...],
  "flagged": [..., "flag_reason": "..."]
}

TOOL CALL LIMIT: 20. N reads + 1 write = [N+1] minimum.
```

---

## 6. PARAMETERIZATION: ADAPTING FOR A NEW SHOW

**The core principle:** The workflow structure (3 phases, agent roles, output format) is fully generic. Only the data changes per show. The parameterization boundary is sharp.

### What changes for a new show (show-specific config block):

```javascript
// === SHOW-SPECIFIC CONFIG — replace this block for each new show ===

const BASE_NAME = 'FITP'  // or 'ROF', or new show's base name

// All confirmed losers for this base (from inventory.json, status = Done Loser)
const LOSERS = [
  {code: 'ID001', cpi: 8.01, spend: 152},
  ...
]

// Confirmed clusters from Phase 2 cluster map JSON
// Fields: name, scripts[], cpis{}, singleton, breaksAt, severity, beatEvidence
const CLUSTERS = [ ... ]

// Context extraction targets for this show's templates + seeds
// These appear in fitpContextPrompt() / context agent prompt
const CONTEXT_TARGETS = {
  templateSection: 'Templates T1 through T5',  // adjust numbering/naming
  mergeTarget: '[show merge point name]',        // e.g. "Hospital scene"
  seedsSection: '[base] — Wrong Arrival Types',  // exact heading in failure_signatures.md
}

// === END SHOW-SPECIFIC CONFIG ===
```

### What stays the same (do not change):

- `writingPrompt()` function body — only the data variables change (cluster object, file paths, context strings)
- `collectPrompt()` function body — only the cluster name list and output path change
- `fitpContextPrompt()` / `contextPrompt()` function structure — only the extraction targets change
- `FORMAT_SPEC` — the 16-section spec is base-invariant (the merge point description inside WHY THIS STATE FAILS AT MERGE is show-specific content generated by the writing agent, not baked into FORMAT_SPEC)
- `ACCURACY_RULES` — fully generic
- Main execution flow — Context → Write → Collect is the same for any base

### How to start a new show's Phase 3a in one session:

1. Confirm Phase 2 cluster map exists: `beat_evaluator/data/[show_code]_phase2_cluster_map.json`
2. Copy `5b3_fitp_write.js` to `5b3_[show_code]_write.js`
3. Replace the show-specific config block (CLUSTERS array, LOSERS list, context targets, BASE_NAME)
4. Update the `meta.name` and file path constants (BT_DIR, PS_DIR are the same — beat tables are shared across shows; output paths use the new show code)
5. Run

No changes needed to: workflow structure, writingPrompt body, collectPrompt body, FORMAT_SPEC, ACCURACY_RULES.

**Time estimate:** The config block replacement is ~60 minutes of careful data entry from the cluster map. The workflow code changes are 5 minutes.

---

## 7. TRANSLATION TO NEXT WORKSTREAM (Phase 3b: Depth Enrichment)

**What Phase 3b reads from Phase 3a's output:**
- `5b3_[base]_generation_output.json` — specifically the `flagged[]` array and each `entry` field in `passed[]`
- It does NOT re-read beat tables or PS files — all source data it needs must already be present in the entries themselves

**Critical implication:** If SCRIPTS + EVIDENCE sections in Phase 3a entries are thin (citations only, no verbatim beat quotes), Phase 3b enrichment agents have no source data to work from. They cannot "go back to the beat tables" — they only see what's already in the entry. This means **Phase 3a writing agents must include verbatim beat quotes in every SCRIPTS + EVIDENCE entry** — this is load-bearing content for Phase 3b.

**Key difference in Phase 3b:**
- Phase 3b runs automated quality checks (Check A/B/C) then spawns enrichment agents only for sections that fail
- Phase 3b does NOT re-write entries from scratch — it enriches specific sections
- Phase 3b agents edit `failure_signatures.md` directly (not the generation output JSON)

**What this retrospective tells Phase 3b:**
- Section 4 (failure modes) transfers directly — especially the character-action accuracy rules
- Section 5 Pattern C (collect agent) does not apply to Phase 3b
- Section 2 (data format) is irrelevant to Phase 3b — it does not read beat tables

---

## 8. CURRENT STATE AT WORKSTREAM CLOSE

| File | Status |
|---|---|
| `beat_evaluator/workflows/5b3_fitp_write.js` | COMPLETE — 709 lines, confirmed working approach |
| `beat_evaluator/data/5b3_fitp_generation_output.json` | Pending current run completion |
| `beat_evaluator/workflows/5b3_rof_depth_enrichment.js` | EXISTS — template for Phase 3b adaptation |
| `beat_evaluator/model/architecture.md` | FORMAT_SPEC confirmed 16 sections |
| `beat_evaluator/workflows/5b3_failure_signatures.js` | DEPRECATED for generation use — batch approach does not work; kept as historical artifact |
