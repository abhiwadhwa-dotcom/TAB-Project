// DEPRECATED — batch aggregation architecture that never successfully ran. Use 5b3_fitp_write.js (or equivalent per-base write workflow) instead. See 5b3_phase3a_failure_sig_generation_retrospective.md for the working approach.
export const meta = {
  name: '5b3-failure-signatures',
  description: 'Build failure_signatures.md from 30 ROF + 23 FITP loser beat tables via clustering, validation, and per-signature writing agents',
  phases: [
    { title: 'Data prep', detail: '9 parallel agents: 7 batch reads + 2 context extractions' },
    { title: 'Cluster', detail: '6 sub-cluster agents (10 scripts each) + 2 merge agents (TEMPLATE-ADJACENT vs NOVEL classification)' },
    { title: 'Validate', detail: '1 adversarial agent confirms / disputes / merges each cluster' },
    { title: 'Write', detail: '1 agent per confirmed cluster — full failure signature at 5B-3 depth' },
    { title: 'Consolidate', detail: 'All entries appended to failure_signatures.md' },
    { title: 'Review', detail: '1 reviewer — PASS/THIN per section per entry' },
    { title: 'Fix', detail: 'Targeted fix agents for THIN sections' },
  ],
}

// === HARDCODED SCRIPT DATA ===
// Source: inventory.json, status = "Done — Loser Pass", base in (rof, extended_rof, fitp)
// Verified 2026-08-02: 30 ROF + 23 FITP = 53 scripts

const ROF_LOSERS = [
  {code: 'RCPI1865', cpi: 11.12, spend: 100},
  {code: 'RCPI1937', cpi: 7.19, spend: 151},
  {code: 'RCPI1956', cpi: 7.98, spend: 152},
  {code: 'RCPI2130', cpi: 8.53, spend: 154},
  {code: 'RCPI2201', cpi: 10.42, spend: 125},
  {code: 'RCPI3223', cpi: 9.4, spend: 113},
  {code: 'RCPI3324', cpi: 9.55, spend: 134},
  {code: 'RCPI3409', cpi: 7.23, spend: 152},
  {code: 'RCPI3454', cpi: 10.11, spend: 111},
  {code: 'RCPI3487', cpi: 12.37, spend: 111},
  {code: 'RCPI3543', cpi: 7.33, spend: 154},
  {code: 'RCPI3544', cpi: 12.64, spend: 101},
  {code: 'RCPI3562', cpi: 7.61, spend: 152},
  {code: 'RCPI3567', cpi: 8.98, spend: 153},
  {code: 'RCPI3621', cpi: 8.96, spend: 152},
  {code: 'RCPI5985', cpi: 9.34, spend: 103},
  {code: 'RCPI5988', cpi: 8.79, spend: 114},
  {code: 'RCPI6087', cpi: 8.82, spend: 141},
  {code: 'RCPI6126', cpi: 10.22, spend: 102},
  {code: 'RCPI6163', cpi: 7.25, spend: 152},
  {code: 'RCPI6239', cpi: 10.03, spend: 100},
  {code: 'RCPI6295', cpi: 7.2, spend: 151},
  {code: 'RCPI6372', cpi: 7.61, spend: 152},
  {code: 'RCPI6373', cpi: 10.29, spend: 113},
  {code: 'RCPI6414', cpi: 10.29, spend: 144},
  {code: 'RCPI6608', cpi: 9.6, spend: 106},
  {code: 'RCPI6630', cpi: 8.67, spend: 113},
  {code: 'RCPI6783', cpi: 10.13, spend: 132},
  {code: 'RCPI6786', cpi: 8.43, spend: 135},
  {code: 'RCPI6891', cpi: 8.64, spend: 104},
]

const FITP_LOSERS = [
  {code: 'RCPI2600', cpi: 12.16, spend: 109},
  {code: 'RCPI2602', cpi: 11.33, spend: 102},
  {code: 'RCPI3259', cpi: 11.3, spend: 136},
  {code: 'RCPI3381', cpi: 8.01, spend: 152},
  {code: 'RCPI3449', cpi: 9.25, spend: 130},
  {code: 'RCPI3496', cpi: 7.29, spend: 153},
  {code: 'RCPI3777', cpi: 9.33, spend: 131},
  {code: 'RCPI3978', cpi: 8.6, spend: 155},
  {code: 'RCPI4027', cpi: 8.37, spend: 117},
  {code: 'RCPI4042', cpi: 8.05, spend: 153},
  {code: 'RCPI4057', cpi: 8.64, spend: 130},
  {code: 'RCPI4162', cpi: 7.0, spend: 154},
  {code: 'RCPI4643', cpi: 10.16, spend: 122},
  {code: 'RCPI4982', cpi: 10.18, spend: 112},
  {code: 'RCPI5311', cpi: 8.01, spend: 152},
  {code: 'RCPI5344', cpi: 8.45, spend: 152},
  {code: 'RCPI5345', cpi: 9.67, spend: 116},
  {code: 'RCPI5363', cpi: 8.76, spend: 105},
  {code: 'RCPI5430', cpi: 8.13, spend: 146},
  {code: 'RCPI5443', cpi: 8.75, spend: 105},
  {code: 'RCPI5605', cpi: 11.4, spend: 103},
  {code: 'RCPI5650', cpi: 7.31, spend: 154},
  {code: 'RCPI5782', cpi: 7.58, spend: 152},
]

// Confirmed missing PS extractions (do not attempt to read)
const MISSING_PS = ['RCPI1937', 'RCPI1956', 'RCPI3324']

const BT_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
const PS_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/ps_extractions'
const WINNER_TEMPLATES_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/winner_templates.md'
const FAILURE_SIGS_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/failure_signatures.md'

// === HELPERS ===

function chunk(arr, n) {
  const out = []
  for (let i = 0; i < arr.length; i += n) out.push(arr.slice(i, i + n))
  return out
}

// Extract one script's bundle entry by code from a concatenated bundle string
function extractScriptEntries(bundleStr, codes) {
  if (!bundleStr) return codes.map(c => `=== ${c} | [BUNDLE ENTRY NOT FOUND] ===`).join('\n\n')
  const result = []
  for (const code of codes) {
    const marker = '=== ' + code + ' |'
    const start = bundleStr.indexOf(marker)
    if (start === -1) {
      result.push('=== ' + code + ' | [NOT FOUND IN BUNDLE — check batch agent output] ===')
      continue
    }
    const nextStart = bundleStr.indexOf('\n=== ', start + 1)
    const entry = nextStart === -1 ? bundleStr.slice(start) : bundleStr.slice(start, nextStart)
    result.push(entry.trimEnd())
  }
  return result.join('\n\n')
}

// === SCHEMAS ===

const CONTEXT_SCHEMA = {
  type: 'object',
  properties: {
    winner_templates: {type: 'string', description: 'Winner template entries for this base'},
    merge_targets: {type: 'string', description: 'Merge target entries for this base'},
    seeds: {type: 'string', description: 'Proto-seed entries for this base from failure_signatures.md'},
  },
  required: ['winner_templates', 'merge_targets', 'seeds'],
}

