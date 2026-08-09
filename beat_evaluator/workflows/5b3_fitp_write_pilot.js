export const meta = {
  name: '5b3-fitp-write-pilot',
  description: 'PILOT: 2-cluster test of Phase 3a pipeline. No context agent — each writing agent reads reference files directly. 3 agents total.',
  phases: [
    { title: 'Write', detail: '2 parallel writing agents — each reads own beat/PS/reference files directly' },
    { title: 'Collect', detail: '1 agent — reads 2 entry files → pilot_generation_output.json' },
  ],
}

// === PATHS (identical to 5b3_fitp_write.js) ===
const BT_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
const PS_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/ps_extractions'
const WINNER_TEMPLATES_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/winner_templates.md'
const FAILURE_SIGS_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/failure_signatures.md'
const DATA_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data'

// === PILOT CLUSTERS (2 of 15) ===
// power_destroyed: singleton, 1 script (RCPI4027)
// near_death_float: 2 scripts (RCPI3777, RCPI3978)
const PILOT_CLUSTERS = [
  {
    name: 'power_destroyed',
    scripts: ["RCPI4027"],
    cpis: {"RCPI4027": 8.37},
    singleton: true,
    breaksAt: 'Opening',
    psRole: 'amplifies_failure',
    severity: '$8.37',
    matchesSeed: 'New pattern — power_destroyed (Opening variant)',
    beatPatternType: `Q1 opens at the exact moment the fated bond is being severed in historical time. The forward mechanism (bond, silver light threads, love) is established and destroyed simultaneously in the Opening beats, preventing it from ever functioning as a sustained question. Both characters are fully conscious and pleading as the power is revoked, making the listener witness to a loss they cannot interrupt.`,
    charStateAtBreak: `Helpless love facing its own erasure while still conscious — both characters are present and pleading rather than passive during the destruction; they are not unaware victims but fully conscious participants whose agency is overridden by third-party authority.`,
    listenerStateAtBreak: `Emotional devastation — the listener watches two people plead for what is about to be taken from them while knowing the pleas will fail; the full consciousness of both characters during the severing makes the loss more devastating than if they were unaware.`,
    whyCluster: `Singleton. The beat type — bond established and destroyed simultaneously at Opening, both parties fully conscious — is distinct from other Opening-break patterns. In pure_victimhood_opening the protagonist lacks agency and a power signal was never established; here, a power signal (the bond) is explicitly established and then explicitly destroyed in the same beat sequence while both characters plead. The full consciousness of both characters during the severing is the defining feature: it converts the listener's energy from anticipatory investment into immediate devastating grief before the present-day story begins.`,
    beatEvidence: `RCPI4027 ($8.37): The Q1's first substantial beat establishes the fated bond at the exact moment of its destruction — both characters plead consciously while a third-party authority overrides them — so the bond-as-forward-mechanism is established and eliminated before any sustained forward question can form; the PS's reclamation energy is immediately spent on grief.
  Break quote: "Talia, despite bruises and chains, whispers 'Don't do this'; Damon warns in a guttural voice that breaking the bond will unleash chaos and doom them all — neither is heard."
  Listener state: "Emotional devastation — watching two people plead for what is about to be taken from them, knowing the pleas will fail."`,
  },
  {
    name: 'near_death_float',
    scripts: ["RCPI3777", "RCPI3978"],
    cpis: {"RCPI3777": 9.33, "RCPI3978": 8.6},
    singleton: false,
    breaksAt: 'Midpoint',
    psRole: 'neutral',
    severity: '$8.60–$9.33',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `Q1 peaks at a mate-recognition or power-manifestation beat, then immediately descends into a near-death floating state in which the protagonist's consciousness drifts in a void, finding the silence of approaching death more restful than living. The passive float beat converts peak forward urgency into aching sadness before any recovery can occur.`,
    charStateAtBreak: `Protagonist enters a dissociative near-death state in which physical suffering disappears into weightless stillness, and the character registers the absence of pain — even if that means death — as preferable to continued existence. The equanimity or faint domestic regret reveals how completely servitude has overwritten the protagonist's sense of self.`,
    listenerStateAtBreak: `Listener shifts from dramatic irony or anticipatory urgency into aching sadness or strange heartbreak. The involuntary domestic thought or deadpan equanimity of near-death makes the listener feel the full tragic weight of what has been done to this character, converting forward excitement into devastated recognition.`,
    whyCluster: `Both Q1s share an almost-identical break sequence: a mate-recognition or power-manifestation peak immediately succeeded by the protagonist's consciousness floating in near-death darkness, registering the absence of pain as preferable to survival. The beat type is highly specific — protagonist spirit in void, finding death restful — and produces the same listener shift in both scripts: from dramatic irony or anticipatory urgency to aching sadness. The float beat is not a narrative event but a state-of-being beat, which is why it drains urgency so completely. This is distinct from violence_saturation (dissociation caused by external accumulating violence rather than a single passive drift beat) and altitude_collapse_defeat_after_peak (defeat imposed by external agency rather than a willing release into death).`,
    beatEvidence: `RCPI3777 ($9.33): After a mate-recognition peak the protagonist immediately enters a near-death float; the involuntary domestic regret (unfinished dinner prep) reveals total identity erasure under servitude and converts listener anticipation into aching tenderness, draining kinetic forward urgency into stillness.
  Break quote: "Talia's spirit drifts in a void — weightless, numb, free from pain; she thinks idly that if this is death it isn't frightening, just quiet; a faint regret surfaces: she hadn't finished preparing the Red Moon's next meal"
  Listener state: "strange heartbreak — the listener feels the tragedy of a young woman whose last earthly thought is about someone else's dinner; tenderness and fury in equal measure"

RCPI3978 ($8.6): Following Damon's mate-recognition peak the protagonist's spirit floats in void, registering death as the first relief she has known; the deadpan equanimity ('a little boring, but peaceful') converts listener excitement into devastated recognition of accumulated suffering.
  Break quote: "Talia's spirit floats in total darkness — blackness, weightlessness, free from pain for the first time she can remember; she finds it quiet, a little boring, but peaceful"
  Listener state: "aching sadness — when death is a relief, the listener fully understands the weight of what she has been carrying"`,
  },
]

