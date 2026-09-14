# What goes where — the rebuild plan for the failure content

**2026-09-14.** Written after two measured passes over all 28 failure entries:
`sweep/KEEPTEST_RESULT.md` (what to remove) and `sweep/GAPTEST_RESULT.md` (what is missing).
This document says **what gets added, to which file, in which section, and on what evidence.**

Nothing here is compressed. Every item below already exists at full prose depth with beat citations
in one of the 37 working files (`sweep/keep_*.md`, `sweep/gap_*.md`, `sweep/fault_*.md`,
`sweep/ruletest_*.md`). The rebuild is a move, not a rewrite.

---

## 1. Where it goes

**Destination: the 14 shape files, `beat_evaluator/model/sweep/rel_<SHAPE>.md`, section 8 —
"WHAT BREAKS THIS SHAPE".** That section already exists in 13 of the 14 files (`rel_FITP-V1.md` has
none and needs one created).

**`failure_signatures.md` is retired as a knowledge file** — kept in the repo as history, not
uploaded, not read by the tool.

**Why the shape files and not a rebuilt failure file.** The old file's organising axis was "which
failure does this look like". That axis was wrong in about 16 of 21 entries: five ROF entries defaulted
to the oracle shape on scripts whose leads share a room, most FITP entries named a base merge point
instead of a shape, one graded against an invented ideal, one prescribed a beat that exists in no
winner. A finding filed under a shape cannot point at the wrong shape. The problem is removed by the
filing, not patched.

---

## 2. The shape of each section 8

Three parts, in this order. The order is the point: strongest evidence first, and the guard rail last
so it is read.

### 8A — Broken by more than one distinct Q1 concept
Act on these. Each carries: what the arrangement requires · what the losers do instead · the deciding
beats · **how many distinct concepts** (not scripts — a near-verbatim twin pair counts once).

### 8B — Broken by one concept
Provisional. Each **names its script** so a writer can go and read it. No confidence label — the
naming is the disclosure. Per the standing amendment of 2026-08-30: describe at full depth, never
promise performance.

### 8C — NOT a fault: what the winners do too
**This part is new and it is the most important thing in the rebuild.** It records, per shape, the
things the old file called faults that the winners of that shape actually do — and the scripts that are
relationally sound and must not be rebuilt. Without it the same errors return the first time someone
reads an arc and recognises a pattern.

184 dropped faults and 3 sound scripts feed this part.

---

## 3. Per shape — what is added

### `rel_ROF-A.md` · myth-birth / pre-answered prayer · 4 losers
**Losers:** RCPI3621 · RCPI3454 · RCPI6608 (beats 1–10 only) · RCPI2201 (opening only)
**Sources:** `gap_ROF-A_ROF-C.md` · `gap_ROF-altitude_collapse_a.md` · `gap_ROF-power_destroyed_D.md` · `gap_ROF-damon_pov_lockout.md` · `keep_ROF-self_cancellation.md`

- **8A** — the horizontal relationships this shape exists to withhold get played on stage. 9 gaps from
  RCPI2201 alone; recurs in RCPI3621 (all harm given to one named man) and RCPI6608.
- **8A** — **the petition is missing.** RCPI6608's load-bearing absence: this shape is a prayer answered
  before it is spoken, and the arc never has Talia ask.
- **8B** — RCPI3621 spends the final-beat reveal in the middle.
- **8C** — **two scripts here are not one arc failing but two shapes spliced.** RCPI2201 runs a
  near-verbatim ROF-A opening for 9 beats then grafts an entire ROF-C body on; RCPI6608 aims at ROF-A
  for 10 beats then merges into a compulsion arc. Both halves are competently built. **Diagnose the
  splice, not the beats.** This is a category the old file had no way to express.

### `rel_ROF-B.md` · PS-ellipsis · 0 losers
**Nothing to add.** Record explicitly that no losing script in the corpus aims at this shape, so it has
no failure evidence. (Also carries the separate open item that ROF-B has 2 wrong moves where its peers
have 6 — a winner-side gap, not a failure-side one.)

### `rel_ROF-C.md` · bond detonates inside the rival's claim · 5 losers
**Losers:** RCPI5954 · RCPI1865 · RCPI6239 · RCPI2130 · RCPI5985
**Sources:** `gap_ROF-A_ROF-C.md` · `gap_ROF-altitude_collapse_a.md` · `gap_ROF-altitude_collapse_b.md`

