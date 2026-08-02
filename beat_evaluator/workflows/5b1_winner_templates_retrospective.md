# 5B-1 Winner Templates — Workflow Retrospective

**Workstream:** 5B-1 (Winning Q1 pattern library → `winner_templates.md`)
**Status at close:** COMPLETE. File: `beat_evaluator/model/winner_templates.md`, 2110 lines.
**Sessions:** 2026-07-30, 2026-07-30b, 2026-07-30c
**This document:** Full execution record — what we wanted, how we got there, where it broke, and the methodology for reading beat table data to build synthesis documents. Written as a reference for 5B-3 (failure signatures) and any future Phase 2 workstream.

---

## 1. WHAT 5B-1 WANTED TO ACHIEVE

**Output target:** `beat_evaluator/model/winner_templates.md` — a reference library the Beat Evaluator tool reads when checking whether a writer's Q1 arc matches a winning pattern.

**What the file had to do:**
1. Define every winning Q1 template (named, grouped by base: ROF / FITP)
2. For each template: describe the CHARACTER ARC and LISTENER ARC at each Q1 stage boundary (Opening Entry/Progression/Exit → Midpoint Entry/Progression/Exit → Pre-merge Entry/Progression/Exit)
3. Make the ARC fields specific enough that the tool can check "did this arc arrive at the required state?" without human judgment
4. Show Illustrative Paths: actual beat patterns from real winner scripts that commonly produce the required state (not requirements — examples)
5. Show What Breaks: wrong moves that look structurally correct but produce the wrong state at each stage
6. Include the psychological mechanism: WHY this arc creates forward-lean urgency

**The depth requirement was non-negotiable.** A template entry that says "Talia builds anticipation" is useless to the evaluator. The entry had to say "the listener exits Opening holding the specific irony: Talia's prayer has been answered, but the answer is a man whose current character could not less resemble what she prayed for — and the listener knows this while she does not." That specificity is what allows the tool to make a real pass/fail call.

**Full entry format spec:** See `architecture.md` Section 5B-1. Every field in that format is mandatory. The format was locked before any synthesis agent was written.

---

## 2. THE DATA: HOW BEAT TABLES ARE STRUCTURED

Every winner beat table is a JSON file at `beat_evaluator/data/beat_tables/RCPIXXXX.json`.

**Top-level fields:**
```json
{
  "script_code": "RCPI3213",
  "base": "rof",
  "q1_pct": 6.9,
  "winning_ps": "1",
  "ps_full_text": "The dead are whispering your name...",
  "ps_only": false,
  "q1_boundary_text": "her chest, as though the stone itself were humming...",
  "beat_count": 11,
  "beats": [...]
}
```

**Each beat:**
```json
{
  "n": 1,
  "what_happens": "Princess Marcy backhands Talia...",
  "underlying_emotion": "Humiliation and dull, habituated pain...",
  "listener_state": "Shock at the sudden violence, immediate protective sympathy..."
}
```

**The three columns and what they tell you:**

| Column | What it contains | How to use in synthesis |
|---|---|---|
| `what_happens` | The story event — what physically/narratively happens | Identifies the beat TYPE (suffering beat, power-signal beat, compulsion beat, etc.) |
| `underlying_emotion` | What the CHARACTER is feeling in this beat | The CHARACTER ARC — track how this evolves beat by beat |
| `listener_state` | What the listener is experiencing and holding | The LISTENER ARC — track forward-lean, question accumulation, irony type |

**`ps_full_text`:** The complete PS text (winning PS variant). Read this before reading beats — it establishes what the listener enters Q1 with.

**`q1_boundary_text`:** The last line of the Q1 (the merge point). This is what the listener is holding when the base starts. This is the most important sentence in the file for 5B-3.

**`q1_pct`:** What percentage of the script the Q1 occupies. Used to sanity-check that the beat table covers the full Q1.

---

## 3. HOW TO READ BEAT TABLES TO BUILD A SYNTHESIS DOCUMENT

**This is the core methodology. The plan for how to structure the output can change — but this is how you read the raw data.**

### Step 1: Group scripts by template BEFORE reading deeply

Don't read all 61 winner beat tables sequentially and try to find patterns at the end. Group first:

- Open `inventory.json` — filter by `status` starting with "Done — Winner Pass"
- The `base` field tells you ROF vs FITP
- Within a base, group by structural similarity of the FIRST 3 beats' `what_happens` column
- Scripts with the same opening device (prayer → Goddess response → Damon reveal; compulsion dream → search → Blood Moon; food-trigger → Damon response; sacred-object → rejection → selection) go in the same template

**The grouping is the hardest part.** Templates are not pre-labeled. You find them by reading `what_happens` column for beats 1-3 across all scripts in a base and looking for: what is Talia doing? Where are we? What is the opening device? Scripts that share these answers belong together.

**ROF templates were grouped by Q1 structural mechanism:**
- Template A (Prayer + Goddess): opens with Talia praying or in a sacred space
- Template C (In media res collision): opens mid-violence or immediately post-confrontation
- Template D (Accumulated origin arc): opens with Talia's history narrated before present-day action
- Template E (Dual-POV oracle/parallel): two POVs intercutting from beat 1
- Template F (Damon-compulsion arc): opens from Damon's POV, dream or scent recognition
- Template G (Stolen inheritance + retrieval): opens with an object (necklace/ring) and its significance
- Template B (PS-only): Q1 is minimal or near-base — all differentiation in the PS

**FITP templates were grouped differently** because FITP's opening mechanism (sacred object / school humiliation / simultaneous selection) is more varied. FITP templates T1-T5 are grouped by the SPECIFIC mechanism that reveals Talia's hidden nature (sacred mirror/stone, food/scent, simultaneous selection, cosmic suppression).

### Step 2: For each template, read beats as three stages

Every Q1 has three stages: Opening (~beats 1-4), Midpoint (~beats 5-8), Pre-merge (~last 3 beats before q1_boundary_text). The beat count ranges 8-18 across scripts; the stage boundaries are proportional, not absolute.

**How to assign beats to stages:**
- **Opening:** starts at beat 1, ends when the main ironic setup is established — listener knows something the character doesn't
- **Midpoint:** the sustained gap — character in her worst state, listener holding the irony while watching it intensify
- **Pre-merge:** the final approach — physical proximity begins, listener forward lean at maximum

**What to track per stage, per script:**

