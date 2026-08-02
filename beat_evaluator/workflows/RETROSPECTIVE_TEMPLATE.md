# [WORKSTREAM ID] — Workflow Retrospective

**Rule:** This file follows the WORKFLOW RETROSPECTIVE RULE (CLAUDE.md, 2026-07-31).
**Workstream:** [e.g. 5B-3]
**Status at close:** COMPLETE. Output: `[output file path]`, [N] lines.
**Sessions:** [date(s)]

---

## PIPELINE-ONLY GATE — READ BEFORE WRITING THIS FILE

**Before filling in this template, answer this question:**

> Does this workstream's output file get read DIRECTLY by a Phase 2 synthesis workflow or by the tool itself?

- **YES** → proceed. This workstream is part of the tool-building pipeline.
- **NO** → do NOT create this file. If the workstream was exploratory, informed a decision, or produced prose that no downstream workflow reads as data, it does not get a retrospective. Delete this file and do not commit it.

**Precedent:** Pair analysis (beat_learnings.md) was correctly excluded — no Phase 2 synthesis agent reads beat_learnings.md. All Phase 2 agents read beat table JSON files directly. The pair analysis retrospective was written and then deleted as noise.

---

## WHAT THIS FILE CONTAINS — AND WHAT IT DOES NOT

**Contains:**
- The final working approach only — not the iterative path to get there
- Confirmed failure modes that were hit and fixed — so future sessions don't repeat them
- Reusable agent prompt patterns — generalized, no show-specific content
- Data format and methodology — applicable to any show using the same pipeline

**Does not contain:**
- Abandoned approaches that were tried and dropped before the working solution was found
- Show-specific content (character names, script codes, template names from the specific IP)
- Interim iterations, quality pass details, or version history
- Anything that would not transfer to a different show using the same beat-extraction pipeline

**Why:** This retrospective exists so a future session working on a different IP can replicate this workstream without reinventing the methodology. Every sentence should pass the test: "does this apply equally to Show X?"

---

## 1. WHAT THIS WORKSTREAM PRODUCES

**Output:** [Name the output file and what it is used for by the tool]