// === HELPERS (identical to production) ===

function buildClusterEntry(cluster) {
  const singletonNote = cluster.singleton
    ? '\n⚠️ SINGLETON — 1 script only. Label entry PROVISIONAL. RELATED FAILURES requirement waived.'
    : ''
  const scriptsList = cluster.scripts.map(code => `${code} ($${cluster.cpis[code]})`).join(', ')
  const beatEvBlock = cluster.beatEvidence
    ? `\nKEY BEAT EVIDENCE (identified during clustering — use verbatim quotes in SCRIPTS + EVIDENCE section):\n${cluster.beatEvidence}`
    : ''
  return `Cluster: ${cluster.name}
Base: FITP
Scripts: ${scriptsList}
Count: ${cluster.scripts.length}
Singleton: ${cluster.singleton ? 'Yes' : 'No'}
Breaks at: ${cluster.breaksAt} Stage
PS role: ${cluster.psRole}
Severity estimate: ${cluster.severity}
Matches seed: ${cluster.matchesSeed}${singletonNote}

Beat pattern type:
${cluster.beatPatternType}

Character state at break:
${cluster.charStateAtBreak}

Listener state at break:
${cluster.listenerStateAtBreak}

Why these scripts cluster:
${cluster.whyCluster}
${beatEvBlock}`
}

function stubHeader(cluster) {
  const singletonSuffix = cluster.singleton ? ' ⚠️ singleton' : ''
  return `### FITP — ${cluster.name}${singletonSuffix}`
}

// === FORMAT SPEC (identical to production) ===