- **8A** — **the rival never lands the act before the door** (3 losers). The shape needs the door opened
  on the claim being made.
- **8A** — **the bond fires outside her claim** (2 losers) — separated from the staging it must detonate
  inside.
- **8A** — **no live menace at the handover** (3 losers).
- **8A** — **the rival is given interiority and a pity seat** (2 losers).
- **8B** — RCPI5954 opens on the two leads in physical contact; no ROF-C winner opens on Damon at all.
- **8B** — RCPI5954 reverses the harm leg into a rescue Talia performs *for* the rival, and never builds
  the promised match.
- **8B** — RCPI1865 grants Talia a protector, a blood bond and the Luna title, then deletes all three
  with amnesia.
- **8C** — nothing dropped here yet; RCPI5954's own entry is mis-filed (it evidences a different fault)
  and that should be recorded so the script is not read through it.

### `rel_ROF-D.md` · accumulated origin + forced errand · 6 losers
**Losers:** RCPI3324 · RCPI6414 · RCPI6783 · RCPI6126 · RCPI3487 · RCPI6295
**Sources:** `gap_ROF-D.md` · `gap_ROF-power_destroyed_D.md` · `keep_ROF-grief_accumulation.md` · `keep_ROF-initiative_self_trap.md` · `keep_ROF-avoidance_posture_lock.md` · `keep_ROF-antagonist_arc_dominance.md`

- **8A — the strongest finding in the corpus, 6 of 6 losers, named by no entry.**
  **Duration or a physical event substituted for the ladder that shrinks what Talia wants.** She ends up
  wanting one thing because weeks passed, not because the Q1 narrowed her. Deciding beats: RCPI3487 b9
  orb ritual + b11–13 age-stamped montage; RCPI6295 b14 beheading + b17 "days blur" + b22 time jump;
  plus the four in `gap_ROF-D.md`.
- **8A** — **the tiers fuse into a single antagonist** (3 losers). This is why the old entries could only
  count the rival's airtime.
- **8A** — **the token / promise structure is broken** so the errand has no debt to pay (4 losers:
  2 with no token and no promise; RCPI3487's orb never returns after b10; RCPI6295 runs two objects and
  inverts the ring into frame-up evidence).
- **8A** — **the withheld mate answer is opened inside the Q1** (2 losers).
- **8B** — the tiers' instruments swapped, Edward taking the whip (2 losers).
- **8C — DROP and record: the same-level errand-giver gap does not generalise.** It holds in 2 of the
  first 4 losers and is **disconfirmed** by RCPI3487 and RCPI6295, which both run that errand verbatim
  (b19 / b24).
- **8C — the "fear of the room" inversion, found twice.** The shape requires *fear of the room, not hope
  about the man* at the door. `initiative_self_trap` blames RCPI6414's b19 "What if he's inside?" for
  exactly that; `power_destroyed` demands a PULL at the door. Both are inversions of the shape's own
  rule, and the losers obeying it were marked wrong.
- **8C — RCPI6414 breaks 1 of 30 points.** Relationally sound. Do not rebuild.

### `rel_ROF-E.md` · dual-POV oracle / severed bond · 6 losers
**Losers:** RCPI3567 · RCPI3544 · RCPI3409 · RCPI3191 (**one concept** — near-verbatim shared prologue) · RCPI3543 · RCPI6163
**Sources:** `gap_ROF-power_destroyed_E.md` · `gap_ROF-altitude_collapse_a.md`

- **8A** — **the severance is played as a scene instead of delivered as narration.** Four gaps collapse
  into this one fault. Sub-parts: the couple speaks inside the severing (4/4); the rival is made the
  destroyer and her claim heard by Damon (2); the destroyer is alive in the present holding the
  listener's join (1); Talia regains the prologue as visions at the cut (2 — and this **contradicts the
  entry's own "stronger recovery" fix**).
- **8A** — **Cassandra owes Talia protection and fails her to her face** (4/4).
- **8B** — RCPI6163 lets Damon privately assign the bond to Marcy by name (b16), because an object rather
  than a party holds both ends.
