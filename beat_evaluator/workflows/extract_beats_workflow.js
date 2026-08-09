export const meta = {
  name: 'extract-beats',
  description: 'Extract Q1 beat tables for a batch of scripts. Pass script list as args, or edit SCRIPTS array below.',
  phases: [
    { title: 'Extract Beats', detail: 'One agent per script, 20 tool call cap, 3-column format' },
    { title: 'Update Inventory', detail: 'Update inventory.json + upload Google Sheet' },
  ],
}

// ═══════════════════════════════════════════════════════════════
// HOW TO USE FOR A NEW SHOW
// ═══════════════════════════════════════════════════════════════
// Option A — pass script list as args at launch (no file edit needed):
//   Workflow({ scriptPath: '...', args: [
//     { code: 'SHOW001', base: 'base_name', q1_pct: 22.0, ps: 'PS 1' },
//     { code: 'SHOW002', base: 'base_name', q1_pct: 15.5, ps: 'Base' },
//   ]})
//
// Option B — edit the SCRIPTS array below (clear TAB data, paste new show's data)
//
// Data source for new show: beat_evaluator/data/inventory.json
//   Filter: status = 'TBD' or 'Pending beat extraction'
//   Required fields per script: code (string), base (string), q1_pct (float), ps (string)
//   Note: scripts must already be in beat_evaluator/data/script_cache/ (use /fetch-script first)
// ═══════════════════════════════════════════════════════════════

const BEAT_SCHEMA = {
  type: 'object',
  properties: {
    code:       { type: 'string' },
    success:    { type: 'boolean' },
    beat_count: { type: 'integer' },
    error:      { type: 'string' },
  },
  required: ['code', 'success'],
}

const SCRIPTS = (args && args.length > 0) ? args : [
  // ── TAB (The Alpha's Bride) historical instance — replace with new show's data ──
  { code: 'JUN251355', base: 'extended_rof', q1_pct: 7.7,  ps: 'Base'  },
  { code: 'RCPI2246',  base: 'rof',          q1_pct: 0.3,  ps: 'PS 1'  },
  { code: 'RCPI2325',  base: 'rof',          q1_pct: 0.4,  ps: 'PS 2'  },
  { code: 'RCPI2456',  base: 'mtva',         q1_pct: 0.8,  ps: 'Base'  },
  { code: 'RCPI3191',  base: 'rof',          q1_pct: 22.6, ps: 'Base'  },
  { code: 'RCPI3251',  base: 'rof',          q1_pct: 20.8, ps: 'Base'  },
  { code: 'RCPI3256',  base: 'rof',          q1_pct: 17.9, ps: 'PS 3'  },
  { code: 'RCPI3399',  base: 'fitp',         q1_pct: 28.7, ps: 'PS 2'  },
  { code: 'RCPI3676',  base: 'rof',          q1_pct: 21.4, ps: 'PS 2'  },
  { code: 'RCPI3793',  base: 'fitp',         q1_pct: 13.4, ps: 'PS 1'  },
  { code: 'RCPI3862',  base: 'fitp',         q1_pct: 18.1, ps: 'PS 3'  },
  { code: 'RCPI4488',  base: 'fitp',         q1_pct: 13.8, ps: 'PS 2'  },
  { code: 'RCPI5564',  base: 'fitp',         q1_pct: 46.0, ps: 'PS 1'  },
  { code: 'RCPI5761',  base: 'fitp',         q1_pct: 28.1, ps: 'PS 2'  },
  { code: 'RCPI5954',  base: 'rof',          q1_pct: 16.7, ps: 'PS 3'  },
  { code: 'RCPI6240',  base: 'rof',          q1_pct: 32.7, ps: 'PS 2'  },
  { code: 'RCPI6994',  base: 'rof',          q1_pct: 18.2, ps: 'PS 3'  },
  { code: 'RCPI7000',  base: 'rof',          q1_pct: 24.0, ps: 'PS 3'  },
]

