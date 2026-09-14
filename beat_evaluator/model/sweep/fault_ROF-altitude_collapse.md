> # ⚠️ CORRECTION — 2026-09-14: THIS FILE ANALYSES THE WRONG SCRIPTS
>
> **This diagnosis is not about `ROF — altitude_collapse`.** It reads eight scripts, **none of which
> is a member of that entry.** Zero overlap.
>
> - `ROF — altitude_collapse`'s real members are **RCPI3621, RCPI1865, RCPI3543, RCPI6163, RCPI6239,
>   RCPI6786, RCPI2130, RCPI5985** (failure_signatures.md lines 395–514, and its contents-page line).
> - This file instead read **RCPI3567, RCPI3544, RCPI3409, RCPI3487, RCPI6295, RCPI3191** — which are
>   `ROF — power_destroyed`'s members — plus **RCPI2157 and RCPI3411**.
> - **RCPI2157 ($5.99) and RCPI3411 ($4.82) are WINNERS**, recorded in `inventory.json` as
>   "Done — Winner Pass". They were analysed here as losing arcs. They are two of the three unplaced
>   winners flagged the same day.
>
> **What is still usable.** The per-script relationship readings are real work against real beat
> tables, and six of the eight scripts are genuinely `power_destroyed` members — so the ROF-E and
> ROF-D readings here overlap with `fault_ROF-power_destroyed.md` and can be cross-read. The two
> winner scripts' readings must not be used as failure evidence at all.
>
> **What is NOT usable.** The claim that "altitude_collapse spans four target shapes" — that is a
> statement about power_destroyed's membership. The real eight members land on **two** shapes
> (ROF-C and ROF-F): see `gap_ROF-altitude_collapse_a.md` / `_b.md`, written 2026-09-14.
>
> **Downstream:** `ruletest_ROF-altitude_collapse.md` inherited these assignments explicitly and
> carries the same defect — 90 of the 580 rules in `RULETEST_RESULT.md` were tested against the
> wrong scripts, two of them winners.

# Fault diagnosis — ROF · altitude_collapse
## Relationship faults in eight losing arcs, each set against the winning shape it was reaching for

**Losing arcs read in full (all beats, all three columns):**
RCPI3567 (31 beats, q1 32.5%, PS 1) · RCPI3544 (31 beats, q1 27.4%, PS 2) · RCPI3409 (26 beats,
q1 31.2%, PS 1) · RCPI3487 (19 beats, q1 30.3%, PS 1) · RCPI6295 (25 beats, q1 20.5%, PS 1) ·
RCPI3191 (26 beats, q1 22.6%, PS Base) · RCPI2157 (17 beats, q1 19.9%, PS 3) · RCPI3411 (17 beats,
q1 23.4%, PS 3). All eight files exist; none was missing. All base = rof.

**Baselines read:** `rel_ROF-E.md`, `rel_ROF-F.md`, `rel_ROF-G.md`, `rel_ROF-A.md`.

**Evidence-weight warning, to be carried into any tally.** These eight are **five distinct Q1
concepts**, not eight. RCPI3567 and RCPI3409 are the same concept (Marcy-ordered severing);
RCPI3544 and RCPI3191 are the same concept (Council-ordered severing); RCPI3487 and RCPI3411 are
the same concept (Edward's prophecy + the infant's wolf torn out). RCPI6295 and RCPI2157 stand
alone. Nothing below should be counted as eight cases of anything.

---

# 1. WHAT SHAPE EACH ARC IS AIMING AT

**These eight are not aiming at one shape. They are aiming at four.** That is the first finding,
and it means "altitude_collapse" is a symptom that four different target shapes can produce, not a
single broken template.

### Group 1 — ROF-E, concept E-2 (severed bond / reincarnation): RCPI3567, RCPI3544, RCPI3409, RCPI3191

The baseline names this concept exactly: *"A Council forces Cassandra to sever the bond a century
earlier; present-day Talia is a wolfless servant, Damon is sent to Red Moon by the Council.
Near-identical beat order"* (`rel_ROF-E.md`, E-2 = RCPI3190 + RCPI3328). All four losers run that
sequence, and several beats are effectively the winners' beats:

- The coerced Oracle: Cassandra refuses, is threatened with stripped gifts and an erased name,
  complies (3567 b7–b13; 3544 b6–b9; 3409 b6–b10; 3191 b5–b9). Baseline: 3328 b2–b3.
- The present-day corridor shove by an **unnamed she-wolf** — "Watch it, rat" / "no wolf, no power,
  just a burden" (3567 b22–b23; 3544 b17; 3409 b18–b19; 3191 b18). Baseline: 3328 b7, 3190 b5.
- Damon at Stormfang Court, hollow, refusing every match, his wolf still searching strangers'
  faces (3567 b25; 3544 b20–b23; 3409 b20; 3191 b20–b21). Baseline: 3328 b9–b10, 3190 b7.
- The Council steering him to Red Moon (3567 b26–b27; 3544 b22–b24; 3409 b21; 3191 b21–b22).
  Baseline: 3328 b11, 3190 b8.
- The simultaneity beat — Damon crosses the border, Talia drops the bucket in the kitchen
  (3567 b30–b31; 3544 b28–b30; 3409 b25–b26; 3191 b25–b26). Baseline: 3328 b15–b16, 3190 b11–b12.

RCPI3191 is the closest of the four to RCPI3328: same coerced Oracle, same knowing Council
("We cannot risk that again," b22, against 3328 b11), same collarbone scar (b23 against 3328 b12),
same closing phrase, "a name without sound" (b26 against 3328 b16).

### Group 2 — ROF-F (Damon-compulsion / dream-scent recognition): RCPI3487, RCPI6295

Both hand over on ROF-F's exact delivery mechanism: **a lead Omega, not Marcy, forces Talia to
carry towels into the Alpha's room.** RCPI3487 b19 — "Omega ringleader Anna orders Talia to deliver
towels to Damon's room… 'Are you questioning me?'" RCPI6295 b24 — "Anna corners her and, raising
her hand to strike, forces her to deliver towels to Alpha Damon's room." Baseline, and it is
written as a requirement: *"The errand is issued by someone at or below her rank, not by Marcy"*
(`rel_ROF-F.md` §7.2, citing 3294 b21 and 6390 b18). Both also run ROF-F's guest-and-host board —
Damon an outside power arriving at Red Moon, Marcy the house heir with a claim on him, Talia the
lowest-ranked person in the house.

