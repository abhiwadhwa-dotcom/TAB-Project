# TAB — Backfill Tracker

**Purpose:** Tracks which scripts need incremental backfill for new status.csv columns
and new sub-lens levers added on 2026-07-15. Use this during family synthesis passes
to ensure no backfill item gets missed. Updated automatically per SKILL.md Step 11-E.

**Approach:** Incremental. Fill from wiki files during family synthesis passes.
Do NOT re-read raw scripts for backfill unless the wiki file lacks the information.

---

## New status.csv Columns (added 2026-07-15)

Four new columns added to all coded rows:

| Column | Values | Where to extract for backfill |
|---|---|---|
| `suffering_type` | escalating / repetitive / absent / to_extract | L7 section of wiki → L7-B |
| `damon_appearance_timing` | early / mid / late / absent / to_extract | L7 section of wiki → L7-C |
| `q1_architecture_verdict` | viable / base_mismatch / insufficient_data / terminal / to_extract | L11 section of wiki → L11-C |
| `l4_break_point` | ps / q1 / cliffhanger / none / to_extract | L4 section of wiki → break point field |

All 72 scripts with `coding_status = lens_complete_verified` have these columns set to
`to_extract`. Fill during synthesis passes using SKILL.md Step 11-A.

**New scripts coded from 2026-07-15 onward:** These MUST be filled at coding time
per SKILL.md Step 10 — do NOT leave them as `to_extract`.

---

## New Sub-Lens Levers (added 2026-07-15)

Three new levers requiring extraction from existing wiki files:

| Lever | Lens | Extraction instruction | Stored in |
|---|---|---|---|
| L2-F — Q1-to-total proportion | Lens 2 | L2 wiki section; estimate from word count if available | wiki note + lens_levers.md |
| L6-I — Narration-to-dialogue ratio | Lens 6 | L6 wiki section; classify narration-heavy/dialogue-heavy | wiki note + lens_levers.md |
| L7-G — First Damon-Talia interaction | Lens 7 | L7 wiki section; classify charged/cold/warm/distant | wiki note + lens_levers.md |

These do NOT get new status.csv columns. Add as labeled notes in the relevant wiki
section: e.g. `- **L7-G (first interaction):** warm — Damon immediately comforts Talia`.

---

## Backfill Status by Family (as of 2026-07-15)

Families with 3+ coded members have OVERDUE synthesis checkpoints. Run synthesis
passes in priority order (see below). After each pass, update this table.

| Q1 Family | Total scripts | Coded | Synthesis checkpoint | Status | Backfill done |
|---|---|---|---|---|---|
| Cinderluna | 19 | 14 | OVERDUE | pending | NO |
| Pack_Trial | 15 | 8 | OVERDUE | pending | NO |
| Oracle | 11 | 5 | OVERDUE | pending | NO |
| Broken_Prophecy | 10 | 5 | OVERDUE | pending | NO |
| Damon's Attic | 8 | 3 | OVERDUE | pending | NO |
| Diadom | 7 | 4 | OVERDUE | pending | NO |
| Broken Necklace | 7 | 4 | OVERDUE | pending | NO |
| Magic Mirror | 6 | 3 | OVERDUE | pending | NO |
| cinderella_attic_wolfless | 9 | 3 | OVERDUE | pending | NO |
| MTVA | 4 | 3 | OVERDUE | pending | NO |
| Crystal_Wolf | 6 | 2 | not yet | pending | NO |
| CBF | 2 | 1 | not yet | pending | NO |
| Wolfering Heights | 2 | 2 | not yet | code first | NO |
| Marcy_POV | 5 | 0 | not yet | code first | NO |
| Puberty | 2 | 0 | not yet | code first | NO |
| Damon's Dream | 1 | 0 | not yet | code first | NO |
| Fate Never Forgets | 1 | 0 | not yet | code first | NO |
| Talia_Exile | 2 | 1 | not yet | pending | NO |
| Wine Draught | 1 | 0 | not yet | pending | NO |
| WELL | 1 | 0 | not yet | pending | NO |
| Magician | 1 | 0 | not yet | pending | NO |
| Release the Rogue | 1 | 0 | not yet | pending | NO |
| Cassendra's Prophecy | 2 | 0 | not yet | pending | NO |
| TAB_TheLycrarianMerge | 1 | 0 | not yet | pending | NO |

---

## Priority Order for Synthesis Passes

