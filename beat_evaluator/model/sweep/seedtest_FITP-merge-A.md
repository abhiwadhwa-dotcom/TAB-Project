# Seed test — FITP merge group A (FITP-D · FITP-E · FITP-F/G)

**Seeds tested:** `failure_signatures.md` lines 179–292 — nine wrong-arrival seeds across three base
merge points.

**Method.** Step one was NOT to read the seeds against "FITP-D/E/F/G" as if those were winning shapes.
They are base merge points. The winning shapes are FITP-T1–T5 plus the one-script variants FITP-V1 and
FITP-V2. So each merge point was first given its winner set, derived from each shape's §7 (WHAT IS
DELIVERED INTO THE BASE) and then confirmed against the winners' own **last two beats, read directly from
`beat_evaluator/data/beat_tables/*.json`** — because a seed makes a claim about the arrival state, and the
arrival state is the final beat.

---

## 0. WHICH WINNING SHAPES MERGE HERE

Derived from §7 of `rel_FITP-T1..T5`, `rel_FITP-V1`, `rel_FITP-V2`, then verified against final beats.

| Shape | Where its §7 leaves the listener | Merge point |
|---|---|---|
| **FITP-T1** (7 scripts, q1 13.4–15.6%) | Red Moon hall, Marcy's blow, Edward's nightly dungeon beating "re-entered live at the cutoff" | **FITP-pre-A** — not this group |
| **FITP-T2** (RCPI3963 43.8%, RCPI4013 43.1%, RCPI4093 32.4%) | a woman's voice inside her head; §7 pt 8 — the one question is "the voice's identity" | **FITP-D region** |
| **FITP-T3** (RCPI4397 44.3%, RCPI4907 43.4%, RCPI5030 39.9% — **one concept**, declared in that file) | §7 pt 8 — "the messenger has arrived and identified herself and answered nothing" | **FITP-D/E boundary** |
| **FITP-T4** | its §7 carries a four-way table: RCPI3249 → hospital · RCPI3798 → FITP-C · **RCPI4272 (42.9%) → "past FITP-D, into servant life"** · **RCPI3362 (34.8%) → "the late Damon-encounter merge"** | **RCPI4272 → FITP-E · RCPI3362 → FITP-F/G** |
| **FITP-T5** (4 scripts, q1 24.2–32.7%) | §7 pt 1 — "in Edward's custody, alone, under active or imminent punishment, with no witness" | **FITP-pre-A** — not this group |
| **FITP-V1** (RCPI2122, 45.2%) | §7 — "still a slave in a dungeon"; final beat is the power firing at Marcy, its own listener column marked `merge` | **probably FITP-D — flagged, see note** |
| **FITP-V2** (RCPI3295, q1 6%) | §7 pt 9 — "Damon and Talia have no connection whatsoever" | far upstream — not this group |

