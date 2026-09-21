---
name: model-building-plan
description: Locked 5-step model building plan — follow this at the start of any session focused on model building or tool development
metadata: 
  node_type: memory
  type: project
  originSessionId: 73e3b27f-f57d-41a6-9082-672f75aa0e4e
  modified: 2026-07-22T20:59:07.956Z
---

# Model Building Plan — LOCKED 2026-07-23

This plan was agreed and locked with Abhi. Follow it in order at the start of any model-building session. Do not skip steps or reorder them.

**Why:** The four-lever model was built from A0 winners only and largely failed against A4 scripts — median A4 scripts look like A0 winners on the four levers. The problem is lack of discriminant analysis, not lack of data. Adding more scripts before analyzing what we have will not fix this.

**How to apply:** At session start, check which step is next (check CHANGELOG for the last completed step), resume from there. Do not start coding new scripts until Steps 1–3 are complete.

---

## The 5 Steps

### Step 1 — Within-family discriminant analysis (highest priority)
For every family that has at least one A0 AND at least one A4 coded, do a side-by-side 12-lens comparison. Same concept, different outcome — this controls for Q1 family and isolates what actually changed. The four levers failed globally because they don't condition on family/base; within a family they may still be predictive.

**How to find eligible families:** Query status.csv — families where both A0 and A4 rows exist with `lens_complete_verified`.

### Step 2 — Audit what the 45 coded A4 scripts actually show
Structured query against status.csv: how many of the 45 A4 scripts have the same lever settings as A0 winners? Which lenses differ most systematically? This is analysis, not more coding.

### Step 3 — Identify the real discriminating dimensions
From Steps 1 and 2, determine which dimensions actually discriminate A0 from A4. The answer will likely be a combination of: Q1 family × base compatibility × specific structural features (character count, script length, canon violations, opening device). These become the new model inputs, not just the four levers.

### Step 4 — Code more A4 scripts strategically
Only code additional A4 scripts in families where A0 winners exist but no A4 comparison has been coded yet. Do NOT code all 180 remaining scripts — that is noise before signal is established.

### Step 5 — Build and validate tools/rework_diagnostic
Once Step 3 produces a discriminant model with identified features, build the tool and validate it on held-out scripts. Check data/CHANGELOG.md for the current gate status before touching /tools.

---

## Corpus baseline (as of 2026-07-23)

- Usable A0 pool: **19 scripts** (21 total minus RCPI4342 and RCPI1737 — both `base_id = none_q1_short`, excluded per standing rule)
- Coded A4: **45 scripts** (~40 usable after filtering low-confidence)
- Not coded: **180 scripts** — do not code broadly until Steps 1–3 complete

## Short assets rule (permanent)
Scripts with `base_id = none_q1_short` are excluded from all model building, synthesis, and lever evidence. Only two A0 scripts are affected: RCPI4342 ($6.09) and RCPI1737 ($7.99). This is already a standing rule in CLAUDE.md.

## Related memories
[[session_state_2026-07-23]] — first task next session is 4 Cinderluna backfill stragglers (do that BEFORE starting model building steps)