- **8B** — RCPI6163's Talia stops receiving anything after b8 and ritually refuses the lift at b24.
- **8B** — RCPI3543 has the narrator answer the listener's question at b8.
- **8C — 18 of 37 points are not broken by any loser.** These four get the arrangement substantially
  right and fail on *when*. Record that plainly.
- **8C** — **two candidate gaps were killed by reading the winners:** both winners do stage the leads
  together, and RCPI3328 also hands over on the lift and throws Talia from the tower. Keep this so
  nobody re-raises them.
- **8C** — the never-meet rule **genuinely holds** for RCPI3543 and RCPI6163; it was the five *other*
  entries that invoked this shape wrongly.

### `rel_ROF-F.md` · Damon-compulsion / dream-scent · 10 losers — the largest group
**Losers:** RCPI1956 · RCPI3562 · RCPI6240 · RCPI6891 · RCPI5988 · RCPI3223 · RCPI6373 · RCPI6087 · RCPI6630 · RCPI6786
**Sources:** `gap_ROF-F.md` · `gap_ROF-damon_pov_lockout.md` · `gap_ROF-altitude_collapse_b.md` · `keep_ROF-structural_constraint_early.md` · `keep_ROF-self_cancellation.md` · `keep_ROF-power_test_failure.md`

- **8A** — **the rival staged as a *winning* romantic rival at the handover** (4 of 6).
- **8A** — **the Q1 ends with the rival stripped and struck**, discharging the threat the base needs
  armed (3 of 4 in the other group). Note for the write-up: this and the item above are the two opposite
  ways the rival's handover state goes wrong — state them as one axis.
- **8A** — **the compulsion must reach the handover live, unspent and unnamed** — broken by all three
  ROF-F losers of `structural_constraint_early` (carried from `RULETEST_RESULT.md`, 2026-09-13).
- **8B** — the bond announced verbally rather than bodily (RCPI6786).
- **8B** — the bond renounced at b13–14, before a handover that never enters the household (RCPI6786).
- **8B** — RCPI3562's leg (a) is absent until b23.
- **8C — the file's POV diagnosis is a measurement error, and it runs backwards.** Losers run 93–100%
  Damon-interior beats; ROF-F winner RCPI6370 runs 94%. RCPI6608, at 50% Damon / 23% Talia, carries the
  cluster's **worst** CPI. Record the numbers.
- **8C** — **RCPI6087 b14 is not a fault.** `rel_ROF-F.md` §8 permits Marcy's interiority at exactly that
  beat. A claim that it was a fault was raised and withdrawn on 2026-09-13; keep the withdrawal visible.
- **8C** — **12 of 15 named faults in `structural_constraint_early` drop**, including the two cuts it
  recommends (the third-party knower, Damon's pre-merge POV) which ROF-F winners install on purpose.
- **8C** — `power_test_failure` grades against an invented "crucible-sacrifice" ideal in no winner, and
  asserts RCPI3223's Talia "cannot generate recognition from her side" when her table says she
  recognises him.

### `rel_ROF-G.md` · stolen heirloom carries the third leg · 0 losers
**Nothing to add.** Record that no loser aims here. One relevant item belongs in **8C** of ROF-A/ROF-D
instead: ROF-G winner RCPI2470 ends its Q1 masking her scent and hiding behind a curtain from the
arriving Alpha — which is why `avoidance_posture_lock`'s headline fault drops.

### `rel_FITP-T1.md` · dream establishes the pull before the meeting · 2 losers
**Losers:** RCPI2600 · RCPI3381 (from b16 only — it changes shape mid-arc)
**Sources:** `gap_FITP-altitude_collapse.md`

- **8A** — **the arc changes shape mid-way and the two shapes want opposite things from Damon.** RCPI3381
  runs T2 for b1–12 and T1 from b16. This is the second splice case; write it the same way as ROF-A's.
- **8B** — Damon's side absent with no substitute (RCPI2600, with FITP-V2 as the only comparison).
- **8C** — record that T1's winners open on identical no-power-signal victimhood, which is why
  `pure_victimhood_opening`'s defining fault does not discriminate.

### `rel_FITP-T2.md` · sacred object / transformation · 12 losers — the largest group in the corpus
**Losers:** RCPI5345 · RCPI5363 · RCPI3777 · RCPI3978 · RCPI4643 · RCPI5605 · RCPI5782 · RCPI5650 · RCPI5430 · RCPI3449 · RCPI3381 (b1–12) · RCPI3496
**Sources:** `gap_FITP-T2a.md` · `gap_FITP-T2b.md` · `gap_FITP-altitude_collapse.md` · `gap_FITP-pure_victimhood_opening.md` · 6 `keep_*.md` files

- **8A — 6 distinct concepts.** **The sacred thing never publicly refuses the ranked person.** The moment
  the shape ranks Talia above the rival without anyone saying so, omitted by every loser. Counted as
  concepts: RCPI3449/RCPI3381 are a near-verbatim twin pair and count once.
- **8A — 4 of 4.** **All three triangle legs closed inside the Q1**, where every winner carries exactly
  two and leaves one open. **Bounded:** does *not* extend to the FITP-altitude_collapse pair, which
  **under**-run the triangle instead — leg (a) absent from every beat of both. State both directions.
- **8A — 4 of 5.** **The Alpha's violence missing or reassigned**, so the mark has no beating behind it.
- **8A — 4 of 5.** **The betrothal settled inside the Q1**, promoting the rival from having access to
  Talia to holding an office.
- **8A** — **the listener's secret spoken aloud by a character** (4 losers, plus 2 more in the
  altitude_collapse pair: the secret given to the parties T2 keeps ignorant).
