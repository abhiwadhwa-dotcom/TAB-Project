---
name: feedback-correct-at-source
description: "Never add a rule that says 'don't do X, do Y' while X stays in place. Change X at its source."
metadata:
  node_type: memory
  type: feedback
---

Abhi, 2026-08-20: *"One thing which you have been doing again & again is that when i highlight something you add one rule which keeps on adding rules on rules & make everything messy… instead you should change x from the source."*

**The rule:** when a defect is found, correct the offending text where it lives. Never leave it in place and add a second rule negating it. Before adding anything, check for contradictions and duplications with what is already there.

**Why:** layered negations produce documents nobody can reason about, and the negation is weaker than the statement it negates — a retired rule quoted in context still anchors the reader. Measured instance: an audit of one 566-line prompt and one 384-line spec found **18 contradictions, 33 duplications (24 divergent), and 16 retired rules quoted verbatim** — most from exactly this pattern.

**Two traps that make it worse:**
- **Moving is not removing.** A criterion relocated from the prompt into a spec the tool also reads has not been removed. It changed address.
- **Fixing the copy is not fixing the source.** A locked decision recorded that a defective block "was found and deleted"; it had been deleted from the prompt only, and reappeared the moment the source document became authoritative.

**How to apply:** locate the source text · edit or delete it there · describe what changed without reproducing the retired wording · then check the whole document for other copies of the same rule and reconcile them · then add a harness guard that trips if it comes back.

Related: [[feedback-no-story-criteria-in-prompt]], [[session-state-2026-08-20]]
