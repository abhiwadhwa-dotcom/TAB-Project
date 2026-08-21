# Beat Evaluator — Rework Tracker

Running log of issues identified during smoke testing and real-writer testing.
Updated as new issues surface. Priority = how much it affects writer usability.

---

## Issues Found During Smoke Testing (Test A — 2026-08-13)

### R1 — Output is too long for a writer to read
**Priority:** High
**What happened:** The beat table with full 6-part suggestions for every beat runs very long. A writer submitting a 8-beat plan received a document that is approximately 5,000+ words long.
**Specific problem:** The Suggestion column currently writes all 6 parts (character track why wrong, character track what's needed, listener track why wrong, listener track what's needed, the fix, corpus evidence) for every beat that has a problem. If 4 beats have issues, that is 24 sections of text before the writer even reaches the verdict.
**What a writer needs:** The fix, and enough context to understand why. Not the full diagnosis trail.
**Proposed fix to consider:** Compress the beat-level suggestions — lead with the fix (Part 5), give the one-line diagnosis (Part 3 or 4), and move corpus evidence to a footnote or drop it unless the writer asks. Character track diagnosis (Parts 1-2) should only appear when the character track is actually the problem.
**Decision needed:** How much detail does a writer actually need per beat? Discuss before changing the system prompt.

**✅ RESOLVED 2026-08-18 — diagnosed differently than proposed.** The 8-output corpus review showed length was never the real problem: it was **location plus redundancy**.
- **Location.** Suggestions were column 5 of the beat table, so 600–700 word cells destroyed the table. Now a 5-column table with short Problem labels only; suggestions live in §3 as anchored blocks. Abhi's decision: suggestions stay long — depth is what gives the writer a real solution.
- **Redundancy.** Per-beat suggestions duplicated one root cause across many beats (one run wrote 8 suggestions for a single missing mechanism, 5 of them saying "the fix is upstream"). Fixed by **suggestion scope**: Beat / Pattern / Stage. Pattern scope writes ONE suggestion at the root plus a "Then free" conversion list.
- Six-part structure replaced by: what's wrong → what's needed → 5-field constraint block → corpus evidence.

---

## Issues Found During Smoke Testing (Test B — 2026-08-13)

### R2 — Output is even longer when PS is included
**Priority:** High (compounds R1)
**What happened:** Test B had a PS, which triggered the full 5-step PS evaluation section before the beat table even begins. This adds another ~1,500 words of analysis before the writer reaches Part 1. A writer submitting a 9-beat plan with PS received a document estimated at 7,000+ words.
**Specific problem:** The PS evaluation currently runs all 5 checks (PS_primary, listener state, forward question quality, irony type, promise compatibility) in full prose, including the complete 5-rule standalone diagnostic if no pattern match is found. That's thorough but very long for a writer to read before they even reach the beat table.
**What a writer needs:** Whether the PS passes or fails, and the one or two specific changes needed if it fails. Not the full diagnostic trail.
**Proposed fix to consider:** Compress PS evaluation to a summary block — PASS/FAIL verdict per check, one sentence each, then the specific fix instruction only for failed checks. Full 5-rule diagnostic only if the writer explicitly asks.
**Decision needed:** Discuss alongside R1 (both are about output length) — the fix approach is the same.

**✅ RESOLVED 2026-08-18 — root cause was two rubrics, not length.** The spec ran five "Checks" AND a separate five-rule diagnostic that were neither the same five nor cross-referenced, so the writer received ten verdicts with no way to prioritise. Abhi's assessment: the PS section was the single weakest part of the output — "I am not able to understand what to do with PS after reading it."
- Collapsed to **one rubric**: the five rules. PS_primary, irony type, promise compatibility, character continuity and pattern match are now folded into the rule findings rather than run as a parallel pass.
- Four mandatory outputs added: **a verdict** (PASS/FAIL — previously absent entirely), rule results at one line each, **the closest losing corpus PS quoted in full and led with** (previously buried in a sub-bullet), and **a fix** in the same constraint-block format as Q1 fixes (previously the PS got no fix at all — Part 3 was Q1-only).
- "PS EXIT STATE" removed from writer-facing output — it is an internal handoff object.

### R3 — "Novel mechanism" language may confuse writers
**Priority:** Medium
**What happened:** Test B correctly identified FITP altitude_collapse but noted the specific descent mechanism (internal resignation decision) is "novel within the documented corpus" and doesn't exactly match the documented sub-patterns. The tool is accurate and honest about this — but a writer reading "the specific mechanism is novel within the documented corpus" may not know what to do with that information.
**Specific problem:** Writers don't need to know whether their failure matches a documented sub-pattern or is a new variant. They need to know the name of the family, what they broke, and how to fix it. The "novel mechanism" qualifier is useful for the researcher (us) but not for the writer (them).
**Proposed fix to consider:** Keep the family name (altitude_collapse) and the fix instructions, drop the "novel within corpus" qualifier from the writer-facing output. Or move it to a footnote. Either way, the fix is the same regardless.
**Decision needed:** Does Abhi want the tool to surface this distinction or hide it from writers?

