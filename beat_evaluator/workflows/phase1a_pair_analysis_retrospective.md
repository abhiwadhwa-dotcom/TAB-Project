# Phase 1A — Beat Pair Analysis Retrospective

**Rule:** This file follows the WORKFLOW RETROSPECTIVE RULE (CLAUDE.md, 2026-07-31).
**Workstream:** Phase 1A — Winner/Loser Beat Pair Analysis
**Status at close:** COMPLETE. Output: `beat_evaluator/model/beat_learnings.md`, 10 pairs, learnings A–Z (Y withdrawn) + AA–AE + PS-1–PS-4.
**Sessions:** 2026-07-24, 2026-07-25b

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
- Interim iterations, quality pass details, or version history
- Anything that would not transfer to a different show using the same beat-extraction pipeline

**Why:** This retrospective exists so a future session working on a different IP can replicate this workstream without reinventing the methodology. Every sentence should pass the test: "does this apply equally to Show X?"

---

## 1. WHAT THIS WORKSTREAM PRODUCES

**Output:** `beat_evaluator/model/beat_learnings.md` — a running record of winner/loser beat pair analyses. Each pair entry contains: PS analysis for both scripts, 3-column beat tables for each script's Q1, a winner-vs-loser comparison table, and extracted learnings. The learnings feed directly into the tool's evaluation rules and Phase 2 synthesis.

**Why it is needed:** The Beat Evaluator's evaluation logic comes from understanding WHY the listener stops leaning forward — beat by beat, pair by pair. Without controlled pair analysis, the tool has no empirical basis for identifying what separates a winning Q1 arc from a losing one. Pair analysis is the primary knowledge-building step for Mode 1 and Mode 2 evaluation.

**Depth requirement:** Each beat table entry must capture the emotional truth of the beat, not just the surface action. "Sets up a room with flowers and candles" is the action. The beat is: "Pours herself into helping her abuser because it is her only way out." The emotion column is the quality gate — if it reads like a plot summary, the beat has not been read. An entry that passes this test produces learnable patterns; one that fails just logs events.

**Entry format:** See `beat_evaluator/model/architecture.md` Section 5A — mandatory format spec. Read before writing any pair analysis. Do not summarize the format here; reference the authoritative spec.

---

## WHEN THE SHOW IS NEW

Before running Phase 1A on a new IP, four things must be identified or the methodology cannot proceed:

**1. Winner/loser threshold — what metric, what cutoff**
Pair analysis requires a clear winner/loser split. Identify: (a) what the performance metric is (CPI equivalent, engagement score, install rate, etc.), (b) what spend or confidence threshold makes a result reliable enough to treat as primary evidence, and (c) what CPI (or equivalent) value separates winners from losers for this show's context. Without a clear definition, you cannot construct controlled pairs.

TAB context: raw CPI was the north star. Scripts with spend below $150 were treated as Low confidence — not usable as primary pair evidence.

**2. Base equivalents — what the Q1 leads into**
A "base" in this pipeline means: the fixed content the custom Q1 leads into. For TAB, this was a licensed show episode (the Q1 was a custom pre-story that merged into a specific scene from that episode). For a different show, the "base" might be: a produced trailer, a hook sequence, a voiceover, an opening scene. Identify: (a) how many distinct bases the show has, (b) what each base starts with (the specific text or moment that marks where base content begins), and (c) whether different scripts lead into different entry points within the same base (e.g., early vs. late entry into the same episode).

This must be known before any pair is run, because the merge detection step depends on it.

**3. PS equivalent — what primes the listener before Q1**
In TAB's pipeline, every script potentially had a "PS" (Power Start) — a short setup block that ran before the Q1 story content and primed the listener's emotional frame. Identify: (a) whether the new show has an equivalent pre-story priming block, (b) how it is structured in the script document (numbered variants, labeled blocks, etc.), and (c) whether a master data source reliably identifies which PS variant was used for a given script. If no PS equivalent exists, skip PS analysis steps.

Critical finding from Phase 1A: the column in the master CSV labeled "Winning PS Primary Text" was confirmed wrong on multiple scripts. The reliable source was the PS number column → read the PS text directly from the script document. Verify your equivalent data source against multiple known scripts before using it at scale.

**4. Minimum pairs before using learnings as evaluation rules**
Do not finalize evaluation rules from fewer than 10 pairs. After ~5 pairs, preliminary patterns emerge — but competing hypotheses exist. By 10 pairs, the strongest hypothesis (forward-lean urgency at merge as the universal invariant) was confirmed across all winners and contradicted by all losers. Phase 2 synthesis began only after 10 pairs because pattern reliability requires breadth, not just depth.

---

## 2. INPUT DATA: FORMAT AND HOW TO READ IT

