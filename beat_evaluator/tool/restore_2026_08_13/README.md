# The live Beat Evaluator configuration

**Locked 2026-09-10.** Confirmed giving good results in the Claude.ai Project.

## What goes where

**Project Instructions** — paste `system_prompt_restructured.md` in full.

**Project knowledge** — upload these four, and nothing else:

| File | What it holds |
|---|---|
| `failure_signatures.md` | 26 confirmed failure patterns (11 ROF + 15 FITP) |
| `winner_templates.md` | 12 winner templates + 10 merge target entries + PS winner patterns |
| `ps_q1_mapping.md` | PS-to-Q1 compatibility routing + the 5-rule PS diagnostic |
| `base_anchors.md` | The base's own words as short fragments, in base order, for locating where a written submission hands over to the base |

## Written submissions — added 2026-09-10

The tool accepts a written Q1, or a written Q1 with the base episodes after it, alongside the beat
plan it already took. Before Step 1 it separates the PS block, finds where the writer's Q1 ends, and
builds the beat table from the prose using the instruction set that produced all 136 corpus beat
tables. From there the evaluation is the beat-plan path unchanged.

`base_anchors.md` is the fourth knowledge file. It holds the base twice over — every scene described
so a rewritten version is recognisable, and the base's distinctive fragments listed under each scene
— and it carries the two methods for finding the boundary, the continuity test that confirms it, and
the reporting shape. The prompt names none of its content; it routes to the file.

### Why two methods, and why the scene reading is the primary one

The first version of this route sent the tool to the base-side quotations inside the MERGE TARGETS
entries of `winner_templates.md`, which are complete sentences. On five cached scripts it landed on
the right scene for three and missed two by up to 9,000 characters. Shortening those quotations to
fragments fixed those two but held only on scripts that copy the base verbatim: on a second,
held-out five, fragments alone were right on one, three points late on another, nine and twelve
points late on two more, and found nothing at all on the fifth.

Writers rewrite the base as they merge into it. So the file carries the base's scene sequence as
Method 2, and the fragments as the fast path and corroboration. Blind test on the held-out five —
each reader given one script under a blank filename and the anchor file, nothing else: all five
produced a boundary a reader can check by eye, and the scene reading found four of them. On the FITP
script every dungeon-scene fragment missed, because that writer re-motivated the beating (Edward
beats her for embarrassing the pack at the Luna Trials, no wolfsbane whip) — same man, same dungeon,
same whiskey bottle, no shared sentence.

### The correction that produced the current wording (2026-09-10, Abhi)

Method 2 first described a rewritten scene as "the same characters doing the same thing in the same
place." One reader took that literally: it recognised a six-scene chain running in base order to the
end of a document, then rejected it because Nora, Maya, Layla and Anna were absent and the writer had
used their own cast — and reported no handover, which would have handed back 47% of base as the
writer's Q1. Abhi's correction: **if the scenes read the same even when rewritten, that is the merge
point.** The file now states that a rewritten scene keeps its shape rather than its wording, and that
order — whether the base's scenes continue from that point — is what confirms a handover. Re-read
with the corrected file, the same script cut at the base's arrival scene and reported the chain.

That run also found the script's declared base was wrong (declared FITP, hands over to ROF) and two
seams where the base's facts contradict the writer's Q1 below the boundary. The file now has a slot
for each.

### Open

- The beat tables these readers produced have not been compared against ours beat for beat.
- Three of the five held-out scripts disagree with their recorded `q1_pct` in `inventory.json` — by
  11 and 15 points, and one where the record has the base starting at 6% and its base as FITP. Every
  beat table was cut at those numbers, so where a boundary is late, base beats sit inside a table the
  winner templates were written from. RCPI3676 (first five) is late by 3.3 points on the same test.
  An audit was scoped and set aside by Abhi.

---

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

## The one prompt change the transfer required

`system_prompt_restructured.md`, the no-PS cold-start instruction. It listed the field labels each
template uses and told the tool to look for any label beginning with "Cold start". After the transfer
ROF Template D has no such label — its cold-start state now sits inside the
`LISTENER entry state at Q1 beat 1` field. Added: *"ROF Template D carries its cold-start state inside
the 'LISTENER entry state at Q1 beat 1' field rather than under a label of its own — read the sentence
beginning 'For Base scripts (cold start):' there."* Verified the route resolves against the file. The
prompt's prohibition count is unchanged at 76.

`system_prompt.md`, the 13 August baseline, is deliberately left alone — it is the comparison baseline
and carries the original three-part output format.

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

## The September work is IN — carried across 2026-09-10

