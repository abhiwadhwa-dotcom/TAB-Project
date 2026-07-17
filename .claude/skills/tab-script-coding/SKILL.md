---
name: tab-script-coding
description: Apply the TAB Creative Science 12-lens coding protocol to a single script. Use whenever coding, re-verifying, or auditing a script's lenses, levers, verdict, or flags in this project. Encodes the mechanical checks that have caught real errors this session (confidence gate, read-before-metric sequencing, verbatim-quote-before-classify, no-invented-mechanisms, Q1-genuineness, archetype-CPI-inversion). Does NOT replace judgment on ambiguous lever codings or surprising findings — those still need human review.
---

# TAB Script Coding — Mechanical Checklist

This skill packages the *mechanical* parts of script coding that have proven stable across
14+ scripts. It does not make judgment calls for you. If something here conflicts with
CLAUDE.md, CLAUDE.md wins — this skill is a checklist layered on top of it, not a replacement.

## Step 0 — Confidence gate (check this FIRST, before reading anything else)

Look up the script's `Confidence` value directly from `data/status.csv` / `raw/TAB_Layer1_Verdicts.csv`.
Do not infer it, do not assume it, do not check it after forming a verdict.

- **Low** → the verdict is `INCONCLUSIVE (low_confidence)`, full stop. CPI, CTRxCTI, and every
  other metric on this script are validation-only, never primary evidence. Do not write a
  REWORK/WINNER/SCALE-WATCH verdict for a Low-confidence script under any circumstance.
- **Medium or High** → proceed. Metrics are usable as primary evidence.

State the confidence level as the first line of your findings, before any lens work.

## Step 0.5 — Pre-BATCH mapping (run ONCE before coding any new batch; persist to a file)

Before individual coding of a new batch (e.g. the A4 stress-test batch), run this pre-batch pass ONCE
and **save it to a durable file** (e.g. `model/q1_batch_map_A4.md`) — it persists for future batches:
1. **Inventory** `base_id` / `opening_device` / `q1_family` across the full batch population, using existing
   sheet labels (status.csv + the `raw/WW CPI - Experiment Tracker` files) where available. Mark each cell
   as *sheet-labeled* vs *blank*.
2. **Near-twin scan (upfront):** tail-Jaccard (last ~500 tokens) and full-body-Jaccard across the batch.
   Cluster near-twins (≥0.90 tail, or ≥0.85 full-body) — **a near-twin/literal-copy cluster is ONE Q1
   concept** (Step-11/Standing-Rule counting). Flag clusters before coding so copies aren't double-counted.
3. **Natural-experiment pairs:** identify winner-vs-loser pairs — especially any batch script sharing a Q1
   (Q1-only Jaccard ≥0.35, base-stripped) with an **already-coded A0 WINNER**. These are the highest-value
   coding targets (they test discrimination). Prioritize distinct-concept coverage over random selection.
4. **New-base flag:** flag any script whose ENDING does not match one of the 4 known anchor patterns
   (`fitp` war-freeze / `rof` envelope-revelation / `extended_rof` hand-extend / `none_q1_short`) as a
   **candidate NEW base** — do NOT force it into the closest existing one. Use the full tail-SIGNATURE
   method from `base_architectures.md` (not a single end-phrase — an exact-phrase check over-flags, since
   coded scripts use ending variants).
5. **Method caveat to record in the file:** a first-pass **unigram** Jaccard is fine for *flagging
   candidates*, but it over-counts vs the validated **8-gram** marker method — every borderline Q1 match
   (~0.35–0.6) MUST be 8-gram-verified before it is locked/trusted.

This step produces candidates and a map; it does NOT code anything. Individual coding (Steps 0–12) follows.

## Step 1 — Read before metrics

Read the full script body and form all 12 lens findings from the text alone. Do not look up
or reference ThruPlay%, 25/TP, CTRxCTI, Comp_Imp, or any other metric while forming these
findings. This prevents metric-driven bias in the qualitative read.

