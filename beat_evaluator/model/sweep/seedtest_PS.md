# Seed test — the five PS failure signatures

**Material tested:** `beat_evaluator/model/failure_signatures.md` lines 4000–4296 — the five PS failure
signatures (RW4, RW5, FW1, FW3, FW5).

**Baseline used:** the winning PS texts. Sources, in order actually used:
1. `beat_evaluator/data/5b4_{rof,fitp}_{RW,FW}N_input.json` — the per-cluster agent inputs that PRODUCED
   these five entries. Each carries every member script with a `winner`/`loser` label, its CPI, and its PS
   move-by-move with verbatim text. This is the same corpus the entries were written from, so a winner
   found here cannot be dismissed as out-of-scope.
2. `beat_evaluator/data/ps_extractions/*.json` (114 scripts) — used to re-verify every winner quote below.
3. `beat_evaluator/tool/restore_2026_08_13/ps_q1_mapping.md` — the live KB's five PS rules (no PS texts in it).

**Provenance — column AN vs AO.** Checked, and clean. `beat_evaluator/workflows/ps_extraction_workflow.js:21`
states `ps_number MUST come from column AN of the master CSV (not from column AO …)`, and line 30 enforces
it. Each extraction record carries `ps_number` + `ps_verbatim` read from the script document at that number.
Every winner quote below was cross-checked against its `ps_extractions/<CODE>.json` record and matched. **No
text below is derived from column AO.** Nothing was UNTESTABLE: the winner PS baseline was reachable for all
five signatures.

**One instrument finding to read first.** The file's own header says: *"Only clusters where loser PSes have
systematic PS-level failures (ps_structurally_sound=false) receive an entry."* Only THREE of the twelve
clusters are marked `false` in the source data: RW5, FW3, FW5. **RW4 and FW1 are both marked
`ps_structurally_sound: true` with `failure_rule_violated: ""`** — yet both have a full PS failure signature
written. The same header then lists the clusters with no signature "because sound=true" and omits RW4 and
FW1 from that list. So two of the five entries exist against the file's own gate, and the header is
internally inconsistent with the data underneath it.

---

## 1. RW4 — Vindication Pre-Declared Reversal → **DOES NOT HOLD**

**What the seed claims.** A PS that delivers the reversal, the mate recognition, or the transformation as a
confirmed event inside the setup half leaves the listener in "confirmed anticipation rather than directed
urgency", with "nothing to watch for" at Q1 entry.

**Winners in the same cluster that do exactly this:**

- **RCPI3676 — CPI $4.58 — the best-performing PS in the cluster.** Final move (M3): *"Little did she know
  that her powers would awaken soon and the most dangerous Alpha would choose her as his mate."* Both
  pre-declarations the seed forbids — the power awakening and the mate designation — land in the last line.
- **RCPI2064 — CPI $4.94.** M3: *"And that I have the power to instill fear in Alphas."* (hidden power as
  confirmed fact) and M4: *"My name is Talia, and this is the story of how I went from a lowly slave to the
  Alpha's Bride."* The whole destination is named — she becomes the Alpha's Bride — in the final move.
- **RCPI6176 — CPI $5.73.** M4: *"when the most feared Alpha in the realm arrived…. his wolf caught a scent
  it had never encountered before."* M6: *"the girl they said no Alpha would ever want… Is about to find out
  exactly what it feels like to be chosen."* The project's own extraction records M6's question field as
  *"Closes: Will anyone choose Talia? (answered — fate already has)"* — a winner PS closing its own central
  question, in writing, in our own record.
- **RCPI3411 — CPI $4.82.** Extraction records M5 as *"Closes: Why was her wolf stolen? (Confirmed …)"*.

**The seed's strongest single sentence is falsified outright.** On RCPI2201 it says: *"the world burning is a
more specific declaration of vindication than any winner PS delivers."* The winner **RCPI1626 (RW1, CPI
$5.61)** has as its FINAL move: *"One day, her fated mate would come, and the world would pay for leaving her
alive."* The faulted loser line (RCPI2201 M4) is *"One day, my Alpha mate would come. And when he did, the
world would burn for leaving me alive."* Near-verbatim, same position, same content — winner $5.61, loser
$10.42. The claim that no winner delivers this was never checked.

**Evidence strength:** 4 distinct Q1 concepts contradict the seed (3676 school-humiliation · 2064
promise-to-dying-mother · 6176 flower-crown/pig · 1626 abandoned-beneath-the-Harvest-Moon). RCPI3676 and
FW3's RCPI4093 are the same concept and count once. Not provisional.

**Carry forward:** dropped as written.

