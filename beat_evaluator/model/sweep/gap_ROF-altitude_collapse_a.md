# Relationship gaps — `ROF — altitude_collapse`, scripts 1–4 of 8

Entry under test: `### ROF — altitude_collapse`, `beat_evaluator/model/failure_signatures.md` lines **395–514**.
Losers read in full (all beats, all three columns) from `beat_evaluator/data/beat_tables/`:
**RCPI3621** (17 beats, q1 22.6%, PS 3) · **RCPI1865** (22 beats, q1 55.0%, PS 2) ·
**RCPI3543** (18 beats, q1 27.4%, PS 2) · **RCPI6163** (28 beats, q1 34.5%, PS 1).

Beat citations are positional in the beat-table file (B1 = first beat object). No beat is carried
from one script into another. `fault_ROF-altitude_collapse.md` and `ruletest_ROF-altitude_collapse.md`
were **not read** — both are documented as having analysed the wrong scripts.

---

# PART 0 — SHAPE ASSIGNMENTS (new; no prior assignment existed)

These four losers do **not** share one target shape. Three different shapes are in play. The entry
itself says so at line 498 ("Scripts in this cluster do not share a single template they are
attempting") — and that is correct. But the entry's own routing advice at line 502 sends the
scent-response arcs to Template E and the past-life arcs to Template A, and **that routing is wrong
for two of these four.**

| Script | CPI (brief) | **Assigned shape** | Deciding beats | Confidence |
|---|---|---|---|---|
| RCPI3621 | $8.96 | **ROF-A** (Myth-Birth + Sacred Act + Pre-Answered Prayer) | B10–B11 Goddess visits unbidden and promises a mate "coming very soon" · B16 she holds the promise by will alone · B17 Damon's name spoken for the first time, she has never heard it, the two never meet | High |
| RCPI1865 | $11.12 | **ROF-C** (In-Media-Res Inciting Collision + Damon Compulsion Trail) | B20 Anna forces the towel errand under threat · B21 Talia opens the door on Marcy with Damon · B22 bond fires in Damon, he shoves Marcy away, demands "Who was that girl?" | Very high — near-literal |
| RCPI3543 | $7.33 | **ROF-E, concept E-2** (severed bond / reincarnation) | B1–B6 a Council coerces Cassandra into severing the bond a century earlier · B13 the Council steers Damon to Red Moon · B16/B17 he crosses the boundary and her body receives it · B18 Marcy's raised hand as the Q1 cuts | Very high |
| RCPI6163 | $7.25 | **ROF-E, closest to concept E-3** (pain/signal across distance; no Oracle) | B13 scent reaches Damon's wolf, "Mine" — bond, never attraction · B17 he acts on it inside the Q1 (the E-3 reversal) · B19–B21 Marcy's accusation makes Edward her instrument · B27/B28 leads on the same ground, different floors | High |

### The ROF-E default error, checked rather than assumed

The known systematic fault in this corpus is that entries default to ROF-E, whose defining rule is
that **the two leads never share a scene at any beat, including the last one.** Both ROF-E
assignments above were tested against that rule specifically before being written:

- **RCPI3543 — passes.** In the present-day thread they are never in a room. B16 puts Damon on Red
  Moon soil; B17 puts Talia in the kitchen freezing mid-step as her bucket hits the floor; B18 ends
  the Q1 with Marcy's jeweled hand raised. That is ROF-E's "in time but not yet in space," and it is
  beat-for-beat what RCPI3190 does at its own b12/b13. They *are* together in B2–B6 — both chained in
  the severing chamber, Talia screaming "No!" and Damon roaring "Talia!" — but that is the E-2
  prologue, which RCPI3190 and RCPI3328 also stage with both leads present, a century before the
  present-day thread. So the shared scene is inside the shape, not a violation of it.
- **RCPI6163 — passes, emphatically.** B27 has Damon at the welcome feast upstairs; B28 has Talia in
  the kitchens below "dreaming only of the scraps she might scavenge when it is over." They are
  separated by a floor and a social category, and the Q1 ends there. Not one beat puts them in
  contact.

### The two assignments the entry gets wrong, and why it matters

- **RCPI3621 is not a Template-E / ROF-E arc and is not an ROF-F arc.** Damon does not appear in a
  single beat. There is no Damon POV, no wolf, no scent, no compulsion, no search. ROF-E's leg (c)
  must run through Damon's wolf in every file; RCPI3621 has no Damon-side thread at all to run it
  through. What it has instead is ROF-A's vertical arrangement: a Goddess above the whole board who
  acts for Talia, a dispatched instrument the listener is told about, and no relationship between
  Talia and Damon of any kind. Line 502 of the entry would route it to Template A on the basis of
  "prophecy, cosmic origin, or birth-marking" — that lands on ROF-A, which is right, but by accident,
  and the entry never uses the routing to read the arrangement.
- **RCPI1865 is ROF-C and nothing else.** The entry never considers it. Its final three beats are
  ROF-C's signature staging reproduced almost verbatim — Anna's coerced towel errand, the doorway
  onto Marcy and Damon, "Who was that girl?" — which is exactly why its arrangement breaks are
  legible: the shape it is reaching for is unambiguous.

---

# PART 1 — THE RELATIONSHIP POINTS

Extracted from parts 1–5 of each assigned shape file. Part 8 (WHAT BREAKS THIS SHAPE) was not used
as a source.

## ROF-A (for RCPI3621) — `rel_ROF-A.md` lines 9–114

- **A1** One power sits outside the hierarchy entirely: the Goddess acts for Talia, answers before being asked, and cannot be petitioned by anyone else.
- **A2** Cruelty comes *across* the hierarchy, from rank-equals who have wolves and nothing else over her — conducted as sport, not war.
- **A3** The law outranks every person in it: no individual has to decide to kill her.
- **A4** Nobody is below Talia; there is no downward direction on the board.
- **A5** Nobody owes Talia anything and no character ever says otherwise. She believes she owes the Goddess and has no standing to ask for anything; she apologises for asking before she asks.
- **A6** Talia is invisible to Damon; Damon is invisible to Talia; the pack is blind to the Goddess's involvement.
- **A7** The triangle does not run. Leg (a) present in the final beat only; leg (b) absent — Marcy and Talia have no relationship; leg (c) absent.
- **A8** What runs instead is vertical and three-part: Talia petitions from the floor → the Goddess has already dispatched Damon → the listener is the only party holding both ends. The pre-answered prayer is revealed in the **final beat**.
- **A9** Damon is the Goddess's instrument and arrives **pre-compromised** — dangerous, engaged elsewhere, and cruel. He is not a romantic party.
- **A10** The Q1's tension is between the purity of the ask and the brutality of the answer, across a gap no character can see across.
- **A11** Talia never holds that Damon exists or that her prayer was answered; at the handover she has only an atmospheric hint she does not dare believe.
- **A12** At the handover the listener is ahead of every character, including the Goddess in one respect: the listener has heard Damon's voice and knows the answer is unworthy of the prayer.
- **A13** Harm arrives from above (the law, the pack as a body, Edward's predatory desire), from her own level (peers with wolves), and from her own body — her wolflessness and heat are *causes* of the violence. Marcy and Damon apply no pressure.
- **A14** The threat rises fast to a ceiling and is then **withdrawn without her defeating it**.
- **A15** The real escalation is internal and in four steps: self-worth to its floor → faith rises (the only upward step) → the ask escalates **by getting smaller** → the price she will pay escalates to everything.
- **A16** Her worth never rises. Only her faith does.

## ROF-C (for RCPI1865) — `rel_ROF-C.md` lines 12–138

- **C1** Damon is accountable to nobody inside the pack; a single word from him reverses a scene.
- **C2** Four tiers, and Talia is beneath the bottom one — the bottom of the hierarchy has its own hierarchy (Anna), and Talia is under it. Her silent wolf is not low status but exclusion from the species.
- **C3** Marcy → Talia and Anna → Talia both carry total impunity, never answered for. Nobody can touch Marcy except Damon, and Damon is the only character who never uses power against Talia.
- **C4** The debt runs one way: the host pack owes Damon an alliance and pays in daughters. Damon owes nobody.
- **C5** Talia is invisible to Damon until the inciting moment, and invisible to Marcy *as a rival* until his attention lands. **Nobody is looking out for Talia — no friend, no ally, no protector, and none exists off-page.**
- **C6** All three legs present, in this order: harm first → the promised match second → the bond third.
- **C7** Leg (c) detonates **inside leg (a)'s own staging** — Talia opens a door on Marcy servicing Damon, in the instant she turns to run from both. That one staging fires the bond, makes her a witness who must be punished, converts Marcy from tormentor to rival, and makes her flight rational.
- **C8** Damon's own wolf is a separate party that **rebukes him**, delivering Talia's point of view to him before Talia can. It is the only mechanism by which Damon becomes worth wanting inside the Q1.
- **C9** Talia's own wolf is written as abandonment by a second party, not as a condition.
- **C10** Bond secrecy holds absolutely: Talia does not know at the handover, and Marcy never learns it is a bond — she reads it as rivalry.
- **C11** Damon does not have her name at the handover and asks for it; Marcy does know who she is. The woman who wants her destroyed can find her and the man who wants to protect her cannot.
- **C12** Four distinct sources of harm: Marcy's personal violence with an object that carries a class statement · Anna's **coerced errand**, which is why the collision never reads as coincidence · structural harm (silent wolf, hunger) · Damon's attention as an unintentional hazard.
- **C13** Track A: absorb → ritualise → keep an object that is a wound → **amputate hope before it forms** → one involuntary crack of wanting → fear the ceiling will lower → forced forward → expect death. The involuntary crack cannot be skipped.
- **C14** Track B: involuntary recognition → command → **correction by the wolf** → restraint chosen over pursuit → rejection of Marcy, then compulsion overriding restraint. The Q1 closes on a man losing an argument with himself.

## ROF-E (for RCPI3543 and RCPI6163) — `rel_ROF-E.md` lines 22–347

- **E1** A Council/Elders body sits above everyone: it can coerce an Oracle and direct an Alpha's travel, but cannot make Damon take a mate — and he refuses.
- **E2** In E-2 the Council outranks and coerces the Oracle; she performs the act and then **vanishes**, appearing in no present-day beat.
- **E3** Marcy → Talia at no cost, in every file. In E-2 her only act is a gloat and the physical harm is dealt by unnamed peers.
- **E4** Nobody lays a hand on Damon except the Oracle; in E-2 his suffering is a century old and happened while he was a chained prisoner, not an Alpha.
- **E5** Nobody owes Talia anything in the present day; no character protects her or is shown to have failed her — which is why nobody intervenes.
- **E6** Talia is invisible to Damon at every beat including the last. **Marcy is invisible to Damon too — he never names her.**
- **E7** Legs: (a) present but one-sided, Damon never acknowledging it · (b) present · (c) present as **bond**, absent as **attraction** — it runs through the wolf, never the man, and no file gives Damon a line of desire, curiosity, or feeling about Talia as a person.
- **E8** The rival's claim is never contested because it is never heard. The triangle is not two women competing for a man — it is **one woman announcing a victory to her servant, over a man who does not know she exists.**
- **E9** The two leads never share a scene, at any beat, including the last: brought onto the same soil and still kept out of the room.
- **E10** Three substitutes for the meeting, at least two per file: a **simultaneity beat** where the body is the point of contact · a mirrored image across the cut · a **third party who holds both ends**.
- **E11** Direction of the crossing signal: Damon → Talia in E-2 (so he learns nothing and does not move); Talia → Damon in E-3 (and only there does Damon act inside the Q1).
- **E12** In E-2 the Oracle's absence is what makes the pull unexplainable — nobody left alive in the scene could tell either lead what is happening to them.
- **E13** The listener is the only party present in both threads, and that gap is where the suspense lives.
- **E14** At the handover Damon knows nothing consciously (his wolf knows) and Talia knows nothing (a pulse, golden eyes, an unexplained scar). Marcy knows only that she is the intended match.
- **E15** Harm from above (Marcy, Edward) and from her own level (peers). From below: nobody.
- **E16** Talia's relation to Marcy is rank in E-2 and family in E-3 — and E-3 is the only concept with a **fabricated crime**, which makes the pack's Alpha into Marcy's instrument.
- **E17** Escalator 1 (defiance buys more harm) is a single step or absent in E-2.
- **E18** Escalator 3 runs in all five: her relationship to her own worth goes **down** before anything lifts it; **the lift is always external and unexplained; she does not trust it; and no file ends her arc on the lift.**
- **E19** In E-2 the abuse neither transports her nor transmits to Damon, so the **Council must supply the motion** and Marcy's role shrinks to a gloat.

---

# PART 2 — THE TABLE

| Point | Broken by | Beats | Named in lines 395–514? | Verdict |
|---|---|---|---|---|
| **A2** cruelty across the hierarchy, as sport | RCPI3621 | B1, B2, B13, B15 — every act is Alpha Edward's; the Omegas above the pit are terror-stricken fellow victims | No | **GAP** |
| **A3** the law outranks every person | RCPI3621 | B2 — a personal death sentence staged as spectacle, no law invoked | No | **GAP** |
| **A5** nobody owes Talia; she has no standing to ask | RCPI3621 | B3, B4, B8 — she holds the secret of *why* Edward fears her, and he must reckon with it | No | **GAP** |
| **A8** the petition, and the answer revealed in the final beat | RCPI3621 | no beat contains a prayer; B10–B11 the Goddess arrives unbidden and promises aloud, seven beats early | Partly — beats 10–11 are named, as a "recovery attempt" | **GAP** |
| **A9** Damon arrives pre-compromised | RCPI3621 | B11, B16, B17 — he is pure deliverance; no line, no engagement, no cruelty | No | **GAP** |
| **A10 / A12** the listener holds the brutality of the answer | RCPI3621 | B17 — listener and Talia hold the same thing: a name neither can attach to anyone | No | **GAP** |
| **A15** the ask escalates by getting smaller; the price rises to everything | RCPI3621 | absent — there is no ask | No | **GAP** |
| A1, A4, A6, A7, A11, A13 (partly), A14, A16 | — | — | — | not broken |
| **C5** no protector exists, on-page or off | RCPI1865 | B6 rescue and CPR · B14 he agrees to the marriage · B15 blood bond · B16 named Luna, Caden kneels to her | No | **GAP** |
| **C6 / C7** harm → match → bond, with the bond inside the match's staging | RCPI1865 | B7 — the bond fires at a rescue, before any match is established; B21–B22 re-fires it in the correct staging but as a repeat | Partly — "multiple peaks", "a second Q1 arc inside the first" | **GAP** |
| **C8** the wolf rebukes Damon and carries her POV to him | RCPI1865 | absent from all 22 beats; B8 he runs from her and nothing corrects him | No | **GAP** |
| **C10** bond secrecy holds absolutely | RCPI1865 | B13 she says it aloud · B15 blood bond performed · B16 declared Luna before Caden · B17 sorcerers erase it | Named as event, not as fault — "memory wipe", "Caden declares war" | **GAP** |
| **C13** hope amputated before it forms; one involuntary crack | RCPI1865 | B14 she asks aloud and is granted it · B16 she is elevated · B18 it is deleted below her starting baseline | Partly — the erasure is named as complexity load | **GAP** |
| **C14** the Q1 closes on a man losing an argument with himself | RCPI1865 | B22 — it closes on him asking a question; no command, no wolf correction, no chosen restraint, no compulsion walk | No | **GAP** |
| C1, C2 (partly), C3, C4, C9 (absent, minor), C11, C12 | — | — | — | not broken |
| **E18** the lift is unexplained, untrusted, and the arc does not end on it | RCPI3543 | B8 the narrator promises the listener outright · B11 the narrator names her the most powerful Luna | No | **GAP** |
| E1, E2, E3, E4, E5, E6, E7, E9, E10, E11, E12, E13, E14, E15, E16, E17, E19 | RCPI3543 | — | — | not broken |
| **E6 / E7(a) / E8** Marcy invisible to Damon; her claim never heard | RCPI6163 | B16 — he privately assigns the bond to Marcy by name; B17 he travels to Red Moon on that assignment | No | **GAP** |
| **E10** a third **party** who holds both ends | RCPI6163 | B6, B8, B11, B13, B14 — the role is filled by the portrait, an object that cannot speak; consequence at B16 | Named as the arc's subject, never as the arrangement role | **GAP** |
| **E14 / E18** her body receives the crossing signal near the handover; a lift she cannot trust | RCPI6163 | B3–B8 her only reception, then silence for twenty beats; B22 "It never mattered"; B24 she closes the book before the prince arrives; B28 scraps | Partly — beats 19–28 are named as "the descent" | **GAP** |
| E1/E2 (absent by design in E-3), E4, E5, E9, E11, E12, E13, E15, E16, E17 | RCPI6163 | — | — | not broken |

---

# PART 3 — THE GAPS

## G1 · The peak is not a peak — RCPI3621 moves the shape's centre from the last beat to the middle, and nothing is left in the last beat

**What the arrangement requires (A8, A10, A12).** ROF-A is not a story about two people. Its whole
held tension sits in one structural move: Talia petitions from the floor — apologising for asking
before she asks — and then, in the **final beat and nowhere earlier**, the narration breaks ahead of
her to tell the listener that the answer was dispatched before the prayer, has a name, is dangerous,
and is engaged to someone else. Talia never learns any of it. The listener leaves the Q1 holding the
one thing no character holds: *the answer is unworthy of the prayer.*

**What RCPI3621 does instead.** There is no prayer anywhere in the Q1. B2 establishes that Talia
prays — Edward declares her death sentence "publicly as a warning against praying to the Moon
Goddess" — but no beat stages a petition. Instead the Goddess arrives unbidden at B10, names her
("You are my child"), and at B11 promises "a true mate who has waited for her across lifetimes and
is coming very soon." That is the answer, delivered as a spoken guarantee, at beat 10 of 17. By B16
Talia is holding it as faith. Then B17 announces the name — "Alpha Damon is coming!" — and gives the
listener nothing about him: no POV, no line, no engagement to Marcy, no cruelty, no contempt.

**Why this is a relationship break and not a pacing one.** The entry reads beats 10–11 as a
"recovery attempt" that "briefly restores urgency" (line 463) — i.e. as altitude. But the damage is
to the arrangement. Move the pre-answered answer out of the final beat and two things stop working
at once: the listener no longer ends ahead of every character (A12), and the gap between the ask and
the answer disappears because there is no ask (A8, A15). At B17 the listener knows exactly what
Talia knows — a name, no face. The shape's engine was a listener who had met the answer and knew it
was compromised; RCPI3621's listener has met nobody.

**The fix the entry cannot see.** The entry prescribes cutting the descent so the peak lands next to
the merge. Apply that here and beats 12–16 go, which is right — but the Q1 still ends on an
announcement the listener cannot interpret. What ROF-A needs added is the one thing the script never
supplies: a final beat that shows the listener who is coming, in his own voice, being something
other than a rescue.

## G2 · Talia holds leverage over her abuser — ROF-A's board has no such arrow

**What the arrangement requires (A5).** "Nobody owes Talia anything, and no character in the shape
ever says otherwise." Her own stated position is that she owes the Goddess and has no standing to
ask. Nothing runs upward from her.

**What RCPI3621 does.** B3: she "reveals she knows the real, hidden reason behind Edward's cruelty —
it is not her faith but his fear of her." B4 catalogues it: the prophecy that she will become the
strongest she-wolf, the threat she poses to Marcy's power and to the mate bond Marcy coveted. B8,
after the lions retreat: "the man who condemned her must now reckon with what he dismissed." An
arrow now runs from Talia up to Edward — she knows him better than he wants to be known, and he
fears her.

**Why it costs.** ROF-A's listener leans in because *no one on the board owes her anything* — which
is exactly why the Goddess, who is off the board, is the only possible source of help. Give Talia
private leverage over the pack's Alpha and the vertical axis loses its necessity: she has a lever
inside the hierarchy, so the answer no longer has to come from outside it. The entry never mentions
B3–B4; it treats the arc as starting its peak at B5.

## G3 · All harm in RCPI3621 comes down from one named man, so removing him removes the story

**What the arrangement requires (A2, A3, A13).** Harm reaches Talia from three directions and the
two that matter are *sideways* and *systemic*: rank-equal Omega girls who have wolves and hunt her as
sport, and a Blood Moon law that makes her killable on a date so that no individual has to decide
anything. Her own body is the third source — the wolflessness and the heat are *causes* of the
violence, not conditions she endures.

**What RCPI3621 does.** Every act of harm is Alpha Edward's, personally: he kicks her into the pit
(B1), stages the sentence (B2), killed her family and spared her as "mercy" (B13–B14), and when she
survives he brings in Cassandra the Seer to bind her powers (B15). The Omegas above the pit are
"terror-stricken" fellow victims (B2) — there is no peer cruelty anywhere, and no law is invoked.

**Why it costs.** With one author of all harm, the Q1's problem has one solution — remove Edward —
and the arriving Alpha is that solution. That makes Damon a rescue, which is precisely the reading
A9 forbids, and it collapses G1 and G3 into the same fault (see the collapse check). The entry names
Edward only as the face that drains of colour at the peak.

## G4 · RCPI1865 gives Talia a protector, a bond, and a title inside the Q1, then deletes them

**What the arrangement requires (C5, C10, C13).** In ROF-C nobody is looking out for Talia — no
friend, no ally, no protector, and none mentioned as existing off-page. Bond secrecy holds
absolutely: Talia does not know at the handover and Marcy never learns it is a bond. Her hope is
amputated before it forms, and the single involuntary crack of wanting is disguised as a question
about her wolf.

**What RCPI1865 does.** Damon dives into the lake and performs CPR — "Breathe, little one, don't you
fucking die" (B6). The bond snaps at B7. She tells him "I'm not supposed to want you. But I do."
(B13). She proposes a transactional marriage — "I'm not asking you to love me. Just don't leave me
here" — and he agrees (B14). They perform an irreversible blood bond by candlelight (B15). Caden
bursts in declaring war and Damon "announces Talia as Luna of the Dark Howlers Pack before Caden,
who kneels to her" (B16). Then ten hooded sorcerers erase both their memories and drag her back to
Red Moon (B17).

**Why it costs.** The shape's engine is a woman who has never been permitted to want anything and a
listener who can see the rescue she cannot. RCPI1865 grants the want in full, on the page, in her own
words — and then, because the base requires her to be nobody, deletes it. At the handover she is
*below* her own starting baseline: B18 "she doesn't even know what she has lost," B19 "Just another
man who won't see me." The involuntary crack C13 cannot skip is gone, because she has already said
the whole thing out loud and had it taken back.

**How the entry reads it.** Line 465 names every one of these beats — "wedding → George cheating →
prayer → blood bond ceremony → Caden declares war", "the Q1 goes through an entire arc and erases it
before the merge" — and diagnoses **listener bandwidth**: "Multiple-peak scripts overload the
listener's emotional tracking; they arrive at the merge managing complexity rather than carrying
urgency." That is a real observation about attention. It is not the fault. The fault is that the
arrangement the base needs — no protector, no title, no acknowledged bond — was assembled and then
dismantled with a device, and the dismantling is what leaves Talia flatter at the handover than the
shape's Talia ever starts. A writer told "you have too many peaks" will cut a peak. A writer told
"you cannot give her a husband and then erase him — write the Q1 in which she never gets him" will
rebuild the arc.

**Canon exposure, flagged not resolved.** B16 states that Damon announces Talia as Luna *before
Caden, who kneels to her*. The beat does not say Caden is told she is Damon's fated mate, so I am not
claiming that; but a blood bond performed at B15 followed by a public claiming in front of Caden at
B16 sits directly against the standing canon rule that Caden and Maya must never learn Talia is
Damon's mate in any Q1 or merge. The entry mentions Caden once, in the phrase "Caden declares war",
and does not raise it. This needs a human read of the script text, not the beat table.

## G5 · RCPI1865's bond fires at a rescue, and Damon is never rehabilitated

**What the arrangement requires (C6, C7, C8, C14).** The order is fixed: harm first, the promised
match second, the bond third — and the bond detonates *inside* the match's own staging, when Talia
opens a door on Marcy servicing Damon. ROF-C states the exclusion directly: the mate recognition does
not happen at a meeting, a rescue, or a confrontation. And once it fires, Damon's own wolf **rebukes
him** — "You had another woman on her knees in front of you — what did you expect?" — which is the
only mechanism in the shape by which Damon becomes worth wanting inside the Q1. The Q1 then closes on
a man losing an argument with himself.

**What RCPI1865 does.** The bond fires at B7, at a rescue, and Damon's response is to recoil — "No…
not her, not here" — and at B8 to run, "leaving Talia gasping and alone on the lakeshore." No beat
in the script gives Damon's wolf a separate voice. Nothing rebukes him for the flight. The doorway
staging does arrive, correctly built, at B21–B22 — but it is the *second* firing of a bond the
listener has already watched fire, be consummated, and be erased, and it does only two of the four
jobs the staging exists to do: it fires the bond and it makes her flight rational, but no beat shows
Marcy noticing, so Marcy is never converted from tormentor to rival, and no beat establishes a
consequence for having witnessed. The Q1 ends at B22 with Damon "left stunned, demanding 'Who was
that girl?'" — a question, not a man losing an argument with himself.

**Why it costs.** At the handover, Damon's on-page record with Talia is: saved her, fled her, married
her, lost her, and is now in bed with the woman who tried to drown her (B5, B21). ROF-C's Q1 spends
its last three Damon beats earning him — the wolf's rebuke, the chosen restraint, the compulsion —
precisely because the doorway leaves him looking indefensible. RCPI1865 stages the doorway and skips
the earning. The entry does not name Damon's flight at B8 as anything but "the Alpha runs" inside a
descent, and never mentions the wolf's absence.

## G6 · RCPI3543 answers the listener's question at beat 8, in the narrator's own voice

**What the arrangement requires (E13, E18).** The listener is the only party present in both threads,
and that gap — not withheld plot — is the suspense. Talia's worth goes down before anything lifts it;
the lift is always external and **unexplained**; she does not trust it; and no file in the shape ends
her arc on the lift. RCPI3328, the nearest winner to this arc, cuts mid-word on "will their wolves
rem[ember]."

**What RCPI3543 does.** This is otherwise the cleanest arrangement match of the four — E-2 point for
point. The Council coerces Cassandra under threat of exile and stripped gifts (B3); she performs the
severing and vanishes from every present-day beat (B5–B6, then absent); Talia is reborn a wolfless
omega slave with a tattered Cinderella (B9); the harm is a shoulder-slam from an unnamed she-wolf
(B10) and a gloat (B15), with Marcy's jeweled hand raised exactly as the Q1 cuts (B18); the Council
supplies the motion by steering Damon to Red Moon (B13); his wolf searches while the man feels
nothing about her as a person (B12, B16); she carries golden eyes she cannot place (B11) and an
unexplained scar at her collarbone (B14); and the crossing signal runs Damon → Talia, so he learns
nothing and does not change course (B16 → B17).

Then B8 breaks it. The perspective pulls back and the narrator tells the listener directly: "some
bonds were never meant to be broken / prophecy always finds a way back / fate never forgets." The
beat table records the effect in its own listener column — "the injustice will not permanently stand;
the lovers will find each other." B11 adds the second guarantee: the narrator states she "is actually
the most powerful Luna the universe has ever known."

**Why it costs.** E-2's listener holds a *join*, not a promise. The suspense is that these two lives
are one story and nobody in either thread can see it — including the listener, who does not know
whether the wolves will remember. RCPI3543 converts the join into a guarantee before the present-day
thread has begun, and it does so in the voice of the narrator rather than through any character's
body. Everything after B8 is then watched under warranty. The arc's present-day half executes the
shape faithfully, and the shape has already been answered.

**What the entry says about this script.** Nothing usable — see Part 5. Its RCPI3543 paragraph
describes a Moon Goddess dream at beats 10–11 that does not exist in this beat table.

## G7 · RCPI6163 lets Damon name Marcy and assign her his own bond

**What the arrangement requires (E6, E7a, E8).** Marcy is invisible to Damon in all five ROF-E
winners — they never appear in a scene together and **he never names her**, not even in RCPI5981
where he is riding toward his own betrothal and refers only to "his approaching betrothal there."
Her claim on him is spoken only to Talia or in front of Talia, and he has never agreed to it, denied
it, or been told of it on screen. The shape's triangle is "one woman announcing a victory to her
servant, over a man who does not know she exists."

**What RCPI6163 does.** B16: when the scent fades, Damon "forces himself to believe the scent was
Marcy's — 'it had to be, the painting came from Red Moon, the scent came from Red Moon'." B17: he
summons Caden and announces they are going to Red Moon, refusing to say why. So Damon holds Marcy by
name, and he holds her as the answer to the bond. And Marcy's one statement of her claim (B5, "Alpha
Damon will not reject her when he sees her face") is delivered "to no one in particular" — Talia's
recorded response is that "servants do not have opinions" — so it is not staged as a victory
announced over her servant either.

**Why it costs.** Both halves of E8 invert. The claim is no longer uncontested-because-unheard; it is
privately ratified on the wrong evidence by the one man who was never supposed to hear it. That
changes what the listener is holding at the handover: not "he does not know she exists" but "he
believes the wrong woman is his mate and is travelling to marry her on that belief." That is a
different and heavier dramatic irony than the shape runs, and it has a second-order cost — with
Marcy installed as the bond's object in Damon's own mind, his arrival cannot function as the answer
to Talia's thread. B27 confirms it: he arrives, the feast is staged around Marcy, and he is
"surrounded by people whose interest in him is strategic."

**Not named anywhere in the entry.** The entry's RCPI6163 paragraph (line 469) covers the same span
of beats and reads them as length: "the Q1 takes 28 beats to deliver what the PS summarized in four."

## G8 · RCPI6163 replaces the party who holds both ends with an object that cannot speak

**What the arrangement requires (E10, E12).** With the meeting withheld, the shape holds the two
leads together with three substitutes and every winner uses at least two: a simultaneity beat where
the body is the point of contact, a mirrored image across the cut, and **a third party who holds both
ends** — the Oracle, the Council, or the wolf itself. ROF-E is explicit that this is a role and not a
particular character: what the shape needs is "a source of knowledge that neither lead controls," and
a disembodied voice can carry it.

**What RCPI6163 does.** The role is filled by the portrait. It takes her scent (B6, "like the canvas
had taken something from me"), carries it three days north while staying inexplicably warm against
her chest (B8), drags Damon toward it before he sees what it is (B11), delivers the recognition
(B13, "Freesia and citrus… his wolf surges forward so violently it knocks the air from his chest…
'Mine'"), and then withdraws it (B14, "The scent disappears as suddenly as it arrived").

**Why it costs, precisely.** An object can transmit but cannot testify. Every winner's third party
exists so that *someone* in the world knows both halves — and in E-2 the Oracle's *removal* is what
makes the pull unexplainable, a deliberate absence with a named cause. RCPI6163 has no such party at
all, and the consequence is visible two beats later: with nobody able to tell him what happened,
Damon supplies his own explanation and gets it wrong (B16, G7). The misassignment is not a character
flaw; it is the structural hole where the third party should be. The entry treats the portrait as
subject matter throughout and never as this role.

## G9 · RCPI6163 stops Talia's body receiving anything twenty beats before the handover

**What the arrangement requires (E10, E14, E18).** The simultaneity beat — Talia's body receiving
what she cannot explain — is "the structural centre of each Q1," and in all five winners it lands at
or near the handover: the chant in her bones, the voice that is not hers, the freeze as he crosses
the boundary, the name without sound. Her worth goes down before anything lifts it, the lift is
external and unexplained, she does not trust it, and no winner ends her arc on it.

**What RCPI6163 does.** Her reception happens early and only early: the warm pulse through the linen
(B3), the fibres clinging to her skin (B6), the canvas "warmer than it had any right to be" for the
whole walk home (B8). After B8 her body registers nothing for the remaining twenty beats. Instead the
second half removes the lift piece by piece: she is whipped for the very thing that worked (B21,
accused of "contaminating the portrait with her worthless omega scent," stopping counting after
seven, Marcy watching from the doorway "looking bored"); she concludes "I did exactly what she told
me to do. It didn't matter. It never mattered" (B22); and at B24 she reads Cinderella "to the page
where the girl in rags stands at the entrance to the ball — and closes it before the prince can find
her. She always does." At the handover (B28) she is in the kitchens "dreaming only of the scraps she
might scavenge."

**Why it costs.** B24 is not a low beat — it is a *trained refusal of the lift*, ritualised. The
shape's Talia distrusts the lift; this Talia has built a practice of shutting it off. So the
handover hands the base a heroine whose only channel to Damon closed twenty beats earlier and who has
rehearsed declining the ending. The entry sees the same span and calls it descent: "the punishment
sequence and the parallel-world tension of the feast."

**And the entry's fix would make this worse.** Line 504 prescribes a 50–60% cut retaining "only the
beats from the peak forward." The peak it names is the portrait-scent scene at B11–B17. Retaining
from there forward keeps B16 — the break in G7 — and deletes B1–B8, which contains the only beats
where Talia's body receives anything at all. The prescribed surgery removes the shape's simultaneity
and preserves the break.

---

# PART 4 — EVIDENCE STRENGTH

Every GAP here rests on **one loser**, because these four losers sit in three different shapes and no
two of them are measured against the same points. Under the distinct-Q1-concept rule each is
therefore **not contradicted**, never **confirmed**.

| Gap | Losers | Distinct concepts | Standing |
|---|---|---|---|
| G1 the answer moved out of the final beat | RCPI3621 | 1 | not contradicted |
| G2 Talia holds leverage over her abuser | RCPI3621 | 1 | not contradicted |
| G3 all harm authored by one named man | RCPI3621 | 1 | not contradicted |
| G4 a protector, bond and title granted then deleted | RCPI1865 | 1 | not contradicted |
| G5 bond fires at a rescue; Damon never rehabilitated | RCPI1865 | 1 | not contradicted |
| G6 the listener's question answered by the narrator | RCPI3543 | 1 | not contradicted |
| G7 Damon names Marcy and assigns her the bond | RCPI6163 | 1 | not contradicted |
| G8 an object replaces the party who holds both ends | RCPI6163 | 1 | not contradicted |
| G9 her body stops receiving before the handover | RCPI6163 | 1 | not contradicted |

**One thing does repeat across shapes and is worth stating at higher confidence than any single gap.**
In three of the four scripts — RCPI3621 (B10–B11, B16), RCPI3543 (B8, B11), RCPI6163 (B16) — the Q1
**closes the listener's forward question inside the Q1**, by having someone state the answer: the
Goddess promises the mate aloud, the narrator promises that fate never forgets, Damon settles on whose
scent it was. Two shapes, three concepts, one behaviour. That is still not "confirmed" under the
counting rule, but it is the one pattern here that does not depend on a single arc.

---

# PART 5 — COLLAPSE CHECK, AND TWO FAULTS IN THE ENTRY ITSELF

## Which gaps are one fault under different names

- **G1 and G3 collapse into one.** RCPI3621's Damon reads as pure deliverance (G1) *because* all harm
  has a single named author who can be removed (G3). Fix the authorship of the harm — give it to
  peers and to a law — and the arriving Alpha stops being the solution, which is the same repair G1
  needs. State it once as: **in this arc the answer is a rescue, because the problem is one man.**
- **G7 and G8 collapse into one.** Damon assigns the bond to Marcy (G7) *because* no party exists who
  could tell him otherwise (G8). One fault: **the shape's knowledge-holder was replaced by an object,
  so the knowledge went to the wrong woman.** G9 is separate — it is about Talia's channel, not his.
- **G4 and G5 are close but not the same.** G4 is what Talia is given and loses; G5 is what Damon is
  never made to earn. They share the memory wipe as a mechanism, but a writer could fix either
  without touching the other, so they stay separate.
- **G2 and G6 stand alone.**

So nine written gaps are **six distinct faults**: (1) the answer is a rescue because the problem is
one man · (2) Talia holds leverage she should not have · (3) the final-beat reveal is spent in the
middle · (4) a protector and a title are granted and deleted · (5) Damon is never earned · (6) the
knowledge-holder is an object, so the bond is assigned to the rival · plus (7) her receiving channel
closes early, and (8) the narrator answers the listener.

## Fault 1 in the entry — the RCPI3543 evidence is RCPI3621's beat table

Line 467 reads: "RCPI3543 ($9.54): Past-life bond destruction (beats 1-8) plus a Moon Goddess dream
(beats 10-11) before the pre-merge… But beat 12 immediately drags the listener back: 'the single word
"suffering" drags Talia back from the dream's promise.' Beats 13-16 are pure degradation backstory."

RCPI3543's beat table has no Moon Goddess dream. Its B10 is a she-wolf scattering her laundry, B11 is
the faint echo and golden eyes, B12 is the cut to Damon rejecting political brides, B13–B16 are the
Council's steer, the scar in the rain, Marcy gloating, and Damon crossing the boundary. The quoted
line is **RCPI3621 B12 verbatim** — "the single word 'suffering' drags Talia back from the dream into
the ruins of her past" — and "anticipation and urgency — who is this mate? When?" is RCPI3621 B11's
listener column. "Beats 13-16 are pure degradation backstory" describes RCPI3621's B13–B16 exactly.

The entry's RCPI3543 paragraph was written from RCPI3621's beat table. The only part of it that
survives checking is the opening clause (a past-life bond destruction at beats 1–8) and the
power_destroyed cross-reference. **Everything after that clause should be struck and rewritten from
the file.**

## Fault 2 in the entry — two of four CPIs disagree with the assignment brief

| Script | CPI in entry | CPI in brief |
|---|---|---|
| RCPI3621 | $8.96 | $8.96 ✓ |
| RCPI6163 | $7.25 | $7.25 ✓ |
| RCPI1865 | $9.15 | **$11.12** |
| RCPI3543 | $9.54 | **$7.33** |

Flagged, not resolved — the source of truth for these figures was not in scope for this pass. It
matters for two of the entry's own claims: line 404 states the cluster range as "$7.25 (RCPI6163) to
$10.38 (RCPI2130)", and lines 469/492 build the recovery-window finding on the ordering of these
CPIs. If RCPI1865 is $11.12 it is the cluster's worst, not mid-range, and the "two-beat descent =
best CPI, eleven-beat descent = worst CPI" correlation at line 492 needs re-checking against correct
figures before it is relied on.

## What the entry covers well, so it is not re-written for no reason

The pacing read is sound and specific where it is checkable: RCPI3621's descent from B9 is real and
its quoted beats are accurate; RCPI6163's twenty-eight-beat span and its peak at the scent scene are
accurate; RCPI1865's "an entire arc and erases it" is an accurate description of B9–B18. What is
absent across all 120 lines is any statement about *arrangement*: zero occurrences of "outrank",
"impunity", "no consequence", "owe/owes/owed" as a word, "protector", "secrecy", "petition",
"Council", "Cassandra", "Luna", or "never meet"; the three hits for "invisible" all describe Talia's
visibility to the pack, and the two for "rival" are inside "arrival"/"arrives". Marcy is named five
times in the entry, four of them in other scripts' paragraphs.

---

## Accuracy audit

Every sentence of the form "[Character] did/said/felt [X]" above was re-checked against the beat
table text read in this session. All pairings verified. Two claims are deliberately stated as
unverified rather than asserted:

1. **RCPI1865 B16 and the Caden canon rule.** The beat states Damon announces Talia as Luna before
   Caden, who kneels to her. It does **not** state that Caden learns she is Damon's fated mate. The
   canon-exposure flag in G4 is raised on the combination of B15 and B16 and needs the script text to
   settle.
2. **The RCPI1865 / RCPI3543 CPI discrepancy.** Reported as a disagreement between two documents, not
   resolved in either direction.

One further limit: `RCPI6163`'s shape is assigned to ROF-E as its closest fit, and its concept is
E-3-like (no Oracle, signal travelling Talia → Damon, Damon acting inside the Q1) with an object in
the third-party role. It is not a clean member of any of ROF-E's three documented concepts, and a
second reader may prefer to log it as an ROF-E variant rather than as E-3. The gaps in G7–G9 do not
depend on which of those two labels is used — they are all measured against ROF-E points that hold in
all five winners.
