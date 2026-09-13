# What is actually wrong with failure_signatures.md

**Written 2026-09-13, after reading six signatures and 30-odd losing scripts against the winner
baselines built the same day.**

---

## The root cause, in one line

**The failure signatures were built by comparing losing scripts to each other, never to the winning
shape each one was trying to be.**

This is verifiable in the pipeline, not inferred. `workflows/5b3_phase2_clustering.js` reads loser
scripts only — *"Run 5b3_phase1_subcluster.js for your new show's loser scripts"* — and winners enter
only as "PROTO-SEEDS … use as reference". `workflows/5b3_phase3a_failure_sig_generation_retrospective.md`
lists the data sources as loser beat tables and PS extractions. No winner baseline is read at any
stage of cluster formation.

**This was not a mistake at the time.** The baseline needed to do it properly — what every winner of
each shape does with its relationships, its knowledge distribution, its withholdings — did not exist
until 2026-09-13. Clustering losers against each other was the only thing available.

---

## The four symptoms, and why each follows from that cause

### 1. Clusters group scripts that were aiming at different shapes
Found in four of the five signatures tested. `ROF — altitude_collapse` alone spans four target shapes
(ROF-E, ROF-F, ROF-A, ROF-G). `ROF — power_destroyed` spans three. `ROF — damon_pov_lockout` was
assumed to target the myth-birth shape; that holds for one script's first ten beats and is wrong for
the other four.

**Why:** if similarity is measured between losers, scripts that fail in a similar-looking way get
grouped whatever they were attempting. "Peak then descent" looks the same from the outside regardless
of the shape being attempted.

### 2. A named fault can be true of the winners too
`FITP — pure_victimhood_opening` does not separate RCPI4042 from its baseline: the winners of the
shape it aimed at open on identical no-power-signal victimhood.

**Why:** without a winner baseline, nothing tests whether the named feature discriminates. A patch for
this was added in August — CHANGELOG 2026-08-21, *"never name a failure signature whose defining
feature is the identified template's defining feature"* — but it was a rule for future entries, not a
re-check of the existing 29.

### 3. The TEMPLATE NOTE cannot carry the weight now placed on it
This was already documented and is being rediscovered. CHANGELOG 2026-08-21 records that
`damon_pov_lockout`'s note *"names no template code (it describes a myth-birth arc … and is written
about only one of its five scripts)"*, and that the eight degraded ROF notes are *"now more
load-bearing, since the template gates the analysis."*

Measured today: 26 of 34 clusters have a note at all; only 17 name a shape, and several name more
than one because the prose compares rather than assigns.

**Why:** the note was written per cluster after the cluster existed, usually about whichever script
the writing agent looked at hardest. It was never a per-script assignment, which is what the tool now
uses it as.

### 4. One mechanism appears under six different names
Every signature tested fails the same way: **the Q1 finishes something the base needs still burning.**

| signature | how that file words it |
|---|---|
| ROF — damon_pov_lockout | the listener's exclusive hold is spent early |
| FITP — altitude_collapse | the descent beats are knowledge beats |
| FITP — pure_victimhood_opening | all three withholdings spent in the last four beats |
| ROF — power_destroyed | the answer is confirmed on-page twice |
| ROF — structural_constraint_early | the Q1 answers the question the base exists to answer |
| ROF — altitude_collapse | the high-altitude relationship is finished before the cut |

**Why:** clustering on the shape of the beat curve splits one cause into as many entries as there are
curve shapes. Each cluster then names what it can see — its own silhouette — rather than the cause.

---

## Two smaller faults, worth fixing while we are in there

- **`ROF — power_destroyed`'s header list and its SCRIPTS + EVIDENCE list name different scripts**
  (3544 vs 3191). The file disagrees with itself.
- **`RCPI3562`'s stated target is wrong.** The note describes an arc where two parallel threads
  supernaturally connect — the oracle shape, whose defining rule is that the leads never meet. That
  script puts them in a room together. It is a near line-for-line build of ROF-F's RCPI6390: same
  mythic object judging worth, same refused rival, the same line asked aloud, the same two-wolf
  vision, the same errand.

---

## What is NOT wrong

**The failures themselves are real.** Every cluster tested describes a fault its scripts genuinely
have. Nothing here says the diagnoses are wrong — it says they are grouped by the wrong axis, named
after their silhouette rather than their cause, and pointed at target shapes that were guessed rather
than derived.

**Several member scripts are relationally sound and should not be rebuilt.** Two of four in
`structural_constraint_early`; four of seven in `power_destroyed`; two of eight in
`ROF — altitude_collapse`. A tool acting on the current entries would tell those writers to rebuild
things that are already right.

---

## What fixing it means

Not rewriting 29 entries. Three things:

1. **State the mechanism once, properly** — what must still be unresolved when the base takes over,
   and why the base cannot manufacture it. This is the thing all six share and none of them says.
2. **Per entry, one specific line** — what this group spends, and what its target shape needs left
   unspent. A diagnosis, not a description.
3. **Fix what is verifiably wrong** — the per-script target assignments, the self-contradicting
   script list, the one wrong target, and the entries whose named fault does not discriminate.

Everything needed for all three now exists: the winner relationship baselines
(`model/sweep/rel_*.md`), the six fault diagnoses (`model/sweep/fault_*.md`), and the shape summary
(`model/sweep/_shape_summary.md`).

**Not yet studied: the other 23 signatures.** Six were read. The root cause is structural and applies
to all of them, but the specific corrections are known only for the six.
