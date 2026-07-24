# TAB Diagnostic Tool — Architecture Specification

**Status:** Pre-build reference document. Use this when moving to tool development.
**Last updated:** 2026-07-15
**Author:** Claude Sonnet 4.6 (session with Abhi Wadhwa)

---

## 1. Purpose and Scope

The tool takes a TAB promotional script that has been written and tested at least once,
finds structural loopholes (the specific reasons it is failing or underperforming), and
produces either:

- A **brief** — a structured list of loopholes with descriptions of what needs to change and why
- A **full rewrite** — a revised version of the script with the loopholes resolved

The user selects which output they want. The tool must deliver both capabilities
independently; neither is a prerequisite of the other.

**What the tool is NOT:**
- It is not a first-draft generator (it diagnoses scripts that have been tested)
- It is not a production quality assessor (production = constant, excluded from scope)
- It is not a canon violation checker (canon violations are out of scope entirely)
- It does not handle short assets (NCPI / Length = Short) — those are a separate learning

---

## 2. Input Specification

### Required inputs (always):
- **Script body** — the full script text (Q1 + base sections)
- **base_id** — which base the script is on: `fitp`, `rof`, or `extended_rof`
- **q1_family** — which Q1 family this script belongs to, if known. If unknown, pass `unknown`.
  Agent-L11 will attempt to detect the family from the script text by comparing the Q1 premise
  to patterns in `model/q1_architecture_map.md`. If detection fails, it outputs `family_unrecognized`
  and Tier 3 family-specific discriminants are skipped — Tier 1+2 global diagnosis still runs.

### Required inputs (for tested scripts):
- **Performance metrics** — from `diagnostic/data/TAB_Layer1_Verdicts.csv`:
  `3Sec, ThruPlay, 25/TP, CTRxCTI, OCC, Comp025_Imp, Comp_Imp, CPI, Confidence`
- **Gate results** — from `data/status.csv`:
  `v_3sec, v_tp, v_25tp, v_ctrxcti, v_occ, v_q1, v_comp`

### Optional inputs (improves resolution quality):
- **PS variants** — array of `{variant_text, thruplay_pct}`. If not provided, L10-A
  (swap to better-performing variant) is skipped; tool goes directly to L10-B assessment.
  These are NOT required — do not block the diagnostic if they are absent.
- **Family context** — CPI of other scripts in the same q1_family (used for SCALE-WATCH
  Case 3 CPI comparison; the tool can also look this up from `data/status.csv` if not provided)
- **Opening device** — if different from q1_family name
- **q1_word_count** — integer. Word count of the Q1 section. Pre-computed from `data/status.csv`
  for coded corpus scripts. For new scripts, Agent-L2L3 estimates this from the text.
- **named_character_count** — integer. Count of distinct named characters in the full script.
  Pre-computed from `data/status.csv` for coded scripts. For new scripts, Agent-L2L3 counts
  from the text. Used for Tier 4 character-economy detection.

### Exclusions:
- Scripts with `confidence = Low` → return `INCONCLUSIVE (low_confidence)` immediately,
  do not run the full diagnostic
- Scripts with `length = Short` → out of scope, return "Short asset — excluded from this model"

---

## 3. Three-Phase Workflow Architecture

### Phase 1 — Parallel Lens Reads

Nine agents run simultaneously. Each receives: (a) the full script text,
(b) the lens rules for its assigned lens(es) only, (c) base_id and q1_family.

**No agent sees performance metrics during Phase 1.** Text-first sequencing is enforced
by design — metrics are injected in Phase 2.

**`to_extract` ROF group — mandatory scoping before Phase 1 results are used:**
Before Phase 2 applies discriminant checks, it must confirm whether this script is a
ROF extraction script. Detection: `q1_architecture_verdict = to_extract` in Agent-L11's
structured output (or from status.csv for corpus scripts). If confirmed:
- **Skip Tier 2 entirely** — `damon_appearance_timing = late` is NOT a loser signal here.
  Damon's entry timing is structurally dictated by the extraction premise, not a creative choice.
- **Skip Tier 3** — within-`to_extract` discriminants have not been built (insufficient coded A4 data).
- **Apply Tier 1 global checks only** (split_pov, repetitive suffering, l4_break_point).
- Phase 3 output must note: "`to_extract` ROF script — Damon timing discriminant not applicable;
  within-group analysis pending more coded A4 data."

