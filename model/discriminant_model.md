# TAB Discriminant Model — Step 3 Output

**Status:** DRAFT — produced from Steps 1–2–3 of the model building plan (2026-07-23)
**Supersedes:** The four-lever model as a global classifier
**Feeds:** `model/tool_architecture.md` (Phase 2 loophole prioritization), Step 5 tool build
**Last updated:** 2026-07-23

---

## 1. Purpose

This document specifies which dimensions actually discriminate A0 (winner) scripts from A4
(loser) scripts and how they should be combined. It replaces the original four-lever model
(`pov_anchor`, `core_question_preserved`, `irony_direction`, `cliffhanger_type`) as the
primary global classifier.

**Why the four-lever model failed:** Built from A0 winners only. When tested against 43 A4-Medium
scripts, 47% of losers had a lever profile identical to at least one winner. The global distributions
are nearly identical — irony_direction is 55/45 dread/comfort in A0 and 54/46 in A4-Med. The levers
have near-zero global separating power. They may retain within-family value (see Tier 3).

**Working corpus (as of 2026-07-23):**
- A0 usable: 11 scripts (excl. `to_extract` ROF group — see Section 5)
- A4-Medium usable: 36 scripts (excl. `to_extract` + 4 CPI-inversion exclusions: RCPI3194, RCPI4080, RCPI3213, RCPI3962)
- CPI-inversion exclusions: scripts with `archetype_vs_cpi_inversion` flag are NOT counted as natural-experiment losses

---

## 2. The Tiered Discriminant Model

Apply tiers in order. Stop at the first tier that fires.

---

### Tier 1 — Structural Kill Flags (global, 100% precision)

Any one of these firing = definitive A4 diagnosis. Zero false positives in the corpus.

| Dimension | Value | A4 recall | A0 false-flag | Note |
|---|---|---|---|---|
| `q1_architecture_verdict` | `terminal` | 33% | 0% | Q1 concept incompatible with any standard base |
| `q1_architecture_verdict` | `base_mismatch` | ~5% | 0% | Concept placed on wrong base |
| `l4_break_point` | anything ≠ `none` | 38% | 0% | PS×Q1×cliffhanger chain broken at PS, Q1, or cliffhanger level |
| `pov_anchor` | `split_pov` | 23% | 0% | Narrative voice split between characters — never appears in any A0 winner |
| `suffering_type` | `repetitive` | 8% | 0% | Flat/circular emotional arc — never appears in any A0 winner |

**Union of Tier 1 alone:** ~62% recall, 0% false positive.

**On `l4_break_point`:** This column records where the PS→Q1→Cliffhanger chain breaks:
`ps` (broken contract in PS itself), `q1` (Q1 self-resolves, no hook), `cliffhanger` (wrong ending type
for the base), `execution_diffuse` (structural clarity failure), or compound values. Any non-`none`
value is a kill flag regardless of which specific break point fired.

---

### Tier 2 — Strong Probabilistic Flag (95% precision, base-conditioned)

| Dimension | Value | A4 recall | A0 false-flag | Condition |
|---|---|---|---|---|
| `damon_appearance_timing` | `late` | 46% | 9% (1 A0) | **Not applicable on `extended_rof` base.** RCPI6390 (Diadom, extended_rof) wins with `late` — Damon's late structural entry is expected on that base. On `fitp` and `rof` bases, `late` is a near-certain loser signal. |

**Positive Tier 2 signal (A0 marker):** `damon_appearance_timing = early` is 73% of non-`to_extract` A0 winners.
Its absence from an `early` script does not kill it, but its presence is a strong A0 indicator.

---

### Tier 3 — Within-Family Discriminants (supplement when Tier 1+2 clear)

Apply only when a script clears Tier 1+2 and belongs to one of these specific families. These
discriminants are confirmed from the Step 1 within-family analysis and are not globally applicable.