**So:**
- **FITP-D:** RCPI4093 (voice unnamed at the cut) · RCPI4397 (messenger "introducing herself just past the
  Q1 cutoff") · RCPI3963 and RCPI4013 (cut inside the naming) · RCPI2122 (flagged).
- **FITP-E:** RCPI4907 (B18, Sylvie deflecting mid-question) · RCPI4272 (B27, mid-declaration) ·
  RCPI5030 (B16, mid-introduction). **No winner in the corpus cuts AFTER the Sylvie conversation
  closes.** FITP-D and FITP-E are one handover region in the winners, separated by one or two beats.
- **FITP-F/G:** **RCPI3362 alone.** One script, one concept, provisional.

**Flag — RCPI2122's merge point is inferred, not recorded.** `rel_FITP-V1.md` names no entry point; the
placement rests on §7 ("still a slave in a dungeon", Edward absent, Marcy having seen the eyes) plus the
final beat's own `merge` label. Treat every use of it below as supporting, never deciding.

**Flag — RCPI3362's merge point is a label, not a verbatim entry name.** `rel_FITP-T4.md` §7 calls it
"the late Damon-encounter merge". `base_anchors.md` records no nursery or pups scene anywhere in the FITP
base, and the base's only Damon-encounter scene is FITP-G. That is why it is placed here. I could not
confirm from the sources read that the base resumes at FITP-G for this script.

---

# FITP-D — Sylvie First Contact Entry

## Seed D1 — POWER DISCLOSED

### Verdict: **HOLDS BUT MIS-STATED** — its named mechanism is a winner behaviour.

The seed's construction mistake is "Talia hears a whisper, an internal voice that identifies itself".
**Five of the six winners in this region do exactly that**, verbatim in their final beats:

| Winner | Final beat |
|---|---|
| RCPI3963 B15 | "The voice identifies herself as the Moon Goddess's messenger and offers the name 'Sylvie'" |
| RCPI4013 B18 | "an unfamiliar woman's voice speaking inside her own head, who identifies herself as 'the messenger of the Moon Goddess' and tells Talia to call her Sylvie" |
| RCPI4907 B17 | "a disembodied woman's voice in her head, who identifies herself as 'Sylvie,' messenger of the Moon Goddess" |
| RCPI5030 B16 | "introducing herself as 'Sylvie,' messenger of the Moon Goddess" |
| RCPI4272 B27 | "The voice names herself Sylvie, 'messenger of the Moon Goddess'" |

Only RCPI4093 (B16, "an unfamiliar woman's voice … coming from inside her own head", no name) and
RCPI4397 (B16, "introducing herself just past the Q1 cutoff") withhold the name.

What IS absent from every winner is the **second half** of the seed — the orientation speech and the
explanation. No winner lets the voice answer anything: RCPI3963 B15 "is this her wolf finally awakening?"
is left open; RCPI4013 B18 "cut mid-reveal right as the biggest new question of the episode opens";
RCPI4907 B18 Sylvie deflects with "Maybe. Who knows?" while Talia presses. And the confirmed loser
behaviour is the explaining version — RCPI5650's voice arrives at B18 and explains ("The Moon Goddess has
awakened you, child… Soon your mate will come"), which `keep_FITP-altitude_collapse_servant_montage.md`
row 3 kept as "the real fault".

### Corrected statement
> The voice may arrive inside the Q1 and may give its name. What no winner lets it do is **answer**. The
> cut lands inside the introduction — before the orientation ("you are a child of the Moon Goddess, you
> are a warrior"), before any account of what the power is, and before Talia's question is satisfied. The
> listener crosses into the base holding exactly one question: what this voice is and what it enables.

**Evidence:** 4 distinct concepts at most (T2 counted as 2 — RCPI3963/RCPI4013 are near-twins, RCPI4093
distinct; T3 = 1 by its own declaration; RCPI4272 = 1), plus one loser concept (RCPI5650) on the
explaining half. **Actionable as corrected** — it names the cut position, which a writer can place.

---

## Seed D2 — ALTITUDE COLLAPSE INTO DUNGEON

### Verdict: **DOES NOT HOLD.** Its central claim is contradicted by every winner that merges here.

The seed's rule is: "the Q1's climactic moment must be its terminal beat or its terminal condition at
merge," and a Q1 that "descends through multiple servant-routine beats before merge cannot recover."

**In every winner in this region the power activation is NOT the terminal beat.** One de-escalation beat
always sits between the peak and the voice:

| Winner | Peak | The beat after it | Terminal beat |
|---|---|---|---|
| RCPI3963 | B12 time-freeze, Marcy's hands burned | B13 gratitude prayer, listener "quiet relief threaded with anticipation" | B14–B15 the voice |
| RCPI4013 | B16 power | B17 "Left alone and unexpectedly unharmed, Talia thanks the Moon Goddess out loud" — listener "Quiet hope" | B18 the voice |
| RCPI4093 | B14 power | B15 Marcy "punches her in the stomach, and flees — leaving Talia alone, shaking and sobbing on the dungeon floor", then **B16 "After serving dinner under Edward's murderous glares and finally collapsing into bed"** | B16 the voice |
| RCPI4397 | B15 time-freeze, Marcy's hands burned | — | B16 the voice |
| RCPI5030 | B14 power | B15 "Marcy threatens to kill Talia … punches her in the stomach, and storms off; alone again, Talia whispers thanks to the Moon Goddess" | B16 the voice |
| RCPI4272 | B25–B26 power | B26 "she whispers thanks to the Moon Goddess for the 'miracle' and notes she feels calmer, if exhausted" | B27 the voice |

**RCPI4093 B16 is the seed's forbidden construction, done by a winner** — a servant-routine beat (serving
dinner under Edward's glares) placed between the power peak and the merge. And it is not an accident:
`rel_FITP-T2.md` §7 pt 1 makes it a **delivery requirement** — "Talia's social standing is exactly what it
was at beat one" — which two independent passes today recorded as a DROP on exactly this fault
(`keep_FITP-altitude_collapse_grateful_retreat.md` row 3, `keep_FITP-altitude_collapse_servant_montage.md`
row 2). The post-peak gratitude prayer is likewise a winner beat in 2 of 3 T2 winners
(`grateful_retreat` row 1, DROP), and the near-death float that this family of entries also called a
collapse is carried by 2 of 3 T2 winners (`keep_FITP-near_death_float.md` rows 1–5, all DROP).

The one winner whose peak IS its last beat is RCPI2122 (V1) — time stops, Marcy is blasted backward, cut.
So **both arrangements are winner behaviour**, which is what kills the seed as a requirement in either
direction.

### What survives, narrowed
> Between the power firing and the voice arriving, winners spend **exactly one beat**, and it is the same
> night. No winner states elapsed time in that gap (RCPI3963 B13→B14, RCPI4013 B17→B18, RCPI4093
> B15→B16 — verified as the single surviving KEEP in `grateful_retreat` row 9, and again in
> `servant_montage` rows 1 and 6). The aftermath beat may be a prayer, a collapse, or a servant chore; what
> it may not be is a multi-period time-skip, a run of several routine beats, or a state the listener reads
> as settled.

**Evidence:** 4 concepts for the "one beat, same night" version; the contradiction of the seed as written
is carried by RCPI4093 alone on the servant-routine clause and by all six on the terminal-beat clause.

---

## Seed D3 — ROMANTIC TRACKING OVERRIDE

### Verdict: **HOLDS BUT MIS-STATED** — true as an exit rule, false as a dominance rule.

The state the seed forbids — the romantic thread being live and forward-facing at merge — is present in
the winners. `rel_FITP-T2.md` §7 pt 6: "The mate relationship is live and one-directional — Damon is
committed and searching (RCPI3963 B8, RCPI4013 B11) while Talia does not know he exists." In T3 the
recognition is live and misattributed to Marcy. And dual-thread tracking is explicitly a winner listener
state — RCPI3963 B7's listener column reads "the listener now holds two threads clearly about to
collide" (`servant_montage` row 4, DROP).

What no winner does is **exit on it**. In all six the terminal beat is the voice, and the terminal
question is the voice's identity. `rel_FITP-T2.md` §6 is explicit for the Damon↔Talia handover: "Entry
and exit: completely absent from the page. Neither script returns to Damon after the mirror beat." The
confirmed loser behaviour is the exit version — RCPI5363 ends on the Damon delegation announcement, kept
as a genuine fault because no winner in this shape exits there (`grateful_retreat` rows 11–12).

### Corrected statement
> The romantic thread may be live, and in most winners it is. What decides the arrival is the **last beat**:
> the Q1's final beat is the voice, and the question the listener carries across is the voice's. A Q1 whose
> final beat belongs to Damon — his approach, his search, his arrival announced — hands the base the wrong
> question, however charged that beat is.

**Evidence:** 4 concepts on the winner side, 1 loser concept (RCPI5363). **Actionable as corrected** — the
original told a writer to suppress a thread the winners run; the correction tells them where to put it.

---

# FITP-E — Servant Life Entry

## Seed E1 — SYLVIE UNKNOWN

### Verdict: **HOLDS BUT MIS-STATED** — the requirement is real; the merge point is not separate.

The claim is that a Q1 ending before Sylvie's introduction leaves "Thank Goddess for Sylvie. She keeps me
going" naming a character the listener cannot place. Against the two winners nearest a true FITP-E
handover the requirement is met: RCPI4907 B18 has Talia asking whether Sylvie is her guardian angel and
Sylvie deflecting; RCPI4272 B27 has her named and mid-declaration. RCPI5030 B16 names her at the cut.

But **no winner in the corpus cuts after the Sylvie conversation closes.** All six in this region cut
*inside* the first contact scene. Two of them (RCPI4093, RCPI4397) cut before the name exists at all —
and those are winners. So FITP-E is not a separate arrival state in the winner corpus; it is the FITP-D
handover read one or two beats later, and the thing that varies between the two is **where inside Sylvie's
introduction the cut lands**, not whether Sylvie is known.

### Corrected statement
> There is no winner that hands over between Sylvie's conversation and the six weeks. A Q1 aimed at the
> six-week sequence lands in the same place as one aimed at "Hello!" — inside the introduction. If the
> base is to open on "Thank Goddess for Sylvie," the name must have been spoken in the Q1's final beat
> (RCPI4907, RCPI4272, RCPI5030, RCPI3963, RCPI4013); if it has not, the arc is a FITP-D arrival and
> should be read against that entry instead.

**Evidence:** 3 concepts (T2 ×2, T3 ×1) plus RCPI4272. The claim that the base's opening line fails
without the name is **not directly tested** — no winner tries it, so the failure is inferred from the base
text, not observed. Say so when using it.

---

## Seed E2 — POWER SPENT

### Verdict: **HOLDS BUT MIS-STATED** — three of its four named elements are winner requirements.

The seed lists the George incident's structure and forbids "any version of this": *a named aggressor
physically threatening Talia · Sylvie taking full voice-and-body control · a physical response in Talia's
hands · the aggressor backing down.* Read against the winners, element by element:

| Element | Winners |
|---|---|
| a named aggressor physically threatening her | **Required.** Marcy presses thumbs toward her eyes in RCPI4397 B15, RCPI5030 B14, RCPI4272 B25, RCPI2122's final beat ("Marcy grabs Talia's face, thumbs pressing her eyelids") |
| a physical response in Talia's hands | **Required.** RCPI4397 B15 "Talia's hands glow violet, and when time resumes, her touch has burned Marcy's hands"; RCPI2122 "Violet light blazes across Marcy's terrified face" |
| the aggressor backing down | **Required.** RCPI4093 B15 and RCPI5030 B15 — Marcy threatens to kill her, punches her in the stomach, flees/storms off; RCPI4272 B26 "shrieks and stumbles back … and flees" |
| **Sylvie taking voice-and-body control** | **Absent from every winner** — structurally, because the voice has not arrived yet. It arrives in the terminal beat |

So the seed forbids the shape's own engine and then names, as one item in a list, the single thing that
actually discriminates. The real constraint is two-part and is stated plainly in `rel_FITP-T2.md` §7 pt 5:
"It has fired exactly once, involuntarily, in each script (RCPI3963 B12, RCPI4013 B16, RCPI4093 B14). She
cannot summon it and no beat shows her trying." The confirmed loser behaviour is a **second** firing and a
firing **aimed at the wrong person** — RCPI5363 fires twice (B16 candlestick, B25 time-freeze) and fires at
Edward rather than Marcy (`grateful_retreat` supplementary rows, both KEEP).

### Corrected statement
> The power fires **once**, **involuntarily**, **at Marcy**, and **in answer to her hands going for
> Talia's eyes**. The listener crosses into the base with it proven and uncontrolled. Two firings, a
> firing Talia aims, or a firing directed at Edward is what no winner does. The voice must not have acted
> through her body, because the voice has not finished introducing itself.

### Resolved per shape — "the power must not be spent" is not one claim
The seed prompt's doubt is correct and the answer is that this is a **merge-point** rule conditioned on
the shape that reaches it, not a FITP rule:

- **FITP-T2 / T3 / T4-RCPI4272 (this merge region):** the power must be **proven and unspent as a
  relationship** — one involuntary firing, the voice not yet acting. Spending it further breaks the
  arrival.
- **FITP-T5 (merges at FITP-pre-A):** the opposite. `keep_FITP-power_destroyed.md` records T5's engine as
  "recognition → confiscation → punishment", and its §7 pt 5 makes the ally's **failure** a requirement —
  "Sylvie accompanies every blow and stops none (RCPI5761 b15)", "can only whisper during the beating
  (RCPI3713 b12)", and "an ally with agency dissolves the handover". Destroying the power on screen is
  what that shape is.
- **FITP-V1 (RCPI2122):** fires once, involuntarily, at Marcy — and that firing is the terminal beat.

**Evidence:** 4 concepts for the once-involuntarily-at-Marcy version; the per-shape split rests on T5's
four winners plus RCPI4027. **Actionable as corrected.**

---

## Seed E3 — HOPE DESTROYED

### Verdict: **HOLDS BUT MIS-STATED** — its first component is a winner requirement.

The seed forbids a combination: (1) Talia's will to survive shown extinguished, AND (2) Sylvie's
sustaining function shown to fail or be absent.

**Component (1) is required.** `rel_FITP-T2.md` §5 makes "despair deep enough to welcome death" a tread of
the staircase, and two of three T2 winners carry the beat: RCPI4013 B13, near-death limbo, "unsettling
calm bordering on relief at the idea of death"; RCPI4093 B10, floating darkness, "numb despair edging
toward an unspoken death-wish". `keep_FITP-near_death_float.md` dropped five separate faults built on this
beat, including its position on the far side of the arc's high point.

**Component (2) is absent from this region's winners** — but only because Sylvie arrives in the terminal
beat and has not yet had the chance to fail. And in **FITP-T5** her failure is a stated delivery
requirement (§7 pt 5, quoted above). So neither component is independently forbidden anywhere; only their
conjunction at this particular handover is unobserved, and it is unobserved for a structural reason rather
than an aesthetic one.

### Corrected statement
> At the Sylvie handover the alliance is **brand-new and untested** — it has spoken once, answered nothing,
> and done nothing. Talia's despair should be total; that is the tread the voice arrives onto. What cannot
> be in place is a *prior* version of the alliance that the listener has already watched try and fail,
> because the base's "Thank Goddess for Sylvie. She keeps me going" is the alliance's first claim, not its
> second.

**Evidence:** 3 concepts on the despair-is-required finding; the conjunction's absence is 4 concepts of
silence, which is weak evidence — no winner attempts it, so nothing shows what would happen.
**Actionable as corrected**; as written, a writer following it would cut a required beat.

---

# FITP-F/G — Delegation Week / Suite Encounter Entry

**One winner merges here: RCPI3362 (FITP-T4, q1 34.8%), "the late Damon-encounter merge".** One script,
one concept, **provisional**, and carrying the label caveat in §0. Its last two beats, verbatim:

> **b14** — "Over the following days her transformation spreads — both eyes turning violet and her hair
> shifting from copper to silver — while she disguises herself with a cap and sunglasses and continues
> working, **avoiding Damon at all costs**."
>
> **b15** — "Talia returns to the nursery to see the pups and **comes face-to-face with Damon for the
> first time; they exchange names**, and as he compliments her strange eyes and reaches to brush her hat
> aside, **electricity passes between them**, cut off mid-reaction as the text ends." Emotion: "Talia's
> breathless, disbelieving wonder — daring to feel seen and beautiful for the first time in her life."
> Listener: "Peak lean-in … cut at the height of first real contact."

## Seed F/G-1 — PREMATURE ENCOUNTER

### Verdict: **DOES NOT HOLD** on the only winner that merges here.

The seed forbids "a scene where Damon and Talia occupy the same space with mutual awareness before the
suite encounter". RCPI3362 b15 is that scene, at maximum: same room, face to face, names exchanged, a
compliment, a hand reaching for her hat, electricity between them — and it is the Q1's **final beat**.
`rel_FITP-T4.md` §7 pt 3 permits it explicitly, calling "exchanged only names (RCPI3362 beat 15)" the
ceiling: "Anything warmer than that at the handover breaks the base's later first-encounter scenes."

So the wall is not "no prior encounter". It is **no prior warmth, no name for what she is to him, and no
claim**, which is also where the canon line sits (Talia must not feel warmth toward Damon before meeting
him in the base) — and RCPI3362's "daring to feel seen and beautiful" is already at that line and should
be flagged as such rather than cited as licence.

### Corrected statement
> One winner hands over having already put Damon and Talia in the same room, face to face, with names
> exchanged and a charge between them, cut mid-reaction. What it does not do is let him claim her, name
> what she is to him, or give her a reason to expect him. A prior encounter does not disqualify the
> arrival; a prior *understanding* does.

**Evidence:** 1 concept, provisional. Do not present either the seed or this correction as established.

## Seed F/G-2 — ALTITUDE COLLAPSE

### Verdict: **HOLDS (weak, n=1 concept, provisional)** — but not for the reason it gives.

RCPI3362's climactic beat IS its last beat: the listener column reads "Peak lean-in … cut at the height of
first real contact." Nothing descends after it. So the seed is not contradicted here.

But its stated mechanism is wrong in the same way D2's is. RCPI3362 b14 is precisely a several-days
servant-routine beat — transformation spreading, cap and sunglasses, "continues working" — placed
immediately before the peak. Routine beats are not the fault, and at this entry point they are what
installs the servant posture the base's opening requires ("pure servant-compliance mode"). The fault, if
there is one, is ending on one.

### Corrected statement
> The Q1's highest-charge beat is its last beat. Routine and servant-life beats before it are fine and are
> how the winner sets up the compliance posture the pantry approach needs; what the arc cannot do is put
> one of them last.

**Evidence:** 1 concept, provisional. Held as "not contradicted by one script", never as confirmed.

## Seed F/G-3 — AWARENESS CONTAMINATION

### Verdict: **DOES NOT HOLD** on the only winner that merges here.

The seed requires Talia to approach with no specific awareness that Damon is personally significant, and
forbids "a moment where Talia decodes her own physical or emotional response to his scent or presence as
personal and specific". RCPI3362 b14 has her "avoiding Damon at all costs" — a deliberate, specific
avoidance of this one man — and b15 has her reading his attention to her eyes as being "seen and
beautiful for the first time in her life". Both are the forbidden state, in a winner, in the last two
beats before the merge.

What the base actually needs is narrower and is about the **task**, not about Damon: the pantry approach
must be ordinary work she expects nothing from.

### Corrected statement
> Talia may know Damon is dangerous to her and may be actively avoiding him. What the arrival needs is
> that **the door is not about him** — the approach is the last chore on a list, entered on the assumption
> that the room is empty. Awareness of the man is survivable; anticipation of the room is not.

**Evidence:** 1 concept, provisional, and the correction's second half is inferred from the base text
rather than observed in a winner — no winner's Q1 shows the approach at all.

---

# CLOSING LIST

### Carry forward as written — 1
- **F/G-2 ALTITUDE COLLAPSE** — the terminal-beat-is-the-peak claim only. Weak: 1 concept, provisional,
  and its stated reason must be replaced (routine beats before the peak are a winner behaviour).

### Carry forward corrected — 5
| Seed | What changes |
|---|---|
| **D1 POWER DISCLOSED** | the voice may arrive and may be named; it may not **answer**. Cut inside the introduction. |
| **D3 ROMANTIC TRACKING OVERRIDE** | an exit rule, not a dominance rule. The romantic thread may run; the last beat may not be Damon's. |
| **E1 SYLVIE UNKNOWN** | no winner hands over between the Sylvie conversation and the six weeks; FITP-D and FITP-E are one region. |
| **E2 POWER SPENT** | once · involuntarily · at Marcy · in answer to the hands going for her eyes. And it is a per-shape rule: FITP-T5 destroys the power on screen by design. |
| **E3 HOPE DESTROYED** | total despair is a **required** tread; the only constraint is that the alliance be new and untested at the cut. |

### Dropped — 3
- **D2 ALTITUDE COLLAPSE INTO DUNGEON** — contradicted by all six winners in the region on its terminal-beat
  claim, and by RCPI4093 B16 on its servant-routine claim. Replaced by the narrow surviving version: one
  aftermath beat, same night, no elapsed time.
- **F/G-1 PREMATURE ENCOUNTER** — contradicted by RCPI3362 b15.
- **F/G-3 AWARENESS CONTAMINATION** — contradicted by RCPI3362 b14–b15.

### Untestable — 0, with one qualification
Every one of the three merge points has at least one winner handing over into it, so none is untestable
outright. But **FITP-E has no winner that cuts after Sylvie's conversation closes** — its seeds were
tested against the three winners that cut inside it, and that is the nearest available baseline rather
than a true one. And **FITP-F/G rests on a single script**, so all three of its verdicts are provisional
in the strict sense: one concept, one data point.

### Evidence strength, counted in distinct Q1 concepts
- **FITP-D / FITP-E region: at most 4 concepts.** FITP-T2 counted as 2 (RCPI3963 and RCPI4013 are
  near-twins in beat sequence; RCPI4093 is distinct — no Damon, voice unnamed at the cut). FITP-T3
  counted as **1**, by that file's own declaration. RCPI4272 counted as 1. RCPI2122 not counted — merge
  point inferred.
- **FITP-F/G: 1 concept, provisional.**
- Loser-side support, where cited, is 1 concept each (RCPI5650, RCPI5363, RCPI5345, RCPI4027) and is
  reported as "not contradicted", never as confirmed.

### Accuracy
Every character-action pairing above is quoted from a beat table read directly in this pass
(`RCPI3963`, `RCPI4013`, `RCPI4093`, `RCPI4397`, `RCPI4907`, `RCPI5030`, `RCPI3362`, `RCPI4272`,
`RCPI2122`, `RCPI3295` — final two beats of each) or from `rel_FITP-T1..T5`, `rel_FITP-V1`,
`rel_FITP-V2` §7, `base_anchors.md`, `winner_templates.md` MERGE TARGETS, and today's `keep_*` files.
Three pairings are flagged as unverified: **RCPI2122's merge point** (inferred from §7 and its final
beat's `merge` label, not recorded anywhere), **RCPI3362's merge point** (a label in `rel_FITP-T4.md`,
resolved to FITP-G because the base has no nursery scene), and **the T2 twin-pair concept count** (judged
from beat-sequence similarity, not from a declared concept statement as T3 has).
