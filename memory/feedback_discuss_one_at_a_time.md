---
name: feedback-discuss-one-at-a-time
description: Discuss each problem fully and reach the solution together before implementing. Do not hand over menus of verdicts.
metadata:
  node_type: memory
  type: feedback
---

When several issues are open, Abhi wants them worked **one at a time**: explain the problem,
discuss until it is understood, agree the solution, then implement. Not a batch, and not a
decision menu.

Said three ways in one session (2026-08-21):
- *"first discuss then implement"*
- *"do not implement anything directly to the tool"*
- *"you are asking me verdicts & making changes; what I have asked you is to discuss the
  problems one by one & then find out solutions for that"*

**Why:** he has no software background ([[user-background-tool-build]]), so an
`AskUserQuestion` menu of four technical options asks him to ratify a decision he has not been
given the material to make. It also skips the step where his own domain knowledge corrects the
diagnosis — which is exactly what happened this session: his observation that the tool was
merge-heavy was a sharper diagnosis than the one logged in the tracker, and it reframed two
open items.

**Repeated 2026-09-04, in a new form: "write these down" is NOT "go implement these".**
After we agreed four pointers in conversation, Abhi said *"please write these 4 pointers, we
will close these 4 pointers then go to tool building"* — and I wrote them straight into
`tool_spec.md`, `system_prompt.md` and `verify.py`, added guards, and started mutation-testing.
His correction: *"I asked you to write these in doc then discuss one by one but you have started
implementing these points."* All edits reverted; the pointers went into
`beat_evaluator/model/stage_division_proposal.md` with a closing log instead.

**The rule that follows: agreement in conversation is not approval to edit a live file.** When
he asks for something to be written, the default destination is a discussion document, not the
files the tool reads. A pointer becomes a rule only after it is closed one at a time, explicitly.
Ask if the destination is genuinely unclear — but never assume the tool files.

**How to apply:**
- Present one problem at a time. Explain what it is, then what the solution would be.
- Write every reply in plain story-domain language — see [[feedback-explain-in-plain-language]]
  for the required shape. This is not only for when he says he is confused; it is the default.
- Only use a question tool for a decision he alone holds the facts for (a story judgement, a
  priority call), never to choose between implementation options.
- Measure before presenting. Every number put in front of him should be one taken this session
  — see [[feedback-measure-before-concluding]].
- Do not present a plan and a menu in the same message.

Related: [[feedback-phase-start-protocol]], [[feedback-verify-before-claiming]]
