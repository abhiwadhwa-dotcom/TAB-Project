---
name: session-state-2026-09-02
description: "CURRENT. Sessions 19-20: the router is BUILT and RUN (ROF 76% by concept, FITP 61% but under-determined). All 12 winner shapes rebuilt as proposals — 5 restate, 7 verified splits — NONE APPLIED. Field parity ROF/FITP is COMPLETE (four of my parsers said otherwise). 210 scripts read from Drive and never beat-extracted. NEXT: the three-moment check (Sub-step 2A), which is the fix for the original complaint."
metadata:
  type: project
---

# Session state — 2026-09-02 (sessions 19–20)

Beat Evaluator. API access obtained (Madeye, OpenAI-compatible, needs office VPN — the host is an
internal 10.x address). **~$6 of the $50 budget spent.**

## THE ONE THING THE NEXT SESSION MUST KNOW

**The full open list, in priority order, is in `beat_evaluator/model/PENDING_WORK.md` under
"OPEN LIST as of 2026-09-02". Read that first.** Item 1 — the three-moment check — is agreed as
next and is the fix for what Abhi originally came in with.

## WHAT WAS BUILT

**The router.** `beat_evaluator/tool/router/` — 9 routing questions per base, a weighted profile
matrix (not a decision tree, so it can say "this matches two shapes"), hard constraints, a novel
verdict, and a blind classifier enforced in code (`build_prompt` raises if a shape name or script
code reaches it). Measured on the 58 scripts whose shape the corpus records:

| | hand-derived profiles | fitted from member scripts (leave-one-out) |
|---|---|---|
| ROF | 52% by concept | **76%** |
| FITP | 26% | **61%, and unstable (16–61% across settings)** |

**The finding: the profiles were the defect, not the router.** Profiles written from the template
*prose* encode what the corpus says a shape is; its member scripts frequently contain something
else. All three FITP-T3 scripts open on Damon while the prose said Talia, so all three routed to T1.

**All 12 shapes rebuilt — as proposals, NOT applied.** 5 need only restating (ROF A, B, G · FITP
T1, T3). 7 have verified splits: ROF C 2/2, D 8/4/2, E 2/3, F 2/3/1 · FITP T2 2/1, T4 2/1/1,
T5 2/2. ROF D — 14 scripts agreeing on 1 of 8 questions — splits cleanly 8/4/2 on `origin_opening`,
a question that already existed.

**One new question, `opening_move`** — what the first beat *does* (violence · warmth · a power or
institution established · a bond destroyed · she is alone with her thoughts). Its five options are
the distinct opening moves observed across all 58 winners. It identifies variants, never shapes.

## RULES CHANGED THIS SESSION

- **Plain-language replies are now a standing rule** — `CLAUDE.md` first standing rule, plus
  [[feedback-explain-in-plain-language]]. Abhi: *"I am not able to understand a single thing."*
- **The PROVISIONAL hedge is REMOVED** from the writer-facing path, at source in all five places
  (`CLAUDE.md`, `architecture.md` ×3, `tool_spec.md`). A one-script match gets the same full
  analysis as a seven-script one. What stays forbidden from one concept is the *outcome* claim.
- **Script codes DO go to writers** — `tool_spec.md` L139 already required it; I wrongly asserted
  the opposite.
- **A variant is only written if the router can identify it** — and the separating question must be
  *definitional*, not incidental. `variant_check.py` is the test.
- **A group becomes a shape at 2+ distinct concepts**; a group of one is recorded as a standalone
  observed variant (the corpus already has that section).

## FIELD PARITY: COMPLETE. FOUR OF MY PARSERS SAID OTHERWISE.

Verified by direct grep: **every winner-template field and all 16 failure-signature fields are
present in both bases.** `ILLUSTRATIVE PATHS` is in all 5 FITP shapes at all 3 stages. The uneven
base is **ROF** (Template B has no midpoint/pre-merge paths; A self-graded weaker, C PROVISIONAL).

**The real risk is naming, not content:** ROF writes `Wrong Move 1`, FITP writes `wrong move 1`,
and a grep for either returns ZERO in the other base. Rule now in `system_prompt.md` and
`architecture.md`: match field names case-insensitively and as substrings, never exactly.

**Four separate checks I wrote produced false field gaps** — the worst reported 36 fields "missing
from FITP" that were all present as `### NAME`. `routing_audit.py` already held the only validated
reader and its own docstring already recorded this failure; it is now importable behind a
`__main__` guard. See [[feedback-grep-dont-parse]].

## THE CORPUS DEFECTS FOUND

- **Descriptions have drifted from their own scripts.** 18 fields describing a whole shape cite
  under half its scripts; 5 cite a script from a different shape. FITP T3's beat-1 field cites
  beat 5 **in its own sentence**.
- **`MERGE POINT SCOPE` exists in neither base** though `base_scene_map.md` requires it —
  correctness gap.
- **`HOW THE TOOL EXPLAINS THIS TO THE WRITER` exists in neither base** though the 5b3 workflow
  specified it. Every writer-facing explanation is improvised at run time.
- **The failure library points at a FITP-T1 that does not exist** ("Dungeon Suffering"); T2 and T4
  names match exactly. Two attributions stranded.

## DATA REALITY — corrected by Abhi, twice

**210 scripts were READ from Drive and never beat-extracted** (108 ROF, 102 FITP). Not "never
fetched" — all carry a detected base and merge point; their own status says *"N/A — Beat table
pending"*. Only 5 are in `script_cache/`. **128 beat tables is the complete set; there are no
others anywhere** (checked: the 23 other files holding beat data are workflow copies, zero extras;
every "Done" row has a beat table and every "Pending" row does not — zero mismatches).

CPI bands are clean in both bases, so classification by CPI is reliable: ROF winners $3.31–5.99 vs
losers $7.19–14.44; FITP winners $3.94–5.96 vs losers $7.00–12.16. Of the 210: **only 12 are
winner-CPI** (3 ROF, 9 FITP), 137 are losers, and **61 fall in the gap between the bands** —
neither winner nor loser, 45 of them at Medium+ spend, and nothing in the tool accounts for them.

Related: [[session-state-2026-08-21b]], [[feedback-explain-in-plain-language]],
[[feedback-grep-dont-parse]], [[feedback-measure-before-concluding]],
[[feedback-verify-before-claiming]], [[feedback-discuss-one-at-a-time]],
[[user-background-tool-build]], [[reference-git-status-hangs]]
