---
name: extract-beats
description: Bulk Q1 beat extraction for TAB scripts. Saves 3-column beat tables to beat_tables/, updates inventory.json, uploads Google Sheet. Always discuss parallelism with user before launching.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> Operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv`.

# extract-beats — Bulk Q1 Beat Table Extraction

**Usage:** `/extract-beats`

Extracts Q1 beat tables for a list of scripts, saves each to
`beat_evaluator/data/beat_tables/{CODE}.json`, updates `inventory.json`,
and uploads the Google Sheet.

---

## Step 1 — User specifies scope (manual — no automated filtering)

Ask the user which scripts to extract and why. Examples:

- "Extract beats for these 10 winner candidates: RCPI1234, RCPI5678, ..."
- "Extract beats for all Done — Winner Pass scripts missing a beat table"
- "Extract beats for this loser batch for comparison"

Do NOT assume a scope. Do NOT apply winner-criteria filtering automatically.
Proceed with exactly what the user provides.

---

## Step 2 — Tier 3 pre-flight (conditional)

**Only applies if the scope includes Pending scripts.**

For each script in the list, check `beat_evaluator/data/inventory.json`:

```python
import json
with open('beat_evaluator/data/inventory.json') as f:
    inv = json.load(f)

codes = [...]  # user-provided list
rows = {r['code']: r for r in inv}

for code in codes:
    r = rows.get(code, {})
    q1 = r.get('q1_pct')
    base = r.get('base', 'TBD')
    needs_t3 = (q1 is None or q1 > 50 or base in ('TBD', 'unknown', 'Unknown'))
    print(f"{code}: q1_pct={q1}, base={base}, needs_tier3={needs_t3}")
```

Flag any script where `needs_tier3=True`. Ask the user:
- Block those scripts and run Tier 3 first? (recommended — unreliable merge point)
- Proceed anyway?

**If the scope is already-detected scripts only (all have q1_pct ≤ 50% and known base):**
Skip this step entirely.

---

## Step 3 — Discuss parallelism

Present the proposed approach before building anything:

- How many scripts total
- Proposed: all parallel in one batch, OR sequential batches of N
- Recommended default: all parallel if ≤ 15 scripts; batches of 10 if larger
- Tool call cap: **fixed at 20 per agent** (validated across 200 agents: median=6, max=16)

Wait for user confirmation before proceeding to Step 4.

---

## Step 4 — Present final workflow structure to user

Before building the workflow script, show the user the full extraction plan:

```
Scripts to extract: N total
Batch structure: [all parallel / N batches of M]
Tool call cap: 20 per agent

