export const meta = {
  name: 'winner-pass-phase1',
  description: 'Extract Q1 beat tables from winner scripts via Drive. Pass script list as args, or edit SCRIPTS array below.',
  phases: [
    { title: 'Extract', detail: 'One agent per script, reads from Drive, 3-column beat table format' },
    { title: 'Sync', detail: 'Update inventory.json + upload Google Sheet' },
  ]
}

// ═══════════════════════════════════════════════════════════════
// HOW TO USE FOR A NEW SHOW
// ═══════════════════════════════════════════════════════════════
// Option A — pass script list as args at launch (no file edit needed):
//   Workflow({ scriptPath: '...', args: [
//     { code: 'SHOW001', base: 'base_name', q1_pct: 22.0, ps: 'PS 1', file_id: 'DRIVE_FILE_ID' },
//     { code: 'SHOW002', base: 'base_name', q1_pct: 15.5, ps: 'Base', file_id: 'DRIVE_FILE_ID' },
//   ]})
//
// Option B — edit the SCRIPTS array below (clear TAB data, paste new show's data)
//
// Data source for new show: beat_evaluator/data/inventory.json
//   Filter: status = 'Done — Winner' or equivalent for your show
//   Required fields: code, base, q1_pct, ps, file_id (Google Drive file ID)
//   Get file_id from: the TAB Final Script Data CSV column D, or from /fetch-script
// ═══════════════════════════════════════════════════════════════