---

## 2. RW5 — Alpha Seeking Pre-Contact → **DOES NOT HOLD**

**What the seed claims.** Revealing Damon's desire, obsession, or claim of Talia inside the PS closes the
central gap; the listener exits "already-knowing rather than watching-for", and the ROF merge is
"semantically evacuated". Its named early-warning signal is retrospective framing — the word *"already"*.

**Winners in the same cluster that do exactly this:**

- **RCPI3294 — CPI $4.86.** M2: *"But tonight, the most dangerous Alpha in the realm is coming to claim me."*
  M5 (final): *"Because he had my scent. The Alpha sensed my heat… and nothing would stop him from finding
  me."* Damon's pursuit is confirmed fact in move 2 of five and restated as the closing line. The extraction
  records M5 as *"Closes: Will anyone choose or want Talia? (Answered—yes, the Alpha will find her.)"*
- **RCPI3298 — CPI $4.42 — the cheapest PS in the cluster.** M5 (final): *"She kept that secret safe… until
  the day her fated mate, the most powerful Alpha in the realm, came for her."* Extraction: *"Closes: Will
  she ever escape? — The answer is yes, and he is already coming."*
- **RCPI7000 — CPI $4.58.** M1: *"Talia visited Alpha Damon every night in his dreams."* M2: *"Her copper
  hair and freesia scent felt more real than anything in his waking life."* M6: *"But she couldn't stop
  Talia's scent from reaching Alpha Damon…"* Damon's fixation is the PS's OPENING premise, not a late
  over-delivery. Compare the faulted loser RCPI6783 M4: *"But the moment Alpha Damon caught her scent on the
  wind... Everything changed. He wanted her."* Same mechanism, $4.58 against $10.13.
- **The early-warning signal appears verbatim in a winner.** RCPI5510 (FW3 winner, CPI $5.87) M4: *"And the
  Alpha she was meant to marry… **Has already caught Talia's scent.**"* That is the exact retrospective
  *"already"* the seed says announces the failure from the first sentence.

**Evidence strength:** 4 distinct Q1 concepts (3294 heat-omega · 3298 attic-hunt/bloodline · 7000
dream-visitation · 5510 diadem). RCPI3213 and RCPI3313 are verbatim twins of the Seer opening and count once;
RCPI4272 is a variant of that same Seer concept and is not counted separately. Not provisional.

**Carry forward:** dropped as written.

---

## 3. FW1 — Untameable Alpha Fate-Bound → **HOLDS BUT MIS-STATED**

**What the seed claims.** Two things, and they have to be separated because they do not share a verdict.
(a) The PS "opens from a position above Damon's experience rather than inside it", making the listener a
detached receiver of a character summary — RCPI4042's *"There once lived a selfish and spoiled young Alpha"*.
(b) RCPI5430 fails by revealing the core fate-bond in its second sentence.

**(a) holds, but not for the reason given.** The fairy-tale / received-story frame is genuinely absent from
all nine winners in this cluster — that much survives. But the named mechanism, *outside-frame / above the
experience*, is wrong, and the seed refutes itself: its own prescribed fix quotes a winner's line. Every
winner opens in exactly the third-person, summarising, outside-Damon register the seed forbids:

- RCPI3793 ($3.94) / RCPI3961 ($5.27) / RCPI3962 ($4.68) — identical M1: *"All the she-wolves fell for him…
  but the fiercest Alpha, Damon, defied them all."*
- RCPI3964 ($4.48) / RCPI4080 ($4.88) — identical M1: *"Alpha Damon rejected all the hordes of she-wolves
  throwing themselves at him, begging him to their beds."* M2: *"He was never even tempted. He was too
  powerful, too vicious, too untameable for love."*

Both are descriptions of Damon from a narrator's distance. Neither drops the listener inside a scene or a
sensation. POV altitude is not what separates them from *"There once lived."*

**Corrected statement:** the fault is the opening line's **register**, not its altitude — *"There once lived"*
files the story as a told tale already concluded, whereas *"All the she-wolves fell for him…"* states a
standing condition of the world that is still running. A writer may describe Damon from outside; what he may
not do is date-stamp the story as finished before it starts.

**(b) does not hold, and must be deleted.** RCPI5430 is faulted for revealing the fate-bond in its second
sentence. The three top winners do the same thing in move 2 of three: *"until fate placed a slave girl before
him… as his fated mate"* — bond named, both parties fixed, position 2 of 3. RCPI3964 and RCPI4080 go further
and make the designation their FINAL line: *"A lowly, wolfless, powerless slave girl. Alpha Damon's fated
mate."* The timing of the fate-bond reveal is not a fault in this cluster.

