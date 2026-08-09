export const meta = {
  name: '5b3-fitp-depth-enrichment',
  description: 'Phase 3b: Depth-check 15 FITP failure signature entries, enrich weak sections, AI-approve enrichments.',
  phases: [
    { title: 'Augment entries' },
    { title: 'Depth checks' },
    { title: 'Enrich' },
    { title: 'Quality approval' },
  ]
}

// ═══════════════════════════════════════════════════════════════
// SHOW-SPECIFIC CONFIG — change these values for each new show/base
// ═══════════════════════════════════════════════════════════════
const BASE_NAME = 'fitp'
const GENERATION_OUTPUT = 'beat_evaluator/data/5b3_fitp_generation_output.json'
// ═══════════════════════════════════════════════════════════════
// HOW TO USE FOR A NEW SHOW
// ═══════════════════════════════════════════════════════════════
// 1. Set BASE_NAME to the base you processed in Phase 3a (e.g. 'rof')
// 2. Set GENERATION_OUTPUT to the Phase 3a output file for that base
// 3. Update allEntries below with the cluster names from that base
// 4. Run — no other changes needed
// ═══════════════════════════════════════════════════════════════

// ─── SCHEMAS ────────────────────────────────────────────────────────────────

const CLUSTER_META_SCHEMA = {
  type: 'object',
  properties: {
    clusters: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          scripts: { type: 'array', items: { type: 'object', properties: { code: { type: 'string' }, cpi: { type: 'number' } }, required: ['code', 'cpi'] } },
          beat_evidence: { type: 'array', items: { type: 'object' } }
        },
        required: ['name', 'scripts']
      }
    }
  },
  required: ['clusters']
}

const DEPTH_CHECK_SCHEMA = {
  type: 'object',
  properties: {
    cluster_name: { type: 'string' },
    check_type: { type: 'string' },
    passed: { type: 'boolean' },
    gap_description: { type: 'string' },
    enrichment_prompt: { type: 'string' }
  },
  required: ['cluster_name', 'check_type', 'passed', 'gap_description', 'enrichment_prompt']
}

const ENRICHED_ENTRY_SCHEMA = {
  type: 'object',
  properties: {
    cluster_name: { type: 'string' },
    entry_text: { type: 'string' },
    sections_changed: { type: 'array', items: { type: 'string' } },
    changes_summary: { type: 'string' }
  },
  required: ['cluster_name', 'entry_text', 'sections_changed', 'changes_summary']
}

const QUALITY_CHECK_SCHEMA = {
  type: 'object',
  properties: {
    cluster_name: { type: 'string' },
    approved: { type: 'boolean' },
    gaps_addressed: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          gap: { type: 'string' },
          addressed: { type: 'boolean' },
          evidence: { type: 'string' }
        },
        required: ['gap', 'addressed', 'evidence']
      }
    },
    new_claims_verified: { type: 'boolean' },
    remaining_gaps: { type: 'array', items: { type: 'string' } },
    human_review_reason: { type: 'string' }
  },
  required: ['cluster_name', 'approved', 'remaining_gaps', 'human_review_reason']
}

// ─── PHASE 1: AUGMENT ENTRIES WITH CLUSTER META ─────────────────────────────

phase('Augment entries')

var ENTRY_SOURCE = GENERATION_OUTPUT

// Cluster list — all 15 FITP entries from the generation workflow
// singleton=true entries auto-pass Check B (no sub-group conflict possible)
// All passed structural review in Phase 3a (0 flagged)
const allEntries = [
  { cluster: 'altitude_collapse',                    singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'near_death_float',                     singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'pure_victimhood_opening',              singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'power_destroyed',                      singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'self_cancellation',                    singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'violence_saturation',                  singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'antagonist_pov_dominance',             singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'flashback_altitude_collapse',          singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'altitude_collapse_grateful_retreat',   singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'altitude_collapse_defeat_after_peak',  singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'altitude_collapse_servant_montage',    singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'thread_overload',                      singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'pure_victimhood_accumulated',          singleton: false, from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'midpoint_antagonist_interruption',     singleton: true,  from_structural_review: 'passed', structural_issues: [] },
  { cluster: 'PS_primary',                           singleton: true,  from_structural_review: 'passed', structural_issues: [] },
]