// ── HARDCODED LIST — 39 remaining scripts (10 already Done are excluded) ──────
const SCRIPTS = (args && args.length > 0) ? args : [
  // ── TAB (The Alpha's Bride) historical instance — replace with new show's data ──
  {code:'RCPI3249', base:'fitp', q1_pct:26.2, ps:'PS 3', file_id:'1C1EyoiT6DxLls0wsG2SLrcnq-3P9HEIeit33N5izqXM'},
  {code:'RCPI3964', base:'fitp', q1_pct:13.7, ps:'PS 2', file_id:'1k3jPjJzHQgszDlzHp-5_wD-QuaUHn2oiVSWren6ikwI'},
  {code:'RCPI4787', base:'fitp', q1_pct:29.2, ps:'PS 3', file_id:'1W1LVV0B-mv1xoh-yPIJWM6C-57rEFO3XIAinYuP19fs'},
  {code:'RCPI3713', base:'fitp', q1_pct:27.4, ps:'PS 2', file_id:'1gFTIvHS6-8W-oeQzBdlpT5-mm6u7WWowK2Q7oFiCZFY'},
  {code:'RCPI3962', base:'fitp', q1_pct:15.6, ps:'PS 1', file_id:'1T4quVlUKQhmj3zGSlW4FMCIsALdhWWV9LMnzG-qy0NU'},
  {code:'RCPI4272', base:'fitp', q1_pct:42.9, ps:'PS 2', file_id:'1t4Nl6WmID5216XR3vDW0kT6vsxXTgXqA4uBiRjE0Rik'},
  {code:'RCPI4080', base:'fitp', q1_pct:13.7, ps:'PS 2', file_id:'1YppeK05dFu0LZNuTXVedj_42seUewqbKb61FA_kQSYA'},
  {code:'RCPI4907', base:'fitp', q1_pct:43.4, ps:'PS 3', file_id:'10NUQFiNEecwYB0oM-3JN-xCvOJImA0PkaYkhhvAyt_0'},
  {code:'RCPI3963', base:'fitp', q1_pct:43.8, ps:'PS 2', file_id:'1C-vWmHNoZ1H2743_PyWyBq5VkozBjGipyD_8EQqiDtk'},
  {code:'RCPI4220', base:'fitp', q1_pct:13.5, ps:'PS 2', file_id:'1o3gMVDso19KgdeyE-eXnOHmjxb1RAt_mwAsl89_us20'},
  {code:'RCPI3961', base:'fitp', q1_pct:14.1, ps:'PS 1', file_id:'1v81hjxGtk_2-SydlQKsAse-_jS3RmnwOgS2jGQWiFNM'},
  {code:'RCPI5030', base:'fitp', q1_pct:39.9, ps:'PS 1', file_id:'1JEfFMKSfmSWmNBaneg7M-hUg9h-OIB0hpMp7HzZdNY0'},
  {code:'RCPI5438', base:'fitp', q1_pct:24.2, ps:'PS 2', file_id:'1kteVTIbFBZbBGJ8m2bS4CKl6EYnateE8-48AmLhdLc0'},
  {code:'RCPI3362', base:'fitp', q1_pct:34.8, ps:'PS 1', file_id:'1cZlohTPdvrwpLw2DeZrINUHoXML8zEXT-9Xi6hsB1PA'},
  {code:'RCPI4013', base:'fitp', q1_pct:43.1, ps:'PS 1', file_id:'1oN3rdDLY15TN55_Aqr7dhxBRnuLsaZqFeNb1U37vR8'},
  {code:'RCPI4397', base:'fitp', q1_pct:44.3, ps:'PS 2', file_id:'1T-Y7OIgOi4w8whYQht_YLDGAZIxlFxgeDzqshzRnCL0'},
  {code:'RCPI3798', base:'fitp', q1_pct:34.8, ps:'PS 2', file_id:'1DyvZtqQy3dr-iY_nmb6MUcaK99Wi8dngKkctv-AKxqw'},
  {code:'RCPI4093', base:'fitp', q1_pct:32.4, ps:'PS 1', file_id:'1JPXdMR1tUalM1Wr--SsRlBNhlXbhRkQx8ePRN5Z_3H0'},
  {code:'RCPI3215', base:'rof', q1_pct:20.0, ps:'Base', file_id:'18FJSnCn53xq8mMRIcGRSGdunB-KqfjK-Av0WRnYdR8k'},
  {code:'RCPI3283', base:'rof', q1_pct:19.7, ps:'Base', file_id:'1VwPqk-ULm8BbOiZBo1fG7bQqWg4uA__y4M4AE7ingeU'},
  {code:'RCPI1919', base:'rof', q1_pct:0.3,  ps:'PS 4', file_id:'1btMijymJPA3y8Jca9kvqQgnBCwRLifoV5gMdqUuHUFQ'},
  {code:'RCPI3298', base:'rof', q1_pct:17.6, ps:'PS 3', file_id:'10dI3WXnCEeqdxe5sqxSmdSCuFyN5UUgs5_gYcq5xEAY'},
  {code:'RCPI3411', base:'rof', q1_pct:23.4, ps:'PS 3', file_id:'1ri7j8ftVoIk-_KLwF3rn4UZK-VM_qYja08pZReVqX4M'},
  {code:'RCPI3313', base:'rof', q1_pct:21.2, ps:'PS 1', file_id:'14g-_C4FZ0H0Te9CVFxm0le2whsNjDgWlx675FH1Mm5c'},
  {code:'RCPI6975', base:'rof', q1_pct:38.4, ps:'PS 2', file_id:'11jcqrh6OGLtzdwTEZAEzDOyQu3CJyhT052R23PEuX1w'},
  {code:'RCPI3328', base:'rof', q1_pct:27.4, ps:'PS 1', file_id:'1bQAaS-LMvhucL49inab4ghDK4kv75SkC_EH3h1CsjBU'},
  {code:'RCPI3213', base:'rof', q1_pct:6.9,  ps:'PS 1', file_id:'16wOsjPMs90nqt5DcFHCHA3SklW9G-8Sg_Yx6L6jOTEw'},
  {code:'RCPI6390', base:'rof', q1_pct:33.2, ps:'PS 1', file_id:'1svhnu4gRx8z5Iq1LwpSEPqHrCUCkGvBvdO7wYWJJ9vg'},
  {code:'RCPI3190', base:'rof', q1_pct:22.6, ps:'PS 3', file_id:'17CMZ33R9ycB6gaEo0YXGf4Bh4txmpMPOfbIknFLSvZU'},
  {code:'RCPI6091', base:'rof', q1_pct:12.7, ps:'PS 2', file_id:'1Vigp9aHD3Rce4yNe0UtO0DkykB20jbfNkFTXIokWSo8'},
  {code:'RCPI5981', base:'rof', q1_pct:15.0, ps:'PS 1', file_id:'1uE7ncQrsvr9GWtQn9m85PTKU1jMviOS-wv1FL9SIyOo'},
  {code:'RCPI2245', base:'rof', q1_pct:0.5,  ps:'PS 2', file_id:'13kN3FFgulJA82RQMStcVrmDie9bZvIniaXMEzuu5SNg'},
  {code:'RCPI6088', base:'rof', q1_pct:36.3, ps:'PS 2', file_id:'1MfeV_ce51F3qeyU15LvqToYSKGotMugqtyxuVSajKmQ'},
  {code:'RCPI3989', base:'rof', q1_pct:0.1,  ps:'PS 1', file_id:'1f51OtafSkOeOsPTZ0Ar3RrEc30nIh5s5VXdHHkPQWC0'},
  {code:'RCPI6176', base:'rof', q1_pct:23.7, ps:'PS 1', file_id:'1v2NVLXU04g5OGp1oyPA3Mt6EqmTt-iA5juXXQwR-adg'},
  {code:'RCPI5956', base:'rof', q1_pct:11.6, ps:'PS 1', file_id:'1FUjFeMLsTNgftQE2p7lpg3CX9K3GuALglY2QE4JsRgI'},
  {code:'RCPI6061', base:'rof', q1_pct:20.7, ps:'Base', file_id:'1xxsW8Or-naLZqQhdKEP4kjFI46j5xsnWOfp_beesRLQ'},
  {code:'RCPI6370', base:'rof', q1_pct:36.0, ps:'PS 1', file_id:'1uGEQqynq4604jCHpzajN2TmzJp0enZEjMnaa7kcHmH4'},
  {code:'RCPI3388', base:'rof', q1_pct:40.8, ps:'PS 1', file_id:'1bwMIgXeiye1iU6lbOblWujljEaq6yMJCYE8IPOSkQw0'},
]

