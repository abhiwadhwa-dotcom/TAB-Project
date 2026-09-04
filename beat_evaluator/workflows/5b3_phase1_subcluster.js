export const meta = {
  name: '5b3-phase1-subcluster',
  description: 'Phase 1 of 5B-3: Sub-cluster 53 loser beat tables by failure mechanism using break-point detection (character state + listener state + PS exit state)',
  phases: [
    { title: 'Sub-Cluster', detail: '14 parallel agents (8 ROF + 6 FITP), 4 scripts each, reads beat tables + PS extractions directly' },
  ],
}

// =============================================================================
// HARDCODED SCRIPT DATA
// Source: inventory.json — status "Done — Loser Pass", base in (rof, extended_rof, fitp)
// Counts: 30 ROF + 23 FITP = 53 total
// =============================================================================

const ROF_LOSERS = [
  {code: 'RCPI1865', cpi: 11.12}, {code: 'RCPI1937', cpi: 7.19},
  {code: 'RCPI1956', cpi: 7.98},  {code: 'RCPI2130', cpi: 8.53},
  {code: 'RCPI2201', cpi: 10.42}, {code: 'RCPI3223', cpi: 9.40},
  {code: 'RCPI3324', cpi: 9.55},  {code: 'RCPI3409', cpi: 7.23},
  {code: 'RCPI3454', cpi: 10.11}, {code: 'RCPI3487', cpi: 12.37},
  {code: 'RCPI3543', cpi: 7.33},  {code: 'RCPI3544', cpi: 12.64},
  {code: 'RCPI3562', cpi: 7.61},  {code: 'RCPI3567', cpi: 8.98},
  {code: 'RCPI3621', cpi: 8.96},  {code: 'RCPI5985', cpi: 9.34},
  {code: 'RCPI5988', cpi: 8.79},  {code: 'RCPI6087', cpi: 8.82},
  {code: 'RCPI6126', cpi: 10.22}, {code: 'RCPI6163', cpi: 7.25},
  {code: 'RCPI6239', cpi: 10.03}, {code: 'RCPI6295', cpi: 7.20},
  {code: 'RCPI6372', cpi: 7.61},  {code: 'RCPI6373', cpi: 10.29},
  {code: 'RCPI6414', cpi: 10.29}, {code: 'RCPI6608', cpi: 9.60},
  {code: 'RCPI6630', cpi: 8.67},  {code: 'RCPI6783', cpi: 10.13},
  {code: 'RCPI6786', cpi: 8.43},  {code: 'RCPI6891', cpi: 8.64},
]

const FITP_LOSERS = [
  {code: 'RCPI2600', cpi: 12.16}, {code: 'RCPI2602', cpi: 11.33},
  {code: 'RCPI3259', cpi: 11.30}, {code: 'RCPI3381', cpi: 8.01},
  {code: 'RCPI3449', cpi: 9.25},  {code: 'RCPI3496', cpi: 7.29},
  {code: 'RCPI3777', cpi: 9.33},  {code: 'RCPI3978', cpi: 8.60},
  {code: 'RCPI4027', cpi: 8.37},  {code: 'RCPI4042', cpi: 8.05},
  {code: 'RCPI4057', cpi: 8.64},  {code: 'RCPI4162', cpi: 7.00},
  {code: 'RCPI4643', cpi: 10.16}, {code: 'RCPI4982', cpi: 10.18},
  {code: 'RCPI5311', cpi: 8.01},  {code: 'RCPI5344', cpi: 8.45},
  {code: 'RCPI5345', cpi: 9.67},  {code: 'RCPI5363', cpi: 8.76},
  {code: 'RCPI5430', cpi: 8.13},  {code: 'RCPI5443', cpi: 8.75},
  {code: 'RCPI5605', cpi: 11.40}, {code: 'RCPI5650', cpi: 7.31},
  {code: 'RCPI5782', cpi: 7.58},
]

// PS extraction files confirmed missing — skip PS read for these, note in output
const MISSING_PS = ['RCPI1937', 'RCPI1956', 'RCPI3324']

const BT_DIR  = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
const PS_DIR  = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/ps_extractions'

// =============================================================================
// SCHEMA
// =============================================================================

