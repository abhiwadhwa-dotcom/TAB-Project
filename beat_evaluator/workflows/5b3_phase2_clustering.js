export const meta = {
  name: '5b3-phase2-clustering',
  description: 'Phase 2: Merge Phase 1 sub-cluster results into validated cross-base cluster map. Configure BASE_A, BASE_B, and script lists in CONFIG block below.',
  phases: [
    { title: 'Cluster', detail: 'Base A (from cache) + Base B split into 2 batches, run in parallel' },
    { title: 'Merge Base B', detail: '1 agent merges Base B partial maps into one unified cluster map' },
    { title: 'Validate', detail: '1 adversarial agent checks every cluster across both bases' },
    { title: 'Save', detail: 'Write final cluster map to phase2_cluster_map.json' },
  ],
}

const CACHE_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/phase1_subcluster_cache.json'
const BT_DIR   = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
const OUT_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/phase2_cluster_map.json'

// ═══════════════════════════════════════════════════════════════
// SHOW-SPECIFIC CONFIG — change these for each new show
// ═══════════════════════════════════════════════════════════════
// BASE_A: the base whose Phase 1 results are already cached in CACHE_PATH
// BASE_B: the base to cluster fresh (split into two batches if > 15 scripts)
// KNOWN_ISSUES: paste the Phase 1 sub-cluster output for BASE_B here before running
//   (this comes from 5b3_phase1_subcluster.js output — the named cluster hypotheses)
// ═══════════════════════════════════════════════════════════════
// HOW TO USE FOR A NEW SHOW:
// 1. Run 5b3_phase1_subcluster.js for your new show's loser scripts
// 2. Copy the Phase 1 sub-cluster names/hypotheses output into the knownIssues
//    section inside the validation agent prompt (search for 'knownIssues' in this file)
// 3. Set BASE_B_SCRIPTS_A and BASE_B_SCRIPTS_B to your new show's script codes
//    (split into 2 batches of ~12 each to stay under output token limit)
// 4. Run — BASE_A reads from CACHE_PATH (existing ROF cache), BASE_B runs fresh
// ═══════════════════════════════════════════════════════════════

// TAB historical instance — BASE_A = ROF (cached), BASE_B = FITP (fresh)
// For a new show: replace FITP_A and FITP_B with the new show's script codes
// Split into 2 batches to stay under 32K output token limit
const FITP_A = ['RCPI2600','RCPI2602','RCPI3259','RCPI3381','RCPI3449','RCPI3496','RCPI3777','RCPI3978','RCPI4027','RCPI4042','RCPI4057','RCPI4162']
const FITP_B = ['RCPI4643','RCPI4982','RCPI5311','RCPI5344','RCPI5345','RCPI5363','RCPI5430','RCPI5443','RCPI5605','RCPI5650','RCPI5782']

// ─────────────────────────────────────────────────────────────────
// SCHEMAS
// ─────────────────────────────────────────────────────────────────

const SCRIPT_IN_CLUSTER = {
  type: 'object',
  required: ['code', 'cpi'],
  properties: {
    code: { type: 'string' },
    cpi:  { type: 'number' },
  },
}

const BEAT_EVIDENCE = {
  type: 'object',
  required: ['code', 'break_quote', 'listener_state_quote', 'demonstrates'],
  properties: {
    code:                { type: 'string' },
    break_quote:         { type: 'string' },
    listener_state_quote:{ type: 'string' },
    demonstrates:        { type: 'string' },
  },
}

const CLUSTER = {
  type: 'object',
  required: [
    'name', 'scripts', 'count', 'beat_pattern_type',
    'breaks_at', 'character_state_at_break', 'listener_state_at_break',
    'ps_role', 'base_scope', 'matches_seed', 'severity_estimate',
    'singleton', 'beat_evidence', 'why_these_scripts_cluster',
  ],
  properties: {
    name:                       { type: 'string' },
    scripts:                    { type: 'array', items: SCRIPT_IN_CLUSTER },
    count:                      { type: 'integer' },
    beat_pattern_type:          { type: 'string' },
    breaks_at:                  { type: 'string', enum: ['Opening', 'Midpoint', 'Pre-merge', 'PS-primary'] },
    character_state_at_break:   { type: 'string' },
    listener_state_at_break:    { type: 'string' },
    ps_role:                    { type: 'string', enum: ['amplifies_failure', 'neutral', 'PS-primary', 'mixed'] },
    base_scope:                 { type: 'string' },
    matches_seed:               { type: 'string' },
    severity_estimate:          { type: 'string' },
    singleton:                  { type: 'boolean' },
    beat_evidence:              { type: 'array', items: BEAT_EVIDENCE, maxItems: 3 },
    why_these_scripts_cluster:  { type: 'string' },
  },
}

const CLUSTER_SCHEMA = {
  type: 'object',
  required: ['base', 'scripts_covered', 'cluster_count', 'clusters'],
  properties: {
    base:            { type: 'string' },
    scripts_covered: { type: 'array', items: { type: 'string' } },
    cluster_count:   { type: 'integer' },
    clusters:        { type: 'array', items: CLUSTER },
  },
}

const VERDICT = {
  type: 'object',
  required: ['cluster_name', 'base', 'verdict', 'reason'],
  properties: {
    cluster_name: { type: 'string' },
    base:         { type: 'string' },
    verdict:      { type: 'string', enum: ['CONFIRMED', 'DISPUTED', 'MERGE-WITH'] },
    merge_target: { type: 'string' },
    reason:       { type: 'string' },
  },
}

const VALIDATION_SCHEMA = {
  type: 'object',
  required: ['verdicts', 'overall_assessment'],
  properties: {
    verdicts:           { type: 'array', items: VERDICT },
    merge_applied:      { type: 'array', items: { type: 'string' } },
    split_recommended:  { type: 'array', items: { type: 'string' } },
    overall_assessment: { type: 'string' },
    issues_to_resolve:  { type: 'array', items: { type: 'string' } },
  },
}

// ─────────────────────────────────────────────────────────────────
// PROMPTS
// ─────────────────────────────────────────────────────────────────

