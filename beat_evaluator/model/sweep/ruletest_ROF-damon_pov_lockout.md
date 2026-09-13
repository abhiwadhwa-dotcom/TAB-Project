# Rule test — ROF · `damon_pov_lockout`

**The question.** The winner rules in `rel_ROF-A.md` and `rel_ROF-F.md` were derived from winners alone. Do the losing scripts in this fault signature actually break them? A rule that the losers follow too cannot explain why a script lost, however true it is of the winners.

**Shape assignments — taken from §1 of `fault_ROF-damon_pov_lockout.md`, not re-derived:**

| Script | Shape it is aiming at, per §1 | Tested against |
|---|---|---|
| RCPI6608 | ROF-A for b1–b10; "merges into a Damon-compulsion first-contact arc at b11" | Both rule sets |
| RCPI6087 | "a Damon-compulsion first-contact arc, not ROF-A" | ROF-F only |
| RCPI6373 | same | ROF-F only |
| RCPI6630 | same | ROF-F only |
| RCPI6372 | **"aiming at neither; it is a single-situation vigil"** | **Nothing** |

§1's nearest corpus label for the Damon-compulsion arc is ROF Template F, offered there as "a pointer, not a verified classification." `rel_ROF-F.md` is therefore used as the rule source for 6087 / 6373 / 6630 / 6608-b11-on, and that caveat rides every ROF-F verdict below.

**Three limits on this test, stated before the tables because they bound every verdict in them:**

1. **The ROF-A column has one script in it.** Only RCPI6608 is assigned to ROF-A. Every ROF-A verdict below rests on a single script, so "DISCRIMINATES" there means *the one loser assigned to this shape breaks it* — not that the rule separates winners from losers as a class.
2. **RCPI6372 tests nothing.** §1 assigns it to no winning shape, so 0 of the 99 rules below are testable against it. Its presence in the fault file is not evidence for or against any rule.
3. **Winner-universality is marked on every ROF-F rule.** A rule only 2 or 3 of the six ROF-F winners follow cannot explain a loss even when all four losers break it, because half the winners break it too. Those rules carry a `[n/6]` flag and are excluded from the headline count at the end.

**Beat numbering.** None of the five beat table JSONs carries an `n` field. All beat numbers below are 1-indexed positional, the same convention §1 of the fault file uses.

**Verdict convention.** Verdicts are computed over *testable* cells only. Where a cell is marked UNTESTED the beat table cannot settle the rule, and the verdict names how many cells were testable.

---

## TABLE A — ROF-A rules (`rel_ROF-A.md`), tested against RCPI6608

RCPI6087, RCPI6372, RCPI6373 and RCPI6630 are **N/A on every row** — §1 states none of them is aiming at ROF-A. That column is omitted rather than repeated 42 times.

