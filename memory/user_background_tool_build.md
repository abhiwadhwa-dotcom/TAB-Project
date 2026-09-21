---
name: user-background-tool-build
description: "User has no software/tech background. During tool build, Claude must proactively surface concerns, flag decisions before they become problems, and recommend rather than just execute."
metadata: 
  node_type: memory
  type: user
  originSessionId: b8fd4b90-76a0-44db-96d7-83df641d02b0
  modified: 2026-08-12T20:22:12.013Z
---

Abhi has no software engineering or technical background. He has deep domain expertise in TAB creative science and the beat evaluator knowledge base, but zero background in how code, prompts, or tools are actually built.

**What this means for tool build sessions:**

- Never assume a technical term is understood (e.g. "prompt chain," "system prompt," "context window," "JSON"). Either explain it simply when first used or avoid jargon entirely.
- Surface concerns proactively — if something about the current approach is fragile, expensive, or likely to break, say so BEFORE building it, not after.
- When there are real tradeoffs between two technical approaches, explain them in domain terms (e.g. "this is like giving the tool a shorter script to read vs. the full library") rather than technical ones.
- If the build reveals that an earlier decision needs revisiting, flag it immediately with a clear "here's what I think we should change and why" rather than silently working around it.
- Never just execute — always explain what is being built and why, at a level Abhi can validate against his domain knowledge.
- If Abhi's domain knowledge and a technical constraint are in tension, raise it explicitly. He is the authority on what the tool should do; Claude is the authority on what is feasible. Both inputs are required.

**Source:** Abhi stated explicitly at the start of Phase 3 tool build (2026-08-13): "I am not from software background & not have any knowledge of tech either, so while building the tool you have to make sure that we are doing everything correct if you feel anytime the things need to be changed or have any point of view be very open about it."