- **8A** — **the two sources of harm merge**, so the beating and the blinding stop producing the mark and
  the power separately. Includes the power firing at Edward (RCPI5363) and lethally at outsiders
  (RCPI3777/3978).
- **8A** — **the cruelty acquires a followable reason** via rival/mob sentencing and an upgraded charge.
- **8B** — Talia handed the bond as information (RCPI3381 concept).
- **8B** — the withheld leg carried by a loving peer instead of an impersonal thing that outranks the
  rival (RCPI3496).
- **8B** — the staircase missing above tread 2 (RCPI3496).
- **8B** — Sylvie named, given a mission and shown working for six weeks inside the Q1 (RCPI5650).
- **8C — the largest block of dropped faults in the corpus.** All of these are T2 winner behaviour:
  the gratitude prayer to the Moon Goddess (2 of 3 winners, same beat position) · the return to servant
  routine (**§7 pt 1 requires it**; independently disconfirmed twice) · the near-death float (2 of 3
  winners, same position) · the multi-event staircase (`thread_overload` lost all 14 faults; RCPI4643 b35
  matches winner RCPI3963 b15 almost exactly) · grief saturating the midpoint cruelty peak · passive
  absorption at the break · power signals arriving only after the break.
- **8C** — **three entries actively protect a break.** `PS_primary`: *"do not reorder, replace, or cut any
  Q1 beat"* over an arc running one leg with the rival absent from every beat. `servant_montage`: *"sound
  through beat 26"* across 26 beats containing no Alpha and granting the mate-request at b12.
  `thread_overload` prescribes the rival's near-lethal violence as the correct structural move.
- **8C** — `servant_montage`'s fix says cut at beat 26; the beat it protects already happened at b18.

### `rel_FITP-T3.md` · rigged contest, third leg routed through the dish · 2 losers
**Losers:** RCPI4982 · RCPI5344
**Sources:** `gap_FITP-T3.md` · `keep_FITP-altitude_collapse_defeat_after_peak.md` · `keep_FITP-midpoint_antagonist_interruption.md`

- **8A** — **neither loser ever stages the false result** — no contest, no public award, Talia never told
  she lost. Four gaps collapse into this one missing engine.
- **8B** — the third leg drawn **directly**: RCPI4982 b9, Damon seizes Talia's wrist and roars "Mate!"
  off her own sweat, after she has been in the chamber with him since b5 and served him at b8. The shape
  routes that leg entirely through an object.
- **8B** — RCPI5344 brings the messenger in at b12 with the chains loosening — too early and materially
  helpful.
- **8C** — **T3's winners run 6–7 post-peak defeat beats including unconsciousness and a death-relief
  beat.** This is why `defeat_after_peak` lost all 11 of its faults.
- **8C** — **the rival's midpoint punishment sequence is this shape's engine**, which is why
  `midpoint_antagonist_interruption` lost 13 of 16.
- **8C — two entries read the same beat backwards.** `defeat_after_peak` quotes RCPI4982 b9 as the arc's
  **best moment**. `midpoint_antagonist_interruption` reads RCPI5344 b12 as arriving too **late** when it
  arrives too early. Record both, with the beats.