const SUBCLUSTER_SCHEMA = {
  type: 'object',
  required: ['base', 'batch_num', 'scripts_analyzed', 'script_analyses', 'preliminary_clusters'],
  properties: {
    base:             { type: 'string' },
    batch_num:        { type: 'integer' },
    scripts_analyzed: { type: 'array', items: { type: 'string' } },
    scripts_not_analyzed: { type: 'array', items: { type: 'string' } },
    script_analyses: {
      type: 'array',
      items: {
        type: 'object',
        required: ['code', 'cpi', 'ps_exit_state', 'ps_role', 'break_beat_number',
                   'break_stage', 'break_what_happens',
                   'character_state_before_break', 'character_state_at_break', 'character_state_at_merge',
                   'listener_state_before_break', 'listener_state_at_break', 'listener_state_at_merge',
                   'q1_boundary_text', 'cluster_hypothesis', 'confidence'],
        properties: {
          code:                        { type: 'string' },
          cpi:                         { type: 'number' },
          ps_exit_state:               { type: 'string', description: 'Last PS move listener_state, or "PS extraction unavailable"' },
          ps_role:                     { type: 'string', enum: ['amplifies_failure', 'neutral', 'PS-primary'] },
          break_beat_number:           { type: 'integer', description: 'Beat number where listener_state shifts from forward-lean to passive. 0 if PS-primary.' },
          break_stage:                 { type: 'string', enum: ['Opening', 'Midpoint', 'Pre-merge', 'PS-primary'] },
          break_what_happens:          { type: 'string', description: 'Verbatim what_happens at the break beat' },
          character_state_before_break:{ type: 'string', description: 'underlying_emotion 1-2 beats before break (verbatim)' },
          character_state_at_break:    { type: 'string', description: 'underlying_emotion at the break beat (verbatim)' },
          character_state_at_merge:    { type: 'string', description: 'underlying_emotion at the final beat before q1_boundary_text' },
          listener_state_before_break: { type: 'string', description: 'listener_state 1-2 beats before break (verbatim)' },
          listener_state_at_break:     { type: 'string', description: 'listener_state at the break beat (verbatim)' },
          listener_state_at_merge:     { type: 'string', description: 'listener_state at the final beat before q1_boundary_text' },
          q1_boundary_text:            { type: 'string', description: 'Verbatim q1_boundary_text field from beat table JSON' },
          cluster_hypothesis:          { type: 'string', description: 'One of the named hypotheses or "new:[short_name]"' },
          confidence:                  { type: 'string', enum: ['high', 'medium', 'low'] },
        },
      },
    },
    preliminary_clusters: {
      type: 'array',
      items: {
        type: 'object',
        required: ['name', 'scripts', 'break_stage', 'shared_mechanism', 'ps_role', 'singleton'],
        properties: {
          name:             { type: 'string' },
          scripts:          { type: 'array', items: { type: 'string' } },
          break_stage:      { type: 'string', enum: ['Opening', 'Midpoint', 'Pre-merge', 'PS-primary'] },
          shared_mechanism: { type: 'string', description: '2 sentences: the specific beat sequence these scripts share and why it breaks the arc' },
          ps_role:          { type: 'string', enum: ['amplifies_failure', 'neutral', 'PS-primary', 'mixed'] },
          singleton:        { type: 'boolean' },
        },
      },
    },
  },
}

// =============================================================================
// PROMPT BUILDER
// =============================================================================

