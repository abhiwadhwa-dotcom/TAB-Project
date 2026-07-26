export const meta = {
  name: 'boundary-scan',
  description: 'Boundary-scan merge point detection for 13 Group B scripts — reads window around declared Q1% boundary, finds actual custom→base handover',
  phases: [
    { title: 'Boundary Scan', detail: '13 agents in parallel, 20 tool call cap, window-based merge detection' },
  ],
}

const SCAN_SCHEMA = {
  type: 'object',
  properties: {
    code:               { type: 'string' },
    success:            { type: 'boolean' },
    declared_q1_pct:    { type: 'number' },
    detected_q1_pct:    { type: 'number' },
    merge_text:         { type: 'string' },
    merge_char_pos:     { type: 'integer' },
    total_body_length:  { type: 'integer' },
    confidence:         { type: 'string' },
    notes:              { type: 'string' },
    error:              { type: 'string' },
  },
  required: ['code', 'success'],
}

const SCRIPTS = [
  { code: 'RCPI3777', base: 'fitp',        declared_q1_pct: 51.2, fileId: '1wIc1dJjcDhaVFtyLg20jhR8plo_yrQXjqGequEmmELQ' },
  { code: 'RCPI6373', base: 'rof',          declared_q1_pct: 51.2, fileId: '1Rj0YIIQJNPARmxenViFUhntA0q_YngBJe2OindtqlfM' },
  { code: 'RCPI4027', base: 'fitp',         declared_q1_pct: 53.8, fileId: '1jdL00dUoiqqhjVvwN95kNChZWDYOUOWjk3kNIwBpB-c' },
  { code: 'RCPI5918', base: 'mating_ball',  declared_q1_pct: 57.7, fileId: '1dyUU6nj-CY2KnImShWqAmYbxnkOL5Rzr1mdZ_KoiDmU' },
  { code: 'RCPI6891', base: 'rof',          declared_q1_pct: 62.5, fileId: '1RefdICJgSJc_60fvCKxBkS7XSIP5CuYkZyE-0pevXbE' },
  { code: 'RCPI5985', base: 'rof',          declared_q1_pct: 65.0, fileId: '11M8D3fsK5vIQD16x0e9wR1UdxHCxB7tNfovGQsWnK7E' },
  { code: 'RCPI2201', base: 'rof',          declared_q1_pct: 66.8, fileId: '1vXC-0rgA1NnoGmJ4sfi10QhwTdGxoENsoSDoHMsB-gw' },
  { code: 'RCPI6630', base: 'rof',          declared_q1_pct: 67.1, fileId: '1vD0LWcCwbs9m8yjMVLOT0Cl5Eo1rD6PNwQnXIKDFFbk' },
  { code: 'RCPI6608', base: 'rof',          declared_q1_pct: 67.8, fileId: '1N9B_40mQABjQlEZpwV9xcYSJLCf_sDQToQvVNcZI4xs' },
  { code: 'RCPI2130', base: 'rof',          declared_q1_pct: 73.2, fileId: '14ItKtuBasNdoTL8kApMJGTkLja5Gx_-HTMiKb4oqGqo' },
  { code: 'RCPI1956', base: 'rof',          declared_q1_pct: 78.0, fileId: '1PVyehYuK-Am0h03MZSHy7npXp3AjXiFbDCZxdG_FAIk' },
  { code: 'RCPI1865', base: 'rof',          declared_q1_pct: 78.3, fileId: '1B-XMqE_ZBuNBbyd25NATwD5ZiS4QcLTUz6SxVQ-0bog' },
  { code: 'RCPI3223', base: 'rof',          declared_q1_pct: 78.3, fileId: '1TP6LyoPsNht8iQ_nLiCP7dW_B2LWrQ1slRdX1a9kZCE' },
]