| # | Rule (ROF-A) | RCPI6608 | Verdict |
|---|---|---|---|
| A1 | Opens on the abandoned infant as folklore told about someone else, not in Talia's present | **FOLLOWS** — b1–b3, the birth narrated as a celestial event before she is a person | DOES NOT DISCRIMINATE |
| A2 | The folklore opening then collapses into first person on her own claim ("that baby was me") | **BREAKS** — b1–b30 are third-person throughout; no first-person claim anywhere | DISCRIMINATES |
| A3 | A supernatural check on the infant confirms her importance before she can know it | **FOLLOWS** — b1 every dark force feels her first breath; b4 the Goddess summons wind to slow the fall | DOES NOT DISCRIMINATE |
| A4 | The pack takes her in as a claim on her, not a rescue | **FOLLOWS** — b5 Edward "claims the infant as a resource"; b6 "a resource to be shaped from birth" | DOES NOT DISCRIMINATE |
| A5 | Talia refuses the claim in her own voice — "They didn't save me. They condemned me." | **BREAKS** — b5–b7 are narrated about her; she has no line in any beat of the table | DISCRIMINATES |
| A6 | Years compressed into attrition, stated as history not scene | **FOLLOWS** — b7, cooking and cleaning before she can read, scraps, the moldy attic mattress | DOES NOT DISCRIMINATE |
| A7 | Talia takes harm from three directions — above her, her own level, her own body — and gives none | **FOLLOWS** — b5–b6 Edward; b7 and b17 the pack and the omegas; b7 her own hollowness | DOES NOT DISCRIMINATE |
| A8 | A law above every person makes her legally sacrificeable on a date; no individual has to decide | **BREAKS** — no law and no date in any beat; b5–b6 substitute Edward's private calculation | DISCRIMINATES |
| A9 | Edward's desire for her is listed as a reason she is hunted, never as protection | **BREAKS** — b5–b6 his appetite is economic, not sexual; no beat states he wants her | DISCRIMINATES |
| A10 | Cruelty comes across the hierarchy, from rank-equal Omega girls, as sport | **FOLLOWS** — b7 "the pack mocks and shoves her"; b17 Anna and the omegas corner her "as a cruel joke" | DOES NOT DISCRIMINATE |
| A11 | Nobody is below Talia; there is no downward direction on the board | **FOLLOWS** — b7, b17, b21: she is at the floor in every beat she appears in | DOES NOT DISCRIMINATE |
| A12 | The physical threat rises to a ceiling and then nothing after it is more dangerous | **BREAKS** — b22, Marcy "immediately plans revenge" after b21's peak; the danger is still rising at the cut | DISCRIMINATES |
| A13 | The threat is withdrawn without her defeating it | **BREAKS** — b22 and b24: not withdrawn; two parties are hunting her when the Q1 ends | DISCRIMINATES |
| A14 | Talia never beats the hunt — no fighting, no clever hiding, no outrunning | **FOLLOWS** — b21, shoving a cabinet against the attic door is defensive and defeats nothing | DOES NOT DISCRIMINATE |
| A15 | The divine party is cold, broken, eroded — "cold, and watching"; no comfort from above | **BREAKS** — b4 "the way a mother senses her child crying"; b5 "the divine mother"; b9 anguished watching | DISCRIMINATES |
| A16 | The divine power answers a petition before it is spoken | **BREAKS** — no petition anywhere in b1–b30 | DISCRIMINATES |
| A17 | Only Talia can reach the divine power; no other party petitions it | **FOLLOWS** — no beat has any character address the Goddess; b14 she steers Damon without contact | DOES NOT DISCRIMINATE |
| A18 | Talia petitions from the floor and apologises for asking before she asks | **BREAKS** — absent from b1–b30; she never addresses the Goddess, never names her, is never told she exists | DISCRIMINATES |
| A19 | Her self-worth descends to its floor — degradations become facts about her | **FOLLOWS** — b8, "after enough years, Talia believes it herself" | DOES NOT DISCRIMINATE |
| A20 | Faith rises — the one upward step in the whole Q1 | **BREAKS** — absent; b8 is the floor and nothing rises after it | DISCRIMINATES |
| A21 | The ask escalates by getting smaller; the large version is explicitly refused | **BREAKS** — absent from b1–b30; she asks for nothing anywhere | DISCRIMINATES |
| A22 | The price she will pay escalates to everything | **BREAKS** — absent from b1–b30 | DISCRIMINATES |
| A23 | Talia never asks for justice, revenge, freedom, or power | **FOLLOWS** — she asks for nothing in b1–b30; compliance by absence | DOES NOT DISCRIMINATE |
| A24 | Marcy never sees, speaks to, harms, or is aware of Talia, and is in no catalogue of who hurts her | **BREAKS** — b8 labels her defective; b18 the look that precedes a beating; b22 revenge; b24 the ring bruise | DISCRIMINATES |
| A25 | Marcy has no interior | **FOLLOWS** — b22's emotion column is written as "two opposing forces"; b29's is Damon's contempt | DOES NOT DISCRIMINATE |
| A26 | Marcy has no stake and no scene of her own | **BREAKS** — b14 the marriage, b16 the calculated entrance, b22 the revenge plan, b29 the humiliation | DISCRIMINATES |
| A27 | Marcy is given none of the listener's sympathy | **FOLLOWS** — b29 listener state is "Dark satisfaction at the power inversion" | DOES NOT DISCRIMINATE |
| A28 | Damon is never drawn to Talia — no meeting, glimpse, scent, or name; he cannot be shown looking for her | **BREAKS** — b12 visions, b19 eyes meet, b20 the scent and "Mine", b23–b24 he hunts her | DISCRIMINATES |
| A29 | Talia never learns Damon exists and has no feeling toward him of any kind | **BREAKS** — b18 she opens his door; b19 his command reaches her; b21 "now an Alpha is coming for her too" | DISCRIMINATES |
| A30 | Damon's engagement to Marcy is present only in the final beat | **BREAKS** — b14 of 30, then b16, b18, b22, b29 | DISCRIMINATES |
| A31 | The engagement is transactional and cold, contemptuous where he speaks | **FOLLOWS** — b14 "means nothing — a transaction"; b29 the strip-and-circle | DOES NOT DISCRIMINATE |
| A32 | Damon is never introduced sympathetically | **BREAKS** — b23 "wry sympathy," b26 "tender anticipation," b28 "aching tension" in the listener column | DISCRIMINATES |
| A33 | Damon is not likeable on arrival to Talia | **FOLLOWS** — b18–b21, what she sees first is Marcy between his knees, and she reads him as a killer | DOES NOT DISCRIMINATE |
| A34 | The antagonists get no scene, no POV, no voice — they exist only inside Talia's narration | **BREAKS** — b5–b6 Edward's own scene, b16 the banquet, b22 Marcy's plan, b29 Edward's roar | DISCRIMINATES |
| A35 | Talia has zero allies — no friend, sibling, mentor, kind servant, or sympathetic pack member | **FOLLOWS** — b7, b17, b21: no such character exists anywhere in the table | DOES NOT DISCRIMINATE |
| A36 | No character intervenes for Talia | **BREAKS** — b29, Damon confronts Edward on omega treatment and implicates Marcy on her behalf | DISCRIMINATES |
| A37 | The Goddess-to-Damon dispatch is the last thing the listener receives, in the final beat | **BREAKS** — b10 of 30, nineteen beats early | DISCRIMINATES |
| A38 | The listener alone holds the connection between the two leads | **BREAKS** — b20 Damon holds it; b30 Caden and Maya hold a file on her | DISCRIMINATES |
| A39 | At the handover the listener is ahead of every character in the shape | **BREAKS** — b30, the envelope's contents are shown to Damon and withheld from the listener | DISCRIMINATES |
| A40 | The answer is never confirmed to Talia; at most a narrator's "maybe" | **FOLLOWS** — b21, she learns nothing; she reads Damon as a second threat | DOES NOT DISCRIMINATE |
| A41 | Talia's position is unchanged at the handover and no pack member has learned anything | **BREAKS** — b22 Marcy now knows Damon wants her; b30 Caden and Maya hold a file | DISCRIMINATES |
| A42 | Talia reaches the handover alive, uncaught, with nothing resolved | **FOLLOWS** — b21 (qualifier: she is in the packhouse attic, not away from the pack) | DOES NOT DISCRIMINATE |

