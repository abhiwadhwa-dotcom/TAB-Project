# keep_FITP-PS_primary.md

**Entry tested:** `### FITP — PS_primary` (failure_signatures.md lines 3731–3810), marked singleton.
**Member script:** RCPI5430 ($8.13), 18 beats, base `fitp`.
**Baseline used:** `rel_FITP-T2.md` — winners RCPI3963 (15 beats), RCPI4013 (18 beats), RCPI4093 (16 beats), all three read in full.

---

## THE HEADLINE, BEFORE ANYTHING ELSE

**The fault this entry names is not a Q1 fault, and the entry says so itself.** Its own fields read:
FIX SCOPE "PS Move 4 is the sole source of the failure"; Character state impact "N/A — PS-primary
failure"; Before break "N/A — no Q1 arc break point"; At the break "N/A — the character state has no
break point"; Compounding "N/A — no Q1 arc break occurs". Every structural field in a Q1 failure
signature is filled with N/A.

So the entry names **no rule a writer could break in the Q1 beats**. It cannot be tested against Q1
winner rules, because there is nothing in the Q1 for a winner rule to contradict. **It belongs in the
PS file (5B-4), not in failure_signatures.md** — the entry's own text routes it there three times.

**But the shape comparison found a real Q1 fault the entry does not name, and its FIX SCOPE tells the
writer to leave exactly that fault alone.** That is the one thing worth keeping, and it is below.

---

## 1. SHAPE ASSIGNMENT

### RCPI5430 → FITP-T2, **opening stage only**

**Agrees with the TEMPLATE NOTE on the shape name.** The spine is unmistakably T2: a sacred space
(the Forbidden Room, B8 and B14), a sacred object inside it (the Werewolf Tome of Secrets, B15), a
physical rejection by the object (violet lightning shock, B16), the space erupting and then stilling
(B17), and a revelation read off the object (the prophecy, B18). No other FITP shape has that spine.

**Rival shape ruled out.** FITP-T4's prophecy variant also carries a prophecy, so it was checked:
T4 requires a Seer, a named world-ending deadline, and an intercut second cast following Damon. None
of the three exists in RCPI5430 — Damon never appears in any beat, there is no Seer, and there is no
clock. T4 is not the fit.

**Disagrees with the TEMPLATE NOTE on where the fault sits — and on one sourcing claim.** The note
states that "T2 requires the PS to establish anticipatory readiness." **No such requirement exists in
`rel_FITP-T2.md`.** That file states its evidence convention at the top: *"`PS` marks promo-script
text, which is kept separate from beat evidence throughout and never used to establish a
relationship."* There is no PS rule anywhere in its eight parts. The requirement the entry says
RCPI5430 violated is not sourced to the winners.

**The beats that decide the assignment, and where the arc stops.**

`rel_FITP-T2.md` §5 gives the shape's staircase as six fixed steps, climbed by all three winners:
degradation → sacred contact → the Alpha's whip → the mark on the body → the involuntary power →
the voice.

| T2 step | RCPI3963 | RCPI4013 | RCPI4093 | **RCPI5430** |
|---|---|---|---|---|
| 1 — worthlessness stated, she agrees | B1 | B2 | B1–B2 | **B1–B2, B7** |
| 2 — the sacred thing contradicts it | B3–B4 | B5–B6 | B5–B6 | **B14–B18 — AT THE CUT** |
| 3 — the contradiction is charged, the body pays | B9 | B12 | B9 | **absent** |
| 4 — the claim becomes visible on her body | B10 | B14 | B11–B12 | **absent** |
| 5 — the claim becomes force | B12 | B16 | B14 | **absent** |
| 6 — the claim acquires a voice | B14–B15 | B18 | B16 | **absent** |

All three winners place the sacred contact in their **opening** stage and spend the remaining
two-thirds of the arc on its consequence. RCPI5430 places the sacred contact in its **final five
beats** and cuts on it. It runs T2's step 1, then step 2, then stops. **Four of the six treads are
missing.**

