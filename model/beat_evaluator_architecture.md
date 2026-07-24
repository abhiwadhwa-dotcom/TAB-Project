# TAB Beat Evaluator — Architecture

**Status:** Design locked. Build pending.
**Last updated:** 2026-07-25
**Author:** Claude Sonnet 4.6 (session with Abhi Wadhwa)

---

## 1. Purpose

Writers spend ~2 days per script: 1 day writing the Q1, 1 day breadcrumbing the merge.
Most fail not because the Q1 idea is bad, but because the Q1 does not deliver the right
listener state at the merge point. This tool catches that failure before any spend.

**Who it is for:** Writers. Pre-script (beat plan) or post-script (finished Q1).

**What it is not:** A diagnostic tool. It does not use performance metrics, does not
produce WINNER/REWORK/KILL verdicts, and does not require data from Meta. It is a
creative feedback tool built from beat pattern knowledge, not statistics.

---

## 2. Two Input Modes

**Mode 1 — Beat plan (pre-script)**
Writer submits their intended beats as bullet points + base selection (FITP / ROF / etc.).
Tool evaluates the arc before any prose is written. Writer revises beats, re-submits.
Faster iteration — catches structural failures before a day of writing.

**Mode 2 — Finished script (post-script)**
Writer submits a completed Q1 (or full script). Tool auto-extracts beats from the prose,
then runs the same evaluation. Output is identical to Mode 1.

---

## 3. Knowledge Base

The tool's evaluation rules come from `model/beat_learnings.md` — the running record
of winner/loser pair analysis. As of 2026-07-25: 9 pairs analyzed, learnings A–Z
extracted, 3 winning patterns and 6 failure modes/mechanisms identified.

**This is the key difference from the old approach:** gates are not derived from
statistics on the full corpus. They are derived from understanding WHY the listener
stops leaning in — beat by beat, pair by pair. The tool grows stronger as more pairs
are added to beat_learnings.md.

---

## 4. Output Format

### 4A. Beat Table (5 columns)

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
- **Failure mode** — if failing, which type (A / B / C / D / V / W) — internal label,
  not shown verbatim to writer; translated into plain language
- **Pass / Fail** — single gate: is the listener in forward-lean urgency at merge?

---

## 5. Evaluation Logic

### 5A. The Core Question

At every beat, the tool asks one thing: **what is the listener's cumulative emotional
posture, and is it moving toward forward-lean urgency at the merge point?**

Forward-lean urgency = listener has one specific unresolved thing they need the base
to answer. Not grief. Not confusion. Not resignation. Active anticipation with a
direction.

### 5B. Evaluation Is Sequential, Not Per-Beat

The tool does not judge each beat in isolation. It tracks state. A beat that looks
fine alone may be catastrophic in context — e.g. a power-established-then-destroyed
sequence (Type B) requires knowing what was established before the destruction.

State tracked across beats:
- Has a power signal been established? (yes/no + which beat)
- Is the power signal still alive? (yes/no)
- How many open threads is the listener carrying?
- What is Talia's emotional posture heading into the merge?

### 5C. Evaluation Hierarchy (in order)

The tool evaluates in this sequence — stop at the first failure and report it:

**Gate 1 — Power signal established**
Is there a beat that proves Talia's hidden worth? Proof must be external — Damon's
compulsion, force needed to suppress her, stolen cosmic choice, physical sign the
universe responds. Self-stated power ("I have hidden power") does not pass.
→ Fail = Type A failure mode

**Gate 2 — Power signal preserved to merge**
Once established, does the power signal survive to the end of the Q1? Or is it
destroyed on screen (ritual, test failure, explicit negation)?
→ Destroyed = Type B failure mode
→ Tested and explicitly absent = Type D failure mode

**Gate 3 — Single resolvable thread at merge**
How many open questions is the listener carrying at the merge point? One specific
unresolved injustice or question = correct. Two or more unresolved threads from
different thematic worlds = listener mid-processing, not forward-leaning.
→ Multiple threads + thematic discontinuity = Type C failure mode

**Gate 4 — Talia's posture aligned with listener lean**
At the merge point, is Talia moving toward the encounter or away from it? Even if
she doesn't understand why, her body should pull toward the moment.
"Something was drawing her in, closer and closer" = pass.
"Please don't let him be in his room" = Mechanism V failure.
→ Talia avoiding what listener wants to happen = Mechanism V failure