**Table A tally — 42 rules, one script:** 24 DISCRIMINATES · 0 PARTLY · 18 DOES NOT DISCRIMINATE · 0 UNTESTED.

---

## TABLE F — ROF-F rules (`rel_ROF-F.md`), tested against the four Damon-compulsion arcs

RCPI6372 is **N/A on every row** — §1 assigns it to no shape. That column is omitted rather than repeated 54 times. The RCPI6608 column covers **b11–b30 only**, the stretch §1 assigns to this shape.

`[n/6]` = how many of the six ROF-F winners the file itself states follow the rule. Unmarked rules are stated for all six.

### §1 — the power structure

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F1 | Guest-and-host board: Damon is an outsider with more power than anyone in the house; Talia is its lowest-ranked person | FOLLOWS — b1 guest bedroom, b9 he summons Edward; b4 she is the omega in the kitchen | FOLLOWS — b2 he arrives at Red Moon, b3 the omegas, b18 he meets Edward | FOLLOWS — b17 he travels to Red Moon as a guest; b20 "omega slave" | FOLLOWS — b15 enters Red Moon Palace; b17 Talia the servant | DOES NOT DISCRIMINATE |
| F2 | Marcy can hurt Talia in public with witnesses and **nothing happens to Marcy** — no beat in any of the six penalises her | **BREAKS** — b14 Edward roars at her for it; b15 Damon strips and strikes her | **BREAKS** — b18 planted as a political liability, b19 the punishment | **BREAKS** — b37 Edward forced to name her; b38–b39 the punishment | **BREAKS** — b29 Edward roars at her and Damon humiliates her | **DISCRIMINATES** |
| F3 | Edward can hurt Talia by hand and by decree | BREAKS — b9, b14: he is positioned as enforcer against her abuse, never as a source of it | BREAKS — b3 he fails to notice the flinch, b18 he deflects; he never harms her | BREAKS — b37: he is the party confronted, not a source of harm | FOLLOWS — b5–b6, he claims the infant, suppresses her wolf, strips her name | PARTLY |
| F4 | `[2/6]` Talia is invisible to Damon's eyes even while his body hunts her — he walks past her to Marcy | BREAKS — b4, he finds the right person at the first attempt | BREAKS — b5, eyes meet on her first entrance | BREAKS — b19, he tests Marcy and correctly rejects her: "No citrus. No freesia" | BREAKS — b19–b20, he sees and identifies her | DISCRIMINATES `[2/6]` |
| F5 | `[2/6]` Talia is invisible to the room | UNTESTED — no beat places her in a populated room | BREAKS — b5, both Damon and Marcy register her instantly | BREAKS — b20, both register her instantly | BREAKS — b18, both register her instantly | DISCRIMINATES (3 of 4 testable) `[2/6]` |
| F7 | **Nobody owes Talia anything** — no debt, no obligation, no protection owed by any character | **BREAKS** — b6 "I won't hurt you"; b9 he extracts Edward's promise to investigate | **BREAKS** — b12 he swears he will not hurt her; b18 he acts to protect her | **BREAKS** — b36 "A home… No one will ever lay a hand on you again" | **BREAKS** — b25 he vows not to hurt her; b29 he confronts Edward for her | **DISCRIMINATES** |