const VALIDATION_SCHEMA = {
  type: 'object',
  properties: {
    results: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          cluster_name: {type: 'string'},
          base: {type: 'string', enum: ['rof', 'fitp']},
          scripts: {type: 'array', items: {type: 'string'}, description: 'Script codes in this cluster'},
          verdict: {type: 'string', enum: ['CONFIRMED', 'DISPUTED', 'MERGE-WITH']},
          merge_with: {type: 'string', description: 'Other cluster name — only present if verdict is MERGE-WITH'},
          singleton: {type: 'boolean'},
          reason: {type: 'string'},
        },
        required: ['cluster_name', 'base', 'scripts', 'verdict', 'reason', 'singleton'],
      },
    },
    summary: {type: 'string'},
  },
  required: ['results', 'summary'],
}

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    entries: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          signature_name: {type: 'string'},
          overall: {type: 'string', enum: ['PASS', 'THIN']},
          thin_sections: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                section: {type: 'string'},
                issue: {type: 'string'},
              },
              required: ['section', 'issue'],
            },
          },
        },
        required: ['signature_name', 'overall', 'thin_sections'],
      },
    },
    overall_summary: {type: 'string'},
  },
  required: ['entries', 'overall_summary'],
}

// === FORMAT SPEC (included verbatim in all writing agent prompts) ===

const FORMAT_SPEC = `
FAILURE SIGNATURE ENTRY FORMAT — include ALL sections, meet ALL minimum sentence counts:

=== Failure Signature — [Name capturing the beat pattern type] ===

**BEAT PATTERN SIGNATURE**
[2-3 sentences: abstract beat TYPE sequence the tool scans for in any submitted beat plan. Written in terms of beat types (what categories of things happen), not script-specific content. This is what the tool pattern-matches against writer submissions.]

**BASE SCOPE**
[ROF / FITP / Both] — [1-2 sentences: is this pattern base-specific or base-invariant? If both: note the Q1 beat mechanism is the same but the merge failure manifests differently per base]

**SEVERITY RANGE**
[2 sentences: CPI range from actual scripts in this cluster (cite specific CPIs). Does this failure produce near-miss ($7-10) or catastrophic ($11+) outcomes?]

**FIX SCOPE**
[One sentence beginning with the bucket label, then a rationale sentence. MANDATORY — never omit. Three buckets only:]
Beat-level — [The concept and arc structure are sound. The fix targets 1–3 specific beats. Explain which beat and why it is identifiable and targeted.]
  — OR —
Arc-level — [The story concept is salvageable but requires restructuring a multi-beat section. Explain which section and why it requires section-level change, not a beat-level fix.]
  — OR —
Concept-level — [The story premise is incompatible with the base mechanics. Both character and listener channels fail from the opening through all three stage boundaries. Explain why no execution adjustment resolves it.]

Derivation: classify based on the two-channel failure pattern identified in your CHARACTER STATE CHAIN and LISTENER STATE CHAIN sections — both channels failing throughout all boundaries → concept-level; both failing from a specific multi-beat section onward → arc-level; one channel or a localized single beat → beat-level.

**WHAT THIS FAILURE IS**
[3-4 sentences: the psychological mechanism — why does this specific beat sequence produce this specific state damage? What was the writer usually trying to achieve, and why does it produce the opposite effect in this configuration?]

**PS CONTRIBUTION**
[2-3 sentences: what PS entry state do scripts in this cluster typically deliver? Sourced from actual PS exit state data in the beat bundles — not generic. Does the PS set up conditions that make this Q1 failure more likely, or does a PS fail to prevent a Q1 failure that starts in the beats themselves? If primarily a PS failure: flag "PS-PRIMARY — see 5B-4"]

**EARLY WARNING SIGNAL**
[4-5 sentences: what specific beat TYPES in beats 1-3 signal this failure is developing? Concrete enough that the tool can detect these early. Not abstract labels — describe what is actually happening in the beats.]

**WHERE IT BREAKS**

Arc stage: [Opening Stage / Midpoint Stage / Pre-merge Stage]
Beat type / position: [specific beat position and what type of content it introduces]
What the beat is doing: [the writer's intent behind this beat]

Character state impact: [3-4 sentences: character's state going INTO this beat; what the beat does to her internal state; what she now believes/feels/expects that she cannot un-feel; why subsequent beats cannot restore the required character trajectory]

Listener state impact: [4-5 sentences: listener's state going INTO this beat; what this beat does to that state; WHY the arc cannot recover even if later beats try to course-correct; the specific mechanism of the state damage]

**CHARACTER STATE CHAIN**

Before break: [2-3 sentences: what character state was present — what she believed, felt, expected]

At the break: [3-4 sentences: the specific shift — what she now believes or feels that she cannot un-feel]

Compounding: [2-3 sentences: do subsequent beats deepen the wrong character state? At what point does it become unrecoverable?]

At merge: [3-4 sentences: exact character state at merge — what she knows, doesn't know, feels, expects. Specific enough that the base entry point's effect is predictable]

**LISTENER STATE CHAIN**

Before break: [2-3 sentences: what state the listener was holding, what they were watching for]

At the break: [3-4 sentences: what specifically changed, what question closed or hope died, why THIS specific beat caused it]

Compounding: [2-3 sentences: do subsequent beats make it worse? What does each subsequent beat do to an already-damaged state?]

At merge: [3-4 sentences: exact state the listener arrives in — what they hold, what they do NOT hold, why the base moment cannot land]

**RECOVERY WINDOW**
[2-3 sentences: after the break point, is damage recoverable or terminal? If recoverable: name the specific beat TYPE that restores trajectory and the arc stage boundary it must appear before. If terminal: explain why no subsequent beat can restore forward-lean state once this break has occurred]

**WHY THIS STATE FAILS AT MERGE**
[4-5 sentences: connect BOTH character AND listener arrival states to the specific base entry point — what the base moment requires them to be holding; what they are actually holding; why the gap means the base moment lands wrong. Name the specific base merge point (ROF Kitchen slap / ROF Towel visual / FITP Hospital scene)]

**HOW THE TOOL EXPLAINS THIS TO THE WRITER**
[2-3 sentences: exact plain language the tool uses — no jargon, no corpus references the writer wouldn't know. Specific enough that a writer knows exactly which beat broke their arc]

**SCRIPTS + EVIDENCE**
[For each script in this cluster — show HOW the abstract pattern from BEAT PATTERN SIGNATURE manifested in THIS script's specific beats. NOT just citation — show the manifestation.]
RCPIXXXX ($X.XX): [3-4 sentences quoting specific beat content from the source data and explaining exactly which beats embody the abstract pattern and why they produce the stated mechanism]
RCPIYYYY ($Y.YY): [Same — do not just say "this script fails." Show the specific beat sequence that matches the abstract pattern.]

**STRUCTURAL FIX**
[Can this failure be fixed by reordering or pruning existing beats? If yes: name which beat moves where and what that reordering restores. If no: explain why a new beat type is required and what psychological function it must serve — not what it should say]

**ARC TYPE** *(mandatory — one of two forms)*
TEMPLATE-ADJACENT [Template X / T1 / etc.]: Writers attempting this template's arc diverge at [stage] when [specific beat type]. The tool can redirect them back to the template's correct path.
— OR —
NOVEL ARC: This beat approach has no established winning path in the corpus. Writers using this arc type are in uncharted territory. The tool flags both the structural failure AND the absence of any proven winner using this approach.

**TEMPLATE NOTE** *(template-adjacent only — omit for NOVEL ARC entries)*
[At which specific stage does the arc diverge from the named template's path, and what does the template require at that stage that this arc fails to deliver?]

**RELATED FAILURES**
[At least 1 cross-reference: which other failure signature this resembles or co-occurs with, and which is root cause vs downstream effect. For PROVISIONAL entries: this requirement is waived if no other signature is related yet]
`

