# 5B-2 — Workflow Retrospective

**Rule:** This file follows the WORKFLOW RETROSPECTIVE RULE (CLAUDE.md, 2026-07-31).
**Workstream:** 5B-2 — Merge Targets
**Status at close:** COMPLETE. Output: `beat_evaluator/model/winner_templates.md`, appended as `## MERGE TARGETS` section.
**Sessions:** 2026-08-01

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

**Output:** A `## MERGE TARGETS` section appended to `winner_templates.md`, containing one entry per distinct base merge scene. For a show with two bases and three distinct merge entry points (two on one base, one on the other), this produces three entries total.

**Why it is needed:** The tool evaluates whether a writer's arc arrives at the base merge scene in the correct emotional state. The winning template entries (5B-1) describe the Q1-side view: what state does each template exit into at merge? The merge targets (5B-2) describe the base-side view: what state does each base entry point require? The tool's pass/fail gate is the match between these two. Without 5B-2, the tool can describe what a writer's arc built toward, but cannot assess whether that arrival state matches what the base needs to land.

**Depth requirement:** Each entry must be actionable for a tool making a binary pass/fail decision. Sections that exist but contain 1-2 sentences are useless for tool decisions — they describe the requirement without giving the tool any signal to check against. The minimum standard: the diagnostic test section must name specific, checkable signals in the final 2-3 pre-merge beats.

**Entry format:** See `architecture.md` Section 5B-2 — mandatory format spec. Read before writing any synthesis agent prompt.

---

## 2. INPUT DATA: FORMAT AND HOW TO READ IT

**Primary data source:** `beat_evaluator/data/script_cache/RCPIXXXX.txt` — one cached script per file, full prose text with sluglines stripped and PS blocks at the top.

**Secondary data source:** `beat_evaluator/model/beat_learnings.md` — pair-comparison learnings, used to identify which scripts confirmed or violated merge requirements.

**How to read the script cache for merge entry content:**

The merge entry text is the base content beginning at the Q1 boundary (identified via `q1_pct` in `inventory.json`). For a script at Q1=15%, the merge entry text begins at approximately 15% through the document. The exact boundary is confirmed by finding the first scene slug or narrative marker that matches the known base opening.

What to extract:
- The exact prose text of the base's opening scene (verbatim — this becomes the BASE ENTRY POINT section)
- The character's state at the moment the base opens (this grounds REQUIRED CHARACTER STATE)
- The narrative mechanism that delivers the character to this scene (this grounds THE HANDOVER MECHANISM)

**How to identify the merge entry point without a pre-computed boundary:**

If the script cache text is available but no boundary marker is given, scan for the base's known opening line or scene slug. For each base, there is one reliable textual marker that is identical across all scripts using that base — find it by reading 3-4 scripts on that base and identifying the shared verbatim line where the base begins.

**What the beat tables add:**

The pre-merge beats in `beat_tables/RCPIXXXX.json` (the final 2-4 beats before `boundary_marker`) show the listener state at the handover moment. These are the source for REQUIRED LISTENER STATE — not the script prose, but the beat table's `listener_state` column at the last beat before merge. Cross-reference multiple winner beat tables on the same base to find the invariant listener state (what is the same across all confirmed winners), which becomes the required state description.

---

## 3. METHODOLOGY THAT WORKED

### 3A. One agent per base entry point, not one agent per template

The key structural insight: merge entry requirements are base-specific, not template-specific. All winning templates that use the same base share the same merge entry requirement. One synthesis agent per distinct base entry scene is the correct unit — not one per template.

For a base with two distinct entry scenes (early entry vs. late entry — e.g., different locations within the same base), write two entries. They share the same base but have different listener state requirements and different handover mechanisms.

**Agents run in parallel.** Each agent's task is independent: it reads the scripts for one base entry point and writes one entry. No agent depends on another's output.

### 3B. What each agent reads

