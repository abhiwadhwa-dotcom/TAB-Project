---
name: feedback-grep-dont-parse
description: For "is this field present" questions use a direct case-insensitive grep, never a new parser. Four checks produced false field gaps by writing a fresh regex that read one heading shape.
metadata:
  type: feedback
---

**For a presence question — "does this file have this field?" — use a direct case-insensitive
grep. Never write a parser.** If a parser is genuinely needed, import the validated reader from
`beat_evaluator/tool/routing_audit.py` (`from routing_audit import PATTERNS`, importable since
2026-09-02); never define a new regex.

**Why:** four separate checks in this project have produced a confident, wrong field count by
writing a fresh regex that recognised only ONE heading shape. Corpus fields appear in at least
four — `NAME:`, `**NAME:**`, `### NAME`, `(3) NAME:` — and the two bases differ in *case* as well
(`Wrong Move 1` in ROF, `wrong move 1` in FITP; a grep for either returns zero in the other).

The failures, in order:
1. `routing_audit.py`'s predecessor — *"204 blocks were invisible to it. The audit verified its own
   parser, not the corpus."* Recorded in that file's own docstring.
2. A coverage check that read only ALL-CAPS headings and reported 57/57 routed.
3. `audit_templates.py` — reported **zero** label-vs-citation conflicts while the known FITP T3
   case sat in the file, and separately skipped the entire FITP file on a key mismatch, reporting
   zero FITP findings rather than an error.
4. A field-parity check that reported **36 fields "missing from FITP"** that were all present as
   `### NAME` rather than `NAME:` — nearly delivered as a finding about the corpus.

Every one was individually plausible and each produced a number I was ready to report.

**How to apply:**
- Presence question → `grep -ci "field name" file` on both files, print both counts side by side.
- Any count printed from a parser must be preceded by a **known-answer control**: assert a case
  verified by hand, and refuse to print the count if the control fails. A zero from a broken
  parser is indistinguishable from a clean result.
- A parser returning zero where you have seen the thing with your own eyes means the parser is
  broken, not the data. Check that first, always.
- Restore from git rather than repairing a file you damaged with a bad string split
  ([[reference-git-status-hangs]] — `git checkout <path>` works even where `git status` hangs).

Related: [[feedback-measure-before-concluding]], [[feedback-verify-before-claiming]],
[[feedback-findings-before-validation]]