function makePrompt(code, base, declared_q1_pct, fileId) {

  const baseGuide = base === 'rof' ? `
BASE: Ring on Fire (ROF)
The ROF base episode follows this scene order:
  1. Dinner table — Edward strikes Talia with jeweled hand, blood spills, pack watches
  2. Marcy/Damon room — Marcy is found on her knees before Damon; he dismisses her ("parting is such sweet sorrow")
  3. Attic girl — a girl in the attic slips Damon a note
  4. Damon recognises his mate — "a serving girl without a friend was his fated mate" / wolf howls "Mate!"

IMPORTANT: "parting is such sweet sorrow" may appear WITHIN the custom Q1 as a writer's reference.
The actual merge point is where the script hands over to continuous ROF episode content — typically at
the Marcy/Damon room scene (Marcy on knees, Damon dismisses her, then leaves to find the serving girl)
OR later at the mate recognition scene. Look for where the narrative stops being writer-invented
and becomes the recognisable ROF episode running verbatim.` : base === 'fitp' ? `
BASE: Found in the Packhouse (FITP)
The FITP base episode follows this scene order:
  1. Packhouse dungeon — Edward locks Talia in the cold dungeon
  2. Hospital confrontation — Edward itemises her hospital costs, threatens her
  3. Sylvie introduction — Talia's inner wolf speaks for the first time ("I am Sylvie, the whisperer of the moon")
  4. Edward drunk — Edward arrives drunk, threatening

The actual merge point is where the script hands over to continuous FITP episode content.` : `
BASE: Mating Ball
The Mating Ball base episode follows this scene order:
  1. Wolfless reveal — Talia exposed as wolfless at the ceremony
  2. Liseli introduction — Talia's wolf Liseli speaks for the first time
  3. The ceremony — alphas and she-wolves pair off; Damon notices Talia

The actual merge point is where the script hands over to continuous Mating Ball episode content.`

  return `Find the actual merge point for script ${code} (base: ${base}, declared Q1%: ${declared_q1_pct}%).

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot find the answer within 20 tool calls, return success=false with error="not_found_within_tool_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: ${fileId}

STEP 2 — Isolate the story body:
  Find the line "Script:" or "Base Script:" — body starts on the line AFTER it.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  Record total_body_length = length of the full stripped body.

STEP 3 — Extract the scan window:
  declared_boundary = round(${declared_q1_pct} / 100 * total_body_length)
  scan_start = max(0, declared_boundary - round(0.10 * total_body_length))
  scan_end   = min(total_body_length, declared_boundary + round(0.30 * total_body_length))

  Extract body[scan_start : scan_end] — this is your scan window.
  Read it carefully twice.

STEP 4 — Find the actual merge point:
${baseGuide}

  In the scan window, find the EXACT character position where:
  - The writer's custom narrative ends
  - The base episode content begins and CONTINUES for multiple sentences (not just a reference)

  The merge point is the position of the FIRST CHARACTER of the first base-episode sentence
  that continues into recognisable base content. Quote the first 1-2 sentences of actual base
  content as merge_text.

  If the declared boundary is already correct (custom→base transition is right at the boundary):
    merge_char_pos = declared_boundary

  If the transition is clearly LATER (custom content continues past the declared boundary):
    merge_char_pos = position where base content actually begins

STEP 5 — Calculate and return:
  detected_q1_pct = round(merge_char_pos / total_body_length * 100, 1)

  confidence = "high" if the transition is unmistakable (clear style/scene change)
             = "medium" if plausible but the boundary is fuzzy
             = "low" if you cannot find a clear transition in the scan window

  Return:
    code="${code}"
    success=true
    declared_q1_pct=${declared_q1_pct}
    detected_q1_pct=<calculated>
    merge_text=<first 1-2 sentences of actual base content>
    merge_char_pos=<integer position in full body>
    total_body_length=<integer>
    confidence=<high/medium/low>
    notes=<brief explanation of what you found and why you placed the boundary here>`
}

phase('Boundary Scan')
const results = await parallel(SCRIPTS.map(s => () =>
  agent(makePrompt(s.code, s.base, s.declared_q1_pct, s.fileId), {
    label: 'scan:' + s.code,
    phase: 'Boundary Scan',
    schema: SCAN_SCHEMA,
  }).then(r => r ? { ...r, code: s.code } : { code: s.code, success: false, error: 'agent_returned_null' })
))

const allResults = results.filter(Boolean)
const succeeded = allResults.filter(r => r.success)
const failed    = allResults.filter(r => !r.success)

log('Boundary scan complete: ' + succeeded.length + '/' + SCRIPTS.length + ' found')
if (failed.length > 0) {
  log('Failed: ' + failed.map(r => r.code + ' (' + (r.error || '?') + ')').join(', '))
}

return {
  succeeded: succeeded.map(r => ({
    code:             r.code,
    declared_q1_pct:  r.declared_q1_pct,
    detected_q1_pct:  r.detected_q1_pct,
    delta:            r.detected_q1_pct != null ? Math.round((r.detected_q1_pct - r.declared_q1_pct) * 10) / 10 : null,
    merge_text:       r.merge_text,
    confidence:       r.confidence,
    notes:            r.notes,
  })),
  failed: failed.map(r => ({ code: r.code, error: r.error })),
}