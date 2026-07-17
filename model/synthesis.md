# TAB Creative Science — Synthesis (state of the model)

> **⚠ PARTIAL BACKFILL — 2026-07-17:** §1, §9, and §10 below have been updated to reflect the
> current 72-script coded state. **§2 through §8 and §11 still reflect the 34-script analysis
> (2026-07-14).** They remain accurate for the scripts they cover but do not yet incorporate the
> 37 new scripts coded on 2026-07-15. These sections will be rewritten after family synthesis passes
> run per SKILL.md Step 11-G. Do not cite §2-§8 figures as reflecting the full 72-script corpus.

**Status: NOT VALIDATED. This is a descriptive synthesis of coded scripts, not a proven model.**
The four-lever model was built from 21 A0 winners and LARGELY FAILED against 72 A4 failures in a prior
session (median A4 already looked like A0 winners on the four levers). Nothing here is promoted to
"validated" until `tools/rework_diagnostic` shows a documented pass rate on a held-out A4 sample.
Always reference it as "the current, not-yet-fully-validated model."

- **Date:** 2026-07-14 · **Basis:** the Stage-1 fresh recount (v2, post the 5 re-codes) direct from
  `data/status.csv` + wikis. Every claim cites the scripts behind it.
- **Companion files:** `base_architectures.md` (how to recognize a base), `merge_contracts.md` (what a Q1
  must be true of to merge), `data/CHANGELOG.md` (decision log). This file synthesizes across them.

---

## 1. Corpus snapshot
*(Updated 2026-07-17 — reflects full 72-script coded state. §2–§8 analysis below still reflects 34-script state.)*

**72 coded** (`lens_complete_verified`), **180 not_started**. **65 Medium / 7 Low** confidence — the
confidence gate held (all 7 Low → `INCONCLUSIVE`; every Medium carries a real verdict).

**Base_id (coded):**
fitp 36 · extended_rof 24 · rof 5 · mtva 3 · none_q1_short 2 · broken_prophecy_reveal 1 · extended_rof_unverified 1
*(rof count corrected 2026-07-17: 3 MTVA scripts moved rof → mtva; extended_rof count reflects RCPI6372 base_id correction from prior session)*

**Verdicts (coded):**
| Verdict | Count | Notes |
|---|---|---|
| WINNER | 16 | 11 clean + 5 canon_flag |
| REWORK | 35 | 14 clean + 17 canon_flag + 4 variant labels |
| SCALE-WATCH | 12 | 8 clean + 3 canon_flag + 1 archetype_vs_cpi_inversion |
| KILL | 2 | both canon_flag |
| INCONCLUSIVE (low_confidence) | 7 | all Low-spend |

**A0 winners coded: 21 · A4 losers coded: 48 · Other archetypes: 3**

> *Note: The running loser tally (rev.4 — 4 confidence-adequate genuine CPI-losses) reflects only the
> original 35-script cohort. The 37 new scripts have not yet been incorporated into the tally.
> Update during family synthesis passes per SKILL.md Step 11-F.*

---

## 2. Primary framing — the 12 lenses are the model; the four levers are a lossy, base-conditional heuristic
Per the locked-in framing (CLAUDE.md, 2026-07-10) and the recount evidence, per-lever confidence is
**non-uniform** and must be weighted accordingly:

- **B (core question preserved) — INERT.** Coded **`yes` on 34 of 34** scripts — zero variance, zero
  discriminating power. "Preserved past the cliffhanger" is ambiguous whenever the mate is revealed early
  but a separate question stays open (needed mechanism-specific coding in RCPI6612/6436/6436). **B carries
  no signal and should not be weighted at all** until redefined for tool use.
- **A (POV anchor) / C (irony) — SUGGESTIVE but CONFOUNDED.** Losing settings recur in WINNERS across
  **~5 distinct Q1 concepts**: 5956, 6370, {2488≈2675 = one concept, near-twins 0.86}, 6612, **2325**
  (`damon_dominant`; `comfort` similarly). The cleanest counter-example is
  **RCPI2325** — `damon_dominant` + `comfort` (both "losing") yet the **best CPI in the entire corpus
  ($3.87)**. A/C do not decide outcomes on current data.
- **D (cliffhanger) — STRONGEST but BASE-CONDITIONAL.** The only lever with a clean documented explanatory
  loss is the single `soft_anticipation` case (**RCPI5125**, in fitp). But `soft_handextend` (the "losing"
  D) is the *normal winning ending* of `extended_rof` and sits in winners (5956, 6370, 6390). **Never read D
  without conditioning on base_id.**

