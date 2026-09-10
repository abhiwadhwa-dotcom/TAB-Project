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

---

## Decisions taken on this configuration

**Fix-scope precedence stays as written (decided 2026-09-10, Abhi).** Line 131 of both prompt files
reads: *"FIX SCOPE from Sub-step 2A is provisional. If a failure signature is matched in Sub-step 2B,
that signature's FIX SCOPE classification overrides this signal."* A later session (18 August, on the
split architecture) treated this as one of three causes of the tool giving different verdicts on
identical beats, and derived a replacement — *fix scope counts the beats the writer must CHANGE, never
the beats that display the symptom.* That replacement was **not** applied here. This configuration is
confirmed giving good results with the line as written, and it stays. The derived definition is kept in
`data/CHANGELOG.md` [2026-08-18] if it is ever wanted.

The other two causes found that day are not present in this configuration and need no action:
- **Duplicate merge-point detection** — the second detection block was added on 15 August (`f1f0b55`),
  two days after this snapshot. Only one detection exists here (prompt line 99).
- **Pattern-matching before reading the arc** — already prevented (prompt line 73: *"Run Sub-step 2A
  first, always. Sub-step 2B runs after — it never replaces 2A"*).

## What is open on this configuration

Both items are about the three knowledge files, which this configuration reads whole.

**1. The twelve winner shape descriptions were rebuilt, APPLIED to the split architecture, and must be carried across.**
The finished text is already written and in use: `model/knowledge_base/rof_winner_templates.md` and
`fitp_winner_templates.md` carry all twelve as `HOW THIS SHAPE OPENS — rewritten 2026-09-04 from all N
member scripts, each read in full (every beat, all three columns)`, covering 53 scripts, with each
script code named against how *it* opens so the tool can cite the right example. The 30 August drafts
in `tool/router/proposals/FINAL_*.md` are superseded by that applied version.

**This live file has none of it — zero hits — and still carries the old single-script text.** Worked
example, Template A: the live file says *"Talia enters Q1 in a state of identity built on
abandonment-as-survival-proof"*, which is RCPI2173's state stated as the whole template's. The rewrite
found all three members open on the same myth and land in three different registers — RCPI1626 primal
exposure, RCPI2173 abandonment-as-survival-proof, RCPI2174 existential shame of being born unwanted.

So the job is a **transfer of twelve sections, not a rebuild.** They matter here because this prompt matches
a submission against these shapes and reads the required exit states out of them. What the rebuild
measured: **four of the twelve are not shapes at all** — ROF D, FITP T4, FITP T5 and ROF F have members
agreeing on only 1–3 of 8 identity questions, so a submission cannot be matched against them; and
three shapes' current opening descriptions rest on 2–3 scripts out of a larger membership. Each FINAL
file is complete except one field, `WHAT BREAKS THIS SHAPE — Tier 1`, which needs a read of all members.

**2. Three scripts whose winning PS was recorded wrong.**
RCPI3388 (now PS 1, 8 moves), RCPI3798 (now PS 2, 3 moves), RCPI5430 (correct in the extraction, wrong
in the CSV). Corrections are in `beat_evaluator/data/ps_extractions/`. These codes appear in the live
knowledge files 8, 28 and 13 times. **Not yet checked** whether those mentions carry the wrong PS text
or are only citations of the script code — one grep answers it.

## What does NOT apply to this configuration

`beat_evaluator/model/PENDING_WORK.md` tracks the split-file architecture, not this one. Two of its
items are specifically inapplicable here:

- **The per-beat curve** was designed to *replace* grading at the three stage boundaries. Boundary
  grading is this configuration's working method, so the curve is not a gap here — it is a different
  design.
- **The boundary-grading contradiction** does not exist here. That contradiction was between the split
  architecture's trajectory lock and its prompt; this prompt grades at boundaries throughout, with
  nothing contradicting it.