// === MANDATORY AGENT ACCURACY RULES (append verbatim to every writing agent prompt) ===

const ACCURACY_RULES = `
MANDATORY AGENT ACCURACY RULES (permanent — do not skip):

Rule 1 — Character-action grounding: Every character + action pairing you write must come directly from the beat table data provided in this prompt. Do not reconstruct character actions from memory, summary, or inference — only from the verbatim beat content provided.

Rule 2 — Cross-entry reference anchoring: If you reference a scene or script in RELATED FAILURES or SCRIPTS + EVIDENCE that is not your primary cluster, its beat data must be in the prompt and sourced from it. Do not reference scripts whose data you don't have — flag "cross-reference data not provided" instead.

Rule 3 — Character-action final audit (MANDATORY before returning output):
Re-read your complete output. For every sentence of the form "[Character] did / said / felt / [action] X", confirm that pairing against the beat table data provided in this prompt. If you find any character-action pairing you cannot directly verify in the source data, correct it before returning — do not flag it, fix it.
`

// === PROMPT BUILDERS ===

function batchPrompt(scripts, base) {
  const codeLines = scripts.map(s => `  ${s.code} | CPI: $${s.cpi} | Spend: $${Math.round(s.spend)}`).join('\n')
  const missingInBatch = scripts.filter(s => MISSING_PS.includes(s.code)).map(s => s.code)
  const missingNote = missingInBatch.length > 0
    ? `\nKNOWN MISSING PS EXTRACTIONS — DO NOT attempt to read these files: ${missingInBatch.join(', ')}`
    : ''
  return `You are a data extraction agent for the TAB Beat Evaluator project.

TASK: Read beat table and PS extraction JSON files for the ${scripts.length} scripts below. Format them into a data bundle. This is pure extraction — copy verbatim, do not analyze or summarize.

BASE: ${base.toUpperCase()}
SCRIPTS (${scripts.length}):
${codeLines}${missingNote}

FILE PATHS:
- Beat tables: ${BT_DIR}/RCPIXXXX.json
  Fields: {code, base, q1_pct, ps, beats: [{what_happens, underlying_emotion, listener_state}]}
- PS extractions: ${PS_DIR}/RCPIXXXX.json
  Fields: {code, base, ps_number, moves: [{move_number, verbatim_text, psychological_move, pov, question, listener_state}]}

For each script, produce EXACTLY this format (preserve the === markers):

=== RCPIXXXX | Base: ${base} | CPI: $X.XX | Spend: $NNN | PS: [beats[0].ps field value] ===
PS exit state: [moves[last_index].listener_state from PS extraction file]
CHARACTER entry state at Q1 beat 1: [beats[0].underlying_emotion]
Beat 1: [beats[0].what_happens] | [beats[0].underlying_emotion] | [beats[0].listener_state]
Beat 2: [beats[1].what_happens] | [beats[1].underlying_emotion] | [beats[1].listener_state]
[... all beats ...]
Total beats: [beats.length]

[one blank line between scripts]

ACCURACY RULES:
- Copy ALL beat content VERBATIM from JSON fields — no paraphrase, no reconstruction
- PS exit state = the listener_state field of the LAST element in moves[] (index -1)
- CHARACTER entry state = beats[0].underlying_emotion, verbatim
- If PS file is listed in KNOWN MISSING: write "PS exit state: PS EXTRACTION MISSING"
- PS value in header = the "ps" field from the beat table JSON (may be a number or "Base")

TOOL CALL LIMIT: 20. You have ${scripts.length} scripts × 2 files = ${scripts.length * 2} reads maximum needed. This is well within the limit.
If you run out of tool calls before finishing, note at the end: "NOTE: [N] scripts not processed: [code list]"

Return the complete formatted bundle for all ${scripts.length} scripts.`
}

function contextPrompt(base) {
  const isRof = base === 'rof'
  const baseName = isRof ? 'ROF (Ring of Fire)' : 'FITP (First Time Punishment)'
  const templateSection = isRof ? 'Templates A through G' : 'Templates T1 through T5'
  const mergeSection = isRof ? 'ROF Kitchen and ROF Towel' : 'FITP Hospital'
  const seedSection = isRof
    ? 'ROF Kitchen — Wrong Arrival Types" and "ROF Towel — Wrong Arrival Types'
    : 'FITP Hospital — Wrong Arrival Types'
  return `You are a context extraction agent for the TAB Beat Evaluator project.

TASK: Extract specific sections from two files for ${baseName} analysis.

FILE 1: ${WINNER_TEMPLATES_PATH}
Extract:
(a) All content for ${templateSection} — full entries including all sub-sections, verbatim
(b) The MERGE TARGET section for ${mergeSection} — the full entry including all sub-sections

FILE 2: ${FAILURE_SIGS_PATH}
Extract:
(c) All SEED entries under "${seedSection}" — the full seed text including construction mistake, what listener holds, failure type, evidence

Return these as three separate fields:
- winner_templates: content from (a) — the full ${templateSection} entries
- merge_targets: content from (b) — the full merge target entry/entries
- seeds: content from (c) — the full seed entries for ${baseName}

Preserve all formatting, headers, and line breaks exactly as in the source files.

TOOL CALL LIMIT: 10. You are reading 2 files — this is well within the limit.`
}

