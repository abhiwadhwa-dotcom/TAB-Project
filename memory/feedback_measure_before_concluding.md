---
name: feedback-measure-before-concluding
description: "Run a control case before reporting any measured finding. Four wrong measurements in one session, every one caught by Abhi, every one looking reasonable."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6ab2c55b-6635-433d-8a0b-a69ef6fdd23f
  modified: 2026-08-19T11:44:43.849Z
---

Never report a measured finding without first running the instrument on a case whose answer is already known.

**Why:** on 2026-08-19 (session 14) four measurements were wrong and Abhi caught every one. None was careless; each looked reasonable and produced a confident conclusion.

1. **Case-sensitive grep.** Searched a run for `Gate`; the run used lowercase `gate` throughout. Concluded it had skipped the gate verdicts. It had run them 16 times.
2. **Regex alternation.** `(?i)three finding registers|register` matched the bare word `register`, so 12 hits read as "the section is present" when it was absent.
3. **Working-directory drift.** A `glob` matched zero files after an earlier `cd`, so every code reported "NOT PRESENT IN KB". All five were present. **Only a control case caught this** — checking a code I had read myself minutes earlier.
4. **Measuring visibility, not the thing.** Counted KB filenames a run mentioned, then "Viewed N files" narrations, and concluded runs were bypassing the corpus. A Claude Project retrieves knowledge files with no visible trace, so both metrics measured how chatty a run was about its own process. **This one nearly caused an ~800-line prompt deletion.**

**How to apply:**
- Before reporting a count, assert the denominator. `assert len(files)==15` would have caught #3 instantly.
- Include one item whose answer you already know, and print it. If the control fails, the instrument is broken, not the subject.
- Ask what the metric physically observes. If the answer is "what the model chose to narrate", it is not evidence.
- Case-insensitive by default when searching prose; parenthesise regex alternations.
- A conclusion that would trigger a large or destructive change needs a second, independent measurement before acting.

Related: [[feedback-verify-before-claiming]], [[feedback-findings-before-validation]], [[session-state-2026-08-19b]]
