# CHANGELOG

This file tracks every decision about the model version, validation gates,
and what stage the project is in. Read this before starting any session.

---

## Current stage: PHASE 0 — Infrastructure migration

- [ ] All 252 scripts loaded into status.csv — DONE (this file's initial commit)
- [ ] 18 "claimed complete, needs verification" scripts re-checked against
      actual script bodies (not just the synthesis doc) — NOT STARTED
- [ ] Remaining A0 scripts (16 of 21) properly lens-coded in status.csv — NOT STARTED
- [ ] Locked holdout set carved out (do not touch for fitting/tuning) — NOT STARTED

## Model versions

### rubric_v1.0 — STATUS: DRAFT, NOT YET VALIDATED
- Source: four-lever model derived from 21 A0 winners only (see model/rubric_v1.0.md)
- Known issue: failed to separate winners from losers when tested against
  72 A4 scripts in the prior session (median A4 scripts matched all 4
  winning lever settings)
- Gate to promote to "validated": tools/rework_diagnostic must show
  meaningfully-better-than-baseline separation on a LOCKED HOLDOUT set
  that was not used for fitting

## Decisions log

**[DATE TBD]** — Migrated project from Claude.ai chat to Claude Code +
git-tracked repo. Reason: chat produced two contradictory claims about
how many of the 21 A0 scripts were fully lens-coded (5 vs. 21). status.csv
is now the single source of truth going forward.

**[DATE TBD]** — Decision made to train the first full model pass on all
252 available scripts (not just the 93-script A0+A4 subset), to get a
statistically sounder, non-cherry-picked evidence base from the start.

**[2026-07-08]** — Resolved the 259-vs-252 script-count discrepancy. The raw
`raw/TAB_Phase2_259_Scripts__Scripts.csv` file contains 259 data rows but only
252 unique Script Codes — 7 codes appear twice (RCPI1795, RCPI1852, RCPI2157,
RCPI4192, RCPI4982, RCPI6003, RCPI6087), i.e. 7 duplicate rows. status.csv
intentionally uses the deduplicated 252 as the working set. This is expected,
NOT a data error. Verified by CSV parse (unique Script Code count) at migration
time.

**[2026-07-08]** — SECOND data point suggesting the four-lever model may need
revisiting (see wiki/RCPI3256.md). Context: the model's first known weakness is
that it is UNRELIABLE AT FLAGGING FAILURES — when tested against 72 A4 failures
in a prior session, median A4 scripts already matched all four winning lever
settings (recorded in the rubric_v1.0 "Known issue" above). RCPI3256 adds a
DIFFERENT and arguably more damaging weakness: the four levers may not be
jointly NECESSARY FOR WINS either. RCPI3256 is an A0 that MISSES two of the four
levers — A (POV anchor drifts to Damon-dominant) and C (irony reads comfort, not
dread) — yet still posts a raw CPI of $4.41, ranking #4 of 21 A0 scripts. So a
script can fail two of the four "winning" levers and still be near-best on the
north-star metric. Taken together: the model is now suspect in BOTH directions —
losers can look like winners on the levers (A4 finding), AND winners can miss
levers and still win (RCPI3256). This does NOT change the current verification
work (keep coding the 18 disputed A0s straight, unbiased-read-first). It is
logged here so that, by the time all 18 are coded and we are deciding whether to
trust tools/rework_diagnostic (Tool 4) on this model, this counter-evidence is
visible and not lost. Do not promote rubric_v1.0 to "validated" without
explicitly reconciling both weaknesses against a locked holdout set.
