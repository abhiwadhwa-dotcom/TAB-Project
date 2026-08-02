# Phase 1B — Data Pipeline Retrospective

**Rule:** This file follows the WORKFLOW RETROSPECTIVE RULE (CLAUDE.md, 2026-07-31).
**Workstream:** Phase 1B — Bulk Base Detection, Beat Extraction, and PS Extraction
**Status at close:** COMPLETE. Outputs: 128 beat tables in `beat_evaluator/data/beat_tables/`, 114 PS extractions in `beat_evaluator/data/ps_extractions/`, inventory fully synced.
**Sessions:** 2026-07-25c, 2026-07-26, 2026-07-26f, 2026-07-26g, 2026-07-27, 2026-07-28, 2026-07-29

---

## WHAT THIS FILE CONTAINS — AND WHAT IT DOES NOT

**Contains:**
- The final working approach only — not the iterative path to get there
- Confirmed failure modes that were hit and fixed — so future sessions do not repeat them
- Reusable agent prompt patterns — generalized, no show-specific content
- Data format and methodology — applicable to any show using the same pipeline

**Does not contain:**
- Abandoned approaches that were tried and dropped before the working solution was found
- Show-specific content (character names, script codes, template names from the specific IP)
- Interim iterations, retry batch details, or version history
- Anything that would not transfer to a different show using the same beat-extraction pipeline

**Why:** This retrospective exists so a future session working on a different IP can replicate this workstream without reinventing the methodology. Every sentence should pass the test: "does this apply equally to Show X?"

---

## 1. WHAT THIS WORKSTREAM PRODUCES

**Three sub-workstreams, each with distinct outputs:**

**Sub-workstream 1 — Base detection:**
For every script in the corpus, determine: (a) which base it leads into, and (b) what percentage of the script body precedes the merge point (Q1%). These are stored in `beat_evaluator/data/inventory.json` and synced to a Google Sheet. Detection is a prerequisite for all downstream extraction — you cannot cut a Q1 without knowing where it ends.

**Sub-workstream 2 — Beat extraction:**
For every winner and loser script in scope, extract the Q1 portion and break it into a 3-column beat table (what_happens / underlying_emotion / listener_state). Each beat table is stored as a JSON file in `beat_evaluator/data/beat_tables/`. Beat tables are the raw data for Phase 2 synthesis — they are the authoritative per-script source, not the pair-analysis prose in `beat_learnings.md`.

**Sub-workstream 3 — PS extraction:**
For every winner and loser script that used a PS variant (not a base-only script), extract the winning PS and break it into a move-by-move table capturing: move text, POV, emotional function, and listener state after each move. Each extraction is stored as a JSON file in `beat_evaluator/data/ps_extractions/`. PS extractions are the raw data for Phase 2 PS pattern synthesis.

**Why all three are needed:** Phase 2 synthesis agents need structured, per-script data at a consistent depth. A Phase 2 agent reading 20 beat tables and writing a winning template cannot work from prose pair analyses — it needs uniform JSON files. The three sub-workstreams build that uniform layer.

**Depth requirement:**
- Beat tables: minimum 6 beats per Q1; every distinct emotional shift gets its own beat; underlying_emotion must describe the internal state (not the action). A Q1 with fewer than 6 beats has been collapsed and must be re-extracted.
- PS extractions: every sentence or clause that produces a distinct listener-state shift is a separate move. A PS that is 3 sentences long typically has 3–5 moves. A PS that is 8 sentences long may have 4–6 moves (some sentences reinforce rather than shift).

**Entry format:** See `beat_evaluator/model/architecture.md` Section 5B data sources table — mandatory format spec for both beat tables and PS extractions. Read before building any extraction agent prompt.

---

## WHEN THE SHOW IS NEW

Before running any Phase 1B sub-workstream on a new IP, five things must be identified and documented:

