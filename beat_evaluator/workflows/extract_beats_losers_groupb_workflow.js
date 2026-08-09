// HISTORICAL INSTANCE — TAB loser group B beat extraction run. For new shows use extract_beats_workflow.js with args instead.
export const meta = {
  name: 'extract-beats-losers-groupb',
  description: 'Extract Q1 beat tables for 13 Group B loser scripts — 4 use manual merge text, 9 use verified Q1%, all Drive-direct',
  phases: [
    { title: 'Extract Beats', detail: 'One agent per script, 20 tool call cap, 3-column format, Drive-direct' },
  ],
}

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

// q1_pct scripts — use character boundary calculated from percentage
const Q1_PCT_SCRIPTS = [
  { code: 'RCPI3777', base: 'fitp',        q1_pct: 51.1, ps: 'PS 3', fileId: '1wIc1dJjcDhaVFtyLg20jhR8plo_yrQXjqGequEmmELQ' },
  { code: 'RCPI6373', base: 'rof',          q1_pct: 51.2, ps: 'PS 1', fileId: '1Rj0YIIQJNPARmxenViFUhntA0q_YngBJe2OindtqlfM' },
  { code: 'RCPI4027', base: 'fitp',         q1_pct: 53.8, ps: 'PS 3', fileId: '1jdL00dUoiqqhjVvwN95kNChZWDYOUOWjk3kNIwBpB-c' },
  { code: 'RCPI5918', base: 'mating_ball',  q1_pct: 57.6, ps: 'PS 1', fileId: '1dyUU6nj-CY2KnImShWqAmYbxnkOL5Rzr1mdZ_KoiDmU' },
  { code: 'RCPI6891', base: 'rof',          q1_pct: 62.5, ps: 'PS 1', fileId: '1RefdICJgSJc_60fvCKxBkS7XSIP5CuYkZyE-0pevXbE' },
  { code: 'RCPI5985', base: 'rof',          q1_pct: 64.1, ps: 'PS 2', fileId: '11M8D3fsK5vIQD16x0e9wR1UdxHCxB7tNfovGQsWnK7E' },
  { code: 'RCPI2201', base: 'rof',          q1_pct: 66.8, ps: 'PS 3', fileId: '1vXC-0rgA1NnoGmJ4sfi10QhwTdGxoENsoSDoHMsB-gw' },
  { code: 'RCPI6630', base: 'rof',          q1_pct: 67.1, ps: 'PS 3', fileId: '1vD0LWcCwbs9m8yjMVLOT0Cl5Eo1rD6PNwQnXIKDFFbk' },
  { code: 'RCPI6608', base: 'rof',          q1_pct: 67.8, ps: 'PS 1', fileId: '1N9B_40mQABjQlEZpwV9xcYSJLCf_sDQToQvVNcZI4xs' },
]

// merge_text scripts — Q1 = everything before the identified merge phrase
const MERGE_TEXT_SCRIPTS = [
  {
    code: 'RCPI2130', base: 'rof', ps: 'PS 4', fileId: '14ItKtuBasNdoTL8kApMJGTkLja5Gx_-HTMiKb4oqGqo',
    merge_text: "Damon saw her then. And for a moment—he couldn't breathe.",
  },
  {
    code: 'RCPI1956', base: 'rof', ps: 'Base', fileId: '1PVyehYuK-Am0h03MZSHy7npXp3AjXiFbDCZxdG_FAIk',
    merge_text: '"Mate!" Damon\'s wolf howled inside his mind.',
  },
  {
    code: 'RCPI1865', base: 'rof', ps: 'PS 2', fileId: '1B-XMqE_ZBuNBbyd25NATwD5ZiS4QcLTUz6SxVQ-0bog',
    merge_text: '"Who was that girl?" he demanded, hastily buttoning his pants.',
  },
  {
    code: 'RCPI3223', base: 'rof', ps: 'PS 1', fileId: '1TP6LyoPsNht8iQ_nLiCP7dW_B2LWrQ1slRdX1a9kZCE',
    merge_text: 'There was Princess Marcy.',
  },
]