function buildPrompt(scripts, base, batchNum, totalBatches) {
  const baseName = base === 'rof' ? 'ROF (Ring of Fire)' : 'FITP (First Time Punishment)'

  const scriptLines = scripts.map(s => {
    const missingPS = MISSING_PS.includes(s.code)
    return `  ${s.code} | CPI: $${s.cpi.toFixed(2)}
    Beat table:    ${BT_DIR}/${s.code}.json
    PS extraction: ${missingPS
      ? 'MISSING — do NOT attempt to read, set ps_exit_state = "PS extraction unavailable"'
      : `${PS_DIR}/${s.code}.json`}`
  }).join('\n\n')

  return `You are a beat pattern sub-clustering agent for the TAB Beat Evaluator project.

BASE: ${baseName}
BATCH: ${batchNum} of ${totalBatches}
TOTAL SCRIPTS IN THIS BATCH: ${scripts.length}

TOOL CALL LIMIT: 25. Every file read uses 1 tool call. You have ${scripts.length} beat tables + up to ${scripts.length} PS files = ${scripts.length * 2} reads maximum. This fits comfortably within 25. If you cannot complete all scripts within 25 tool calls, list remaining codes in scripts_not_analyzed — do NOT skip returning structured output.

=== SCRIPTS TO ANALYZE ===
${scriptLines}
=== END SCRIPTS ===

=======================================================================
YOUR TASK
=======================================================================
For each script: find the Q1 arc break point, extract character state + listener state + PS exit state, assign to a failure cluster hypothesis.

This is beat-first analysis — not template matching. You are finding WHERE and HOW the arc breaks at the beat level.

=======================================================================
STEP 1 — READ BEAT TABLE (1 tool call per script)
File: ${BT_DIR}/RCPIXXXX.json

Fields you need from every beat:
  - n: beat number
  - what_happens: the story event
  - underlying_emotion: what the CHARACTER feels (→ character state chain)
  - listener_state: what the listener is experiencing (→ listener state chain)

Top-level fields you need:
  - q1_boundary_text: verbatim last line of Q1 — what the listener holds when the base starts
=======================================================================

=======================================================================
STEP 2 — READ PS EXTRACTION (1 tool call per script — skip if MISSING)
File: ${PS_DIR}/RCPIXXXX.json

Field you need:
  - moves[]: array of PS moves
  - moves[last index].listener_state → PS EXIT STATE
    This is what state the listener ENTERS Q1 with, before beat 1 begins.

If the PS file is listed as MISSING above: set ps_exit_state = "PS extraction unavailable"
=======================================================================

=======================================================================
STEP 3 — FIND THE BREAK POINT (do this for every script)

Read the listener_state column beat by beat: beat 1, beat 2, beat 3...

You are looking for the shift:
  FROM: active forward-lean — listener is "watching for X", "leaning toward Y", "holding question Z", "waiting to see if..."
  TO:   passive backward-lean — listener is "processing what happened", "grieving", "resigned", "confused", "holding a loss"

The beat where this shift occurs = the break beat.

NOTE the beat number. That is break_beat_number.

STAGE ASSIGNMENT based on break beat position:
  *** RETIRED 2026-09-04 — DO NOT REUSE THIS BLOCK. ***
  Stage division is now the winner rule, locked in architecture.md / tool_spec.md: read
  listener_state beat by beat and use its transitions; never fixed beat numbers or proportions.
  Kept only as the record of how the failure signatures' existing stage labels were produced.
  Opening stage:   break occurs in first third of beats (approximately beats 1-4)
  Midpoint stage:  break occurs in middle third (approximately beats 5-8)
  Pre-merge stage: break occurs in final third (last 3 beats before q1_boundary_text)

IF the listener_state never shifts to passive (arc stays flat or confused throughout from beat 1):
  Check the PS exit state — if the PS delivered a broken entry state, this is a PS-primary failure.
  Set break_stage = "PS-primary", break_beat_number = 0.

IF listener_state is consistently passive from beat 1 even though PS exit state was neutral:
  The failure started in the very opening beats. Set break_stage = "Opening", break_beat_number = 1.
=======================================================================

=======================================================================
STEP 4 — EXTRACT CHARACTER STATE AT AND AROUND THE BREAK

Read underlying_emotion for:
  - 1-2 beats BEFORE the break beat → character_state_before_break
  - The break beat itself → character_state_at_break
  - The LAST beat (just before q1_boundary_text) → character_state_at_merge

Quote verbatim or near-verbatim from the underlying_emotion field. Do not paraphrase into generic labels.
=======================================================================

=======================================================================
STEP 5 — EXTRACT LISTENER STATE AT AND AROUND THE BREAK

Read listener_state for:
  - 1-2 beats BEFORE the break beat → listener_state_before_break
  - The break beat itself → listener_state_at_break
  - The LAST beat (just before q1_boundary_text) → listener_state_at_merge

Quote verbatim or near-verbatim from the listener_state field.
=======================================================================

=======================================================================
CLUSTER HYPOTHESES — assign each script to the best match (or propose new)
=======================================================================

pure_victimhood
  No power signal established in Q1. Arc is entirely suffering with no forward mechanism.
  Listener arrives at merge with no irony gap — nothing to watch for, nothing loaded.
  Listener state at break: resigned, helpless, sympathetic but not forward-leaning.

power_destroyed
  A power signal IS established (bond sensation, wolf stir, recognition flash, oracle connection)
  but then visually destroyed on screen before merge — oracle severs the bond, awakening test
  explicitly fails on screen, power is shown as permanently gone.
  The listener watched the forward mechanism die. Break = the destruction beat.

power_absent_tested
  Power is explicitly tested for (awakening ceremony, wolf-call test, bloodline ritual)
  and shown to be absent. Different from power_destroyed — the signal was never established,
  just tested and confirmed missing. Listener held hope for the test; break = the failed result.

altitude_collapse
  Q1 peaks at a high-drama moment (rogue wolf attack, supernatural revelation, major confrontation)
  then DESCENDS through mundane servant beats before merge (time skip, chores, recovery routine).
  Listener urgency was installed at the peak but actively drained by the descent.
  Break = the first beat after the peak where the arc descends.

posture_mismatch
  Talia's last expressed desire or action before merge is to AVOID the encounter.
  She prays/hopes/plans that Damon won't be there, tries to leave quickly, wants to go unnoticed.
  Listener mirrors her avoidance instead of leaning toward the merge.
  Break = the beat where Talia's avoidance desire is established.

self_cancellation
  Talia explicitly dismisses or explains away her own power signal.
  ("It was just the heat", "I must have imagined it", "That couldn't have been real".)
  The listener's forward-lean is cancelled by the character's own rationalization.
  Break = the cancellation beat.

thread_overload
  Too many open questions or competing emotional threads planted before merge.
  Listener cannot hold them all; urgency disperses across threads instead of concentrating.
  No single dominant question drives listener forward at merge.

PS-primary
  Q1 beats are structurally sound — listener_state shows forward-lean through most beats.
  But the PS exit state delivered wrong entry state (grief, resignation, confusion, spent urgency)
  before Q1 begins. The failure is in the PS entry state, not in the Q1 beats themselves.
  Set ps_role = "PS-primary".

New pattern (if none of the above fits):
  Set cluster_hypothesis = "new:[short descriptive name]"
  The shared_mechanism field in your preliminary cluster should explain what this new pattern is.

PS ROLE (separate from hypothesis — assess for every script):
  "amplifies_failure": PS delivered an already-weakened entry state that made the Q1 failure worse
  "neutral": PS delivered adequate entry state; failure is purely in Q1 beats
  "PS-primary": Q1 beats are OK but PS delivered wrong entry state — the PS is the root failure
=======================================================================

=======================================================================
FORMING PRELIMINARY CLUSTERS
=======================================================================

After analyzing all scripts:
  - Group scripts that share the same cluster_hypothesis into one preliminary cluster
  - If a hypothesis has only 1 script: still create a cluster, mark singleton = true
  - Name the cluster by its mechanism (descriptive, not just the hypothesis code)
  - shared_mechanism: 2 sentences — what specific beat sequence or mechanism these scripts share,
    and why that sequence breaks both character and listener arcs. Be concrete.
  - ps_role for the cluster: if all scripts share same PS role, use it; if mixed, use "mixed"
=======================================================================

=======================================================================
FINAL AUDIT — MANDATORY before returning output
=======================================================================

List all RCPI codes from your scripts input: ${scripts.map(s => s.code).join(', ')}

Confirm EVERY code appears in script_analyses.
Any code missing from script_analyses → add to scripts_not_analyzed with reason (e.g., "tool call limit reached").

Check: does every code in script_analyses also appear in exactly one preliminary cluster's scripts list?
If a code is in script_analyses but not in any cluster → place it in the closest matching cluster or create a singleton.

Do NOT return with any code unaccounted for.
=======================================================================`
}