function subClusteringPrompt(base, filteredBundle, ctx, batchNum, totalBatches) {
  const baseName = base === 'rof' ? 'ROF (Ring of Fire)' : 'FITP (First Time Punishment)'
  const scriptCount = filteredBundle.split('=== RCPI').length - 1
  return `You are a beat pattern sub-clustering agent for the TAB Beat Evaluator project.

BASE: ${baseName}
BATCH: ${batchNum} of ${totalBatches} (approximately ${scriptCount} scripts in this batch)

YOUR TASK: Group every script in this batch into PRELIMINARY clusters based on shared Q1 beat failure mechanism. A separate merge agent combines all batches — focus on beat pattern types.

You have NO TOOL CALLS to make. All data is in this prompt.

=======================================================================
BEAT DATA — THIS BATCH
=======================================================================
${filteredBundle}
=======================================================================
END BEAT DATA
=======================================================================

=======================================================================
REFERENCE: PROTO-SEEDS (named failure types — match to these where applicable)
=======================================================================
${ctx.seeds}
=======================================================================
END PROTO-SEEDS
=======================================================================

MANDATORY FIRST STEP — SCRIPT INVENTORY:
Before clustering, scan the BEAT DATA above for every line starting with "=== RCPI". List every script code you find:
  Found in this batch: RCPIXXXX, RCPIYYYY, ...
  Count: N

You MUST account for every code on this list in your cluster output. A script not placed in any cluster is a dropped script — that is an error.

ORGANIZING PRINCIPLE:
Two scripts cluster together when they share the same KIND of beat sequence driving the Q1 arc to a broken state. NOT which arc stage fails. NOT which wrong arrival type results.

For each cluster, write in EXACTLY this format (keep each entry SHORT — no verbatim quotes):

---
Cluster: [Descriptive name capturing the beat pattern type]
Scripts: RCPIXXXX ($X.XX), RCPIYYYY ($Y.YY), ...
Count: N
Beat pattern type: [2 sentences max — abstract beat TYPE sequence]
Breaks at: [Opening Stage / Midpoint Stage / Pre-merge Stage]
Character state at break: [3-5 words]
Listener state at break: [3-5 words]
PS role: [PS amplifies failure / PS neutral / PS-primary]
Matches seed: [seed name] OR [New pattern]
Severity estimate: [$X.XX–$Y.YY]
Singleton: [Yes / No]
Key evidence: [1 sentence — which script, which beat number, what it shows about the pattern. No verbatim quotes.]
WHY THESE SCRIPTS CLUSTER: [1-2 sentences — the shared mechanism. Be concise.]
---

MANDATORY FINAL CHECK — before returning output:
List all RCPI codes that appear in your cluster output (the Scripts: lines).
Compare to your inventory list above.
Any code in inventory but NOT in your cluster output = dropped script = error. Fix it before returning.`
}

function mergeClusteringPrompt(base, subClusterResults, ctx, scriptCodes) {
  const baseName = base === 'rof' ? 'ROF (Ring of Fire)' : 'FITP (First Time Punishment)'
  const scriptList = scriptCodes.join(', ')
  const scriptCount = scriptCodes.length
  return `You are a cluster merge agent for the TAB Beat Evaluator project.

BASE: ${baseName}
TOTAL SCRIPTS YOU MUST ACCOUNT FOR: ${scriptCount}

You have NO TOOL CALLS to make. All data is in this prompt.

=======================================================================
MANDATORY SCRIPT INVENTORY — every one of these ${scriptCount} codes must appear
in exactly one cluster in your final output. This is the ground truth.
=======================================================================
${scriptList}
=======================================================================
END INVENTORY
=======================================================================

=======================================================================
PRELIMINARY CLUSTER MAPS (from ${base.toUpperCase()} sub-clustering agents)
=======================================================================
${subClusterResults}
=======================================================================
END PRELIMINARY CLUSTER MAPS
=======================================================================

=======================================================================
REFERENCE: WINNER TEMPLATES (for TEMPLATE-ADJACENT vs NOVEL classification)
=======================================================================
${ctx.winner_templates}
=======================================================================
END WINNER TEMPLATES
=======================================================================

=======================================================================
REFERENCE: MERGE TARGETS + PROTO-SEEDS
=======================================================================
${ctx.merge_targets}

${ctx.seeds}
=======================================================================
END REFERENCE
=======================================================================

=======================================================================
YOUR FOUR-STEP PROCESS (execute in this exact order)
=======================================================================

STEP 1 — BUILD CROSS-BATCH SCRIPT REGISTRY

Before doing anything else: go through every cluster in every sub-batch and build a complete list of which scripts appear where. Format:

  Script registry:
  RCPIXXXX → SUB-BATCH N, Cluster "[name]"
  RCPIYYYY → SUB-BATCH M, Cluster "[name]"
  ...

Then check: are any codes from the MANDATORY SCRIPT INVENTORY missing from this registry? If yes, list them as UNPLACED.
Any UNPLACED scripts must be placed into a cluster in Step 2 — they cannot be dropped.

---

STEP 2 — IDENTIFY AND MERGE DUPLICATE CLUSTERS

Sub-batches worked independently, so they may have named the same failure pattern differently. Two clusters from different batches are DUPLICATES if they share the same underlying beat mechanism — NOT just if they share the same cluster name.

Test for duplicates by comparing these three fields across all cluster pairs:
  a. Beat pattern type — do they describe the same sequence of beat TYPES at the same arc stage?
  b. Breaks at — same stage?
  c. Character state at break + Listener state at break — same arrival damage?

If two clusters from different batches pass all three tests, they are the same failure pattern and must be MERGED into one cluster containing all scripts from both.

When merging:
  - Combined script list = all scripts from both clusters
  - Beat evidence = keep the best verbatim evidence from each (retain at least 2 scripts' evidence)
  - Beat pattern type description = prefer the more specific / mechanistic wording
  - Name = use the more descriptive name, or combine if both are equally specific

If a cluster has no match across any other batch, it remains its own cluster.

For UNPLACED scripts (from Step 1): place each one into the cluster whose beat pattern type most closely matches its evidence in the sub-batch output, OR create a new singleton cluster if no match exists.

---

STEP 3 — CLASSIFY EACH MERGED CLUSTER

For each final cluster, read the winner templates and determine:
  TEMPLATE-ADJACENT [Template X]: The loser arc resembles winner template X (A–G for ROF, T1–T5 for FITP) but execution breaks at a specific stage. Name the template and the divergence stage.
  NOVEL ARC: The loser arc does NOT resemble any winner template. No established winning path exists for this beat approach.

---

STEP 4 — WRITE FINAL CLUSTER MAP

For each merged cluster, write in EXACTLY this format (BEAT EVIDENCE is NOT included here — writing agents receive the full raw beat data directly):

---
Cluster: [Descriptive name]
Scripts: RCPIXXXX ($X.XX), RCPIYYYY ($Y.YY), ...
Count: N
Beat pattern type: [2 sentences — abstract beat TYPE sequence, not script-specific content]
Arc type: TEMPLATE-ADJACENT [Template X] — diverges at [stage] / NOVEL ARC
Breaks at: [Opening Stage / Midpoint Stage / Pre-merge Stage]
Character state at break: [3-5 words]
Listener state at break: [3-5 words]
PS role: [PS amplifies failure / PS neutral / PS-primary]
Base scope: [${base.toUpperCase()} only / base-invariant]
Matches seed: [seed name] OR [New pattern — no existing seed]
Severity estimate: [$X.XX–$Y.YY from actual CPIs in this cluster]
Singleton: [Yes / No]
Key diagnostic beat: [1 sentence — the single most diagnostic beat in any script in this cluster, identifying which script and which beat number]
WHY THESE SCRIPTS CLUSTER: [2-3 sentences — the shared upstream beat mechanism]
---

After writing ALL clusters, write a VERIFICATION BLOCK:

VERIFICATION:
Scripts in final map: [comma-separated list of every RCPI code in any Scripts: line above]
Count: [N]
Missing from inventory: [codes from MANDATORY SCRIPT INVENTORY not in the list above, or NONE]
Duplicate appearances: [any code appearing in more than one cluster, or NONE]

If Missing or Duplicate are non-empty: fix before returning. Do not return with missing or duplicated scripts.`
}