log('Processing ' + allEntries.length + ' FITP entries')

const clusterMeta = await agent(
  'Read beat_evaluator/data/phase2_cluster_map.json. Return ALL ' + BASE_NAME + '.clusters — for each cluster return name, scripts (code + cpi array), and beat_evidence array. If not done within 5 tool calls return what you have.',
  { schema: CLUSTER_META_SCHEMA, label: 'load:cluster-meta', phase: 'Augment entries' }
)

const metaByName = {}
if (clusterMeta && clusterMeta.clusters) {
  clusterMeta.clusters.forEach(function(c) { metaByName[c.name] = c })
}

const augmented = allEntries.map(function(e) {
  var m = metaByName[e.cluster] || {}
  var scripts = m.scripts || []
  var beatEvidence = m.beat_evidence || []
  var beatPaths = scripts.map(function(s) { return 'beat_evaluator/data/beat_tables/' + s.code + '.json' })
  return Object.assign({}, e, { scripts: scripts, beat_evidence: beatEvidence, beat_paths: beatPaths })
})

log('Augmented ' + augmented.length + ' entries with cluster meta')

// ─── PROMPT BUILDERS ─────────────────────────────────────────────────────────

function buildCheckAPrompt(item) {
  var evidenceQuotes = (item.beat_evidence || []).map(function(e) {
    return '- ' + (e.code || '') + ': "' + (e.break_quote || e.quote || '') + '"'
  }).join('\n')
  var beatPaths = (item.beat_paths || []).join('\n')

  return 'CHECK A — CLUSTER MAP DELTA for cluster: ' + item.cluster + '\n\n' +
    'STEP 1: Read ' + ENTRY_SOURCE + '. Find the entry with cluster="' + item.cluster + '" in either passed[] or flagged[]. The entry text is in the "entry" field. Extract its SCRIPTS + EVIDENCE section.\n\n' +
    'ORIGINAL 3 CLUSTER MAP QUOTES (the only beat evidence available when the entry was generated):\n' + evidenceQuotes + '\n\n' +
    'YOUR CHECK:\n' +
    '1. Read the beat tables to see what additional beats are available:\n' + beatPaths + '\n' +
    '2. Does SCRIPTS + EVIDENCE cite at least one beat — a specific verbatim quote or precise beat observation — NOT in the 3 cluster map quotes above?\n' +
    '3. "New" = a different beat number with different content, or a different script observation. More prose around the same 3 quotes does not count.\n\n' +
    'Pass = at least one new specific beat from the full beat tables is cited.\n' +
    'Fail = entry only restates the 3 cluster map quotes with more prose.\n\n' +
    'If fail: name in gap_description which script and which beat should be cited.\n' +
    'In enrichment_prompt: write the exact instruction — "Read beat X of SCRIPT_CODE and add its [what_happens / listener_state] to SCRIPTS + EVIDENCE because it shows [why it matters for the failure pattern]."\n\n' +
    'Tool call cap: 15. Return your result.'
}

function buildCheckBPrompt(item) {
  var scriptList = (item.scripts || []).map(function(s) { return s.code }).join(', ')
  var beatPaths = (item.beat_paths || []).join('\n')

  if (item.singleton) {
    return 'CHECK B — SUB-GROUP STRESS TEST for cluster: ' + item.cluster + '\n\n' +
      'This is a singleton cluster (1 script only). No sub-group conflict is possible.\n\n' +
      'Return: passed=true, gap_description="singleton — no sub-group check needed", enrichment_prompt="n/a".\n\n' +
      'Tool call cap: 5. Return your result.'
  }

  return 'CHECK B — SUB-GROUP STRESS TEST for cluster: ' + item.cluster + '\n\n' +
    'STEP 1: Read ' + ENTRY_SOURCE + '. Find the entry with cluster="' + item.cluster + '" in either passed[] or flagged[]. The entry text is in the "entry" field. Extract its WHAT THIS FAILURE IS section and CHARACTER STATE CHAIN section.\n\n' +
    'SCRIPTS IN CLUSTER: ' + scriptList + '\n\n' +
    'For each script, read its beat table and find the break beat (where listener urgency collapses or the failure mechanism triggers).\n\n' +
    'BEAT TABLE PATHS:\n' + beatPaths + '\n\n' +
    '1. If the entry describes sub-groups: verify each script\'s actual break mechanism matches its assigned sub-group. Flag any mismatch.\n' +
    '2. If the entry treats all scripts identically: check whether any script shows a structurally different break mechanism. If yes, flag it.\n\n' +
    'Pass = all scripts fit their described sub-group (or all are structurally identical).\n' +
    'Fail = a script\'s beat table contradicts its assigned sub-group, or an unaccounted structural variant exists.\n\n' +
    'If fail: name the specific script and what its beat table actually shows.\n' +
    'In enrichment_prompt: "Reassign SCRIPT_CODE from [current sub-group] to [correct sub-group] because its beat table shows [X] not [Y]" or "Add sub-group [name] covering SCRIPT_CODE because its break mechanism is [Z]."\n\n' +
    'Tool call cap: 15. Return your result.'
}