| Agent | Lenses covered | Primary question |
|---|---|---|
| Agent-L1 | Lens 1 (PS Science) | Does the PS hook earn viewership? |
| Agent-L2L3 | Lenses 2+3 (Q1 Architecture + Base Compat) | Is the Q1 well-built and does it merge cleanly? **Metric note:** L2 cross-references **25/TP** (not CTRxCTI). L3 cross-references **CTRxCTI** (clean-regime only). Pull and report both separately. Also outputs: `named_character_count`, `q1_word_count`, `total_word_count`, `q1_proportion`. |
| Agent-L4 | Lens 4 (Chain) | Where in the PS→Q1→Cliffhanger chain does it break? |
| Agent-L5 | Lens 5 (Question Architecture) | Is the question chain intact end-to-end? |
| Agent-L6 | Lens 6 (POV & Narration) | Is POV anchored? Is narration person stable or shifting? Which direction? Is irony dread or comfort? |
| Agent-L7 | Lens 7 (Emotional Beats) | Is the suffering→payoff→escalation structure correct? |
| Agent-L9 | Lens 9 (Opening Device) | Does the first line earn the 3-second threshold? |
| Agent-L10 | Lens 10 (Winner vs Loser PS) | Is the right PS variant deployed? |
| Agent-L11 | Lens 11 (Q1 Architecture vs Base) | Does this Q1 type belong on this base? Terminal verdict authority. **Family detection:** if input `q1_family = unknown`, compare the Q1 premise to family descriptions in `model/q1_architecture_map.md` and output `q1_family_detected` (best match string) or `family_unrecognized`. If unrecognized, Tier 3 discriminants are skipped — note this in output. |

**Agent-L6 narration-person classification (three-way, not binary):**
Agent-L6 must classify the narration-person pattern and handle each case differently:

| Pattern detected | Classification | Tool action |
|---|---|---|
| `pov_anchor = split_pov` | Tier 1 kill flag — global, 0% false positive | Definitive verdict, no family match needed. Plain-language output: "Story splits between two POV characters — never produces a winner." |
| `narration_person_shift = q1_to_base_shift` or `dual_pov` | Tier 3 corpus-backed flag — Confirmed (N=3 distinct Q1 concepts) | Corpus-backed verdict given. Cite the relevant natural experiment from the known family if q1_family matches; otherwise state the cross-family signal. |
| 3rd-person Q1 → 1st-person body | Not flagged | Corpus shows this direction can win (RCPI4272 Broken_Prophecy). Do not flag. |
| Novel/untested shift not matching above | Low-priority flag | Output: "Narration voice shifts at the merge point. Unknown whether this matters for your specific concept — flag for human review if script underperforms." |

**Phase 1 output per agent:** A structured finding block containing:
- Active loophole flags (from the lens's defined flag list)
- Confidence in each flag: HIGH / MEDIUM / UNCERTAIN
- Verbatim quotes from script that evidence each flag
- For L4 only: the final 2 lines of the script quoted verbatim + cliffhanger classification
- For L6 only: narration-person classification (one of the four rows above) + which POV character anchors the body and cliffhanger

**Phase 1 data sources:**
- Script body: direct input or `diagnostic/data/TAB_Phase2_259_Scripts__Scripts.csv`
- Lens rules: `model/lens_rules.md`
- Q1 architecture patterns: `model/q1_architecture_map.md` (for L2/L3 and L11)
- PS gallery: `model/ps_gallery.md` (for L10)

### Phase 2 — Synthesis

One synthesis agent receives all nine Phase 1 findings simultaneously.

**Tasks:**

**Step 0 — Discriminant Gate (runs first, before metric injection)**

Using Phase 1 structured output fields (not free-form flags — this is why the schema fields matter):

1. **Confidence check:** If `confidence = Low` (spend < $150) → return
   `INCONCLUSIVE (low_confidence)`. Stop immediately. Do not run Steps 1–4.

2. **`to_extract` check:** If `q1_architecture_verdict = to_extract` → route to the
   `to_extract` diagnostic path: apply Tier 1 checks only (Steps 4–5 below); skip Tier 2
   (Step 6) and Tier 3 (Steps 7–8). Note in Phase 3 output.

3. **Terminal check — KILL short-circuit:**
   - If `q1_architecture_verdict = terminal` → **KILL**. Stop immediately. Do not run
     Steps 1–4. Phase 3 receives one instruction: output the KILL brief only (Section 6A
     KILL schema). No loophole list — it is moot.
   - If `q1_architecture_verdict = base_mismatch` → check `model/q1_architecture_map.md`
     whether this Q1 architecture has won on a different base. If yes → REWORK with
     base-switch recommendation (not KILL). If it fails on all tested bases → KILL.

4. **Chain break check:**
   - If `l4_break_point ≠ none` → flag REWORK candidate. Record which break tier
     (ps / q1 / cliffhanger / execution_diffuse). If KILL also fires from Step 3, KILL takes precedence.

5. **Split POV check:**
   - If `pov_anchor = split_pov` → flag REWORK: "Narrative voice split — Tier 1 kill
     flag, zero false positives in corpus." Cite Phase 1 L6 evidence quote.

6. **Suffering type check:**
   - If `suffering_type = repetitive` → flag REWORK: "Flat/circular emotional arc —
     Tier 1 kill flag, zero false positives in corpus." Cite Phase 1 L7 evidence quote.

7. **Damon appearance timing — base-conditioned (Tier 2, skip for `to_extract`):**
   - If `damon_appearance_timing = late` AND `base_id ∈ {fitp, rof}` → flag REWORK:
     "Damon arrives too late for this base type (Tier 2, 95% precision on fitp/rof)."
   - If `damon_appearance_timing = late` AND `base_id = extended_rof` → **no flag.**
     Late Damon is structurally expected on extended_rof (RCPI6390 wins with late entry).
   - If `q1_architecture_verdict = to_extract` → **skip this check entirely.**

8. **Narration-person check — family-conditioned Tier 3:**
   - If `q1_family ∈ {Damon's Attic, Wolfering Heights, Damon's Dream}` AND
     `narration_person_shift ≠ stable` → flag REWORK: "Narration person shifts at the
     Q1-to-base boundary — Confirmed signal (N=3 distinct Q1 concepts), predicts
     CTRxCTI FAIL. Note: L6-H predicts CTRxCTI failure, not necessarily CPI failure
     (RCPI3962 is a CPI inversion with L6-H firing)."

9. **Magic Mirror irony check — Tier 3, provisional:**
   - If `q1_family = Magic Mirror` AND `irony_direction = comfort` → flag for REWORK with
     caveat: "Comfort irony within Magic Mirror family — provisional signal (N=1 loser,
     confounded by script length in RCPI4013). Low confidence — treat as supporting evidence
     only, not a definitive verdict driver."

