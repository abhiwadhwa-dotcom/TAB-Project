---
name: feedback-findings-before-validation
description: "Never report a finding or a count from agent output before validating the instrument on a known-answer case. Repeated failure mode — has produced at least one fully withdrawn finding."
metadata:
  type: feedback
---

Established 2026-08-18 after a headline finding — *"16 scripts / 36 citations diagnose base content"* — was **withdrawn** when Abhi supplied one script's true merge text. The agents had matched beat summaries against base scene *descriptions*: resemblance, not proof.

**Why:** this is a repeating failure, not a one-off. Numbers were published before the instrument was validated three times in one session (stopword n-gram matching with near-zero recall; base-PS causing false merge matches; the withdrawn finding above). A sample-validation of the resulting ~120-item register found only 1 of 5 items survived intact — the rest were stale, misfiled, mis-cited, or unresolvable. Abhi's own diagnosis was the sharpest: *"we found out it is not even a issue... how can you be better so we should not keep revolving around same thing without solving it."*

**How to apply — six rules:**

1. **Never report a count.** "120 contradictions", "16 scripts", "36 citations" all created false authority and became load-bearing in later reasoning; two of the three were wrong. Report the class and a worked sample instead.
2. **Quote both sides or it is not a finding.** An agent asserting a conflict must produce both verbatim strings. If it can only describe them, it is a hypothesis and must be labelled one.
3. **Validate the instrument on known answers before running at scale.** Three hand-checked cases first, then the full corpus. The merge detector was run on 128 scripts before anyone checked it could find a match that had been confirmed by hand.
4. **Attempt falsification before reporting.** Ask "what single check would prove this wrong?" and run it. One check against one script's true merge would have killed the withdrawn finding before it was ever reported.
5. **Anchor by quoted string, never line number.** Line numbers decay on the first edit; several register items became unresolvable this way within one session.
6. **Do not generate findings faster than they can be validated.** Agents generate cheaply; validation does not. An unvalidated backlog gets re-litigated every session — this is the mechanism behind "revolving around the same thing."

**Corollary — separate research artifacts from build dependencies.** The contradiction register was never a blocker: precedence rules were designed so the tool ships regardless. Treating a research artifact as a blocker is what caused the circling. Let real tool outputs surface real contradictions; a contradiction that never affects an output is not worth an hour.

Related: [[feedback-tool-output-for-writers]], [[session-state-2026-08-18]]
