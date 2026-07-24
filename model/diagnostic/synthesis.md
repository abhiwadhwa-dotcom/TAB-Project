# TAB Creative Science — Synthesis (state of the model)

> **⚠ PARTIAL BACKFILL — 2026-07-22 (Cinderluna synthesis):** §1, §2 (bottom line), §3, §4, §9, and §10
> updated. **§5 through §8 and §11 still reflect the 34-script analysis (2026-07-14).** They remain
> accurate for the scripts they cover but do not yet incorporate the full 72-script corpus.
> Do not cite §5-§8 figures as reflecting the full corpus.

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
*(Updated 2026-07-23 — Magic Mirror synthesis pass. Corpus state unchanged at 72 coded / 180 not_started.)*

**72 coded** (`lens_complete_verified`), **180 not_started**. **65 Medium / 7 Low** confidence — the
confidence gate held (all 7 Low → `INCONCLUSIVE`; every Medium carries a real verdict).

**Base_id (coded):**
fitp 36 · extended_rof 24 · rof 5 · mtva 3 · none_q1_short 2 · broken_prophecy_reveal 1 · extended_rof_unverified 1

**Verdicts (coded):**
| Verdict | Count | Notes |
|---|---|---|
| WINNER | 16 | 11 clean + 5 canon_flag |
| REWORK | 33 | 12 clean + 17 canon_flag + 4 variant labels (−2 from rev.8: RCPI3213 + RCPI3798 moved to SCALE-WATCH) |
| SCALE-WATCH | 14 | 8 clean + 3 canon_flag + 2 archetype_vs_cpi_inversion + 1 provisional_base (RCPI3798) |
| KILL | 2 | both canon_flag |
| INCONCLUSIVE (low_confidence) | 7 | all Low-spend |

**A0 winners coded: 21 · A4 losers coded: 48 · Other archetypes: 3**

**Synthesis passes completed:** Phase 1 (2026-07-17): Wolfering Heights, MTVA, Damon's Attic. Phase 2 (2026-07-22–23): Cinderluna ✅, Pack_Trial ✅, Oracle ✅, Broken_Prophecy ✅, Magic Mirror ✅, Broken Necklace ✅, Diadom ✅, cinderella_attic_wolfless ✅. **All overdue Phase 2 synthesis passes complete.**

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

**Bottom line (updated 2026-07-23):** the four levers now explain **2 of 15 distinct-concept** confidence-adequate losses: D (via RCPI5125 — cleanest natural experiment in the dataset, Q1-identical to winners with only the cliffhanger changed) and C (via RCPI5344 — comfort-irony PS on same Cinderluna family, D correct, best within-concept isolation of C to date). The other 13 concepts are not lever-explained (see §3). Of those 13: 3 are diffuse/model-unexplained ({4414≈4028}, 6129, 2248), 1 is sub-lever (narration-person, RCPI6372), 2 are KILLs/contract-breaks (1624 + 4042), 4 are concept-level ceilings with all levers correct (5030, 5122, 5438, 4173), 2 are retention-failure dominant (2469, 2129), 1 is Lever A/body-POV (2172). Report findings through the 12 lenses; treat the levers as a weak, D-led, base-conditioned summary — not the spine.

---