// =============================================================================
// BATCH CONSTRUCTION
// ROF: 4 batches of [8, 8, 8, 6]
// FITP: 3 batches of [8, 8, 7]
// =============================================================================

function chunk(arr, size) {
  const out = []
  for (let i = 0; i < arr.length; i += size) out.push(arr.slice(i, i + size))
  return out
}

const rofBatches  = chunk(ROF_LOSERS, 4)   // 8 batches of [4,4,4,4,4,4,4,2]
const fitpBatches = chunk(FITP_LOSERS, 4)  // 6 batches of [4,4,4,4,4,3]

log(`5B-3 Phase 1 — Sub-clustering`)
log(`ROF: ${ROF_LOSERS.length} scripts in ${rofBatches.length} batches | FITP: ${FITP_LOSERS.length} scripts in ${fitpBatches.length} batches`)
log(`Total agents: ${rofBatches.length + fitpBatches.length} | Tool call cap per agent: 25`)

// =============================================================================
// RUN ALL SUB-CLUSTER AGENTS IN PARALLEL
// =============================================================================

phase('Sub-Cluster')

const allAgents = [
  ...rofBatches.map((scripts, i) => () =>
    agent(
      buildPrompt(scripts, 'rof', i + 1, rofBatches.length),
      {
        label: `subcluster:rof:batch${i + 1}(${scripts.map(s => s.code).join(',')})`,
        phase: 'Sub-Cluster',
        schema: SUBCLUSTER_SCHEMA,
        effort: 'high',
      }
    )
  ),
  ...fitpBatches.map((scripts, i) => () =>
    agent(
      buildPrompt(scripts, 'fitp', i + 1, fitpBatches.length),
      {
        label: `subcluster:fitp:batch${i + 1}(${scripts.map(s => s.code).join(',')})`,
        phase: 'Sub-Cluster',
        schema: SUBCLUSTER_SCHEMA,
        effort: 'high',
      }
    )
  ),
]