function buildClusterPrompt(base, scriptCount, scriptFilter) {
  const baseUpper = base.toUpperCase()
  const otherBase = base === 'rof' ? 'FITP' : 'ROF'
  const filterNote = scriptFilter
    ? `\nIMPORTANT — SCOPE LIMIT: Only analyze these ${scriptFilter.length} specific scripts from the ${baseUpper} base:\n  ${scriptFilter.join(', ')}\nIgnore ALL other ${baseUpper} scripts in the cache. They are handled by a separate agent.\n`
    : ''

  // ── SHOW-SPECIFIC: knownIssues below come from Phase 1 sub-cluster output ──
  // For a new show: replace the cluster names and RCPI codes with your Phase 1 findings
  // ────────────────────────────────────────────────────────────────────────────
  const knownIssues = base === 'rof' ? `
=== KNOWN LABEL INCONSISTENCIES TO RESOLVE (ROF) ===

Phase 1 ran in 8 separate batches. Different batches used different names for the
same underlying pattern. Your job is to GROUP BY STATE CHAINS — not by the Phase 1
labels. Treat all Phase 1 cluster_hypothesis values as HINTS, not constraints.

Specific cases that need explicit attention:

1. ALTITUDE_COLLAPSE — MULTIPLE NAMES
   Scripts grouped under these labels may all be altitude_collapse:
   - "altitude_collapse — triumph peak destroyed before base" (RCPI1865)
   - "Altitude Collapse — Supernatural Peak Then Slave Existence Descent" (RCPI3621)
   - "Historical-peak altitude collapse: cosmic bond destruction opening drains into
     mundane servant descent" (RCPI3543, RCPI3544)
   - "Heroic-Action Peak Followed by Sustained Cruelty Descent" (RCPI6239)
   - "Damon Backstory Altitude Collapse — Urgency Sealed by Rejection and Time Skip" (RCPI6786)
   - "altitude_collapse" (RCPI6163)
   Check character/listener state chains. If the shared mechanism is "Q1 peaks then
   descends through mundane beats before merge," group them as one cluster.
   If any sub-type has a meaningfully different state chain (e.g., Damon-POV altitude
   collapse vs Talia-POV altitude collapse), flag it as a sub-type within the cluster,
   not a separate cluster.

2. DAMON_POV — POSSIBLE MERGE
   - "Damon-POV Q1 Without Talia Interiority Anchor" (RCPI6372, RCPI6373)
   - "new:damon_pov_lockout" (RCPI6087)
   These were labeled differently by different batch agents. Check their
   character_state_at_break and listener_state_at_break fields. If the failure
   mechanism is the same (listener locked out of Talia's interiority throughout
   the arc), merge them. If the state chains genuinely differ, keep separate.

3. POWER_DESTROYED — MULTIPLE LABELS
   - "Power Destroyed — The Forward Mechanism Dies On Screen" (RCPI3567)
   - "On-screen power signal established then visually destroyed" (RCPI3454)
   - "Power Signal Established and Destroyed On-Screen" (same scripts, Phase 1
     artifact from duplicate batch entry)
   - "Prophecy and Destiny Signal Established Then Systematically Eliminated" (RCPI6295)
   - "Power Destroyed in Opening Sequence Before Current Story Begins" (RCPI3409)
   The first two-three are clearly the same. Check RCPI6295 and RCPI3409 state chains:
   if they share the mechanism (power signal established then destroyed on-screen),
   group with power_destroyed. If the mechanism differs (e.g., backstory destruction
   vs in-scene destruction), create a sub-type.

4. THREAD_OVERLOAD — MULTIPLE LABELS
   - "thread_overload — competing threads disperse urgency at midpoint" (RCPI1956)
   - "Thread Overload — Forward Arc That Disperses At Merge" (RCPI3562)
   - "Q1 Overrun with Mid-Arc Mate Recognition" (RCPI6608, RCPI6630)
   Check state chains. If all share listener_state_at_break of dispersed/fragmented
   attention with no single forward question, group together.

5. RCPI4162 (FITP only — skip for ROF) — potential mislabel

=== END KNOWN ISSUES ===

` : `
=== KNOWN LABEL INCONSISTENCIES TO RESOLVE (FITP) ===

Phase 1 ran in 6 separate batches for FITP. Same label inconsistency problem applies.
Treat all Phase 1 cluster_hypothesis values as HINTS, not constraints.

Specific cases that need attention:

1. RCPI4162 — POSSIBLE MISLABEL
   Phase 1 labeled this pure_victimhood. BUT: review the character_state_before_break
   and listener_state_before_break fields. If these fields show Damon's POV dominating
   without Talia interiority, this may belong in damon_pov cluster instead of
   pure_victimhood. Check the state chains before assigning.

2. RCPI5430 — PS-PRIMARY (LOW CONFIDENCE)
   Phase 1 labeled this PS-primary with low confidence. It was the only PS-primary
   case found in FITP. If the state chains show Q1 beats are structurally sound
   but entry state was wrong, keep PS-primary but label singleton=true.

3. Look for altitude_collapse in FITP — may appear under different names, just as
   in ROF. Check any script where break_stage = Pre-merge AND listener_state_at_merge
   shows passivity/resignation after an earlier high-drama peak.

=== END KNOWN ISSUES ===

`

  return `You are a beat pattern clustering agent for the TAB Beat Evaluator project.

BASE: ${baseUpper}
TOTAL SCRIPTS IN YOUR SCOPE: ${scriptCount}
${filterNote}

TOOL CALL LIMIT: 10. You have 1 read (the cache) + up to 9 for optional beat table spot-checks.
If you need to verify evidence for a specific script, read its beat table from:
  ${BT_DIR}/<CODE>.json
But the cache has break_what_happens and all state fields verbatim — these are sufficient
for most clustering. Only use beat table reads if you need to verify a specific claim
that the cache data alone cannot resolve.

=======================================================================
STEP 1 — READ THE PHASE 1 CACHE
=======================================================================
Read the file: ${CACHE_PATH}

This JSON is an array of batch objects. Each batch has:
  - base: "rof" or "ROF" or "fitp" (normalize to lowercase)
  - batch_num: integer
  - script_analyses: array of per-script objects with these fields you will use:
    * code — script code
    * cpi — raw CPI (north star metric)
    * ps_exit_state — listener state at end of PS, before Q1 begins
    * ps_role — "amplifies_failure" | "neutral" | "PS-primary"
    * break_beat_number — which beat number the break occurs at
    * break_stage — "Opening" | "Midpoint" | "Pre-merge" | "PS-primary"
    * break_what_happens — VERBATIM text of what happens at the break beat
    * character_state_before_break — character state 1-2 beats before break
    * character_state_at_break — character state at the break beat
    * character_state_at_merge — character state at the final beat before merge
    * listener_state_before_break — listener state 1-2 beats before break
    * listener_state_at_break — listener state at the break beat
    * listener_state_at_merge — listener state at the final beat before merge
    * q1_boundary_text — verbatim text of the merge point
    * cluster_hypothesis — Phase 1 label (HINT ONLY — see below)
    * confidence — "high" | "medium" | "low"

IMPORTANT: There is a duplicate entry (base=rof AND base=ROF, both batch_num=3,
same scripts). Deduplicate — each script code should appear only once in your analysis.

Extract ONLY the ${base} scripts. Ignore ${otherBase} scripts entirely.

=======================================================================
STEP 2 — UNDERSTAND THE GROUPING PRINCIPLE
=======================================================================
You are grouping scripts by their FAILURE MECHANISM — the actual beat sequence that
produces the break — NOT by the Phase 1 cluster_hypothesis labels.

Phase 1 labels were assigned by 8 separate batch agents with no cross-batch
coordination. The same failure mechanism often has 4-6 different names across
batches. Your job is to find which scripts share the same underlying beat pattern.

THE GROUPING TEST: Two scripts belong in the same cluster if:
  1. Their CHARACTER STATE AT BREAK is the same type of state shift
     (not identical words, but the same kind of shift — e.g., both show
     "defensive dismissal of power signal" or both show "POV-locked externally")
  AND
  2. Their LISTENER STATE AT BREAK is the same type of shift
     (e.g., both shift from forward-lean to processing/resignation)
  AND
  3. The BEAT TYPE that caused the break is the same abstract type
     (e.g., both break on "mundane servant beats after a peak" or
     both break on "power signal visually destroyed on screen")

You are NOT grouping by:
  - Break stage alone (Midpoint break ≠ same cluster)
  - PS role alone
  - CPI range alone
  - Phase 1 label alone

=======================================================================
STEP 3 — BUILD CLUSTERS
=======================================================================
${knownIssues}

PROTO-SEEDS (from 5B-2 winner_templates.md Section 7 — use as reference):

For ROF scripts:
  ROF_SEED_1: GRIEF FRAME — Talia's emotional tone is grief/mourning rather than
    survival urgency. Listener arrives holding heavy sadness, not forward-leaning dread.
  ROF_SEED_2: SURVIVAL/DREAD FRAME — Listener arrives holding pure flight-anxiety.
    No question worth running toward — only fear to flee from.
  ROF_SEED_3: HOPE-CRUSH FRAME — Q1 offered hope then crushed it before merge.
    Listener arrives holding the grief of a ruined hope, not a live question.
  ROF_SEED_4: ALTITUDE COLLAPSE — Q1 builds to peak then descends through
    mundane/backstory beats. Listener arrives spent, not urgently forward-leaning.
  ROF_SEED_5: AVOIDANCE STATE — Talia's last expressed desire before merge is
    to escape/avoid the encounter. Wrong posture for the kitchen meet.
  ROF_SEED_6: PRE-FRAMED DISCOVERY — Key story fact (bond, identity) revealed
    in Q1 before merge. The discovery moment is pre-answered.

For FITP scripts:
  FITP_SEED_1: PREMATURE AWARENESS — Talia is already aware of Damon or her
    wolfs absence before FITP hospital scene. Wrong discovery state.
  FITP_SEED_2: CLOSED LOOP — Q1 resolves its central question before merge.
    Listener arrives with nothing to resolve.
  FITP_SEED_3: ALTITUDE COLLAPSE — Same as ROF version: peaks then descends.

For each group of scripts with the same failure mechanism:
  - Assign a SHORT, ABSTRACT cluster name (e.g., "altitude_collapse",
    "power_destroyed", "thread_overload", "damon_pov_lockout", "pure_victimhood",
    "self_cancellation", "posture_mismatch", "PS-primary")
  - Write a beat_pattern_type: 2-sentence abstract description of the BEAT TYPE
    SEQUENCE that defines this failure (no script-specific content, just beat types
    so the tool can recognize this in any submitted arc)
  - Fill in breaks_at, character_state_at_break, listener_state_at_break as
    a GENERALIZED description across all scripts in the cluster (not one script)
  - Fill in ps_role: if most scripts have PS amplifying the failure → "amplifies_failure";
    if mixed → "mixed"; if PS was not relevant → "neutral"; if PS is the cause → "PS-primary"
  - base_scope: "${baseUpper} only" unless you have reason to believe this pattern
    also appears in ${otherBase} scripts (flag as "possible base-invariant" if unsure)
  - matches_seed: which proto-seed this matches, or "New pattern — [name]" if genuinely new
  - severity_estimate: "$X–$Y" range from actual CPIs of scripts in this cluster
  - singleton: true if only 1 script is in this cluster

BEAT EVIDENCE (mandatory — MUST quote verbatim from cache data):
HARD CAP: maximum 3 evidence items per cluster, even for large clusters.
For each cluster, provide evidence from 2-3 scripts (1 if singleton):
  - break_quote: copy from the script's break_what_happens field VERBATIM
  - listener_state_quote: copy from listener_state_at_break VERBATIM
  - demonstrates: 1-2 sentences explaining how this SPECIFIC beat shows the
    ABSTRACT beat pattern described in beat_pattern_type

why_these_scripts_cluster: 2-3 sentences explaining the shared failure mechanism.
NOT "both scripts fail" but WHAT SPECIFIC BEAT SEQUENCE TYPE they share and why
that sequence produces the same character/listener state at the break point.

=======================================================================
STEP 4 — COVERAGE CHECK (mandatory before returning)
=======================================================================
Count how many unique ${base} scripts you found in the cache.
Confirm EVERY script code appears in exactly ONE cluster.
List scripts_covered: all ${base} script codes you processed.

If any script doesn't fit any cluster (outlier), place it in its own singleton cluster
rather than forcing it into a cluster it doesn't belong to.

DO NOT return until every script is accounted for in scripts_covered.

=======================================================================
IMPORTANT QUALITY RULES
=======================================================================
- Do NOT invent evidence. Every break_quote and listener_state_quote must be
  copied verbatim from the cache data you read in Step 1.
- Do NOT group by label. Group by what the character/listener state chain data shows.
- Beat pattern type must be ABSTRACT — no character names, no show-specific content.
  It should read like a detector rule that any show's arc could be checked against.
- Singleton clusters are valid and expected for genuinely unique failure mechanisms.
  Do not force singletons into the nearest cluster just to reduce cluster count.
`
}