## 3. What separates winners from losers (loser taxonomy — rev.11: 17 scripts = **16 distinct Q1 concepts**)
> **Concept-count correction (2026-07-14, per the distinct-Q1-concept standing rule):** RCPI4028 and
> RCPI4414 are **near-twins (full-body Jaccard 0.881)** → they count as **ONE** concept, not two.
> **Rev.5 update (2026-07-17, Phase 1 synthesis):** +RCPI6372 (Damon's Attic, 5th concept) + RCPI2248
> (MTVA, 6th concept). Wolfering Heights TEST holdout (RCPI4274/4435) excluded from tally per holdout rules.
> **Rev.6 update (2026-07-22, Cinderluna synthesis):** +RCPI5344 (Cinderluna matchmaker-Q1 variant, 7th concept) — Lever C wrong (comfort-irony PS), D correct (war-freeze). First lever-C loss in the tally.
> **Rev.7 update (2026-07-22, Pack_Trial synthesis):** +3 concepts (8th: cooking-contest Pack_Trial RCPI5030; 9th: wolfsbane-phantom-pain RCPI5122; 10th: Moon-Goddess-curse RCPI4042). Pack_Trial TERMINAL confirmed — concept-level ceiling exists above the four-lever framework.
> **Rev.8 update (2026-07-22, Oracle synthesis):** +3 concepts (11th: serpent-oracle RCPI5438; 12th: villain-origin-oracle RCPI2469; 13th: seer-blood-ritual RCPI2129). Oracle TERMINAL confirmed. Key distinction: Oracle's dominant failure is RETENTION (V_Comp/V_OCC fail in 4/5 scripts), not just conversion. Repetitive suffering arc drives completion dropout.
> **Rev.9 update (2026-07-23, Broken_Prophecy synthesis):** +2 concepts (14th: dual-thread oracle Q1 on fitp RCPI4173; 15th: origin-myth Q1 RCPI2172). **NOT terminal** — RCPI4272 is an A0 winner on fitp ($4.86). RCPI3213 ($4.91) is archetype_vs_cpi_inversion-excluded (effective tie with winner, 1.010×, SCALE-WATCH). Key finding: 2 more scripts with all-levers-winning but conversion failing (RCPI3798 SCALE-WATCH + RCPI4173 REWORK) — concept-level ceiling pattern confirmed in a 2nd viable family. Within-fitp discriminator is model-unexplained (opening device, beat density candidate).
> **Rev.10 update (2026-07-23, Diadom synthesis):** +1 concept (16th: Diadom extended_rof RCPI6129). Cleanest natural experiment in dataset: RCPI6129 vs winner RCPI6390 — 77% paragraph-identical, IDENTICAL four levers, differ ONLY on CTRxCTI. Sub-lever discriminator IDENTIFIED: RCPI6129 inserts a dream+whipping episode between diadem reveal and Damon arrival, delaying the mate-payoff → CTRxCTI 0.00422 FAIL (winner 0.00628 PASS). L7-H upgraded to Suggestive (N=2 concepts: Cinderluna + Diadom). Lever D confirmed base-conditional for extended_rof (winner uses soft_handextend). RCPI6194 (Low-conf) corroborates with additional colder mate-payoff discriminator.
> **Rev.11 update (2026-07-23, cinderella_attic_wolfless synthesis):** +1 concept (16th distinct clean addition → **RCPI4641**, cinderella_attic_wolfless Q1 on fitp). All 4 levers at winning settings (talia_suffering/yes/dread/tension_injection), V_Q1 PASS, V_comp PASS — clean-regime CTRxCTI 0.00414 FAIL. Third distinct Q1 concept family with all-levers-winning but conversion failing — **L11-D upgraded Provisional → Suggestive** (N=3 families: Pack_Trial + Broken_Prophecy + cinderella_attic_wolfless). **Duplicate row correction:** the brief RCPI6129 row present at position 6 (from before the rev.10 detailed entry was added at position 17) has been removed; the detailed rev.10 entry is the authoritative row. Net: 17 scripts / 16 distinct Q1 concepts (unchanged count, corrected composition).

| Script | Verdict | base | CPI | Diagnosis |
|---|---|---|---|---|
| RCPI1624 | **KILL** | extended_rof | $7.57 | **PS-Q1 contract break** (named A3 exemplar). L1/L2/L4-driven; 25/TP cratered to 0.078. |
| RCPI5125 | REWORK | fitp | $6.82 | **Lever-explained (D)** — soft_anticipation vs winners' tension_injection. Q1-identical to winners; only tail differs. Cleanest D natural experiment in dataset. |
| RCPI4414 | REWORK | fitp | $6.05 | Model-unexplained-diffuse (paraphrase + lower beat-density). |
| RCPI4028 | REWORK | fitp | $6.07 | Model-unexplained-diffuse (same; near-twin of 4414 = 1 concept). |
| RCPI5344 | REWORK (canon_flag) | fitp | $8.45 | **Lever-explained (C)** — comfort-irony PS pre-spoils mate fate; D correct (war-freeze tension_injection). Cinderluna matchmaker-Q1 variant. Best within-concept isolation of C yet: same family, same base, same D → only C differs from dread-irony winners. |
| RCPI6372 | REWORK | extended_rof | $7.609 | **Named mechanism (L6, outside levers)** — narration-person instability: 1st→3rd POV switch at merge boundary. Natural experiment vs winner RCPI6370 ($5.91, stable 1st-person). First Medium-conf data point for this mechanism (Damon's Attic concept). |
| RCPI2248 | REWORK | mtva | $4.29 | **Model-unexplained-diffuse** — all 4 levers at winning settings; OCC + CTRxCTI both fail. No A0 MTVA anchor for comparison. Family-level conversion weakness suspected. |
| RCPI5030 | REWORK | fitp | $5.58 | **Concept-level ceiling (Pack_Trial).** All 4 levers matching winning settings (talia_suffering / yes / dread / tension_injection) — model would predict a winner; script is A4. Cooking-contest Pack_Trial concept (1 concept, 6 scripts across 2 bases): ZERO wins on either base. This is the cleanest demonstration that the four-lever framework has no diagnostic power within terminal-territory concepts. L10 natural experiment: RCPI4907 (Damon-sensory PS, $4.93) vs RCPI4929 (comfort PS, same body, $6.63) — 25.6% CPI gap attributable to PS variant alone, but PS optimisation cannot rescue a terminal concept. |
| RCPI5122 | REWORK (canon_flag) | fitp | $6.61 | **Lever-partially-explained (C + A confounded).** Wolfsbane-phantom-pain Pack_Trial concept. Comfort irony + split_pov both in losing positions; war-freeze cliffhanger (D correct). C and A confounded — not a clean C isolation (RCPI5344 is the cleaner C experiment). Canon flag: mate_reveal_to_betas via fitp war-freeze. |
| RCPI4042 | **KILL** (canon_flag) | fitp | $8.05 | **Concept-level ceiling — structural body failure.** Moon-Goddess-curse + Dungeon_Captivity Q1 concept. All 4 levers at winning positions; both v_comp AND v_ctrxcti FAIL (mixed-fail KILL). Extended repetitive dark-valley (suicidal ideation ×4, repetitive abuse cycles) → completion failure precedes conversion failure. Worst CPI in Pack_Trial family. No lever fix possible — concept and body structure both wrong. |
| RCPI5438 | REWORK | fitp | $5.63 | **Lever-partially-explained (C).** Serpent-Oracle concept (3 scripts = 1 concept). A=talia_suffering / B=yes / C=comfort / D=tension_injection — only C in losing position. CTRxCTI 0.00403 FAIL in clean regime. Closest cross-concept C isolation to date (only lever C wrong), but concept is terminal so isolation is imperfect — can't rule out concept-ceiling attribution. Best-in-family Oracle performance by far ($5.63 vs next-best $5.75). |
| RCPI2469 | REWORK (mixed-fail) | fitp | $5.75 | **PS-framing break + retention failure.** Villain-origin-oracle Q1 (Edward murders parents, wolf-binding ritual). Villain-declaration PS creates genre-frame mismatch (power drama → romance pivot). V_Comp FAIL (ratio 0.885) — not clean-regime. Delayed first-warmth contact (80-85% mark) as completion drain mechanism. A=damon_dominant (losing) + PS mismatch (losing). |
| RCPI2129 | REWORK (mixed-fail) | extended_rof | $6.52 | **All four levers in losing positions.** Seer-blood-ritual Oracle (Cassandra blood ritual on Damon, 3-day countdown). A=damon_dominant / B answered early (mate ID confirmed ~55%) / C=comfort / D=soft_anticipation — every lever wrong simultaneously. V_OCC catastrophically fails (0.429 vs ~0.68 threshold). Talia's suffering is REPORTED not experienced throughout. Most extreme multi-lever-wrong failure in the dataset. |
| RCPI4173 | REWORK (model-unexplained, canon_flag) | fitp | $6.29 | **Concept-level ceiling within a VIABLE family.** Dual-thread oracle Q1 (RCPI3798+4173 near-twin pair = 1 concept; Q1 8-gram Jaccard=1.00). ALL 4 levers: A=talia_suffering / B=yes / C=dread / D=tension_injection (war-freeze) — all in winning positions. V_Q1 PASS, V_Comp PASS (ratio 0.931, borderline), CTRxCTI 0.00297 FAIL in clean regime. Canon flag: mate_reveal_to_betas (RCPI4173) + 11 named characters. **The same Q1 concept WINS on fitp (RCPI4272, $4.86)** — this is a within-concept, within-base failure where all levers are identical and the 4-lever model predicts a winner but gets a loser. CTRxCTI gap: RCPI4272 0.00540 vs RCPI4173 0.00297. Execution-level discriminator not identified (opening device: Prophecy vs Marcy_abuse; beat density: untested). |
| RCPI2172 | REWORK | extended_rof | $7.22 | **Lever A partially explains; tonal mismatch amplifies.** Origin-myth Q1 (abandoned baby, wolves won't strike, 19-year flash-forward, temple prayer). A=split_pov with Damon-dominant middle section (explicit sexual encounters with Marcy/Nora); C=dread; D=tension_injection (sacrifice altar cliffhanger). Q1 register is mythic/spiritual; base delivers crude adult content early (Damon: "Pick up your panties and get out") — tonal mismatch drives conversion failure. CTRxCTI 0.002585 FAIL (half the ~0.0052 benchmark) in clean regime. Script is 71.47 min (12,150 words) — longest in family; length/fatigue compound the issue. Origin-myth Q1 is a distinct concept from the dual-thread oracle Q1; N=1 insufficient to declare terminal. |
| RCPI6129 | REWORK | extended_rof | $7.29 | **Sub-lever execution (episode insertion delays mate-payoff).** Diadom Q1 concept. 77% paragraph-identical to A0 winner RCPI6390; IDENTICAL four levers (talia_suffering/yes/comfort/soft_handextend). SINGLE text difference: inserts silver-wolf dream beat + midnight Edward-whipping episode between diadem reveal and Damon arrival, delaying the mate-payoff. CTRxCTI: winner 0.00628 PASS vs RCPI6129 0.00422 FAIL (V_Comp passes in BOTH — clean-regime conversion failure for 6129). All retention gates pass; conversion alone fails. **This is the cleanest controlled natural experiment in the dataset**: levers, Q1, base, PS, cliffhanger all held constant; only the narrative pacing/episode between the diadem spectacle and the mate-payoff differs. L7-H mechanism: added episode = delayed mate-payoff = CTRxCTI FAIL. The four-lever model has no lever to point at — sub-lever execution is the only differentiator. |
| RCPI4641 | REWORK (canon_flag) | fitp | $6.30 | **Concept-level ceiling within a viable family (L11-D pattern).** cinderella_attic_wolfless Q1 on fitp. ALL 4 levers at winning settings: A=talia_suffering / B=yes / C=dread / D=tension_injection (war-freeze). V_Q1 PASS, V_comp PASS — clean-regime CTRxCTI 0.00414 FAIL (Medium-conf, $151 spend). The 4-lever model predicts a winner; script is REWORK. **Third distinct Q1 concept family** (after Pack_Trial RCPI5030 fitp and Broken_Prophecy RCPI4173 fitp) where all levers match winning settings but conversion fails — confirms L11-D is a systematic model blind spot, not a one-off. Sibling RCPI4561 (extended_rof, all levers winning on extended_rof including D=soft_handextend, CPI $6.09 vs same-Q1 winner RCPI2325 $3.87 — within-concept anomaly unexplained). Sibling RCPI5782 (extended_rof, lever-D wrong — tension_injection instead of winning soft_handextend + A=split_pov; partially lever-explained). |

**Six load-bearing observations:**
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
4. **Lever C now has its best isolation (NEW — 2026-07-22, Cinderluna synthesis).** RCPI5344 (comfort-irony
   PS, D correct war-freeze) vs RCPI5761/4787 (dread-irony, same base, same cliffhanger type) → CTRxCTI fails
   for 5344. This is the first within-concept, same-D comparison that isolates C. Still N=1 concept (Suggestive
   tier unchanged — confounders from extended_rof A0 winners remain). But it is the strongest C evidence to date.
5. **Concept-level ceilings exist and the four-lever framework cannot see them (NEW — 2026-07-22, Pack_Trial
   synthesis).** RCPI5030 and RCPI4042 have all four levers in winning positions yet are A4 failures — the
   framework predicts a winner and is wrong. Pack_Trial is TERMINAL across 3 distinct Q1 concepts, 2 bases,
   8 Medium-conf coded scripts. The L11 (concept/setting family) verdict supersedes the lever-level read when
   the concept territory itself is wrong. Any tool or diagnostic that reads levers without first checking L11
   family verdict will misclassify terminal-territory scripts as fixable REWORKs. **cinderella_attic_wolfless
   synthesis (2026-07-23) adds RCPI4641 as the 3rd distinct Q1 concept family with this all-levers-winning
   but conversion-failing profile in a VIABLE family — L11-D upgraded Provisional → Suggestive (N=3 families:
   Pack_Trial + Broken_Prophecy + cinderella_attic_wolfless). Candidate mechanism remains beat-density / opening
   device quality; none is yet isolated.**
6. **Retention failure is a distinct and worse failure mode than conversion failure (NEW — 2026-07-22, Oracle
   synthesis).** Oracle scripts fail predominantly at the RETENTION layer (V_Comp and/or V_OCC) — 4 of 5
   Oracle coded scripts fail before conversion is even evaluable. The best Oracle performer (RCPI5438) barely
   holds completion (96.2% of benchmark) and still fails conversion (CTRxCTI FAIL). The failure mechanism
   within the concept is the body's repetitive suffering arc: abuse→Sylvie-reassurance cycles repeated without
   escalation, plus multiple suicidal-ideation scenes at uniform emotional register = completion dropout. This
   is a distinct failure mode from Pack_Trial's lever-level conversion failure: Oracle fails BEFORE the
   conversion gate; Pack_Trial fails AT the conversion gate. These require different diagnostic treatments.

---

## 4. Base-conditionality is real — CPI clusters by base (Medium+ only)
*(Updated 2026-07-22 with full 72-script coded dataset. rof unchanged. fitp and extended_rof fully recounted.)*

| Base | n | CPI range | median | note |
|---|---|---|---|---|
| **rof** | 5 | **$4.41–$4.90** | **$4.68** | tightest, cheapest, lowest-variance base (all 5 cluster cheap) |
| fitp | 34 | $4.12–$9.18 | $6.07 | wide; A0 winners cluster $4.12–$5.13, A4 losses spread $5.36–$9.18. Median rose from $4.69 (34-script read) as A4 losers added |
| **extended_rof** | 19 | **$3.87–$7.61** | $6.09 | highest-variance: holds BOTH the cheapest script (2325 $3.87) AND a high-CPI REWORK (6372 $7.61). Median rose from $5.82 as more A4 losers added |
| none_q1_short | 2 | $6.09–$7.99 | $7.04 | expensive (Q1-shorts) |
| **mtva** | 3 | $4.06–$5.02 | $4.29 | confirmed base 2026-07-17; all 3 A4, zero wins — no A0 anchor yet; CPI range tight but conversion structurally fails |

`rof` is the most reliably cheap base; `extended_rof` is high-variance (the same base yields the best and
among the worst). For fitp, the winner zone ($4.12–$5.13) is clean but the distribution has a long right tail of A4 losses. This is the empirical face of D's base-conditionality: a `soft_handextend` ending is fine (even optimal) in extended_rof but a `soft_anticipation` in fitp (5125) is a loss.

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
*(Updated 2026-07-23)*

Of **72 coded, 65 are Medium+** and 7 are Low (all Low → INCONCLUSIVE). The **confidence-adequate loss set**
is now **17 scripts / 16 distinct Q1 concepts** (§3 rev.11) — expanded from rev.4 (4 concepts) through Phase 1
synthesis (concepts 5–6), Cinderluna synthesis (concept 7), Pack_Trial synthesis (concepts 8–10), Oracle
synthesis (concepts 11–13: serpent-oracle / villain-origin-oracle / seer-blood-ritual), Broken_Prophecy
synthesis (concepts 14–15: dual-thread oracle RCPI4173, origin-myth RCPI2172), Diadom synthesis
(concept 16: Diadom extended_rof RCPI6129 — sub-lever episode insertion delays mate-payoff), and
cinderella_attic_wolfless synthesis (same count 16 concepts, corrected composition: duplicate RCPI6129 row removed,
RCPI4641 added as 16th clean distinct concept). Of these 16 concepts:
**2 lever-explained:** RCPI5125 (D — soft_anticipation on fitp), RCPI5344 (C — comfort-irony PS).
**2 diffuse/model-unexplained:** {4414≈4028} (Cinderluna near-twin pair, 1 concept), RCPI2248 (MTVA, all levers winning).
**2 sub-lever execution (L7-H Suggestive tier):** RCPI6372 (narration-person instability), RCPI6129 (episode insertion delays mate-payoff).
**2 KILLs/contract-breaks:** RCPI1624 (PS-Q1 contract break), RCPI4042 (Pack_Trial Moon-Goddess-curse — all levers winning + KILL).
**3 concept-level ceiling with ALL levers winning (L11-D — Suggestive, N=3 families):** RCPI5030 (Pack_Trial fitp), RCPI4173 (Broken_Prophecy fitp), RCPI4641 (cinderella_attic_wolfless fitp).
**2 lever-partially-explained (C or A in losing position):** RCPI5122 (wolfsbane-phantom-pain: C=comfort + A=split_pov), RCPI5438 (serpent-oracle: C=comfort, otherwise winning).
**2 retention-failure dominant:** RCPI2469 (villain-origin-oracle, mixed-fail), RCPI2129 (seer-blood-ritual, all levers losing).
**1 Lever A/body-POV partially explained:** RCPI2172 (origin-myth, A=split_pov + tonal mismatch).
Total: 2+2+2+2+3+2+2+1 = **16 concepts** ✓.
**The reliable model rests on a small but growing base — all overdue Phase 2 synthesis passes are now complete.
The A4 stress-test batch is the next decisive gate.**

---

## 10. Open items / next steps
*(Updated 2026-07-22)*

1. **Family synthesis passes — Phase 1 DONE (2026-07-17). Phase 2 in progress.** ~~Wolfering Heights, MTVA, Damon's Attic~~ (Phase 1 complete). ~~**Cinderluna** — DONE 2026-07-22~~ — 3 discriminators. ~~**Pack_Trial** — DONE 2026-07-22~~ — terminal confirmed (3 concepts, 0 wins on 2 bases). ~~**Oracle** — DONE 2026-07-22~~ — terminal confirmed (3 concepts, 0 wins on 2 bases; retention failure dominant). ~~**Broken_Prophecy** — DONE 2026-07-23~~ — NOT terminal (RCPI4272 A0 winner on fitp). RCPI3213 archetype_vs_cpi_inversion (excluded from loss tally). Concept-level ceiling confirmed in 2nd viable family (RCPI4173). ~~**Magic Mirror** — DONE 2026-07-23~~ — Viable fitp (RCPI3931 A0 $4.52). RCPI3963 (near-identical to winner, all levers same) has UNEXPLAINED completion gap (0.79× vs 1.17×) — not script-attributable. RCPI4013: C=comfort + 52-min length → completion failure, C confounded. ~~**Broken Necklace** — DONE 2026-07-23~~ — Viable rof (3 A0 winners $4.41–$4.90). RCPI3194 archetype_vs_cpi_inversion (A4 archetype, CPI $4.63 = BEST in family, excluded from loser tally). ALL 4 coded rof scripts have IDENTICAL levers (damon_dominant/yes/comfort/tension_injection) — 4-lever model cannot discriminate within this family. Within-rof discriminator: execution quality (Damon sexual detours + added rival Nora in disputed RCPI3256). RCPI4952 fitp = base_mismatch ($6.40, 37% worse). Adds rof challenger concepts to L6-A and L6-C. ~~**Diadom** — DONE 2026-07-23~~ — Viable extended_rof (RCPI6390 A0 $4.91). Cleanest controlled natural experiment in dataset: RCPI6390 vs RCPI6129 (77% para-identical, identical levers, split ONLY on CTRxCTI 0.00628 vs 0.00422). Discriminator: RCPI6129 inserts dream+whipping episode between diadem reveal and Damon arrival → delays mate-payoff → conversion FAIL. L7-H upgraded to Suggestive (N=2 concepts). RCPI6129 added to §3 loss table (rev.10, 16th concept). fitp = base_mismatch confirmed. ~~**Phase 2 remaining:** cinderella_attic_wolfless.~~ ✅ **DONE 2026-07-23** — NOT terminal. Heterogeneous family (3 distinct failure modes). L11-D Suggestive (N=3 families). **All Phase 2 synthesis passes complete.**
2. **Backfill 4 new columns** — ~~all 72 coded scripts have `to_extract`~~ Cinderluna (10) + Pack_Trial (8) + Oracle (5) + Broken_Prophecy (6) + Magic Mirror (3) + Broken Necklace (5) + Diadom (4) now backfilled (2026-07-22/23). All other families remain `to_extract` — filled during each family's synthesis pass.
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