function buildCheckCPrompt(item) {
  return 'CHECK C — STRUCTURAL FIX ACTIONABILITY for cluster: ' + item.cluster + '\n\n' +
    'STEP 1: Read ' + ENTRY_SOURCE + '. Find the entry with cluster="' + item.cluster + '" in either passed[] or flagged[]. The entry text is in the "entry" field. Extract its STRUCTURAL FIX section.\n\n' +
    'YOUR CHECK:\n' +
    'You are a writer whose script\'s highest-stakes moment (the peak) is at beat 10. The merge scene (towel delivery or equivalent FITP encounter) is at beat 19. You just received this STRUCTURAL FIX.\n\n' +
    'Answer from the fix text only:\n' +
    '1. What type of beat should beat 11 (immediately after the peak) be?\n' +
    '2. What should beat 11 show or do — its specific function?\n' +
    '3. What should you cut from beats 12–18 — what type of content belongs elsewhere?\n\n' +
    'Pass = the fix names beat functions precisely enough for a writer to make a specific change.\n' +
    'Fail = the fix is generic (e.g. "cut the distance to the merge" without naming what each beat must DO).\n\n' +
    'If fail: name what the fix fails to specify.\n' +
    'In enrichment_prompt: "Add to STRUCTURAL FIX: after the peak beat, the very next beat must [specific function — e.g. an order given, a name announced through the pack]. Then [collision]. Cut any beat between peak and collision that [type of content]."\n\n' +
    'Tool call cap: 5. Return your result.'
}

function buildEnrichmentPrompt(item, failedChecks) {
  var gapList = failedChecks.map(function(c, i) {
    return 'GAP ' + (i + 1) + ' (' + c.check_type + '):\n' + c.gap_description + '\n\nEnrichment instruction:\n' + c.enrichment_prompt
  }).join('\n\n---\n\n')
  var beatPaths = (item.beat_paths || []).join('\n')

  return 'You are enriching specific sections of a failure signature entry for the Beat Evaluator tool.\n\n' +
    'CLUSTER: ' + item.cluster + '\n\n' +
    'STEP 1: Read ' + ENTRY_SOURCE + '. Find the entry with cluster="' + item.cluster + '" in either passed[] or flagged[]. The entry text is in the "entry" field. This is the original entry you will enrich.\n\n' +
    'GAPS IDENTIFIED BY DEPTH CHECKS:\n' + gapList + '\n\n' +
    'BEAT TABLE PATHS (read only what the enrichment instructions reference):\n' + beatPaths + '\n\n' +
    'YOUR TASK:\n' +
    '1. Follow each enrichment instruction — read only the specific beats it references.\n' +
    '2. Rewrite ONLY the flagged sections. Do not change any other section.\n' +
    '3. Every new claim must come from verbatim beat table text. No inference or memory.\n' +
    '4. Before finalising: re-read every new sentence in enriched sections and confirm it against the beat table text you read.\n\n' +
    'Return: complete entry_text (full entry with enriched sections), sections_changed (section names you changed), changes_summary (one sentence per section: what you added and why).\n\n' +
    'Tool call cap: 20. If you cannot complete within 20 tool calls, return what you have with a note in changes_summary.'
}

