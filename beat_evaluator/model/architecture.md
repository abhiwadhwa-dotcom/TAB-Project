# TAB Beat Evaluator — Architecture

**Status:** Design locked 2026-07-25.
**Last updated:** 2026-07-25
**Location:** `beat_evaluator/model/` — separate from Diagnostic Tool in `diagnostic/model/`

---

## LOCKED DECISIONS — READ THIS BEFORE CHANGING ANYTHING

These decisions were aligned on in sessions 2026-07-24 and 2026-07-25.
Before proposing any change to the items below, cite the specific reason and get
explicit confirmation from the user. These are not suggestions — they are locked.

| # | Decision | Locked |
|---|---|---|
| 1 | **Beat-based approach, not discriminant analysis.** The old 4-lever/discriminant model largely failed against A4 scripts. This tool reasons from beat pattern knowledge built pair by pair. | 2026-07-24 |
| 2 | **Gates come AFTER all planned pairs are read.** Do not derive or implement evaluation gates until all pairs are analyzed, learnings are complete, and patterns can be weighed and clustered. Current status: data collection phase (9 pairs done). | 2026-07-25 |
| 3 | **Build order: Mode 1 → Mode 2 → Mode 3.** Mode 3 cannot be built until Mode 1 works reliably. Mode 2 is Mode 1 + beat extraction from prose (same engine). | 2026-07-25 |
| 4 | **Mode 3 writing approach: 3-5 best-matching winning scripts as generation examples.** When the tool writes a Q1, it finds the winning scripts whose beats most closely match the writer's aligned beat plan and uses those as reference. | 2026-07-25 |
| 5 | **PS evaluation deferred.** Needs a dedicated PS pair analysis pass before this can be built. Add after PS knowledge base is complete. | 2026-07-24 |
| 6 | **Merge readiness check deferred.** Only 3 distinct merge entry points understood (ROF kitchen, ROF towel, FITP). Entry-point-specific listener state requirements not yet mapped. | 2026-07-24 |
| 7 | **Output format: 5-column beat table + overall verdict.** Format is fixed. | 2026-07-24 |
| 8 | **This tool is fully separate from the Diagnostic Tool (`diagnostic/model/`).** Do not reference lens_rules.md, lens_levers.md, the 12-lens framework, or tool_architecture.md when building or modifying this tool. Different purpose, different methodology, different pipeline stage. | 2026-07-25 |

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

As of 2026-07-25: 9 pairs analyzed, learnings A–Z extracted (Y withdrawn),
3 winning patterns (A/B/C) and 6 failure modes/mechanisms (Types A/B/C/D, Mechanisms V/W).

**This is the key difference from the old approach:** evaluation rules are not derived
from statistics on the full corpus. They come from understanding WHY the listener stops
leaning in — beat by beat, pair by pair. The tool grows stronger as more pairs are added.

---

## 4. Output Format

### 4A. Beat Table (5 columns — fixed format)

| # | What happens | Underlying emotion | Listener state | Problem | Suggestion + Why |
|---|---|---|---|---|---|

**Columns 1–3** = tool's read of each beat. Shows its work. Auditable — writer can
see if the tool misread a beat before trusting the judgment.

**Column 4 (Problem)** = what this beat does wrong relative to the evaluation rules.
Blank if the beat is clean. Specific, not generic — names the failure mode.

**Column 5 (Suggestion + Why)** = one concrete fix + the corpus evidence behind it.
The Why is mandatory — a suggestion without evidence is just an opinion.

Also tracked per beat: **open thread count** — how many unresolved questions the
listener is carrying. Tracked cumulatively; flagged if > 2 at merge.

### 4B. Overall Verdict (after the table)

- **Listener state at merge** — the cumulative emotional posture delivered to the base
- **Pattern match** — which winning pattern the Q1 resembles (A / B / C / PS-only / none)
- **Failure mode** — if failing, which type (A / B / C / D / V / W) — translated into
  plain language for the writer, not shown as an internal code
- **Pass / Fail** — single gate: is the listener in forward-lean urgency at merge?

---

## 5. Evaluation Logic

### 5A. The Core Question (fixed — this does not change)

At every beat, the tool asks one thing: **what is the listener's cumulative emotional
posture, and is it moving toward forward-lean urgency at the merge point?**

Forward-lean urgency = listener has one specific unresolved thing they need the base
to answer. Not grief. Not confusion. Not resignation. Active anticipation with a direction.

### 5B. State Tracking (sequential, not per-beat)

The tool does not judge each beat in isolation. It tracks state across beats. State tracked:
- Has a power signal been established? (yes/no + which beat)
- Is the power signal still alive? (yes/no)
- How many open threads is the listener carrying?
- What is Talia's emotional posture heading into the merge?

### 5C. Evaluation Rules — TO BE DERIVED AFTER ALL PAIRS ARE READ

**This section is intentionally a placeholder.**

The evaluation rules (which patterns matter, in what sequence, with what weight) will be
derived AFTER all planned beat pairs are analyzed. The process:

1. Read all planned pairs → accumulate learnings in beat_learnings.md
2. Stop adding pairs when learnings are confirmatory rather than new
3. Weigh each learning by how many pairs confirm it
4. Identify which learnings cluster together and which are sequential dependencies
5. Derive evaluation rules from that full, weighted picture

**DO NOT derive rules or gates prematurely.** 9 pairs is not enough to know which
patterns are real vs noise. Current failure mode taxonomy (Types A/B/C/D, V/W) and
winning patterns (A/B/C) are provisional — they may merge, split, or reorder once
the full set of pairs is analyzed.

