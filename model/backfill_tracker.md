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
| Cinderluna | 15 | 10 | DONE 2026-07-22 | complete | YES — 3 discriminators: D wrong (RCPI5125), C wrong (RCPI5344), execution_diffuse (RCPI4414/4028 pair) |
| Pack_Trial | 15 | 8 | DONE 2026-07-22 | complete | YES — terminal confirmed (3 distinct Q1 concepts, 0 wins on 2 bases). L10 natural experiment: RCPI4907 (Damon-sensory PS) vs RCPI4929 (comfort PS, same body) — 25.6% CPI gap, PS variant matters but doesn't rescue. |
| Oracle | 11 | 5 | DONE 2026-07-22 | complete | YES — terminal confirmed (3 distinct Q1 concepts: serpent-oracle/villain-origin/seer-ritual, 0 wins on 2 bases). Key finding: dominant failure is RETENTION (V_Comp/OCC fail), not just conversion. Repetitive suffering arc = completion dropout. |
| Broken_Prophecy | 11 | 6 | DONE 2026-07-23 | complete | YES — NOT terminal. Dual-thread oracle Q1 viable on fitp (RCPI4272 A0 $4.86 wins). RCPI3213 archetype_vs_cpi_inversion (CPI $4.91, 1.010× winner, SCALE-WATCH). 2 scripts with all-levers-winning + CTRxCTI FAIL (RCPI3798, RCPI4173) = concept-level ceiling. Within-fitp discriminator: model-unexplained (execution quality, opening device, beat density candidate). |
| Damon's Attic | 8 | 3 | DONE 2026-07-17 | complete | YES — discriminator identified: narration-person stability |
| Diadom | 7 | 4 | DONE 2026-07-23 | complete | YES — viable on extended_rof (RCPI6390 A0 $4.91). Cleanest natural experiment: RCPI6390 vs RCPI6129 (77% para-identical, identical levers, split ONLY on CTRxCTI). Discriminator: inserted episode (dream+whipping) delays mate-payoff. L7-H upgraded to Suggestive (N=2 concepts). fitp = base_mismatch confirmed. |
| Broken Necklace | 8 | 5 | DONE 2026-07-23 | complete | YES — viable on rof (3 A0 winners $4.41–$4.90). RCPI3194 archetype_vs_cpi_inversion (A4 archetype but BEST CPI $4.63 in family). ALL 4 coded rof scripts have IDENTICAL levers (damon_dominant/yes/comfort/tension_injection) — 4-lever model cannot discriminate. Execution-quality discriminator (Damon detours, rival count). RCPI4952 fitp base_mismatch confirmed ($6.40, 37% worse). |
| Magic Mirror | 6 | 3 | DONE 2026-07-23 | complete | YES — viable on fitp (RCPI3931 A0 $4.52). RCPI3963 (A0 archetype, SCALE-WATCH): within-family gap vs near-identical winner is UNEXPLAINED (same levers, completion 0.79× vs 1.17×, not audience variance). RCPI4013 (A4 SCALE-WATCH): C=comfort + 52-min length → completion failure, C confounded. |
| cinderella_attic_wolfless | 9 | 3 | DONE 2026-07-23 | complete | YES — heterogeneous family, NOT terminal. 3 distinct failure modes: RCPI4561 lever-D-explained (fixable); RCPI4641 model-unexplained / L11-D (all levers winning, CTRxCTI FAIL) → L11-D upgraded to Suggestive (N=3 families); RCPI5782 lever-D wrong (war-freeze on extended_rof) + A=split_pov. |
| MTVA | 4 | 3 | DONE 2026-07-17 | complete | YES — base_id incorrect for 2/3 scripts; verdict changed to insufficient_data |
| Wolfering Heights | 3 | 3 | DONE 2026-07-17 | complete | YES — ⚠ TEST holdout; findings not used for tuning |
| Crystal_Wolf | 6 | 2 | not yet | pending | NO |
| Rogue_Witch | 2 | 2 | not yet (need 1 more) | pending | NO |
| Second_Chance_Luna | 2 | 2 | not yet (need 1 more) | pending | NO |
| Tropes_with_Talia | 2 | 2 | not yet — excluded (short asset + base mismatch) | n/a | NO |
| CBF | 2 | 1 | not yet | pending | NO |
| Damon's Dream | 2 | 1 | not yet | pending | NO |
| Talia_Exile | 2 | 1 | not yet | pending | NO |
| BTS | 1 | 1 | not yet (need 2 more) | pending | NO |
| Matchmaker | 1 | 1 | not yet (need 2 more) | pending | NO |
| Ring_on_Fire | 1 | 1 | not yet (need 2 more) | pending | NO |
| Marcy_POV | 5 | 0 | not yet | code first | NO |
| Puberty | 2 | 0 | not yet | code first | NO |
| Cassendra's Prophecy | 2 | 0 | not yet | pending | NO |
| Fate Never Forgets | 1 | 0 | not yet | pending | NO |
| Wine Draught | 1 | 0 | not yet | pending | NO |
| WELL | 1 | 0 | not yet | pending | NO |
| Magician | 1 | 0 | not yet | pending | NO |
| Release the Rogue | 1 | 0 | not yet | pending | NO |
| TAB_TheLycrarianMerge | 1 | 0 | not yet | pending | NO |
| Waterfall Short Promo Merge | 1 | 0 | not yet | pending | NO |
| Damon_Wolf_Vision | 1 | 0 | not yet | pending | NO |