function makePrompt(code, base, q1_pct, ps) {
  const psInstruction = (ps === 'Base' || ps === 'BASE')
    ? `This script has NO PS — story content starts from the very beginning of the file after the topsheet.`
    : `The winning PS is "${ps}". Find it in the script (look for "${ps}:" as a label/header). Read the COMPLETE PS text from start to finish — do not stop partway through.`

  return `Extract the Q1 beat table for script ${code}.

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script:
  Read beat_evaluator/data/script_cache/${code}.txt

STEP 2 — Prepare the body:
  Find the line that says exactly "Script:" or "Base Script:" — everything before and including that line is the topsheet/PS section. Story body starts on the line AFTER it.
  Strip sluglines: remove any lines starting with [Interior, [Exterior, [EXT, [INT.
  ${psInstruction}

STEP 3 — Find Q1 boundary:
  Total body = story content AFTER the Script:/Base Script: line (stripped of sluglines).
  Q1 boundary character position = round(${q1_pct} / 100 * total_body_length).
  Extract ONLY the text from position 0 to that boundary — this is the Q1.

STEP 4 — Build the beat table:
  Read the Q1 text TWICE before building the table.
  Build a 3-column beat table with these exact column names:
    - what_happens: the literal story beat (one sentence, specific, grounded in the text)
    - underlying_emotion: specific internal state the CHARACTER feels — NOT generic labels.
      Good: "shame at her own weakness, internalized after years of abuse"
      Bad: "she feels sad"
    - listener_state: what the listener is being pulled toward emotionally.
      Good: "lean-in curiosity — will she fight back?"
      Bad: "listener is interested"

  QUALITY RULES (mandatory — do not skip):
  1. Extract EVERY distinct emotional shift — minimum 10 beats
  2. Never collapse two emotional shifts into one beat
  3. If a beat is vague (e.g. "she sees him") — break it into 2–3 sub-beats
  4. After completing, count beats — if fewer than 10, go back and break apart compressed beats

STEP 5 — Save the result:
  Write the beat table as JSON to beat_evaluator/data/beat_tables/${code}.json:
  {
    "code": "${code}",
    "base": "${base}",
    "q1_pct": ${q1_pct},
    "ps": "${ps}",
    "beats": [
      {"what_happens": "...", "underlying_emotion": "...", "listener_state": "..."},
      ...
    ]
  }

STEP 6 — Return structured output:
  Return code="${code}", success=true, beat_count=<number of beats>.`
}

phase('Extract Beats')
const results = await parallel(SCRIPTS.map(s => () =>
  agent(makePrompt(s.code, s.base, s.q1_pct, s.ps), {
    label: 'beats:' + s.code,
    phase: 'Extract Beats',
    schema: BEAT_SCHEMA,
  }).then(r => r ? { ...r, code: s.code } : { code: s.code, success: false, error: 'agent_returned_null' })
))

const allResults = results.filter(Boolean)
const succeeded = allResults.filter(r => r.success)
const failed    = allResults.filter(r => !r.success)

log('Beat extraction complete: ' + succeeded.length + '/' + SCRIPTS.length + ' succeeded')
if (failed.length > 0) {
  log('Failed: ' + failed.map(r => r.code + ' (' + (r.error || '?') + ')').join(', '))
}

phase('Update Inventory')
const updateResult = await agent(
  `Update inventory status and sync the Google Sheet.

Succeeded: ${JSON.stringify(succeeded.map(r => r.code))}
Failed: ${JSON.stringify(failed.map(r => r.code))}

STEP 1 — Update inventory.json:
  Read beat_evaluator/data/inventory.json.
  For each succeeded script: if its current status does NOT already start with "Done", set status to "Done — Winner Pass".
  If the status already starts with "Done", leave it unchanged.
  For each failed script: leave status unchanged.
  Write the updated array back to beat_evaluator/data/inventory.json.

STEP 2 — Upload Google Sheet (MANDATORY — do not skip):
  Run from /Users/abhiwadhwa/Documents/TAB-Project:
    python3 beat_evaluator/tools/upload_inventory.py

Report: list each succeeded code and its status. Confirm whether the upload succeeded or failed.`,
  { label: 'update-inventory', phase: 'Update Inventory' }
)

return {
  succeeded: succeeded.map(r => r.code),
  failed:    failed.map(r => r.code),
  summary:   updateResult,
}