const FORMAT_SPEC = `
FAILURE SIGNATURE ENTRY FORMAT — include ALL sections in order, meet ALL minimum sentence counts.
Use PLAIN CAPS for section headers (no bold, no markdown ##) — this matches the existing ROF entry format.
Start the entry with the exact header line for this cluster (provided below), then a blank line, then the first section.

[EXACT HEADER LINE — provided in YOUR CLUSTER block]

BEAT PATTERN SIGNATURE
[2-3 sentences: abstract beat TYPE sequence the tool scans for in any submitted beat plan. Written in terms of beat types (categories of what happens), not script-specific content. This is what the tool pattern-matches against writer submissions.]

BASE SCOPE
[FITP] — [1-2 sentences: is this pattern base-specific or base-invariant? For pure FITP patterns: note what FITP-specific mechanics make this failure possible.]

SEVERITY RANGE
[2 sentences: CPI range from actual scripts in this cluster (cite specific CPIs by code). Does this failure produce near-miss ($7-10) or catastrophic ($11+) outcomes?]

FIX SCOPE
[One sentence beginning with the bucket label, then a rationale sentence. MANDATORY — never omit. Three buckets:]
Beat-level — [concept and arc structure sound; fix targets 1-3 specific beats; explain which beat and why it is targeted]
  — OR —
Arc-level — [concept salvageable but requires restructuring a multi-beat section; explain which section and why section-level change is needed]
  — OR —
Concept-level — [premise incompatible with base mechanics; both character and listener channels fail from opening through all three stage boundaries; explain why no execution adjustment resolves it]

Derivation: classify based on two-channel failure pattern in CHARACTER STATE CHAIN and LISTENER STATE CHAIN — both channels failing throughout all boundaries → concept-level; both failing from a specific multi-beat section onward → arc-level; one channel or a localized single beat → beat-level.

WHAT THIS FAILURE IS
[3-4 sentences: the psychological mechanism — why does this specific beat sequence produce this specific state damage? What was the writer usually trying to achieve, and why does it produce the opposite effect?]

PS CONTRIBUTION
[2-3 sentences: what PS entry state do scripts in this cluster typically deliver? Sourced from PS exit state data in the beat bundles — not generic. Does the PS set up conditions that make this Q1 failure more likely, or is it PS-neutral?]

EARLY WARNING SIGNAL
[4-5 sentences: what specific beat TYPES in beats 1-3 signal this failure is developing? Concrete enough that the tool can detect these early. Not abstract labels — describe what is actually happening in the beats.]

WHERE IT BREAKS

Arc stage: [Opening Stage / Midpoint Stage / Pre-merge Stage]
Beat type / position: [specific beat position and what type of content it introduces]
What the beat is doing: [the writer's intent behind this beat]

Character state impact: [3-4 sentences: character's state going INTO this beat; what the beat does to her internal state; what she now believes/feels/expects that she cannot un-feel; why subsequent beats cannot restore the required character trajectory]

Listener state impact: [4-5 sentences: listener's state going INTO this beat; what this beat does to that state; WHY the arc cannot recover even if later beats try to course-correct; the specific mechanism of the state damage]

CHARACTER STATE CHAIN

Before break: [2-3 sentences: what character state was present — what she believed, felt, expected]

At the break: [3-4 sentences: the specific shift — what she now believes or feels that she cannot un-feel]

Compounding: [2-3 sentences: do subsequent beats deepen the wrong character state? At what point does it become unrecoverable?]

At merge: [3-4 sentences: exact character state at merge — what she knows, doesn't know, feels, expects. Specific enough that the base entry point's effect is predictable]

LISTENER STATE CHAIN

Before break: [2-3 sentences: what state the listener was holding, what they were watching for]

At the break: [3-4 sentences: what specifically changed, what question closed or hope died, why THIS specific beat caused it]

Compounding: [2-3 sentences: do subsequent beats make it worse? What does each subsequent beat do to an already-damaged state?]

At merge: [3-4 sentences: exact state the listener arrives in — what they hold, what they do NOT hold, why the base moment cannot land at the FITP Hospital scene]

RECOVERY WINDOW
[2-3 sentences: after the break point, is damage recoverable or terminal? If recoverable: name the specific beat TYPE that restores trajectory and the arc stage boundary it must appear before. If terminal: explain why no subsequent beat can restore forward-lean state once this break has occurred]

WHY THIS STATE FAILS AT MERGE
[4-5 sentences: connect BOTH character AND listener arrival states to the FITP Hospital scene — "constant soft beeps are soothing" / the moment Damon sits beside her. What the base moment requires them to be holding; what they are actually holding; why the gap means the base moment lands wrong.]

SCRIPTS + EVIDENCE
[For each script in this cluster — show HOW the abstract pattern from BEAT PATTERN SIGNATURE manifested in THIS script's specific beats. NOT just citation — show the manifestation.]
RCPIXXXX ($X.XX): [3-4 sentences quoting specific beat content from the source data and explaining exactly which beats embody the abstract pattern and why they produce the stated mechanism]

STRUCTURAL FIX
[Can this failure be fixed by reordering or pruning existing beats? If yes: name which beat moves where and what that reordering restores. If no: explain why a new beat type is required and what psychological function it must serve — not what it should say]

TEMPLATE NOTE
[Template-adjacent only — at which specific stage does the arc diverge from the named FITP template's path, and what does the template require at that stage that this arc fails to deliver? Omit entirely if no template match.]

RELATED FAILURES
[At least 1 cross-reference: which other failure signature this resembles or co-occurs with, and which is root cause vs downstream effect. WAIVED for PROVISIONAL / singleton entries — write "PROVISIONAL — insufficient corpus for cross-reference" instead]
`