### `rel_FITP-T4.md` · parallel convergence / prophecy · 3 losers
**Losers:** RCPI4162 · RCPI4057 · RCPI4042
**Sources:** `gap_FITP-T4.md` · `gap_FITP-pure_victimhood_opening.md` · `keep_FITP-antagonist_pov_dominance.md` · `keep_FITP-flashback_altitude_collapse.md`

- **8A — 2 of 2.** **The household's own violence deleted and imported from outside** — a poisoned
  visiting pack, the rival's hired rogues.
- **8B** — the Q1's closing pair confirms the bond inside Damon's head, which no T4 winner does
  (RCPI4162).
- **8B** — the binding held as Damon's own assumption; Damon handed Edward's identity and method; her
  turn completed rather than cut (RCPI4042).
- **8C — DROP and record: the upward-strike reprice is NOT a general gap.** RCPI4042 pays it exactly.
  It holds for RCPI4162/RCPI4057 only.
- **8C — the POV-share fault is a measurement error.** Loser at **55%** non-Talia-led beats against a
  winner band of **53–59%**. Only the antagonist's own slice (32% vs a 20% ceiling) is outside. The fault
  is real but the entry names the wrong quantity — write the corrected version, not the original.
- **8C** — the despair-ordering rule: RCPI3496 gets it right and its entry claims it gets wrong.
- **8C** — RCPI4042's relationships are correct for its target shape for **26 of 30 beats.**

### `rel_FITP-T5.md` · the third leg built to fail; the system is the antagonist · 2 losers
**Losers:** RCPI5443 · RCPI4027
**Sources:** `gap_FITP-T5.md` · `keep_FITP-power_destroyed.md` · `keep_FITP-altitude_collapse_defeat_after_peak.md`

- **8A — 2 of 2, and 0 points covered by either entry.** **The third leg completes.** RCPI5443: a
  sustained wrist-hold she reads and keeps. RCPI4027: a mutual approach plus a spoken "Damon?".
- **8A — 2 of 2.** **The procedural injustice replaced with an authored one** — the system antagonist
  personalised.
- **8A — 2 of 2.** **Daily harm sourced from Talia's own level.**
- **8B** — Damon rescues her at the final beat (RCPI4027).
- **8B** — the Q1 *explains* the power rather than withholding it (RCPI4027).
- **8C** — **destroying a power signal on screen is this shape's own engine** — recognition, then
  confiscation, then punishment. This is why `FITP — power_destroyed` lost 10 of 13.
- **8C** — **RCPI5443's entry prescribes preserving the completed contact as the arc's peak**, and two of
  `FITP power_destroyed`'s fixes invert the winner rules. Record as protected breaks.
- **8C** — "verdict", "rank", "peer", "spared", "rescue" appear **zero** times across both entries.

### `rel_FITP-V1.md` · 1 winner, provisional · 0 losers
**Create a section 8** (it has none). Record: no loser aims here; RCPI2602 was tested against it as the
nearest material comparison and fits no shape cleanly. Carry the provisional warning that the shape
rests on one script.

### `rel_FITP-V2.md` · 1 winner, provisional · 0 losers
**Nothing to add** beyond recording that it served only as a comparison baseline for RCPI2600.

---

## 4. A new file for what belongs to no shape

**`beat_evaluator/model/sweep/rel_UNPLACED.md`** — or a section in `_shape_summary.md`. Five scripts,
and the distinction matters because no document currently records it:

| script | what it is |
|---|---|
| **RCPI1937** | fits no shape. **Speaks the bond aloud and marks it on the page — 0 of 33 ROF winners do this.** Confirmed and measured twice. Its entry never names it. **This is the strongest single finding in the corpus and it is corpus-wide, not shape-specific** — it belongs in every ROF shape's 8A or in a shared ROF preamble. |
| **RCPI3259** | fits no shape. Its entry requires a post-peak "volitional commitment beat" that exists in **no FITP winner** and is contradicted by four. |
| **RCPI2602** | fits no shape cleanly; nearest material comparison FITP-V1. All 12 violence-quantity faults drop — winners run as much. |
| **RCPI5311** | **breaks nothing.** Not incoherent — a shape cut off before its engine starts. Do not rebuild. |
| **RCPI6372** | q1 2.5%. Contributes zero testable evidence. Exclude from every tally. |