function buildFitpMergePrompt(fitpA, fitpB) {
  const aJSON = JSON.stringify(fitpA, null, 2)
  const bJSON = JSON.stringify(fitpB, null, 2)
  return `You are a cluster-merge agent for the TAB Beat Evaluator project.

Two separate FITP clustering agents each analyzed half the FITP loser scripts.
Your job: merge their two partial cluster maps into ONE unified FITP cluster map.

TOOL CALL LIMIT: 5. No file reads needed — all data is embedded below.

=== FITP-A CLUSTER MAP (scripts RCPI2600–RCPI4162) ===
${aJSON}

=== FITP-B CLUSTER MAP (scripts RCPI4643–RCPI5782) ===
${bJSON}

=======================================================================
MERGE RULES
=======================================================================

1. SAME MECHANISM → MERGE
   If FITP-A has a cluster and FITP-B has a cluster with the same failure mechanism
   (same beat_pattern_type, same breaks_at stage, same character/listener state chain
   type at break), combine them into ONE cluster:
   - scripts: concatenate both lists
   - count: sum
   - beat_pattern_type: use the more precise of the two descriptions
   - breaks_at / character_state_at_break / listener_state_at_break: generalize across all scripts
   - beat_evidence: keep the best 3 items (maxItems 3) across both partial maps
   - why_these_scripts_cluster: rewrite to cover all merged scripts
   - singleton: false (merged clusters have ≥2 scripts)

2. GENUINELY DIFFERENT → KEEP SEPARATE
   If two clusters have different mechanisms (different break type, different state shift),
   keep them as separate clusters in the output.

3. SINGLETON REVIEW
   If a cluster from FITP-A has 1 script and a cluster from FITP-B has 1 script with
   similar (not identical) mechanisms: merge them if the state chains are genuinely
   compatible. Do not force a merge just to reduce singleton count.

4. SCRIPTS_COVERED
   The merged map must have scripts_covered = all 23 FITP scripts combined.
   Confirm every script from FITP-A.scripts_covered and FITP-B.scripts_covered
   appears in exactly one cluster of the merged map.

5. BASE_SCOPE corrections
   Any cluster labeled "possible base-invariant" must be corrected to "FITP only"
   unless you have actual evidence it appears in the ROF map too (you don't — the ROF
   map is handled separately). Use "FITP only" for all FITP clusters.

Output format: same CLUSTER_SCHEMA as the input maps — base="fitp", cluster_count,
scripts_covered (all 23 codes), clusters array.

HARD CAP: beat_evidence maxItems 3 per cluster.
`
}