**RCPI3487's first sixteen beats are built on a different shape's opening** — a ROF-A-style
myth-birth (prophecy before her birth, both parents killed, the peer hunt at sixteen). That mixture
is itself part of the fault; see §2.

### Group 3 — ROF-A (vertical divine axis, no triangle): RCPI3411

**Stated with lower confidence than the rest, because the arc gives almost nothing to read the
target off.** Damon does not appear in any of the seventeen beats, is not named, and is not
described; Marcy has no relation to him. What runs instead is vertical: the Oracle speaks the
prophecy (b2–b3), and a spirit wolf addresses Talia directly with the promise "he is coming" (b16).
That is ROF-A's arrangement — *"Talia petitions the Goddess, the Goddess has already dispatched
Damon, and the listener alone holds both ends"* (`_shape_summary.md`) — run with the petition
removed and the answer never shown.

### Group 4 — ROF-G (stolen inheritance + active retrieval + threshold discovery): RCPI2157

Near beat-for-beat RCPI2470, the ROF-G winner:

| RCPI2157 | RCPI2470 (winner) |
|---|---|
| b1 — dying mother presses a **ruby ring** into six-year-old Talia's hand and charges her to keep her powerful bloodline secret | b1 — ruby ring pressed into a six-year-old's hand with a lineage-secrecy charge |
| b3–b4 — ring hidden under her orphanage mattress; **Marcy snatches it, puts it on and laughs** | b4 — Marcy steals it from under Talia's mattress and wears it laughing |
| b5, b7 — Talia's true claim is heard and dismissed; **an Alpha declares Marcy "the heir"** on the strength of the ring | b5 — the claim dismissed without investigation; Edward declares Marcy heir on the ring |
| b8 — Talia is **whipped for stealing her own ring** | b5 — whipped for "stealing" her own property |
| b16 — she learns an Alpha is arriving who **has already chosen Marcy** | b16 — Marcy boasts "Alpha Damon is coming" and the ring will win him |

---

# 2. WHERE THE RELATIONSHIPS DIVERGE FROM THAT SHAPE

---

## RCPI3567 — against ROF-E (E-2)

### Legs of the triangle
| Leg | ROF-E / E-2 does | RCPI3567 does |
|---|---|---|
| (a) Damon promised to / pursued by Marcy | **Present, one-sided, spoken only to Talia.** 3190 b10 and 3328 b14 — Marcy gloats to Talia about becoming his Luna; "Damon never acknowledges it" | **Present, but converted into a scheme with two knowing architects.** b26–b27 — the Council's demand has Edward and Marcy standing behind it, "using the marriage proposal to bind Damon to Marcy, secure power, and bury Talia forever" |
| (b) Marcy holds power over / harms Talia | **Present but thin** — a gloat, with the physical harm dealt by unnamed she-wolves (3328 b7, 3190 b5); Marcy's hand raised at the cut in 3190 b13 | **Thinner still, and never staged.** Marcy's present-day cruelty exists only as narration — Talia is "enslaved under Edward and Marcy's constant surveillance" (b18). She never touches Talia, speaks to her, or shares a beat with her in the present day. The corridor harm is an unnamed she-wolf (b22) — **this part matches the baseline** |
| (c) Damon drawn to Talia | **Present as bond, absent as attraction** — "his wolf silently keeps searching every stranger's scent" (3328 b10) | **Same.** b25 — "His wolf refuses all candidates and silently searches for Talia in every stranger's face." **No divergence** |

### Who holds knowledge, and when — this is where 3567 breaks
The baseline's organising fact: *"in all five files, the listener is the only party present in both
threads… That gap is where the suspense lives"* and *"What the listener holds that no character
does — all five: the join between the two threads… it is the only information advantage the
listener is given in any of the five"* (`rel_ROF-E.md` §3).

RCPI3567 gives that advantage away at b21: **"Edward and Marcy secretly know and fear Talia's
buried power. They believe that if she ever finds her fated mate, her power will rise again."**
Then at b27 they act on it. The winners permit a Council that *remembers the event* — 3328 b11
directs Damon to Red Moon "while privately recalling 'the last time' a bonded pair's power grew too
dangerous" — but no winner has a present-day character who knows **that this girl is the one** and
is engineering the marriage specifically to keep her down. The listener's exclusive join becomes
shared knowledge held by the villains.

### Where the pressure comes from
Baseline: harm arrives from above (Marcy) and from her own level (she-wolves), never from below,
and Marcy's want is always **status** — *"Explaining why Marcy targets Talia specifically. No
winner does"* (`rel_ROF-E.md` §8.6).

RCPI3567 explains it in full and at the top of the Q1. b4 — Marcy confronts Damon, "confessing that
she declared her love to him years ago and he turned away from her to marry Talia instead." b5 —
"What does she have that I don't? I'm more beautiful… more powerful…" b6 — "What can't be mine, I
will never allow to belong to anyone else." Three consecutive beats of stated grievance.

### Does the rival get interiority, a stake, or the listener's sympathy?
**Interiority: yes, more than any winner allows** — five beats (b2, b4, b5, b6, b17), running a
complete arc from rejection through rage to the hollow triumph of "It is done."
**A stake: yes** — she wants Damon and loses him to Talia.
**The listener's sympathy: no, and the beat table records the refusal** — b4 listener_state is
"visceral discomfort," b5 is "repulsion at the entitlement." So the arc pays the full price of
giving the rival a grievance and collects none of the return.

---

## RCPI3544 — against ROF-E (E-2)

**This is the arc in the set whose relationship structure diverges least.** State that plainly
before the divergences.

### What does NOT diverge
- **Leg (a) runs exactly as the baseline runs it.** b27 — Marcy twirls before her mirror and gloats
  to her servant that Damon is "soon to be hers." Baseline: 3190 b10, 3328 b14 — the claim is
  spoken **only to Talia**, and Damon never acknowledges it. 3544 obeys this: Damon and Marcy never
  share a beat and he never names her.
- **Leg (b) runs exactly as the baseline runs it.** The physical harm is an unnamed she-wolf's
  (b17); Marcy's only physical act is her jewelled hand lifting toward Talia's face as the Q1 cuts
  (b31). That is RCPI3190 b13 — "Marcy storms in and closes on Talia in anger just as the boundary
  cuts" — reproduced.