function validationPrompt(rofMap, fitpMap) {
  return `You are an adversarial cluster validation agent for the TAB Beat Evaluator project.

YOUR TASK: Adversarially validate the cluster maps from two clustering agents (ROF and FITP). For EVERY cluster, return a verdict. Be skeptical — your job is to catch weak clustering, not to confirm everything.

You have NO TOOL CALLS to make. All data is in this prompt.

=== ROF CLUSTER MAP ===
${rofMap}
=== END ROF CLUSTER MAP ===

=== FITP CLUSTER MAP ===
${fitpMap}
=== END FITP CLUSTER MAP ===

For EACH cluster, check ALL of the following:

1. EVIDENCE VALIDITY: Do the quoted beats in BEAT EVIDENCE actually demonstrate the stated beat pattern type? Or does the evidence only show surface similarity ("both scripts have sad beats") without proving the same mechanism?

2. INTERNAL CONSISTENCY: Do ALL scripts in the cluster actually share the same failure mechanism? Or do some scripts fit loosely / belong elsewhere?

3. CROSS-CLUSTER OVERLAP: Do any two clusters describe the same root failure mechanism under different names? If yes → MERGE-WITH

4. BASE-INVARIANT VALIDITY: If labeled "base-invariant," is there genuine evidence from both ROF and FITP scripts? If labeled "base-invariant" but evidence is only from one base → flag this in reason field, still CONFIRM if otherwise sound

5. SINGLETON VALIDITY: Singletons are allowed. Note them but do not reject them — they get PROVISIONAL labels in the writing phase.

VERDICT OPTIONS per cluster:
- CONFIRMED: Beat evidence clearly proves shared mechanism. Scripts genuinely belong together.
- DISPUTED: Evidence does not clearly prove shared mechanism, OR scripts within the cluster don't share the same mechanism. Clustering agent gets one retry.
- MERGE-WITH [cluster name]: Two clusters share the same root failure mechanism — they should be one entry. Specify which cluster to merge WITH.

For your structured output, include for EACH cluster:
- cluster_name: exact name from the cluster map
- base: "rof" or "fitp"
- scripts: the list of script codes from the cluster map
- verdict: CONFIRMED / DISPUTED / MERGE-WITH
- merge_with: (only if MERGE-WITH) the name of the other cluster
- singleton: true/false
- reason: your reasoning — for CONFIRMED: why evidence is sound; for DISPUTED: what specifically fails; for MERGE-WITH: why same root mechanism`
}

function writingPrompt(clusterEntry, scripts, filteredBundle, ctx, singleton, provisional) {
  const provNote = provisional
    ? '\n\n**PROVISIONAL LABEL REQUIRED**: This cluster was DISPUTED and not resolved in retry, OR is a singleton. Add "(PROVISIONAL — [reason])" to the failure signature name. The RELATED FAILURES cross-reference requirement is waived for PROVISIONAL entries.'
    : ''
  const singletonNote = singleton
    ? '\n\n**SINGLETON**: This cluster contains only 1 script. For SCRIPTS + EVIDENCE, provide maximum detail for that one script — show exactly how the abstract beat pattern manifested in every relevant beat. Label the entry PROVISIONAL in the name.'
    : ''
  return `You are a failure signature writing agent for the TAB Beat Evaluator project.

YOUR TASK: Write ONE complete failure signature entry using the cluster data and beat source data below.

This is the loser-side knowledge base for a pre-script beat evaluation tool. Writers submit beat plans; the tool scans for known failure patterns. Your entry must be precise enough that the tool can recognize this failure pattern in any new submission — not just in the scripts you analyze here.${provNote}${singletonNote}

=== YOUR CLUSTER (write the failure signature for this cluster ONLY) ===
${clusterEntry}
=== END CLUSTER ===

=== BEAT SOURCE DATA (verbatim from beat tables — use this as your primary evidence) ===
${filteredBundle}
=== END BEAT SOURCE DATA ===

=== REFERENCE: MERGE TARGETS FOR THIS BASE (use for WHY THIS STATE FAILS AT MERGE section) ===
${ctx.merge_targets}
=== END MERGE TARGETS ===

=== REFERENCE: PROTO-SEEDS (use as seed text to expand IF this cluster matches a seed) ===
${ctx.seeds}
=== END PROTO-SEEDS ===

Now write the complete failure signature using the format below. Meet ALL minimum sentence counts.

${FORMAT_SPEC}

${ACCURACY_RULES}`
}

function reviewPrompt() {
  return `You are a depth reviewer for the TAB Beat Evaluator project.

YOUR TASK: Read the failure_signatures.md file and check every failure signature entry against the depth checklist below. For each section of each entry, return PASS or THIN.

READ: ${FAILURE_SIGS_PATH}

For each entry, check every section against these criteria:

| Section | PASS criteria | THIN criteria |
|---|---|---|
| BEAT PATTERN SIGNATURE | Beat type sequence, abstract (not script-specific), 2+ sentences | Script-specific only, or fewer than 2 sentences |
| BASE SCOPE | Scope stated, 1-2 sentences | Missing |
| SEVERITY RANGE | Actual script CPIs cited, 2 sentences | Placeholder, generic range, or missing |
| FIX SCOPE | One of three buckets stated (Beat-level / Arc-level / Concept-level) + rationale sentence. Must be derivable from CHARACTER STATE CHAIN and LISTENER STATE CHAIN | Bucket label only with no rationale, or MISSING — a missing FIX SCOPE is always THIN regardless of other section quality |
| WHAT THIS FAILURE IS | Psychological mechanism, 3+ sentences | Label only, or 1-2 sentences |
| PS CONTRIBUTION | Sourced from actual PS data, 2+ sentences | Generic, unreferenced, or missing |
| EARLY WARNING SIGNAL | Specific beat types, 4+ sentences | Abstract, or fewer than 3 sentences |
| WHERE IT BREAKS — Character | 3+ sentences, unrecoverable path explained | Just "character feels X" with no mechanism |
| WHERE IT BREAKS — Listener | 4+ sentences, unrecoverable path explained | Just "listener feels X" with no mechanism |
| CHARACTER STATE CHAIN | All 4 sub-parts present, each 2+ sentences | Any sub-part missing or under 2 sentences |
| LISTENER STATE CHAIN | All 4 sub-parts present, each 2+ sentences | Any sub-part missing or under 2 sentences |
| RECOVERY WINDOW | States recoverable or terminal, 2+ sentences | Missing or vague ("it depends") |
| WHY THIS STATE FAILS AT MERGE | Character + listener + named merge point, 4+ sentences | Generic ("doesn't work") or fewer than 3 sentences |
| HOW TOOL EXPLAINS | Plain language, 2-3 sentences, no jargon | Jargon, or restates mechanism |
| SCRIPTS + EVIDENCE | 2+ scripts with pattern manifestation shown (not just cited) | Citations only, CPI missing, or single script |
| STRUCTURAL FIX | Specific reorder/prune OR named new beat type | "Fix the arc" generics |
| RELATED FAILURES | 1+ cross-reference (waived for PROVISIONAL) | Missing (non-PROVISIONAL entries only) |
| CPI values | No [CPI: N/A] or placeholder values anywhere | Any placeholder |

Return structured results for every entry. For each THIN section, describe the specific issue.`
}

