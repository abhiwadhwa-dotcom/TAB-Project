export const meta = {
  name: 'tier3-detection',
  description: 'Tier 3 base detection for 13 Group B loser scripts (Q1% > 50%) — reads from Drive, finds actual merge point via probe phrases',
  phases: [
    { title: 'Detect Merge Point', detail: '13 agents in parallel, 15 tool call cap, probe-phrase scan' },
  ],
}

const DETECTION_SCHEMA = {
  type: 'object',
  properties: {
    code:              { type: 'string' },
    success:           { type: 'boolean' },
    confirmed_base:    { type: 'string' },
    detected_q1_pct:   { type: 'number' },
    probe_found:       { type: 'string' },
    merge_char_pos:    { type: 'integer' },
    total_body_length: { type: 'integer' },
    original_q1_pct:   { type: 'number' },
    notes:             { type: 'string' },
    error:             { type: 'string' },
  },
  required: ['code', 'success'],
}

const SCRIPTS = [
  { code: 'RCPI3777', base: 'fitp',         original_q1_pct: 51.2, fileId: '1wIc1dJjcDhaVFtyLg20jhR8plo_yrQXjqGequEmmELQ' },
  { code: 'RCPI6373', base: 'rof',           original_q1_pct: 51.2, fileId: '1Rj0YIIQJNPARmxenViFUhntA0q_YngBJe2OindtqlfM' },
  { code: 'RCPI4027', base: 'fitp',          original_q1_pct: 53.8, fileId: '1jdL00dUoiqqhjVvwN95kNChZWDYOUOWjk3kNIwBpB-c' },
  { code: 'RCPI5918', base: 'mating_ball',   original_q1_pct: 57.7, fileId: '1dyUU6nj-CY2KnImShWqAmYbxnkOL5Rzr1mdZ_KoiDmU' },
  { code: 'RCPI6891', base: 'rof',           original_q1_pct: 62.5, fileId: '1RefdICJgSJc_60fvCKxBkS7XSIP5CuYkZyE-0pevXbE' },
  { code: 'RCPI5985', base: 'rof',           original_q1_pct: 65.0, fileId: '11M8D3fsK5vIQD16x0e9wR1UdxHCxB7tNfovGQsWnK7E' },
  { code: 'RCPI2201', base: 'rof',           original_q1_pct: 66.8, fileId: '1vXC-0rgA1NnoGmJ4sfi10QhwTdGxoENsoSDoHMsB-gw' },
  { code: 'RCPI6630', base: 'rof',           original_q1_pct: 67.1, fileId: '1vD0LWcCwbs9m8yjMVLOT0Cl5Eo1rD6PNwQnXIKDFFbk' },
  { code: 'RCPI6608', base: 'rof',           original_q1_pct: 67.8, fileId: '1N9B_40mQABjQlEZpwV9xcYSJLCf_sDQToQvVNcZI4xs' },
  { code: 'RCPI2130', base: 'rof',           original_q1_pct: 73.2, fileId: '14ItKtuBasNdoTL8kApMJGTkLja5Gx_-HTMiKb4oqGqo' },
  { code: 'RCPI1956', base: 'rof',           original_q1_pct: 78.0, fileId: '1PVyehYuK-Am0h03MZSHy7npXp3AjXiFbDCZxdG_FAIk' },
  { code: 'RCPI1865', base: 'rof',           original_q1_pct: 78.3, fileId: '1B-XMqE_ZBuNBbyd25NATwD5ZiS4QcLTUz6SxVQ-0bog' },
  { code: 'RCPI3223', base: 'rof',           original_q1_pct: 78.3, fileId: '1TP6LyoPsNht8iQ_nLiCP7dW_B2LWrQ1slRdX1a9kZCE' },
]

