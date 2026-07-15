# TAB — Q1 Architecture vs. Base Compatibility Map

**Purpose:** Records which Q1 architecture types work on which bases, grounded in real
performance data. This is the empirical source for Lens 2 and Lens 11 diagnostics.
The diagnostic tool's L2/L3/L11 agents read this file to evaluate a script's Q1.

**Last updated:** 2026-07-15 (preliminary — from status.csv; update during synthesis passes)
**Evidence base:** 252 scripts (21 A0 winners, 116 A4 losers, remainder other archetypes)

**How to read this map:**
- A0 count = confirmed winners on this base for this Q1 family
- A4 count = confirmed losers on this base for this Q1 family
- Verdict = current architectural conclusion (update during synthesis passes)
- Confidence = based on distinct Q1 concept count (provisional/suggestive/confirmed)

---

## Family × Base Compatibility Table

| Q1 Family | Base | A0 | A4 | Other | Verdict | Confidence | Notes |
|---|---|---|---|---|---|---|---|
| Broken Necklace | rof | 2 | 3 | 0 | viable | Suggestive | RCPI2675, RCPI2488 win on rof |
| Broken Necklace | fitp | 0 | 2 | 0 | base_mismatch | Provisional | No wins on fitp; wins on rof |
| Broken_Prophecy | extended_rof | 0 | 7 | 0 | terminal_candidate | Provisional | 7 A4s, zero wins — but needs synthesis |
| Broken_Prophecy | fitp | 0 | 1 | 0 | base_mismatch | Provisional | Single data point |
| CBF | fitp | 0 | 2 | 0 | insufficient_data | Provisional | Only tested on fitp; 2 scripts |
| Cinderluna | fitp | 2 | 10 | 1 | viable | Confirmed | RCPI5761, RCPI4787 win — 2 A0 winners but 10 A4 losers; within-family discriminator needed |
| Cinderluna | extended_rof | 0 | 3 | 1 | base_mismatch | Provisional | No wins on extended_rof; wins on fitp |
| Cinderluna | rof | 0 | 1 | 0 | base_mismatch | Provisional | Single data point |
| Crystal_Wolf | fitp | 0 | 3 | 0 | terminal_candidate | Provisional | No wins on either tested base |
| Crystal_Wolf | extended_rof | 0 | 2 | 0 | terminal_candidate | Provisional | No wins |
| Damon's Attic | extended_rof | 1 | 3 | 0 | viable | Provisional | RCPI6370 wins; 3 A4s lose — within-family discriminator needed |
| Damon's Attic | fitp | 0 | 2 | 0 | base_mismatch | Provisional | Winner is on extended_rof |
| Damon's Attic | rof | 0 | 2 | 0 | base_mismatch | Provisional | Winner is on extended_rof |
| Damon's Dream | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point; no A0 base to compare |
| Damon_Wolf_Vision | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Diadom | extended_rof | 1 | 2 | 0 | viable | Provisional | RCPI6390 wins; 2 A4s lose — within-family discriminator needed |
| Diadom | fitp | 0 | 4 | 0 | base_mismatch | Provisional | Winner is on extended_rof |
| Fate Never Forgets | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Magic Mirror | fitp | 2 | 4 | 0 | viable | Suggestive | RCPI3931, RCPI3963 win; within-family discriminator needed |
| Magician | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Marcy_POV | fitp | 0 | 5 | 0 | terminal_candidate | Provisional | 5 A4s, zero wins — concept may be structurally weak |
| MTVA | rof | 0 | 3 | 0 | terminal_candidate | Provisional | 3 A4s, zero wins |
| Oracle | fitp | 0 | 6 | 0 | terminal_candidate | Provisional | 6 A4s on fitp, zero wins |
| Oracle | extended_rof | 0 | 5 | 0 | terminal_candidate | Provisional | 5 A4s on extended_rof, zero wins — cross-base failure emerging |
| Pack_Trial | fitp | 0 | 6 | 0 | terminal_candidate | Provisional | 6 A4s, zero wins |
| Pack_Trial | extended_rof | 0 | 6 | 0 | terminal_candidate | Provisional | 6 A4s on extended_rof, zero wins — cross-base failure emerging |
| Puberty | fitp | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Puberty | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Release the Rogue | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Talia_Exile | fitp | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Talia_Exile | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| WELL | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Wine Draught | fitp | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Wolfering Heights | fitp | 0 | 2 | 0 | insufficient_data | Provisional | Only 2 scripts; needs full coding |
| cinderella_attic_wolfless | fitp | 0 | 2 | 0 | base_mismatch_candidate | Provisional | 0 wins on fitp; may belong on extended_rof |
| cinderella_attic_wolfless | extended_rof | 0 | 3 | 0 | terminal_candidate | Provisional | 0 wins on extended_rof either |
| cinderella_attic_wolfless | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |

---

## Key Architectural Findings