function fixPrompt(signatureName, section, issue, base) {
  return `You are a targeted fix agent for the TAB Beat Evaluator project.

YOUR TASK: Fix ONE specific section of ONE failure signature entry in failure_signatures.md.

Target entry: "${signatureName}"
Target section: ${section}
Issue identified by reviewer: ${issue}
Base: ${base}

FILE TO READ AND EDIT: ${FAILURE_SIGS_PATH}

STEPS:
1. Read failure_signatures.md
2. Find the entry "${signatureName}"
3. Find the section "${section}" within that entry
4. Rewrite ONLY that section to meet the depth requirement:
   - Meet minimum sentence counts for this section (see criteria below)
   - Source all character-action claims from the beat data already in the entry's SCRIPTS + EVIDENCE section
   - Do NOT change any other section
5. Edit failure_signatures.md with the fix

DEPTH REQUIREMENTS FOR ${section.toUpperCase()}:
${section === 'BEAT PATTERN SIGNATURE' ? '2-3 sentences: abstract beat type sequence (not script-specific). The tool will scan for this pattern in writer submissions.' : ''}
${section === 'SEVERITY RANGE' ? '2 sentences: cite actual script CPIs from SCRIPTS + EVIDENCE section. No placeholder ranges.' : ''}
${section === 'FIX SCOPE' ? 'One sentence with bucket label (Beat-level / Arc-level / Concept-level) + one rationale sentence. Derive from CHARACTER STATE CHAIN and LISTENER STATE CHAIN: both channels failing throughout all boundaries → concept-level; both failing from a specific multi-beat section → arc-level; one channel or localized single beat → beat-level.' : ''}
${section === 'WHAT THIS FAILURE IS' ? '3-4 sentences: psychological mechanism. Why does this beat sequence produce this state damage? What was the writer trying to achieve and why did it fail?' : ''}
${section === 'PS CONTRIBUTION' ? '2-3 sentences: sourced from PS exit state data in the entry. Not generic.' : ''}
${section === 'EARLY WARNING SIGNAL' ? '4-5 sentences: specific beat types in beats 1-3. Concrete enough for the tool to detect early.' : ''}
${section.includes('Character state impact') ? '3-4 sentences: character state before the break; what the beat does to her internal state; why she cannot un-feel it; why subsequent beats cannot restore trajectory.' : ''}
${section.includes('Listener state impact') ? '4-5 sentences: listener state before the break; what this beat does; WHY the arc cannot recover; the specific mechanism of state damage.' : ''}
${section.includes('CHARACTER STATE CHAIN') ? 'All 4 sub-parts (Before break / At the break / Compounding / At merge), each 2-3 sentences minimum.' : ''}
${section.includes('LISTENER STATE CHAIN') ? 'All 4 sub-parts (Before break / At the break / Compounding / At merge), each 2-3 sentences minimum.' : ''}
${section === 'RECOVERY WINDOW' ? '2-3 sentences: states whether recoverable (with specific beat type + stage boundary) or terminal (with explanation).' : ''}
${section === 'WHY THIS STATE FAILS AT MERGE' ? '4-5 sentences: both character AND listener arrival states connected to the named merge point. What base moment requires vs what they actually hold.' : ''}
${section === 'HOW THE TOOL EXPLAINS THIS TO THE WRITER' ? '2-3 sentences: plain language, no jargon, specific enough that a writer knows exactly which beat broke their arc.' : ''}
${section === 'SCRIPTS + EVIDENCE' ? 'Minimum 2 scripts (or 1 for PROVISIONAL). Each must show HOW the abstract pattern manifested — not just citation. 3-4 sentences per script with verbatim beat quotes.' : ''}
${section === 'STRUCTURAL FIX' ? 'Specific reorder/prune that restores trajectory, OR explanation of what new beat type is required and what function it serves. Not "fix the arc."' : ''}
${section === 'RELATED FAILURES' ? '1+ cross-reference naming which other failure signature this resembles and which is root cause vs downstream effect.' : ''}

${ACCURACY_RULES}

TOOL CALL LIMIT: 10. Read the file, make the edit — that is 2 tool calls.`
}

// === MAIN WORKFLOW ===

phase('Data prep')
log('Launching 9 parallel agents: 7 batch reads + 2 context extractions')

// ROF batches: 30 scripts → 4 batches of [8, 8, 8, 6]
// FITP batches: 23 scripts → 3 batches of [8, 8, 7]
const rofBatches = chunk(ROF_LOSERS, 8)  // indices 0-3
const fitpBatches = chunk(FITP_LOSERS, 8)  // indices 4-6

const allParallel = [
  // ROF batch agents (4)
  ...rofBatches.map((scripts, i) => () =>
    agent(batchPrompt(scripts, 'rof'), {label: `batch:rof:${i + 1}`, phase: 'Data prep', effort: 'low'})
  ),
  // FITP batch agents (3)
  ...fitpBatches.map((scripts, i) => () =>
    agent(batchPrompt(scripts, 'fitp'), {label: `batch:fitp:${i + 1}`, phase: 'Data prep', effort: 'low'})
  ),
  // Context agents (2)
  () => agent(contextPrompt('rof'), {label: 'context:rof', schema: CONTEXT_SCHEMA, phase: 'Data prep', effort: 'low'}),
  () => agent(contextPrompt('fitp'), {label: 'context:fitp', schema: CONTEXT_SCHEMA, phase: 'Data prep', effort: 'low'}),
]

const prepResults = await parallel(allParallel)

// Extract results
const rofBatchResults = prepResults.slice(0, rofBatches.length).filter(Boolean)
const fitpBatchResults = prepResults.slice(rofBatches.length, rofBatches.length + fitpBatches.length).filter(Boolean)
const rofCtx = prepResults[rofBatches.length + fitpBatches.length]
const fitpCtx = prepResults[rofBatches.length + fitpBatches.length + 1]

if (!rofCtx || !fitpCtx) {
  log('ERROR: Context agents failed. Cannot proceed without context data.')
  return {error: 'Context agents failed', prepResults}
}

// Assemble base bundles
const rofBundle = rofBatchResults.join('\n\n')
const fitpBundle = fitpBatchResults.join('\n\n')
log(`ROF bundle assembled: ${rofBundle.length} chars from ${rofBatchResults.length}/${rofBatches.length} batches`)
log(`FITP bundle assembled: ${fitpBundle.length} chars from ${fitpBatchResults.length}/${fitpBatches.length} batches`)

