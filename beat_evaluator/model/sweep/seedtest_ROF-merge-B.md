# SEED test — ROF Kitchen and ROF Towel · Wrong Arrival Types

Seeds tested: `failure_signatures.md` lines 3819–3908 — six seeds across two merge points.

Winner baselines read in full (§6, §7, §8 of each): `rel_ROF-A.md`, `rel_ROF-B.md`, `rel_ROF-C.md`,
`rel_ROF-D.md`, `rel_ROF-E.md`, `rel_ROF-F.md`, `rel_ROF-G.md`. Base scene text:
`beat_evaluator/tool/restore_2026_08_13/base_anchors.md`. Cross-checked against today's
`keep_ROF-avoidance_posture_lock.md`, `gap_ROF-D.md`, `gap_ROF-A_ROF-C.md`,
`ruletest_ROF-structural_constraint_early.md`, `gap_ROF-power_destroyed_E.md`.

**Limit of this file.** Winner side read in full. The three loser scripts the seeds cite were not
re-read beat by beat; their arcs are taken as the seeds describe them, plus the shape assignments
re-derived elsewhere today. Every winner claim is cited to the file and beat that states it.

---

## 0. A naming collision that has to be fixed before any verdict reads correctly

`base_anchors.md` labels the **base's own scenes in order** ROF-A … ROF-G. The `rel_*` files label
**winner shapes** ROF-A … ROF-G. They are two different systems and they collide. Base scene "ROF-A"
is the kitchen slap; winner shape ROF-A is Myth-Birth / Pre-Answered Prayer, and its handover is a
hard cut into Damon dismissing Marcy — a much later base scene. The brief for this test mapped one
system onto the other. Corrected baselines:

| Merge point | Base scene | Winner shapes that actually merge there | Evidence weight |
|---|---|---|---|
| **ROF — Kitchen Entry** (the slap, "clean it up") | base scene A | **ROF-B only.** `rel_ROF-B.md` §7 states it outright: "The base's first scene is the dramatized kitchen beating." | **1 concept, provisional.** RCPI1919 / RCPI2245 / RCPI3989 carry the *same PS verbatim*; Q1% 0.3 / 0.5 / 0.1; ~70 words; **no scene anywhere in the Q1** |
| **ROF — Towel Delivery Entry** (Anna's order; the suite door) | base scenes D + E | **ROF-D** (11 scripts), **ROF-E** (5 scripts / 3 concepts), **ROF-C** (3 scripts / 2 concepts — Anna's towel errand in all three), **ROF-F** (RCPI3294 b21, RCPI6390 b18) | **The best-evidenced merge point in the ROF corpus** |

This reverses the seeds' implicit assumption. The Kitchen slap is the **thinnest-evidenced** merge
point on the base — one concept, and that concept is a 70-word cold open with no dramatised beat in
it. All three Kitchen seeds describe faults in *full-length dramatised Q1s* arriving at the slap.
**No winner in the corpus arrives at the Kitchen slap with a dramatised Q1 of any register.** There
is no winner baseline for the thing the three Kitchen seeds are grading.

Two further defects found in the seed block itself, before testing:

- **Two of the six seeds carry no evidence script at all.** AVOIDANCE STATE and PRE-FRAMED DISCOVERY
  have no `*Evidence:*` line. They were written from no script.
- **RCPI5954 is filed at both merge points under two different failure names** — SURVIVAL/DREAD
  FRAME (Kitchen) and ALTITUDE COLLAPSE (Towel) — and the SURVIVAL/DREAD seed cannot decide which it
  is, saying "The kitchen slap — or in this case, the towel merge." Today RCPI5954 was re-derived as
  a **ROF-C** arc, twice (`ruletest_ROF-structural_constraint_early.md` line 8;
  `gap_ROF-A_ROF-C.md` line 151). It aimed at neither of these merge points as the seeds frame them.

---

# ROF Kitchen — the three seeds share one mechanism, and it is inverted

All three Kitchen seeds end on the same sentence in different words:

- GRIEF FRAME — "the slap confirms that Talia's world is cruel, but there is nothing specific to watch for… lands as one more beat in a pattern of loss"
- SURVIVAL/DREAD FRAME — "the slap is just more cruelty"
- PLAN/HOPE-CRUSH FRAME — "the slap reads as another confirmation of the pattern, not as the opening beat of the answer"