// ── SCHEMA ────────────────────────────────────────────────────────────────────
const BEAT_SCHEMA = {
  type: 'object',
  required: ['code', 'success', 'ps_only', 'ps_frames', 'q1_boundary_text', 'beat_count', 'beat_table', 'observations'],
  properties: {
    code: { type: 'string' },
    success: { type: 'boolean' },
    ps_only: { type: 'boolean', description: 'true when q1_pct < 5 — Q1 is PS text only, no story content' },
    ps_frames: { type: 'string', description: 'PS opening ~30 words / closing ~30 words, or "Base — no PS"' },
    q1_boundary_text: { type: 'string', description: 'Last 20 words at Q1 cutoff, or "PS-only — no story content in Q1"' },
    beat_count: { type: 'integer' },
    beat_table: {
      type: 'array',
      items: {
        type: 'object',
        required: ['n', 'what_happens', 'underlying_emotion', 'listener_state'],
        properties: {
          n: { type: 'integer' },
          what_happens: { type: 'string' },
          underlying_emotion: { type: 'string' },
          listener_state: { type: 'string' }
        }
      }
    },
    observations: { type: 'string', description: 'Structural observations about this Q1 (base-specific patterns, arc shape, live question planted)' }
  }
}

// ── AGENT PROMPT ──────────────────────────────────────────────────────────────
const buildPrompt = (s) => {
  const psOnlyNote = s.q1_pct < 5
    ? `
IMPORTANT — PS-ONLY Q1: This script has Q1%=${s.q1_pct}%, meaning virtually no story content exists before the base begins. The Q1 for this script IS the PS text. Do NOT try to extract story content — extract beats from the PS text itself. Set ps_only=true in your output.`
    : `
Q1 BOUNDARY: Q1% = ${s.q1_pct}%. After stripping PS and sluglines, count the total story content characters. Multiply by ${s.q1_pct / 100}. Extract ONLY text up to that character count — do not go beyond.`

  const psStep = s.ps === 'Base'
    ? `PS: NONE (ps="Base"). Story content starts at line 1. Set ps_frames="Base — no PS".`
    : `PS: Find "${s.ps}" in the document. Read it COMPLETELY from first word to last word — do NOT stop early. Note the opening frame (first ~30 words) and closing frame (last ~30 words). A PS may shift emotional register mid-way — you must know both ends. Story content starts AFTER the PS.`

  return `Extract the Q1 beat table for TAB winner script ${s.code}.

SCRIPT: base=${s.base}, Q1%=${s.q1_pct}%, winning PS=${s.ps}
FILE ID: ${s.file_id}

STEPS:
1. Use ToolSearch with query "select:mcp__claude_ai_Google_Drive__read_file_content" to load the Drive tool, then fetch file_id: ${s.file_id}
2. ${psStep}
3. Strip sluglines from story content (ALL CAPS scene headers, character name lines alone on a line).${psOnlyNote}
4. Read the Q1 text TWICE before building the beat table.
5. Build 3-column beat table.
6. Save the full JSON result to beat_evaluator/data/beat_tables/${s.code}.json using the Write tool.
7. Return structured output via StructuredOutput.

3-COLUMN FORMAT: "What happens" | "Underlying emotion" | "Listener state"

QUALITY RULES — MANDATORY:
- Minimum 10 beats. After completing, count them. If fewer than 10, find what you compressed and break it apart.
- "What happens" = one specific sentence describing the literal story beat
- "Underlying emotion" = specific internal state the CHARACTER feels ("shame at her own weakness" NOT "she feels bad")
- "Listener state" = what the listener is pulled toward emotionally ("lean-in curiosity — will she fight back?")
- If a beat is vague ("she sees him") — break into 2–3 sub-beats
- Never collapse two distinct emotional shifts into one beat`
}