1. **Wolfering Heights** — code fully first (confirmed not holdout), then synthesize
2. **Diadom** — code fully first (confirmed not holdout), then synthesize
3. **Cinderluna** — 14 coded, 2 A0 winners vs 10 A4 losers on same base — highest evidence value
4. **Pack_Trial** — 8 coded, terminal candidate (0 wins on 2 bases) — confirm terminal verdict
5. **Oracle** — 5 coded, terminal candidate (0 wins on 2 bases) — confirm terminal verdict
6. **Magic Mirror** — 3 coded, 2 A0 winners + 4 A4 losers on fitp — natural experiment
7. **Broken Necklace** — 4 coded, 2 A0 winners on rof + 2 A4 on fitp — base mismatch test
8. **Damon's Attic** — 3 coded, 1 A0 winner on extended_rof — validate base match finding
9. **Broken_Prophecy** — 5 coded, all A4, terminal candidate — confirm
10. **cinderella_attic_wolfless** — 3 coded, all A4 — terminal or base mismatch
11. All other families by coded count

---

## Synthesis Pass Execution Checklist

When running a synthesis pass for a family, complete ALL of these (SKILL.md Step 11):

- [ ] 11-A: Backfill status.csv (suffering_type, damon_timing, q1_arch_verdict, l4_break_point)
- [ ] 11-B: Update q1_architecture_map.md (counts, verdict, discriminator notes)
- [ ] 11-C: Update lens_levers.md (confidence levels, challenger notes)
- [ ] 11-D: Refresh ps_gallery.md (run extraction script from git history commit 74caadb)
- [ ] 11-E: Update this backfill_tracker.md (mark family synthesis done)
- [ ] Report: levers confirmed/contradicted, within-family discriminator, L11 verdict change

---

## No Family / Standalone Scripts

Scripts with `q1_family` blank or `not_applicable` have no synthesis pass to trigger their
backfill. They are read and evaluated **individually** — one script at a time, extracting the
four new columns from their wiki file. This runs **LAST**, after all family synthesis passes
complete.

**Rule:** Do NOT skip these scripts. Do NOT batch them into family synthesis. Read each wiki
file → extract → update status.csv individually → commit.

**Commit format:** `data: backfill standalone [SCRIPT_CODE] — suffering/damon/q1_arch/l4_break`

| Script Code | Archetype | Base | Confidence | CPI | suffering_type | damon_appearance_timing | q1_architecture_verdict | l4_break_point |
|---|---|---|---|---|---|---|---|---|
| RCPI2325 | A0 | extended_rof | Medium | $3.87 | to_extract | to_extract | to_extract | to_extract |
| RCPI4064 | A0 | fitp | Medium | $4.16 | to_extract | to_extract | to_extract | to_extract |
| RCPI3249 | A0 | fitp | Medium | $4.23 | to_extract | to_extract | to_extract | to_extract |
| RCPI3256 | A0 | rof | Medium | $4.41 | to_extract | to_extract | to_extract | to_extract |
| RCPI4869 | A0 | fitp | Medium | $4.49 | to_extract | to_extract | to_extract | to_extract |
| RCPI2574 | A0 | rof | Medium | $4.86 | to_extract | to_extract | to_extract | to_extract |
| RCPI4272 | A0 | fitp | Medium | $4.86 | to_extract | to_extract | to_extract | to_extract |
| RCPI5956 | A0 | extended_rof | Medium | $5.74 | to_extract | to_extract | to_extract | to_extract |
| RCPI4342 | A0 | none_q1_short | Medium | $6.09 | to_extract | to_extract | to_extract | to_extract |
| RCPI2146 | A0 | fitp | Medium | $6.60 | to_extract | to_extract | to_extract | to_extract |
| RCPI6612 | A0 | extended_rof | Medium | $6.66 | to_extract | to_extract | to_extract | to_extract |
| RCPI6436 | A0 | extended_rof | Low | $7.44 | to_extract | to_extract | to_extract | to_extract |
| RCPI1737 | A0 | none_q1_short | Medium | $7.99 | to_extract | to_extract | to_extract | to_extract |
| RCPI1624 | A3 | extended_rof | Medium | $7.57 | to_extract | to_extract | to_extract | to_extract |

**Total standalone scripts:** 14 (13 A0 + 1 A3)

**Note on RCPI6436:** Low confidence — backfill still runs (the columns are factual text
findings, not metric verdicts), but `q1_architecture_verdict` must be noted as
`insufficient_data` regardless of CPI.

**Priority within standalones:** A0 winners first (RCPI2325 → RCPI6612), then A3 (RCPI1624),
then Low-confidence A0 (RCPI6436) last.

---

## era_tag Backfill

244 scripts had era_tag populated in the session of 2026-07-15 and this WAS committed
(included in commit 74caadb alongside the other status.csv changes).
**Status: COMPLETE — no further action needed.**

---

## A0 Winners — Wiki File Coverage

All 21 A0 winners have been coded. Check wiki/ directory for their files:
```bash
cd /Users/abhiwadhwa/Documents/TAB-Project && ls wiki/ | wc -l
# Should show 72 (all coded scripts have wiki files)
```

For A0 winners without sub-lens coded wiki format (all pre-2026-07-15):
backfill values extracted during family synthesis passes per 11-A above.
