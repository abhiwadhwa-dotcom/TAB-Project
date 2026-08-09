// HISTORICAL INSTANCE — TAB loser beat extraction run (specific script list). For new shows use extract_beats_workflow.js with args instead.
export const meta = {
  name: 'extract-beats-losers',
  description: 'Extract Q1 beat tables for 46 Group A loser scripts (Q1% <= 50%), reading directly from Google Drive',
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

// Group A losers — Q1% <= 50%. No inventory update after extraction (these are losers).
// fileId = Google Drive document ID for direct MCP reading.
const SCRIPTS = [
  // extended_rof
  { code: 'RCPI3454', base: 'extended_rof', q1_pct: 22.8, ps: 'PS 3', fileId: '1CgJfP4fd_1aptVG9f5Bko-OFCm8czo7FomgN7_Txmr0' },

  // fitp
  { code: 'RCPI5311', base: 'fitp', q1_pct: 10.2, ps: 'PS 1', fileId: '13XkabNdMKMDpiqWtglkPjtfMqov7zsFBmUeEO7AcmF4' },
  { code: 'RCPI2600', base: 'fitp', q1_pct: 17.8, ps: 'PS 1', fileId: '1FPgmKuQYiTLyHUJ4VDU2Wymjykn8gW474cB314cbTOo' },
  { code: 'RCPI2602', base: 'fitp', q1_pct: 32.7, ps: 'PS 1', fileId: '1Pb4DUVK40Uekooyhkn09rCf7f42lWTv5M0XuFtQbnfo' },
  { code: 'RCPI3259', base: 'fitp', q1_pct: 11.1, ps: 'PS 3', fileId: '1K82tio8jDPAc-yS-oVPJBib1eyiYK-DNHU_G4izlNW4' },
  { code: 'RCPI3381', base: 'fitp', q1_pct: 27.5, ps: 'PS 1', fileId: '1Ddc0rAHawoaryb24L00sHTv0oNR2qTKn9GcqPmBWHGk' },
  { code: 'RCPI3449', base: 'fitp', q1_pct: 20.2, ps: 'PS 1', fileId: '1nLSXTGUxMHQwF4avu1xqAvDYfo2g_Pvp3bbEZu3CKJM' },
  { code: 'RCPI3496', base: 'fitp', q1_pct: 15.7, ps: 'PS 1', fileId: '1IIdFF62Q4s5wKPJgKFOGUz9j5FU56ApjKpZVpQtspDk' },
  { code: 'RCPI3978', base: 'fitp', q1_pct: 45.0, ps: 'PS 3', fileId: '1VcMervf5Zb_vHLg1MlKQEEoYKOOGCCqcXKjr_QIXNXc' },
  { code: 'RCPI4042', base: 'fitp', q1_pct: 45.3, ps: 'PS 3', fileId: '1gX5C8dGNcAfJqO9rz-bmr7Z0QzYlGOHeLXXOKAyNZeM' },
  { code: 'RCPI4057', base: 'fitp', q1_pct: 32.6, ps: 'PS 3', fileId: '1-30MmEv32cDqu02NF1ir-zdzOyiRhsZTpWORevP87jk' },
  { code: 'RCPI4162', base: 'fitp', q1_pct: 48.5, ps: 'PS 2', fileId: '19gDksAIxf5NT2YS5DM3utyBdje1ExUq8GcyZEX4Ogjo' },
  { code: 'RCPI4643', base: 'fitp', q1_pct: 48.9, ps: 'PS 2', fileId: '1VegMESh5RdaS7aIMCCORBn54L85-L85TgNyfhvnLdrQ' },
  { code: 'RCPI4982', base: 'fitp', q1_pct: 46.3, ps: 'PS 2', fileId: '1HgcriaMzjKrcQ2M3tghNObqzkkCeqD0qb135_COfwWw' },
  { code: 'RCPI5344', base: 'fitp', q1_pct: 44.5, ps: 'PS 3', fileId: '1qx5ZLMckcCXOrTDO5agDV5ozP_BtYnmtku5Df0f63DA' },
  { code: 'RCPI5345', base: 'fitp', q1_pct: 22.9, ps: 'PS 1', fileId: '1n-fVOeHOEVGu1_809gIeWeqNgdqy3wZiuk7IuTZCFnQ' },
  { code: 'RCPI5363', base: 'fitp', q1_pct: 41.3, ps: 'PS 3', fileId: '1CyVQNBDNSjQ1w6Yb4jMWlbwnMzFiCeYejBUE13GY1kM' },
  { code: 'RCPI5430', base: 'fitp', q1_pct: 32.0, ps: 'PS 9', fileId: '1z3ONiCfvSy8wWPS9Q87CabXB081oXn61wpdLb-XHUKI' },
  { code: 'RCPI5443', base: 'fitp', q1_pct: 39.1, ps: 'PS 1', fileId: '1LtjrrZsyDNXMPKD_FZmsZG65x3qzdV3iAhTbhQTORIE' },
  { code: 'RCPI5605', base: 'fitp', q1_pct: 44.3, ps: 'PS 2', fileId: '1iO_N3SSFjvMUaOrW-CQWbJFdiR_Jqm7-79Su2_jJ1v4' },
  { code: 'RCPI5650', base: 'fitp', q1_pct: 45.9, ps: 'PS 2', fileId: '1ib3prJHKL7KIYVWHalCTIGO-V5CT1RRnVlmtNySlVgg' },
  { code: 'RCPI5782', base: 'fitp', q1_pct: 49.4, ps: 'PS 1', fileId: '1jUFeR3Wz65fws8kUwlWIgnwtPJLSp4waQAlDyfuz3JI' },

  // mating_ball
  { code: 'RCPI6113', base: 'mating_ball', q1_pct:  3.7, ps: 'PS 3', fileId: '151-jNJsrnoPMiJpyT_aR7V_36eJS68uh_JPQAkXT85I' },
  { code: 'RCPI6180', base: 'mating_ball', q1_pct:  4.4, ps: 'PS 2', fileId: '1KDIpla1KWfAlgPzZY6DR7qPHs7hyjpOThD8xI-rmvmk' },
  { code: 'RCPI6047', base: 'mating_ball', q1_pct: 46.1, ps: 'PS 3', fileId: '1HwK_UcBDG9Rs53FrKvJh9cIl02ybAWCHzjPKEn4_3Mo' },
  { code: 'RCPI6397', base: 'mating_ball', q1_pct: 48.6, ps: 'PS 3', fileId: '1y-BzxISryyy7Q_L1n6cxf4muo0y2eyqZceZ8mtLmz2M' },
  { code: 'RCPI6890', base: 'mating_ball', q1_pct: 45.2, ps: 'PS 2', fileId: '1wgiRanZ6ddPGNnH2tTsNw2Qe7RU6QVspdl7tvYgE0Fg' },

  // rof
  { code: 'RCPI1937', base: 'rof', q1_pct: 18.3, ps: 'Base', fileId: '18e9Te4092Y-ZgKrSZM1sfUEoHq-zRJljp_tLMHMcOHE' },
  { code: 'RCPI3324', base: 'rof', q1_pct: 20.4, ps: 'Base', fileId: '1kWJ28YGugyoMGVtm2W1JbjxcQMQuZh3S' },
  { code: 'RCPI3409', base: 'rof', q1_pct: 31.2, ps: 'PS 1', fileId: '1OJInhEGqpqGt65zbCjU-rQJI_QYiIhX85FMF6tszJJU' },
  { code: 'RCPI3487', base: 'rof', q1_pct: 30.3, ps: 'PS 1', fileId: '1DPkts-ve2zMaoFyT8EfqoNPxuDjVS5-OeHjRIvok9e8' },
  { code: 'RCPI3543', base: 'rof', q1_pct: 27.4, ps: 'PS 2', fileId: '1anY2SLh6wl7x2UYxbbUVXz0rmHBcChajYnVfwsxp_bw' },
  { code: 'RCPI3544', base: 'rof', q1_pct: 27.4, ps: 'PS 2', fileId: '1dswUvF5ahbnWxviPgWyhb-Ggjd0cmcBQjELlXN3lQf0' },
  { code: 'RCPI3562', base: 'rof', q1_pct: 32.7, ps: 'PS 2', fileId: '1dKeEDcHEIvvMBGYqeOpgBtfVx0hMqKvjFpOdKb1bAbo' },
  { code: 'RCPI3567', base: 'rof', q1_pct: 32.5, ps: 'PS 1', fileId: '19erDYRGKPciEFyyZlh-oXjBcZcQLRJMuR6JO9zUQql0' },
  { code: 'RCPI3621', base: 'rof', q1_pct: 22.6, ps: 'PS 3', fileId: '1LDq-gcBD7B-Hx8mfuj8bMoUClGFeFfeJYRZoyKazISg' },
  { code: 'RCPI5988', base: 'rof', q1_pct: 18.9, ps: 'PS 2', fileId: '1cs18CkR2XfRwrQntylNB0PlffLhpSLu53-Gvt0AVsWA' },
  { code: 'RCPI6087', base: 'rof', q1_pct: 35.8, ps: 'PS 1', fileId: '1HrvmhGs9jt1Mb9ZH7CLk6eMP3qih59WimvNn6dAP3iM' },
  { code: 'RCPI6126', base: 'rof', q1_pct: 34.0, ps: 'PS 2', fileId: '1wa9j_hYfBjiDwiS0MY41IPbdRHAmoNwFGFfVYbJO5Qk' },
  { code: 'RCPI6163', base: 'rof', q1_pct: 34.5, ps: 'PS 1', fileId: '1EB8j3PeDXq31R7VuP6FAmSn4_lT7cM1FMGyWoC_7bx8' },
  { code: 'RCPI6239', base: 'rof', q1_pct: 18.3, ps: 'PS 1', fileId: '1NSmDr0d09v3SDggvktvcFJL1uY7cAB656IW1HXHioXY' },
  { code: 'RCPI6295', base: 'rof', q1_pct: 20.5, ps: 'PS 1', fileId: '1p2Wb9TsFD_nh8UEsPJbjATOdIK3tf2wJw0Hczmi08bA' },
  { code: 'RCPI6372', base: 'rof', q1_pct:  2.5, ps: 'PS 1', fileId: '1WeN3lnRVeov9YVyuR-mXDMZ6nT-LOrfQD7qpJUbuTNU' },
  { code: 'RCPI6414', base: 'rof', q1_pct: 13.7, ps: 'PS 2', fileId: '1PRTZnCoDkFmkCk_mrwee6Qoz2jdOePb6JZXNp8x7cQI' },
  { code: 'RCPI6783', base: 'rof', q1_pct: 34.3, ps: 'PS 3', fileId: '15ZiB14KzJcpfOep5Mvwdt-e8mCCIxxfEKGSrPGK4WqM' },
  { code: 'RCPI6786', base: 'rof', q1_pct: 17.7, ps: 'PS 3', fileId: '15g_jZYA32aCswOxDX6jkTjTOysQNTkHO8IIAynam5_U' },
]

function makePrompt(code, base, q1_pct, ps, fileId) {
  const psInstruction = (ps === 'Base' || ps === 'BASE')
    ? `This script has NO PS — story content starts from the very beginning of the file after the topsheet.`
    : `The winning PS is "${ps}". Find it in the script (look for "${ps}:" as a label/header). Read the COMPLETE PS text from start to finish — do not stop partway through.`

  return `Extract the Q1 beat table for script ${code}.

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: ${fileId}
  This reads the Google Doc directly — no local cache needed.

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
    "type": "loser",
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
  agent(makePrompt(s.code, s.base, s.q1_pct, s.ps, s.fileId), {
    label: 'beats:' + s.code,
    phase: 'Extract Beats',
    schema: BEAT_SCHEMA,
  }).then(r => r ? { ...r, code: s.code } : { code: s.code, success: false, error: 'agent_returned_null' })
))

const allResults = results.filter(Boolean)
const succeeded = allResults.filter(r => r.success)
const failed    = allResults.filter(r => !r.success)

log('Loser beat extraction complete: ' + succeeded.length + '/' + SCRIPTS.length + ' succeeded')
if (failed.length > 0) {
  log('Failed: ' + failed.map(r => r.code + ' (' + (r.error || '?') + ')').join(', '))
}

// No inventory update for losers — beat tables are saved directly to beat_tables/
return {
  succeeded: succeeded.map(r => r.code),
  failed:    failed.map(r => r.code),
  beat_counts: succeeded.map(r => ({ code: r.code, beats: r.beat_count })),
}