---

## Priority Order for Synthesis Passes

**Phase 1 — COMPLETE (2026-07-17):**
- ~~**Wolfering Heights** — DONE. Discriminator: narration-person (TEST holdout — no tuning)~~
- ~~**MTVA** — DONE. Base_id incorrect for 2/3 scripts; verdict: insufficient_data~~
- ~~**Damon's Attic** — DONE. Discriminator: narration-person stability (Medium-conf confirmed)~~

**Phase 2 — In progress:**
- ~~**Cinderluna** — DONE 2026-07-22. Discriminators: D wrong (RCPI5125), C wrong (RCPI5344), execution_diffuse (RCPI4414/4028). 5 not_started A4s remain (all Low-conf, deprioritized).~~

**Phase 2 — Next:**
1. ~~**Pack_Trial** — DONE 2026-07-22. Terminal confirmed, 3 distinct Q1 concepts. L10 natural experiment documented.~~
2. ~~**Oracle** — DONE 2026-07-22. Terminal confirmed, 3 distinct Q1 concepts. Retention failure dominant.~~
4. ~~**Broken_Prophecy** — DONE 2026-07-23. NOT terminal. Dual-thread oracle Q1 viable on fitp; archetype_vs_cpi_inversion for RCPI3213. Concept-level ceiling pattern in 2nd family.~~
5. ~~**Magic Mirror** — DONE 2026-07-23. Viable. RCPI3963 completion gap unexplained; RCPI4013 C=comfort + length-driven.~~
6. ~~**Broken Necklace** — DONE 2026-07-23. Viable on rof (3 A0 winners). RCPI3194 archetype_vs_cpi_inversion. ALL levers identical across family — 4-lever model cannot discriminate. Execution-quality discriminator (detours, rival count). fitp = base_mismatch.~~
7. ~~**Diadom** — DONE 2026-07-23. Discriminator: sub-lever episode insertion delays mate-payoff. L7-H upgraded to Suggestive. fitp = base_mismatch.~~
8. ~~**cinderella_attic_wolfless** — DONE 2026-07-23. NOT terminal. Heterogeneous family (3 distinct failure modes). L11-D upgraded to Suggestive.~~
9. All other families by coded count

---

## Synthesis Pass Execution Checklist

When running a synthesis pass for a family, complete ALL of these (SKILL.md Step 11):

- [ ] 11-A: Backfill status.csv (suffering_type, damon_timing, q1_arch_verdict, l4_break_point)
- [ ] 11-B: Update q1_architecture_map.md (counts, verdict, discriminator notes)
- [ ] 11-C: Update lens_levers.md (confidence levels, challenger notes)
- [ ] 11-D: Refresh ps_gallery.md (run extraction script from git history commit 74caadb)
- [ ] 11-E: Update this backfill_tracker.md (mark family synthesis done)
- [ ] 11-F: Report: levers confirmed/contradicted, within-family discriminator, L11 verdict change
- [ ] 11-G: Update model/synthesis.md (§1 corpus snapshot, §3 loser taxonomy, §4 base CPI table, §9, §10) — MANDATORY LAST STEP; commit: `docs: synthesis — recount after [family] synthesis`

---

## No Family / Standalone Scripts

**Status as of 2026-07-15: ALL 14 previously-standalone scripts have been assigned
to families.** The standalone table is now empty. Zero A0 winners remain without
a q1_family.

The rule remains active for any future scripts found with blank q1_family:
- Do NOT skip — read and backfill individually
- Run LAST after all family synthesis passes
- Commit format: `data: backfill standalone [SCRIPT_CODE] — suffering/damon/q1_arch/l4_break`

**Families created from former standalones (2026-07-15):**
BTS, Matchmaker, Ring_on_Fire, Rogue_Witch, Second_Chance_Luna, Tropes_with_Talia

**Families updated from former standalones (2026-07-15):**
Broken Necklace (+RCPI3256), Broken_Prophecy (+RCPI4272), Damon's Dream (+RCPI5956),
Wolfering Heights (+RCPI4064 — synthesis checkpoint triggered)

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