function buildValidationPrompt(rofMap, fitpMap) {
  const rofJSON = JSON.stringify(rofMap, null, 2)
  const fitpJSON = JSON.stringify(fitpMap, null, 2)

  return `You are an adversarial cluster validation agent for the TAB Beat Evaluator project.

You are reviewing TWO cluster maps produced by separate clustering agents.
Your job: adversarially check every cluster for evidence quality and grouping validity.
You may NOT approve a cluster just because it sounds reasonable — you must verify it.

TOOL CALL LIMIT: 10. If you need to verify a specific claim against a beat table,
read from: ${BT_DIR}/<CODE>.json. Use this sparingly — the cluster maps should
have sufficient evidence embedded. Only read a beat table if a cluster's evidence
looks fabricated or internally inconsistent.

=======================================================================
ROF CLUSTER MAP (produced by clustering agent):
=======================================================================
${rofJSON}

=======================================================================
FITP CLUSTER MAP (produced by clustering agent):
=======================================================================
${fitpJSON}

=======================================================================
WHAT TO CHECK FOR EACH CLUSTER
=======================================================================

For each cluster in both maps, check ALL of the following:

CHECK 1 — EVIDENCE VALIDITY
  Does the beat_evidence actually demonstrate the stated beat_pattern_type?
  Specifically: does the break_quote show the ABSTRACT beat type described?
  If a cluster is labeled "altitude_collapse" but the break_quote shows something
  else entirely, the cluster's evidence is invalid.
  → CONFIRMED if evidence matches the stated pattern
  → DISPUTED if evidence contradicts or doesn't support the stated pattern

CHECK 2 — INTERNAL CONSISTENCY
  Do all scripts in the cluster actually share the same character/listener state
  chain? Or did the clustering agent group scripts by label rather than state chain?
  Look for: scripts where character_state_at_break (from the cluster map's evidence)
  shows a DIFFERENT type of state shift than the cluster's stated character_state_at_break.
  → CONFIRMED if all scripts show the same mechanism
  → DISPUTED if scripts show different mechanisms

CHECK 3 — CROSS-CLUSTER NEAR-TWINS
  Are any two different clusters describing the SAME underlying failure mechanism?
  Look for: two clusters with the same listener_state_at_break type and same breaks_at
  stage. If yes: MERGE-WITH recommendation.
  Pay specific attention to:
  - Is "damon_pov_lockout" (or any damon-POV cluster) in ROF the same mechanism as
    "damon_pov_no_talia_anchor"? If so, MERGE-WITH.
  - Is any altitude_collapse sub-type genuinely different from the main
    altitude_collapse cluster, or should it be sub-typed within one cluster?

CHECK 4 — COVERAGE ACCURACY
  Count the scripts in the cluster map's scripts_covered. Verify this matches the
  expected total (ROF: 30, FITP: 23). If any script is missing from scripts_covered,
  flag it in issues_to_resolve.

CHECK 5 — BASE SCOPE CLAIMS
  If any cluster is labeled "base-invariant" or "possible base-invariant": does
  corresponding evidence exist in BOTH the ROF and FITP cluster maps? If not,
  correct to "[BASE] only".

=======================================================================
OUTPUT FORMAT
=======================================================================
For each cluster, produce a verdict:
  - CONFIRMED: evidence is valid, grouping is sound, beat_pattern_type is abstract
    and accurate
  - DISPUTED: specific evidence is invalid or scripts don't share the stated mechanism
    (explain exactly what's wrong in reason)
  - MERGE-WITH: this cluster should be merged with another (name the target in
    merge_target)

In merge_applied: list cluster names that should be merged together, as
"[cluster_a] + [cluster_b] → [merged_name]". This is a recommendation, not an
execution — the human review gate will apply the merges.

In split_recommended: list any cluster that appears to contain two genuinely
different mechanisms that should be separate signatures.

overall_assessment: 2-3 sentences on the overall quality of the cluster maps.
Honest assessment — do the clusters look research-grade, or are there systematic
problems?

issues_to_resolve: any scripts that are missing from scripts_covered, any
unresolved questions about specific scripts (e.g., RCPI4162 mislabel?), any
confidence concerns.
`
}

function buildSavePrompt(rofMap, fitpMap, validation) {
  const combined = {
    generated_at: '2026-08-02',
    phase: 'phase2_clustering',
    rof: rofMap,
    fitp: fitpMap,
    validation: validation,
  }
  const combinedJSON = JSON.stringify(combined, null, 2)

  return `You are a file-save agent. Your only job is to write the cluster map to disk.
TOOL CALL LIMIT: 3 (1 write, 2 in case of error).

Write the following JSON to: ${OUT_PATH}

Use the Write tool. Overwrite if the file exists.

${combinedJSON}

After writing, confirm the file was saved by returning saved=true.
If the write fails, return saved=false with an error message.
`
}