**Gate 5 — Power signal not self-silenced**
Did Talia actively dismiss or bury the power signal? If she uses internalized
abuser logic to explain away the universe's signal, the listener's anticipation
has nowhere to land.
→ Self-imposed silencing = Mechanism W failure

### 5D. Failure Mode → Problem Column Mapping

| Failure mode | What the Problem column says |
|---|---|
| Type A | No hidden power signal established. The listener has nothing to wait for — only suffering to observe. |
| Type B | Power signal established in beat [N] then destroyed on screen in beat [M]. Listener shifts from anticipation to grief before the merge. |
| Type C | [N] open threads at merge across [themes]. Listener is mid-processing when the base begins. |
| Type D | Power explicitly tested for in beat [N] and confirmed absent. Listener accepts absence as fact, not mystery. |
| Mechanism V | Talia's posture at merge is [dread/avoidance]. Listener is leaning toward the encounter; Talia is moving away. The dramatic irony has no forward momentum. |
| Mechanism W | Talia actively dismisses the power signal in beat [N]. The listener watched her extinguish the connection. The base must now overcome her own certainty that she is nothing. |

### 5E. Suggestion + Why — Format

Every suggestion must have two parts:

**The fix:** concrete, one action. Not "make it more emotional." Specific — e.g.
"Replace the wolf-awakening test with a beat where Damon's wolf responds to her
before they've met. The listener needs external proof, not a failed internal test."

**The Why:** reference the specific learning and the corpus evidence.
e.g. "Learning T — Type D failure: every ROF winner proves hidden worth through
what Damon can't control (RCPI3793, RCPI4488, RCPI7000). When the test produces
silence instead of proof, the listener accepts the absence as final."

---

## 6. Winning Pattern Recognition

After evaluating the arc, the tool identifies which winning pattern (if any) the Q1
matches. Patterns are from `model/beat_learnings.md`:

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

## 7. What Is Deferred

These two features require more knowledge before they can be built reliably:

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
Lines in the format `[Exterior/Interior, Location, Time]` are production notes.
Skip entirely. Read only dialogue and narration.

**Rule 2 — PS identification**
Column AN in the CSV = the winning PS number. Read the PS text from the script
document at that number. Never use column AO — confirmed wrong on multiple scripts.
If AN = Base: no PS was used. The script body begins at the first non-slugline line
after the "Script:" header.

**Rule 3 — Always read the full PS before forming any judgment**
A PS may open with Damon's compulsion and close with Talia's destiny — or vice versa.
The full arc determines the correct frame. Never classify a PS from a partial read.

**Rule 4 — Base identification**
Each base has distinct early-appearing probe phrases:

| Base | Early markers |
|---|---|
| FITP | "packhouse has a dungeon" / "alpha edward is an alcoholic" |
| ROF | "jeweled hand cracked across talia" / "blood spilled from talia" |
| Mating Ball | "eve of the mating ball" / "wolfless runt of the red moon pack" |
| MTVA | "marrying me off to the most vicious alpha" |

FITP and ROF are different bases. Never mix their markers.

**Rule 5 — Heavily rewritten scripts**
If topsheet notes "Heavy base changes," canonical markers may not appear verbatim.
Flag as needing manual merge point review — do not force a base identification.

---

## 9. Validation

The tool cannot be validated statistically before real-world testing. Two internal
checks, one real-world threshold:

**Check 1 — Back-test on analyzed pairs**
Run the tool on a script already manually analyzed in beat_learnings.md. Does the
tool's verdict match the human analysis? If not, the evaluation rules need fixing.
Do this before any real writer uses it.

**Check 2 — New script, human judgment**
Run the tool on a script not in the analyzed pairs. User reads the Q1 and the tool's
output. Does the feedback feel correct and actionable? This is a qualitative gate —
user judgment only.

**Check 3 — Real-world result**
First Q1 a real writer submits, gets evaluated, writes from the feedback, tests on Meta.
Does it win? This is the only honest validation. Cannot be replaced by internal checks.

---

## 10. Build Sequence

1. Specify learning-to-failure-mode mapping in full (currently in this doc — Section 5D)
2. Build beat extractor for Mode 2 (finished script → auto-extract beats)
3. Build evaluator engine (sequential gate checks, state tracking)
4. Build output formatter (5-column table + verdict)
5. Back-test on 3 analyzed pairs (Check 1)
6. Iterate on evaluation rules based on back-test results
7. Run Check 2 with user on a fresh script
8. Release to first writer
9. Add PS evaluation module after PS pair analysis is complete
10. Add merge readiness module after merge-point analysis is complete
