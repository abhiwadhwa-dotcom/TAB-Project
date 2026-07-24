# TAB Synthesis Pass — Mandatory Protocol

**When to invoke:** Any time Abhi brings a family for a synthesis pass — before doing
any cross-script analysis. This skill replaces the old "Step 11 (continued)" section
that was embedded in `tab-script-coding/SKILL.md`. It is a standalone workflow.

**CLAUDE.md wins** if this file ever conflicts with it.

---

## THIS SKILL HAS 7 MANDATORY STEPS: 11-A, 11-B, 11-C, 11-D, 11-E, 11-F, 11-G.

Read all 7 before starting any of them.
Do NOT declare synthesis complete until the **11-G commit is confirmed**.
The 11-G commit (`docs: synthesis — recount after [family] synthesis`) is the
completion signal for the entire synthesis pass — not the 11-E commit.

---

## Standing rule — Distinct Q1 concept counting (permanent, CLAUDE.md 2026-07-14)

Every project-level "learning" is counted by **distinct Q1 CONCEPT, never raw script count.**
A near-twin / literal-copy pair (high tail- or full-body-Jaccard) = **ONE concept.**
State findings as "confirmed across N distinct Q1 concepts." **N=1 = PROVISIONAL** regardless
of how many scripts back it. This binds all lever updates, merge_contracts, CHANGELOG tallies,
and synthesis findings produced by this pass.

---

## 11-A — Backfill status.csv for this family

For every script in the family with `coding_status = lens_complete_verified` AND any of
`suffering_type / damon_appearance_timing / q1_architecture_verdict / l4_break_point` = `to_extract`:
- Read `diagnostic/wiki/<SCRIPT_CODE>.md` → extract values from L4, L7, L11 sections
- Update status.csv rows for those scripts with the extracted values
- Commit: `data: backfill [family] — suffering_type / damon_timing / q1_arch / l4_break`

---

## 11-B — Update diagnostic/model/q1_architecture_map.md

- Re-query status.csv for this family's A0/A4 counts per base (may have changed since last pass)
- Update the family's row(s) in the compatibility table
- Update verdict if synthesis changes it (e.g. provisional → confirmed / terminal_candidate → terminal)
- Update the within-family discriminator notes if new winners/losers change the picture
- Commit: `docs: q1_architecture_map — [family] synthesis update`

---

## 11-C — Update diagnostic/model/lens_levers.md

- For each lever the synthesis confirms or contradicts, update confidence tier:
  provisional → suggestive → confirmed (or mark contradicted)
- Add the new Q1 concept to the evidence base column
- Note any challenger scripts
- Commit: `docs: lens_levers.md — [family] synthesis update`

---

## 11-D — Refresh diagnostic/model/ps_gallery.md

Run the extraction script to regenerate ps_gallery.md from current data:
```bash
cd /Users/abhiwadhwa/Documents/TAB-Project && python3 << 'PYEOF'
import csv, os
from collections import defaultdict
# Full script is in git history (commit 74caadb) — re-run it; do not manually edit ps_gallery.md.
# Short version: join TAB_Phase2_259_Scripts__Scripts.csv PS texts with status.csv data,
# group by q1_family, A0 winners first, write to diagnostic/model/ps_gallery.md
PYEOF
```
Commit: `docs: ps_gallery.md — refresh after [family] synthesis`

If no new scripts were coded since the last pass (grep count unchanged), skip the commit
but confirm the check was run.

---

## 11-E — Update diagnostic/model/backfill_tracker.md

- Mark this family as `synthesis done` in the tracker table with the date
- Update the "Coded scripts" column with current count
- Note any discriminator finding or verdict change for this family
- Commit can ride with 11-B or 11-C commit (no standalone commit required)

---

## 11-F — Report the synthesis outcomes

The per-synthesis summary must state explicitly:
- Which levers were confirmed / contradicted / newly identified by this family
- What the within-family discriminator is (what separates A0 winners from A4 losers)
- Which L11 verdict changed (if any: provisional → confirmed / terminal_candidate → terminal / etc.)
- How many total distinct Q1 concepts now back each updated lever
- Whether this family adds to or contradicts the current four-lever model

---

## 11-G — Update diagnostic/model/synthesis.md  ← MANDATORY LAST STEP

**This is MANDATORY after every synthesis pass. Do NOT skip it.**
The 11-G commit is the completion signal for the entire synthesis pass.

**Always update these three sections regardless of whether analysis findings changed:**

1. **§1 Corpus snapshot** — re-query status.csv: update coded count, not_started count,
   base_id breakdown, verdict counts, confidence split (Medium / Low). Purely mechanical.
2. **§9 Confidence discipline** — update the Medium+ coded count and the
   confidence-adequate loss set count if it changed.
3. **§10 Open items** — cross off completed items; add any new open items surfaced
   during this synthesis.

**Additionally update these sections if the synthesis materially changed the analysis:**

4. **§3 Loser taxonomy** — if new confidence-adequate losses are added (rev.N+1 or later),
   update the table and headline count. Use the CHANGELOG running-tally format.
5. **§2 Four-lever framing** — only if a lever's confidence tier changed (provisional →
   suggestive → confirmed, or a new challenger appeared). Do NOT update for minor nuances.
6. **§4 Base-conditionality CPI table** — if a new Medium+ script on a known base is coded,
   update that base's n, range, and median.
7. **§11 Honest headline** — only if the overall predictive picture materially changed.

Commit: `docs: synthesis — recount after [family] synthesis`

**Staleness rule:** if the §1 coded count is more than 10 scripts behind the current
`lens_complete_verified` count in status.csv, synthesis.md is stale — update §1/§9/§10
immediately even without a full synthesis pass.

---

## Execution checklist (copy-paste at session start)

- [ ] 11-A: Backfill status.csv (suffering_type, damon_timing, q1_arch_verdict, l4_break_point)
- [ ] 11-B: Update q1_architecture_map.md (counts, verdict, discriminator notes)
- [ ] 11-C: Update lens_levers.md (confidence levels, challenger notes)
- [ ] 11-D: Refresh ps_gallery.md (run extraction script; skip commit if no new scripts)
- [ ] 11-E: Update backfill_tracker.md (mark family synthesis done)
- [ ] 11-F: Report outcomes (levers, discriminator, verdict changes, concept counts)
- [ ] 11-G: Update diagnostic/model/synthesis.md — commit `docs: synthesis — recount after [family] synthesis`
