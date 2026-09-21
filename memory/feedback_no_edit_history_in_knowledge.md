---
name: feedback-no-edit-history-in-knowledge
description: "A knowledge file or prompt states its subject, never its own history. No dates, no CORRECTED, no \"previously said\". Accumulated corrections are what made the KB and prompt wrong before."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: faeb5ad0-a59d-47e3-b0b6-0166bde57d2f
  modified: 2026-09-15T14:57:30.960Z
---

**A knowledge file states what is true now. It never states what it used to say.** No dates, no
"CORRECTED", no "WITHDRAWN", no "previously quoted", no parenthetical recording a rename. Where a
correction carries a load-bearing fact, rewrite the fact in the present and drop the framing. Where an
entry describes something that no longer exists, delete it.

**Why:** Abhi's words on 2026-09-15 — *"make sure while you do this do not mention the edit history
just make it true to what is required now that is what made both kb & system prompt wrong earlier."*
A reader spends attention on what the file used to say instead of on the subject. It is the same
mechanism as [[feedback-no-prohibitions-in-format]]: each session adds its note, none removes one, and
the file degrades. On the day this was locked, 69 such annotations were removed from
`winner_templates.md` and `relationships.md` — 37 of them mine from that session, 32 inherited from
earlier ones. It is a recurring habit, not a one-off.

**How to apply:**
- Rewrite, don't annotate. *"REMOVED 2026-09-04: RCPI1835 — found not to run this shape's mechanism"*
  becomes *"NOT A MEMBER: RCPI1835 — it does not run this shape's mechanism."*
- Delete tombstones outright. An entry whose whole content is a description of a deleted entry teaches
  nothing about the subject.
- Keep provenance, drop chronology. *"read from all 11 member scripts in full, every beat, all three
  columns"* is provenance and stays. *"rewritten 2026-09-04"* is history and goes.
- The same applies to the system prompt. Check with a pattern, not by eye — grep for dates,
  "CORRECTED", "previously", "no longer", "used to", "Content unchanged".
- A file-header creation date is not edit history and may stay.

Related: [[feedback-correct-at-source]] — change the source rather than adding a rule that negates it.