**Step 0's confidence lookup must not smuggle in metrics.** Pull confidence (and
`coding_status`) from `data/status.csv` with a query that EXCLUDES the `v_` gate columns
(`v_3sec`…`v_comp`) AND `cpi` — e.g. select only the `confidence` and `coding_status` fields;
never `grep` the whole row. A combined data pull that returns the full CSV row (the gate
PASS/FAILs, cpi, spend, installs) COUNTS as "looking at the metrics" even though it was
technically run for Step 0 — the sequencing rule is about what enters your context, not your
stated purpose. If a full row must be pulled for any reason, the 12 lens findings must be
drafted in a separate message/turn BEFORE any `raw/TAB_Layer1_Verdicts.csv` lookup happens, and
you must disclose in your findings that the full row was already seen.

Only after a lens finding is fully written, pull that lens's target metric and state:
1. The actual figure.
2. Whether it's above/below the relevant benchmark or tolerance band.
3. Whether the metric's direction matches what the lens finding predicted — state a mismatch
   plainly if there is one. Do not soften or quietly drop a mismatch.

Lens → metric mapping (source: `raw/TAB_Layer1_Verdicts.csv`, direction from `status.csv` `v_` columns):
- L1 → ThruPlay% · L2 → CTRxCTI (clean regime only — NOT 25/TP) · L3 → CTRxCTI (clean regime) ·
  L4 → CTRxCTI · L5 → Comp_Imp AND CTRxCTI · L6 → CTRxCTI AND Carry_3s_TP ·
  L7 → Comp_Imp · L9 → 3Sec · L10 → no metric (internal check + action) ·
  L11 → CPI vs. cohort quartile (era-adjusted, NOT fixed dollar figure)
- **L8 and L12 are removed from tool scope** — record findings in wiki prose as before,
  but do NOT use them to drive diagnostic flags or resolutions in any tool output.

**UPDATED LENS REFERENCE (2026-07-15):** The definitive sub-lens rules, levers, and
problem-specific resolutions for all 10 active lenses live in `model/lens_rules.md`.
CLAUDE.md has the brief summaries; `model/lens_rules.md` is the source of truth for
tool development and for resolving any ambiguity about what a lens measures or how
to code it.

## Step 1.5 — Wiki file format for future scripts (sub-lens codes)

**ALL wiki files written from this point forward must use sub-lens codes.** This
makes findings structured enough for synthesis agents to extract without re-reading
the full prose. Use this exact format in `wiki/<SCRIPT_CODE>.md`:

```markdown
## Lens-by-lens (read-first → metric → match)

### L1 — PS Science → ThruPlay
- **L1-A (promise specificity):** [finding — what stake does PS name?]
- **L1-B (POV anchor):** [finding — subjective fear or external description?]
- **L1-C (irony direction):** [finding — dread or comfort? base-conditional]
- **L1-D (promise-body alignment):** [finding — Q1-specific or base-generic?]
- **L1-E (parsimony):** [finding — one bet or compound explanation?]
- **L1-F (viewer entry point):** [finding — cold-viewer legible?]
**Flags fired:** [e.g. L1-C: comfort irony in PS] or [none]
**Metric:** ThruPlay X% (PASS/FAIL) → CONFIRMS / CONTRADICTS text finding

### L2 + L3 — Q1 Architecture + Base Compatibility → CTRxCTI
- **L2-A (conflict immediacy):** [finding]
- **L2-B (threat specificity):** [finding]
- **L2-C (vulnerability endpoint):** [finding]
- **L2-D (question carry-forward):** [finding]
- **L2-E (Talia agency):** [finding]
- **L2-F (Q1 proportion):** [finding — Q1 word count / total ≈ X%]
- **L3-A (knowledge state):** [finding]
- **L3-B (physical position):** [finding]
- **L3-C (emotional continuity):** [finding]
- **L3-D (info compatibility):** [finding]
**L2 flags fired:** [e.g. L2-D: dead-end Q1] or [none]
**L3 flags fired:** [e.g. L3-A: knowledge state violation] or [none]
**Metric:** CTRxCTI X.XXXX (PASS/FAIL, clean regime: YES/NO) → CONFIRMS / CONTRADICTS

### L4 — PS × Q1 × Cliffhanger Chain → CTRxCTI
- **L4-A (chain coherence):** [finding — does PS→Q1→Cliffhanger develop same question?]
- **L4-B (cliffhanger type):** [tension_injection / soft_handextend / soft_anticipation]
  **Final 2 lines verbatim:** "[quote]"
- **L4-C (cliffhanger-Q1 relevance):** [finding — does cliffhanger escalate the Q1 question?]
**Break point:** [ps / q1 / cliffhanger / none]
**Flags fired:** [e.g. L4-B: soft_handextend on fitp] or [none]
**Metric:** CTRxCTI X.XXXX (PASS/FAIL) → CONFIRMS / CONTRADICTS

### L5 — Question Architecture → Comp_Imp + CTRxCTI
- **L5-A (core question timing):** [finding — what is core question, when planted, open at cliffhanger?]
- **L5-B (secondary questions):** [finding — count, distribution, open at cliffhanger?]
- **L5-C (question drought):** [finding — any > 2,000 word gap in second half?]
- **L5-D (cliffhanger direction):** [finding — escalates or answers?]
**Flags fired:** [e.g. L5-A: core question resolved at 65% mark] or [none]
**Metric:** Comp_Imp X.XX / benchmark X.XX (PASS/FAIL) → CONFIRMS / CONTRADICTS

### L6 — POV & Narration → CTRxCTI + Carry_3s_TP
- **L6-A (dominant POV):** [finding — Talia% / Damon% / split]
- **L6-B (Damon interiority timing):** [finding — when does reader see Damon's internal state?]
- **L6-C (irony direction):** [dread / comfort / mixed — base-conditional]
- **L6-D (tonal stability):** [finding]
- **L6-E (internal state):** [over-explained / shown / appropriate]
- **L6-F (Talia agency):** [finding — any failed attempt? location?]
- **L6-G (secondary POV):** [finding — any non-Talia interiority?]
- **L6-H (narration person):** [1st / 3rd / mixed — stable?]
- **L6-I (dialogue ratio):** [narration-heavy / dialogue-heavy / balanced]
**Flags fired:** [e.g. L6-B: Damon comfort interiority at scene 3] or [none]
**Metric:** CTRxCTI X.XXXX → CONFIRMS / CONTRADICTS | Carry_3s_TP X.XX → CONFIRMS / CONTRADICTS

### L7 — Emotional Beat Sequencing → Comp_Imp
- **L7-A (suffering immediacy):** [finding — onset scene/word count]
- **L7-B (escalation type):** [escalating / repetitive — describe pattern]
- **L7-C (Damon appearance timing):** [scene N / approx X% mark — early/mid/late]
- **L7-D (micro-payoff distribution):** [finding — any desert > 3,000 words?]
- **L7-E (power hint timing):** [finding — scene/% mark — early/optimal/absent]
- **L7-F (emotional peak placement):** [cliffhanger / mid-script / other]
- **L7-G (first Damon-Talia interaction):** [charged / cold / warm / distant — quote key line]
**Flags fired:** [e.g. L7-B: repetitive suffering, L7-G: warm first interaction] or [none]
**Metric:** Comp_Imp X.XX / benchmark X.XX (PASS/FAIL) → CONFIRMS / CONTRADICTS

### L9 — Opening Device → 3Sec
- **L9-A (first line type):** [active conflict / subjective fear / passive — quote first line]
- **L9-B (conflict arrival):** [~X words before first conflict beat]
- **L9-C (opening density):** [N characters, N threads in first 300 words]
**Flags fired:** [e.g. L9-A: passive opening] or [none]
**Metric:** 3Sec X.XX (PASS/FAIL) → CONFIRMS / CONTRADICTS

### L10 — Winner vs. Loser PS
- **L10-A (variant performance):** [best variant ThruPlay vs deployed variant — swap needed?]
- **L10-B (all variants failing):** [YES / NO — if YES, new PS required]
**Action:** [swap to variant X] or [write new PS] or [none — deployed variant is best]

### L11 — Q1 Architecture vs. Base Compatibility → CPI
- **L11-A (winner pattern match):** [has this Q1 architecture type won on this base?]
- **L11-B (cross-base record):** [Q1 type on other bases — results?]
- **L11-C (terminal diagnosis):** [TERMINAL / not terminal — cite evidence]
**q1_architecture_verdict:** [viable / base_mismatch / insufficient_data / terminal]
**Metric:** CPI $X.XX vs. family cohort → CONFIRMS / CONTRADICTS
```

**Existing wiki files (pre-2026-07-15)** do NOT need to be reformatted. The information
is in prose. Sub-lens values are extracted during synthesis passes per `model/backfill_tracker.md`.

## Step 2 — Verbatim quote before classifying the cliffhanger

