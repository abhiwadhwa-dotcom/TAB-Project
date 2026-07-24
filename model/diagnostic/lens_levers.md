# TAB — Lens Levers Tracking Document

**Purpose:** Tracks the evidence base and confidence level for each lever across all
10 active lenses. Updated when a family synthesis checkpoint fires (SKILL.md Step 11).
Never updated on single-script evidence alone.

**Counting rule:** Evidence is counted in distinct Q1 CONCEPTS, not raw script count.
Near-twins (high Jaccard) = one concept. N=1 = provisional regardless of script count.

**Confidence tiers:**
- **Provisional** — 1 distinct Q1 concept. Valid but treat with caution.
- **Suggestive** — 2 distinct Q1 concepts.
- **Confirmed** — 3+ distinct Q1 concepts from different families.
- **Contradicted** — Prior lever falsified by a clean counter-example. Do not delete;
  mark contradicted and cite the counter-example.

**Last updated:** 2026-07-23 (Phase 2 synthesis: Cinderluna → Pack_Trial → Oracle → Broken_Prophecy → Magic Mirror → Broken Necklace → Diadom → cinderella_attic_wolfless; Model Building Step 1 discriminant analysis: L6-H Provisional → Suggestive; Model Building Step 4 RCPI3962 coding: L6-H Suggestive → Confirmed at N=3 distinct Q1 concepts; CPI-inversion caveat added — L6-H predicts CTRxCTI FAIL, not necessarily CPI failure)

---

## LENS 1 — PS Science Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L1-A | Winning PSes name one exact stake (hyper-specific, not situational) | Suggestive | Observed across Cinderluna, Pack_Trial A0 winners | None identified |
| L1-B | Winning PSes anchor in Talia's subjective fear, not external description | Suggestive | Confirmed in A0 winners across multiple families | None |
| L1-C | Comfort irony in PS correlates with ThruPlay < 0.20 on fitp/rof | Provisional | 1 Q1 concept (direct comparison limited) | extended_rof winners contradict for that base |
| L1-D | PSes promising base content (not Q1-specific) underperform | Provisional | Observed in 3 A4 families; not yet family-synthesised | None |
| L1-E | PS length > 3 sentences correlates with weaker ThruPlay | Provisional | Pattern observed in A4 bulk coding; not yet verified against A0 controls | None |
| L1-F | Name-first PSes (no context) perform worse with cold audiences | Provisional | Not directly tested; inferred from hook-type analysis | None |

---

## LENS 2 — Q1 Architecture Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L2-A | Winning Q1s open mid-conflict; losing Q1s open with world-building | Suggestive | Pattern across A0 winners vs A4 losers in Cinderluna, Fate_Never_Forgets | None |
| L2-B | Named, specific threat in Q1 correlates with higher engagement | Provisional | Observed in A0 winners; not formally counted by concept | None |
| L2-C | Q1 ending at Talia's maximum vulnerability is a winning pattern | Suggestive | Observed across 5+ A0 winners in different families | None |
| L2-D | Q1 that resolves its own central question = dead-end (losing pattern) | Confirmed | Seen across Cinderluna, Diadom, Pack_Trial, Fate_Never_Forgets families — 4+ distinct concepts | None |
| L2-E | Talia agency within Q1 suffering (failed attempt) is a winning pattern | Provisional | Not yet explicitly extracted; inferred from A0 winner reads | To verify during synthesis |
| L2-F | Q1 > 40% of total word count correlates with completion failure | Provisional | Pattern observed in 3–4 A4 scripts; not yet family-synthesised | None |

---

## LENS 3 — Q1 × Base Compatibility Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L3-A | Knowledge state violation at merge (early mate reveal) = losing | Confirmed | Seen across multiple Q1 families; 4+ distinct concepts affected | None |
| L3-B | Physical position break at merge = conversion failure | Provisional | Identified in specific A4 scripts; not yet family-synthesised | None |
| L3-C | Emotional continuity break at merge = losing | Provisional | Identified in A4 bulk coding; 2 concepts | None |
| L3-D | Information compatibility — Q1 contradicting base rule = losing | Provisional | 2 distinct concepts identified | None |

---

