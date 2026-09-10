# The live Beat Evaluator configuration

**Locked 2026-09-10.** Confirmed giving good results in the Claude.ai Project.

## What goes where

**Project Instructions** — paste `system_prompt_restructured.md` in full.

**Project knowledge** — upload these three, and nothing else:

| File | What it holds |
|---|---|
| `failure_signatures.md` | 26 confirmed failure patterns (11 ROF + 15 FITP) |
| `winner_templates.md` | 12 winner templates + 10 merge target entries + PS winner patterns |
| `ps_q1_mapping.md` | PS-to-Q1 compatibility routing + the 5-rule PS diagnostic |

## The two prompt files

- `system_prompt_restructured.md` — **LIVE.** Six output sections: Header · PS Analysis · Beat Table · Suggestion + Why · Overall Verdict · Structural Fix.
- `system_prompt.md` — the untouched 13 August original, three output sections. Kept as the comparison baseline.

The only difference between them is the output format section. Every evaluation instruction is identical.

## Where this came from

The three knowledge files and the original prompt are extracted from commit `19e1203`, the last
commit of 13 August 2026 — the configuration whose output was verified complete, and whose six
cited CPI figures all check out exactly against `data/inventory.json`.

The knowledge base was split into 13 files on 14 August (`ff1984a`). Everything built on that
split architecture lives in `beat_evaluator/model/knowledge_base/` and is not part of this
configuration.

## Why the prompt states no story content

The prompt tells the tool where to read the required states from — it never names them. That is
what makes it read the files on every run. The one defect later sessions found in a prompt that
did name them (states copied out of a single template's cells, so every arc was graded against
that one template) cannot occur here.

## Output format design rule

The format section describes the shape of the output: sections, fields, what goes in each. It
carries no instructions about what to avoid. Anything that should not appear is absent because no
field asks for it. This is deliberate — a prompt that accumulates prohibitions spends the tool's
attention on compliance, and the last section of the output is what degrades first.
