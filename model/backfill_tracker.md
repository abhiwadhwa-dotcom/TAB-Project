# TAB — Backfill Tracker

**Purpose:** Tracks which scripts need incremental backfill for new status.csv columns
and new sub-lens levers added on 2026-07-15. Use this during family synthesis passes
to ensure no backfill item gets missed.

**Approach:** Incremental. Fill from wiki files during family synthesis passes.
Do NOT re-read raw scripts for backfill unless the wiki file lacks the information
(wiki files were written from full script reads and contain the necessary information
in prose form).

---

## New status.csv Columns (added 2026-07-15)

Three new columns added to all rows:

| Column | Values | Source for backfill |
|---|---|---|
| `suffering_type` | escalating / repetitive / absent / to_extract | L7 section of wiki file |
| `damon_appearance_timing` | early (<20%) / mid (20–40%) / late (>40%) / absent / to_extract | L7/L8 section of wiki file |
| `q1_architecture_verdict` | viable / base_mismatch / insufficient_data / terminal / to_extract | L11 section of wiki file |

All scripts currently at `coding_status = lens_complete_verified` have these columns
set to `to_extract`. Fill during synthesis passes.

Scripts at `coding_status = not_started` leave these columns blank.

---

## New Sub-Lens Levers (added 2026-07-15)

Three new levers added to the lens framework that require backfill from existing wiki files:

| Lever | Lens | Extraction instruction |
|---|---|---|
| L2-F — Q1-to-total word count proportion | Lens 2 | Check wiki for word count mentions OR use raw CSV (Word Count column) + estimate Q1 proportion from merge anchor description in wiki |
| L6-I — Narration-to-dialogue ratio | Lens 6 | Read wiki L6 section; look for mentions of dialogue-heavy, narration-heavy, expository dialogue. If not explicitly stated, mark as "not_extracted" |
| L7-G — First Damon-Talia interaction quality | Lens 7 | Read wiki L7 section; look for description of first direct interaction. Classify as: charged / cold / warm / distant / not_extracted |

These are NOT added as new status.csv columns (too granular). They are added as notes
within the relevant wiki file sections when extracted during synthesis. Format:
`L7-G: [warm / cold / charged / distant] — [one-line description of the interaction]`

---

## Backfill Status by Family

Fill this table as synthesis passes are completed.

| Q1 Family | Coded scripts | Synthesis done | suffering_type | damon_appearance_timing | q1_architecture_verdict | New levers extracted |
|---|---|---|---|---|---|---|
| Cinderluna | TBD | NO | to_extract | to_extract | to_extract | NO |
| Diadom | TBD | NO | to_extract | to_extract | to_extract | NO |
| Pack_Trial | TBD | NO | to_extract | to_extract | to_extract | NO |
| Fate_Never_Forgets | TBD | NO | to_extract | to_extract | to_extract | NO |
| Wolfering_Heights | TBD | NO | to_extract | to_extract | to_extract | NO |
| CBF | TBD | NO | to_extract | to_extract | to_extract | NO |
| Buried_Alive | TBD | NO | to_extract | to_extract | to_extract | NO |
| Damons_Dream | TBD | NO | to_extract | to_extract | to_extract | NO |
| Puberty | TBD | NO | to_extract | to_extract | to_extract | NO |
| Magic_Mirror | TBD | NO | to_extract | to_extract | to_extract | NO |
| Broken_Necklace | TBD | NO | to_extract | to_extract | to_extract | NO |
| All other families | TBD | NO | to_extract | to_extract | to_extract | NO |

Update this table as each family's synthesis pass is completed.

---

## A0 Winners — Backfill Status

A0 winners may or may not have wiki files (some were coded in earlier sessions with
different format). Check each before assuming wiki is available.

| Script | Has wiki file | suffering_type filled | damon_timing filled | q1_arch_verdict filled |
|---|---|---|---|---|
| (all 21 A0 winners) | check | to_extract | to_extract | to_extract |

Run: `ls wiki/RCPI*.md` to confirm which wiki files exist. For A0 winners without wiki
files, backfill from `model/synthesis.md` or flag for re-coding at next session.

---

## Backfill Execution Instructions

For each family synthesis pass:

1. Query status.csv for all scripts in the family with `coding_status = lens_complete_verified`
2. For each script, open `wiki/<SCRIPT_CODE>.md`
3. Read the L7 section → extract `suffering_type` and `damon_appearance_timing`
4. Read the L11 section → extract `q1_architecture_verdict`
5. Update status.csv row for that script
6. Read L2 section → note Q1 proportion if mentioned; add L2-F note to wiki if extractable
7. Read L6 section → classify dialogue ratio; add L6-I note to wiki if extractable
8. Read L7 section → classify first Damon interaction; add L7-G note to wiki if extractable
9. Update backfill_tracker.md table for that family (mark synthesis done)
10. Commit: `docs: backfill [family name] — new columns + sub-lens extraction`

---

## Priority Order for Synthesis Passes

Based on family size and strategic value:

1. **Wolfering Heights** — confirmed not holdout; code fully first if not done
2. **Diadom** — confirmed not holdout; code fully first if not done
3. **Cinderluna** — largest A4 family; highest evidence value
4. **Pack_Trial** — strong family with A0 winners and A4 losers; best natural experiment
5. **Fate_Never_Forgets** — has A0 winners; good for Q1 architecture validation
6. All other families by size (largest first)

---

## era_tag Backfill (separate item)

244 scripts had era_tag populated in the session of 2026-07-15 but this was NOT committed.
Status: **UNCOMMITTED — needs commit before starting any other work in next session.**

Commit command:
```
git add data/status.csv
git commit -m "data: populate era_tag for 244 scripts from earliest ad creation date"
```