10. **Proceed to Steps 1–4** with all discriminant gate flags set. If any KILL fired in
    Step 3, do not proceed — return KILL immediately.

---

1. **Metric injection** — pull performance metrics from `diagnostic/data/TAB_Layer1_Verdicts.csv`
   and `data/status.csv`. For each lens finding, check whether the metric
   confirms or contradicts the textual finding. State mismatches plainly.

2. **Loophole prioritization** — rank all active flags by severity:
   - **Tier 1 (Terminal):** L11-C fires (Q1 not viable on any base) → all other fixes are moot
   - **Tier 2 (Conversion failure):** L4 chain break + L3 merge failure + L1 broken contract
   - **Tier 3 (Completion failure):** L5 question dropout + L7 suffering desert + L6 POV break
   - **Tier 4 (Threshold failure):** L9 opening device + L1 hook parsimony + L6 narration stability
   - **Tier 5 (Internal validity):** L10 wrong PS variant

3. **Root cause identification** — find flags across multiple lenses that point to the
   same underlying problem. Common co-occurrences:
   - L4 chain break + L5 premature core question resolution → same root: Q1 resolves too early
   - L6 Damon interiority + L7 wrong interaction type → same root: comfort irony baked in
   - L2 dead-end Q1 + L5 no carry-forward → same root: Q1 self-contained, no hook into base

4. **Verdict assignment** — following the verdict rubric from `CLAUDE.md`:

   | Verdict | Gate condition | Requirement |
   |---|---|---|
   | WINNER | All gates PASS | Lever profile matches winning settings |
   | REWORK (clean) | All gates PASS except v_ctrxcti | v_ctrxcti FAIL (CTRxCTI < 0.00517) + specific discriminant identified |
   | REWORK (mixed) | v_ctrxcti FAIL + one or more retention gates also FAIL | v_ctrxcti clearly below 0.00517; diagnose with mixed-fail caveat |
   | SCALE-WATCH | v_ctrxcti PASS (or unreliable) + one or more retention gates FAIL | Full retention-side diagnostic + fix suggestions still output — verdict label reflects lower urgency, NOT absence of a fix |
   | SCALE-WATCH | All gates PASS but CPI elevated vs family peers | Fine-tuning opportunity; output optimization suggestions |
   | SCALE-WATCH | CPI-inversion (A4 archetype, CPI ≤ 1.10× best family winner) | Verdict follows CPI reality, not gate-derived archetype |
   | KILL | L11-C fires (terminal concept) or L4 break + L11 base_mismatch both fire | Single recommendation: replace Q1 concept |
   | INCONCLUSIVE | Confidence = Low (spend < $150) | Return immediately at Step 1; do not run diagnostic |

   **Critical SCALE-WATCH rule:** SCALE-WATCH does NOT mean no fix is available. It means the conversion layer is sound (or unconfirmable) and the issue is retention-side — lower urgency than REWORK, but the tool ALWAYS outputs:
   - Which retention gate is failing
   - Which lens explains the failure
   - A specific plain-language fix suggestion (where corpus supports it)
   - Urgency framing: "Conversion is working — fix this to improve volume, not to rescue a broken script"

   **v_ctrxcti reliability rule:** v_ctrxcti is ONLY reliable when all other gates PASS (the clean regime). If any other gate fails, v_ctrxcti is unreliable — do not use it to confirm or deny a conversion failure. Short scripts (Length = Short, V_Q1 = NA) are structurally outside the clean regime and must never use v_ctrxcti as a conversion signal.

   If L11-C fires regardless of other lens results: KILL.

