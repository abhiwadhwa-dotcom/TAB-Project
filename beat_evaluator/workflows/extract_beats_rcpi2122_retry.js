// HISTORICAL INSTANCE — one-off retry for RCPI2122. Not reusable. For new shows use extract_beats_workflow.js with args instead.
export const meta = {
  name: 'extract-beats-rcpi2122-retry',
  description: 'Retry RCPI2122 beat extraction using known merge text (FITP probe absorbed into Q1)',
  phases: [
    { title: 'Extract Beats', detail: 'Single agent, merge-text boundary, 20 tool call cap' },
    { title: 'Update Inventory', detail: 'Set Done — Winner Pass, upload Google Sheet' },
  ],
}

const BEAT_SCHEMA = {
  type: 'object',
  properties: {
    code:             { type: 'string' },
    success:          { type: 'boolean' },
    beat_count:       { type: 'integer' },
    detected_q1_pct:  { type: 'number' },
    error:            { type: 'string' },
  },
  required: ['code', 'success'],
}

const PROMPT = `Extract the Q1 beat table for script RCPI2122 (FITP base — merge point identified manually).

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: 1JNy8Hs-o3lMHfLgL-kvECADNnyUvtYcFUqIZ4V62v2A

STEP 2 — Prepare the body:
  Find the line "Script:" or "Base Script:" — body starts on the line AFTER it.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  The winning PS is "PS 1". Find it (look for "PS 1:" as a label/header). Read the COMPLETE PS text.
  Record total_body_length.

STEP 3 — Find Q1 boundary using known merge text:
  Search the body (case-insensitive) for this exact phrase:
    "The following morning, any bit of freedom I ever had was gone."
  The Q1 = everything BEFORE the first occurrence of this phrase.
  Q1 boundary = character position where this phrase begins.
  If not found: try alternate phrase "any bit of freedom i ever had was gone"
  If still not found: return success=false, error="merge_text_not_found — needs re-read".
  Calculate detected_q1_pct = round(boundary / total_body_length * 100, 1) for metadata.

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

STEP 6 — Return: code="RCPI2122", success=true, beat_count=<number>, detected_q1_pct=<value>`

phase('Extract Beats')
const result = await agent(PROMPT, { label: 'beats:RCPI2122-retry', phase: 'Extract Beats', schema: BEAT_SCHEMA })

const r = result ? result : { code: 'RCPI2122', success: false, error: 'agent_returned_null' }
log('RCPI2122: ' + (r.success ? 'SUCCESS — ' + r.beat_count + ' beats, q1_pct=' + r.detected_q1_pct : 'FAILED — ' + r.error))

if (r.success) {
  phase('Update Inventory')
  await agent(
    `Update inventory for RCPI2122 and sync Google Sheet.

STEP 1 — Update inventory.json:
  Read beat_evaluator/data/inventory.json.
  Find the entry with code "RCPI2122".
  Set status = "Done — Winner Pass".
  Set base = "fitp".
  Set q1_pct = ${r.detected_q1_pct} (if field exists).
  Write the updated array back.

STEP 2 — Upload Google Sheet:
  Run: python3 beat_evaluator/tools/upload_inventory.py

Report: confirm RCPI2122 status updated and upload result.`,
    { label: 'update-inventory', phase: 'Update Inventory' }
  )
}

return { code: 'RCPI2122', success: r.success, beat_count: r.beat_count, detected_q1_pct: r.detected_q1_pct, error: r.error }