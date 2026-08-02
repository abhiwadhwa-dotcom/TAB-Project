export const meta = {
  name: 'ps-extraction',
  description: 'Extract PS move-by-move tables for a batch of scripts. Each agent fetches from Drive, locates the numbered PS block, extracts moves into 5-column format (verbatim_text / psychological_move / pov / question / listener_state), saves to ps_extractions/.',
  phases: [
    { title: 'Extract PS', detail: 'One agent per script, 20 tool call cap, 5-column move format, Drive-direct' },
    { title: 'Update Inventory', detail: 'Set ps_status = Done — PS extracted for all succeeded scripts, upload Google Sheet' },
  ],
}

// ─────────────────────────────────────────────────────────────────
// HOW TO CALL THIS WORKFLOW
// ─────────────────────────────────────────────────────────────────
// Pass args as an array of objects — one per script to process:
//
//   args = [
//     { "code": "RCPI1234", "drive_link": "https://docs.google.com/...", "ps_number": "PS 2", "base": "rof" },
//     { "code": "RCPI5678", "drive_link": "https://docs.google.com/...", "ps_number": "PS 1", "base": "fitp" },
//     ...
//   ]
//
// ps_number MUST come from column AN of the master CSV (not from column AO —
// that column is wrong on multiple scripts). Never use the pre-populated PS text
// column as a shortcut — always derive from ps_number + the script document.
//
// Scripts where ps_number = "Base" have no PS and must NOT be in this args list
// (their ps_status should already be "Base — no PS" in inventory.json).
// ─────────────────────────────────────────────────────────────────

if (!args || !Array.isArray(args) || args.length === 0) {
  throw new Error('args must be a non-empty array of {code, drive_link, ps_number, base} objects. Pass them from column AN of the master CSV.')
}

const SCRIPTS = args

const PS_MOVE_SCHEMA = {
  type: 'object',
  required: ['code', 'base', 'ps_number', 'ps_status', 'moves'],
  properties: {
    code: { type: 'string' },
    base: { type: 'string' },
    ps_number: { type: 'string' },
    ps_status: { type: 'string' },
    moves: {
      type: 'array',
      items: {
        type: 'object',
        required: ['move_number', 'verbatim_text', 'psychological_move', 'pov', 'question', 'listener_state'],
        properties: {
          move_number:        { type: 'number' },
          verbatim_text:      { type: 'string' },
          psychological_move: { type: 'string' },
          pov:                { type: 'string' },
          question:           { type: 'string' },
          listener_state:     { type: 'string' }
        }
      }
    }
  }
}

const EXTRACT_PROMPT = (script) => `
You are extracting a Promotional Script (PS) block from a show script document.
TOOL CAP: 20 tool calls maximum. If not done within 20, stop and return success=false with a clear error.

TARGET SCRIPT: ${script.code}
DRIVE LINK: ${script.drive_link}
PS NUMBER TO EXTRACT: ${script.ps_number}
BASE: ${script.base}

══════════════════════════════════════════════
STEP 1 — Fetch the document
══════════════════════════════════════════════
Use the Google Drive read_file_content tool to fetch the document at the drive_link above.
If the fetch fails, return success=false with error="drive_fetch_failed".

══════════════════════════════════════════════
STEP 2 — Locate the PS block
══════════════════════════════════════════════
The PS blocks are in the TOPSHEET section at the top of the document — BEFORE the line
that says "Script:" or "Base Script:".

Find the label "${script.ps_number}:" in the document. This marks the START of the PS block.
Read from that label until you hit ONE OF THESE STOPPING CONDITIONS (whichever comes first):
  (a) The next PS label (e.g., "PS 4:" if you are extracting PS 3)
  (b) The line "Script:" or "Base Script:"
  (c) End of document

The text between the start label and the stopping condition is the COMPLETE PS text.

CRITICAL — PS FULL-READ RULE: You MUST read the complete PS text in full before forming
any analysis. A PS often opens with one emotional frame and closes with a different one —
reading only the first half will produce wrong classifications. Do NOT stop reading partway.

If you cannot find the label "${script.ps_number}:" in the document, return:
  success=false, error="ps_label_not_found — searched for '${script.ps_number}:' in topsheet"

══════════════════════════════════════════════
STEP 3 — Extract moves
══════════════════════════════════════════════
Split the PS into MOVES. A new move starts whenever the text makes a DISTINCT SHIFT
in the listener's emotional state. This is NOT the same as sentence boundaries —
some moves span multiple sentences, some single clauses create a move.

Use this heuristic:
  • Ask: "Does this sentence/clause add a NEW emotional beat, or does it reinforce the
    current one?" If new → new move. If reinforcing → same move.
  • Most PS blocks produce 3–6 moves total.
  • A PS that is 2 sentences long may still produce 3 moves if each clause shifts the
    listener's posture. A PS that is 8 sentences long may produce only 4 moves if 4
    sentences are reinforcing the same frame.

For EACH move, fill in all 5 columns:

1. verbatim_text (string):
   The exact quoted text from the PS for this move. No paraphrase. No ellipsis.
   If a move spans multiple sentences, include all of them verbatim.

2. psychological_move (string, 3–5 sentences):
   What does this move DO to the listener? What shifts in their understanding or
   emotional posture? Why is this specific wording effective (or not)?
   Do NOT describe what happens in the story — describe the rhetorical mechanism.
   Example: "This move establishes X by doing Y, which makes the listener feel Z
   before they understand Q."

3. pov (string):
   One of: "Narrator" / "First-Person" / "Second-Person" / "Mixed"
   Determined by the grammatical person of the PS text, not by whose story it is.

4. question (string):
   What questions does this move open, maintain, or close?
   Format: "Opens: [questions opened]. Maintains: [questions still open from prior moves].
   Closes: [questions resolved, if any]."
   If a move only opens questions and closes nothing, say so. Be specific.

5. listener_state (string, 3–5 sentences):
   What is the listener carrying at the END of this move — emotionally, cognitively?
   This is CUMULATIVE: the listener state for move N includes everything built by
   moves 1 through N. Do not reset to neutral between moves.
   Write this from the listener's perspective, not the story's.

══════════════════════════════════════════════
STEP 4 — Save the result
══════════════════════════════════════════════
Save to: beat_evaluator/data/ps_extractions/${script.code}.json

The file structure must be:
{
  "code": "${script.code}",
  "base": "${script.base}",
  "ps_number": "${script.ps_number}",
  "ps_status": "Done — PS extracted",
  "moves": [ ... ]
}

Use the Write tool. If the file already exists, overwrite it.

══════════════════════════════════════════════
FINAL AUDIT (mandatory before returning)
══════════════════════════════════════════════
Re-read your complete output. For every sentence of the form "[character/entity] did/said/felt [X]",
confirm that pairing against the verbatim PS text you extracted in Step 2.
Any actor-action pairing you cannot directly verify — correct it before returning.
`