- **Leg (c) runs exactly as the baseline runs it.** b23 — the wolf "still searches for Talia in the
  scent of strangers, in the eyes of every woman he met." Baseline: 3328 b10. Bond, never
  attraction.
- **Marcy is given no interiority and no explained grievance.** Her want is status. This is the
  baseline's rule and 3544 keeps it — the contrast with RCPI3567 and RCPI3409, which are the same
  Q1 family, is sharp and worth holding on to.
- **The knowing Council is winner-legal.** b24 — the room carries "unspoken guilt… and something
  colder: strategy." Baseline: 3328 b11.

### Where it diverges
**One: the murder.** b13 — "despite Damon's howls and screams, the Council picks up Talia's barely
breathing body and throws her from the tower window." No ROF-E winner contains this act. It raises
the crime's altitude, and it adds **no standing between people that survives into the base**,
because the body that committed it never shares a scene with present-day Talia; she is a different
body a century later. The winners reach the same handover from a prologue where the two simply
collapse (3328 b3–b5).

**Two: Talia is given a pre-formed orientation toward the match.** b26 — "Talia fears his union
with Marcy, worried Marcy's cruelty will intensify once she becomes Luna to such a powerful Alpha."
In the baseline the gloat lands on a Talia who registers rank, not romance — 3328 b14 records only
Marcy's "winning" him; the winners give Talia no counter-feeling pointed at Damon before the
kitchen beat. It is a small addition, and it is the only place the listener's head start narrows.

---

## RCPI3409 — against ROF-E (E-2)

The same concept as RCPI3567 in its prologue and the same concept as RCPI3544 in its tail.

### What does NOT diverge
- Leg (b) present-day: the corridor she-wolf (b18), unnamed, exactly as 3328 b7.
- Leg (c): b20 — "his wolf still searches in every stranger's eyes." Bond, never attraction.
- Leg (a): b24 — "Marcy gloats in silk in front of Talia, rejoicing that the fiercest Alpha is
  coming to be hers." Spoken only to Talia, unacknowledged by Damon. Baseline 3190 b10 exactly.
- **The knowing Council is winner-legal** — b21, "A bonded pair becomes unstoppable. We cannot risk
  that again." Baseline 3328 b11. And unlike RCPI3567, **RCPI3409 does not give present-day Marcy
  or Edward knowledge of Talia's identity.** The listener's join survives intact. Say this plainly:
  on the single point where its twin breaks worst, this arc does not break.

### Where it diverges
**One: the rival's grievance, stated.** b4 — "I confessed my love to you but you never turned to
me. Instead you married her — Talia." b5 — "I burned while the world gossiped. What can't be mine,
I will never allow to belong to anyone else." Marcy gets three beats of interiority (b2, b4, b5).
Baseline: *"Marcy's want is always status… and never a grievance against Talia"*
(`rel_ROF-E.md` §8.6).

**Two: the murder, ordered by the rival herself.** b14 — "Marcy orders soldiers to pick Talia up;
they throw her from the tower window." Same cost as in RCPI3544, with one addition: it hands Marcy
a completed victory. The baseline's Marcy never finishes anything — 3190 b13 cuts before her hand
lands.

**Three, and it follows from the second: Talia is given a feeling about Damon before she knows
him.** b23 — "Talia feels inexplicable dread about his union with Marcy that she cannot explain or
justify." The baseline gives her pulses with no object (3190 b6, 3328 b8) and a scar she cannot
read (3328 b12) — never a reaction aimed at a named man.

---

## RCPI3191 — against ROF-E (E-2)

**This is the cleanest case in the set: one leg is missing, and nothing else is wrong.**

### What does NOT diverge
- The coerced Oracle, verbatim in function: refuses (b5), is threatened with exile and an erased
  name (b6), warns "You are inviting ruin" (b7), breaks (b9), and then **vanishes from the present
  day entirely** — the baseline's E-2 rule, *"She performs the act and then vanishes from the
  story"* (`rel_ROF-E.md` §1).
- The knowing Council: b22, "A bonded Alpha pair becomes unstoppable. We cannot risk that again."
  Baseline 3328 b11.
- Leg (c) as bond, never attraction: b21 — "not a single potential bride calls to his wolf."
- Harm from her own level only, agentless: b18, a she-wolf knocks her basket, "No wolf. No power.
  She's just a burden to this pack." Baseline 3328 b7.
- The handover: b26, the kitchen freeze, "A pulse. A whisper. A name without sound." Baseline
  3328 b16.
- **Nobody defends Talia, nobody owes her anything, no ally appears.** Baseline §6 absence finding,
  obeyed.

### Where it diverges — and it is a single point
**Marcy does not exist in this arc.** She appears in none of the twenty-six beats. Leg (a) is
therefore absent, and leg (b) has no rival attached to it.

The baseline treats one of these as mandatory: *"Marcy holds a claim on Damon that Damon has not
confirmed. True in E-2 and E-3… **Absent in E-1** — and note what E-1 delivers instead: a
supernatural obligation with a deadline (3313 b12, b15). The base can be entered on either a social
claim or a prophetic one, but one of the two must be standing"* (`rel_ROF-E.md` §7.3).

RCPI3191 delivers **neither**. There is no social claim — no betrothal, no gloat, no princess. And
the prophetic material it does carry is not an obligation with terms: b14 is a narrator's promise
that "prophecy always finds a way back… fate never forgets," which binds no one to anything and
sets no clock. The Council's direction to Red Moon (b22) moves Damon's body but installs no claim
for the base's first scene to break.

---

## RCPI3487 — against ROF-F