**Phase 2 output:**
- Prioritized loophole list (Tier 1 first)
- Root cause groupings (where multiple flags share one fix)
- Verdict with citing lenses
- Metric confirmation/contradiction notes

**Phase 2 data sources:**
- Phase 1 findings (all nine agent outputs — structured fields, not just flags)
- `diagnostic/data/TAB_Layer1_Verdicts.csv` (metric figures: ThruPlay, 25/TP, CTRxCTI, Comp_Imp, CPI, etc.)
- `data/status.csv` (gate pass/fail + A0 scripts in same q1_family, for SCALE-WATCH Case 3
  CPI comparison: filter `archetype = A0` AND `q1_family = [this script's family]` AND
  `base_id = [this script's base]` → get min CPI → apply the ≤1.10× inversion threshold)
- `model/q1_architecture_map.md` (family verdict + family CPI context, for base_mismatch
  resolution in Step 3 and SCALE-WATCH Case 3)
- `model/discriminant_model.md` Section 3 (Tier 3 family-specific discriminants and
  natural experiments to cite in finding output)

### Phase 3 — Resolution

One resolution agent receives the Phase 2 synthesis.

**Family-conditioned prescription depth:**

Phase 3 must check whether the script's `q1_family` has a confirmed corpus winner with a
natural experiment before deciding how deep to go on fix suggestions.

| Family status | Prescription level | What Phase 3 outputs |
|---|---|---|
| Known family with corpus winner + Tier 3 natural experiment | Level 1 — Prescriptive | Specific fix citing the winner: "The winning version of this concept (RCPI6370) holds stable 1st-person throughout. The losing version (RCPI6372) makes the switch and fails at the same gate." |
| Known family, no within-family natural experiment | Level 2 — Directional | Cross-family pattern cited: "This shift pattern fails in 3 tested concept families. Direction: hold the body narration voice consistent." |
| Unknown / new family | Level 3 — Structural only | Tier 1+2 global diagnosis given in full. Tier 3 findings flagged: "Narration voice shifts at the merge point. No corpus comparison available for this concept. Flag for human review if script underperforms." |

**User selects one of two modes:**

**Mode A — Brief:**
Produces a structured document covering:
- Verdict + confidence
- Prioritized loophole list with plain-language findings and fixes (see Section 6A)
- Root cause groupings (where multiple flags share one fix)
- Prescription level stated explicitly (Level 1 / Level 2 / Level 3 — so the writer
  knows how confident the fix suggestion is)

**Mode B — Full Rewrite:**
Produces a revised script with:
- The same base architecture (Q1 + base structure preserved)
- All Tier 1–3 loopholes resolved in the text
- Tier 4–5 fixes applied where they do not conflict with Tier 1–3 fixes
- Rewrite guardrails applied (see Section 7)
- Change log: for each modification, which loophole it addresses and the prescription
  level of confidence behind it

**Phase 3 data sources:**
- Phase 2 synthesis
- `model/ps_gallery.md` (if L10-B fires and a new PS must be written)
- `model/q1_architecture_map.md` (if base switch is recommended by L11)
- `model/discriminant_model.md` Section 3 (Tier 3 family-specific discriminants + natural experiments to cite)

---

## 4. Lens Lever System and Evolution

### How levers are defined
The sub-lenses (L1-A through L11-C) in `model/lens_rules.md` are the diagnostic criteria
each Phase 1 agent applies. They are empirically derived from reading 58+ scripts
(21 A0 winners + 37 A4 losers) and are tracked with confidence levels in
`model/lens_levers.md`.

### How levers evolve
**Trigger:** The family synthesis checkpoint in SKILL.md Step 11 (fires when a Q1 family
reaches 3+ coded members). At that point:
1. Review whether the family's findings confirm, contradict, or add to any existing lever
2. Update `model/lens_levers.md` with the new evidence (N distinct Q1 concepts)
3. If a lever's confidence changes (provisional → confirmed, or confirmed → contradicted),
   update `model/lens_rules.md` accordingly
4. Commit the update as a docs commit

**What does NOT trigger a lever update:**
- A single new script (n=1 is always provisional)
- A near-twin of an already-counted concept (same concept, not new evidence)
- Low-confidence scripts

### Lever confidence tiers
- **Provisional** — backed by 1 distinct Q1 concept. Valid but treat with caution.
- **Suggestive** — backed by 2 distinct Q1 concepts.
- **Confirmed** — backed by 3+ distinct Q1 concepts from different families.
- **Contradicted** — a prior confirmed lever has been falsified by a clean counter-example.
  Do not delete; mark as contradicted + cite the counter-example.