// ── BATCH LOOP ────────────────────────────────────────────────────────────────
const BATCH_SIZE = 5
const batches = []
for (let i = 0; i < SCRIPTS.length; i += BATCH_SIZE) {
  batches.push(SCRIPTS.slice(i, i + BATCH_SIZE))
}

log(`Starting Phase 1: ${SCRIPTS.length} scripts in ${batches.length} batches of ${BATCH_SIZE}`)

const allResults = []

for (let i = 0; i < batches.length; i++) {
  const batch = batches[i]
  const batchLabel = `Batch ${i + 1}`
  const scriptRange = `scripts ${i * BATCH_SIZE + 1}–${Math.min((i + 1) * BATCH_SIZE, SCRIPTS.length)}`
  phase(batchLabel)
  log(`${batchLabel}: running ${batch.length} agents (${scriptRange})`)

  const results = await parallel(batch.map(s => () =>
    agent(buildPrompt(s), {
      label: s.code,
      phase: batchLabel,
      schema: BEAT_SCHEMA,
      model: 'claude-sonnet-5'   // quality reading + emotional nuance required
    })
  ))

  const completed = results.filter(Boolean)
  allResults.push(...completed)

  // Update inventory.json status for completed scripts in this batch
  const doneCodes = completed.map(r => r.code).join(', ')
  if (doneCodes) {
    await agent(
      `Update beat_evaluator/data/inventory.json: for each of these script codes, set their "status" field to "Done — Winner Pass": ${doneCodes}. Read the file, update each matching entry, write it back. Do not change any other fields.`,
      { label: `update-inv-${batchLabel}`, phase: batchLabel, model: 'claude-haiku-4-5-20251001' }  // simple JSON patch
    )
  }

  log(`${batchLabel} done: ${completed.length}/${batch.length} succeeded`)
}

// ── FINAL SYNC ────────────────────────────────────────────────────────────────
phase('Sync')
log(`All batches complete. ${allResults.length}/${SCRIPTS.length} total succeeded. Uploading sheet...`)
await agent(
  'Run this command and report the output: python3 beat_evaluator/tools/upload_inventory.py',
  { label: 'upload-sheet', phase: 'Sync', model: 'claude-haiku-4-5-20251001' }  // just runs a command
)

log(`Phase 1 complete. Beat tables saved to beat_evaluator/data/beat_tables/`)
return {
  total: SCRIPTS.length,
  succeeded: allResults.length,
  failed: SCRIPTS.length - allResults.length,
  codes_done: allResults.map(r => r.code)
}