**Data source:** `beat_evaluator/model/beat_learnings.md` — one pair entry per analysis, appended sequentially. There is no per-script JSON file for pair analysis; the output is markdown prose + tables written directly to this file.

**Each pair entry structure:**
```
## Pair N — [BASE] Base: [WINNER] (winner, $X.XX) vs [LOSER] (loser, $X.XX)

### PS Analysis
[Winning PS for both scripts: full text verbatim, emotional frame, listener entry state]
[PS comparison: how winner and loser PS differ]

---

[WINNER] — Winner, $X.XX, Q1=X% — "[Q1 concept name]"
[3-column beat table]
[Listener state at merge: explicit statement]

[LOSER] — Loser, $X.XX, Q1=X% — "[Q1 concept name]"
[3-column beat table]
[Listener state at merge: explicit statement]

### Winner vs Loser at Merge
[Comparison table: key dimensions side by side]

### Pair N Learnings
[Learning [letter]: generalizable rule, with specific beat evidence]
```

**Each beat in a table:**

| Column | Content | How to use in evaluation |
|---|---|---|
| `what_happens` | The surface story event — one sentence, specific | Identifies beat TYPE and structural role |
| `underlying_emotion` | The character's internal state — the feeling, not the plot. Must be specific and traceable to the text. | Track character arc evolution beat by beat |
| `listener_state` | The cumulative emotional posture the listener carries INTO the next beat | Track listener arc — forward-lean, question accumulation, irony type. This is the primary diagnostic column. |

**Q1% formula:**
Q1% = (character count of story body before merge point) / (total character count of story body) × 100

Story body = text after the "Script:" or "Base Script:" divider, with sluglines stripped.

**How to identify stage boundaries:**
Stages are identified by reading `listener_state` beat by beat and finding where the dominant posture shifts:
- Opening: beats 1–N, ending when the listener transitions from orientation into active engagement (question accumulation begins)
- Midpoint: beats N+1–M, ending when the highest-stakes signal (hidden power establishment, injustice crystallization, or cosmic confirmation) is delivered
- Pre-merge: final K beats before the `boundary_marker` — the listener state at this stage's exit IS the merge arrival state

---

## 3. METHODOLOGY THAT WORKED

### 3A. Pair selection approach

Select pairs within the same base. Cross-base pairs are less controlled — a winner on base A vs. a loser on base B introduces a confound (are we seeing Q1 failure or base compatibility failure?). Within-base pairs isolate Q1 arc quality.

Select pairs with a large performance gap when possible. A winner at the low end of your CPI range vs. a loser at the high end produces clearer signal. Pairs with a small gap (winner at $4.50 vs. loser at $5.00) are ambiguous.

**Key principle:** Group by base BEFORE reading. Do not read all scripts and try to find patterns at the end — decide which base you are studying, read the winner and loser for that base, and build the learning before moving to the next base.

### 3B. Beat reading standard

The action is not the beat. The beat is what the action means emotionally to the character and, through the character, to the listener. Reading standard:

> "What happens": the story event — one sentence, specific, grounded in the text.
> "Underlying emotion": what this beat IS emotionally — capture the feeling, not the plot. E.g. "pours herself into helping her abuser because it is her only way out" — not "she works hard."
> "Listener state": the cumulative emotional posture the listener carries INTO the next beat. Must be specific: "lean-in curiosity — will she fight back?" not "listener is interested."

If the underlying_emotion column reads like an action description ("she feels bad about her situation"), the beat has not been read emotionally. Rewrite it.

### 3C. Sequential, not parallel

**Never run pairs in parallel.** Beat pair learning is cumulative — each pair informs reading of the next. The finding from Pair 2 (power destroyed on screen creates grief, not anticipation) shaped how Pair 3's loser was read. The finding from Pair 5 (cosmic frame vs. survival frame) sharpened the reading of Pair 7. Parallel pair analysis produces isolated findings that cannot compound into a coherent pattern map.

### 3D. The merge state is the primary evaluation question

After building both beat tables, the key question is not "which script is better written?" but: **what emotional state does the listener arrive in at the merge point, and does that state create forward-lean urgency?**

For each script, state explicitly:
- What is the listener holding at the merge point? (one specific unresolved question, or grief, or confusion, or resignation — name it specifically)
- Is the protagonist moving toward the encounter or away from it?
- Is the listener's lean matched by the protagonist's posture? (misalignment is a failure mode)

Winners consistently deliver: one specific unresolved question, a protagonist who is being pulled toward the merge moment (even if she does not understand why), and a listener who is leaning forward. Losers fail on one or more of these three dimensions.

### 3E. Section 5A check after every pair (mandatory)

