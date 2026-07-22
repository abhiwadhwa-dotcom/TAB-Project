# TAB — Q1 Architecture vs. Base Compatibility Map

**Purpose:** Records which Q1 architecture types work on which bases, grounded in real
performance data. This is the empirical source for Lens 2 and Lens 11 diagnostics.
The diagnostic tool's L2/L3/L11 agents read this file to evaluate a script's Q1.

**Last updated:** 2026-07-23 (Phase 2 synthesis: Cinderluna → Pack_Trial → Oracle → Broken_Prophecy → Magic Mirror → Broken Necklace → Diadom → cinderella_attic_wolfless)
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
| Broken Necklace | rof | 3 | 3 | 0 | viable | Suggestive | **Synthesis 2026-07-23.** 3 A0 winners (RCPI2675 $4.68, RCPI2488 $4.90, RCPI3256 $4.41) + 1 A4 SCALE-WATCH (RCPI3194 $4.63 — archetype_vs_cpi_inversion: BEST CPI in family, excluded from loser tally). 2 not_started A4s (RCPI6233, RCPI6240). ALL 4 coded rof scripts share IDENTICAL lever settings (damon_dominant/yes/comfort/tension_injection) — 4-lever model CANNOT separate winners from losers. RCPI3256 is disputed A0 (archetype A0 but v_comp FAIL; Damon sexual detours + added rival Nora dilute Talia throughline). OCC fails in ALL four rof scripts — not discriminating. **Within-rof discriminator**: execution quality (sexual detours, rival count). N=1 distinct Q1 concept (vipers-open + necklace + Marcy-beats + Damon-hunt + attic-rescue + envelope-revelation cliffhanger). |
| Broken Necklace | fitp | 0 | 2 | 0 | base_mismatch | Provisional | **Synthesis 2026-07-23.** RCPI4952 coded (A4, $6.40 = 37% worse than best rof winner, REWORK canon_flag) + RCPI5988 not_started. RCPI4952 uses psychic_shop Q1 (distinct from rof Broken Necklace Q1 concept) — base_mismatch confirmed for the psychic_shop variant. Canon violation: war-freeze with Caden/Maya present confirms mate_reveal_to_betas. No wins on fitp in any variant tested. |
| Broken_Prophecy | extended_rof | 0 | 7 | 0 | terminal_candidate | Provisional | **Synthesis 2026-07-23.** 7 A4 archetype scripts; 4 not_started. Confidence-adequate losses: RCPI2172 (origin-myth concept, REWORK, $7.22) — 1 coded Medium-conf loss. RCPI3213 ($4.91) is EXCLUDED from loser tally: archetype_vs_cpi_inversion (1.010× best winner RCPI4272 $4.86, effective tie, both Medium+) → SCALE-WATCH. RCPI6608 excluded (Low-conf). Cannot confirm terminal until remaining 4 not_started coded. |
| Broken_Prophecy | broken_prophecy_reveal | 0 | 1 | 0 | insufficient_data | Provisional | RCPI3798 — provisional new base (recognition-freeze alpha-bedroom ending); all 4 levers winning, CTRxCTI FAIL (0.00404). Verdict SCALE-WATCH (model-unexplained, provisional_base). Cannot assess base viability until confirmed as a distinct base. |
| Broken_Prophecy | fitp | 1 | 1 | 0 | viable | Provisional | **Synthesis 2026-07-23.** RCPI4272 A0 ($4.86) winner. RCPI4173 A4 ($6.29, REWORK model-unexplained, canon_flag). Both have ALL 4 levers in winning positions → 4-lever model cannot explain the within-base gap. **Within-fitp discriminator candidates**: opening device (RCPI4272 = Prophecy cold-open, strong covenant; RCPI4173 = Marcy_abuse standard open), character count (RCPI4173 = 11 named chars with canon_violation:mate_reveal_to_betas), beat density (untested). CTRxCTI gap large: RCPI4272 0.00540 vs RCPI4173 0.00297. Execution-level discriminator, not lever-diagnosable. N=1 concept (dual-thread oracle Q1). |
| CBF | fitp | 0 | 2 | 0 | insufficient_data | Provisional | Only tested on fitp; 2 scripts |
| Cinderluna | fitp | 2 | 8 | 1 | viable | Confirmed | RCPI5761, RCPI4787 win (CPI $4.52 — tied-best in fitp cohort). 5 coded A4 + 3 not_started A4; 1 Other (A1: RCPI4830 low-conf, production-suspected). **Discriminator identified (synthesis 2026-07-22)** — 3 distinct loss mechanisms: (1) D wrong: cliffhanger extended past tension peak → soft_anticipation (RCPI5125, Q1-identical to winners, Medium-conf — cleanest natural experiment); (2) C wrong: comfort-irony PS pre-spoils fate (RCPI5344, Medium-conf); (3) execution_diffuse: all levers match winners, paraphrase + lower beat-density pacing (RCPI4414/4028 near-twin pair = 1 concept, Medium-conf). Note: "Other" count corrected from prior 10 A4 — RCPI6088/6607 moved to extended_rof after base_id correction. |
| Cinderluna | extended_rof | 0 | 2 | 1 | base_mismatch | Provisional | No wins on extended_rof; 1 coded A4 (RCPI6607, low-conf) + 1 not_started A4 (RCPI5443); 1 Other (A1: RCPI6088, SCALE-WATCH, Medium-conf). Both coded extended_rof scripts end with soft_handextend — structurally incompatible with Cinderluna's tension-injection arc. Count corrected from prior "3 A4" (includes base_id-corrected scripts). |
| Cinderluna | rof | 0 | 1 | 0 | base_mismatch | Provisional | Single data point (RCPI6161, not_started) |
| Crystal_Wolf | fitp | 0 | 3 | 0 | terminal_candidate | Provisional | No wins on either tested base |
| Crystal_Wolf | extended_rof | 0 | 2 | 0 | terminal_candidate | Provisional | No wins |
| Damon's Attic | extended_rof | 1 | 3 | 0 | viable | Provisional | RCPI6370 A0 ($5.91) wins; 3 A4s — **discriminator identified (synthesis 2026-07-17): narration-person stability**. Stable 1st-person Damon wins (RCPI6370); 1st→3rd POV switch at merge boundary = REWORK (RCPI6372, Medium-conf — first reliable data point; RCPI6087 Low-conf, validation only). N=1 concept. |
| Damon's Attic | fitp | 0 | 2 | 0 | base_mismatch | Provisional | Winner is on extended_rof |
| Damon's Attic | rof | 0 | 2 | 0 | base_mismatch | Provisional | Winner is on extended_rof |
| Damon's Dream | extended_rof | 1 | 1 | 0 | viable | Provisional | RCPI5956 A0 ($5.74) wins on extended_rof; 1 A4 loser — within-family discriminator needed |
| Damon_Wolf_Vision | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Diadom | extended_rof | 1 | 2 | 0 | viable | Provisional | **Synthesis 2026-07-23.** RCPI6390 A0 WINNER ($4.91, CTRxCTI 0.00628 PASS). RCPI6129 A4 REWORK ($7.29, CTRxCTI 0.00422 FAIL, Medium-conf). RCPI6194 A4 INCONCLUSIVE ($7.89, Low-conf — corroboration only). All three share Q1/base/PS/hand-extend + 77% paragraph-identical + IDENTICAL four-lever coding (talia_suffering/yes/comfort/soft_handextend). **Within-family discriminator IDENTIFIED**: sub-lever execution — winner has clean diadem→Damon transition; losers insert (a) silver-wolf dream beat + (b) midnight whipping episode (RCPI6129) / Marcy-beatdown episode (RCPI6194) between diadem reveal and mate-payoff. These episodes delay the mate-payoff and reduce conversion (CTRxCTI). RCPI6194 additionally has a colder/weaker attic mate-payoff (Talia actively rejects Damon) → worst CPI. **Lever D CONTRADICTED for extended_rof**: the "losing" soft_handextend wins here. N=1 Q1 concept (all three scripts = same concept). |
| Diadom | fitp | 0 | 4 | 0 | base_mismatch | Provisional | Winner is on extended_rof. RCPI5510 coded (A4, $5.87, SCALE-WATCH canon_flag, Medium-conf); 3 not_started (RCPI5991, RCPI5346, RCPI5952 $14.14). base_mismatch confirmed across coded fitp scripts. |
| Fate Never Forgets | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Magic Mirror | fitp | 2 | 4 | 0 | viable | Suggestive | **Synthesis 2026-07-23.** RCPI3931 A0 WINNER ($4.52, all 4 levers winning); RCPI3963 A0 archetype, SCALE-WATCH ($5.13, all 4 levers winning, V_comp FAIL ratio 0.79 — UNEXPLAINED, not audience variance, near-identical script to winner). RCPI4013 A4 SCALE-WATCH ($5.74, C=comfort losing, V_comp FAIL — primary driver = 52min script length). RCPI6189/5690/5306 not_started. All 3 coded = ONE distinct Q1 concept (Mirror-of-Selene ignores princess, responds to omega). **Within-family discriminator**: (1) RCPI3963 gap vs winner: UNEXPLAINED — same levers, near-identical script, completion gap not script-attributable. Damon marginally more hesitant; mild warmth-pull post-mirror (canon_watch). No confirmed mechanism. (2) RCPI4013 gap: length-driven completion failure (52 min) + C=comfort irony confounded by length. C cannot be cleanly isolated from length here. |
| Magician | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Marcy_POV | fitp | 0 | 5 | 0 | terminal_candidate | Provisional | 5 A4s, zero wins — concept may be structurally weak |
| MTVA | mtva | 0 | 3 | 0 | insufficient_data | Provisional | MTVA is its own base (confirmed 2026-07-17). 3 Medium-conf A4s on mtva, zero wins. Base newly recognized — no A0 anchor exists yet; verdict pending. |
| Oracle | fitp | 0 | 6 | 0 | terminal | Provisional | **TERMINAL confirmed (synthesis 2026-07-22).** 5 coded A4s across 3 distinct Q1 concepts: (1) Serpent-Oracle (RCPI5438/5563/5564 = 1 concept): silver serpent bows to Talia; (2) Villain-Origin-Oracle (RCPI2469): wolf-binding murder backstory; (3) Seer-Blood-Ritual (RCPI2129): Cassandra blood ritual on Damon. All 3 concepts fail. Dominant failure pattern = retention (V_Comp and/or V_OCC fail in 4/5 scripts) — worse than Pack_Trial which mostly failed conversion only. Only RCPI5438 reaches clean-regime CTRxCTI fail (V_Comp barely passes 96.2%). Repetitive suffering body arc (repetitive abuse→Sylvie cycles + multiple suicidal-ideation scenes) drives completion dropout in RCPI5563/5564. Concept-level barrier confirmed. |
| Oracle | extended_rof | 0 | 5 | 0 | terminal | Provisional | See fitp row. RCPI2129 (seer-blood-ritual concept, extended_rof_unverified) fails: all 4 levers in losing positions (damon_dominant / B answered early / comfort / soft_anticipation), V_OCC catastrophically fails. Not a clean lever isolation but shows the worst possible lever configuration. |
| Pack_Trial | fitp | 0 | 6 | 0 | terminal | Provisional | 8 coded A4s (4 fitp, 3 extended_rof, 1 unknown-base) across **3 distinct Q1 concepts**, zero wins on either base. **TERMINAL confirmed (synthesis 2026-07-22).** 3 distinct concepts tested: (1) cooking-contest Pack_Trial (RCPI4907/4929/5030/4397/4672/4673 = 1 concept, 6 scripts); (2) wolfsbane-phantom-pain Pack_Trial (RCPI5122); (3) Moon-Goddess-curse + Dungeon_Captivity (RCPI4042). All levers can match winning settings and conversion still fails — concept-level barrier, not lever-explainable. L10 natural experiment: RCPI4907 (Damon-sensory PS) CPI $4.93 outperforms RCPI4929 (comfort PS, same body) CPI $6.63 — PS variant explains ~25% within-concept CPI gap but does not rescue from A4. |
| Pack_Trial | extended_rof | 0 | 6 | 0 | terminal | Provisional | See fitp row — same terminal verdict. Cooking-contest concept on extended_rof (RCPI4907, RCPI4397, RCPI4673): Lever D wrong (war-freeze non-standard for extended_rof; winners use soft_handextend) — but D correction alone would not produce A0 given concept-level barrier. |
| Puberty | fitp | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Puberty | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Release the Rogue | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Talia_Exile | fitp | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Talia_Exile | rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| WELL | extended_rof | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Wine Draught | fitp | 0 | 1 | 0 | insufficient_data | Provisional | Single data point |
| Wolfering Heights | fitp | 1 | 2 | 0 | viable | Provisional | RCPI4064 A0 ($4.16) wins on fitp; 2 A4 losers — **synthesis 2026-07-17. Discriminator: (1) narration-person** (3rd-person stable wins; 1st-person dual-POV RCPI4274 fails); **(2) PS-to-body POV alignment** (Damon-dominant PS/Q1 + Talia-heavy supernatural body = conversion drag; RCPI4435). ⚠ All 3 scripts are TEST holdout or pre-seen — not used for lever tuning. |
| cinderella_attic_wolfless | fitp | 0 | 2 | 0 | insufficient_data | Provisional | **Synthesis 2026-07-23.** RCPI4641 coded (A4, $6.30, REWORK canon_flag, Medium-conf) — magic-well-wolfless Q1 concept. ALL 4 levers winning (talia_suffering/yes/dread/tension_injection) → model-unexplained conversion fail. V_CTRCTI 0.00414 clean fail. L11-D concept-level ceiling candidate. RCPI5928 not_started Low. Insufficient data to declare terminal vs base_mismatch for this sub-concept. |
| cinderella_attic_wolfless | extended_rof | 0 | 3 | 0 | terminal_candidate | Provisional | **Synthesis 2026-07-23.** 3 A4 archetype scripts, 0 wins. RCPI4561 coded (Medium-conf, $6.09, REWORK) — **lever-D-explained**: same Q1 as RING_OF_FIRE WINNER RCPI2325 (Q1-Jaccard 1.00); only D differs (soft_handextend loses vs tension_injection wins). The Q1 concept IS viable on extended_rof (proven by RCPI2325). RCPI5782 coded (Medium-conf, $7.58, REWORK canon_flag) — lever-D wrong (uses war-freeze / tension_injection instead of soft_handextend expected on extended_rof) + A=split_pov. RCPI5501 not_started Low. **NOT terminal for Concept 1 (cinderella-attic)** — fixable via D lever; the Q1 wins as RCPI2325. **Insufficient data for Concept 3 (scent-on-portrait)** — only 1 Medium-conf script. Terminal_candidate status preserved pending more data on Concept 3. |
| cinderella_attic_wolfless | rof | 0 | 1 | 0 | insufficient_data | Provisional | RCPI6631 not_started Low. Single not-coded data point. |
| BTS | fitp | 1 | 0 | 0 | insufficient_data | Provisional | RCPI2146 A0 ($6.60); single data point — no loser to compare |
| Matchmaker | extended_rof | 1 | 0 | 0 | insufficient_data | Provisional | RCPI6612 A0 ($6.66); single data point — no loser to compare |
| Ring_on_Fire | extended_rof | 1 | 0 | 0 | insufficient_data | Provisional | RCPI2325 A0 ($3.87 — best CPI in dataset); single data point — no loser to compare |
| Rogue_Witch | fitp | 1 | 0 | 0 | insufficient_data | Provisional | RCPI4869 A0 ($4.49); single data point |
| Rogue_Witch | extended_rof | 1 | 0 | 0 | insufficient_data | Provisional | RCPI6436 A0 ($7.44 Low confidence); treat as validation only |
| Second_Chance_Luna | fitp | 1 | 0 | 0 | insufficient_data | Provisional | RCPI3249 A0 ($4.23); single data point |
| Second_Chance_Luna | rof | 1 | 0 | 0 | insufficient_data | Provisional | RCPI2574 A0 ($4.86); single data point — wins on both tested bases |
| Tropes_with_Talia | extended_rof | 0 | 0 | 1 | insufficient_data | Provisional | RCPI1624 A3 — "not mentioned in base cleanly"; excluded from tool (base mismatch flag) |
| Tropes_with_Talia | none_q1_short | 1 | 0 | 0 | excluded | n/a | RCPI1737 — short asset; excluded from tool per standing rule |

