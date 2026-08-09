// HISTORICAL INSTANCE — one-off batch 5 fix run for TAB Phase 1 sub-clustering. Not reusable. See 5b3_phase1_subcluster.js for the reusable version.
export const meta = {
  name: '5b3-phase1-batch5-fix',
  description: 'Re-run ROF batch 5 as 2×2 scripts — RCPI5988/6087 and RCPI6126/6163 hit 32K token limit in 4-script batch',
  phases: [
    { title: 'Sub-Cluster', detail: '2 agents × 2 scripts each (high beat-count scripts split to stay under token limit)' },
  ],
}

const BT_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
const PS_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/ps_extractions'

const BATCH_5A = [
  {code: 'RCPI5988', cpi: 8.79},
  {code: 'RCPI6087', cpi: 8.82},
]
const BATCH_5B = [
  {code: 'RCPI6126', cpi: 10.22},
  {code: 'RCPI6163', cpi: 7.25},
]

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
          ps_exit_state:               { type: 'string' },
          ps_role:                     { type: 'string', enum: ['amplifies_failure', 'neutral', 'PS-primary'] },
          break_beat_number:           { type: 'integer' },
          break_stage:                 { type: 'string', enum: ['Opening', 'Midpoint', 'Pre-merge', 'PS-primary'] },
          break_what_happens:          { type: 'string' },
          character_state_before_break:{ type: 'string' },
          character_state_at_break:    { type: 'string' },
          character_state_at_merge:    { type: 'string' },
          listener_state_before_break: { type: 'string' },
          listener_state_at_break:     { type: 'string' },
          listener_state_at_merge:     { type: 'string' },
          q1_boundary_text:            { type: 'string' },
          cluster_hypothesis:          { type: 'string' },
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
          shared_mechanism: { type: 'string' },
          ps_role:          { type: 'string', enum: ['amplifies_failure', 'neutral', 'PS-primary', 'mixed'] },
          singleton:        { type: 'boolean' },
        },
      },
    },
  },
}