For CHARACTER ARC: read `underlying_emotion` for each beat. Note:
- Entry state (what she feels at the stage's first beat)
- How it evolves through the stage
- Exit state (what she feels at the stage's last beat)
- What the stage change is: does she harden? Break? Decide? What shifts?

For LISTENER ARC: read `listener_state` for each beat. Note:
- What specific question is open at stage entry
- What NEW information arrives mid-stage (new question, deepening irony, fresh stakes)
- What the listener is specifically holding at stage exit
- Crucially: what is the IRONY TYPE? Is the listener ahead of the character (dread-irony) or beside them (co-discovery)?

### Step 3: Write the ARC fields from the PATTERN across scripts, not from one script

The biggest error in synthesis is writing from one script. Template F's Opening LISTENER ARC doesn't describe what RCPI6088's listener is feeling. It describes what a listener is feeling when watching Template F's mechanism — which must be true across all Template F scripts (RCPI5956, RCPI6370, RCPI6088, RCPI6975, RCPI6390, RCPI3294).

**Method:** after reading all scripts in the template, ask:
- What is the SAME in the `listener_state` across all these scripts at each stage boundary?
- What VARIES (per-script) versus what is INVARIANT (template-level)?

The ARC field describes the INVARIANT. The Illustrative Paths describe the VARIANT (how different scripts produce the same invariant state through different specific beats).

**Example from Template F Opening LISTENER ARC Exit:**
- RCPI5956 variant: listener holds "he is standing in front of the answer he has been searching for — how many beats before the connection becomes undeniable?"
- RCPI6370 variant: listener holds "Damon's stated plan has already failed in its first encounter — what keeps him in enemy territory when the plan can no longer be executed?"
- RCPI6088 variant: listener holds "when will Damon encounter Talia's scent WITHOUT the stolen mediation, and what event breaks the misattribution first?"

The INVARIANT (the ARC field): "listener exits Opening with a variant-specific payload that calibrates the precise question they carry into Midpoint — but in all cases, the payload is source-irony: urgent, slightly uncomfortable knowledge of exactly what is driving Damon's compulsion while he searches for it."

### Step 4: Illustrative Paths are patterns from beat tables, not summaries of them

A Path describes a beat TYPE sequence that produces the required state, with the specific scripts that use it. It is NOT a summary of one script's entire Q1. It answers: "what specific beat pattern, across 2-4 beats, produces this part of the required state?"

**How to find them:**
- Look for beats where `listener_state` shows a distinctive quality (specific irony, specific tension, specific forward-lean signal)
- Check which scripts share that beat pattern
- Name the pattern by what it DOES to the listener (not what happens in the story)

**Example:** "Path 3 — Shame-framed supplication as irony amplifier (RCPI2173, RCPI1626, RCPI2174): Talia opens her prayer with a preemptive apology for asking: 'I know what I am. I know I shouldn't be asking you for anything.' The self-negation frame means the listener receives everything that follows as a diminished ask from someone who has fully internalized that she deserves nothing. The irony this creates is specific: she prays as someone who expects to be denied, and the Goddess sends Damon — an Alpha who would currently sneer at anyone making that request of him."

That's a path. It traces to RCPI2173's beat 6, RCPI1626's beat 5. The `listener_state` column in those beats shows the distinctive quality that makes it a named pattern.

---

## 4. THE WORKFLOW APPROACH THAT WORKED

### Original synthesis (2026-07-30)

The initial synthesis used one large agent per base. That agent read all winner beat tables for that base (e.g., all 25 ROF winner scripts) and wrote the full template section for all templates in one pass.

**This produced the correct structure but insufficient depth.** ARC fields were 1-2 sentences instead of 3-6. Illustrative Paths existed but were generic. What Breaks sections were present but thin (3-4 sentences instead of 200-400 words).

### Quality passes (Tiers 1-7)

After seeing the initial output was structurally correct but thin, subsequent sessions added depth via targeted quality passes. Each tier fixed a specific depth problem:

| Tier | What was fixed | How it was fixed |
|---|---|---|
| 1 | CPI placeholders `[CPI: N/A]` in all exemplar annotations | One agent, regex scan, live CPI values from inventory.json |
| 2 | ROF Templates E/F/G: compressed ARC fields (1-2 sentences) | 3 sequential agents, one per template, read beat tables + expand |
| 3 | FITP What Breaks: thin WMs (3-4 sentences vs 200-400 word standard) | 5 sequential agents, one per FITP template |
| 4 | All templates: Midpoint Illustrative Paths undercounted (2 each) | 6 sequential ROF agents + 3 FITP agents |
| 5 | Template E Pre-merge LISTENER ARC Progression (3 generic sentences) | 1 agent, read RCPI3213/5981/3313 beat tables |
| 6 | ROF-F Opening LISTENER ARC (1-2 sentence fields) + Pre-merge Entry | 1 agent, read RCPI5956/6370/6088 beat tables |
| 7 | ROF-G Opening LISTENER ARC Entry/Exit (1 sentence each) | 1 agent, read RCPI3256/2470 beat tables |
| FITP ARC | FITP T2/T3/T4/T5: all 9 LISTENER ARC fields per template | 4 sequential agents, one per template |

**The key lesson:** don't try to write everything at full depth in one pass. The initial synthesis established structure and correct content. Quality passes then deepened each section with source data. This is more reliable than asking one agent to do both at once.

### The 16-agent Tiers 4-7 workflow (session 3)

The final quality pass ran 16 sequential agents in one workflow. All 16 edited the same file sequentially — no parallel editing, which would have caused conflicts.

**Why sequential and not parallel:** When 2+ agents edit the same file, their edits race and the second agent's `old_string` no longer matches because the first agent changed the file. All synthesis agents that write to the same output file MUST be sequential.

**The agent prompt pattern that worked:**

```
TASK: [Specific, bounded task — one template, one section, one type of expansion]
FILE: [exact path]
TOOL CAP: 20. If not done within 20 tool calls, stop and report what's done.

CRITICAL RULE: [Source-grounding requirement, if applicable]

STEP 1: Read the depth standard
Read lines [X-Y]. These are [existing exemplar] — the quality benchmark. Match this depth.

STEP 2: Read the current thin content
Read lines [A-B]. Note exactly what is already there. Do NOT duplicate.

STEP 3: Read source beat tables BEFORE writing
- [path/to/RCPIXXXX.json]
- [path/to/RCPIYYYY.json]
Look for: [specific thing to look for in the beat tables]

STEP 4: Write the expanded content
[Specific requirements for what to include, per variant, per RCPI code]

STEP 5: Find exact old_string and edit
Read lines [range] to get exact current text. Make one Edit call.

STEP 6: Verify
Read lines [range] to confirm the edit succeeded.
```

**What the 20-call cap does:** Without it, one hard case (ambiguous beat table, unclear old_string) can cause an agent to retry indefinitely and block the workflow. With it, the agent reports what it completed, and the next agent starts. Nothing hangs.

**The depth standard pattern:** Every agent that needed to expand content was told "read lines X-Y first — that is the quality benchmark, match this depth." This prevented agents from writing generic content. They matched existing deep content rather than inventing a new depth level.

---

## 5. WHERE IT BROKE (and how each break was fixed)

### Break 1: The old_string mismatch problem

When an agent needs to find text in a large file to replace it (via Edit), it reads the relevant lines, then uses the exact text as `old_string`. If the text contains unusual characters, unusual spacing, or has already been modified by an earlier agent in the same workflow run, the old_string doesn't match and the edit fails.

**Fix:** Always instruct agents to read the specific lines immediately before making the Edit call — not 10 steps earlier. The pattern "Read lines X-Y → use that exact text as old_string → edit" prevents stale-read errors.

### Break 2: Invented Illustrative Paths

Early path expansion agents wrote paths that sounded plausible but were not grounded in specific beat tables. The agent had read the template's description and invented paths consistent with the description.

**Fix:** "Read source beat tables FIRST before writing" was made the first substantive step (before writing anything). Agents that read the beat table first wrote paths that cited specific RCPI codes and described actual beats from those tables. The `what_happens` column gave them concrete events; the `listener_state` column told them what those events produced.

### Break 3: Cross-entry character-action errors (the Marcy/Anna error)

In a 5B-2 merge target agent, the output referred to "Anna's jeweled hand" in a cross-reference to the kitchen entry when the correct reference was "Marcy's jeweled hand." Root cause: the agent was writing about the towel entry and reconstructed the kitchen reference from memory/summary, not from verbatim source text.

**Fix (permanent rule in CLAUDE.md and architecture.md):** Any agent writing content that references a scene other than its primary topic MUST have that cross-reference scene's verbatim text provided directly in the prompt. Don't rely on the agent reading it from a file mid-task — provide it explicitly. Add a FINAL AUDIT instruction to every synthesis agent prompt:
```
FINAL AUDIT (mandatory before returning output):
Re-read your complete output. For every sentence of the form "[Character] did/said/felt [X]",
confirm that pairing against the verbatim source text provided in this prompt.
Correct any character-action pairing you cannot directly verify.
```

### Break 4: FITP LISTENER ARC fields never reached in quality passes

Tiers 2 and 3 fixed ROF templates and FITP What Breaks sections. FITP T2/T3/T4/T5 LISTENER ARC fields (27 fields total — 9 per template × 3 templates + T5) were thin from the original synthesis and were not addressed until Tier 4-7. The audit that found this gap required a Python script to count sentences per field across the file — manual reading missed it because the fields looked present but were 1-3 sentences vs. the 3-6 sentence standard.

**Fix:** The final audit script ran `sentence count per field` rather than just checking for presence. For 5B-3: run a similar post-write audit that measures depth (sentence count or word count per section) rather than just checking that sections exist.

### Break 5: Path detection in the audit script misidentified Template labels

The path-counting audit script used `re.match(r'^## X: Y', line)` to detect FITP templates and `line.startswith('Opening Stage:')` to detect stages. ROF templates use plain-text headers `Template X — [name]` (not `## X: Y`), and some ROF stage sections had their `stage` variable corrupted by passing references within the section body that started with "Pre-merge requires...".

**Fix:** Two separate regex patterns: `re.match(r'^Template ([A-G]) —', s)` for ROF and `re.match(r'^## (FITP-T[0-9])', s)` for FITP. Detection scripts for 5B-3 should be written and tested on actual file content before being treated as authoritative.

---

## 6. THE COMPLETE AGENT PROMPTS (representative examples)

### Example 1: Midpoint path expansion agent (ROF-A)

```
TASK: Add 2-3 new Illustrative Paths to Template A's Midpoint ILLUSTRATIVE PATHS section.
FILE: /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/winner_templates.md
TOOL CAP: 20. If not done within 20 tool calls, stop and report what's done.

CRITICAL RULE: Every path must trace to a specific RCPI code from the beat tables.
Read beat tables FIRST before writing. No invented paths.

STEP 1: Read current Midpoint paths and surrounding context
Read lines 111-120. These are the existing Midpoint Illustrative Paths for Template A.
Note what patterns are already covered. Do NOT duplicate.

STEP 2: Read the depth standard
Lines 111-118 ARE the depth standard. Match this format: each path is 3-4 sentences,
has RCPI code, describes what the beat pattern is, what scripts use it, why it creates
irony/emotional forward-lean.

STEP 3: Read source beat tables — look at Midpoint beats (middle third)
- /path/to/beat_tables/RCPI2174.json
- /path/to/beat_tables/RCPI1626.json
- /path/to/beat_tables/RCPI2173.json

Look at Midpoint beats (the middle third of the beat table — beats after Opening but before
the final approach). Find patterns NOT already covered by existing Paths 1 and 2.

STEP 4: Write 2-3 new paths. Format:
Path N — [descriptive name] (RCPIXXXX, RCPIYYYY): [3-4 sentences: what the beat
pattern is, what ironic quality or emotional forward-lean it produces, which scripts show it]

STEP 5: Edit the file
Read lines 115-120 to get exact text before STAGE TRANSITION SIGNAL.
Insert all new paths immediately before "STAGE TRANSITION SIGNAL:" in one Edit call.

STEP 6: Read lines 111-125 to verify the edit succeeded.
```

### Example 2: LISTENER ARC expansion agent (FITP template)

```
TASK: Expand LISTENER ARC Entry/Progression/Exit to script-grounded depth in all 3
stages of Template T2. Each field must be 3-5 sentences with specific RCPI references.
FILE: /path/to/winner_templates.md
TOOL CAP: 20. Stop and report which fields were completed if cap is reached.

TEMPLATE T2: Sacred Object / Sacred Space Revelation + Transformation. Scripts: RCPI3963, RCPI4013, RCPI4093.

DEPTH STANDARD: Read lines 1195-1240. These are T1's LISTENER ARC fields — 3-5 sentences
each, RCPI-grounded, specific about what the listener holds and why.
DO NOT match T1's content — match its depth level.

DO NOT modify CHARACTER ARC fields. DO NOT modify Illustrative Paths or What Breaks.

STEP 1: Read T1 LISTENER ARC depth standard
Read lines 1195-1240.

STEP 2: Read T2's current thin LISTENER ARC fields
Read lines 1394-1468. Identify all 9 LISTENER ARC fields (Entry/Progression/Exit × 3 stages).
Note which are 1-3 sentences without RCPI references.

STEP 3: Read source beat tables to ground the expansions
- /path/to/beat_tables/RCPI3963.json
- /path/to/beat_tables/RCPI4013.json
- /path/to/beat_tables/RCPI4093.json

STEP 4: For each thin LISTENER ARC field, write an expanded replacement:
- 3-5 sentences
- Reference specific RCPI scripts and specific beats
- Entry: what specifically the listener is carrying from the prior stage
- Progression: what specifically the listener watches and what ironic quality they track
- Exit: the specific forward-lean question the listener holds going into the next stage

STEP 5: Make Edit calls — one per field
For each field, read the specific lines just before editing to get exact old_string.
Work in order: Opening Entry → Opening Progression → Opening Exit → Midpoint Entry →
Midpoint Progression → Midpoint Exit → Pre-merge Entry → Pre-merge Progression → Pre-merge Exit.

STEP 6: Read lines 1394-1470 to verify.
```

### Example 3: Pre-merge LISTENER ARC Progression (Tier 5 pattern)

This prompt shows how to expand a specific field with multi-variant content:

```
TASK: Expand Template E's Pre-merge LISTENER ARC Progression field to 4-6 sentence
script-grounded depth. FILE: [path]. TOOL CAP: 20.

CURRENT THIN FIELD (approximately lines 768-769):
"  Progression: Each beat narrows the physical distance between the two arcs. The
listener's urgency is at maximum because they have been holding the confirmation of
the connection since the Opening and have now watched both characters reach their
most desperate states without resolution. The convergence arrives as the delayed
activation of a confirmed but not-yet-actualized connection."
→ 3 sentences, no RCPI references.

EXPANSION REQUIREMENTS:
- Describe what the listener specifically watches in Pre-merge beats (not "urgency building"
  but the specific quality of watching the distance narrow)
- Be variant-specific:
  RCPI3213: Talia in ordinary servitude after oracle's chant reached her bones,
  completely unaware — listener watching each beat for the involuntary pause or pull
  RCPI5981: Talia still bleeding on attic floor while Damon's ride corrects toward the
  right location — listener watching both simultaneously, misdirection still active
- Name the specific irony quality of Pre-merge Progression: listener held confirmed
  connection since Opening, watched Midpoint despair compound it, now watching physical
  approach with NEITHER character knowing what listener knows
- Must NOT restate the entry-state content already in the Entry field

STEP 1: Read the Entry field (lines 791) to understand what's already established.
STEP 2: Read beat tables RCPI3213.json and RCPI5981.json — focus on final beats.
STEP 3: Write expanded Progression.
STEP 4: Find exact old_string. Read lines 768-769 carefully.
STEP 5: One Edit call.
STEP 6: Read lines 766-773 to verify.
```

---

## 7. HOW THIS TRANSLATES TO 5B-3

**The 5b3_failure_signatures.js workflow already exists.** It was pre-built based on the 5B-1 learnings. Read it before running. The key structural differences between 5B-3 and 5B-1:

### What is the SAME in 5B-3

- Same beat table JSON format (same 4 columns)
- Same sequential-agents-writing-same-file rule
- Same depth requirement (failure signature format is at least as detailed as winner template format — see architecture.md Section 5B-3)
- Same source-grounding rule: every claim about what happens in a loser script traces to a specific beat from that script's beat table
- Same old_string-read-before-edit pattern
- Same 20 tool call cap per agent
- Same depth standard pattern: provide an existing exemplar entry and tell the agent "match this depth"

### What is DIFFERENT in 5B-3

**1. Losers don't have templates — they have failure signatures.**
Winners cluster naturally by opening device (prayer → answer; compulsion → search). Losers cluster by WHERE AND HOW the arc breaks. The clustering algorithm is different:

- For winners: group by `what_happens` in beats 1-3 (opening device)
- For losers: group by `listener_state` at the break point — the beat where the listener's forward-lean collapses
- Look at each loser's `listener_state` column and find where it shifts from active/leaning to passive (resigned, grieving, confused). That shift IS the failure.

**2. The break point is the key data, not the arc shape.**
For winners you read the full arc to understand the template. For losers, you find the break point first, then back-track to understand what led to it.

**How to find the break point in a loser beat table:**
1. Read the `listener_state` column sequentially beat by beat
2. Find the beat where the listener shifts from: "watching for something / leaning toward an outcome" to "processing something that already happened / grieving / resigned / confused"
3. That beat's `what_happens` is the breaking beat
4. The `underlying_emotion` at that beat tells you what happened to the character that broke the listener state
5. Everything BEFORE that beat tells you what the arc was trying to do; everything AFTER tells you whether the arc tried to recover and whether it worked

**3. Clustering for 5B-3 happens BEFORE detailed synthesis (not emergent from synthesis).**

The 5b3_failure_signatures.js workflow has a dedicated Cluster phase with sub-cluster agents that each read 10 scripts and output preliminary cluster assignments. This is correct. Don't skip clustering. The failure signatures are only meaningful when they name patterns across multiple scripts — a single-script "failure signature" is just a script description.

The Phase 1 failure instances (from architecture.md Section 5A) are the seed cluster names:
- No power signal established (pure victimhood)
- Power signal established then destroyed on screen
- Multiple open threads + thematic discontinuity at merge
- Power explicitly tested for and absent
- Listener-Talia posture misalignment at merge
- Self-silencing of power signal

These are starting hypotheses. The full loser set (30 ROF + 23 FITP) will confirm some, refute some, merge some, and reveal new ones not in Phase 1.

**4. The `q1_boundary_text` field is more important for 5B-3 than for 5B-1.**
For winners, q1_boundary_text confirms the merge arrival state. For losers, it's the primary evidence of what the listener is carrying when the base starts — and specifically what they are NOT carrying that they should be. Every failure signature's "LISTENER STATE AT MERGE" section should quote q1_boundary_text.

**5. Character state chain and listener state chain must be separate in 5B-3.**
The failure signature format (architecture.md 5B-3) requires explicit CHARACTER STATE CHAIN and LISTENER STATE CHAIN sections documenting the state before break, at break, compounding, and at merge. This is more granular than winner templates. Read these carefully before writing any synthesis agent prompt for 5B-3 — the output format is more complex.

---

## 8. THE 5B-3 AGENT PROMPT PATTERN (recommended starting structure)

Adapt this for each clustering and synthesis agent:

```
TASK: [Read N loser beat tables for [ROF / FITP]. Identify which failure cluster each belongs to.
Return a JSON object with: {script_code, break_beat_number, break_description, listener_state_before_break,
listener_state_at_break, listener_state_at_merge, cluster_hypothesis, confidence: high/medium/low}]

TOOL CAP: 20. If not done within cap, return what's completed + codes that hit the limit.

SOURCE RULE: Every claim about a script's arc traces to a specific beat (beat N, column X).
No invented failure descriptions.

SCRIPTS TO ANALYZE:
[List of RCPI codes with CPI and file paths]

DATA SOURCES:
- beat_evaluator/data/beat_tables/RCPIXXXX.json — the authoritative data
- Do NOT use beat_learnings.md or synthesis documents for per-script data

CLUSTER HYPOTHESES (from Phase 1):
Use these as starting hypotheses — assign to one, or propose a new one with a short name:
- pure_victimhood: no power signal established
- power_destroyed: signal established then destroyed on screen
- thread_overload: too many open threads at merge
- power_absent_tested: power tested for and explicitly shown absent
- posture_mismatch: Talia moving away from merge; listener moving toward it
- self_cancellation: Talia dismisses or explains away the power signal herself

HOW TO FIND THE BREAK POINT:
1. Read listener_state column beat by beat
2. Find the beat where listener shifts from "leaning/watching for X" to "processing/grieving/resigned"
3. That beat is the break point
4. Read q1_boundary_text to confirm what the listener is holding at merge

FINAL AUDIT:
For each script, re-read your break point description. Confirm the beat number and the
listener_state column text for that beat. Do not describe a break point you can't pin
to a specific beat number.
```

---

## 9. KNOWN RISKS FOR 5B-3

**Risk 1: Thin entries when agent doesn't have the format spec.**
Mitigation: Always include the FULL failure signature format (from architecture.md 5B-3) in the synthesis agent's prompt. Not a summary — the full format. Agents that see the format spec produce entries that match it; agents that see only a description produce thin summaries.

**Risk 2: Invented beat descriptions not grounded in the beat table.**
Mitigation: "Read beat tables FIRST, then write" is mandatory. Never have the agent write a failure description and then verify it — always verify the source first, then write.

**Risk 3: Cross-script character-action errors (the Marcy/Anna precedent).**
Mitigation: The FINAL AUDIT instruction is mandatory in every synthesis agent. Do not omit it even for "simple" entries.

**Risk 4: The same failure appearing under two different names (fragmented taxonomy).**
Mitigation: The clustering phase (Phase 2 in the workflow) exists specifically to prevent this. After clustering runs, a merge agent consolidates sub-clusters before writing begins. Do not skip this step. A fragmented taxonomy where "power destroyed on screen" and "power signal closed too early" are two separate entries instead of one makes the tool worse, not better.

**Risk 5: Depth audit getting skipped at session close.**
The Tiers 4-7 quality pass for 5B-1 was needed because early sessions produced correct structure but thin content that wasn't caught until later. For 5B-3, run an explicit depth check AFTER the first write pass and BEFORE declaring the workstream complete. A sentence-count scan per section is more reliable than reading the output qualitatively.

---

## 10. CURRENT STATE

| File | Status |
|---|---|
| `beat_evaluator/model/winner_templates.md` | COMPLETE — 2110 lines, full depth |
| `beat_evaluator/workflows/5b3_failure_signatures.js` | Pre-built workflow script — review before running |
| `beat_evaluator/model/failure_signatures.md` | Does not exist yet — 5B-3 creates it |
| `beat_evaluator/model/architecture.md` | Section 5B-3 has the complete entry format spec — read before writing any 5B-3 agent prompt |

**Recommended next action before running 5B-3:**
1. Read `architecture.md` Section 5B-3 in full — the entry format is more complex than 5B-1
2. Read `beat_evaluator/workflows/5b3_failure_signatures.js` — the workflow is pre-planned; check it against what you know now
3. Run the 7-point pre-workflow checklist (architecture.md Locked Decision #12)
4. Discuss with user before launching — per workflow agent design rule (CLAUDE.md standing rules)