Each agent receives three input categories:
1. **Verbatim base text** — 2-3 scripts' merge entry prose extracted from `script_cache/`. Quote directly; do not summarize. The verbatim text becomes Section 1 of the entry.
2. **Winner beat table pre-merge beats** — the final 2-4 beats from winner scripts on that base, from `beat_tables/`. The `listener_state` column at the boundary beat is the primary evidence for REQUIRED LISTENER STATE.
3. **Loser beat table pre-merge beats** — the final 2-4 beats from known loser scripts on the same base. These are the source for WHAT WRONG ARRIVAL LOOKS LIKE: what listener state does a loser deliver at this entry?

**Cross-reference texts must be included explicitly.** If an entry must reference the OTHER merge entry on the same base (e.g., the early-entry entry must describe the late entry in passing, for the variant-selection section), include the verbatim prose for that other scene in the agent's prompt under a clearly labeled `CROSS-REFERENCE TEXT:` heading. Do not rely on the agent to retrieve or reconstruct it.

### 3C. The 8-section output format

Each entry has 8 sections. The format was derived through iterative planning (see CLAUDE.md WORKFLOW RETROSPECTIVE RULE — this file documents the final working format only):

```
1. BASE ENTRY POINT + WHAT IT ACHIEVES
   Verbatim or near-verbatim base prose, followed by 3-4 sentences on the scene's
   psychological function as a receiving vessel.

2. REQUIRED CHARACTER STATE
   What state the character must be in at the merge point — position/action,
   level of awareness, what she must NOT know or feel. 3-4 sentences.

3. REQUIRED LISTENER STATE
   Specific emotional posture + open question the listener must hold. What must
   NOT already be resolved. 2-3 confirmed-winner script pointers inline.

4. WHY THIS STATE MAKES THE BASE LAND
   What the base moment does to a listener in the required state. The psychological
   mechanism connecting arrival state to effect. 4-5 sentences.

5. THE HANDOVER MECHANISM
   Exactly how the last pre-merge beat bridges to the first base beat.
   The precise connection point, not the general mechanism. 3-4 sentences.

6. MERGE VARIANT SELECTION  [only for bases with multiple entry points]
   What signals in the Q1's final beats indicate which entry variant is the target.
   When does a Q1 accidentally target the wrong variant? 3-4 sentences.

7. WHAT WRONG ARRIVAL LOOKS LIKE  [→ migrates to failure_signatures.md in 5B-3]
   2-3 named wrong arrival states. Per entry:
   *Construction mistake:* [what the writer did in Q1]
   *What the listener holds:* [resulting listener state at merge]
   *What the base moment does:* [effect of wrong arrival on base landing]
   *Failure type:* NAME — [one-sentence description]

8. THE DIAGNOSTIC TEST
   Three specific signals in the final 2-3 pre-merge beats that confirm correct arrival.
   Binary pass/fail criteria. Concrete enough for tool application without human judgment.
```

### 3D. Section 7 sub-structure is mandatory

Section 7 used a compressed prose format in an initial draft. This was corrected: the four-label sub-structure (*Construction mistake / What the listener holds / What the base moment does / Failure type*) is required. The compressed format loses the cause-effect chain that distinguishes this from generic "what went wrong" documentation.

---

## 4. CONFIRMED FAILURE MODES (AND FIXES)

---

### Failure: Cross-entry character-action error

**What happened:** An agent writing Entry B (late-entry scene) referenced Entry A (early-entry scene) in the variant-selection section (Section 6) and attributed the wrong character to a physical action from Entry A. The agent named the character who delivers the errand-forcing command rather than the character who delivers the physical strike — two different characters, two different scenes, confused in a single passing reference.

**Root cause:** The agent was focused on Entry B's content. Entry A appeared only as a cross-reference in Section 6. The agent reconstructed Entry A from memory rather than from provided source text, and conflated two characters who both appear in Entry A's surrounding context.

**Fix:** Include verbatim source text for EVERY scene the agent will reference, even scenes not the primary topic. Label cross-reference text explicitly: `CROSS-REFERENCE TEXT — [scene name] (for use in Section 6 variant-selection only):`. The agent must quote from this text in any cross-entry reference — not reconstruct.

