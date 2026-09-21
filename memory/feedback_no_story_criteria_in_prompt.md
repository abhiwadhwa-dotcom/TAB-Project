---
name: feedback-no-story-criteria-in-prompt
description: "The system prompt must specify routes only, never story content. Any criterion named in the prompt becomes the output regardless of input."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e37169cd-1d8b-48ce-b698-5527c01a9dd8
  modified: 2026-08-19T12:26:57.013Z
---

Abhi, 2026-08-20: *"wherever you are mentioning the exact things like you have mentioned about mate bond, you have mentioned about Talia missing so output is always from that… instead system prompt should only tell the routes to be followed."*

**The rule:** no story criterion may live in the system prompt. Any statement of what a character, listener, or arc must BE is corpus content and belongs in a knowledge-base file, reached by a route. The prompt specifies *where to look and in what order* — never *what will be found*. Process and output-format rules are exempt; those are correctly prompt-resident.

**Why:** the prompt is always in context at full salience, while KB retrieval requires work and leaves no visible trace in a Claude Project. So a prompt containing a complete rubric doesn't merely bias the output — **it makes the corpus optional.** Every criterion inlined in the prompt is a criterion the knowledge base never gets asked about.

**How to apply:** copy the shape of `THE EXTRACTION WORKSHEET` — `Slot | Source field` pairs. It names the destination, never the content. When tempted to write a required state into the prompt, write the field name that holds it instead. This includes explanatory notes: quoting a bad criterion in order to disown it re-installs the anchor — describe it without reproducing it.

**Two demonstrated failures.** (1) Two ROF "base-level, template-agnostic" character gates were Template D's `Exit:` cells relabelled universal — so every ROF arc was graded against Template D and the same finding came out regardless of beats. (2) A `PS_primary` bullet listing three specific reveals matched **0.0% of every KB section** — invented, contradicting a documented winner pattern — and runs enumerated its three items instead of testing anything.

**Corollary, learned 2026-08-20:** the rule covers **everything the tool reads except the story files** — not just the prompt. A criterion moved from the prompt into the tool's spec file has not been removed; it changed address. See [[feedback-correct-at-source]].

**Guard:** `verify.py` carries a contamination detector that fails the build if any R3 criterion matches one template's `Exit:` cells (≥10% trigram overlap at ≥2× runner-up). Mutation-verified against the pre-fix prompt. Any new criterion added to the prompt must survive it.

Related: [[session-state-2026-08-20]], [[feedback-measure-before-concluding]], [[feedback-verify-before-claiming]]