// === CLUSTERING (sub-batch approach: 10 scripts per sub-agent, then merge) ===
phase('Cluster')

// Split bundle string into sub-bundles of batchSize scripts each
function splitBundle(bundleStr, batchSize) {
  const parts = bundleStr.split('\n=== RCPI')
  const entries = parts.map((p, i) => i === 0 ? p.trim() : ('=== RCPI' + p).trim())
    .filter(e => e.startsWith('=== RCPI'))
  const batches = []
  for (let i = 0; i < entries.length; i += batchSize) {
    batches.push(entries.slice(i, i + batchSize).join('\n\n'))
  }
  return batches
}

const rofSubBundles = splitBundle(rofBundle, 10)
const fitpSubBundles = splitBundle(fitpBundle, 10)
log('Sub-bundles: ROF ' + rofSubBundles.length + ' batches | FITP ' + fitpSubBundles.length + ' batches')

// Run all sub-clustering agents in parallel (no winner templates — ~20K chars each)
const allSubAgents = [
  ...rofSubBundles.map((b, i) => () => agent(
    subClusteringPrompt('rof', b, rofCtx, i + 1, rofSubBundles.length),
    {label: 'subcluster:rof:' + (i + 1), phase: 'Cluster'}
  )),
  ...fitpSubBundles.map((b, i) => () => agent(
    subClusteringPrompt('fitp', b, fitpCtx, i + 1, fitpSubBundles.length),
    {label: 'subcluster:fitp:' + (i + 1), phase: 'Cluster'}
  )),
]

const allSubResults = await parallel(allSubAgents)

const rofSubResults = allSubResults.slice(0, rofSubBundles.length)
const fitpSubResults = allSubResults.slice(rofSubBundles.length)

const rofSubFailed = rofSubResults.filter(r => !r).length
const fitpSubFailed = fitpSubResults.filter(r => !r).length
if (rofSubFailed > 0 || fitpSubFailed > 0) {
  log('WARNING: ' + rofSubFailed + ' ROF + ' + fitpSubFailed + ' FITP sub-agents failed — proceeding with available results')
}
log('Sub-clustering done: ROF ' + rofSubResults.filter(Boolean).length + '/' + rofSubBundles.length + ' | FITP ' + fitpSubResults.filter(Boolean).length + '/' + fitpSubBundles.length)

// Merge sub-cluster results (merge agents add winner templates for TEMPLATE-ADJACENT vs NOVEL classification)
const rofSubText = rofSubResults.filter(Boolean).map((r, i) => '=== SUB-BATCH ' + (i + 1) + ' ===\n' + r).join('\n\n')
const fitpSubText = fitpSubResults.filter(Boolean).map((r, i) => '=== SUB-BATCH ' + (i + 1) + ' ===\n' + r).join('\n\n')

const rofCodes = ROF_LOSERS.map(s => s.code)
const fitpCodes = FITP_LOSERS.map(s => s.code)

const [rofClusters, fitpClusters] = await parallel([
  () => agent(mergeClusteringPrompt('rof', rofSubText, rofCtx, rofCodes), {label: 'merge:rof', phase: 'Cluster'}),
  () => agent(mergeClusteringPrompt('fitp', fitpSubText, fitpCtx, fitpCodes), {label: 'merge:fitp', phase: 'Cluster'}),
])

if (!rofClusters || !fitpClusters) {
  log('ERROR: One or both merge agents failed')
  return {error: 'Clustering merge failed', rofClusters, fitpClusters}
}

log('Merge complete. ROF clusters: ' + (rofClusters.match(/^Cluster:/gm) || []).length + ' | FITP clusters: ' + (fitpClusters.match(/^Cluster:/gm) || []).length)

// === VALIDATION ===
phase('Validate')
log('Launching adversarial cluster validation agent')

const validation = await agent(
  validationPrompt(rofClusters, fitpClusters),
  {label: 'cluster-validation', schema: VALIDATION_SCHEMA, phase: 'Validate'}
)

if (!validation) {
  log('ERROR: Validation agent failed')
  return {error: 'Validation failed', rofClusters, fitpClusters}
}

log(`Validation complete: ${validation.summary}`)

// Handle DISPUTED clusters — one retry per base
const disputed = validation.results.filter(r => r.verdict === 'DISPUTED')
let finalValidation = validation

if (disputed.length > 0) {
  log(`${disputed.length} disputed cluster(s): ${disputed.map(d => d.cluster_name).join(', ')} — running retry`)
  const disputedRof = disputed.filter(d => d.base === 'rof')
  const disputedFitp = disputed.filter(d => d.base === 'fitp')

  const retryResults = await parallel([
    disputedRof.length > 0 ? () => agent(
      `CLUSTER VALIDATION RETRY — ROF\n\nThe following clusters were DISPUTED by the validation agent:\n${disputedRof.map(d => `Cluster: ${d.cluster_name}\nValidation reason: ${d.reason}`).join('\n\n')}\n\nROF CLUSTER MAP (re-evaluate these specific clusters only, find additional beat evidence OR re-cluster the scripts differently):\n${rofClusters}`,
      {label: 'retry:rof', schema: VALIDATION_SCHEMA, phase: 'Validate'}
    ) : () => Promise.resolve(null),
    disputedFitp.length > 0 ? () => agent(
      `CLUSTER VALIDATION RETRY — FITP\n\nThe following clusters were DISPUTED:\n${disputedFitp.map(d => `Cluster: ${d.cluster_name}\nValidation reason: ${d.reason}`).join('\n\n')}\n\nFITP CLUSTER MAP:\n${fitpClusters}`,
      {label: 'retry:fitp', schema: VALIDATION_SCHEMA, phase: 'Validate'}
    ) : () => Promise.resolve(null),
  ])

  // Merge retry results with original validation, marking still-DISPUTED as PROVISIONAL
  const retryRof = retryResults[0]
  const retryFitp = retryResults[1]
  const mergedResults = validation.results.map(r => {
    if (r.verdict !== 'DISPUTED') return r
    const retryResult = (r.base === 'rof' ? retryRof : retryFitp)
    if (!retryResult) return {...r, verdict: 'CONFIRMED', reason: r.reason + ' [PROVISIONAL — retry not available]', _provisional: true}
    const retried = retryResult.results.find(rr => rr.cluster_name === r.cluster_name)
    if (!retried || retried.verdict === 'DISPUTED') {
      return {...r, verdict: 'CONFIRMED', reason: r.reason + ' [PROVISIONAL — still disputed after retry]', _provisional: true}
    }
    return retried
  })
  finalValidation = {results: mergedResults, summary: validation.summary + ' (with retry applied)'}
  log(`After retry: ${mergedResults.filter(r => r._provisional).length} cluster(s) marked PROVISIONAL`)
}

// Handle MERGE-WITH — combine cluster entries before writing
const mergeWithResults = finalValidation.results.filter(r => r.verdict === 'MERGE-WITH')
const processedMerges = new Set()
const finalClusters = []

