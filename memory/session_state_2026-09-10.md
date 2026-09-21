---
name: session-state-2026-09-10
description: CURRENT. The 13 August configuration is restored, restructured to six output sections, and LOCKED — confirmed giving good results. Live tool is restore_2026_08_13/.
metadata:
  type: project
---

# Session state — 2026-09-10 (Beat Evaluator)

## THE LIVE TOOL CHANGED. Read this before anything else.

**The live Beat Evaluator is `beat_evaluator/tool/restore_2026_08_13/`** — three unsplit knowledge
files plus `system_prompt_restructured.md`, run as a Claude.ai Project. Locked 2026-09-10 and
confirmed by Abhi as giving good results.

**The split-file architecture is on the shelf.** `model/knowledge_base/` (16 files) and
`tool/system_prompt.md` (57 KB) are not live. Nothing there is abandoned — but do not treat
`PENDING_WORK.md` as the live tool's open list. It now carries a scope note saying so.

What to paste where is in `restore_2026_08_13/README.md`.

## What happened this session

Abhi asked to go back to the 13 August configuration, which he remembered as working perfectly,
and shared two Google Docs of its output. Verified rather than assumed: all six CPI figures its
output cited check out exactly against `inventory.json`, each beside its own script code in the
files it was given — it was reading, not remembering. And the 14 August smoke test had found six
issues, every one about output length and format, not evaluation accuracy. Nearly every session
state since says NOT RUN-VERIFIED. So the one configuration confirmed to evaluate correctly was
the one he wanted back.

**Restructured the output to six sections** and he ran it: Header · PS Analysis · Beat Table ·
Suggestion + Why · Overall Verdict · Structural Fix. The substantive change is **PS Analysis
getting a section of its own** — the prompt's Step 1 runs five PS checks, the old three-part
format had no slot for them, so the work was being done and thrown away. The second doc showed
exactly that: the PS analysis happened in the tool's thinking and never reached the writer.

## THE RULE THAT CAME OUT OF THIS — read it before touching any prompt

**A format section carries no prohibitions.** See [[feedback-no-prohibitions-in-format]] and the
CLAUDE.md standing rule. Measured: 81 "not / never / don't" instructions in the 13 August prompt,
299 in the split-architecture prompt three weeks later. The last section of the output degrades
first, which is why the fixes and corpus evidence went vague while the beat table stayed sharp.
Abhi found this before I did, and rejected my proposed fix of capping the count — a cap is still
negotiating about how many to allow. Four things were removed from the output this session and
**none is named anywhere in the file.** The whole prompt went 81 → 76 while gaining a section.

## Closed by decision — do not reopen as a defect

**Fix-scope precedence (prompt line 131) stays as written.** A stored signature's fix scope
overrides the 2A reading. This was one of three causes found on 18 August for the tool giving
different verdicts on identical beats, and a replacement was derived then (*fix scope counts the
beats the writer must CHANGE, never the beats that display the symptom* — kept in CHANGELOG
[2026-08-18]). Abhi: *"No this is good as it is, consider this as done."*

The other two causes are **absent from this configuration** — checked, not assumed. The duplicate
merge-point detection was added 15 August (`f1f0b55`), after the snapshot; only one exists here.
Pattern-matching-before-reading is already prevented at line 73.

## The September work is IN — both open items closed

Carried into the live knowledge files this session. **All 37 September markers across; zero lost
lines.** `ps_q1_mapping.md` needed nothing.

`winner_templates.md` 925 KB → 966 KB: the twelve rewritten shape openings, each naming its member
scripts against how *it* opens; two corrected `Entry` cells (ROF F, FITP T3); five scripts removed
from templates they did not belong to (RCPI1835, RCPI3411, JUN251355, RCPI2157, RCPI3294 — verified
absent from every member list); four withdrawn path entries; illustrative paths on six ROF templates;
two PS pattern corrections (RCPI3388, RCPI3798).

`failure_signatures.md` 1,009,870 → 1,012,452 bytes: three `MEASURED CORRECTION 2026-09-06` entries.
All 88 entries intact.

**My deletion check was too weak and I reported more than it proved.** It flagged only diff hunks
that removed lines while adding none, so a line dropped inside a hunk that also added text passed
unseen — yet I stated "zero lost lines". Abhi's question about whether the prompt needed changing is
what surfaced it. Re-checked properly by line-set difference: 70 lines changed, 39 reworded with
content intact, 30 the old text being replaced, and **one moved** — ROF Template D's cold-start block,
folded into the `LISTENER entry state at Q1 beat 1` field by the same 4 September commit that rewrote
D's opening (`f6b0843`), so deliberate. Nothing was lost. **Lesson: a deletion check that classifies
by hunk shape cannot prove content survived — compare the line sets.**

Two known-answer controls did work, each catching a real error before any write: Template D's field
label lacks the `(from beat 1 underlying_emotion)` suffix the other six carry (found 6 of 7), and a
pattern leaked across the ROF/FITP halves of the live file (found 12 where 7 were wanted).

**Every field the prompt reads was verified present in all twelve templates** — cold start, Opening
Stage, Midpoint Stage, CHARACTER ARC, LISTENER ARC, an `Exit:` paragraph.

**ONE prompt change was needed, and only one.** The no-PS cold-start instruction now adds that ROF
Template D carries its cold start inside the `LISTENER entry state` field rather than under its own
label. Route verified against the file; prohibition count unchanged at 76. The 13 August baseline
prompt is deliberately untouched.

**Not carried, on purpose:** the ROF template router appendix (routing apparatus for the split
architecture, not a correction — this prompt routes for itself) and `tool_spec.md` (its trajectory
lock describes a measurement this configuration does not use).

RCPI5430 needed nothing — its extraction was correct and the CSV carried the typo. All three PS
extraction defects are now closed.

## Does NOT apply to the live tool

- **The per-beat curve** was designed to *replace* boundary grading. Boundary grading is this
  configuration's working method, so the curve is a different design, not a gap.
- **The boundary-grading contradiction** does not exist in the live prompt.

## Close checks

Beat tables 136 files / 128 Done in inventory / zero Done without a file. The 8-file mismatch is
ARSHITA01, SHLOK01–05, TESTREBUILD, TESTSUB01 — writer submissions and test fixtures from the
local-lookup tool, not corpus scripts, so they have no inventory record by design. Inventory:
128 Done, 284 Pending, 173 SKIP.

Commits: `fd50c31` (the lock), plus the close commit.
