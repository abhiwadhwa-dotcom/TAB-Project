---
name: feedback-full-reads-no-sampling
description: Every beat table must be read IN FULL wherever it is used — no sampling, no truncation, no dropped column. Enforce it in code with a verified renderer and a read manifest, never by remembering.
metadata:
  type: feedback
---

**Abhi, 2026-09-02, interrupting a build to say it:** *"make sure while you are making this
everything of 128 beat tables/scripts whatever you are referring to should be read in depth, later
it should not be tool only read part of it or sampling while doing this exercise."*

**Why:** the analysis is only as good as the read behind it, and a partial read is invisible in the
output. A conclusion drawn from three columns or twelve of nineteen beats looks exactly like one
drawn from the whole thing. This project has already paid for that: synthesis agents wrote base
content from memory instead of from source, and a character was placed in a scene he is not in
across five separate passages.

**He was right at the moment he said it.** Two partial reads existed in code written that same day,
neither deliberate: `validate_boundaries.py` sent only the `what_happens` column and dropped both
state columns, and it truncated the transition signal to 400 characters.

**How to apply — structurally, never by intention:**

- **One renderer, and it is the only permitted path.** `beat_evaluator/tool/router/beatsource.py`
  `render(code, caller)` emits every beat and all three columns (`what_happens`,
  `underlying_emotion`, `listener_state`), then **verifies its own output against the file** and
  **raises `PARTIAL READ`** if any beat number or any non-empty cell's full text is absent. Building
  a beat string by hand anywhere else is the defect.
- **Log every read.** `read_manifest.jsonl` records code, caller, beats in file, beats rendered,
  chars and a hash. A full-read claim is then auditable after the fact instead of asserted.
  `beatsource.audit()` reports which of the 128 have been read and by which caller.
- **`[:N]` on corpus text is a defect unless the truncation is the point.** Truncating a *label* for
  display is fine; truncating anything a judgment is formed from is not.
- **Sampling is for deciding whether to run, never for the finding.** A pilot on 3 scripts to check
  an instrument is right. A conclusion from 3 scripts presented as a corpus finding is not.
- Same discipline as [[feedback-grep-dont-parse]]: verify the instrument before trusting a count,
  because a partial read and a clean negative are indistinguishable in the output.

Related: [[feedback-measure-before-concluding]], [[feedback-verify-before-claiming]],
[[feedback-grep-dont-parse]], [[user-background-tool-build]]
