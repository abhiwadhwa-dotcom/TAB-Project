# 5B-3 Phase 3b — Failure Signature Depth Enrichment Retrospective

**Rule:** This file follows the WORKFLOW RETROSPECTIVE RULE (CLAUDE.md, 2026-07-31).
**Workstream:** 5B-3, Phase 3b
**Status at close:** COMPLETE. Output: `beat_evaluator/data/5b3_[base]_depth_output.json` per base.
**Sessions:** 2026-08-10

---

## PIPELINE-ONLY GATE

> Does this workstream's output file get read DIRECTLY by a Phase 2 synthesis workflow or by the tool itself?

**YES.** `5b3_[base]_depth_output.json` is read directly by the Phase 3c consolidation step, which writes final entries into `failure_signatures.md` — the file the tool reads for failure diagnosis in Mode 1 evaluation. Gate passes.

---

## WHAT THIS FILE CONTAINS — AND WHAT IT DOES NOT

Contains:
- The final working approach only
- Three depth checks and what each catches
- Confirmed failure mode: enrichment contamination
- The manual-fix pattern for quality-rejected entries
- Parameterization boundary: what changes per base vs. what stays constant

Does not contain:
- Show-specific cluster names, script codes, character names
- Version history or workflow iterations
- Abandoned approaches

---

## 1. WHAT THIS WORKSTREAM PRODUCES

**Output:** `beat_evaluator/data/5b3_[base]_depth_output.json`

Structure:
```json
{
  "summary": {"total": N, "approved_clean": N, "approved_enriched": N, "manually_fixed": N},
  "entries": [
    {"cluster": "name", "source": "approved_clean|approved_enriched|manually_fixed", "entry": "...full entry text..."},
    ...
  ]
}
```

The `entry` field contains the final entry text — either original (approved_clean), enriched (approved_enriched), or manually corrected (manually_fixed). Phase 3c consolidation reads this field directly to write into `failure_signatures.md`.

---

## 2. THE THREE DEPTH CHECKS

Each entry runs three checks in parallel. All three use the same schema: `{cluster_name, check_type, passed, gap_description, enrichment_prompt}`.

**Check A — Cluster Map Delta**
Question: Does the SCRIPTS + EVIDENCE section cite at least one beat that was NOT in the 3-quote cluster map seed that generated this cluster?

Why it matters: Writing agents in Phase 3a had access to the cluster map's beat_evidence array (3 quotes max). Without full beat table access, an agent can write a plausible SCRIPTS + EVIDENCE section by paraphrasing those 3 quotes. Check A detects this — "new" means a different beat number with different content from the full beat table, not more prose around the same 3 quotes.

Typical cap: 15 tool calls. Agent reads the entry from the generation output JSON, then reads beat tables to find additional evidence.

**Check B — Sub-group Stress Test**
Question: For multi-script clusters — does each script's actual break mechanism match its assigned sub-group (or, if the entry treats all scripts identically, do all scripts actually share the same mechanism)?

Singleton clusters auto-pass (pass=true, gap_description="singleton — no sub-group check needed"). This is correct behaviour, not a gap.

Typical cap: 15 tool calls for multi-script; 5 for singleton.

**Check C — Structural Fix Actionability**
Question: Can a writer answer these three questions from the STRUCTURAL FIX alone — (1) what type of beat should immediately follow the peak? (2) what is that beat's specific function? (3) what type of content must be cut from the remaining beats?

Why it matters: Check C caught the most failures in practice (9/15 FITP entries, 7/11 ROF entries needed STRUCTURAL FIX enrichment). Phase 3a writing agents consistently produced STRUCTURAL FIX sections that named the wrong state without prescribing the beat types that create the right one. The three-question test is writer-POV: if a writer can answer all three from the text alone, the fix is actionable; if any question requires inference, it is not.

Typical cap: 5 tool calls (only needs to read the entry, no beat tables needed).

---

## 3. ENRICHMENT AND QUALITY APPROVAL

If any check fails, an enrichment agent rewrites ONLY the flagged sections. The enrichment prompt structure:

1. Read the original entry from the generation output JSON (entry text is in the `"entry"` field — note: not `"entry_text"`)
2. List each gap with its enrichment instruction (verbatim from the depth check's `enrichment_prompt` field)
3. Read only the beat table beats referenced by the enrichment instructions
4. Rewrite only the flagged sections — no other changes
5. Mandatory final audit: re-read every new sentence and confirm against source beat table text before returning

Cap: 20 tool calls.

A quality approval agent then verifies the enrichment addressed each gap and that all new claims are verifiable against beat tables. Cap: 15 tool calls.

---

## 4. CONFIRMED FAILURE MODE: ENRICHMENT CONTAMINATION

**What happened:** An enrichment agent writing a RECOVERY WINDOW section injected content from a different cluster — specifically, a character name and scenario that do not exist in any script belonging to the cluster being enriched. The quality approval agent caught it.

**Root cause:** Enrichment agents have the full generation output JSON in their read context (they read it in Step 1). When writing a new section, the agent can pattern-match against content from other entries it saw in that file, confusing which cluster a detail belongs to.

**Why the quality gate catches it:** The quality check prompt explicitly asks the agent to verify every new claim against the beat tables for the cluster in scope. A character name from a different cluster will not be in the beat tables, so the quality agent flags it as unverifiable.

**Fix pattern for quality-rejected entries:** When a quality check rejects an enrichment for contamination, do NOT re-run enrichment — apply a targeted manual fix:
1. Identify the contaminated sentence(s) from the quality agent's `remaining_gaps` output (the quality agent always names what to remove and why)
2. Apply a string replacement to remove the foreign content
3. Verify the target character name / scenario is no longer present in the entry

---

## 5. MANUAL FIX PATTERN FOR QUALITY-REJECTED ENTRIES

After the workflow completes, needs_human_review entries require manual correction. The workflow does NOT include the enriched entry in its final output for rejected entries — retrieve it from the workflow journal:

```bash
# Journal location
beat_evaluator/workflows/wf_[run-id]/journal.jsonl

# Extract enriched entry for a specific cluster
python3 -c "
import json
with open('path/to/journal.jsonl') as f:
    for line in f:
        entry = json.loads(line)
        if entry.get('type') == 'result':
            r = entry.get('result', {})
            if isinstance(r, dict) and r.get('cluster_name') == 'TARGET_CLUSTER':
                print(r.get('entry_text','')[:200])
"
```

The quality agent's `remaining_gaps` field contains exact, actionable fix instructions. Apply them as targeted string replacements. Verify with `assert OLD_TEXT not in fixed_text`.

Common fix types seen in practice:
- **Contamination**: remove sentence(s) referencing a character/scenario not in the cluster's beat tables
- **Beat numbering contradiction**: change "beat N (description X)" where the beat table shows beat N = description Y; the quality agent names both the wrong number and the correct one
- **Ordering error**: "follows" ↔ "precedes" for a specific beat relative to a milestone

---

## 6. PARAMETERIZATION

The workflow is fully parameterized. To run Phase 3b for a new base:

**In `5b3_[base]_depth_enrichment.js`:**
```js
const BASE_NAME = 'new_base'
const GENERATION_OUTPUT = 'beat_evaluator/data/5b3_new_base_generation_output.json'
```

**In `allEntries` array:** List all cluster names from the new base's generation output, with `singleton: true/false` and `from_structural_review: 'passed'|'flagged'` from Phase 3a results.

The cluster meta agent loads from `phase2_cluster_map.json` using `BASE_NAME` — no other changes needed.

---

## 7. KEY DATA FORMAT NOTE

The generation output JSON (Phase 3a output) uses `"entry"` as the field name for entry text, not `"entry_text"`. All depth check and enrichment agent prompts must specify: "The entry text is in the `"entry"` field." The enrichment schema uses `entry_text` for its OUTPUT — this is distinct from the read field name. Do not confuse them.

---

## 8. TYPICAL AGENT COUNTS PER BASE

For a base with N clusters (S singletons, M multi-script):
- Augment entries: 1 agent
- Depth checks: N × 3 agents (all parallel via pipeline)
- Enrichment: 0 to N agents (typically 60–70% need at least Check C enrichment)
- Quality approval: same count as enrichment

For 15 FITP clusters: 72 agents total, 0 errors, ~35 min wall-clock.

---

## 9. TRANSLATION TO PHASE 3C (CONSOLIDATION)

Phase 3c is not a workflow — it is a Python script that:
1. Reads `5b3_[base]_depth_output.json`
2. For each entry, finds the matching placeholder stub in `failure_signatures.md` (format: `### BASE — cluster_name\n*(to be written...)*\n\n---`)
3. Replaces the stub with the full entry text
4. Updates the ToC checkboxes from ☐ to ☑

The replacement is a regex substitution keyed on the `### BASE — cluster_name` header line. Entry text in the depth output already begins with this header line — no header reconstruction needed.

After consolidation, run a final verification: count `### BASE —` headers and confirm zero `to be written` markers remain.
