// HISTORICAL INSTANCE — TAB 2-winner beat extraction run. For new shows use extract_beats_workflow.js with args instead.
export const meta = {
  name: 'extract-beats-2winners',
  description: 'Extract Q1 beat tables for RCPI2122 (FITP, detect Q1% via probes) and RCPI3294 (unknown base, detect inline)',
  phases: [
    { title: 'Extract Beats', detail: '2 agents in parallel, 20 tool call cap, Tier 3 detection + beat extraction' },
    { title: 'Update Inventory', detail: 'Set Done — Winner Pass, upload Google Sheet' },
  ],
}

const BEAT_SCHEMA = {
  type: 'object',
  properties: {
    code:       { type: 'string' },
    success:    { type: 'boolean' },
    beat_count: { type: 'integer' },
    detected_base:    { type: 'string' },
    detected_q1_pct:  { type: 'number' },
    error:      { type: 'string' },
  },
  required: ['code', 'success'],
}

const PROMPT_2122 = `Extract the Q1 beat table for script RCPI2122 (base: FITP — detect actual Q1% via probes).

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: 1JNy8Hs-o3lMHfLgL-kvECADNnyUvtYcFUqIZ4V62v2A

STEP 2 — Prepare the body:
  Find the line "Script:" or "Base Script:" — body starts on the line AFTER it.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  The winning PS is "PS 1". Find it (look for "PS 1:" as a label/header). Read the COMPLETE PS text.
  Record total_body_length.

STEP 3 — Detect Q1% via FITP probes (search case-insensitive, stop at first match):
  FITP early probes:
    1. "packhouse has a dungeon"
    2. "alpha edward is an alcoholic"
  FITP pov-variant probes:
    3. "the iris of her left eye was violet"
    4. "edward is an alcoholic"
    5. "the packhouse has a dungeon"
  FITP any probes:
    6. "surgery and hospital stays"
    7. "that little stunt you pulled cost me a lot of money"
    8. "constant soft beeps"
    9. "whisperer of the moon"

  If a probe is found:
    merge_char_pos = character position of the probe in the body
    detected_q1_pct = round(merge_char_pos / total_body_length * 100, 1)
    Q1 = body[0 : merge_char_pos]

  If NO probe found: return success=false, error="no_fitp_probe_found — needs manual review"

STEP 4 — Build the beat table:
  Read the Q1 text TWICE before building.
  Build a 3-column beat table:
    - what_happens: literal story beat (one sentence, specific, grounded in text)
    - underlying_emotion: specific internal state the CHARACTER feels — NOT generic.
      Good: "shame at her own weakness, internalized after years of abuse"
      Bad: "she feels sad"
    - listener_state: what the listener is being pulled toward emotionally.
      Good: "lean-in curiosity — will she fight back?"
      Bad: "listener is interested"

  QUALITY RULES:
  1. Extract EVERY distinct emotional shift — minimum 10 beats
  2. Never collapse two emotional shifts into one beat
  3. Break vague beats into 2–3 sub-beats
  4. If fewer than 10 beats — go back and break apart compressed beats

STEP 5 — Save to beat_evaluator/data/beat_tables/RCPI2122.json:
  { "code": "RCPI2122", "base": "fitp", "q1_pct": <detected_q1_pct>, "ps": "PS 1", "type": "winner",
    "beats": [{"what_happens":"...","underlying_emotion":"...","listener_state":"..."},...] }

STEP 6 — Return: code="RCPI2122", success=true, beat_count=<number>, detected_base="fitp", detected_q1_pct=<value>`

