# Pending Work — built but NOT yet in the source files

> **SCOPE — read this first (2026-09-10).** This list tracks the **split-file architecture**
> (`model/knowledge_base/`, 16 files, `tool/system_prompt.md`). That is **no longer the live tool.**
> The live configuration is `tool/restore_2026_08_13/` — three unsplit knowledge files and
> `system_prompt_restructured.md` — locked 2026-09-10 and confirmed giving good results. Its own open
> list is in `tool/restore_2026_08_13/README.md`. Two items below are specifically inapplicable to the
> live tool: **the per-beat curve** was designed to replace boundary grading, which is the live tool's
> working method; and **the boundary-grading contradiction** does not exist in the live prompt. Nothing
> here is abandoned — it is the pending list for an architecture that is currently on the shelf.

**Updated 2026-09-02.** Delete an entry only when it has been applied and committed. An item that was deliberately abandoned is marked CLOSED with its reason — never deleted silently, so a future session does not reopen it.

---

## ✅ ALL PRIOR ITEMS APPLIED (commit 2d35d40)

Everything that sat here has been folded into the knowledge base:

1. **FITP-pre-A diagnostic test** — applied. All ten merge points now have section 8. Both known limitations recorded in-file (Signal 1 as unconditional fail derives from the one wrong-arrival type with no attributed script; a fourth grounded check excluded because it belongs to merge-point selection).
2. **ROF pre-merge ILLUSTRATIVE PATHS** — applied to six templates, honestly graded in-file. E/F/G equivalent, D partial, A weaker, **C marked PROVISIONAL and explicitly not equivalent**.
3. **comfort_irony** — marked DISPROVEN on ROF, must not produce a ROF verdict.
4. **pure_victimhood** — relabelled theoretical → PROVISIONAL (N=1).
5. **The keyword routing test** — retired, replaced with the semantic test. It cleared 100% of ROF scripts and could never fire.
6. **Beat table schemas** — normalised; all 128 files now read through `beats`. 28 code fields cleaned, 2 base fields filled.
7. **Seven base-beat citations** — flagged inline, arguments preserved.

---

## STILL OPEN

### THE PROMPT STILL INSTRUCTS BOUNDARY GRADING — contradiction, deliberately NOT yet fixed

The retired boundary *rules* are now gone from every file the tool reads — both live spec files and
all 16 knowledge-base files are clean. **But `tool/system_prompt.md` still instructs the tool to
grade at boundaries**, at lines 192, 201, 209, 476 and 619: *"Opening Exit and Midpoint Exit both
channels are per-template"*, *"Fourteen gates, not eight"*, *"any required state ... at the merge or
at a stage boundary"*.

That contradicts the trajectory lock, and the contradiction is **left standing on purpose.**

**Why not fixed now:** the trajectory measurement is specified and NOT BUILT. Stripping the boundary
instructions today would remove the only working evaluation the tool has and replace it with
nothing. A half-migrated prompt is worse than a consistent old one.

**The order this must happen in:**
1. Derive what a healthy curve looks like, from the 62 winners against the 66 losers.
2. Build the per-beat verdict apparatus and its count guard.
3. **Only then** rewrite `system_prompt.md`'s evaluation section — replacing the fourteen boundary
   gates with the per-beat read in one edit, not in stages.

**Do not run the tool expecting trajectory output before step 3.** Until that edit lands the tool
grades at boundaries, exactly as it did before, and the lock describes the destination rather than
the current behaviour.

### THE ONE THING LEFT — the per-beat curve. Everything else on this list is closed or repaired.

**Specified, not built.** `architecture.md` and `tool_spec.md` instruct it and `system_prompt.md`
routes to it: one recorded verdict per submitted beat — listener direction (rising · holding ·
falling), character register (widening · holding · narrowing), turn (yes/no) — and a run with fewer
verdicts than beats is rejected. **Nothing produces any of that.** No code, and no reference for what
a healthy curve looks like.

**Two jobs, in this order:**
1. **Derive the healthy curve** from the 62 winners against the 66 losers. Needs no boundaries, no
   shape, no template — which is the whole point of the frame. The beat tables carry
   `listener_state` and `underlying_emotion` for all 2,621 beats, so the material is already there.
2. **Build the per-beat apparatus and its count guard**, then run the tool end to end.

**Read before starting:** the tool has never been run with any of this session's work.
`system_prompt.md` is still not in the Claude.ai Project Instructions — that has been outstanding
since before 2026-09-02 and blocks any live test.