Before assigning a `cliffhanger_type`, quote the final 2 lines of the script verbatim, exactly
as they appear in the raw text. Classify only after the quote is in front of you.

- **Tension-injection** (winning) — new information or danger is introduced at/past the peak;
  war-freeze, recognition-freeze, and revelation-interrupted are sub-types of this.
- **Soft canonical hand-extend / soft anticipation** (losing) — no new information/danger past
  the peak; a resting point (e.g. "Let me prove it to you," a door-knock-and-pause beat).

If you can't tell from the quoted lines alone, don't guess — say so and flag it for review.

## Step 3 — Don't invent a mechanism (the OCC lesson)

If a gate fails and the cause isn't obvious from the text, do not reach for a plausible-sounding
explanation (character count, "audience drift," pacing) without checking it against actual data
first. Two real corrections this session came from exactly this mistake:
- A "crowded cast" theory for an OCC fail was retracted once the real CTR/CTI component
  breakdown showed a verified low-volume/high-intent tradeoff — a completely different mechanism.
- A completion-gap "audience/delivery variance" guess was flagged as unverified speculation
  dressed up as an explanation.

If you dig and find nothing decisive, write "not script-explained" or "no confirmed mechanism"
and stop there. An honest unknown is better than an unverified guess written as fact.

## Step 4 — Gate reliability notes (apply these, don't re-derive them)

- `v_comp` and `v_q1` are **10%-tolerance ratio gates**, not strict cuts: PASS means the ratio to
  benchmark is ≥ 0.90, not that the raw figure meets or exceeds the benchmark. A PASS can sit
  below the raw benchmark number.
- `v_3sec`, `v_tp`, `v_25tp`, `v_carry`, `v_occ` are fixed thresholds (~0.40, ~0.20, ~0.20,
  ~0.40, ~0.68 respectively) — verified empirically against the full dataset.
- `v_ctrxcti` is a clean, reliable cut (~0.0052) **only when every other gate also passes.**
  Outside that "clean regime" it has unexplained exceptions — do not treat a `v_ctrxcti` FAIL as
  reliable evidence if any other gate on the same script is also FAIL/NA. Flag it as unreliable
  instead of citing it as a cause.

## Step 5 — Verdict rubric