// Phase 1: Extract PS for all scripts in parallel
phase('Extract PS')

log(`Extracting PS for ${SCRIPTS.length} scripts in parallel (one agent per script, 20 tool call cap)`)

const results = await parallel(
  SCRIPTS.map(script => async () => {
    const result = await agent(EXTRACT_PROMPT(script), {
      label: `extract-ps:${script.code}`,
      phase: 'Extract PS',
      schema: {
        type: 'object',
        required: ['success', 'code'],
        properties: {
          success: { type: 'boolean' },
          code: { type: 'string' },
          error: { type: 'string' },
          move_count: { type: 'number' }
        }
      }
    })
    return result
  })
)

const succeeded = results.filter(r => r && r.success)
const failed = results.filter(r => r && !r.success)

log(`Extraction complete: ${succeeded.length} succeeded, ${failed.length} failed`)
if (failed.length > 0) {
  log(`Failed scripts: ${failed.map(r => `${r.code} (${r.error})`).join(', ')}`)
}

if (succeeded.length === 0) {
  log('No scripts succeeded — skipping inventory update')
  return { succeeded: 0, failed: failed.length, errors: failed }
}

// Phase 2: Update inventory.json and re-upload Google Sheet
phase('Update Inventory')

const succeededCodes = succeeded.map(r => r.code)

const UPDATE_PROMPT = `
You are updating inventory.json to mark PS extraction as complete for ${succeededCodes.length} scripts.
TOOL CAP: 20 tool calls maximum.

SCRIPTS THAT SUCCEEDED: ${JSON.stringify(succeededCodes)}

STEP 1 — Read inventory.json
Read beat_evaluator/data/inventory.json

STEP 2 — Update ps_status for each succeeded script
For each code in the succeeded list, find its row in inventory.json and set:
  ps_status = "Done — PS extracted"

Do NOT modify any other fields. Do NOT change the status of scripts NOT in the succeeded list.

STEP 3 — Write inventory.json back
Use the Write tool to save the updated inventory.json (full file — not a partial update).

STEP 4 — Upload to Google Sheet
Run: python3 beat_evaluator/tools/upload_inventory.py
Wait for it to complete. Report success or failure.

Return: { "updated": [count of rows updated], "upload_success": true/false }
`

const updateResult = await agent(UPDATE_PROMPT, {
  label: 'update-inventory',
  phase: 'Update Inventory',
  schema: {
    type: 'object',
    required: ['updated', 'upload_success'],
    properties: {
      updated: { type: 'number' },
      upload_success: { type: 'boolean' }
    }
  }
})

log(`Inventory updated: ${updateResult?.updated ?? 0} rows. Sheet upload: ${updateResult?.upload_success ? 'success' : 'FAILED'}`)

return {
  succeeded: succeeded.length,
  failed: failed.length,
  errors: failed,
  inventory_updated: updateResult?.updated ?? 0,
  sheet_uploaded: updateResult?.upload_success ?? false
}
