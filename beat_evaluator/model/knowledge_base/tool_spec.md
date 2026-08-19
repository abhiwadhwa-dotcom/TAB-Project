# TAB Beat Evaluator — TOOL SPECIFICATION

**This file is the tool's job rulebook. It is a VERBATIM EXTRACT of `beat_evaluator/model/architecture.md` — the locked plan.**

Extracted 2026-08-20 by line range, not retyped, so it cannot drift from the source. If this file and `architecture.md` ever disagree, **`architecture.md` wins** and this extract must be re-generated.

**Why this file exists.** The plan was never readable by the tool it specifies. Everything the tool needed from it was hand-copied into the system prompt instead, and that copy drifted — it installed as the Opening character gate the exact phrase §4D forbids by name ("chronic endurance mode"), promoted a hypothesis (§5A forward-lean) to the master pass/fail gate, and turned a documented past defect ("Talia is absent from beats 6-10", Locked Decision #21) into its worked example of a good finding. The system prompt now routes here instead of restating this.

**What is here:** how to evaluate — sequence, stage boundaries, fix scope, verdict, output format.
**What is NOT here:** any story criterion. Those live in the 15 story files and are read from them.

---

## ⚠️ UNRESOLVED CONFLICT — do not silently pick a side

`architecture.md` contains two statements about stage exit states that do not agree, and the corpus sides against one of them. **This needs an explicit decision from Abhi; until then, follow the system prompt's current rule and say in §6 which you used.**

1. **§5C Sub-step 2A says:** *"Required exit states at each boundary are BASE-LEVEL (common across all winner templates for this base — templates differ in path, not in the state the path must deliver)."*
2. **Locked Decision #14 says** each Q1 stage specifies `CHARACTER ARC` and `LISTENER ARC` per template, each with Entry / Progression / Exit, and the tool checks arrival against those.
3. **The corpus sides with #14:** ROF Template D's Midpoint runs through Talia; ROF Template F's runs through Damon and does not require Talia on the page. Those are different required states, not different paths to one state.

Consequence of taking (1): every ROF arc is graded against one state, and any arc running its middle through Damon fails by construction — the defect found on 2026-08-20. The plan states the base-level rule but never supplies the base-level text, and the gap was filled with Template D's Exit cells.

---

## 4. Output Format (locked — format only, content derives from Phase 2)

### 4A. Beat Table (5 columns — fixed format)

| # | Your beat | What Talia feels | What the reader feels | Open questions | → |
|---|---|---|---|---|---|

> **Relabelled 2026-08-18.** Same data, writer-facing labels. "Underlying emotion (character state)" and "Listener state" are evaluation vocabulary; writers read them as jargon. The → column carries the fix number only, never a sentence. A reading instruction is printed above the table: *"Scan the 'What Talia feels' column first — a run of blank cells is exactly where you've lost her."* When the protagonist is not on the page, the cell is "—" and nothing else: the visual run of dashes is the finding, and annotating each one restates it.

> **Corrected 2026-08-18.** This section previously showed a SIXTH column, `Suggestion + Why`, contradicting both its own "5 columns" heading and Locked Decision #7 (2026-07-24), which locked a 5-column table. The 6th column was drift. It is removed: suggestions now live in output section §3 as anchored blocks, never inside a table cell. Evidence: across 8 reviewed tool outputs, the six-column format produced 600–700 word table cells and was the single largest source of reader fatigue. Suggestion *length* is not the problem and is not being cut — suggestion *location* was.

**Columns 1–3** = tool's read of each beat. Shows its work. Auditable — writer can
see if the tool misread a beat before trusting the judgment. **Col 2 "Underlying emotion (character state)"** = the character's internal emotional register at that beat. Both terms are intentional: "underlying emotion" is the writer-facing label (what the character is feeling beneath the action); "character state" is the evaluation label (what the tool tracks to assess CHARACTER ARC in Section 5C Step 2 and CHARACTER entry state at Q1 beat 1 in the PS Stage — Locked Decision #14). Same data, two labels for two audiences. This column format applies identically in Mode 1 (beat plan) and Mode 2 (finished script, Phase 4) — both modes produce the same beat table output.

**Column 4 (Problem)** = **a short label only** (revised 2026-08-18). Blank if clean. If not clean: name which channel fails in a few words and point to where the reasoning lives — e.g. *"Character absent — see Fix 1"*. The substantive diagnosis of both tracks still happens, and is still mandatory, but it lives in the §3 suggestion block, not in this cell. Never diagnose listener state alone. Repeating the same short label across consecutive beats is correct and expected — each beat gets its own row and its own read.

Also tracked per beat: **open thread count** — how many unresolved questions the
listener is actively carrying. Tracked cumulatively and displayed as an annotation
inside the Listener state column (e.g., "…holding forward-lean urgency toward the
ritual [threads: 2]"). This number feeds the active question check at each stage
boundary in Section 5C Step 2 — a thread count that drops to zero mid-arc without
a new thread opening is a forward-lean collapse, regardless of whether the emotional
posture looks correct.

**Thread count rules (added 2026-08-18):** the count must be an actual number reflecting the beats as submitted. Conditional counts (`[threads: 3 if the frame is installed; 1 if not]`) and ranges (`[threads: 0–1]`) are prohibited — the tool counts what the writer wrote, not what they might write after a fix. A legend line is printed directly above every beat table: *"[threads: N] = how many unresolved questions the reader is actively holding after this beat."*

### 4B. Overall Verdict (after the table)

**Arc trajectory summary (always first — shown before all other verdict fields):**
Both character state and listener state at every stage boundary — required vs. delivered. Writer sees the full cascade, not just isolated per-beat flags.

```
Opening Exit:
  Character — Required: [state]. Delivered: [state]. [✓ / ✗]
  Listener  — Required: [state]. Delivered: [state]. [✓ / ✗]

Midpoint Exit:
  Character — Required: [state]. Delivered: [state]. [✓ / ✗]
  Listener  — Required: [state]. Delivered: [state]. [✓ / ✗]

Merge Arrival:
  Character — Required: [state]. Delivered: [state]. [✓ / ✗]
  Listener  — Required: [state]. Delivered: [state]. [✓ / ✗]
```

If arc passes all boundaries: Required = Delivered, all marked ✓. If any boundary fails: mark ✗ and show how the failure propagated into downstream boundaries — writer sees the cascade, not just the first break point.

- **Overall arc flow** — a narrative assessment of the full beat sequence read as one shape. This is not a per-beat diagnosis and not a boundary-state summary — it is what the beats do cumulatively. Must cover: (1) where the arc builds altitude and where it sustains it; (2) where the listener's posture shifts direction and whether that shift is a single beat or a sustained pattern; (3) where the character's register builds, stalls, or collapses across the full sequence; (4) whether the failure is local (one or two beats, fixable surgically) or structural (a sustained pattern across a stage, requiring a reshape). Example: "Your opening builds strong forward lean through beats 1–6. Beats 7–10 hold the altitude. From beat 11 a sustained descent begins — eight consecutive beats of declining urgency and narrowing character register. By Midpoint Exit the listener has shifted from active forward lean to passive resignation. The Pre-merge stage attempts recovery but is starting from the wrong base state — listener in resignation cannot return to urgency within the remaining beat count. Arc shape: correct opening → sustained descent → wrong merge arrival. This is a structural reshape of the Midpoint stage, not a one-beat fix."

- **Trajectory diagnosis** *(from Sub-step 2A — always present)* — which specific beat(s) caused the state deviation identified in the overall arc flow, at which stage boundary, and what the delivered character + listener states were. Present for every arc regardless of whether a pattern match was found.
- **Template match** *(from Sub-step 2B)* — which winner template (5B-1) this arc most closely resembles and at which stage it diverges, if at all. If arc passes but no template matches: "PASS — Novel construction. Required states delivered at all three boundaries. No named corpus template."
- **Failure match** *(from Sub-step 2B)* — which failure signature(s) (5B-3 / 5B-4) this arc triggers, named by their exact library label. If multiple, name the root cause first. If arc fails but no signature matches: "Novel failure — see trajectory diagnosis above." Plain-language explanation of what broke follows: which stage, what the character and listener state failures were, why it prevented merge arrival. (Per 5B-5 priority order once derived.) If signature is a singleton cluster: append "PROVISIONAL — based on 1 script only. State failure diagnosis above is definitive regardless of pattern confidence."
- **Fix scope** *(derived by the counting test below — revised 2026-08-18)* — one of three buckets. Must always be stated — never omit, never vague:

  **THE COUNTING TEST (load-bearing — read exactly).** Fix scope counts **the beats the writer must CHANGE**. It never counts the beats that display the symptom. A single missing beat can leave every beat in the arc reading wrong; that is still a one-beat fix. Test: *"After the writer makes this change, how many beats have different words in them?"*

  This replaces the previous rule ("the matched signature's FIX SCOPE is authoritative and overrides the 2A signal"). That rule was resolved inconsistently in practice — one reviewed output followed it and one overrode it, on the same kind of conflict. The real defect was that fix scope was never defined: both outputs were confusing symptom spread with change count. Under the counting test both cases resolve correctly without either source needing precedence. **When the 2A reading and a matched signature's stored scope disagree, re-apply the counting test rather than deferring to either; state the scope you derived, and note the divergence from the signature in one clause.**
  - **BEAT-LEVEL**: The arc concept and structure are sound. The fix targets 1–3 specific beats. The writer does not need to restructure any section or change the story premise — targeted beat adjustments resolve the trajectory failure.
  - **ARC-LEVEL**: The story concept is salvageable but one multi-beat section needs to be restructured — moved, compressed, removed, or reordered within the Q1. Not a single-beat change; a section-level change across a stage. The underlying story idea works if the arc shape is corrected.
  - **CONCEPT-LEVEL**: The story premise is incompatible with the base mechanics. No beat or arc adjustment resolves the trajectory failure — both channels fail from the opening and remain wrong throughout all three stage boundaries. A different starting premise is required. *[Note: No confirmed CONCEPT-LEVEL instance in the current ROF corpus. Classification exists for future cases.]*

  **Two-channel signal (supporting evidence for the counting test, not a substitute for it):** (a) both character AND listener channels fail from the opening and stay wrong through all three boundaries → CONCEPT-LEVEL signal; (b) both channels on track through at least one boundary, then both fail from a specific beat forward across a multi-beat section → ARC-LEVEL signal; (c) one channel fails at a specific localized beat OR both channels fail at a single identifiable beat → BEAT-LEVEL signal. Where this signal and the counting test disagree, the counting test wins — it is the one the writer experiences.

- **Writer-facing effort tag** *(added 2026-08-18 — accompanies every individual fix, distinct from the arc's overall fix scope)* — **Decision** (a choice, no writing — e.g. retargeting the merge point), **One beat** (write or revise a single beat), **Rebuild** (a stage needs new beats). Fixes are numbered by **dependency, not severity**: if fixing beat 1 converts beats 3–8 for free, beat 1 is Fix 1. A Decision-tagged fix is never buried in a sub-bullet — in a reviewed output, a near-free "retarget the merge point, no rewrite required" option was hidden inside a suggestion's fifth part.

- **What's working** *(added 2026-08-18 — MANDATORY on every failing arc)* — name the specific beats that are correct and must be preserved, and why. Previously this was requested only on passing arcs, so a writer receiving a FAIL got pure deficit and no idea what to protect. It appeared in 2 of 8 reviewed outputs, both times buried at the bottom.

- **Listener state at merge** — the cumulative emotional posture the listener delivers to the base: what question they are holding, what they are leaning toward, what they must NOT already know
- **Character state at merge** — the character's internal emotional state at the exact merge moment: what she knows, doesn't know, feels, expects. The state the base entry point receives from the character side. Both listener and character states are required — neither alone is sufficient
- **Pass / Fail** — single gate against the Phase 2 evaluation criterion

### 4C. Suggestion Format (revised 2026-08-18 — scope-driven, four parts, outside the table)

Suggestions live in output section §3 as anchored blocks. They are **not** a table column. They may be long — depth is what gives the writer a real solution — but they are never trapped in a cell.

**SUGGESTION SCOPE — pick one per fix. This determines how the suggestion is organised.** (New — previously suggestions were written per flagged beat with no grouping rule, which produced heavy duplication: one reviewed output wrote eight separate suggestions for a single missing mechanism, five of them saying only "the fix is upstream.")

| Scope | When | Header form | What it contains |
|---|---|---|---|
| **Beat** | One beat produces the failure; fixing it resolves the failure. | *"Beat N — [plain-language problem name]"* | One suggestion. |
| **Pattern** | One root cause whose symptom appears across a range of beats. | *"Beats X–Y (starts at beat X) — [plain-language problem name]"* | **ONE** suggestion at the root beat, plus a **"Then free"** conversion list naming the beats that fix themselves. Never one suggestion per affected beat. |
| **Stage** | An entire stage is missing or misbuilt; new beats must be written. | *"Your [stage name] — [what's missing]"* | Beat types needed, in order, plus an approximate total beat count for the rebuilt arc. |

Pattern scope is the mechanism that prevents the output ballooning.

**The four parts (replacing the previous six):**

1. **What's wrong** — what the beat or range currently produces on both channels, and why that is wrong at this position. One or two paragraphs. Both character and listener tracks — never listener alone.
2. **What's needed** — the required state described experientially, as something the writer can picture. Not framework vocabulary.
3. **The constraint block** — five fields, exactly these: **Where** (beat position, or between which beats) · **Talia ends** (the state she must be in when the beat ends) · **Reader ends** (what the reader must be holding when the beat ends) · **Never** (the specific mistake this beat exists to avoid) · **Then free** (Pattern scope only — which beats convert with no rewrite).
4. **Corpus evidence** — one losing script and one winning script, both tracks for each, never listener alone. Prose descriptions of listener state; do not cite thread counts for corpus scripts, as those were not recorded.

The old Parts 1–4 (character produced / character needed / listener produced / listener needed) are compressed into new Parts 1–2. Old Part 5 (the fix) becomes the constraint block, which is stricter: it specifies what a beat must *achieve and avoid*, never what it says or depicts. Old Part 6 is retained as new Part 4.

**THE EXEMPLAR RULE (2026-08-18 — replaces the previous no-new-beat-content prohibition).** Every fix must carry one example showing the *shape* of the beat being asked for, labelled *"an example of the shape — not your beat"*. Permitted: short prose showing register and point of view; an example closing line for a PS fix; a one-line shape example per missing beat type at Stage scope. Prohibited: new named characters, new plot events the writer did not supply, dialogue for their specific scene, or anything presented as the beat to copy — build the exemplar only from material already in the submission. Rationale: the old prohibition existed because the tool does not know the writer's story well enough to write their beats; labelling the example as a shape and sourcing it from the writer's own material meets that concern. Writer feedback was explicit that constraint fields alone were unusable — "Talia ends actively choosing to vanish rather than disappearing off-page" is precise and gives a writer nothing to write.

**Study target — always name one** (resolves R4). Every failing arc gets a named winner template to study, including when no template matched cleanly: *"No exact match — study [Template] for the arc shape closest to what you're building."*

**Script codes — always paired with a reason to read them.** Codes are retained (writers can look them up) but a bare `RCPI5956` is inert. Give code, CPI, and the one thing to look for.

**Scope-sensitive opening (always the first line of every suggestion — before the four parts):**
Based on FIX SCOPE from the verdict, open with exactly one of these three sentences:
- If **BEAT-LEVEL**: *"Your arc concept is sound — the following specific beat requires adjustment."*
- If **ARC-LEVEL**: *"Your story concept is salvageable, but this requires structural reorganization of [stage name] — not a single-beat fix. The following describes the section-level change needed."*
- If **CONCEPT-LEVEL**: *"This Q1's core premise is incompatible with the base mechanics — no beat or arc adjustment will resolve the trajectory failure. The following describes what the replacement premise needs to deliver."*

This opening line sets the writer's expectations before any technical content. A writer who reads "beat-level" knows they can iterate on what they have. A writer who reads "arc-level" knows they need to restructure. A writer who reads "concept-level" knows they need to start from a different idea. Never omit, never soften, never blend the buckets — the writer needs an unambiguous signal before reading the fix details.

*(The former Parts 1–6 are superseded by the four parts specified above. Retained here for provenance: Part 1 character-produced, Part 2 character-needed, Part 3 listener-produced, Part 4 listener-needed, Part 5 the fix, Part 6 corpus evidence. Parts 1–4 are now compressed into new Parts 1–2; Part 5 is now the constraint block; Part 6 is now Part 4.)*

---

### 4D. Output order (added 2026-08-18 — six sections, fixed)

**Two orders exist and must never be confused.** The tool's *working* order (pre-analysis R1–R4, then Steps 1/2/3) is internal scaffolding the writer never sees. The *output* order below is what gets written, and it is not the same sequence.

Writers read to answer three questions in order: **is it working**, **how big is the job**, **what exactly do I do**. Evidence comes after all three. The previous output ran evidence → diagnosis → verdict → fix, which is the reverse, and real writers reported information overload and could not tell what to fix.

| § | Section | Contains |
|---|---|---|
| **§0** | What I'm evaluating | **Scope decisions only** — which beats count as the Q1, incomplete-arc notice, unresolved input, and anything that narrows the merge choice. Never a finding. 2–3 lines. |
| **§1** | Confirm the merge point | Detect → menu → confirm. **Hard gate** — no further output until the writer replies. |
| **§2** | The verdict | Pass/Fail, fix scope, **what's working**, the numbered fix list with effort tags, the stage grid strip. One screen. |
| **§3** | What to fix | One block per fix, five parts: **the problem → why it breaks the story → what to write instead → the kind of beat this is (exemplar) → don't.** The only section that explains anything in full. |
| **§4** | Your beats, line by line | The table, relabelled for writers. Pointers only, no explanation. |
| **§5** | Where this comes from | ~150 words: the losing pattern with script codes and CPI band, the winner to study, confidence when not Confirmed. **Deleted on purpose:** detailed stage grid, trajectory diagnosis, merge-arrival-state block, standalone template paragraph — each restated a fix. |

The beat table sits **below** the fixes deliberately: a writer does not need a table to understand "Talia is absent from beats 3–14" — they wrote the beats.

**Stage grid labels (writer-facing).** Always four stages; row one varies by whether a PS was submitted. Rows are **Talia** and **The reader**. Ticks and crosses retained — the objectivity is the clearest signal in the output.

| Internal name | Writer sees |
|---|---|
| PS exit **or** cold start | How the reader arrives |
| Opening Exit | What your opening beats set up |
| Midpoint Exit | What your middle beats set up |
| Merge Arrival | What hands off into the base story |

The "Needed" column must be written as an experience the writer can picture — *"the reader feels her ordinary day of survival, flat and resigned"* — never as framework vocabulary such as "chronic endurance mode." One "why this matters" line per stage, not per row.

### 4E. Writer-facing language (added 2026-08-18)

Internal machinery was shipping to writers in 5 of 8 reviewed outputs. **Never show the writer:** step labels (`R1`–`R4`, `Step 1`, `Sub-step 2A/2B`, `Check 1`); knowledge base file names; snake_case signature labels as bare names; process narration ("Let me read…", "Searched project for…", "Loaded tools", "Viewed a file"); a closing file inventory with line counts; or uncertainty about the tool's own taxonomy. Output begins at §0 — the first character the writer sees is the first line of §0.

**CONFIDENCE RULE.** One label per pattern — **Confirmed** (multiple scripts; cite count and CPI band), **Provisional** (one script), **Theoretical** (zero confirming scripts) — stated once in the same sentence as the pattern name and never contradicted elsewhere in the output. One reviewed output headlined a signature as "CONFIRMED MATCH" and described the same signature as theoretical three paragraphs later. For Provisional and Theoretical, append the qualifier once: *"The trajectory problem diagnosed above is definitive regardless — the pattern name is the less certain part."*

---


---

## 5C. Mode 1 Evaluation Flow (locked — sequence is fixed; see Locked Decision #19)

When a writer submits a beat plan (+ optional PS + base selection), the tool evaluates in this fixed three-step sequence. **Do not reorder.**

---

### Step 1 — PS Evaluation *(only if PS submitted; skip to Step 2 if base script / no PS)*

Run all five checks in order:

**Check 1 — PS_primary** *(first, before anything else)*
Does the PS reveal the central question the Q1 is supposed to generate? E.g., directly names Talia's wolf power, shows a mate-recognition signal, answers the identity mystery before the Q1 begins.
→ If yes: flag `PS_primary` failure immediately. Continue evaluation — the Q1 arc may still be diagnosable and fixable separately.

**Check 2 — Listener + character entry state**
The PS delivers two entry states to Q1 beat 1:

*Listener entry state (primary — comes from PS exit state):*
What specific emotional posture and active question does the PS exit state deliver to the listener at Q1 beat 1?
→ Match against **PS failure signatures** in `failure_signatures.md` — does this entry state match a known failure pattern?
→ Match against **PS winner patterns** in `winner_templates.md` — does this entry state match a known winning pattern?
Name the pattern (winner or failure) if a match is found. Record the match or mismatch explicitly before proceeding.

*Character entry state (consistency check — from Q1 beat 1 underlying_emotion):*
What emotional state does the PS leave the character in at the threshold of Q1 beat 1? This is a consistency check: does the character state implied by the PS match the character state the writer established at Q1 beat 1 (the `underlying_emotion` of beat 1)? If the PS ends with Talia in terror and Q1 beat 1 shows her in numb resignation — that is a continuity break, independent of whether the listener entry state is correct. The PS does not uniquely determine the character entry state; Q1 beat 1 is the source. The PS must not contradict it.

**Check 3 — Forward question quality**
Is there ONE specific, shaped question the listener is actively tracking at PS exit?
"What happens next" is not a question — it has no direction. A valid forward question has a specific shape: "will [X] happen to [Y]?" or "what does [Z] mean for Talia's survival?" 
→ No specific question = forward-lean urgency cannot build in the Q1, regardless of how good the Q1 beats are.

**Check 4 — Irony type**
What kind of information asymmetry does the PS install?
- **Dread irony:** listener knows something threatening that the character does not. Best — creates forward-lean urgency driven by inevitability the character can't see.
- **Comfort irony:** listener knows something hopeful that the character does not. Weak — creates warmth but reduces urgency.
- **None:** no asymmetry. Weakest — listener and character are equal in knowledge; nothing to lean into.

**Check 5 — Promise compatibility with base**
Does the PS's emotional promise match what the selected base can deliver?
A PS that promises cosmic power revelation needs a base moment that delivers power revelation — not just domestic cruelty. A PS that promises identity mystery needs a base that withholds the answer, not one that names it. Mismatch here means the arc is structurally incoherent even if all individual beats are correct.

**Output of Step 1:** `PS EXIT STATE` — captures both entry states for Q1 beat 1. Write both out explicitly before proceeding to Step 2.

- **LISTENER entry state** *(primary — from PS exit state):* The specific emotional posture, active question, and irony frame the listener carries into Q1 beat 1. This is the state that drives the Q1 arc check in Step 2.
- **CHARACTER entry state** *(consistency check — from Q1 beat 1 underlying_emotion):* The character's emotional state at the threshold of Q1 beat 1, verified for continuity with what the PS implies. Flag any contradiction between PS-implied character state and Q1 beat 1 underlying_emotion as a continuity break. Note: this is a consistency check only — not a pattern match against the corpus. The PS does not deliver character state; Q1 beat 1 does (Locked Decision #14). **Post-5B-4 upgrade:** once 5B-4 is built with the `CHARACTER ENTRY STATE COMPATIBLE` field per PS pattern, this check upgrades to a compatibility check — verifying that the character state at Q1 beat 1 is compatible with this PS type according to the corpus, not just that it doesn't contradict it.

*If no PS submitted:*
- **LISTENER entry state** defaults to the cold-start value for the selected base — documented in winner templates (`winner_templates.md` 5B-1 section) under each Q1 template's "Cold start — listener (Base scripts)" field. Use the cold-start entry for the template the writer's arc most closely resembles; if no template match yet, use the base's default cold-start listener state.
- **CHARACTER entry state** does not have a separate cold-start value. Per Locked Decision #14, character entry state is always sourced from Q1 beat 1 `underlying_emotion` — whether or not there is a PS. No PS → no change to how character state is derived. The PS can only constrain or contradict beat 1; with no PS, beat 1 is unconstrained.

---

### Step 2 — Q1 Arc Evaluation

Two sub-steps, always in this order. Sub-step 2B never replaces Sub-step 2A — both always run.

#### Sub-step 2A — Beat trajectory analysis *(always first)*

Using `PS EXIT STATE` as the starting state — listener entry state and character entry state — read every beat in the submitted plan and track the state trajectory beat by beat. For each beat: read "What happens" (beat type), "Underlying emotion" (character state), "Listener state" (listener posture). Track running state across all beats and flag any beat that damages the trajectory. At each stage boundary below, record the delivered character and listener states; if states fail, identify the exact beat that caused the deviation.

**Stage boundary detection:** The tool identifies stage boundaries by scanning beats sequentially and checking when the required exit states are achieved — not by beat position or count. Required exit states at each boundary are BASE-LEVEL (common across all winner templates for this base — templates differ in path, not in the state the path must deliver). When a beat's character state AND listener state both match the required Opening Exit conditions, that beat marks the Opening Exit boundary. Same process for Midpoint Exit. If the required exit state is never achieved across all submitted beats, that is itself a stage failure — the arc never properly exits that stage. This failure is stated explicitly and takes precedence over any per-beat flag within the stage.

Currency at every stage boundary: **listener state, character state, and active question (open thread count)**. All three must be tracked; failing any one is a partial failure. A beat arc that delivers the correct emotional posture at a stage boundary but has dropped all open questions at that point is a forward-lean collapse — it fails even if the state labels look right.

**Stage 1 — Opening (beats 1 → Opening Exit)**
Three checks at Opening Exit:
1. Character state: has the arc built the required character emotional state at Opening Exit?
2. Listener state: has the arc built the required listener posture at Opening Exit?
3. Active question: is at least one specific forward question still open and active? Was the question planted in Q1 beat 1 (or inherited from the PS) preserved or replaced by an equally specific new question?

**Stage 2 — Midpoint (Opening Exit → Midpoint Exit)**
Three checks at Midpoint Exit:
1. Character state: did the arc produce the required emotional shift — stakes amplified, not resolved?
2. Listener state: did the listener's posture intensify toward the question rather than settling?
3. Active question: is the central question still open? A Midpoint that resolves the central question early is a forward-lean collapse even if the emotional posture looks correct.

**Stage 3 — Pre-merge (Midpoint Exit → merge arrival)**
Three checks at merge arrival:
1. Character state: is the character's internal state at the exact merge moment compatible with the base entry point's REQUIRED CHARACTER STATE AT MERGE (5B-2)?
2. Listener state: is the listener in forward-lean urgency — not grief, confusion, resignation, or relief-seeking?
3. Active question: is exactly one specific unresolved question active and leaning toward the merge moment to answer it? A listener holding zero questions or too many unfocused questions cannot forward-lean.

**Merge point detection (ROF and FITP — updated 2026-08-13):** There are 10 documented merge points across the two bases (5 ROF + 5 FITP). The tool auto-detects which one the writer is building toward by reading the Pre-merge beats for content signals. It states its inference explicitly before applying merge requirements: "Detected merge point: [label] — based on [signal] at beat [N]." If the signal is ambiguous — multiple merge points are plausible or no clear signal is present — the tool asks: "I can't determine which base entry point your arc is heading toward. Is your Q1 ending at [Option A] or [Option B]?" before proceeding.

**ROF detection signals (5 merge points):**
- **ROF-A — Kitchen Entry (Marcy slaps Talia):** Pre-merge beats involve kitchen assignment or domestic duty directed by Marcy. Q1 ends with Talia heading to or arriving at the kitchen under Marcy's orders.
- **ROF-E — Towel Delivery Entry (Talia finds Marcy with Damon):** Pre-merge beats include an errand involving towel/laundry delivery to Damon's suite. Q1 ends with Talia walking in on an encounter between Damon and Marcy.
- **ROF-F — Kitchen Midnight Entry (post-discovery private contact):** Pre-merge beats occur after the towel-delivery discovery. Q1 ends with a private late-night encounter between Talia and Damon in the kitchen — Talia alone, Damon seeking her out.
- **ROF-GH — Damon Searches Entry (Nora/Marcy humiliation/omega buildings):** Pre-merge beats show Damon actively moving through omega territory or humiliation scenes (Nora taunt, omega buildings). Q1 ends with Damon searching for or converging on Talia's location.
- **ROF-I — Attic Entry ("Let me prove it to you"):** Pre-merge beats build to a private confrontation or revelation in the attic. Q1 ends just before or at Damon's "Let me prove it to you" moment.

**FITP detection signals (5 merge points):**
- **FITP-pre-A — Wolfsbane Beating Entry (dungeon, 11:30pm):** Pre-merge beats involve Talia imprisoned in Edward's dungeon, approaching or bracing for the wolfsbane beating. Q1 ends with Talia in the dungeon before the beating — Damon not present.
- **FITP-A — Hospital Entry ("constant soft beeps"):** Pre-merge beats follow the wolfsbane beating; Q1 ends with Talia waking in the hospital / hospital arrival state.
- **FITP-D — Sylvie First Contact Entry ("Hello!"):** Pre-merge beats build toward a supernatural or prophetic encounter. Q1 ends at the threshold of Sylvie's first appearance.
- **FITP-E — Servant Life Entry (the six weeks):** Pre-merge beats establish Talia being assigned servant duties. Q1 ends at the beginning of a six-week servitude arc.
- **FITP-FG — Delegation Week / Suite Encounter Entry:** Pre-merge beats involve delegation events or Damon's suite context. Q1 ends at the suite encounter / recognition moment.

Sub-step 2A produces: stage-by-stage verdict (pass/fail at each boundary) + the exact beat that caused any deviation + a FIX SCOPE signal. This is the diagnosis. Always present — not conditional on a pattern match being found.

**FIX SCOPE derivation from the two-channel analysis:**
The character state channel and listener state channel are tracked independently. Their combined failure pattern determines FIX SCOPE:
- **CONCEPT-LEVEL signal**: Both character AND listener channels fail from the opening beats and remain wrong through all three stage boundaries. No beat in Q1 achieves the required state on either channel. The story premise itself may be incompatible with the base mechanics regardless of execution quality.
- **ARC-LEVEL signal**: Both channels are on track through at least one stage boundary, then both fail from a specific beat forward — a multi-beat section is producing the wrong trajectory. Restructuring that section (moving it, compressing it, removing it) is the intervention, not fixing one beat.
- **BEAT-LEVEL signal**: One channel fails at a specific identifiable beat while the other is on track, OR both channels fail at a single beat that is clearly localized. A targeted adjustment to 1–3 beats resolves the trajectory.

**Superseded 2026-08-18.** This previously read: *"FIX SCOPE from Sub-step 2A is a diagnostic signal. When a failure signature is matched in Sub-step 2B, the signature's own FIX SCOPE classification is authoritative and overrides the 2A signal if they differ."* That rule was resolved inconsistently in practice and is replaced by the **counting test** in Section 4B: fix scope counts the beats the writer must CHANGE, never the beats displaying the symptom. When the 2A reading and a matched signature's stored scope disagree, re-apply the counting test rather than deferring to either; state the derived scope and note the divergence in one clause.

---

#### Sub-step 2B — Pattern matching *(always second)*

After all three stage boundaries are mapped in Sub-step 2A, run the lookup that corresponds to 2A's result. The two lookups are path-conditional — they do not both apply to the same arc.

**If 2A passes (all stage boundaries delivered required states):**
Run **Lookup 1 — Winner template check** only.
Does the arc's overall shape match a named winner template (5B-1)? Compare delivered states at each stage boundary against template requirements. A novel arc that delivers all required states but matches no named template is still a clean pass — required states are base-level, not template-level.

**If 2A fails (one or more stage boundaries not delivered):**
Run **Lookup 2 — Failure signature check** only.
Does the failure pattern identified in 2A match a named BEAT PATTERN SIGNATURE in the failure signature library (5B-3)? Match the specific stage and state failure against the library.

If a named failure signature is matched:
→ Read the signature's **TEMPLATE NOTE** field. If it maps to a winner template, show where the submitted arc diverged from that template at the relevant stage boundary. This is not a separate lookup — the template reference is pre-written inside the matched failure signature entry.
→ If the TEMPLATE NOTE indicates a concept-level failure with no applicable template, surface the failure diagnosis only. No template comparison.

If no failure signature matches:
→ Novel failure — custom diagnosis from Sub-step 2A is the complete output.

Neither lookup replaces Sub-step 2A's trajectory diagnosis — they add named labels and corpus-validated fixes on top of it. When multiple failure signatures are matched in Lookup 2, apply the priority rules in **5B-5** to determine which is primary.

| 2A result | 2B result | Output |
|---|---|---|
| Pass | Winner template match | **PASS.** Template [X] confirmed — corpus-validated, N winning scripts. |
| Pass | No template match | **PASS — Novel construction.** Required states delivered at all three boundaries. No named template match — this construction has not appeared in the analyzed corpus, but state requirements are met. Required states are base-level (defined across all templates for this base); a novel path that delivers the correct states is a clean pass. |
| Fail | Failure signature match | Fails at [stage], beat [N]. Failure Signature [Y] — validated fix from corpus. If singleton cluster: append "PROVISIONAL — based on 1 script only. The state failure diagnosed above is definitive regardless of pattern confidence." |
| Fail | No failure signature match | Fails at [stage], beat [N]. Novel failure — no named signature match. Custom diagnosis from Sub-step 2A is the complete output. State failure is definitive regardless of pattern match status. |

---

### Step 3 — Verdict

**Trajectory diagnosis** *(from Sub-step 2A — always present):* Which stage boundary failed? At which exact beat did the character or listener state deviate from the required path? State both character and listener state failures explicitly. If the arc passes all boundaries: confirm the delivered states at each boundary. This field is always present — it is not optional or conditional on a pattern match being found.

**Template match** *(from Sub-step 2B):* Which winner template (5B-1) does this arc most closely resemble? At which stage does it diverge from the template's required path? If arc passes but no template applies: write "Novel construction — states correct, no named corpus precedent."

**Failure match** *(from Sub-step 2B):* Which failure signature(s) (5B-3 / 5B-4) does this arc trigger? If multiple: which is the root cause and which are downstream effects? (Per 5B-5 priority order, once derived.) If arc fails but no signature matches: write "Novel failure — see trajectory diagnosis above."

**Merge arrival state:** The specific listener state AND character state this arc delivers to the merge. For listener: what they are holding, what question they are leaning toward, what they must not already know. For character: her internal emotional state at the exact merge moment — what she knows, doesn't know, expects. Write both explicitly. If either matches a named failure state in `failure_signatures.md`, name the match.

**Pass / Fail:** Single gate — does the arc deliver forward-lean urgency at the merge? A named failure state = fail.

---

### Independent diagnosis rule

**A PS failure (Step 1) and a Q1 failure (Step 2) are independent diagnoses. Surface both separately. Never collapse them.**

A writer can have a correct Q1 arc attached to a broken PS — the Q1 is still correct; the PS is the fix.
When both fail: explain the compounding effect. E.g.: "Your PS delivers a grief entry state. Your Q1 arc then attempts to build forward-lean urgency from grief — which requires Opening-stage recovery work your current beats don't do. Fix the PS first; if the Q1 arc is otherwise sound, the urgency problem may resolve on its own."

---

### PS evaluation vs Q1 evaluation — same currency, different scope

| | PS evaluation (Step 1) | Q1 arc evaluation (Step 2) |
|---|---|---|
| **Structure** | Entry-level: evaluates one stage output | Arc-level: three stage boundaries |
| **Currency** | Listener state, forward question, irony type | Same |
| **Data source** | 5B-4 PS patterns + PS failure signatures | 5B-1 Q1 templates + 5B-3 Q1 failure signatures |
| **Output** | PS EXIT STATE: listener entry state (primary) + character entry state (consistency check) | Merge arrival state: listener state + character state the base receives |
| **Checks** | 5 checks (PS_primary, listener+character entry state, forward question, irony, compatibility) | Sub-step 2A: 3 stage boundaries × 3 dimensions (CHARACTER state + LISTENER state + active question); Sub-step 2B: winner template check + failure signature check (after all boundaries) |

The PS evaluation is a scoped evaluation of a single stage. The Q1 evaluation is a chained evaluation across three stages. They use the same diagnostic language and the same state currency. The PS evaluation output BECOMES the Q1 evaluation starting state — they are sequenced, not parallel.

---


---

## LOCKED DECISIONS GOVERNING THE TOOL (verbatim rows)

| # | Decision | Locked |
|---|---|---|
| 14 | **Arc stages as structure; PS Stage feeds Opening Entry; Entry/Progression/Exit per stage for both character and listener; beats are illustrative paths — not requirements.** Templates have a PS Stage (pre-Q1) plus three Q1 stages: Opening / Midpoint / Pre-merge. PS Stage captures: LISTENER entry state at Q1 beat 1 (from PS exit state) and CHARACTER entry state at Q1 beat 1 (from beat table beat 1 underlying_emotion). Each Q1 stage specifies CHARACTER ARC and LISTENER ARC, each with Entry / Progression / Exit: Entry chains from the previous stage's Exit (or from PS Stage for Opening); Progression is the specific emotional shift that amplifies stakes within the stage; Exit is the required state at stage end. Stages chain: Opening Exit → Midpoint Entry → Midpoint Exit → Pre-merge Entry → Pre-merge Exit = merge arrival state. Beat paths are illustrative (examples of what commonly produces the required state) — never requirements. The tool checks: "did this arc arrive at the required character and listener state at each stage boundary?" | 2026-07-29 |
| 19 | **Mode 1 evaluation sequence — locked (2026-08-04).** When a writer submits beats + optional PS + base selection, the tool evaluates in this fixed three-step sequence: (1) PS evaluation first if PS is present — five checks: PS_primary, listener entry state (primary, from PS exit) + character entry state (consistency check, from Q1 beat 1 underlying_emotion) matched against winner patterns AND failure signatures, forward question quality, irony type, promise compatibility with base; outputs PS EXIT STATE (listener state + character state entering Q1 beat 1); (2) Q1 arc evaluation using PS EXIT STATE as starting state — three arc stages (Opening / Midpoint / Pre-merge), each checked for both CHARACTER ARC and LISTENER ARC against winner templates (5B-1) and failure signatures (5B-3); (3) verdict — template match, failure match, merge arrival state (listener + character), Pass/Fail. PS failure and Q1 failure are independent diagnoses. If no PS submitted: use cold-start entry states for the selected base. Full specification: Section 5C. | 2026-08-04 |
| 20 | **Mode 1 output architecture — locked (2026-08-18).** The tool has TWO orders and they are never the same: an internal **working** order (pre-analysis R1–R4, then Steps 1/2/3 — never shown to the writer) and a **published** order of six sections, §0 Before we start → §1 Confirm the merge point → §2 The verdict → §3 What to fix → §4 Your beats line by line → §5 Why. Verdict and fixes precede all evidence; the beat table sits below the fixes. **The merge point is determined in exactly one place (§1), with a hard gate** — a second auto-detection block inside Sub-step 2A was found and deleted; it had been silently defeating the §1 confirmation added in `f1f0b55`. **Fix scope is defined by the counting test** — the beats the writer must CHANGE, never the beats displaying the symptom (Section 4B). **Suggestions carry a scope** — Beat / Pattern / Stage — and Pattern scope writes one suggestion plus a conversion list rather than one per affected beat (Section 4C). **Reading order is fixed** — beats → boundaries → pattern → verdict → suggestions → table — because committing to per-beat judgments before the boundary checks changes the diagnosis. Grounds: a full review of 8 real tool outputs found the tool was not reproducible (five runs of one submission → five different diagnoses, including opposite instructions on the same beat). Sections 4A–4E carry the full specification. | 2026-08-18 |
| 21 | **The exemplar rule + the state-once rule — locked (2026-08-18).** Two changes driven by writer feedback that the output was "confusing them instead of highlighting the right problems and giving their solutions." **(a) Exemplar rule — supersedes the no-new-beat-content prohibition** (previously in LD #9, Section 4C, Section 5B, and the Phase 3 spec; all five locations updated together). Every fix must carry one labelled example of the beat's *shape*: permitted are short prose showing register and POV, an example closing line for a PS fix, and one-line shape examples per missing beat type; prohibited are new named characters, new plot events, scene-specific dialogue, or anything presented as the beat to copy. Build only from material the writer already supplied. Writing the writer's actual beats remains Mode 3. Grounds: constraint fields alone were unusable — "Talia ends actively choosing to vanish rather than disappearing off-page" is precise and tells a writer nothing to write, whereas the earlier format's "one beat of her absorbing a casual cruelty, thinking nothing more than 'get through today'" was directly actionable. **(b) State-once rule.** Every finding is stated in full exactly once, in §3; §2 names it in one line, §4 points at it, §5 evidences it, none re-explain it. Grounds: a single finding ("Talia is absent from beats 6–10") appeared eleven times across §0, §2, §3, the beat table and six fields of §5 — writers could not tell three problems from eleven. Target output length for a 10-beat submission with 3 fixes: ~1,200 words. **(c)** §0 narrowed to scope decisions only, with a retained merge-choice exception; §5 cut from six fields to two. | 2026-08-18 |
