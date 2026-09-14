# What survives when every failure entry is checked against the winners

**2026-09-14.** Abhi's rule, applied to the whole file: *keep only those things in failures which are
not there in winners.* Twenty untested entries, plus one already-tested entry re-run blind as a control.
Each agent derived its own shape assignment from the beat table, read that shape's winner rules in full,
and tested every fault the entry names.

Builds on `RULETEST_RESULT.md` (the six entries tested 2026-09-13, opposite direction: winner rules
checked against losers).

---

## The result

**~277 named faults tested. ~184 drop. ~70 survive. ~22 untestable.**

Roughly **two-thirds of everything the failure file calls a fault is also done by the winners** of the
shape that script was aiming at.

Two independent counts agree on the ratio: the agents' own per-entry counts give 66%; a regex over the
verdict tables gives 64%. Neither is exact — one entry's summary line is internally inconsistent, and
the regex catches header cells. **The ratio is the finding; the precise integer is not.**

| entry | KEEP | DROP | UNTS |
|---|---|---|---|
| FITP thread_overload | 0 | 14 | 0 |
| FITP altitude_collapse_defeat_after_peak | 0 | 11 | 0 |
| FITP near_death_float | 1 | 10 | 2 |
| FITP violence_saturation | 1 | 12 | 1 |
| ROF initiative_self_trap | 1 | 10 | 2 |
| FITP power_destroyed | 2 | 10 | 1 |
| FITP self_cancellation | 2 | 6 | 2 |
| **ROF structural_constraint_early (CONTROL)** | **2** | **12** | **1** |
| FITP altitude_collapse_grateful_retreat | 3 | 9 | 0 |
| FITP midpoint_antagonist_interruption | 3 | 13 | 0 |
| FITP PS_primary | 3 | 3 | 6 |
| ROF power_test_failure | 3 | 7 | 0 |
| ROF antagonist_arc_dominance | 4 | 9 | 0 |
| FITP pure_victimhood_accumulated | 4 | 8 | 0 |
| ROF avoidance_posture_lock | 5 | 10 | 0 |
| ROF self_cancellation | 5 | 9 | 0 |
| FITP altitude_collapse_servant_montage | 5 | 4 | 2 |
| FITP antagonist_pov_dominance | 6 | 7 | 1 |
| ROF premature_warmth_resolution | 6 | 4 | 1 |
| ROF grief_accumulation | 7 | 10 | 0 |
| FITP flashback_altitude_collapse | 7 | 6 | 3 |

**Every entry lost something. Two lost everything they named.**

**The entries with the most evidence dropped the most.** The six multi-script entries dropped 80% of
their faults; the fourteen single-script entries dropped less — which is expected, because one script
cannot contradict as much. The higher-evidence result is the more trustworthy one.

---

## The control

`ROF — structural_constraint_early` was re-run blind. It independently reached the same answer found
on 2026-09-13 by a different route: **RCPI3562 is a ROF-F arc, and the entry's stated target (the
oracle shape) is wrong.** The shape-derivation step is sound.

**What the control does NOT prove.** It validates shape assignment only. It does not re-confirm the
winner-rule breaks from 2026-09-13, because this test runs the opposite direction. A control that
passes rules out only the failure it tests for.

---

## Four things the drops have in common

### 1. The entry is named after the winning move
- **near_death_float** — the float is a required tread of its target shape, built by 2 of 3 winners
  in the same position.
- **thread_overload** — the staircase of events it condemns is what the winners climb; one losing
  beat matches a winner's beat almost exactly.
- **grateful_retreat** — 2 of 3 winners thank the Moon Goddess in the same beat position, and the
  shape's rules *require* the return to servant routine.
- **FITP power_destroyed** — destroying a power signal on screen is the target shape's own engine.
- **violence_saturation** — every fault about quantity of violence drops; the winners run as much.
- **midpoint_antagonist_interruption** — the rival's midpoint punishment is the shape's engine.

