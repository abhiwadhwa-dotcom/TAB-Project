# How a new script enters the docs — and how depth is guaranteed

*Written 2026-09-02. Answers three questions: how the 8 winners and 16 losers get into
`winner_templates` / `failure_signatures`, how the existing depth and headers are preserved,
and what the two-tier `what breaks it` actually looks like.*

---

## 1. THE FOLD-IN, STEP BY STEP

**A new script is not appended. It is admitted, and admitting it can change the shape it joins.**

1. **Fetch and cache.** Drive → `data/script_cache/`. Last time scripts were read and not
   cached, which is why 279 of them need re-fetching; caching is now part of the step.
2. **Extract the beat table** → `data/beat_tables/<CODE>.json`, three columns.
3. **Classify blind.** The 9 routing questions, answers cached, the classifier never shown the
   profiles or shape names.
4. **Route to a shape.** If the router returns `novel`, the script does not join a shape — it is
   recorded and stops here. A forced fit is how the drift started.
5. **Assign a variant** using that shape's defining question.
6. **RE-DERIVE TIER 1 — this is the step that is not an append.** Tier 1 holds only because
   every current member does what it claims. A new member that does not invalidates it. So:
   re-run the shape's shared/split measurement across the enlarged membership. Three outcomes,
   all acceptable, none silent:
   - Tier 1 survives → add the script to every field's citation list.
   - **A Tier 1 claim dies** → it drops to Tier 2 under the variants that still hold it.
   - **The shape splits further** → a coherent shape can become a split one. Record it.
7. **Update the inventory** (`Pending` → `Done`) and re-run the close checks.

**Why step 6 matters:** had this existed, the drift we spent two sessions finding could not have
happened. Template D grew to 14 scripts and nobody re-derived what the 14 shared. This step is
that re-derivation, made mandatory.

---

## 2. THE DEPTH GUARANTEE — measured, not promised

`depth_baseline.py` records the words in every field of every existing entry. **A rebuilt or new
entry must have every field its siblings have, at no less than the smallest depth any sibling
currently has.** Not the median — the floor. That preserves what exists without demanding more.

Measured 2026-09-02 (words per block; `n` = blocks measured):

| winner-template field | n | floor | median |
|---|---|---|---|
| WHAT BREAKS THIS TEMPLATE | 12 | 644 | 1794 |
| ILLUSTRATIVE PATHS | 34 | 100 | 538 |
| WHAT THIS TEMPLATE ACHIEVES | 12 | 149 | 188 |
| UNDERLYING MECHANISM | 12 | **0** | 175 |
| CANONICAL EXEMPLAR | 12 | 40 | 157 |
| PAIRED PS PATTERN | 12 | **0** | 154 |

| failure-signature field | n | floor | median |
|---|---|---|---|
| STRUCTURAL FIX | 28 | 160 | 521 |
| CHARACTER STATE CHAIN | 28 | 135 | 516 |
| LISTENER STATE CHAIN | 28 | 109 | 483 |
| SCRIPTS + EVIDENCE | 28 | 94 | 408 |
| WHERE IT BREAKS | 28 | 172 | 361 |
| RELATED FAILURES | 28 | 156 | 318 |
| WHY THIS STATE FAILS AT MERGE | 28 | **0** | 256 |
| TEMPLATE NOTE | 28 | **0** | 224 |
| RECOVERY WINDOW | 28 | 114 | 212 |

**The four zeros are existing entries with an empty field.** Where the floor is 0 the guarantee
uses the median instead — an existing hole is not a standard to match.

**Headers are preserved by name, not by retyping.** The field list per file comes from the file
itself. Two rules, both learned expensively:
- **Match names case-insensitively and as substrings.** ROF writes `Wrong Move 1`, FITP writes
  `wrong move 1`; a grep for either returns zero in the other base.
- **Never write a new parser for a presence question.** Four checks produced false gaps that way.
  Import the reader from `routing_audit.py`, and put a known-answer control in front of any count.

---

## 3. WHAT BREAKS IT — the two tiers, and a correction

**Tier 1** — one per shape, from every member. Always applies.
**Tier 2** — one per variant, from that variant's scripts, full depth, no confidence label,
scripts named. Applies when the router identifies the variant.

12 Tier 1 + 17 Tier 2 = **29 entries**, against 12 today. Every script feeds Tier 1; the 40 in
split shapes also feed a Tier 2.

### The correction, and it is load-bearing

I told Abhi that ROF F's `WHAT BREAKS THIS TEMPLATE` "rests on one script in six." **That was
wrong, and the truth is more serious.**

The field is a container. Its real content is six wrong-move blocks beneath it — 644 to 3,975
words per shape, well over 10,000 words across ROF. It is the largest body of prescriptive
content in the winner files, and the part a writer acts on most directly.

**But 5 of 7 ROF shapes cite no script in it at all.** Template A's first wrong move reads:

> *"Beat 3 of Q1 has Talia reflect in internal monologue: 'I always knew I was different — that
> the moonlight that saved me meant something.'"*

That is an **invented beat with an invented quote**, written in the same declarative voice as an
observation. It does not reference a script, a loser, or the failure library (the whole ROF file
mentions "failure signature" once). The reasoning in it is careful and useful — but nothing marks
it as constructed, so neither a reader nor the tool can tell it from evidence.

This matters against the tool's own governing rule — *"if you cannot point at the file and field
a judgment came from, you may not make that judgment."* It can point at the field. The field
cannot point at anything.

**So Tier 1 is not a restatement of what exists. It is new work**, deriving what breaks each
shape from its actual members. And a third distinction is needed alongside the two tiers:

> **Every prescriptive block is marked `OBSERVED` (with its scripts) or `CONSTRUCTED`.**

Constructed blocks are kept — a plausible mistake explained well teaches a writer something. They
are not deleted and not hidden. They are labelled, so the tool can say *"this is a constructed
example"* rather than implying it was seen in a winning script.

**This is not a caveat on script count** — that hedge was removed at Abhi's direction and stays
removed. A one-script observation is stated at full depth. This is a different axis: whether the
thing was observed at all.