function buildQualityCheckPrompt(item, failedChecks, enrichedEntry) {
  var gapList = failedChecks.map(function(c, i) {
    return 'GAP ' + (i + 1) + ' (' + c.check_type + '):\n  Identified gap: ' + c.gap_description + '\n  Enrichment requested: ' + c.enrichment_prompt
  }).join('\n\n')
  var beatPaths = (item.beat_paths || []).join('\n')

  return 'You are approving or rejecting an enrichment to a failure signature entry.\n\n' +
    'CLUSTER: ' + item.cluster + '\n\n' +
    'STEP 1: Read ' + ENTRY_SOURCE + ' and find the entry with cluster="' + item.cluster + '" — the entry text is in the "entry" field — this is the original for comparison.\n\n' +
    'GAPS THAT WERE IDENTIFIED AND ENRICHMENT REQUESTED:\n' + gapList + '\n\n' +
    'BEAT TABLE PATHS (read only beats referenced in the enriched content):\n' + beatPaths + '\n\n' +
    'ENRICHED ENTRY:\n' + enrichedEntry + '\n\n' +
    'YOUR CHECKS:\n\n' +
    '1. FOR EACH GAP: Does the enriched entry address it?\n' +
    '   - Gap A (cluster map delta): Does SCRIPTS + EVIDENCE now cite at least one beat not in the original 3-quote cluster map summary? Read the beat table to confirm.\n' +
    '   - Gap B (sub-group stress-test): Is the flagged script now correctly assigned? Read its beat table to verify.\n' +
    '   - Gap C (structural fix): Does STRUCTURAL FIX now name what type of beat must follow the peak and its specific function?\n\n' +
    '2. NEW CLAIMS: For every new sentence in enriched sections, read the beat tables and verify against verbatim beat text. Flag any unverifiable claim.\n\n' +
    '3. CONSISTENCY: Does enriched content contradict any non-enriched section?\n\n' +
    'Approve (approved: true) ONLY if ALL gaps addressed AND all new claims verified AND no contradictions.\n' +
    'Reject (approved: false) with specific remaining_gaps and human_review_reason if any gap remains or any claim is unverifiable.\n\n' +
    'Tool call cap: 15. Return your result.'
}

// ─── PIPELINE ────────────────────────────────────────────────────────────────

phase('Depth checks')