---

## 5. Data Sources and File Map

| File | Role in tool |
|---|---|
| `model/lens_rules.md` | Primary diagnostic rules — what each Phase 1 agent applies |
| `model/lens_levers.md` | Lever tracking — evidence base and confidence per lever |
| `model/q1_architecture_map.md` | Q1 family × base compatibility — feeds L2/L3/L11 |
| `model/ps_gallery.md` | Winning PS texts by family — feeds L10-B (new PS writing) |
| `data/status.csv` | Gate pass/fail, archetype, confidence, q1_family, base_id, verdict |
| `diagnostic/data/TAB_Layer1_Verdicts.csv` | Actual metric figures (ThruPlay, CTRxCTI, Comp_Imp, CPI, etc.) |
| `diagnostic/data/TAB_Phase2_259_Scripts__Scripts.csv` | Script bodies and PS texts |
| `model/merge_contracts.md` | Base-level preconditions — feeds L3 merge integrity check |
| `wiki/<SCRIPT_CODE>.md` | Full 12-lens findings for coded scripts — reference for L11 patterns |

---

## 6. Output Formats

### Two-layer output architecture

The tool operates on two layers that must be kept separate:

**Layer 1 — Diagnostic engine output (internal):** Technical findings in lens/gate language.
Used by Phase 2 synthesis and for the internal change log. Never shown to writers directly.

**Layer 2 — Writer-facing output (external):** Plain creative language. No lens numbers,
no gate names, no metric codes. Writers speak in story, character, voice, and urgency —
the tool must meet them there. Phase 3 translates every diagnostic finding before output.

**Translation table (diagnostic engine → writer language):**

| Internal finding | Writer sees |
|---|---|
| `pov_anchor = split_pov` | "The story can't decide whose story it is — it splits between characters. Listeners lose their anchor. Fix: commit to one character's perspective throughout." |
| `narration_person_shift = q1_to_base_shift` | "The opening uses a close personal voice ('I felt...') then switches to a distant narrator for the main story. Listeners lose immersion right at the install decision point." |
| `narration_person_shift = dual_pov` | "The story shifts POV character mid-script (Damon's 'I' becomes Talia's 'I'). The listener loses their anchor at the merge point." |
| `suffering_type = repetitive` | "Talia's suffering feels circular — the same bad things keep happening without escalating. Listeners feel stuck and disengage before the end." |
| `q1_architecture_verdict = terminal` | "This story concept can't create the 'I need to know what happens next' feeling on any tested base. The premise doesn't pull toward an install." |
| `q1_architecture_verdict = base_mismatch` | "The opening story and the main story don't fit together — they feel like two different shows joined at the middle." |
| `l4_break_point = cliffhanger` | "The ending doesn't leave enough urgency to install. The listener feels resolved, not hooked." |
| `l4_break_point = q1` | "The opening story wraps itself up completely — there's no open question left to pull the listener into the app." |
| `l4_break_point = ps` | "The ad teaser makes a promise the story doesn't keep." |
| `damon_appearance_timing = late` (fitp or rof base only) | "Damon shows up too late. Listeners lose interest before the most important character arrives." **Note to renderer: do NOT output this finding for `extended_rof` scripts — late Damon entry is structurally expected on that base and can win (RCPI6390). Also do not output for `to_extract` scripts.** |
| `named_character_count > threshold` | "Too many named characters. Listeners can't track the cast and start tuning out." |
| `q1_overload` | "The opening tries to set up too many storylines at once. Pick the single most important hook and cut the rest." |
| v_3sec FAIL | "Listeners are skipping in the first 3 seconds — the very first line isn't stopping the scroll." |
| v_tp FAIL | "Listeners are dropping off in the first 15 seconds — the hook isn't strong enough to make them stay." |
| v_comp FAIL | "Listeners who start aren't finishing — something in the middle of the story is losing them." |
| v_occ FAIL | "Listeners aren't choosing to re-engage with the story organically — something is suppressing their initiative to continue." |
| v_ctrxcti FAIL (clean regime) | "Listeners are finishing the ad but not installing — the story isn't creating enough urgency to find out what happens next." |

---

### 6A. Brief output schema (writer-facing)

Each finding has four parts: what's wrong, where in the script, why it matters, and
what to fix. The script excerpt is mandatory — without it the writer has to guess where
the problem is, which makes the finding useless.