### CLOSED BY ABHI 2026-09-04 — do not reopen

**The five held scripts stay held.** RCPI3411, JUN251355, RCPI2157 (from ROF D), RCPI1835 (from ROF C)
and RCPI3294 (from ROF F) are recorded in `unplaced_scripts.md` with their evidence. Abhi's decision:
leave them. They are not to be reassigned, grouped into a new shape, or used to prescribe. The final
pass described at the bottom of that file is **CLOSED**, not deferred.

**The failure signatures' stage labels stay as they are.** They were assigned by the retired
position rule (first third / middle third / last three beats) and some of them therefore point at
the wrong part of the arc. Abhi's decision: let it be. **Do not re-derive them.** The reason it is
acceptable: the measurement is now the per-beat curve, which names beats rather than stages, so a
stale stage label is a label the diagnosis no longer depends on.

### TRAJECTORY OVER BOUNDARIES — LOCKED 2026-09-04. Supersedes the stage-division lock below.

**The arc is measured as a curve read beat by beat, not as three states at three boundaries.** The
three stages stay as description for talking to a writer; they are no longer the measurement. Full
text, evidence and the mandatory per-beat guard are in `architecture.md` and `tool_spec.md`.

**What this closes:** the circular dependency. A curve needs no boundary, so no shape is needed and
nothing goes dark on a novel arc. Three boundary rules were tested and all three failed — the
listener-question rule gave a zero-length opening on 7 of 11 Template D scripts; a shape-free
"setup completes, motion begins" reading matched Template D's own signal on only 2 of 11; position
and proportion were already retired.

**What this makes moot:** `tool/router/stage_boundaries.py`, `fidelity.py`,
`mutation_boundaries.py`, `setup_motion_test.py` — all four were built to locate or validate a stage
boundary. Kept as the record of what was tested and why it failed; not to be built on.

**STILL OPEN under the new frame:**
- **What a healthy curve looks like** — derive it from the 62 winners against the 66 losers. This is
  the remaining analysis job and it needs no boundaries.
- **The per-beat guard is specified but NOT BUILT.** One verdict per beat (listener direction,
  character register, turn yes/no), counted, run rejected if any beat is unjudged.
- **Upstream fix depth is unknown.** The merge entries hold the richest prescriptive content in the
  corpus. If a beat-11 finding has a thinner fix than a merge finding, that is a corpus gap to
  report, never to pad.
- **The 12-shape rebuild is unaffected and still open.** Shape identification still matters for the
  labelling layer; only the boundary measurement is retired. Template D is rebuilt to 11 scripts
  with 3 removed to `unplaced_scripts.md`; its opening claim is still false for 4 of the 11 and not
  yet rewritten.

### STAGE DIVISION — LOCKED 2026-09-04. One rule, all arcs.

Abhi's decision: **the rule the winner templates were built with is the only stage-division rule**,
applied to every submitted beat plan regardless of whether the arc resembles a winner or a loser.
Full text and provenance in `architecture.md` and `tool_spec.md` at the stage-detection clause.

In short: read `listener_state` beat by beat. Opening ends where the listener moves from
neutral/observing into first question accumulation. Midpoint ends at the highest-stakes signal — the
sharpest forward-lean. Pre-merge is the final beat before the merge. **Never fixed beat numbers,
never proportions.**

**Retired at source:** the proportion rule in `5b3_phase3a_failure_sig_generation_retrospective.md`
and the position rule in `5b3_phase1_subcluster.js` L187, both now carry a DO-NOT-REUSE marker.

**STILL OPEN because of it:** the 29 failure signatures carry stage labels assigned under the retired
rule. They are **not authoritative until re-derived** under the locked rule. Any label that moves is
a finding to report, never a quiet relabel.

**ALSO CLOSED by this decision:** the boundary marker in `tool/router/stage_boundaries.py` was built
on a criterion I derived myself ("the first irreversible thing"). That criterion is **withdrawn** —
the corpus already had one and mine was the weaker. The two tests written to validate it
(`fidelity.py`, `mutation_boundaries.py`) validated the withdrawn criterion and are therefore moot
as written; the mutation-test *technique* remains worth reusing against the locked rule.

### OPEN LIST as of 2026-09-02 — in priority order, agreed with Abhi