**What is absent from RCPI5430's beats entirely:** Edward never acts in a staged beat (B2, B3, B10
and B12 all reference him in narrated past or as an offstage authority). Marcy never performs a
single act on the page (B5 and B6 narrate her departure and return; B10 and B12 name her as the
subject of someone else's plan). Damon never appears (named at B10, reacted to in Talia's mind at
B11). The only antagonist who acts in a staged beat is Anna — she kicks down the attic door (B9),
assigns the retrieval (B10), and delivers the death threat (B12).

**One inversion worth naming.** `rel_FITP-T2.md` §1 states the shape's access rule: *"the
beneath-notice status that degrades her is the same status that lets her reach the sacred thing. Do
not give her permission, an invitation, or an escort."* In all three winners she reaches the object
by stealth while the room watches Marcy (RCPI3963 B3, RCPI4013 B5) or by fleeing the room (RCPI4093
B5). **RCPI5430 inverts it exactly** — Talia is ordered into the Forbidden Room by the household,
under threat of death, on an errand for Edward (B10, B12, B13). She has permission. This is a genuine
divergence from the shape, and the entry does not mention it.

---

## 2. THE FAULT TABLE

Every fault the entry names, from WHAT THIS FAILURE IS, PS CONTRIBUTION, EARLY WARNING SIGNAL,
listener/character state chains, WHY THIS STATE FAILS AT MERGE, RECOVERY WINDOW, and STRUCTURAL FIX.

| # | Fault as the entry states it | What the T2 winners do | Verdict | KEEP / DROP |
|---|---|---|---|---|
| F1 | PS Move 4 names the supernatural mechanism and delivers the prophecy content, completing the destiny narrative before Beat 1 | **A T2 winner does this and wins.** RCPI4093's PS states the destiny verdict outright — "the most dangerous Alpha would choose her as his mate" — and its Q1 never stages that at all (Damon is absent from all 16 beats). RCPI4013's PS carries a mate-incantation Talia never speaks in any beat. RCPI3963's PS carries the mirror's world-law, which no beat states | Winners do it too | **DROP** |
| F2 | PS uses past-tense revelation framing — a "future-state narrator" rather than a present-state irony installer | The winners' PS texts are outside this shape's evidence base by its own stated convention; only three fragments are quoted, none long enough to read tense from | Element not in the baseline | **UNTESTABLE — belongs to 5B-4** |
| F3 | A PS move names a specific supernatural mechanism by full title AND describes what it revealed | Same — cannot be read from three fragments | Element not in the baseline | **UNTESTABLE — belongs to 5B-4** |
| F4 | PS sequencing (mechanism-content-revelation → mate-name) leaves the Q1 no discovery territory | Same | Element not in the baseline | **UNTESTABLE — belongs to 5B-4** |
| F5 | Q1 Beat 1 reads as ordinary domestic suffering with no dramatic irony tension visible in the beat | **All three winners open exactly this way.** §5 Step 1 is the rule: "Her worthlessness is stated by someone with standing, and she agrees with it." RCPI3963 B1 "wolfless mutt," emotion "resigned self-loathing"; RCPI4013 B2 "her very existence is a mistake," emotion "rehearsed, resigned shame"; RCPI4093 B1, the courtyard whispers her wolf "died before birth" | Winners do it too, 3 of 3 | **DROP** |
| F6 | All 17 Q1 beats convert from genuine discovery to confirmation-seeking; urgency is reduced across the whole arc | No observable exists in any winner table to test this against. It is also contradicted by the only listener-state evidence that exists for RCPI5430 — its own listener column, which reads "investment spikes" (B3), "adrenaline spike" (B9), "forward pull intensifies" (B12), "breathless anticipation" (B15), "reverent dread" (B17), "the Q1 question ignites" (B18). The entry quotes those lines and overrides them by assertion | Unfalsifiable against the text | **UNTESTABLE** |
| F7 | Beat 8's hook-crystallisation fires at reduced charge because the listener already knows what the Room holds | Same. The entry quotes B8's listener column — "the listener is now actively waiting for it" — and then states it does not fire | Unfalsifiable against the text | **UNTESTABLE** |
| F8 | Beats 14–17 re-deliver what the PS named — additive confirmation, not escalating discovery | **As stated:** untestable, it rests on the PS claim. **Reframed to what is observable — the sacred contact sits at the cut rather than at the open:** no winner does this. All three stage the sacred contact in their opening stage (B3–B4, B5–B6, B5–B6) | Reframed version discriminates, 3 of 3 | **KEEP (reframed)** |
| F9 | At merge the listener arrives in "awaiting fulfilment" rather than forward-lean, so the base's dread-irony fires at reduced charge | **As stated:** untestable. **Reframed to §7's handover inventory, which is observable:** RCPI5430 delivers items 1, 2, 4 and 8, and fails 3 and 5 in a way no winner does — **item 3, "Marcy is defeated in private and still on the board"** (burned and silent, RCPI3963 B12 / RCPI4013 B16, or fled under a death threat, RCPI4093 B15) and **item 5, "Talia's power is proven and uncontrolled"** (fired once involuntarily, RCPI3963 B12 / RCPI4013 B16 / RCPI4093 B14). RCPI5430 hands over with Marcy never engaged and no power ever fired | Reframed version discriminates, 3 of 3 on both items | **KEEP (reframed)** |
| F9b | — (sub-item) item 6, the mate relationship live and one-directional | RCPI4093 does not deliver this either and wins — Damon is a rumour attached to Marcy (B8) | Some winners do it too | **PARTLY — 2 of 3** |
| F9c | — (sub-item) item 7, the sacred authority's recognition delivered unspent | RCPI4093 has no temple official at all and wins | Some winners do it too | **PARTLY — 2 of 3** |
| F10 | The Q1 cuts at T2's Opening Stage exit rather than running the Midpoint and Pre-merge stages | **No winner stops at step 2.** All three climb all six treads and cut inside the voice's introduction (RCPI3963 B15, RCPI4013 B18, RCPI4093 B16) | Discriminates, 3 of 3 | **KEEP** |
| F11 | Recovery is terminal at the PS level; no Q1 beat can restore it | Rests entirely on F1 and F6 | Inherits their verdict | **UNTESTABLE** |
| F12 | Wrong-move instruction: "do not reorder, replace, or cut any Q1 beat" between B10 and the terminal beat; "the Q1 arc and all 17 Q1 beats are structurally intact" | **Contradicted by the shape evidence.** The Q1 is missing four of T2's six steps. Telling the writer the beat architecture needs no change directs them away from the only change the winner evidence supports | Winners contradict it | **DROP — and it misdirects** |