### 2. The fix points away from the winning version
Confirmed in **defeat_after_peak** (both prescribed fixes contra-indicated), **FITP power_destroyed**
(2 fixes invert winner rules), **structural_constraint_early** (the shaman beat and Damon's POV that it
says to cut are installed on purpose by ROF-F winners), **midpoint_antagonist_interruption**,
**PS_primary** (its FIX SCOPE forbids touching the one real fault), **servant_montage** (cut at beat 26
protects a beat that already happened at beat 18).

### 3. The fault is real but points at the wrong quantity
**antagonist_pov_dominance** is the clean example. The entry blames non-Talia perspective share.
Measured: the loser is at **55%**, the winner band is **53–59%** — inside it. What is actually outside
is the antagonist's own slice, 32% against a winner ceiling of 20%. The entry names the wrong number.

### 4. One mechanism, many names — confirmed again
Two independent agents disconfirmed the **servant-routine return** fault in two different entries.
That is the only fault independently disconfirmed twice, which makes it the most solid drop in the set.

---

## The target assignments are wrong more often than right

**Roughly 16 of 21 entries had their stated target corrected.** Four distinct errors:

1. **Wrong shape.** Five ROF entries point at the oracle shape — whose defining rule is that the two
   leads never meet — while the script puts them in a room or belongs elsewhere. The file reaches for
   that shape as a default when it does not know.
2. **A merge point instead of a shape.** Most FITP notes name where the base picks up (FITP-A, D, E, F)
   rather than which winning shape was the target. These are not shapes and cannot be a baseline.
3. **An invented target.** `ROF — power_test_failure` grades against a "crucible-sacrifice" ideal that
   exists in no winner.
4. **An invented fix.** `FITP — self_cancellation` requires a post-peak "volitional commitment beat"
   that exists in **no FITP winner** and is contradicted by four.

**Three scripts fit no winning shape at all** — RCPI1937, RCPI3259, RCPI2602 (and RCPI5311 partially).
They were tested against pooled winner baselines instead. This is a real category: arcs aiming at
something the corpus has never won with.

---

## Data integrity faults found while testing

| | fault |
|---|---|
| **Fabricated quotes** | `flashback_altitude_collapse` attributes two quotes to RCPI4057 that appear nowhere in its 26 beats |
| **Diagnosis with no source** | `PS_primary` diagnoses a PS our own record lists as *"PS 9 not found in document"* |
| **Roster vs evidence** | `ROF — power_destroyed` names RCPI3544 as a member four times and never evidences it; its evidence section writes up **RCPI3191** (CPI $8.97, matching inventory exactly) which is named nowhere as a member |
| **Entry evidences fewer scripts than it claims** | `structural_constraint_early` lists 4, genuinely evidences 2; the other two are a different fault on Low-confidence scripts ($71, $72 spend) and are not even labelled losers in their own beat tables |
| **Beat count / numbering** | `PS_primary` numbering slips past B16 (18 beats, not 17); `premature_warmth_resolution` misnumbers the break beat (28, not 27) |
| **Contents page incomplete** | The file holds **28** story entries; the contents page lists **26**. `ROF — pure_victimhood` and `ROF — comfort_irony` are missing from it |

---

## The two entries that were never evidence

`ROF — pure_victimhood` and `ROF — comfort_irony` each state in their own evidence section:
*"No confirming ROF scripts in current dataset."* They were written from reasoning about what ought to
fail. They cannot pass a "not in the winners" test because they never entered it.

---

## The strongest single finding

**`ROF — premature_warmth_resolution` (RCPI1937): the bond is spoken aloud and marked on the page.
None of the 33 ROF winners does this.** Not a one-script hunch — absent from every winner in the
corpus. The entry never named it; the agent found it while testing.

---

## What this means

The file cannot be regrouped. At a two-thirds drop rate there is not enough left to sort into better
piles — and the sorting axis itself (the stated target shape) is wrong in about three-quarters of
entries. What survives is a short list of real findings that needs to be rebuilt onto the shapes.

Per-entry working: `beat_evaluator/model/sweep/keep_*.md`, 21 files.