**1. THE THREE-MOMENT CHECK IS NOT BUILT. Highest priority.** Sub-step 2A was designed to run on
every arc at all three boundaries (Opening Exit, Midpoint Exit, Merge Arrival) and to be the
complete output where no pattern matches. It cannot currently do that: `tool_spec.md` L435 finds a
stage boundary by "scanning beats sequentially and checking when the required exit states are
achieved", and those required states are per-template. **No template → the boundary cannot even be
located, let alone graded.** Four of the six upstream state gates go dark. Three sub-jobs:
   - mark the Opening→Midpoint and Midpoint→Pre-merge boundaries on all 128 beat tables, by EVENT
     (readable from `what_happens`) rather than by state, which breaks the circular dependency;
   - validate that marking against each template's own `STAGE TRANSITION SIGNAL` on the 58 scripts
     whose shape is known;
   - build the winners-vs-losers state comparison at each boundary, so a requirement exists that
     is not any one template's cell. **This is the fix for the original complaint** — same answers
     on different beats, and thin output on unfamiliar arcs.

**2. NOTHING FROM THE 12-SHAPE REBUILD IS APPLIED.** All twelve sit as proposals in
`beat_evaluator/tool/router/proposals/`. Five need only restating (ROF A, B, G · FITP T1, T3);
seven have verified splits (ROF C 2/2, D 8/4/2, E 2/3, F 2/3/1 · FITP T2 2/1, T4 2/1/1, T5 2/2).
Tier 1 text must be **written from each shape's members**, not restated — see item 5.

**3. FITP EXTRACTION — do it BEFORE writing the FITP rebuilds.** 8 winner-CPI scripts and ~16
Medium-spend losers sit among the 102 FITP scripts already read from Drive and never
beat-extracted (all 102 carry a detected base and merge point; only the beat table is missing).
Extraction changes which scripts sit under T1–T5, so writing the FITP rebuild first means writing
it twice. 210 scripts are unextracted across both bases (108 ROF, 102 FITP) — about 60% of the
corpus; only 12 of the 210 are winner-CPI, so the shape library gains little and the **failure
library gains most** (137 unextracted losers behind 14 single-script signatures).

**4. `MERGE POINT SCOPE` EXISTS IN NEITHER BASE — correctness gap, not cosmetic.** See the entry
below. A signature can fire on an arc merging where it does not apply.

**5. `WHAT BREAKS THIS TEMPLATE` IS TEMPLATE-RELATIVE, NOT OBSERVED — closed, not a defect.**
5 of 7 ROF shapes cite no script in it; the blocks describe what *would* break the mechanism.
Abhi's ruling 2026-09-02: **do not label them, they speak to the template and that is legitimate.**
Attribution hunting is CLOSED — it yielded 8 script names for a full session of effort. Codes DO go
to writers where they exist (`tool_spec.md` L139 already required this). Two real attributions
written (FITP T2, T4); ROF's are derivable from its own opening-device rule but never derived.

**6. THE TOOL HAS NEVER BEEN RUN END TO END with any of this.** `NOVEL_THRESHOLD` in
`router/route.py` is explicitly uncalibrated. `system_prompt.md` is still not in the Claude.ai
Project Instructions.

### Blocking the tool being useful

- **The current `system_prompt.md` is not in Claude.ai Project Instructions.** 766 lines. The one live run on 2026-08-19 confirmed the *previous* version had landed, so the PS "Mate" fix is live — but none of the five defect fixes from that run are (`7bba899` CPI rule + attribution guard, `0a17348` non-match/force-match guards, `ef1aa60` repetition non-rule guard, `f8e04e3` zero-finding path, `61a1153` corpus-delivered fixes). Paste the whole file.
- **The knowledge base upload needs a whole-set replace, not a top-up.** The folder holds **15 files**; several changed on 2026-08-19. `base_verbatim_extracts.md` and `ps_q1_mapping.md` were both historically outside the upload set — `ps_q1_mapping.md` holds the entire PS rubric. Replace all 15 rather than reconciling counts; the project-side count cannot be verified from the repo.
- **The reproducibility test has never been run.** Three runs of one identical submission, checked for agreement. Blocked on a saved fixture — see below.
- **No test input is saved in the repo.** The 13-beat ROF submission used on 2026-08-19 exists only in that Claude.ai conversation. A reproducibility test needs a byte-identical input across all three runs; if it is retyped or paraphrased, disagreement between runs is not attributable. Save it under `beat_evaluator/tool/test_inputs/` before running.

### The failure library points at a FITP-T1 that does not exist (found 2026-09-02)