Add this instruction verbatim to every synthesis agent prompt:
```
FINAL AUDIT (mandatory before returning output):
Re-read your complete output. For every sentence of the form "[Actor] did/said/felt [X]",
confirm that pairing against the verbatim source text provided in this prompt.
If you find any actor-action pairing you cannot directly verify in the source text,
correct it before returning — do not flag it, fix it.
```

**Signal to watch for:** Any agent writing an entry with a Section 6 (merge variant selection) that references the other base entry. That cross-reference is the highest-risk sentence in the entire entry.

---

### Failure: Tool call cap exceeded on dense synthesis agents

**What happened:** Two agents exceeded the 20-tool-call cap — one at 22 calls, one at 31 calls. Both completed successfully because the cap was not enforced as a hard stop in the prompt.

**Root cause:** Synthesis agents reading multiple script files (3-4 scripts per entry) plus beat tables plus a reference document consume 8-12 tool calls just in the read phase, before any write calls. A 20-call cap is tight for a task requiring 3+ source file reads + 1 write + 1 verify.

**Fix:** For synthesis agents producing a single output entry from multiple source files, use a **30-call cap** (not 20). The 20-call cap is validated for beat extraction tasks (reading 1 script file, writing 1 JSON). It is too low for synthesis tasks (reading 4-6 files, writing a complex multi-section entry). Cap the agent at 30 and enforce it as a hard stop with `success=false` if not complete.

**Signal to watch for:** Any agent reading 4+ source files in the same task. Count expected tool calls before setting the cap: (source file reads) + (reference doc reads) + (write) + (verify) = minimum call count. Set cap at minimum + 10.

---

### Failure: Section 7 sub-structure compression on commit

**What happened:** Agent-written Section 7 entries used the correct 4-label sub-structure per wrong arrival. After review and final editing, the committed version collapsed these into dense paragraphs, losing the structured labels.

**Root cause:** A separate editing pass tightened the prose without preserving the sub-structure. The sub-structure is formatting logic that a pure prose editor does not maintain.

**Fix:** The 4-label format (*Construction mistake / What the listener holds / What the base moment does / Failure type*) must be specified explicitly in the agent prompt AND in the edit-verification step. After any edit to Section 7 content, verify sub-structure labels are present by grepping for `*Construction mistake:*` before accepting the edit.

**Signal to watch for:** Any quality or depth-expansion pass that touches Section 7. Run `grep -n "Construction mistake" winner_templates.md` after any edit to the MERGE TARGETS section.

---

## 5. REUSABLE AGENT PROMPT PATTERNS

### Pattern A: Merge entry synthesis agent (one per distinct base entry point)

```
TASK: Write one complete MERGE TARGET entry for [base] — [entry name].
OUTPUT FILE: winner_templates.md
TOOL CAP: 30. If you have not completed the entry within 30 tool calls, return
success=false with the partial entry and a list of sections not completed.

=== PRIMARY SOURCE TEXT — [base entry scene] (read verbatim, quote in Section 1) ===
[paste the verbatim base text here directly in the prompt — do not ask agent to fetch it]

=== CROSS-REFERENCE TEXT — [other entry on this base, if any] (for Section 6 only) ===
[paste verbatim text here — agent must quote from this, not reconstruct]

=== WINNER PRE-MERGE BEATS — [base] scripts (source for Section 3 + Section 5) ===
[paste final 3-4 beats from 3+ winner beat tables, format: script|beat|what_happens|listener_state]

=== LOSER PRE-MERGE BEATS — [base] scripts (source for Section 7) ===
[paste final 3-4 beats from 3+ loser beat tables — shows wrong arrival states]

=== REFERENCE: beat_learnings.md entries for [base] (Section 3 script pointers) ===
[paste relevant learnings that identify which scripts confirm the required state]

ENTRY FORMAT — 8 sections as follows:
[include the exact 8-section format spec here — do not reference it by name, paste it]

Section 7 sub-structure (MANDATORY — do not compress):
For each wrong arrival:
  **Wrong Arrival [N] — [name]**
  *Construction mistake:* [what the writer did in Q1]
  *What the listener holds:* [listener state at merge]
  *What the base moment does:* [effect of wrong arrival on the base scene]
  *Failure type:* [NAME] — [one sentence]

FINAL AUDIT (mandatory before returning output):
Re-read your complete output. For every sentence of the form "[Actor] did/said/felt [X]",
confirm that pairing against the verbatim source text provided in this prompt.
If you find any actor-action pairing you cannot directly verify, correct it before returning.
```