| Code     | Base | Q1%  | PS     |
|----------|------|------|--------|
| RCPI1234 | rof  | 12.3 | PS 4   |
| RCPI5678 | fitp | 28.1 | Base   |
| ...      |      |      |        |
```

Wait for user to confirm ("yes", "go", or similar) before launching.

---

## Step 5 — Build and launch the workflow

Write the workflow script to:
`beat_evaluator/tools/extract_beats_workflow.js`

Use this template, replacing `SCRIPTS_PLACEHOLDER` with the actual array:

Each script object MUST include `fileId` (the Google Drive document ID) — agents read directly from Drive, no local cache.

```javascript
export const meta = {
  name: 'extract-beats',
  description: 'Extract Q1 beat tables for TAB scripts',
  phases: [
    { title: 'Extract Beats', detail: 'One agent per script, 20 tool call cap, 3-column format' },
    { title: 'Update Inventory', detail: 'Update inventory.json + upload Google Sheet' },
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

// Each entry must have: code, base, q1_pct, ps, fileId (Google Drive document ID)
const SCRIPTS = SCRIPTS_PLACEHOLDER

function makePrompt(code, base, q1_pct, ps, fileId) {
  const psInstruction = ps === 'Base'
    ? `This script has NO PS — story content starts from the very beginning of the file.`
    : `The winning PS is "${ps}". Find it in the script (look for "${ps}" as a label/header). Read the COMPLETE PS text. Story content starts immediately after the PS block ends.`

  return `Extract the Q1 beat table for script ${code}.

TOOL CALL LIMIT: You have a maximum of 20 tool calls. If you cannot complete within 20 tool calls, return success=false with error="exceeded_tool_call_limit".

STEP 1 — Read the script from Google Drive:
  Use mcp__claude_ai_Google_Drive__read_file_content with fileId: ${fileId}
  This reads the Google Doc directly — no local cache needed.

STEP 2 — Prepare the body:
  Strip the PS block: find the line matching "Script:" or "Base Script:" — everything before and including that line is the PS section. Story body starts after it.
  Strip sluglines: remove [Interior...] / [Exterior...] / [EXT/INT...] lines.
  ${psInstruction}

STEP 3 — Find Q1 boundary:
  Total body = story content AFTER the PS block (stripped of sluglines).
  Q1 boundary character position = round(${q1_pct} / 100 * total_body_length).
  Extract ONLY the text from position 0 to that boundary — this is the Q1.

STEP 4 — Build the beat table:
  Read the Q1 text TWICE before building the table.
  Build a 3-column beat table with these columns:
    - what_happens: the literal story beat (one sentence, specific)
    - underlying_emotion: specific internal state the CHARACTER feels — NOT generic.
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
  agent(makePrompt(s.code, s.base, s.q1_pct, s.ps, s.fileId), {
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
  For each succeeded script: set status to "Done — Winner Pass".
  For each failed script: leave status unchanged.
  Write the updated array back to beat_evaluator/data/inventory.json.

STEP 2 — Upload Google Sheet (MANDATORY — do not skip):
  Run from /Users/abhiwadhwa/Documents/TAB-Project:
    python3 beat_evaluator/tools/upload_inventory.py

Report: list each code and its new status. Confirm whether the upload succeeded or failed.`,
  { label: 'update-inventory', phase: 'Update Inventory' }
)

return {
  succeeded: succeeded.map(r => r.code),
  failed:    failed.map(r => r.code),
  summary:   updateResult,
}
```

Launch via:
```
Workflow({ scriptPath: 'beat_evaluator/tools/extract_beats_workflow.js' })
```

---

## Step 6 — Post-completion column verification

After the workflow notification arrives, run this check automatically:

```python
import json, os

codes = [...]  # the succeeded list from workflow result

all_ok = True
for code in codes:
    path = f'beat_evaluator/data/beat_tables/{code}.json'
    if not os.path.exists(path):
        print(f'{code}: FILE MISSING')
        all_ok = False
        continue
    with open(path) as f:
        data = json.load(f)
    beats = data.get('beats', [])
    m_what     = sum(1 for b in beats if not b.get('what_happens'))
    m_emotion  = sum(1 for b in beats if not b.get('underlying_emotion'))
    m_listener = sum(1 for b in beats if not b.get('listener_state'))
    total = len(beats)
    status = 'OK' if m_what == 0 and m_emotion == 0 and m_listener == 0 else 'BROKEN'
    print(f'{code}: {total} beats | what_happens missing={m_what} | underlying_emotion missing={m_emotion} | listener_state missing={m_listener} | {status}')

if all_ok:
    print('All columns verified OK')
```

If any file shows BROKEN or FILE MISSING — report to user before marking the batch complete.

---

## Step 7 — Completion report

Report in this format:

```
Beat extraction complete: N/N succeeded

| Code     | Beats | Base | Q1%  | PS   | Status          |
|----------|-------|------|------|------|-----------------|
| RCPI1234 | 22    | rof  | 9.3  | PS 4 | Done — Winner Pass |
| RCPI5678 | 19    | fitp | 28.1 | Base | Done — Winner Pass |

Column verification: all 3 columns present in all N×M beats ✓
Google Sheet: uploaded ✓
```

---

## Key known issues

- **Drive reading (preferred approach)**: pass `fileId` in each script object; agents use `mcp__claude_ai_Google_Drive__read_file_content` directly. No script_cache/ dependency.
- **Loser scripts — skip inventory update**: for loser extraction batches, omit the "Update Inventory" phase entirely. Do NOT set status to "Done — Winner Pass" for loser codes.
- **ANTHROPIC_API_KEY not in subprocesses**: agents do Tier 3 natively — do not call `detect_script.py` for Tier 3 from inside a workflow agent.
- **Hardcode the script list**: do NOT pass scripts via `args` — breaks on workflow resume. Always hardcode directly in the workflow script file.
