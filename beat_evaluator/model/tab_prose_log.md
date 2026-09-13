# Prose log — how the TAB writing rules were built, and what each new draft adds

**What this file is for.** `tab_prose.md` (in `tool/restore_2026_08_13/`, uploaded to the tool) holds
only the habits that are settled. This file is the working record behind it: every draft measured,
what it got wrong, and whether that became a rule or was left alone.

**Why it is separate.** The tool's file stays short and uncomplicated. Reasoning, near-misses and
rejected ideas live here, so a future session can see why a rule exists without that history sitting
in front of the tool.

---

## How to add a draft

When the tool writes a Q1, measure it against the winners before reading it for craft. The script is
`beat_evaluator/tools/prose_scan.py` — it prints every figure in `tab_prose.md` for any text file, alongside the
winners' median and range.

Then judge each divergence:

- **Outside the winners' whole range** → a rule. Add it to `tab_prose.md` with the numbers.
- **Inside the range but at an extreme** → watch it. Log it here. Two more drafts doing the same
  makes it a rule.
- **Inside the range** → leave it alone, even if it reads oddly. The winners already disagree among
  themselves on it, so there is nothing to enforce.

**One draft is one data point.** A habit seen once is logged, not ruled on, unless it sits outside
the entire winner range — that much divergence is worth acting on immediately.

---

## Draft 1 — 2026-09-13 · the naming-law Q1, written from RCPI3215

First prose the tool ever produced. Beat plan: the 200-year naming law, the scullery, Marcy and the
candle, the mother's withheld name, Anna's towel errand. 837 words of prose.

**Outside the winners' range — became rules 1 and 3:**

| | winners | this draft |
|---|---|---|
| lines of dialogue | 2–35 per 1k, median 20 | **0** |
| negation pairs (*not X. It was Y*) | 0–0.9 per 1k, median 0 | **2.4** |

The dialogue result is the big one. Not one character speaks in the whole draft — it is a single
unbroken narration. Every winner has people talking. This is the clearest signal that beats were
turned into prose rather than into scenes.

**At an extreme but inside the range — became rules 2, 4, 5, 6 on the strength of how far out they sat:**

| | winners | this draft |
|---|---|---|
| internal questions | median 8 per 1k, all 11 winners use them | **0** |
| sentences of ≤4 words | median 25% of all sentences | **12%** |
| em-dashes | median 0.4 per 1k | **7.2** |
| ellipses | median 3.9 per 1k | **0** |

Em-dashes need care as a rule: one winner runs 8.6 per 1,000 words, so the draft is technically
inside the range. It went in as a rule anyway because the middle of the corpus is near zero and the
draft used the dash as its default clause-holder.

**Measured and deliberately NOT made rules:**

- *"something"* as a vagueness placeholder — draft 3.6 per 1k, winners 0.9–6.2. Comfortably inside.
- Sentences opening with *And* / *But* — draft 4.8, winners 0–7.0, median 2.2. Inside.
- First-person density — draft 70.5, winners 2.6–101.6. Inside.

**What the draft got right,** worth recording so it is not broken later: it wrote the writer's own
world throughout (the law, the scullery, the candle, the pantry, Anna) with nothing carried over from
RCPI3215's orphanage or envelope; and it held closed the identity reveal that RCPI3215 spends in its
third line.

---

## Rules from another team's playbook, tested against our winners and rejected

Kept here rather than in `tab_prose.md` so nobody re-adopts them from a neighbouring project. Each
was measured against our own corpus.

| their rule | what our corpus says |
|---|---|
| No rhetorical questions | Our winners ask ~8 internal questions per 1k words and **all eleven** do it. This is our best device. |
| Never use em-dashes | One of our winners runs 8.6 per 1k. Rare here, not forbidden. |
| Limit *"something"* to 5–6 uses | Our winners run 0.9–6.2 per 1k. Not a TAB problem. |
| The opening must be an event, never a frame | **22 of our 54 winners** open on narration, a myth, a prophecy or world-building — including our cheapest FITP winner at $3.94 and the second at $4.23. This rule would reject 41% of what works here. |

Source: `beat_evaluator/Yadhu's Project/` — a neighbouring show's writing playbook. Its craft
checklist is well made; its structural rules are derived from a different show and do not transfer.

---

## Open questions

- **Dialogue density by shape.** The winners range from 2 to 35 lines per 1,000 words. Whether that
  tracks the template (a dual-POV oracle arc may need less speech than a kitchen-cruelty arc) is
  unmeasured. If it does, rule 1 should become per-shape rather than one number.
- **Where the short sentences fall.** We know a quarter of winners' sentences are four words or
  fewer; we have not checked whether they cluster at beat ends. If they do, that is a more useful
  rule than an overall percentage.