**1. Base markers — the most important configuration item**
The detection system works by searching for specific text phrases that mark the boundary between custom Q1 content and fixed base content. For a new show, you must identify these phrases before writing any detection workflow.

For each base, identify:
- **Early markers:** phrases that appear at or near the START of the base content. These give the most accurate merge point position. Example: the very first line of the base's opening scene. Typically 1–3 phrases.
- **Any markers:** phrases that appear somewhere in the base body (not necessarily the opening). Used for base identification when early markers are ambiguous or absent. Typically 3–7 phrases.
- **POV variant markers:** if some scripts use third-person narration and others use first-person, the same scene will be worded differently in each POV. Identify both forms. These are Tier 2 detection — used when Tier 1 exact phrases fail.

How to find these: read 5–10 representative scripts that you know belong to each base. Find the earliest sentence that is verbatim base content (not custom Q1). That sentence's distinctive phrases are your early markers. For any markers, find phrases that appear later in the base but are unique to it (would not appear in any other base or in a custom Q1).

Do NOT begin base detection until you have at least 2 early markers and 3 any markers per base.

**2. Base structure — how many bases, which are in scope**
Determine: (a) how many distinct bases the new show has, (b) which ones are in scope for Phase 2 synthesis (the ones with enough winner/loser pairs to support pattern derivation), and (c) which should be detected but flagged as out-of-scope. Out-of-scope bases are still detected (so they can be filtered from analysis) but do not receive beat extraction or Phase 2 synthesis.

Recommendation: start with the 2–3 bases that have the most winner/loser scripts. Defer thin bases (fewer than 10 total scripts) until the high-volume bases are done.