### §2 — the core configuration

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F8 | Leg (a): Damon is promised to or pursued by Marcy | FOLLOWS — b14 she is ordered to win him "by any means necessary"; b15 she offers herself | FOLLOWS — b4 she arrives sharpened; b8 the kiss; b19 she comes to fix things | FOLLOWS — b4 the ultimatum marriage; b18, b24 | FOLLOWS — b14 the political marriage | DOES NOT DISCRIMINATE |
| F9 | `[5/6]` Leg (b): Marcy holds power over or harms Talia | FOLLOWS — b5 the ring bruise | FOLLOWS — b6, b11 | FOLLOWS — b26, b34 | FOLLOWS — b18, b22, b24 | DOES NOT DISCRIMINATE |
| F10 | Leg (c): Damon is drawn to Talia and the pull **starts before he meets her** | FOLLOWS — b1–b3 precede the b4 contact | BREAKS — b1–b4 carry no pull; the bond originates at b5, on sight | FOLLOWS — b12 the curse, b15–b16 her scent on the invitation, all before b20 | FOLLOWS — b12 visions, b13 the wolf, b14 the journey, all before b19 | PARTLY |
| F11 | The first meeting is a confirmation, not a discovery — recognition, never gradual attraction | FOLLOWS — b5, "Mate" on the chin-lift | FOLLOWS — b5, "Mate" | FOLLOWS — b20–b21, the wolf howls "Mate" in confirmation | FOLLOWS — b20, "Mine" | DOES NOT DISCRIMINATE |
| F12 | Marcy is never romantic competition; Damon's indifference is explicit | FOLLOWS — b15, contempt "without desire or anger" (note: his only Marcy beats are b14–b15, after Talia) | FOLLOWS — b2 the revenge mission; b8 "an absolute, yawning nothing" | FOLLOWS — b4 the cage, b19 the scent test, b24 "Get out" | FOLLOWS — b14 "means nothing — a transaction" | DOES NOT DISCRIMINATE |
| F13 | `[3/6]` The pull attaches to the wrong body — the scent arrives before the person and can be stolen or misread | BREAKS — b4, no misattribution at any point | BREAKS — b5 | BREAKS — b19, he rules Marcy out correctly | BREAKS — b20 | DISCRIMINATES `[3/6]` |

### §3 — who knows what

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F15 | At the handover, Talia has never been told she is his mate | FOLLOWS — b5–b6, "Mate" is internal and unspoken | FOLLOWS — b12, he presses and swears but never names it | FOLLOWS — b36, he withholds it and says only "Because" | FOLLOWS — b25, never told | DOES NOT DISCRIMINATE |
| F16 | The listener is the only party with the complete picture | FOLLOWS — b14, the listener holds Marcy's weaponisation and the bond at once; no character holds both | FOLLOWS — b6 the listener sees the trap first; b1's flash-forward is held by no character | FOLLOWS — b22, the listener holds Damon's compulsion and Talia's experience simultaneously | BREAKS — b30, the envelope's contents go to Damon and are withheld from the listener | PARTLY |
| F17 | `[3/6]` Damon reaches the handover holding a confident **wrong** answer | BREAKS — b5, he has the right person | BREAKS — b10 | BREAKS — b21 | BREAKS — b20 | DISCRIMINATES `[3/6]` |

### §4 — where the pressure comes from

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F18 | Harm reaches Talia from three directions — above, her own level, and her own class below | BREAKS — one direction only; b5 is the sole source | BREAKS — b11 is the sole source; b3's omegas never act on her | BREAKS — b26, b34 are the sole source | FOLLOWS — b5–b6 above, b17 Anna and the omegas, b7 her own body | PARTLY |
| F19 | Damon is an indirect pressure source without intending to be | FOLLOWS — b6 she flees him; b11 "he was the cause of her terror from the very beginning" | FOLLOWS — b6, b11: "both beatings trace back to him" | FOLLOWS — b27 she runs; b28 "what he sees is a threat, not a rescuer" | FOLLOWS — b21 "now an Alpha is coming for her too"; b22 Marcy's revenge is caused by him | DOES NOT DISCRIMINATE |
| F20 | Talia's own body is a source of harm — wolflessness, a silenced wolf, or heat | FOLLOWS — b7, b12 | FOLLOWS — b13 | FOLLOWS — b23 | FOLLOWS — b26 | DOES NOT DISCRIMINATE |
| F21 | The pressure that hurts most arrives immediately after a rise, usually from someone with no power | UNTESTED — she has no rise beat | UNTESTED — she has no rise beat | BREAKS — b35–b36 is a rise and no fall follows it; the Q1 leaves her there | UNTESTED — b8 is a floor with no rise above it | DISCRIMINATES (1 of 4 testable) |