After each pair, answer three questions about `architecture.md` Section 5A:
1. Does the loser exhibit a failure behavior not already listed? → Add it.
2. Does the winner use a structure not already listed as a winning template? → Add it.
3. Is any existing entry materially wrong or incomplete based on this pair? → Update it.

This check prevents Section 5A from drifting out of sync with the actual pair evidence.

### 3F. PS analysis is mandatory from Pair 10 onward (retroactively useful from Pair 1)

Every pair includes a PS analysis section before the beat tables. The winning PS is identified via the PS number column in the master CSV, then read verbatim from the script document. For each script: state the emotional frame (mechanism / outcome / irony / suffering / power / other) and the listener entry state (what the listener is primed to notice in the Q1 because of this PS).

PS-only scripts (Q1% below ~5%): the PS IS the Q1 arc. Analyze it beat by beat with the same depth as a standard Q1 — not as a header.

---

## 4. CONFIRMED FAILURE MODES (AND FIXES)

---

### Failure: Single-column beat table loses the evaluable signal

**What happened:** Initial beat tables tracked only what_happens. The tables logged story events but produced no useful pattern comparison.

**Root cause:** Action descriptions are not beats. Two Q1s can have the same events in different emotional orders and produce opposite listener states. Without the underlying_emotion and listener_state columns, the table cannot diagnose what went wrong.

**Fix:** Always use the 3-column format: what_happens / underlying_emotion / listener_state. Never collapse to one column for speed. The emotion column is the quality gate — if it reads like a plot summary, rewrite it before continuing.

**Signal to watch for:** Any beat table where underlying_emotion reads like a plot continuation ("she decides to escape," "he feels angry") rather than an emotional state ("shame weaponized as motivation," "controlled fury masking grief").

---

### Failure: Merge detection returning wrong Q1% due to probe phrase appearing inside Q1

**What happened:** One winner's Q1% was reported as ~78% by the detection tool. The correct Q1% was ~18%. The script had deliberately included a probe phrase inside the custom Q1 body (echoing the base's opening lines as a narrative reference), causing the detector to latch on to it as the merge point.

**Root cause:** The base detection tool uses keyword probes to find the merge point. When writers deliberately include base-language references inside their custom Q1, the probe fires false-positive at that internal reference rather than at the actual handover point.

**Fix:** For any script where the detected Q1% looks implausible (over 50%, or inconsistent with other scripts in the same base cohort), treat it as suspicious and verify manually. Manual verification: read the text around the detected merge point to confirm it is actually the start of base content — not a Q1 internal reference. Enter the correct value in the manual overrides file and reference it in any downstream analysis.

**Signal to watch for:** Q1% over 50% for a base that typically has Q1 values well below 50%. Tier 3 probe-phrase detection on scripts where writers are known to echo base language in their Q1.

---

### Failure: PS data source returning wrong text

**What happened:** Initial pair analyses used the "Winning PS Primary Text" column from the master CSV to identify which PS text the winning ad used. Multiple scripts were confirmed to have wrong text in this column.

**Root cause:** The "Winning PS Primary Text" column in the CSV was populated with incorrect or misattributed PS text. The actual winning PS was identified by a separate "PS Number" column.

**Fix (permanent):** Always use the PS Number column to identify which PS variant was used. Then read the full PS text from that numbered block in the script document itself. Never use the "Winning PS Primary Text" column — it is unreliable and has been confirmed wrong on multiple scripts. Any prior analyses built on the wrong column must be corrected.

**Signal to watch for:** A PS text in your analysis that does not appear in the script document when you search for it verbatim. Any reliance on a pre-populated "winning PS text" column without verification against the document.

---

### Failure: PS reading stopped partway through, producing wrong frame classification

**What happened:** A PS was read from its closing lines only. The closing frame was different from the opening frame — a PS that opened with the protagonist's compulsion mechanism and closed with the love interest's destiny theme. The frame classification based on the closing lines was wrong.

**Root cause:** PS texts often run multiple frames in sequence. A PS may open with one emotional frame and close with another. Reading only the first or last portion produces misclassification.

**Fix (permanent):** Always read the COMPLETE PS text before forming any frame judgment. Start at the first word; read through to the last. The full arc determines the correct frame classification.

**Signal to watch for:** Any PS analysis that does not include the opening and closing lines explicitly. Any frame classification where you cannot cite both the opening and the closing.

---

### Failure: Invented content in learning extraction (not grounded in beat evidence)

**What happened:** Learnings were stated as generalizable rules based on remembered impressions of the pair rather than specific beats with column citations.

**Root cause:** Learnings written from memory rather than from the beat table.

**Fix:** Every learning must cite the specific pair, the specific beat number(s), and the column value that provides the evidence. A learning with no beat citation is not a learning — it is an opinion.

