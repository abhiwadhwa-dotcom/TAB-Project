---
name: feedback-merge-scene-and-base-checking
description: Always show merge scene text when reporting Q1 end; always check all 6 bases when bucketing
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e0787bd5-1b63-41d9-8f86-df1cdd97e284
  modified: 2026-07-24T13:07:30.851Z
---

**Rule 1: Always show the merge scene when reporting Q1 boundaries.**
Whenever identifying Q1 ending or extracting Q1 content, always include the actual text of the merge scene (the first line of the base body where the Q1 hands off). Do not just report a percentage or character position — show the text so the user can visually confirm the merge point.

**Why:** The percentage alone is ambiguous; the text lets the user immediately verify whether the detection is correct (as demonstrated by RCPI6091 and RCPI7000 where the % was wrong until the user pointed to the exact scene).

**How to apply:** In any output that mentions Q1 end position — detection results, Q1 extraction, beat alignment tables — always add a "Merge scene:" row or column with the first 1-2 sentences of base body text at that position.

---

**Rule 2: Always check all 6 bases when bucketing scripts.**
The 6 bases are: FITP, ROF Extended, ROF Short, Mating Ball, MTVA, Short FITP+Buried Alive. When classifying any script, run probes for all 6 — never assume it must be FITP or ROF just because those are the most common.

**Why:** User explicitly flagged this after base detection results showed FITP/ROF focus. Scripts like RCPI1795 that don't match any base must be reported as UNKNOWN (not defaulted to a common base).

**How to apply:** The detect_bases.py PROBES dict covers all 6 (fitp, rof, mating_ball, mtva, plus buried_alive flag). Confirm all 4 entries are checked before declaring UNKNOWN. Report the UNKNOWN explicitly rather than forcing a match.