**Why it is needed:** [What the tool cannot do without this workstream's output — in terms of the evaluation/generation task, not the specific show]

**Depth requirement:** [What makes an entry in this output file usable vs. useless — the minimum depth standard and why]

**Entry format:** See `architecture.md` Section [5B-X] — mandatory format spec. Read before writing any synthesis agent prompt. Do not summarize the format here; reference the authoritative spec.

---

## 2. INPUT DATA: FORMAT AND HOW TO READ IT

**Data source:** `[data directory]/[file pattern]` — one file per [unit, e.g. script/episode/pair]

**File structure:**
```json
{
  "id": "[unique identifier]",
  "group": "[base/category field]",
  "boundary_marker": "[the last line of the Q1 or equivalent boundary]",
  "unit_count": [N],
  "units": [...]
}
```

**Each unit:**
```json
{
  "n": [beat number],
  "what_happens": "[story event]",
  "underlying_emotion": "[character internal state]",
  "listener_state": "[what the listener is experiencing and holding]"
}
```

**What each column tells you:**

| Column | Content | How to use in synthesis |
|---|---|---|
| `what_happens` | The story event | Identifies beat TYPE — what structural role this beat plays |
| `underlying_emotion` | Character's feeling in this beat | Track CHARACTER ARC evolution beat by beat |
| `listener_state` | What listener is experiencing | Track LISTENER ARC — forward-lean, question accumulation, irony type |
| `boundary_marker` | Last line before merge/transition | Primary evidence for arrival state — most important field for failure analysis |

**How to group files for synthesis:**

[Describe the grouping logic WITHOUT show-specific labels. E.g.:]
- Group by `group` field in the file (base/category)
- Within each group, cluster by: [what to look for in `what_happens` beats 1-3 to assign to a cluster — e.g. "opening device", "break point type"]
- Clusters are not pre-labeled — you find them by reading [column] across all files and identifying which files share a distinctive pattern

**How to identify stage boundaries within a file:**

[Describe proportional or marker-based stage splitting. E.g.:]
- Opening: beats 1 through [N] (approximately [X]% of total beats) — ends when [what defines the stage end]
- Midpoint: beats [N+1] through [M] — ends when [what defines the stage end]
- Pre-merge: final [K] beats before `boundary_marker` — starts when [what defines the stage start]

---

## 3. METHODOLOGY THAT WORKED

### 3A. Grouping approach

[How to group the input files before reading them in depth. The grouping logic — what signals in the data indicate which group a file belongs to. Show-agnostic description.]

**Key principle:** Group BEFORE reading deeply. Do not read all files sequentially and try to find patterns at the end — group first by [signal], then read each group's files for depth.

### 3B. Synthesizing ARC fields from groups (not from individual files)

**What goes in an ARC field:** The INVARIANT across all files in the group — what is the SAME in `listener_state` at each stage boundary across all members of this cluster.

**What goes in an Illustrative Path:** The VARIANT — how different files in the group produce the same invariant state through different specific beat patterns.

**Method:**
1. Read `[column]` for all files in the group at each stage boundary
2. Ask: what is the same? What varies?
3. ARC field = the invariant
4. Illustrative Path = the variant, named by what it DOES to the listener (not what happens in the story), with the specific files that use it

### 3C. Workflow structure

**Sequential agents, never parallel:** All agents editing the same output file must run sequentially. Parallel agents on the same file cause old_string mismatches that silently corrupt edits.

**One bounded task per agent:** Each agent is responsible for one template section, one stage, or one cluster — not "expand everything in template X." Bounded tasks stay within the 20 tool call cap.

**Two-pass approach:**
- Pass 1 (synthesis agent): establish correct structure and content at any depth
- Pass 2 (quality agent): deepen thin fields using source data. More reliable than asking one agent to do both at once

**Depth audit before declaring workstream complete:** Run a sentence-count or word-count scan per section after the first write pass. A section that exists but is 1-2 sentences is effectively absent — it cannot support a tool decision. Do not declare complete based on section presence alone.

### 3D. The depth standard pattern

Every agent that needs to expand existing content is told: "read lines [X-Y] first — that is the quality benchmark, match this depth." This prevents agents from inventing a new depth level. They match existing deep content.

---

## 4. CONFIRMED FAILURE MODES (AND FIXES)

These are failures that were hit during this workstream and fixed. They are recorded here so future sessions do not repeat them.

**FORMAT:** Each entry = what failed → root cause → fix. Only confirmed failures — not theoretical risks.

---

### Failure: [Short name]

**What happened:** [One sentence describing the symptom]

**Root cause:** [What specific behavior caused it — e.g. "agent read a summary instead of the source file", "old_string was stale because file was modified earlier in the same workflow run"]

**Fix:** [The specific change to the agent prompt or workflow structure that prevented recurrence]

**Signal to watch for:** [How to detect this failure early in future workstreams]

---

### Failure: old_string mismatch on large files

**What happened:** An Edit call failed because the text it was searching for had already been modified earlier in the same workflow run, or because the agent read the lines too many steps before making the edit.

**Root cause:** Agent read the target lines in step 2 of 7, then made the edit in step 7. The file changed between those steps (from earlier agents in the same sequential workflow), making the old_string stale.

**Fix:** Add explicit instruction: "Read lines [range] immediately before making the Edit call — not earlier in the task." The pattern "Read → Edit → Verify" must be three consecutive steps, not separated.

**Signal to watch for:** Any agent in a sequential workflow that reads file content in an early step and uses that content as old_string in a later step.

---

### Failure: Invented content not grounded in source data

**What happened:** Agent wrote [synthesis content / paths / descriptions] that were plausible but not traceable to specific source files.

**Root cause:** Agent was asked to write first, then verify. Or agent read a summary document instead of the raw source files.

**Fix:** "Read source data files FIRST, before writing" is a mandatory instruction in every synthesis agent prompt. Source data = `[data directory]/*.json`, not any summary, synthesis document, or intermediate output.

**Signal to watch for:** Any output that lacks a specific file identifier (e.g. script code, episode ID) for every claim made.

---

### Failure: Cross-reference character-action errors

**What happened:** An agent writing about [Entry A] referenced [Entry B] in passing and got a character's name or action wrong in that cross-reference.

**Root cause:** The agent was focused on Entry A and reconstructed the Entry B reference from memory/summary rather than from source text.

**Fix (mandatory in all synthesis agents):** Include verbatim source text for every scene the agent will reference, even if that scene is not the primary topic. Add this instruction verbatim to every synthesis agent prompt:
```
FINAL AUDIT (mandatory before returning output):
Re-read your complete output. For every sentence of the form "[Actor] did/said/felt [X]",
confirm that pairing against the verbatim source text provided in this prompt.
Correct any actor-action pairing you cannot directly verify before returning.
```

**Signal to watch for:** Any agent that must reference more than one scene in a single entry.

---

## 5. REUSABLE AGENT PROMPT PATTERNS

These are generalized prompt structures that worked. Replace `[placeholders]` with workstream-specific values.

### Pattern A: Content synthesis agent (write from source data)

```
TASK: [Specific, bounded task — one cluster/template, one section type]
OUTPUT FILE: [exact path]
TOOL CAP: 20. If not done within 20 tool calls, stop and report what's done.

SOURCE RULE: Every claim traces to a specific [file identifier] from the source data.
Read source data FIRST before writing. No invented content.

STEP 1: Read the depth standard
Read lines [X-Y]. These are [existing exemplar entries] — the quality benchmark.
Match this depth. Do not match this content — match this depth level.

STEP 2: Read current content in target section
Read lines [A-B]. Note exactly what is already there. Do NOT duplicate.

STEP 3: Read source data files
- [data_dir/file1.json] — look for [what to look for]
- [data_dir/file2.json] — look for [what to look for]

STEP 4: Write the new content
Requirements: [3-5 sentences each / specific field structure / RCPI-equivalent IDs]
For [field type] fields: [what it must contain]

STEP 5: Edit the output file
Read lines [range] to get the exact current text for old_string. Make one Edit call.

STEP 6: Verify
Read lines [range] to confirm the edit succeeded.

FINAL AUDIT:
Re-read your output. For every sentence of the form "[Actor] did/said/felt [X]",
confirm that pairing against the source text provided. Correct before returning.
```

### Pattern B: Clustering agent (group files by failure/pattern type)

```
TASK: Read [N] source files and assign each to a cluster. Return a structured result.
TOOL CAP: 20. Return what's completed if cap is reached, with remaining file list.

SOURCE RULE: Every cluster assignment traces to a specific beat number and column.
Do not assign based on summary — cite the specific beat.

FILES TO ANALYZE: [list with identifiers and key metadata]

HOW TO FIND THE [BREAK POINT / PATTERN]:
1. Read [column] column beat by beat
2. Find where listener shifts from [active state] to [passive state]
3. That beat's [column] is the [break/pattern] point
4. Read [boundary field] to confirm arrival state

CLUSTER HYPOTHESES:
Use these as starting hypotheses — assign to one, or propose a new one:
- [cluster name 1]: [brief description]
- [cluster name 2]: [brief description]
[add from architecture.md Phase 1 observations or prior retrospective]

RETURN FORMAT:
{
  "assignments": [
    {"id": "[file id]", "cluster": "[name]", "break_beat": [N], "confidence": "high/medium/low",
     "evidence": "[beat N, column: exact text that supports the assignment]"}
  ],
  "new_clusters_proposed": [],
  "files_not_completed": []
}
```

### Pattern C: Quality / depth expansion agent

```
TASK: Expand [N] thin fields in [section] to [depth standard] depth.
OUTPUT FILE: [path]. TOOL CAP: 20.

THIN FIELDS TO EXPAND (exact current text provided for old_string):

Field 1 — [name] (approximately line [N]):
"[exact current text]"
→ Needs: [X]-[Y] sentences. [What it must include — e.g. per-variant specificity, source references]

Field 2 — [name]: ...

DEPTH STANDARD: Read lines [X-Y]. This is [exemplar]. Match this depth.

DO NOT modify [what to leave alone].

STEP 1: Read depth standard — lines [X-Y].
STEP 2: Read current thin fields — lines [A-B].
STEP 3: Read source data — [paths]. Focus on [what to look for].
STEP 4: Write [N] expanded replacements.
STEP 5: Make [N] Edit calls — read exact old_string immediately before each edit.
STEP 6: Read lines [range] to verify all edits.

FINAL AUDIT: [standard text from above]
```

---

## 6. TRANSLATION TO NEXT WORKSTREAM

**What this workstream established that the next one depends on:**
[What the next workstream's agents can read from this workstream's output as context — and what they must NOT use as source data (use raw files only)]

**Key differences in the next workstream:**
[What changes in the data reading approach, clustering logic, or agent structure]

**Specific failure modes this workstream's output helps prevent in the next:**
[E.g. "knowing the confirmed winning cluster structures means the failure signature clustering agent has validated hypotheses to start from, reducing invented clusters"]

**What the next workstream should read from this retrospective:**
[Which sections are most relevant — e.g. "Section 4 (failure modes) and Section 5 (agent prompt patterns) transfer directly; Section 2 (data format) is the same; Section 3B (synthesis methodology) needs [these adjustments]"]

---

## 7. CURRENT STATE AT WORKSTREAM CLOSE

| File | Status |
|---|---|
| `[output file]` | COMPLETE — [N] lines |
| `[next workstream's workflow script]` | [exists / does not exist yet] |
| `architecture.md` | Updated — [workstream] marked locked in Locked Decisions |
| `CHANGELOG.md` | Updated — session entry written |
