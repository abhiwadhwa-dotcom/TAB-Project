# TAB Beat Evaluator + Q1 Writer — Architecture Plan

**Status:** Pre-build. Data from user pending.
**Last updated:** 2026-07-25
**Author:** Claude Sonnet 4.6 (session with Abhi Wadhwa)

---

## 1. Purpose

Writers spend ~2 days per script: 1 day writing the Q1, 1 day breadcrumbing the merge.
Most fail not because the Q1 idea is bad, but because the Q1 does not merge cleanly with
the base. This tool catches that failure BEFORE any spend.

**Tool 1 — Beat Evaluator**
- Input: writer's bullet-point beats + base selection (FITP / ROF / etc.)
- Output: pass / fail verdict per gate, with explanation of exactly what to fix

**Tool 2 — Q1 Writer**
- Input: beats that passed evaluation + base selection
- Output: full Q1 prose + stitched merge → complete ready-to-test script

These are two sequential tools, not one. A writer must pass the evaluator before the
writer runs.

---

## 2. What Gets Extracted from Every Script

### 2A — Structural Features (programmatic, no LLM)

Extracted via text processing + detect_bases.py:

| Feature | Description | Representation |
|---|---|---|
| q1_word_count | Word count of Q1 portion (before merge point) | Integer |
| q1_pct_of_total | Q1 as % of total script length | 0.0–1.0 |
| merge_point_position | Character index where base probe first matches | Integer |
| dialogue_pct | % of Q1 text that is dialogue (in quotes / speech verbs) | 0.0–1.0 |
| monologue_pct | % of Q1 text that is first-person internal thought | 0.0–1.0 |
| narration_pct | % of Q1 text that is action/description (remainder) | 0.0–1.0 |
| sentence_length_avg | Average sentence length in words | Float |
| sentence_length_std | Sentence length variance (punchy vs flowing) | Float |
| named_character_count | Count of named characters appearing in Q1 | Integer |
| tab_vocab_density | Frequency of TAB-universe terms (mate/alpha/bond/wolf) per 100 words | Float |
| suffering_onset_pct | % into Q1 where Talia's suffering first appears | 0.0–1.0 |
| first_contact_pct | % into Q1 where Talia and Damon first interact | 0.0–1.0 |

Suffering onset detected via keyword patterns: "pain", "fear", "blood", "tears",
"couldn't breathe", "trembled", "ached", etc. First contact detected via co-occurrence
of Talia + Damon dialogue or action within a 50-word window.

### 2B — Semantic Features (LLM-extracted, manually validated)

Extracted by sending each Q1 to claude-sonnet-5 with a structured prompt.
Model returns a JSON object. Validated on a 15-script sample before full corpus run.

| Feature | Categories / Range | Representation |
|---|---|---|
| pov_anchor | talia_primary / damon_dominant / split / other | Categorical (0–3) |
| irony_direction | dread / comfort / mixed | 0 / 1 / 0.5 |
| emotional_state_start | fear / defiance / neutrality / despair / other | Categorical |
| emotional_state_merge | fear / defiance / neutrality / despair / resolve / other | Categorical |
| emotional_trajectory | escalating / plateau / dip_then_rise / flat | Categorical |
| core_question_type | mystery / identity / survival / relationship / none | Categorical |
| question_plant_pct | % into Q1 where core question is first planted | 0.0–1.0 |
| question_state_at_merge | open / answered / partial | Categorical |
| opening_device_type | action / internal_monologue / dialogue / description | Categorical |
| cliffhanger_type | tension_injection / soft_handextend / neutral_transition | Categorical |
| tension_level_at_merge | peak / mid / low | Categorical |
| damon_knowledge_state | talia_knows_mate / talia_feels_nothing / talia_feels_pull / na | Categorical |

### 2C — Metric Features (from Layer1 CSV, joined by script code)

| Feature | Source column | Notes |
|---|---|---|
| cpi | CPI | North star — primary outcome |
| three_sec | 3Sec | Opening hook effectiveness |
| thruplay | ThruPlay | PS effectiveness |
| twenty_five_tp | 25/TP | Q1 engagement |
| ctr_x_cti | CTRxCTI | Conversion |
| occ | OCC | Overall completion |
| comp_imp | Comp_Imp | Full completion |
| spend | Spend | Confidence tier |
| installs | Installs | Confidence tier |
| archetype | Archetype | A0 / A4 / etc. |