- **WINNER** — passed the full gate chain, lever coding matches winning settings (or is flagged
  as a counter-example if it doesn't — see Step 7).
- **REWORK** — `v_ctrxcti` specifically FAILS (conversion), AND a specific lever is identifiably
  wrong (name it + cite the evidence). If levers match a comparable winner, this is not
  satisfiable — see Step 6.
- **SCALE-WATCH** — a completion/retention gate fails (e.g. `v_comp`) while `v_ctrxcti` PASSES.
  Do not call this REWORK — conversion is intact, the fix is minor/surgical.
- **KILL** — structurally off (wrong contract family, PS-Q1 contract fully broken). Diagnosed via
  Lens 1/2, not the four levers.
- **INCONCLUSIVE (low_confidence)** — Low confidence, per Step 0. Excluded from any loser tally
  or holdout set.
- Any script whose `flags` contain a `canon_violation:*` tag gets `(canon_flag)` appended to the
  verdict, permanently. This discloses, it does not downgrade — a script can be a genuine WINNER
  and still carry the flag.

## Step 6 — Sub-lever dig (when levers/cliffhanger match a comparable winner)

If a losing script's four levers AND cliffhanger type match a same-family winner's, don't stop
at "model-unexplained." Dig for a decisive, nameable difference: added/missing beats, pacing
density (paragraph-break count at equal word count), narration-person stability, production
signals (identical opening text but a gate still fails — check Step 3). If the dig finds nothing
decisive after a genuine look, say so plainly — that's a real, different category from a
decisive-but-outside-the-four-levers finding. Don't conflate the two:
- **Named decisive mechanism, outside the 4 levers** (production, retention-chain, narration-person
  candidate) — its own category, not "model-unexplained."
- **Truly diffuse** (no single mechanism isolable even after a real dig) — this is the only
  case that should be labeled "model-unexplained-diffuse."

## Step 7 — Archetype ≠ CPI, check before trusting either

A script's A0/A1/A2/A3/A4 archetype label is a gate-pattern label, not a CPI ranking. Before
citing archetype as evidence of quality, check CPI directly. If a lower-archetype script's CPI is
within 1.10× the best same-q1_family winner's CPI, **and both scripts are Medium+ confidence**,
flag `archetype_vs_cpi_inversion` and exclude it from the loser tally — it's not a genuine
CPI-loss, the label is misleading. Never claim an inversion at Low confidence; that's noise, not
an inversion (see Step 0).

## Step 8 — Family/base genuineness

- `base_id` = the shared, reused tail/ending (architecture). `opening_device` = the specific Q1
  hook/name (from Abhi's sheet where available). `q1_family` = verbatim-verified shared Q1 text.
  These are three separate things — a script can share a base with dozens of others while its
  Q1 is unique, or vice versa. Never populate `q1_family` from a shared sheet Track Name alone.
- Before trusting a `q1_family` claim, verify it: segment out the Q1 portion (cut at the base's
  merge anchor) and check Q1-only Jaccard similarity. **0.35 is the working genuineness bar** —
  below it, treat the relationship as base-level only, not a real Q1 match, even if a sheet or a
  prior note says otherwise.

## Step 8.5 — Q1 family lookup + cascade update (when q1_family is blank)

If a script's `q1_family` field is blank in status.csv, do NOT leave it blank. Run this
lookup sequence before proceeding:

1. **Search raw CSV:** grep `raw/TAB_Phase2_259_Scripts__Scripts.csv` for the script code
   and read its Q1 text (everything before the base merge anchor). Then check if any
   existing `q1_family` name in status.csv has a Q1 Jaccard ≥ 0.35 (use Step 0.5 method).

2. **Search sheet row:** The user's tracking sheets (TAB Way Fwd Sheet, TAB New Base Way Fwd)
   assign Q1 family by row number. The row number can sometimes be inferred from the script
   code or the batch. If you cannot determine it, **ask the user** — do not guess or leave blank.

3. **Once assigned:** immediately execute the **Q1 FAMILY CASCADE UPDATE** (all 4 docs per
   CLAUDE.md STANDING RULES):
   - `data/status.csv` — write the q1_family
   - `model/backfill_tracker.md` — remove from standalone table (if listed); update family row
   - `model/q1_architecture_map.md` — add/update family row(s) with A0/A4 counts + verdict
   - `model/lens_levers.md` — update evidence base if new A0 winner added
   - Commit: `data: q1_family — [SCRIPT_CODE] assigned to [family]`

4. **Short assets (base_id = none_q1_short):** still assign the family name the user provides
   for historical record, but mark the architecture map row as `excluded` and do NOT count
   the script in any lever claim or synthesis pass.

**This cascade is NOT optional and NOT deferrable.** A blank q1_family left in place
means the script will never appear in synthesis counts, architecture map verdicts, or
lever evidence. That is a silent data loss.

## Step 9 — Never silently drop a finding

Anything a lens surfaces that doesn't map to one of the four levers goes into `flags` as a
short, tagged entry — never discarded. The four levers are a compressed, still-unproven summary
of a subset of the 12-lens read, not a replacement for it.

## Step 10 — One script, one commit

Update `data/status.csv` with ALL of the following in the same write — never partial:
- 12 lens statuses (lens1_status … lens12_status) → `done`
- Four lever columns: pov_anchor, core_question_preserved, irony_direction, cliffhanger_type
- Three new lever columns: suffering_type, damon_appearance_timing, q1_architecture_verdict
  (fill from the L7/L11 findings you just wrote — do NOT leave as `to_extract` for new scripts)
- **l4_break_point** → `ps` / `q1` / `cliffhanger` / `none` (from L4 chain diagnostic)
- verdict, coding_status (auto-transition to lens_complete_verified), flags, coder, date_coded

Write/update `wiki/<SCRIPT_CODE>.md` using the sub-lens coded format from Step 1.5.

One git commit per script. Never batch multiple scripts into one commit.

## Step 11 — Family threshold check (after the Step 10 commit)

**COUNTING RULE (permanent — CLAUDE.md STANDING RULES, 2026-07-14):** every project-level "learning"
(a merge-contract precondition, a lever signal, anything stated as "confirmed"/"generalizes"/"recurs")
is counted by **distinct Q1 CONCEPT, never raw script count.** A near-twin / literal-copy pair (high
tail- or full-body-Jaccard) = **ONE concept.** State findings as "confirmed across N distinct Q1
concepts," and treat **N=1 as PROVISIONAL** no matter how many scripts back it. Applies to this step's
family count and to Steps 8/12.

After the commit, query `data/status.csv` for this script's `q1_family` value, count how many
members of that family currently have `coding_status = lens_complete_verified`, and **report the
count explicitly in the final summary** — e.g. "Cinderluna: 7 of 9 members coded" or
"Prophecy: 2 of 3 known members coded."

- If the family is `not_applicable` / blank / standalone (no real family), say so briefly. There
  is no family to synthesize — skip the checkpoint. **However, do NOT treat standalone scripts as
  excluded from backfill.** They still require all four new columns to be extracted individually
  (`suffering_type`, `damon_appearance_timing`, `q1_architecture_verdict`, `l4_break_point`).
  Standalone backfill runs LAST — after all family synthesis passes are complete. The full list of
  standalone coded scripts is tracked in `model/backfill_tracker.md` (Standalone Scripts section).
  For new scripts coded into a blank/standalone family: fill all four columns at coding time per
  Step 10 — do not leave them as `to_extract`.
- **If the count reaches 3 or more coded members for the first time, add an explicit flag in the
  summary:** `FAMILY SYNTHESIS CHECKPOINT: [family name] now has 3+ coded members — recommend a
  synthesis pass before continuing.`
- **Do NOT perform the synthesis yourself.** Only surface the flag so Abhi can bring it to Claude
  (the chat assistant) for the actual cross-script analysis. This step raises the checkpoint; it
  does not act on it.

## Step 11 (continued) — Synthesis Pass Protocol (run WHEN a synthesis is actually executed)

When Abhi brings a family for synthesis (separate session/invocation), the following steps
are MANDATORY in addition to the cross-script analysis itself. These keep model docs current
and replace any manual reminder.

**THIS SECTION HAS 7 MANDATORY STEPS: 11-A, 11-B, 11-C, 11-D, 11-E, 11-F, 11-G.**
Read all 7 before starting any of them. Do NOT declare synthesis complete until the
11-G commit (`docs: synthesis — recount after [family] synthesis`) is confirmed.

**11-A — Backfill status.csv for this family:**
For every script in the family with `coding_status = lens_complete_verified` AND any of
`suffering_type / damon_appearance_timing / q1_architecture_verdict / l4_break_point` = `to_extract`:
- Read `wiki/<SCRIPT_CODE>.md` → extract values from L4, L7, L11 sections
- Update status.csv rows for those scripts with the extracted values
- Commit: `data: backfill [family] — suffering_type / damon_timing / q1_arch / l4_break`

**11-B — Update model/q1_architecture_map.md:**
- Re-query status.csv for this family's A0/A4 counts per base (may have changed)
- Update the family's row(s) in the compatibility table
- Update verdict if synthesis changes it (e.g. provisional → confirmed / terminal_candidate → terminal)
- Update the within-family discriminator notes if new winners/losers change the picture
- Commit: `docs: q1_architecture_map — [family] synthesis update`

**11-C — Update model/lens_levers.md:**
- For each lever that the synthesis confirms or contradicts, update confidence tier:
  provisional → suggestive → confirmed (or mark contradicted)
- Add the new Q1 concept to the evidence base column
- Note any challenger scripts
- Commit: `docs: lens_levers.md — [family] synthesis update`

**11-D — Refresh model/ps_gallery.md:**
Run this Python command to regenerate ps_gallery.md from current data (includes any newly coded
scripts that have PS texts):
```bash
cd /Users/abhiwadhwa/Documents/TAB-Project && python3 << 'PYEOF'
import csv, os
from collections import defaultdict
# [same extraction script used on 2026-07-15 — see git history of model/ps_gallery.md]
# Short version: join TAB_Phase2_259_Scripts__Scripts.csv PS texts with status.csv data,
# group by q1_family, A0 winners first, write to model/ps_gallery.md
PYEOF
```
The full script is in git history (commit 74caadb). Re-run it; do not manually edit ps_gallery.md.
Commit: `docs: ps_gallery.md — refresh after [family] synthesis`

**11-E — Update model/backfill_tracker.md:**
- Mark this family as `synthesis done` in the tracker table
- Update the "Coded scripts" column with current count
- If all backfill values are now filled for this family, note it
- Commit can ride with 11-B or 11-C commit.

**11-F — Report the synthesis outcomes:**
The per-synthesis summary must state explicitly:
- Which levers were confirmed / contradicted / newly identified
- What the within-family discriminator is (what separates A0 winners from A4 losers)
- Which L11 verdict changed (if any)
- How many total distinct Q1 concepts now back each updated lever

**11-G — Update model/synthesis.md:**
This is MANDATORY after every synthesis pass. Do NOT skip it.

Always update these three sections regardless of whether analysis findings changed:
1. **§1 Corpus snapshot** — re-query status.csv: update coded count, not_started count, base_id breakdown, verdict counts, confidence split (Medium / Low). This is purely mechanical.
2. **§9 Confidence discipline** — update the Medium+ coded count and the confidence-adequate loss set count if it changed.
3. **§10 Open items** — cross off any items now completed (e.g., a partial_batch2_flagged script that was coded, a rof-expansion target that was coded, the systematic scan if it was run). Add any new open items surfaced during this synthesis.

Additionally update these sections if the synthesis materially changed the analysis:
4. **§3 Loser taxonomy** — if the synthesis adds new confidence-adequate losses to the tally (rev.4 or later), update the table and headline count. Use the CHANGELOG running-tally format.
5. **§2 Four-lever framing** — only if a lever's confidence tier changed (provisional → suggestive → confirmed, or a new challenger appeared). Do NOT update for minor nuances.
6. **§4 Base-conditionality CPI table** — if a new Medium+ script on a known base is coded, update that base's n, range, and median.
7. **§11 Honest headline** — only if the overall predictive picture materially changed (a lever becomes confirmed, the residual explanation is broken, etc.).

Commit: `docs: synthesis — recount after [family] synthesis`

**Staleness rule:** if the §1 coded count is more than 10 scripts behind the current
`lens_complete_verified` count in status.csv, synthesis.md is stale — update §1/§9/§10
immediately even without a full synthesis pass.

## Step 12 — Merge-contract sync check (ONLY if base_id is fitp / rof / extended_rof)

After the commit, if this script's `base_id` is `fitp`, `rof`, or `extended_rof`, check whether anything
found during its coding is relevant to `model/merge_contracts.md`. Exactly one of three things can warrant
an update — otherwise leave the file alone:
1. **Confirms** an existing precondition (the Q1 established it, the base beats depended on it, it held).
2. **Contradicts / weakens** one — e.g. a `canon_violation` on something the contract states as a HARD
   rule, or a Q1 that merged validly while violating a documented precondition.
3. **Reveals a NEW candidate precondition** not yet documented.

**This is a genuine check that often finds nothing — NOT a mandate to edit every time.** Coding a script
on one of these bases does not by itself require a merge_contracts.md change. Only edit if 1, 2, or 3
actually happened; if not, say "Step 12: no merge-contract impact" in the summary and move on.

When you DO update `model/merge_contracts.md`:
- **(1) Cite the specific script** (e.g. "confirmed by RCPI####") on the precondition.
- **(2) Adjust confidence framing by distinct-Q1-concept count** (concepts, not script count):
  - If this is the **2nd+ independent Q1 concept** confirming an existing precondition, UPGRADE its framing
    (e.g. "unconfirmed hypothesis, n=1" → "confirmed across 2 distinct Q1 concepts: X, Y"). A near-twin /
    rework-pair of an already-cited script is NOT an independent concept — do not upgrade on it.
  - If it is a base's **first** data point for something, add it as **provisional**.
  - A contradiction downgrades or removes the "hard" framing — state it plainly (don't quietly soften).
- **(3) Keep the coverage table in sync** — update that base's `wikis / distinct Q1 concepts (grounding)`
  figure and the total-pool column whenever the grounding set changes.
- Commit the merge_contracts.md edit (a docs commit is fine; it need not ride the script's own commit).

Report the Step 12 outcome in the per-script summary either way (impact + what changed, or "no impact").

---

**What this skill does NOT do:** decide whether an ambiguous lever coding should go one way or
the other, judge whether a finding is dramatic enough to warrant a strong claim in CHANGELOG, or
catch a subtle overclaim in a proposed write-up. Those need a second look before they're
committed — flag them for review rather than resolving them silently.