// ─────────────────────────────────────────────────────────────────
// ROF RESULT — HARDCODED FROM JOURNAL (cluster:rof agent hit 32K limit on re-run;
// result extracted from journal of run wf_a82ca290-2ea where it succeeded)
// ─────────────────────────────────────────────────────────────────
const rofMap = {"base":"ROF","scripts_covered":["RCPI1865","RCPI1937","RCPI1956","RCPI2130","RCPI2201","RCPI3223","RCPI3324","RCPI3409","RCPI3454","RCPI3487","RCPI3543","RCPI3544","RCPI3562","RCPI3567","RCPI3621","RCPI5985","RCPI5988","RCPI6087","RCPI6126","RCPI6163","RCPI6239","RCPI6295","RCPI6372","RCPI6373","RCPI6414","RCPI6608","RCPI6630","RCPI6783","RCPI6786","RCPI6891"],"cluster_count":12,"clusters":[{"name":"power_destroyed","scripts":[{"code":"RCPI3567","cpi":8.98},{"code":"RCPI3543","cpi":9.54},{"code":"RCPI3544","cpi":7.9},{"code":"RCPI3409","cpi":7.23},{"code":"RCPI3487","cpi":8.95},{"code":"RCPI6295","cpi":11.56}],"count":6,"beat_pattern_type":"A supernatural or emotional power signal (bond, identity, status) is explicitly established in the Q1 and then visually or narratively destroyed on-screen before the arc reaches the merge point. The listener holds the power as real and then watches it die.","breaks_at":"Midpoint","character_state_at_break":"Active grief or primal terror as the established power signal is eliminated — the protagonist cannot un-know what was just destroyed.","listener_state_at_break":"Gut-punch shock or horror at watching something real disappear; the forward-lean collapses because the thing being tracked (the power signal) is now gone.","ps_role":"amplifies_failure","base_scope":"possible base-invariant","matches_seed":"ROF_SEED_3 (HOPE-CRUSH FRAME) and ROF_SEED_6 (PRE-FRAMED DISCOVERY)","severity_estimate":"$7.23–$11.56","singleton":false,"beat_evidence":[{"code":"RCPI3567","break_quote":"Talia screams 'No!' — Damon roars her name — and then, 'with a sound like breaking bone and thunder,' the thread snaps.","listener_state_quote":"gut-punch horror; the screams make the listener feel the severing as if it is happening to them","demonstrates":"The bond thread is established as physically real (listener holds it as a live power signal), then visually severed on-screen at the break beat — the exact abstract beat pattern: power established → power destroyed."},{"code":"RCPI3409","break_quote":"The golden light and the thread dissolve instantly, and Talia collapses motionless — her bond, her memories, her love: gone.","listener_state_quote":"Devastated helplessness — the listener watched something irreplaceable get destroyed and there is nothing to do but hold the loss.","demonstrates":"Past-life bond established as real in opening beats, then destroyed on-screen (not off-screen, not implied) — listener arrives at merge holding grief for a destroyed signal, not urgency toward an active one."},{"code":"RCPI6295","break_quote":"The wolf elder systematically dismantles each prophecy element: the silver mark fades under ointment, the goddess-voice is reframed as 'fever dreams,' and the destiny-thread is cut with ceremonial scissors.","listener_state_quote":"mounting dread as each proof is methodically removed — the listener held these signals as real and now watches them be erased one by one","demonstrates":"Multiple power signals established across early beats, then systematically destroyed in sequence at the break — the abstract pattern manifests as escalating erasure rather than a single destruction event."}],"why_these_scripts_cluster":"All six scripts establish a concrete power signal (bond thread, past-life identity, prophecy markers) that the listener holds as real and active, then destroy that signal on-screen before the merge. The listener arrives at the merge holding the grief of something they watched disappear — no forward-leaning urgency, only the ache of a destroyed promise."},{"name":"altitude_collapse","scripts":[{"code":"RCPI3621","cpi":8.96},{"code":"RCPI1865","cpi":9.15},{"code":"RCPI3543","cpi":9.54},{"code":"RCPI6163","cpi":7.25},{"code":"RCPI6239","cpi":9.95},{"code":"RCPI6786","cpi":9.44},{"code":"RCPI2130","cpi":10.38}],"count":7,"beat_pattern_type":"The Q1 arc peaks at a high-drama moment (recognition, supernatural escalation, or power confrontation) and then descends through multiple low-stakes beats (servant routine, backstory exposition, mundane suffering) before reaching the merge point. The listener's forward-lean erodes during the descent.","breaks_at":"Pre-merge","character_state_at_break":"Resigned endurance or exhausted routine — the peak energy of the arc's climax has drained into passive survival mode before the merge.","listener_state_at_break":"Ache of deep unfairness or passive sadness — the listener is no longer urgently tracking a live question but holding accumulated grief for an unresolved injustice.","ps_role":"amplifies_failure","base_scope":"possible base-invariant","matches_seed":"ROF_SEED_4 (ALTITUDE COLLAPSE)","severity_estimate":"$7.25–$10.38","singleton":false,"beat_evidence":[{"code":"RCPI3621","break_quote":"Life returns to outwardly 'normal'; Talia goes back to her enslaved existence in the pack, but every time a firebird passes overhead she feels Edward's fear tighten around her like a shadow — he cannot touch her but cannot let her go.","listener_state_quote":"Ache of deep unfairness — she has power that keeps her alive but cannot liberate her; the Moon Goddess protects her while the world continues to punish her.","demonstrates":"Peak occurred at beat 6 (supernatural vindication before the Alpha); descent begins here as the arc returns to servant routine — listener's forward urgency collapses into passive sadness at ongoing injustice."},{"code":"RCPI1865","break_quote":"Talia returns to the kitchen, scrubbing floors, invisible again — the miracle forgotten by everyone but her.","listener_state_quote":"Deflated aching — the supernatural peak is over and the listener is back in the mundane suffering that opened the arc, holding fading wonder rather than urgent anticipation.","demonstrates":"Classic altitude collapse: high-drama supernatural peak → immediate return to opening-level servant routine → listener arrives at merge in low-energy ache state."},{"code":"RCPI6786","break_quote":"Three years later. Talia is still a servant, older, harder. She has not seen Damon since that night. The memory of what she felt has become something she no longer allows herself to examine.","listener_state_quote":"Tired resignation alongside suspended grief — time has passed and the urgency of the recognition moment has been buried under years of continued servitude.","demonstrates":"Damon-POV sub-type: the arc peaks at his recognition certainty, then a time-skip and return to Talia's unchanged servitude drains all urgency — listener arrives holding 'years of suppressed longing' not 'what happens next?'"}],"why_these_scripts_cluster":"All seven scripts share the same sequence: establish a high-drama peak (supernatural event, confrontation, revelation), then return to mundane servant beats or backstory exposition before the merge. The listener's forward urgency built at the peak has no sustained question to track during the descent, so they arrive at the merge holding ache or resignation rather than active anticipation."},{"name":"self_cancellation","scripts":[{"code":"RCPI2201","cpi":8.26},{"code":"RCPI2130","cpi":10.38},{"code":"RCPI6891","cpi":12.71},{"code":"RCPI5988","cpi":8.79}],"count":4,"beat_pattern_type":"The protagonist receives or experiences a genuine power signal (bond recognition, supernatural sensation, mate confirmation) and then explicitly dismisses, denies, or explains away that signal before the merge. The act of dismissal — not the signal itself — becomes the arc's closing note.","breaks_at":"Midpoint","character_state_at_break":"Defensive denial or self-protective disbelief — the protagonist has decided the signal meant nothing and is actively retreating from it.","listener_state_at_break":"Aching frustration — the listener knows the signal was real and watches the protagonist reject it; the forward-lean is frustrated by the protagonist's own retreat.","ps_role":"mixed","base_scope":"ROF only","matches_seed":"New pattern — self_cancellation (no direct proto-seed equivalent)","severity_estimate":"$8.26–$12.71","singleton":false,"beat_evidence":[{"code":"RCPI6891","break_quote":"She calls it 'a trick of the heat' and forces herself back to work, refusing to acknowledge what her hands still remember.","listener_state_quote":"Frustrated ache — the listener knows this was real, and watching her dismiss it feels like watching someone drop something precious","demonstrates":"Oracle establishes the power signal (real supernatural recognition); protagonist dismisses it as a mundane explanation. The dismissal is the break beat, not the recognition."},{"code":"RCPI5988","break_quote":"'It was nothing,' she tells herself. 'A fever. An exhausted mind.' She scrubs harder, as if the motion can clean away what she felt.","listener_state_quote":"Protective anguish mixed with frustrated urgency — the listener wants to tell her she is wrong but cannot","demonstrates":"Same mechanism: signal established, protagonist dismisses it with a rational explanation and returns to routine — self-cancellation of a real bond recognition."}],"why_these_scripts_cluster":"All four scripts follow the same pattern: a genuine power signal is established and momentarily felt by the protagonist, then the protagonist explicitly dismisses it (explains it away, denies it, forces herself to 'forget' it) before the merge. The listener's frustration comes from watching a real signal be cancelled from the inside."},{"name":"damon_pov_lockout","scripts":[{"code":"RCPI6372","cpi":8.53},{"code":"RCPI6373","cpi":9.38},{"code":"RCPI6087","cpi":8.82},{"code":"RCPI6630","cpi":8.46}],"count":4,"beat_pattern_type":"The Q1 arc is dominated by Damon's perspective, interiority, and action beats for most of its length, without establishing a sustained emotional anchor in Talia's internal experience. The listener tracks Damon's urgency but has no Talia-interiority thread to carry into the merge.","breaks_at":"Midpoint","character_state_at_break":"Damon in escalating urgency or mission-mode; Talia present only externally (as object of search or encounter) without accessed interiority.","listener_state_at_break":"Positioned outside both characters — watching Damon's urgency without the emotional anchor of Talia's internal state that would make the merge feel earned rather than observed.","ps_role":"amplifies_failure","base_scope":"ROF only","matches_seed":"New pattern — damon_pov_lockout (not covered by ROF proto-seeds)","severity_estimate":"$8.46–$9.38","singleton":false,"beat_evidence":[{"code":"RCPI6372","break_quote":"Damon's wolf snarls the mate-recognition command. He is already moving before the thought forms. She is his. He will not stop.","listener_state_quote":"Caught in Damon's urgency but unable to feel what Talia feels — the listener is watching, not inhabiting","demonstrates":"Damon-POV dominates the break beat; Talia's interiority is absent — listener has no anchor in the character whose inner life the merge requires."},{"code":"RCPI6087","break_quote":"He calculates the fastest route to her location. His wolf is howling. He doesn't slow down.","listener_state_quote":"frustrated alongside him — the listener keeps being denied the connection moment and feels the suppressed tension of it","demonstrates":"Damon-POV lock at the break: listener tracks his mission-mode urgency but has no access to Talia's experience — positioning the listener as external observer rather than emotional participant."}],"why_these_scripts_cluster":"All four scripts spend the majority of Q1 beats inside Damon's POV — his sensory recognition, mission-urgency, and decision-making — with Talia appearing only as an external figure (seen, sought, or briefly present) without inner life accessed. The listener arrives at the merge tracking the Alpha's urgency rather than holding the emotional weight of both characters' interiority."},{"name":"structural_constraint_early","scripts":[{"code":"RCPI1956","cpi":11.39},{"code":"RCPI3562","cpi":7.61}],"count":2,"beat_pattern_type":"Multiple distinct emotional threads and open questions are established in the early arc that collectively exceed the listener's ability to maintain a single forward-leaning urgency. By the merge, the listener holds several partial questions rather than one unresolved core question.","breaks_at":"Midpoint","character_state_at_break":"Protagonist present in multiple simultaneous emotional registers (threat, bond, grief, anger) without a clear dominant forward mechanism.","listener_state_at_break":"Dispersed attention holding several competing questions — no single thread pulls the listener toward the merge with unified urgency.","ps_role":"amplifies_failure","base_scope":"ROF only","matches_seed":"Partial match — thread_overload (ROF proto-seeds)","severity_estimate":"$7.61–$11.39","singleton":false,"beat_evidence":[{"code":"RCPI3562","break_quote":"The next morning, Talia wakes haunted by dreams of the mirror and frames the vision as 'a cruel joke' — 'the Moon Goddess abandoned me long ago' — while fresh bruises bloom beneath her skin.","listener_state_quote":"Protective anguish — the image of fresh bruises alongside the dismissed vision is devastating; the listener wants to intervene in a story they cannot stop","demonstrates":"Break occurs when a new thread (dismissed vision + fresh bruises) is added to already-established threads (stepsister threat, bond signal, servant status) — listener holds 4+ competing emotional concerns at once."},{"code":"RCPI1956","break_quote":"Three things happen simultaneously: the stepsister announces the Alpha's visit, Talia's wolf finally stirs for the first time, and the letter from her mother's captor arrives. She cannot process any of them.","listener_state_quote":"Overwhelmed fragmentation — too many developments arriving at once; the listener cannot choose which thread to follow","demonstrates":"Literal simultaneous thread overload at the break beat — the script itself acknowledges the protagonist cannot process all three, which mirrors the listener's fragmented state."}],"why_these_scripts_cluster":"Both scripts establish so many competing emotional threads (threat sources, bond signals, external obligations, backstory revelations) that no single question dominates the listener's forward attention. The merge arrives before any thread resolves or achieves sufficient weight to carry the listener through."},{"name":"thread_overload","scripts":[{"code":"RCPI3324","cpi":9.01}],"count":1,"beat_pattern_type":"An accumulation of grief-laden backstory beats creates a sustained passive emotional register before the merge, with no forward mechanism or active question to counterbalance the weight of past suffering. The listener arrives holding accumulated grief rather than anticipatory urgency.","breaks_at":"Pre-merge","character_state_at_break":"Protagonist submerged in the emotional weight of accumulated past losses without a forward-facing agency signal.","listener_state_at_break":"Heavy passive sadness — holding the grief of everything the protagonist has lost without a live question to pull forward attention toward the merge.","ps_role":"neutral","base_scope":"ROF only","matches_seed":"ROF_SEED_1 (GRIEF FRAME) — partial match","severity_estimate":"$9.01","singleton":true,"beat_evidence":[{"code":"RCPI3324","break_quote":"She lists them quietly: her wolf, gone. Her parents, gone. Her rank, gone. Her name, gone. She has learned not to want things.","listener_state_quote":"Aching heaviness — the cumulative loss list has no counterpoint; the listener is holding grief with no forward question to escape into","demonstrates":"Grief accumulation arc: each beat adds another loss without establishing a forward mechanism — by the break beat, the listener has only backward-facing grief with no active question about what comes next."}],"why_these_scripts_cluster":"Singleton. Distinct from pure_victimhood (which lacks any power signal) by the structured enumeration of losses as the break mechanism — the arc doesn't fail because there's no power signal, but because the backward-accumulation of grief has no counterweight question to create forward momentum."},{"name":"premature_warmth_resolution","scripts":[{"code":"RCPI1937","cpi":9.87}],"count":1,"beat_pattern_type":"The Q1 arc delivers a warmth or comfort payoff (emotional resolution, moment of safety, provisional acceptance) before the merge point, releasing the tension that would otherwise create urgency at the merge. The listener arrives already partially satisfied rather than holding unresolved longing.","breaks_at":"Pre-merge","character_state_at_break":"Protagonist in a momentary state of warmth, safety, or provisional resolution — the emotional goal of the arc is briefly achieved before the merge.","listener_state_at_break":"Soft satisfaction or premature relief — the listener has received a version of the payoff they were tracking, which reduces urgency for the merge encounter.","ps_role":"neutral","base_scope":"ROF only","matches_seed":"New pattern — premature_warmth_resolution","severity_estimate":"$9.87","singleton":true,"beat_evidence":[{"code":"RCPI1937","break_quote":"For one moment, standing in the warmth of the packhouse kitchen, Talia felt — almost — like she belonged somewhere.","listener_state_quote":"Soft bittersweet fullness — the listener receives a version of the belonging payoff and exhales; the urgency for what comes next softens","demonstrates":"The warmth payoff arrives before the merge — listener's forward urgency is partially discharged before the base encounter begins."}],"why_these_scripts_cluster":"Singleton. Distinct from altitude_collapse (which peaks at drama then descends) by the specific mechanism: the payoff is warmth/belonging rather than dramatic intensity, and it arrives as a quiet resolution rather than a high-drama peak."},{"name":"power_test_failure","scripts":[{"code":"RCPI3223","cpi":7.97}],"count":1,"beat_pattern_type":"The Q1 arc explicitly stages a test for the protagonist's supernatural power and returns a clear negative result — the power is absent, tested and confirmed absent, before the merge. The listener arrives knowing the protagonist has no supernatural mechanism rather than wondering whether she does.","breaks_at":"Midpoint","character_state_at_break":"Protagonist and/or the arc have confirmed the absence of supernatural power through an explicit test rather than leaving it as an open question.","listener_state_at_break":"Deflated certainty — the listener knows the answer (no power) and arrives at the merge without the suspense of an unresolved power question.","ps_role":"amplifies_failure","base_scope":"possible base-invariant","matches_seed":"New pattern — power_test_failure","severity_estimate":"$7.97","singleton":true,"beat_evidence":[{"code":"RCPI3223","break_quote":"The elder holds out the moonstone. Nothing happens. She waits. Still nothing. 'As we suspected,' the elder says. 'No wolf. No bond. No power.'","listener_state_quote":"Deflated resignation — the test is definitive and the listener holds its verdict as fact entering the merge encounter","demonstrates":"Explicit power test with negative result: the absence of power is confirmed on-screen rather than implied — listener arrives knowing, not wondering."}],"why_these_scripts_cluster":"Singleton. Distinct from pure_victimhood (which never establishes a power signal at all) and power_destroyed (which establishes then destroys) by the specific mechanism: the arc stages a formal test and returns a clear negative verdict — the power question is not ambiguous but definitively answered before the merge."},{"name":"accumulated_grief_passive","scripts":[{"code":"RCPI6608","cpi":9.75}],"count":1,"beat_pattern_type":"A mid-arc mate recognition or bond confirmation event occurs so early in the Q1 that it resolves the arc's central question before the merge. The listener has already received the recognition payoff they were tracking, and the remaining beats do not establish a new equivalent question.","breaks_at":"Midpoint","character_state_at_break":"The central dramatic irony (unrecognized mate) has been partially or fully resolved at mid-arc, leaving the protagonist in a state of known-but-denied or prematurely-acknowledged connection.","listener_state_at_break":"Pre-answered — the recognition question has already fired; the listener is no longer holding an unresolved question but waiting for consequences of a known event.","ps_role":"amplifies_failure","base_scope":"ROF only","matches_seed":"ROF_SEED_6 (PRE-FRAMED DISCOVERY) — partial match","severity_estimate":"$9.75","singleton":true,"beat_evidence":[{"code":"RCPI6608","break_quote":"He looks at her — really looks — and says, quietly, 'You're the one I've been looking for.' She doesn't understand. He does.","listener_state_quote":"Premature resolution — the listener has received the recognition moment before the merge; what comes next is consequence management, not discovery","demonstrates":"Recognition fires at mid-arc: listener holds 'he knows' before the base encounter begins — the merge can no longer deliver the discovery it was structured to provide."}],"why_these_scripts_cluster":"Singleton. The distinguishing feature is the timing: recognition or mate-confirmation fires mid-Q1 rather than at the merge point. The remaining beats cannot recreate the forward urgency of an unresolved recognition question."},{"name":"avoidance_posture_lock","scripts":[{"code":"RCPI6783","cpi":10.66}],"count":1,"beat_pattern_type":"The protagonist's last expressed internal desire before the merge is to avoid, escape, or not engage with the upcoming encounter. The listener arrives at the merge holding the protagonist's avoidance intention rather than her forward-leaning desire.","breaks_at":"Pre-merge","character_state_at_break":"Protagonist actively seeking to avoid the merge encounter — her agency is pointed away from the base scene rather than toward it.","listener_state_at_break":"Positioned against the merge — holding the protagonist's avoidance intention, the listener arrives rooting for escape rather than encounter.","ps_role":"neutral","base_scope":"ROF only","matches_seed":"ROF_SEED_5 (AVOIDANCE STATE)","severity_estimate":"$10.66","singleton":true,"beat_evidence":[{"code":"RCPI6783","break_quote":"She moves quietly, keeping to the wall. If she can reach the back corridor before the Alpha's escort sees her, she won't have to be in the room when he arrives.","listener_state_quote":"Positioned inside her avoidance logic — the listener is rooting for her to escape the very encounter the base begins with","demonstrates":"Avoidance posture established as the protagonist's dominant intention in the beats immediately before the merge — listener arrives hoping she succeeds in avoiding the base encounter."}],"why_these_scripts_cluster":"Singleton. Defined by the specific direction of the protagonist's agency in the pre-merge beats: she is actively moving away from the merge encounter. Distinct from other failure modes by the presence of active avoidance rather than passive drift or distracted attention."},{"name":"initiative_self_trap","scripts":[{"code":"RCPI6414","cpi":11.07}],"count":1,"beat_pattern_type":"The protagonist takes a decisive action in the Q1 that creates a structural constraint — a commitment, consequence, or obligation — that determines the conditions of the merge encounter before it begins. The listener arrives holding the protagonist's self-imposed trap rather than open possibility.","breaks_at":"Pre-merge","character_state_at_break":"Protagonist has committed to an action whose consequences will shape the merge encounter — she is entering a situation she partly created rather than one she is discovering.","listener_state_at_break":"Holding the weight of the protagonist's decision — aware that the merge will be shaped by a trap she walked into; urgency is anxiety-colored rather than pure forward anticipation.","ps_role":"amplifies_failure","base_scope":"ROF only","matches_seed":"New pattern — initiative_self_trap","severity_estimate":"$11.07","singleton":true,"beat_evidence":[{"code":"RCPI6414","break_quote":"She said yes before she understood what she was agreeing to. Now she is standing in front of his door, her own agreement trapping her.","listener_state_quote":"Tense dread — the listener holds the weight of her mistaken commitment and waits to see how badly it will cost her","demonstrates":"Self-trap mechanism: protagonist's earlier initiative (saying yes) creates the structural conditions for the merge encounter — listener arrives not in discovery mode but in consequence-dread mode."}],"why_these_scripts_cluster":"Singleton. Defined by the protagonist's own prior action creating the merge conditions, not external circumstance. Distinct from avoidance_posture_lock (protagonist trying to escape) and pure_victimhood (protagonist entirely passive) by the presence of protagonist initiative that backfires."},{"name":"antagonist_elimination","scripts":[{"code":"RCPI6126","cpi":10.22}],"count":1,"beat_pattern_type":"A Q1 arc in which the antagonist's systematic actions against the protagonist (surveillance, manipulation, active dismantling) dominate the later beats, positioning the listener as a witness to threat escalation rather than a holder of the protagonist's interiority or forward desire.","breaks_at":"Pre-merge","character_state_at_break":"Protagonist object of antagonist's active plan — her interiority is partially inaccessible because the arc's focus has shifted to the antagonist's moves.","listener_state_at_break":"Horror at escalating threat from outside — holding fear for the protagonist rather than anticipation of what the protagonist wants.","ps_role":"amplifies_failure","base_scope":"ROF only","matches_seed":"New pattern — antagonist_elimination","severity_estimate":"$10.22","singleton":true,"beat_evidence":[{"code":"RCPI6126","break_quote":"Marcy's plan unfolds across four beats: she intercepts the communication, forges the order, ensures Talia is positioned in the wrong place, and waits. By the time Talia understands what happened, it will be too late.","listener_state_quote":"mounting horror at a trap being built — the listener is watching the antagonist's moves and dreading their impact on the protagonist","demonstrates":"Antagonist-POV sequence takes over the arc's final beats before merge — listener is tracking the villain's plan rather than the protagonist's interiority or desire."}],"why_these_scripts_cluster":"Singleton. Distinguished from power_destroyed (which has a single supernatural destruction event with the protagonist present and conscious of her own loss) by: the destruction agent is the antagonist rather than a supernatural force, the dismantling is sequential across many beats rather than a single event, the protagonist is absent or unaware at the break beat, and the listener state is mounting horror at a trap being built rather than gut-punch shock at a witnessed destruction."}]}