**Signal to watch for:** Any learning statement that cannot be immediately linked back to a specific row in a specific beat table with a specific column value.

---

## 5. REUSABLE AGENT PROMPT PATTERNS

Pair analysis is run manually (not by agents), using the `/beat-pair` skill as the step-by-step protocol. The skill (`beat_evaluator/skills/beat-pair/SKILL.md`) is the canonical prompt pattern for this workstream — reference it directly rather than reproducing it here.

Key patterns that must appear in every pair session:

### Pattern A: Merge detection + verification

Before building any beat table, run base detection on both scripts and report:
- Base detected
- Q1%
- First 110 characters of the detected merge scene

If Q1% is below 5%, above 40%, if bases conflict between winner and loser, or if merge is NOT DETECTED: stop and require user confirmation before proceeding. These anomaly conditions have historically produced wasted analyses.

### Pattern B: Mandatory beat-reading verification step

Before finalizing any beat table, read back the `underlying_emotion` column for all beats. Any entry that describes action rather than internal state must be rewritten. The standard: "pours herself into helping her abuser because it is her only way out" passes; "she sets up the room" fails.

### Pattern C: Listener state at merge — explicit statement required

After the beat table, add a paragraph starting with "Listener state at merge:" that names:
1. The specific emotional posture the listener holds
2. The single unresolved question (if any) they are carrying
3. Whether the protagonist is moving toward or away from the merge moment

This is not optional context. It is the primary evaluative output of the pair. If this paragraph cannot be written specifically (with evidence from the beat table), the pair analysis is incomplete.

### Pattern D: PS comparison after both analyses

After analyzing both scripts' PSes, write a comparison that answers:
1. Does the winner PS frame something the loser PS does not?
2. Does the winner PS prime the listener to notice a specific Q1 beat that the loser PS would cause them to miss or undervalue?
3. Do the PS difference and the Q1 arc difference compound each other, or are they independent?

---

## 6. TRANSLATION TO NEXT WORKSTREAM

**What this workstream established that Phase 2 synthesis depends on:**
- The learnings (A–Z, AA–AE, PS-1–PS-4) in `beat_learnings.md` are the raw material for Phase 2. Phase 2 synthesis agents should READ the PS Learnings section and Section 5A of `architecture.md` as reference context BEFORE writing templates or failure signatures — not to copy from them, but to build on them with the full 128-table evidence base.
- The forward-lean urgency hypothesis (all 10 winners deliver it; all 10 losers fail on it) is the primary axis around which Phase 2 templates and failure signatures are organized. Phase 2 must confirm or refine this across the full 128 beat tables.
- Beat tables from pairs are in prose format in `beat_learnings.md`. The full 128 beat tables are JSON files in `beat_evaluator/data/beat_tables/`. Phase 2 reads from the JSON files as raw data — NOT from `beat_learnings.md` (which is pair-comparison prose, not authoritative per-script data).

**Key differences in Phase 2:**
- Phase 2 synthesizes across many scripts at once (per-base groupings), not one pair at a time. Agents read multiple beat tables and find the invariant across them.
- Phase 2 is run by workflow agents, not manually. Applies the sequential agent / 20 tool-call cap rules.
- Phase 2 produces structured template entries (CHARACTER ARC + LISTENER ARC per stage, with Entry/Progression/Exit) — a different output format from pair learning prose.

**Specific failure modes this workstream helps prevent in Phase 2:**
- The confirmed winning templates (A–D + PS-only) and confirmed failure modes (No signal, Power destroyed, Multiple threads, Power absent, Posture mismatch, Self-silencing) give Phase 2 synthesis agents validated starting hypotheses. They reduce invented clustering — but Phase 2 agents must still derive from the raw beat tables, not copy from these starting hypotheses.

**What Phase 2 should read from this retrospective:**
Section 4 (failure modes) and Section 5 (prompt patterns) transfer directly. The beat reading standard in Section 3B must be included verbatim in every Phase 2 agent prompt that involves reading beat tables — it prevents surface-action readings.

---

## 7. CURRENT STATE AT WORKSTREAM CLOSE

| File | Status |
|---|---|
| `beat_evaluator/model/beat_learnings.md` | COMPLETE — 10 pairs, learnings A–Z (Y withdrawn) + AA–AE + PS-1–PS-4 |
| `beat_evaluator/model/architecture.md` Section 5A | Updated — 6 failure instances + 5 winning templates recorded |
| `beat_evaluator/data/beat_tables/` | 128 files — separate JSON format, winner + loser passes complete |
| `beat_evaluator/workflows/phase1b_data_pipeline_retrospective.md` | See companion file |
| `data/CHANGELOG.md` | Updated — all session entries written |
