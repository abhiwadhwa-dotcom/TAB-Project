---
name: feedback-agent-output-to-file
description: An agent producing a large artefact writes it to a file and returns only a summary line; never ask for the same content twice in one reply.
metadata:
  type: feedback
---

Abhi, 2026-09-13: *"Why you have to spend 312k tokens?"* — after seven blind-reader runs on the
Beat Evaluator handover test.

**The rule:** when a subagent produces a large artefact (a beat table, a long extraction, a full
document), instruct it to **write the artefact to a file** and return only what the next decision
needs — typically two or three lines. Compare or aggregate the artefacts **with a script**, so
neither version enters the conversation. Read rows only when there is a specific reason to look.

**Why:** the cost is not the agent's own reading — that is separate — it is the result landing in
context verbatim. Two mistakes compounded it here. Every prompt asked for the table **twice**, once
as a readable markdown table and again as a JSON block underneath, so every beat arrived two times.
And from most runs only the cut sentence and the beat count were ever used; the 23, 26, 38, 51 and 76
rows of prose were never needed.

**How to apply:** the last run of that session is the correct shape — the agent wrote
`new_table.json` and replied in under 150 words with the boundary and the count; the two tables were
then compared by a Python script that printed match counts and a handful of unmatched one-line
snippets. Same conclusion, a fraction of the tokens.

The tests themselves were worth running — they found a real defect no reasoning had caught. It was
the delivery that was wrong, not the test.

Related: [[session-state-2026-09-13]], [[feedback-measure-before-concluding]]