`fitp_failures_opening.md` and `fitp_failures_premerge.md` both attribute scripts to
**"FITP-T1 (Dungeon Suffering / Pre-Hospital Endurance Arc)"**. The winner library's T1 is
**"DAMON-COMPULSION / PROPHETIC DREAM ARC"**, and the phrase "Dungeon Suffering" appears
nowhere in `fitp_winner_templates.md`. T2 and T4 names match between the files exactly; only
T1 disagrees.

So either the FITP templates were renumbered and the failure notes were never updated, or the
name was written from memory. **Two real attributions are stranded by it** — RCPI3496 and
RCPI2600, both recorded as attempting "T1". They were nearly filed under the Damon-compulsion
shape, which is a different arc entirely; the insertion was made and then reverted.

Resolve by deciding which shape those two scripts were actually attempting, then re-attributing.
Do not assume the T1 number is the link — the number is what is unreliable here.

### MERGE POINT SCOPE — CLOSED 2026-09-04, NOT A DEFECT. Do not reopen.

I flagged this as a correctness gap on 2026-09-02 and Abhi asked what was actually broken. Checked:
**nothing.** The requirement in `base_scene_map.md` is now marked superseded at source.

- **No failure entry in either base organises its content by merge point** — all six files searched,
  zero hits. The 29 signatures' authors never found the diagnosis changed with the destination.
- **They are trajectory failures.** A collapse in altitude is a collapse wherever the arc hands over.
- **Merge-dependence is already handled by the merge-targets files**, which carry one entry per
  handover scene with its own arrival requirements and are read at the merge gate. The example I used
  to argue for the field — "the listener must not arrive in grief" — is *already* scoped, inside the
  kitchen entry. It was evidence for the current architecture, not against it.
- **Where a failure's merge consequence does vary, `BASE SCOPE` already states it** (e.g. *"the
  abstract beat pattern is base-invariant. The merge failure mode differs: for ROF, the listener..."*).

The division is deliberate: failure signatures answer *how an arc goes wrong across beats* and are
base-and-stage scoped; merge targets answer *what this handover requires on arrival* and are
merge-point scoped. Adding a scope field would put one fact in two homes.

### One designed field still exists in neither base (found 2026-09-02)

Both measured at **zero occurrences across all six failure files**, ROF and FITP alike:

- **`MERGE POINT SCOPE`** — `base_scene_map.md` states the requirement outright: *"Every FITP failure signature must specify which merge point(s) it applies to in a MERGE POINT SCOPE field."* It was never written. Without it a signature can fire on an arc merging at a point the signature does not apply to, and nothing in the corpus stops it. **This is a correctness gap, not a presentation one.**
- **`HOW THE TOOL EXPLAINS THIS TO THE WRITER`** — specified in `workflows/5b3_failure_signatures.js` (*"2-3 sentences: plain language, no jargon"*) and absent from every entry. This is the field that was meant to hold the writer-facing wording, so every explanation is currently improvised at run time.

Neither is a ROF/FITP asymmetry. Field parity between the bases is complete — see `architecture.md`.

### Not blocking, low priority

- **17 beat tables contain base-script content.** Harmless to the current analysis (which mostly does not cite those beats) but will mislead any FUTURE analysis built on them. `data/merge_truth_rof.json` names the exact beats per script.
- **`RCPI1865`'s Drive document carries an internal code of `RCPI1462`.** Inventory link or doc title is wrong. Do not use that script in analysis until resolved.
- **FITP has had no merge measurement.** Same method as `merge_truth_rof.json`; the FITP base is already cached, so it is a rerun rather than new work.

### CLOSED — deliberately abandoned, do not reopen

- **~120 contradictions recorded in `KNOWN_ISSUES.md`** — CLOSED 2026-08-19. The register's reliability was measured: of a five-item sample, **one survived intact** — the rest were stale, misfiled, unresolvable, or mis-cited, and one headline finding from the same audit was withdrawn outright. It is a smoke detector, not a work list. Severity-2/3 items are abandoned. Read the reliability section at the top of `KNOWN_ISSUES.md` before treating anything in it as a task.
- **Three files never swept for contradictions** — `fitp_merge_targets.md`, `rof_merge_targets.md`, `failure_seeds.md`. CLOSED 2026-08-19, same reason — sweeps were not producing reliable findings. (Two unrelated staleness defects in `rof_merge_targets.md` were fixed directly on 2026-08-19: an orphaned PS Pattern Library heading + ToC with no content beneath it, and a pre-split note pointing at the non-uploaded `winner_templates.md`.)