All 37 September markers from the split knowledge base are now in these files. Verified: zero missing.
`ps_q1_mapping.md` needed nothing and is byte-identical to the 13 August original.

**`winner_templates.md`** — 925,370 → 965,831 bytes (3,942 → 4,597 lines)

- **The twelve rewritten shape openings.** Every template's `CHARACTER entry state at Q1 beat 1` now
  carries `HOW THIS SHAPE OPENS — rewritten 2026-09-04 from all N member scripts, each read in full
  (every beat, all three columns)`, naming each member script against how *it* opens. Worked example,
  Template A: the file used to say *"identity built on abandonment-as-survival-proof"* — RCPI2173's
  register presented as all three members'. It now names RCPI1626 (primal exposure), RCPI2173
  (abandonment-as-survival-proof) and RCPI2174 (existential shame of being born unwanted) separately.
  Template D's is the largest change: it used to describe a single deathbed opening, and now states
  that its eleven scripts open five different ways and that any claim of one opening is false.
- **Two corrected `Entry` cells** (ROF F, FITP T3) — each had asserted one character's state as the
  shape's universal entry when its own scripts did not share it.
- **Five scripts removed from templates they did not belong to**, each with its reason and a pointer to
  `model/unplaced_scripts.md`: RCPI1835 (ROF C), RCPI3411 / JUN251355 / RCPI2157 (ROF D), RCPI3294
  (ROF F). Verified: none of the five is listed in any `Scripts in this template` line any more. The
  ROF D concept count is marked NOT RE-DERIVED rather than left stating a stale number.
- **Four path and note entries** in ROF D and E withdrawn, their reasons recorded in place.
- **Illustrative paths** added to six ROF templates (from 2026-09-02).
- **Two PS pattern corrections** — RCPI3388 withdrawn from its cluster (the entry described PS 3, not
  the winning PS) and RCPI3798's wording corrected.

**`failure_signatures.md`** — 1,009,870 → 1,012,452 bytes (4,295 → 4,301 lines)

Three `MEASURED CORRECTION 2026-09-06` entries, each recording a claim contradicted by that entry's
own evidence scripts: `FITP — pure_victimhood_opening`, `ROF — self_cancellation`,
`ROF — structural_constraint_early`. All 88 entries intact.

**Method, and a correction to how it was first reported.** Each section was compared against its
split counterpart and transferred only after a deletion check. That check was **too weak**: it flagged
only diff hunks that removed lines and added nothing, so a line dropped inside a hunk that also added
text passed unseen. It reported "zero lost lines," which was not something it could establish.

Re-checked properly afterwards, by set difference of every non-blank line before against after: 70
lines changed. 39 were reworded with their content intact. 30 were the old text these corrections were
written to replace. **One moved**: ROF Template D's `Cold start — listener (Base scripts):` block,
which the 4 September rewrite folded into the `LISTENER entry state at Q1 beat 1` field as the
sentence beginning *"For Base scripts (cold start):"*. Nothing was lost — but the reporting claim was
unearned, and the field relocation needed a prompt change (below).

Two known-answer controls did work as intended and each caught a real error before any write: expecting
7 ROF and 5 FITP found 6 of 7, because Template D's field label lacks the
`(from beat 1 underlying_emotion)` suffix the other six carry; and a second control caught a pattern
leaking across the ROF/FITP halves of the live file.

**Every field the prompt reads was then verified present in all twelve templates** — cold start,
Opening Stage, Midpoint Stage, CHARACTER ARC, LISTENER ARC and an `Exit:` paragraph. Template D is the
only one without a cold start under its own label.

**Deliberately not carried:** `## APPENDIX: ROF TEMPLATE ROUTER`, which exists only in the split file.
It is routing apparatus built for the split architecture, not a correction — this prompt does its own
routing, and adding a router table would change how the tool behaves rather than fix what it reads.
`tool_spec.md` is likewise excluded: it is the split architecture's spec, and its trajectory lock
describes a measurement this configuration does not use.

**RCPI5430 needed nothing** — its extraction was verified correct on 2026-09-04 and the CSV column
carried the typo, so no knowledge-base entry was ever wrong.

## What does NOT apply to this configuration

`beat_evaluator/model/PENDING_WORK.md` tracks the split-file architecture, not this one. Two of its
items are specifically inapplicable here:

- **The per-beat curve** was designed to *replace* grading at the three stage boundaries. Boundary
  grading is this configuration's working method, so the curve is not a gap here — it is a different
  design.
- **The boundary-grading contradiction** does not exist here. That contradiction was between the split
  architecture's trajectory lock and its prompt; this prompt grades at boundaries throughout, with
  nothing contradicting it.
