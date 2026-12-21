---
name: session-state-2026-12-21
description: Show builder opened to the team (browser route tested), /update-show built and reworked, company-wide move waiting on IT; PS is next.
metadata:
  type: project
---

# Session state — 2026-12-21

## What was done
- **The team can build a show from the browser.** `/build-show` runs at claude.ai/code on the TAB-Project GitHub repo (github.com/abhiwadhwa-dotcom/TAB-Project, now level with this machine). A show's three files come from one Google Drive folder; Word files convert with `pipeline/beat_evaluator/tools/docx_to_txt.py`; a website session saves only to its own `claude/...` branch, and the build reports that name. Ask in a plain sentence — the `/` opens the site's skills menu.
- **Trial run on the website** (`lunartrial`, Lunar's files): passed the first stop; promo sort identical to Lunar's (12 winners / 6 near-misses / 38 losers / 5 too little). Trial branch deleted. A build uses much of a person's Claude allowance.
- **Team guide** `ONBOARDING.md` (setup, gather, build, load the Projects, send back, update). CLAUDE.md step 1b sends build/update sessions straight to it. Two machine-specific paths in the pipeline fixed.
- **`/update-show`** (`pipeline/beat_evaluator/UPDATE.md`, `.claude/commands/update-show.md`), reworked on Abhi's direction: new scripts read blind in mixed batches as the build does; routing and writing rules re-tested (`briefs/rules_update.md`); each shape re-learned from old + new winners (`briefs/shape_update.md`); new shapes as in the build; fault test re-run; additions AND subtractions by the evidence rules, no owner stop; a fresh verifier (`briefs/update_verify.md`) confirms every subtraction from the scripts against a copy of the files from before, and that the files agree with themselves — undoes what it cannot confirm, repeats until clean; the tool's blind verdict is the final check only. LESSONS 36. `tools/diff_intake.py` tested on two known answers; `near_copies.py` gained `--out`. **The whole update has NOT run on real new results.**

## Waiting
- **Company-wide move — Abhi is meeting IT.** Needs: a private repo under a Pocket FM GitHub organisation; Claude's GitHub app on it; GitHub connector + Claude Code on the web + Drive/Sheets connectors switched on in Pocket FM's Claude settings; 2–3 people who accept changes, main copy locked; teammates' access. When the repo exists: move a clean copy (pipeline, library, BOAD and Lunar files — no TAB diagnostic history, no personal notes), and change the guide's four mentions of Abhi to the people IT names.
- The Beat Evaluator's no-shape route gaps (from 2026-12-20b) — still open, Abhi's call.

## Company copy
`~/Desktop/show-tools.zip` (511 files, no inputs) handed to Abhi for IT: a snapshot of today. Once the company repo exists it becomes the place to work; anything changed here after 2026-12-21 must be carried over.

## Next session — first thing
**PS (the ad text before the opening).** Today the tool sets a submitted PS aside (`LESSONS.md` 21: "PS learning and PS writing are a later step"); it neither judges nor writes PS. Abhi wants it built next. BOAD already has an `08_ps_patterns.md`; TAB had PS work (12 PS patterns + 5 PS failure signatures, 2026-08-11). Start by reading those and LESSONS 21, then show Abhi a plan before building.

## Closing checks
- Beat tables 136 files vs 128 Done in inventory: the 8 extra (ARSHITA01, SHLOK01–05, TESTREBUILD, TESTSUB01) are writer test submissions from September, known. No Done script lacks a table.
- Inventory: 284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 16 Done — pair rows.