### Families with confirmed wins on specific bases (use as positive reference):

**Broken Necklace → rof is the proven base**
- 2 A0 winners on rof (RCPI2675 $4.68, RCPI2488 $4.90)
- 0 wins on fitp despite 2 attempts
- Architectural reading: the Broken Necklace Q1 promise (revelation of a past wrong)
  maps naturally to the rof base's envelope/letter revelation format.
- Tool instruction: if a Broken Necklace script is on fitp, recommend switching to rof.

**Cinderluna → fitp is the proven base**
- 2 A0 winners on fitp (RCPI5761 $4.52, RCPI4787 $4.52)
- 0 wins on extended_rof or rof despite attempts
- Architectural reading: Cinderluna's premise (omega servant hidden identity) creates
  maximum tension when it ends at the war-freeze, not the soft handextend.
- Critical problem: 10 A4 losers also exist on fitp — base is right but something
  within the Q1 execution discriminates winners from losers. See Cinderluna synthesis.
- Tool instruction: if a Cinderluna script is on extended_rof, recommend switching to fitp.

**Damon's Attic → extended_rof is the proven base**
- 1 A0 winner on extended_rof (RCPI6370 $5.91)
- 0 wins on fitp or rof
- Architectural reading: the Damon's Attic Q1 (Damon discovering/watching Talia in his
  attic) ends in a moment of quiet confrontation that fits the soft handextend better
  than the war-freeze.

**Diadom → extended_rof is the proven base**
- 1 A0 winner on extended_rof (RCPI6390 $4.91)
- 0 wins on fitp despite 4 attempts
- Tool instruction: if a Diadom script is on fitp, strong base_mismatch candidate.

**Magic Mirror → fitp is the proven base**
- 2 A0 winners on fitp (RCPI3931 $4.52, RCPI3963 $5.13)
- No wins on other bases tested.

---

### Families with cross-base failure (terminal candidates after synthesis):

**Oracle** — 6 A4s on fitp + 5 A4s on extended_rof, zero wins on either base.
The Q1 concept has now been tested on two distinct bases with a combined 11 failures.
This is approaching terminal. Needs synthesis pass to confirm L11-C verdict.

**Pack_Trial** — 6 A4s on fitp + 6 A4s on extended_rof, zero wins on either base.
12 total failures across two distinct bases. Strongest terminal candidate in the dataset.
Needs synthesis pass to confirm.

**Marcy_POV** — 5 A4s on fitp, zero wins. Only tested on one base (insufficient for
terminal), but the concept (Marcy's perspective as the opening) has no positive signal.

**Broken_Prophecy** — 7 A4s on extended_rof + 1 each on fitp and broken_prophecy_reveal.
The extended_rof concentration with zero wins is notable.

---

### Families with insufficient data (do not make architectural claims):

CBF, Damon's Dream, Damon_Wolf_Vision, Fate Never Forgets, Magician, MTVA,
Puberty, Release the Rogue, Talia_Exile, WELL, Wine Draught, Wolfering Heights.

These have 1–3 scripts each. A single data point is provisional per the counting rule.
Do not assign a terminal verdict or base_mismatch verdict from these alone.

---

## Within-Family Discriminator Notes

For families with both A0 winners AND A4 losers on the same base, the base assignment
is correct but something within the Q1 execution separates winners from losers.
These are the highest-value synthesis targets because they test the 12-lens framework
directly.

| Family | Base | A0 wins | A4 losses | Priority |
|---|---|---|---|---|
| Cinderluna | fitp | 2 | 10 | HIGH — largest A0/A4 natural experiment |
| Damon's Attic | extended_rof | 1 | 3 | MEDIUM |
| Magic Mirror | fitp | 2 | 4 | MEDIUM |
| Diadom | extended_rof | 1 | 2 | MEDIUM |
| Broken Necklace | rof | 2 | 3 | MEDIUM |

For each of these: run a full synthesis pass comparing the A0 winner(s) vs. the A4 losers
on every sub-lens. The differences found become the within-family discriminators —
these are the most precise lens levers we can derive.

---

## A0 Winners Not Yet Family-Assigned

Several A0 winners in status.csv have blank or unverified q1_family fields. Their
architectural classification is incomplete. Assign during next coding session using
the Q1 Jaccard method from SKILL.md Step 0.5.

Query to find them:
```python
# In status.csv: archetype == 'A0' AND (q1_family == '' OR q1_family == 'q1_family_pending_segmentation')
```

---

## Update Protocol

Update this file when:
1. A family synthesis pass is completed — update verdict, confidence, and notes
2. A new script is coded on a family that reaches 3+ members — update counts
3. A terminal verdict is formally confirmed after synthesis — change from
   `terminal_candidate` to `terminal` and cite the synthesis pass

Do NOT update on single-script evidence alone (per the distinct-concept counting rule).

Commit format: `docs: q1_architecture_map — [family] synthesis update`