Label each script: **winner** = A0 archetype + spend ≥ $150 (Medium+ confidence) + CPI
in top quartile for its base. **Loser** = A4 archetype + spend ≥ $150.
Low-confidence scripts (spend < $150) are excluded from discriminant analysis — validation
only, per standing rule.

---

## 3. Full Extraction Pipeline

### Phase 1 — Corpus Prep

1. Run `tools/detect_bases.py` on full corpus CSV → bucket every script by base
   (FITP / ROF Extended / ROF Short / Mating Ball / MTVA / Unknown)
2. Split each script at merge point → Q1 text isolated from base body
3. Join with Layer1 metrics CSV → attach CPI + all gate metrics to every script
4. Label: winner / loser / low_confidence / excluded (short assets, MTVA)

### Phase 2 — Feature Extraction

5. **Programmatic pass** — extract all 2A structural features via text processing.
   Fast, no LLM, runs on full corpus in one pass.

6. **LLM pass** — send each Q1 to claude-sonnet-5 (via Madeye proxy) with structured
   extraction prompt. Returns JSON object with all 2B semantic features per Q1.
   Batch in parallel — one agent per script.

7. **Manual validation** — take 15 scripts (user selects codes, mix of winners and losers).
   Compare LLM-extracted features against human read. Adjust extraction prompt where labels
   are wrong. Re-run those 15 after adjustment. Only proceed to Phase 3 when alignment is
   confirmed on the sample.

### Phase 3 — Discriminant Analysis

8. Per base (FITP first, then ROF): compare all ~25 feature distributions across
   winner Q1s vs loser Q1s. Use distribution separation (mean difference + overlap) to
   rank features by discriminant value.

9. Features where winner/loser distributions are clearly separated → **candidate gates**

10. Features where distributions overlap completely → **dropped** (do not discriminate,
    do not include in evaluator)

11. For each surviving gate: set threshold from winner distribution
    (e.g. 80th percentile of winners = pass threshold)

12. Validate gates: apply to a held-out set of scripts not used in analysis.
    Check: does gate pass/fail predict winner/loser correctly?

The gates must be derived from step 11 — not assumed from the 12-lens framework.
The 25 features listed above are candidates. The data decides which survive.

### Phase 4 — Tool Build

13. **Beat evaluator**: check writer's submitted beats against surviving gates in order.
    Fail-fast — stop at first failing gate, tell writer exactly what to fix.
    Do not report all 6 gates simultaneously; one clear fix at a time.

14. **Q1 writer**: once beats pass evaluation — see Section 4A for full generation logic.

---

## 3A. Script Reading Rules (locked)

These rules apply whenever reading any script from the corpus for analysis, beat
extraction, or Q1 identification.

**Rule 1 — Ignore sluglines**
Lines in the format `[Exterior, Location, description, Time]` or
`[Interior, Location, description, Time]` are production notes to the video team.
They are NOT part of the script. Skip them entirely. Read only dialogue and narration.

**Rule 2 — Ignore PS sections inside the script document**
Many script documents list PS 1, PS 2, PS 3 etc. as options at the top before the
"Script:" header. When reading for Q1 analysis:
- If AN = "Base": skip ALL PS sections in the document. Read only the script body
  from the first non-slugline line after the "Script:" header.
- If AN = "PS 2" (or any numbered PS): the winning PS text is in column AO.
  The script body begins at the first non-slugline line after the "Script:" header.
  The PS plays first, then the script body follows immediately.

**Rule 3 — Base identification markers (do NOT mix bases)**
Each base has distinct early-appearing probe phrases. Use the correct markers:

| Base | Early markers (appear near start of base body) |
|---|---|
| FITP | "packhouse has a dungeon" / "alpha edward is an alcoholic" |
| ROF | "jeweled hand cracked across talia" / "blood spilled from talia" |
| Mating Ball | "eve of the mating ball" / "wolfless runt of the red moon pack" |
| MTVA | "marrying me off to the most vicious alpha" |

FITP and ROF are different bases. "jeweled hand cracked" is ROF, NOT FITP.
Never use ROF markers to identify an FITP base start, or vice versa.

**Rule 4 — Heavily rewritten scripts**
Some scripts have "Heavy base changes" noted in their topsheet. In these cases the
canonical base markers may not appear verbatim. Do not force a base identification —
flag the script as needing manual review of the merge point.

---

## 4A. Q1 Generation Logic (Draft — will be revisited after corpus is read)

> **IMPORTANT:** This is a pre-corpus hypothesis. Once the full corpus is read and
> winner Q1s are extracted, this logic — specifically the example selection method,
> gate constraints, target length range, and merge point handoff states — must be
> revisited and updated from what the data actually shows. Do not treat this as fixed.