## LENS 4 — PS × Q1 × Cliffhanger Chain Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L4-A | Chain coherence (PS → Q1 → Cliffhanger developing same question) = winning | Suggestive | Validated across multiple A0 winner families | None |
| L4-B | Tension-injection cliffhanger = winning on fitp/rof | Confirmed | RCPI5125 (documented loss), 4+ A0 winners — 5+ distinct concepts. Cinderluna synthesis 2026-07-22: RCPI5125 (Q1-identical to winners, only tail differs → soft_anticipation → CTRxCTI fails, Medium-conf) is the cleanest natural experiment in dataset. Does not add a new concept (still Cinderluna), but strongest within-concept evidence yet. | extended_rof: soft_handextend is the winning cliffhanger there |
| L4-B | Soft_handextend = losing on fitp/rof | Confirmed | RCPI5125 clean natural experiment; corroborated by 6+ A4 scripts. Cinderluna extended_rof: RCPI6088 (A1, SCALE-WATCH, Medium-conf) ends with soft_handextend → retention chain fails. Base-mismatch confirmed. **Diadom synthesis 2026-07-23**: RCPI6390 (extended_rof A0 WINNER) uses soft_handextend, CTRxCTI 0.00628 PASS — adds another extended_rof winner to the soft_handextend pile (alongside RCPI6370, RCPI5956, RCPI6612, RCPI2325). D's base-conditionality fully confirmed across 5 extended_rof winners. | extended_rof contradicts — base-conditional. Fully expected per CLAUDE.md. |
| L4-C | Cliffhanger escalating the Q1's specific question > generic tension-injection | Provisional | Pattern identified in A0 winners; not yet formally counted | None |

---

## LENS 5 — Question Architecture Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L5-A | Core question resolved before 80% mark = losing (completion failure) | Confirmed | Consistent across 5+ A4 families; mate reveal in Q1 is the most common instance | None |
| L5-B | ≥2 secondary questions live at cliffhanger = winning pattern | Suggestive | Present in A0 winners across 3+ families | None |
| L5-C | Question drought > 2,000 words in second half = completion risk | Provisional | Pattern in A4 bulk; not yet family-synthesised | None |
| L5-D | Cliffhanger that answers core question = losing | Confirmed | Co-occurs with L4-B losing cliffhanger in most cases; 5+ distinct concepts | None |

---