function buildPrompt(scripts, batchLabel) {
  const scriptLines = scripts.map(s =>
    `  ${s.code} | CPI: $${s.cpi.toFixed(2)}
    Beat table:    ${BT_DIR}/${s.code}.json
    PS extraction: ${PS_DIR}/${s.code}.json`
  ).join('\n\n')

  return `You are a beat pattern sub-clustering agent for the TAB Beat Evaluator project.

BASE: ROF (Ring of Fire)
BATCH: ${batchLabel}
TOTAL SCRIPTS IN THIS BATCH: ${scripts.length}
NOTE: These scripts have high beat counts (23-28 beats each) — read carefully, do not rush.

TOOL CALL LIMIT: 25. You have ${scripts.length} beat tables + ${scripts.length} PS files = ${scripts.length * 2} reads. Fits within 25.

=== SCRIPTS TO ANALYZE ===
${scriptLines}
=== END SCRIPTS ===

=======================================================================
STEP 1 — READ BEAT TABLE FOR EACH SCRIPT
=======================================================================
For each script, read its beat table JSON. Extract the full beats array.
Note the total beat count — these scripts are longer than average (20-28 beats).
Also read the q1_boundary_text field from the JSON root.

=======================================================================
STEP 2 — READ PS EXTRACTION FOR EACH SCRIPT
=======================================================================
For each script, read its PS extraction JSON from ps_extractions/.
Find the LAST move's listener_state field — that is the ps_exit_state.

=======================================================================
STEP 3 — FIND THE BREAK POINT (listener_state shift method)
=======================================================================
Read the listener_state column beat by beat from beat 1 to the final beat.
Find the FIRST beat where the listener_state shifts from active forward-lean
("watching for X", "leaning toward Y", "rooting for", "curious about", "urgent")
to passive backward-lean ("processing", "grieving", "resigned", "spent", "shocked into stillness").

That beat IS the break point. Record:
  - break_beat_number (the beat number, not the array index)
  - break_stage: Opening (first ~30% of beats) / Midpoint (~30-70%) / Pre-merge (~70-100%)
  - break_what_happens: verbatim what_happens text at that beat

=======================================================================
STEP 4 — EXTRACT CHARACTER STATE AT AND AROUND THE BREAK
=======================================================================
Read underlying_emotion for:
  - 1-2 beats BEFORE the break beat → character_state_before_break
  - The break beat itself → character_state_at_break
  - The LAST beat (just before q1_boundary_text) → character_state_at_merge

Quote verbatim or near-verbatim from the underlying_emotion field. Do not paraphrase into generic labels.

=======================================================================
STEP 5 — EXTRACT LISTENER STATE AT AND AROUND THE BREAK
=======================================================================
Read listener_state for:
  - 1-2 beats BEFORE the break beat → listener_state_before_break
  - The break beat itself → listener_state_at_break
  - The LAST beat (just before q1_boundary_text) → listener_state_at_merge

Quote verbatim or near-verbatim from the listener_state field.

=======================================================================
CLUSTER HYPOTHESES — assign each script to the best match (or propose new)
=======================================================================

pure_victimhood
  No power signal established in Q1. Arc is entirely suffering with no forward mechanism.

power_destroyed
  A power signal IS established but then visually destroyed on screen before merge.

power_absent_tested
  Power explicitly tested for and shown to be absent.

altitude_collapse
  Q1 peaks at a high-drama moment then DESCENDS through mundane servant beats before merge.

posture_mismatch
  Talia's last expressed desire before merge is to AVOID the encounter.

self_cancellation
  Talia explicitly dismisses or explains away her own power signal.

thread_overload
  Too many open questions or competing emotional threads planted before merge.

PS-primary
  Q1 beats structurally sound but PS delivered wrong entry state.

New pattern: set cluster_hypothesis = "new:[short descriptive name]"

PS ROLE:
  "amplifies_failure": PS delivered weakened entry state that made Q1 failure worse
  "neutral": PS delivered adequate entry state; failure is purely in Q1 beats
  "PS-primary": Q1 beats OK but PS delivered wrong entry state

=======================================================================
FORMING PRELIMINARY CLUSTERS
=======================================================================
Group scripts that share the same cluster_hypothesis.
If only 1 script: singleton = true.
shared_mechanism: 2 sentences — the specific beat sequence these scripts share and why it breaks both arcs.

=======================================================================
FINAL AUDIT — MANDATORY before returning output
=======================================================================
Scripts in this batch: ${scripts.map(s => s.code).join(', ')}
Confirm EVERY code appears in script_analyses.
Check every code appears in exactly one preliminary cluster.
Do NOT return with any code unaccounted for.
=======================================================================`
}

phase('Sub-Cluster')
log('ROF batch 5 fix — running 2 agents × 2 scripts each (23-28 beats per script)')

const results = await parallel([
  () => agent(buildPrompt(BATCH_5A, '5a of 8 (fix)'), {
    label: `subcluster:rof:batch5a(${BATCH_5A.map(s=>s.code).join(',')})`,
    phase: 'Sub-Cluster',
    schema: SUBCLUSTER_SCHEMA,
    effort: 'high',
  }),
  () => agent(buildPrompt(BATCH_5B, '5b of 8 (fix)'), {
    label: `subcluster:rof:batch5b(${BATCH_5B.map(s=>s.code).join(',')})`,
    phase: 'Sub-Cluster',
    schema: SUBCLUSTER_SCHEMA,
    effort: 'high',
  }),
])

const succeeded = results.filter(Boolean)
const failed = results.filter(r => !r)

log(`Completed: ${succeeded.length}/2 agents succeeded`)
if (failed.length > 0) log(`${failed.length} agent(s) failed`)

return {
  base: 'rof',
  batch_label: 'batch5_fix',
  agents_succeeded: succeeded.length,
  agents_failed: failed.length,
  batches: succeeded,
}