| Family | Discriminant | Mechanism | Evidence | Confidence |
|---|---|---|---|---|
| Damon's Attic | L6-H narration person | Q1 written in 1p Damon voice → base collapses to 3p = intimacy drop → CTRxCTI FAIL | RCPI6370 (win, stable) vs RCPI6372 (loss, 1p→3p shift) | Confirmed (N=3 concepts — see combined row below) |
| Wolfering Heights | L6-H narration person | POV character switches mid-narration (Damon→Talia) → intimacy instability → CTRxCTI FAIL | RCPI4064 (win, 3p-stable) vs RCPI4274 (loss, 1p_D→1p_T) | Confirmed (N=3 concepts — see combined row below) |
| Damon's Dream | L6-H narration person | 3rd-person Damon Q1 → 1st-person Talia base shift → CTRxCTI FAIL. **CPI exception: RCPI3962 is a CPI inversion (beats A0 winner). L6-H predicts CTRxCTI FAIL, NOT CPI failure.** | RCPI5956 (win, to_extract, stable) vs RCPI3962 (A4, 3p_D_Q1→1p_T_base, CTRxCTI FAIL, CPI inversion) | Confirmed (3rd concept, 2026-07-23) |
| Magic Mirror | Irony direction | `dread` = A0 (2/2 winners); `comfort` = A4 (1/1 loser) | Within-family only — not a global signal | Provisional (N=1 loser; confirms within-family) |

**L6-H combined evidence (as of 2026-07-23):** N=3 distinct Q1 concepts (Damon's Attic + Wolfering Heights + Damon's Dream) — **Confirmed tier**. In all three cases: any narration-person shift at the Q1-to-base boundary → CTRxCTI FAIL. But RCPI3962 shows the mechanism predicts CTRxCTI FAIL only — not CPI failure. A script can have L6-H fire, fail CTRxCTI, and still produce a CPI that beats the winner. Do not use L6-H alone to predict economic outcome; it is a conversion-layer signal.

**Note on narration person:** This discriminant is currently only readable from wiki files (`narration_person_shift:*`
flags). It is not stored as a structured status.csv column. A new column (`narration_person_shift` or
equivalent) is needed before it can be queried at scale or applied by a diagnostic tool without reading
the wiki. See Section 6.

---

### Tier 4 — Complexity/Overload Flags (partially captured, no numeric column)

These explain cases where Tier 1–3 all clear but the script still fails:

| Indicator | Capture mechanism | A4 examples |
|---|---|---|
| Q1 overload (word count, subplot density) | `q1_overload:*` flag in `flags` column | RCPI4832 (8,842 words, 8+ subplot beats, 14 named characters) |
| Character economy failure | `character_count_high:N` flag | RCPI4832 (`14`), RCPI4173 (`11`) |
| Mixed failure pattern | `mixed_fail_pattern:*` flag | RCPI4832 (`ctrxcti_plus_occ`) |

**RCPI4832 (Cinderluna) — the canonical Tier 4 case:** All four levers code as winning settings.
All Tier 1+2 dimensions clear. Fails due to Q1 overload and character economy: `q1_overload:sylvie_subplot_supernatural_lineage_8842_words`,
`occ_fail_with_character_overload`. No single-lever fix available — requires structural simplification.
The failure lives in L2 (Q1 architecture: too complex) and L8 (character count), not in the four-lever
columns.

Tier 4 cannot be applied without reading the wiki or script body. No numeric status.csv column
captures Q1 word count or subplot density today.

---

## 3. Coverage Numbers

**Full model (Tier 1+2), excl. `to_extract` and CPI inversions:**

| | A4-Med (n=36) | A0 (n=11) |
|---|---|---|
| Caught / flagged | 27 (75%) | 1 (9% — false positive) |
| Missed / clean | 9 (25%) | 10 (91% — correct negatives) |

**Adding Tier 3 (within-family narration, Confirmed at N=3 concepts):** Explains RCPI4274, RCPI6372, and RCPI3962 (L6-H) — coverage rises to ~83%. Note: RCPI3962 is also an inversion exclusion, so it is not counted in the A4-usable pool; its value is confirmatory (it adds a 3rd L6-H concept), not coverage-increasing.

**After accounting for all tiers:** 8 of 9 hard cases have a plausible explanation.
Remaining ambiguous: RCPI3798 and RCPI4173 (Broken_Prophecy), both of which may become
clearer once the `recognition_freeze_alpha_bedroom` candidate base is confirmed.

---

## 4. The Hard Cases (not caught by Tier 1+2)