**3. Script format — what the extraction tools assume**
The extraction tools make specific assumptions about script structure. For a new show, verify each:
- Does the script document have a clear divider between the setup/topsheet section and the story body? (TAB used "Script:" or "Base Script:" as this divider.) If not, the story body extraction step fails silently.
- Does the script document use sluglines (e.g., `[Interior — Kitchen]`)? If yes, strip them before running base detection or beat extraction — sluglines inflate character counts and can trigger false probe matches.
- Does the script have numbered PS variants (e.g., "PS 1:", "PS 2:")? If yes, the PS extraction tools can parse them by number. If the show uses a different labeling convention, update the regex in the extraction tools before running.
- What encoding does the Drive API return? (TAB scripts came back as UTF-8 from Google Drive's `read_file_content` — write the result to a temp file before processing, never assume in-memory encoding is clean.)

**4. Inventory schema — what metadata fields to track**
The inventory JSON needs these fields per script (show-agnostic):
```
code          — unique script identifier
name          — human-readable script name
length        — Short / Long (used to filter out short assets that cannot satisfy completion gates)
status        — extraction status: Pending / Done — Winner Pass / Done — Loser Pass / SKIP
base          — detected base identifier (or "unknown" / "TBD")
q1_pct        — Q1% as a float (or null if not detected)
performance_metric — CPI or equivalent (used to assign winner/loser)
spend         — total spend (used to assign confidence tier)
drive_link    — Google Drive URL for the script document
ps_status     — PS extraction status: N/A / Done — PS extracted / Base — no PS / Pending — data error
```

The Google Sheet mirrors this inventory. Set up both JSON and Sheet before running any detection workflow.

**5. PS number source — verify before using at scale**
Identify which column in the master CSV reliably identifies which PS variant was used for each script (the "winning" PS number — the one the ad actually ran). Verify this column against 5+ scripts where you independently know which PS was used. Confirm that the text found in the script document at that PS number matches what you expect.

TAB finding: the "Winning PS Primary Text" column in the CSV was confirmed wrong on multiple scripts. The only reliable source was the PS number column combined with reading the text directly from the script document. Never use a pre-populated PS text column without verification.

---

## 2. INPUT DATA: FORMAT AND HOW TO READ IT

**Data source:** `beat_evaluator/data/beat_tables/[SCRIPT_CODE].json` — one file per script.

**Beat table file structure:**
```json
{
  "code": "[script identifier]",
  "base": "[base identifier]",
  "type": "winner" | "loser",
  "q1_pct": [float],
  "ps_only": [boolean],
  "ps_frames": "[opening ~30 words / closing ~30 words, or 'Base — no PS']",
  "q1_boundary_text": "[last 20 words at Q1 cutoff]",
  "beat_count": [integer],
  "beat_table": [
    {
      "n": [beat number],
      "what_happens": "[story event]",
      "underlying_emotion": "[character internal state]",
      "listener_state": "[listener's cumulative emotional posture]"
    }
  ],
  "observations": "[any anomalies or notes from the extraction agent]"
}
```

**PS extraction file structure:**
```json
{
  "code": "[script identifier]",
  "ps_number": "[PS variant used]",
  "full_ps_text": "[verbatim complete PS text]",
  "move_count": [integer],
  "moves": [
    {
      "n": [move number],
      "text": "[verbatim PS text for this move]",
      "pov": "[character POV for this move]",
      "emotional_function": "[what this move does emotionally]",
      "listener_state_after": "[listener posture after this move]"
    }
  ]
}
```

**How to group files for synthesis:**

Group by `base` field in the file. Within each base, separate into `"type": "winner"` and `"type": "loser"` groups. Do not mix winner and loser files when synthesizing winning templates — the templates derive from winner files only.

For clustering within winner files: read `listener_state` at the final beat (merge state) across all files in the group. Files that produce the same merge state cluster together. Files that produce a different merge state represent a distinct template or variant.

**How to identify stage boundaries within a beat table:**

Read `listener_state` beat by beat. Identify:
- Where the listener transitions from neutral/observing to first question accumulation → this is the Opening stage end
- Where the highest-stakes signal is delivered (the beat that produces the sharpest listener forward-lean) → this is the Midpoint stage end
- The final beat before the merge → this IS the pre-merge exit state

Do not use fixed beat numbers as stage boundaries. Use the listener_state transitions.

---

## 3. METHODOLOGY THAT WORKED

### 3A. Detection before extraction — always run in this order

Base detection must complete for a script before beat extraction runs on it. Beat extraction requires knowing the Q1% to cut the text correctly. Running extraction without confirmed Q1% produces wrong or zero-content beat tables.

Winner extraction ran before loser extraction. This is not required but is recommended: winners are the primary evidence base for Phase 2 synthesis; having winners extracted and quality-verified first allows a quality check before committing to the larger loser extraction run.

### 3B. Detection tier system

Detection uses three tiers in escalating order. Stop at the first tier that succeeds:

**Tier 1 — Exact phrase probe:** Search the lowercase story body for each exact phrase in the base's `early` probe list. If found, record the character position and compute Q1%. High confidence.

**Tier 2 — POV variant probe:** If Tier 1 fails, search for `pov_variant` phrases — third-person reworks of the same base-specific events. Lower confidence than Tier 1 but still keyword-based.

**Tier 3 — Boundary scan / manual:** If both Tier 1 and 2 fail, or if the detected Q1% is implausible (above 50%): read a window of text around the declared Q1% boundary. Ask: where does custom-written content end and verbatim base content begin? This requires judgment and produces a manually verified result.

**Tier 0 — Manual override:** Highest priority. Any script where the correct merge point is known from pair analysis or user confirmation goes in a manual overrides file. Detection for those scripts reads the override file first, bypassing all automated tiers.

**Validated tool-call caps:** 10 tool calls per detection agent (not 20). Detection agents have a simpler task than extraction agents — they only need to fetch the script and run the Python detection script. Capping at 10 prevents runaway agents on hard cases. If not resolved in 10 calls, return `success=false` with error message.

### 3C. Workflow structure — parallel agents, but use the engine's concurrency cap

**Critical finding:** Do NOT launch large numbers of agents with an explicit rate-limiting loop. Instead, put all agents into a single `parallel()` call and let the Workflow engine's built-in concurrency cap throttle them automatically.

The engine runs approximately 10 concurrent agents at any time, then queues the rest. This eliminates Drive API rate-limiting without requiring manual batching. The full 199-script detection run (all in one `parallel()` call) completed in ~20 minutes with 0 errors using this approach.

**Contrast with failed approach:** Launching 16+ agents simultaneously in an uncontrolled way caused Drive API throttling — only ~5 succeeded, the rest failed silently. Sequential batches of 5 (first attempted fix) worked but were slow. The single `parallel()` call solution replaced both.

**For beat extraction specifically:** 20 tool-call cap per agent (not 10). Extraction requires more steps — fetch script, parse, find Q1 boundary, read Q1 twice, build table, save file, update inventory. 20 is validated as sufficient for median cases (actual usage: median ~6, max 16 across 200 agents). Without a cap, one hard case can block indefinitely.

### 3D. Two-phase workflow structure: extract then update inventory

Each extraction workflow runs in two phases:
1. All extraction agents run in parallel. Each agent: fetches the script → builds the beat table or PS extraction → saves to `beat_tables/` or `ps_extractions/` directory → returns a structured result.
2. A single update agent runs sequentially after all extraction agents finish. It reads inventory.json, updates the status fields for all scripts that succeeded, and re-uploads the Google Sheet.

Do NOT have extraction agents update inventory.json directly in parallel — concurrent writes to the same JSON file produce corruption. One update agent after all extractions is the safe pattern.

### 3E. Verification after every workflow

After every workflow completes, display the full output for 2 scripts — one from each group if the workflow had phases. This is mandatory (architecture.md Locked Decision 13). The user reviews these to confirm quality before results are treated as done. A workflow that "succeeded" with 0 errors but produced structurally empty beat tables (e.g., all `underlying_emotion` fields reading as generic action descriptions) would be caught here.

Also run a beat table count cross-check:
- Count files in `beat_tables/`
- Count "Done" entries in inventory.json
- The two counts must match. Any mismatch is an anomaly requiring investigation.

### 3F. Scripts with Q1% > 50% — boundary scan required

Scripts where detect_bases.py returns Q1% above 50% require manual verification. This threshold is not a reliable signal in itself — the issue is that probe-based detection is unreliable when writers deliberately echo base-language phrases inside their custom Q1. The actual merge point may be at a much lower character position.

For these scripts: use the boundary scan approach — read a ±10% window of text around the declared Q1% position and find where writer-invented content ends and verbatim base content begins. Record the correct position in the manual overrides file.

Do not run beat extraction on these scripts using the uncorrected Q1%. It will extract the wrong text window.

### 3G. Pre-workflow 7-point checklist (mandatory before every workflow launch)

Before launching any workflow, show the user all 7 points for that specific workflow (architecture.md Locked Decision 12):
1. Exact scope — which scripts, how many, exclusions
2. Agent structure — total agents, concurrency cap, tool-call cap per agent, behavior at cap
3. What each agent does step by step — what is pre-computed vs. fetched, what is written and where
4. Failure handling — whether failed agents block others, what state is left, how failures surface
5. Update/upload trigger — when inventory.json and Sheet are updated, what happens if workflow crashes mid-phase
6. Verification plan — file count check, how many scripts to spot-check and which
7. What can go wrong — known failure modes and what manual follow-up looks like

Do NOT launch the workflow until the user gives explicit go-ahead after seeing these 7 points.

---

## 4. CONFIRMED FAILURE MODES (AND FIXES)

---

### Failure: Drive API rate-limiting from simultaneous agent launches

**What happened:** Launching 16+ agents simultaneously (without the Workflow engine managing concurrency) caused the Google Drive API to throttle connections. Only ~5 agents succeeded; the rest failed silently or returned empty results.

**Root cause:** Direct parallel launches without a concurrency cap exceeded the Drive API's rate limit. Agents that failed silently produced no error output — the failure was invisible until inventory counts showed fewer results than expected.

**Fix:** Put all agents into a single `parallel()` call within the Workflow framework. The engine's built-in concurrency cap (~10 agents at a time) handles throttling automatically. This approach ran 199 agents successfully in ~20 minutes.

**Signal to watch for:** Drive fetch success rate below 90% in any batch. Any agent that returns an error code matching Drive API rate limit errors ("429", "quota exceeded", "rateLimitExceeded").

---

### Failure: Probe false-positive for high-Q1% scripts

**What happened:** detect_bases.py returned Q1% values above 50% for scripts where the writer had deliberately echoed base-language phrases inside the custom Q1. The detector latched on to the internal echo rather than the actual handover to base content.

**Root cause:** Tier 1 and Tier 2 probes are keyword-based. A writer who echoes a base-specific phrase inside their custom Q1 body will trigger a false positive — the probe fires at the first occurrence of the phrase wherever it appears, even if that occurrence is inside the writer's own content rather than at the actual base handover. The probe fires at the internal echo, not the true merge point.

**Fix:** Scripts with detected Q1% above 50% are flagged as requiring manual verification. Boundary scan approach: read a window of text centered on the declared Q1% position and identify the actual transition from writer-invented to verbatim-base content. Record the corrected value in a manual overrides file. Detection agents are instructed to return `success=false` with `error="merge_point_not_found_within_tool_limit — needs manual review"` if they cannot resolve within their tool-call cap.

**Signal to watch for:** Any Q1% above 50% for a base that typically produces Q1 values well below 50%. Any script where the "merge scene" text reported by the detection agent reads like writer-invented content rather than recognizable base opening material.

---

### Failure: Beat extraction agent absorbed the probe phrase as part of Q1

**What happened:** One script's Q1 boundary could not be found by Tier 1 or Tier 2 probes because the writer had rewritten the base's opening scene in their own words throughout the Q1. The probe phrases appeared nowhere in the text. The standard detection tool found no match.

**Root cause:** The script's writer extensively rewrote the base's opening scene within their Q1 body, using first-person narration that closely paraphrased the base's third-person probe phrases. Neither exact-match nor POV-variant probes could find the boundary.

**Fix:** Manual merge point confirmation from the user, then a targeted retry workflow using the verbatim merge text as an explicit parameter (not a probe phrase search). The retry workflow's agent prompt included: "The merge point is at this exact text: [verbatim 10-word string from the actual merge scene]. Find this text in the body and cut at that position."

**Signal to watch for:** Any script where detection fails or returns implausible results despite appearing to be clearly in scope for a known base. If both Tier 1 and Tier 2 fail and the script's base has been confirmed by other means, escalate to manual merge text confirmation.

---

### Failure: Workflow agent args arriving as stringified JSON

**What happened:** In a loser PS extraction workflow, the agent received its `args` parameter as a stringified JSON string (`"{\"code\":\"SCRIPT_CODE\",\"ps_number\":\"PS 1\",...}"`) instead of a parsed object. The agent could not access individual fields from the args.

**Root cause:** A mismatch between how the workflow serialized the agent arguments and how the agent framework deserializes them. The args were double-encoded in some configurations.

**Fix:** Add a defensive parse guard at the start of every workflow agent prompt that uses structured args:
```javascript
const params = typeof args === 'string' ? JSON.parse(args) : args;
```
Use `params.field` instead of `args.field` throughout the agent. Include this guard in all future workflow agent prompts as a standard precaution.

**Signal to watch for:** Any agent that returns `undefined` or `null` for fields that should have values, when the workflow is confirmed to be passing those fields. Any error that looks like "cannot read property X of undefined" on an args access.

---

### Failure: PS data source returning wrong PS variant

**What happened:** The "Winning PS Primary Text" column in the master CSV was confirmed wrong on multiple scripts. Pair analysis initially used this column to identify which PS text to analyze, producing incorrect frame classifications.

**Root cause:** The pre-populated PS text column was not maintained reliably in the master CSV. It contained misattributed text, stale text from earlier versions, or text from different scripts.

**Fix (permanent):** Always use the PS number column (identifying WHICH numbered PS variant was used) and read the full PS text directly from that numbered block in the script document. Never use the pre-populated PS text column. For bulk extraction workflows, the agent prompt must include: "Find the PS block labeled 'PS [N]:' in the document. Read the COMPLETE text from that label to the next PS label or to 'Script:' — whichever comes first."

**Signal to watch for:** A PS text in an extraction that cannot be found verbatim in the script document when searched. Any extraction where the agent did not cite which document section it read the PS from.

---

### Failure: CSV row error producing wrong PS number

**What happened:** One script's master CSV entry listed a PS number that did not exist in the document. The document had PS 1, PS 2, PS 3; the CSV said "PS 9". The PS extraction agent was given the wrong number.

**Root cause:** A typo or row-shift error in the CSV data entry. The correct PS was PS 3 (confirmed by matching the document's text against the CSV's description field).

**Fix:** After bulk PS extraction, spot-check 5–10% of extractions by opening the script document and verifying that the extracted PS text appears at the labeled PS number. Any mismatch means either the CSV PS number is wrong or the document has been edited since the CSV was populated. Flag as a data error and investigate before using in analysis. Mark `ps_status: "Pending — data error"` in inventory for affected scripts.

**Signal to watch for:** An extraction agent that successfully returns a PS text but the returned text does not match any PS block in the document. Any extraction where `ps_number` is unusually high (e.g., "PS 9" when the document typically has PS 1–3).

---

### Failure: PS-only scripts treated as having a Q1 arc

**What happened:** Scripts with Q1% below 5% were processed by beat extraction agents that attempted to find story beats in the Q1 text window. The window contained only PS text (no story content). The agents returned structurally empty tables or filled them with PS content treated as story beats.

**Root cause:** When Q1% is below ~5%, the Q1 "body" is essentially the PS and the opening words of the base script — there is no original story content to extract beats from. The extraction prompt did not differentiate this case.

**Fix:** For scripts with Q1% below 5%: set `"ps_only": true` in the beat table JSON. Do not extract story beats. Instead, extract the PS as the arc. The beat table should analyze the PS moves in the same 3-column format: what the PS does in each move / the emotional frame it establishes / the listener state it installs. PS analysis replaces beat extraction for these scripts.

**Signal to watch for:** Any script where Q1% is below 5% — check that the extraction agent used the PS-only path. Any beat table where `beat_count` is 0 or 1 (story content too thin to extract meaningful beats).

---

## 5. REUSABLE AGENT PROMPT PATTERNS

### Pattern A: Base detection agent (single script)

```
TASK: Detect the narrative base and Q1% for script [SCRIPT_ID].
TOOL CALL LIMIT: 10. If not resolved within 10 tool calls, return
  {code: "[SCRIPT_ID]", base: "error", q1_pct: null, error: "exceeded_tool_call_limit"}.

STEP 1: Fetch the script from Google Drive.
  Use mcp__claude_ai_Google_Drive__read_file_content with file_id: [FILE_ID]
  Write the returned fileContent to [TEMP_PATH]/[SCRIPT_ID].txt

STEP 2: Run the detection tool.
  Bash: python3 [PROJECT_PATH]/beat_evaluator/tools/detect_script.py < [TEMP_PATH]/[SCRIPT_ID].txt
  Parse the JSON output.

STEP 3: Return structured result.
  {code: "[SCRIPT_ID]", base: "[detected_base]", q1_pct: [float or null]}
  If drive fetch or detection errors: {code: "[SCRIPT_ID]", base: "error", q1_pct: null}
```

### Pattern B: Beat extraction agent (single script)

```
TASK: Extract the Q1 beat table for script [SCRIPT_ID].
TOOL CALL LIMIT: 20. If not complete in 20 tool calls, return
  {code: "[SCRIPT_ID]", success: false, error: "exceeded_tool_call_limit"}.

STEP 1: Fetch from Google Drive.
  mcp__claude_ai_Google_Drive__read_file_content with file_id: [FILE_ID]

STEP 2: Prepare body.
  Find the line "Script:" or "Base Script:" — everything after is the story body.
  Strip sluglines (lines starting with [Interior, [Exterior, [EXT, [INT).
  [If PS variant is not "Base"]: find PS block labeled "[PS_NUMBER]:" — read its complete text.

STEP 3: Find Q1 boundary.
  Total body length = len(stripped body).
  Q1 boundary position = round([Q1_PCT] / 100 * total_body_length).
  Q1 text = story body from position 0 to boundary position.
  [If Q1_PCT < 5, set ps_only=true and use PS text as the arc instead.]

STEP 4: Build beat table.
  Read the Q1 text TWICE before building the table.
  Required columns: what_happens, underlying_emotion, listener_state
  Quality requirements:
    - underlying_emotion must describe internal state, not action. "shame weaponized as compliance" passes; "she feels bad" fails.
    - listener_state must be specific: "lean-in curiosity — will she fight back?" passes; "listener is interested" fails.
    - Minimum 6 beats. If fewer, reread and split compressed beats.
    - Every distinct emotional shift gets its own beat row.

STEP 5: Save to disk.
  Write beat_evaluator/data/beat_tables/[SCRIPT_ID].json with fields:
    code, base, type (winner/loser), q1_pct, ps_only, ps_frames, q1_boundary_text,
    beat_count, beat_table (array), observations

STEP 6: Return result.
  {code: "[SCRIPT_ID]", success: true, beat_count: [N], error: null}

FINAL QUALITY CHECK:
  Before returning, re-read every underlying_emotion field. Any field that describes an
  action (not an internal state) must be rewritten. Do not skip this check.
```

### Pattern C: PS extraction agent (single script)

```
TASK: Extract the winning PS move table for script [SCRIPT_ID].
TOOL CALL LIMIT: 20. If not complete in 20 tool calls, return
  {code: "[SCRIPT_ID]", success: false, error: "exceeded_tool_call_limit"}.

PS NUMBER: [PS_NUMBER] (from column AN in master CSV — not from any text column)

STEP 1: Fetch from Google Drive.
  mcp__claude_ai_Google_Drive__read_file_content with file_id: [FILE_ID]

STEP 2: Read the PS text.
  If PS_NUMBER is "Base" or blank: this script has no PS — mark base_only=true and return.
  Otherwise: find the section labeled "[PS_NUMBER]:" or "PS [N]:" in the document.
  Read the COMPLETE text from that label to the next PS label or to "Script:" — stop there.
  Do not stop at the first sentence. The full PS may span multiple paragraphs.

STEP 3: Break into moves.
  A "move" is any clause or sentence that produces a distinct shift in listener state.
  For each move: record verbatim text, POV (whose perspective), emotional function
  (what the move does — e.g. "establishes mechanism," "declares baseline," "plants irony"),
  and listener_state_after (emotional posture after this move).

STEP 4: Save to disk.
  Write beat_evaluator/data/ps_extractions/[SCRIPT_ID].json with fields:
    code, ps_number, full_ps_text (verbatim complete), move_count, moves (array)

STEP 5: Return result.
  {code: "[SCRIPT_ID]", success: true, move_count: [N]}

DEFENSIVE ARGS PARSE (add at top of agent):
  const params = typeof args === 'string' ? JSON.parse(args) : args;
  Use params.field_name throughout, not args.field_name.
```

### Pattern D: Inventory update agent (single sequential agent after all extractions)

```
TASK: Update inventory.json and re-upload to the Google Sheet.

RESULTS TO INCORPORATE:
[paste structured results from extraction agents here]

STEP 1: Read beat_evaluator/data/inventory.json
STEP 2: For each result where success=true: find the matching row by "code" field.
  Set row.status = "[appropriate status string]"
  Set row.beat_count = result.beat_count (if applicable)
STEP 3: Write the updated inventory.json
STEP 4: Run: python3 beat_evaluator/tools/upload_inventory.py
  Confirm the upload completed successfully.
STEP 5: Run the beat table count cross-check:
  Count files in beat_evaluator/data/beat_tables/ (or ps_extractions/).
  Count "Done" rows in inventory.json.
  Report any mismatch.
```

---

## 6. TRANSLATION TO NEXT WORKSTREAM

**What this workstream established that Phase 2 synthesis depends on:**

The 128 beat tables in `beat_evaluator/data/beat_tables/` and 114 PS extractions in `beat_evaluator/data/ps_extractions/` are the RAW DATA for Phase 2. Phase 2 agents read these JSON files directly — not from `beat_learnings.md` (pair-comparison prose) or from any summary document.

The data source hierarchy is strict:
- Beat tables: read from `beat_evaluator/data/beat_tables/[CODE].json`
- PS extractions: read from `beat_evaluator/data/ps_extractions/[CODE].json`
- Inventory (base, status, q1_pct, CPI, spend): read from `beat_evaluator/data/inventory.json`
- PS number (which variant won): read from master CSV column AN only
- Merge entry point prose (for merge target synthesis): read from `beat_evaluator/data/script_cache/[CODE].txt` at the q1_pct boundary
- Manual overrides for known wrong merge points: check `merge_detection_overrides.md` BEFORE using inventory.json q1_pct

**Key differences in Phase 2:**
- Phase 2 agents synthesize across multiple scripts simultaneously (10–20 scripts per agent, grouped by base). They must read multiple JSON files in one task.
- The 20 tool-call cap still applies. With 10–20 script reads per agent, each read must be targeted — read specific fields, not entire files. Use structured JSON queries where possible.
- Phase 2 output is formatted template entries (with CHARACTER ARC + LISTENER ARC per stage), not prose learnings. The Phase 2 format spec is in `architecture.md` Section 5B — read it before writing any synthesis agent prompt.

**What Phase 2 should read from this retrospective:**
Section 3C (parallel agent structure with engine concurrency cap) and Section 4 (confirmed failure modes) transfer directly. Failure modes most likely to recur in Phase 2: stringified JSON args (Pattern C guard is mandatory), inventory update parallelism (one update agent, never parallel writes), and depth-quality checks (re-read underlying_emotion column before finalizing any synthesis output).

---

## 7. CURRENT STATE AT WORKSTREAM CLOSE

| File | Status |
|---|---|
| `beat_evaluator/data/beat_tables/` | COMPLETE — 128 files (62 winners, 66 losers). 0 count mismatches at close. |
| `beat_evaluator/data/ps_extractions/` | COMPLETE — 114 files (53 winners + 9 base + 60 losers + 4 base + 1 data error). |
| `beat_evaluator/data/inventory.json` | SYNCED — 128 Done, 284 Pending, 173 SKIP. All status fields current. |
| `beat_evaluator/tools/detect_script.py` | Stable — in use for Tier 1/2 detection. |
| `beat_evaluator/tools/detect_bases.py` | Stable — probe phrases and tier logic documented. |
| `beat_evaluator/tools/upload_inventory.py` | Working — uploads 585-row inventory to Google Sheet. |
| `beat_evaluator/model/architecture.md` | Updated — Phase 2 active, Locked Decisions 1–17 current. |
| `data/CHANGELOG.md` | Updated — all session entries written through 2026-07-29. |