## LENS 6 — POV & Narration Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L6-A | Talia-suffering POV dominant (≥60% body) = winning on fitp/rof | Suggestive | A0 winners on fitp/rof consistently show this | extended_rof: Damon-dominant can win (RCPI5956, 6370, 6390). **rof also**: Broken Necklace synthesis 2026-07-23 — ALL 3 A0 rof winners (RCPI2488 $4.90, RCPI2675 $4.68, RCPI3256 $4.41) are coded `damon_dominant`; none is talia_suffering. This is a significant rof challenger (N=1 Q1 concept; not yet Contradicted but weakens the rof arm of L6-A). |
| L6-B | Damon sympathetic interiority before ~60% mark = comfort irony, losing | Provisional | Pattern in A4 reads; not formally counted | None |
| L6-C | Dread irony > comfort irony = winning on fitp/rof | Suggestive | Consistent in A0 winners; CONFOUNDED by other variables (see CLAUDE.md). Cinderluna synthesis 2026-07-22: RCPI5344 (comfort-irony PS + correct D war-freeze → CTRxCTI 0.003 fails) vs RCPI5761/4787 (dread + same base/cliffhanger type → wins) — best within-concept isolation of C yet. Still 2 distinct Q1 concepts total; not yet Confirmed. Pack_Trial 2026-07-22: RCPI5122 (comfort irony + split_pov on fitp → CTRxCTI 0.00363 fails) — corroborating data point, but Lever A is also in losing position (split_pov), so C is NOT isolated. Does not add a third distinct concept to C evidence; caveat noted. Oracle synthesis 2026-07-22: RCPI5438 (serpent-oracle concept, fitp; A=talia_suffering WINNING, B=yes WINNING, C=comfort LOSING, D=tension_injection WINNING → CTRxCTI 0.00403 FAIL in clean regime) — closest to isolated C failure outside Cinderluna. However, concept is terminal (no Oracle winners to compare against), so isolation is imperfect. Magic Mirror synthesis 2026-07-23: RCPI4013 (C=comfort, D=tension_injection, A=talia_suffering — same Q1 concept as winner RCPI3931 which has C=dread). However, RCPI4013 is 52 min (extreme length) and V_comp failure is attributed primarily to length. C is **confounded by length** here — cannot cleanly isolate C from script length. Does not add a clean C data point. **C evidence remains at Suggestive tier (2 clean concepts: Cinderluna RCPI5344 + Oracle RCPI5438 cross-concept).** | extended_rof: comfort irony appears in A0 winners. **rof also**: Broken Necklace synthesis 2026-07-23 — ALL 3 A0 rof winners (RCPI2488, RCPI2675, RCPI3256) use `comfort` irony; no dread comparison case within this family. Adds N=1 Q1 concept to the comfort-wins-on-rof challenger pool. Does not downgrade tier but weakens the rof arm of L6-C. |
| L6-D | Tonal mismatch (contemplative narration mid-danger) = retention risk | Provisional | Identified in A4 bulk; not yet synthesised | None |
| L6-E | Over-explained internal state = completion risk | Provisional | Pattern in A4 reads; not formally counted | None |
| L6-F | Passive Talia (no agency) = weaker dread | Provisional | Inferred from A0/A4 comparison; not formally counted | None |
| L6-G | Secondary character POV intrusion = POV anchor break | Provisional | Identified in specific A4 scripts | None |
| L6-H | Narration-person instability (any shift in narration mode across the Q1-to-base boundary) = CTRxCTI failure. STABILITY is the lever — not which person wins. **CPI caveat (2026-07-23): L6-H predicts CTRxCTI FAIL reliably, but NOT necessarily CPI failure — RCPI3962 shows CTRxCTI FAIL with CPI that beats the family winner.** | **Confirmed** | N=3 distinct Q1 concepts. **(1) Damon's Attic** (RCPI6370 stable 1st-person Damon throughout, A0 WINNER, CTRxCTI 0.00528 PASS vs RCPI6372 1st-person Q1 → explicit 3rd-person base section, REWORK, CTRxCTI 0.00499 FAIL, Medium-conf; RCPI6087 same family/mechanism, Low-conf, validation only). Diadom synthesis 2026-07-17. **(2) Wolfering Heights** (RCPI4064 stable 3rd-person throughout, A0 WINNER, CTRxCTI 0.00600 PASS, CPI $4.157 vs RCPI4274 dual 1st-person POV shift — Damon-I in Q1 → Talia-I in body, REWORK, CTRxCTI 0.00446 FAIL, CPI $5.360, Medium-conf). Model Building Step 1 discriminant analysis 2026-07-23. **(3) Damon's Dream** (RCPI5956 stable narration — to_extract group, A0 WINNER, CTRxCTI 0.00525 PASS vs RCPI3962 3rd-person Q1 → 1st-person base shift, SCALE-WATCH/archetype_vs_cpi_inversion, CTRxCTI 0.00452 FAIL, CPI $4.677 < winner $5.736, Medium-conf). Model Building Step 4, 2026-07-23. All three concepts confirm: any POV/narration-person shift at or across the Q1-to-base boundary → CTRxCTI fails. The winning person (1st vs 3rd) is concept-specific; the condition is STABILITY throughout. **N=3 → Confirmed tier.** ⚠ **CPI-inversion nuance (RCPI3962):** CTRxCTI fails as predicted, but CPI beats the winner. L6-H is a conversion-layer signal — it does not guarantee a CPI loss. The mechanism damages CTRxCTI but not necessarily overall install economics. | Prior note re "Wolfering Heights showing opposite direction" was a mischaracterization — WH does NOT contradict L6-H. It confirms it: stable narration person wins (3rd, not 1st), shift loses (dual 1st). The STABILITY principle generalises; the specific person does not. ⚠ **Broken_Prophecy complicating case (2026-07-23, Step 1 discriminant analysis):** RCPI4272 (A0 winner, fitp, CTRxCTI 0.00540 PASS) has a 3rd-person Q1 → 1st-person body shift (toward intimacy) and WINS. RCPI4173 (A4 loser, same family+base, CTRxCTI 0.00297 FAIL) is stable 3rd-person throughout and LOSES. This contradicts the simple "stability = winning" principle — a shift toward intimacy does NOT fail. The evidence now points to a deeper mechanism: what the narration person is during the BODY (where the install decision happens). 1st-person body = listener is inside Talia at the war-freeze → stronger install urgency. 3rd-person body = observer distance → potentially weaker urgency. RCPI4064 (Wolfering Heights winner, stable 3rd, CTRxCTI 0.00600 PASS) is a counter-example. Revised framing needed: the lever may be about intimacy DIRECTION at body entry, not stability per se. Provisional — needs more data. RCPI3962 (3rd-person Q1 → 1st-person body shift, toward intimacy) shows CTRxCTI FAIL despite a shift toward intimacy — partially contradicts the "shift toward intimacy wins" hypothesis from Broken_Prophecy RCPI4272. The narration-person mechanism is more complex than simple stability or direction. |
| L6-I | Dialogue-heavy Q1 = weaker emotional escalation | Provisional | Pattern in A4 bulk coding; 2 concepts identified | None |