### What the model sees (7 inputs, in order)

**Input 1 — System context**
Model is told it is writing a TAB Q1 specifically. Not generic romantic fiction.
The framing (POV type, tone, style) will be derived from reading winner Q1s in the
corpus — not assumed in advance. This input is populated after corpus analysis.

**Input 2 — Constraints (derived from corpus, NOT assumed)**
This is the input that was wrongly pre-filled in the first draft. Constraints like
"Talia cannot feel warmth toward Damon" or "bond secrecy holds" came from the
12-lens framework, not from reading the scripts. They may be true — but they must
be confirmed from the data, not stated as fixed rules before reading.

What to look for in winner Q1s when reading the corpus:
- What does Talia consistently feel or not feel toward Damon across winners?
- What character interactions appear in winners vs losers?
- What information is revealed vs withheld in winning Q1s at the merge point?
- What does Talia know, feel, and want at the end of every winner Q1?
- What appears in loser Q1s that never appears in winners?

The answers to these questions become the constraints. This input stays blank until
corpus analysis is complete.

**Input 3 — Winner Q1 examples (voice calibration)**
3–5 winner Q1s from the same base. Selection method: closest match to the writer's
beat structure (same POV anchor, similar emotional arc) — selection criteria to be
refined after reading the corpus. Instruction to model:
"Match the sentence rhythm, internal monologue density, and pace of revelation from
these examples. Do not copy phrases verbatim — use them to calibrate voice only."

**Input 4 — Validated gate constraints (structural requirements)**
Each gate that survived discriminant analysis for this base, stated as a concrete rule.
All values (X%, beat N, thresholds) are set from Phase 3 data — nothing is assumed.
This input is populated only after the discriminant analysis is complete.

**Input 5 — Writer's beats (the spine)**
The beats the writer submitted, in order. Instruction: "Realize each beat in sequence.
Do not skip beats, do not reorder them, do not add plot events not implied by the beats.
If a beat is thin, expand it through the protagonist's internal experience — not by
adding new plot." (Exact framing refined after reading how winner Q1s handle thin beats.)

**Input 6 — Merge point instruction (the destination)**
Two parts given together:
- Required handoff state: the emotional + knowledge state the protagonist must be in
  at the end of the Q1 — base-specific, fully derived from corpus analysis
- First 3 lines of the base: "Your Q1 must flow directly into these lines. Write the
  final beat of the Q1 so it creates a natural bridge into this base opening — no seam."
The model writes backwards from the base opening, not forwards from beat 1.

**Input 7 — Target length**
Derived from winner Q1 word count distribution on this base (set after corpus analysis).
Placeholder only — actual range set from data.

### Retry logic

After generation, the Q1 is automatically run through the evaluator:
1. If all gates pass → return Q1 to writer
2. If a gate fails → send the specific failure back to the model. Ask it to rewrite
   only the section that caused the failure, not the whole Q1.
3. Max 2 retries. If still failing after 2 → flag to user: "Generation could not
   satisfy gate [X] — human review required."

Two retries is the cap. Prevents infinite loops and keeps the writer in the loop on
genuinely hard cases.

### What stays blank until corpus is read

- **Input 1 (system context)** — tone, style, POV framing derived from winner Q1s
- **Input 2 (constraints)** — every constraint must be observed from data, not assumed
- **Input 4 (gate constraints)** — all values set from Phase 3 discriminant analysis
- **Input 6 (handoff state)** — base-specific, fully data-derived
- **Input 7 (target length)** — set from winner Q1 length distribution per base
- **Target length range** — set from winner Q1 length distribution, not assumed
- **Merge point handoff states** — base-specific, fully data-derived
- **Canon constraints** — may need additions if corpus reveals violations not yet known

---

## 4B. What Is NOT Extracted (Locked Exclusions)

Per CLAUDE.md tool scope rules (locked 2026-07-15):
- **L8 (Character Economy)** — excluded from tool scope
- **L12 (Time & Fatigue)** — excluded from tool scope
- **Canon violations** — excluded entirely
- **Production quality** — constant, not a variable
- **Short assets** (base_id = none_q1_short) — excluded
- **MTVA scripts** — no Q1s written for this base, excluded from Q1 analysis

---

## 5. Key Design Decisions

**Why fail-fast evaluation (not a full report)?**
Writers need one clear fix, not 6 simultaneous notes. A writer who gets 6 failing gates
cannot act on all of them at once. Stop at the first failure; fix it; re-evaluate.