---

## Key Architectural Findings

### Families with confirmed wins on specific bases (use as positive reference):

**Broken Necklace → rof is the proven base; synthesis 2026-07-23**
- 3 A0 winners on rof (RCPI2675 $4.68, RCPI2488 $4.90, RCPI3256 $4.41); 0 wins on fitp despite 2 attempts
- Architectural reading: the Broken Necklace Q1 promise (revelation of a past wrong) maps naturally to the rof base's envelope/letter revelation format.
- **Key synthesis finding:** ALL four coded rof scripts (3 A0 + 1 A4 SCALE-WATCH) have IDENTICAL lever settings (damon_dominant/yes/comfort/tension_injection). The four-lever model offers NO discriminating power within this family. The A4 script (RCPI3194) is actually the best-CPI script in the family ($4.63), confirmed archetype_vs_cpi_inversion. Archetype label unreliable for Broken Necklace.
- **Distinct Q1 concepts:** N=1 (all rof scripts share the same core Q1 hook: vipers-open, necklace, Marcy beats, Damon-hunt, attic-rescue, envelope cliffhanger). Confidence stays Suggestive — 3 scripts but 1 concept.
- **Within-rof discriminator candidate:** execution quality (sexual detour scenes, rival count — RCPI3256 disputed A0 has Nora as added rival + 2 Damon sexual scenes diluting Talia throughline). Not yet confirmed with hard evidence (para counts unmeasured).
- Tool instruction: if a Broken Necklace script is on fitp, recommend switching to rof. On rof: check for sexual-detour scenes and rival count inflation as completion-leak risks.

