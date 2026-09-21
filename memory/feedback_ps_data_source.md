---
name: feedback-ps-data-source
description: "PS text must come from script document via column AN (PS number), never from column AO. Confirmed wrong on 3+ scripts."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 802d9f4c-7e61-4f1a-a341-cd62aa747f80
  modified: 2026-07-24T18:22:16.029Z
---

Always identify the winning PS from column AN (labeled "PS Number") in the CSV. Find that PS number in the script document and **read the COMPLETE text verbatim from start to finish before forming any analysis.**

**Full-read rule:** Never base a learning or frame classification on a partial read of a PS. A PS may open with Damon's compulsion and close with Talia's destiny — or vice versa. The full arc determines the correct frame. (Real precedent: RCPI3793 PS 1 — reading only the closing stanza "A girl destined to shatter kingdoms" produced wrong classification as Talia-destiny frame; the opening "until fate placed a slave girl before him… as his fated mate" establishes Damon's compulsion first.)

**Why:** Column AO ("Winning PS Primary Text") is unreliable — confirmed incorrect on RCPI2246, RCPI5954, and RCPI3191. Using AO produced completely wrong PS text that invalidated beat analysis on multiple pairs. The rule was made permanent 2026-07-24 after full audit of Pairs 1–9.

**How to apply:**
- Before any beat analysis or PS quote: check column AN for the script code, note the PS number (e.g. "PS 3"), open the script document or cache, find that numbered block.
- If AN=Base: no PS was used. The ad ran directly from the base. Do not attribute any PS to the script.
- Non-standard PS label formats in script documents: "PS 1-" (RCPI3793), "**PS1**" (RCPI5954), "## **PS-2**" (RCPI6240), "Power Start 2" (RCPI2325) — all are valid; the regex-based extractor misses these, so always verify by reading the raw file if the extractor returns empty.