---

## 5. Corrections to make in the same pass

These are not findings to file; they are faults in our own data.

| | what | where |
|---|---|---|
| 1 | **RCPI3381 b14's emotion column describes Talia while the beat is about Marcy** | `data/beat_tables/RCPI3381.json` |
| 2 | **`ROF — power_destroyed`'s roster and evidence disagree** — RCPI3544 named 4× and never evidenced; RCPI3191 evidenced in full and named nowhere. Both are real ROF losers. Resolution: RCPI3191 is a member left off the roster | roster, on the way out |
| 3 | **Three fabricated quotes** — "Mine" and "WHERE IS MY MATE?!" attributed to RCPI4057 (neither in its 26 beats; the second is a line from this project's own cliffhanger examples); a "Get up. Now. / two pack guards" quote absent from RCPI2130's table | nothing carries forward |
| 4 | **An entry paragraph written from the wrong script's beat table** — the `RCPI3543` paragraph's dream-at-b10–11 and 'suffering' quote are **RCPI3621's, verbatim** | nothing carries forward |
| 5 | **Two misattributed character actions** — a fix naming "Anna's errand assignment" for a script Anna is not in; the towel order given to Anna when the Omegas give it | nothing carries forward |
| 6 | **Two CPIs disagree with source** — RCPI1865 ($9.15 recorded vs $11.12) and RCPI3543 ($9.54 vs $7.33). This undermines the recovery-window correlation at line 492 | verify against source before reusing either figure |
| 7 | **A script analysed as a 10-beat arc** whose table has 24 beats at q1 64.1% (RCPI5985) | nothing carries forward |
| 8 | **`fault_ROF-altitude_collapse.md` and `ruletest_ROF-altitude_collapse.md` analysed the wrong scripts**, two of them winners. Correction headers prepended 2026-09-14. **90 of the 580 rules in `RULETEST_RESULT.md` must not be read as a result about that entry** | done; `RULETEST_RESULT.md` still needs its total annotated |
| 9 | **RCPI2157 and RCPI3411 are winners** that were analysed as losing arcs. They are 2 of the 3 unplaced winners. They need placing as winners | `sweep/`, unresolved |
| 10 | **The contents page lists 26 entries; the file holds 28** — `ROF — pure_victimhood` and `ROF — comfort_irony` are missing from it. Both are theoretical, with no confirming script | resolved by retirement |
| 11 | **CANON FLAG, unresolved** — RCPI1865 b15–b16: a blood bond, then Talia claimed as Luna before a kneeling Caden. Sits against the Caden/Maya rule. **Needs a script-text read, not a beat-table read** | raise, do not silently fix |

---

## 6. What is retired, and what survives as history

**Retired from the knowledge base:** `failure_signatures.md` (989 KB) and the 28 entries in it. The
upload drops from seven files to six.

**Dropped outright, not moved:** the ~184 named faults that winners also do, and the two theoretical
entries that never had a confirming script.

**Kept in the repo as history, not uploaded:** `failure_signatures.md`, the 6 `fault_*.md`, the 6
`ruletest_*.md`, the 21 `keep_*.md`, the 16 `gap_*.md`. These are the evidence trail. Every claim in a
rebuilt section 8 must cite one of them.

**The two seed sections** inside `failure_signatures.md` — the wrong-arrival types per merge point and
the 5 PS failure signatures — are **not covered by either pass.** They were never tested against
winners. Decide separately: test them the same way, or move them untested into `base_anchors.md` and
`ps_q1_mapping.md`. **Do not fold them into section 8 on the assumption that they are sound.**

---

## 7. What this pass does not cover

- **The PS layer.** 6 of `PS_primary`'s 12 faults, and 1 of `violence_saturation`'s, are about the
  promotional spot, not the arc. They cannot be tested against Q1 winner rules. `PS_primary`'s entire
  diagnosis rests on a PS our own record lists as *"PS 9 not found in document"*.
- **`ROF-B`, `ROF-G`, `FITP-V1`, `FITP-V2`** have no losers, so they gain no failure evidence from this
  work — only the record that they have none.
- **The boundary audit** — recorded `q1_pct` is late on at least four scripts. Set aside 2026-09-13, not
  reopened.