### Pattern B: Post-commit verification (run after every merge target commit)

```bash
# Verify Section 7 sub-structure labels present across all entries
grep -n "\*Construction mistake:\|\*What the listener holds:\|\*What the base moment does:\|\*Failure type:" \
  beat_evaluator/model/winner_templates.md | wc -l
# Expected: 4 labels × [wrong arrivals per entry] × [entries] = [N × 4]

# Verify cross-reference character attributions
grep -n "jeweled\|slap\|strike\|cracked\|[specific action verbs for your show]" \
  beat_evaluator/model/winner_templates.md
# Review each hit manually — confirm the character name immediately before the action
```

---

## 6. TRANSLATION TO NEXT WORKSTREAM

**What 5B-2 established that 5B-3 depends on:**

Section 7 of each merge target entry names 2-3 wrong arrival states per base entry point. These are the proto-seeds for 5B-3 clustering — the initial failure hypotheses the loser-clustering agents should test against. The names used in Section 7 (Altitude Collapse, Closed Loop, Premature Awareness, Avoidance State, Grief Frame, etc.) become the candidate cluster names for the 5B-3 cluster agents.

The 5B-3 agents should read Section 7 of the relevant merge target entry BEFORE clustering — these provide validated, named failure types derived from actual loser evidence. Use them as starting hypotheses, not as final answers. New loser beat table data may require additional cluster types not covered in Section 7.

**Key difference in 5B-3:**

5B-2 agents read script prose + beat tables to understand the base arrival requirement. 5B-3 agents read beat tables only — not script prose — to understand what went wrong in the Q1 before the merge. The data format is different: 5B-3 works entirely from beat table JSON files, not from script cache text.

**Specific failure modes this workstream's output helps prevent in 5B-3:**

Knowing the named wrong arrival states in Section 7 gives 5B-3 clustering agents validated hypotheses to start from, reducing invented cluster names that don't connect to base landing mechanics. A 5B-3 cluster named after a wrong arrival state from 5B-2 can be directly cross-referenced in the `WHY THIS STATE FAILS AT MERGE` section of the failure signature.

**What 5B-3 should read from this retrospective:**

Section 4 (failure modes) transfers directly. The character-action grounding failure and the Section 7 sub-structure failure are both risks in 5B-3 writing agents. Section 5 Pattern A transfers with modifications — replace "verbatim base text" with "winner template entry for this base" as the reference context, and replace the 8-section format spec with the 5B-3 failure signature format spec from `architecture.md` Section 5B-3.

---

## 7. CURRENT STATE AT WORKSTREAM CLOSE

| File | Status |
|---|---|
| `beat_evaluator/model/winner_templates.md` | COMPLETE — MERGE TARGETS section appended, 2438 lines |
| `beat_evaluator/model/failure_signatures.md` | EXISTS — Section 7 wrong arrival states to migrate here when 5B-3 is built |
| `beat_evaluator/workflows/5b3_failure_signatures.js` | EXISTS — 5B-3 workflow script already authored |
| `beat_evaluator/model/architecture.md` | Updated — AGENT PROMPT ACCURACY REQUIREMENTS added to Section 5B |
| `CLAUDE.md` | Updated — AGENT SYNTHESIS ACCURACY RULES added to STANDING RULES |
| `data/CHANGELOG.md` | Updated — 2026-08-01 session entry written |
