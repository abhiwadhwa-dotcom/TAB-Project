---
name: feedback-session-end-protocol
description: SESSION END PROTOCOL checks for Diagnostic Tool only — skip them in Beat Evaluator sessions
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c3c088ec-a0d9-490c-a6cf-ea7d6d52f06c
  modified: 2026-07-24T22:46:35.481Z
---

Do NOT run synthesis.md staleness check or status.csv cascade checks at the end of a Beat Evaluator session.

**Why:** Those checks (synthesis.md count vs lens_complete_verified, q1_family cascade, data anomalies) belong to the Diagnostic Tool. They have nothing to do with beat pair work. Surfacing them in a Beat Evaluator session close is noise and crosses the tool boundary.

**How to apply:** At session end, if the session was Beat Evaluator work only (beat-pair, fetch-script, check-merges), skip steps 2–4 of the SESSION END PROTOCOL. Only run step 1 (CHANGELOG update) if a triggering event occurred.