const results = await pipeline(
  augmented,

  // Stage 1: 3 depth checks in parallel
  function(item) {
    return parallel([
      function() {
        return agent(buildCheckAPrompt(item), {
          label: 'checkA:' + item.cluster,
          phase: 'Depth checks',
          schema: DEPTH_CHECK_SCHEMA
        }).then(function(r) { return r ? Object.assign(r, { check_type: 'cluster_map_delta' }) : null })
      },
      function() {
        return agent(buildCheckBPrompt(item), {
          label: 'checkB:' + item.cluster,
          phase: 'Depth checks',
          schema: DEPTH_CHECK_SCHEMA
        }).then(function(r) { return r ? Object.assign(r, { check_type: 'subgroup_stress_test' }) : null })
      },
      function() {
        return agent(buildCheckCPrompt(item), {
          label: 'checkC:' + item.cluster,
          phase: 'Depth checks',
          schema: DEPTH_CHECK_SCHEMA
        }).then(function(r) { return r ? Object.assign(r, { check_type: 'structural_fix_actionability' }) : null })
      }
    ]).then(function(checks) {
      return { checks: checks.filter(Boolean) }
    })
  },

  // Stage 2: Enrich if any depth check failed
  function(result, item) {
    var failed = (result.checks || []).filter(function(c) { return !c.passed })
    if (failed.length === 0) {
      return { enriched_entry: null, status: 'passed_depth', checks: result.checks, failed: [] }
    }
    log('Enriching ' + item.cluster + ' — ' + failed.length + ' gap(s): ' + failed.map(function(c) { return c.check_type }).join(', '))
    return agent(buildEnrichmentPrompt(item, failed), {
      label: 'enrich:' + item.cluster,
      phase: 'Enrich',
      schema: ENRICHED_ENTRY_SCHEMA
    }).then(function(enriched) {
      return {
        enriched_entry: enriched ? enriched.entry_text : null,
        sections_changed: enriched ? enriched.sections_changed : [],
        changes_summary: enriched ? enriched.changes_summary : 'enrichment_failed',
        status: enriched ? 'enriched' : 'enrichment_failed',
        checks: result.checks,
        failed: failed
      }
    })
  },

  // Stage 3: Quality approval for enriched entries
  function(result, item) {
    if (result.status === 'passed_depth') {
      return {
        cluster: item.cluster,
        singleton: item.singleton,
        structural_review: item.from_structural_review,
        structural_issues: item.structural_issues || [],
        final_entry: null,
        status: 'approved_clean',
        depth_checks: result.checks,
        notes: 'Passed all 3 depth checks — no enrichment needed'
      }
    }
    if (result.status === 'enrichment_failed' || !result.enriched_entry) {
      return {
        cluster: item.cluster,
        singleton: item.singleton,
        structural_review: item.from_structural_review,
        structural_issues: item.structural_issues || [],
        final_entry: null,
        status: 'needs_human_review',
        depth_checks: result.checks,
        failed_checks: result.failed,
        notes: 'Enrichment agent failed — original entry in source file'
      }
    }
    return agent(buildQualityCheckPrompt(item, result.failed, result.enriched_entry), {
      label: 'quality:' + item.cluster,
      phase: 'Quality approval',
      schema: QUALITY_CHECK_SCHEMA
    }).then(function(quality) {
      if (!quality) {
        return {
          cluster: item.cluster,
          singleton: item.singleton,
          structural_review: item.from_structural_review,
          structural_issues: item.structural_issues || [],
          final_entry: result.enriched_entry,
          status: 'needs_human_review',
          depth_checks: result.checks,
          notes: 'Quality check agent failed — enriched entry in final_entry, needs manual review'
        }
      }
      return {
        cluster: item.cluster,
        singleton: item.singleton,
        structural_review: item.from_structural_review,
        structural_issues: item.structural_issues || [],
        final_entry: quality.approved ? result.enriched_entry : null,
        enriched_entry: result.enriched_entry,
        sections_changed: result.sections_changed || [],
        status: quality.approved ? 'approved_enriched' : 'needs_human_review',
        depth_checks: result.checks,
        failed_checks: result.failed,
        quality_verdict: quality,
        notes: quality.approved
          ? 'Enriched and approved — sections changed: ' + (result.sections_changed || []).join(', ')
          : 'Enrichment did not fully resolve gaps: ' + (quality.remaining_gaps || []).join('; ')
      }
    })
  }
)

// ─── FINAL SUMMARY ───────────────────────────────────────────────────────────

const valid = results.filter(Boolean)
const approvedClean = valid.filter(function(r) { return r.status === 'approved_clean' })
const approvedEnriched = valid.filter(function(r) { return r.status === 'approved_enriched' })
const needsHuman = valid.filter(function(r) { return r.status === 'needs_human_review' })

log(approvedClean.length + ' approved clean (no enrichment needed)')
log(approvedEnriched.length + ' approved after enrichment')
log(needsHuman.length + ' need human review')

return {
  summary: {
    total: valid.length,
    approved_clean: approvedClean.length,
    approved_enriched: approvedEnriched.length,
    needs_human_review: needsHuman.length
  },
  approved_clean: approvedClean.map(function(r) {
    return { cluster: r.cluster, singleton: r.singleton, structural_review: r.structural_review, structural_issues: r.structural_issues, notes: r.notes }
  }),
  approved_enriched: approvedEnriched.map(function(r) {
    return { cluster: r.cluster, singleton: r.singleton, structural_review: r.structural_review, structural_issues: r.structural_issues, sections_changed: r.sections_changed, final_entry: r.final_entry, notes: r.notes }
  }),
  needs_human_review: needsHuman.map(function(r) {
    return {
      cluster: r.cluster,
      singleton: r.singleton,
      structural_review: r.structural_review,
      structural_issues: r.structural_issues,
      final_entry: r.final_entry || null,
      failed_checks: (r.failed_checks || []).map(function(c) { return { type: c.check_type, gap: c.gap_description } }),
      remaining_gaps: r.quality_verdict ? r.quality_verdict.remaining_gaps : [],
      human_review_reason: r.quality_verdict ? r.quality_verdict.human_review_reason : r.notes,
      notes: r.notes
    }
  })
}
