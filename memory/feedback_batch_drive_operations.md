---
name: feedback-workflow-agent-design
description: "Before running any Workflow with agents, always discuss parallelism approach (batch size, concurrency, structure) with the user first. Never decide and launch unilaterally."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 5e24e5aa-4a3f-490d-9cb8-a6aa1cc98809
  modified: 2026-07-26T12:27:02.470Z
---

Before launching any Workflow with agents — Drive fetches, detection runs, beat extraction, or any multi-agent task — always discuss and agree on the parallelism approach with the user first.

**Why:** The user wants to make the call on batch size and concurrency themselves. Deciding unilaterally (even based on past failure patterns) overrides their judgment.

**How to apply:**
- Propose the approach (e.g. "11 parallel agents, or batches of 5?") and wait for the user to confirm before running.
- Once the user specifies the approach, build the workflow to match it exactly.
- Never assume a previous rule about batching overrides a direct user instruction.