### §5 — how it escalates

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F22 | Engine A: the compulsion tightens against his own control; each rung removes one more thing he used to control himself | FOLLOWS — b1 control, b3 compulsion overrides reason, b10 he must court "the human way", b13 substitution | FOLLOWS — b9 "his body moves before his mind", b14 self-aware defeat, b16 substitution fails | FOLLOWS — b8 "lovesick pup", b9, b14 the compulsion wins the argument, b29 substitution fails | FOLLOWS — b13 the wolf howls, b26 no shortcut, b27 substitution fails | DOES NOT DISCRIMINATE |
| F23 | `[1/6, named the strongest rung]` The substitution test — another woman as a deliberate distraction, hollow afterwards | FOLLOWS — b13, Nora, then "Did she feel like our mate?" | FOLLOWS — b15–b16, "The hunger is sharper than before" | FOLLOWS — b29, "empty" | FOLLOWS — b27, "the hunger for Talia grows sharper" | DOES NOT DISCRIMINATE |
| F24 | `[4/6]` Engine B: a Talia-POV rise-fall ladder where each fall is larger than the rise before it | N/A — Damon-POV | N/A — Damon-POV | N/A — Damon-POV | N/A — Damon-POV | UNTESTED (the signature is `damon_pov_lockout`; no loser runs this engine) |
| F25 | The rise is always made physical before it is destroyed | UNTESTED — no rise | UNTESTED — no rise | BREAKS — b35–b36, the rise is physical (held, offered a home) and is never destroyed | UNTESTED — no rise | DISCRIMINATES (1 of 4 testable) |
| F26 | **Every reversal against Marcy is charged to Talia at Marcy's next appearance — no winner lets Marcy lose and Talia keep the win** | **BREAKS** — b14 threatens the charge ("Talia's safety just got worse") and b15 is another Marcy defeat; the Q1 ends there, uncharged | **BREAKS** — b18–b19 are two Marcy defeats and the Q1 ends on the second | **BREAKS** — b37–b39, three Marcy defeats, Q1 ends there | **BREAKS** — b29 the humiliation; b30 ends the Q1 without a charge back | **DISCRIMINATES** |

### §6 — stage by stage

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F27 | Opening: a one-way sensory fact held by Damon, unknown to Talia, costing her nothing | FOLLOWS — b1–b3, she does not know he exists | BREAKS — b5, first contact is mutual and instantly costs her; b6 his order gets her beaten | FOLLOWS — b15–b16, she does not know | FOLLOWS — b12–b14, she does not know | PARTLY |
| F28 | Midpoint exit: she leaves the encounter — she is never the one who stays | FOLLOWS — b6, she slips away | FOLLOWS — b12, she runs | BREAKS — b34–b36, he comes to her and she stays; the scene ends with her in place | FOLLOWS — b19 she flees, b25 she runs | PARTLY |
| F29 | Handover: unnamed, unspoken, unconsummated, physically adjacent | FOLLOWS — b15, all four clauses hold | FOLLOWS — b19 | FOLLOWS — b39 (the bond itself is still unnamed to her at b36) | FOLLOWS — b30 | DOES NOT DISCRIMINATE |
| F30 | Damon-Marcy: an arrangement he did not seek and does not want; he has invested nothing | FOLLOWS — b15 | FOLLOWS — b2, b8 | FOLLOWS — b4, b19, b24 | FOLLOWS — b14 | DOES NOT DISCRIMINATE |
| F31 | Damon-Marcy handover: she is in the room with him and it is not working | FOLLOWS — b15 | FOLLOWS — b19 | FOLLOWS — b38–b39 | FOLLOWS — b29 (note: the final beat b30 is Caden and Maya) | DOES NOT DISCRIMINATE |
| F32 | Marcy-Talia handover: the final beats separate them; the collision is saved for the base | FOLLOWS — b15 | FOLLOWS — b19 | FOLLOWS — b38–b39 | FOLLOWS — b29–b30 | DOES NOT DISCRIMINATE |
| F33a | `[3/6]` Talia's negative self-worth is settled and established at the opening | BREAKS — absent; her only beats (b4, b5, b6, b11) carry fear, never self-assessment | BREAKS — absent (b5, b12) | BREAKS — absent (b34–b35) | FOLLOWS — b8, "after enough years, Talia believes it herself" | PARTLY |
| F33b | `[3/6]` …and it is stated **by her, in her own voice** | BREAKS — no self-assessment line in b4, b5, b6 or b11, her only beats | BREAKS — none in b5 or b12, her only beats | BREAKS — none in b34–b36; her only lines are "You can't be here" and "Let go. Please." | BREAKS — b8 is narrated about her, not spoken by her | DISCRIMINATES `[3/6]` |
| F34 | `[5/6]` Midpoint: a non-social source contradicts her self-assessment, she permits the smallest belief, the belief is taken | **BREAKS** — absent; b4–b6, b11 are fear only | **BREAKS** — absent (b5, b12) | **BREAKS** — b36, the contradiction comes from a **social** source with power, and she does not permit belief, she asks why | **BREAKS** — absent; b8 floor, b18 and b21 terror | **DISCRIMINATES** |
| F35 | Handover: her sense of her own worth is below the opening baseline, not level with it | UNTESTED — no worth arc | UNTESTED — no worth arc | BREAKS — b36, she ends offered everything; the position is above, not below | UNTESTED — no worth arc | DISCRIMINATES (1 of 4 testable) |
| F36 | There is no ally, or the ally is removed before she can be protected | FOLLOWS — no ally in b1–b15 | FOLLOWS — no ally in b1–b19 | BREAKS — b34–b36, Damon arrives as protector and is not removed | FOLLOWS — b17 the omegas are hostile; b21 she is alone | PARTLY |
| F37 | Damon-and-his-wolf: the wolf knows and he resists, supplies what he cannot get otherwise, becomes the accuser, ends right and unheeded | FOLLOWS — b1 he snaps "No", b12 the wolf diagnoses, b13 the wolf accuses | FOLLOWS — b7 the wolf confronts, b13 the revelation, b16 the contempt | FOLLOWS — b22 accuses, b23 supplies, b29 sneers | FOLLOWS — b13 howls, b23 sneers, b26 explains, b27 condemns | DOES NOT DISCRIMINATE |
| F38a | `[3/6]` The second supplies the normal case against which Damon's reaction reads as wrong | FOLLOWS — b8, Caden: "like my life finally made sense"; Damon: "Impossible" | FOLLOWS — b17 | FOLLOWS — b30, Caden appalled | FOLLOWS — b28, Caden appalled | DOES NOT DISCRIMINATE |
| F38b | `[3/6]` …and at the handover the second delivers a dead end | UNTESTED — no second at the handover | UNTESTED — b19 is Marcy | BREAKS — b31, they deliver a live lead, not "no proof, just whispers" | BREAKS — b30, the envelope is a live lead | DISCRIMINATES (2 of 4 testable) `[3/6]` |
| F39 | `[3/6]` A third-party knower outside the rank ladder sees what nobody else sees and withholds | UNTESTED — no such figure | UNTESTED — no such figure | FOLLOWS — b11–b13, the witch names the condition, withholds the name, dissolves | FOLLOWS — b9–b10, the Goddess holds everything and tells no one | DOES NOT DISCRIMINATE (2 of 4 testable) |