| Script | Family | Explanation | Resolution path |
|---|---|---|---|
| RCPI2068 | MTVA | `q1v=insufficient_data`, no A0 winners in MTVA | Step 4: code A4 in families with A0 first; MTVA has no comparison baseline |
| RCPI2248 | MTVA | `q1v=insufficient_data`, probable base mismatch | Step 4 |
| RCPI2057 | MTVA | `q1v=insufficient_data`, base mismatch candidate | Step 4 |
| RCPI4274 | Wolfering Heights | L6-H narration person switch — Tier 3 explains it | Add narration_person_shift column |
| RCPI6372 | Damon's Attic | L6-H Q1 1p_Damon→3p_base instability — Tier 3 explains it | Add narration_person_shift column |
| RCPI4013 | Magic Mirror | Within-family irony direction (comfort vs dread) — Tier 3 explains it | Provisional; N=1 loser |
| RCPI4832 | Cinderluna | Q1 overload + character economy — Tier 4 explains it | Add word count / char count column |
| RCPI3798 | Broken_Prophecy | Candidate new base (`recognition_freeze_alpha_bedroom`) — possible base_mismatch | Resolve base_id first |
| RCPI4173 | Broken_Prophecy | Near-twin of RCPI3798; `character_count_high:11` — Tier 4 partial signal | Same as RCPI3798 |

---

## 5. The `to_extract` ROF Group (separate subgroup)

8 A0 winners and 4 A4-Medium scripts carry `suffering_type = to_extract`, indicating they are
ROF-base scripts where Damon arrives specifically to extract Talia from danger. Their structural
profile differs from Q1-creative scripts:

- **Damon appears `early` or at a structurally dictated moment** (extraction timing, not creative
  choice) — the global `damon_appearance_timing=late` discriminant does not apply
- **All four lever settings vary** — the ROF base scripts' levers span multiple combinations yet
  still produce winners
- **`q1_architecture_verdict = to_extract`** for all of them — they are not evaluable on the
  standard Q1 viability scale

**Treatment:** Analyze the `to_extract` group as a separate subgroup. Do not pool with
Q1-creative scripts for discriminant analysis. The discriminants in Tiers 1–4 above were
derived from and apply to Q1-creative scripts only.

The 4 A4-Medium `to_extract` scripts need their own within-group discriminant analysis,
which requires more coded A4 scripts in the ROF base family.

---

## 6. Infrastructure Gaps (required before Tier 3+4 are tool-accessible)

### Gap A — Narration person shift column

