# A4 Batch — Q1/Base Pre-Batch Map (Step 0.5 output)

**Purpose:** pre-batch inventory + near-twin/natural-experiment map for the 116 A4 scripts, produced BEFORE
individual coding (Skill Step 0.5). This is a **candidate map**, not verified codings.

**Method + caveats (read first):**
- Near-twin clusters = **tail-Jaccard on last-500 normalized tokens ≥ 0.90** (shared/copy-paste base ending).
- Natural-experiment candidates = **Q1-only Jaccard (base-stripped at the `base_architectures.md` merge
  anchors) ≥ 0.35** between an A4 and an already-coded **A0 WINNER**.
- ⚠ **These Jaccards are a first-pass UNIGRAM approximation. They OVER-count vs the validated 8-gram
  marker method** (proven: 6189 = 0.58 here vs 0.27 rigorous). **Every borderline match (~0.35–0.6) MUST be
  8-gram-verified before it is locked/coded.** Treat this file as *candidate-flagging only.*
- Confidence: standard **$150 gate** (Low < $150 = validation-only). "MED+" below = spend ≥ $150.

---

## 1. Inventory (sheet-label coverage)
116 A4 total (10 coded, 104 not_started, 2 partial). Sheet labels are **sparse**: among the 104
not_started A4s, `opening_device` is populated on only **5** (Magic Mirror ×2, Damon's Attic ×3),
`q1_family` on **0**, `base_id` on **1**. → **The batch is essentially unlabeled; families must be derived
from text** (done below), not read off the sheet. Tracker (`Way Fwd.csv`) carries some Track→RCPI hints but
is a high-level experiment plan, not a clean per-script family map.

## 2. Near-twin clusters (tail-Jaccard ≥ 0.90) — each cluster = ONE Q1 concept for counting
14 clusters found. The two largest (11 members each) show the A4 population is **heavily duplicated** — the
116 scripts collapse to far fewer distinct concepts. **Count each cluster as one concept; never count copies
as separate evidence** (Standing Rule, 2026-07-14).

| # | Cluster (near-twins) |
|---|---|
| 1 | 3978, 4080, 5430, 5438, 5554, 5563, 5564, 5688, 5689, 5690, 6003 |
| 2 | 5952, 5954, 5985, 5988, 6040, 6042, 6192, 6194, 6200, 6607, 6631 |
| 3 | 4397, 4672, 4673, 4907, 4929, 5030, 5245 |
| 4 | 4013, 4498, 5142, 5163, 5193, 5290, 5482 |
| 5 | 6087, 6129, 6189, 6240, 6285, 6294 |
| 6 | 4877, 5165, 5330, 5562 · 7 | 4641, 5256, 5306, 5345 · 8 | 4042, 4274, 4435 · 9 | 5024, 5344, 5511 |
| 10 | 5346, 5510 · 11 | 4014, 4173 · 12 | 5443, 5501 · 13 | 4398, 4629 · 14 | 6629, 6630 |

*(Note: these are TAIL near-twins = shared base ending; a shared tail is not by itself a shared Q1. Q1
concept is set by the natural-experiment Q1-Jaccard in §3.)*

## 3. Natural-experiment map — A4 loser ↔ already-coded A0 WINNER, by distinct Q1 concept
Highest-value coding targets (they test winner/loser discrimination). Grouped by concept; **near-twins
collapse to one concept**; MED+ losers listed first.

| Q1 concept | A0 WINNER | A4 loser(s), MED+ (spend≥$150) | A4 loser(s), low-conf (excluded) | Notes |
|---|---|---|---|---|
| **Wolfering Heights** | RCPI4064 | **4274 ($252), 4435 ($219), 4907 ($251), 5030 ($251), 4042/4397/4673/4929/3978 (~$153)** | 5245, 3777, 4629, 4398 | One big near-twin cluster (§2 #8 + #3) → **1 concept**; code ONE representative (e.g. 4274). Q1 0.64–0.99. |
| **Cinderluna** | RCPI5761 / 4787 | **5125 ($150, coded REWORK), 4028 ($158)≈4414 ($182) [coded REWORK, 1 concept]** | 4343 ($87) | Already partly coded; multiple losers, one concept. Q1 0.73–1.00. |
| **extended_rof / "Damon's Dream" (2325-Q1)** | RCPI2325 | **4561 ($207, Q1 1.00), 2469 ($253, Q1 0.74), 6372 ($152)** | 6042, 6233, 6040 | 4561 is the extended_rof base exemplar, Q1-identical to 2325. |
| **Diadom** | RCPI6390 | **6129 ($153, coded REWORK; near-twin tail 1.00)** | 6194 ($150), 5991, 5952 | Known QF04. 6390/6129 near-identical → causal-control strength (counts once). |
| **Matchmaker** | RCPI6612 | — | 5988 ($114) | Only loser is low-conf → excluded under $150. |
| **Magic Mirror** | RCPI3931 | — | 6189 ($111), 5306 ($58) | Low-conf only; 6189 borderline (8-gram gave 0.27 FAIL — do NOT trust the 0.58 here). |
| **Broken Necklace** | RCPI2488 / 2675 | — (3194 $254 is archetype↔CPI-INVERSION, excluded as a loss) | — | No genuine loser. |

**Distinct-concept natural experiments with a MED+ A4 loser (the stress-test backbone): 4** — Wolfering
Heights, Cinderluna, extended_rof/2325, Diadom. (Matchmaker/Magic Mirror have only low-conf losers.)

## 4. Candidate NEW-BASE flags — INCONCLUSIVE this pass (method inadequate)
A first-pass exact-end-phrase check (war-freeze / envelope / hand-extend) left **29 A4s matching none**.
**This is NOT a reliable new-base list** — it OVER-flags: known-`fitp` coded scripts (RCPI4028, 4414, 4343,
5125) fall in the "no match" bucket because they use ending *variants* the 3 exact phrases don't catch. →
**Proper new-base detection needs the full tail-SIGNATURE method** (`base_architectures.md`: Marcy-eye-freeze
+ George + Maya + war-freeze *cluster*, not a single phrase), not run here. **Flagged as a TODO**; no A4 is
asserted as a new base yet. (No multi-anchor/hybrid scripts detected.)

## 5. Open method items before locking
- Re-run §3 borderline Q1 matches with the **8-gram** method (esp. anything 0.35–0.6, and 6189).
- Run the full **tail-signature** new-base pass (§4).
- The distinct-concept *total* for the A4 population isn't pinned (needs full Q1-clustering); §2 shows it is
  **far below 116** (heavy duplication).
