# TAB Creative Science — Synthesis (state of the model)

**Status: NOT VALIDATED. This is a descriptive synthesis of 34 coded scripts, not a proven model.**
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
34 coded (`lens_complete_verified`), 216 not_started, 2 partial. **27 Medium / 7 Low** confidence — the
confidence gate held (all 7 Low → `INCONCLUSIVE`; every Medium carries a real verdict). Base_id:
fitp 15 (14 coded), extended_rof 14 (13 coded), rof 5, none_q1_short 2. Verdicts: 16 WINNER, 6 SCALE-WATCH,
4 REWORK, 1 KILL, 7 INCONCLUSIVE.

---

## 2. Primary framing — the 12 lenses are the model; the four levers are a lossy, base-conditional heuristic
Per the locked-in framing (CLAUDE.md, 2026-07-10) and the recount evidence, per-lever confidence is
**non-uniform** and must be weighted accordingly:

- **B (core question preserved) — INERT.** Coded **`yes` on 34 of 34** scripts — zero variance, zero
  discriminating power. "Preserved past the cliffhanger" is ambiguous whenever the mate is revealed early
  but a separate question stays open (needed mechanism-specific coding in RCPI6612/6436/6436). **B carries
  no signal and should not be weighted at all** until redefined for tool use.
- **A (POV anchor) / C (irony) — SUGGESTIVE but CONFOUNDED.** Losing settings recur in WINNERS:
  `damon_dominant` in 5956/6370/2488/2675/6612/**2325**; `comfort` likewise. The cleanest counter-example is
  **RCPI2325** — `damon_dominant` + `comfort` (both "losing") yet the **best CPI in the entire corpus
  ($3.87)**. A/C do not decide outcomes on current data.
- **D (cliffhanger) — STRONGEST but BASE-CONDITIONAL.** The only lever with a clean documented explanatory
  loss is the single `soft_anticipation` case (**RCPI5125**, in fitp). But `soft_handextend` (the "losing"
  D) is the *normal winning ending* of `extended_rof` and sits in winners (5956, 6370, 6390). **Never read D
  without conditioning on base_id.**

**Bottom line:** the four levers explain **1 of 5** confidence-adequate losses (D, via 5125). The other 4
are not lever-explained (see §3). Report findings through the 12 lenses; treat the levers as a weak,
D-led, base-conditioned summary — not the spine.

---

## 3. What separates winners from losers (loser taxonomy — 5 confidence-adequate CPI-losses)
| Script | Verdict | base | CPI | Diagnosis |
|---|---|---|---|---|
| RCPI1624 | **KILL** | extended_rof | $7.57 | **PS-Q1 contract break** (named A3 exemplar). L1/L2/L4-driven; 25/TP cratered to 0.078. |
| RCPI5125 | REWORK | fitp | $6.82 | **Lever-explained (D)** — soft_anticipation vs winners' tension_injection. |
| RCPI4414 | REWORK | fitp | $6.05 | Model-unexplained-diffuse (paraphrase + lower beat-density). |
| RCPI4028 | REWORK | fitp | $6.07 | Model-unexplained-diffuse (same). |
| RCPI6129 | REWORK | extended_rof | $7.29 | Model-unexplained-diffuse (inserted dream+whipping interlude; near-twin of winner 6390). |

**Two load-bearing observations:**
1. **The four levers miss the biggest failure mode (contract break).** RCPI1624 is a KILL with C=`dread` and
   D=`tension_injection` at their *winning* settings — the four levers see nothing wrong; only L1/L2/L4 (PS
   science / Q1 architecture / contract chain) catch the PS-Q1 contract break. (Logged as tool-weighting
   input; the 12-lens structure itself is fixed forever — CLAUDE.md 2026-07-14.)
2. **The residual is "pacing/beat-density," and it is only ever a RESIDUAL.** All 3 diffuse REWORKs
   (4414/4028/6129) name it — but only where a genuine sub-lever dig came up empty on everything else. It
   has **no positively-confirmed diagnostic power**; any A4 test must check whether it predicts on its own,
   not whether it remains the fallback label (CHANGELOG 2026-07-14).

---

## 4. Base-conditionality is real — CPI clusters by base (Medium+ only)
| Base | n | CPI range | median | note |
|---|---|---|---|---|
| **rof** | 5 | **$4.41–$4.90** | **$4.68** | tightest, cheapest, lowest-variance base (all 5 cluster cheap) |
| fitp | 12 | $4.16–$6.82 | $4.69 | wide; the REWORK losses (5125/4414/4028) live here |
| **extended_rof** | 8 | **$3.87–$7.57** | $5.82 | highest-variance: holds BOTH the cheapest script (2325 $3.87) AND a KILL (1624 $7.57) |
| none_q1_short | 2 | $6.09–$7.99 | $7.04 | expensive (Q1-shorts) |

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
Of 34 coded, only **27 are Medium+**, and of those, the confidence-adequate loss set is just **5** scripts
(§3). Half of all non-winners historically were Low-confidence. **The reliable model rests on a small,
mostly-A0 base** — which is exactly why the A4 stress-test (below) is the real test, not this synthesis.

---

## 10. Open items / next steps
1. **A4 stress-test batch** — the decisive test. The four-lever model already largely failed A4 once; the
   12-lens read + merge_contracts + the KILL/contract-break lens (L1/L2/L4) have not yet faced a held-out A4
   sample. This gates any "validated" claim.
2. **RCPI6200 / RCPI6372** — the 2 `partial_batch2_flagged` rows; 6200 → extended_rof (not fitp) when coded.
3. **rof 3rd concept** (optional) — RCPI2469/2550/2657/3193/3223/3239 to firm up the rof generalization.
4. **Systematic 1.000-tail-Jaccard scan** (§8) — not yet run.
5. **216 not_started** — the bulk of the dataset is still uncoded.
6. **⚠ CANON INTERPRETATION — the fitp war-freeze "WHERE IS MY MATE?!" beat (needs Abhi's ruling).** Six
   fitp scripts share the *identical* ending beat — Damon roars "Mine"/"WHERE IS MY MATE?!" with Caden &
   Maya on-scene, but **after Talia has crawled away (she is absent/unnamed at the roar)**. It is coded
   **inconsistently**: `canon_violation:mate_reveal_to_betas` in **RCPI3249, RCPI4869, RCPI3931, RCPI5761**
   (all `(canon_flag)`) but **clean/watch** in **RCPI4272, RCPI4064**. (Verified 2026-07-14 by reading the
   endings; 3249's own wiki even notes "the script does not show Caden/Maya's explicit on-page realization.")
   - **The interpretive question:** does a public roar that Damon *has* a mate — Talia absent, unnamed —
     count as the betas "learning **Talia** is Damon's mate"? Genuinely ambiguous; prior coding split 4-2.
   - **Recommendation: resolve toward CONSISTENT FLAGGING (upgrade RCPI4272/4064 to carry the flag), NOT
     downgrading the four.** Rationale: (a) the CLAUDE.md canon philosophy favors disclosure ("flag when in
     doubt"; the flag discloses without downgrading the verdict); (b) the "(canon_flag) is permanent, never
     stripped" rule means downgrading the four would collide with a permanent rule, whereas adding the flag
     to two is purely additive; (c) it matches the majority prior read. **This is additive disclosure, not a
     strip — but it changes two prior WINNER verdicts to WINNER (canon_flag), so it needs your explicit OK.**
   - **Clean distinction to adopt regardless:** the *public war-freeze roar* (Talia unnamed) is the
     ambiguous case; Damon *directly telling* the betas "[Talia] is my mate" (RCPI2574 l.36/55; RCPI1624
     l.509) is an unambiguous `canon_violation` and stays flagged. Only the roar-type is in question here.
   - Status: **NOT changed unilaterally** — my premature downgrade of 5761 was reverted; all six left as
     originally coded pending your ruling.

---

## 11. Honest headline
On reliable data, the current model **describes** the A0 winner space and a handful of losses, but it does
**not** yet predict CPI: B is inert, A/C are confounded, D is base-conditional, the largest failure mode
(contract break, RCPI1624) is invisible to the levers, and 3 of 5 losses are diffuse. The most robust
empirical facts are structural, not lever-based: **base-conditionality** (rof cheap/tight; extended_rof
high-variance), **gates ≠ CPI**, and **confidence-gating doing heavy lifting**. Treat every lever claim as a
hypothesis awaiting the A4 stress-test.