```
VERDICT: [WINNER / REWORK / SCALE-WATCH / KILL / INCONCLUSIVE]
Confidence: [Medium / Low — only shown if Low or borderline]
CPI: $X.XX | Spend: $XXX | Installs: N

━━━ FINDING 1 (most severe first) ━━━

WHAT'S WRONG:
  The story can't decide whose story it is — it splits between Talia
  and Damon as equal narrators. Listeners lose their anchor.

WHERE IN YOUR SCRIPT:
  ┌─ Lines 1–12 (Damon's POV):
  │  "I watched her from the shadows, my wolf straining against my control..."
  │
  └─ Lines 47–61 (switches to Talia's POV):
     "I had no idea he was watching. All I knew was the cold stone floor
      beneath my feet and the Alpha's voice echoing down the corridor..."

  [The script continues switching between the two voices four more times
   — at lines 89, 134, 201, and 278.]

WHY IT FAILS:
  No A0 winner in the corpus uses a split POV. Every time the narrator
  switches, the listener has to re-orient — that friction accumulates
  exactly where you need them most engaged.

FIX:
  Choose one anchor character and hold it throughout. If Damon opens
  the story, Damon narrates everything. Cut all Talia-POV passages or
  rewrite them as Damon observing Talia from the outside.

Fix confidence: HIGH — global rule, zero exceptions in corpus.

━━━ FINDING 2 ━━━

WHAT'S WRONG:
  Talia's suffering repeats the same pattern three times without
  escalating. Listeners feel stuck and disengage before the end.

WHERE IN YOUR SCRIPT:
  ┌─ First cycle (lines 34–67):
  │  "Alpha Edward's fist connected with my jaw... I picked myself up
  │   from the stone floor, blood on my lips."
  │
  ├─ Second cycle (lines 112–145) — same pattern:
  │  "The blow came without warning... I pressed my back against the
  │   wall and forced myself upright."
  │
  └─ Third cycle (lines 189–223) — same pattern again:
     "I couldn't stop the cry that escaped me... Somehow I found my
      feet once more."

WHY IT FAILS:
  Each cycle is structurally identical: hit, fall, recover. There is
  no new information, no new threat, no escalation. Listeners who
  reach line 189 have already seen this twice and disengage.

FIX:
  Each act of suffering must introduce something new — a new threat,
  a revealed secret, or a higher stake. Cycle 1: establish the danger.
  Cycle 2: raise it (Edward threatens something Talia cares about, not
  just Talia herself). Cycle 3: the highest possible stake before the
  mate-bond reveal.

Fix confidence: MEDIUM — pattern consistent across 3 families,
no single clean natural experiment.

━━━ IF SCALE-WATCH ━━━

Conversion: Working — listeners who finish are installing.

Retention leak detected:

WHERE IN YOUR SCRIPT (the drop-off point):
  ┌─ Lines 201–267:
  │  "Sylvie's voice filled my mind for the third time that morning.
  │   'You are chosen, Talia. The Moon Goddess herself...' She went on
  │   for what felt like an eternity, explaining the prophecy again..."

WHY IT MATTERS:
  Listeners are completing the first half but dropping before the end.
  The Sylvie explanation sequence at lines 201–267 is the most likely
  drop point — it pauses all external action for an extended internal
  dialogue the listener has already heard twice.

FIX:
  Cut Sylvie's third explanation to two lines maximum. The listener
  already knows Talia is chosen — re-explaining it stalls the story
  at the worst moment.

Urgency: Lower than REWORK — conversion is sound. Fix this to
improve volume, not to rescue a broken script.

━━━ IF KILL ━━━

This concept doesn't work as an ad on any tested base.

WHERE THE CONCEPT FAILS:
  ┌─ The core premise (lines 1–45):
  │  "[quote the Q1 concept opening]"

  The Pack Trial concept — a Q1 built around alpha selection rituals —
  has been tested across 12 scripts on two bases. Zero wins. The
  premise cannot generate the 'I need to know what happens next'
  urgency that drives installs.

A targeted rewrite won't reach CPI target. Start with a new concept.
```

**Rule:** Every finding must quote the specific lines from the submitted script. The
Phase 1 agent extracts verbatim quotes as evidence — Phase 3 surfaces those quotes
directly in the output, wrapped in plain-language context. A finding with no script
quote is incomplete and must not be output.

