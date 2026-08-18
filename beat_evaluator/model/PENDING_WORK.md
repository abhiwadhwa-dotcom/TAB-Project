# Pending Work — built but NOT yet in the source files

**Created 2026-08-18.** Everything below exists and is verified, but has NOT been folded into the knowledge base. This file exists so none of it is lost between sessions. Delete an entry only when it has been applied and committed.

---

## READY TO APPLY — verified, waiting on a decision

### 1. FITP-pre-A diagnostic test
**Status:** derived, every citation line-verified against source. Not applied.
**Why it matters:** FITP-pre-A is the only merge point of ten with no pass/fail gate, and it has seven attributed scripts. Nine of ten merge points have a `#### 8. THE DIAGNOSTIC TEST`; this one stops at section 7.
**What it is:** three signals, 8 of 10 checks strictly binary — stronger than FITP-A's existing test, which is largely interpretive. Each signal maps to one of the three named wrong-arrival types, so nothing in the seeds is left ungated.
**Open decision for Abhi:** Signal 1 is set as the unconditional fail, but it derives from `RECOGNITION ABSENT` — the only one of the three wrong-arrival types with **no attributed script and no CPI**. The harshest rule in the gate rests on reasoning, not on an observed failure. Keep as unconditional, or demote to a normal signal?
**Also recorded:** a fourth grounded signal was deliberately excluded (`has the Q1 already rendered the beating, the hospital, or the transformation?`) because a Q1 failing it is arriving at a *different merge point*, not arriving wrongly at this one. Belongs in merge-point selection logic. Option preserved, not lost.
**Source:** scratchpad `fitp_prea_diagnostic.md`
**Target:** `knowledge_base/fitp_merge_targets.md`, FITP-pre-A entry, after section 7

### 2. ROF pre-merge ILLUSTRATIVE PATHS
**Status:** 26 paths across 6 templates, extracted and source-line cited. Not applied.
**Why it matters:** `ILLUSTRATIVE PATHS` is where the tool gets the concrete example it shows a writer. FITP has them for all three stages; ROF has them for Opening and Midpoint but **none for Pre-merge** — the stage where the handoff to the base happens.
**Honest equivalence grading — do not apply without reading this:**
- **E, F, G** — genuinely equivalent to FITP's, script-attributed and beat-numbered
- **D** — partially equivalent. Richest material, most actionable text in the set, but zero script attribution across its 14 scripts, and 3 of 6 paths are prescription rather than observation
- **A** — weaker. Its paths restate sentences sitting eight lines above the insertion point; they add presentation, not information
- **C** — **not equivalent.** All four paths derive from the same five sentences, no script attribution. Splicing C as-is produces FALSE symmetry — the file would show paths everywhere while C's carry no example a writer could work from. Mark provisional in-file if applied at all.
**Closable gap:** A's and C's paths could reach E/F/G grade by extracting from `data/beat_tables/` instead of the winner templates. Beat tables exist for all seven A and C scripts. No new data collection needed.
**Source:** scratchpad `rof_premerge_paths.md`
**Target:** `knowledge_base/rof_winner_templates.md`, each template's Pre-merge block, after `WHY THIS STATE MAKES THE BASE LAND`

---

## FINDINGS THAT MUST CHANGE THE FILES — not yet written in

### 3. `comfort_irony` is DISPROVEN on ROF
34 ROF losers scanned, zero match. `rof_failures_opening.md` carries it as a theoretical entry. It should be marked disproven or removed — it currently occupies a slot the tool can route to.

### 4. `pure_victimhood` on ROF is CONFIRMED at N=1 only
One script (`RCPI6783`, CPI $10.13). Per the distinct-Q1-concept rule that is one data point. Should be relabelled from theoretical to provisional-singleton, not upgraded to a confirmed entry.
**Complication:** `RCPI6783` is already the sole member of `avoidance_posture_lock`. Whether `pure_victimhood` is a separate ROF pattern or a facet of that one is not determinable from a single script.