function makePromptPct(code, base, q1_pct, ps, fileId) {
  const psInstruction = (ps === 'Base' || ps === 'BASE')
    ? `This script has NO PS — story content starts from the very beginning of the file after the topsheet.`
    : `The winning PS is "${ps}". Find it (look for "${ps}:" as a label/header). Read the COMPLETE PS text.`

  return `Extract the Q1 beat table for script ${code}.

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: ${fileId}

STEP 2 — Prepare the body:
  Find the line "Script:" or "Base Script:" — body starts on the line AFTER it.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  ${psInstruction}

STEP 3 — Find Q1 boundary:
  Total body = story content AFTER Script: line (stripped of sluglines).
  Q1 boundary = round(${q1_pct} / 100 * total_body_length) characters from body start.
  Extract ONLY body[0 : Q1_boundary] — this is the Q1.

STEP 4 — Build the beat table:
  Read the Q1 text TWICE before building.
  Build a 3-column beat table:
    - what_happens: literal story beat (one sentence, specific, grounded in the text)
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

STEP 5 — Save to beat_evaluator/data/beat_tables/${code}.json:
  { "code": "${code}", "base": "${base}", "q1_pct": ${q1_pct}, "ps": "${ps}", "type": "loser",
    "beats": [{"what_happens":"...","underlying_emotion":"...","listener_state":"..."},...] }

STEP 6 — Return: code="${code}", success=true, beat_count=<number of beats>.`
}

function makePromptMerge(code, base, ps, fileId, merge_text) {
  const psInstruction = (ps === 'Base' || ps === 'BASE')
    ? `This script has NO PS — story content starts from the very beginning of the file after the topsheet.`
    : `The winning PS is "${ps}". Find it (look for "${ps}:" as a label/header). Read the COMPLETE PS text.`

  return `Extract the Q1 beat table for script ${code}.

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: ${fileId}

STEP 2 — Prepare the body:
  Find the line "Script:" or "Base Script:" — body starts on the line AFTER it.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  ${psInstruction}

STEP 3 — Find Q1 boundary using known merge text:
  Search the body for this exact phrase (case-insensitive):
    "${merge_text}"
  The Q1 = everything BEFORE the first occurrence of this phrase.
  Q1 boundary = character position where this phrase begins.
  If not found: return success=false, error="merge_text_not_found_in_body".
  Calculate q1_pct = round(boundary / total_body_length * 100, 1) for metadata.

STEP 4 — Build the beat table:
  Read the Q1 text TWICE before building.
  Build a 3-column beat table:
    - what_happens: literal story beat (one sentence, specific, grounded in the text)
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

STEP 5 — Save to beat_evaluator/data/beat_tables/${code}.json:
  { "code": "${code}", "base": "${base}", "q1_pct": <calculated>, "ps": "${ps}", "type": "loser",
    "beats": [{"what_happens":"...","underlying_emotion":"...","listener_state":"..."},...] }

STEP 6 — Return: code="${code}", success=true, beat_count=<number of beats>.`
}

phase('Extract Beats')

const allAgents = [
  ...Q1_PCT_SCRIPTS.map(s => () =>
    agent(makePromptPct(s.code, s.base, s.q1_pct, s.ps, s.fileId), {
      label: 'beats:' + s.code,
      phase: 'Extract Beats',
      schema: BEAT_SCHEMA,
    }).then(r => r ? { ...r, code: s.code } : { code: s.code, success: false, error: 'agent_returned_null' })
  ),
  ...MERGE_TEXT_SCRIPTS.map(s => () =>
    agent(makePromptMerge(s.code, s.base, s.ps, s.fileId, s.merge_text), {
      label: 'beats:' + s.code,
      phase: 'Extract Beats',
      schema: BEAT_SCHEMA,
    }).then(r => r ? { ...r, code: s.code } : { code: s.code, success: false, error: 'agent_returned_null' })
  ),
]

const results = await parallel(allAgents)
const allResults = results.filter(Boolean)
const succeeded = allResults.filter(r => r.success)
const failed    = allResults.filter(r => !r.success)

log('Group B beat extraction complete: ' + succeeded.length + '/' + allAgents.length + ' succeeded')
if (failed.length > 0) {
  log('Failed: ' + failed.map(r => r.code + ' (' + (r.error || '?') + ')').join(', '))
}

return {
  succeeded: succeeded.map(r => r.code),
  failed:    failed.map(r => r.code),
  beat_counts: succeeded.map(r => ({ code: r.code, beats: r.beat_count })),
}