**What's missing:** No status.csv column captures whether a script's narration person is
stable or shifts between Q1 and base sections. This is the mechanism behind both confirmed
Tier 3 discriminants (Damon's Attic, Wolfering Heights).

**Current state:** The information exists in wiki `flags` values
(`narration_person_instability:*`, `narration_person_1st_dual_pov`, etc.) and in wiki prose
(L6 sections), but is not queryable.

**Proposed column:** `narration_person_shift` (enum: `stable`, `q1_to_base_shift`, `dual_pov`, `unclear`)

**Backfill priority:** 4 known scripts need this: RCPI6370, RCPI6372, RCPI4064, RCPI4274.
The information is already in their wiki files.

### Gap B — Script complexity columns

**What's missing:** No numeric columns for Q1 word count, total word count, or named character
count that a tool can query without reading the script body.

**Current state:** `character_count_high:N` and `q1_overload:*` exist as flag strings — parseable
but not structured.

**Proposed columns:** `named_character_count` (integer), `q1_word_count` (integer)

**Backfill priority:** RCPI4832 is the primary Tier 4 case. A broader backfill pass is warranted
at synthesis checkpoint.

---

## 7. Revised Diagnostic Priority Order (for tool_architecture.md Phase 2)

The current `tool_architecture.md` §3 Phase 2 prioritizes loopholes as:
Tier 1 (Terminal) → Tier 2 (Conversion) → Tier 3 (Completion) → Tier 4 (Threshold) → Tier 5 (Internal validity).

That structure is still correct. This document adds the **pre-Phase-2 discriminant check** that runs
before the lens-by-lens loophole prioritization:

```
PRE-PHASE-2: Discriminant gate (runs on status.csv / structured inputs before lens reads)

1. Check confidence — if Low: return INCONCLUSIVE (low_confidence), stop.
2. Check q1_architecture_verdict:
   - terminal → KILL, reason: "Q1 concept not viable on any base"
   - base_mismatch → KILL, reason: "Q1 placed on incompatible base"
3. Check l4_break_point:
   - any value ≠ none → REWORK (or KILL if terminal co-fires), identify which tier the break is in
4. Check pov_anchor:
   - split_pov → flag for REWORK: "narrative voice split, never appears in A0"
5. Check suffering_type:
   - repetitive → flag for REWORK: "flat arc, never appears in A0"
6. Check damon_appearance_timing (conditioned on base_id):
   - late AND base_id ∈ {fitp, rof} → flag for REWORK: "Damon late entry on rof/fitp base"
   - late AND base_id = extended_rof → no flag (structurally expected)
7. If q1_family ∈ {Damon's Attic, Wolfering Heights}:
   - Check narration_person_shift column (if populated): shift → flag for REWORK
8. If q1_family = Magic Mirror:
   - Check irony_direction: comfort → flag for REWORK (provisional, N=1)
9. Proceed to Phase 1 lens reads.
```

If steps 2–3 both fire, the verdict is KILL regardless of Phase 1 output.
If steps 4–8 fire without 2–3, proceed to Phase 1 for confirmation and root-cause detail.

---

## 8. Four-Lever Model — Revised Status

| Lever | Global signal? | Revised status |
|---|---|---|
| A — `pov_anchor` (talia vs damon) | No — 64% talia in both A0 and A4 | `split_pov` is a Tier 1 kill flag. `talia_suffering` vs `damon_dominant` has no global discriminating power. |
| B — `core_question_preserved` | No — 100% yes A0, 95% yes A4 | Retire as standalone lever. Question dropout is covered by L5 in the lens framework. |
| C — `irony_direction` | No global signal | Within Magic Mirror: `dread=A0`, `comfort=A4` (provisional, N=1). Globally: 55/45 split in both A0 and A4. |
| D — `cliffhanger_type` | No global signal; inverted | A4-Med has MORE `tension_injection` (85%) than A0 (82%). Only meaningful within families conditioned on base (extended_rof expects `soft_handextend`). Covered by `l4_break_point` in the new model. |

**Retained use:** The four levers can remain as internal coding fields in status.csv for historical
continuity. They should NOT be used as primary diagnostic inputs for the tool. Tier 1–2 dimensions
replace them.

---

## 9. Step 4 Priorities — Families to Code Next

The 3 MTVA hard cases (RCPI2068, RCPI2248, RCPI2057) are uncovered because MTVA has no A0
winners coded. The same problem exists in other families. Before running more A4 coding broadly,
Step 4 should identify:

1. **Which families have A0 winners but zero A4 coded** — these give the most discriminant
   evidence per script coded (controlled comparison).
2. **MTVA specifically** — 3 A4-Med scripts coded, 0 A0 winners. Need at least 1 A0 MTVA coded
   to establish a within-family baseline.
3. **Broken_Prophecy** — 2 hard cases (RCPI3798, RCPI4173) that look identical to the winner on
   all coded dimensions. Need base confirmation for RCPI3798 (`recognition_freeze_alpha_bedroom`
   candidate) before further coding is useful.

Step 4 proceeds after this document is complete.

---

## 10. Open Questions (for future sessions)

1. **Does the Tier 2 `damon_t=late` rule hold across other extended_rof families?** RCPI6390
   (Diadom, extended_rof) wins with `late`. But RCPI6129 and RCPI6194 (also Diadom, extended_rof)
   lose with `late`. The late discriminant may not be what explains RCPI6390's win — more extended_rof
   data needed.

2. **Is there a `character_count` threshold?** RCPI4832 (`14` characters) fails on L8. Does `11`
   (RCPI4173) fail for the same reason? Is there a hard threshold (e.g., >10 named characters)?

3. **The Broken_Prophecy Step 1 complicating case (body intimacy > stability):** RCPI4272 wins
   with 3rd→1st narration shift because it increases intimacy. RCPI4173 (stable 3rd, slightly
   lower intimacy) loses. Is intimacy level a separate dimension from narration stability — or
   are they the same thing?

4. **MTVA family classification:** RCPI2248 and RCPI2057 both have `base_id_mismatch` flags
   suggesting they may be on new candidate bases (`dark_howlers_packhouse_red`, new_candidate
   respectively). These need base resolution before MTVA can be analyzed as a family.
