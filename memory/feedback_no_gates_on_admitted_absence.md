---
name: feedback-no-gates-on-admitted-absence
description: "A prompt instruction conditioned on the tool admitting a negative state — 'where no arc matched', 'where this arc has no tested loss' — never fires, because the tool names something instead. Write the positive requirement, or run what exists."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3a8a086c-d902-4072-b675-29b58095670b
  modified: 2026-09-19T10:03:36.158Z
---

An instruction that waits for the tool to **admit a negative state** is not enforceable. The tool
answers by naming something rather than by declaring an absence, so the branch stands down and the
protection never runs.

Two instances, both measured on 2026-09-19. My new gate — *"where 2A named no arc… hand it none of
another arc's faults"* — never fired: the tool invented "the pyre / death-vision arc", a name from no
corpus list, and then read another arc's fault list anyway. The existing line — *"where the named arc has
no tested loss — ROF-B, ROF-F2 and ROF-G"* — would have stood down the same way, for the same reason.

**Why:** both conditions are phrased as the tool confessing it has nothing. It always has something to
say. The enforceable form asks for a positive act — answer with an arc from this list, name the list
entry you chose — so a wrong answer is visible instead of a missing one.

**How to apply:** before writing any instruction beginning "where no X" or "where X is absent", ask what
the tool will do instead of admitting the absence. If the answer is "name something", the instruction is
decoration. And do not add it on the theory it might help: Abhi's direction after watching one such gate
fail — *"if that is not being followed… why do you think that is necessary"* — was to stop adding lines
and run the candidate that already exists. Related: [[feedback-no-prohibitions-in-format]] (a problem
discussed becomes a missing slot, never a "don't"), [[feedback-correct-at-source]], and
[[feedback-measure-before-concluding]] (a gate is a claim until a run shows it firing).