for (const r of finalValidation.results) {
  if (r.verdict === 'MERGE-WITH') {
    const target = r.merge_with
    if (!processedMerges.has(r.cluster_name) && !processedMerges.has(target)) {
      // Create a merged cluster entry
      const targetEntry = finalValidation.results.find(rr => rr.cluster_name === target)
      finalClusters.push({
        cluster_name: `${r.cluster_name} + ${target}`,
        base: r.base,
        scripts: [...r.scripts, ...(targetEntry ? targetEntry.scripts : [])],
        verdict: 'CONFIRMED',
        singleton: false,
        reason: `Merged: ${r.reason}`,
        _merged: true,
        _provisional: false,
      })
      processedMerges.add(r.cluster_name)
      if (target) processedMerges.add(target)
    }
  } else if (!processedMerges.has(r.cluster_name)) {
    finalClusters.push(r)
    processedMerges.add(r.cluster_name)
  }
}

const confirmedClusters = finalClusters.filter(r => r.verdict === 'CONFIRMED' || r._provisional)
log(`Final clusters to write: ${confirmedClusters.length} (${confirmedClusters.filter(r => r.singleton).length} singletons, ${confirmedClusters.filter(r => r._provisional).length} provisional)`)

// === WRITING AGENTS ===
phase('Write')
log(`Launching ${confirmedClusters.length} writing agents in parallel`)

// Extract the cluster map entry text for each cluster
function extractClusterEntry(clusterMap, clusterName) {
  const start = clusterMap.indexOf('Cluster: ' + clusterName)
  if (start === -1) return `Cluster: ${clusterName}\n[Cluster entry not found in cluster map]`
  const nextCluster = clusterMap.indexOf('\nCluster: ', start + 1)
  return nextCluster === -1 ? clusterMap.slice(start) : clusterMap.slice(start, nextCluster)
}

const signatures = await parallel(
  confirmedClusters.map(cluster => () => {
    const clusterMap = cluster.base === 'rof' ? rofClusters : fitpClusters
    const ctx = cluster.base === 'rof' ? rofCtx : fitpCtx
    const bundle = cluster.base === 'rof' ? rofBundle : fitpBundle

    // For merged clusters, try both cluster names
    let clusterEntry
    if (cluster._merged) {
      const [nameA, nameB] = cluster.cluster_name.split(' + ')
      const entryA = extractClusterEntry(clusterMap, nameA.trim())
      const entryB = extractClusterEntry(clusterMap, nameB.trim())
      clusterEntry = `MERGED CLUSTER (treat as one failure signature):\n\nPart A:\n${entryA}\n\nPart B:\n${entryB}`
    } else {
      clusterEntry = extractClusterEntry(clusterMap, cluster.cluster_name)
    }

    const filteredBundle = extractScriptEntries(bundle, cluster.scripts)
    const isProvisional = cluster._provisional || cluster.singleton

    return agent(
      writingPrompt(clusterEntry, cluster.scripts, filteredBundle, ctx, cluster.singleton, isProvisional),
      {label: `write:${cluster.cluster_name.slice(0, 30)}`, phase: 'Write'}
    )
  })
)

const writtenSignatures = signatures.filter(Boolean)
log(`${writtenSignatures.length}/${confirmedClusters.length} signatures written`)

// === CONSOLIDATION ===
phase('Consolidate')
log('Appending all failure signatures to failure_signatures.md')

// Split by base for ordered insertion
const rofSignatures = writtenSignatures.filter((_, i) => confirmedClusters[i] && confirmedClusters[i].base === 'rof')
const fitpSignatures = writtenSignatures.filter((_, i) => confirmedClusters[i] && confirmedClusters[i].base === 'fitp')

const consolidatePrompt = `You are a file-writing agent for the TAB Beat Evaluator project.

YOUR TASK: Write the failure signature entries into failure_signatures.md.

FILE: ${FAILURE_SIGS_PATH}

STEPS:
1. Read the current failure_signatures.md
2. Replace the placeholder text "*(to be populated by 5B-3 writing agents)*" in the ROF section with the ROF entries below
3. Replace the placeholder text "*(to be populated by 5B-3 writing agents)*" in the FITP section with the FITP entries below
4. Write the updated file

ROF FAILURE SIGNATURES (${rofSignatures.length} entries — insert in order as shown):
${rofSignatures.join('\n\n---\n\n')}

FITP FAILURE SIGNATURES (${fitpSignatures.length} entries — insert in order as shown):
${fitpSignatures.join('\n\n---\n\n')}

Preserve all other content in failure_signatures.md exactly. Only replace the placeholder lines. Add "---" separators between entries.

TOOL CALL LIMIT: 10. Read file (1 call) + write file (1 call) = 2 calls needed.`

const consolidationResult = await agent(consolidatePrompt, {label: 'consolidate-write', phase: 'Consolidate'})
log('Consolidation complete: ' + (consolidationResult || '[no result]').slice(0, 100))

// === REVIEW ===
phase('Review')
log('Launching depth reviewer agent')

const review = await agent(reviewPrompt(), {label: 'reviewer', schema: REVIEW_SCHEMA, phase: 'Review'})

if (!review) {
  log('ERROR: Reviewer agent failed')
  return {error: 'Review failed', signaturesWritten: writtenSignatures.length}
}

log(`Review complete: ${review.overall_summary}`)
const thinEntries = review.entries.filter(e => e.overall === 'THIN')
log(`THIN entries: ${thinEntries.length} | PASS entries: ${review.entries.length - thinEntries.length}`)

// === TARGETED FIX AGENTS ===
phase('Fix')
const thinSections = thinEntries.flatMap(e =>
  e.thin_sections.map(s => ({signatureName: e.signature_name, section: s.section, issue: s.issue}))
)

if (thinSections.length === 0) {
  log('No THIN sections — all entries passed depth review')
} else {
  log(`Launching ${thinSections.length} targeted fix agent(s)`)
  // Determine base for each thin section (for fix agent context)
  function getBaseForSignature(name) {
    const rofNames = confirmedClusters.filter(c => c.base === 'rof').map(c => c.cluster_name)
    return rofNames.some(n => name.includes(n.slice(0, 10))) ? 'rof' : 'fitp'
  }

  await parallel(
    thinSections.map(ts => () => agent(
      fixPrompt(ts.signatureName, ts.section, ts.issue, getBaseForSignature(ts.signatureName)),
      {label: `fix:${ts.signatureName.slice(0, 20)}:${ts.section.slice(0, 15)}`, phase: 'Fix'}
    ))
  )
  log('Fix agents complete')
}

return {
  totalSignatures: writtenSignatures.length,
  rofCount: rofSignatures.length,
  fitpCount: fitpSignatures.length,
  singletons: confirmedClusters.filter(c => c.singleton).length,
  provisional: confirmedClusters.filter(c => c._provisional).length,
  merged: confirmedClusters.filter(c => c._merged).length,
  review: {
    total: review.entries.length,
    pass: review.entries.filter(e => e.overall === 'PASS').length,
    thin: thinEntries.length,
    thinFixed: thinSections.length,
  },
  summary: review.overall_summary,
}
