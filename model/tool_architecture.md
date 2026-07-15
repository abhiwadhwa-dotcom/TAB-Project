# TAB Diagnostic Tool — Architecture Specification

**Status:** Pre-build reference document. Use this when moving to tool development.
**Last updated:** 2026-07-15
**Author:** Claude Sonnet 4.6 (session with Abhi Wadhwa)

---

## 1. Purpose and Scope

The tool takes a TAB promotional script that has been written and tested at least once,
finds structural loopholes (the specific reasons it is failing or underperforming), and
produces either:

- A **brief** — a structured list of loopholes with descriptions of what needs to change and why
- A **full rewrite** — a revised version of the script with the loopholes resolved

The user selects which output they want. The tool must deliver both capabilities
independently; neither is a prerequisite of the other.

**What the tool is NOT:**
- It is not a first-draft generator (it diagnoses scripts that have been tested)
- It is not a production quality assessor (production = constant, excluded from scope)
- It is not a canon violation checker (canon violations are out of scope entirely)
- It does not handle short assets (NCPI / Length = Short) — those are a separate learning

---

## 2. Input Specification

### Required inputs (always):
- **Script body** — the full script text (Q1 + base sections)
- **base_id** — which base the script is on: `fitp`, `rof`, or `extended_rof`
- **q1_family** — which Q1 family this script belongs to

### Required inputs (for tested scripts):
- **Performance metrics** — from `raw/TAB_Layer1_Verdicts.csv`:
  `3Sec, ThruPlay, 25/TP, CTRxCTI, OCC, Comp025_Imp, Comp_Imp, CPI, Confidence`
- **Gate results** — from `data/status.csv`:
  `v_3sec, v_tp, v_25tp, v_ctrxcti, v_occ, v_q1, v_comp`
- **PS variants** — all tested PS texts and their ThruPlay results (for Lens 10)

### Optional inputs (improves resolution quality):
- **Family context** — CPI of other scripts in the same q1_family
- **Opening device** — if different from q1_family name

### Exclusions:
- Scripts with `confidence = Low` → return `INCONCLUSIVE (low_confidence)` immediately,
  do not run the full diagnostic
- Scripts with `length = Short` → out of scope, return "Short asset — excluded from this model"

---

## 3. Three-Phase Workflow Architecture

### Phase 1 — Parallel Lens Reads

Nine agents run simultaneously. Each receives: (a) the full script text,
(b) the lens rules for its assigned lens(es) only, (c) base_id and q1_family.

**No agent sees performance metrics during Phase 1.** Text-first sequencing is enforced
by design — metrics are injected in Phase 2.

| Agent | Lenses covered | Primary question |
|---|---|---|
| Agent-L1 | Lens 1 (PS Science) | Does the PS hook earn viewership? |
| Agent-L2L3 | Lenses 2+3 (Q1 Architecture + Base Compat) | Is the Q1 well-built and does it merge cleanly? |
| Agent-L4 | Lens 4 (Chain) | Where in the PS→Q1→Cliffhanger chain does it break? |
| Agent-L5 | Lens 5 (Question Architecture) | Is the question chain intact end-to-end? |
| Agent-L6 | Lens 6 (POV & Narration) | Is POV anchored, irony direction right, narration stable? |
| Agent-L7 | Lens 7 (Emotional Beats) | Is the suffering→payoff→escalation structure correct? |
| Agent-L9 | Lens 9 (Opening Device) | Does the first line earn the 3-second threshold? |
| Agent-L10 | Lens 10 (Winner vs Loser PS) | Is the right PS variant deployed? |
| Agent-L11 | Lens 11 (Q1 Architecture vs Base) | Does this Q1 type belong on this base? Terminal verdict authority. |