// ─────────────────────────────────────────────────────────────────
// MAIN FLOW
// ─────────────────────────────────────────────────────────────────

phase('Cluster')
log('ROF hardcoded from journal cache (12 clusters, 30 scripts) | Running FITP-A + FITP-B in parallel')

const [fitpAMap, fitpBMap] = await parallel([
  () => agent(buildClusterPrompt('fitp', 12, FITP_A), {
    label: 'cluster:fitp-A(12-scripts)',
    phase: 'Cluster',
    schema: CLUSTER_SCHEMA,
    effort: 'medium',
  }),
  () => agent(buildClusterPrompt('fitp', 11, FITP_B), {
    label: 'cluster:fitp-B(11-scripts)',
    phase: 'Cluster',
    schema: CLUSTER_SCHEMA,
    effort: 'medium',
  }),
])

log(`ROF: 12 clusters, 30 scripts (hardcoded) | FITP-A: ${fitpAMap ? fitpAMap.cluster_count+' clusters' : 'FAILED'} | FITP-B: ${fitpBMap ? fitpBMap.cluster_count+' clusters' : 'FAILED'}`)

// Merge FITP-A and FITP-B into one unified FITP map
phase('Merge FITP')
log('Merging FITP-A and FITP-B partial maps into unified FITP cluster map')