### 5D. Failure Mode → Problem Column Mapping (current — subject to revision)

| Failure mode | What the Problem column says |
|---|---|
| Type A | No hidden power signal established. The listener has nothing to wait for — only suffering to observe. |
| Type B | Power signal established in beat [N] then destroyed on screen in beat [M]. Listener shifts from anticipation to grief before the merge. |
| Type C | [N] open threads at merge across [themes]. Listener is mid-processing when the base begins. |
| Type D | Power explicitly tested for in beat [N] and confirmed absent. Listener accepts absence as fact, not mystery. |
| Mechanism V | Talia's posture at merge is [dread/avoidance]. Listener is leaning toward the encounter; Talia is moving away. |
| Mechanism W | Talia actively dismisses the power signal in beat [N]. The listener watched her extinguish the connection. |

### 5E. Suggestion Priority Order (locked — determines which problems surface first)

When a Q1 has multiple problems, suggestions are ranked in this order:

1. **Signal establishment** — is hidden power ever proven? (If no, this is the root failure — nothing else matters)
2. **Signal survival** — is the established power signal still alive at merge? (Destroyed power = Type B — listener shifts to grief)
3. **Thread convergence** — does the listener arrive at merge carrying ≤ 1 open thread? (> 2 = Type C)
4. **Talia posture at merge** — is Talia moving toward the encounter? (Avoidance at merge = Mechanism V)

This hierarchy is sequential: if #1 fails, the suggestion for #1 is the ONLY suggestion given.
Do not pile on suggestions for #2, #3, #4 when the signal isn't established yet. Fix in order.

### 5F. Suggestion + Why — Format

Every suggestion must have two parts:

**The fix:** concrete, one action — not "make it more emotional."
e.g. "Replace the wolf-awakening test with a beat where Damon's wolf responds to her
before they've met. The listener needs external proof, not a failed internal test."

**The Why:** reference the specific learning and corpus evidence.
e.g. "Learning T — Type D failure: every ROF winner proves hidden worth through what
Damon can't control (RCPI3793, RCPI4488, RCPI7000). When the test produces silence
instead of proof, the listener accepts the absence as final."

---

## 6. Winning Pattern Recognition

After evaluating the arc, the tool identifies which winning pattern (if any) the Q1 matches.
Patterns from `beat_evaluator/model/beat_learnings.md`:

**Pattern A** — Damon's dream → silver wolf / seer → active search → hall recognition.
Damon-POV dominant. Power proven through his involuntary compulsion. Payoff = eyes.
Confirmed winners: RCPI3793 ($3.94), RCPI4488 ($4.23).

**Pattern B** — Dramatic injustice → one stolen cosmic choice → listener demands restoration.
Talia-POV. Single specific injustice at merge. Listener has one clear thing to correct.
Confirmed winner: RCPI5761 ($4.52).

**Pattern C** — Celestial prophecy at birth → bond suppression proven by resistance →
villain's plan already reversing → Damon sensing at distance → destiny approach.
Confirmed winner: RCPI7000 ($4.58).

**PS-only** — Q1 is near-zero. Full creative differentiation in the PS. PS must deliver
either mechanism ("can't resist the pull") or ironic impossibility ("fell for me while
being pleasured by the princess"). Confirmed winners: RCPI2325 ($3.87), RCPI2246 ($3.67).

**None** — Q1 does not match any confirmed pattern. Does not automatically mean fail —
a new pattern may be emerging. Flag for human review.

---

## 7. Deferred Features

These two features require more knowledge before they can be built:

**PS evaluation** — Deferred. Need a PS-specific pair analysis pass (same format as
beat pairs: winner PS vs loser PS on the same base) before the tool can evaluate PS.
Until that knowledge base exists, the tool evaluates Q1 beats only.

**Merge readiness check** — Deferred. Only 3 distinct merge entry points understood
(ROF kitchen, ROF towel, FITP hospital). Haven't mapped what specific listener state
each entry point requires. Add after merge-point-specific analysis is complete.

---

## 8. Script Reading Rules (locked)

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

## 9. Validation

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

## 10. Build Sequence

**Phase 1 — Data collection (NOW — in progress)**
Continue reading beat pairs. Stop when learnings are confirmatory, not new.
Target: enough ROF pairs that ROF patterns are as well-understood as FITP.

**Phase 2 — Evaluation rule derivation**
Weigh all learnings in beat_learnings.md. Cluster by type. Identify sequential
dependencies. Derive evaluation rules from the full picture.

**Phase 3 — Mode 1 build**
1. Build beat evaluator (evaluation rules applied to writer's submitted beats)
2. Build output formatter (5-column table + verdict)
3. Back-test on 3 analyzed pairs (Check 1 above)
4. Iterate on rules based on back-test
5. Run Check 2 with user on a fresh script

**Phase 4 — Mode 2 build**
6. Build beat extractor (finished script → auto-extract beats)
7. Wire extractor into Mode 1 evaluator
8. Test on cached scripts from the analyzed pairs

**Phase 5 — Mode 3 build**
9. Build pattern-match retrieval (find 3-5 winning scripts closest to writer's beats)
10. Build Q1 generation prompt (winning scripts as examples + aligned beats + base target)
11. Build writer-tool alignment flow (how writer and tool discuss and agree on beats)
12. Add PS evaluation module (after PS pair analysis is complete)
13. Add merge readiness module (after merge-point analysis is complete)