**Bottom line:** the four levers explain **1 of 4 distinct-concept** confidence-adequate losses (D, via
5125). The other 3 concepts are not lever-explained (see §3). Report findings through the 12 lenses; treat
the levers as a weak, D-led, base-conditioned summary — not the spine.

---

## 3. What separates winners from losers (loser taxonomy — rev.5: 7 scripts = **6 distinct Q1 concepts**)
> **Concept-count correction (2026-07-14, per the distinct-Q1-concept standing rule):** RCPI4028 and
> RCPI4414 are **near-twins (full-body Jaccard 0.881)** → they count as **ONE** concept, not two.
> **Rev.5 update (2026-07-17, Phase 1 synthesis):** +RCPI6372 (Damon's Attic, 5th concept) + RCPI2248
> (MTVA, 6th concept). Wolfering Heights TEST holdout (RCPI4274/4435) excluded from tally per holdout rules.

| Script | Verdict | base | CPI | Diagnosis |
|---|---|---|---|---|
| RCPI1624 | **KILL** | extended_rof | $7.57 | **PS-Q1 contract break** (named A3 exemplar). L1/L2/L4-driven; 25/TP cratered to 0.078. |
| RCPI5125 | REWORK | fitp | $6.82 | **Lever-explained (D)** — soft_anticipation vs winners' tension_injection. |
| RCPI4414 | REWORK | fitp | $6.05 | Model-unexplained-diffuse (paraphrase + lower beat-density). |
| RCPI4028 | REWORK | fitp | $6.07 | Model-unexplained-diffuse (same; near-twin of 4414 = 1 concept). |
| RCPI6129 | REWORK | extended_rof | $7.29 | Model-unexplained-diffuse (inserted dream+whipping interlude; near-twin of winner 6390). |
| RCPI6372 | REWORK | extended_rof | $7.609 | **Named mechanism (L6, outside levers)** — narration-person instability: 1st→3rd POV switch at merge boundary. Natural experiment vs winner RCPI6370 ($5.91, stable 1st-person). First Medium-conf data point for this mechanism (Damon's Attic concept). |
| RCPI2248 | REWORK | mtva | $4.29 | **Model-unexplained-diffuse** — all 4 levers at winning settings; OCC + CTRxCTI both fail. No A0 MTVA anchor for comparison. Family-level conversion weakness suspected. |

**Three load-bearing observations:**
1. **The four levers miss the biggest failure mode (contract break).** RCPI1624 is a KILL with C=`dread` and
   D=`tension_injection` at their *winning* settings — the four levers see nothing wrong; only L1/L2/L4 (PS
   science / Q1 architecture / contract chain) catch the PS-Q1 contract break. (Logged as tool-weighting
   input; the 12-lens structure itself is fixed forever — CLAUDE.md 2026-07-14.)
2. **The residual is "pacing/beat-density," and it is only ever a RESIDUAL.** The diffuse REWORKs — **3
   distinct concepts: {RCPI4028 ≈ RCPI4414} (near-twins, full-body 0.88) + RCPI6129 + RCPI2248** — name it,
   but only where a genuine sub-lever dig came up empty on everything else. It has **no positively-confirmed
   diagnostic power**; any A4 test must check whether it predicts on its own, not whether it remains the
   fallback label (CHANGELOG 2026-07-14).
3. **A sub-lever (narration-person) now has a Medium-conf natural experiment (NEW — 2026-07-17).** RCPI6372
   vs RCPI6370 (Damon's Attic) isolates 1st→3rd POV switch as the conversion mechanism — all four levers
   identical between winner and loser. This is N=1 concept (Provisional) and doesn't change lever confidence
   tiers, but it is the clearest mechanism identification outside the four levers to date. Fix is mechanical.

---

## 4. Base-conditionality is real — CPI clusters by base (Medium+ only)
*(Table reflects the original 34-script analysis for rof/fitp/extended_rof; mtva row added 2026-07-17. Full recount of all rows deferred to Phase 2 synthesis.)*

| Base | n | CPI range | median | note |
|---|---|---|---|---|
| **rof** | 5 | **$4.41–$4.90** | **$4.68** | tightest, cheapest, lowest-variance base (all 5 cluster cheap) |
| fitp | 12 | $4.16–$6.82 | $4.69 | wide; the REWORK losses (5125/4414/4028) live here |
| **extended_rof** | 8 | **$3.87–$7.57** | $5.82 | highest-variance: holds BOTH the cheapest script (2325 $3.87) AND a KILL (1624 $7.57) |
| none_q1_short | 2 | $6.09–$7.99 | $7.04 | expensive (Q1-shorts) |
| **mtva** | 3 | $4.06–$5.02 | $4.29 | new base confirmed 2026-07-17; all 3 A4, zero wins — no A0 anchor yet; CPI range tight but conversion structurally fails |

`rof` is the most reliably cheap base; `extended_rof` is high-variance (the same base yields the best and
among the worst). This is the empirical face of D's base-conditionality: a `soft_handextend` ending is fine
(even optimal) in extended_rof but a `soft_anticipation` in fitp (5125) is a loss.

---

## 5. Merge contracts — the rof-expansion result (2026-07-14)
Coding the first **non-Broken-Necklace rof** script (**RCPI2574**, rejection opening) tested whether the rof
merge preconditions generalize:
- ✅ **Generalize:** wolfless Talia **AND doesn't feel the bond**; Dark Howler arrival; visible abuse;
  envelope-revelation ending.
- ⚠ **Were Broken-Necklace-specific:** the "lifelong enslaved-omega + Marcy-as-betrothal-candidate" setup
  (2574: rejected pup-teacher; Marcy already reigning Luna) and the **pre-planted scent-carrier**. The
  scent-carrier is in fact **variable across the whole rof/extended_rof family** — pre-planted in
  6612/6436/6608, caught at first contact in 2325/1624/2574. A pre-plant is NOT a precondition.
- ➕ **Beta-secrecy is not enforced by the base** — 2574 and 1624 break it (Damon tells Caden/Maya the mate
  directly → `canon_violation`), whereas 6612/6436/6608 keep it (betas only suspect).

Full detail + coverage table in `merge_contracts.md`.

---

## 6. Gates ≠ CPI (the north star is not tracked by the gate/archetype system)
- **Named archetype exemplars are, on inspection, weak signals.** RCPI6608 (the named "A4: retention-passes-
  conversion-fails" exemplar) is **Low confidence (11 installs)** → its conversion "loss" is a small-sample
  artifact, not reliable. RCPI1624 (the named "A3: PS-Q1 contract break" exemplar) is a real KILL, but the
  archetype label alone doesn't tell you *why* — L1/L2/L4 do.
- **Paired natural experiment:** RCPI2146 (all-winning levers, 2 gates fail, CPI $6.60 → SCALE-WATCH) vs
  RCPI6612 (3 losing levers, all gates pass, CPI $6.66 → WINNER) — near-identical CPI, mirror-image gate +
  lever profiles. Neither the gates nor the levers track CPI in that region.
- **`v_ctrxcti` is unreliable outside the all-gates-pass regime** and can be a *masked sub-threshold PASS*
  (RCPI1737 0.00391, RCPI2574 0.00361 — both marked PASS below the ~0.0052 cut). Never cite it as conversion
  evidence when other gates fail.
- **Rule already formalized:** archetype↔CPI inversion (RCPI3194 — A4 label, best-in-family CPI → excluded
  from losses). Treat A0/A4 as gate-pattern labels, never as CPI proxies.

---

## 7. The 12-lens rubric is fixed forever; lens recommendations are tool-weighting input only
Per CLAUDE.md (2026-07-14) the 12-lens structure will **never** be restructured/merged/redefined (34+
scripts are coded under it; changing it would create two incompatible regimes). The evaluation below is
**guidance for a future weighting/grouping TOOL (Tool 4+)**, never a coding change:
- **Redundant metric clusters:** L3/L4/L5/L6 all map to CTRxCTI; L5/L7/L8 all map to Comp_Imp. A tool should
  not double/triple-count these.
- **OCC is a funnel artifact, not character economy** (L8): repeatedly retracted (RCPI4272 funnel
  decomposition; 2146/2325/4342 OCC-fails with strong CPI). A tool should not read an OCC fail as an L8 defect.
- **L10 (winner-vs-loser PS)** is rarely applicable (one PS per script); **L12 (time/fatigue)** is a
  modifier, not a diagnostic. **B is inert** (§2).
- **Possible 13th axis — Pacing/Beat-Density — remains a RESIDUAL, not a confirmed signal** (§3). Canon and
  funnel-shape recur but stay flags, not lenses.

---

## 8. Data-integrity findings (affect how to count evidence)
- **"Base" can mean a literally pasted, unedited ending.** RCPI5956 ≡ RCPI6194 share a byte-identical final
  ~1,320 tokens despite being different scripts (2026-07-10 finding). A 1.000 tail-Jaccard = copy-paste;
  0.70–0.80 = genuine family membership without copying.
- **Near-twins must be counted ONCE, not twice**, for family tallies: 6129≡6390, 6088/6607, 3194≡3256,
  3931≡3963. **Exception (settled):** RCPI6129 vs RCPI6390 stays valid as the *Diadom within-family causal
  comparison* — their near-identical control is a STRENGTH there (little else varies, so the "inserted
  dream+whipping interlude" differentiator is trustworthy), even though they count once for de-duplication.
- **Taxonomy correction (2026-07-10):** RCPI6088/6607 were mislabeled fitp → corrected to extended_rof
  (verbatim hand-extend ending); 6088's verdict corrected REWORK→SCALE-WATCH and its "model-blind" framing
  retracted.
- **Open:** the systematic full-dataset 1.000-tail-Jaccard scan has not been run; the 3 new extended_rof
  re-codes (2325/1624/6608) share the 6612/6436 back-half machinery (endings differ) — include in the scan.

---

## 9. Confidence discipline (why the reliable evidence base is small)
*(Updated 2026-07-17)*

Of **72 coded, 65 are Medium+** and 7 are Low (all Low → INCONCLUSIVE). The **confidence-adequate loss set
from the original 34-script analysis** is 5 scripts / 4 distinct Q1 concepts (§3). The 37 new scripts coded
2026-07-15 include many more A4 losers, but their confidence-adequate subset has not yet been analyzed in a
synthesis context — that happens during family synthesis passes. **The reliable model still rests on a small,
mostly-A0 base** — which is exactly why family synthesis passes (starting with Wolfering Heights, MTVA,
Damon's Attic) are the immediate priority, not coding more raw scripts.

---

## 10. Open items / next steps
*(Updated 2026-07-17)*

1. **Family synthesis passes — Phase 1 DONE (2026-07-17).** ~~Wolfering Heights, MTVA, Damon's Attic~~ complete. Key findings: narration-person stability discriminator confirmed in Damon's Attic (Medium-conf); MTVA recognized as its own base; Wolfering Heights TEST holdout observed (not tuned). **Phase 2 queue:** Cinderluna (14 coded, largest natural experiment), Pack_Trial (12 failures — confirm terminal), Oracle (11 failures — confirm terminal), Broken_Prophecy (6 coded, mixed verdict), Magic Mirror (3 coded), Broken Necklace (5 coded). Run synthesis BEFORE coding new scripts from any of these families. Priority order in `model/backfill_tracker.md`. This is the #1 blocker for updating §2–§8 of this document.
2. **Backfill 4 new columns** — all 72 coded scripts have `suffering_type / damon_appearance_timing / q1_architecture_verdict / l4_break_point = to_extract`. Filled during synthesis passes via wiki files (SKILL.md Step 11-A).
3. **A4 stress-test batch** — the decisive test. The four-lever model already largely failed A4 once; the 12-lens read + merge_contracts + KILL/contract-break lens (L1/L2/L4) have not yet faced a held-out A4 sample. This gates any "validated" claim.
4. ~~**RCPI6200 / RCPI6372**~~ — ✅ **DONE (2026-07-15).** Both coded: RCPI6200 (Cinderluna · REWORK), RCPI6372 (Damon's Attic · REWORK narration-person).
5. **rof 3rd concept** — partially addressed: RCPI2469 coded (Oracle family, rof-adjacent), but the targeted non-Broken-Necklace rof scripts (RCPI2550/2657/3193/3223/3239) are still not_started. The rof merge contract generalization is unconfirmed beyond Broken Necklace + RCPI2574.
6. **Systematic 1.000-tail-Jaccard scan** (§8) — not yet run.
7. ~~**Data anomalies to resolve:** RCPI4832 has `base_id=Cinderluna` (should be `fitp`); RCPI4929 has `base_id=unknown` despite being `lens_complete_verified`.~~ ✅ **DONE (2026-07-17).** RCPI4832 → `extended_rof` (Cinderluna is q1_family, not base); RCPI4929 → `extended_rof` (matches near-twin RCPI4907).
8. **180 not_started** — bulk of the dataset is still uncoded.

---

## 11. Honest headline
On reliable data, the current model **describes** the A0 winner space and a handful of losses, but it does
**not** yet predict CPI: B is inert, A/C are confounded, D is base-conditional, the largest failure mode
(contract break, RCPI1624) is invisible to the levers, and 3 of 5 losses are diffuse. The most robust
empirical facts are structural, not lever-based: **base-conditionality** (rof cheap/tight; extended_rof
high-variance), **gates ≠ CPI**, and **confidence-gating doing heavy lifting**. Treat every lever claim as a
hypothesis awaiting the A4 stress-test.