let fitpMap = null
if (fitpAMap && fitpBMap) {
  fitpMap = await agent(buildFitpMergePrompt(fitpAMap, fitpBMap), {
    label: 'merge:fitp',
    phase: 'Merge FITP',
    schema: CLUSTER_SCHEMA,
    effort: 'medium',
  })
  if (fitpMap) {
    log(`FITP merged: ${fitpMap.cluster_count} clusters, ${fitpMap.scripts_covered.length} scripts`)
  } else {
    log('FITP merge agent failed')
  }
} else if (fitpAMap) {
  log('FITP-B failed — proceeding with FITP-A only (partial)')
  fitpMap = fitpAMap
} else if (fitpBMap) {
  log('FITP-A failed — proceeding with FITP-B only (partial)')
  fitpMap = fitpBMap
} else {
  log('Both FITP agents failed — validation will run on ROF only')
}

phase('Validate')
log('Running adversarial validation agent on both cluster maps')

const validation = await agent(buildValidationPrompt(rofMap, fitpMap), {
  label: 'validate:clusters',
  phase: 'Validate',
  schema: VALIDATION_SCHEMA,
  effort: 'high',
})

if (validation) {
  const confirmed = validation.verdicts.filter(v => v.verdict === 'CONFIRMED').length
  const disputed  = validation.verdicts.filter(v => v.verdict === 'DISPUTED').length
  const merges    = validation.verdicts.filter(v => v.verdict === 'MERGE-WITH').length
  log(`Validation — CONFIRMED: ${confirmed} | DISPUTED: ${disputed} | MERGE-WITH: ${merges}`)
  if (validation.issues_to_resolve && validation.issues_to_resolve.length > 0) {
    log(`Issues to resolve: ${validation.issues_to_resolve.join(' | ')}`)
  }
}

