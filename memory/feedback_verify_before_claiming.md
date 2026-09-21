---
name: feedback-verify-before-claiming
description: "Never state a completeness claim about the Beat Evaluator unless it came from verify.py output. Run the harness; do not trust reasoning. Abhi escalated on repeated self-contradiction."
metadata:
  type: feedback
---

Established 2026-08-18 after Abhi said *"i am fed up with this now where you are contradicting you decision everytime, how can we solve this."* The escalation was earned — four completeness claims in one session, all wrong, all caught by him rather than by me.

**The pattern behind every error: I measured against something I generated, then reported it as fact.**

| Claim | Measured against | Reality |
|---|---|---|
| "~120 contradictions" | agent assertions | 1 of 5 sampled survived |
| "16 scripts diagnose base content" | agent inference over prose | withdrawn entirely |
| "Damon's first mention at 84%" | the contradiction register | false — first scene |
| "32/32 fields bound" | a field list I wrote | actually 29/55 |

The source files caught every error. Reasoning caught none.

**The mechanism — `beat_evaluator/tool/verify.py`.** Run it before stating anything about tool completeness:

```
python3 beat_evaluator/tool/verify.py
```

It enumerates fields FROM the knowledge base rather than from any list, and checks file count, field binding, nine structural invariants, single merge detection, and known-defect regressions. Exit 0 = all pass.

**How to apply:**

1. **No completeness claim without harness output.** "55/55 fields bound" is sayable only when pasted from a run. Never from memory, never from a previous message, never re-derived.
2. **Extend the harness instead of asserting a new fact.** Finding a new defect class means adding a check, not writing a paragraph. A fact worth stating twice is worth encoding once.
3. **Calibrate narrowly — a check that cries wolf gets ignored.** The first run produced three false positives. Fixing them surfaced a real distinction: ROF-E's base says *'Mate.'* while FITP-G's says *"Mine,"* — the same word is a fabrication in one base and correct in the other.
4. **Separate mechanical from judgment claims.** The harness covers what is countable. Whether a fix is *good* cannot be scripted — say "this is my judgement" rather than dressing it as measurement.

The harness earned its place on first run: it found `comfort_irony` bannered DISPROVEN in `rof_failures_opening.md` but not in `rof_failures_midpoint.md`, where it could still have produced a ROF verdict.

Related: [[feedback-findings-before-validation]], [[feedback-tool-output-for-writers]]