### §7 — what is delivered into the base

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F40 | Talia is in unrefusable servant standing inside the house where Damon is a guest | FOLLOWS — b4, working the kitchen at night | FOLLOWS — b5, carrying towels into his suite | FOLLOWS — b20, "omega slave… clutching towels" | FOLLOWS — b17, forced to deliver towels | DOES NOT DISCRIMINATE |
| F41 | `[2/6]` The errand is issued by someone at or below her rank, not by Marcy | UNTESTED — no errand shown | UNTESTED — sender not stated | UNTESTED — sender not stated | FOLLOWS — b17, Anna and the omegas | DOES NOT DISCRIMINATE (1 of 4 testable) |
| F42 | Damon is alone with Marcy, or about to be, and it is not satisfying him | FOLLOWS — b15 | FOLLOWS — b19 | FOLLOWS — b38–b39 | FOLLOWS — b29 | DOES NOT DISCRIMINATE |
| F43 | Damon's compulsion is live, unspent, and **unnamed to anyone** | FOLLOWS — b8 he asks Caden obliquely; b9 he tells Edward only about bruises | FOLLOWS — b18, he stops himself mid-sentence | FOLLOWS — b30 he hides the real question; b37 the near-slip is caught | BREAKS — b28, he tells Caden outright that the mate bond puts Talia in danger | PARTLY |
| F44a | Talia does not know she is his mate | FOLLOWS — b6 | FOLLOWS — b12 | FOLLOWS — b36 | FOLLOWS — b21 | DOES NOT DISCRIMINATE |
| F44b | `[3/6]` …and she has already refused the idea at least once | **BREAKS** — she never entertains it; b4–b6 and b11 are fear only | **BREAKS** — b5, b12, fear and a lie | **BREAKS** — b36, she asks "why" and is told "Because"; she never entertains a bond | **BREAKS** — b21, she reads him as a second killer, not as a possibility | **DISCRIMINATES** `[3/6]` |
| F45 | Marcy is publicly claimed or near-claimed, **and** privately insecure | BREAKS — b14, insecurity without any public claim; no crowning or contract in the table | BREAKS — b4, b19, no public claim at all | FOLLOWS — b4 the public alliance; b18 she postures; b24 insecure | FOLLOWS — b14 the marriage; b16 the entrance; b22, b29 insecure | PARTLY |
| F46 | `[1/6]` The house's higher power is watching for imperfection | FOLLOWS — b14, "You don't beat an Omega when an Alpha you're trying to impress is watching!" | BREAKS — b3 he misses the flinch; b18 he deflects | BREAKS — b37, he is reactive, not watching | FOLLOWS — b29, Edward roars at Marcy to fix it | PARTLY `[1/6]` |
| F47 | The listener enters the base holding at least one fact no character holds | FOLLOWS — b14 | FOLLOWS — b1 and b19, the flash-forward is held by no character | FOLLOWS — b22 | FOLLOWS — b10, the Goddess's dispatch, which Damon never learns | DOES NOT DISCRIMINATE |

