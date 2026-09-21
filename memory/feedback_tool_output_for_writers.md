---
name: feedback-tool-output-for-writers
description: "Beat Evaluator output is a brief for writers, not a diagnostic report. Verdict and fixes before evidence. Verify reproducibility before improving presentation."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 7f6a5564-5750-4891-956e-157c589d3e22
  modified: 2026-08-18T08:43:01.507Z
---

Two standing rules for any writer-facing tool output in this project, established 2026-08-18 after reading 8 real Beat Evaluator outputs.

**1. Structure it as a brief, not a diagnostic report.**
Writers read to answer three questions in order: *is it working* → *how big is the job* → *what exactly do I do*. Evidence comes after all three. Output that runs evidence → diagnosis → verdict → fix is backwards, and real writers reported information overload and could not tell what to fix.

**Why:** the analysis was consistently correct — Abhi confirmed the tool beat an independent expert read on every major dimension. The failure was ordering and compression, not accuracy. Diagnostic trails, internal step labels, and confidence hedging are *researcher* content; writers need the fix and enough context to trust it.

**How to apply:** verdict and fixes above evidence. Long suggestions are fine — Abhi explicitly wants depth, "this is what tells real solution to the problems" — but never inside a table cell. Group by root cause, not per item, or one cause becomes N near-identical suggestions. Never ship internal machinery: step labels, file names, snake_case pattern names, process narration, or the tool second-guessing its own taxonomy. Always tell the writer what is *working* and must be preserved, not only what is broken.

**2. Verify reproducibility before improving presentation.**
Ask whether the same input produces the same answer *before* redesigning how the answer looks. Polishing an unstable base makes the instability harder to detect, not easier.

**Why:** five runs of one identical submission produced five different diagnoses — including opposite instructions on the same beat (cut it / amplify it) at the same merge point. That was invisible in any single output and only surfaced by reading multiple runs of the same input side by side.

**How to apply:** when a tool's behaviour is in question, ask for repeat runs of one input rather than more examples of different inputs. Repeat runs are the diagnostic. Watch for the three causes found here: duplicated logic left behind when a feature is added (the old block is rarely removed), reading order that lets an early commitment foreclose a later diagnosis, and undefined terms in the spec — "fix scope" was used for two sessions without ever being defined, and two runs resolved the same conflict in opposite directions as a result.

**3. Correct your own recommendation when the evidence turns.**
I recommended "reasoning overrides the stored signature," then withdrew it on re-reading: in the disputed case the signature was right and the tool's reasoning was wrong. The real defect was an undefined term, not a precedence question. Say so plainly rather than letting a wrong recommendation stand because it was already given.

Related: [[feedback-merge-scene-and-base-checking]], [[feedback-beat-table-format]], [[feedback-phase-start-protocol]], [[session-state-2026-08-18]]
