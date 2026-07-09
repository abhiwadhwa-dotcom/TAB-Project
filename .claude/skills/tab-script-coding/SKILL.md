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
- L1 → ThruPlay% · L2 → 25/TP · L3/L4 → CTRxCTI (only reliable once Comp025_Imp then Comp_Imp
  both pass — see Step 4) · L5 → Comp_Imp AND CTRxCTI · L6 → CTRxCTI AND Carry_3s_TP ·
  L7 → Comp_Imp · L8 → Comp_Imp AND OCC · L9 → 3Sec · L10 → no metric (internal check on L1) ·
  L11 → CPI vs. quartile within the script's opening_device/q1_family cohort · L12 → no metric
  (adjustment factor on all of the above).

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

## Step 9 — Never silently drop a finding

Anything a lens surfaces that doesn't map to one of the four levers goes into `flags` as a
short, tagged entry — never discarded. The four levers are a compressed, still-unproven summary
of a subset of the 12-lens read, not a replacement for it.

## Step 10 — One script, one commit

Update `data/status.csv` (12 lens statuses, four levers, verdict, flags, base_id/opening_device/
q1_family, coder, date) and write/update `wiki/<SCRIPT_CODE>.md` together, then one git commit
per script. Never batch multiple scripts into one commit.

## Step 11 — Family threshold check (after the Step 10 commit)

After the commit, query `data/status.csv` for this script's `q1_family` value, count how many
members of that family currently have `coding_status = lens_complete_verified`, and **report the
count explicitly in the final summary** — e.g. "Cinderluna: 7 of 9 members coded" or
"Prophecy: 2 of 3 known members coded."

- If the family is `not_applicable` / blank / standalone (no real family), say so briefly and skip
  the checkpoint — there is no family to synthesize.
- **If the count reaches 3 or more coded members for the first time, add an explicit flag in the
  summary:** `FAMILY SYNTHESIS CHECKPOINT: [family name] now has 3+ coded members — recommend a
  synthesis pass before continuing.`
- **Do NOT perform the synthesis yourself.** Only surface the flag so Abhi can bring it to Claude
  (the chat assistant) for the actual cross-script analysis. This step raises the checkpoint; it
  does not act on it.

---

**What this skill does NOT do:** decide whether an ambiguous lever coding should go one way or
the other, judge whether a finding is dramatic enough to warrant a strong claim in CHANGELOG, or
catch a subtle overclaim in a proposed write-up. Those need a second look before they're
committed — flag them for review rather than resolving them silently.