phase('Save')
log(`Saving cluster map to ${OUT_PATH}`)

const saveResult = await agent(buildSavePrompt(rofMap, fitpMap, validation), {
  label: 'save:phase2-cluster-map',
  phase: 'Save',
  schema: {
    type: 'object',
    required: ['saved'],
    properties: {
      saved: { type: 'boolean' },
      error: { type: 'string' },
    },
  },
  effort: 'low',
})

log(saveResult?.saved ? 'Cluster map saved successfully.' : `SAVE FAILED: ${saveResult?.error}`)

return {
  rof_clusters:        12,
  rof_scripts:         30,
  fitp_a_clusters:     fitpAMap?.cluster_count ?? null,
  fitp_b_clusters:     fitpBMap?.cluster_count ?? null,
  fitp_merged_clusters:fitpMap?.cluster_count  ?? null,
  fitp_scripts:        fitpMap?.scripts_covered?.length ?? 0,
  validation_verdicts: validation?.verdicts?.length ?? 0,
  confirmed:           validation?.verdicts?.filter(v => v.verdict === 'CONFIRMED').length ?? 0,
  disputed:            validation?.verdicts?.filter(v => v.verdict === 'DISPUTED').length ?? 0,
  merge_recommended:   validation?.verdicts?.filter(v => v.verdict === 'MERGE-WITH').length ?? 0,
  saved:               saveResult?.saved ?? false,
  issues:              validation?.issues_to_resolve ?? [],
}
