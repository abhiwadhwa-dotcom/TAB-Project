# Rule test — ROF / structural_constraint_early

**The question this file answers:** the winner rules in `rel_ROF-F.md` and `rel_ROF-C.md` were
derived from winners alone. Do the losing scripts in this signature actually BREAK them? A rule the
losers follow too is true of winners and useless as an explanation of why a script lost.

**Shape assignments taken as given** from `fault_ROF-structural_constraint_early.md` §1, not
re-derived: RCPI1956 → ROF-F · RCPI3562 → ROF-F · RCPI6240 → ROF-F · RCPI5954 → ROF-C.

**Sources read in full:** `rel_ROF-F.md` (all 8 parts) · `rel_ROF-C.md` (all 8 parts) ·
`beat_tables/RCPI1956.json` (21 beats) · `RCPI3562.json` (24 beats) · `RCPI5954.json` (21 beats) ·
`RCPI6240.json` (29 beats) — every beat, all three columns.

**Beat numbering:** none of the four losing tables carries an `n` field. Every `b#` is **positional**
— the nth beat object as listed in the file. Baseline beat numbers are as recorded in the `rel_*`
files.

## What counts as a rule here

One row per concrete statement in the `rel_*` file of what that shape's winners do. Compound
statements were **split** where the halves can come apart (e.g. "a non-social source contradicts her"
/ "she permits the smallest possible amount of belief") so that each call is a single fact.

Four kinds of statement were **excluded** rather than scored, and the exclusion is listed so nothing
looks hidden:
- **Permissions, not prescriptions** — "Talia *can* be kept ignorant for the whole Q1 without the
  story stalling" (ROF-F §2 consequence 4). Nothing to break.
- **Hedged statements** — "the pressure that hurts most is *usually* delivered by somebody with no
  power at all" (ROF-F §4). A rule with "usually" in it cannot be broken by one script.