**Evidence strength:** 2 distinct Q1 concepts on the winner side (3793/3961/3962 = one; 3964/4080 = one), so
the corrected register rule is **provisional** — it rests on two concepts, and it is a negative claim
(absence of the fairy-tale frame) which two concepts cannot carry far. Cluster is also marked
`ps_structurally_sound: true`, with only 2 losers against 9 winners.

**Depth check (does it survive as something a writer can act on?)** Only the corrected half. As written the
entry tells a writer to "drop inside rather than outside" and then shows him an outside line as the model —
he cannot act on that without guessing which of the two contradictory instructions is meant.

**Carry forward:** carried forward corrected — register rule only, marked provisional; the fate-bond-timing
half dropped.

---

## 4. FW3 — Cosmic Selection Dramatic Irony → **DOES NOT HOLD**

**What the seed claims.** Delivering the cosmic selection — divine endorsement, the wolf's irrevocable
choice, the goddess's promise, the serpent's designation — as completed fact inside the PS leaves the
listener in "settled, forward-anticipating certainty" waiting for a promised delivery.

**Winners in the same cluster that do exactly this:**

- **RCPI5438 — CPI $5.63.** Final move: *"The realm's fiercest Alpha. Damon. My fated mate. I just had to
  survive the viper first."* Name, rank, and cosmic status delivered in appositional fragments — the same
  four-part cascade the FW5 seed calls the clearest gap-closure in the corpus.
- **RCPI4093 — CPI $5.96 — the most expensive winner here and still under half the cluster's loser CPIs.**
  Final move: *"Little did she know that her powers would awaken soon and the most dangerous Alpha would
  choose her as his mate."*
- **RCPI4013 — CPI $5.74.** M3: *"Yet the Mirror awakened for her."* M4: *"Destiny doesn't bow to pack laws.
  Fate chooses who it will."* Our own extraction records the closing question as *"Closes: Whether the
  mirror's awakening was a mistake — it was not, it was fate."*
- **RCPI5510 — CPI $5.87.** M4: *"And the Alpha she was meant to marry… Has already caught Talia's scent."*
- **RCPI4272 — CPI $4.86.** M3: the Seer tells Damon outright *"if she does not accept you as her mate, the
  Blood Moon will rise, and the wolf world will fall"* — the designation is stated by the cosmic authority.

**What actually separates winner from loser here, if anything does.** Every winner's closing line leaves
something un-arrived, un-met, or un-survived AFTER the confirmation: RCPI5438's *"I just had to survive the
viper first"*; RCPI6176's *"Is about to find out exactly what it feels like to be chosen."* The faulted
losers end ON the confirmation: *"Proof that the Wolf King was coming to claim me"* (RCPI3381, RCPI3449) and
*"She promised that my mate is coming… I'm just waiting for him"* (RCPI3862). So the live variable is what
the **last line** puts in front of the listener, not whether the selection was confirmed anywhere in the PS.
That is a different rule from the one the seed states, and it is the one that should replace it.

**Two filing errors found while checking.** The same PS text is diagnosed as a loser under two different
names in two different bases: *"She's out there. His mate. And he'll cross any border to claim her."* is
RCPI5345 in FW3 ($9.67) and RCPI3562 in RW5 ($7.61); *"And he could unlock it all"* is RCPI3399 in FW3
($9.48) and RCPI3487 in RW4 ($12.37). One mechanism, four entries, two bases.

**Evidence strength:** 5 distinct Q1 concepts contradict the seed (mirror-summons · school-humiliation ·
seer-warning · silver-serpent · diadem-rejection). Not provisional.

**Carry forward:** dropped as written; replaced by the last-line rule above, which needs its own test.

---

## 5. FW5 — Distinctive or Aberrant Exit States → **DOES NOT HOLD**

**What the seed claims.** The central FITP question (who is the mate? when does recognition occur?) is
answered inside the setup half, leaving Q1 nothing to discover — RCPI3259's *"my true mate. Alpha Damon. The
most powerful Alpha. My fated mate."*

**Winners in the same cluster that do exactly this:**

- **RCPI4907 — CPI $4.93.** Final move: *"So imagine his shock when he was served a dish that made his inner
  wolf howl - \"Mate!\""* **The mate recognition fires inside the PS, in a winner.** This is the same event
  the RW4 seed treats as disqualifying base misalignment for loser RCPI6414 (*"his wolf howled, 'mate'"*,
  $10.29) and that the live KB's gap rule names outright as a violation — *"The mate recognition (Alpha's
  wolf responding to Talia)"*. Winner $4.93 against loser $10.29, same mechanism.