The one winner baseline for this merge point requires exactly what all three call the failure.
`rel_ROF-B.md` §7.1, verbatim: **"The base's first scene must read as confirmation, not as
introduction."** And it names the contract from RCPI1919's own observation field: "the PS's
assertions (beaten/starved) are the promise the base scene then makes good on within its first
page." A Q1 that leaves the abuse unstated is the fault ROF-B names — "it forces the base scene to
do establishing work it is not built to do."

So the shared mechanism is not merely unsupported. It is the reverse of the delivery the only
Kitchen winners make.

---

## SEED 1 — GRIEF FRAME · **DOES NOT HOLD** (and filed at the wrong merge point)

**Claim:** grief as the dominant register, with only an abstract forward signal ("fate never
forgets"), leaves nothing specific to watch for, so the slap lands as one more loss.

**Wrong merge point.** Its evidence script RCPI3191 was assigned today to **ROF-E**, the severed-bond
/ reincarnation shape (`gap_ROF-power_destroyed_E.md` line 8; `fault_ROF-power_destroyed.md` quotes
its B21 — "not a single potential bride calls to his wolf"). ROF-E merges at the suite entry, not the
kitchen slap. The seed grades it against a moment its arc never aimed at.

**Grief-dominant arrival is winner behaviour on this base.** Three shapes, three concepts:

- **ROF-E concept E-2** (RCPI3190, RCPI3328) *is* the severed-bond grief arc the seed describes as
  the mistake: a Council forces Cassandra to sever the bond a century earlier, and present-day Talia
  is a wolfless servant (`rel_ROF-E.md` §Evidence weight). §8.7 records the winners' last Talia
  beats: "fear (3213 b11), doubt (3313 b16), despair with the threat renewed (5981 b12), a blow about
  to land (3190 b13), suspended mid-breath (3328 b16)." Not one is forward-lean urgency.
- **ROF-A**, all three winners: the handover is a prayer nobody answers. §6 — "Exit: **heard,
  unconfirmed.** The world moves but nothing addresses her." §8 — "The most any script grants is a
  narrator's *maybe*."
- **ROF-E §8.8** forbids the seed's prescribed cure: "**Having Talia reason her own way to hope.** No
  winner does. Every lift is external and unsourced, and in three files she is shown actively
  distrusting it (3190 b6, 3328 b8, 3313 b16)."

**Abstractness of the forward signal is also not the discriminator.** ROF-A hands over on an
atmosphere Talia does not dare name; ROF-E concept E-1 hands over on a supernatural obligation with a
deadline and no named object (3313 b12, b15).

**What is actually checkable at this merge point, and the seed does not name it.** `rel_ROF-B.md`
§8.11: "**Withholding the romance outcome.** Counter-intuitively: no winner *saves* the 'an Alpha
would fall for me' reveal. All three spend it in the first sentence." RCPI3191's "fate never forgets"
withholds the outcome and substitutes a cosmic promise — outside the shape for a reason the seed
never reaches. But that rule already exists in `rel_ROF-B.md`; nothing new carries forward from the
seed. Also unnamed: §7.3, "**The perpetrator slot must be left open** — the Q1 names no one as her
abuser. If the Q1 named a perpetrator, the base's opening would be a repeat rather than a reveal."

**Verdict: DROPPED.** Evidence against: 3 distinct concepts (ROF-E E-2, ROF-A, ROF-E E-1) plus the
inverted mechanism against ROF-B's single provisional concept.

---

## SEED 2 — SURVIVAL/DREAD FRAME · **DOES NOT HOLD**

**Claim:** "urgency was spent on survival, not redirected toward a forward question," the frame is
"compliance-and-hope-to-go-unnoticed," and the slap therefore "is just more cruelty."

**Survival relief with the mechanism unwon is the winning arrival in ROF-A.** All three winners spend
the entire Q1 evading a lethal Blood Moon hunt by their own rank-equals, and §7.5 states the delivery:
"**Talia is alive, uncaught, and away from the pack, with nothing resolved.** She evaded one night by
divine withdrawal of the hunt, not by winning." §8 makes the non-agency compulsory: "she does not
fight, hide cleverly, or outrun anyone. She stumbles into the temple, collapses from exhaustion, and
the howls fade on their own after she prays. **Agency in the escape breaks the pre-answered-prayer
logic.**"

**"No mechanism established, no forward question planted" is also winner behaviour.** ROF-A §6:
"still wolfless, still unexplained. **The infant's power is never connected to the woman by anyone but
the listener.**" ROF-B §7.7: "One mystery must be standing and unpaid. Why she cannot shift. Never
explained here." ROF-D §8: "Do not resolve the token."

**The "stakes cannot compete across the cut" mechanism was already dropped today.**
`keep_ROF-avoidance_posture_lock.md` F10 tested the identical claim — "the base's kitchen slap arrives
flat because it cannot compete with the Q1's survival stakes" — and dropped it: "ROF-D winners
contain public whipping, a hand held in boiling water, a collar and leash before nobility — then hand
into a towel errand. **Stakes fall across the cut in the winners too.**"

**Verdict: DROPPED.** Evidence against: ROF-A (1 concept, 3 near-twins) + ROF-D (11 scripts,
multiple concepts) + the already-recorded F10 drop. Plus the wrong-merge-point and
double-filing defects in §0.

---

## SEED 3 — PLAN/HOPE-CRUSH FRAME · **CARRIES FORWARD CORRECTED** (as an agency rule, not a register rule)

**Claim as written — does not hold.** "A plan-based Q1 that cycles through hope and defeat leaves the
listener in exhausted resignation, not forward-lean urgency."

Exhausted resignation with hope actively distrusted **is** the winners' arrival state:

- `gap_ROF-D.md` point 26 / `keep_ROF-avoidance_posture_lock.md` F13: "ROF-D rung 8, '**she stops
  wanting**,' is reached by all 11 winners and is named the floor of the shape." F13 verdict: "Winners
  do it too."
- ROF-E §8.8, quoted above: no winner lets Talia reason her way to hope, and three show her
  distrusting the lift.
- ROF-A §8: "**Letting Talia's sense of her own worth rise.** The only line that rises is faith… In
  the same breath she is still reciting 'a curse, a freak, a stain' as if true."

So the register is not the fault. **The clause that survives is the one the seed mentions in passing
and does not diagnose: Talia has a plan and executes it.** RCPI6994's Q1 is built around Talia
engineering Marcy's romance with Damon — a sustained intention, pursued across multiple attempts. No
ROF winner gives her one:

- **ROF-B §8.7** — "**Giving Talia an intention.** No winner has her decide, defy, plan, ask, or
  speak to another character. Her sole act is accidental (RCPI2245 b9: 'accidental transgression, not
  deliberate defiance')." This is the Kitchen merge point's own rule.
- **ROF-D §8** — "**Do not let Talia win, or even finish, a confrontation.** She asserts herself
  three times in the whole shape" — and each of the three costs her: RCPI2064 b11–b12 ("That's my
  ring!" then she silences herself), the envelope protest that ends in a whipping, RCPI3676 b3
  ("Leave me alone, Marcy," which only makes Marcy laugh louder). Also: "**Do not let Talia choose to
  go.** Every one of the 11 threatens her into it."
- **ROF-G §8.5** — "**Letting Talia retaliate.** RCPI2470 b17 is the ceiling: she thinks 'I'm done
  with that conniving bitch' and *immediately flinches at her own thought.*"

**Corrected statement.** *Talia may not hold a plan she acts on across more than one beat. Her
assertions are permitted only as a single refusal that is immediately answered with harm, or as a
thought she flinches from. A Q1 built around a scheme she runs gives her a standing intention no ROF
winner has — and the failure is that the base's first scene has to take a strategist and demote her
to a servant who is sent, not a grief register that needs lifting.*

**Depth — can a writer act on it?** As corrected, yes, as one count: how many consecutive beats does
Talia pursue something she chose? More than one, and it is outside every ROF winner. The ceiling
lines above give the permitted forms. As originally written, no — "cycles through hope and defeat" has
no count and no ceiling, and the fix it implies (raise the register) is contradicted by ROF-E §8.8.

**Evidence strength.** The agency rule is confirmed across **4 distinct shapes** (ROF-B, ROF-D,
ROF-G, and ROF-A's no-agency escape) — the strongest thing in this file. Its application to RCPI6994
is provisional: RCPI6994 carries **no shape assignment** in any of today's work and is on record as
unresolved.

---

# ROF Towel — the two flagged seeds, plus the third

## SEED 4 — ALTITUDE COLLAPSE (ROF Towel) · **DOES NOT HOLD** · base-invariant note **NOT SUPPORTABLE**

**Claim:** "the Q1's climactic moment must be its last beat, not a beat from which the Q1 then
descends to servant-compliance before merge."

Both halves fail, and the second fails hardest — descent to servant-compliance is the **required**
last beat in the two shapes that own this merge point.

**Descent to a servant chore as the final beat, in winners:**

- **ROF-E, RCPI5981.** The peak is the public whipping Marcy demanded (b6–b8) and the pain crossing
  the distance so that Damon rides (b9–b10). The Q1's **last** beat is b12: Marcy kicks Talia awake,
  orders her to clean her own blood off the attic floor, and threatens more lashes —
  `rel_ROF-E.md` §6 records "she kicks Talia awake and threatens more lashes. **The last beat of the
  Q1 is hers**"; §7.2 "ordered to clean her own blood off the attic floor (5981 b12)"; §5 files it
  under "**Labor as punishment** — 'Clean it up, or I'll give you a—' … Closes the loop: the harm
  produces the next chore." Epic peak → mundane servant chore → merge, exactly the construction the
  seed forbids.
- **ROF-D, all 11.** The last beat is the towel errand itself, extracted under a raised hand. §7.1
  makes the servant-compliance the delivery: "**Talia can be ordered into any room in the house by
  anyone above her.** This is what makes a slave's presence in a visiting Alpha's bedroom read as
  inevitable rather than contrived."
- **ROF-F.** RCPI3294 b21 — Anna "drags Talia violently awake and forces her to deliver towels";
  RCPI6390 b18 — "Talia is degraded further by the omega Anna and sent to deliver towels to Damon's
  room"; RCPI6088 b15 — "Talia back in the kitchens."
- **ROF-C, RCPI3388.** The beating peak is B3–B5. B14 is near dawn, Talia sneaking to the kitchen to
  "drink away her grief over the broken necklace" — a solitary descent beat immediately before the
  merge.

**Descent from the peak, with the threat withdrawn, in winners:**

- **ROF-A, all three.** The climax is the hunt at its worst — consumption (1626 b11; 2173 b11;
  2174 b10 of 20 / 22 / 21 beats), i.e. roughly **half-way**, not last. The Q1 then descends through
  stumbling into the temple, collapse from exhaustion, prayer, and the howls fading on their own.
  `keep_ROF-avoidance_posture_lock.md` F6 already recorded this and dropped the same rule in its
  retreat-beat form: "ROF-A's closing stretch is collapse, prayer, and howls fading — retreat
  throughout… Winners do it too (ROF-A 3 of 3; ROF-G 1 of 2; ROF-D 0 of 11)."

**On the "base-invariant" note.** The note says "The Q1 beat pattern that creates this failure is
base-invariant… treat as one entry with BASE SCOPE = Both." That is a generalisation across every
shape, and it is contradicted **inside the ROF base alone** by 4 shapes and at least 5 distinct Q1
concepts (ROF-A myth-birth; ROF-E E-3 pain-across-distance; ROF-C necklace; ROF-D forced errand;
ROF-F dream-scent). Under distinct-concept counting the claim needs support in every shape it
asserts; it has support in none of the ones checked here. **The note must be deleted, not narrowed to
a scope line.**

**What it can be narrowed to — offered as a candidate, UNTESTED.** The winners' descents all keep the
threat alive across the drop: RCPI5981 descends to a chore and renews the threat in the same beat
(more lashes); ROF-D's errand is extracted under a raised hand in all 11; ROF-A's descent replaces
the hunt with a prayer that is explicitly unanswered, so nothing closes. So the candidate
discriminator is **whether the threat survives the descent, not whether there is a descent.** For a
shape whose handover is a threshold crossing, a descent that also *removes* the pressure — a
three-day recovery skip with the danger resolved — would leave the door with nothing pushing Talia
through it. That is a different rule from the seed's, it has not been tested against the losers, and
it must not be carried forward as though it had.

**Verdict: DROPPED as written; base-invariant note deleted; one untested narrowing recorded.**
Evidence against: **5 distinct concepts across 4 shapes**, plus the already-recorded F6 and F10 drops.
Also: its evidence script RCPI5954 is a ROF-C arc double-filed at two merge points (§0).

---

## SEED 5 — AVOIDANCE STATE · **DOES NOT HOLD** · the strongest refutation in this file

**Claim:** "a Q1 that ends on Talia's explicit dread-of-encounter installs the wrong emotional
posture at the threshold, regardless of what the earlier Q1 beats built." Forbidden construction: "she
prays or hopes or wills that Damon will not be in the room. Her last expressed desire is to complete
the task without incident."

**The base itself writes that beat.** `base_anchors.md`, the Towel Delivery Entry's own first scene:
"Anna, the cruel omega ringleader, steps into her path and orders her to deliver towels to Alpha
Damon's room. **Talia freezes — right now, what if he's inside** — and Anna raises a hand to strike.
Talia takes the towels and goes." The seed forbids a line the base supplies.

**A winner runs the seed's forbidden line verbatim.** `rel_ROF-C.md` §4, RCPI2246 B10: "Anna corners
Talia, orders the towels, and when Talia hesitates — **'what if he's inside?'** — raises her hand to
strike." RCPI2325 B14–15: "the same order, the same raised hand, '**Talia flinches and goes, terror
building with each step toward the door.**'" And B15 names why it works: "she walks toward the danger
because the alternative (disobedience) is also danger." (2246 + 2325 are **one concept** —
`rel_ROF-C.md` states they run the same beat sequence in the same order at two lengths.)

**ROF-D makes it a requirement, not a permission.** §7.3: "**Talia expects punishment behind the door,
not rescue.** Her dread must attach to the room and to what happens to servants in rooms — not to
Damon, whom she has no reason to fear specifically (RCPI3251 b13, RCPI3215 b14, RCPI3298 b15)." And
§8: "**Do not let Talia understand the errand.** In all 11 she reads it as punishment or risk."

**Two more shapes.** ROF-G, RCPI2470 b18–b19: she applies scent-masking herbal paste, then dives
behind a curtain when the Alpha's voice reaches the door; her state is "split-second survival panic"
(`rel_ROF-G.md` §1, §7.2). §7.2 raises it to a delivery requirement: "**Talia carries no warmth
toward him**… Whatever the base does with him, it must start from **fear or scorn, not curiosity**."
ROF-A, all three: the whole Q1 is evasion, and §7.1 states the arrival as "no warmth, no curiosity,
no dread pointed at him — **there is no channel**."

**Already withdrawn today.** `keep_ROF-avoidance_posture_lock.md` tested 15 faults from the
avoidance entry, dropped 10, and its closing list records: "**Explicitly withdrawn from the failure
file: avoidance posture as a fault (F1–F3, F6).**" Its headline finding: "'Avoidance orientation at
the pre-merge stage is a fault' does not survive."

**What survives — and it is the opposite polarity from the seed.** The one thing no winner does is let
Talia's dread attach to **Damon as a person**. ROF-D §7.7 and ROF-E §7.1 require them to be strangers
with no channel; ROF-D §7.3 says the dread must attach to the room. A Q1 in which Talia specifically
fears *Damon* has given her a prior orientation the base's recognition beat needs to be the first of.
So:

**Corrected statement (a strangeness rule, replacing the avoidance rule).** *Talia's dread at the
threshold is required, not forbidden — it must attach to the room and to what happens to servants in
rooms. What may not exist is a channel to Damon: she may not fear him, want him, or know enough about
him to aim a feeling at him. The check is not "is she avoiding" but "is the thing she is avoiding a
man she already has an opinion about."*

**Verdict: DROPPED**, replaced by the strangeness rule above. Evidence against: **4 distinct Q1
concepts** (ROF-C 2246/2325 one concept; ROF-D across 11 scripts; ROF-G RCPI2470; ROF-A three
near-twins as one concept) **plus the base's own scene text.**

---

## SEED 6 — PRE-FRAMED DISCOVERY · **HOLDS BUT MIS-STATED** — it conflates two channels

**Claim:** a beat before the errand "tells Talia (or shows the listener)" that Damon and Marcy are
together in the guest suite, so "the threshold ambush has already been discharged" and "the 'world
tilted' beat cannot fire."

The parenthesis is the whole problem. The seed's own construction list mixes a beat aimed at Talia
("a servant whispers, an Omega makes a joke") with one aimed only at the listener ("a scene cut shows
Marcy already in position"), and then grades them as one fault. They run opposite.

**Listener-side pre-framing is what the base does by design, one scene before the door.**
`base_anchors.md` base scene C, immediately preceding the towel errand: Luna Layla "notices the heat
in Nora's stare and manoeuvres her daughter — why doesn't Marcy show Alpha Damon to his room so the
two of them can talk." The listener walks into the towel errand already knowing.

**And winners pre-frame the listener too.**

- ROF-D §6, Marcy↔Damon midpoint: "**Layla manoeuvres them alone together** (RCPI6176 b11,
  RCPI7000 b25), **Marcy stages a deliberately late entrance calculated for maximum effect**
  (RCPI7000 b24)."
- ROF-C's own beat order (2246 / 2325) runs "…Damon introduced → **fear of Marcy-as-Luna** → Anna's
  towel errand → the doorway."
- ROF-E: **Marcy gloats to Talia** about becoming his Luna (RCPI3190 b10) and about "winning" him
  (RCPI3328 b14), both before the handover — so even Talia is told the pairing is coming.
- ROF-G §7.3, RCPI3256 b19–b20: **Marcy is behind the oak door laughing** as Talia's hand closes on
  the knob. She can hear who is in there.

**And five of eleven ROF-D winners stage the discovery itself inside the Q1.** §6: "Marcy is in the
room with Damon and **Talia has seen it** (RCPI2064 b22, RCPI6091 b13, RCPI6176 b13, RCPI3283 b14,
RCPI2458 b25)." In nearly half the shape, the threshold collision is not reserved for the base at all.

**What is genuinely absent from every winner.** Talia knowing, at the moment she is sent, what is
happening in that specific room right now. ROF-D §8: "**Do not let Talia understand the errand.** In
all 11 she reads it as punishment or risk. **The listener's knowledge that it is her answered prayer
is the entire payload of the handover, and it only exists while she does not share it.**" The same
delivery is stated in ROF-D §7.8, ROF-E §7.7, ROF-A §7.7 and ROF-G §7.3 — the listener holds the join
alone.

**Corrected statement.** *The ambush is Talia's, not the listener's. The listener should be
pre-framed — the base pre-frames them one scene before the door, and winners pre-frame them inside
the Q1. What may not happen is Talia being brought level with the listener: she must arrive reading
the errand as punishment or risk. The fault is not "the pairing was foreshadowed," it is "the gap was
closed by telling her."*

**Depth — can a writer act on it?** As corrected, yes, as one question: in your last three beats,
who knows what is behind the door? If Talia does, move that knowledge to the listener. As written, no
— a writer following it would strip the listener's foreknowledge and lose the gap that is the
handover's entire payload, which is the same reverse-direction damage the earlier passes found six
times in this file.

**Evidence strength.** The listener-side half is refuted across **4 shapes** (ROF-C, ROF-D, ROF-E,
ROF-G) plus the base's own scene order. The Talia-side half is confirmed across ROF-D (11 scripts,
multiple concepts), ROF-E (3 concepts), ROF-A and ROF-G — the best-supported claim in the block, and
it is the half the seed states least clearly.

---

# 7. Closing list

| Seed | Merge point | Verdict |
|---|---|---|
| GRIEF FRAME | Kitchen | **DROPPED** — grief arrival is winner behaviour (ROF-E E-2, ROF-A); mechanism inverted against ROF-B §7.1; evidence script is a ROF-E arc |
| SURVIVAL/DREAD FRAME | Kitchen | **DROPPED** — survival-relief arrival with nothing won is ROF-A's required delivery; the stakes-fall mechanism was already dropped today (F10) |
| PLAN/HOPE-CRUSH FRAME | Kitchen | **CARRIES FORWARD CORRECTED** — restated as an agency rule (no sustained executed plan), not a register rule |
| ALTITUDE COLLAPSE | Towel | **DROPPED as written**; the **base-invariant note must be deleted**; one untested narrowing (does the threat survive the descent?) recorded |
| AVOIDANCE STATE | Towel | **DROPPED** — replaced by a strangeness rule (dread at the room is required; a channel to Damon is not permitted) |
| PRE-FRAMED DISCOVERY | Towel | **CARRIES FORWARD CORRECTED** — the ambush is Talia's, not the listener's |

**Count: 6 seeds · 0 hold as written · 2 carry forward corrected · 4 dropped · 0 untestable.**

## What the block gets right, and the one thing it misses

**Right, once corrected:** the two surviving rules are both about **who holds what at the door** —
Talia must hold no plan and no knowledge, and the listener must hold the join. That is the same asset
every ROF shape's §7 names as its most load-bearing delivery.

**Missed:** the brief asked whether any Towel seed already names ROF-D's confirmed 6-of-6 fault —
*duration or a physical event substituted for the ladder that shrinks what Talia is permitted to
want* (`gap_ROF-D.md` GAP 5, "Strongest in the sweep; broken by every loser and named by none").
**None of the six names it.** ALTITUDE COLLAPSE comes closest and still misses: it names the symptom
— "a three-day time-skip" before the errand — but attributes it to a drop in **drama altitude**, and
prescribes raising the peak. The ROF-D rule is about a drop in **what Talia is permitted to want**,
and its fix is to build the rungs. The seed names the time-skip and then diagnoses the wrong thing
about it, so GAP 5 remains unnamed in this block as in the rest of the file.

## Common defect across all six

Every one of the six is written as a **ROF-wide law** and every one is at most **shape-conditional**.
The six seeds between them address four winner shapes' merge behaviour without naming a shape once.
A writer cannot act on any of them without being told which arc they apply to.

---

## ACCURACY AUDIT

Every sentence of the form "[Character] did/said/felt [X]" was re-checked against the `rel_*` or
`base_anchors.md` line that states it, after this file was drafted:

- "Anna corners Talia, orders the towels… 'what if he's inside?'… raises her hand to strike" —
  `rel_ROF-C.md` §4, RCPI2246 B10. Verified verbatim.
- "Talia flinches and goes, terror building with each step toward the door" — same line, RCPI2325
  B14–15. Verified verbatim.
- "Marcy kicks Talia awake and threatens more lashes" (RCPI5981 b12) — `rel_ROF-E.md` §6, Marcy→Talia
  handover row. "Ordered to clean her own blood off the attic floor" — same script, §7.2. Both
  verified.
- "Talia applies scent-masking herbal paste… dives behind a curtain when his voice reaches the door"
  (RCPI2470 b18, b19) — `rel_ROF-G.md` §1. Verified. The paste and the curtain are **Talia's** acts.
- "Marcy is behind the oak door laughing as Talia's hand closes on the knob" (RCPI3256 b19, b20) —
  `rel_ROF-G.md` §7.3. Verified.
- "Luna Layla… manoeuvres her daughter — why doesn't Marcy show Alpha Damon to his room" —
  `base_anchors.md` base scene C. Verified verbatim. Layla manoeuvres; **Marcy** is the one sent.
- "Layla manoeuvres them alone together (RCPI6176 b11, RCPI7000 b25); Marcy stages a deliberately
  late entrance (RCPI7000 b24)" — `rel_ROF-D.md` §6. Verified.
- "Marcy gloats to Talia about becoming his Luna (RCPI3190 b10) / about 'winning' him
  (RCPI3328 b14)" — `rel_ROF-E.md` §6, Marcy↔Damon row. Verified. The gloating is **Marcy's**, spoken
  **to Talia**; Damon arrives in the next beat without mentioning her.
- "Anna drags Talia violently awake and forces her to deliver towels" (RCPI3294 b21) —
  `rel_ROF-F.md`. Verified. "Talia back in the kitchens" (RCPI6088 b15) — same file. Verified.
- "She stumbles into the temple, collapses from exhaustion, and the howls fade on their own after she
  prays" — `rel_ROF-A.md` §8. Verified. **No character** ends the hunt; the howls fade.
- "Talia sneaks to the kitchen to drink away her grief over the broken necklace (RCPI3388 B14)" —
  `rel_ROF-C.md` §5 item 7. Verified.
- "She thinks 'I'm done with that conniving bitch' and immediately flinches at her own thought"
  (RCPI2470 b17) — `rel_ROF-G.md` §8.5. Verified.
- "'That's my ring!' and then silences herself" (RCPI2064 b11–b12); "'Leave me alone, Marcy,' which
  only makes Marcy laugh louder" (RCPI3676 b3) — `rel_ROF-D.md` §8. Verified.

**Not verified against source, and flagged:** the three loser scripts' beats. RCPI3191's Oracle
severance, RCPI5954's three-day hospital wing and Luna Layla's towel order, and RCPI6994's
hope-crush cycles are taken **from the seed text itself**, not from their beat tables. RCPI3191 →
ROF-E and RCPI5954 → ROF-C are taken from today's re-derivations, not re-derived here. RCPI6994 has
no shape assignment anywhere in today's work.

**Unverifiable pairings: none.**