const ACCURACY_RULES = `
MANDATORY AGENT ACCURACY RULES (permanent — do not skip):

Rule 1 — Character-action grounding: Every character + action pairing you write must come directly from the beat table data provided in this prompt. Do not reconstruct character actions from memory, summary, or inference — only from verbatim beat content provided.

Rule 2 — Cross-entry reference anchoring: If you reference a scene or script in RELATED FAILURES or SCRIPTS + EVIDENCE that is not your primary cluster, its beat data must be in the prompt and sourced from it. Do not reference scripts whose data you don't have — flag "cross-reference data not provided" instead.

Rule 3 — Character-action final audit (MANDATORY before returning output):
Re-read your complete output. For every sentence of the form "[Character] did / said / felt / [action] X", confirm that pairing against the beat table data provided in this prompt. If you find any character-action pairing you cannot directly verify in the source data, correct it before returning — do not flag it, fix it.
`

// === PROMPT BUILDERS ===

function writingPrompt(cluster, beatPaths, psPaths, outputPath) {
  const isProvisional = cluster.singleton
  const provNote = isProvisional
    ? '\n\n⚠️ PROVISIONAL ENTRY: This is a singleton cluster (1 script). Label the entry PROVISIONAL in the name. The RELATED FAILURES cross-reference requirement is waived — write "PROVISIONAL — insufficient corpus for cross-reference" instead.'
    : ''
  const altitudeVariantNote = cluster.name !== 'altitude_collapse' && cluster.name.startsWith('altitude_collapse_')
    ? `\n\n⚠️ ALTITUDE COLLAPSE VARIANT: Write ONLY for cluster "${cluster.name}" (scripts: ${cluster.scripts.join(', ')}). Do NOT use beat data or draw content from other altitude_collapse variants.`
    : ''
  const clusterEntry = buildClusterEntry(cluster)
  const beatReadLines = beatPaths.map(p => `  - ${p}`).join('\n')
  const psReadLines = psPaths.map(p => `  - ${p}`).join('\n')
  const minCalls = beatPaths.length + psPaths.length + 2 + 1  // beats + PS + 2 ref file reads + 1 write
  return `You are a failure signature writing agent for the TAB Beat Evaluator project.

YOUR TASK: Write ONE complete failure signature entry for the FITP cluster below, then save it as a JSON file.

This is the loser-side knowledge base for a pre-script beat evaluation tool. Writers submit beat plans; the tool scans for known failure patterns. Your entry must be precise enough that the tool can recognize this failure pattern in any new submission — not just in the scripts you analyze here.${provNote}${altitudeVariantNote}

=== YOUR CLUSTER (write the failure signature for this cluster ONLY) ===
${clusterEntry}
=== END CLUSTER ===

EXACT HEADER LINE FOR YOUR ENTRY: ${stubHeader(cluster)}
Start your entry with this exact header line, followed by a blank line, then the first section.

STEP 1 — READ YOUR BEAT TABLE FILES
Read each of these files using your Read tool:
${beatReadLines}
Fields in each: {code, base, q1_pct, ps, beats: [{what_happens, underlying_emotion, listener_state}]}

STEP 2 — READ YOUR PS EXTRACTION FILES
Read each of these files using your Read tool:
${psReadLines}
Fields in each: {code, base, ps_number, moves: [{verbatim_text, psychological_move, pov, question, listener_state}]}

STEP 3 — READ REFERENCE FILES
Read the FITP winner templates (for TEMPLATE NOTE section):
  File: ${WINNER_TEMPLATES_PATH}
  Read with offset=0, limit=2000 to get FITP-T1 through FITP-T5 templates (they appear in the first half of the file).
  If the FITP templates are not in the first 2000 lines, do a second read with offset=2000.

Read the FITP merge target + seeds (for WHY THIS STATE FAILS AT MERGE and RELATED FAILURES sections):
  File: ${FAILURE_SIGS_PATH}
  Search for "FITP Hospital" section — read with offset=0, limit=2000 first.
  If not found, read with offset=2000, limit=2000.
  Extract: (a) the MERGE TARGET entry for FITP Hospital, (b) the SEED entries under "FITP Hospital — Wrong Arrival Types"

STEP 4 — WRITE THE FAILURE SIGNATURE
Using the beat data from Steps 1-2 and the reference data from Step 3 (plus the KEY BEAT EVIDENCE in your cluster block above), write the complete failure signature entry. The key beat evidence contains verbatim quotes from clustering — use those exact quotes in SCRIPTS + EVIDENCE.

Write the complete failure signature using the format below. Meet ALL minimum sentence counts.

${FORMAT_SPEC}

${ACCURACY_RULES}

STEP 5 — SAVE YOUR OUTPUT AS JSON
After completing the entry, write it to this exact path:
${outputPath}

JSON structure (escape all double quotes and newlines inside the entry string):
{
  "cluster": "${cluster.name}",
  "singleton": ${cluster.singleton},
  "entry": "<YOUR FULL ENTRY TEXT — starting from the header line>",
  "sub_groups_found": [],
  "template_note_included": <true if you wrote a TEMPLATE NOTE section, false if omitted>
}

If you identify distinct sub-groups within this cluster while reading the beat data, list them in sub_groups_found.

TOOL CALL LIMIT: 20 total. Minimum needed: ${minCalls} (${beatPaths.length} beat reads + ${psPaths.length} PS reads + 2 reference reads + 1 write). You have ample budget — use remaining calls to re-read data for accuracy checks.
If you exhaust tool calls before saving, return the full entry text in your response prefixed with "UNSAVED ENTRY:" so it can be recovered.`
}

