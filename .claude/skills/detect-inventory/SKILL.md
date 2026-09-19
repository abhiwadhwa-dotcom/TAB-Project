---
name: detect-inventory
description: Run base detection for all TBD scripts in inventory.json, then re-upload the Google Sheet. Discuss parallelism approach with user before launching. Fetches from Google Drive, detects merge point + Q1%, updates inventory.json, calls upload_inventory.py.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> Operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv`.

# detect-inventory — Detect All TBD Scripts and Sync Sheet

**Usage:** `/detect-inventory`

Finds every script in `beat_evaluator/data/inventory.json` where `base = 'TBD'`,
runs `detect_base_layered` on each via Google Drive, updates the JSON,
and re-uploads to the Google Sheet via Apps Script webhook.

**Batching pattern (faster + safe):**
- Batches are sequential — batch N+1 does not start until batch N finishes.
- Within each batch, one agent per script runs in parallel.
- Max 5 scripts per batch → max 5 concurrent Drive API calls at any time.
- This is ~5× faster than one-agent-per-batch while staying well inside Drive API quota.

---

## Step 1 — Build the TBD list

Run this Python snippet to extract the TBD scripts with Drive file IDs:

```python
import json, re

def extract_file_id(link):
    if not link: return None
    m = re.search(r'/document/d/([a-zA-Z0-9_-]+)', link)
    if m: return m.group(1)
    m = re.search(r'[?&]id=([a-zA-Z0-9_-]+)', link)
    if m: return m.group(1)
    m = re.search(r'/file/d/([a-zA-Z0-9_-]+)', link)
    if m: return m.group(1)
    return None

with open('beat_evaluator/data/inventory.json') as f:
    inv = json.load(f)

tbd = [
    {'code': r['code'], 'file_id': extract_file_id(r.get('link', ''))}
    for r in inv
    if r.get('base') == 'TBD' and extract_file_id(r.get('link', ''))
]
missing = [r['code'] for r in inv if r.get('base') == 'TBD' and not extract_file_id(r.get('link', ''))]

print(f"TBD with file ID: {len(tbd)}")
print(f"TBD missing link: {len(missing)} — {missing}")
print(json.dumps(tbd))
```

Capture the JSON output (the last printed line). If TBD count is 0, the sheet is already complete — stop here and report "inventory complete."

---

## Step 2 — Write the workflow script

Write the workflow script to:
`beat_evaluator/tools/detect_inventory_workflow.js`

Use this template, replacing `SCRIPTS_PLACEHOLDER` with the actual JSON array from Step 1:

```javascript
export const meta = {
  name: 'detect-inventory',
  description: 'Base detection for TBD TAB scripts — sequential batches, parallel agents within each batch, updates inventory + sheet',
  phases: [
    { title: 'Detect', detail: 'Sequential batches of 5; within each batch one agent per script runs in parallel' },
    { title: 'Update', detail: 'Merge results into inventory.json and re-upload Google Sheet' }
  ]
}

const SINGLE_RESULT_SCHEMA = {
  type: 'object',
  properties: {
    code: { type: 'string' },
    base: { type: 'string' },
    q1_pct: {}
  },
  required: ['code', 'base', 'q1_pct']
}

const scripts = SCRIPTS_PLACEHOLDER
const BATCH_SIZE = 5
const batches = []
for (let i = 0; i < scripts.length; i += BATCH_SIZE) {
  batches.push(scripts.slice(i, i + BATCH_SIZE))
}

log(`${scripts.length} TBD scripts → ${batches.length} sequential batches of up to ${BATCH_SIZE} parallel agents`)

const allResults = []
phase('Detect')

for (let i = 0; i < batches.length; i++) {
  const batch = batches[i]
  const codes = batch.map(s => s.code).join(', ')
  log(`Batch ${i+1}/${batches.length} — ${batch.length} agents in parallel: ${codes}`)

  const batchResults = await parallel(batch.map(script => () =>
    agent(
      `Detect the narrative base and Q1% for TAB script ${script.code}.

1. Use ToolSearch with query "select:mcp__claude_ai_Google_Drive__read_file_content" to load the Drive tool
2. Call mcp__claude_ai_Google_Drive__read_file_content with file_id: ${script.file_id}
3. Save the returned fileContent to /tmp/${script.code}.txt through the shell (a Bash heredoc), not the Write tool — Write strips end-of-line whitespace, and these documents use trailing spaces as in-paragraph line breaks
4. Run via Bash: python3 /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/tools/detect_script.py < /tmp/${script.code}.txt
5. Parse the JSON output and return {code, base, q1_pct}

If Drive fetch fails or detection errors for any reason: return {code: "${script.code}", base: "error", q1_pct: null} — do NOT skip.`,
      {
        label: script.code,
        phase: 'Detect',
        schema: SINGLE_RESULT_SCHEMA
      }
    )
  ))

  const good = batchResults.filter(r => r && r.base !== 'error')
  allResults.push(...batchResults.filter(Boolean))
  log(`Batch ${i+1}/${batches.length} ✓ — ${good.length}/${batch.length} detected`)
}

const detected = allResults.filter(r => r.base && r.base !== 'error')
log(`Detection complete: ${detected.length}/${scripts.length} scripts detected`)

phase('Update')

const updateResult = await agent(
  `Update the TAB Beat Evaluator inventory with detection results and re-upload to the Google Sheet.

Detection results (${allResults.length} items):
${JSON.stringify(allResults)}

Steps:
1. Read /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/inventory.json
2. For each result where base is NOT "error": find the matching row by the "code" field, set row.base = result.base and row.q1_pct = result.q1_pct
3. Write the updated array back to /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/inventory.json
4. Run from /Users/abhiwadhwa/Documents/TAB-Project: python3 beat_evaluator/tools/upload_inventory.py
5. Report: how many rows were updated, whether the upload succeeded, any errors.`,
  { label: 'update-inventory', phase: 'Update' }
)

return {
  total_scripts: scripts.length,
  detected: detected.length,
  errors: allResults.filter(r => r.base === 'error').length,
  update: updateResult
}
```

---

## Step 3 — Launch the workflow

Call the Workflow tool with:
- `scriptPath`: `beat_evaluator/tools/detect_inventory_workflow.js`
- No `args` needed (data is hardcoded in the script)
- No `resumeFromRunId` (fresh run)

Report to the user: how many TBD scripts, the Run ID, and that they can watch progress with `/workflows`.

---

## Step 4 — On completion (when workflow notification arrives)

1. Check `detected` count vs `total_scripts`
2. Check `errors` count — if > 0, report which codes have `base="error"` in inventory.json
3. Confirm Google Sheet was re-uploaded successfully
4. Report final status to user

---

## Batching design

The skill template uses sequential batches of 5 parallel agents as a default. Before running any workflow, discuss the batch size and concurrency approach with the user — they decide the parallelism structure.

---

## Key known issues

- **Drive API rate limiting**: For very large runs (100+ scripts), high concurrency may hit Drive quota. Discuss concurrency with the user before launching.
- **RCPI3256**: Known detection anomaly — gets Q1%=77.9% (should be ~17.9%) due to late ROF marker firing on the Marcy scene. Flag manually.
- **Scripts without Drive links**: RCPI3276, RCPI3307, RCPI4946, RCPI7124 have no extractable file ID (as of 2026-07-25). Skipped automatically — report them explicitly.
- **base='Unknown'**: Scripts with Unknown base were already detected but the base wasn't in the known set. Do not re-run detection on them unless explicitly asked.
- **Hardcode the script list**: Do NOT pass scripts via `args` — breaks on workflow resume. Always hardcode directly in the script file.