**Tally: 12 faults tested — 3 KEEP (before collapse), 3 DROP, 6 UNTESTABLE, 2 PARTLY sub-items.**

---

## 3. EVIDENCE STRENGTH

**This entry rests on ONE script. Every verdict in the table above means "not contradicted by a single
script." None of them means "confirmed."** A KEEP here says only that RCPI5430 does something no T2
winner does — with one loser and three winners, that is a difference observed once, not a cause
established. Nothing in this file should be written into the tool as a rule about what loses.

**Two further weaknesses specific to this entry, both material:**

1. **The PS attribution is unresolved.** RCPI5430's beat table carries `"ps": "PS 9"` with the note
   *"PS 9 not found in document — document contains only PS1, PS2, PS3. PS field is placeholder from
   task spec."* The entry's entire diagnosis is built on the text of "PS Move 4," but which PS
   actually ran is not established in any material available here. Under the project's PS data source
   rule (column AN → that numbered PS in the document), a PS number that does not exist in the
   document means the foundation of this entry is unverified. **This must be resolved before any part
   of the PS claim is carried into 5B-4.**

2. **The entry's beat count is wrong, and its numbering slips.** The beat table has **18 beats**, not
   17. The entry says "17 Q1 beats" seven times. Its numbering is correct through B16 (task assigned
   at B10, death threat at B12, Tome's pull at B15, violet lightning at B16) and then slips: it calls
   the prophecy reading "Beat 17" in five places and "Beat 18" in two, in the same entry. **Beat 17 is
   the room erupting and stilling; Beat 18 is the prophecy reading.**

---

## 4. COLLAPSE CHECK

**Twelve named faults are three faults.**

**Collapse A — five names, one claim: "the PS states the destiny before the Q1 begins."**
F1, F2, F3, F4 and F11 are the same assertion re-described as a mechanism, a tense, a naming
convention, a move sequence, and a recovery window. State it once. It is a PS-layer claim, it cannot
be tested against a baseline that excludes PS text by design, and the one testable component of it —
a PS delivering the mate-destiny verdict — is done by a winner.

**Collapse B — four names, one claim: "the listener is in confirmation mode."**
F6, F7, F8-as-stated and F9-as-stated are one inference re-described at the arc level, at Beat 8, at
Beats 14–17, and at the merge. It is the consequence claim of Collapse A, and it is unfalsifiable —
the entry's evidence for it is the script's own listener column, every line of which says the
opposite.

**Collapse C — three names, one fault, and this is the one that survives: "the arc stops at the
sacred contact instead of starting from it."**
F8-reframed (contact at the cut, not at the open), F9-reframed (the handover is missing Marcy's
private defeat and the power's single firing), and F10 (four of six treads absent) are three
descriptions of one structural fact. **State it once, as F10, with the handover consequence attached.**

---

## 5. KEEP LIST

One thing survives, in plain sentences a writer could act on.

**RCPI5430 ends where this shape begins.**

In the three winning scripts built this way, the sacred thing acts early — roughly a third of the way
in — and everything after it is the price of that moment: the Alpha's whip, the change appearing on
her body, the power firing once without her permission, and a voice arriving inside her head that is
cut off mid-introduction. RCPI5430 spends its whole arc getting Talia to the Forbidden Room, has the
Tome open for her, lets her read the first line of the prophecy, and stops. The moment the winners
treat as their starting gun is this script's finish line.

Two consequences follow at the handover, and both are things every winner delivers and this script
does not:

- **The rival is never engaged.** In all three winners Marcy reaches Talia physically, goes for her
  eyes, and is defeated in private — burned, silent, unexposed, and still on the board carrying a
  grievance into the base. In RCPI5430 Marcy performs no act in any beat. She is talked about and
  never met.
- **The power never fires.** In all three winners it fires exactly once, involuntarily, in response
  to the rival's hands at her eyes, and the base inherits a character who is dangerous and does not
  know how to be. RCPI5430 hands over a character who has read a sentence.

**What a writer should do with that:** if the arc is built this way, the sacred object's answer is not
the ending — it is the setup. Everything that makes the handover work happens after it.

**What should be struck from the entry, because it misdirects:** its instruction that "the Q1 arc and
all 17 Q1 beats are structurally intact" and that the writer "should not spend effort repositioning
the peak or pruning any beat." The winner evidence says the opposite — the Q1 is where the missing
work is.

**What should move, not be deleted:** the PS claim (Collapse A). It may well be right; it simply
cannot be tested here, and it has an unresolved PS attribution under it. Route it to 5B-4, where it
can be checked against winner PS texts directly, and resolve the PS number first.

---

## 6. ACCURACY AUDIT

Every "[Character] did/said/felt X" statement above was re-checked against the beat table it is cited
from.

- **Anna** kicks down the attic door (B9), assigns the Tome retrieval (B10), and delivers the death
  threat (B12) — all three verified in RCPI5430's table. She is the only antagonist who acts in a
  staged beat.
- **Alpha Edward** is named at B2 (his rage, narrated), B3 (banned her from school, narrated past),
  B10 (the task is for him, offstage) and B12 (the threat is carried out by him, offstage). He
  performs no act in a staged present-tense beat. Stated that way above, not as "absent."
- **Marcy** appears at B5 (left for Europe, narrated past), B6 (returned from Paris), B10 (to be
  presented to Damon) and B12 (her marriage must not be ruined). She performs no act on the page.
- **Damon** is named at B10 and reacted to in Talia's mind at B11. He does not appear.
- **Talia** reaches for the Tome instinctively (B15), is shocked by violet lightning before she can
  touch it (B16), and reads the prophecy (B18) — verified.
- **All RCPI3963 / RCPI4013 / RCPI4093 claims** are reported as `rel_FITP-T2.md` states them, with
  that file's own beat citations preserved. No winner beat table was re-opened for this test; the
  claims carry that file's accuracy audit, not an independent one. **Flagged as such.**
- **One pairing I cannot verify and am not asserting:** the entry's PS Move 4 quotation. It is not in
  the beat table, and the beat table states the PS number is a placeholder that does not exist in the
  source document. Every reference to PS Move 4 above is reported as the entry's claim, never as
  established text.