**Cinderluna → fitp is the proven base; 3 within-family discriminators identified (synthesis 2026-07-22)**
- 2 A0 winners on fitp (RCPI5761 $4.52, RCPI4787 $4.52 — tied-best CPI in fitp cohort)
- 0 wins on extended_rof or rof despite attempts
- Architectural reading: the Cinderluna arc (omega servant → Luna Trials → stolen-glove misdirection → recognition) reaches maximum tension at the war-freeze / recognition-freeze. The extended_rof base requires a soft hand-extend ending — structurally incompatible with this arc.
- **Within-family discriminator — 3 loss mechanisms (all Medium-conf, all CTRxCTI-fail losers):**
  1. **Lever D wrong** — RCPI5125 (Q1-identical to winners, only adds a Damon-hunt tail past the peak → soft_anticipation cliffhanger → conversion fails). Cleanest natural experiment in the family. N=1 concept (Cinderluna Q1). Confirms L4-B: do NOT extend past the peak tension moment.
  2. **Lever C wrong** — RCPI5344 (comfort-irony PS pre-spoils mate fate; D is correct war-freeze → conversion fails). Isolates C as an independent variable. N=1 concept within Cinderluna.
  3. **Execution quality (model-unexplained)** — RCPI4414/RCPI4028 (1 near-twin concept): all four levers correct, recognition-freeze cliffhanger matches winners, yet CTRxCTI fails. Candidate: paraphrase + lower beat-density pacing (391/351 paras vs winners' 529/565 at same word count — ~30% fewer beat-pause boundaries). Not lever-diagnosable; requires sub-lever beat-density metric.
- **Production as confound** — RCPI4830 (A1, Low-conf): winner-identical opening text, 3Sec fails → production/delivery artifact, not script. A reminder that some A1 failures are non-script-diagnosable.
- Tool instruction: if a Cinderluna script is on extended_rof, recommend switching to fitp. If on fitp, check: (1) does the cliffhanger reach a genuine tension-injection peak (war-freeze / recognition-freeze)? (2) is the PS dread-irony (not comfort/fate-pre-spoiled)? (3) is beat-density comparable to winners (paras-per-10k-words in the 500+ range)?

**Damon's Attic → extended_rof is the proven base; discriminator = narration-person stability (synthesis 2026-07-17)**
- 1 A0 winner on extended_rof (RCPI6370 $5.91) — stable 1st-person Damon throughout
- 0 wins on fitp or rof
- Architectural reading: the Damon's Attic Q1 (Damon discovering/watching Talia in his
  attic) ends in a moment of quiet confrontation that fits the soft handextend better
  than the war-freeze.