function makePrompt(code, base, original_q1_pct, fileId) {
  return `Detect the actual merge point for script ${code} (declared base: ${base}, declared Q1%: ${original_q1_pct}%).

TOOL CALL LIMIT: You have a maximum of 15 tool calls. If you cannot find the answer within 15 tool calls, return success=false with error="merge_point_not_found_within_tool_limit — needs manual review".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: ${fileId}

STEP 2 — Isolate the story body:
  Find the line that says exactly "Script:" or "Base Script:".
  Story body = everything AFTER that line.
  Strip sluglines: remove lines starting with [Interior, [Exterior, [EXT, [INT.
  Convert entire body to lowercase for probe searching.
  Record total_body_length = len(lowercase_body).

STEP 3 — Search for merge probe phrases (in priority order — stop at first match):

  FOR BASE "rof" or "extended_rof" — search in this order:
    EARLY probes (highest confidence — mark the START of base content):
      1. "jeweled hand cracked across talia"
      2. "blood spilled from talia"
    POV VARIANT probes:
      3. "jeweled hand cracked across her cheek"
      4. "a jeweled hand cracked across"
      5. "jeweled ring cracked across talia"
      6. "blood spilled from her mouth"
      7. "jeweled hand cracked across her face"
    ANY probes:
      8. "there was marcy. on her knees. between damon"
      9. "parting is such sweet sorrow"
      10. "there is a girl living in the attic"
      11. "i'll be back in ten minutes"
      12. "a serving girl without a friend, was his fated mate"

  FOR BASE "fitp" — search in this order:
    EARLY probes:
      1. "packhouse has a dungeon"
      2. "alpha edward is an alcoholic"
    POV VARIANT probes:
      3. "the iris of her left eye was violet"
      4. "edward is an alcoholic"
      5. "the packhouse has a dungeon"
    ANY probes:
      6. "surgery and hospital stays"
      7. "that little stunt you pulled cost me a lot of money"
      8. "constant soft beeps"
      9. "whisperer of the moon"

  FOR BASE "mating_ball" — search in this order:
    EARLY probes:
      1. "eve of the mating ball"
      2. "wolfless runt of the red moon pack"
    ANY probes:
      3. "liseli"
      4. "moon's breath within you"
      5. "not a witch, my girl"

STEP 4 — Record the result:
  If a probe is found:
    merge_char_pos = character index of that probe in the lowercase body
    detected_q1_pct = round(merge_char_pos / total_body_length * 100, 1)
    probe_found = the exact probe phrase that matched

  If NO probe is found after searching all probes for the declared base:
    Return success=false, error="no_probe_found — base may be wrong or script has no merge"

STEP 5 — Return structured output:
  Return:
    code="${code}"
    success=true
    confirmed_base="${base}" (keep declared base unless evidence contradicts it)
    detected_q1_pct=<calculated above>
    probe_found=<exact phrase that matched>
    merge_char_pos=<integer>
    total_body_length=<integer>
    original_q1_pct=${original_q1_pct}
    notes=<any observations — e.g. "probe found much earlier than declared Q1" or "confirmed late merge">`
}

phase('Detect Merge Point')
const results = await parallel(SCRIPTS.map(s => () =>
  agent(makePrompt(s.code, s.base, s.original_q1_pct, s.fileId), {
    label: 'tier3:' + s.code,
    phase: 'Detect Merge Point',
    schema: DETECTION_SCHEMA,
  }).then(r => r ? { ...r, code: s.code } : { code: s.code, success: false, error: 'agent_returned_null' })
))

const allResults = results.filter(Boolean)
const succeeded = allResults.filter(r => r.success)
const failed    = allResults.filter(r => !r.success)

log('Tier 3 detection complete: ' + succeeded.length + '/' + SCRIPTS.length + ' detected')
if (failed.length > 0) {
  log('Failed: ' + failed.map(r => r.code + ' (' + (r.error || '?') + ')').join(', '))
}

return {
  succeeded: succeeded.map(r => ({
    code: r.code,
    confirmed_base: r.confirmed_base,
    original_q1_pct: r.original_q1_pct,
    detected_q1_pct: r.detected_q1_pct,
    probe_found: r.probe_found,
    delta: r.detected_q1_pct != null ? Math.round((r.detected_q1_pct - r.original_q1_pct) * 10) / 10 : null,
    notes: r.notes,
  })),
  failed: failed.map(r => ({ code: r.code, error: r.error })),
}