**Phase 1 output per agent:** A structured finding block containing:
- Active loophole flags (from the lens's defined flag list)
- Confidence in each flag: HIGH / MEDIUM / UNCERTAIN
- Verbatim quotes from script that evidence each flag
- For L4 only: the final 2 lines of the script quoted verbatim + cliffhanger classification

**Phase 1 data sources:**
- Script body: direct input or `raw/TAB_Phase2_259_Scripts__Scripts.csv`
- Lens rules: `model/lens_rules.md`
- Q1 architecture patterns: `model/q1_architecture_map.md` (for L2/L3 and L11)
- PS gallery: `model/ps_gallery.md` (for L10)

### Phase 2 — Synthesis

One synthesis agent receives all nine Phase 1 findings simultaneously.

**Tasks:**
1. **Metric injection** — pull performance metrics from `raw/TAB_Layer1_Verdicts.csv`
   and `data/status.csv`. For each lens finding, check whether the metric
   confirms or contradicts the textual finding. State mismatches plainly.

2. **Loophole prioritization** — rank all active flags by severity:
   - **Tier 1 (Terminal):** L11-C fires (Q1 not viable on any base) → all other fixes are moot
   - **Tier 2 (Conversion failure):** L4 chain break + L3 merge failure + L1 broken contract
   - **Tier 3 (Completion failure):** L5 question dropout + L7 suffering desert + L6 POV break
   - **Tier 4 (Threshold failure):** L9 opening device + L1 hook parsimony + L6 narration stability
   - **Tier 5 (Internal validity):** L10 wrong PS variant

3. **Root cause identification** — find flags across multiple lenses that point to the
   same underlying problem. Common co-occurrences:
   - L4 chain break + L5 premature core question resolution → same root: Q1 resolves too early
   - L6 Damon interiority + L7 wrong interaction type → same root: comfort irony baked in
   - L2 dead-end Q1 + L5 no carry-forward → same root: Q1 self-contained, no hook into base

4. **Verdict assignment** — following the verdict rubric from `CLAUDE.md`:
   - WINNER / REWORK / SCALE-WATCH / KILL / INCONCLUSIVE (low_confidence)
   - If L11-C fires regardless of other lens results: KILL

**Phase 2 output:**
- Prioritized loophole list (Tier 1 first)
- Root cause groupings (where multiple flags share one fix)
- Verdict with citing lenses
- Metric confirmation/contradiction notes

**Phase 2 data sources:**
- Phase 1 findings (all nine agent outputs)
- `raw/TAB_Layer1_Verdicts.csv` (metrics)
- `data/status.csv` (gate pass/fail)

### Phase 3 — Resolution

One resolution agent receives the Phase 2 synthesis.

**User selects one of two modes:**

**Mode A — Brief:**
Produces a structured document covering:
- Verdict + confidence
- Prioritized loophole list with:
  - Which sub-lens fired
  - The specific flag (verbatim from lens_rules.md)
  - The specific resolution for THIS script (not the generic template — grounded in
    the verbatim evidence found in Phase 1)
  - Priority tier
- Root cause groupings
- What to change (the brief) — not how to write it

**Mode B — Full Rewrite:**
Produces a revised script with:
- The same base architecture (Q1 + base structure preserved)
- All Tier 1–3 loopholes resolved in the text
- Tier 4–5 fixes applied where they do not conflict with Tier 1–3 fixes
- Rewrite guardrails applied (see Section 7)
- Change log: for each modification, which loophole it addresses

**Phase 3 data sources:**
- Phase 2 synthesis
- `model/ps_gallery.md` (if L10-B fires and a new PS must be written)
- `model/q1_architecture_map.md` (if base switch is recommended by L11)

---

## 4. Lens Lever System and Evolution

### How levers are defined
The sub-lenses (L1-A through L11-C) in `model/lens_rules.md` are the diagnostic criteria
each Phase 1 agent applies. They are empirically derived from reading 58+ scripts
(21 A0 winners + 37 A4 losers) and are tracked with confidence levels in
`model/lens_levers.md`.

### How levers evolve
**Trigger:** The family synthesis checkpoint in SKILL.md Step 11 (fires when a Q1 family
reaches 3+ coded members). At that point:
1. Review whether the family's findings confirm, contradict, or add to any existing lever
2. Update `model/lens_levers.md` with the new evidence (N distinct Q1 concepts)
3. If a lever's confidence changes (provisional → confirmed, or confirmed → contradicted),
   update `model/lens_rules.md` accordingly
4. Commit the update as a docs commit

**What does NOT trigger a lever update:**
- A single new script (n=1 is always provisional)
- A near-twin of an already-counted concept (same concept, not new evidence)
- Low-confidence scripts

### Lever confidence tiers
- **Provisional** — backed by 1 distinct Q1 concept. Valid but treat with caution.
- **Suggestive** — backed by 2 distinct Q1 concepts.
- **Confirmed** — backed by 3+ distinct Q1 concepts from different families.
- **Contradicted** — a prior confirmed lever has been falsified by a clean counter-example.
  Do not delete; mark as contradicted + cite the counter-example.

---

## 5. Data Sources and File Map

| File | Role in tool |
|---|---|
| `model/lens_rules.md` | Primary diagnostic rules — what each Phase 1 agent applies |
| `model/lens_levers.md` | Lever tracking — evidence base and confidence per lever |
| `model/q1_architecture_map.md` | Q1 family × base compatibility — feeds L2/L3/L11 |
| `model/ps_gallery.md` | Winning PS texts by family — feeds L10-B (new PS writing) |
| `data/status.csv` | Gate pass/fail, archetype, confidence, q1_family, base_id, verdict |
| `raw/TAB_Layer1_Verdicts.csv` | Actual metric figures (ThruPlay, CTRxCTI, Comp_Imp, CPI, etc.) |
| `raw/TAB_Phase2_259_Scripts__Scripts.csv` | Script bodies and PS texts |
| `model/merge_contracts.md` | Base-level preconditions — feeds L3 merge integrity check |
| `wiki/<SCRIPT_CODE>.md` | Full 12-lens findings for coded scripts — reference for L11 patterns |

---

## 6. Output Formats

### Brief output schema
```
VERDICT: [WINNER / REWORK / SCALE-WATCH / KILL / INCONCLUSIVE]
CONFIDENCE: [High / Medium / Low]
CPI: $X.XX | Spend: $XXX | Installs: N

LOOPHOLES (prioritized):

TIER 1 — TERMINAL (if present, all other fixes are moot):
  [L11-C] Terminal Q1 verdict: [quote evidence]
  → Resolution: [specific recommendation]

TIER 2 — CONVERSION FAILURE:
  [L4-B] Cliffhanger type: soft_handextend
  → Final lines: "[verbatim quote]"
  → Resolution: [specific rewrite instruction]
  ...

TIER 3 — COMPLETION FAILURE:
  ...

ROOT CAUSE GROUPINGS:
  Flags [L4 + L5] share root cause: [description]
  Single fix: [what to change]

METRIC CONFIRMATION:
  L1 finding: [text finding] | ThruPlay: X% → [CONFIRMS / CONTRADICTS]
  ...
```

### Full rewrite output
Full script text with a change log appended:
```
--- CHANGE LOG ---
[1] Lines 12-14: Rewrote cliffhanger from soft_handextend to revelation-interrupted.
    Addresses: L4-B (cliffhanger type)
[2] Line 3: Rewrote PS to lead with Talia's fear rather than Damon's power.
    Addresses: L1-C (irony direction in PS)
...
```

---

## 7. Rewrite Guardrails (to be defined)

**Status: PENDING** — guardrails for the full rewrite (Mode B) are not yet defined.
They should cover: Talia's voice and interiority rules, Damon's characterisation rules,
dialogue density targets, world-building consistency rules, and length constraints.

**Decision: Build guardrails after all family coding is complete**, so they can be grounded
in the full dataset rather than the current 58-script subset.

**What the tool must NOT do in any rewrite:**
- Introduce canon violations (Talia warmth toward Damon before meeting him in base;
  Caden/Maya learning Talia is Damon's mate in Q1; bond secrecy broken)
- Change the base architecture (the shared tail is fixed across all scripts on that base)
- Resolve questions that should remain open at the cliffhanger
- Introduce new named characters beyond what the script already has

---

## 8. Build Prerequisites

Before beginning tool development, the following must be complete:

| Prerequisite | Status | Owner |
|---|---|---|
| All 10 lens rules finalized with sub-lenses and resolutions | DONE (2026-07-15) | `model/lens_rules.md` |
| Wolfering Heights and Diadom A4 scripts fully coded | PENDING | Next coding session |
| All A4 scripts coded (currently 37/116 A4s coded) | PENDING | Ongoing |
| `model/q1_architecture_map.md` populated with real data | PARTIAL (2026-07-15) | Fill during synthesis passes |
| `model/ps_gallery.md` populated | DONE (2026-07-15) | `model/ps_gallery.md` |
| Rewrite guardrails defined | PENDING | After full coding complete |
| `model/lens_levers.md` confidence levels verified | PARTIAL (2026-07-15) | Fill during synthesis passes |
| Backfill of 3 new status.csv columns | PENDING | Incremental during synthesis |

**Recommended build order:**
1. Complete Wolfering Heights + Diadom coding
2. Run family synthesis passes for all 3+ member families
3. During synthesis: backfill status.csv columns + update lens_levers.md
4. Define rewrite guardrails
5. Build Phase 1 agents (lens readers)
6. Build Phase 2 synthesis agent
7. Build Phase 3 resolution agent (brief mode first, rewrite mode second)
8. Test on 3 known scripts (1 WINNER, 1 REWORK, 1 KILL) as validation

---

## 9. Known Data Gaps at Build Time — and How the Tool Resolves Each

Three gaps were identified during pre-build data preparation (2026-07-15). Each is
documented here so it is addressed at build time without a separate reminder.

**Gap 1 — Sub-lens flags not stored as structured fields in status.csv**

*What the gap means:* The 72 existing wiki files record lens findings in prose without
sub-lens codes. The tool cannot query "which scripts have L6-B flagged" from a CSV column.

*How the tool resolves it:*
- For diagnosing a NEW script: irrelevant. The Phase 1 agents read the script directly
  and apply `model/lens_rules.md` — they do not need pre-extracted wiki data.
- For pattern learning across historical scripts: agents read `model/lens_levers.md`
  (which has the aggregate patterns) and `model/q1_architecture_map.md` (family-level
  verdicts). Individual script history is accessible via wiki file reads if needed.
- Ongoing: all new wiki files from 2026-07-15 onward use sub-lens codes (SKILL.md
  Step 1.5), so the gap shrinks over time.
- At build time: the Phase 1 agents should be given `model/lens_rules.md` as their
  primary instruction set, not the wiki files. The wiki files are the evidence archive,
  not the diagnostic rulebook.

**Gap 2 — PS variant performance data not available per variant**

*What the gap means:* We have the "Winning PS Text" per script but not a per-variant
ThruPlay table. L10-A (swap to a better-performing variant) requires knowing which
variants were tested and what each scored.

*How the tool resolves it:*
- L10-A requires USER INPUT at diagnosis time: when running the tool on a script, the
  user must provide whether other PS variants exist and their ThruPlay performance.
  Add this to the tool's input specification as an optional field:
  `ps_variants`: array of `{variant_text, thruplay_pct}` — if not provided, L10-A
  is skipped and the tool goes directly to L10-B assessment.
- L10-B (write a new PS) does not require variant data — it uses `model/ps_gallery.md`
  and the L1/L4/L6 signal from the current diagnostic run.
- Future data enrichment: if the raw Meta campaign API data becomes available with
  per-variant ThruPlay, this becomes a structured input. Until then, user-provided.

**Gap 3 — L4 break point not historically recorded**

*What the gap means:* For 72 existing coded scripts, the break point in the PS→Q1→
Cliffhanger chain (ps / q1 / cliffhanger / none) is in wiki prose but not in a
queryable column.

*How the tool resolves it:*
- Going forward: `l4_break_point` column added to status.csv (2026-07-15) and recorded
  for all new scripts per SKILL.md Step 10.
- Historical backfill: extracted from wiki L4 sections during synthesis passes per
  `model/backfill_tracker.md`.
- At build time: the L4 Phase 1 agent outputs break_point as a structured field in
  its JSON schema — the tool generates this at run time even for scripts whose
  historical l4_break_point is blank or `to_extract`.

## 10. Implementation Notes

**Workflow parallelism:** Phase 1's nine agents can run simultaneously because each
reads only the script text and its own lens rules — no inter-agent dependencies.
Phase 2 and Phase 3 must run sequentially (each depends on the prior phase).

**Context management:** Script bodies can be 10,000–20,000 words. Each Phase 1 agent
receives only: (a) the script, (b) its lens rules (~500–800 words), (c) base_id and
q1_family. This keeps each agent's context lean.

**Schema enforcement:** Each Phase 1 agent should output structured JSON (using the
Workflow `schema` option) so Phase 2 can aggregate findings reliably without parsing
free-form text. Schema fields per agent:
- `flags`: array of `{sub_lens, flag_text, evidence_quote, confidence}`
- `cliffhanger_verbatim`: string (L4 agent only)
- `cliffhanger_type`: enum (L4 agent only)

**The terminal short-circuit:** If L11-C fires in Phase 1, Phase 2 should still run
(to confirm the finding and provide the metric picture) but Phase 3 should return
a KILL verdict + a single recommendation (replace the Q1 concept) rather than a
full loophole list that would be moot.

**Distinct-concept counting in L11:** The tool's L11 agent must access
`model/q1_architecture_map.md` to check cross-base track record. It must apply the
distinct-concept counting rule (near-twins = one concept, n=1 = provisional) before
rendering a terminal verdict. A terminal verdict from a single data point is not valid.