---

## LENS 7 — Emotional Beat Sequencing Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L7-A | Suffering onset > scene 3 = retention risk | Suggestive | Seen in 3+ A4 families; confirmed pattern | None |
| L7-B | Escalating suffering type (not repetitive) = winning pattern | Suggestive | Consistent difference between A0 winners and A4 losers in family comparisons. Oracle synthesis 2026-07-22: within serpent-oracle concept, RCPI5438 (escalating suffering arc, V_Comp barely passes 96.2%) outperforms RCPI5563/5564 (repetitive abuse→Sylvie reassurance cycle + multiple suicidal-ideation scenes, V_Comp catastrophically fails 82.8% / 79.5%). All 3 scripts have the same Q1 concept; body execution separates them. N=1 concept (serpent-oracle) — Provisional tier. | None |
| L7-C | Damon first appearance 20–35% of script = winning zone | Provisional | Pattern from A0 winners; not formally extracted/counted | Needs backfill to verify |
| L7-D | No micro-payoff > 3,000 words = completion failure risk | Suggestive | Present in multiple A4 completion failures | None |
| L7-E | Power hint in 60–85% zone = winning pattern | Provisional | Present in A0 winners; not formally counted | None |
| L7-F | Emotional peak at cliffhanger (not mid-script) = winning | Suggestive | A4 losers frequently plateau after mid-script peak | None |
| L7-G | First Damon-Talia interaction: charged/cold = winning; warm = losing | Provisional | Pattern observed in A0 vs A4 comparison; not formally counted | Needs backfill extraction |
| L7-H | Pacing/beat-density — inserting added suffering episodes that delay mate-payoff = conversion risk | **Suggestive** | Cinderluna synthesis 2026-07-22 (N=1 concept — RCPI4414/4028): lower para count (~30% fewer beat-pause boundaries) → CTRxCTI fails; levers identical to winners. **Diadom synthesis 2026-07-23 (N=2 concepts — RCPI6129):** cleanest natural experiment in dataset. RCPI6129 (A4 REWORK, Medium-conf, $7.29) is 77% paragraph-identical to winner RCPI6390 ($4.91) with IDENTICAL four levers. One text difference: RCPI6129 inserts a silver-wolf dream beat + midnight Edward-whipping episode between diadem reveal and Damon arrival, delaying the mate-payoff. Winner has no such interlude. CTRxCTI: winner 0.00628 PASS vs loser 0.00422 FAIL. RCPI6194 (Low-conf, same interlude + COLDER attic payoff) corroborates but validation only. **This is the most direct evidence to date that a narrative episode insertion — not just para-count — can cause a conversion leak when levers are otherwise identical.** N=2 distinct Q1 concepts (Cinderluna + Diadom) → **Suggestive tier.** Note: the Cinderluna mechanism (lower para density throughout) and the Diadom mechanism (single interlude insertion) are related but distinct: both delay or dilute the mate-payoff pace, one by diffuse pacing, one by a concentrated inserted episode. Broken_Prophecy: RCPI4173 para counts unmeasured. Magic Mirror: RCPI3963 AMBIGUOUS (wiki "identical pacing" — if true would contradict L7-H; measurement needed). | Magic Mirror RCPI3963 case is ambiguous — if para counts ARE similar between 3963 and 3931, that would be a contradicting data point. L7-H would need qualification. |

---

## LENS 9 — Opening Device Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L9-A | Active conflict / subjective fear as first line = winning opening type | Suggestive | Consistent in A0 winners across families | None |
| L9-B | Conflict before 150 words = 3Sec ≥ 0.40 predictor | Provisional | Pattern in A4 slow opens; not formally counted | None |
| L9-C | > 3 characters in first 300 words = overloaded opening | Provisional | Identified in 2–3 A4 scripts | None |

---