### §8 — what breaks this shape

| # | Rule (ROF-F) | RCPI6087 | RCPI6373 | RCPI6630 | RCPI6608 (b11–30) | Verdict |
|---|---|---|---|---|---|---|
| F48 | Damon never says the bond to her face | FOLLOWS — b5, "Mate" is internal | FOLLOWS — b10, internal | FOLLOWS — b36, "Because" | FOLLOWS — b20, internal | DOES NOT DISCRIMINATE |
| F50 | No sustained scene together — the leads never talk undisturbed with both staying | FOLLOWS — b4–b6, she leaves | FOLLOWS — b10–b12, she runs | BREAKS — b34–b36, three undisturbed beats in her attic and she stays | FOLLOWS — b24–b25, she runs | PARTLY |
| F51 | The compulsion is never resolved into comfort — Damon never settles | FOLLOWS — b15 | FOLLOWS — b19 | FOLLOWS — b39, still unresolved | FOLLOWS — b30 | DOES NOT DISCRIMINATE |
| F52 | Marcy is never a POV the listener tracks; interiority only at the beat where her claim is threatened; no arc | FOLLOWS — b14 is exactly the permitted case (her interior at the beat Edward threatens her standing) | FOLLOWS — b8, b19 emotion columns are Damon's | FOLLOWS — b19, b38 are Damon's | FOLLOWS — b22 is written as opposed forces | DOES NOT DISCRIMINATE |
| F53 | Talia never has a protector who is present and effective at the handover | FOLLOWS — b6 she flees him; b9 changes nothing for her | FOLLOWS — b12 | BREAKS — b34–b36, present, effective, and the offer stands at the cut | FOLLOWS — b21, alone in the attic | PARTLY |
| F54 | No person with power affirms her worth — every affirmation comes from a non-social source | FOLLOWS — no affirmation in b1–b15 | FOLLOWS — b12 is a promise of safety, not of worth | BREAKS — b36, the realm's most powerful Alpha offers her a home, clothes, food, a doctor, safety | FOLLOWS — no affirmation in b17–b21 | PARTLY |
| F55 | **Both live questions are never closed — one of "who is she / whose scent" and "who hurts her" must survive into the base** | **BREAKS** — b5 closes both in one beat | **BREAKS** — b5 and b11 | **BREAKS** — b20 and b26 | **BREAKS** — b20 and b24 | **DISCRIMINATES** |
| F56 | The scent evidence is never both correct and public | FOLLOWS — b9, he tells Edward about bruises only | FOLLOWS — b18, he stops himself | FOLLOWS — b31, b37: the hunt is public, the bond is not | BREAKS — b28, the correct evidence is disclosed to Caden | PARTLY |
| F57 | No winner opens on the relationship — it is the destination of the Q1, never its starting position | FOLLOWS — b1, Damon refusing his wolf (the same opening as 6370 b1) | BREAKS — b1 is a flash-forward of the relationship's destination | FOLLOWS — b1, Damon's identity and armour | FOLLOWS — b1, the myth-birth | PARTLY |

**Table F tally — 57 rules, four scripts:** 15 DISCRIMINATES · 16 PARTLY · 25 DOES NOT DISCRIMINATE · 1 UNTESTED.

---

## SUMMARY

**99 rules tested across both shapes.**

| Verdict | ROF-A (42, one script) | ROF-F (57, four scripts) | Total |
|---|---|---|---|
| DISCRIMINATES — every loser tested breaks it | 24 | 15 | **39** |
| PARTLY — some break, some follow | 0 | 16 | **16** |
| DOES NOT DISCRIMINATE — every loser tested follows it | 18 | 25 | **43** |
| UNTESTED — the beat tables cannot settle it | 0 | 1 | **1** |

### The largest single group is the rules the losers follow

**43 of 99 rules are followed by every loser tested.** That is more than the discriminating group. These rules are true of the winners, and they are equally true of the scripts that lost — so they describe how to *build* one of these arcs, not why one fails.

The clearest cases are the ones a reader would expect to be decisive:

- **The shape's one universal information rule holds in all four losers.** `rel_ROF-F.md` §3 says the single fact true of all six winners is that Talia reaches the handover never having been told (F15). All four losers do exactly that — and all four also keep the bond unspoken to her face (F48), keep Damon unsettled (F51), and keep Marcy out of the listener's point of view (F52).
- **The compulsion engine is intact in all four.** Engine A runs in every loser (F22), including the substitution beat the file calls "the strongest rung available in this shape" (F23) — a distraction woman, then hollowness. That rung is present in 6087 b13, 6373 b15–b16, 6630 b29 and 6608 b27.
- **The handover configuration is intact in all four.** Damon alone with Marcy and unsatisfied (F42), Marcy and Talia separated for the base (F32), Talia in unrefusable servant standing inside the house (F40), the listener holding a fact no character holds (F47).
- **Eighteen ROF-A rules survive in RCPI6608 too** — the folklore opening, the three-direction pressure architecture, the self-worth floor, the isolation, the transactional engagement, Marcy denied both interiority and sympathy.

### Of the 39 discriminating rules, five are worth calling evidence

The rest are weakened by one of three problems, all visible in the tables:

1. **Twenty-four of the 39 are ROF-A rules tested on one script.** One script breaking a rule is one observation, not a discrimination.
2. **Seven ROF-F discriminators rest on rules only two or three of the six winners follow** (F4, F5, F13, F17, F33b, F38b, F44b carry `[n/6]` flags). A loser breaking a rule that half the winners also break cannot explain the loss.
3. **Three rest on a single testable cell** (F21, F25, F35 — all RCPI6630; the other three scripts have no Talia arc to measure).

What survives all three filters — universal among the ROF-F winners, and broken by three or four losers:

- **F2 + F26 — Marcy is punished inside the Q1, and the punishment is never charged back to Talia.** No beat in any of the six winners penalises Marcy for anything she does to Talia, and no winner lets a Marcy defeat stand uncharged. All four losers end their Q1 on a Marcy humiliation — 6087 b14–b15, 6373 b18–b19, 6630 b37–b39, 6608 b29 — and in all four the Q1 stops there, so Talia never pays for it. This is one mechanism showing up as two rules, and it is the strongest result in this file.
- **F7 — nobody owes Talia anything.** In all six winners there is no debt, no obligation and no protection owed to her by any character. All four losers create one: 6087 b6 and b9, 6373 b12 and b18, 6630 b36, 6608 b25 and b29.
- **F55 — both live questions are closed inside the Q1.** No winner answers both "who is she" and "who hurts her"; all four losers answer both, three of them within five beats of first contact (6087 b5, 6373 b5 and b11, 6630 b20 and b26, 6608 b20 and b24).
- **F34 — the Talia worth arc is never run.** Five of six winners give her a non-social contradiction of her own self-assessment, a permitted flicker of belief, and then its removal. No loser runs it at all; RCPI6630 comes closest and gets it backwards, putting a powerful person in the contradicting role at b36.

### Two things the fault file's own framing does not survive

- **RCPI6087 b14 is not a break.** The fault file calls entering Marcy's interior "the sharpest divergence in the five scripts" — measured against ROF-A §3. But §1 of that same file assigns 6087 to the Damon-compulsion shape, and `rel_ROF-F.md` §8 item 5 permits Marcy interiority precisely "at the beat where her claim is threatened." b14 is that beat: Edward is threatening her standing. Under the shape 6087 is aiming at, it follows the rule (F52).
- **RCPI6372 contributes no evidence.** §1 assigns it to no winning shape, so none of the 99 rules is testable against it. It is in the fault cluster on its base field and its POV, not on any measured divergence from a shape.

### Accuracy note

Every BREAKS and FOLLOWS call above carries a beat number and was re-checked against the beat table it cites. Specific items:

- **No beat table in this cluster carries an `n` field.** All beat numbers are 1-indexed positional, matching the convention of `fault_ROF-damon_pov_lockout.md` §1.
- **RCPI6630's red-headed woman at b2, b3 and b7 is the witch, not Talia** (revealed b11). Talia's first appearance is b20. No F-rule cell above treats b2–b7 as Talia contact.
- **No engagement between Damon and Marcy is stated in RCPI6087's or RCPI6373's beat table** — F8 is scored on the pursued-for form (6087 b14–b15; 6373 b4, b19), and F45 is scored BREAKS for both on the public-claim clause for the same reason.
- **UNTESTED is used, not guessed at**, wherever a beat table has no beat that could settle the rule — most often because three of the four scripts give Talia no interior beat at all, which makes every Talia-arc rule (F21, F24, F25, F35) unmeasurable in them.
- Winner-side claims are taken from `rel_ROF-A.md` and `rel_ROF-F.md` as written and inherit those files' own accuracy notes; no winner beat table was re-read for this pass.
