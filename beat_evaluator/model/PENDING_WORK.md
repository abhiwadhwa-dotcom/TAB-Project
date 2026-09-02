# Pending Work — built but NOT yet in the source files

**Updated 2026-08-19.** Delete an entry only when it has been applied and committed. An item that was deliberately abandoned is marked CLOSED with its reason — never deleted silently, so a future session does not reopen it.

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

### Two designed fields exist in neither base (found 2026-09-02)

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
