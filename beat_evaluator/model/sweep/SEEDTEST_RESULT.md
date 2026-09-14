# The seeds and the PS signatures, tested against the winners

**2026-09-14.** The third measured pass. `failure_signatures.md` holds two sections that neither earlier
pass touched — the **wrong-arrival seeds** (10 merge points, 30 seeds) and the **5 PS failure
signatures**. Neither had ever been tested against a winner. Abhi's call: test before moving.

---

## The result

**35 seeds tested. 2 hold as written.**

| set | seeds | hold | corrected | dropped | untestable |
|---|---|---|---|---|---|
| ROF Kitchen-Midnight / Damon-Searches / Attic | 9 | **0** | 6 | 1 | 3 |
| ROF Kitchen / Towel | 6 | **0** | 2 | 4 | 0 |
| FITP First-Contact / Servant-Life / Delegation | 9 | **1** | 5 | 3 | 0 |
| FITP pre-A Beating / Hospital | 6 | **1** | 3 | 2 | 0 |
| PS failure signatures | 5 | **0** | 2 | 4 | 0 |
| **TOTAL** | **35** | **2** | **18** | **14** | **3** |

(Verdict counts exceed seed counts where one seed split — part corrected, part dropped.)

**Same finding as the entries, by a different route.** Two-thirds of the entries' faults were winner
behaviour. Here, 14 of 35 seeds are outright wrong and only 2 survive untouched.

---

## A naming collision that must be fixed before anything is merged

**The seeds' letters name scenes in the base. The sweep's letters name winning arc shapes. They are not
the same letters.**

The seed headings say so themselves: *"ROF-F Wrong Arrival Seeds **(Kitchen Midnight Entry)**"* ·
*"ROF-G/H **(Damon Searches / Marcy Humiliation Entry)**"* · *"ROF-I **(Attic Encounter Entry)**"*.
Meanwhile `rel_ROF-F.md` is "Damon-Compulsion / Dream-Scent Recognition **Arc**".

- The **Kitchen Midnight** seeds are labelled ROF-F. The winners who actually merge there are shape
  **ROF-C** (RCPI2246 + RCPI3388 — 2 concepts).
- **ROF-H** and **ROF-I** exist only as base scenes. There is no such winning shape.
- The same collision was already known on the FITP side (FITP-A/D/E/F/G are merge points, not shapes)
  and was the single largest error class in the entries.

**Consequence: every seed must be re-keyed from base scene to arc shape before it is filed anywhere.**
Filing a seed under the shape file whose letter matches would put it under the wrong shape.

**This does not affect the 37 keep/gap findings.** Every shape assignment in those was derived from the
beat tables and tested against that shape's own rules — the oracle-shape corrections rest on the leads
sharing a room, not on reading a letter.

---

## The baselines are far thinner than the seeds imply

| merge point | winner baseline |
|---|---|
| ROF Attic | **none — no winner merges here.** Zero corpus hits for the scene's own vocabulary (`futon`, `prove it`, `analeptic`). 3 seeds untestable |
| ROF Kitchen | **ROF-B only** — one provisional concept, and it has no scene in it |
| FITP pre-A | **FITP-T1's 5 near-verbatim scripts = 1 distinct concept** |
| FITP Hospital | **RCPI3249 alone** — the whole corpus |
| FITP Servant-Life | **no true baseline** — no winner cuts after Sylvie's conversation |
| FITP Delegation / Suite | **RCPI3362 alone** — provisional |

Six of the ten merge points rest on one concept or none. Any seed written against them is provisional
at best, whatever its verdict.

---

## What was dropped, and why

### The generalisations went first
**ALTITUDE COLLAPSE, marked "base-invariant"** — dropped, and the base-invariant note deleted. Its rule
that "the climax must be the last beat" is contradicted by all five pre-A winners, by RCPI3249, and by
RCPI5954, which cuts at maximum tension and merges somewhere else entirely. A claim that something fails
in every shape was the least likely thing in the file to survive.

### The private-versus-spoken confusion breaks four seeds
The **ROF-F compulsion seed demands the compulsion be *named***, where that shape's own §7.4 requires it
stay **unnamed to anyone**. Four of the six seeds at those two merge points collapse the same way: they
treat a thing the listener must hold privately as a thing the script must state.

### Seeds that forbid what winners do
- **AVOIDANCE STATE** — dropped. A ROF-G winner ends its Q1 masking her scent behind a curtain from the
  arriving Alpha; three ROF-A winners spend the whole Q1 evading a lethal hunt.
- **ALTITUDE SPENT ON BASE CONTENT** — dropped as a prohibition. Winner RCPI6370 renders both the Nora
  substitution (b14–15) and the Marcy humiliation (b16) inside its Q1 and merges above them — and
  `rel_ROF-F` calls that rendering **the shape's strongest rung**.
- **GRIEF FRAME · SURVIVAL/DREAD FRAME · RETROSPECTIVE GRIEF FOUNDATION · GRIEF DESCENT PAST PEAK** —
  all dropped. The winners' final beat **is** a retrospective grief pivot into the door, and the base
  itself opens on routine ("which means Talia will pay").
- **CLOSED LOOP** — dropped. The winner fails the mate-bond on screen at b11 and carries no power
  signal in.

### The PS signatures fail hardest — none holds
- A signature states that **no winner PS delivers a particular closing line.** Winner RCPI1626's closing
  line is **near-verbatim that line.**
- Winners confirm the bond, the power and the pursuit **inside the PS at every move position including
  the final line** — RCPI4907's wolf howls "Mate!" at **$4.93**, against the identical mechanism in a
  loser at **$10.29**.
- **Two of the five (RW4, FW1) were written for clusters the source data marks `ps_structurally_sound:
  true`** — against the file's own stated gate for when a PS signature should exist at all.

---

## What the test found instead — candidate replacements

These are not carried forward as rules. They are what the reading turned up, and each needs its own test.

1. **The PS's last line.** Every winner's final line leaves something **un-arrived or un-survived after
   the confirmation**; the losers close on the confirmation itself. This is a different claim from "do
   not confirm in the PS" — which is false — and it is testable.
2. **Zero Damon loaded.** At both FITP merge points the real fault is that the Alpha is **not loaded at
   all**: RCPI3496, RCPI2600 and RCPI3399 contain his name **zero times** across 22, 22 and 24 beats.
3. **The ambush is Talia's, not the listener's** — the corrected form of PRE-FRAMED DISCOVERY.
4. **An agency rule** — the corrected form of PLAN/HOPE-CRUSH.

---

## Two more data faults

- **RCPI5954 is double-filed** at two merge points, and is a ROF-C arc belonging at neither.
- **ROF-D's 6-of-6 want-ladder fault is named by none of the 6 seeds**, as it is named by none of the 3
  entries. The best-evidenced finding in the corpus is absent from every part of the old file.

Per-set working: `seedtest_ROF-merge-A.md` · `seedtest_ROF-merge-B.md` · `seedtest_FITP-merge-A.md` ·
`seedtest_FITP-merge-B.md` · `seedtest_PS.md`