const results = await parallel(allAgents)

// =============================================================================
// COMPILE RESULTS
// =============================================================================

const rofResults  = results.slice(0, rofBatches.length)
const fitpResults = results.slice(rofBatches.length)

const succeeded = results.filter(Boolean).length
const failed    = results.filter(r => !r).length

log(`Sub-clustering complete: ${succeeded}/${results.length} agents succeeded, ${failed} failed`)

// Tally coverage
const allROFAnalyzed     = rofResults.filter(Boolean).flatMap(r => r.scripts_analyzed)
const allFITPAnalyzed    = fitpResults.filter(Boolean).flatMap(r => r.scripts_analyzed)
const allROFNotAnalyzed  = rofResults.filter(Boolean).flatMap(r => r.scripts_not_analyzed || [])
const allFITPNotAnalyzed = fitpResults.filter(Boolean).flatMap(r => r.scripts_not_analyzed || [])

log(`ROF coverage: ${allROFAnalyzed.length}/30 analyzed, ${allROFNotAnalyzed.length} not analyzed`)
log(`FITP coverage: ${allFITPAnalyzed.length}/23 analyzed, ${allFITPNotAnalyzed.length} not analyzed`)

if (allROFNotAnalyzed.length > 0)  log(`ROF not analyzed: ${allROFNotAnalyzed.join(', ')}`)
if (allFITPNotAnalyzed.length > 0) log(`FITP not analyzed: ${allFITPNotAnalyzed.join(', ')}`)

// Summarize preliminary clusters per base
const rofClusters  = rofResults.filter(Boolean).flatMap(r => r.preliminary_clusters || [])
const fitpClusters = fitpResults.filter(Boolean).flatMap(r => r.preliminary_clusters || [])

log(`ROF preliminary clusters: ${rofClusters.length} (before merge)`)
rofClusters.forEach(c => log(`  ROF: "${c.name}" — ${c.scripts.length} scripts — ${c.break_stage} — ps_role: ${c.ps_role}`))
log(`FITP preliminary clusters: ${fitpClusters.length} (before merge)`)
fitpClusters.forEach(c => log(`  FITP: "${c.name}" — ${c.scripts.length} scripts — ${c.break_stage} — ps_role: ${c.ps_role}`))

// =============================================================================
// RETURN FULL STRUCTURED RESULTS FOR PHASE 2
// =============================================================================

return {
  summary: {
    rof_analyzed:      allROFAnalyzed.length,
    rof_not_analyzed:  allROFNotAnalyzed,
    fitp_analyzed:     allFITPAnalyzed.length,
    fitp_not_analyzed: allFITPNotAnalyzed,
    rof_cluster_count:  rofClusters.length,
    fitp_cluster_count: fitpClusters.length,
    agents_succeeded: succeeded,
    agents_failed:    failed,
  },
  rof_batches:  rofResults,
  fitp_batches: fitpResults,
  rof_preliminary_clusters:  rofClusters,
  fitp_preliminary_clusters: fitpClusters,
}