- **Statements about a single winner** are kept but flagged in the row (e.g. ROF-F §7 #7 rests on
  RCPI6390 b18 alone; ROF-C §4's fifth pressure source on RCPI3388 B8 alone).
- **Exact duplicates across sections** were merged into one row, with both section numbers cited
  (e.g. ROF-F §3's "listener holds more than any character" = §7 #8; ROF-C §5 Track B step 5 =
  §7 #6). Where two sections say *near*-identical things but with a different test, both rows are
  kept and the overlap is named in the row.

**Cell key:** `BREAKS` / `FOLLOWS` with the beat that settles it · `N/A` — the configuration the
rule governs does not occur in this script · `UNTESTED` — the beat table cannot settle it.

**Verdict key:** `DISCRIMINATES` — every loser tested breaks it · `PARTLY` — some break, some follow
· `DOES NOT DISCRIMINATE` — every loser tested follows it · `UNTESTED` — no loser settles it.

---

## 1. ROF-F RULES — tested against RCPI1956, RCPI3562, RCPI6240

| # | Rule (ROF-F) | RCPI1956 | RCPI3562 | RCPI6240 | Verdict |
|---|---|---|---|---|---|
| F1 | §1 — Guest-and-host board: Damon is an outsider with more power than anyone in the house; Talia is the lowest-ranked person in that house. | FOLLOWS — b6 the house decorates for his arrival; b10 Talia is "wolf-less"; b20 she is sent with towels | FOLLOWS — b2 "their servant… and their shame"; b19 "the most powerful Alpha in the realm" at the temple | FOLLOWS — b1 she scrubs floors; b9 Damon outranks Edward in Council; b26 his delegation arrives as guests | **DOES NOT DISCRIMINATE** |
| F2 | §1 — Marcy can hurt Talia in public, in front of witnesses, and nothing happens to Marcy. | FOLLOWS — b10 public naming in the grand hall; b18 she has her beaten and thrown off the dock; no penalty | FOLLOWS — b14 slaps her inside the temple in front of Edward and Gideon; no penalty | FOLLOWS — b4 slap; b21 "her hand cracks across Talia's face"; no penalty | **DOES NOT DISCRIMINATE** |
| F3 | §1 — Edward can hurt Talia by hand and by decree. (Absent from 3 of 6 winners, so absence is legal.) | N/A — Edward never appears; b1 names him only as "the Redmoon alpha" | FOLLOWS — b5 "twists Talia's wrist viciously"; b14 "grabs Talia's collar and drags her away" | UNTESTED — b8 records him as "her worst nightmare" but he commits no act against her; b12 he fails to recognise her | **DOES NOT DISCRIMINATE** (n=1) |
| F4 | §1 — Talia is invisible to Damon's eyes even while his body is hunting her. | N/A — no Damon beat exists before b21 | N/A — they are never co-present before b23 | FOLLOWS — b15 he has her wrist in his hand and still asks "Who is this omega?"; b16 he releases her on Edward's account | **DOES NOT DISCRIMINATE** (n=1) |
| F5 | §1 — Nobody owes Talia anything: no debt, no obligation, no protection owed to her by any character. | FOLLOWS — b20 the debt runs the other way: "the debt is named before she can catch her breath" | FOLLOWS — no character owes her anything; Gideon's regard (b15) carries no obligation | FOLLOWS — b6 the rank increase is dangled, not owed; b21 it is withheld anyway | **DOES NOT DISCRIMINATE** |
| F6 | §1 — The servant class has its own hierarchy and Talia is under it (Anna, a lead Omega). | UNTESTED — Nora's rank relative to Talia is never stated; b6 shows them decorating together | FOLLOWS — b22 "Anna forces her to deliver towels" | FOLLOWS — b27 "Omega bully Anna corners Talia and orders her" | **DOES NOT DISCRIMINATE** |
| F7 | §2 — Leg (a): Damon is promised to or pursued by Marcy. Present in all six. | FOLLOWS — b10 "once she becomes Damon's Luna"; b11 "she is now pursuing Alpha Damon" | **BREAKS** — Marcy holds no claim on Damon in b1–b22; her first connection to him is b23, the merge beat | FOLLOWS — b10 "Edward offers his daughter Marcy to Damon as Luna" | **PARTLY** |
| F8 | §2 — Leg (b): Marcy holds power over or harms Talia. | FOLLOWS — b10, b18 | FOLLOWS — b3 "your very existence is a mistake"; b14 slap; b16 threat | FOLLOWS — b4 slap; b21 slap | **DOES NOT DISCRIMINATE** |
| F9 | §2 — Leg (c): the pull is present AND it starts before he meets her. The shape's defining property. | FOLLOWS — b6 heat at his name, b7 the dreams, b9 the buzzing, b14–b16 the dream itself, all pre-meeting (channel-inverted, legal per RCPI3294) | FOLLOWS — b19–b20, he holds the scent and the mirror-trace before any meeting | FOLLOWS — b13, the scent fires before either has spoken | **DOES NOT DISCRIMINATE** |
| F10 | §2 consequence 1 — The first meeting is a confirmation, not a discovery; no winner has Damon gradually won over. | FOLLOWS — b21, recognition on sight ("the exact eyes from her dream") | FOLLOWS — b24, "in the split second Talia was visible" the wolf confirms | FOLLOWS — b13, one drop of sweat and the wolf declares it | **DOES NOT DISCRIMINATE** |
| F11 | §2 consequence 2 — Damon's indifference to Marcy is explicit before Talia is ever an option; Marcy is never competition. | UNTESTED — no Damon interior beat anywhere | UNTESTED — no Damon–Marcy beat before b23 | UNTESTED — b10 the offer is made and his answer is not recorded; b11 is "fury" without a stated object; his one statement (b18) comes after b13 | **UNTESTED** |
| F12 | §3 (the one rule that holds across all six) — At the handover, Talia has never been told. | FOLLOWS — b21, no character tells her; the word mate never reaches her | FOLLOWS — b23, she reads only Marcy's fury | FOLLOWS — b24, "Alpha Damon" lands as neutral information | **DOES NOT DISCRIMINATE** |
| F13 | §3 + §7 #8 — The listener ends holding at least one fact no character holds; Talia holds the least. | **BREAKS** — b21, every signal in the arc is Talia's own (b6, b7, b9, b14–b16) and Damon holds none, so listener and Talia make the identical identification at the identical moment | FOLLOWS — b24 vs b22: Damon holds the mate-fact without the name, Talia holds the mirror-fact without knowing he seeks her; only the listener holds the join | FOLLOWS — b24, Talia hears his name and it "means nothing to her"; the listener holds the council moment she has buried | **PARTLY** |
| F14 | §4 — Marcy is the primary pressure and her means are fists and public spectacle. | FOLLOWS — b10 spectacle before other she-wolves; b18 the beating | FOLLOWS — b14 the slap, delivered in the temple | FOLLOWS — b4, b21 | **DOES NOT DISCRIMINATE** |
| F15 | §4 — Harm also arrives from her own level and it is collective, never one-to-one. (2 of 6 winners.) | FOLLOWS — b18 "having her beaten"; b19 "held down by unseen hands" | N/A — all harm is from above (Marcy, Edward) | N/A — all harm is from above (Marcy) | **DOES NOT DISCRIMINATE** (n=1) |
| F16 | §4 — The errand comes from below; it does not injure her, it moves her to the base's first scene. | FOLLOWS — b20 the towel order delivers her to the door at b21 | FOLLOWS — b22 delivers her to b23 | FOLLOWS — b27 delivers her to b28 | **DOES NOT DISCRIMINATE** |
| F17 | §4 — The fourth pressure is not a person: her own body (wolflessness / silenced wolf) is a source of harm in every script. | FOLLOWS — b3 "having no wolf meant she could never know what was real"; b13 "wolfless abomination"; b19 she cannot swim | FOLLOWS — b2 "her wolf went silent years ago"; b10 "I'm wolfless… I'm weak" | FOLLOWS — b27 "Without her wolf, she is defenseless" | **DOES NOT DISCRIMINATE** |
| F18 | §4 — The pressure that hurts most arrives immediately after a rise. | FOLLOWS — b17 she wakes propelled → b18 the beating and the dock | FOLLOWS — b12–b13 the vision → b14 the slap | FOLLOWS — b6 the dangled rank → b7 "Do it… or die"; b13–b14 the bond heat → b21 the slap | **DOES NOT DISCRIMINATE** |
| F19 | §5 Engine A — Each rung takes one more thing away from Damon that he previously used to control himself (6370 eight rungs, 5956 seven). | N/A — no Damon POV beat anywhere | UNTESTED — b19 is flagged in the model as base-script content, leaving b20 as the only writer-authored Damon beat before the merge; one rung cannot test a ladder | **BREAKS** — b13–b14, b15, b18 form three rungs and then stop; he is off the page for b19–b25, and b26 ("a pressure change before a storm") and b28 ("Stop!") cost him nothing new | **DISCRIMINATES** (n=1) |
| F20 | §5 Engine B — A rise-fall ladder in which each fall is strictly larger than the rise that preceded it. | FOLLOWS — b17 rise → b18–b19 the largest fall (beaten, drowning) | FOLLOWS — b12 the vision → b14 the slap; b22 the ember of hope → b23 terror | FOLLOWS — b6 hope → b7 the trap; b13–b14 → b21 "nothing changed" | **DOES NOT DISCRIMINATE** |
| F21 | §5 Engine B — The final fall is always the one that involves Damon. | **BREAKS** — the largest fall (b18–b19) is Marcy's and is then *reversed* by a rescue at b20, so the ladder ends on a rise; b21, her Damon beat, is a recognition she welcomes ("heat she has no permission to feel"), not a fall | FOLLOWS — b23, she walks in on Damon and Marcy and bolts in terror | FOLLOWS — b28, the room, Marcy's eyes, "Stop!", and she runs | **PARTLY** |
| F22 | §5 rule 1 — The rise is always made physical before it is destroyed; never an abstraction. | FOLLOWS — b6 "heat rises within her", b9 "a soft buzzing under her skin", then b16 the figure vanishes | FOLLOWS — b12 the vision in the glass, b13 the crack in the frame, destroyed at b14 | FOLLOWS — b14 the heat "settling in her bones", buried at b19–b20 | **DOES NOT DISCRIMINATE** |
| F23 | §5 rule 2 / §8 #8 — Every reversal against Marcy is charged to Talia at Marcy's next appearance; no winner lets Marcy lose and Talia keep the win. | FOLLOWS — b18, she speaks back and is beaten and thrown into the lake in the same beat | FOLLOWS — b7 the mirror refuses Marcy → b14 "You dare steal my vision?" | FOLLOWS — b21, the failed mission is charged straight back to her face | **DOES NOT DISCRIMINATE** |
| F24 | §6 Damon↔Talia Opening — Entry is not a relationship: a one-way sensory fact, or nothing at all. | FOLLOWS — b6 the fact is one-way and unknown to its holder's object (channel-inverted: Talia holds it) | FOLLOWS — b1 opens on a mythic object; the pair do not exist to each other | FOLLOWS — b1 opens on Talia under Marcy | **DOES NOT DISCRIMINATE** |
| F25 | §6 Damon↔Talia Midpoint exit — She leaves the encounter. She is never the one who stays. | **BREAKS** — b16, the dream-man walks away and *she* is the one who would stay: "her legs itch to chase him" | FOLLOWS — b23 "Talia bolts from the room in pure terror" | FOLLOWS — b17 she "vanishes into shadows"; b28 she bolts | **PARTLY** |
| F26 | §6 Damon↔Talia Handover exit — Unnamed, unspoken, unconsummated, physically adjacent. | FOLLOWS — b21, no words, no names, she is in the room | FOLLOWS — b24, he speaks to Marcy, never to her; no name | FOLLOWS — b28, one word ("Stop!"), no name | **DOES NOT DISCRIMINATE** |
| F27 | §6 Damon↔Marcy Opening — An arrangement he did not seek and does not want. | UNTESTED — no beat states his attitude | UNTESTED — no Damon–Marcy beat before b23 | FOLLOWS — b10 the offer is Edward's; b18 "I'm coming for the scent. Not the crown." | **DOES NOT DISCRIMINATE** (n=1) |
| F28 | §6 Marcy→Talia Opening — Established cruelty with no stated origin. | **BREAKS** — b11, the origin is given in full: she took George "only for sport" and discards him "the moment someone more powerful appears"; the listener line reads "it was never personal" | FOLLOWS — b3, b4, cruelty arrives with no cause offered | **BREAKS** — b1–b2, the Council exclusion is named as the cause, "turning her displaced frustration onto the one person she can control" | **PARTLY** |
| F29 | §6 Marcy→Talia Midpoint — Marcy's cruelty acquires a motive it did not have in the Opening, and the acquired thing is gone at exit. | FOLLOWS — b18, the audacity is the new motive; b19 the nerve is gone | FOLLOWS — b14, "You dare steal my vision?"; b13 the vision is already gone | FOLLOWS — b21, the failed mission is the new motive; the promised rank is gone | **DOES NOT DISCRIMINATE** |
| F30 | §6 Marcy→Talia Handover — Marcy is not in the room with Talia; the collision is saved for the base. | UNTESTED | UNTESTED | UNTESTED | **UNTESTED** — the baseline cannot settle it: §6 says the final beats separate them, while §7 #3 cites RCPI6390 b18 as Talia walking in on Marcy and Damon. All three losers cut on that same walk-in (b21 / b23 / b28), so the rule cannot be applied to the boundary beat without contradicting the baseline. |
| F31 | §6 Talia↔her own worth Opening — Settled, negative, and stated by her in her own voice. | FOLLOWS — b4 "the Moon Goddess's mistake"; b13 "a wolfless abomination" | FOLLOWS — b2 internalised erasure; b10 "I'm wolfless… I'm weak" | FOLLOWS — b1 servitude as identity; b6 "Surely, it was only more pain" | **DOES NOT DISCRIMINATE** |
| F32 | §6 Talia↔her own worth Midpoint — The source that contradicts her is **non-social**. | **BREAKS** — b15, a man in a dream engages her as an equal and counsels her in dialogue | FOLLOWS — b12, an object judged by the Goddess | FOLLOWS — b13–b14, an involuntary physical reaction and the heat in her own bones | **PARTLY** |
| F33 | §6 Talia↔her own worth Midpoint — She permits herself the smallest possible amount of belief. | **BREAKS** — b17, she wakes and acts on the counsel ("Take your fate into your own hands") with no smothering beat anywhere | FOLLOWS — b17 "No. That was impossible"; b21 "a cruel joke" | FOLLOWS — b6 hope smothered as it rises; b19, b22, b25 | **PARTLY** |
| F34 | §6 Talia↔her ally — There is no ally, or the ally is already scheduled to leave; support is removed before it can be used. | **BREAKS** — b20, Nora pulls her out of the lake and is still on the page at the handover | FOLLOWS — no ally exists; Gideon never acts | FOLLOWS — no ally exists anywhere in the 29 | **PARTLY** |
| F35 | §6 Damon↔his wolf — The wolf knows and Damon resists. | N/A — no Damon wolf in the Q1 | FOLLOWS — b19 he calls the claim "nonsense"; b20 "No. That's not possible." | **BREAKS** — b13 the wolf erupts "Mate!" and b14 he acts on it immediately; no beat of resistance anywhere in the 29 | **PARTLY** |
| F36 | §6 The third-party knower — sees what nobody else sees, and withholds. (3 of 6 winners.) | N/A — no knower | FOLLOWS — b6 and b15, Gideon looks and says nothing aloud | N/A — no knower | **DOES NOT DISCRIMINATE** (n=1) |
| F37 | §7 #1 — Talia is in unrefusable servant standing inside the house where Damon is a guest. | FOLLOWS — b6 decorating for his arrival; b20 sent with towels | FOLLOWS — b2, b5, b22 | FOLLOWS — b1, b27 | **DOES NOT DISCRIMINATE** |
| F38 | §7 #2 — The errand is issued by someone at or below her rank, not by Marcy. | FOLLOWS — b20, Nora, who is not Marcy and is shown decorating alongside her at b6 | FOLLOWS — b22, Anna | FOLLOWS — b27, Anna | **DOES NOT DISCRIMINATE** |
| F39 | §7 #3 — Damon is alone with Marcy, or about to be, and it is not satisfying him. | UNTESTED — b21 puts him with Marcy but records nothing of his state | FOLLOWS — b23 with Marcy; b24 his attention goes entirely to the girl who fled | FOLLOWS — b28, Marcy on her knees and he barks "Stop!" at the door | **DOES NOT DISCRIMINATE** |
| F40 | §7 #4 — Damon's compulsion is live, unspent, and **unnamed to anyone** at the handover. | **BREAKS** — there is no Damon compulsion to be live: no Damon beat exists in b1–b20, and the only recognition at b21 is Talia's | **BREAKS** — b20 it is confirmed ("She was here. Our mate.") and b24 confirmed again and named to Marcy in an order, "Find her. Now." | **BREAKS** — b15 he interrogates the whole Council about the scent; b18 he announces it to six Alphas; it is then unspent only because he leaves the page for b19–b25 | **DISCRIMINATES** |
| F41 | §7 #5 — Talia does not know she is his mate **and has already refused the idea at least once**. | **BREAKS** — b21 she makes a positive identification ("the exact eyes from her dream"); there is no refusal beat. b12's "No mate. No bond." is baseline despair and precedes every signal it would have to refuse (b14–b16); b7's "Nothing" conceals the dreams from Nora rather than refusing them | FOLLOWS — b17 "Could I have a fated mate?! No. That was impossible."; b21 "a cruel joke" | FOLLOWS — b19 "He was drunk. Or angry."; b22 "Nobody grabs nothing on purpose"; b25 the seal | **PARTLY** |
| F42 | §7 #6 — Marcy is publicly claimed or near-claimed, **and privately insecure**. | UNTESTED — b10–b11 state her ambition; no public claim and no private insecurity is recorded | UNTESTED — no claim exists before b23 | UNTESTED — b10 is a near-claim and b24 shows excitement, not insecurity; the tables record no private insecurity | **UNTESTED** |
| F43 | §7 #7 — The house's higher power is watching for imperfection. (Rests on RCPI6390 b18 alone.) | N/A — no house-Alpha figure in the Q1 | N/A — Edward is present but no watching-for-imperfection beat exists | N/A — Edward is present but no such beat exists | **UNTESTED** |
| F44 | §8 #1 — Talia never learns she is his mate inside the Q1. | FOLLOWS — b21, she identifies a face, not a bond | FOLLOWS — b23 | FOLLOWS — b24 | **DOES NOT DISCRIMINATE** |
| F45 | §8 #2 — Damon never speaks the bond to her face. | FOLLOWS — b21, he says nothing | FOLLOWS — b24, the words go to Marcy | FOLLOWS — b15 "Who is this omega?"; b28 "Stop!" | **DOES NOT DISCRIMINATE** |
| F46 | §8 #3 — No sustained scene together in which the two leads talk, are undisturbed, and both stay. | **BREAKS** — b15, a full two-way exchange in the dream: he engages her as an equal, shares her disbelief, and counsels her, undisturbed. The Q1 itself identifies him at b21 ("the exact eyes from her dream"). The scene ends by his choosing to leave (b16), not by interruption or her flight | FOLLOWS — b23, seconds, then she bolts | FOLLOWS — b13–b16 is contact in a room of six Alphas, and she is gone at b17 | **PARTLY** |
| F47 | §8 #4 — No winner lets Damon settle; a Q1 that ends with Damon at peace has removed the engine. | N/A — no compulsion exists to resolve (scored at F40) | FOLLOWS — b24 ends him in obsessive pursuit, not at peace | FOLLOWS — b18, b26, b28: he is not at peace. (His absence from b19–b25 is a different fault, scored at F19.) | **DOES NOT DISCRIMINATE** |
| F48 | §8 #5 — Marcy is never a point of view the listener tracks; no winner gives her an arc. | **BREAKS** — b11, she is given a tracked trajectory and a stated logic: she took George for sport, drops him for Damon, and the listener is handed the generalisation "the cruelty was just what powerful people do to powerless ones" | FOLLOWS — b7–b8 give her the one legal interiority beat, at the moment her claim is threatened | FOLLOWS — no interiority beat anywhere in the 29; she is a pressure source throughout | **PARTLY** |
| F49 | §8 #6 — No protector who stays; every source of support is removed before it can be used. | **BREAKS** — b20, Nora saves her life and is still present, having just placed her under obligation | FOLLOWS — b15, Gideon's reverence changes nothing and he never intervenes | FOLLOWS — nobody protects her at any point | **PARTLY** |
| F50 | §8 #7 — No person with power affirms her worth; every affirmation comes from a non-social source. | **BREAKS** — b15, the dream-man meets her "as a full person for the first time" and tells her to take her fate into her own hands | FOLLOWS — b15 is a silent look she cannot interpret, the same move as RCPI6390 b14; nothing is said aloud | FOLLOWS — no person affirms her at any point | **PARTLY** |
| F51 | §8 #9 — One of the two live questions ("who is she / whose scent" and "who hurts her") must survive into the base. | UNTESTED — "who hurts her" is answered from b10/b18, and "who is she" is never posed because no Damon beat exists; the table cannot settle whether an unposed question survives | FOLLOWS — b24, "Find her. Now." — the identity question is open at the cut | FOLLOWS — b15 "Who is this omega?" is never answered; b18 he travels on the scent alone | **DOES NOT DISCRIMINATE** |
| F52 | §8 #10 — No winner has the scent evidence be both correct and public. | N/A — no scent evidence and no Damon reading exist | **BREAKS** — b20 he reads the trace correctly ("She was here. Our mate.") and b24 makes it public by ordering Marcy to find her | **BREAKS** — b13 the reading is correct, b15 it is made public to the entire Alpha Council, b16 he rejects Edward's misattribution, b18 he announces the pursuit to six Alphas | **DISCRIMINATES** (n=2) |
| F53 | §8 #11 — The relationship is the destination of the Q1, never its starting position; no winner opens on a relationship. | **BREAKS** — b1–b2, a completed romantic relationship owns the opening: George rejects her at the altar and reveals the bond was fabricated; b8 gives it a token beat | FOLLOWS — b1 opens on a mythic object, one of the six legal openings | FOLLOWS — b1 opens on Talia scrubbing under Marcy | **PARTLY** |

---

## 2. ROF-C RULES — tested against RCPI5954

One loser aims at this shape, so every verdict here rests on **n=1**. A rule this script breaks is
not thereby proven to discriminate — it is proven only that *this* loser breaks it. Read the
DISCRIMINATES column in this table as "breaks it," not as "explains losing in general."

| # | Rule (ROF-C) | RCPI5954 | Verdict |
|---|---|---|---|
| C1 | §1 Tier 1 — Damon is accountable to nobody inside the pack and has more standing than his hosts. | FOLLOWS — b20 "a powerful Alpha"; b21 he is a guest in Red Moon's guest wing | **DOES NOT DISCRIMINATE** |
| C2 | §1 Tier 2 — the host pack's royalty, Marcy and her parents. | FOLLOWS — b4 "Princess Marcy"; b11 Alpha Edward; b18–b19 Luna Layla | **DOES NOT DISCRIMINATE** |
| C3 | §1 Tier 3 — enforcers who outrank Talia inside her own class. | N/A — no such character; the Omega boys at b5 and b7 are peers who refuse to help, not enforcers over her | **UNTESTED** |
| C4 | §1 Tier 4 — Talia carries a structural subtraction beneath her rank: the silent wolf, exclusion from the species. | FOLLOWS — b8 "Alone and wolfless"; b12 "her wolflessness at twenty made her a problem"; b13 the wolf does not come | **DOES NOT DISCRIMINATE** |
| C5 | §1 — Marcy hurts Talia with total impunity. | UNTESTED — Marcy commits no act against her; the only one is laughing at b10, which goes unanswered but is too thin to test impunity | **UNTESTED** |
| C6 | §1 / §8 — Damon is the only character who never uses power against Talia. | FOLLOWS — b17, he restrains himself and puts her down for the pack to find | **DOES NOT DISCRIMINATE** |
| C7 | §1 — Talia is invisible to Damon until the shape's inciting moment. | FOLLOWS — b1–b2 are the same rescue as b17 shown out of order; no earlier awareness exists | **DOES NOT DISCRIMINATE** |
| C8 | §2 Leg (a) — Damon is promised to or pursued by Marcy. Present in all three. | **BREAKS** — Marcy appears at b4, b6, b9, b10 and b15 holding no claim on him; her first connection to Damon is b21, the beat at which Q1 ends | **DISCRIMINATES** |
| C9 | §2 Leg (b) — Marcy holds power over and harms Talia, and in all three it is the first thing the Q1 does. | **BREAKS** — the Q1 opens on Talia dying to save Marcy (b1–b9); Marcy's only act toward her in 21 beats is being among those laughing at b10 | **DISCRIMINATES** |
| C10 | §2 Leg (c) — Damon is drawn to Talia. | FOLLOWS — b17, "inhales her citrus-and-freesia scent so deeply he considers stealing her" | **DOES NOT DISCRIMINATE** |
| C11 | §2 signature — Legs (a) and (b) are both fully established before leg (c) fires, and leg (c) detonates inside the physical staging of leg (a): Talia walks through a door and finds Marcy on her knees. | **BREAKS** — leg (c) fires at b17, a rescue; the staging arrives at b21 and contains no bond beat at all | **DISCRIMINATES** |
| C12 | §2 — The writing order is fixed: harm first → the promised match second → the bond third, with the bond inside the match's scene. | **BREAKS** — harm b4–b12, bond b17, match b21: the match is last, not second | **DISCRIMINATES** |
| C13 | §2 — Damon's wolf is a separate party that commands, confirms, and rebukes him; removing its dissent removes the only mechanism that makes him worth wanting. | **BREAKS** — no wolf beat exists anywhere in b1–b21; the restraint at b17 arrives with no command and no rebuke behind it | **DISCRIMINATES** |
| C14 | §2 — Talia's own wolf is written as an abandonment by a second party, not a condition. | FOLLOWS — b13, she hears a roar and thinks "her wolf is finally awakening" — an absent party that might return | **DOES NOT DISCRIMINATE** |
| C15 | §3 / §7 #1 — The bond is known to Damon as fact at the scent beat, and to nobody but him and the listener. | **BREAKS** — b17 names it as "something neither can name"; no wolf declares mate, so the bond is never established on Damon's side | **DISCRIMINATES** |
| C16 | §3 — The listener learns the bond from inside Damon's head and never before he does. | **BREAKS** — b15, the listener column names it ("this is the mate pull, felt one-sidedly through her wolflessness") two beats before any Damon interior | **DISCRIMINATES** |
| C17 | §3 — Talia does not know at the handover in any of the three. | FOLLOWS — b18 "her unknown hero"; b20 she prays the Alpha is out | **DOES NOT DISCRIMINATE** |
| C18 | §3 / §8 — Marcy never learns it is a bond; bond secrecy holds absolutely. | FOLLOWS — no beat gives Marcy any knowledge of it | **DOES NOT DISCRIMINATE** |
| C19 | §3 / §7 #2 — Damon does not have her name at the handover; they have not been introduced. | FOLLOWS — b17, he puts her down without learning who she is. (The winners' demand beat — "Who was that girl?" — has no equivalent here) | **DOES NOT DISCRIMINATE** |
| C20 | §3 — The asymmetry: the woman who wants Talia destroyed can find her and the man who wants to protect her cannot. | UNTESTED — Marcy plainly knows her (b4 onward), but no beat gives Marcy a motive to destroy her | **UNTESTED** |
| C21 | §7 #7 — Talia's abuse is legible on her body and unexplained to Damon. | FOLLOWS — b17, he carries her bleeding and never learns what was done or by whom | **DOES NOT DISCRIMINATE** |
| C22 | §4 Source 1 — Marcy's violence, delivered personally, with an object of wealth, always carrying a class statement, always unconsequenced. | **BREAKS** — no Marcy violence exists in any beat; at b4–b9 she is the one being rescued and at b15 she flees | **DISCRIMINATES** |
| C23 | §4 Source 2 — the errand is issued from Talia's own level (Anna in all three); she is sent through the door by someone she cannot refuse. | **BREAKS** — b19, the order comes from Luna Layla, Tier 2 royalty, not from her own class | **DISCRIMINATES** |
| C24 | §4 Source 2 / §8 — The errand is coerced: Talia never chooses to walk into the room. | FOLLOWS — b19 she is ordered back to work; b20 she walks it injured, stopping to catch her breath | **DOES NOT DISCRIMINATE** |
| C25 | §4 Source 3 — structural harm from no person: the missing wolf removes her capacity to defend herself. | FOLLOWS — b8 "Alone and wolfless, Talia hurls rocks"; b12 | **DOES NOT DISCRIMINATE** |
| C26 | §4 Source 4 — Damon's attention is itself a hazard to her before it is ever a help, and he cannot see that it is. | **BREAKS** — b17 his attention produces her survival, and b19 the pack erases the rescue entirely; his involvement creates no danger to her anywhere | **DISCRIMINATES** |
| C27 | §5 Track A step 1 — the ladder opens on absorbing harm without reaction; resigned numbness. | **BREAKS** — b5 she shouts for action and moves toward the woods; b8 she throws rocks and advances on the beast with a branch. No absorbed-harm beat opens the Q1 | **DISCRIMINATES** |
| C28 | §5 Track A step 5 — the one involuntary admission that she still wants something. "The step a writer cannot skip." | FOLLOWS — b13, "wild desperate hope… that all this suffering might produce the transformation she has always lacked" | **DOES NOT DISCRIMINATE** |
| C29 | §5 Track A step 8 — terminal expectation at the handover. | FOLLOWS — b20, "the prayer is not hope but dread… stepping toward another predator" | **DOES NOT DISCRIMINATE** |
| C30 | §5 Track B — the five-step compulsion trail in order: involuntary recognition → command → the wolf's rebuke → restraint → the override. | **BREAKS** — b17 plays restraint, step 4, as the only step; there is no command beat, no rebuke beat, and no override | **DISCRIMINATES** |
| C31 | §5 step 5 / §7 #6 — Damon is in motion on scent alone at the handover, not at rest; the Q1 closes on a man losing an argument with himself. | **BREAKS** — b17 is a completed decision and his last appearance; he is absent from b18, b19, b20 and does not act at b21 | **DISCRIMINATES** |
| C32 | §6 Talia↔Marcy Opening — owner and object, violence as routine, no explanation offered. | **BREAKS** — b4–b9, Talia risks her life for Marcy; the opening standing is rescuer and rescued | **DISCRIMINATES** |
| C33 | §6 Talia↔Marcy Midpoint — Talia becomes a witness, a new and worse category than servant, and retribution is certain. | FOLLOWS — b21, she walks into something "she was never meant to see, involving the woman who already targeted her for violence" | **DOES NOT DISCRIMINATE** |
| C34 | §6 Talia↔Damon Opening — no relationship, mutual non-existence, and the narration marks it. | **BREAKS** — b1–b2 open with him carrying her and speaking into her ear: "Stay with me, little one. Don't you dare die on me." | **DISCRIMINATES** |
| C35 | §6 Talia↔Damon Midpoint — one-way and inverted: he holds wonder, she holds threat assessment. | **BREAKS** — b15, "even through her agony she feels drawn to the black wolf"; b18, "her unknown hero" | **DISCRIMINATES** |
| C36 | §6 Talia↔Anna — Anna is the entire mechanism at the midpoint and disappears once used. | N/A — no Anna-equivalent in the table | **UNTESTED** |
| C37 | §6 Damon↔Marcy Handover — ejected with contempt, institutional bond untouched. | UNTESTED — the Q1 cuts at b21, before any ejection | **UNTESTED** |
| C38 | §6 Damon↔his own wolf Handover — the wolf has won; he ends the Q1 taking instruction from it. | **BREAKS** — no wolf exists in the Q1 to win. (Same absence as C13, stated as a separate rule in the baseline) | **DISCRIMINATES** |
| C39 | §6 / §8 Talia↔her own wolf — still silent at the handover; the bond is never reciprocated biologically. | FOLLOWS — b13–b14, the roar is not hers | **DOES NOT DISCRIMINATE** |
| C40 | §6 The listener — positioned in the first beat as protector-witness to an injustice. | FOLLOWS — b1 positions the listener on her survival; the injustice frame lands at b10–b12 | **DOES NOT DISCRIMINATE** |
| C41 | §7 #3 — Talia reads Damon as a threat **and has evidence for it**; her fear must be rational at handover. | **BREAKS** — b15 and b18 run warmth toward him across beats. Disclosed: b20 does show dread of "Alpha Damon", but that dread rests on his rank, not on any encounter — her only two actual encounters with him (b2, b17) were tender, and she does not know they were the same man | **DISCRIMINATES** |
| C42 | §7 #4 — Marcy is sexually rejected but institutionally still attached, with a rivalry-shaped motive to destroy Talia. | **BREAKS** — no match exists to be rejected; b21 is the first Damon–Marcy beat and no motive against Talia is established | **DISCRIMINATES** |
| C43 | §7 #5 / §8 — Talia is alone, unprotected, wolfless; no ally exists on-page or off-page. | FOLLOWS — b7 the Omegas refuse; b11 Edward watches; b19 Layla erases the rescue and sends her to work | **DOES NOT DISCRIMINATE** |
| C44 | §8 — No winner opens on Damon; the powerful man is introduced only after the listener has already committed to her. | **BREAKS** — b1–b2 introduce him in the first two beats, and b2's listener column records the pull toward him: "Pulled toward the stranger… listener wants to know who this is" | **DISCRIMINATES** |
| C45 | §8 — No mutual, acknowledged meeting between the leads inside the Q1. | FOLLOWS — b1–b2 and b17 have her dying or unconscious; she never acknowledges him | **DOES NOT DISCRIMINATE** |
| C46 | §8 — No winner lets Talia interpret Damon's attention as attraction; the outer boundary is one beat of unnamed awe. | **BREAKS** — b15 to b18 sustains it across beats, and b18 names him "my unknown hero" | **DISCRIMINATES** |
| C47 | §8 — No winner punishes Marcy for the violence inside the Q1, and no winner lets Damon learn who did it. | FOLLOWS — b17 he never learns; b19 the pack erases the event rather than answering for it | **DOES NOT DISCRIMINATE** |
| C48 | §8 — No winner resolves anything at the end of the Q1; all three close on active, involuntary pursuit at night. | **BREAKS** — b17 resolves the rescue as a completed decision, and the Q1 closes at b21 on Talia at the door with Damon absent from the four preceding beats | **DISCRIMINATES** |
| C49 | §8 — No winner makes Marcy's humiliation feel like a loss; sympathy for Marcy at any point is outside this shape. | **BREAKS** — b4 and b6 put Marcy shrieking in a cave behind a bloodlusted wolf, and the listener fears for her until the laughter at b10 revokes it — six beats of sympathy | **DISCRIMINATES** |
| C50 | §4 fifth source — a named, concrete forward-pointing threat. (Rests on RCPI3388 B8 alone.) | N/A — no stated forward threat; b12's revelation is backward-looking | **UNTESTED** |

---

## 3. SUMMARY

**103 rules tested** — 53 ROF-F rules against three losers, 50 ROF-C rules against one.

| Verdict | ROF-F (n=3 losers) | ROF-C (n=1 loser) | Total |
|---|---|---|---|
| **DISCRIMINATES** — every loser tested breaks it | 3 | 23 | **26** |
| **PARTLY** — some break it, some follow it | 15 | 0 (impossible with one loser) | **15** |
| **DOES NOT DISCRIMINATE** — every loser tested follows it | 31 | 21 | **52** |
| **UNTESTED** | 4 | 6 | **10** |

**Half the rulebook is a build requirement, not a failure explanation.** 52 of 103 rules are
followed by every loser that could be tested against them. These are true of winners, true of
losers, and cannot tell you why any of these four scripts lost. They include most of the power
structure (F1–F6), most of the pressure architecture (F14–F18), the whole escalation grammar except
one clause (F20, F22, F23), the errand mechanism in both shapes (F16, F37, F38 / C24), and — the
sharpest case — **five of the eleven "what breaks this shape" items in ROF-F**: #1 (F44), #2 (F45),
#4 (F47), #8 (F23) and #9 (F51). Every loser here keeps Talia ignorant of the bond and keeps Damon
from ever speaking it to her face, and both losers with a Damon on the page leave him unsettled.
Those rules cannot explain a loss in this signature.

**Per-loser break counts, ROF-F (out of 53 rules):**

- **RCPI3562 — 3 breaks, 42 follows** (3 N/A, 5 untested). F7 (leg (a) absent until the merge beat),
  F40 (the compulsion is spent and named), F52 (the evidence is read correctly and made public).
- **RCPI6240 — 5 breaks, 41 follows** (3 N/A, 4 untested). F19 (the ladder stops at b18), F28
  (Marcy's motive is stated), F35 (Damon never resists his wolf), F40, F52.
- **RCPI1956 — 14 breaks, 24 follows** (8 N/A, 7 untested). The outlier in this signature; its
  breaks cluster in the relationship grammar (F32, F33, F34, F46, F48, F49, F50) rather than in the
  compulsion mechanics.

This is the finding the fault file anticipated: **two of these four scripts are relationally sound in
almost everything the baseline states**, and a rulebook that scores them 3-out-of-53 and 5-out-of-53
is not, on its own, going to separate winners from losers.

**Exactly one ROF-F rule is broken by all three losers: F40** — *the compulsion must reach the
handover live, unspent, and unnamed to anyone.* The only other rule broken by more than one is F52
(the evidence must not be both correct and public), broken by 3562 and 6240 and not applicable to
1956. Everything else in the 53-rule ROF-F set is broken by at most one script. That is the whole of
what this signature falsifies against.

**The ROF-C column is not evidence of discrimination.** RCPI5954 breaks 23 of 50 rules, but with one
loser there is no way to know which of those 23 the other ROF-C losers also break. Treat the
23 as "what this script does differently from the three ROF-C winners," not as 23 validated
predictors.

**Two rules are untestable by construction, not by accident.** F30 (Marcy not in the room at the
handover) cannot be applied at all, because `rel_ROF-F` §6 and §7 #3 disagree about whether the
walk-in beat counts — and all three ROF-F losers cut on exactly that beat. F42 (Marcy privately
insecure) asks for an interior state the beat tables do not record for her in any script.

---

## ACCURACY AUDIT

Re-read against the source before finishing:

- **Every BREAKS and FOLLOWS call carries a positional beat number.** Calls that could not be
  anchored to a beat were moved to UNTESTED (F3/6240, F6/1956, F11 all three, F19/3562, F30, F39/1956,
  F42, F51/1956, C5, C20, C37), not guessed.
- **Calls deliberately NOT stretched toward BREAKS,** each of which the fault file's prose might have
  invited: F50/3562 (Gideon's b15 is a silent look, the same move as the winner RCPI6390 b14 — so it
  FOLLOWS, even though the fault file counts b15 among 3562's excess confirmations); F47/6240
  (Damon is off the page from b19, but the rule tests whether he is *at peace*, and he is not);
  F13/3562 (the listener does hold the identity join at b24 — the fault file's complaint is about the
  strength of that advantage, not its absence); F44/6240 (b24's "Alpha Damon" means nothing to her,
  so she has not learned anything); F33/3562 (she refuses twice, b17 and b21 — the fault file's
  charge is the *number* of confirmations, which is not a rule stated in `rel_ROF-F`).
- **One finding not in the fault file:** F7 — RCPI3562's leg (a) is absent until b23, the same
  failure the fault file names for RCPI5954 under ROF-C. Marcy's claim on Damon appears nowhere in
  b1–b22; b1's mirror "reveals future mates" and b7 is her bid for worth, neither of which states a
  match with Damon.
- **Character-action pairings checked:** the slap at RCPI3562 b14 is Marcy's, the collar and the
  dragging in the same beat are Edward's, the wrist-twist at b5 is Edward's, the errand at b22 is
  Anna's. In RCPI1956 the rescuer and the errand-giver at b20 are the same character, Nora; George,
  not Damon, is the man at the altar (b1–b2). In RCPI6240 the slaps at b4 and b21 are Marcy's, the
  scent misattribution at b16 is Edward's, the errand at b27 is Anna's. In RCPI5954 the line "Kill or
  be killed, orphan" is Edward's (b11), the hospital-wing voice at b18–b19 is Luna Layla's, and the
  table does **not** state whether Marcy knew the attack was staged — recorded as an absence at C5
  and C42, not filled in.
- **RCPI3562 b19 is flagged in the model as base-script content**, so no rule call rests on it alone:
  F19 is marked UNTESTED for that reason, and F35/F52 rest on b20 and b24.
- **No fact, line or character function was carried from one losing table into another, or from a
  baseline script into a loser.**
- Unverifiable character-action pairings: **none.**