- **Within-family discriminator:** narration-person stability. RCPI6370 (stable 1st-person Damon,
  $5.91, A0, CTRxCTI 0.00528 PASS) vs RCPI6372 (1st→3rd POV switch at merge boundary, $7.61,
  REWORK, Medium-conf, CTRxCTI 0.00499 FAIL). RCPI6087 (same 1st→3rd pattern, Low-conf,
  validation only). N=1 concept (Provisional). Fix: keep 1st-person Damon throughout; do
  not switch to 3rd-person for the base section.

**Diadom → extended_rof is the proven base; discriminator identified (synthesis 2026-07-23)**
- 1 A0 winner on extended_rof (RCPI6390 $4.91); 0 wins on fitp despite 4 attempts (RCPI5510 coded $5.87 SCALE-WATCH canon_flag; 3 not_started)
- **Cleanest controlled natural experiment in the dataset**: RCPI6390 vs RCPI6129/6194 — same Q1/base/PS/cliffhanger + 77% paragraph-identical + IDENTICAL four levers. Splits ONLY on CTRxCTI. **Within-family discriminator: sub-lever execution — added suffering episode (dream+whipping or dream+beatdown) between diadem reveal and mate-payoff = CTRxCTI FAIL.** Winner has no interlude: clean diadem→Damon→hand-extend. Secondary discriminator (suggestive, Low-conf validation only): mate-payoff warmth (coldest = worst CPI).
- **Lever D base-conditionality confirmed**: soft_handextend wins here (extended_rof). Never read D without conditioning on base_id.
- Tool instruction: if a Diadom script is on fitp → base_mismatch; switch to extended_rof. On extended_rof: (1) no added suffering interlude between diadem reveal and Damon arrival; (2) attic mate-payoff must be warm/surrendering (not Talia-resisting); (3) soft_handextend is correct (don't add a war-freeze).

**Magic Mirror → fitp is the proven base; synthesis 2026-07-23**
- 1 clean A0 WINNER: RCPI3931 ($4.52, all 4 levers winning)
- 1 A0 archetype but SCALE-WATCH: RCPI3963 ($5.13, V_comp FAIL 0.79×, unexplained completion gap vs near-identical winner)
- 1 A4 SCALE-WATCH: RCPI4013 ($5.74, C=comfort, 52-min length → completion failure)
- **Within-family discriminator**: near-identical winner vs loser (RCPI3931 vs RCPI3963) has UNEXPLAINED completion gap — same levers, near-identical text, V_ctrxcti both pass at boundary. No confirmed mechanism (not script, not audience variance). The model cannot distinguish them. Remaining difference candidates: Damon decisiveness (marginally more hesitant in 3963), mild warmth-pull post-mirror. 
- Note: no wins on other bases tested (all 3 coded scripts on fitp).

---

---

**MTVA → mtva is its own base (confirmed 2026-07-17)**
- 3 coded scripts (RCPI2068, 2248, 2057) — all A4, no A0 anchor.
- Base endings vary: Maya near-revelation (2068), red-door transformation (2248), Olivia/locket-key escape decision (2057). These are distinct cliffhanger sub-types within the mtva base — or potentially further sub-bases as more scripts are coded.
- Prior label "rof" was incorrect for all three (zero rof markers in any).
- Verdict: insufficient_data — cannot declare terminal without an A0 anchor test.

---

**Wolfering Heights → fitp is the proven base; discriminator identified — ⚠ TEST HOLDOUT, not for tuning (synthesis 2026-07-17)**
- 1 A0 winner on fitp (RCPI4064 $4.16, 3rd-person stable) — pre-seen anchor
- 2 A4 losers: RCPI4274 (1st-person dual-POV, $5.36) + RCPI4435 (split-pov/Damon-heavy PS + Talia supernatural body, $6.09)
- **⚠ All 3 scripts are TEST holdout or pre-seen — findings not used for lever tuning.**
- Within-family discriminators (TEST observation only):
  1. **Narration person:** 3rd-person stable wins; 1st-person dual-POV loses (clean natural experiment RCPI4064 vs RCPI4274, matched Q1 concept, same base)
  2. **PS-to-body alignment:** Damon-dominant PS/Q1 + extended Talia supernatural backstory not promised by PS = conversion drag (RCPI4435). Three of four levers at winning settings, yet fails.
- Tool instruction: fitp confirmed as the right base. Use these observations at A4 validation time only.

**Damon's Dream → extended_rof is the emerging base**
- 1 A0 winner on extended_rof (RCPI5956 $5.74) + 1 A4 loser on extended_rof
- Same single-base pattern as Damon's Attic — extended_rof appears correct for Damon's perspective openings
- Distinct Q1 concept from Damon's Attic (different premise, different execution); do not conflate.

**Broken_Prophecy → fitp is the proven base; extended_rof uncertain; synthesis 2026-07-23**
- 1 A0 winner on fitp: RCPI4272 ($4.86, dual-thread oracle Q1, Prophecy cold-open)
- 0 wins on extended_rof (7 A4s; but RCPI3213 is archetype_vs_cpi_inversion-excluded, 4 not_started unresolved)
- 0 wins on broken_prophecy_reveal (1 A4, provisional base, insufficient data)
- **Distinct Q1 concepts tested:** 2 — (1) Dual-thread oracle Q1 (RCPI4272/3213/3798/4173: Talia in catacombs + Damon at Seer Cassandra, chant echoes between both, Blood Moon stakes); (2) Origin-myth Q1 (RCPI2172: abandoned baby + wolves won't strike + temple prayer)
- **Dual-thread oracle concept on fitp: viable (1 A0, 1 A4)** — within-fitp gap is model-unexplained (both RCPI4272 and RCPI4173 have all 4 levers correct). Discriminator candidates: Prophecy cold-open vs Marcy_abuse, beat density, canon violation prominence.
- **Archetype_vs_cpi_inversion confirmed: RCPI3213** — A4 archetype on extended_rof, but CPI $4.91 is effective tie with winner RCPI4272 ($4.86), both Medium+, 1.010× ratio. Excluded from loser tally. Natural experiment: same dual-thread oracle Q1 on different bases (fitp wins, extended_rof ~ties) — base portability of this Q1 concept is HIGH.
- Tool instruction: Broken_Prophecy oracle scripts on extended_rof are not obviously broken (RCPI3213 CPI ties the winner); extended_rof verdict remains terminal_candidate pending 4 not_started. Fitp is the safer base assignment.

---

**cinderella_attic_wolfless → heterogeneous family; NOT terminal overall (synthesis 2026-07-23)**
- Family groups 3+ distinct Q1 concepts; NOT a homogeneous concept block
- **Concept 1 (cinderella-attic Q1, RCPI4561)**: Q1-identical to A0 WINNER RCPI2325 (Ring_on_Fire family, CPI $3.87 — best in corpus). RCPI4561 fails because D=soft_handextend (resting point) vs winner's D=tension_injection (injected note). Lever-D-explained REWORK. **The Q1 is viable on extended_rof if D is corrected.**
- **Concept 2 (magic-well-wolfless, RCPI4641)**: ALL 4 levers winning (talia_suffering/yes/dread/tension_injection), CTRxCTI FAIL 0.00414 clean regime. Model-unexplained; L11-D concept-ceiling candidate. Only 1 Medium-conf script on fitp — insufficient data for terminal declaration.
- **Concept 3 (Cinderluna_Wolfless / scent-on-portrait, RCPI5782)**: Lever D wrong (war-freeze on extended_rof instead of soft_handextend) + A=split_pov. Lever-partially-explained. Q1 concept has no winner anywhere.
- Tool instruction: if a cinderella_attic script is on extended_rof, check D first — if it ends with a calm hand-extend (no injected note) OR a war-freeze (wrong for extended_rof), that is the fixable lever. If all levers are correct and conversion still fails (like RCPI4641 on fitp), suspect concept-ceiling (L11-D pattern).

---

### Families with cross-base failure (terminal candidates after synthesis):

**Oracle** — **TERMINAL CONFIRMED (synthesis 2026-07-22).** 5 coded Medium-conf A4s across 3 distinct Q1 concepts, 0 wins on fitp or extended_rof. Key distinction from Pack_Trial: Oracle's dominant failure mode is RETENTION (V_Comp/V_OCC failures in 4/5 scripts) not just conversion. Repetitive suffering body arc (abuse→Sylvie reassurance cycles, multiple suicidal-ideation scenes) drives completion dropout before conversion can even occur. RCPI5438 ($5.63) is best in family and the only clean-regime REWORK (CTRxCTI FAIL, all retention gates pass), with Lever C wrong (comfort irony) as the identifiable mechanism.

**Pack_Trial** — **TERMINAL CONFIRMED (synthesis 2026-07-22).** 8 Medium-conf coded A4s across 3 distinct Q1 concepts, 0 wins on fitp or extended_rof. Model-unexplained at four-lever level: all levers can be in winning positions (talia_suffering / yes / dread / tension_injection) and conversion still fails (RCPI5030, RCPI4042). The failure is at L11 concept-territory level, above what lever framework can resolve. Within-concept PS experiment (RCPI4907 vs RCPI4929 near-twin): Damon-sensory PS outperforms comfort PS by 25.6% CPI on same body — PS variant matters but doesn't rescue from terminal territory.

**Marcy_POV** — 5 A4s on fitp, zero wins. Only tested on one base (insufficient for
terminal), but the concept (Marcy's perspective as the opening) has no positive signal.

**Broken_Prophecy** — **NOT TERMINAL (synthesis 2026-07-23).** 1 A0 winner exists on fitp (RCPI4272 $4.86). The dual-thread oracle Q1 concept is viable on fitp. extended_rof has 7 A4 archetype scripts but only 1 confidence-adequate loss (RCPI2172); RCPI3213 is archetype_vs_cpi_inversion-excluded (CPI tie with winner). Within-fitp gap between winner and loser is model-unexplained at 4-lever level — likely execution-quality discriminator (opening device, beat density). 4 not_started scripts on extended_rof remain to be coded before terminal verdict possible on that base.

---

### Families with insufficient data (do not make architectural claims):

CBF, Damon_Wolf_Vision, Fate Never Forgets, Magician, **MTVA** (3 coded A4s on the newly-confirmed `mtva` base — no A0 anchor yet; verdict pending),
Puberty, Release the Rogue, Talia_Exile, WELL, Wine Draught.

**New single-data-point families (A0 winners only, no losers to compare):**
BTS (fitp), Matchmaker (extended_rof), Ring_on_Fire (extended_rof),
Rogue_Witch (fitp + extended_rof Low-conf), Second_Chance_Luna (fitp + rof).

These have 1–2 scripts each with no loser to compare. A single data point is provisional
per the counting rule. Do not assign a terminal verdict or base_mismatch verdict from
these alone — they need at least one A4 comparison point before any architectural claim.

---

## Within-Family Discriminator Notes

For families with both A0 winners AND A4 losers on the same base, the base assignment
is correct but something within the Q1 execution separates winners from losers.
These are the highest-value synthesis targets because they test the 12-lens framework
directly.

| Family | Base | A0 wins | A4 losses | Priority |
|---|---|---|---|---|
| Cinderluna | fitp | 2 | 8 | HIGH — **discriminator identified (synthesis 2026-07-22)**: 3 loss mechanisms — D wrong (RCPI5125), C wrong (RCPI5344), execution_diffuse (RCPI4414/4028 pair) |
| Damon's Attic | extended_rof | 1 | 3 | MEDIUM — **discriminator identified** (synthesis 2026-07-17): narration-person stability |
| Magic Mirror | fitp | 2 | 4 | LOW — **synthesis 2026-07-23**: within-family discriminator for RCPI3963 (near-twin of winner, same levers) is UNEXPLAINED (completion gap 0.79× vs winner's 1.17×, not audience variance, not script-attributable). RCPI4013: C=comfort + 52-min length → completion failure, but C confounded by length. Model cannot separate winner from near-twin SCALE-WATCH. |
| Diadom | extended_rof | 1 | 2 | MEDIUM — **discriminator identified (synthesis 2026-07-23)**: sub-lever execution — winner (RCPI6390) has clean diadem→Damon transition; losers (RCPI6129 REWORK Medium-conf; RCPI6194 INCONCLUSIVE Low-conf) insert added suffering episodes (dream+whipping / dream+beatdown) that delay the mate-payoff → CTRxCTI FAILS (0.00422 vs winner 0.00628). All four levers IDENTICAL. Cleanest natural experiment in dataset. Secondary discriminator (Low-conf): mate-payoff warmth (colder = worse CPI). Lever D soft_handextend WINS here — extended_rof is base-conditional. N=1 Q1 concept. |
| Broken Necklace | rof | 3 | 3 | MEDIUM — **synthesis 2026-07-23**: ALL 4 coded rof scripts have identical levers (damon_dominant/yes/comfort/tension_injection) — 4-lever model cannot discriminate. RCPI3194 (A4 archetype) has BEST CPI in family ($4.63) — archetype_vs_cpi_inversion confirmed. RCPI3256 (disputed A0, v_comp FAIL): execution discriminator candidate = Damon sexual detours + added rival Nora. Within-family discriminator: execution quality, NOT levers. N=1 Q1 concept. |
| Wolfering Heights | fitp | 1 | 2 | ⚠ TEST HOLDOUT — discriminator identified but not used for tuning (synthesis 2026-07-17) |
| Damon's Dream | extended_rof | 1 | 1 | MEDIUM — small N but clean pair |
| Broken_Prophecy | fitp | 1 | 1 | LOW — **synthesis 2026-07-23**: 4-lever model cannot explain within-fitp gap (both scripts have all 4 levers winning). Discriminator candidates: Prophecy cold-open (RCPI4272) vs Marcy_abuse (RCPI4173); character count/canon violation; beat density. CTRxCTI gap: 0.00540 vs 0.00297. N=1 Q1 concept. |

For each of these: run a full synthesis pass comparing the A0 winner(s) vs. the A4 losers
on every sub-lens. The differences found become the within-family discriminators —
these are the most precise lens levers we can derive.

---

## A0 Winners Not Yet Family-Assigned

**Status as of 2026-07-15: ZERO remaining A0 winners with blank q1_family.**
All 21 A0 winners have been assigned to families. This section is kept as a standing
query reference for future sessions.

Query to find any new unassigned A0s:
```python
# In status.csv: archetype == 'A0' AND (q1_family == '' OR q1_family == 'q1_family_pending_segmentation')
```

When any blank A0 is found, assign family immediately and cascade-update all model docs
per the Q1 FAMILY CASCADE RULE in CLAUDE.md.

---

## Update Protocol

Update this file when:
1. A family synthesis pass is completed — update verdict, confidence, and notes
2. A new script is coded on a family that reaches 3+ members — update counts
3. A terminal verdict is formally confirmed after synthesis — change from
   `terminal_candidate` to `terminal` and cite the synthesis pass

Do NOT update on single-script evidence alone (per the distinct-concept counting rule).

Commit format: `docs: q1_architecture_map — [family] synthesis update`