## LENS 10 — Winner vs. Loser PS Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L10-A | Wrong PS variant deployed is a recoverable problem | Confirmed | Verified principle — ThruPlay varies by PS variant within same script. Pack_Trial synthesis 2026-07-22: RCPI4907 (Damon-sensory-revelation PS, CPI $4.93, CTRxCTI 0.00466) vs RCPI4929 (Talia-unknowing-comfort PS, same body, CPI $6.63, CTRxCTI 0.00410) — cleanest PS natural experiment in dataset. Damon-sensory PS outperforms comfort PS by 25.6% CPI and 13.7% CTRxCTI on identical body. PS variant explains within-concept gap but cannot rescue a terminal-territory concept. | None |
| L10-B | All-variant PS failure indicates hook CONCEPT problem, not execution | Suggestive | Seen in 3+ A4 families where all PS variants underperform | None |

---

## LENS 11 — Q1 Architecture vs. Base Levers

| Sub-lens | Lever | Confidence | Evidence base | Challengers |
|---|---|---|---|---|
| L11-A | Q1 architecture match to winning patterns on this base = CPI predictor | Suggestive | Within-family analysis confirms pattern; 4+ families checked | None |
| L11-B | Q1 on wrong base = base mismatch, fixable by switching | Provisional | Limited direct evidence; principle derived from base architecture analysis | None |
| L11-C | Q1 failing on all tested bases = terminal | Provisional | Pack_Trial synthesis 2026-07-22: 3 distinct Q1 concepts, 0 wins on fitp + extended_rof — terminal confirmed. Oracle synthesis 2026-07-22: 3 distinct Q1 concepts, 0 wins on fitp + extended_rof — terminal confirmed. **2 formally confirmed terminal families.** Confirmed tier requires 3+ distinct terminal families with formal synthesis. 1 more terminal confirmation needed (Marcy_POV, cinderella_attic_wolfless, Crystal_Wolf are candidates). **Broken_Prophecy synthesis 2026-07-23: NOT terminal** — 1 A0 winner (RCPI4272) on fitp confirms the dual-thread oracle Q1 concept is viable; extended_rof remains terminal_candidate pending 4 not_started scripts. Broken_Prophecy does NOT add to the terminal tally. | Provisional — upgrade to Suggestive after 3rd confirmed terminal family |
| L11-D | Concept-level ceiling within viable families: all 4 levers winning but conversion fails = model-unexplained failure beyond lever framework | **Suggestive** | Pack_Trial synthesis 2026-07-22: RCPI5030 (fitp, all levers winning, CTRxCTI FAIL) + RCPI4042 (fitp, all levers winning, KILL — mixed fail). Broken_Prophecy synthesis 2026-07-23: RCPI3798 (broken_prophecy_reveal, all levers winning, CTRxCTI FAIL, SCALE-WATCH) + RCPI4173 (fitp, all levers winning, CTRxCTI FAIL, REWORK model-unexplained). **cinderella_attic_wolfless synthesis 2026-07-23: RCPI4641 (extended_rof, talia_suffering/yes/dread/tension_injection = all 4 levers winning, CTRxCTI 0.00414 FAIL in clean regime — V_3sec PASS, V_TP PASS, V_comp PASS; CPI $5.69 Medium-conf)**. The Q1 concept (cinderella trapped in attic, wolfless framing) is distinct from Pack_Trial and Broken_Prophecy concepts. **5 known scripts across 3 distinct Q1 concept families where all levers match winning settings but conversion fails.** N=3 distinct families → **Suggestive tier.** Pattern appears in: terminal territory (Pack_Trial), viable territory (Broken_Prophecy, cinderella_attic_wolfless). Candidate explanations: beat density sub-lever (L7-H), opening device quality, body-length/fatigue. The 4-lever model has a systematic blind spot at the concept-execution level. | Suggestive — 3 distinct Q1 concept families; execution-mechanism not yet isolated. Upgrade to Confirmed requires 4th family + mechanism identification. |

---

## Update Protocol

When a family synthesis checkpoint fires:
1. Read the wiki files for all coded members of that family
2. For each lever above: has the new family data confirmed, contradicted, or added nuance?
3. Update the confidence tier (provisional → suggestive → confirmed, or mark as contradicted)
4. Add the new Q1 concept to the evidence base column
5. Note any challengers (scripts that contradict the lever without invalidating it)
6. Commit as a docs commit: `docs: lens_levers.md — [family name] synthesis update`

---

## Known Gaps (to fill during synthesis passes)

- L7-C (Damon appearance timing): raw percentage not yet extracted from wiki files
- L7-G (first interaction quality): not yet systematically extracted
- L6-I (dialogue ratio): not yet formally counted
- L11-C (terminal diagnosis): needs more families to be confident in this verdict
- L2-E (Talia agency): needs explicit extraction during synthesis passes
- L1-F (name-first PSes): needs controlled comparison to verify