**✅ RESOLVED 2026-08-18 — hide it, and the problem was far wider than "novel mechanism."** The corpus review found internal machinery shipping to writers in **5 of 8 outputs**, including one that opened with "I need to invoke the task-observer skill… Loaded tools… Viewed 2 files" and two that closed with a knowledge-base file inventory listing line counts.
- Added a **THE TWO ORDERS** section at the top of the system prompt, separating the internal working order (R1–R4, Steps 1/2/3) from the output order (§0–§5), with an explicit ban list: step labels, file names, snake_case signature names, process narration, file inventories, and tool self-doubt about its own taxonomy.
- Added: "Begin your output at §0. The first character the writer sees is the first line of §0."
- Confidence qualifiers are retained but governed by the new CONFIDENCE RULE (one label per pattern, stated once) — see R-NEW-1.

### R4 — No template match leaves writer without a target
**Priority:** Medium
**What happened:** Test B arc was a "novel construction" — hybrid of T1/T5 but matching neither cleanly. The tool correctly said no named template matched. The fix instructions told the writer what TYPE of beat to write (attempted-closure beat, threshold beat) but didn't name a template to aim for.
**Specific problem:** A writer who gets "no template match" doesn't know what a winning version of their arc looks like. They know what's broken but not what the target is.
**Proposed fix to consider:** When no template matches, the tool should recommend the closest named template the writer should study, even if the match is imperfect. In Test B, that would be "Read FITP-T1 for the arc shape closest to what you're building — your concept is sound but the arc doesn't yet match it cleanly."
**Decision needed:** Should the tool always recommend a study template even when the match is imperfect?

