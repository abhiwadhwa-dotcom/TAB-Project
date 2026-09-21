---
name: session-state-2026-08-20b
description: "CURRENT. Session 16: the tool RAN, four times. The three morning fixes verified against an identical re-submission. 57/57 fields routed, §2A restored, question channel published. Five open items L1-L5 agreed for next session. Corpus vocabulary is now the measured bottleneck."
metadata:
  node_type: memory
  type: project
---

# Session state — 2026-08-20b (session 16)

Beat Evaluator. Nine commits. **The first session in six whose conclusions rest on observed tool
behaviour rather than document checks.**

## THE ONE THING THE NEXT SESSION MUST KNOW

**The tool works. The corpus is now the bottleneck.** Novel failure fired on 3 of 3 real
submissions against a library of 7 multi-script ROF clusters. The prompt is no longer the
limiting factor; the failure vocabulary is.

**Do not start by editing the prompt.** Start by discussing L1–L5 in
`beat_evaluator/tool/rework_tracker.md`, in the order Abhi wants. He asked for them one at a
time.

## PROOF THE FIXES WORKED

Run 1 used the **identical** submission as the morning run, so the delta is measured:
merge menu 2 options → all 5 priced · fix scope BEAT-LEVEL (wrong) → ARC-LEVEL (right) ·
§2A absent → present · study target a Template D script → Template C's own exemplar ·
cheapest change unmentioned → honestly reported absent · 3 dropped findings → none.

**Zero fabrications across three runs.** All four code/CPI pairings verified: RCPI2246 $3.67,
RCPI3251 $3.31, RCPI5956 $5.74, RCPI5981 $4.97.

## THE FIVE OPEN ITEMS (agreed, not yet worked)

- **L1** listener gate recorded `NOT ASSESSABLE` for a template reason. Listener states are
  BASE-LEVEL. Template-D error class. Small fix.
- **L2 — the big one, two halves.** (a) `FIX FIDELITY` has no method for the no-signature case;
  its stop-clause covers a matched signature with an empty field, not the absence of one. So the
  most common path is unspecified and the tool improvises — in the one place the spec says
  composing makes it worthless. (b) 7 usable ROF clusters from 30 coded losers. **More coded
  losers is the only thing that widens it. Largest remaining work in the project, and not a
  prompt change.**
- **L3** when a writer designates their own beats as base content, the tool must say the base
  renders its OWN scene, which differs. A writer currently believes their scene survives.
- **L4** merge point overridden 3 of 3. Question for Abhi: unpersuasive detection, or external
  constraints the corpus can't see? Changes what to build next.
- **L5** Template C's Opening Exit cell (towel walk-in) contradicts its router row (towel = merge).

Seven format defects F1–F7 logged, set aside by agreement.

## WHAT CHANGED IN THE DOCUMENTS

- **§4F is new** — every corpus field carries a role (diagnose / prescribe / both) and a
  destination. **57 evaluable headings, 57 routed, 0 unrouted**, verified by parsing the fifteen
  story files. 15 fields are dual-role and appear once in §2A as the gate, once in §3 as material.
- **§2A restored** — the five diagnosis blocks deleted 2026-08-18. Output is **seven** sections.
  LD #20 amended; **LD #2 reversed** (its defect was six verdict fields with no section; the fix
  was adding the section, not suppressing the fields).
- **Fix scope** = the unit the fix touches (beat / section / premise), read off the 28 stored
  `FIX SCOPE` fields. Tier 1 the corpus, Tier 2 the unit test. The counting test is retired.
- **Every fix opens with `RECOVERY WINDOW`** — the cheapest change, before the full fix.
- **Question channel published** — grid is three rows now: Talia · The reader · The open question.
- `system_prompt.md` 669 lines · `tool_spec.md` 570 lines · 47-slot findings register.

## CORRECTIONS MADE TO MY OWN EARLIER CLAIMS

- **"8 of 13 ROF `TEMPLATE NOTE` degraded" is wrong and not reproducible.** All 13 carry usable
  guidance (1,221–3,973 chars). §4F had been instructing the tool to emit `DEGRADED` and withhold
  real guidance on eight clusters.
- Stored `FIX SCOPE` field count: **28**, not 25. Two earlier counts were grep artifacts.
- Ambiguous register slots: **3**, not 4. `THE FIX` is PS-only; `WHAT THIS FAILURE IS` isn't cited.

## PERMANENT LESSON

**A correction note must not quote the criterion it removes — the tool reads the note too.**
Three instances this session: the merge-menu note, the §4F cluster list, the Stage 3 listener
gate. The new required-state guard caught the third within seconds of existing.

**And: guards that check a promise are worthless.** The Decision 12 guard passed while both bases'
full merge-point detection tables sat two lines below the sentence declaring detection absent.
Two guards I wrote this session also read green while guarding nothing until mutation testing
exposed them.

## HARNESS

150 verify · 69/69 derivable have teeth · 18/18 decision guards bite. Guards 13–18 added.

Related: [[session-state-2026-08-20]], [[feedback-correct-at-source]],
[[feedback-no-story-criteria-in-prompt]], [[feedback-measure-before-concluding]]