- **RCPI4397 — CPI $5.88.** M4–M5: *"Until a runt omega servant stole his heart through the one weakness he
  had left. / His stomach."* The heart-capture is stated as accomplished. Extraction records M5 as
  *"Closes: [What is his weakness?]"*

**Corrected statement, and what it costs.** The one thing that does separate them is which leg is withheld,
not whether the recognition fires. In RCPI4907 the wolf recognises but **the identity is withheld** — the
extraction's open question is *"Who is his fated mate?"* In loser RCPI3259 the recognition and the full
identity land in the same move, from Talia's side, with nothing left unnamed. In loser RCPI6414 the same:
*"his wolf howled, 'mate'"* followed by *"beneath the omega everyone despised was the Luna chosen for him"*.
So: **the recognition event may fire inside the PS; the identity of who was recognised may not.** This is
derived from the same two-winner set it would govern, so it is a hypothesis, not a finding.

**Evidence strength:** 2 distinct Q1 concepts (4907 tiramisu-scent · 4397 playboy-Alpha/stomach). The cluster
has only 3 winners against 4 losers and is described in the source data as a *"residual cluster"* with *"no
reliable cluster-level pairing"* — any cluster-level rule stated from it is provisional by construction. The
corrected statement is **provisional**.

**Carry forward:** dropped as written; the withheld-identity hypothesis recorded, untested.

---

## Closing list

**Carry forward as written:** none of the five.

**Carry forward corrected:** one and a half.
- **FW1**, corrected to a register rule — *"There once lived"* files the story as concluded; *"All the
  she-wolves fell for him…"* states a condition still running. Outside-POV description is permitted. Its
  fate-bond-timing half is deleted. Provisional (2 concepts).
- **FW5's** withheld-identity hypothesis — the recognition may fire inside the PS; the identity may not.
  Recorded as untested, not as a rule. Provisional (2 concepts).

**Dropped:** RW4, RW5, FW3 outright, and FW1's second half. All four say the same thing — *confirmation
inside the PS loses* — and the winners confirm inside the PS at every position: move 1 (RCPI7000), move 2
(RCPI3793/3961/3962, RCPI3294), the midpoint (RCPI4013, RCPI5510), and the final line (RCPI3676, RCPI2064,
RCPI4093, RCPI5438, RCPI3964, RCPI4080, RCPI4907, RCPI1626). The rule is not weak; it is inverted relative to
the corpus at the position where it is most often applied.

**Untestable:** none. The winner PS baseline was reachable for all five, from the same labelled corpus that
produced the entries, at AN-verified provenance.

**One replacement candidate worth testing.** Across every winner checked, the closing line leaves something
un-arrived, un-met, or un-survived after whatever the PS confirmed; the faulted losers close on the
confirmation itself. That single distinction accounts for more of the winner/loser split in this material
than all five seeds together, and it is the one thing here that has not been tested.

## Two cautions, for whoever acts on this

1. **The five seeds and the live KB's five rules are the same instrument.** `ps_q1_mapping.md`'s
   *"Open and maintain"* rule and its *gap rule* state the identical claim these entries apply, and name the
   same examples (*"his wolf howled, 'mate'"*). Dropping these four entries without revisiting those two
   rules leaves the claim running inside the live tool.
2. **The loser labels themselves want a second look, separately.** The CSV's `Normalized CPI` column does not
   rank these scripts the way the raw CPIs in the entries do — RCPI3562, cited as an RW5 loser at raw $7.61,
   carries the lowest normalized CPI of every script I looked up. I am not resolving that here and no verdict
   above rests on it; raw CPI is the north star and the labels came from the cluster maps. Flagging it only
   because four of these five entries are built on that labelling.

## Accuracy audit

Every character-action claim above was re-checked against the verbatim `verbatim_text` field of the named
script's own record, and every winner quote was independently re-read from
`beat_evaluator/data/ps_extractions/<CODE>.json` (AN-sourced) as well as the cluster input. Cross-entry
references to loser text (RCPI2201, RCPI6414, RCPI3259, RCPI3381, RCPI3449, RCPI3862, RCPI6783, RCPI5430,
RCPI4042) are quoted from the SCRIPTS + EVIDENCE sections of the five entries as read at lines 4000–4296, not
reconstructed. One pairing I could NOT verify and have therefore not used: the raw CPI figures cited inside
the entries are not reproducible from the CSV column I could reach (`Normalized CPI`), so all CPI figures
above are quoted from the cluster input JSONs' `cpi` field, which matches the entries.