**✅ RESOLVED 2026-08-18 — yes, always.** Study target is now mandatory on every failing arc in §3, including when R2 returns "Template undetermined": *"No exact match — study [Template] for the arc shape closest to what you're building."*
Related fix from the corpus review: script codes were being printed bare (`RCPI5956`) with nothing telling the writer why to read them. Codes are retained (Abhi's decision — writers can look them up) but must now be paired with CPI and a one-line reason to study that specific script.

---

## Issues Found During Smoke Testing (Test C — 2026-08-13)

### R5 — Ambiguity detection does not fire — tool detects and proceeds instead of asking
**Priority:** Low (see finding below — the current behavior may be better design)
**What happened in Test C:** Towel duty was explicit. Tool correctly did not ask.
**What happened in Test C-2:** Genuinely vague beats — no errand named, no object named, no destination named, just "east wing corridor, door where Marcy said it would be." Tool still auto-detected ROF-D/E (Towel Delivery) and proceeded without asking. Its reasoning: east wing + Damon in residence + door-knocking posture = Towel Delivery Entry. This inference is probably correct, but the ambiguity detection never fired in any test.
**Key finding:** The "ask" behavior we designed may not be necessary in practice. Writers always submit enough context for the tool to make a reasonable inference — even vague beats have directional signals. The current behavior (detect + state basis transparently + proceed) may be better design than interrupting the writer to ask. The tool says: "Detected merge point: ROF-D/E — basis: east wing destination, Damon in residence, Q1 ending at door with hand raised to knock." A writer who had a different merge point in mind can then say so.
**Proposed fix to consider:** Keep the "detect and proceed" behavior. Remove the "ask if ambiguous" instruction from the system prompt if it is there (it may be too weak to fire anyway). The transparent basis statement already handles the ambiguity case.
**Decision needed:** Confirm: does Abhi prefer detect-and-proceed (current) or detect-and-ask (planned)?

**✅ RESOLVED 2026-08-18 — the tracker's recommendation was WRONG and is overturned by evidence.** Abhi chose always-confirm in session 11 (commit `f1f0b55`). The 8-output corpus review then proved it decisively.

Five separate runs of the *same* 8-beat submission produced five different diagnoses, and merge-point handling was a primary cause. Runs that asked the writer reached different conclusions from runs that auto-detected. One run told the writer to **cut** Damon from beat 2; another told them beat 2 was "the single best candidate" to **add** a Damon-bond signal — same beats, same merge point.

The tracker's claim that "writers always submit enough context for the tool to make a reasonable inference" is contradicted by the 19-beat run: the writer confirmed Towel Delivery for an arc whose beats 15–17 had already spent that merge point's required first encounter. They chose a merge point their own beats had broken. Detect-and-proceed would have silently locked that in.

**Also fixed — a spec bug that was defeating R1 entirely.** The system prompt contained TWO merge point detections: R1 (detect → menu → confirm, with a hard wait) and a second auto-detect block inside Sub-step 2A (old lines 191–209) that said "run this FIRST" and never asked. `f1f0b55` added R1 but did not remove the old block. The duplicate is now deleted; R1 is the single source, with "There is no second detection anywhere in this process" stated explicitly and Stage 3 instructed to use the R1-confirmed point rather than re-detect.

### R6 — No failure signature for "truncated arc" (missing stages)
**Priority:** Medium
**What happened:** Test C submitted only the Pre-merge approach beats (7 beats) with no Opening or Midpoint stages built. The tool correctly identified this as a structural incompleteness — and correctly said "no single named failure signature applies." But then it had to call it a "novel macro-level failure" because failure_signatures.md doesn't have a named signature for "writer submitted only a fragment of the arc."
**Specific problem:** This failure type — submitting beats that belong in the Pre-merge stage of a 25-beat arc, calling them a complete Q1 — is likely to be common with real writers who don't yet know how long a Q1 needs to be. We have no named signature for it and no documented Seeds entries. The tool handled it well, but it couldn't name it.
**Proposed fix to consider:** Add a simple named signature for this: something like "incomplete arc submission" — not a failure in the arc's design, but a failure in the arc's scope. The fix instruction is always the same: you've only built the approach, here is what the full arc requires.
**Decision needed:** Do we add this to failure_signatures.md now or after real-writer testing confirms how common it is?

**✅ RESOLVED 2026-08-18 — handled in the system prompt, NOT in failure_signatures.md.** The tracker's own framing contains the answer: "not a failure in the arc's design, but a failure in the arc's **scope**." That makes it a Class A structural flag, not a failure signature — it belongs in §0 alongside the other scope conditions, before any evaluation runs.

Named condition added to R0/§0: **Incomplete arc submission** — *"You've submitted the approach sequence, not a full Q1."* The rebuild is then handled in §3 at **Stage** suggestion scope, which supplies the missing beat types in order plus a target beat count for the rebuilt arc. No change to the 13 knowledge base files was required.

---

## Issues Resolved

**All six original issues (R1–R6) resolved 2026-08-18** in the system prompt rewrite. See the resolution note under each issue above.

Source of the resolutions: a full read of 8 tool outputs (3 distinct submissions; one submission run 5 times), synthesised in the artifact *Five Runs, Five Answers*. That review found problems beyond R1–R6, logged below.

---

## New Issues Found During Corpus Review (2026-08-18)

### R-NEW-1 — Tool was not reproducible
**Priority:** Critical — **RESOLVED**
Five runs of one 8-beat submission disagreed on which beats were broken (2/7/8 vs all 8 vs 1/2 vs 1/2/7/8 vs 7/8), whether the Opening stage passed (2 PASS, 3 FAIL), which template applied (5 different answers), and which failure signature matched. Three causes, all now fixed:
1. **Duplicate merge point detection** — see R5 above.
2. **Pipeline order changed the diagnosis.** Runs that pattern-matched before building the beat table found the arc broken; runs that built the table first, marking beats clean as they went, reached "Opening: PASS" — which makes the correct diagnosis structurally unreachable. Fixed by an explicit **order discipline** rule: beats → boundaries → pattern → verdict → suggestions → table, with "do not mark beats clean as you read."
3. **Fix scope decided two different ways** — see R-NEW-2.

### R-NEW-2 — Fix scope conflict rule was resolved inconsistently
**Priority:** High — **RESOLVED**
The old rule (line 223) said a matched signature's stored fix scope overrides the 2A reading. One run followed it (argued the failure was "distributed across the entire arc," said "this is not a one-beat fix," then output Beat-level). Another run violated it (overrode the signature to Arc-level). Same conflict, opposite resolutions.

**The fix is not choosing a winner — it is defining the term.** The old spec never said what fix scope counts. Both runs were confusing *how many beats show the symptom* with *how many beats must change*. New definition: **fix scope counts the beats the writer must CHANGE, never the beats displaying the symptom.** Test: "after this change, how many beats have different words in them?" Under that test both cases resolve correctly without either source needing precedence — the first run's signature was right (one beat changes, the rest convert free) and the second run's override was also right (three beats change).

### R-NEW-3 — "What's working" appeared in 2 of 8 outputs
**Priority:** High — **RESOLVED**
The old spec asked for it **only on passing arcs**, so writers receiving a FAIL got pure deficit and no idea what to preserve. Now mandatory in §2 on every failing arc, naming specific beats to keep and why.

### R-NEW-4 — No priority order or effort signal across fixes
**Priority:** Medium — **RESOLVED**
Multiple fixes were listed with no sequence and no indication of size. In the 19-beat run, a near-free option (retarget the merge point — "without any rewrite") was buried in a sub-bullet. Now: fixes numbered by **dependency, not severity**, each tagged **Decision** / **One beat** / **Rebuild**, with an explicit rule that a Decision-tagged fix is never buried.

### R-NEW-5 — Confidence labels contradicted themselves
**Priority:** Medium — **RESOLVED**
One run headlined a signature as "CONFIRMED MATCH" and three paragraphs later described the same signature as theoretical with zero confirming scripts. New CONFIDENCE RULE: one label per pattern (Confirmed / Provisional / Theoretical), stated once in the same sentence as the pattern name, never contradicted elsewhere, qualifier appended once and not repeated.

### R-NEW-6 — Verdict grid used framework vocabulary
**Priority:** Medium — **RESOLVED**
"Opening Exit", "Midpoint Exit", "Character", "Listener" are terms writers do not have. Relabelled: *How the reader arrives / What your opening beats set up / What your middle beats set up / What hands off into the base story*, with rows **Talia** and **The reader**. Ticks and crosses retained (Abhi: the objectivity is the clearest signal in the output). Always four stages; row one varies by whether a PS was submitted. Scannable strip in §2, detail in §5, one "why this matters" line per stage rather than per row.

### R-NEW-7 — Thread counts encoded hypotheticals
**Priority:** Low — **RESOLVED**
Observed notations included `[threads: 0–1 if the "noticed" signal registers]` and `[threads: 3 if supernatural frame installed; 1 if not]` — conditional on a fix the writer had not made. Now: actual numbers only, counting the beats as submitted. A legend line is printed above every beat table.

### R-NEW-8 — Actionable content sat below the evidence
**Priority:** High — **RESOLVED**
Writers reported information overload and could not tell what to fix or how. The output ran evidence → diagnosis → verdict → fix, which is the reverse of how a writer reads. Reordered to **§0 Before we start → §1 Confirm merge point → §2 The verdict → §3 What to fix → §4 Your beats line by line → §5 Why**. The beat table now sits below the fixes: a writer does not need a table to understand "Talia is absent from beats 3–14" — they wrote the beats.

---

## Notes on What Is Working Correctly
*(Things we confirmed during testing — do not change these)*

**From Test A (ROF, no PS):**
- Merge point detection: correct (ROF-A Kitchen Entry detected from the right beats)
- Template matching: correct template named with correct corpus scripts cited
- Failure signature matching: correct signature named, theoretical qualifier firing correctly
- Fix scope (Beat-level / Arc-level / Concept-level): correctly assigned
- Wrong arrival state: correctly named from the Seeds sections
- Stage boundary analysis: all 4 boundaries checked in order
- 3-part output structure: all three parts present and correctly ordered

**From Test B (FITP, with PS):**
- PS evaluation: all 5 checks firing correctly (PS_primary, listener/character entry state, forward question, irony type, promise compatibility)
- Pattern matching + 5-rule standalone diagnostic: both paths firing correctly
- Merge point detection: correct (FITP-pre-A detected from kitchen/stone floor setting + Edward's established violence pattern)
- Failure signature: correct family named (FITP altitude_collapse), with accurate nuance about the descent mechanism
- Fix scope: correct (Arc-level — two terminal beats, not one)
- Cascade identification: correct (failure starts at beat 8, not at Opening or Midpoint exit)
- Secondary findings: tool surfaced an additional gap (no Damon recognition beat in Q1) — extra value beyond what was asked

**From Test C (ROF, no PS, Pre-merge approach only):**
- Merge point detection: correct (ROF-D/E auto-detected from explicit towel signals — and correctly did NOT ask, because the signals were unambiguous)
- Template identification: correct (Template D correctly named as the target even when not yet matched)
- Stage boundary analysis: all three boundaries checked, correctly failed all three
- Beat-level secondary failure: correctly identified beat 6 as PRE-FRAMED DISCOVERY seed match within an Arc-level failure
- Fix instructions (Part 3): correct and detailed — named the specific beat TYPES missing (origin beat, theft beat, consequence beats, stakes calibration beat), approximate beat count for rebuilt arc (14–17), and the canonical exemplar to study (RCPI3251)

---

## OPEN — from the first live runs (2026-08-20, session 16)

Three real writer submissions were run against the routed prompt (ROF, all three with a PS).
The three fixes made earlier that day held: full priced merge menu, correct fix scope, §2A present,
correct study target, no fabricated figures — all four cited code/CPI pairings verified against the
corpus. **These five are what remains, agreed with Abhi to be worked one at a time in a later
session. None is an output-format defect; the format defects are logged separately below.**

### L1 — A base-level gate was recorded as NOT ASSESSABLE
**Priority:** High — it is the Template-D error class returning.
**What happened:** Run 3 recorded `NOT ASSESSABLE` on the **listener** channel at Opening Exit because
the template was undetermined. Listener exit states are **base-level**; `NOT ASSESSABLE` was defined for
the two *intermediate character* gates only. The tool's own §2A prose two paragraphs later says both
listener gates run in full — so the rule was read correctly and applied wrongly at the point of
committing a cell value.
**Unknown from the output alone:** whether the gate was evaluated and mislabelled, or never evaluated.
Either way the writer received no listener verdict at that boundary.
**Candidate fix:** state at source that the listener row may never carry `NOT ASSESSABLE` for a template
reason. Small, one clause.

### L2 — Novel failure on 3 of 3 runs, and the novel path has no prescription method
**Priority:** Highest. Two separable halves.
**What happened:** all three runs ended at "no failure signature matched — novel failure." Measured:
ROF carries 13 clusters, **7 multi-script and 6 singletons**. Seven reliable clusters missed three
consecutive real submissions.
**The consequence the runs exposed:** with no signature there is no `STRUCTURAL FIX` and no
`RECOVERY WINDOW`, so `FIX FIDELITY` — whose whole method is *carry the corpus's operative sentence
across* — has no input. Its stop-clause does not fire either: that clause covers *"`STRUCTURAL FIX` is
`ABSENT` or `EMPTY`"* (a matched signature with an empty field), **not the no-signature case**. So on
what is currently the most common path the tool has no specified method and improvises. All three
improvised defensibly — building the fix from the merge target's `5. THE HANDOVER MECHANISM` and
required states, which §4F does route to §3 — but nothing instructed that and nothing constrains it.
The one place the spec says composing makes the tool worthless is the place it left unspecified.
**Half A — spec:** define the novel-failure prescription method. Build from the merge target's own
fields, name the field each sentence came from, and tell the writer plainly that no cluster matched so
the fix is derived from the entry rather than from a documented repair.
**Half B — corpus:** the vocabulary is the bottleneck, now measured rather than suspected. 7 usable ROF
clusters from 30 coded losers. Only more coded losers widens it. Largest and most valuable item here,
and it is not a prompt change.

### L3 — A writer-designated base boundary left a false belief
**Priority:** Medium, but consequential.
**What happened:** the writer said *"consider the beats post that as a part of the base."* The tool
re-bounded the Q1 to beats 1–6 correctly and cited Rule 2. But the base does **not** render the
writer's beats 7–10 — it renders its own scene, which differs materially (the base has the errand
forced under threat and Talia walking in on Marcy with Damon; the writer's version has no Marcy in it).
The tool never said the scene is **replaced** rather than absorbed. A writer reading that output
believes their scene survives into the script.
**Candidate fix:** when a writer designates their own beats as base content, state which base scene
actually occupies that position and how it differs.

### L4 — The merge point was overridden on 3 of 3 runs — a question, not a defect
**Priority:** Discuss before building anything.
**What happened:** every run, the tool detected and priced correctly and the writer chose a more
expensive target. The mechanism worked as designed — cost visible, choice honoured, consequence carried
into §2 as a finding. But three of three is not noise.
**The question:** is the detection not persuasive enough, or are writers choosing against the corpus for
reasons it cannot see (a scene they were asked to include, a base episode already in production)? If the
second, the answer is not in the tool, and knowing which changes what to build next.

### L5 — Template C's own cells contradict each other
**Priority:** Medium. Open since the 2026-08-20 morning audit.
**What happened:** Template C's `CHARACTER ARC` Opening Exit cell contains the towel-carrying walk-in,
while its router row lists the towel scene as its **merge**. Run 1 navigated it correctly by reading the
cell rather than the row. A less careful pass will be misled.
**Candidate fix:** corpus repair — reconcile the row to the cell, or state which governs.

---

## OPEN — output-format defects from the same three runs (2026-08-20)

Logged for completeness; set aside by agreement while the five above are worked.

- **F1** — Run 1 published in the wrong order: §0 → §1 → §2 → **§4** → **§2A** → **§3** → §5. The beat
  table arrived before the diagnosis and the fixes after it. Runs 2 and 3 ordered correctly, so the
  order is not reliably held rather than systematically wrong.
- **F2** — Run 3's stage grid omitted **Midpoint Exit** entirely: three rows where four are specified.
- **F3** — Run 2's beat table was missing the **"Your beat"** column: five of the six specified.
- **F4** — Run 1's exemplar named *"an Anna-type figure."* Anna is a corpus character, not in the
  writer's submission; the exemplar rule prohibits new named characters.
- **F5** — Run 3 emitted a bare orphan **"Fail."** line in §2 with no surrounding verdict sentence.
- **F6** — Run 2's CPI hedge placed a *different* script's figure inside brackets that read as the cited
  script's. Honest in intent (it said the figure was not available for that script), misleading in form.
- **F7** — Run 1 duplicated the fix block across §2 and §3.

---

## OPEN — the upstream-gate rework (2026-08-21, session 17)

**The observation that opened it (Abhi, from reading all three live-run outputs):** the tool
produces merge-point-heavy output and does not analyse the overall beat structure — and it may
therefore be mis-assigning beat/arc/concept fix scope, because it is judging from the merge alone.

Both halves confirmed by measurement. **One cause.**

### What was measured

**The verdict apparatus points at one boundary only.**

| Boundary | Gates answered as *requirement · verdict · deciding beat* |
|---|---|
| Opening Exit | **0** |
| Midpoint Exit | **0** |
| Merge Arrival | **8** (all sourced from the merge-targets entry) |

The two intermediate boundaries get a tick or a cross in a grid — no quoted requirement, no
deciding beat. The tool is not drifting toward the merge; **the merge is the only place it was
given a verdict apparatus.**

**Consequence for fix scope — it can only under-price, never over-price.**
- CONCEPT-LEVEL's own gate requires both channels failing *"from the opening and remain wrong
  through all three stage boundaries"* — evidence the two upstream boundaries never produce.
  **Structurally unreachable.**
- Of the three two-channel readings, only the BEAT-LEVEL one ("one channel fails at a specific
  identifiable beat") can be satisfied from merge evidence.
- Tier 2 step 1 says *"name the beats the fix touches"* — only merge gate failures carry beat
  numbers, and they implicate late beats, which sit inside one surviving stage → BEAT-LEVEL.
- Tier 1 (the corpus's own 28 `FIX SCOPE` fields) would override all of this — but no signature
  matched on 3 of 3 live runs, so Tier 1 never fired.
- Observed instance: the 2026-08-20 morning fix corrected a run from BEAT-LEVEL → ARC-LEVEL.

**204 corpus blocks are unrouted — read never, delivered never.**

| Per stage, per template | ROF | FITP | Total |
|---|---|---|---|
| Templates | 7 | 5 | 12 |
| `Entry` cells (both channels) | 38 | 30 | **68** |
| `Progression` cells (both channels) | 38 | 30 | **68** |
| `Exit` cells (both channels) | 38 | 30 | 68 — *the only ones routed* |
| `Wrong Move` blocks (6 fields each) | 38 | 30 | **68** |

Locked Decision #14 defines each stage as a three-part movement (Entry → Progression → Exit) and
then closes by instructing only the arrival: *"did this arc arrive at the required state at each
stage boundary?"* The tool grades destinations and never grades the journey.

**Why the 2026-08-20 coverage audit missed all of it.** It parsed **every ALL-CAPS heading**.
`Opening Stage Wrong Move 1:`, `**Opening — wrong move 1 (…):**`, `Entry:`, `Progression:` and
`Exit:` are none of them all-caps. The audit verified its own parser, not the corpus — the same
class as the permanent lesson about guards that check a promise. **"57/57 routed, 0 unrouted"
is withdrawn.**

### The 68 Wrong Move blocks — what they are

Six fields each, identical across both bases, 408 written fields in total:
`(1) WHAT THE WRITER DOES` · `(2) WHY IT LOOKS RIGHT` · `(3) EXACT CHARACTER STATE PRODUCED` ·
`(4) EXACT LISTENER STATE PRODUCED` · `(5) CASCADE FAILURE` · `(6) WHY IT CANNOT BE RECOVERED`

Indexed by **stage AND template** — the axis the failures library lacks. Routing them takes ROF's
failure vocabulary from 7 usable clusters to 45, and adds 30 to FITP.

**They diagnose and do not prescribe.** No `STRUCTURAL FIX`, no `RECOVERY WINDOW`, no
`TEMPLATE NOTE` anywhere in either winner-templates file.

**DECIDED — prescription method for a wrong-move match (option (a), 2026-08-21).** Do NOT author
repair fields for the 68 blocks. Field (6) already determines the method: the corpus says the
stage cannot be patched downstream, so the prescription is *rebuild that stage* — built from the
stage's own `Entry` / `Progression` / `Exit` cells plus `ILLUSTRATIVE PATHS` and
`WHY THIS ENABLES …`, all of which sit a few lines above the wrong move. Every sentence comes
from a named field; nothing is composed.
- **Grounds 1 — duplication is this project's most reliable bug generator.** Template C's Exit
  cell vs its router row (L5, still open), two merge detections (R5), two fix formats in §4C, two
  PS rubrics (R2). 68 repair fields beside cells that already imply the repair is 68 new chances
  to drift.
- **Grounds 2 — 27 of 38 ROF wrong moves cite no script.** Diagnosing from a projected writer
  error is defensible (the cascade follows from the template's own logic); prescribing a repair
  for a failure nobody observed is the Template D mechanism.
- **Mandatory condition:** the output must label a wrong-move fix as the weaker kind — *no
  documented repair exists for this; here is the required end state, the movement that produces
  it, and what a winning script did.* Undressed as an equivalent repair, (a) is worse than (b).
- **Deferred, not rejected:** FITP's wrong moves are 28 of 30 script-grounded. If authored repairs
  are ever wanted, FITP is where they would be legitimate, and it is 30 blocks not 68. Decide
  after live runs show whether the rebuild spec is enough.

### FITP is not a separate job
`### ARC STAGES` is the section header wrapping FITP's `CHARACTER ARC` / `LISTENER ARC` blocks with
the same Entry/Progression/Exit structure. Same structure, different markdown (bold vs plain).
One fix covers both bases; the only FITP-specific work is teaching the readers the bold format.
Register slot 47's note — *"FITP templates carry their stage structure here; read it where ROF's
per-stage cells are read"* — is inaccurate and is corrected in Step 3.

### THE SEVEN STEPS (agreed 2026-08-21 — split across two sessions)

**Session A — steps 0, 1, 2, then RUN.**
- **Step 0 — fix the routing audit before anything else.** Teach it mixed-case and bold headings.
  Known-answer test: it must find the 204 blocks found by hand. Report the true inventory before
  editing anything — these were found by reading, and there may be more.
- **Step 1 — correct the channel rule at source (this is L1's real fix). ✅ DONE 2026-08-21.**
  The symmetric rule is in `architecture.md` §5C Sub-step 2A, extracted to `tool_spec.md`, and
  carried in the prompt's R3: **Opening Exit and Midpoint Exit are per-template on both channels**
  (character from the template's own `CHARACTER ARC` Exit cell, listener from its own `LISTENER ARC`
  Exit cell); **both Merge Arrival gates are merge-point-specific**; the active-question channel is
  structural and stays assessable on every arc. `NOT ASSESSABLE` now covers the **four** intermediate
  per-template gates and follows from where requirements live rather than being bolted on.
  - The *"listener exit states are BASE-LEVEL"* claim is deleted. Re-verified before deleting, not
    taken from this tracker: absent from every corpus file; two ROF templates state mutually
    exclusive listener requirements at the same boundary; two more write that cell per script rather
    than per template; the remaining three each name a different held question and withheld fact.
    A base-level listener state could only ever have been synthesised from one cell and relabelled
    universal — Template D, rebuilt on the other channel.
  - **The second deletion was NOT carried out, and its grounds are withdrawn.** The plan called for
    deleting *"where the entry splits its requirement by template family, take the branch matching
    R1's template"* on the grounds of *"10 merge listener fields, 0 template branches."*
    **Re-measured field by field: 3 of 10 branch, and 2 of the 3 carry materially different
    requirements per family.** Deleting it would have graded one template family's arc against
    another family's branch — and in one entry the *first* branch on the page redirects its own
    family to a different merge entry, so a top-down read grades against a requirement that is not
    the arc's. The clause is **kept, made concrete (the first-branch trap is named), and given a
    fallback**: where the entry splits and the template is undetermined, grade against the
    cross-template invariant that field itself states, quote it, and report the branch-specific
    portion as not assessed. Never compose an invariant the field does not state.
  - Harness: **161 checks, all passing.** One guard widened — it checked the character channel only,
    the same asymmetry that let the listener claim stand — and three added: no base-level exit state
    on either channel; `NOT ASSESSABLE` covers both channels at four gates; the merge-branch clause
    survives with its trap named. All four are un-derivable by `mutation_test.py` and were
    **hand-mutated via `hand_mutations.py` — 7 mutations, all killed.** Two blind spots were found
    and fixed in the process, both mine, both the same class: a guard reading prompt+spec
    concatenated stays green when the rule is gutted in one file, and a guard reading a whole file
    stays green when §4F's register row happens to name the same cell (the Decision 12 pattern —
    a guard reading a disclaimer while blind to the table beneath it). **Re-run `hand_mutations.py`
    if any of the four change.**
  - **Not yet run-verified.** Step 7 measures the delta against the same submission as the three
    live runs. Step 2 is the next edit.
- **Step 2 — build the upstream gates. ✅ DONE 2026-08-21.** Opening Exit and Midpoint Exit now carry
  the same apparatus as Merge Arrival on all three channels. **Gate count 8 → 14** — three boundaries
  × three channels = nine, plus the merge entry's own five (each numbered diagnostic signal, the two
  "must NOT" clauses, the handover check, wrong arrival).
  - **The shape is stated once and applies to all three boundaries**, at Abhi's direction (full blocks,
    chosen over an extended grid and over blocks-only-on-failure): `requirement (quoted, field named) ·
    delivered · verdict · deciding beat`. The requirement comes from the template's own `CHARACTER ARC`
    / `LISTENER ARC` Exit cell upstream and from the merge entry's fields at merge — never paraphrased,
    never composed. **A verdict with no deciding beat is not a verdict**, which is precisely what the
    grid produced for as long as it stood.
  - **The asymmetry lived in §4F's destination column**, not in the evaluation logic: slots 3/5 (merge)
    routed to a block with required-vs-delivered, slots 11/12 (upstream) routed to `§2A grid`. Eight
    register destinations were rewritten — the two template Exit-cell rows, `ARC STAGES`, the two PS
    entry-state rows, and the three question-channel rows. **No slot routes to a grid any more**, and a
    guard enforces it.
  - **Consequence for novel arcs, worth knowing before reading Step 7's delta:** Step 1 made both
    upstream channels per-template, so an arc whose template cannot be determined reports
    `NOT ASSESSABLE` on four of the six new gates. Step 2 therefore adds six real gates on a routed arc
    and only the two question checks on an unroutable one. That is correct behaviour, not a gap — do
    not read a small delta on a novel arc as Step 2 failing.
  - **This is the precondition for fix scope, not the fix.** CONCEPT-LEVEL needs both channels failing
    from the opening through all three boundaries; that evidence now exists for the first time, but
    Step 5 is what rewires the scope procedure to use it. Expect this run to show better diagnosis and
    largely unchanged scope.
  - Harness: **166 checks, all passing.** Five guards added, all hand-mutated via `hand_mutations.py`
    (**17 mutations, all killed**). Two mutations survived one round and were **bad mutations, not weak
    guards** — but they exposed the same rule written in three different wordings across the files, so
    the wordings were normalised to one canonical string and the guard now checks that literal.
    Telling a bad mutation from a weak guard is why this has to be read per guard.
  - **Not yet run-verified.** Step 7.

**Session B — steps 3, 4, 5, 6, then RUN.**
- **Step 3** — route `Progression` and `Entry`; correct slot 47.
- **Step 4** — route the 68 Wrong Moves, matched by stage + template, with the (a) labelling rule.
- **Step 5** — fix scope: unit-test steps 3 and 4 become reachable, the concept gate becomes
  evidenceable, and a matched wrong move is never BEAT-LEVEL.
- **Step 6** — register slots, §4F rows, decision guards — every guard mutation-tested.

**Step 7 — run against the SAME submission as the three live runs**, so the delta is measured
rather than argued. This is why the work is split: seven untested changes landing together tell
us nothing about which one moved the output.

**Known trade-off, accepted going in:** gates 8 → 14 plus wrong-move matching at two more stages
will grow §2A. R1/R2 were about length. The 2026-08-18 finding stands — length was location plus
redundancy, not depth — but the risk is real and is watched in the run.

### Corrections to previously logged items
- **L1 is not what it was logged as.** The rule it broke ("listener exit is base-level") is itself
  false. Run 3 hit a real hole and labelled it correctly. The tracker's candidate fix — forbid
  `NOT ASSESSABLE` on the listener row — would have forced the tool to synthesise a base-level
  listener requirement from some one template's cell: **the Template D contamination rebuilt on
  the other channel.** Superseded by Step 1.
- **L2 Half B's headline is withdrawn.** It read *"more coded losers is the only thing that widens
  [the vocabulary] — the largest remaining work in the project."* 38 ROF and 30 FITP failure
  descriptions already exist, fully written, never read. Coding losers stays valuable but is
  neither the only lever nor the first one.
- **L2 Half A's source is corrected.** It proposed building the novel-case fix from the *merge
  target's* fields — the only material available when nothing upstream was routed. The correct
  source for an upstream failure is the *failing stage's own* cells. Merge-target fields remain
  correct for merge-arrival failures.