function pilotCollectPrompt(clusterNames) {
  const outputPath = `${DATA_DIR}/5b3_fitp_pilot_generation_output.json`
  const filePaths = clusterNames.map(name => `${DATA_DIR}/5b3_fitp_entry_${name}.json`).join('\n')
  const totalClusters = clusterNames.length
  return `You are a collect agent for the TAB Beat Evaluator project (PILOT run — 2 clusters).

YOUR TASK: Read ${totalClusters} individual FITP failure signature entry files and combine them into one pilot output JSON file.

STEP 1 — READ ALL ${totalClusters} ENTRY FILES
Read each of these files using your Read tool:
${filePaths}

STEP 2 — CLASSIFY AS PASSED OR FLAGGED
For each file:
- PASSED: the "entry" field is non-empty AND contains at least 10 of the 16 required section headers (BEAT PATTERN SIGNATURE, BASE SCOPE, SEVERITY RANGE, FIX SCOPE, WHAT THIS FAILURE IS, PS CONTRIBUTION, EARLY WARNING SIGNAL, WHERE IT BREAKS, CHARACTER STATE CHAIN, LISTENER STATE CHAIN, RECOVERY WINDOW, WHY THIS STATE FAILS AT MERGE, SCRIPTS + EVIDENCE, STRUCTURAL FIX, TEMPLATE NOTE, RELATED FAILURES)
- FLAGGED: file could not be read, entry is empty, or fewer than 10 section headers present — set flag_reason to "entry file not found" or "entry incomplete: only N/16 sections present"

STEP 3 — WRITE COMBINED OUTPUT
Write the following JSON to: ${outputPath}

{
  "summary": {
    "total": ${totalClusters},
    "passed": <count of passed entries>,
    "flagged": <count of flagged entries>,
    "pilot": true,
    "generated_at": "2026-08-09"
  },
  "passed": [
    { "cluster": "...", "singleton": true/false, "entry": "...", "sub_groups_found": [...], "template_note_included": true/false }
  ],
  "flagged": [
    { "cluster": "...", "singleton": true/false, "entry": "...", "sub_groups_found": [...], "template_note_included": true/false, "flag_reason": "..." }
  ]
}

Copy all fields from each individual entry file verbatim. Do not modify or summarize entry text.

TOOL CALL LIMIT: 10. Minimum needed: ${totalClusters} reads + 1 write = ${totalClusters + 1} calls. This is within your budget.`
}

