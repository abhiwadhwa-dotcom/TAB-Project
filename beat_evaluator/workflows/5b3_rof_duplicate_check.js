export const meta = {
  name: '5b3-rof-duplicate-check',
  description: 'Single-agent cross-cluster duplicate pattern check across all 9 ROF failure signature entries',
  phases: [
    { title: 'Assemble entries' },
    { title: 'Duplicate check' },
  ]
}

// args = first (generation) workflow output: { passed: [{cluster, entry}], flagged: [{cluster, entry}] }
// Also reads power_destroyed + altitude_collapse directly from failure_signatures.md

// ─── SCHEMA ──────────────────────────────────────────────────────────────────

const DUPLICATE_CHECK_SCHEMA = {
  type: 'object',
  properties: {
    total_entries_reviewed: { type: 'number' },
    clear: {
      type: 'array',
      items: { type: 'string' },
      description: 'Cluster names with no overlap detected'
    },
    flagged: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          cluster_a: { type: 'string' },
          cluster_b: { type: 'string' },
          overlap_description: { type: 'string' },
          distinguishing_elements: { type: 'string' },
          recommendation: { type: 'string', enum: ['merge', 'distinguish', 'keep_as_is'] },
          recommendation_reason: { type: 'string' }
        },
        required: ['cluster_a', 'cluster_b', 'overlap_description', 'distinguishing_elements', 'recommendation', 'recommendation_reason']
      }
    }
  },
  required: ['total_entries_reviewed', 'clear', 'flagged']
}

// ─── PHASE 1: ASSEMBLE ALL 9 ENTRIES ─────────────────────────────────────────

phase('Assemble entries')

// Collect generated entries from args
const generatedEntries = []
if (args && args.passed) {
  args.passed.forEach(function(e) {
    if (e.cluster && e.entry) generatedEntries.push({ cluster: e.cluster, entry: e.entry, source: 'generated' })
  })
}
if (args && args.flagged) {
  args.flagged.forEach(function(e) {
    if (e.cluster && e.entry) generatedEntries.push({ cluster: e.cluster, entry: e.entry, source: 'generated_flagged' })
  })
}

log('Got ' + generatedEntries.length + ' generated entries from first workflow')

// Build the full entry block for the agent prompt
// (power_destroyed and altitude_collapse read directly from failure_signatures.md by the agent)
var generatedBlock = generatedEntries.map(function(e, i) {
  return '=== ENTRY ' + (i + 1) + ': ' + e.cluster.toUpperCase() + ' (generated) ===\n' + e.entry
}).join('\n\n')

// ─── PHASE 2: SINGLE-AGENT DUPLICATE CHECK ───────────────────────────────────

phase('Duplicate check')

const prompt = 'You are checking 9 ROF failure signature entries for duplicate patterns.\n\nA DUPLICATE PATTERN means two entries describe the same ROOT CAUSE of listener failure — not just similar surface symptoms. Two entries can show different beat sequences yet share the same underlying mechanism. That is a problem: the Beat Evaluator tool would route a writer to two entries that give them the same diagnosis and fix in different words.\n\nWHAT TO COMPARE:\nFor each pair of entries, ask: if a writer\'s script triggered Entry A, would it also trigger Entry B? If yes — if the same script could legitimately match both entries\' failure description — they are duplicates.\n\nNOT a duplicate: two entries that share a surface feature (e.g. both involve long beat sequences) but have different root causes (altitude vs. emotional register vs. character state collapse) and would route different scripts.\n\nIS a duplicate: two entries where a single script fits both descriptions, and where following Entry A\'s STRUCTURAL FIX would also fix Entry B\'s stated problem.\n\nYOUR ENTRIES TO COMPARE:\n\nThe following ' + generatedEntries.length + ' entries come from the generation workflow:\n\n' + generatedBlock + '\n\nThe remaining 2 entries (power_destroyed and altitude_collapse) are in failure_signatures.md. Read them from: beat_evaluator/model/failure_signatures.md\n\nLook for entries named "power_destroyed" and "altitude_collapse" — they are complete entries, not placeholders.\n\nTOTAL: You must review all ' + (generatedEntries.length + 2) + ' entries before returning your result.\n\nHOW TO EVALUATE EACH PAIR:\n1. Read Entry A\'s WHAT THIS FAILURE IS and STRUCTURAL FIX.\n2. Read Entry B\'s WHAT THIS FAILURE IS and STRUCTURAL FIX.\n3. Ask: is the root mechanism the same? Would fixing one also fix the other?\n4. If yes: flag as duplicate. Describe what overlaps and what (if anything) distinguishes them.\n5. Recommend: merge (entries are too similar to exist separately), distinguish (add a clearer differentiator to one or both), or keep_as_is (overlap is superficial, root causes differ).\n\nIMPORTANT: You are comparing ' + (generatedEntries.length + 2) + ' entries. That means ' + Math.round((generatedEntries.length + 2) * (generatedEntries.length + 1) / 2) + ' pairs. Work through them systematically. Entries that are clearly different (different base scope, different character state, different break point) can be cleared quickly. Spend time only on pairs that share surface similarity.\n\nTool call cap: 10. If you cannot read failure_signatures.md within 2 tool calls, return what you have and note the manual entries were not checked. Return your structured result.'

const result = await agent(prompt, {
  label: 'duplicate-check:all-rof',
  phase: 'Duplicate check',
  schema: DUPLICATE_CHECK_SCHEMA
})

if (!result) {
  return {
    error: 'agent_failed',
    message: 'Duplicate check agent returned null — run manually or retry'
  }
}

log('Reviewed ' + result.total_entries_reviewed + ' entries')
log('Clear: ' + result.clear.length + ' entries')
log('Flagged pairs: ' + result.flagged.length)

if (result.flagged.length > 0) {
  result.flagged.forEach(function(f) {
    log('  FLAGGED: ' + f.cluster_a + ' + ' + f.cluster_b + ' → ' + f.recommendation)
  })
}

return {
  summary: {
    total_reviewed: result.total_entries_reviewed,
    clear_count: result.clear.length,
    flagged_pairs: result.flagged.length
  },
  clear: result.clear,
  flagged: result.flagged,
  next_step: result.flagged.length === 0
    ? 'No duplicates — run 5b3_rof_depth_enrichment.js with generation workflow output as args'
    : 'Resolve ' + result.flagged.length + ' flagged pair(s) before running depth-check workflow'
}