const PROMPT_3294 = `Extract the Q1 beat table for script RCPI3294 (base unknown — detect via probes, likely ROF).

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: 1J8m8kdGX2kY9Zh2HajKgslb3cTvGP_Iuc2iKDmzUTH0

STEP 2 — Prepare the body:
  Find the line "Script:" or "Base Script:" — body starts on the line AFTER it.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  The winning PS is "PS 1". Find it (look for "PS 1:" as a label/header). Read the COMPLETE PS text.
  Record total_body_length.

STEP 3 — Detect base and Q1% (search case-insensitive, try ROF first then FITP then Mating Ball):

  ROF probes (try in order):
    1. "jeweled hand cracked across talia"
    2. "blood spilled from talia"
    3. "jeweled hand cracked across her cheek"
    4. "a jeweled hand cracked across"
    5. "jeweled ring cracked across talia"
    6. "blood spilled from her mouth"
    7. "jeweled hand cracked across her face"
    8. "there was marcy. on her knees. between damon"
    9. "parting is such sweet sorrow"
    10. "there is a girl living in the attic"
    11. "i'll be back in ten minutes"
    12. "a serving girl without a friend, was his fated mate"

  FITP probes (if no ROF match):
    13. "packhouse has a dungeon"
    14. "alpha edward is an alcoholic"
    15. "whisperer of the moon"
    16. "that little stunt you pulled cost me a lot of money"

  Mating Ball probes (if no ROF or FITP match):
    17. "eve of the mating ball"
    18. "wolfless runt of the red moon pack"
    19. "liseli"

  If a probe is found:
    merge_char_pos = character position of the probe in the body
    detected_base = "rof" (probes 1-12), "fitp" (probes 13-16), "mating_ball" (probes 17-19)
    detected_q1_pct = round(merge_char_pos / total_body_length * 100, 1)
    Q1 = body[0 : merge_char_pos]

  If no probe found: return success=false, error="no_probe_found — base unknown, needs manual review"

STEP 4 — Build the beat table:
  Read the Q1 text TWICE before building.
  Build a 3-column beat table:
    - what_happens: literal story beat (one sentence, specific, grounded in text)
    - underlying_emotion: specific internal state the CHARACTER feels — NOT generic.
      Good: "shame at her own weakness, internalized after years of abuse"
      Bad: "she feels sad"
    - listener_state: what the listener is being pulled toward emotionally.
      Good: "lean-in curiosity — will she fight back?"
      Bad: "listener is interested"

  QUALITY RULES:
  1. Extract EVERY distinct emotional shift — minimum 10 beats
  2. Never collapse two emotional shifts into one beat
  3. Break vague beats into 2–3 sub-beats
  4. If fewer than 10 beats — go back and break apart compressed beats

STEP 5 — Save to beat_evaluator/data/beat_tables/RCPI3294.json:
  { "code": "RCPI3294", "base": "<detected_base>", "q1_pct": <detected_q1_pct>, "ps": "PS 1", "type": "winner",
    "beats": [{"what_happens":"...","underlying_emotion":"...","listener_state":"..."},...] }

STEP 6 — Return: code="RCPI3294", success=true, beat_count=<number>, detected_base=<base>, detected_q1_pct=<value>`

phase('Extract Beats')
const results = await parallel([
  () => agent(PROMPT_2122, { label: 'beats:RCPI2122', phase: 'Extract Beats', schema: BEAT_SCHEMA })
          .then(r => r ? { ...r, code: 'RCPI2122' } : { code: 'RCPI2122', success: false, error: 'agent_returned_null' }),
  () => agent(PROMPT_3294, { label: 'beats:RCPI3294', phase: 'Extract Beats', schema: BEAT_SCHEMA })
          .then(r => r ? { ...r, code: 'RCPI3294' } : { code: 'RCPI3294', success: false, error: 'agent_returned_null' }),
])

const allResults = results.filter(Boolean)
const succeeded = allResults.filter(r => r.success)
const failed    = allResults.filter(r => !r.success)

log('Winner beat extraction complete: ' + succeeded.length + '/2 succeeded')
if (failed.length > 0) {
  log('Failed: ' + failed.map(r => r.code + ' (' + (r.error || '?') + ')').join(', '))
}

phase('Update Inventory')
const updateResult = await agent(
  `Update inventory status for 2 winner scripts and sync Google Sheet.

Succeeded: ${JSON.stringify(succeeded.map(r => r.code))}
Failed: ${JSON.stringify(failed.map(r => r.code))}

STEP 1 — Update inventory.json:
  Read beat_evaluator/data/inventory.json.
  For each succeeded script: set status to "Done — Winner Pass".
  For RCPI2122: update base to "fitp" and q1_pct to the detected value.
  For RCPI3294: update base and q1_pct to the detected values (currently Unknown/empty).
  Write the updated array back.

STEP 2 — Upload Google Sheet:
  Run: python3 beat_evaluator/tools/upload_inventory.py

Report: each code and its new status. Confirm upload succeeded or failed.`,
  { label: 'update-inventory', phase: 'Update Inventory' }
)

return {
  succeeded: succeeded.map(r => ({ code: r.code, beats: r.beat_count, base: r.detected_base, q1_pct: r.detected_q1_pct })),
  failed:    failed.map(r => ({ code: r.code, error: r.error })),
  inventory: updateResult,
}