// === MAIN PILOT WORKFLOW ===
// No context agent — each writing agent reads reference files directly (avoids 32K output token limit)

phase('Write')
log('PILOT: 2 clusters — power_destroyed (singleton) + near_death_float (2 scripts)')
log('Each writing agent reads its own beat/PS files + winner_templates.md + failure_signatures.md directly')

const writeResults = await parallel(
  PILOT_CLUSTERS.map(cluster => () => {
    const beatPaths = cluster.scripts.map(code => `${BT_DIR}/${code}.json`)
    const psPaths = cluster.scripts.map(code => `${PS_DIR}/${code}.json`)
    const outputPath = `${DATA_DIR}/5b3_fitp_entry_${cluster.name}.json`
    return agent(
      writingPrompt(cluster, beatPaths, psPaths, outputPath),
      {label: `write:${cluster.name}`, phase: 'Write'}
    )
  })
)

const successCount = writeResults.filter(Boolean).length
log(`Write phase complete: ${successCount}/${PILOT_CLUSTERS.length} agents returned a result`)
PILOT_CLUSTERS.forEach((cluster, i) => {
  if (!writeResults[i]) log(`WARNING: No result for cluster: ${cluster.name}`)
})

// === COLLECT ===
phase('Collect')
log('Launching collect agent — reading 2 entry files → 5b3_fitp_pilot_generation_output.json')

const clusterNames = PILOT_CLUSTERS.map(c => c.name)
const collectResult = await agent(
  pilotCollectPrompt(clusterNames),
  {label: 'collect:pilot', phase: 'Collect'}
)

log('Collect: ' + (collectResult || '[no result]').toString().slice(0, 200))

return {
  pilot: true,
  totalClusters: PILOT_CLUSTERS.length,
  singletons: PILOT_CLUSTERS.filter(c => c.singleton).length,
  writeAgentsReturned: successCount,
  collectComplete: !!collectResult,
  outputFile: `${DATA_DIR}/5b3_fitp_pilot_generation_output.json`,
  verdict: successCount === PILOT_CLUSTERS.length && !!collectResult
    ? 'PILOT PASSED — safe to launch full 15-cluster run'
    : `PILOT NEEDS REVIEW — ${PILOT_CLUSTERS.length - successCount} write agents failed or collect failed`,
}