### 5. The `pure_victimhood` routing test CANNOT FIRE on ROF — verified
Its primary signal is a 13-term keyword scan (wolf, bond, mate, power, destiny…). **All 67 ROF beat tables contain at least one of those terms**, because that vocabulary saturates a werewolf-pack setting. The test clears 100% of its population and carries no information. The file's own *semantic* marker one line below — "does any annotation position Talia's identity as a question, versus describing what is being done to her" — separates the corpus correctly. The keyword list must be replaced by the semantic test.

### 6. TWO INCOMPATIBLE JSON SCHEMAS in `data/beat_tables/`
**109 files use key `beats`; 19 use `beat_table`.** Any code reading only `beats` sees those 19 as EMPTY. This corrupted one of my own verification scans mid-audit before it was caught.
Affected files include canonical exemplars: `RCPI5956` (Template F's canonical exemplar), `RCPI6088`, `RCPI6370`, `RCPI3388`, `RCPI3190`, `RCPI3313`, `RCPI1919`, `RCPI4013`, `RCPI4093`, `RCPI4397`, `RCPI4907`, `RCPI5030`.
Also: several records carry `.json` inside the `code` field, and several have `base: None`.
**This is a data-layer bug and should be fixed before anything else reads these files.**

---

## WITHDRAWN — do not act on these

### 7. "16 ROF scripts / 36 citations diagnose base content" — WITHDRAWN
Two agents matched beat-table *summaries* against base scene *descriptions* and reported resemblance as proof of base over-run. It is not proof: a promo Q1 is built to run right up to the base's doorstep, so its final beats naturally resemble the lead-in.

Disproven by two worked cases:
- **`RCPI6414`** — Abhi supplied the true merge (the ROF-E suite encounter, *"When Talia entered the room, she froze… There was Marcy. On her knees"*). That scene **does not appear in the beat table at all**; the table's 19 beats end at Anna's towel order, which is ROF-D. The table is Q1-only and the entry analysing beats 18–19 is correct.
- **`RCPI6087`** — a Damon-POV script, which by design covers ground the base also covers, from his side. Resemblance expected.

Also established: `q1_pct` measures share of **script length**, not beat position. It was never comparable to a beat index and should not be used to place a merge.

**The underlying question is still open** and is what phases 1–3 exist to settle from source.

---

## SEVEN LINES TO FIX — knowledge base cites a beat that belongs to the base script

Low priority, ~10 minutes. Each line cites a beat that is provably base content (exact multi-word match against the ROF base narrative). Most are one beat inside a wider cited range, so the surrounding argument survives — the reference just needs dropping or requalifying.

| File | Line | Script | Base beat(s) cited | Note |
|---|---|---|---|---|
| `rof_failures_midpoint.md` | 27 | RCPI6295 | 23, 24 | line cites 22–24; only 22 is Q1 |
| `rof_failures_midpoint.md` | 539 | RCPI6373 | 16 | line cites 12–17; only 16 is base |
| `rof_failures_midpoint.md` | 645 | RCPI3562 | 19 | line cites 18–19 |
| `rof_failures_midpoint.md` | 709 | RCPI3562 | 19 | line cites 14,15,18,19 |
| `rof_failures_premerge.md` | 83 | RCPI6163 | 27 | |
| `rof_failures_premerge.md` | 91 | RCPI5985 | 10 | |
| `rof_failures_premerge.md` | 610 | RCPI6414 | 19 | Abhi confirmed this script's true merge |

**Scope check, so this is not re-inflated later.** 49 ROF scripts measured from source. 17 have any beat provably in the base, and 13 of those have only one or two, at the end of the table — a beat table that captured the merge beat itself, which is arguably correct. Only `RCPI2246` is a real outlier (8 of 19 beats), and Abhi notes it behaves like a base script; no KB entry cites its beats. **This is a line-level cleanup, not a structural problem.** Data: `data/merge_truth_rof.json`.

### Also open, separate from the seven lines
- **Beat tables containing base content** — 17 scripts. Harmless to the current analysis (which mostly does not cite those beats) but will mislead any FUTURE analysis built on them. `merge_truth_rof.json` names the exact beats per script.
- **`RCPI1865`'s Drive document has an internal code of `RCPI1462`.** Inventory link or doc title is wrong. Do not use that script in analysis until resolved.
- **FITP has had no merge measurement.** Same method applies and the FITP base is already cached; it is a rerun, not new work.
