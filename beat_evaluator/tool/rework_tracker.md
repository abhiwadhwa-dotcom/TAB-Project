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

---

## Issues Found During Smoke Testing (Test B — 2026-08-13)

### R2 — Output is even longer when PS is included
**Priority:** High (compounds R1)
**What happened:** Test B had a PS, which triggered the full 5-step PS evaluation section before the beat table even begins. This adds another ~1,500 words of analysis before the writer reaches Part 1. A writer submitting a 9-beat plan with PS received a document estimated at 7,000+ words.
**Specific problem:** The PS evaluation currently runs all 5 checks (PS_primary, listener state, forward question quality, irony type, promise compatibility) in full prose, including the complete 5-rule standalone diagnostic if no pattern match is found. That's thorough but very long for a writer to read before they even reach the beat table.
**What a writer needs:** Whether the PS passes or fails, and the one or two specific changes needed if it fails. Not the full diagnostic trail.
**Proposed fix to consider:** Compress PS evaluation to a summary block — PASS/FAIL verdict per check, one sentence each, then the specific fix instruction only for failed checks. Full 5-rule diagnostic only if the writer explicitly asks.
**Decision needed:** Discuss alongside R1 (both are about output length) — the fix approach is the same.

### R3 — "Novel mechanism" language may confuse writers
**Priority:** Medium
**What happened:** Test B correctly identified FITP altitude_collapse but noted the specific descent mechanism (internal resignation decision) is "novel within the documented corpus" and doesn't exactly match the documented sub-patterns. The tool is accurate and honest about this — but a writer reading "the specific mechanism is novel within the documented corpus" may not know what to do with that information.
**Specific problem:** Writers don't need to know whether their failure matches a documented sub-pattern or is a new variant. They need to know the name of the family, what they broke, and how to fix it. The "novel mechanism" qualifier is useful for the researcher (us) but not for the writer (them).
**Proposed fix to consider:** Keep the family name (altitude_collapse) and the fix instructions, drop the "novel within corpus" qualifier from the writer-facing output. Or move it to a footnote. Either way, the fix is the same regardless.
**Decision needed:** Does Abhi want the tool to surface this distinction or hide it from writers?

### R4 — No template match leaves writer without a target
**Priority:** Medium
**What happened:** Test B arc was a "novel construction" — hybrid of T1/T5 but matching neither cleanly. The tool correctly said no named template matched. The fix instructions told the writer what TYPE of beat to write (attempted-closure beat, threshold beat) but didn't name a template to aim for.
**Specific problem:** A writer who gets "no template match" doesn't know what a winning version of their arc looks like. They know what's broken but not what the target is.
**Proposed fix to consider:** When no template matches, the tool should recommend the closest named template the writer should study, even if the match is imperfect. In Test B, that would be "Read FITP-T1 for the arc shape closest to what you're building — your concept is sound but the arc doesn't yet match it cleanly."
**Decision needed:** Should the tool always recommend a study template even when the match is imperfect?

---

## Issues Found During Smoke Testing (Test C — 2026-08-13)

### R5 — Ambiguity detection does not fire — tool detects and proceeds instead of asking
**Priority:** Low (see finding below — the current behavior may be better design)
**What happened in Test C:** Towel duty was explicit. Tool correctly did not ask.
**What happened in Test C-2:** Genuinely vague beats — no errand named, no object named, no destination named, just "east wing corridor, door where Marcy said it would be." Tool still auto-detected ROF-D/E (Towel Delivery) and proceeded without asking. Its reasoning: east wing + Damon in residence + door-knocking posture = Towel Delivery Entry. This inference is probably correct, but the ambiguity detection never fired in any test.
**Key finding:** The "ask" behavior we designed may not be necessary in practice. Writers always submit enough context for the tool to make a reasonable inference — even vague beats have directional signals. The current behavior (detect + state basis transparently + proceed) may be better design than interrupting the writer to ask. The tool says: "Detected merge point: ROF-D/E — basis: east wing destination, Damon in residence, Q1 ending at door with hand raised to knock." A writer who had a different merge point in mind can then say so.
**Proposed fix to consider:** Keep the "detect and proceed" behavior. Remove the "ask if ambiguous" instruction from the system prompt if it is there (it may be too weak to fire anyway). The transparent basis statement already handles the ambiguity case.
**Decision needed:** Confirm: does Abhi prefer detect-and-proceed (current) or detect-and-ask (planned)?

### R6 — No failure signature for "truncated arc" (missing stages)
**Priority:** Medium
**What happened:** Test C submitted only the Pre-merge approach beats (7 beats) with no Opening or Midpoint stages built. The tool correctly identified this as a structural incompleteness — and correctly said "no single named failure signature applies." But then it had to call it a "novel macro-level failure" because failure_signatures.md doesn't have a named signature for "writer submitted only a fragment of the arc."
**Specific problem:** This failure type — submitting beats that belong in the Pre-merge stage of a 25-beat arc, calling them a complete Q1 — is likely to be common with real writers who don't yet know how long a Q1 needs to be. We have no named signature for it and no documented Seeds entries. The tool handled it well, but it couldn't name it.
**Proposed fix to consider:** Add a simple named signature for this: something like "incomplete arc submission" — not a failure in the arc's design, but a failure in the arc's scope. The fix instruction is always the same: you've only built the approach, here is what the full arc requires.
**Decision needed:** Do we add this to failure_signatures.md now or after real-writer testing confirms how common it is?

---

## Issues Resolved

*(None yet)*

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