### Legs of the triangle
| Leg | ROF-F does | RCPI3487 does |
|---|---|---|
| (a) Damon promised to / pursued by Marcy | **Present in all six**, either pre-arranged (5956 b9, 6370 PS, 6390 b4, 3294 b9) or competed-for and won by theft (6088 b11, 6975 b14). At the handover Marcy is "publicly claimed or near-claimed, and privately insecure" (`rel_ROF-F.md` §7.6) | **Present only as Talia's hypothesis.** b18 — she is "afraid that if Marcy secures Damon as a mate, her tormentor will become unstoppable." Marcy is never on the page in the present day; the claim is never staged, never announced, never crowned |
| (b) Marcy holds power over / harms Talia | **Present in five of six, in the present tense and in public** — 6088 b2 and 6975 b4 (the hallway beating, blood smeared on her face "like blush"), 6390 b3 and b13, 3294 b16–b17 | **Present, but historical.** b12 — the dog cage, the sewer rats, three days, at age six. b14 — the taunt in the tree, at sixteen. Marcy's last act is more than a decade before the handover. Nothing she does is live when Talia walks to Damon's door |
| (c) Damon drawn to Talia | **Present in all six, and it starts before he meets her** — the recurring dream (5956 b3–b4), the scent he follows "without deciding to" (6370 b2), the scent that "would not leave him in peace" (6088 b12), the wolf declaring "That is the one" over an empty pedestal (6390 b16) | **Absent entirely.** Damon's only beat is b17, and it is reputation with no interior: "the most powerful Alpha in North America, untameable, scorning every political match." The beat table's own emotion column says it: "Not Talia's emotion — this is an orientation beat." He has no pull, no dream, no scent, no wolf |

Leg (c) is the shape's defining property. Its absence means the arc hands the base a Damon with
nothing live in him.

### Who holds knowledge, and when
Baseline, stated as the rule that holds across all six: *"At the handover, Talia has never been
told. Not in one of the six"* (`rel_ROF-F.md` §3). And §8.7: every affirmation of her worth comes
from a **non-social source** — a dream, a wolf's voice, an object judged by the Goddess, her own
body — and the one affirmation delivered by a person is rejected on the page in the same beat
(3294 b7).

RCPI3487 b16 — a spirit wolf appears in a dream and says: **"Do not surrender hope. For you are
more than you know. And he is coming. Your mate is coming."**

**Half of this is winner-legal and half is not, and the line matters.** A dream is the right
channel — 5956 b3–b4 is a dream, 6088 b4 is a wolf's voice. What no winner does is let the
supernatural **address her by name with a nameable promise she can hold onto**. The winners' nearest
move is RCPI6390 b12: the diadem glows and shows her a silver wolf and a dark wolf — and then b15,
she "wonders if she could have a fated mate, before dismissing the idea as impossible." The showing
is permitted; the telling is not. RCPI3487's b16 is telling, and the listener's head start over
Talia on the one fact that matters is gone.

### Where the pressure comes from — and who owns the Q1
Baseline §4 distributes harm across three directions and specifies that the errand-giver at the
bottom "does not injure her, it *moves her*." RCPI3487 has the three directions (Marcy above,
packmates at her level, Anna below) and **that part does not diverge.**

What diverges is **who the Q1 belongs to.** Nine of nineteen beats are Alpha Edward's, with full
interiority: b1 "existential terror masked as fury," b2 "desperate, preemptive terror recoded as
ruthless conviction," b6 "cold, calculated cruelty," b8 "predatory adaptability without moral
hesitation," b10 "possessive, patient evil." Baseline §8.5: *"Making Marcy a point of view the
listener tracks… No winner gives her an arc."* And the shape RCPI3487 borrows its opening from is
stricter still — ROF-A permits the antagonists "only inside Talia's narration," with a single line
of antagonist dialogue in the entire shape (`rel_ROF-A.md` §8).

Then Edward stops acting at b10 and is never an agent again. **The character with the largest
interior in the arc is gone from the board for the whole back half**, and the person who delivers
Talia into the base is Anna, who has nine words.

### Does the rival get interiority, a stake, or sympathy?
**Marcy: a stake, yes (b18, hypothetically); interiority, no; sympathy, no.** That part is
winner-shaped. **Edward: all the interiority in the arc, a complete stake, and no sympathy** — and
he is not the rival. The arc spends its antagonist budget on a character the base's first scene has
no use for.

---

## RCPI3411 — against ROF-A

### The triangle
ROF-A runs one leg of three: *"(a) present, and only in the final beat — he is 'already engaged to
Marcy the Pack Princess'; (b) absent in all three — Marcy never appears in Talia's Q1; (c) absent in
all three"* (`rel_ROF-A.md` §2).

RCPI3411 runs **(b) only**. Marcy is present and violent — b13, she shoves Talia into a dog cage
with live snakes and locks her there for three days; b14, she and the packmates hunt Talia through
the forest and declare she will never have a mate. Legs (a) and (c) are both absent, and **Damon is
absent from all seventeen beats.**

So the divergence is a straight inversion: the shape's one permitted leg is missing, and the leg it
forbids is the one that runs. `rel_ROF-A.md` §8 names this exactly — *"Putting Marcy in a scene with
Talia… Giving her a cruelty toward Talia inside the Q1 converts ROF-A into a triangle shape it is
not."* RCPI3411 makes the conversion and then does not supply the triangle's other two legs.

### What runs instead, and why it does not hold
ROF-A's substitute for the triangle is a vertical relationship with a third party dispatched behind
it: **Talia petitions → the Goddess has already answered → the listener alone holds both ends**
(1626 b20, 2173 b22, 2174 b20). Three properties make it work, and RCPI3411 has none of them:

1. **Talia asks.** In all three winners she petitions from the floor and apologises for petitioning
   (1626 b14, 2173 b15, 2174 b14). In RCPI3411 she never asks; the wolf simply arrives and speaks
   (b16).