**Quote selection rule:** Quote the earliest occurrence of the problem plus one
recurrence if the pattern repeats. For patterns that repeat many times, note the
count ("the script continues switching four more times — at lines 89, 134, 201,
and 278") rather than quoting every instance.

---

### 6B. Full rewrite output (writer-facing)

Full revised script text followed by a plain-language change log. Each change log
entry references the original lines that were changed so the writer can compare:

```
━━━ WHAT WAS CHANGED AND WHY ━━━

[1] Opening line rewritten (was lines 1–3).

    Original:
    "Alpha Damon stood at the window, his jaw tight, watching the
     omega girls file into the courtyard below."

    Rewritten to:
    "I heard her scream before I saw her — the kind of sound that
     reaches your wolf before your ears do."

    Why: Listeners were skipping in the first 3 seconds. The original
    opens on Damon observing passively. The rewrite opens on immediate
    danger that forces the listener to ask what happened.

[2] Narration voice held consistent from line 89 onward (was switching
    between 1st and 3rd person at lines 89, 134, 201, 278).

    Problem: Story switched from Damon's close first-person to
    third-person narrator at the base merge — listeners lost immersion
    at the install decision point.

    Change: Maintained Damon's 'I' voice through the base section.
    All "Damon watched" / "he felt" constructions converted to
    "I watched" / "I felt".

    Evidence: Winning version of this concept (RCPI6370) uses stable
    first-person throughout and converts. Losing version (RCPI6372)
    makes the same 1st→3rd switch and fails at the same gate.
...
```

**Note:** Internal lens/gate codes never appear in writer output. The change log
cites corpus script codes only for Level 1 prescriptions (direct natural experiment
for this concept family). For Level 2/3 suggestions, the evidence is described in
plain language without script codes.

---

## 7. Rewrite Guardrails (to be defined)

**Status: PENDING** — guardrails for the full rewrite (Mode B) are not yet defined.
They should cover: Talia's voice and interiority rules, Damon's characterisation rules,
dialogue density targets, world-building consistency rules, and length constraints.

**Decision: Build guardrails after all family coding is complete**, so they can be grounded
in the full dataset rather than the current 58-script subset.

**What the tool must NOT do in any rewrite:**
- Introduce canon violations (Talia warmth toward Damon before meeting him in base;
  Caden/Maya learning Talia is Damon's mate in Q1; bond secrecy broken)
- Change the base architecture (the shared tail is fixed across all scripts on that base)
- Resolve questions that should remain open at the cliffhanger
- Introduce new named characters beyond what the script already has

---

## 8. Build Prerequisites

Before beginning tool development, the following must be complete:

| Prerequisite | Status | Owner |
|---|---|---|
| All 10 lens rules finalized with sub-lenses and resolutions | DONE (2026-07-15) | `model/lens_rules.md` |
| Wolfering Heights and Diadom A4 scripts fully coded | PENDING | Next coding session |
| All A4 scripts coded (currently 37/116 A4s coded) | PENDING | Ongoing |
| `model/q1_architecture_map.md` populated with real data | PARTIAL (2026-07-15) | Fill during synthesis passes |
| `model/ps_gallery.md` populated | DONE (2026-07-15) | `model/ps_gallery.md` |
| Rewrite guardrails defined | PENDING | After full coding complete |
| `model/lens_levers.md` confidence levels verified | PARTIAL (2026-07-15) | Fill during synthesis passes |
| Backfill of 3 new status.csv columns | PENDING | Incremental during synthesis |

**Recommended build order:**
1. Complete Wolfering Heights + Diadom coding
2. Run family synthesis passes for all 3+ member families
3. During synthesis: backfill status.csv columns + update lens_levers.md
4. Define rewrite guardrails
5. Build Phase 1 agents (lens readers)
6. Build Phase 2 synthesis agent
7. Build Phase 3 resolution agent (brief mode first, rewrite mode second)
8. Test on 3 known scripts (1 WINNER, 1 REWORK, 1 KILL) as validation

---

## 9. Known Data Gaps at Build Time — and How the Tool Resolves Each

Three gaps were identified during pre-build data preparation (2026-07-15). Each is
documented here so it is addressed at build time without a separate reminder.

**Gap 1 — Sub-lens flags not stored as structured fields in status.csv**

*What the gap means:* The 72 existing wiki files record lens findings in prose without
sub-lens codes. The tool cannot query "which scripts have L6-B flagged" from a CSV column.

*How the tool resolves it:*
- For diagnosing a NEW script: irrelevant. The Phase 1 agents read the script directly
  and apply `model/lens_rules.md` — they do not need pre-extracted wiki data.
- For pattern learning across historical scripts: agents read `model/lens_levers.md`
  (which has the aggregate patterns) and `model/q1_architecture_map.md` (family-level
  verdicts). Individual script history is accessible via wiki file reads if needed.
- Ongoing: all new wiki files from 2026-07-15 onward use sub-lens codes (SKILL.md
  Step 1.5), so the gap shrinks over time.
- At build time: the Phase 1 agents should be given `model/lens_rules.md` as their
  primary instruction set, not the wiki files. The wiki files are the evidence archive,
  not the diagnostic rulebook.

**Gap 2 — PS variant performance data not available per variant**

*What the gap means:* We have the "Winning PS Text" per script but not a per-variant
ThruPlay table. L10-A (swap to a better-performing variant) requires knowing which
variants were tested and what each scored.

*How the tool resolves it:*
- L10-A requires USER INPUT at diagnosis time: when running the tool on a script, the
  user must provide whether other PS variants exist and their ThruPlay performance.
  Add this to the tool's input specification as an optional field:
  `ps_variants`: array of `{variant_text, thruplay_pct}` — if not provided, L10-A
  is skipped and the tool goes directly to L10-B assessment.
- L10-B (write a new PS) does not require variant data — it uses `model/ps_gallery.md`
  and the L1/L4/L6 signal from the current diagnostic run.
- Future data enrichment: if the raw Meta campaign API data becomes available with
  per-variant ThruPlay, this becomes a structured input. Until then, user-provided.

**Gap 3 — L4 break point not historically recorded**

*What the gap means:* For 72 existing coded scripts, the break point in the PS→Q1→
Cliffhanger chain (ps / q1 / cliffhanger / none) is in wiki prose but not in a
queryable column.

*How the tool resolves it:*
- Going forward: `l4_break_point` column added to status.csv (2026-07-15) and recorded
  for all new scripts per SKILL.md Step 10.
- Historical backfill: extracted from wiki L4 sections during synthesis passes per
  `model/backfill_tracker.md`.
- At build time: the L4 Phase 1 agent outputs break_point as a structured field in
  its JSON schema — the tool generates this at run time even for scripts whose
  historical l4_break_point is blank or `to_extract`.

## 10. Implementation Notes

**Workflow parallelism:** Phase 1's nine agents can run simultaneously because each
reads only the script text and its own lens rules — no inter-agent dependencies.
Phase 2 and Phase 3 must run sequentially (each depends on the prior phase).

**Context management:** Script bodies can be 10,000–20,000 words. Each Phase 1 agent
receives only: (a) the script, (b) its lens rules (~500–800 words), (c) base_id and
q1_family. This keeps each agent's context lean.

**Schema enforcement:** Each Phase 1 agent must output structured JSON (using the
Workflow `schema` option). Phase 2's discriminant gate reads structured fields directly —
it cannot reliably parse free-form flag text. Every discriminant field must be a named
schema field, not embedded in flag text.

**Schema fields — all agents:**
- `flags`: array of `{sub_lens, flag_text, evidence_quote, confidence}`

**Schema fields — per agent (in addition to `flags`):**

| Agent | Additional structured output fields |
|---|---|
| Agent-L4 | `cliffhanger_verbatim` (string — final 2 lines quoted verbatim), `cliffhanger_type` (enum: `tension_injection` / `soft_handextend` / `soft_anticipation` / `other`), `l4_break_point` (enum: `none` / `ps` / `q1` / `cliffhanger` / `execution_diffuse` — or compound value e.g. `ps+q1`) |
| Agent-L6 | `pov_anchor` (enum: `talia_suffering` / `damon_dominant` / `split_pov`), `narration_person_shift` (enum: `stable` / `q1_to_base_shift` / `dual_pov` / `unclear`), `irony_direction` (enum: `dread` / `comfort` / `mixed`) |
| Agent-L7 | `suffering_type` (enum: `escalating` / `repetitive` / `to_extract`), `damon_appearance_timing` (enum: `early` / `on_time` / `late` / `to_extract` — where `early` = <20% mark, `on_time` = 20–35%, `late` = >35%) |
| Agent-L11 | `q1_architecture_verdict` (enum: `terminal` / `base_mismatch` / `viable` / `insufficient_data` / `to_extract`), `q1_family_detected` (string — best-match family name when input `q1_family = unknown`; `family_unrecognized` if no match found) |
| Agent-L2L3 | `named_character_count` (integer — distinct named characters in full script), `q1_word_count` (integer — estimated Q1 section word count), `total_word_count` (integer — estimated total word count), `q1_proportion` (float — `q1_word_count / total_word_count`) |

**Tier 4 detection for new scripts:** Agent-L2L3's `named_character_count` and
`q1_word_count` outputs enable Tier 4 detection when these columns are not pre-populated
in status.csv (i.e., for new scripts not yet in the corpus). Phase 2 checks:
- `named_character_count > 10` → raise Tier 4 character economy flag
- `q1_proportion > 0.40` → raise L2-F flag (Q1 over-long)
- `q1_proportion < 0.10` → raise L2-F flag (Q1 too thin)

Without these structured fields, Tier 4 is invisible for new script submissions.

**The terminal short-circuit:** If L11-C fires in Phase 1, Phase 2 should still run
(to confirm the finding and provide the metric picture) but Phase 3 should return
a KILL verdict + a single recommendation (replace the Q1 concept) rather than a
full loophole list that would be moot.

**Distinct-concept counting in L11:** The tool's L11 agent must access
`model/q1_architecture_map.md` to check cross-base track record. It must apply the
distinct-concept counting rule (near-twins = one concept, n=1 = provisional) before
rendering a terminal verdict. A terminal verdict from a single data point is not valid.