**Why generate the Q1 in one pass (not beat-by-beat)?**
Beat-by-beat expansion creates awkward transitions between segments. The LLM maintains
narrative flow and voice consistency better when it sees the whole arc at once.

**Why winner Q1s as style examples instead of explicit style rules?**
Showing is more effective than telling for prose style. Explicit rules ("use short
sentences", "start with action") produce generic output. Seeing 3–5 actual winning Q1s
in the prompt teaches voice implicitly. The quality of example selection matters as much
as generation.

**Why discriminant analysis rather than using the 12-lens framework directly as gates?**
The four-lever model was built from A0 winners only and largely failed against A4 scripts.
Median A4 scripts already look like A0 winners on the four levers. Using the framework as
gates without corpus validation would embed an already-invalidated model into the tool.
Gates must be earned from data, not assumed.

---

## 6. Dependencies and Blockers

| Dependency | Status | Owner |
|---|---|---|
| Full 1000+ script corpus CSV | Pending | User to share |
| Full metrics CSV (Layer1 for full corpus) | Pending | User to confirm coverage |
| Script codes for beat alignment validation | Pending | User to select |
| Base to build first (FITP recommended) | Pending confirmation | User |
| Madeye proxy + VPN for LLM pass | Available | Requires PocketFM VPN |

---

## 7. Check-in Cadence (aligned 2026-07-24)

Three mandatory check-ins before anything is built. No learnings are discussed from a
partial sample mid-extraction — full pool first, then discussion. Partial distributions
mislead; a pattern in the first 40 scripts may disappear or reverse by script 100.

**Check-in 1 — After 15-script beat alignment**
Not about findings. About process. We each read the same 15 scripts and compare how we
broke them into beats. If we disagree on more than 2–3 scripts, the extraction definition
needs fixing before running on the full corpus. This is a go/no-go gate on methodology.

**Check-in 2 — After full FITP feature extraction (~124 scripts)**
Raw distributions shown before any analysis — winners vs losers on every feature. User
reviews first. User intuitions about these scripts are load-bearing: if a distribution
surprises the user, that is a signal the extraction may be wrong, not just an interesting
finding. We align on whether the numbers feel right before gates are derived.

**Check-in 3 — After discriminant analysis on FITP**
Gates that survive (features that actually separate winners from losers) are presented
with thresholds. Discussion: does each gate make creative sense? A gate that is
statistically clean but makes no creative sense is probably a confound, not a real signal.
User confirms before anything is built.

---

## 8. Q1 Writer Check-in Cadence (aligned 2026-07-24)

Different from the evaluator cadence — writing quality cannot be validated statistically
the way gates can. Check-ins 1 and 2 are quality gates, not statistical ones. User is
the judge at both. Only Check-in 3 gives a real answer.

**Check-in 1 — After first single generated Q1**
Before running on any real writer input, generate one Q1 using beats from a script
already known to be a winner from the corpus. User reads it. Three questions:
- Does it sound like TAB? Does Talia's voice feel right?
- Did it follow the beats faithfully or drift?
- Does the ending flow into the base opening without a seam?
If it fails any of the three, the example selection or generation prompt needs fixing
before moving forward. No metric can answer these — human judgment only.

**Check-in 2 — After 5 generated Q1s across different beat sets**
Generate Q1s for 5 different beat sequences on FITP. Check for consistency: does the
voice hold across different inputs or drift depending on what beats were given? A tool
that produces good output on one beat set but loses the voice on another is not
production-ready.

**Check-in 3 — After first real-world Meta result**
The first Q1 a real writer submits through the tool, gets generated, and gets tested on
Meta. This is Threshold 2 from Section 4 — does it actually win? Cannot be skipped or
replaced by any internal check.

**The threshold difference:**
The evaluator has a statistical threshold (70% classification accuracy on held-out data).
The Q1 writer has no equivalent threshold before real-world testing. Internal checks
(Check-ins 1 and 2) confirm structural and voice correctness only. Real-world CPI
is the only honest validation of the writer.

---

## 9. Build Sequence (once data arrives)

1. User shares full corpus CSV + confirms metrics CSV coverage
2. User selects 10–15 script codes for beat alignment exercise
3. Run detect_bases.py on full corpus → bucket scripts
4. Break selected scripts into beats together → align on beat definition
5. If aligned: run full programmatic extraction on corpus
6. Run LLM semantic extraction on corpus (Madeye proxy)
7. Manual validation on selected sample
8. Discriminant analysis → identify real gates
9. Build beat evaluator
10. Build Q1 writer
