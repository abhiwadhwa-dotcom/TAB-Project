---
name: feedback-no-prohibitions-in-format
description: A prompt's output-format section describes the shape only; a problem discussed in chat becomes a missing slot, never a "don't" instruction.
metadata:
  type: feedback
---

An output-format section names the sections, their order, and the fields in each. It says nothing
about what to avoid. Anything that should not appear is absent **because no field asks for it**.

**Why:** measured 2026-09-10 — the 13 August prompt carries 81 "not / never / don't" instructions;
the split-architecture prompt three weeks later carries 299. Each session added prohibitions and
none removed any. The tool then spends attention proving it is not doing forbidden things, and the
**last section of the output degrades first** — the corpus evidence and the fixes went vague while
the beat table stayed sharp. Abhi found this before I did: *"last time whatever we talked about you
kept on adding don't do this don't do that even when it was just part of our chat."* He also
rejected my proposed fix of capping the prohibition count — *"I still don't believe in caps"* —
because a cap is still negotiating about how many to allow. The answer is a description of the
shape, and nothing else.

**How to apply:**
- A problem discussed in conversation becomes a **missing slot**, not an instruction. Four things
  were removed from the Beat Evaluator output and none is named anywhere in the file.
- Where a constraint is genuinely needed, write it as what to produce. "Never diagnose listener
  state alone" → "diagnose character state and listener state separately, and name which channel
  fails." Same content, no prohibition.
- A conditional behaviour gets one field, not a rule. "Don't ask for the base three times" → one
  field, *Base*, with one line: *if the beats do not settle it, state the reading you are using and
  ask the writer to confirm.*
- Specify the last section MOST concretely, since it degrades first. Corpus evidence became
  *script code · CPI · one sentence* with no warning attached — a concrete slot produces a concrete
  answer; a warning produces hedging.
- **Count the negatives before and after every prompt edit — the count is the health metric.**
  **The standing figures (81 → 299 → 76, and 103 → 122 → 96) count INSTRUCTIONS carrying a negative,
  one per instruction, not word occurrences** — recount the same way or the numbers are not
  comparable. As a ten-second proxy for direction only:
  `grep -oiE "\\b(never|not|don't|do not|avoid|no longer|must not)\\b" <prompt> | wc -l`, which on
  2026-09-19 read 62 for the live prompt and 57 for v2 — same direction, different scale. On
  2026-09-19 I rewrote the prompt specifically to cure this disease and **added 22 prohibitions
  doing it** (103 → 122), and only found out because Abhi asked me to check. Reading the file
  through does not reveal it; the count does. Report the before/after figure whenever a prompt
  changes. Final that day: 96, below the 103 it started at, while gaining two new jobs.
- **Counting by zone also finds the opposite defect — a file or check with no home.** The same pass
  found three of eight knowledge files with no job and four output fields asking for findings from
  tests that no longer run. Count each file's references by zone of the prompt (file list · steps ·
  output format): **a file named only in the list is not wired**, and a check with no output field
  reaches the writer only when the model volunteers it.

Distinct from [[feedback-no-story-criteria-in-prompt]], which governs evaluation instructions:
those still state criteria, they just never state story content. This one governs format sections.
Full record: `data/CHANGELOG.md` [2026-09-10]. Live config: [[session-state-2026-09-10]].
