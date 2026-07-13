# CHANGELOG

This file tracks every decision about the model version, validation gates,
and what stage the project is in. Read this before starting any session.

---

## Current stage: PHASE 0 — Infrastructure migration

- [ ] All 252 scripts loaded into status.csv — DONE (this file's initial commit)
- [ ] 18 "claimed complete, needs verification" scripts re-checked against
      actual script bodies (not just the synthesis doc) — NOT STARTED
- [ ] Remaining A0 scripts (16 of 21) properly lens-coded in status.csv — NOT STARTED
- [ ] Locked holdout set carved out (do not touch for fitting/tuning) — NOT STARTED

## Model versions

### rubric_v1.0 — STATUS: DRAFT, NOT YET VALIDATED
- Source: four-lever model derived from 21 A0 winners only (see model/rubric_v1.0.md)
- Known issue: failed to separate winners from losers when tested against
  72 A4 scripts in the prior session (median A4 scripts matched all 4
  winning lever settings)
- Gate to promote to "validated": tools/rework_diagnostic must show
  meaningfully-better-than-baseline separation on a LOCKED HOLDOUT set
  that was not used for fitting

## Decisions log

**[DATE TBD]** — Migrated project from Claude.ai chat to Claude Code +
git-tracked repo. Reason: chat produced two contradictory claims about
how many of the 21 A0 scripts were fully lens-coded (5 vs. 21). status.csv
is now the single source of truth going forward.

**[DATE TBD]** — Decision made to train the first full model pass on all
252 available scripts (not just the 93-script A0+A4 subset), to get a
statistically sounder, non-cherry-picked evidence base from the start.

**[2026-07-08]** — Resolved the 259-vs-252 script-count discrepancy. The raw
`raw/TAB_Phase2_259_Scripts__Scripts.csv` file contains 259 data rows but only
252 unique Script Codes — 7 codes appear twice (RCPI1795, RCPI1852, RCPI2157,
RCPI4192, RCPI4982, RCPI6003, RCPI6087), i.e. 7 duplicate rows. status.csv
intentionally uses the deduplicated 252 as the working set. This is expected,
NOT a data error. Verified by CSV parse (unique Script Code count) at migration
time.

**[2026-07-08]** — SECOND data point suggesting the four-lever model may need
revisiting (see wiki/RCPI3256.md). Context: the model's first known weakness is
that it is UNRELIABLE AT FLAGGING FAILURES — when tested against 72 A4 failures
in a prior session, median A4 scripts already matched all four winning lever
settings (recorded in the rubric_v1.0 "Known issue" above). RCPI3256 adds a
DIFFERENT and arguably more damaging weakness: the four levers may not be
jointly NECESSARY FOR WINS either. RCPI3256 is an A0 that MISSES two of the four
levers — A (POV anchor drifts to Damon-dominant) and C (irony reads comfort, not
dread) — yet still posts a raw CPI of $4.41, ranking #4 of 21 A0 scripts. So a
script can fail two of the four "winning" levers and still be near-best on the
north-star metric. Taken together: the model is now suspect in BOTH directions —
losers can look like winners on the levers (A4 finding), AND winners can miss
levers and still win (RCPI3256). This does NOT change the current verification
work (keep coding the 18 disputed A0s straight, unbiased-read-first). It is
logged here so that, by the time all 18 are coded and we are deciding whether to
trust tools/rework_diagnostic (Tool 4) on this model, this counter-evidence is
visible and not lost. Do not promote rubric_v1.0 to "validated" without
explicitly reconciling both weaknesses against a locked holdout set.

**[2026-07-08]** — Infrastructure pass: added `base_id` and `q1_family` columns
to status.csv and catalogued base architectures in `model/base_architectures.md`
(the three real bases: `fitp`, `rof`, and `extended_rof` / RCPI4561). See that
file for definitions.

**[2026-07-08] — TOP-PRIORITY NEXT TARGETS (two natural-experiment q1_family
clusters).** The next analysis targets are two officially-tracked Q1 lineages in
which the SAME Q1 experiment produced an A0 winner alongside Batch-2-flagged A4
failures — the exact winner-vs-loser natural-experiment structure the original
four-lever model was built from, and neither has been analyzed yet:
  1. **QF04 = {RCPI6390 (A0, CPI 4.91), RCPI6129 (A4, 7.29), RCPI6194 (A4, 7.89)}**
  2. **QF05 priority pair = {RCPI6370 (A0, CPI 5.91), RCPI6087 (A4, 8.82)}**
     — UPDATED 2026-07-09 (see method-validation entry below). The original
     QF05 pairing was {RCPI6370, RCPI6372}, but Q1-segmentation shows RCPI6370
     and RCPI6372 share almost no Q1 (0.009); the real shared-Q1 winner/loser
     pair is RCPI6370 (A0) ~ RCPI6087 (A4) at 0.926. **RCPI6372 is DROPPED from
     this natural experiment** — it remains an independent A4 (analyze
     separately if useful, not as part of the QF05 pairing).
Analyzing winner vs. loser WITHIN a shared Q1 lineage (base held constant) is the
cleanest available test of what actually moves CPI. Do these before continuing
the generic disputed-A0 queue.
  - NOTE: the sheet's fuller listings for these lineages included RCPI6265,
    RCPI6794 (QF04) and RCPI6373 (QF05), but those three codes DO NOT EXIST in
    this 252-script dataset (absent from raw scripts, PS variants, and
    status.csv). The families are recorded here as their in-dataset subsets.

**[2026-07-09] — METHOD VALIDATED: marker-based Q1-segmentation is now the
trusted method for `q1_family` claims; whole-body similarity is NOT.** Finding:
whole-body text similarity CONFLATES base and Q1 — because the base is the large
majority of every merged script, two scripts can score high whole-body purely by
sharing a base, and can score low whole-body while sharing a Q1 (the base
dilutes it). Trusted method going forward: detect each script's merge point
against the signature markers in `model/base_architectures.md`, strip the base,
and compare **Q1-only** segments. Any `q1_family` claim must be supported by
Q1-only similarity, not whole-body similarity.
  - Validated via positive control: QF01 {RCPI2488, RCPI2675} Q1-only = 0.415
    (a genuine Q1-family survives base-stripping).
  - Validated via the case it correctly OVERTURNED: QF06 {RCPI3249, RCPI4869}
    had whole-body 0.138 but Q1-only **0.000** (base-only 0.192). QF06 was a
    base-vs-Q1 conflation and has been DISSOLVED — RCPI3249 & RCPI4869 are
    `fitp` base siblings with no confirmed shared Q1. See
    wiki/RCPI3249.md and wiki/RCPI4869.md.
  - Consequence for the eventual confirm-vs-contradict tally: a shared base is
    NOT a shared Q1. Only Q1-only-validated `q1_family` clusters may be collapsed
    to one vote; base siblings remain independent on the Q1 axis.

  CORRECTED priority-family Q1 tightness (using EARLIEST-anchor merge — see the
  multi-anchor note below; supersedes an earlier inflated QF04 figure of 0.819):
  - **QF04 {RCPI6390, RCPI6129, RCPI6194}: Q1-only mean 0.627.** The two A4
    losers 6129~6194 share Q1 at 0.849; the A0 winner RCPI6390 shares ~0.52 Q1
    with each A4 loser (6390~6129 = 0.516, 6390~6194 = 0.516). Still a valid
    winner-vs-loser natural experiment. (The earlier 0.819 was inflated: forcing
    the attic anchor on 6129/6194 left shared fitp-base content inside the "Q1".)
  - **QF05 DISSOLVED as a 3-script Q1-family.** RCPI6370 (A0) ~ RCPI6087 (A4) =
    **0.926** (genuine shared Q1); RCPI6372 shares almost nothing with either
    (6087~6372 = 0.015, 6370~6372 = 0.009). The QF05 priority experiment is now
    specifically {RCPI6370, RCPI6087}; RCPI6372 is dropped (independent A4).

**[2026-07-09] — FLAGGED CATEGORY FOR LATER (not resolved): multi-anchor /
possible hybrid-base scripts.** RCPI6129 and RCPI6194 each contain BOTH the
`fitp` merge anchor ("is this what being dead is like") AND the
`rof` merge anchor ("scared the soul out of her") — i.e. they carry
signature markers of two different catalogued bases. This breaks naive
first-match base assignment (fixed for now by merging at the EARLIEST anchor) and
raises the question of whether some scripts are genuine hybrids that merge
through beats of more than one base. NOT investigated yet — logged so it stays
visible. Revisit when cataloguing coverage is complete.

**[2026-07-09] — Populated `opening_device` + `q1_family` from the Way Fwd
experiment-tracker sheets (`Track Name` column).** Parser fix: cells write a
prefix once then bare numbers (`RCPI1747,1414,...,2122`), so the old regex
dropped later codes — now the prefix carries through comma-lists. Grouped by
Track Name across all rows (per Abhi's rule); merged only exact + the two
confirmed typo/rework variants (Broken Neclace/Neckalce, Rogue Witch/Witch
Merge). KEY FINDING: the sheet Track-Name label is BROADER than a Q1-text
family — many sheet-grouped members fail Q1-only segmentation. So `opening_device`
= sheet Track Name (production grouping); `q1_family` = Q1-segmentation-verified
subset only.
  - q1_family (verified, sheet-named): Cinderluna {4787,5761,4028,4343,4414,4830,
    5125,6088,6607}; Broken Necklace {2488,2675,3194}; Diadom {6390,6129,6194};
    Magic Mirror {3931,3963}; Damon's Attic {6087,6370}.
  - opening_device-only (carry the label, FAILED Q1-verification, NOT in q1_family):
    6200 (Cinderluna 0.13), 6189 (Magic Mirror 0.27), 4013 (Magic Mirror no-anchor),
    3256 (Broken Necklace rework 0.31), 6372/4624/4640 (Damon's Attic fail),
    5368 (Damon's Attic no-anchor), 5634 (Cinderthrone Merge, unverified).
  - opening_device left BLANK + flagged `sheet_track_is_production_not_q1`:
    RCPI4561 (CH Experiment on ROF), RCPI1737 (Rework on IU624), RCPI2574 (Q1
    Merge with base). RCPI3249 absent from both sheets (flagged).

**[2026-07-09] — DEFERRED (flagged, not investigated now):**
  - RCPI5761 dual-tagged: appears under both `Cinderluna` and `Cinderthrone
    Merge`. Not forced into one family (q1_family=Cinderluna, flag records the
    dual-tag). Examine during its lens-coding pass: 5634↔5761 share "Cinderthrone
    Merge" in the sheet yet have only 0.12 Q1-similarity — likely "…Merge" tracks
    splice two openings.
  - RCPI3988, RCPI4310 flagged `extended_rof_candidate` — they share the "CH
    Experiment on ROF" track with the extended_rof exemplar RCPI4561; verify their
    base later.
  - Other near-duplicate Track Names (Matchmaker/Match Maker, Prophecy/Rework on
    Prophecy, Magic Well/Merge, Wolfering Heights/Merge, Wolfless in School/in a
    School, Dress of Colors variants, Buried Alive variants incl. a malformed
    6-concept compound cell) surfaced but NOT merged — pending confirmation.

**[2026-07-09] — THIRD (and strongest) data point against the four-lever model:
the Diadom natural experiment.** Coded the Diadom q1_family {RCPI6390, RCPI6129,
RCPI6194}: same Diadom Q1, same `extended_rof` base, same PS 2, same soft
hand-extend ending, 77% paragraph-identical, and IDENTICAL four-lever coding
(A=talia_suffering, B=yes, C=comfort, D=soft_handextend). Outcomes diverge
sharply — RCPI6390 A0 WINNER (CPI $4.91), RCPI6129 A4 (CPI $7.29), RCPI6194 A4
(CPI $7.89) — and they split on EXACTLY ONE metric: **CTRxCTI (conversion)** —
6390 passes, both losers fail. Every retention gate passes for all three.
  - Implication: with all four levers held constant by design, the model has NO
    lever to point at to explain the winner/loser difference. The differentiator
    lives BELOW the levers, in sub-lever execution — the losers insert a
    dream + midnight-beatdown near-death interlude that delays the mate-payoff,
    and RCPI6194 (worst CPI) additionally has a colder/weaker attic mate-payoff
    (Talia rejects comfort; pressured hand-extend).
  - Also notable: RCPI6390 WON with two "losing" lever settings (C=comfort,
    D=soft hand-extend). The taxonomy calls the soft hand-extend a losing
    cliffhanger, yet here it is the cohort winner — lever D contradicted.
  - Verdict-rubric note: RCPI6129/6194 fit the REWORK metric profile (conversion
    fails, retention passes) but the rubric's "name the specific wrong lever"
    step CANNOT be satisfied — their levers equal the winner's. Logged as
    model-unexplained REWORKs.
  - Net: the four levers are neither sufficient to predict a win nor able to
    separate winners from losers within a matched cohort. Do NOT promote
    rubric_v1.0 without confronting this. The next model iteration likely needs a
    "mate-payoff warmth / conversion-beat execution" axis the current levers miss.

**[2026-07-09] — Reverse-engineered what `V_Comp`/`v_comp` actually measures
(before relying on it as a completion gate).** Tested candidate rules against all
273 Layer1 rows with a defined V_Comp:
  - **`V_Comp` = PASS iff `Comp_Imp / Comp_benchmark ≥ 0.90` — 100% match (273/273).**
    Clean separation: lowest passing ratio 0.903, highest failing ratio 0.900.
  - It is a **10%-tolerance gate on `Comp_Imp`**, NOT a strict `≥ benchmark` cut. A
    strict `Comp_Imp ≥ Comp_benchmark` rule mislabels 29 scripts (all PASS-while-
    modestly-below-benchmark). It is NOT derived from `Comp025_Imp` (that matched
    only ~50%).
  - Consequence for coding: `v_comp`=PASS means "completion within 10% of, or above,
    the per-script benchmark" — so do NOT read `v_comp`=PASS as "at/above benchmark."
    Cite the actual `Comp_Imp/Comp_benchmark` ratio in wiki files, especially near
    the 0.90 boundary.
  - Correction applied: RCPI6087's earlier "v_comp PASS despite Comp_Imp<benchmark
    inconsistency" flag was MY mislabel — its ratio is 0.903 (the lowest passing
    ratio in the dataset), a genuine boundary pass. Flag reworded to
    `vcomp_boundary_pass`. (RCPI2488 is the same pattern at ratio 0.976.)
  - STILL UNKNOWN: `V_Q1`'s rule is NOT `Comp025_Imp ≥ Q1_benchmark` (only ~20%
    match). Do not assume V_Q1's definition until it too is reverse-engineered.

**[2026-07-09] — Reverse-engineered ALL eight Layer1 gates (empirical, vs the full
Layer1 dataset). Two are tolerance gates, five are fixed thresholds, one is
conditional/unpinned.** Do NOT read any gate PASS as "met or exceeded benchmark"
— see the two completion gates especially.

| Gate | Rule (reproduces V_* on Layer1) | Accuracy | Type |
|---|---|---|---|
| `v_q1`   | `Comp025_pct / Q1_benchmark ≥ 0.90` | 264/264 (100%) | 10%-tolerance ratio |
| `v_comp` | `Comp_Imp / Comp_benchmark ≥ 0.90`  | 273/273 (100%) | 10%-tolerance ratio |
| `v_3sec` | `3Sec ≥ ~0.40`         | 273/273 (100%) | fixed threshold |
| `v_tp`   | `ThruPlay ≥ ~0.20`     | 273/273 (100%) | fixed threshold |
| `v_25tp` | `25/TP ≥ ~0.20`        | 273/273 (100%) | fixed threshold |
| `v_carry`| `Carry_3s_TP ≥ ~0.40`  | 273/273 (100%) | fixed threshold |
| `v_occ`  | `OCC ≥ ~0.68`          | 273/273 (100%) | fixed threshold |
| `v_ctrxcti` (`V_CTRCTI`) | `CTRxCTI ≥ ~0.0052` — CLEAN (100%) only WITHIN the all-other-gates-pass regime (n=90, cut at 0.00517); globally ~97-98% with 6 low-CTRxCTI PASS exceptions (mixed confidence/archetype/spend, no shared attribute) | not fully pinned | conditional / ~fixed threshold |

Key points:
  - The 10%-tolerance pattern is SPECIFIC to the two completion gates, NOT universal —
    the other five are hard fixed cuts (tested, not assumed).
  - PASS ≠ "above benchmark" for `v_q1`/`v_comp`: a PASS can sit AT OR BELOW the raw
    benchmark figure, down to 90% of it (RCPI6087 `v_comp` PASS at 90.3%).
  - `v_ctrxcti` is only a clean, reproducible cut once the other gates pass — which
    empirically VALIDATES the pre-registered Lens 3 caveat (CTRxCTI is only interpretable
    once completion clears). Outside that regime, treat `v_ctrxcti` as unreliable and cite
    raw CTRxCTI.
  - CLAUDE.md Lens 3 caveat updated accordingly (spells out PASS ≠ benchmark-met).
  - STILL to fix (identified, NOT yet corrected — pending review): five already-coded wikis
    use "Comp_Imp > benchmark → PASS" phrasing that IMPLIES a strict cut for the `v_comp`
    tolerance gate — RCPI4869, RCPI6390, RCPI6129, RCPI6194, RCPI6370. All are factually
    above benchmark (no wrong verdicts), so this is a wording/rule-framing fix only.
    RCPI6087 already corrected.

**[2026-07-09] — OPEN ITEM (flagged, not actioned): v_ctrxcti follow-up.** The six
low-CTRxCTI scripts that PASS `v_ctrxcti` yet sit BELOW the ~0.0052 threshold — i.e.
the exceptions that keep `v_ctrxcti` from being a clean rule OUTSIDE the
all-other-gates-pass regime — remain unexplained:
    RCPI1737 (CTRxCTI 0.00391), RCPI2574 (0.00361), RCPI2677 (0.00409),
    RCPI5242 (0.00359), RCPI5530 (0.00317), RCPI5571 (0.00362).
They share no single attribute (mixed Medium/Low confidence; archetypes A0/A1/A2/A3;
spend $68–$355). Does NOT block current coding: every disputed-A0 we are coding sits
INSIDE the clean regime (all other gates passing), where `v_ctrxcti` = `CTRxCTI ≥
~0.00517` is 100% reproducible. But it MUST be resolved before Tool 4
(rework_diagnostic) is built, because that tool will score scripts OUTSIDE the clean
regime too, where `v_ctrxcti`'s rule is currently unknown.

**[2026-07-09] — GUARDRAIL (pre-registered): benchmark-revisit discipline.** Once
enough scripts are coded (same 30/60 checkpoint discipline as the lens-metric
analysis), it MAY be worth testing whether any fixed threshold (3Sec .40, ThruPlay
.20, 25/TP .20, Carry .40, OCC .68) or tolerance band (the 0.90 completion gates) is
miscalibrated against real CPI outcomes. STRICT RULES for that test: (1) it must be
an INDEPENDENT, PRE-REGISTERED test — state in advance what result would confirm vs
reject the current benchmark, BEFORE looking; (2) NEVER adjust a benchmark to make
our own lens findings or verdicts look more validated — that is circular and
forbidden. (3) Do NOT revisit or change any benchmark value before that checkpoint.
This exists so benchmark-tuning can never become a way to manufacture agreement
between the model and the data.

**[2026-07-09, rev.2] — RUNNING TALLY: natural-experiment losers by diagnosis (UPDATE AFTER EACH FAMILY).**
Purpose: pre-aggregate the confirm-vs-contradict count so the synthesis pass doesn't recount. Taxonomy
revised: "model-unexplained" now means ONLY truly-diffuse (no decisive mechanism at all). Every loss
with a NAMED, DECISIVE mechanism gets its own category, even if the mechanism sits outside the four
levers. Categories:
  - LEVER-EXPLAINED — one of the four levers differs from the winning sibling and explains the loss.
  - MODEL-BLIND-BUT-DIAGNOSABLE — four levers don't explain it, but the 12-lens read names a concrete
    mechanism (a scope gap, not a mystery).
  - NARRATION-PERSON — decisive mechanism is narration person / POV-stability (a 5th-lever candidate).
  - PRODUCTION-SUSPECTED — decisive cause is non-script (ad production/delivery); not script-diagnosable.
  - MODEL-UNEXPLAINED-DIFFUSE — four levers match AND a full sub-lever dig finds no single decisive
    mechanism, only vague/unisolable differences.
  - INCONCLUSIVE-LOW-CONF — spend <$150 / tiny install count; CPI not primary evidence (excluded from
    tallies + holdout).

Families coded so far: Diadom, Damon's Attic, Cinderluna, **Broken Necklace**.
NEW EXCLUSION REASON (Broken Necklace): a script can be excluded from the loser buckets not only for low
confidence but for an ARCHETYPE↔CPI INVERSION — reliable data, but its gate-derived archetype disagrees
with the north-star CPI, so it isn't a genuine CPI-loss. **Broken Necklace produced 0 genuine losers:**
its "A4 loser" RCPI3194 has the BEST CPI in the family ($4.627), beating both A0 "winners" (2675 $4.682,
2488 $4.898) — all Medium-confidence. RCPI3194 coded SCALE-WATCH (not a loss) and EXCLUDED here.

**[rev.3 — 2026-07-09] CONFIDENCE-CORRECTED.** A confidence audit found 3 losers had been given confident
verdicts on LOW-confidence data (verdict step didn't check confidence). RCPI4830 (16 installs), RCPI6194
(19), RCPI6087 (16) are all Low → corrected to INCONCLUSIVE-LOW-CONF and REMOVED from the diagnosed set.
This wiped out the only NARRATION-PERSON case (6087) and the only PRODUCTION-SUSPECTED case (4830) — both
are now LOW-CONFIDENCE HYPOTHESES, not established categories.

> **⚠️ SUPERSEDED FOR RCPI6088 — see [2026-07-10] (rev.4) below.** RCPI6088's base_id/cliffhanger/verdict
> were corrected (fitp→extended_rof; tension_injection→soft_handextend; REWORK→SCALE-WATCH). It is REMOVED
> from `MODEL-BLIND-BUT-DIAGNOSABLE` (→ 0) and EXCLUDED from the loser tally as a SCALE-WATCH. The rev.3
> numbers below are historical; use rev.4 for current counts.

Per-loser classification (11 non-winner scripts across 4 families):
| Script | Family | Category | Note |
|---|---|---|---|
| RCPI5125 | Cinderluna | LEVER-EXPLAINED | Medium · lever D cliffhanger softened |
| RCPI6088 | Cinderluna | MODEL-BLIND-BUT-DIAGNOSABLE | Medium · retention-chain (12-lens L9/L1/L7) |
| RCPI6129 | Diadom | MODEL-UNEXPLAINED-DIFFUSE | Medium · dream+beatdown interlude |
| RCPI4414 | Cinderluna | MODEL-UNEXPLAINED-DIFFUSE | Medium · paraphrase + pacing |
| RCPI4028 | Cinderluna | MODEL-UNEXPLAINED-DIFFUSE | Medium · paraphrase + pacing |
| RCPI4830 | Cinderluna | INCONCLUSIVE-LOW-CONF | Low (16) — was PRODUCTION-SUSPECTED (now hypothesis) |
| RCPI6194 | Diadom | INCONCLUSIVE-LOW-CONF | Low (19) — was MODEL-UNEXPLAINED-DIFFUSE |
| RCPI6087 | Damon's Attic | INCONCLUSIVE-LOW-CONF | Low (16) — was NARRATION-PERSON (now hypothesis) |
| RCPI4343 | Cinderluna | INCONCLUSIVE-LOW-CONF | Low (6) |
| RCPI6607 | Cinderluna | INCONCLUSIVE-LOW-CONF | Low (8) |
| RCPI3194 | Broken Necklace | EXCLUDED — ARCHETYPE↔CPI-INVERSION | Medium · A4 label but best CPI in family; not a CPI-loss |

Counts:
| Category | count | scripts |
|---|---|---|
| LEVER-EXPLAINED | 1 | 5125 |
| MODEL-BLIND-BUT-DIAGNOSABLE | 1 | 6088 |
| MODEL-UNEXPLAINED-DIFFUSE | 3 | 6129, 4414, 4028 |
| NARRATION-PERSON | 0 | (6087 = low-conf hypothesis only) |
| PRODUCTION-SUSPECTED | 0 | (4830 = low-conf hypothesis only) |
| INCONCLUSIVE-LOW-CONF | 5 | 4830, 6194, 6087, 4343, 6607 |
| EXCLUDED — ARCHETYPE↔CPI-INVERSION | 1 | 3194 |

**Headline (rev.3): only 5 of the 11 non-winner scripts are confidence-adequate genuine CPI-losses.**
Of those 5: **1 lever-explained (5125), 1 model-blind-but-diagnosable (6088), 3 truly-diffuse (6129,
4414, 4028), 0 narration-person, 0 production.** So — on RELIABLE data — the four-lever model explains
1/5, the 12-lens read adds 1 more, and 3/5 remain genuinely unexplained. Narration-person and production
survive only as low-confidence hypotheses awaiting a Medium+ pair.

Notes for synthesis + Tool 4: (a) HALF the non-winner scripts (5/11) were low-confidence — a reminder
that confidence-gating is doing a lot of work; be strict. (b) narration-person/POV-stability and
pacing/beat-density remain the top 5th-axis CANDIDATES, but neither is established on reliable data yet
(narration-person's only case was low-conf; pacing appears only in diffuse cases that don't isolate it).
(c) ARCHETYPE↔CPI INVERSION (RCPI3194, Broken Necklace) — do NOT treat A0/A4 as a CPI proxy; and
`v_ctrxcti` mis-fires outside the all-gates-pass regime. (d) Diadom is the only clean multi-loser
experiment and now has just 1 reliable loser (6129); Damon's Attic's pair is now winner-only-reliable
(6087 low-conf); Cinderluna is the workhorse (3 reliable diffuse + 1 lever + 1 model-blind). (e) LESSON:
check confidence BEFORE assigning any non-INCONCLUSIVE verdict (now a mandatory step — see CLAUDE.md).

**[2026-07-09] — WHAT THE CONFIDENCE CORRECTIONS DID TO THE EARLIER EXPERIMENTS (read before any synthesis).**
Two of the four natural experiments lost their original framing once low-confidence losers were removed.
Do NOT cite the original framings; use these:
  - **Damon's Attic — NO LONGER a clean 1-winner/1-loser natural experiment.** Its only loser, RCPI6087,
    is LOW confidence (16 installs) → INCONCLUSIVE. You cannot compare a Medium-confidence winner
    (RCPI6370, 35 installs) against a Low-confidence loser. The **NARRATION-PERSON** result (stable
    1st-person winner vs 3rd-person loser → conversion loss) is therefore an **UNCONFIRMED HYPOTHESIS**,
    not a demonstrated finding. It needs a fresh Medium+ winner/loser pair before it can be claimed.
  - **Diadom — now effectively a PAIR, not a trio.** RCPI6194 (Low, 19 installs) dropped to INCONCLUSIVE,
    leaving **RCPI6390 (winner, Medium) vs RCPI6129 (loser, Medium)** as the only confidence-adequate
    contrast. The core Diadom finding (identical four levers, split only on CTRxCTI → model-unexplained
    loss) still holds on that one reliable pair, but cite it as a 1-loser result, not "6129 AND 6194."
  - Unaffected: Cinderluna (still the workhorse: winners 4787/5761 + reliable losers 5125, 4414, 4028,
    6088) and Broken Necklace (0 losers; RCPI3194 excluded as archetype↔CPI inversion).

**Recount verification (verify-before-assert, direct from status.csv):** rev.3 tally reproduced exactly —
confidence-adequate genuine CPI-losses = 5: LEVER-EXPLAINED {5125}, MODEL-BLIND-BUT-DIAGNOSABLE {6088},
MODEL-UNEXPLAINED-DIFFUSE {6129, 4414, 4028}; NARRATION-PERSON 0; PRODUCTION-SUSPECTED 0;
INCONCLUSIVE-LOW-CONF 5 {6194, 6087, 4830, 4343, 6607}; EXCLUDED-inversion 1 {3194}. Totals reconcile
(6 family winners + 11 non-winners = 17 scripts across 4 families). Internally consistent.

**Pre-existing blank-verdict verified rows (coder empty; predate this session + the confidence gate) —
confidence check, NOT re-coded:** RCPI1624 (Medium, $151.35/20), RCPI2325 (Medium), RCPI2574 (Medium),
RCPI4064 (Medium) — OK; **RCPI6608 (LOW: $105.60, 11 installs) — FLAG.** All 5 lack verdicts. If/when
they are formally coded, RCPI6608 must be `INCONCLUSIVE (low_confidence)` per the mandatory confidence
gate; RCPI1624 is borderline (just over $150). None fixed here — reported only.

**[2026-07-09] — QUEUED DIRECTIVE (deferred, condition not yet met): re-verify the 5 unbacked "verified" rows AFTER the 8 disputed-A0s.**
The 5 pre-existing rows RCPI1624, RCPI2325, RCPI2574, RCPI4064, RCPI6608 currently show
`coding_status = lens_complete_verified` but with **blank `verdict` AND empty `coder`** — i.e. their
"verified" status rests only on the OLD pre-migration Pattern DB narrative, never on an actual
`wiki/<CODE>.md` file or the current 12-lens / read-first-then-metric discipline. That status is not
trustworthy and must be earned, not inherited.
  - **TRIGGER (not yet met as of this entry):** the 8 disputed-A0 scripts still in the active
    `claimed_complete_NEEDS_VERIFICATION` queue — RCPI4272, RCPI3963, RCPI5956, RCPI4342, RCPI2146,
    RCPI6612, RCPI6436, RCPI1737 — must ALL be coded/complete FIRST.
  - **THEN:** downgrade all 5 from `lens_complete_verified` → `claimed_complete_NEEDS_VERIFICATION`,
    add them to the active coding queue, and code each at FULL RIGOR (all 12 lenses, wiki file,
    read-first-then-metric, per-script commit) — same as every other disputed script.
  - **Confidence-first (mandatory gate) — use the existing `confidence` column label DIRECTLY:**
    RCPI6608 = **Low** → resolves to `INCONCLUSIVE (low_confidence)` regardless of how clean the lens
    read looks. The other four (RCPI1624, RCPI2325, RCPI2574, RCPI4064) = **Medium** → usable as
    primary evidence; take the Medium label at face value, no further scrutiny of the exact spend
    figure needed (this is a deliberate instruction to NOT re-litigate RCPI1624's borderline $151.35).
  - Until the trigger fires, the 5 rows are left AS-IS (still `lens_complete_verified`) by explicit
    instruction — the sequencing (8 disputed-A0s first) is intentional, not an oversight.

**[2026-07-09] — FOUR-LEVER MODEL: accumulating disconfirmation (RCPI5956 corroborates RCPI6370).**
RCPI5956 (Damon's Dream, extended_rof, Medium, CPI $5.74) is an A0 that passes ALL EIGHT gates including
conversion, yet carries LOSING settings on three of four levers: A=damon_dominant (the clearest yet —
Damon 208 mentions vs Talia 48, 4.3:1), C=comfort, D=soft_handextend. B is coded yes (forward union-
question preserved; mate identity merely telegraphed early).

**This is NOT a new record, and the earlier "breaks lever D" framing is withdrawn as inaccurate.** The
already-coded Medium WINNER **RCPI6370 (Damon's Attic) has the identical 3-losing-lever profile**
(damon_dominant + comfort + soft_handextend). And D=soft_handextend is the extended_rof **base norm** —
present in WINNERS 6390 and 6370 — so it is not a lever 5956 "broke." The one D-linked loss, RCPI5125
(LEVER-EXPLAINED), involved a DIFFERENT D value (`soft_anticipation`) in a DIFFERENT base (fitp), whose
winning D is the war-freeze. **Lever D's apparent explanatory power is therefore BASE-SPECIFIC, not
general.**

**Prior record-holder for lever disconfirmation was RCPI3256** (SCALE-WATCH; missed 2 of 4 — A + C — yet
strong CPI #4 of 21). The picture now: A was disconfirmed-as-necessary by 3256 and 6370; C by 3256, 6370,
6390; D by 6370, 6390. RCPI5956 stacks A+C+D in one clean all-gates-pass A0, tying 6370, and adds the most
extreme A-violation + a new opening device + the newest era (5/15/2026).

**Quantified, with the caveat stated:** within extended_rof, damon_dominant winners (6370 $5.91, 5956
$5.74) run ~17-20% costlier on CPI than the talia_suffering winner (6390 $4.91) — SUGGESTIVE that A/C
carry *some* CPI signal, but CONFOUNDED (different opening devices: Damon's Attic vs Damon's Dream vs
Diadom), so not a clean A/C experiment and NOT a gate-level "loss" (every gate passes).

**Synthesis implication (weigh heavily, whichever way synthesis goes):** with each confidence-adequate
data point the four-lever model's predictive power looks WEAKER, not stronger — losing lever settings keep
co-occurring with clean wins, and the one lever that seemed to explain a loss (D) turns out to be
base-specific. The eventual synthesis must weigh whether to (a) revise the model with new levers, or
(b) reconsider whether lever-based prediction is the right frame at all — rather than treat the levers as
established. This is logged alongside the rubric_v1.0 "Known issue" (A4 losers matched winning levers) and
RCPI3256, which point the same direction.

**[2026-07-09] — METHOD RULE: Q1-shorts are segmented ONLY against other Q1-shorts, never against Longs.**
A Q1-short (e.g. RCPI4342, ~15 min, no base merge) and a Long (~50 min, Q1 + base) are DIFFERENT
SUBSTRATES for Q1-segmentation: a Q1-short's Q1 IS the entire piece, whereas a Long's Q1 is only the
segment lying before its base merge. Comparing a short's whole-piece Q1 against a Long's pre-merge Q1
segment is INVALID BY CONSTRUCTION — not merely premature. Consequences:
  - When a Q1-short's only same-opening siblings are Longs, its `q1_family` is **NOT APPLICABLE**
    (flag `q1_family_not_applicable:...`), NOT `q1_family_pending`. Coding those Longs later does NOT
    make them valid segmentation partners; the mismatch is permanent.
  - Revisit a Q1-short's `q1_family` ONLY if another Q1-SHORT sharing its opening device appears in the
    dataset.
  - `opening_device` may still be assigned to a Q1-short from the text/sheet (it is an opening-name label,
    not a family-collapse claim) — the short-vs-short rule constrains `q1_family` only.
  - Applied retroactively to RCPI4342 (Magician Q1-short): its Long Magician siblings RCPI4498/RCPI6181
    are NOT valid partners; `q1_family` flag changed pending → not_applicable.
This refines the marker-based Q1-segmentation method (validated 2026-07-09 above): match substrate
(short↔short, Long↔Long) before comparing Q1-only similarity.

**[2026-07-10] — FINDING: "base" in this dataset can mean a LITERALLY PASTED, unedited ending block —
not merely a structurally-similar tail. A 1.000 tail-Jaccard indicates verbatim copy-paste, distinct
from the 0.70–0.80 range that indicates genuine structural family membership without verbatim copying.**
Surfaced while confirming `base_id=extended_rof` for RCPI6612 (tail-Jaccard against the extended_rof
family). RCPI5956 and RCPI6194 scored **1.000/1.000** on the last-600-token tail. Verified this is NOT a
data-loading bug: the two are genuinely different scripts overall —
  - different SHA1 (c3284f… vs 36baf4…), different lengths (5956 = 8,923 words / 6194 = 8,519 words),
  - completely different openings ("Alpha Damon did not bend for anyone…" vs "Deep within the snowcapped
    mountains… Crescent City…"),
  - full-body Jaccard only **0.62**,
  - yet their **final 1,320 tokens (~4,973 chars, ~15% of each body) are byte-for-byte identical** — the
    entire Damon-finds-Talia-in-attic rescue climax + hand-extend + CTA.
So two supposedly-different scripts share an actually-identical ending, a stronger fact than "same base."
Consequences for reading base_id confirmations going forward:
  - **A 1.000 (or ~0.96–1.00) tail match = suspected literal copy-paste**, not just family membership.
    Note it explicitly as such; do NOT report it as ordinary "tight tail match."
  - **A ~0.70–0.80 tail match = genuine structural family membership WITHOUT verbatim copying** (the
    band RCPI6612 sits in vs RCPI5956: 0.772). This is the normal "same base, independently written"
    signal. RCPI6612 is a member of the 5956-sub-variant but is NOT a literal copy (0.772, not 1.000).
  - Within extended_rof the {6390, 6129, 6087, 6370} sub-variant also shows near-identical endings among
    its members (0.96–1.00) — likely the same copy-paste pattern.
**TODO (flagged, not yet run) — SYSTEMATIC CHECK:** scan ALL base_id-confirmed pairs across the dataset
for 1.000 (or ~≥0.96) tail-Jaccard to find every literal-copy ending cluster. This matters because
literal-copy endings are NOT independent evidence — they should not be double-counted as separate
data points when reasoning about what a given base's ending "does" for CPI/retention. Not run yet;
logged here so it isn't lost.

**[2026-07-10] — TAXONOMY CORRECTION: RCPI6088 & RCPI6607 were mislabeled `fitp`; both are `extended_rof`.
Full chain of corrections + a framing retraction (weight: comparable to the QF06 dissolution).** Triggered
by the systematic tail-Jaccard scan (2026-07-10 above): RCPI6088/RCPI6607 showed 1.000 last-600-token tails
matching the extended_rof 5956-sub-variant, across the fitp/extended_rof label boundary. **Abhi confirmed
directly** the final cliffhanger is verbatim **"He extended his hand toward Talia, palm up. 'Let me prove it
to you.'"** — the extended_rof soft hand-extend, NOT the fitp war-freeze ("WHERE IS MY MATE?!" is absent in
both). The chain of corrections:
  1. **base_id `fitp → extended_rof`** for BOTH (verified via the verbatim hand-extend ending; tail matches
     the 5956/6390/6370 pattern). Flag on both: `base_id_corrected:was_fitp_now_extended_rof_verified_via_
     verbatim_handextend_ending_matches_5956_6390_6370_pattern`.
  2. **cliffhanger_type `tension_injection → soft_handextend`** for BOTH (entailed by the same verified
     ending) → **lever D flips from winning to LOSING** on both.
  3. **RCPI6088 verdict `REWORK → SCALE-WATCH`**: its retention chain fails (3sec/tp/comp) while `v_ctrxcti`
     nominally passes → SCALE-WATCH by the rubric, NOT REWORK (REWORK requires a `v_ctrxcti` FAIL). And
     `v_ctrxcti` (0.00542) was UNRELIABLE anyway — 6088 is outside the all-gates-pass regime. RCPI6607 stays
     **INCONCLUSIVE (low_confidence)** — 8 installs, dispositive regardless of levers.
  4. **FRAMING RETRACTION (state plainly, do not let it quietly vanish — cited elsewhere):** RCPI6088 was
     earlier this session presented as the ONE positive example of `MODEL-BLIND-BUT-DIAGNOSABLE` — the
     12-lens read catching a loss the four levers missed. **That is retracted.** With D correctly coded
     `soft_handextend` (losing), **the four levers DO flag this script** — it was never four-lever-blind; the
     original coding simply had D wrong. (Same class of visible correction as the RCPI5956 "strongest
     counter-example" retraction logged 2026-07-10 above.) The Cinderluna comparison cohort (a `q1_family`/
     opening grouping) is unchanged and still valid for the opening/retention analysis; what was wrong was
     the claim "cliffhanger matches the winners" — Cinderluna winners RCPI5761 (war-freeze) and RCPI4787
     (tension_injection) do NOT use the hand-extend, so 6088's ending differs from them on the losing side.

**base_id recount (direct from status.csv, verify-before-assert):** fitp **16 → 14**; extended_rof **9 → 11**
(rof 4, none_q1_short 2 unchanged). The two moved: {RCPI6088, RCPI6607}.

**De-duplication (confirmed):** RCPI6088/RCPI6607 are a near-twin / rework pair — 4,390-token identical
suffix, full-body Jaccard **0.919**, identical opening. Treat as **ONE data point** for any family-level
tally (same caution as RCPI6129/6390 and RCPI3194/3256). In practice 6607 is already excluded (Low-conf),
so only 6088 would ever have counted — and it is now excluded as a SCALE-WATCH.

**RUNNING TALLY — rev.4 (supersedes rev.3 for RCPI6088).** RCPI6088 moves OUT of
`MODEL-BLIND-BUT-DIAGNOSABLE` and is **EXCLUDED from the loser buckets** (new exclusion reason:
`EXCLUDED — SCALE-WATCH`, i.e. conversion intact/unconfirmable + retention-side leak = not a genuine
CPI-loss; parallel to the RCPI3194 archetype↔CPI-inversion exclusion). Updated confidence-adequate
genuine CPI-losses = **4** (was 5):
  | Category | count | scripts |
  |---|---|---|
  | LEVER-EXPLAINED | 1 | 5125 |
  | MODEL-BLIND-BUT-DIAGNOSABLE | **0** | *(was 1: RCPI6088 — retracted; D is losing, so four-lever-visible)* |
  | MODEL-UNEXPLAINED-DIFFUSE | 3 | 6129, 4414, 4028 |
  | NARRATION-PERSON | 0 | (6087 = low-conf hypothesis) |
  | PRODUCTION-SUSPECTED | 0 | (4830 = low-conf hypothesis) |
  | INCONCLUSIVE-LOW-CONF | 5 | 4830, 6194, 6087, 4343, 6607 |
  | EXCLUDED — ARCHETYPE↔CPI-INVERSION | 1 | 3194 |
  | EXCLUDED — SCALE-WATCH (new) | 1 | **6088** |
  **Headline (rev.4): 4 confidence-adequate genuine CPI-losses — 1 lever-explained (5125), 0 model-blind,
  3 diffuse (6129/4414/4028).** The `MODEL-BLIND-BUT-DIAGNOSABLE` category is now EMPTY: the 12-lens read no
  longer has a case where it out-diagnoses the four levers on reliable data. Cinderluna reliable losers are
  now {5125, 4414, 4028} (6088 removed).

**RCPI6200 — noted for future (NOT acted on):** uncoded (`partial_batch2_flagged`), Cinderluna
opening_device-only (Q1-sim 0.13, below the 0.35 bar → not a genuine q1_family member), and its ending is
the hand-extend. When it is eventually coded it should be `extended_rof`, **not** `fitp` — same mislabel
pattern. Flagged so it isn't re-mislabeled.

**[2026-07-10] — CODING PRIORITY: rof-family expansion (test whether the rof merge contract generalizes
beyond Broken Necklace).** The `rof` merge contract in `model/merge_contracts.md` rests ENTIRELY on the
Broken Necklace opening — all 4 coded rof members (RCPI2488, RCPI2675, RCPI3256, RCPI3194) share that one
Q1. So the rof preconditions, and especially the §4 scent-carrier requirement (mother's **emerald
necklace + letter**), are **genuinely untested** as *general* rof requirements vs Broken-Necklace-specific
devices. **PRIORITY when resuming the not_started queue:** find and code a **non-Broken-Necklace rof-base**
script to test whether the rof preconditions generalize or are Broken-Necklace-specific.
  - **Grounded candidates (exist in the dataset):** bodies carrying the rof-specific **envelope-revelation
    signature** ("I know why your wolf won't awaken" — which distinguishes `rof` from `extended_rof`'s
    hand-extend) AND lacking the Broken Necklace markers ("vipers" / "emerald necklace"):
    **RCPI2469, RCPI2550, RCPI2657, RCPI3193, RCPI3223, RCPI3239** — all `not_started`, Long.
  - At coding time, VERIFY each is genuinely `rof` (via the `"scared the soul out of her"` merge anchor,
    per base_architectures.md) and confirm a non-Broken-Necklace `opening_device` before treating it as the
    generalization test. (Also RCPI2574 — coded Short, base_id blank, carries the envelope signature — worth
    a second look, but the 6 not_started Longs are the primary targets.)
  - Goal: code ≥1 of these before declaring the rof merge contract generalizable. Sequencing vs the
    existing QF04/QF05 natural-experiment targets is Abhi's call.

**[2026-07-10] — TWO STANDING CORRECTIONS FOR THE SYNTHESIS RECOUNT (one LOCKED IN, one PENDING).**
Both were directed by Abhi to shape the upcoming synthesis recount. Correction 1 is locked in now;
correction 2 is analysis-only and must NOT be implemented until after the A4 stress-test batch.

### Correction 1 (LOCKED IN) — four-lever framing demotion
The **12 lenses are PRIMARY**; the four levers are a **partial, base-conditional, lossy subset** — a
compressed heuristic, not the model. Per-lever confidence is non-uniform (mirrored into CLAUDE.md's
FOUR LEVERS section 2026-07-10):
- **D (cliffhanger) — strongest, but base-conditional.** Only lever with a clean documented explanatory
  loss (RCPI5125). But `soft_handextend` is the normal winning ending for `extended_rof` and appears in
  WINNERS (RCPI5956, 6370, 6390) → D predicts a loss only *within a base that expects tension-injection*.
  Condition on base_id always.
- **A / C — suggestive but confounded.** `damon_dominant`+`comfort` recur in A0 WINNERS (5956, 6370, 2488,
  2675, 6612); the within-extended_rof A/C CPI gap is confounded by opening_device.
- **B — poorly specified.** "Preserved past the cliffhanger" was ambiguous and needed mechanism-specific
  coding in RCPI6612/6436 (mate answered early yet a separate question open). Not a crisp binary.
Recount consequence: report via the 12 lenses; treat the four levers as a weak, D-led, base-conditioned
heuristic, not the spine of the analysis.

### Correction 2 (RECOMMENDATIONS ONLY — the 12-lens structure is now PERMANENTLY FIXED) — lens evaluation
**FRAMING SUPERSEDED 2026-07-14:** the earlier "revisit / implement after A4" deferral is REPLACED by a
PERMANENT rule — the 12-lens structure will NEVER be restructured/merged/redefined (see the [2026-07-14]
entry below and CLAUDE.md). The verdicts here are **NOT a to-do list for changing the lenses.** They are
**input for how a future TOOL (Tool 4+) might weight, group, or reason about lens OUTPUTS** — individual
scripts are ALWAYS coded on the unchanged 12 lenses. Read the per-lens verdicts below as tool-weighting
guidance, never as coding-rubric changes:

| Lens | Metric | Verdict | Grounds |
|---|---|---|---|
| L1 PS Science | ThruPlay | **KEEP** | Distinct hook/promise/contract; clean metric. |
| L2 Q1 architecture | 25/TP | **KEEP** | Distinct standalone-Q1 read; clean metric. |
| L3 Q1×Base compat | CTRxCTI | **MERGE (with L4)** | L3 & L4 share the CTRxCTI metric and conversion-contract reasoning; coded near-together across scripts. Candidate single "Q1↔Base↔Cliffhanger conversion contract" lens. Also now backed by `merge_contracts.md` (expand L3 to point there). |
| L4 PS×Q1×Cliffhanger | CTRxCTI | **MERGE (with L3)** | Same as above. |
| L5 Question architecture | Comp_Imp + CTRxCTI | **MERGE / REDEFINE (with L7)** | **The pair Abhi flagged:** L5 & L7 both map to Comp_Imp and have repeatedly shared near-identical completion reasoning (2146, 4272, 6612). Either merge, or redefine so L5 = curiosity/open-question engine (→ CTRxCTI) and L7 = affective ramp (→ Comp_Imp) to end the double-count. |
| L6 POV & narration | CTRxCTI + Carry | **KEEP (redefine metric)** | Distinct read (POV/person/irony; feeds A/C). But shares CTRxCTI with L3/L4/L5 (see cluster note). Keep the read; lean on Carry_3s_TP, de-emphasize CTRxCTI. |
| L7 Emotional beats | Comp_Imp | **MERGE / REDEFINE (with L5)** | See L5. |
| L8 Character economy | Comp_Imp + OCC | **REDEFINE** | OCC has REPEATEDLY turned out NOT to reflect character economy — it is a funnel-shape/volume artifact (RCPI4272 funnel decomposition; char-count guess RETRACTED; 2146/4342 OCC flagged-for-decomp). Decouple L8 from OCC. Also shares Comp_Imp with L5/L7. |
| L9 Opening device | 3Sec | **KEEP** | Clean, distinct, strong (3Sec is a clean gate). |
| L10 Winner-vs-Loser PS | none (internal) | **REDEFINE / DEMOTE** | **The usability case Abhi flagged:** almost every coded script has only ONE PS present → "internal check only, no metric" (2146, 6612, 6436, 1737, 5761…). Rarely applicable as written. Redefine to a cross-script winner-PS-vs-loser-PS comparison, or demote to a conditional check. |
| L11 Concept/family | CPI (quartile) | **KEEP** | The north-star lens; essential. |
| L12 Time & Fatigue | none (modifier) | **RECLASSIFY (modifier, not a diagnostic)** | **The caveat-not-diagnostic case Abhi flagged:** no metric; explicitly "an adjustment factor to ALL the above." Function is a cross-cutting modifier, not a standalone lens. |

**Other overlap/pattern flags (beyond the three Abhi named):**
- **CTRxCTI over-mapping cluster:** L3, L4, L5, L6 ALL map to CTRxCTI — a four-lens redundancy on one
  metric, not just the L5/L7 pair. Any redefinition should spread the conversion signal or consolidate.
- **Comp_Imp cluster:** L5, L7, L8 all map to Comp_Imp — same double/triple-count on completion.
- **Metric-less/modifier group:** L10 (no metric, internal check) and L12 (no metric, modifier) both
  function as checks/modifiers rather than diagnostics — the pattern Abhi flagged for L12 also fits L10.

### 13th-lens assessment (is anything recurring that NO lens captures?)
Reviewed accumulated wiki flags (frequency scan): canon 23, production 14, pacing 11, occ 10, funnel 8,
beat-density 5, scene-fragmentation 3, internal_contradiction 3.
- **LEADING candidate — Pacing / Beat-Density (PROVISIONAL).** Recurs as an ad-hoc flag owned by no lens
  (RCPI2146 late-first-contact ~80%; RCPI4272 scene-fragmentation; RCPI4414/4028 diffuse-pacing; named a
  "5th-axis candidate" 2026-07-09). L7 covers *emotional* beats, not pacing DENSITY.
  **CRITICAL CAVEAT (2026-07-14) — it may be a residual, not a real signal.** This pattern emerged
  specifically in cases where a genuine sub-lever dig came up **EMPTY on every other explanation**
  (RCPI4414, RCPI4028 — both coded MODEL-UNEXPLAINED-DIFFUSE). So it may be functioning as **"the leftover
  explanation when nothing else fits"** — a residual label for unexplained losses — rather than a
  positively-confirmed, independently-diagnosable pattern. Consequence for any future A4 test: it must check
  whether pacing/density has **real, POSITIVE diagnostic power** (does it predict outcomes on its own, on
  cases where the other lenses are NOT silent?), NOT merely whether it remains the fallback label for
  otherwise-unexplained cases. Until it demonstrates positive power it is a residual, not a lens candidate.
- **Funnel-shape / production artifact — recurring but NON-SCRIPT → keep as a mandatory FLAG-check, not a
  creative lens.** (RCPI4272, 2146, 4342, 4830.) It exists to *prevent misattributing* OCC fails to script
  quality (skill Step 3); it is delivery/audience, not creative — so not a creative-science lens.
- **Canon Integrity — recurring (23) with clean pass/fail, BUT orthogonal to CPI → keep as the standing-rule
  flag, not a CPI lens.** RCPI5761 showed a canon_violation was NOT CPI-harmful; canon is content governance,
  not a CPI diagnostic. Do not promote to a lens.
- **Base-specific merge preconditions — already captured in `model/merge_contracts.md`; best handled by
  EXPANDING L3, not a new lens.**

**Bottom line:** the merge/redefine/reclassify verdicts (L3+L4, L5+L7, L6, L8, L10, L12) and the
Pacing/Beat-Density candidate are **permanent-record guidance for a future weighting/grouping TOOL only.**
The 12-lens coding rubric itself is FIXED and never changes (see the [2026-07-14] permanent rule). Nothing
here is a deferred structural change — there is NO future point at which the lenses get merged/redefined.

**[2026-07-14] — PERMANENT RULE: the 12-lens structure is FIXED FOREVER (supersedes "revisit after A4").**
Mirrored into CLAUDE.md's FOUR LEVERS section. The 12 lenses will **NEVER** be restructured, merged,
redefined, or reduced — not after the A4 stress-test, not ever. It is a **fixed rubric, not a
temporarily-fixed one.** Reason: 34+ scripts are already coded under the current 12 definitions; every
future script must remain evaluable on the EXACT same criteria as every prior one. Merging or redefining
lenses at any point would create **two permanently incompatible coding regimes** with no clean way to
reconcile old and new codings — so it will not happen at any point.
- The [2026-07-10] lens-evaluation verdicts (KEEP/MERGE/REDEFINE/RECLASSIFY for L3+L4, L5+L7, L6, L8, L10,
  L12) and the Pacing/Beat-Density 13th-lens candidate **remain valid and useful** — but STRICTLY as input
  for how a future TOOL (Tool 4 or later) might **weight, group, or reason about lens OUTPUTS.** They are
  NEVER a change to how individual scripts are coded or to the 12-lens structure itself.
- This closes the earlier "PENDING / revisit after A4" framing: it was NOT a deferred structural decision.
  Individual-script coding always uses the unchanged 12 lenses. Do not reinterpret this as deferred.

**[2026-07-14] — OPEN CANON QUESTION (flagged, NOT resolved unilaterally): the fitp war-freeze
"WHERE IS MY MATE?!" beta-reveal.** Surfaced while checking the RCPI4064↔RCPI5761 flag. Six fitp scripts
share the IDENTICAL ending beat (Damon roars "Mine"/"WHERE IS MY MATE?!" with Caden & Maya on-scene, AFTER
Talia has crawled away — she is absent/unnamed at the roar), but it is coded inconsistently:
`canon_violation:mate_reveal_to_betas` in **RCPI3249, RCPI4869, RCPI3931, RCPI5761** (all `(canon_flag)`)
vs **clean/watch** in **RCPI4272, RCPI4064**. Verified 2026-07-14 by reading the endings side by side; the
wording is essentially word-for-word across them, and RCPI3249's wiki itself notes "the script does not
show Caden/Maya's explicit on-page realization."
- Interpretive question: does a public roar that Damon HAS a mate (Talia absent/unnamed) count as the betas
  learning that *Talia* is the mate? Genuinely ambiguous; prior coding split 4-2.
- **Recommendation (logged in `model/synthesis.md` §10 item 6): resolve toward CONSISTENT FLAGGING —
  upgrade RCPI4272/4064 to carry the flag, NOT downgrade the four** — because (a) the canon philosophy
  favors disclosure, (b) the "(canon_flag) is permanent / never stripped" rule makes downgrading collide
  with a permanent rule while adding to two is purely additive, (c) it matches the majority read. Needs
  Abhi's explicit OK (it changes two WINNER → WINNER (canon_flag)).
- **Clean distinction to adopt regardless:** the *public war-freeze roar* (Talia unnamed) is the ambiguous
  case; Damon *directly telling* the betas "[Talia] is my mate" (RCPI2574, RCPI1624) is an unambiguous
  violation and stays flagged.
- I reverted a premature downgrade of RCPI5761; all six remain as originally coded pending the ruling.

**[2026-07-14] — RESOLVED BY ABHI: the fitp war-freeze "WHERE IS MY MATE?!" beta beat is a canon flag on
all six.** Supersedes the open question logged above. The identical war-freeze beat (Damon roars
"Mine"/"WHERE IS MY MATE?!" with Caden & Maya on-scene, Talia crawled away/unnamed) had been coded
inconsistently across RCPI3249/4869/3931/5761 (violation) vs RCPI4272/4064 (clean). **Abhi's ruling:
consistent flagging** — RCPI4272 and RCPI4064 UPGRADED to carry `canon_violation:mate_reveal_to_betas_caden_maya`
+ `(canon_flag)`; the four already-flagged scripts unchanged; nothing stripped (additive disclosure, the
flag discloses without downgrading the WINNER verdict). All six now consistent; corpus-wide canon invariant
(canon_violation tag ⇔ `(canon_flag)`) re-verified clean. **Adopted rule:** the *public war-freeze roar*
(Talia unnamed) carries the flag; Damon *directly telling* the betas (RCPI2574, RCPI1624) is the same
violation via a more explicit mechanism. This was a human decision, not automated. Wikis for 4272/4064
updated with the "resolved by Abhi, 2026-07-14" citation.

**[2026-07-14] — SCOPE REINED IN (Abhi's decision): drop A4 family-mapping + drop the $100 exception; hold the Tool-4 line.** After a planning recap (Tool 4 = takes a coded status.csv row → outputs verdict + which-lens/lever; validated by a LOCKED HOLDOUT not used for fitting), three decisions:
1. **Family-mapping / tracker-seeded clustering DROPPED as scope creep.** The batch-wide "family atlas" over the 104 A4s went past the original plan (which named only QF04/QF05 as natural experiments). No further family-hunting. **KEPT as reference — the two already-text-verified clean winner/loser pairs:** Wolfering Heights {A0 RCPI4064 / A4 RCPI4274, Q1-jac 0.95} and Diadom {A0 RCPI6390 / A4 RCPI6129, Q1-jac 0.64} [= QF04]. (None of the family-mapping was ever written to files; it lived in-session only.)
2. **$100 spend exception DROPPED — explicitly, not silently.** A "spend > $100 = usable for the A4 stress-test" rule was *proposed in-session but NEVER committed* to CHANGELOG or status.csv. It is now formally **retracted / not adopted.** The **standard $150 Low/Medium gate stands** for all holdout/stress-test purposes (Low < $150 = validation-only, never primary evidence). This reverses nothing already in the data. **RCPI6194 / RCPI6087 / RCPI6608 remain `INCONCLUSIVE (low_confidence)`** exactly as they already were — the reversion only closes the exception off for future use. (It also contradicted the standing "be strict on confidence" guidance, CHANGELOG note above.)
3. **The 6 `v_ctrxcti`-outside-clean-regime exceptions (RCPI1737, 2574, 2677, 5242, 5530, 5571) — status clarified; a resolution METHOD is still a DECISION NEEDED.** Confirmed all 6 sit outside the all-gates-pass regime (each has ≥1 other gate failing) with CTRxCTI below the ~0.00517 cut yet marked PASS. **What is DOCUMENTED:** the coding-time reading rule — "*Outside that regime, treat `v_ctrxcti` as unreliable and cite raw CTRxCTI*" (CHANGELOG 2026-07-09, line ~237). **What is NOT documented:** the Tool-4 prerequisite "resolve" method — the entry says only that it "MUST be resolved before Tool 4… where `v_ctrxcti`'s rule is currently unknown," with **no specified method or acceptance criterion** (not "exclude from holdout," not a reverse-engineering procedure, nothing). Per "don't invent one," this is **flagged as a decision needed from Abhi** before Tool 4 / the holdout carve. Candidate options (NOT chosen): (i) exclude out-of-regime scripts from the holdout entirely; (ii) restrict the holdout to in-clean-regime scripts only; (iii) have Tool 4 ignore the `v_ctrxcti` gate and read raw CTRxCTI/CPI outside the regime; (iv) reverse-engineer the out-of-regime `v_ctrxcti` rule to a documented accuracy first.
Next step after this: carve the locked holdout — held for Abhi's go, NOT part of this pass.

**[2026-07-14] — RESOLVED (Abhi's decision, option iii): Tool 4 reads RAW CTRxCTI/CPI outside the clean regime; NO exclusion.** Closes the v_ctrxcti-exception open item from the entry above.
- **Decision:** for the 6 known out-of-regime scripts (RCPI1737, 2574, 2677, 5242, 5530, 5571) **and any future script that falls outside the all-gates-pass regime**, Tool 4 does **NOT** exclude them from scoring or from the locked holdout. Instead it **reads raw CTRxCTI and raw CPI directly** rather than trusting the `v_ctrxcti` PASS/FAIL flag.
- **Scope of this decision (important):** this is a **deliberate behavioral choice, NOT an explanation.** The underlying mechanism — *why* `v_ctrxcti` masks (marks PASS below the ~0.00517 cut) outside the clean regime — **remains undocumented and unexplained.** This decision only tells Tool 4 how to BEHAVE when it hits such a case, not what causes it. The "unexplained mechanism" item stays open as a separate, lower-priority curiosity (does not block Tool 4).
- **Concrete rule Tool 4 must implement:** IF a script is outside the all-gates-pass regime (≥1 of the other seven gates fails/NA), THEN do **not** treat the `v_ctrxcti` PASS/FAIL label as reliable signal — use the **raw CTRxCTI value + raw CPI** directly in the verdict/mechanism reasoning. IF inside the clean regime (all other gates pass), the `v_ctrxcti` label is reliable (`CTRxCTI ≥ ~0.00517`) and may be used as-is.
- **Consistency check (Tool 4 must match the human coder, not set a new standard):** this is exactly how the two already-coded exceptions were hand-coded. RCPI1737 wiki: *"The PASS label is masking a sub-threshold value… Conversion is NOT treated as intact — the raw figure is weak. This directly shaped the verdict"* (read raw CTRxCTI 0.00391 + CPI $7.99). RCPI2574 wiki: *"v_ctrxcti is a sub-threshold masked PASS (unreliable) — not leaned on; the decent CPI carries the north-star read"* (read raw CTRxCTI 0.00361 + CPI $4.86). Both carry `vctrxcti_exception`/unreliable flags. Tool 4's rule = the existing coding-time rule (CHANGELOG 2026-07-09: "*Outside that regime, treat `v_ctrxcti` as unreliable and cite raw CTRxCTI*"), now made explicit for the automated tool. No new standard introduced.
- **Status:** the v_ctrxcti-exception PRE-REQ for Tool 4 is now **CLOSED** (behavior specified). Remaining Tool-4 pre-reqs: carve the LOCKED HOLDOUT (not started) — **held for Abhi's explicit go, separate step.**