2. **The answer is shown to the listener and withheld from her.** All three winners end by naming
   Damon, his engagement, and his cruelty to the listener only (1626 b20; 2173 b22 "Pick up your
   panties and get out"). RCPI3411 shows the listener nothing — **there is no answer on the page at
   all**, only the wolf's word for it.
3. **The divine is never warm and never confirms.** *"In all three, the Goddess is cracked down the
   centre, eroded, hollow-eyed, and 'cold, and watching'… Confirming the answer to Talia. No winner
   tells her. The most any script grants is a narrator's maybe"* (`rel_ROF-A.md` §8). RCPI3411 b16
   is a "majestic spirit wolf" telling her, in words, that he is coming.

The result at the handover: **Talia holds more than the listener does.** She has a promise; the
listener has only her having it. That is the exact reversal of the shape.

### What does NOT diverge
- Nobody defends her, at any beat. Baseline: *"Sending a rescuer. No character intervenes for Talia
  in any of the three"* — obeyed.
- Her wolflessness is a **cause** of the violence, not merely a condition — b14, the packmates hunt
  her because her wolf did not wake. Baseline `rel_ROF-A.md` §4, "From her own body."
- The smallest-possible want, kept small: b15, the stolen fairytale book, "telling herself love and
  happy endings aren't meant for girls like her." Baseline: 1626 b17, the ask is refused at large
  size and landed at one person.

---

## RCPI6295 — against ROF-F

### What does NOT diverge, and there is a lot of it
- **Leg (c) is present and starts before he meets her, routed through the body.** b19 — Damon wakes,
  his wolf growling, and tells it "My true mate is out there. The more she suffers, the stronger our
  bond becomes." Baseline 6370 b1–b2, 6088 b12, 6390 b16. **This is the shape's defining property
  and the arc has it.**
- **Leg (a) is present.** b23 — Damon is coming to Red Moon "to claim Marcy as his Luna."
- **Leg (b) is present, in the present tense, and load-bearing.** b9–b11, the ring stolen, planted
  under Talia's dress, and reported to Edward; b15, Marcy lifts the glowing dress to her chest and
  claims it.
- **Every reversal against Marcy is charged back to Talia at Marcy's next appearance.** b5 — Jacob
  sees through Marcy's flattery and stays attentive to Talia. b9 — Marcy's very next beat is the
  theft that destroys her. Baseline §5.2, the rule stated with 6390 b9 → b13 and 5956 b12.
- **Harm is distributed across three directions** (Marcy above, Edward above, Anna below) — which is
  ROF-F's own structure (§4), not a fault. Do not read it as one.
- **Talia enters the handover below her own opening baseline**, which is what the shape asks for:
  b22, "Cook. Serve. Clean. Survive… Thinking was dangerous." Baseline §6, Handover entry "below the
  Opening baseline, not level with it."
- **Marcy is not in the room with Talia at the handover.** Baseline §6, "in every one of the six,
  the final beats separate them." Obeyed — b24–b25.

### Where it diverges — one relationship, five beats, and it is decisive
**Alpha Jacob.** He is a person with power who sees Talia, names her worth, gives her a gift, and
tells her what she is:
- b4 — "he asks her name, her work, her dreams, and tells her 'The Moon Goddess sees you, child.
  Even if men pretend not to.'"
- b6 — he brings her a dress woven with starlight-shimmer threads, and it "glows faintly with silver
  light… as if 'recognizing' her."
- b7 — "There is something hidden in you, girl. A wolf asleep… you are going to blossom into a very
  powerful luna. One day, a fated alpha will come for you."
- b8 — "Talia thanks Jacob through grateful tears."

The baseline forbids this twice over, and both prohibitions are absences confirmed across all six
winners:
- §8.7 — *"Having a person with power affirm her worth. No winner does this. Every affirmation
  comes from a non-social source… The one affirmation delivered by a person — Olivia's 'some wolf
  would still crave Talia' (3294 b7) — comes from an ally who is leaving and is rejected on the page
  in the same beat."* RCPI6295's affirmation comes from a visiting Alpha, and it is **accepted**
  (b7 emotion column: "her question 'Am I destined for greatness?' is genuine, not rhetorical";
  b8, grateful tears).
- §8.6 — *"Giving Talia a protector who stays. Every source of support is removed before it can be
  used."* Jacob is removed (b14, Edward's sword) — but **after** he has been used, over five
  consecutive beats, and Talia is held on a balcony and made to watch it (b13).

Killing him does not undo the affirmation. It converts it into a second, worse standing: **being
seen by someone with power is what gets that person killed.** The arc then states the consequence
itself at b22 — "She has amputated her inner life as a survival strategy — hope led to Jacob's
death."

**A second, smaller divergence: Talia has been told.** b3 gives her the recurring dream of the
silver wolf with a black wolf standing guard; b7 gives her the prophecy in plain words from a named
Alpha she trusts. Baseline §3: *"At the handover, Talia has never been told. Not in one of the
six."* RCPI6295's Talia has been told twice, by two channels, and believed one of them.

### Does the rival get interiority, a stake, or sympathy?
**Interiority: four beats (b9, b10, b11, b15), all of them engineering rather than feeling** — "she
is deliberately engineering Talia's destruction." **A stake: yes**, and it is winner-shaped — she
is losing standing to Talia in Jacob's eyes. **Sympathy: no.** On this axis the arc is sound.

---

## RCPI2157 — against ROF-G

### What does NOT diverge
- **Leg (c) is completely absent**, which is the shape's defining restraint: *"Damon is drawn to
  Talia — ABSENT. Completely, in both scripts… leg (c) is the base's to spend, and the Q1 spends
  none of it"* (`rel_ROF-G.md` §2). RCPI2157 spends none of it — the Alpha arrives at b17 and never
  registers her.
- **Leg (a) is present as a claim she hears about, not one she witnesses.** b16 — Anna warns that an
  important Alpha is arriving who "has already chosen Marcy as his Luna." Baseline 2470 b16, 3256 b6.
- **The charge comes from someone who cannot be consulted.** b1–b2, the mother gives the ring and
  dies in the next beat. Baseline §8.9, "The charge must come from someone who cannot be consulted."
- **The listener holds the lineage secret that Marcy never learns.** b1 gives the listener the
  bloodline charge; b7 has an Alpha declare Marcy "the heir" on the strength of the ring she stole.
  Marcy is wearing a lineage token as jewellery and does not know it — baseline §2, "the shape's
  private joke," obeyed exactly. **This is the arc's strongest asset.**
- **No wolf, no power, no awakening inside the Q1.** b14 — she wonders whether she is hated because
  she has no spirit wolf; it is never answered. Baseline §8.10.

### Where it diverges
**One: the harm is distributed across five hands and four institutions.** Baseline §8.12, stated as
an absolute: *"Distributing the harm across several antagonists. One hand does all of it in both
scripts… Two active tormentors is a shape no winner runs."* RCPI2157 runs: Marcy (b4, b5, b8), an
orphanage worker who takes Marcy's side (b5, b7), two workers who whip her (b8), Rosie and Anna
(b9, b10, b16), an enemy pack that burns the factory (b11), and the club patrons who "grab at her
and toss money at her feet" (b13). In RCPI2470 every present-tense blow is Marcy's, and the only
other hand — Edward's — is institutional, used once, and gone after b6.

**Two, and this is the load-bearing one: the object stops driving her.** The baseline gives the
heirloom five jobs, and the fifth is the shape's engine: *"It is the reason Talia and the Alpha end
up in the same room… the only mechanism that closes the distance between the omega and the Alpha
without either of them choosing to"* (§2). And the escalation law: *"In both, the last movement of
the Q1 is Talia moving under her own power toward the object, not Talia being hurt"* — six beats of
it in 2470 (b14 the lie → b15 the apology to her mother → b16 the overheard boast → b17 the ring's
imprint printed on her own cheek → b18 recovered between squares of satin → b19 in the wrong room
as he arrives).

RCPI2157 reaches the same rung and stops. b15 — through the pack-house window she sees Marcy
wearing the ruby ring, and the beat records it correctly: "the instrument of her destiny is within
reach for the first time; tension spikes sharply." Then b16 — Anna catches her, shouts "You stupid
rat," and "Talia flinches but stays silent." Then b17 — she retreats to the attic and whispers that
Marcy gets everything. **She never moves toward the ring.** The last beat of the Q1 belongs to
someone else's arrival: "Alpha Damon's arrival sends a ripple through the compound and Luna Layla
welcomes him effusively."

Baseline §7.8: *"Talia is moving, not lying down. Both Q1s end on her own action… The base receives
a heroine mid-motion, not mid-collapse."*

**Three: the only act of open defiance is spent at b5 and never returns.** She accuses Marcy, is
called "a liar and a thief," and is not believed. Baseline §2 job 4: the object "is the only thing
that can make Talia act against Marcy… Her agency is object-triggered, never pain-triggered" —
RCPI3256 b13's refusal, "Sorry, but no. This was my mother's," arrives "before she can weigh
consequences." RCPI2157's b15, the one beat where the object is in front of her, produces silence.

### Does the rival get interiority, a stake, or sympathy?
**Interiority: minimal** — b8's "deliberate backward glance" from the limousine is the whole of it.
That is winner-shaped (2470's Marcy "puts it on and laughs" and is never given a reason).
**A stake: yes, and it is the shape's best stake** — she is standing on Talia's stolen identity.
**Sympathy: no.** The rival is not where this arc breaks.

---

# 3. WHAT THE DIVERGENCE COSTS THE LISTENER

There is one cost shared by all eight, and it is what the signature name is pointing at. Then there
are four costs specific to the four target shapes.

### The shared cost — the high-altitude relationship is finished before the handover
In every one of the eight, the relationship that carries the arc's altitude is **closed** before the
Q1 ends, and the handover is then carried by the lowest-altitude relationship available — an unnamed
she-wolf in a corridor, or a lead Omega with a stack of towels.

- RCPI3567, RCPI3409: Marcy's grievance is spoken in full (3567 b4–b6; 3409 b4–b5) and satisfied in
  full ("It is done"); her present-day existence is a gloat and a line of narration.
- RCPI3544, RCPI3409: Talia is murdered (b13 / b14) by a party she will never meet again.
- RCPI3487, RCPI3411: Edward's prophecy, the murders, and the orb occupy the first ten beats with
  full interiority, and Edward never acts again.
- RCPI6295: Jacob — the only person who ever saw her — is executed at b14.
- RCPI2157: the mother's charge is the whole altitude, and after b15 it produces nothing.

**The errand and the corridor shove are not the fault.** ROF-F wins with Anna's towel errand as its
delivery mechanism (3294 b21, 6390 b18), and ROF-E wins with an unnamed she-wolf as its only
present-day violence (3328 b7). What makes those work in the winners is that something at altitude
is still **burning** at the cut: Damon's compulsion live and unspent (`rel_ROF-F.md` §7.4), Marcy's
claim public and insecure (§7.6), the object in play and unresolved (`rel_ROF-G.md` §7.5), the
mother's charge outstanding (§7.6), the Council still steering a man who does not know it
(`rel_ROF-E.md` §7.4). The low-rank errand is legal precisely because it is *not* the only thing
still alive. In these eight it is.

What the listener is left holding at the handover, in place of a live high-altitude relationship:
**a completed injustice and a chore.** A completed injustice cannot generate the next scene, because
nobody in the base's first room is party to it. A chore delivers a body into a room and nothing else.

### Cost specific to Group 1 (ROF-E)
The baseline's entire information design is that **the listener alone holds the join between two
threads** and every character is confined to one side. RCPI3567 hands that join to Edward and Marcy
(b21, b27). The listener stops being the only one who knows and becomes one knower among three — and
since the villains know *and are acting on it*, the listener's knowledge is no longer an advantage,
it is a shared premise. The base's first scene is written to be watched by someone ahead of everyone
in the room; in RCPI3567 the listener is level with the two people running the room.

RCPI3191 pays the opposite cost. Its listener holds the join perfectly — and holds nothing about
what is at stake in the room Damon is about to enter, because no claim exists. The base opens on
Damon with the princess, and the listener has never been given a princess.

### Cost specific to Group 2 (ROF-F)
The baseline states the requirement flatly: *"Damon's compulsion is live, unspent, and unnamed to
anyone… If it is spent, the base's recognition beat has nothing to fire"* (§7.4). RCPI3487 never
lights it — Damon reaches the handover as a reputation. The listener arrives at the base's first
scene with **no reason to want the door to open**, because the man behind it has not been shown to
want anything.

Both Group 2 arcs also tell Talia (3487 b16; 6295 b3, b7). The baseline's rule — "at the handover,
Talia has never been told" — exists because the listener's only asset is knowing what she does not.
When she has been told, the listener's remaining advantage is reduced to *when*, which is a matter
of scheduling rather than dramatic irony.

RCPI6295 pays a further, specific cost. The listener has watched Talia be seen once — and watched
the man who saw her die for it on a balcony she was forced to watch from (b13–b14). The listener
therefore enters the base holding a rule the arc has just proved: **attention from a powerful man is
lethal to the person giving it.** The base's first scene is an Alpha noticing her. The arc has
trained the listener to read that as a threat to him and a fresh catastrophe for her, at the exact
moment the base needs it read as the beginning of rescue.

### Cost specific to Group 3 (ROF-A)
The shape's held tension is *"between the purity of the ask and the brutality of the answer — held
entirely by the listener, across a gap no character can see across"* (`rel_ROF-A.md` §2). RCPI3411
has no ask and shows no answer, so there is no gap and nothing to hold. Worse, the promise has been
given to Talia (b16) and not to the listener — so at the cut the listener knows **less** than the
heroine. There is no ROF winner in which that is true. The base then opens with a man the listener
has never seen, entering a story the listener has been given no stake in.

### Cost specific to Group 4 (ROF-G)
The baseline's handover is *"a heroine mid-motion, not mid-collapse"* — she is holding the stolen
ring in her abuser's bedroom as the Alpha's voice reaches the door (2470 b18–b19), or her hand is on
the knob (3256 b19–b20). The listener enters the base **inside her risk**. RCPI2157 hands over a
heroine in an attic who has just seen her destiny on another woman's finger and done nothing. The
listener enters the base holding sympathy with no channel: there is no plan to fear for, no
trespass in progress, no object in motion. The ring — which the baseline calls "the only ally" Talia
has — has been converted from an engine into a piece of scenery.

---

# 4. THE RELATIONSHIP FIX

Each fix names beats in the arc and the winner behaviour it is matching.

---

### RCPI3567 — two changes

**1. Take the prologue's knowledge away from the present-day villains. Cut b21 and the second half
of b27.** b21 currently states that Edward and Marcy know Talia's power will rise if she finds her
fated mate; b27 states they are using the marriage "to bury Talia forever." Reduce b27 to what
RCPI3328 b11 permits: the Council directs Damon to Red Moon while privately remembering that a
bonded pair once grew too dangerous — the *event* remembered, **this girl** not identified. The
listener's join survives, and the villains become people acting on a general fear rather than
co-holders of the listener's secret.

**2. Strip the rival's grievance out of b4, b5 and b6 and leave only the status want.** Marcy can
still order the severing; she cannot explain it. Baseline: no ROF-E winner gives a reason
(§8.6). What replaces the three beats: Marcy's present-day claim, spoken to Talia and to nobody
else, in the manner of 3328 b14 — which this arc currently does not have at all, since her only
present-day presence is the narration at b18.

---

### RCPI3544 — one change, and protect what is already right

**Cut the murder at b13.** The Council can leave them collapsed, as 3328 b3–b5 does. Nothing
downstream depends on the tower window: the reincarnation at b15 works identically from a hundred
years of separation. Keeping it costs an act of violence that no one in the base can be held to
account for.

**Optional, smaller: trim Talia's reaction in b26.** She can hear that Damon is coming and that
Marcy means to have him without forming a fear about the union — let the gloat land on rank, as it
does in 3328 b14. This preserves the listener's full head start into the kitchen beat.

**Protect: b27 (the mirror gloat, spoken only to Talia), b17 (the unnamed she-wolf), b23 (the wolf
searching strangers), b31 (the jewelled hand at the cut).** These are the baseline's E-2 handover,
reproduced correctly, and they are the reason this arc is the soundest of the four.

---

### RCPI3409 — three changes

**1. Strip the grievance from b4 and b5**, as with RCPI3567 — Marcy orders the severing and does not
say why.

**2. Cut b14, the tower window.** Marcy currently orders and completes the murder; the baseline's
Marcy never completes anything (3190 b13 cuts before her hand lands). Let the prologue end on the
collapse and "It is done."

**3. Remove Talia's dread in b23.** "Inexplicable dread about his union with Marcy" gives her a
feeling aimed at a named man before she has any channel to him. Replace with what 3328 b12 uses —
the scar she cannot read, already present in this arc at b22 — and let the unease stay objectless.

**Protect: b21 (the Council remembers the event, not the girl), b24 (the gloat spoken only to
Talia), b18 (the unnamed corridor she-wolf).** On the point where its twin RCPI3567 breaks worst,
this arc is already correct.

---

### RCPI3191 — one change, and it is the whole fix

**Install a standing claim on Damon before the kitchen beat.** The baseline permits two forms and
requires one (`rel_ROF-E.md` §7.3):

- **Social.** Add a princess with a claim, spoken **only to Talia**. One beat, placed between b24
  (the whispers that a visitor is coming) and b25 (Damon crossing the threshold) — the 3328 b14
  position. She gloats; Damon never acknowledges it; she is nowhere near Talia at the cut, which
  this arc's ending already satisfies.
- **Prophetic.** Convert b14's narrator promise ("prophecy always finds a way back") into an
  obligation with terms and a consequence — the E-1 mechanism (3313 b12, b15): a deadline, a
  named cost, and a recognition method that is useless in the moment.

Either one is sufficient. Everything else in this arc — the coerced Oracle who then vanishes, the
knowing Council, the agentless corridor cruelty, the wolf that searches without attraction, the
"name without sound" at the cut — is the baseline reproduced, and should not be touched.

---

### RCPI3487 — three changes

**1. Light leg (c). Replace b17 with a Damon beat that has an interior.** It is currently reputation
only. Give him the shape's own opening move: a recurring dream of a barefoot, bruised girl
(5956 b3–b4), or a scent he follows "without deciding to" (6370 b2). It must start **before** he
reaches her, and its object must be unnamed. Without it the base's recognition beat has nothing to
fire (`rel_ROF-F.md` §7.4).

**2. Make Marcy's claim real and present-tense.** b18 currently has Talia fearing that Marcy *might*
secure Damon. Stage it instead: Marcy publicly claimed or near-claimed, and privately insecure
(§7.6) — and give her one present-day act against Talia, in public, in the same stretch. Her
cruelty is currently all historical (b12 at age six, b14 at sixteen), so at the handover the rival
is not a live relationship.

**3. Cut the spirit wolf's words in b16 down to a showing.** "He is coming. Your mate is coming" is
telling. Use RCPI6390 b12's move — she is *shown* something (a silver wolf and a dark wolf) and at
b15 dismisses it "as impossible." Keep the dream; remove the sentence.

**4. Compress Edward's origin from nine beats to three.** b1–b10 currently carry five beats of
antagonist interiority. Keep the prophecy, the murder of her parents, and the wolf torn into the orb
— the three facts the listener needs — and deliver them without Edward's inner life. The shape gives
the rival interiority only where her claim is threatened, and never an arc (§8.5); it gives the
house Alpha none at all.

---

### RCPI3411 — the largest rebuild in the set

The arc runs leg (b) hard and legs (a) and (c) not at all, in a shape that requires the reverse.
Two routes, and the choice is the writer's:

**Route A — commit to ROF-A.** Remove Marcy from b13 and b14 entirely; let the cage and the hunt be
done by packmates at her own rank, which is the shape's own source of cruelty (2173 b8, 2174 b7).
Replace the spirit wolf's promise at b16 with a **petition**: Talia asks, from the floor, apologising
for asking, and lands on the smallest possible want (1626 b17–b18). Then add the shape's closing
move as a final beat: show the **listener** — not Talia — that an Alpha named Damon exists, is
dangerous, and is already engaged to the pack princess (1626 b20, 2173 b22). The listener must leave
holding something she does not.

**Route B — commit to the triangle.** Keep Marcy's cruelty at b13–b14, and add the two missing legs
before the cut: a claim on Damon spoken in front of Talia, and one Damon beat with a pull he cannot
source. This converts the arc to ROF-F or ROF-E and makes b16's dream the "wrong-channel" affirmation
the shape permits — provided the dream shows rather than tells.

**Either way, cut the promise in b16 as currently written.** At the handover the heroine must not
hold more than the listener.

---

### RCPI6295 — one change, and it is a relationship, not a beat

**Jacob must not be believed.** Three ways, and the baseline supports all three:

- **Make him leaving.** 3294 b6 — Olivia is "her only friend" and "is about to leave with her mate"
  before she says anything affirming, and Talia rejects the affirmation on the page in the same beat
  (b7, "No wolf would crave me"). Keep Jacob's b4 and b6 and have Talia refuse b7 as she hears it.
- **Make him withhold.** 5956 b7 — the seer names the mate and vanishes "leaving only the prophecy."
  6390 b14 and b17 — Mother Mira recognises Talia, "says nothing aloud," and later answers Damon with
  a list that contains the answer and does not point at it. Jacob can see her and not tell her.
- **Move the affirmation off a person.** The arc already has a non-social channel: the dress that
  glows and "recognis[es] her" (b6) and the recurring silver-wolf dream (b3). Let the object and the
  dream carry it and let Jacob say nothing about her destiny.

The prophecy in b7 is the specific line to change — "you are going to blossom into a very powerful
luna. One day, a fated alpha will come for you." It is the only sentence in the arc that both
affirms her worth through a person **and** tells her what the listener is supposed to hold alone.

**Second change, smaller: keep the balcony but change what it teaches.** b13–b14 currently prove
that being seen kills the seer. If b7 is removed, b13–b14 becomes the death of a man who was kind —
grief without the rule attached — and the base's first scene is no longer pre-loaded with "attention
is lethal."

**Protect: b19 (Damon's wolf, before the meeting), b5 → b9 (the reversal charged straight back to
Talia), b22 (handover below the opening baseline), b24 (Anna's errand).** This arc is closer to its
target than any other in the set except RCPI3544 and RCPI3191.

---

### RCPI2157 — two changes

**1. Give the Q1 three more beats after b15, and make them Talia's own motion toward the ring.**
This is the whole fix. The baseline runs six beats past the lowest point in RCPI2470 (b14 → b19) and
five in RCPI3256 (b15 → b20), and in both the final movement belongs to Talia. Concretely, from b15
(she sees the ring on Marcy's finger through the window):

- a beat where she decides — the decision must be **object-triggered, not pain-triggered**
  (`rel_ROF-G.md` §2, job 4);
- a beat where she is somewhere she has no right to be, which the baseline calls the delivered
  standing: "Talia is in the wrong by the house's law at the moment of delivery" (§7.4);
- a beat where the Alpha's arrival reaches her **while she is in that wrong room** — 2470 b19, "a
  voice on the other side of a curtain, and she is hiding from it."

Currently b16 (Anna catches her, she flinches and stays silent) and b17 (the attic) spend those
three beats on submission, and the arrival at the end of b17 belongs to Luna Layla.

**2. Cut the tormentors down to one hand.** Baseline §8.12, and it is absolute: one hand does all of
it. Marcy is the hand this arc already has, and she is standing on Talia's stolen identity — the
strongest stake in the set. Rosie and Anna (b9, b10, b16), the two workers who whip her (b8), the
enemy pack that burns the factory (b11), and the club patrons (b13) are five further sources that
each dilute her. Keep the orphanage worker's single dismissal at b5 — that is the institutional
ratification the baseline permits once (2470 b5) — and route everything else through Marcy or
through Marcy's instruments.

**Protect: b1 (the charge from a dying woman), b7 (an Alpha declaring the thief "the heir" on the
stolen object), and the complete absence of leg (c).** The private joke — a rival wearing a lineage
token as jewellery and not knowing it — is intact and is this arc's best asset.

---

## ACCURACY AUDIT

Every sentence of the form "[Character] did/said/felt X" above was re-read against the beat table it
cites before this file was finished. No fact was carried from one script into another. Items
deliberately **not** claimed, recorded here rather than filled in:

- **RCPI2157 does not name the Alpha who declares Marcy "the heir" (b7).** He is "the Alpha in the
  expensive suit." He is **not** identified as Alpha Edward, who appears separately at b10 as the
  Red Moon Alpha who sends Talia to private schools. No identification was made.
- **RCPI2157 does not state Marcy's relation to Talia or to any Alpha.** She is another orphanage
  child (b4) who leaves in a limousine (b8) and reappears at the pack house wearing the ring (b15).
  No family or household relation was imported from RCPI2470.
- **RCPI3567 is the only one of the four Group 1 arcs in which present-day characters are stated to
  know the prologue's meaning** (b21, b27). This was not carried to RCPI3409, RCPI3544 or RCPI3191,
  none of which states it.
- **RCPI3191 contains no Marcy.** Every statement about a rival in that section is an absence.
- **RCPI3411 contains no Damon.** The target-shape identification for that arc is stated as lower
  confidence for exactly this reason.
- **RCPI3487 b17 gives Damon no interior**; the beat table itself says "Not Talia's emotion — this
  is an orientation beat." No compulsion, dream, or scent was attributed to him.
- **RCPI6295 b19 is Damon's only stated interior beat**; his knowledge at the handover is that Jacob
  is dead at Red Moon (b20) and that his mate suffers (b19). He is **not** stated to know who or
  where she is.
- **RCPI3544 b13 and RCPI3409 b14 differ in who orders the murder** — the Council in RCPI3544, Marcy
  in RCPI3409. Kept distinct.
- Winner-side evidence is cited from `rel_ROF-A.md`, `rel_ROF-E.md`, `rel_ROF-F.md` and
  `rel_ROF-G.md`, which record full reads of those beat tables. The winners' beat tables were not
  re-read for this file; every winner claim is quoted as those files record it.
- Unverifiable pairings flagged: **none.**
