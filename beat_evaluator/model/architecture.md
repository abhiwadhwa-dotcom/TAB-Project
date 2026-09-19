# TAB Beat Evaluator — Architecture

**Status:** Phase 2 COMPLETE. Phase 3 (tool build) COMPLETE — system_prompt.md deployed to Claude.ai Project. Knowledge base split into 13 focused files (see Locked Decision #15 update below) in `beat_evaluator/model/knowledge_base/`. Smoke testing complete (4 tests — A, B, C, C-2 — all evaluation logic confirmed correct).

**Output format rework COMPLETE (2026-08-18).** All 6 original rework issues (R1–R6) resolved, plus 8 further issues found during a full review of 8 real tool outputs (3 distinct submissions, one run 5 times). See `beat_evaluator/tool/rework_tracker.md` for per-issue resolutions and Sections 4A–4E below for the revised format. Two defects found in this file and corrected: the beat table had drifted to 6 columns against Locked Decision #7, and fix scope was never actually defined. **The critical finding was reproducibility, not format** — five runs of one submission produced five different diagnoses, including opposite instructions on the same beat. Root causes (duplicate merge point detection; pipeline order affecting diagnosis; undefined fix scope) are fixed; **re-run verification is the next required step and has not yet been done.**
**Last updated:** 2026-08-14
**Location:** `beat_evaluator/model/` — separate from Diagnostic Tool in `diagnostic/model/`

**PHASE START RULE (LOCKED 2026-07-28):** Before starting any phase, show the user the complete
phase plan (all phases + steps, as in Section 11) and discuss before proceeding. Never begin
a phase without this review step.

---

## LOCKED DECISIONS — READ THIS BEFORE CHANGING ANYTHING

These decisions are locked. Before proposing any change, cite the specific reason and
get explicit confirmation from the user.

**What is locked here:** methodology, output format, build order.

### ARC IDENTIFICATION COMES FROM THE BODY, NOT THE HANDOVER — LOCKED 2026-09-15 (Abhi)

**No question that names an arc may read the merge scene, the handover door, or the beat before one.**
Where an arc stops is the writer's choice: Template A's own page lists "Where the Q1 ends" under
*choices, not rules*, one arc's winners end in six different places, and the errand that puts her at
the door is run by two different arcs' winners. Three questions were withdrawn during the build for
breaking this rule, each after a trace rather than a hunch — the errand question, the
"ends-at-the-door-or-builds-from-it" question, and "does the Alpha perceive her" as the first split.

**The arc is named by asking questions of the arc's body, and the answers eliminate rather than score.**
No weights, no totals, no fractions — comparing a submission against one arc's requirement list and
then another's produced two numbers with different denominators that were never comparable. A tie names
both arcs and the one question that would decide between them.

**The questions live in the prompt; the answers live in the knowledge base.** `arc_routing.md` is the
eighth knowledge file and is read before any arc's section is opened. The prompt specifies routes; the
routing file carries the story content. Anything else reverses the standing rule about story criteria
in the prompt.

**Acceptance test for any change to routing:** every arc must have exactly one route, every winner of
every arc must reach its own arc, and each base must carry a named "no established arc" outcome so
nothing falls through. Trace it against every winner; do not assume it.

### ROF-F IS TWO ARCS — LOCKED 2026-09-15 (Abhi)

**ROF-F1, the hunt** (RCPI5956, RCPI6370) and **ROF-F2, the stolen recognition** (RCPI6088/RCPI6975 as
one story, RCPI6390). Their five members disagree on where the Alpha's pull lands when it first fires,
which is the most discriminating question in the corpus. Each arc has its own section in
`winner_templates.md` and in `relationships.md`, with full header parity against every other arc.
**The whole ROF-F failure list belongs to ROF-F1** — all ten losers were re-read and all ten aim there.
**ROF-F2 has no tested loss** and joins ROF-B and ROF-G in that state.

### FITP-T5 IS NOT A ROUTING DESTINATION — LOCKED 2026-09-15 (Abhi)

Its four winners agree on nothing that identifies the arc, so no shared requirement exists to hand a
writer. An arc reaching it is told it matches no established arc. Its four scripts are being re-placed.

### KNOWLEDGE FILES CARRY NO EDIT HISTORY — LOCKED 2026-09-15 (Abhi)

**A knowledge file states its subject, never its own history.** No dates, no "CORRECTED", no
"previously said", no note recording a rename. Where a correction carries a load-bearing fact, the fact
is rewritten in the present and the framing is dropped; where an entry describes something that no
longer exists, it is deleted. Same mechanism as the rule about prohibitions in format sections: a
reader spends attention on what the file used to say. 69 such annotations were removed on the day this
was locked. File-header provenance ("read from all 11 member scripts in full") is not history and stays.

**What is NOT locked here:** evaluation rules, state tracking, failure mode taxonomy,
winning pattern map, suggestion priority. Those are Phase 2 deliverables. See Section 5B.

| # | Decision | Locked |
|---|---|---|
| 1 | **Beat-based approach, not discriminant analysis.** The old 4-lever/discriminant model largely failed against A4 scripts. This tool reasons from beat pattern knowledge built pair by pair. | 2026-07-24 |
| 2 | **Evaluation content derives AFTER all planned pairs are read.** Do not finalize evaluation gates, state tracking framework, failure mode taxonomy, or suggestion priority until all pairs are analyzed, learnings are complete, and patterns can be weighed and clustered. Current status: Phase 1, 10 pairs done. | 2026-07-25 |
| 3 | **Build order: Mode 1 → Mode 2 → Mode 3.** Mode 3 cannot be built until Mode 1 works reliably. Mode 2 is Mode 1 + beat extraction from prose (same engine). | 2026-07-25 |
| 4 | **Mode 3 writing approach: 3-5 best-matching winning scripts as generation examples.** When the tool writes a Q1, it finds the winning scripts whose beats most closely match the writer's aligned beat plan and uses those as reference. | 2026-07-25 |
| 5 | **PS analysis integrated into pair format (starting Pair 10).** Every beat pair includes a PS analysis section: winning PS identified via column AN, full text read verbatim, emotional frame and listener entry state captured, comparison written. PS evaluation rules derive from pair learnings in Phase 2 — same process as Q1 rules. PS-only scripts are analyzed as full arcs, not headers. | 2026-07-25 |
| 6 | **Merge entry point pass: planned one-time analysis, not indefinitely deferred.** Read ROF kitchen, ROF towel, and FITP hospital merge entry points; document what listener state each requires. Done once per base, not per script. Once mapped, merge readiness slots into all three modes as a base-specific gate: writer selects base → tool checks if the listener state the beats build toward matches what that base entry point requires. | 2026-07-25 |
| 7 | **Output format: 5-column beat table + overall verdict.** Format is fixed. Content of the verdict fields (pattern match, failure mode label) derives from Phase 2 rules — but the format itself does not change. | 2026-07-24 |
| 8 | **This tool is fully separate from the Diagnostic Tool (`diagnostic/model/`).** Do not reference lens_rules.md, lens_levers.md, the 12-lens framework, or tool_architecture.md when building or modifying this tool. Different purpose, different methodology, different pipeline stage. | 2026-07-25 |
| 9 | **Phase 3 (Mode 1) output — superseded by Locked Decision #21 (2026-08-18).** Originally: three parts (beat table + verdict + structural fix), structural only, no new beat content. The output is now six sections (§0–§5, LD #20) and the no-new-beat-content prohibition is replaced by the **exemplar rule** (LD #21): every fix carries one labelled example of the beat's shape. Mode 3 remains the boundary for writing the writer's actual beats. | 2026-07-29 / superseded 2026-08-18 |
| 10 | **Phase 3 validation: smoke test (not back-test on 128 tables).** 128 beat tables are from finished scripts — wrong data type for validating a writer beat plan tool. Validation is: (a) 2-3 synthetic beat plans confirm the engine fires; (b) one real writer on a real beat plan is the usability gate. | 2026-07-29 |
| 11 | **Mode 3 interaction loop: two-level response, two full tables.** During beat iteration, tool gives quick judgment + downstream check (not a full re-run) on each alternate beat. Full table re-runs exactly twice: (1) on original submission — diagnosis; (2) when arc fully passes — confirmation showing why each beat works. Nothing in between. | 2026-07-29 |
| 12 | **Pre-workflow 7-point checklist (mandatory before every workflow launch).** Before starting any workflow, show the user all 7 points filled in for that specific workflow: (1) Exact scope — which scripts, how many, exclusions; (2) Agent structure — total agents, concurrency cap, tool call cap per agent, behaviour at cap; (3) What each agent does step by step — what is pre-computed vs fetched, what is written and where; (4) Failure handling — whether failed agents block others, what state is left, how failures surface; (5) Update/upload trigger — when inventory.json and sheet are updated, what happens if workflow crashes mid-phase; (6) Verification plan — file count check, how many scripts to spot-check and which; (7) What can go wrong — known failure modes and what manual follow-up looks like. Do NOT launch the workflow until the user gives explicit go-ahead after seeing these 7 points. | 2026-07-29 |
| 13 | **Post-workflow verification: show full output for 2 scripts.** After every workflow completes, display the full output (complete JSON / extraction table) for 2 scripts — one from each group if the workflow had phases. This is mandatory, not optional. The user reviews these to confirm quality before the results are treated as done. | 2026-07-29 |
| 14 | **Arc stages as structure; PS Stage feeds Opening Entry; Entry/Progression/Exit per stage for both character and listener; beats are illustrative paths — not requirements.** Templates have a PS Stage (pre-Q1) plus three Q1 stages: Opening / Midpoint / Pre-merge. PS Stage captures: LISTENER entry state at Q1 beat 1 (from PS exit state) and CHARACTER entry state at Q1 beat 1 (from beat table beat 1 underlying_emotion). Each Q1 stage specifies CHARACTER ARC and LISTENER ARC, each with Entry / Progression / Exit: Entry chains from the previous stage's Exit (or from PS Stage for Opening); Progression is the specific emotional shift that amplifies stakes within the stage; Exit is the required state at stage end. Stages chain: Opening Exit → Midpoint Entry → Midpoint Exit → Pre-merge Entry → Pre-merge Exit = merge arrival state. Beat paths are illustrative (examples of what commonly produces the required state) — never requirements. The tool checks: "did this arc arrive at the required character and listener state at each stage boundary?" | 2026-07-29 |
| 15 | **Phase 2 output: two source files (winner_templates.md, failure_signatures.md), split into 13 focused files for tool delivery (2026-08-14 update).** Source files: the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS) = Q1 winning templates (the winner-templates file for the base) + winning merge targets (the corresponding knowledge-base file success half) + PS winning patterns (the corresponding knowledge-base file winner side). the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS) = Q1 failure signatures (the failures file for the base and stage) + wrong merge arrival states (the corresponding knowledge-base file failure half) + PS failure signatures (the corresponding knowledge-base file loser side). **Split (2026-08-14):** Both source files were split into 13 smaller focused files in `beat_evaluator/model/knowledge_base/` for Claude.ai Project knowledge base upload. Split rationale: the source files (3,942 + 4,295 lines) caused unreliable model navigation — different models/writers received different analyses from the same beats. Split logic: winner templates → per-base files (rof_winner_templates.md, fitp_winner_templates.md); merge targets → per-base files (rof_merge_targets.md, fitp_merge_targets.md); failure signatures → per-base-per-stage files (rof_failures_opening/midpoint/premerge.md, fitp_failures_opening/midpoint/premerge.md); seeds → failure_seeds.md; PS content → ps_winner_patterns.md, ps_failure_signatures.md. Largest post-split file: 1,192 lines (down from 3,942). System prompt (system_prompt.md) references all 13 by name with exact file routing per base + stage. | 2026-07-29 / updated 2026-08-14 |
| 16 | **Phase 2 execution: grouped synthesis agents, one per base per workstream.** Each agent reads one base's files (not all bases at once) and produces output in the exact format specified in the corresponding knowledge-base file/the corresponding knowledge-base file/the corresponding knowledge-base file/the corresponding knowledge-base file. Group size target: 10-20 scripts per agent. After each workstream completes, output is reviewed together before the next workstream starts. Total agents across all 4 workstreams: ~14. | 2026-07-29 |
| 18 | **Phase handoff correction (mandatory, 2026-08-04).** Before starting any new phase, audit the prior phase's output documents for stale text, script count mismatches, ToC placeholders that should now be filled, and structural gaps. Apply all corrections as part of the phase transition step — not deferred. This includes: replacing ToC placeholder sections with actual cluster/entry names; correcting rationale text where counts don't match final assigned scripts; adding named skeleton headers to output files before writing agents run. Corrections to prior phase output are the FIRST task of the next phase. Precedent: the corresponding knowledge-base file Phase 2 → Phase 3 handoff required updating failure_signatures.md ToC and fixing three stale "why cluster" count mismatches in phase2_cluster_map.json. | 2026-08-04 |
| 19 | **Mode 1 evaluation sequence — locked (2026-08-04).** When a writer submits beats + optional PS + base selection, the tool evaluates in this fixed three-step sequence: (1) PS evaluation first if PS is present — five checks: PS_primary, listener entry state (primary, from PS exit) + character entry state (consistency check, from Q1 beat 1 underlying_emotion) matched against winner patterns AND failure signatures, forward question quality, irony type, promise compatibility with base; outputs PS EXIT STATE (listener state + character state entering Q1 beat 1); (2) Q1 arc evaluation using PS EXIT STATE as starting state — three arc stages (Opening / Midpoint / Pre-merge), each checked for both CHARACTER ARC and LISTENER ARC against winner templates (the winner-templates file for the base) and failure signatures (the failures file for the base and stage); (3) verdict — template match, failure match, merge arrival state (listener + character), Pass/Fail. PS failure and Q1 failure are independent diagnoses. **A PS failure never blocks a Q1 `PASS`** — a correct arc attached to a broken PS is reported as a passing Q1 plus a PS fix, as two verdicts stated separately. *(Clarified 2026-08-20.)* If no PS submitted: use cold-start entry states for the selected base. Full specification: Section 5C. | 2026-08-04 |
| 21 | **The exemplar rule + the state-once rule — locked (2026-08-18).** Two changes driven by writer feedback that the output was "confusing them instead of highlighting the right problems and giving their solutions." **(a) Exemplar rule — supersedes the no-new-beat-content prohibition** (previously in LD #9, Section 4C, Section 5B, and the Phase 3 spec; all five locations updated together). Every fix must carry one labelled example of the beat's *shape*: permitted are short prose showing register and POV, an example closing line for a PS fix, and one-line shape examples per missing beat type; prohibited are new named characters, new plot events, scene-specific dialogue, or anything presented as the beat to copy. Build only from material the writer already supplied. Writing the writer's actual beats remains Mode 3. Grounds: constraint fields alone were unusable — "Talia ends actively choosing to vanish rather than disappearing off-page" is precise and tells a writer nothing to write, whereas the earlier format's "one beat of her absorbing a casual cruelty, thinking nothing more than 'get through today'" was directly actionable. **(b) State-once rule.** Every finding is stated in full exactly once, in §3; §2 names it in one line, §4 points at it, §5 evidences it, none re-explain it. Grounds: a single finding ("Talia is absent from beats 6–10") appeared eleven times across §0, §2, §3, the beat table and six fields of §5 — writers could not tell three problems from eleven. Target output length for a 10-beat submission with 3 fixes: ~1,200 words. **(c)** §0 narrowed to scope decisions only, with a retained merge-choice exception; §5 cut from six fields to two. | 2026-08-18 |
| 20 | **Mode 1 output architecture — locked (2026-08-18).** The tool has TWO orders and they are never the same: an internal **working** order (pre-analysis R0–R4, then Steps 1/2/3 — never shown to the writer) and a **published** order of seven sections *(amended 2026-08-20 — was six; §2A restored at Abhi's direction so the tool can be tested at full fidelity before any presentation trim is decided)*, §0 Before we start → §1 Confirm the merge point → §2 The verdict → §2A The full diagnosis → §3 What to fix → §4 Your beats line by line → §5 Why. **Field routing is specified in Section 4F** — every corpus field carries a role (diagnose / prescribe / both) and a destination; an unrouted field is a dropped field. Verdict and fixes precede all evidence; the beat table sits below the fixes. **The merge point is determined in exactly one place (§1), with a hard gate** — a second auto-detection block inside Sub-step 2A was found and deleted; it had been silently defeating the §1 confirmation added in `f1f0b55`. **Fix scope is decided by THE SCOPE PROCEDURE** — the corpus's own stored `FIX SCOPE` field first, then the stage gates; the counting test that briefly displaced them is retired (Section 4B, amended 2026-08-20 at Abhi's direction after a live run under-scoped a five-beat removal to BEAT-LEVEL). This amends the fix-scope clause only; #20's grounds — the eight-output reproducibility review — bear on the output architecture and are untouched. **Suggestions carry a scope** — Beat / Pattern / Stage — and Pattern scope writes one suggestion plus a conversion list rather than one per affected beat (Section 4C). **Reading order is fixed** — beats → boundaries → pattern → verdict → suggestions → table — because committing to per-beat judgments before the boundary checks changes the diagnosis. Grounds: a full review of 8 real tool outputs found the tool was not reproducible (five runs of one submission → five different diagnoses, including opposite instructions on the same beat). Sections 4A–4E carry the full specification. | 2026-08-18 |
| 17 | **Workflow retrospective on phase lock (mandatory, pipeline-only gate added 2026-08-02).** When any Phase 2 workstream (or any major workflow phase) is marked complete and locked, a retrospective `.md` file must be created in `beat_evaluator/workflows/` before the session closes — but ONLY if the workstream's output is read directly by a downstream synthesis workflow or by the tool itself. Exploratory steps and research passes whose output is not consumed by any workflow are excluded. Gate question: "Does a Phase 2 agent or the tool read this output file as data?" If no → no retrospective. The retrospective is show-agnostic — methodology level only, no character names, no script codes, no show-specific content. It documents: (1) what the phase produced and why; (2) the working data methodology; (3) the workflow structure and agent prompt patterns that worked; (4) confirmed failure modes and their fixes (not abandoned approaches); (5) translation to the next workstream. Purpose: replication on a different show without reinventing the approach. Template: `beat_evaluator/workflows/RETROSPECTIVE_TEMPLATE.md`. Precedent for exclusion: pair analysis (beat_learnings.md) — no Phase 2 agent reads it, all read beat table JSON directly. Its retrospective was written and deleted as noise. | 2026-07-31 |

---

## 1. Purpose

Writers spend ~2 days per script: 1 day writing the Q1, 1 day breadcrumbing the merge.
Most fail not because the Q1 idea is bad, but because the Q1 does not deliver the right
listener state at the merge point. This tool catches that failure before any spend.

**Who it is for:** Writers. Pre-script (beat plan) or post-script (finished Q1).

**What it is not:** A diagnostic tool. It does not use performance metrics, does not
produce WINNER/REWORK/KILL verdicts, and does not require data from Meta. It is a
creative feedback tool built from beat pattern knowledge.

---

## 2. Three Modes (build order is fixed — Mode 1 first, Mode 3 last)

**Mode 1 — Beat plan (pre-script)**
Writer submits their intended beats as bullet points + base selection (FITP / ROF / etc.).
Tool evaluates the arc before any prose is written. Writer revises beats, re-submits.
Catches structural failures before a day of writing.

**Mode 2 — Finished script (post-script)**
Writer submits a completed Q1 (or full script). Tool auto-extracts beats from the prose,
then runs the same evaluation as Mode 1. Output is identical.

**Mode 3 — Collaborative writing (deferred — build after Mode 1 and Mode 2 work)**
Writer submits beats → tool gives feedback → writer and tool align on the beats using
corpus learnings as backing → once aligned, tool writes the Q1.

**How Mode 3 generates the Q1:**
Find the 3-5 winning Q1s from the knowledge base whose beats most closely match the
writer's aligned beat plan. Use those winning scripts as generation examples (voice,
structure, density). Generate the Q1 toward the merge point's required listener state.

Mode 3 requires:
- A validated evaluator (Mode 1 working reliably) — it can't write what it can't evaluate
- A reference library of winning Q1s per base (from beat_learnings.md analyzed pairs)
- Merge-point-specific listener state targets (still being built — see deferred features)

---

## 3. Knowledge Base

The tool's evaluation rules come from `beat_evaluator/model/beat_learnings.md` —
the running record of winner/loser pair analysis.

As of 2026-07-25: 10 pairs analyzed, learnings A–Z extracted (Y withdrawn).
Phase 1 observations recorded in Section 5A. Phase 2 will derive evaluation rules
from the complete picture once all planned pairs are read.

**This is the key difference from the old approach:** evaluation rules are not derived
from statistics on the full corpus. They come from understanding WHY the listener stops
leaning in — beat by beat, pair by pair. The tool grows stronger as more pairs are added.

---

## 4. Output Format (locked — format only, content derives from Phase 2)

### 4A. Beat Table (5 columns — fixed format)

| # | Your beat | What Talia feels | What the reader feels | Open questions | → |
|---|---|---|---|---|---|

> **Relabelled 2026-08-18.** Same data, writer-facing labels. "Underlying emotion (character state)" and "Listener state" are evaluation vocabulary; writers read them as jargon. The → column carries the fix number only, never a sentence. A reading instruction is printed above the table: *"Scan the 'What Talia feels' column first — a run of blank cells is exactly where you've lost her."* When the protagonist is not on the page, the cell is "—" and nothing else: the visual run of dashes is the finding, and annotating each one restates it.

> **Corrected 2026-08-18.** This section previously showed a SIXTH column, `Suggestion + Why`, contradicting both its own "5 columns" heading and Locked Decision #7 (2026-07-24), which locked a 5-column table. The 6th column was drift. It is removed: suggestions now live in output section §3 as anchored blocks, never inside a table cell. Evidence: across 8 reviewed tool outputs, the six-column format produced 600–700 word table cells and was the single largest source of reader fatigue. Suggestion *length* is not the problem and is not being cut — suggestion *location* was.

**Columns 1–3** = tool's read of each beat. Shows its work. Auditable — writer can
see if the tool misread a beat before trusting the judgment. **Col 2 "Underlying emotion (character state)"** = the character's internal emotional register at that beat. Both terms are intentional: "underlying emotion" is the writer-facing label (what the character is feeling beneath the action); "character state" is the evaluation label (what the tool tracks to assess CHARACTER ARC in Section 5C Step 2 and CHARACTER entry state at Q1 beat 1 in the PS Stage — Locked Decision #14). Same data, two labels for two audiences. This column format applies identically in Mode 1 (beat plan) and Mode 2 (finished script, Phase 4) — both modes produce the same beat table output.

**The `→` column** = **the fix number only, never a sentence** *(reconciled 2026-08-20 — a "Problem" column was described here; the 4A table has none)*. Blank if clean. If not clean: name which channel fails in a few words and point to where the reasoning lives — e.g. *"Character absent — see Fix 1"*. The substantive diagnosis of both tracks still happens, and is still mandatory, but it lives in the §3 suggestion block, not in this cell. Never diagnose listener state alone. Repeating the same short label across consecutive beats is correct and expected — each beat gets its own row and its own read.

Also tracked per beat: **open thread count** — how many unresolved questions the
listener is actively carrying. Tracked cumulatively and displayed in the table's own **Open questions** column *(reconciled 2026-08-20)*, not as an annotation inside another column (e.g., "…holding forward-lean urgency toward the
ritual [threads: 2]"). This number feeds the active question check at each stage
boundary in Section 5C Step 2 — a thread count that drops to zero mid-arc without
a new thread opening is a forward-lean collapse, regardless of whether the emotional
posture looks correct.

**Thread count rules (added 2026-08-18):** the count must be an actual number reflecting the beats as submitted. Conditional counts (`[threads: 3 if the frame is installed; 1 if not]`) and ranges (`[threads: 0–1]`) are prohibited — the tool counts what the writer wrote, not what they might write after a fix. A legend line is printed directly above every beat table: *"[threads: N] = how many unresolved questions the reader is actively holding after this beat."*

### 4B. Overall Verdict (after the table)

**Arc trajectory summary — PUBLISHED in §2A** *(restored 2026-08-20, second sitting. The 2026-08-18 deletion reasoned that it restated a fix. That is true of the finding and false of the evidence: a fix says "do X", the grid says "this gate required Y and your beats delivered Z". Deleting the grid removed the second along with the first, and the writer was left with instructions whose basis they could not see. The state-once rule is unchanged — it forbids restating a FINDING, not showing the gate a finding came from.)*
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

- **Trajectory diagnosis** *(from Sub-step 2A — always derived; PUBLISHED in §2A as of 2026-08-20)* — which specific beat(s) caused the state deviation identified in the overall arc flow, at which stage boundary, and what the delivered character + listener states were. Present for every arc regardless of whether a pattern match was found.
- **Template match** *(from Sub-step 2B)* — which winner template (the winner-templates file for the base) this arc most closely resembles and at which stage it diverges, if at all. If arc passes but no template matches: "PASS — Novel construction. Required states delivered at all three boundaries. No named corpus template."
- **Failure match** *(from Sub-step 2B)* — which failure signature(s) (the failures file for the base and stage; `ps_failure_signatures.md` for PS) this arc triggers, named by their exact library label. If multiple, name the root cause first. If arc fails but no signature matches: "Novel failure — see trajectory diagnosis above." Plain-language explanation of what broke follows: which stage, what the character and listener state failures were, why it prevented merge arrival. (Priority order: `ps_q1_mapping.md` Section 2.) If signature is a singleton cluster: name the one script it rests on and write it at full depth — **no PROVISIONAL flag** *(amended 2026-08-30)*. The state-failure diagnosis is definitive regardless of pattern confidence.
- **Fix scope** *(derived by THE SCOPE PROCEDURE below — corpus authority restored 2026-08-20)* — one of three buckets. Must always be stated — never omit, never vague:

  **THE SCOPE PROCEDURE (load-bearing — read in order; the first tier that resolves it decides).**

  **Tier 1 — a matched failure signature's stored `FIX SCOPE` is authoritative.** The failure files carry 28 of these fields, each written from reading the scripts in that cluster. Where one or more signatures fired, read the root-cause signature's `FIX SCOPE` and use its bucket verbatim. Where two signatures disagree, **the widest scope wins** — an arc-level signature is never downgraded because a beat-level one fired alongside it. Never recompute a scope the corpus already recorded.

  **Tier 2 — no signature matched → THE UNIT TEST.** The bucket is named by **the unit the fix touches** — a beat, a section, or the premise. Never by how far the symptom spreads, and never by how many beats change words: a single missing setup beat leaves every later beat reading wrong, and a deletion changes no words at all. Four steps, in order:

  1. **Name the beats the fix touches.** If any of them render content belonging past the confirmed merge point, those beats come out — then continue. **Overshoot does not by itself set the bucket**; a single beat one past the natural cut point is beat-level, as the corpus records.
  2. **Do those beats sit inside one stage that still stands after the fix?** → **BEAT-LEVEL**.
  3. **Do they constitute a stage, or span a boundary such that a stage is created or destroyed?** → **ARC-LEVEL**.
  4. **Is there a required merge state this premise cannot deliver in any order, at any merge point?** → **CONCEPT-LEVEL**, subject to its gate below.

  **Removal and relocation are changes.** Deleting a beat, or moving one into a different stage, changes that beat. Where a count is stated, count beats *touched*, including beats removed.

  **Price every candidate before assigning a scope.** Fix scope is a property of the *confirmed merge point*, not of the beats alone — the same submission can be BEAT-LEVEL against one merge point and ARC-LEVEL against another. The §1 menu therefore carries each candidate's scope beside it (§4D), and the writer chooses with the cost visible. Never assign a scope to one merge point while a cheaper viable one goes unstated.

  **RETIRED 2026-08-20 — the counting test.** It read: *"Fix scope counts the beats the writer must CHANGE… how many beats have different words in them?"*, and it demoted the corpus's own `FIX SCOPE` fields to a divergence noted in one clause. Two structural defects: a deletion changes no words, so removing five beats counted as zero; and a missing mechanism counted as one insertion however much of the arc it invalidated. On 2026-08-20 a live run scored a five-beat removal as **BEAT-LEVEL** and told the writer that nine beats needed no rewriting while its own rebuilt arc required five of them out. It had been adopted because two reviewed outputs resolved the old precedence inconsistently — which was a reason to state the precedence plainly, not to replace 28 corpus judgments with a test the tool computes for itself.
  - **BEAT-LEVEL**: The arc concept and structure are sound, and the fix is locatable in **specific identifiable beats**. Writing, rewriting, **removing or repositioning** those beats restores the trajectory with no structural change to anything before or after them — a beat sitting in the wrong place, or one beat too many past the natural cut point, is beat-level: it comes out or it moves, and the arc around it stands unchanged. **There is no beat count.** The test is whether the beats sit inside a stage that survives the fix, not how many of them there are; the retired "1–3 specific beats" wording invited counting and conflicted with the corpus, which classes a four-beat section fix as arc-level and a one-beat removal as beat-level on the unit, not the number.
  - **ARC-LEVEL**: The story concept is salvageable but one multi-beat section needs to be restructured — moved, compressed, removed, or reordered within the Q1. Not a single-beat change; a section-level change across a stage. The underlying story idea works if the arc shape is corrected.
  - **CONCEPT-LEVEL**: The story premise itself generates a merge state the base cannot receive, and a different starting premise is required. **Two conditions, doing two different jobs — do not collapse them into one.** *The GATE:* both the character channel and the listener channel fail from the opening and remain wrong through all three stage boundaries; until that holds, concept-level is not available at all. *The DECIDER:* no removal, repositioning or rebuilding of the existing arc resolves the incompatibility, because the damage is produced by the whole concept rather than by any device inside it. **Spread alone never promotes a failure to concept-level** — a single missing opening beat can fail both channels at all three boundaries and still be a one-beat fix, which is precisely why the gate cannot also be the decider. *[Worked instance: `fitp_failures_opening.md`, the time-reversal premise — the corpus's only concept-level entry, and the source of both conditions above. There is NO ROF precedent: this rule permits a concept-level verdict on a ROF arc, but no corpus case stands behind one, so it must be labelled **Theoretical** per the confidence rule and say so in the output.]*

  **Two-channel signal (cross-check only — never the decider):** (a) both character AND listener channels fail from the opening and stay wrong through all three boundaries → CONCEPT-LEVEL signal; (b) both channels on track through at least one boundary, then both fail from a specific beat forward across a multi-beat section → ARC-LEVEL signal; (c) one channel fails at a specific localized beat OR both channels fail at a single identifiable beat → BEAT-LEVEL signal. Where this signal disagrees with Tier 1, **Tier 1 wins** — the corpus read the scripts. Where it disagrees with Tier 2, state both readings and take the **wider** of the two.

- **Writer-facing effort tag** *(added 2026-08-18 — accompanies every individual fix, distinct from the arc's overall fix scope)* — **Decision** (a choice, no writing — e.g. retargeting the merge point), **One beat** (write or revise a single beat), **Rebuild** (a stage needs new beats). Fixes are numbered by **dependency, not severity**: if fixing beat 1 converts beats 3–8 for free, beat 1 is Fix 1. A Decision-tagged fix is never buried in a sub-bullet — in a reviewed output, a near-free "retarget the merge point, no rewrite required" option was hidden inside a suggestion's fifth part.

- **What's working** *(added 2026-08-18 — MANDATORY on every failing arc)* — name the specific beats that are correct and must be preserved, and why. Previously this was requested only on passing arcs, so a writer receiving a FAIL got pure deficit and no idea what to protect. It appeared in 2 of 8 reviewed outputs, both times buried at the bottom.

- **Listener state at merge** — the cumulative emotional posture the listener delivers to the base: what question they are holding, what they are leaning toward, what they must NOT already know
- **Character state at merge** — the character's internal emotional state at the exact merge moment: what she knows, doesn't know, feels, expects. The state the base entry point receives from the character side. Both listener and character states are required — neither alone is sufficient
- **Pass / Fail** — per §5C Step 3: the required-state gates (stage boundaries included), a fired stage failure signature, and the PS rules are the only three sources of a finding.

### 4C. Suggestion Format (scope-driven, outside the table — six parts as of 2026-08-20)

Suggestions live in output section §3 as anchored blocks. They are **not** a table column. They may be long — depth is what gives the writer a real solution — but they are never trapped in a cell.

**SUGGESTION SCOPE — pick one per fix. This determines how the suggestion is organised.** (New — previously suggestions were written per flagged beat with no grouping rule, which produced heavy duplication: one reviewed output wrote eight separate suggestions for a single missing mechanism, five of them saying only "the fix is upstream.")

| Scope | When | Header form | What it contains |
|---|---|---|---|
| **Beat** | One beat produces the failure; fixing it resolves the failure. | *"Beat N — [plain-language problem name]"* | One suggestion. |
| **Pattern** | One root cause whose symptom appears across a range of beats. | *"Beats X–Y (starts at beat X) — [plain-language problem name]"* | **ONE** suggestion at the root beat, plus a **"Then free"** conversion list naming the beats that fix themselves. Never one suggestion per affected beat. |
| **Stage** | An entire stage is missing or misbuilt; new beats must be written. | *"Your [stage name] — [what's missing]"* | Beat types needed, in order, plus an approximate total beat count for the rebuilt arc. |

Pattern scope is the mechanism that prevents the output ballooning.

**SIX PARTS, in this order (reconciled 2026-08-20, second sitting).** This section previously carried *two* decompositions of a fix stacked on each other — a prose list naming five parts and a numbered list of four different ones — and neither included the cheapest change, which §4F routes into §3 and the system prompt requires every fix to open with. All three now agree:

**0. The cheapest change** — `RECOVERY WINDOW` from the matched signature, verbatim. Where the corpus records none, say so plainly and go straight to part 1. **Never compose one.** It comes first because a writer who meets the full structural fix first has already concluded the job is bigger than the corpus says.
**1. What's wrong** · **2. Why it breaks the story** · **3. What to write instead** (with the constraint block) · **4. The kind of beat this is** (exemplar) · **5. Don't**.

Expanded below. Expanded:

1. **What's wrong** — what the beat or range currently produces on both channels, and why that is wrong at this position. One or two paragraphs. Both character and listener tracks — never listener alone.
2. **What's needed** — the required state described experientially, as something the writer can picture. Not framework vocabulary.
3. **The constraint block** — five fields, exactly these: **Where** (beat position, or between which beats) · **Talia ends** (the state she must be in when the beat ends) · **Reader ends** (what the reader must be holding when the beat ends) · **Never** (the specific mistake this beat exists to avoid) · **Then free** (Pattern scope only — which beats convert with no rewrite).
4. **Corpus evidence splits by kind** *(clarified 2026-08-20 — this read "corpus evidence lives in §5, not in the fix block", which contradicted §4F)*. **Script codes, CPI figures and script-level comparisons live in §5** — one losing and one winning script, both tracks for each, never listener alone; prose descriptions of listener state; do not cite thread counts for corpus scripts, as those were not recorded.

The old Parts 1–4 (character produced / character needed / listener produced / listener needed) are compressed into new Parts 1–2. Old Part 5 (the fix) becomes the constraint block, which is stricter: it specifies what a beat must *achieve and avoid*, never what it says or depicts. Old Part 6 is retained as new Part 4.

**THE EXEMPLAR RULE — a content test, never a length test (2026-08-20).** There is no word cap; a cap tried in the system prompt is deleted. The example this section cites as *unusable* runs ten words and the one it cites as *actionable* runs fifteen, so length selects against usefulness. Judge only by permitted/prohibited below. Every fix must carry one example showing the *shape* of the beat being asked for, labelled *"an example of the shape — not your beat"*. Permitted: short prose showing register and point of view; an example closing line for a PS fix; a one-line shape example per missing beat type at Stage scope. Prohibited: new named characters, new plot events the writer did not supply, dialogue for their specific scene, or anything presented as the beat to copy — build the exemplar only from material already in the submission. Rationale: the old prohibition existed because the tool does not know the writer's story well enough to write their beats; labelling the example as a shape and sourcing it from the writer's own material meets that concern. Writer feedback was explicit that constraint fields alone were unusable — "Talia ends actively choosing to vanish rather than disappearing off-page" is precise and gives a writer nothing to write.

**Study target — name one on every failing arc.** On a passing arc, §5 names the winner the arc most resembles, which is a different thing. Every failing arc gets a named winner template to study, including when no template matched cleanly: *"No exact match — study [Template] for the arc shape closest to what you're building."*

**Script codes — always paired with a reason to read them.** Codes are retained (writers can look them up) but a bare code on its own is inert. Give code, CPI, and the one thing to look for.

**Scope-sensitive opening (always the very first line of every suggestion — before part 0):** The order inside a fix is: this scope sentence, then the cheapest change, then parts 1–5. The scope sentence sets the writer's expectation of size; the cheapest change tells them the smallest move that satisfies it.
Based on FIX SCOPE from the verdict, open with exactly one of these three sentences:
- If **BEAT-LEVEL**: *"Your arc concept is sound — the following specific beat requires adjustment."*
- If **ARC-LEVEL**: *"Your story concept is salvageable, but this requires structural reorganization of [stage name] — not a single-beat fix. The following describes the section-level change needed."*
- If **CONCEPT-LEVEL**: *"This Q1's core premise is incompatible with the base mechanics — no beat or arc adjustment will resolve the trajectory failure. The following describes what the replacement premise needs to deliver."*

This opening line sets the writer's expectations before any technical content. A writer who reads "beat-level" knows they can iterate on what they have. A writer who reads "arc-level" knows they need to restructure. A writer who reads "concept-level" knows they need to start from a different idea. Never omit, never soften, never blend the buckets — the writer needs an unambiguous signal before reading the fix details.


---

### 4D. Output order (added 2026-08-18 — seven sections as of 2026-08-20, fixed)

**Two orders exist and must never be confused.** The tool's *working* order (pre-analysis R0–R4, then Steps 1/2/3) is internal scaffolding the writer never sees. The *output* order below is what gets written, and it is not the same sequence.

Writers read to answer three questions in order: **is it working**, **how big is the job**, **what exactly do I do**. Evidence comes after all three. The previous output ran evidence → diagnosis → verdict → fix, which is the reverse, and real writers reported information overload and could not tell what to fix.

| § | Section | Contains |
|---|---|---|
| **§0** | What I'm evaluating | **Scope decisions only** — which beats count as the Q1, incomplete-arc notice, unresolved input, and anything that narrows the merge choice. Never a finding. 2–3 lines. |
| **§1** | Confirm the merge point | Detect → menu → confirm. **Hard gate** — no further output until the writer replies. |
| **§2** | The verdict | **The PS line** (mandatory whenever a PS was submitted), Pass/Fail, fix scope, **what's working**, the numbered fix list with effort tags, the stage grid strip. One screen. |
| **§4** | Your beats, line by line | The table, relabelled for writers. Pointers only, no explanation. |
| **§2A** | The full diagnosis | **Restored 2026-08-20 (five blocks deleted on 2026-08-18); the boundary blocks made uniform 2026-08-21, Step 2.** **Three boundary blocks in one identical shape — Opening Exit, Midpoint Exit, Merge Arrival** — each answering its three channels as requirement (quoted, field named) · delivered · verdict · deciding beat, with the cascade shown across them; then the trajectory diagnosis (which beat deviated, at which boundary), the arc-shape paragraph (the template's mechanism and where this arc diverges), and the overall arc flow (the sequence read as one shape). Every numbered diagnostic signal gets its own verdict line here. *(Amended 2026-08-21: the first two boundaries were a ✓/✗ grid and only the third was a block, so only the merge could fail an arc with evidence behind it. The grid is not shortened into the blocks — it is replaced by them, and there is no second place a boundary verdict appears.)* |
| **§3** | What to fix | One block per fix, six parts in order: **the cheapest change → what's wrong → why it breaks the story → what to write instead → the kind of beat this is (exemplar) → don't**, preceded by the scope-sensitive opening line (§4C). The only section that explains anything in full. |
| **§5** | Where this comes from | ~150 words: the losing pattern with two or three individual scripts, each figure copied with its own code — never an assembled range, the winner to study, a second script where one exists, confidence when not Confirmed. |

The beat table sits **below** the fixes deliberately: a writer does not need a table to understand "Talia is absent from beats 3–14" — they wrote the beats.

**THE PS HAS A NAMED HOME — §2's first line (added 2026-08-20).** Whenever a PS was submitted, §2 opens with one line carrying four things: the matched pattern in the writer's own language, whether that pattern can carry a PS-side failure at all, **whether it is compatible with the identified arc shape**, and its PASS/FAIL. Where the PS has its own fix, that fix is numbered into §3's list like every other fix. Rule-by-rule results and the quoted comparison PS stay in §6.

**Never resolve a PS finding by omitting it.** A PS that carries no failure is stated as carrying none — "no failure" is a result, not an absence. Grounds: §4D locked six sections on 2026-08-18 (seven since 2026-08-20, §2A added) and none of them was a PS section, while the prompt went on mandating four PS outputs. On 2026-08-20 a live run ran the full PS evaluation — matched its pattern correctly, checked arc-shape compatibility correctly, examined the opening and closing moves — and published none of it, because there was nowhere in the format for it to go. A requirement with no slot is a requirement that gets dropped, and the drop looks like the tool no longer doing the work.

**Stage grid labels (writer-facing).** Always four stages; row one varies by whether a PS was submitted. **Three rows: Talia · The reader · The open question.** The third was added 2026-08-20 — §5C checks it at every boundary and §4B calls it load-bearing, but the grid carried only two rows, so the one channel that can fail an arc on its own had nowhere to be published. Ticks and crosses retained — the objectivity is the clearest signal in the output.

| Internal name | Writer sees |
|---|---|
| PS exit **or** cold start | How the reader arrives |
| Opening Exit | What your opening beats set up |
| Midpoint Exit | What your middle beats set up |
| Merge Arrival | What hands off into the base story |

The "Needed" column must be written as an experience the writer can picture — *"the reader feels her ordinary day of survival, flat and resigned"* — never as framework vocabulary such as "chronic endurance mode." One "why this matters" line per stage, not per row.

**The grid is mandatory in §2, never optional** *(2026-08-20)*. Row one is where the PS's delivered entry state appears, so an omitted grid removes the PS from the output a second time — which is what happened on 2026-08-20, when both the PS line and the grid were absent from the same run.

### 4E. Writer-facing language (added 2026-08-18)

Internal machinery was shipping to writers in 5 of 8 reviewed outputs. **Never show the writer:** step labels (`R1`–`R4`, `Step 1`, `Sub-step 2A/2B`, `Check 1`); knowledge base file names; snake_case signature labels as bare names; process narration ("Let me read…", "Searched project for…", "Loaded tools", "Viewed a file"); a closing file inventory with line counts; or uncertainty about the tool's own taxonomy. Output begins at §0 — the first character the writer sees is the first line of §0.

**CONFIDENCE RULE.** One label per pattern — **Confirmed** (multiple scripts; cite the count and two or three individual figures, each with its own code — never an assembled range), **Provisional** (one script), **Theoretical** (zero confirming scripts) — stated once in the same sentence as the pattern name and never contradicted elsewhere in the output. One reviewed output headlined a signature as "CONFIRMED MATCH" and described the same signature as theoretical three paragraphs later. For Provisional and Theoretical, append the qualifier once: *"The trajectory problem diagnosed above is definitive regardless — the pattern name is the less certain part."*

---

### 4F. Corpus field routing — diagnose / prescribe / destination (added 2026-08-20)

**Why this section exists.** §11's Phase 3 plan specifies two machines — an evaluator engine that emits *raw findings*, and a formatter that consumes them. The build collapsed them into one pass, so *raw findings* never existed as an object: a field was read, reasoned over, and then either happened to survive into prose or silently did not. An audit on 2026-08-20 found **~350 populated field instances across 14 field types that no output section named**, including `RECOVERY WINDOW` (the corpus's own cheapest change, recorded per failure) and the entire PS construction block. The tool was reading them every run and delivering none of them.

**The routing principle — two different jobs, and a field may hold both.**

- **DIAGNOSE** — the field is a *test*. It is consulted to find, locate and name the failure. Its output is a verdict: delivered / not delivered / not assessable.
- **PRESCRIBE** — the field is *material*. It is consulted to build what the writer should do about the failure. Its output is content.

A field carrying both roles appears **once in each** — once in §2A as the gate that failed, once in §3 as material for the fix. **That is not a violation of the state-once rule.** The state-once rule forbids restating a *finding*; saying "this gate failed" and then "here is what the corpus says to write instead" are two different acts, and collapsing them is what produced diagnosis without remedy. Eight fields are dual-role and are marked `both` below.

**Absence is a routed value, and the four codes split two ways.** Every slot resolves to extracted content or one of `NOT IN FILE` · `DEGRADED` · `NOT APPLICABLE` · `NOT READ`. A field that is neither content nor a declared absence has been dropped, and the run is invalid.

- **`NOT APPLICABLE` is omitted from the output.** It means the case does not arise — a run with no PS submitted does not print twelve "not applicable" lines, and a passing arc does not print an empty fix block.
- **`NOT IN FILE`, `DEGRADED` and `NOT READ` are reported at the destination.** Each means the corpus was consulted and came up short, and the writer needs that to judge how much of the analysis rests on the corpus rather than on inference. Never silently substitute reasoning for a field that returned one of these.

**On a passing arc the prescribe fields have no fix to attach to. They change destination; they are not dropped.** `ILLUSTRATIVE PATHS`, `CANONICAL EXEMPLAR` and `SUPPORTING SCRIPTS` publish to §5 as the construction the arc resembles. `RECOVERY WINDOW`, `STRUCTURAL FIX`, `TEMPLATE NOTE`, `RELATED FAILURES` and `SEVERITY RANGE` resolve to `NOT APPLICABLE` and are omitted. **Every diagnose field still publishes in full to §2A** — a PASS must show its gates, or the writer has a verdict with no evidence behind it.

**Mode 2 uses this routing unchanged.** Per Section 2, a finished script is beat-extracted and then evaluated as Mode 1, with identical output; extraction adds a step before R0 and changes no destination.

**Backend-only is a real destination, not a gap.** Thirteen fields do necessary work and correctly never reach the writer: match keys, base gates, disambiguation binaries, and the base text itself (quotable only from `base_verbatim_extracts.md`). They are marked `backend`.

#### Merge targets — `rof_merge_targets.md` / `fitp_merge_targets.md`

| Field | Role | Consulted at | Destination |
|---|---|---|---|
| `1. BASE ENTRY POINT + WHAT IT ACHIEVES` | diagnose | R2 menu, R3 | `backend` — never quoted; base text comes from `base_verbatim_extracts.md` |
| `2. REQUIRED CHARACTER STATE` | both | R3, merge gate | §2A merge-arrival block (required vs delivered) · §3 constraint "Talia ends" |
| `3. REQUIRED LISTENER STATE` | both | R3, merge gate | §2A merge-arrival block · §3 constraint "Reader ends" |
| the "what must NOT be present" clause | both | merge gate | §2A · §3 the "don't" |
| the unlabelled "what must NOT be resolved" clause | both | merge gate | §2A · §3 the "don't" |
| `4. WHY THIS STATE MAKES THE BASE LAND` | prescribe | R3 | **§3 part 2 — why it breaks the story.** Previously unrouted |
| `5. THE HANDOVER MECHANISM` | both | R3, last-beat check | §2A handover verdict · §3 the final-beat fix |
| `6. MERGE VARIANT SELECTION` | diagnose | R2 detection | §1 the basis clause under each priced candidate |
| `7. WHAT WRONG ARRIVAL LOOKS LIKE` | prescribe | R4 | §3 the "don't", in plain words — never the seed name |
| `8. THE DIAGNOSTIC TEST` | diagnose | Step 2A | §2A one verdict per numbered signal, all of them |

#### Winner templates — `rof_winner_templates.md` / `fitp_winner_templates.md`

| Field | Role | Consulted at | Destination |
|---|---|---|---|
| `Signature Q1 spine` | diagnose | R1 routing | §1 the positive signal the shape was matched on |
| `WHAT THIS TEMPLATE ACHIEVES` | diagnose | R1 | `backend` |
| `UNDERLYING MECHANISM` | prescribe | R1 | §2A template paragraph · §5 one clause |
| `CHARACTER ARC` Exit cells | diagnose | R3, Step 2A | §2A Opening Exit / Midpoint Exit blocks — the quoted requirement on the character channel |
| `LISTENER ARC` Exit cells | diagnose | R3, Step 2A | §2A Opening Exit / Midpoint Exit blocks — the quoted requirement on the listener channel |
| `STAGE TRANSITION SIGNAL` | diagnose | Step 2A boundary detection | §2A how each boundary was located |
| `WHAT BREAKS THIS TEMPLATE` | both | Step 2B | §2A the divergence point · §3 the "don't" |
| `WHY THIS ENABLES MIDPOINT` | prescribe | Step 2A | **§3 part 2 — why the earlier stage had to do its job.** Previously unrouted |
| `WHY THIS ENABLES PRE-MERGE` | prescribe | Step 2A | **§3 part 2.** Previously unrouted |
| `ILLUSTRATIVE PATHS` | prescribe | fix build | **§3 — one corpus path per fix, labelled as a winner's construction, never as the writer's beat.** Previously unrouted |
| `SUPPORTING SCRIPTS` | prescribe | §5 assembly | **§5 a second script to study — take only the "shows uniquely" clause.** Previously unrouted |
| `CANONICAL EXEMPLAR` | prescribe | §5 assembly | §5 study target: code, CPI, the one thing to look for |
| `ARC STAGES` | diagnose | R3, Step 2A | §2A Opening Exit / Midpoint Exit blocks — FITP templates carry their `Entry` / `Progression` / `Exit` structure under this header, in bold rather than plain markdown; read it wherever ROF's per-stage `CHARACTER ARC` / `LISTENER ARC` cells are read |
| `PAIRED PS PATTERN` | diagnose | Step 1 cross-check | `backend` |
| `PS STAGE` | diagnose | Step 1 | `backend` |

#### Q1 failure signatures — `rof_failures_*.md` / `fitp_failures_*.md`

| Field | Role | Consulted at | Destination |
|---|---|---|---|
| `BASE SCOPE` | diagnose | Step 2B gate | `backend` — wrong base, entry does not apply |
| `BEAT PATTERN SIGNATURE` | diagnose | Step 2B match | `backend` |
| `WHAT THIS FAILURE IS` | diagnose | Step 2B | §2 the fix's one-line name |
| `EARLY WARNING SIGNAL` | diagnose | Step 2B | §2A what fired, in the corpus's words |
| `WHERE IT BREAKS` | diagnose | Step 2B | §2A the failing stage |
| `CHARACTER STATE CHAIN` | both | Step 2A corroboration | **§2A trajectory diagnosis · §3 the sequence the fix must restore.** Previously unrouted |
| `LISTENER STATE CHAIN` | both | Step 2A corroboration | **§2A trajectory diagnosis · §3 the sequence the fix must restore.** Previously unrouted |
| `WHY THIS STATE FAILS AT MERGE` | prescribe | Step 2B | **§3 part 2 — why it breaks the story.** Previously unrouted |
| `PS CONTRIBUTION` | diagnose | links Step 1 ↔ Step 2 | **§2 PS line, when the signature names a PS contribution.** Previously unrouted |
| `SEVERITY RANGE` | both | Step 3 | **§2 beside the fix — how bad if left · §3 whether it is worth the rebuild.** Previously unrouted |
| `FIX SCOPE` | diagnose | Step 3 Tier 1 | §2 the scope line — authoritative, per §4B |
| `RECOVERY WINDOW` | prescribe | fix build | **§3 THE CHEAPEST CHANGE — stated before the full fix, always.** Previously unrouted |
| `STRUCTURAL FIX` | prescribe | fix build | §3 "what to write instead" |
| `TEMPLATE NOTE` | prescribe | fix build | §3 adapt, never rewrite. **Measured 2026-08-20: every instance in the ROF set carries usable guidance** (1,221–3,973 characters, in the shape "what a winning arc does" + "what your script does instead" + "the specific change"). A minority open with a confidence caveat, and one declines to name a template because its cluster shares none. **Read the field; report any caveat it carries as a confidence label per the CONFIDENCE RULE. Never treat a caveat as an absence, and never emit `DEGRADED` for a field that has content.** *(A prior claim that 8 of 13 were degraded is not reproducible and was wrong. No cluster is named here on purpose — naming them would hand the tool a base-asymmetric shortlist it could reason from instead of reading the file.)* |
| `RELATED FAILURES` | both | Step 2B disambiguation | `backend` for disambiguation · **§3 the near-miss to avoid while fixing.** Previously unrouted |
| `SCRIPTS + EVIDENCE` | prescribe | §5 assembly | §5 codes + CPI, each copied individually, never an assembled range |

#### PS winner patterns — `ps_winner_patterns.md`

| Field | Role | Consulted at | Destination |
|---|---|---|---|
| `DETECTION SIGNALS` | diagnose | Step 1 match | `backend` |
| `Disambiguation` | diagnose | Step 1 | `backend` — the only objective binaries in the file |
| `BASE ALIGNMENT` | diagnose | Step 1 gate | `backend` |
| `WHAT THIS PATTERN IS` | prescribe | Step 1 | §2 PS line — the pattern in the writer's language |
| `WHY THIS PATTERN WORKS` | prescribe | Step 1 | **§2 PS line, one clause — why this shape earns its result.** Previously unrouted |
| `PS EXIT STATE` | diagnose | Step 1 → Step 2A start | §2A — the entry state the Opening Exit block is measured from |
| `CHARACTER ENTRY STATE COMPATIBLE` | diagnose | Step 1 check 2 | §2 PS line — compatible with beat 1? |
| `LOSING CONTRAST` | diagnose | Step 1 verdict axis | `backend` — the axis differs per pattern; never generalise one |
| `FIRST LINE TYPE` | both | Step 1 | §2A the Move 1 verdict · **§3 PS fix material.** Previously unrouted |
| `FINAL LINE DELIVERY` | both | Step 1 | §2A the final-line verdict · §3 PS fix material |
| `HOW IT BUILDS` | prescribe | fix build | **§3 PS fix — the move-by-move shape.** Previously unrouted |
| `WRITING GUIDANCE` | prescribe | fix build | **§3 PS fix — the corpus's own writing instruction.** Previously unrouted |
| `EXEMPLAR SCRIPTS` | prescribe | §5 assembly | §5 |

#### PS failure signatures — `ps_failure_signatures.md`

| Field | Role | Consulted at | Destination |
|---|---|---|---|
| `WHAT THIS FAILURE IS` | diagnose | Step 1 | §2 PS line |
| `WHICH MOVE BREAKS IT` | diagnose | Step 1 verdict | §2A names the move |
| `WRONG EXIT STATE DELIVERED` | diagnose | Step 1 → Step 2A start | **§2A — the entry state the Opening Exit block is measured from, as actually delivered.** Previously unrouted |
| `EARLY WARNING SIGNAL` | diagnose | Step 1 | §2A |
| `BASE MISALIGNMENT` | diagnose | Step 1 gate | `backend` |
| `CHARACTER STATE IMPLIED AT Q1 ENTRY` | diagnose | Step 1 check 2 | §2 PS line — what this PS forces beat 1 to be, checked against what the writer wrote |
| `Q1 OPENING STAGE DAMAGE` | both | Step 1 → Step 2A | **§2A how the PS damaged the Opening stage · §3 part 2. This is the PS→Q1 transit: the mechanism by which a broken PS breaks the Q1's first stage before any beat is judged.** Previously unrouted |
| `THE FIX` | prescribe | fix build | §3 PS fix |
| `RELATED FAILURES` | diagnose | Step 1 disambiguation | `backend` |
| `SCRIPTS + EVIDENCE` | prescribe | §5 | §5 |

#### `ps_q1_mapping.md` — routing logic, no story entries

| Field | Role | Consulted at | Destination |
|---|---|---|---|
| §1 PS pattern → Q1 template compatibility table | diagnose | Step 1, after R1's shape | §2 PS line — compatible with the arc shape? |
| §2 five-rule standalone diagnostic | both | Step 1, no-match only | §2A one verdict per rule · a failed rule becomes a §3 fix |
| §3 "no match" sub-paths A / B / C | diagnose | Step 1, no-match only | `backend` — §6 only, never printed |
| §4 cross-cluster disambiguation pairs | diagnose | Step 1 | `backend` |

#### The question channel — the third row of the grid *(added 2026-08-20)*

The two state channels each read their requirement from a named corpus field. The question channel has
no single field of its own, which is why it was specified in §5C, called load-bearing in §4B, and then
had nowhere to be published: its **requirement** is the per-boundary check in §5C Sub-step 2A, its
**delivery** is the open-thread count recorded per beat in §4A, and its **fix** comes from whichever
failure entry matches the direction of the failure.

| What | Role | Consulted at | Destination |
|---|---|---|---|
| Per-boundary question requirement | diagnose | §5C Stage 1 / 2 / 3, check 3 | §2A — the question channel of that boundary's block |
| Open-thread count as delivered | diagnose | §4A beat table, read cumulatively | §2A — the question channel's `delivered`, in that boundary's block |
| Direction of the failure | diagnose | derived — the three below | §2A — the question channel's verdict, in that boundary's block · §2 fix name |
| The fix for it | prescribe | `RECOVERY WINDOW` · `STRUCTURAL FIX` of the matched entry | §3, as any other fix |

**Name the direction, then route on it.** A question channel fails in one of three ways, and the
failures file for the base and stage carries clusters for all three. **No cluster is named here — read
the file.**

1. **Never installed** — no specific forward question was ever planted, so none can be preserved.
2. **Closed out early** — a question was live and the arc answered or abandoned it before the merge.
3. **Too many competing** — independent threads proliferated and no single question dominates.

Search the failures file for the base and the failing stage for the cluster whose `LISTENER STATE CHAIN`
and `EARLY WARNING SIGNAL` describe the direction you named. Where one fires, its `RECOVERY WINDOW` and
`STRUCTURAL FIX` are the fix, routed exactly as for any other finding. **The corpus's guidance on this
channel reasons in thread counts and names the beat at which recovery is still possible**, so it hands
off to the diagnosis in the same currency the diagnosis is written in — which is not true of every
channel, and is the reason this row is worth publishing rather than tracking silently.

**A question-channel failure is explained in §3 like any other finding, never left as a mark in the
grid.** It can fail an arc by itself — §4B: a boundary that delivers the right posture on both state
channels while having dropped all its open questions has still failed — so it earns a full fix block,
opening with the cheapest change like every other fix.

#### The two remaining files

| File | Role | Consulted at | Destination |
|---|---|---|---|
| `base_verbatim_extracts.md` | both | any base quote | `backend` — the ONLY permitted source for base text; a base quote in output comes from here or not at all |
| `failure_seeds.md` | prescribe | R4 | §3 in plain words inside the relevant fix — never the bare seed name |

**Coverage rule.** Every field in the fifteen story files carries a role and a destination, and coverage is measured by `beat_evaluator/tool/routing_audit.py` — never asserted. Run it every session; it prints routed / unrouted / structurally-excluded counts by field type AND by instance, and it self-validates against a known-answer test before its numbers may be trusted. **Measured 2026-08-21: 139 recurring fields — 56 routed, 63 unrouted, 20 structurally excluded.** Field types understate the scale: one unrouted type can be 68 written blocks, so read the instance column — **1,027 field instances are read every run and delivered nowhere.** The largest are the six sub-fields of the per-stage wrong-move blocks (68 each) and the `Entry` and `Progression` cells of `CHARACTER ARC` / `LISTENER ARC` (34 each); only the `Exit` cells are routed, so the tool grades each stage's destination and never its journey. Closing these is the Step 3/4 rework, tracked in `beat_evaluator/tool/rework_tracker.md`. A heading that labels one instance (a script code), orders a list (`Sub-group A`) or groups entries below it is not an evaluable field; the audit excludes those by explicit rule, prints every excluded heading with the reason, and hides nothing. Several field names occur in more than one file (`RELATED FAILURES`, `SCRIPTS + EVIDENCE`, `EARLY WARNING SIGNAL`, `WHAT THIS FAILURE IS`) and each occurrence is routed on its own terms; 17 destinations are `backend`. If a corpus edit adds a field, it is added here with a role and a destination in the same commit — an unrouted field is a field that will be dropped.

**FIELD NAMES DIFFER BETWEEN THE TWO BASES — verified by direct grep 2026-09-02. A lookup by exact name finds one base and silently misses the other.** Measured across the winner files: ROF writes `Wrong Move 1` (38 occurrences, title case) and FITP writes `wrong move 1` (33, lower case) — **the same field, and a grep for either finds ZERO in the other base.** FITP wraps its three stages under an `ARC STAGES` header that ROF does not have, and writes stage headers with a parenthetical (`#### Opening Stage (Damon cold establishment → dream arrival)`) where ROF writes a bare `Opening Stage:`. **Every field lookup must match case-insensitively and on a substring, never on an exact heading string.**

**FIELD PARITY IS COMPLETE — there is no ROF/FITP content gap.** Verified by direct grep, not by a parser: all seven winner-template fields (`WHAT BREAKS THIS TEMPLATE`, `UNDERLYING MECHANISM`, `CANONICAL EXEMPLAR`, `SUPPORTING SCRIPTS`, `PAIRED PS PATTERN`, `ILLUSTRATIVE PATHS`, wrong-move blocks) and all sixteen failure-signature fields are present in BOTH bases at consistent counts. `ILLUSTRATIVE PATHS` is present in all 5 FITP shapes at all 3 stages; the uneven base is ROF, where Template B has no midpoint or pre-merge paths and `PENDING_WORK.md` self-grades A as weaker and C as PROVISIONAL. **Do not tell a writer, or assume in any output, that FITP carries less than ROF.**

**FOUR SEPARATE CHECKS HAVE NOW REPORTED A FALSE FIELD GAP by writing a fresh regex that read only one heading shape.** The worst reported 36 fields "missing from FITP" that were all present as `### NAME` instead of `NAME:`. `routing_audit.py` holds the only validated four-shape reader and is now importable (`from routing_audit import PATTERNS`) — use it, never a new regex. **For a simple "is this field present" question, use a direct case-insensitive grep and not a parser at all.**

**A heading-shape reminder, learned the hard way (2026-08-21).** Corpus fields appear in four shapes, not one: ALL-CAPS (`STRUCTURAL FIX`), numbered (`(3) EXACT CHARACTER STATE PRODUCED:`), plain mixed-case (`Opening Stage Wrong Move 1:`, `Entry:`) and bold markdown (`**Opening — wrong move 1 (…):**`). Any coverage check that reads only one shape will report full coverage while missing the rest. `routing_audit.py` reads all four and asserts a known-answer count before reporting.

---

## 5. Evaluation Content

### 5A. Phase 1 Observations (recorded from analyzed pairs — explicitly provisional)

These are observations from the 10 pairs analyzed so far. They are the raw material
for Phase 2 rule derivation. Nothing in this section is locked as a tool rule.
More pairs may add to, merge, or revise any item here.

---

#### Strongest hypothesis: Forward-lean urgency at merge

**Observed in all 10 pairs.** Every winner delivers it. Every loser fails on this dimension.
This is the strongest, most consistent finding in the knowledge base — but it remains a
hypothesis until Phase 2 confirms it across the full set of pairs.

**What forward-lean urgency means (in concrete terms):**

At the merge point, the listener is holding one specific unresolved question that they
need the base to answer. They are actively leaning toward the encounter — not observing
from a distance, not grieving what's been lost, not waiting passively. The unresolved
question creates a pull: the listener WANTS to see what happens next because something
specific is at stake.

Key characteristics:
- **One specific direction:** not "what happens next generally" but "will the specific
  thing Talia deserves / Damon can't control actually play out?" The question has a shape.
- **Active, not passive:** the listener is emotionally invested in the outcome. They
  are leaning in, not watching from outside.
- **Not grief:** grief means the bad thing already happened and is being mourned. Nothing
  to lean toward — only a wound to observe. Listener is present but not pulled forward.
- **Not confusion:** too many open threads means the listener doesn't know which question
  the base is answering. Lean has no direction.
- **Not resignation:** the listener has accepted that the bad outcome is final. Pull collapses.
- **Not relief-seeking:** pure suffering → escape creates empathy but not urgency. The
  listener wants Talia to be safe; they don't urgently need to see the next chapter to
  resolve a specific open question.

**Why it matters specifically at the merge:**
The base starts with a fixed moment — Damon's hand extended, or the jeweled hand cracking
across Talia's face. The base is not a full story; it's a moment. The listener needs to
arrive at that moment already holding the question that the moment answers. If they arrive
in grief, the base moment feels like more of what they just watched. If they arrive in
confusion, the base moment is hard to locate emotionally. If they arrive with
forward-lean urgency, the base moment delivers: it's the thing they were leaning toward.

**Evidence from analyzed pairs:**

| Pair | Winner | Listener state at merge |
|---|---|---|
| 1 | JUN251355 | Anticipation of reversal — hidden power proven; waiting for the eyes |
| 2 | RCPI3793 | "Something Damon can't control is about to happen" — haunted, searched, arrived |
| 3 | RCPI4488 | Same template as Pair 2, same state |
| 4 | RCPI5761 | Righteous urgency — one cosmic choice was stolen; this moment begins restoration |
| 5 | RCPI7000 | Celestial inevitability — destiny approaching; base is where it lands |
| 6 | RCPI3251 | Righteous urgency + identity proof — letter establishes truth; confrontation now |
| 7 | RCPI2325 | PS delivers mechanism — listener arrives knowing the pull is real, watching it happen |
| 8 | (loser analysis) | Loser RCPI6240 fails because Talia moves AWAY at merge — listener leans toward; Talia leans away |
| 9 | RCPI2246 | PS delivers outcome/irony — listener arrives with the impossibility framed |
| 10 | RCPI3256 | Active pursuit — pursuing stolen inheritance; opens door to recover it, not because sent |

**Loser contrast:**

| Loser | Listener state at merge | Why it fails |
|---|---|---|
| RCPI6994 | Resigned empathy | She suffers; I feel for her; but I don't need the next chapter |
| RCPI3399 | Grief | Power established then destroyed; nothing to lean toward |
| RCPI5564 | Mid-processing | Too many threads; listener doesn't know which question the base answers |
| RCPI5954 | Resigned helplessness | Power tested for, absent; listener accepts absence as final |
| RCPI6240 | Listener-Talia posture mismatch | Talia avoiding the encounter the listener is leaning toward |

---

#### Failure instances observed (by script — NOT a closed taxonomy)

These are specific failure patterns observed in specific losers. They are recorded as
instances, not as a final taxonomy. Phase 2 will determine which instances cluster
together, which are variants of the same root cause, and which warrant distinct names
in the tool.

**Instance: No power signal established (RCPI6994, Pair 1)**
Q1 is pure victimhood. Talia suffers with no indication that anything hidden is waiting
to be revealed. Listener arrives at merge with empathy but no anticipation — nothing
is being withheld, nothing is coming. Pure suffering without a secret.

**Instance: Power signal established then destroyed on screen (RCPI3399, Pair 2)**
Q1 establishes hidden power — then shows it being destroyed in the same Q1. The listener
watches the power disappear. They arrive at the merge in grief, not anticipation. The
base has no hidden power left to deliver.

**Instance: Multiple open threads + thematic discontinuity at merge (RCPI5564, Pair 4)**
Q1 opens too many simultaneous threads (pack conflict, rank challenge, cosmic injustice,
Sylvie's betrayal mid-sentence at merge). Listener is still processing when the base
starts. No single clear question is being answered by the merge moment.

**Instance: Power explicitly tested for and absent (RCPI5954, Pair 7)**
Q1 runs a wolf-awakening ritual. It fails. Listener watches Talia try to access the power
and confirmed it isn't there. They arrive at merge having accepted the absence as fact,
not mystery — no hidden thing left to wait for.
*Sub-pattern (Pair 10): Altitude collapse before merge.* After a genuine high-drama peak (Damon's black wolf crashing in), the Q1 descends to mundane servant duty — three-day time skip, errand delivery — before the merge. Listener urgency cannot be recovered by arrival at the door alone.
*Sub-pattern (Pair 10): In media res survival reveal.* Opening shows Talia already saved before the threat plays out. Listener watches the attack knowing she survives — mutes tension throughout.

**Instance: Listener-Talia posture misalignment at merge (RCPI6240, Pair 8)**
Talia's posture at merge is avoidance ("please don't let him be in his room"). Listener
is leaning toward the encounter; Talia is moving away from it. The emotional directions
don't match — the listener's forward lean has nowhere to go.

**Instance: Self-silencing of power signal (RCPI6240, Pair 8)**
Talia actively dismisses signs of the bond ("nobody grabs nothing on purpose"). Listener
watched the power signal appear, then watched Talia extinguish it herself. Signal
established and self-cancelled.

---

#### Winning templates observed so far (NOT exhaustive)

These are Q1 structural templates that have produced winning scripts. They are starting
points — not a complete map. More pairs will likely add templates not yet seen. A Q1
that doesn't match any of these is not automatically wrong; it may be attempting
something new.

**Template A — Damon's involuntary compulsion**
Structure: Damon's dream → silver wolf or seer signal → active search → hall recognition.
POV: Damon-dominant. Power proven through his inability to control his wolf's response.
Payoff: his eyes locking on hers at the merge.
Evidence: RCPI3793 ($3.94), RCPI4488 ($4.23) — two confirmations, same template.

**Template B — One stolen cosmic choice**
Structure: Dramatic injustice → one specific cosmic right taken from Talia → listener
arrives demanding that specific wrong be corrected.
POV: Talia. The injustice is singular and specific — not general suffering.
Payoff: merge is where the correction begins.
Evidence: RCPI5761 ($4.52) — one confirmation.

**Template C — Celestial inevitability**
Structure: Prophecy at birth → bond proven real by the force required to suppress it →
villain's containment already failing → Damon sensing at distance → destiny approach.
POV: mixed. The arc is larger than Talia's suffering — it's cosmic.
Payoff: the approach itself is the forward-lean (destiny is moving toward Talia).
Evidence: RCPI7000 ($4.58) — one confirmation.

**Template PS-only — Near-zero Q1, full PS differentiation**
Structure: Q1 is minimal (base or near-base). All creative differentiation lives in the PS.
PS must deliver either the mechanism frame ("can't resist the pull") or ironic
impossibility ("fell for me while being pleasured by the princess").
Evidence: RCPI2325 ($3.87, mechanism-first), RCPI2246 ($3.67, outcome/irony-first) —
two confirmations, different PS approaches.

**Template D — Stolen inheritance (object) → active retrieval pursuit → threshold discovery**
Structure: Power object established (mother's necklace, deferred revelation condition) →
object stolen by antagonist → Talia pursues it despite physical cost → pursuit leads
her to Damon's door as a direct consequence of chasing the object.
POV: Talia. The agency is hers — she opens the door because she has to, not because
she was sent.
Payoff: merge is where the stolen object (and the truth it carries) is located.
Evidence: RCPI3256 ($4.41) — one confirmation. Provisional.

**Note on template coverage:** Templates A/B/C/D cover FITP-adjacent and ROF patterns.
More ROF pairs are needed before ROF-specific templates can be identified with confidence.
Template map is explicitly incomplete until Phase 1 is done.

---

### 5B. Phase 2 Deliverables — REVISED PLAN (2026-07-28)

**Phase 2 goal: build the four reference libraries the tool needs to evaluate a writer's Q1 and PS, and to generate both when Mode 3 is active.**

The tool works by comparing a writer's submitted beats against known winning patterns for
their chosen base, checking whether their arc builds toward the required merge-point listener
state, and naming the failure mode if it doesn't. Phase 2 produces the content that makes
those comparisons possible — and the PS/Q1 template pairings that Mode 3 generates from.

---

**DATA SOURCES — MANDATORY (2026-07-29)**

Every Phase 2 synthesis agent must read from the sources listed below. Two categories:
**Raw data** (must come from here and nowhere else) and **Reference context** (should be
read before synthesising so the agent builds on existing work rather than rediscovering it).

---

**RAW DATA — authoritative sources (one source per data type, no exceptions):**

| Data needed | Read from | Do NOT read from |
|---|---|---|
| Beat tables (Q1 beats, listener states, emotional arc) | `beat_evaluator/data/beat_tables/RCPI1234.json` — one file per script, 3-column format | `beat_evaluator/model/beat_learnings.md` — pair-comparison prose, not authoritative per-script data |
| PS extraction (move-by-move, POV, listener entry state) | `beat_evaluator/data/ps_extractions/RCPI1234.json` — one file per script, 6-column format | `beat_learnings.md` PS Analysis sections (old prose format); CSV column AO (confirmed wrong on multiple scripts) |
| Script inventory (base, status, ps_status, q1_pct, CPI, spend) | `beat_evaluator/data/inventory.json` | Any other file |
| PS number for a script (which PS variant won) | `beat_evaluator/data/TAB Final Script Data with PS Automation - Sheet1.csv` column AN only | Column AO — confirmed wrong on RCPI2246, RCPI5954, RCPI3191 |
| Merge entry point prose (for the corresponding knowledge-base file) | `beat_evaluator/data/script_cache/RCPI1234.txt` at the q1_pct boundary from inventory.json | Pre-summarised merge notes anywhere else |
| Correct merge point for scripts where auto-detection failed | `beat_evaluator/model/merge_detection_overrides.md` — check this FIRST before using inventory.json q1_pct for the corresponding knowledge-base file work | inventory.json alone (it may have a wrong boundary for override scripts) |

**REFERENCE CONTEXT — read before writing output:**

| Document | What it contributes | How to use it |
|---|---|---|
| `beat_evaluator/model/architecture.md` Section 5B | Output format and required detail level for every deliverable (the corresponding knowledge-base file entry format, the corresponding knowledge-base file failure signature format, the corresponding knowledge-base file PS pattern format). | Read BEFORE writing any synthesis output — format only, not findings. An entry that does not meet the format spec will be rejected. |

---

**AGENT PROMPT ACCURACY REQUIREMENTS — mandatory for all Phase 2 synthesis agents (2026-08-01)**

Three rules derived from a the corresponding knowledge-base file factual error (ROF Towel entry named "Anna's jeweled hand" instead of "Marcy's" in a cross-entry reference). Root cause: the agent was focused on the towel entry and reconstructed the kitchen slap scene from memory in a passing reference instead of quoting from source text. All three rules must be implemented in every synthesis agent prompt going forward.

**Rule 1 — Character-action grounding**
Any output that contains a named character performing a physical or consequential action must be grounded in verbatim source text provided in the prompt. The agent must not reconstruct character-action pairings from summary or memory.

*Prompt implementation:* For every base scene whose characters and actions the agent will reference, include the verbatim scene text in the prompt under a clearly labeled heading (e.g. "BASE TEXT — ROF kitchen entry (use this verbatim):"). Do not rely on the agent reading it from a cached file mid-task — provide it directly in the prompt.

**Rule 2 — Cross-entry reference anchoring**
When an agent writes an entry that must reference a DIFFERENT scene in passing (e.g., ROF Towel entry describing the kitchen slap for contrast), that incidental reference must be sourced from text provided in the prompt — not synthesized from memory. Incidental references are the highest-risk category for factual error: the agent is not focused on verifying them.

*Prompt implementation:* Identify every scene the agent will reference that is not the primary topic of its entry. Include the verbatim source text for each such scene in the prompt, explicitly labeling it as "cross-reference text." Example label: "CROSS-REFERENCE TEXT — ROF kitchen entry (for use in Section 6 variant comparison only):"

**Rule 3 — Character-action final audit**
Before the agent marks its output complete, it must explicitly verify every named character + action pairing in its output against the source text provided.

*Prompt implementation:* Add this instruction verbatim at the end of every synthesis agent prompt:
```
FINAL AUDIT (mandatory before returning output):
Re-read your complete output. For every sentence of the form "[Character] did / said / felt / [action] X", 
confirm that pairing against the verbatim source text provided in this prompt.
If you find any character-action pairing you cannot directly verify in the source text, 
correct it before returning — do not flag it, fix it.
```

---

**the corresponding knowledge-base file. Per-base winning Q1 pattern library**

Synthesise all winner beat tables grouped by base (ROF, FITP, extended_rof, MTVA).
Within each base, identify the common beat structures — what openings recur, what emotional
arc shapes repeat, what beat sequences reliably deliver forward-lean urgency at merge.

**Entry format — each template must be written at this level of detail:**

```
Template [Letter] — [Name]
Scripts in this template: [list all codes]

WHAT THIS TEMPLATE ACHIEVES
Full paragraph (4-6 sentences) explaining the psychological mechanism precisely. Not
"it builds anticipation" but WHY this specific arc creates forward-lean urgency — what
the listener is holding, what they are waiting for, what specific irony or tension is
being engineered, and why arriving at the merge in that state makes the base moment land.
Detailed enough that a writer can understand the principle, not just the pattern.

PS STAGE

PS patterns present: [name the PS POV patterns and emotional frames that appear across
scripts in this template — e.g. "Damon-compulsion frame (X scripts), fated-mate reveal
(Y scripts)"]

LISTENER entry state at Q1 beat 1 (from PS exit state): [4-5 sentences. What state does
the PS deliver the listener into at Q1 beat 1? What specific question are they holding?
What do they know vs. what are they uncertain about? What are they watching for in the Q1?
Detailed enough to distinguish from a near-miss listener entry state.]

CHARACTER entry state at Q1 beat 1 (from beat 1 underlying_emotion): [3-4 sentences.
What emotional state is the character actually in when the story begins? What does she
feel, know, believe, expect about her situation? What is her relationship to her
circumstances — resigned, fighting, unaware? This is the character state the Q1 opening
beats must work with.]

Cold start — listener (Base scripts with no PS): [2-3 sentences. What does the listener
enter with when there is no PS — no prior framing, starting from zero? If no Base scripts
in this template, write "None in this template."]

---

ARC STAGES

Opening Stage:

CHARACTER ARC:
  Entry: [3-4 sentences. Chains from PS STAGE CHARACTER entry — this is where the
  character begins. What specific emotional state is she in at Q1 beat 1? What does she
  know, believe, expect? What is her relationship to her situation? Specific enough to
  distinguish from similar-sounding states.]

  Progression: [4-5 sentences. The specific emotional shift that happens WITHIN Opening
  that amplifies stakes. What triggers it? What was the character's state before this
  shift, and what is it after? Why does this shift matter — what does it establish that
  Midpoint needs?]

  Exit: [3-4 sentences. The specific state the character must be in at the END of Opening.
  Not what she does, but what she is. Detailed enough that a wrong exit state is clearly
  distinguishable from the required one.]

LISTENER ARC:
  Entry: [4-5 sentences. Chains from PS STAGE LISTENER entry — what the PS delivered.
  What specific question is the listener holding at Q1 beat 1? What do they know that the
  character doesn't? What are they leaning toward? For cold-start scripts: what does beat 1
  establish from nothing?]

  Progression: [4-5 sentences. The specific knowledge or question shift that deepens the
  listener's lean within Opening. What new information or signal arrives? What was the
  listener's state before this shift, what is it after? What tension is now active that
  wasn't at entry?]

  Exit: [4-5 sentences. The specific state the listener must be in at the END of Opening.
  What question are they holding? What are they watching for? What must NOT have been
  resolved or closed? Detailed enough to distinguish from near-miss states.]

WHY THIS ENABLES MIDPOINT: [3-4 sentences. What does Midpoint need from this Opening
exit state to work? What would collapse in Midpoint if the listener and character arrived
in different states?]

ILLUSTRATIVE PATHS: [4-6 beat patterns from winner scripts that commonly produce the
required Opening exit states. For EACH path: (1) describe the specific beat pattern;
(2) explain what it does to both character and listener state and why it produces the
required exit state; (3) note which scripts use this path. Minimum 4 sentences per path.
These are examples — not requirements.]

STAGE TRANSITION SIGNAL: [2-3 sentences. The specific emotional shift that marks Opening
complete and Midpoint beginning. Not a beat — an emotional event.]

---

Midpoint Stage:

CHARACTER ARC:
  Entry: [chains from Opening CHARACTER Exit — 3-4 sentences]
  Progression: [4-5 sentences. What shifts within Midpoint for the character? What does
  she receive, experience, or do that changes her state? What does this establish for
  Pre-merge?]
  Exit: [3-4 sentences. Required character state at Midpoint end.]

LISTENER ARC:
  Entry: [chains from Opening LISTENER Exit — 3-4 sentences confirming the state carried in]
  Progression: [4-5 sentences. What deepens the listener's forward lean within Midpoint?
  What new tension, question, or knowledge arrives? What shifts in what they are waiting for?]
  Exit: [4-5 sentences. Required listener state at Midpoint end — what they are carrying
  into Pre-merge.]

WHY THIS ENABLES PRE-MERGE: [3-4 sentences. What does Pre-merge need from this Midpoint
exit? Why is this state the right setup for the final beats before merge?]

ILLUSTRATIVE PATHS: [same depth as Opening — 4-6 paths, 4 sentences each]

STAGE TRANSITION SIGNAL: [2-3 sentences. What marks Midpoint complete.]

---

Pre-merge Stage:

CHARACTER ARC:
  Entry: [chains from Midpoint CHARACTER Exit — 3-4 sentences]
  Progression: [4-5 sentences. What is the character doing/experiencing in the final beats
  before merge? How does her state in these final beats set up the merge moment?]
  Exit: [4-5 sentences. The character state at the EXACT moment of merge — what she knows
  or doesn't know. This is the character state the base entry point receives.]

LISTENER ARC:
  Entry: [chains from Midpoint LISTENER Exit — 3-4 sentences]
  Progression: [4-5 sentences. How does forward lean intensify in the final beats? What
  specific urgency is building?]
  Exit: [5-6 sentences. The exact state the listener is in at merge — what specific question
  are they holding, what are they leaning toward, what must the base answer? This is the
  merge arrival state the corresponding knowledge-base file defines as the target. Detailed enough that the tool can check
  any arc against it and know whether it delivers this state. Most important field in the
  template.]

WHY THIS STATE MAKES THE BASE LAND: [4-5 sentences. What does the base entry point do
to a listener who arrives in exactly this state? What does it deliver that they were
waiting for? Why does this specific arrival state make the base moment feel inevitable?]

ILLUSTRATIVE PATHS: [4-6 paths, 4 sentences each — beat patterns that commonly build
this arrival state, illustrative not prescriptive]

---

UNDERLYING MECHANISM
[6-8 sentences. The psychological principle behind why this entire arc works. Not a
summary of the beats but what the listener's brain is doing as the arc unfolds. Why does
this specific sequence of state changes create forward-lean urgency? What would happen if
the order were different? What specific irony, tension, or question is being engineered,
and how is it sustained from Opening Entry to Pre-merge Exit?]

WHAT BREAKS THIS TEMPLATE
[For each of the 3 stages, name 1-2 specific wrong moves writers make when attempting this
template that look structurally correct but break the required character or listener state.
For each wrong move: (1) what the writer does; (2) why it looks like the right move;
(3) what character/listener state it actually produces instead; (4) why that wrong state
cannot be recovered from in subsequent stages. Minimum 4 sentences per wrong move.]

CANONICAL EXEMPLAR
[1 script — code, CPI, and a full paragraph (6-8 sentences) on why this is the cleanest
clearest instance of the template. What specifically does it demonstrate? What makes it
the right reference when the tool says "compare this script"?]

SUPPORTING SCRIPTS
[Each remaining script — code, CPI, 2-3 sentences on what specific aspect or sub-variant
this script demonstrates.]

PAIRED PS PATTERN
[4-5 sentences. Which PS families/POV patterns align with this Q1 template — what does
the PS establish that the Opening Entry State requires? Which PS families conflict — what
mismatch do they create between PS exit state and Opening Entry requirement, and why does
that gap break the arc before the Q1 even begins?]
```

This is the tool's primary reference: when a writer submits beats, the tool finds which
winning template their arc most closely matches (or doesn't). The detail level is mandatory
— a thin entry cannot give a writer a meaningful justification for why their arc works
or doesn't.

*[Empty — derive in Phase 2]*

---

**the corresponding knowledge-base file. Per-base merge-point listener state targets**

Read each base's merge entry point (ROF kitchen scene, ROF towel scene, FITP hospital scene).
Document exactly what listener state each entry point requires for the base moment to land.

This is the tool's pass/fail gate: did the writer's arc build toward this state?

One-time base read (not per-script). Three bases = three entries.

**Output format — LOCKED 2026-07-29 (each base entry must contain all 5 sections):**

```
BASE: [ROF kitchen / ROF towel / FITP hospital]

BASE ENTRY POINT
Verbatim or near-verbatim text of the merge moment — what actually happens in the
base when the listener arrives. This is the fixed event the writer's arc must set up.
Quote the actual base prose.

REQUIRED LISTENER STATE
The specific emotional posture and open question the listener must be holding when
this moment starts. Not a label like "forward-lean urgency" — state the specific
question (what the listener needs answered), the specific fear or expectation (what
they are leaning toward), and what they must NOT already know or feel. Detailed enough
that two states that feel similar (e.g. dread-anticipation vs. resigned-empathy) are
clearly distinguishable. 4-5 sentences minimum.

REQUIRED CHARACTER STATE AT MERGE
The specific internal state the character must be in at the exact merge moment — what
she knows, doesn't know, feels, and expects about her situation. Not what she does but
what she is. Detailed enough to distinguish near-miss states (e.g., servant-mode
endurance vs. conscious specific dread vs. resigned acceptance). This is the character
state the base entry point receives — it must be compatible with the base's first beat.
3-4 sentences minimum.

WHY THIS STATE MAKES THE BASE LAND
What does this base moment do to a listener who arrives in the required state?
What specifically does it answer, escalate, or deliver? Why does arriving in exactly
this state make the moment feel inevitable rather than arbitrary — what is the
psychological mechanism connecting the arrival state to the base moment's effect?
4-5 sentences minimum.

WHAT WRONG ARRIVAL LOOKS LIKE
2-3 specific wrong arrival states — the ones losers actually produce — and what happens
to the base moment when the listener arrives in each of those states instead. For each
wrong arrival state, specify BOTH the wrong listener posture AND the wrong character
state it pairs with. Be specific: not "the listener feels grief" but what exactly the
listener is holding, what the character is feeling, and what the base moment then does
(or fails to do) when both arrive wrong. Each wrong arrival state must be named (e.g. ALTITUDE COLLAPSE, GRIEF FRAME) and
linked to its corresponding the corresponding knowledge-base file failure signature by exact library label once Phase 3
writing is complete. Format: "→ See Failure Signature — [Name] in failure_signatures.md."
If the corresponding knowledge-base file has not yet been written when the corresponding knowledge-base file is drafted, use the local name as a
placeholder and annotate: "[link to be added post Phase 3]". 3-4 sentences per wrong state.

THE DIAGNOSTIC TEST
How does the tool detect whether a writer's arc has delivered the required state?
What signals in the final 2-3 beats confirm the right arrival state vs. a near-miss?
Concrete enough that the tool can apply this as a check without human judgment.
3-4 sentences.
```

*[Empty — derive in Phase 2 — one-time base read, not per-script]*

---

**the corresponding knowledge-base file. Per-base failure signature library**

Compare loser beat tables against winner beat tables within the same base. Identify where
and at which beat the arc breaks. Cluster the Phase 1 failure instances (Section 5A)
together with any new patterns found in the full loser set.

**Entry format — each failure signature must be written at this level of detail:**

**(Updated 2026-08-02: Added BEAT PATTERN SIGNATURE, BASE SCOPE, SEVERITY RANGE, PS CONTRIBUTION, CHARACTER STATE CHAIN, RECOVERY WINDOW, TEMPLATE NOTE. These are mandatory in all new entries.)**

```
Failure Signature — [Name]

BEAT PATTERN SIGNATURE
The specific sequence of beat TYPES that constitutes this failure — written in abstract
(beat types, not script-specific content) so the tool can recognize this pattern in
any submitted beat plan. This is the tool's primary pattern detector.
Example: "Establish hidden power signal → within 3-5 beats, show power destroyed on
screen → continue arc with no remaining power signal active"
2-3 sentences describing the beat type sequence at the level the tool will scan for.
Must be generalized enough to match any writer's beats, not just scripts in the corpus.

BASE SCOPE
[ROF / FITP / Both] — is this failure base-specific or base-invariant?
If base-invariant: note what changes between bases (the merge failure mode may differ
even though the Q1 beat pattern is the same).
1-2 sentences.

SEVERITY RANGE
What CPI range does this failure typically produce? (Low damage: $5-8 | Medium: $8-12 | High: $12+)
Does it produce near-miss CPIs (the arc is worth fixing) or catastrophic CPIs (the arc is structurally broken)?
2 sentences. Source from actual CPIs of scripts in this cluster — no placeholders.

WHAT THIS FAILURE IS
Full paragraph (3-4 sentences) explaining exactly what pattern of beats creates this
failure. Not just the label but the psychological mechanism — why does this specific
sequence of beats produce this specific character and listener state shift? What is the
writer usually trying to achieve, and why does the way they've done it produce the
opposite effect? Detailed enough that a writer recognises their own arc in this description.

PS CONTRIBUTION
What entry state does the PS typically deliver for scripts in this cluster?
Does the PS set up conditions that make this failure more likely, or does a good PS
fail to prevent a Q1 failure that starts in the beats?
If the scripts have no PS (base scripts): note that the Q1 starts cold and the character
and listener entry states derive from Q1 beat 1 alone.
2-3 sentences. Sourced from actual PS extraction data for the scripts in this cluster.
If this is primarily a PS failure (wrong entry state before Q1 begins, with Q1 beats
structurally sound): flag explicitly as "PS-PRIMARY — see the corresponding knowledge-base file for full PS failure
signature development."

EARLY WARNING SIGNAL
What specific beat types in beats 1-3 signal this failure is already developing —
before the break point arrives? Concrete beat-level descriptions, not abstract labels.
Not "the arc lacks energy" but "the first beat establishes suffering with no counter-signal —
no hidden object, no cosmic response, no external force reacting to Talia — which means
when the promise beat arrives, it has no foundation."
4-5 sentences minimum. The tool uses this for early flagging — the writer doesn't have to
reach the break point before the tool warns them.

WHERE IT BREAKS

Arc stage: [Opening / Midpoint / Pre-merge]
Beat type / position: [Which beat breaks the arc]
What the beat is doing: [Specific description of the beat's content and what the
writer intended it to achieve]

Character state impact: What was the character's state going into this beat?
What does this beat do to the character's internal state — what she now believes,
feels, or expects that she can't un-feel? Why can't subsequent beats restore the
required character trajectory even if they try to course-correct? 3-4 sentences.

Listener state impact: What was the listener holding going into this beat?
What does this beat do to that state, and why can't the arc recover from it
even if later beats try to course-correct? 4-5 sentences.

CHARACTER STATE CHAIN

Before break: [What character state was present going into the breaking beat —
what she believed, felt, or expected about her situation. 2-3 sentences.]

At the break: [The specific shift in the character's internal state — what she now
believes or feels that she can't un-feel. Not what happens externally but what changes
internally and why it cannot be undone by subsequent beats. 3-4 sentences.]

Compounding: [Do subsequent beats deepen the wrong character state? Or is the damage
already final? At what point in the remaining arc does the character state become
unrecoverable? 2-3 sentences.]

At merge: [The exact character state at the moment of merge — what she knows, doesn't
know, feels, expects. Specific enough that the base entry point's effect on this character
is predictable. 3-4 sentences.]

LISTENER STATE CHAIN

Before break: [What state the listener was holding — specifically, what they were
watching for and waiting for — going into the beat that breaks the arc. 2-3 sentences.]

At the break: [What specifically changed, what question closed or what hope died,
and why this particular beat caused it rather than just contributing to a general
downward drift. 3-4 sentences.]

Compounding: [Do subsequent beats make it worse? What does each subsequent beat do
to an already-damaged listener state? If damage is already final without compounding,
explain why. 2-3 sentences.]

At merge: [The exact state the listener arrives in — not a label but a full concrete
description of what they are holding, what they are NOT holding, and why arriving
in this state means the base moment cannot land the way it needs to. 3-4 sentences.]

RECOVERY WINDOW
After the break point, is there an arc stage within which the damage is still
recoverable with the right subsequent beats? Or is the damage terminal at the break point?
If recoverable: name the specific beat type that can restore the trajectory, and the
arc stage boundary it must appear before.
If terminal: explain why no subsequent beat can restore the listener's forward-lean
state once this break has occurred.
2-3 sentences. This tells the tool: flag early and show fix (if recoverable) vs flag
terminal and require structural restart (if not).

WHY THIS STATE FAILS AT MERGE
Detailed paragraph connecting both character AND listener arrival states to the specific
base entry point. What does the base entry point require them to be feeling and holding?
What are they actually feeling and holding instead? Why does that gap mean the base
moment lands wrong — what does the listener experience when the base starts, and what
should they have experienced? 4-5 sentences. Specific enough that a writer who has
never read the corpus understands exactly what went wrong.

HOW THE TOOL EXPLAINS THIS TO THE WRITER
The exact framing the tool uses — plain language, no jargon, no corpus references the
writer wouldn't know. Specific enough that a writer reading it knows exactly which beat
broke their arc and why fixing it will change what the listener feels at the merge.
2-3 sentences of actual tool output language.

SCRIPTS + EVIDENCE
[Code — CPI — HOW the abstract beat pattern manifested in this script's specific beats]
Not just "RCPI1234 fails" — show exactly how the abstract beat pattern appeared in practice.
Example:
"RCPI3399 ($8.97): Beat 3 establishes the power signal (silver thread bond sensation during
the mark ceremony). Beat 6 destroys it on screen — oracle explicitly severs the bond,
silver threads dissolve, Talia screams 'No!'. The power the listener was holding as
active and real is visually destroyed. Nothing in the remaining 8 beats can restore
what the listener watched disappear."
Minimum 2 scripts, each showing the pattern's manifestation in its specific beats.

STRUCTURAL FIX
Can this failure be fixed by reordering or pruning the writer's existing beats?
If yes: name which beat moves where and what that reordering restores for both
character and listener state.
If no: explain why the fix requires a new beat type entirely, and what it needs to
achieve for both character and listener, plus one labelled example of the beat's shape
per the exemplar rule (writing the writer's actual beat remains Mode 3).

TEMPLATE NOTE (soft annotation — omit entirely if not clearly applicable)
Which winner template(s) do writers typically attempt when this failure occurs?
At which arc stage does their arc diverge from the template's path?
Include only when there is a clear and consistent relationship across multiple scripts
in this cluster. Omit if this failure appears equally across all arc types or in arcs
that resemble no winner template.

RELATED FAILURES
Which other failure signatures does this one resemble or co-occur with?
When both are present, which is the root cause and which is the downstream effect?
≥1 cross-reference.
```

This is the tool's diagnostic layer: when a writer's arc doesn't match a winning template,
the tool uses this entry to name what broke, explain why it broke at a psychological level,
and tell the writer in plain language what to change. The detail level is mandatory —
a thin entry produces generic feedback that a writer cannot act on.

*[Empty — derive in Phase 2]*

---

**the corresponding knowledge-base file. PS pattern library (winners + losers)**

Synthesise PS move tables from 108 PS extractions (59 ROF + 49 FITP) to produce:
(A) named PS winning patterns — how successful PSes are written, what listener exit state
each delivers to the Q1 Opening stage entry, and which Q1 templates each is compatible with;
(B) named PS failure signatures — where loser PSes break the listener exit state, how each
damages the Q1 Opening stage arc, and how writers fix it. Same depth requirement as the corresponding knowledge-base file —
thin entries produce generic feedback a writer cannot act on.

**Data in:**
- `beat_evaluator/data/ps_extractions/` — 114 PS extraction JSONs; 108 in scope (59 ROF + 49 FITP); 6 extended_rof/mating_ball set aside; 4 JSON parse errors fixed (RCPI3213, RCPI3313 ROF; RCPI3798, RCPI4013 FITP)
- `beat_evaluator/data/beat_tables/` — matched beat table JSONs for beat 1 + Opening stage beat verification
- `beat_evaluator/model/winner_templates.md` — Opening stage LISTENER ENTRY STATE, PROGRESSION, and EXIT fields pre-extracted verbatim and injected into depth agent prompts
- Winner/loser label: CPI from `inventory.json` — median CPI per base as threshold

**Clustering approach — LOCKED 2026-08-11:**

Base-separate (ROF first, FITP second). Within each base, winners and losers clustered together — the failure signature IS the deviation from the winning pattern; clustering them together surfaces the contrast directly.

Primary clustering dimension: **PS exit state** — what emotional posture and active question the listener carries into Q1 beat 1. Group scripts whose final move `listener_state` field describes the same posture and question. Do not group by POV or first-line hook type — those are secondary observations after exit state groups are formed.

Secondary dimensions (checked within each exit state group):
1. Q1 Opening stage compatibility — verified against beat table beat 1 + Opening stage beats
2. First-line hook type — drop-inside / immunity-opener / grief-accumulation / paradox / crisis
3. Question trajectory — open arc (winner) / pre-resolved arc / over-elaborated arc
4. Base alignment — does the emotional promise match the base's merge point

Note: If loser scripts in a cluster all have structurally sound PSes (no move breaks the exit state), do NOT write a failure signature for that cluster. Flag `ps_structurally_sound: true` in the cluster map and write: "Losers in this cluster appear to have structurally sound PSes — failure appears to be Q1-side. Winner pattern entry only."

**Five writing rules — LOCKED 2026-08-11:**

Derived from reading 22 PSes across both bases. Embedded in WRITING GUIDANCE (winner patterns) and THE FIX (failure signatures) — not a separate document. Each rule maps to a specific failure type.

- **Rule 1 — Drop inside, not outside:** First line drops listener mid-thought / mid-scene, not establishing context from outside.
- **Rule 2 — Deepen, don't explain:** Setup makes the gap MORE impossible — never starts bridging toward resolution.
- **Rule 3 — Open and maintain:** Central question opens in move 1, stays open at Q1 entry. Never answered inside the PS.
- **Rule 4 — Watch-for final line:** Last line installs a specific moment to watch for — not a declaration, not a rhetorical question.
- **Rule 5 — The gap rule (overarching):** PS is setup half; Q1 is payoff half. Closing the gap inside the PS is the root cause of every failure type.

**Pre-computation requirement — MANDATORY before workflow launch:**

Phase 1 and Phase 2 agents must NOT read raw source files individually. Pre-computation scripts build consolidated input files locally before any workflow runs. Agents read one file → use ~1-3 tool calls for reading, leaving ~17-19 for analysis and writing.

- Phase 1 pre-computation: `beat_evaluator/workflows/5b4_precompute_phase1.py` → `beat_evaluator/data/5b4_rof_agent_input.json` (59 scripts, 2217 lines) and `beat_evaluator/data/5b4_fitp_agent_input.json` (49 scripts, 1775 lines)
- Phase 1 clustering: `beat_evaluator/workflows/5b4_phase1_clustering.js` → `beat_evaluator/data/5b4_rof_cluster_map.json` and `beat_evaluator/data/5b4_fitp_cluster_map.json` (2 parallel agents, one per base; reviewed together before Phase 2 launches)
- Phase 2 pre-computation: `beat_evaluator/workflows/5b4_precompute_phase2.py` → `beat_evaluator/data/5b4_[base]_cluster_input_[id].json` per cluster (runs after Phase 1 cluster maps are reviewed and approved)

**PS extraction format — LOCKED 2026-07-29**

Every winning PS is broken into its individual moves using this 6-column table.
Each move must be described in its own detailed words — no short labels, no pointers.
The psychological move column must explain the mechanism, not name it.
The question column must state exactly what opens, closes, or stays open after each move.
The listener state column must describe what the listener is holding and carrying forward
— not a label like "curious" but what specific question is active and why.

```
| # | PS text (verbatim) | Psychological move | POV | Question opened / closed / maintained | Listener state after this move |
```

Column definitions:

**PS text (verbatim):** The exact words from the script document. No paraphrase.
Every move quoted exactly as written. If a move is one sentence, quote one sentence.
If it is a clause, quote the clause. Never summarise.

**Psychological move:** What this move does to the listener at a psychological level —
the mechanism, not the label. Not "cruelty hook" but what the cruelty hook does: why
dialogue-as-first-word drops the listener inside the world before they can orient
themselves, and why that pull is different from a narrator-led opening. Not "establishes
baseline" but what the compression of 4 words does to the listener's sense of her worth
relative to what they just heard. Every move explained as if the reader has never seen
this PS before. 3-4 sentences minimum per move.

**POV:** Whose perspective is this move in — Damon-POV (his compulsion, his inability
to resist, his response), Talia-POV (her power stated, her suffering, her internal
experience), or Narrator (external observation). One of three values: Damon / Talia /
Narrator. This column directly maps to the winning pattern: Damon-POV mechanism wins;
Talia-POV stated power loses.

**Question opened / closed / maintained:** Does this move open a new question in the
listener's mind, close an existing one, or maintain an existing open question without
resolving it? State specifically which question — not "opens mystery" but "opens: what
does this man have to do with a powerless slave?" A closed question means the listener
no longer needs the Q1 to answer it. A maintained question means the listener enters
the Q1 still holding it. This is the diagnostic column — it directly maps to the
revelation front-loaded failure pattern (a PS where moves close the central question
before the Q1 begins has already destroyed the Q1's dramatic function).

**Listener state after this move:** What is the listener now holding and carrying into
the next move? Not a label like "curious" or "anticipation" but the specific emotional
posture — what question is active, what they now believe vs what they still wonder,
what they are watching for. The final row's listener state is the entry state the Q1
receives — this is the most important field in the table and must be written at the
highest detail level. 3-4 sentences minimum for every move; 5-6 sentences for the
final row.

---

**Output per winner pattern — LOCKED 2026-08-11:**

Each named PS pattern entry must contain:

```
PS Pattern — [Name]

WHAT THIS PATTERN IS
Full paragraph (4 sentences) explaining the psychological mechanism. Not the label
but why this specific sequence of moves creates this specific exit state. What is
this pattern doing that other patterns don't?

FIRST LINE TYPE
What the opening move establishes and why it drops the listener inside rather than
outside. Which of the five writing rules it applies. 2-3 sentences.

HOW IT BUILDS
How the middle moves deepen the impossibility without explaining the resolution.
Question trajectory: what opens in move 1, how it deepens without closing, what
remains open at Q1 entry. 3-4 sentences.

FINAL LINE DELIVERY
What the last line does — the specific watch-for moment it installs, and why that
creates directed forward lean rather than passive curiosity. 2-3 sentences.

PS EXIT STATE
The exact listener posture entering Q1 beat 1. What question is active, what the
listener believes vs still wonders, what they are watching for. 5 sentences minimum.
This is the most important field — never write it as a label.

Q1 COMPATIBILITY (OPENING STAGE)

  Beat 1 check: Does beat 1 immediately pick up the active question the PS delivered?
  What beat 1 assumes the listener is holding vs what this PS actually delivers.
  2-3 sentences.

  Opening stage arc check: What the Opening stage exit requires (quote verbatim from
  winner_templates.md). Whether this PS exit state points toward that exit — or why
  a deviation from this pattern fails to reach it. 3-4 sentences.

CHARACTER ENTRY STATE COMPATIBLE
What character state at Q1 beat 1 is consistent with this PS pattern — and what
constitutes a continuity break. 2-3 sentences.

BASE ALIGNMENT
Which base(s) this pattern is compatible with, why, and what breaks if used with the
other base. 2-3 sentences.

WHY THIS PATTERN WORKS
The underlying psychological principle — why this sequence creates forward-lean urgency
rather than passive observation. What breaks if order changes or a move is altered.
3-4 sentences.

WRITING GUIDANCE
Construction instruction, second person. Which of the five rules apply here, what the
first line must establish, how the setup must move, what the final line must withhold.
Concrete enough to check move by move. 4-5 sentences.

LOSING CONTRAST
The superficially similar pattern that delivers the wrong exit state. Surface
difference, mechanism difference, exit state difference at Q1 entry. 3-4 sentences.

EXEMPLAR SCRIPTS
[Code — CPI — one sentence on what this script's PS specifically demonstrates about
the pattern]
```

Mode 3 uses this library to generate a PS alongside the Q1 — writer gets both, aligned.
The tool selects the PS pattern matched to the Q1 template; writer can override.

---

**Output per PS failure signature — LOCKED 2026-08-11:**

Each named PS failure signature entry must contain:

```
PS Failure Signature — [Name]

WHAT THIS FAILURE IS
Full paragraph (4 sentences). Psychological mechanism — why this sequence delivers
the wrong exit state. What the writer was trying to achieve and why it produces the
opposite effect. Detailed enough that a writer recognises their own PS.

EARLY WARNING SIGNAL
What the first 1-2 moves look like when this failure is already developing — before
the break move arrives. Concrete move-level descriptions. 3-4 sentences. The tool
uses this to flag the PS before the writer has written any Q1.

WHICH MOVE BREAKS IT

  Move type / position: [which move in the PS sequence breaks the exit state]
  What the move is doing: [what the writer intended]
  What it actually does to the listener: Full mechanism of damage — what the listener
  was holding going into this move, what this move does to that state, and why
  remaining PS moves cannot recover even if they try. 4-5 sentences minimum.

WRONG EXIT STATE DELIVERED
The exact listener posture delivered to Q1 beat 1 — the incorrect handoff. What
question is active (or absent), what the listener believes vs needs to still wonder,
what is missing that the Opening stage requires. 4 sentences.

Q1 OPENING STAGE DAMAGE

  Beat 1 check: What beat 1 assumes the listener is holding vs what the listener is
  actually holding. Why that mismatch means beat 1 is working against the wrong
  posture from its first moment. 2-3 sentences.

  Opening stage arc check: What the Opening stage exit requires (quote verbatim from
  winner_templates.md). Why the wrong exit state means the listener cannot reach that
  exit — what trajectory the wrong exit state implies and why it diverges from what
  the Opening stage needs to build toward. 3-4 sentences.

BASE MISALIGNMENT (if applicable)
Whether the exit state is also incompatible with the base's merge point, and why.
If not implicated: "Base alignment: not implicated — failure is listener exit state
only, not base compatibility."

THE FIX
Which of the five writing rules this failure violates. What the writer should change —
which specific move to rewrite and what it should do instead. Second person, specific
to this failure type, not generic. 3 sentences.

CHARACTER STATE IMPLIED AT Q1 ENTRY
What character state does this PS pattern leave implied at Q1 beat 1? Consistent with
what a healthy Q1 beat 1 establishes, or a contradiction? If no contradiction: "Character
state: no constraint — Q1 beat 1 character state is unconstrained by this PS exit."
2-3 sentences.

SCRIPTS + EVIDENCE
[Code — CPI — specific moves that triggered this failure, described precisely so the
pattern is recognisable. Not just "the PS fails" but which move, what it said, what
it closed prematurely, and what the Q1 then had to work against.]

RELATED FAILURES
Which other PS failure signatures does this resemble or co-occur with? Which Q1
failure signatures (from the corresponding knowledge-base file) does this PS failure tend to compound downstream?
Cross-reference by name.
```

**PS extraction scope:** 59 ROF + 49 FITP = 108 scripts in scope. 6 extended_rof/mating_ball
scripts set aside as insufficient for pattern derivation. If AN = Base (no PS used),
record as "Base (no PS)" with a note on what listener entry state the Q1 receives cold.

*[Empty — derive in Phase 2]*

---

**the corresponding knowledge-base file. Suggestion priority order**

When Sub-step 2B Lookup 2 matches multiple failure signatures simultaneously, apply the following rules in sequence. Stop at the first rule that resolves the tie.

---

**Pre-rule — Cross-base disambiguation (routing error, not a priority question)**

A writer always declares one base (ROF or FITP). ROF and FITP failure signatures are mutually exclusive routing paths — they never co-occur in the same evaluation. If the beat table appears to match patterns from both bases, re-check the declared base and route to that base's signatures only. This applies to all cross-base analogues: ROF `altitude_collapse` vs. FITP `altitude_collapse` and its sub-types; ROF `pure_victimhood` vs. FITP `pure_victimhood_opening` / `pure_victimhood_accumulated`. A cross-base apparent match is a routing error to correct, not a tie to resolve.

---

**Rule 1 — Sub-type beats parent**

If both a specific sub-type and its parent signature are matched, drop the parent. Surface the sub-type only. The sub-type is a more precise diagnosis with a more targeted fix; the parent is implied.

Confirmed sub-type / parent pairs:
- `altitude_collapse_defeat_after_peak` matched → drop `altitude_collapse`
- `altitude_collapse_servant_montage` matched → drop `altitude_collapse`
- `flashback_altitude_collapse` matched → drop `altitude_collapse`

If multiple sub-types of the same parent are matched simultaneously, treat them as independent co-occurring mechanisms and proceed to Rule 4.

---

**Rule 2 — Root cause beats downstream effect**

If a confirmed root cause / downstream pair are both matched, surface the root cause as primary. Include a consequence note in the output: *"This failure produces a downstream [name] pattern — resolving the root cause typically resolves both."* Do not surface the downstream effect as a separate diagnosis.

Confirmed pairs (root cause → downstream effect):
- `power_destroyed` + `altitude_collapse` → primary: `power_destroyed`
- `power_destroyed` + `grief_accumulation` → primary: `power_destroyed` *(diagnostic check: if there is no single acute break beat and the collapse is genuinely gradual across 5+ beats, route to `grief_accumulation` alone — not a co-occurrence)*
- `pure_victimhood_opening` + `pure_victimhood_accumulated` → primary: `pure_victimhood_opening`
- `midpoint_antagonist_interruption` + `altitude_collapse` → primary: `midpoint_antagonist_interruption`
- `near_death_float` + `altitude_collapse_defeat_after_peak` → primary: `near_death_float`

---

**Rule 3 — Higher confidence beats lower confidence**

When Rules 1 and 2 do not resolve the tie (failures are at equal scope and are not in a root/downstream relationship), a higher-confidence signature ranks above a lower-confidence one.

Confidence tiers (from Section 5B):
- 3+ confirming scripts → **Confirmed** — primary eligible
- 2 scripts → **Provisional** — secondary, noted as provisional
- 1 script → **Singleton** — surfaces last **when it competes with a better-evidenced match**, but is
  written at **full depth with no confidence label** (amended 2026-08-30). Name the script it rests on;
  that naming is the disclosure. Ordering among competing matches is unchanged; the hedge is removed.

A singleton is never primary when a confirmed or provisional signature is also matched.

---

**Rule 4 — Arc-level beats beat-level; earlier onset beats later**

When failures are genuinely independent mechanisms at different scope levels, surface arc-level as primary. If both are arc-level, earlier onset (the stage at which the first deviation occurs) determines primary.

Arc-level: failure spans or disrupts a full stage boundary (Opening, Midpoint, or Pre-merge)
Beat-level: failure is localized to one specific beat or a 1–3 beat sequence

**Exception — different Q1 dimensions:** When two failures address genuinely different dimensions of Q1 architecture (e.g., `thread_overload` addressing question specificity vs. `altitude_collapse` addressing emotional energy level; `structural_constraint_early` addressing thread dispersion vs. `grief_accumulation` addressing emotional numbness from repetition), they cannot be ranked against each other — fixing one does not fix the other. Surface both as **co-primary**, ordered by arc onset, with an explicit note: *"Two independent mechanisms detected — both require resolution. Start with [earlier-onset failure]."*

---

**Output format when multiple signatures survive the rules:**

| Result after applying rules | Output format |
|---|---|
| One signature remaining | Full 6-part output |
| Root cause + downstream pair | Root cause: full 6-part output. Downstream: 1-sentence consequence note only |
| Two co-primary independent mechanisms | Both at full 6-part output, ordered by arc onset. Explicit note: "Two independent mechanisms — start with [first]" |
| Singleton only (no confirmed/provisional match) | Full output, identical in depth to a confirmed match. No PROVISIONAL flag. Name the script it rests on. *(Amended 2026-08-30.)* |

Never surface three simultaneous primaries.

---

## 5C. Mode 1 Evaluation Flow (locked — sequence is fixed; see Locked Decision #19)

When a writer submits a beat plan (+ optional PS + base selection), the tool evaluates in this fixed three-step sequence. **Do not reorder.**

---

### Step 1 — PS Evaluation *(only if PS submitted; skip to Step 2 if base script / no PS)*

Run all five checks in order:

**Check 1 — PS_primary** *(first, before anything else)*

**CORRECTED 2026-08-20 — supersedes the example list and the automatic failure.** The retired version auto-failed any PS that named the power, showed the recognition, or answered the identity question, and listed those three as examples — deliberately not reproduced here, because naming them is what made them the answer. The PS corpus built afterwards (`ps_winner_patterns.md` / `ps_failure_signatures.md`) disproves it. Locked Decision #2 anticipated exactly this: evaluation content derives *after* the pairs are read, and this check was written 2026-08-04, before the PS patterns existed.

**Why it was wrong.** The PS corpus written afterwards contradicts it. `ps_failure_signatures.md` certifies several PS clusters as `ps_structurally_sound=true` — read that list there rather than from this paragraph — meaning those PSs cannot carry a PS-side failure at all; their losers fail on the Q1 side. And winner-pattern entries exist whose `DETECTION SIGNALS` require or permit the mate recognition this check auto-failed, including winners whose closing line names the bond. `ps_q1_mapping.md` recorded the same correction on 2026-08-18. **No cluster IDs, script codes or figures are reproduced here on purpose: naming them would let the verdict be reached from this paragraph instead of from the files, and would hand the tool three pre-approved exemplars that skip Precedence Rule 6.**

**How the check now runs.** The question is never whether the bond, Talia's power, or the identity answer *appears* in the PS — it is what that element is *doing*, and each pattern draws that line differently. There is no single axis: the ten PS patterns discriminate on ten different axes, so any axis stated here would flatten them.

1. Match the PS against `ps_winner_patterns.md` and `ps_failure_signatures.md` first.
2. **Matched, and it is one of the five `ps_structurally_sound=true` clusters → the PS carries no PS-side failure. State that plainly.** Any problem is Q1-side.
3. **Matched to a failure signature → judge on that pattern's own `LOSING CONTRAST`, `PS EXIT STATE`, `FINAL LINE DELIVERY` and `WHICH MOVE BREAKS IT`.** Never import an axis from another pattern; never generalise one.
4. **No pattern matched → the five-rule diagnostic in `ps_q1_mapping.md` Section 2**, where the gap rule already carries the correct conditional: mate recognition inside the PS *"only counts as a violation when no pattern matched."*
5. Never force-match a failure signature to justify a verdict already formed.

Continue evaluation regardless of the result — the Q1 arc is a separate, independent diagnosis.

**Check 2 — Listener + character entry state**
The PS delivers two entry states to Q1 beat 1:

*Listener entry state (primary — comes from PS exit state):*
What specific emotional posture and active question does the PS exit state deliver to the listener at Q1 beat 1?
→ Match against **PS failure signatures** in the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS) — does this entry state match a known failure pattern?
→ Match against **PS winner patterns** in the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS) — does this entry state match a known winning pattern?
Name the pattern (winner or failure) if a match is found. Record the match or mismatch explicitly before proceeding.

*Character entry state (consistency check — from Q1 beat 1 underlying_emotion):*
What emotional state does the PS leave the character in at the threshold of Q1 beat 1? This is a consistency check: does the character state implied by the PS match the character state the writer established at Q1 beat 1 (the `underlying_emotion` of beat 1)? If the PS leaves the protagonist in one register and Q1 beat 1 opens her in an incompatible one — that is a continuity break, independent of whether the listener entry state is correct. The PS does not uniquely determine the character entry state; Q1 beat 1 is the source. The PS must not contradict it.

**Check 3 — Forward question quality**
Is there ONE specific, shaped question the listener is actively tracking at PS exit?
"What happens next" is not a question — it has no direction. A valid forward question has a specific shape: "will [X] happen to [Y]?" or "what does [Z] mean for Talia's survival?" 
→ No specific question = forward-lean urgency cannot build in the Q1, regardless of how good the Q1 beats are.

**Check 4 — Irony type**
What kind of information asymmetry does the PS install?
Read the irony frame the PS installs from the matched pattern's own `PS EXIT STATE` and `LOSING CONTRAST` fields. *(Corrected 2026-08-20: a three-way ranking — dread best, comfort weak, none weakest — stood here. CLAUDE.md records irony direction as SUGGESTIVE but CONFOUNDED, with comfort irony recurring in winners, so it must not be stated as settled. Read the pattern, not a ranking.)*

**Check 5 — Promise compatibility with base**
Does the PS's emotional promise match what the selected base can deliver?
A PS that promises cosmic power revelation needs a base moment that delivers power revelation — not just domestic cruelty. A PS that promises identity mystery needs a base that withholds the answer, not one that names it. Mismatch here means the arc is structurally incoherent even if all individual beats are correct.

**Output of Step 1:** `PS EXIT STATE` — captures both entry states for Q1 beat 1. Write both out explicitly before proceeding to Step 2.

- **LISTENER entry state** *(primary — from PS exit state):* The specific emotional posture, active question, and irony frame the listener carries into Q1 beat 1. This is the state that drives the Q1 arc check in Step 2.
- **CHARACTER entry state** *(consistency check — from Q1 beat 1 underlying_emotion):* The character's emotional state at the threshold of Q1 beat 1, verified for continuity with what the PS implies. Flag any contradiction between PS-implied character state and Q1 beat 1 underlying_emotion as a continuity break. Note: this is a consistency check only — not a pattern match against the corpus. The PS does not deliver character state; Q1 beat 1 does (Locked Decision #14). **Upgraded (the field now exists):** now that the `CHARACTER ENTRY STATE COMPATIBLE` field per PS pattern, this check upgrades to a compatibility check — verifying that the character state at Q1 beat 1 is compatible with this PS type according to the corpus, not just that it doesn't contradict it.

*If no PS submitted:*
- **LISTENER entry state** defaults to the cold-start value for the selected base — documented in winner templates (the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS) the corresponding knowledge-base file section) under each Q1 template's "Cold start — listener (Base scripts)" field. Use the cold-start entry for the template the writer's arc most closely resembles; if no template match yet, use the base's default cold-start listener state.
- **CHARACTER entry state** does not have a separate cold-start value. Per Locked Decision #14, character entry state is always sourced from Q1 beat 1 `underlying_emotion` — whether or not there is a PS. No PS → no change to how character state is derived. The PS can only constrain or contradict beat 1; with no PS, beat 1 is unconstrained.

---

### Step 2 — Q1 Arc Evaluation

Two sub-steps, always in this order. Sub-step 2B never replaces Sub-step 2A — both always run.

#### Sub-step 2A — Beat trajectory analysis *(always first)*

Using `PS EXIT STATE` as the starting state — listener entry state and character entry state — read every beat in the submitted plan and track the state trajectory beat by beat. For each beat: read "What happens" (beat type), "Underlying emotion" (character state), "Listener state" (listener posture). Track running state across all beats and flag any beat that damages the trajectory. At each stage boundary below, record the delivered character and listener states; if states fail, identify the exact beat that caused the deviation.

**Stage boundary detection: RETIRED — the arc is not measured at boundaries.** The arc is read as a curve, beat by beat, with one recorded verdict per beat — see **TRAJECTORY OVER BOUNDARIES**. The three stages remain as description only. Four boundary rules were tested and all four retired; the record of what was tried and why each failed lives in `beat_evaluator/model/PENDING_WORK.md`, deliberately not here — a retired criterion left in the tool's own instructions is read every run and outranks the file it came from.

## TRAJECTORY OVER BOUNDARIES — LOCKED 2026-09-04 (Abhi). This supersedes the stage-division rule locked earlier the same day.

**The arc is measured as a CURVE READ BEAT BY BEAT, not as three states at three boundaries.** The
three stages remain as *description* — useful language for talking to a writer about their opening,
their middle and their handover — but they are no longer the *measurement*.

**Why, measured on 2026-09-04 and not asserted:**

1. **The failure library is already trajectory-shaped.** Of the 29 named signatures, almost every one
   is named for a *movement across beats* — a collapse, an accumulation, a saturation, a
   self-cancellation — rather than for a wrong state at a point. Read the names in the failures files
   for each base and stage; they are deliberately not reproduced here. The corpus was never diagnosing
   arcs at boundaries.
2. **No single boundary rule survives across the twelve shapes.** Three candidates were tested and
   all three failed. (a) The listener-question rule from `phase1b_data_pipeline_retrospective.md`
   produced a ZERO-LENGTH opening on 7 of the 11 scripts of the shape it was tested on, because in
   those the listener is handed a question at beat 1 and never starts neutral. (b) A shape-free
   "setup completes, motion begins" reading was tested blind against that shape's own signal on all
   11 scripts: **2 of 11 within one beat**, consistently 3–5 beats late, because it finds where the
   *character* starts moving while the shape's signal marks where the *story* shifts register.
   (c) Beat position and proportion were already retired.
3. **The twelve signals cannot be collapsed into one.** They share a family resemblance in wording —
   all twelve say something static becomes active — but they point at genuinely different moments in
   the arc, and one of the twelve has no Q1 story content to divide at all. Read each shape's own
   `STAGE TRANSITION SIGNAL` field to see how far apart they sit; they are deliberately not quoted
   here. Forcing one definition would require re-deriving roughly 216 template state cells plus 29
   signature state chains, and would discard analysis that currently works.
4. **A curve needs no boundary, so it works identically on a novel arc.** This is what breaks the
   circular dependency: no shape is needed to read direction, so nothing goes dark for want of one.

**The measurement, and this is already specified in §4B's `Overall arc flow`:** where the arc builds
altitude, where it sustains it, where the listener's posture changes direction, where the character's
register builds, stalls or collapses, and whether a problem is local or sustained.

### THE PER-BEAT GUARD — mandatory, and mechanically checked

**Grading the merge alone is the failure this replaces** (measured 2026-08-21: the merge carried 8
gates while Opening and Midpoint carried 0, so fix scope could only ever under-price). The
trajectory frame cannot fail that way — direction is computed from the beats, not looked up, so there
is no missing requirement to silence it. **But it can fail by becoming vague**, which is no better.

Therefore: **every submitted beat receives its own recorded verdict.** Per beat —
- listener direction: **rising · holding · falling**
- character register: **widening · holding · narrowing**
- **turn**: yes/no — is this beat where the arc changes direction

**A run with fewer per-beat verdicts than the plan has beats is incomplete and is rejected.** Counted,
not reviewed. A diagnosis then names beats (*"beats 11–18 are eight consecutive falls"*) because it
has a row for every one.

**Fixes are not merge-only either.** The 29 signatures cover all three stages — ROF 3 opening / 5
midpoint / 6 pre-merge, FITP 4 / 5 / 6 — and each carries a `RECOVERY WINDOW` and a `STRUCTURAL FIX`.
A finding at beat 11 has somewhere to route.

**OPEN AND NOT YET KNOWN:** the merge entries hold the richest prescriptive content in the corpus. If
an upstream finding turns out to have a thinner fix available than a merge finding, that is a corpus
gap **to report, never to pad**.



**REQUIRED STATES — THE UPSTREAM BOUNDARY GATES ARE RETIRED; MERGE ARRIVAL IS UNCHANGED (2026-09-04, superseding the 2026-08-21 per-template rule).** The arc is measured as a curve read beat by beat — see **TRAJECTORY OVER BOUNDARIES** above for the four boundary rules tested and retired, and the evidence. What that changes here:

- **Opening Exit and Midpoint Exit no longer carry character or listener state gates at all.** They were read from the identified template's own `CHARACTER ARC` / `LISTENER ARC` Exit cells, and those cells were derived at boundaries each shape's own `STAGE TRANSITION SIGNAL` locates — boundaries that no single rule reproduces across the twelve shapes. Grading a submitted arc against one of those cells grades it at a moment the requirement was never written for. **Replaced by the per-beat curve, which reports a verdict for every beat instead of a state at two points.**
- **The active-question check survives at every boundary, unchanged.** It reads the submitted beats, not a cell, so it never depended on a template and is not affected.
- **Merge Arrival is untouched.** Both channels remain merge-point-specific, read from the merge-targets entry for the confirmed merge point. That gate never depended on a template.
- **The two Grounds paragraphs below are kept as the historical record.** Their prohibition still binds the merge gate: never synthesise a required state, never carry one entry's or one template's cell across to another. The mechanism they describe — a state written into the plan outranks the file it was copied from — is why the upstream gates are being removed rather than rewritten.

**Grounds (2026-08-20).** The base-level rule asserted a state that was never written down anywhere, and the gap was filled in `system_prompt.md` with Template D's Opening and Pre-merge `CHARACTER ARC` Exit cells, condensed and relabelled universal — a 22.7% trigram match to Template D against 4.5% for the next-nearest section, with D's Pre-merge cell installed as the Midpoint gate. Every ROF arc was therefore graded against one template's requirements, so any arc built on a different configuration failed that gate by construction — and because only one live ROF Midpoint POV failure cluster exists to route such a failure into, the same finding was returned on arc after arc regardless of the beats submitted. One writer was told to rewrite three beats that were correct for the template their arc was actually running. **The lesson is the general one: a state written into the plan or the prompt replaces the cell it was copied from, and nobody can tell.**

**Grounds (2026-08-21) — why the listener half was deleted too.** Measured against the corpus, not reasoned from the rule. (1) **It is written in no corpus file.** "Base-level" appears in this plan and in its `tool_spec.md` extract and nowhere in any winner-templates, failures or merge-targets file — the same shape as the character half it was meant to correct: a requirement asserted by the spec with no cell behind it. (2) **Two of the cells are mutually exclusive.** ROF Templates B and C state opposite requirements about the same base scene at the same boundary: B requires it withheld from the listener at Opening Exit, C has the listener watch it happen there. One base, two templates, no state that satisfies both. *(The cells are deliberately not quoted here. A criterion quoted into this plan is read on every run and outranks the file it came from; that is the Template D mechanism. Read them in the file.)* (3) **Two of the seven ROF templates do not write it at template level at all.** They write their Opening Exit listener cell *per script*, splitting it between the two scripts in the template, so no single listener exit state is common even to a template — let alone to a base. (4) **A, D and E each name a different held question and a different withheld fact at Opening Exit.** Any base-level listener requirement would therefore have had to be synthesised from one of these cells and relabelled universal: the Template D mechanism, rebuilt on the other channel. **The candidate fix logged for L1 — forbid `NOT ASSESSABLE` on the listener row — would have forced exactly that synthesis. It is superseded by this rule, not deferred.**

When a beat's character state AND listener state both match the required Opening Exit conditions, that beat marks the Opening Exit boundary. Same process for Midpoint Exit. If the required exit state is never achieved across all submitted beats, that is itself a stage failure — the arc never properly exits that stage. This failure is stated explicitly and takes precedence over any per-beat flag within the stage.

Currency at every stage boundary: **listener state, character state, and active question (open thread count)**. All three must be tracked; failing any one is a partial failure. A beat arc that delivers the correct emotional posture at a stage boundary but has dropped all open questions at that point is a forward-lean collapse — it fails even if the state labels look right.

**MERGE ARRIVAL IS ANSWERED IN FOUR PARTS (added 2026-08-21, Step 2; narrowed to the merge 2026-09-04).** The merge boundary uses one shape on all three channels — **requirement (quoted, field named) · delivered · verdict · deciding beat**. The upstream boundaries no longer carry state gates to answer in that shape; their surviving active-question check uses the same four parts with beats named in place of a quoted field:

- **requirement** — quoted from the field that holds it, with that field named. At **Opening Exit and Midpoint Exit** that is the identified template's own `CHARACTER ARC` / `LISTENER ARC` Exit cell; at **Merge Arrival** it is the merge-targets entry's `2. REQUIRED CHARACTER STATE` / `3. REQUIRED LISTENER STATE`. Never paraphrased, never composed, never carried in from another template or another entry.
- **delivered** — the state the submitted beats actually reach at that boundary, read from the beat table.
- **verdict** — `PASS`, `FAIL`, or `NOT ASSESSABLE (reason)`. `NOT ASSESSABLE` is available only where the channel rule above allows it, and it is never a failure.
- **deciding beat** — the beat number the verdict rests on: on a FAIL, the beat where the state deviated; on a PASS, the beat that delivers the requirement. **A verdict with no beat number is not a verdict, it is an impression** — and it is the one thing the two intermediate boundaries never produced.

**THE COUNT, AND WHY IT IS NOT A REDUCTION.** Merge Arrival carries **three** channel gates plus the merge entry's own **five** — each numbered diagnostic signal, the "what must NOT be present" clause, the "what must NOT be resolved" clause, the handover check, and wrong arrival. The two upstream boundaries carry **one active-question check each**. On top of all of that sits **one verdict per submitted beat**, so a 20-beat plan is answered at 20 points rather than at two. **Grounds (2026-08-21, and the reason for the 2026-09-04 change).** Measured: all eight gates that carried a verdict as requirement · verdict · deciding beat were sourced from the merge-targets entry — the three merge channels plus those five. Opening Exit and Midpoint Exit carried a tick or a cross in a grid, with no quoted requirement and no deciding beat, which is why every diagnosis read as merge-heavy. **The tool was not drifting toward the merge; the merge was the only boundary that had been given a verdict apparatus.** The consequence ran one way only: fix scope could under-price but never over-price, because CONCEPT-LEVEL's gate requires both channels failing from the opening and through all three boundaries — evidence the two upstream boundaries structurally could not produce. Giving the upstream a per-beat verdict, computed from the beats and needing no template, is what removes that asymmetry.

**Stage 1 — Opening (beats 1 → the opening's close)**
The character and listener channels here are covered by the per-beat curve, not by a boundary gate. One check remains at this boundary:
1. Active question: is at least one specific forward question still open and active? Was the question planted in Q1 beat 1 (or inherited from the PS) preserved, or replaced by an equally specific new question?

**Answer it in the four parts — requirement, delivered, verdict, deciding beat.** The requirement here is structural, so name the beats the question was planted in and last carried by rather than quoting a field.

**Stage 2 — Midpoint (the opening's close → the middle's close)**
Character and listener are again covered by the per-beat curve. One check remains:
1. Active question: is the central question still open? An arc that resolves its central question early is a forward-lean collapse even if the emotional posture looks correct.

**Answer it in the four parts, naming beats rather than quoting a field.**

**The curve is where the upstream diagnosis now lives — and it must name beats, never stages.** One recorded verdict per submitted beat: listener direction (rising · holding · falling), character register (widening · holding · narrowing), and turn (yes/no). **A run with fewer per-beat verdicts than the plan has beats is incomplete.** Judge the resulting shape against the failure signatures in the failures file for the base and the stage — they are stage-scoped, need no template, and are written as movements across beats rather than states at a point.

**Stage 3 — Pre-merge (Midpoint Exit → merge arrival)**
Three checks at merge arrival:
1. Character state: is the character's internal state at the exact merge moment compatible with the base entry point's REQUIRED CHARACTER STATE AT MERGE (the merge-targets file for the base)?
2. Listener state: is the listener's cumulative posture at the exact merge moment compatible with the base entry point's `3. REQUIRED LISTENER STATE` (the merge-targets file for that base)? **Read the state from the entry; never carry one in.** **Where the entry splits its requirement by template family, take the branch matching the identified template — never the first branch on the page.** **Three of the ten merge entries split their listener requirement by template family and seven do not. Determine which by reading the field — the split is written in it, and no list of them is reproduced here.** In one of the three, the *first* branch on the page redirects its own template family to a different merge entry altogether, so reading top-down grades the arc against a requirement that is not its own. **Where the entry splits and the template could not be determined, grade against the cross-template invariant that field itself states** — each splitting entry states one, in the same field, holding across all of its branches — quote that invariant, and report the branch-specific portion as not assessed. **Never compose an invariant the field does not state.** *(Measured 2026-08-21: an earlier claim that no merge listener entry branches by template — logged as the grounds for deleting this clause — is withdrawn. 3 of 10 entries branch and 2 of the 3 carry materially different requirements per family, so deleting the clause would have made the tool grade a Template C/F arc against the A/D branch and a T5 arc against a branch that tells it to read a different entry. The clause is kept and made concrete.)* *(Corrected 2026-08-20: this check named one required listener posture plus four disallowed ones as a base-level gate. The retired wording is deliberately not reproduced — a correction note that quotes the criterion it removes leaves the criterion in the document, and the tool reads the note too. This is the third instance in one session; see the merge-menu note above and the §4F cluster list. §5A labels forward-lean a hypothesis pending Phase 2 and Locked Decision #6 removed it as the master verdict gate — from the prompt only. Its sibling check 1 in this same stage already routed to the file correctly; this one now matches it.)*
3. Active question: is exactly one specific unresolved question active and leaning toward the merge moment to answer it? A listener holding zero questions or too many unfocused questions cannot forward-lean.

**Answer all three in the four parts above — requirement quoted and its field named, delivered, verdict, deciding beat.**

**Merge point detection — NONE HERE.** The merge point is determined once, in R1/§1, with a hard gate, and is never re-detected. *(A second auto-detection block stood here and silently defeated the §1 confirmation; Locked Decision #20 recorded its deletion on 2026-08-18, but the deletion was applied only to the system prompt. Removed from the plan 2026-08-20. Take the merge menu from the merge-targets file for the selected base.)*

**Where the merge menu comes from.** Read `6. MERGE VARIANT SELECTION` from every entry in the
merge-targets file for the selected base, per entry, per run. **No detection signal is reproduced here.**

*(Removed 2026-08-20, second sitting — for real this time. Two tables stood here giving every ROF and
FITP merge point its detection signal in story terms — a named character's act, an errand and its
object, a line of dialogue. They sat two lines below this section's own sentence declaring
that merge-point detection is NOT here, and below a note claiming they had already been deleted. This is
the third instance of the same pattern: Locked Decision #20 recorded a deletion applied only to the
prompt; the 2026-08-20 note recorded a removal from the plan that was never applied; and the guard for
Decision 12 was satisfied by the disclaimer while blind to the table beneath it. A condensed detection
table always wins over the file it condenses, because the spec is in context on every run and the file
must be opened — which is the whole mechanism of the Template D contamination.)*

Sub-step 2A produces: stage-by-stage verdict (pass/fail at each boundary) + the exact beat that caused any deviation + a FIX SCOPE signal. This is the diagnosis. Always present — not conditional on a pattern match being found.

**FIX SCOPE derivation from the two-channel analysis:**
The character state channel and listener state channel are tracked independently. Their combined failure pattern determines FIX SCOPE:
- **CONCEPT-LEVEL signal**: Both character AND listener channels fail from the opening beats and remain wrong through all three stage boundaries. No beat in Q1 achieves the required state on either channel. The story premise itself may be incompatible with the base mechanics regardless of execution quality.
- **ARC-LEVEL signal**: Both channels are on track through at least one stage boundary, then both fail from a specific beat forward — a multi-beat section is producing the wrong trajectory. Restructuring that section (moving it, compressing it, removing it) is the intervention, not fixing one beat.
- **BEAT-LEVEL signal**: One channel fails at a specific identifiable beat while the other is on track, OR both channels fail at a single beat that is clearly localized. A targeted adjustment to 1–3 beats resolves the trajectory.

**Restored 2026-08-20.** A stored signature scope is authoritative again, and the counting test that displaced it is retired. Where a signature fired, its `FIX SCOPE` decides and this 2A reading is the cross-check; where none fired, derive the scope from the stage gates per **THE SCOPE PROCEDURE** in Section 4B. Never compute a scope from how many beats change words — a deletion changes none.

---

#### Sub-step 2B — Pattern matching *(always second)*

After all three stage boundaries are mapped in Sub-step 2A, run the lookup that corresponds to 2A's result. The two lookups are path-conditional — they do not both apply to the same arc.

**If 2A passes (all stage boundaries delivered required states):**
Run **Lookup 1 — Winner template check** only.
Does the arc's overall shape match a named winner template (the winner-templates file for the base)? Compare delivered states at each stage boundary against template requirements. A novel arc that delivers all required states but matches no named template is still a clean pass. *(Corrected 2026-08-21, superseding the 2026-08-20 note here: both intermediate exit channels are per-template, so a novel arc's Opening Exit and Midpoint Exit gates are compared against the identified template's own `CHARACTER ARC` / `LISTENER ARC` Exit cells, or reported `NOT ASSESSABLE` on both channels where no template was identified — never against a base-level listener state, which no corpus file defines. The two Merge Arrival gates are merge-point-specific and are always compared.)*

**If 2A fails (one or more stage boundaries not delivered):**
Run **Lookup 2 — Failure signature check** only.
Does the failure pattern identified in 2A match a named BEAT PATTERN SIGNATURE in the failure signature library (the failures file for the base and stage)? Match the specific stage and state failure against the library.

If a named failure signature is matched:
→ Read the signature's **TEMPLATE NOTE** field. If it maps to a winner template, show where the submitted arc diverged from that template at the relevant stage boundary. This is not a separate lookup — the template reference is pre-written inside the matched failure signature entry.
→ If the TEMPLATE NOTE indicates a concept-level failure with no applicable template, surface the failure diagnosis only. No template comparison.

If no failure signature matches:
→ Novel failure — custom diagnosis from Sub-step 2A is the complete output.

Neither lookup replaces Sub-step 2A's trajectory diagnosis — they add named labels and corpus-validated fixes on top of it. When multiple failure signatures are matched in Lookup 2, Apply the failed-rule priority order in `ps_q1_mapping.md` Section 2.

| 2A result | 2B result | Output |
|---|---|---|
| Pass | Winner template match | **PASS.** Template [X] confirmed — corpus-validated, N winning scripts. |
| Pass | No template match | **PASS — Novel construction.** Required states delivered at every assessable boundary. No named template match — this construction has not appeared in the analyzed corpus, but every requirement that can be sourced is met. The two Merge Arrival gates are merge-point-specific and were compared; where no template was identified the four intermediate gates are reported `NOT ASSESSABLE` on both channels, not passed and not failed. *(Corrected 2026-08-21.)* |
| Fail | Failure signature match | Fails at [stage], beat [N]. Failure Signature [Y] — validated fix from corpus. If singleton cluster: name the one script it rests on and write the entry at full depth — **no PROVISIONAL flag** *(amended 2026-08-30)*. |
| Fail | No failure signature match | Fails at [stage], beat [N]. Novel failure — no named signature match. Custom diagnosis from Sub-step 2A is the complete output. State failure is definitive regardless of pattern match status. |

---

### Step 3 — Verdict

**Trajectory diagnosis** *(from Sub-step 2A — always present):* Which stage boundary failed? At which exact beat did the character or listener state deviate from the required path? State both character and listener state failures explicitly. If the arc passes all boundaries: confirm the delivered states at each boundary. This field is always present — it is not optional or conditional on a pattern match being found.

**Template match** *(from Sub-step 2B):* Which winner template (the winner-templates file for the base) does this arc most closely resemble? At which stage does it diverge from the template's required path? If arc passes but no template applies: write "Novel construction — states correct, no named corpus precedent."

**Failure match** *(from Sub-step 2B):* Which failure signature(s) (the failures file for the base and stage; `ps_failure_signatures.md` for PS) does this arc trigger? If multiple: which is the root cause and which are downstream effects? (Per the priority order in `ps_q1_mapping.md` Section 2, once derived.) If arc fails but no signature matches: write "Novel failure — see trajectory diagnosis above."

**Merge arrival state:** The specific listener state AND character state this arc delivers to the merge. For listener: what they are holding, what question they are leaning toward, what they must not already know. For character: her internal emotional state at the exact merge moment — what she knows, doesn't know, expects. Write both explicitly. If either matches a named failure state in the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS), name the match.

**Pass / Fail:** `PASS` requires every required-state gate DELIVERED (stage boundaries included), no stage failure signature fired, and no failed PS rule. *(Corrected 2026-08-20: a single forward-lean gate stood here. §5A records forward-lean as a hypothesis pending Phase 2, so it may not carry the verdict. The retired wording is deliberately not reproduced.)*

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
| **Data source** | the corresponding knowledge-base file PS patterns + PS failure signatures | the corresponding knowledge-base file Q1 templates + the corresponding knowledge-base file Q1 failure signatures |
| **Output** | PS EXIT STATE: listener entry state (primary) + character entry state (consistency check) | Merge arrival state: listener state + character state the base receives |
| **Checks** | 5 checks (PS_primary, listener+character entry state, forward question, irony, compatibility) | Sub-step 2A: 3 stage boundaries × 3 dimensions (CHARACTER state + LISTENER state + active question); Sub-step 2B: winner template check + failure signature check (after all boundaries) |

The PS evaluation is a scoped evaluation of a single stage. The Q1 evaluation is a chained evaluation across three stages. They use the same diagnostic language and the same state currency. The PS evaluation output BECOMES the Q1 evaluation starting state — they are sequenced, not parallel.

---

## 6. In-Progress Features (not yet built, but actively being built toward)

**PS pattern library (`ps_winner_patterns.md` / `ps_failure_signatures.md`) — COMPLETE.** PS winner patterns (12) and PS failure signatures (5) are in the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS) and the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS). The routing logic, PS→Q1 compatibility table, 5-rule standalone diagnostic, disambiguation rules, and "no match" paths are in `beat_evaluator/model/knowledge_base/ps_q1_mapping.md` (moved into the knowledge base 2026-08-18 — it had been left outside the folder during the 13-file split and was therefore missing from the uploaded project). Read that file before building any PS evaluation logic.

**PS evaluation routing — mandatory reference for Phase 3 build:**

1. **Pattern matching:** Use DETECTION SIGNALS in each PS pattern entry as the first-pass matching signal. Then confirm with the full pattern entry. Apply Disambiguation notes for boundary cases.
2. **Compatibility check:** After matching, verify the PS pattern is compatible with the declared Q1 template using the table in `ps_q1_mapping.md` Section 1.
3. **5-rule diagnostic:** Always run regardless of match confidence — `ps_q1_mapping.md` Section 2. Check order: drop-inside (Move 1) → open-and-maintain (any move) → deepen-don't-explain (middle moves) → watch-for final line (final move) → gap rule (synthesis check).
4. **No match routing:** Three sub-paths in `ps_q1_mapping.md` Section 3: (A) no match + all rules pass → novel winner pattern, route to Q1 template compatibility check; (B) no match + rule violations → 5-rule diagnostic IS the diagnosis; (C) ambiguous match → partial match note + 5-rule diagnostic as primary.
5. **FW5 routing:** Always PROVISIONAL — always co-run with 5-rule diagnostic. Never use as a primary confident match.

**PS→Q1 compatibility mechanism (resolved 2026-08-11):** Section 5C Step 1 Check 5 is now specified. The lookup is in `ps_q1_mapping.md` Section 1. Base compatibility is encoded in each PS pattern's BASE ALIGNMENT field in the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS).

**Merge readiness check** — Requires one-time base analysis (not per-script). Plan:
read ROF kitchen, ROF towel, and FITP hospital merge entry points; document what specific
listener state each entry point requires for the base moment to land. Once that analysis
is done, merge readiness slots into all three modes: writer selects base → tool checks
if their beat arc builds toward the state that base entry point requires. This is a
separate task from pair analysis and only needs to be done once per base.

---

## 7. Script Reading Rules (locked)

These rules apply whenever reading any script for beat extraction.

**Rule 1 — Ignore sluglines**
Lines in the format `[Exterior/Interior, Location, Time]` are production notes. Skip entirely.

**Rule 2 — PS identification (PERMANENT — do not change)**
Column AN in the CSV = the winning PS number. Read the PS text from the script document
at that number. **Never use column AO** — confirmed wrong on RCPI2246, RCPI5954, RCPI3191.
If AN = Base: no PS was used. The script body begins at the first non-slugline line
after the "Script:" header.

**Rule 3 — Always read the full PS before forming any judgment (PERMANENT)**
A PS may open with Damon's compulsion and close with Talia's destiny — or vice versa.
The full arc determines the correct frame. Never classify a PS from a partial read.
(Precedent: RCPI3793 PS 1 — partial read produced wrong classification.)

**Rule 4 — Base identification**

| Base | Early markers |
|---|---|
| FITP | "packhouse has a dungeon" / "alpha edward is an alcoholic" |
| ROF | "jeweled hand cracked across talia" / "blood spilled from talia" |
| Mating Ball | "eve of the mating ball" / "wolfless runt of the red moon pack" |
| MTVA | "marrying me off to the most vicious alpha" |

**Rule 5 — Heavily rewritten scripts**
If topsheet notes "Heavy base changes," canonical markers may not appear verbatim.
Flag as needing manual merge point review.

---

## 8. Validation

**Check 1 — Back-test on analyzed pairs**
Run the tool on a script already manually analyzed in beat_learnings.md. Does the
tool's verdict match the human analysis? Do this before any real writer uses it.

**Check 2 — New script, human judgment**
Run the tool on a script not in the analyzed pairs. User reads the Q1 and the tool's
output. Does the feedback feel correct and actionable? Qualitative gate — user judgment only.

**Check 3 — Real-world result**
First Q1 a real writer submits, gets evaluated, writes from the feedback, tests on Meta.
Does it win? This is the only honest validation.

---

## 9. Pending Script Detection Rule (permanent — 2026-07-26)

**This rule applies to Pending scripts only. Done scripts (Winner Pass, Pair winners/losers) are unaffected.**

A Pending script with `q1_pct > 50%` or `base = unknown` must have Tier 3 re-detection
run before it can be added to any beat extraction workflow. Its merge point is unreliable
until Tier 3 confirms it.

**Two execution paths — use the right one:**

| Context | How to run Tier 3 |
|---|---|
| **CLI / terminal** | `python3 beat_evaluator/tools/detect_script.py < file.txt` — Tier 3 fires automatically via Claude API when `q1_pct > 50%` or `base = unknown`. Requires `ANTHROPIC_API_KEY` set in the shell. |
| **Workflow agents** | `ANTHROPIC_API_KEY` is NOT exposed to subprocesses — the API call inside `detect_script.py` will fail silently and fall back to Tier 1/2. Instead, the agent must perform Tier 3 natively: read the script, compare against known base beat sequences (in `BEAT_SEQUENCES` in `detect_bases.py`), find the earliest merge point, calculate `q1_pct` directly. |

### Current Pending inventory state (as of 2026-07-26)
| Group | Count | Action |
|---|---|---|
| Pending winner candidates needing Tier 3 (q1_pct > 50%, CPI < $6, spend > $100) | 11 | Re-detect now — may join winner pool |
| Other Pending scripts with q1_pct > 50% or base=unknown | 64 | Re-detect at time of need, before any beat extraction |
| Pending scripts with q1_pct ≤ 50% and known base | ~232 | Detection reliable — ready when needed |

The 11 Pending winner candidates: RCPI2174, RCPI3194, RCPI2064, RCPI2173, RCPI1835, RCPI3295,
RCPI2470, RCPI1626, RCPI5510, RCPI2458, RCPI2157.

---

## 10. Bulk Beat Extraction — Inventory Sync Rule (permanent — 2026-07-26)

Whenever a bulk beat extraction workflow completes, the update-inventory agent MUST
include both steps — not just the JSON write:

1. Update `beat_evaluator/data/inventory.json` (set status = "Done — Winner Pass" for succeeded scripts)
2. Run `python3 beat_evaluator/tools/upload_inventory.py` to sync the Google Sheet

The agent prompt template must explicitly list step 2. Stopping at step 1 leaves the
Google Sheet stale — it will not auto-sync. This was the gap in the 2026-07-26f batch
(10 new winners extracted, JSON updated, sheet not uploaded until manually run).

**Correct update-inventory agent prompt (use this template):**
```
Update inventory status for these scripts in beat_evaluator/data/inventory.json.

Succeeded: [...]
Failed: [...]

For each succeeded script: set status to "Done — Winner Pass".
For each failed script: leave status unchanged (keep "Pending").
Write the updated inventory.json back to disk.
Then run from /Users/abhiwadhwa/Documents/TAB-Project:
  python3 beat_evaluator/tools/upload_inventory.py
Report: list each code and its new status, and confirm whether the upload succeeded.
```

---

## 11. Build Sequence (was §10)

**Phase 1 — Data collection (NOW — in progress)**
Continue reading beat pairs. Stop when learnings are confirmatory, not new.
Target: enough ROF pairs that ROF patterns are as well-understood as FITP.

**Phase 2 — Reference library construction**
Four workstreams, all must complete before Phase 3. Each is independent — they can run in any order or in parallel.
**Data sources: see Section 5B DATA SOURCES block — mandatory reading before any Phase 2 agent is written.**

1. **Winning Q1 pattern library (the winner-templates file for the base) → the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS)** — read all winner `beat_tables/` files grouped by base; for each template, identify: required emotional outcomes (character + listener) at each stage boundary (Opening/Midpoint/Pre-merge), why each stage state enables the next, illustrative beat paths that commonly produce each state (from winner scripts — not requirements), stage transition signals, and what wrong moves break the required state at each stage; write named templates per base (ROF, FITP, Extended ROF). One synthesis agent per base.

2. **Merge-point listener state targets (the merge-targets file for the base) → split across both files** — read each base's merge entry point from `script_cache/`; write the success half (required state + why it lands + diagnostic test) to the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS); write the failure half (wrong arrival states) to the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS). One agent per base.

3. **Q1 failure signature library (the failures file for the base and stage) → the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS)** — read all loser `beat_tables/` files; for each failure signature, identify: at which stage boundary the arc failed to produce the required emotional state, what wrong state it produced instead, what the listener is holding (and not holding) at merge as a result, and why that wrong arrival state means the base moment cannot land; cluster Phase 1 failure instances with any new patterns from the full loser set; write named Q1 failure signatures. One synthesis agent per base.

4. **PS pattern library — winners + losers (`ps_winner_patterns.md` / `ps_failure_signatures.md`) → split across both files** — winner PS patterns: identify what listener entry state each PS family delivers to the Q1 Opening stage, and which Opening stage required listener outcomes each pattern sets up correctly vs. conflicts with → the winner-templates file for that base (`rof_winner_templates.md` / `fitp_winner_templates.md`; `ps_winner_patterns.md` for PS); loser PS failure signatures: identify what wrong listener entry state each failure pattern delivers, and why that entry state breaks the Opening stage's required listener outcome before the Q1 begins → the failures file for that base and stage (`rof_failures_*.md` / `fitp_failures_*.md`; `ps_failure_signatures.md` for PS). One agent for winner PS extractions, one agent for loser PS extractions.

**Both output files require a table of contents at the top** — they will be long.

Prerequisite for workstream 3: sufficient loser coverage per base (target: 3–5 structurally distinct losers per base).
Prerequisite for workstream 4: all winner and loser PS extractions complete (status: 114 done, 1 pending RCPI6047 data error).
Review output after each workstream before starting the next.

**Phase 3 — Mode 1 build (LOCKED 2026-07-29)**

*What Mode 1 does: writer submits beat plan + base → tool evaluates arc → three-part output.*

**Step 1 — Build the evaluator engine**
Input: writer's beat list + base selection.
Tool reads each beat → determines listener state it creates → tracks if arc builds toward
forward-lean urgency or drifts toward grief/resignation/confusion → checks each beat against
failure signatures (the failures file for the base and stage) → matches overall arc against winning templates (the winner-templates file for the base) → checks
final listener state against merge-point target for chosen base (the merge-targets file for the base) → checks PS-Q1
alignment (`ps_winner_patterns.md` / `ps_failure_signatures.md`).
Output: raw findings — per-beat emotional readings, flagged beats, matched failure signatures,
matched template or none, pass/fail verdict.

**Step 2 — Build the output formatter**
Input: raw findings from Step 1.
Tool finds the specific corpus learning that applies to each flagged beat → names the real
script that made the same mistake and its CPI cost → generates a concrete one-action
suggestion → assembles the 5-column beat table → writes overall verdict → generates
structural fix.
Output: three-part writer-facing response —
  Part 1: Beat-by-beat table (# / What happens / Underlying emotion / Listener state /
          Problem / Suggestion + Why)
  Part 2: Overall verdict (closest winning template / failure mode named / pass or fail
          against merge-point target)
  Part 3: Structural fix — correct ordering of the writer's existing beats, what to prune,
          and what TYPE of beat is missing, what it needs to achieve, and one labelled
          example of that beat's shape (exemplar rule, LD #21). Writing the writer's
          actual beats remains Mode 3.
  [Superseded 2026-08-18 by the six-section output, LD #20.]

**Step 3 — Smoke test with synthetic beat plans**
Construct 2-3 beat plans from scratch (not from old scripts, not from real writers):
  - One arc clearly matching a winning template → must PASS
  - One arc with a known failure signature → must FAIL and name the correct failure mode
  - Optionally one borderline arc → confirm tool handles ambiguity sensibly
Check: does the tool pass the good arc, fail the bad arc, name the right failure mode,
and propose the correct structural fix? Confirms engine fires before any real writer
touches it. NOT a back-test on 128 beat tables — those are from finished scripts, wrong
data type for this validation.

**Step 4 — Fix what doesn't fire**
If smoke test shows wrong verdict, no verdict, or wrong structural fix: go back to Phase 2
rule definitions, tighten what is too vague, re-run smoke test. Repeat until all obvious
cases produce the correct output.

**Step 5 — Real writer submits a real beat plan**
A real writer submits their actual beat plan for a script they are planning to write.
Tool runs full evaluation. User reads the output and judges:
  - Did the tool flag the right beats as broken?
  - Is the failure mode it named actually what is wrong?
  - Is the structural fix correct — would reordering those beats fix the arc?
  - Is the suggestion specific enough that the writer knows exactly what to do?
Qualitative usability gate — only honest test before real writers use it at scale.
Passes when the output would genuinely help a writer improve their script before writing it.

**Phase 4 — Mode 2 build**
6. Build beat extractor (finished script → auto-extract beats)
7. Wire extractor into Mode 1 evaluator
8. Test on cached scripts from the analyzed pairs

**Phase 5 — Mode 3 build**
9. Verify exemplar retrieval: confirm all exemplar script codes named in the corresponding knowledge-base file have valid Drive
   file IDs and `q1_pct` values in `inventory.json`. (No prose cache needed — Q1 prose is fetched
   live from Drive at generation time; boundary is already stored as `q1_pct`, no re-detection.)
10. Build pattern-match retrieval (find 3-5 winning scripts closest to writer's beats)
11. Build Q1 generation prompt (fetch exemplar prose live from Drive → slice to `q1_pct` →
    use as generation examples alongside aligned beats + base target)
12. Build PS generation: look up paired PS pattern from the corresponding knowledge-base file → fetch PS exemplar prose from
    Drive → generate PS aligned to the Q1 template. Writer gets both PS + Q1, paired.
13. Build writer-tool alignment flow (how writer and tool discuss and agree on beats)
14. Add merge readiness module (after merge-point analysis is complete)

---

### Phase 5 — build state as measured 2026-09-19

**Steps 9 and 11 above are superseded.** They assume the tool fetches exemplar prose live from Drive at
generation time. The live tool cannot reach Drive, so the openings are carried as an uploaded knowledge
file, `winning_openings.md` — twelve Q1s as prose, each cut at its handover, with a header giving shape,
what it opens on, where it hands over, CPI and Q1%.

**Steps 10, 12 and 13 are written and unrun.** `system_prompt_v2.md` carries the whole writing section:
when it runs, settling the beats before writing, choosing an entry by shape and handover (handover
decides a tie), what the entry supplies (register, pace, interiority/action balance, the approach to the
handover), what `characters.md` supplies, the PS route via `ps_q1_mapping.md`, `tab_prose.md` as the
target, and four things to produce. No writing run has happened.

**The blocking condition is coverage of the example library.** `arc_routing.md` can name 14 arcs (ROF-A,
B, C, D, E, F1, F2, G; FITP-T1, T2, T3, T4, V1, V2 — FITP-T5 is excluded by instruction). Against the
arc rosters in `winner_templates.md`:

- **Verified member of the arc its label names — 5 arcs.** ROF-A (RCPI2174), ROF-D (RCPI3215, RCPI6091),
  ROF-E (RCPI5981), FITP-T1 (RCPI3962), FITP-T4 (RCPI3249).
- **Entry declares itself unusable — 1 arc.** ROF-C (RCPI2246: hands over at 0.3%, PS only).
- **Label untested — 2 arcs.** ROF-G (RCPI2488) and FITP-T2 (RCPI3931) are scaled-in-production scripts
  chosen deliberately over roster members; neither has a beat table, so neither shape label has been
  measured. ROF-G's members are RCPI2470 and RCPI3256; FITP-T2's are RCPI3963, RCPI4013, RCPI4093.
- **Entry belongs to no arc — 2 entries.** RCPI3294 (labelled Template F) was read in full and removed
  from both ROF-F1 and ROF-F2. MCPI1032 is absent from `inventory.json`.
- **Entry unreachable — 1 entry.** RCPI5761 is labelled T5, and no submission is routed to T5.
- **No opening at all — 6 arcs.** ROF-B, ROF-F1, ROF-F2, FITP-T3, FITP-V1, FITP-V2.

**The prose itself is sound.** All twelve entries were checked fragment by fragment against
`script_cache/` on 2026-09-19: 66 of 66 prose fragments verbatim. The problem is which arc each entry is
filed under, not what the entries contain.

**REPAIR, 2026-09-19c — two arcs given a verified member's opening.** `winning_openings.md` now holds
fourteen entries. Added: **RCPI5956** for ROF-F1 (the hunt; opens on Damon, hands over at the packhouse
kitchen at Marcy's blow; 1,129 words, 11.8% of the script against the recorded 11.6) and **RCPI2470** for
ROF-G (opens on Talia at six with her dying mother's ruby ring, hands over at the guest suite with Talia
behind the curtain; 3,698 words, 42.5% of the body against the recorded 41.6). Both spans were cut at the
boundary recorded in the script's own beat table, and every prose fragment was checked back against
`script_cache/`. Verified-member coverage is now **7 of 14 arcs** (ROF-A, ROF-D ×2, ROF-E, ROF-F1, ROF-G,
FITP-T1, FITP-T4).

**FITP-T2 was attempted and withdrawn — the roster member is the same story as the entry already there.**
RCPI3963 was written in and then removed: its prose opens byte-identically to RCPI3931's, both hand over
at Sylvie's first contact, and the two run 47.6% identical overall. The file's own rule is one entry per
story, so keeping both would break it. What this settles is the opposite of a gap: **RCPI3931's T2 label
is almost certainly right**, since the arc file files the mirror family (RCPI3963, RCPI4013) as one
concept inside T2. Confirming it needs RCPI3931's beat table, not another entry. A non-duplicate verified
member for T2 would be **RCPI4093** (school / Moon Festival — a different concept in the same arc), which
has no cached text and sits in the fetch batch.

**BATCH 2, 2026-09-19c — three more arcs given a verified member's opening; seven scripts fetched to
`script_cache/`.** `winning_openings.md` now holds **seventeen** entries. Added: **RCPI6975** for ROF-F2
(opens on the herald calling Talia's name at the Luna Trials; hands over with Damon unable to catch
Marcy's real scent; 3,730 words, 38.3% against the recorded 38.4) · **RCPI4907** for FITP-T3 (opens on
Damon's rigged Luna trials; hands over at Sylvie's first words; 4,470 words, 42.6% against 43.4) ·
**RCPI4093** for FITP-T2 (opens in the Red Moon High courtyard; hands over at Sylvie's first words;
2,556 words, 32.5% against 32.4). Each cut at the boundary recorded in the script's own beat table and
fragment-checked against `script_cache/`.

**One entry per story, measured not assumed.** ROF-F2's RCPI6088 and RCPI6975 run 63.4% identical — the
arc file's "one story told twice" confirmed — so only RCPI6975 is entered. FITP-T3's three members run
39–58% identical to each other; only RCPI4907 is entered. In both cases the entered script is the
cheapest of its group on CPI. RCPI4093 is a genuinely different concept from RCPI3931 inside FITP-T2
(school / Moon Festival vs the mirror), so both stand.

**HELD BACK — RCPI6390, a boundary our own records contradict.** It is a third, non-twin ROF-F2 story,
but its beat table places the merge at Mother Mira's prophecy and the crack across the pedestal (line
944, 22.7% of the body) while its recorded `q1_boundary_text` and `q1_pct` both point to Marcy's fear of
humiliation (line 1070, 31.7% against a recorded 33.2). No entry was cut. Resolving it needs the merge
read by hand; the arc is covered meanwhile by RCPI6975.

**Cached this session (7 new files in `script_cache/`):** RCPI6088, RCPI6975, RCPI6390, RCPI4397,
RCPI4907, RCPI5030, RCPI4093. Four are alternates now available without a fetch.

**Verified-member coverage is now 10 of 14 arcs** — ROF-A, ROF-D ×2, ROF-E, ROF-F1, ROF-F2, ROF-G,
FITP-T1, FITP-T2, FITP-T3, FITP-T4. Not covered: ROF-B (nothing to write — its winners run 0.1–0.5% of
the script as story), ROF-C (its entry, RCPI2246, is a member but declares it has no opening to learn
from), FITP-V1 and FITP-V2 (one script each, observed variants rather than templates).

**BATCH 3, 2026-09-19c — ALL 14 ROUTABLE ARCS NOW HAVE AN OPENING.** `winning_openings.md` holds
**twenty-one** entries. Added in this batch: **RCPI1919** for ROF-B · **RCPI3388** for ROF-C ·
**RCPI2122** for FITP-V1 · **RCPI3295** for FITP-V2. Two further scripts were fetched to
`script_cache/` (RCPI3388, RCPI2122).

**Arc → entry, complete:** ROF-A RCPI2174 · ROF-B RCPI1919 · ROF-C RCPI3388 · ROF-D RCPI3215 +
RCPI6091 · ROF-E RCPI5981 · ROF-F1 RCPI5956 · ROF-F2 RCPI6975 · ROF-G RCPI2470 · FITP-T1 RCPI3962 ·
FITP-T2 RCPI4093 (+ RCPI3931, the scaled pick, label still untested) · FITP-T3 RCPI4907 · FITP-T4
RCPI3249 · FITP-V1 RCPI2122 · FITP-V2 RCPI3295.

**Two entries state a limit on their own face, because the limit is the arc's, not the file's.**
ROF-B's entry (RCPI1919) records that the arc has no Q1 at all — the PS runs, ends mid-sentence on an
ellipsis, and the base's kitchen scene is the script's first scene; all three of its scripts run
0.1–0.5% of the script as story. FITP-V1 and FITP-V2's entries each record that the variant rests on
one script and is an observed variant rather than a template.

**ROF-C was reachable after all.** Its existing entry (RCPI2246) hands over at 0.3% and says it has no
opening to learn from, but a third roster member, RCPI3388, carries a full 40.8% Q1 and simply had no
cached text. Fetched and entered; the arc is properly covered.

**RCPI2122's cut is a scene boundary, not the recorded percentage.** Its beat table has only six beats
(extreme compression) and the last ends at 34% of the body, while the recorded `q1_pct` of 45.2 falls
inside the delegation-week dialogue — a documented FITP base door. The entry is cut at the scene break
immediately before Edward's summons (41.8%), so no base scene is included. Note that the servant-life
narration just above that break is itself a documented base door: if a later read places the handover
there instead, this entry shortens by about 8%.

**Prose verification, all twenty-one:** every entry fragment-checked against `script_cache/`; 20 of 21
return 6/6 matched fragments, and the twenty-first (RCPI1919) is a single line, hand-checked.

**RCPI3294 REMOVED, 2026-09-19c (Abhi's decision).** It was filed as Template F; September read it in
full and placed it in neither ROF-F1 nor ROF-F2, and `winner_templates.md` states it "grounds nothing
here." With ROF-F1 (RCPI5956) and ROF-F2 (RCPI6975) both now carrying a real member's opening, the
entry offered a writer a register under a label the corpus has disowned. `winning_openings.md` holds
**twenty** entries. Its text remains in `script_cache/RCPI3294.txt`.

**Three entries still carry an untested shape label** — RCPI2488 (Template G), RCPI3931 (T2) and
MCPI1032 (unplaced). All three are scripts that scaled in production and were chosen on that basis;
none has ever had its beats read, which is why its arc is an inherited assumption rather than a
measurement. All three are cached, so settling them is a reading job with no fetch. Doing so would
also give three scaled winners the beat tables the corpus lacks. Agreed as the next piece of work.

**BOUNDARY FAILURE FOUND AND ACTED ON, 2026-09-19c — four scripts checked, four recorded boundaries
wrong.** Three entries were re-cut and one was removed. `winning_openings.md` holds **nineteen**
entries and **13 of 14 arcs** are covered (FITP-V2 now has none).

**The mechanism.** A recorded `q1_pct` is found by matching the base's exact wording. Where a writer
re-voices the base's early scenes, nothing matches until much later, so the recorded figure places the
handover well past where it is — and a Q1 cut at it carries base scenes. The deciding rule is already
project standing: *a base scene rewritten in the writer's own voice is still the base.* Each check was
run blind — the reader was given neither the recorded figure nor our cut — and asked for the
scene-order point and the verbatim point separately, so the gap is visible.

| script | recorded | read | gap |
|---|---|---|---|
| RCPI3931 | 46.0% | 22.7% | base's pre-A, B, C re-voiced; verbatim first hits at Sylvie |
| RCPI4093 | 32.4% | 12.2% | 178 lines / 4 base scenes late |
| RCPI4907 | 43.4% | 24.0% | scenes above the cut deleted and replaced, not re-voiced — the two methods agree here |
| RCPI3295 | 6.0% | 52.8% (92.3% under a stricter reading) | recorded figure far too EARLY; only one verbatim hit in the whole document |

**RCPI3295 IS ALSO FILED UNDER THE WRONG BASE — unresolved.** Inventory, its beat table and
`winner_templates.md` all call it FITP, and the arc file names it *FITP-V2: cold start base control*,
"the baseline against which all other FITP Q1 architectures should be measured." The blind read finds
the ROF spine running in order from Damon's arrival at Red Moon: ROF-B arrival → ROF-C feast → ROF-E
suite encounter (Marcy kneeling, Talia at the door with towels) → ROF-H "a girl living in the attic" →
ROF-I. Its entry was removed rather than re-cut, because a wrong base is not a cut problem. **One
blind read is not enough to overturn a corpus record — this needs a second, independent read before
anything in the arc file or the inventory is changed.**

**Corpus-level consequence, NOT fixed here.** All 136 beat tables were cut at these recorded figures.
[[session_state_2026-09-13]] found the same disagreement on 3 of 5 held-out scripts and set it aside;
it is now 4 of 4 on a different sample. This belongs in its own workstream, not inside the library.

**Also open: RCPI2488's label is wrong.** Routed blind from its own beats: the rival takes the
necklace but her standing rests on being a noble Alpha's daughter and his betrothed, so R2 answers No
and the stolen-inheritance question is never reached; and at first perception the pull is written
entirely on Talia's side while Damon shows interest without his own firing — which R4 sends to "no ROF
arc." Its Template G entry has not been changed pending Abhi's decision. Newly measured from the same
read: base ROF, Q1 26.8%, hands over at the ROF kitchen-at-midnight scene. RCPI3931 (T2) and MCPI1032
(unplaced) were both confirmed correctly filed by the same method.

**TWO SCRIPTS EXCLUDED FROM WRITING EVIDENCE ONLY — Abhi's decision, 2026-09-19c.** RCPI2488 and
RCPI3295 are removed from `winning_openings.md` and are not to be used as writing evidence.
**Everything else about them stands unchanged** — inventory rows, beat tables, their sections in
`winner_templates.md` and `relationships.md`, and FITP-V2's two routing lines in `arc_routing.md` are
all left as they are. The arc FITP-V2 remains a routing destination; it simply has no opening to write
from. Their cached text is retained.

Grounds. RCPI2488: routed blind from its own beats it reaches no ROF arc — the rival's claim does not
rest on the necklace, and at first perception the pull is written on Talia's side while Damon's never
fires. RCPI3295: its base is disputed (records say FITP; a blind read finds the ROF spine running in
order from Damon's arrival at Red Moon) and its recorded 6.0% boundary is contradicted by that read at
52.8%. Abhi's ruling: it is a Power Start, and a script whose handover is unsettled is not evidence for
how to write an opening.

`winning_openings.md` holds **eighteen** entries. **13 of 14 arcs** have an opening; only FITP-V2 has
none. (Correction to a claim made in this session: ROF-G was NOT emptied by RCPI2488's removal — the
arc's verified member RCPI2470 was entered earlier the same day and still holds it.)

**STYLE SPREAD MEASURED — 7 of 14 arcs, 2026-09-19c.** Method and questions: `style_spread_questions.md`.
`winning_openings.md` holds **twenty-two** entries; every entry carries a **Told** line in one fixed
shape, and **Shape** is now the arc's name alone so two entries of one arc read under the same name.

**Arcs with no spread — one telling, one entry is enough.** ROF-A: its three winners are one Q1
submitted three times, two byte-identical and the third nine words apart. FITP-T3: three dated drafts
by one writer six weeks apart. ROF-C: two of its three have no Q1 at all (the base's first scene is the
script's first scene); only RCPI3388 writes an opening.

**Arcs with spread — both instruments now entered.** ROF-G (RCPI2470 roving/ahead/fifteen years vs
RCPI3256 first person/one head/one evening) · ROF-F2 (RCPI6975 first-then-third vs RCPI6390 third
throughout, four heads, a separate act for Damon) · **ROF-D, added this pass**: eleven members read,
and they sit at two ends of one axis — RCPI3298, RCPI3251 and RCPI2458 stay close on Talia, enter no
other head and keep the listener level with her, while RCPI6061, RCPI7000, RCPI3283, RCPI6091 and
RCPI3215 rove through Edward, Damon and Marcy and hand the listener the secret history she never
learns. Both library entries were from the roving end; **RCPI2458 added** as the close/level
instrument. **FITP-T1, added this pass**: seven members, all one shared Q1 (a cluster of eight cached
scripts carry it near line-for-line), with two variations — **RCPI4220 added**, which narrates Damon's
half as "I" rather than third.

**A canon pair worth keeping.** RCPI3793 and RCPI4488 are the same script at first contact except that
3793 gives Talia the pull herself — *"a strange sensation that filled me with an unfamiliar warmth"* —
and 4488 moves that warmth out of her head into the listener's, leaving her only fear. Same beat, one
breaks the standing canon rule and one does not. RCPI3388, the ROF-C entry, carries the same violation.

**Boundary corrections found in passing.** Every script read had its Q1 established from scene order,
not from its recorded figure. Notable: RCPI3283 has NO base in it at all — the whole submission is the
writer's own work, and it is filed inside ROF-D like the rest. RCPI2064 runs 45.9%. RCPI6176's own
in-body "ROF BASE BEGINS" marker sits 54 lines below where the base actually starts; RCPI3961's sits 45
lines above.

**Still unmeasured for spread: 5 arcs** — ROF-B (2 unread), ROF-E (4), ROF-F1 (1), FITP-T2 (2),
FITP-T4 (3). Twelve scripts, of which nine need fetching. FITP-V1 and FITP-V2 are single scripts with
nothing to compare.

**STYLE SPREAD COMPLETE — all 14 arcs, 51 winners read, 2026-09-19c.** `winning_openings.md` holds
**twenty-four** entries, each with a **Told** line. Every winner's Q1 was established from scene order
rather than from its recorded figure.

**Arcs holding one telling — one entry each.** ROF-A (three submissions of one Q1) · ROF-B (all three
have NO Q1 at all: the base's first scene is the script's first scene; RCPI2245 and RCPI3989 are one
text differing only in their tails) · ROF-C (two of three have no Q1; only RCPI3388 writes an opening) ·
FITP-T3 (three dated drafts by one writer) · FITP-T4 (RCPI3249, RCPI3362, RCPI4272, RCPI3798 — four
unrelated stories, all told roving with the listener ahead for ~60%).

**Arcs holding two instruments — both entered.** ROF-D (close/level RCPI2458 · roving/ahead RCPI3215,
RCPI6091) · ROF-E (**added this pass**: first-person Talia, level, one day RCPI5981 · chronicle,
roving, a century, opens on a law RCPI3328 — RCPI3190 is the same writing as RCPI3328 at 79%, the
revision changing amnesia to reincarnation without changing the telling; RCPI3313 is roving too) ·
ROF-F1 (**added this pass**: third roving RCPI5956 · **first person Damon throughout** RCPI6370, in
which Talia is never entered) · ROF-F2 (RCPI6975 · RCPI6390) · ROF-G (RCPI2470 · RCPI3256) · FITP-T1
(the shared Q1 RCPI3962 · RCPI4220, which narrates Damon's half as "I") · FITP-T2 (roving RCPI3931 ·
close RCPI4093; RCPI3963 and RCPI4013 are told as RCPI3931 is).

**What separates tellings, measured across all 51:** person and distance · whose heads · how much of
the Q1 keeps the listener ahead of Talia · time covered · whether it opens on a person or on a
place/law. Person did not vary inside ROF-D or FITP-T4; heads and listener position did. Full method:
`style_spread_questions.md`.

**Findings recorded, not acted on.**
- RCPI4272 carries `PS0: Produce Base Script as is` and a `BASE SCRIPT:` heading, yet holds 2,057 words
  of the writer's own material above the base. The label is wrong.
- RCPI3313 (ROF-E), RCPI3798 and RCPI4272 (FITP-T4) open on the identical sentence — one "Parallel
  Prophecies" story written once for each base, filed in two arcs.
- RCPI3213's body heading is `BASE SCRIPT:`, not `Script:` — anything keying on the literal string
  misses it.
- **The Write tool strips end-of-line whitespace**, destroying the hard-break markers Drive exports
  carry. Cached scripts must be written through the shell, not Write.

**What has to be true before a writing run means anything:** an arc the router can reach has an opening
that belongs to it. ROF-F1, ROF-F2, ROF-G, FITP-T2 and FITP-T3 can each be supplied from members already
in the corpus with beat tables. ROF-B's winners run 0.1–0.5% of the script as story — whether that arc
needs a written opening is a judgement, not a gap. FITP-V1 (RCPI2122) and FITP-V2 (RCPI3295) rest on one
script each and are recorded as observed variants rather than prescriptive templates.
