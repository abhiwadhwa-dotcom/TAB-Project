> # ⚠️ CORRECTION — 2026-09-14: THIS TEST RAN AGAINST THE WRONG SCRIPTS
>
> This file states, correctly, that it takes its shape assignments from `fault_ROF-altitude_collapse.md`
> §1 "not re-derived". **That fault file analysed the wrong scripts** — see the correction at the head
> of it. None of the eight scripts tested here is a member of `ROF — altitude_collapse`, and two of
> them (**RCPI2157, RCPI3411**) are WINNERS.
>
> **Consequence for `RULETEST_RESULT.md`:** the 90 rules counted in this signature's row (19
> discriminate / 15 partly / 53 not / 3 untested) were tested against `ROF — power_destroyed`'s
> members plus two winners. That row must not be read as a result about `altitude_collapse`. The
> headline "580 rules tested across 6 signatures" includes these 90.
>
> The rule-by-rule readings against the six genuine `power_destroyed` losers remain real work and can
> be cross-read with `ruletest_ROF-power_destroyed.md`.
>
> The real members were analysed for the first time on 2026-09-14:
> `gap_ROF-altitude_collapse_a.md` and `gap_ROF-altitude_collapse_b.md`.

# Rule test — ROF · altitude_collapse
## Do the losers actually break the winner rules, or do they follow them too?

**The question.** Every rule in `rel_ROF-A.md`, `rel_ROF-E.md`, `rel_ROF-F.md` and `rel_ROF-G.md`
was derived from winners alone. A rule that losing scripts obey just as faithfully is a true
statement about how the shape is built — and it explains nothing about why a script lost. This
file tests each rule against the losers that `fault_ROF-altitude_collapse.md` assigned to that
shape.

**Shape assignments — taken from the fault file §1, not re-derived:**

| Shape | Losers assigned |
|---|---|
| ROF-E (concept E-2) | RCPI3567 · RCPI3544 · RCPI3409 · RCPI3191 |
| ROF-F | RCPI3487 · RCPI6295 |
| ROF-A | RCPI3411 (fault file states this assignment at lower confidence) |
| ROF-G | RCPI2157 |

**Sources read in full:** the four `rel_` baselines; all eight loser beat tables in
`beat_evaluator/data/beat_tables/` (all beats, all three columns).

**Evidence weight, carried forward from the fault file.** The eight losers are **five distinct
Q1 concepts**. RCPI3567 = RCPI3409 (Marcy-ordered severing); RCPI3544 = RCPI3191 (Council-ordered
severing); RCPI3487 = RCPI3411 (Edward's prophecy + the infant's wolf torn out); RCPI6295 and
RCPI2157 stand alone. **No verdict below should be read as eight independent tests.** ROF-A and
ROF-G are tested against **one loser each** — a DISCRIMINATES verdict there is one data point,
not a finding.

**Verdict key.** DISCRIMINATES — every loser tested breaks it. PARTLY — some break, some follow.
DOES NOT DISCRIMINATE — every loser tested follows it; it is a build requirement, not a failure
explanation. UNTESTED — the beat tables cannot settle it, or no loser here aimed at that shape.

---

# 1. ROF-E — tested against RCPI3567, RCPI3544, RCPI3409, RCPI3191

| # | Rule (rel_ROF-E.md) | RCPI3567 | RCPI3544 | RCPI3409 | RCPI3191 | Verdict |
|---|---|---|---|---|---|---|
| E1 | "Nobody owes Talia anything… no character protects her" (§1); "Giving Talia a defender. No winner does" (§8.4) | FOLLOWS — b22–b23, nobody helps | FOLLOWS — b17, "no one helps" | FOLLOWS — b18, "gathering clothes alone" | FOLLOWS — b18, "no one offers help" | **DOES NOT DISCRIMINATE** |
| E2 | The leads never meet, and neither can name the other at the handover (§7.1, §8.1, §8.2) | FOLLOWS — b30–b31, different rooms | FOLLOWS — b28–b29 | FOLLOWS — b25 | FOLLOWS — b25–b26 | **DOES NOT DISCRIMINATE** |
| E3 | "Putting Marcy and Damon in a scene together. No winner does, in any of the five" (§8.3) | **BREAKS** — b4–b6, Marcy confronts Damon face to face | FOLLOWS — no Marcy in the prologue (b4–b13); first appears b27 | **BREAKS** — b4–b5, Marcy confronts Damon | N/A — Marcy appears in none of the 26 beats | **PARTLY** |
| E4 | "Leg (c) runs through the wolf, never through the man… its object unnamed" (§2) | FOLLOWS — b25, "his wolf… silently searches" | FOLLOWS — b23, wolf searches strangers' scent | FOLLOWS — b20, "his wolf still searches" | FOLLOWS — b21, "not a single bride calls to his wolf" | **DOES NOT DISCRIMINATE** |
| E5 | The rival's claim is spoken only to Talia; Damon is never told of it on screen (§2, §8.3) | **BREAKS** — b26–b27, the match is put to Damon by the Council; no gloat-to-Talia beat exists | FOLLOWS — b27, mirror gloat to servant Talia | FOLLOWS — b24, gloat in front of Talia | N/A — no claim, no rival | **PARTLY** |
| E6 | "The base can be entered on either a social claim or a prophetic one, but one of the two must be standing" (§7.3) | FOLLOWS — b27, the marriage scheme is standing | FOLLOWS — b27 | FOLLOWS — b24 | **BREAKS** — no claim anywhere; b14 is a narrator's promise binding nobody, b22 a travel direction | **PARTLY** |
| E7 | The simultaneity beat — he crosses the border, she drops the bucket (§2) | FOLLOWS — b30–b31 | FOLLOWS — b28–b29 | FOLLOWS — b25 | FOLLOWS — b25–b26 | **DOES NOT DISCRIMINATE** |
| E8 | "The listener is the only party present in both threads" — no present-day character knows the prologue's meaning (§3) | **BREAKS** — b21, Edward and Marcy know her buried power; b27, they act on it | FOLLOWS — b24, the Council carries "guilt… and something colder: strategy" but names no girl | FOLLOWS — b21, "we cannot risk that again" — the event, not the girl | FOLLOWS — b22, same | **PARTLY** |
| E9 | Harm from above and from her own level, never from below (§4) | FOLLOWS — b22 she-wolf; b18 Edward/Marcy | FOLLOWS — b17 she-wolf | FOLLOWS — b18 she-wolf | FOLLOWS — b18 she-wolf | **DOES NOT DISCRIMINATE** |
| E10 | "Explaining why Marcy targets Talia specifically. No winner does. Marcy's want is always status" (§8.6) | **BREAKS** — b4, b5, b6, three beats of stated grievance | FOLLOWS — b27, status only, no reason given | **BREAKS** — b4, b5, stated grievance | N/A — no Marcy | **PARTLY** |
| E11 | "Letting the Oracle address Talia. No winner does" (§8.5) | FOLLOWS — b3–b13; Talia speaks to her (b11), never the reverse | FOLLOWS — b6–b9 | FOLLOWS — b8 is a look, not an address | FOLLOWS — b5–b12 | **DOES NOT DISCRIMINATE** |
| E12 | E-2 rule: "She performs the act and then vanishes from the story" (§1) | FOLLOWS — last beat b13, absent thereafter | FOLLOWS — last b9 | FOLLOWS — last b10 | FOLLOWS — last b12 | **DOES NOT DISCRIMINATE** |
| E13 | "The lift is always external and always unexplained… Talia never argues herself into worth" (§5, §8.8) | FOLLOWS — b24, unsourced echo + golden eyes | FOLLOWS — b18 | FOLLOWS — b19 | FOLLOWS — b19 | **DOES NOT DISCRIMINATE** |
| E14 | "Ending Talia's arc on relief, rescue, or being seen. No winner does" (§5, §8.7) | FOLLOWS — b31, frozen mid-vision | FOLLOWS — b31, the hand lifting at the cut | FOLLOWS — b26, suspended | FOLLOWS — b26, suspended | **DOES NOT DISCRIMINATE** |
| E15 | "Nobody has told Talia she matters" — every contrary voice is not a person (§7.6) | FOLLOWS — b19–b24 | FOLLOWS — b19, the narrator tells the listener, not her | FOLLOWS — b15–b19 | FOLLOWS — b15–b19 | **DOES NOT DISCRIMINATE** |
| E16 | "Letting anyone but the Oracle lay a hand on Damon" — his suffering is a century old, as a chained prisoner (§8.9) | FOLLOWS — b1 chained; untouched at b25 | FOLLOWS — b4 chained | FOLLOWS — b1 chained | FOLLOWS — b3 chained | **DOES NOT DISCRIMINATE** |
| E17 | "Asking the listener to pity present-day Damon. No winner does. The Damon thread is a curiosity engine" (§8.10) | **BREAKS** — b25 listener_state: "recognition that he too is broken by the same loss" | **BREAKS** — b20: "Mirror recognition… both are incomplete" | **BREAKS** — b20: "his coldness is itself a form of grief" | **BREAKS** — b20: "two people suffering the same wound from opposite ends" | **DISCRIMINATES** |
| E18 | Where the abuse neither transports her nor transmits to him, a third party must carry the plot (§8.12) | FOLLOWS — b26–b27, the Council moves him | FOLLOWS — b24 | FOLLOWS — b21 | FOLLOWS — b22 | **DOES NOT DISCRIMINATE** |
| E19 | "Running a single escalator. No winner does" — at least two of defiance / clock / worth line (§8.13) | FOLLOWS — worth line b19→b24 plus the Council b26–b27 | FOLLOWS — b15–b18 plus b24 | FOLLOWS — b15–b19 plus b21 | FOLLOWS — b15–b19 plus b22 | **DOES NOT DISCRIMINATE** |
| E20 | "Having the Council speak to Talia. No winner does" (§8.14) | FOLLOWS — b26–b27, never addresses her | FOLLOWS — b24 | FOLLOWS — b21 | FOLLOWS — b22 | **DOES NOT DISCRIMINATE** |
| E21 | "Talia is inside the household as property, so she can be sent into the room" (§7.2) | FOLLOWS — b18–b19, enslaved, carrying laundry | FOLLOWS — b15, b27 "servant Talia" | FOLLOWS — b15 | FOLLOWS — b15 (servant standing present; the Marcy half is N/A — no Marcy exists) | **DOES NOT DISCRIMINATE** |
| E22 | "Talia's body has already reacted to him once, without explanation" (§7.5) | FOLLOWS — b24, b31 | FOLLOWS — b18, b29–b30 | FOLLOWS — b19, b25 | FOLLOWS — b19, b26 | **DOES NOT DISCRIMINATE** |
| E23 | The gloat lands on a Talia who registers rank, not romance — no counter-feeling aimed at Damon before the kitchen beat (E-2, 3328 b14) | FOLLOWS — b29, "Talia doesn't know what this means yet" | **BREAKS** — b26, "Talia fears his union with Marcy" | **BREAKS** — b23, "inexplicable dread about his union with Marcy" | FOLLOWS — b24, she reads it as pack-rank danger | **PARTLY** |
| E24 | The baseline's Marcy never finishes anything — 3190 b13 cuts before her hand lands (§6) | **BREAKS** — b17, "It is done," a completed victory | FOLLOWS — b31, the jewelled hand lifting as the Q1 cuts | **BREAKS** — b14, she orders and completes the murder | N/A — no Marcy | **PARTLY** |
| E25 | Damon refuses the Council's demand for a mate — the one debt openly refused (§1) | FOLLOWS — b26, "I will not be forced" | FOLLOWS — b22 | FOLLOWS — b21 | FOLLOWS — b21 | **DOES NOT DISCRIMINATE** |
| E26 | No ROF-E winner kills Talia in the prologue — the winners reach the handover from a collapse (3328 b3–b5) | FOLLOWS — b16, collapse only; b18 she is enslaved, not killed | **BREAKS** — b13, thrown from the tower window | **BREAKS** — b14, thrown from the tower window | FOLLOWS — b12, collapse only | **PARTLY** |

**ROF-E result: 26 rules — 1 discriminates, 8 partly, 17 do not discriminate, 0 untested.**

**Read this before using the ROF-E rows.** Seventeen of twenty-six ROF-E rules are obeyed by all
four losers. RCPI3544 breaks three of twenty-six (E23, E26, and it is the *following* side of
every other split); RCPI3191 breaks exactly one (E6, the standing claim) and is N/A on four more
because it contains no rival at all. The fault file's statement that these two are structurally
sound against their baseline is confirmed here rule by rule: **against the ROF-E baseline, they
are winner-shaped.** Whatever separated them from RCPI3190 and RCPI3328 is not in this rule set.

The one rule that discriminates — E17 — discriminates across all four, but all four share the
same prologue device (the severed bond), which is what supplies the Damon-suffering the listener
is then asked to pity. Four scripts, **two concepts.** Treat it as two data points.

---

# 2. ROF-F — tested against RCPI3487, RCPI6295

| # | Rule (rel_ROF-F.md) | RCPI3487 | RCPI6295 | Verdict |
|---|---|---|---|
| F1 | Leg (a) — Damon promised to or pursued by Marcy, staged on the page: present in all six (§2, §7.6) | **BREAKS** — b18, it exists only as Talia's hypothesis ("if Marcy secures Damon"); Marcy is absent from every present-day beat | FOLLOWS — b23, "Damon… is coming to Red Moon to claim Marcy as his Luna" | **PARTLY** |
| F2 | Leg (b) — Marcy harms Talia in the present tense and in public (§2) | **BREAKS** — b12 at age six, b14 at sixteen; nothing of hers is live at the handover | FOLLOWS — b9–b11 the frame, b15 the dress claimed | **PARTLY** |
| F3 | Leg (c) — "Damon is drawn to Talia… and it starts before he meets her." The shape's defining property (§2) | **BREAKS** — b17 is reputation only; the table's own emotion column says "this is an orientation beat" | FOLLOWS — b19, "My true mate is out there" | **PARTLY** |
| F4 | "At the handover, Talia has never been told. Not in one of the six" (§3) | **BREAKS** — b16, "he is coming. Your mate is coming" | **BREAKS** — b3 the dream, b7 Jacob's spoken prophecy | **DISCRIMINATES** |
| F5 | Harm reaches her from three directions — above, her own level, below (§4) | FOLLOWS — b12/b14 Marcy above, b13 packmates level, b19 Anna below | FOLLOWS — b9–b11 Marcy, b12/b16 Edward, b24 Anna | **DOES NOT DISCRIMINATE** |
| F6 | "The errand is issued by someone at or below her rank, not by Marcy" (§7.2) | FOLLOWS — b19, Omega ringleader Anna | FOLLOWS — b24, Anna | **DOES NOT DISCRIMINATE** |
| F7 | "The rise is always made physical before it is destroyed… never an abstraction" (§5) | **BREAKS** — b16, the rise is a spoken promise in a dream, and nothing is taken from her afterwards | FOLLOWS — b6 the glowing dress, taken at b15 | **PARTLY** |
| F8 | "Every reversal against Marcy is charged to Talia at Marcy's next appearance" (§5, §8.8) | N/A — no reversal against Marcy occurs in the 19 beats | FOLLOWS — b5 Jacob sees through her → b9, her next beat is the theft | **DOES NOT DISCRIMINATE** (n=1 tested) |
| F9 | "Handover. Entry: below the Opening baseline, not level with it" (§6) | UNTESTED — the table does not state her position relative to her own opening baseline at b19 | FOLLOWS — b22, "Cook. Serve. Clean. Survive… Thinking was dangerous" | **DOES NOT DISCRIMINATE** (n=1 tested) |
| F10 | "In every one of the six, the final beats separate Marcy and Talia" (§6) | FOLLOWS — b19, Talia alone with Anna | FOLLOWS — b24–b25 | **DOES NOT DISCRIMINATE** |
| F11 | "Making Marcy a point of view the listener tracks… No winner gives her an arc"; interiority only where her claim is threatened (§8.5) | FOLLOWS — b12, b14, b18 give her no interior | FOLLOWS — b9–b11, b15 are interiority, and they follow b5, where Jacob's regard threatens her standing | **DOES NOT DISCRIMINATE** |
| F12 | "Giving Talia a protector who stays. Every source of support is removed before it can be used" (§8.6) | FOLLOWS — no support source exists at any beat (b1–b19) | **BREAKS** — Jacob is used over b4–b8 and removed only at b14 | **PARTLY** |
| F13 | "Having a person with power affirm her worth. No winner does this" — every affirmation comes from a non-social source (§8.7) | FOLLOWS — b16, a spirit wolf in a dream | **BREAKS** — b7, Alpha Jacob affirms her in words, and b8 she accepts it in grateful tears | **PARTLY** |
| F14 | "Closing both live questions… one of the two must survive into the base" (§8.9) | UNTESTED — the shape's own question (whose scent / who is she to Damon) is never opened, so it cannot be closed | UNTESTED — same reason | **UNTESTED** |
| F15 | "Opening on the relationship. No winner opens on Damon and Talia together" (§8.11) | FOLLOWS — b1 opens on Edward and the Oracle | FOLLOWS — b1 opens on Talia scrubbing | **DOES NOT DISCRIMINATE** |
| F16 | "Talia is in unrefusable servant standing, inside the house where Damon is a guest" (§7.1) | FOLLOWS — b19, "powerless to refuse" | FOLLOWS — b24, forced under a raised hand | **DOES NOT DISCRIMINATE** |
| F17 | "Damon is alone with Marcy, or about to be, and it is not satisfying him" (§7.3) | **BREAKS** — no such scene exists; Damon is present only as reputation (b17) and never on the page at the handover (b19) | UNTESTED — b25 states only that Talia enters and freezes; the table does not say who is in the room | **DISCRIMINATES** (n=1 tested) |
| F18 | "Damon's compulsion is live, unspent, and unnamed to anyone. If it is spent, the base's recognition beat has nothing to fire" (§7.4) | **BREAKS** — b17, never lit | FOLLOWS — b19, live and unspent at the cut | **PARTLY** |
| F19 | "The listener enters the base holding at least one fact no character holds" (§7.8) | FOLLOWS — b1 + b19, only the listener joins the prophecy to the errand | FOLLOWS — b21, "her fated mate was on his way," which Talia does not hold | **DOES NOT DISCRIMINATE** |
| F20 | Engine B: "the final fall is always the one that involves Damon" (§5) | **BREAKS** — b16 rise, and no fall follows; b19 is an errand | **BREAKS** — b13–b16 is the largest fall and Edward and Marcy deliver it; Damon causes no fall anywhere | **DISCRIMINATES** |
| F21 | "Exit: unnamed, unspoken, unconsummated, and physically adjacent" (§6) | FOLLOWS — b19, cuts before she reaches the door | FOLLOWS — b25, she freezes at the threshold | **DOES NOT DISCRIMINATE** |

**ROF-F result: 21 rules — 3 discriminate, 7 partly, 10 do not discriminate, 1 untested.**

**Read this before using the ROF-F rows.** The two ROF-F losers fail on almost **opposite** rules.
RCPI3487 breaks the triangle rules (F1, F2, F3, F17, F18) and follows every support-and-affirmation
rule; RCPI6295 runs the whole triangle correctly and breaks the support-and-affirmation rules
(F12, F13). Only two rules are broken by both — F4 (Talia has been told) and F20 (the last fall is
not Damon's). Every PARTLY row in this section is one script's break and the other's clean follow,
which means **none of those seven rules can be used on its own to call a ROF-F arc a loser.**

---

# 3. ROF-A — tested against RCPI3411 only

**One loser. Every DISCRIMINATES verdict in this section is a single data point.** The fault file
states the ROF-A assignment itself at lower confidence, because Damon appears in none of the
seventeen beats and the target has to be read off what remains.

| # | Rule (rel_ROF-A.md) | RCPI3411 | Verdict |
|---|---|---|---|
| A1 | "Putting Marcy in a scene with Talia" — in all three, Marcy never sees, speaks to, harms, or is aware of Talia (§2b, §8) | **BREAKS** — b13, she shoves Talia into a dog cage with snakes; b14, she leads the hunt | **DISCRIMINATES** |
| A2 | Leg (a) present in the final beat — Damon is "already engaged to Marcy the Pack Princess" (§2a) | **BREAKS** — Damon appears in none of the 17 beats and is never named | **DISCRIMINATES** |
| A3 | Leg (c) absent — no meeting, no glimpse, no scent (§2c) | FOLLOWS — absent across b1–b17 | **DOES NOT DISCRIMINATE** |
| A4 | "Talia has never met Damon and has no feeling toward him of any kind… there is no channel" (§7.1) | **BREAKS** — b16, hope pointed at an incoming mate; b17, she is still "clinging to the dream's promise" | **DISCRIMINATES** |
| A5 | "Letting Talia learn Damon exists" / "Confirming the answer to Talia. No winner tells her. The most any script grants is a narrator's maybe" (§8) | **BREAKS** — b16, the wolf tells her in words, "he is coming. Your mate is coming" | **DISCRIMINATES** |
| A6 | "Sending a rescuer. No character intervenes for Talia in any of the three" (§8) | FOLLOWS — nobody intervenes at b13 or b14 | **DOES NOT DISCRIMINATE** |
| A7 | "Letting Talia beat the hunt. She does not fight, hide cleverly, or outrun anyone" (§8) | FOLLOWS — b14, she is pelted with rocks and does not defeat the hunt | **DOES NOT DISCRIMINATE** |
| A8 | "Giving the antagonists a scene, a POV, or a voice. Edward, the Omega girls and the pack exist only inside Talia's narration; one line of antagonist dialogue in the whole shape" (§8) | **BREAKS** — b1–b4 and b8–b11 are Edward's own scenes with his own dialogue ("I'll kill them all!") and his own interiority | **DISCRIMINATES** |
| A9 | "Letting Talia ask for justice, revenge, freedom, or power" — the large ask is always negated first (§8) | FOLLOWS — b15, the want stays at "love and happy endings," never scaled up | **DOES NOT DISCRIMINATE** |
| A10 | "Making the divine warm. In all three the Goddess is cracked, eroded, hollow-eyed and 'cold, and watching'" (§8) | **BREAKS** — b16, "a majestic spirit wolf tells Talia not to lose hope" | **DISCRIMINATES** |
| A11 | "Letting Talia's sense of her own worth rise. The only line that rises is faith" (§8) | FOLLOWS — b14–b17, hope rises; her self-assessment does not ("girls like her," b15) | **DOES NOT DISCRIMINATE** |
| A12 | "Making Damon likeable on arrival" — contemptuous where he speaks, dangerous where he does not (§8) | UNTESTED — Damon never appears | **UNTESTED** |
| A13 | The opening move: all three open on the abandoned infant as folklore told about someone else, then collapse into first person (§8, §6) | **BREAKS** — b1–b4 open on the villain's prophecy scene in third person; no beat claims the infant in first person (the PS does; no beat does) | **DISCRIMINATES** |
| A14 | "Her wolflessness is a cause of the violence, not merely a condition" (§4) | FOLLOWS — b14, the packmates hunt her because her wolf did not wake | **DOES NOT DISCRIMINATE** |
| A15 | The internal ladder: worth to floor → faith up → **ask down** → **price up**, with a petition made from the floor (§5) | **BREAKS** — b15–b17 contain no petition, no ask, and no price; the wolf simply arrives and speaks (b16) | **DISCRIMINATES** |
| A16 | "The listener alone holds both ends… at the handover the listener is ahead of every character" (§2, §3) | **BREAKS** — b16–b17, Talia holds a promise the listener is shown no answer to; the listener ends behind her | **DISCRIMINATES** |
| A17 | "From below her: nothing. There is no one below" (§4) | FOLLOWS — no harm from below at b13 or b14 | **DOES NOT DISCRIMINATE** |
| A18 | "Talia is alive, uncaught, and away from the pack, with nothing resolved" (§7.5) | FOLLOWS — b17, alive, worn, nothing resolved | **DOES NOT DISCRIMINATE** |
| A19 | "Talia's asked-for thing is on record, in her own words, at its smallest size" (§7.6) | FOLLOWS — b15, the stolen fairytale book, kept at its smallest | **DOES NOT DISCRIMINATE** |

**ROF-A result: 19 rules — 9 discriminate, 0 partly, 9 do not discriminate, 1 untested.**

This is the highest discrimination rate in the set, and it should be read with the fault file's own
caveat attached: **RCPI3411 may not be a ROF-A arc at all.** Nine rules "discriminating" against a
script whose target shape was assigned at lower confidence is at least as consistent with a
mis-assignment as with a diagnosis. Note also that nine other ROF-A rules — isolation, no rescuer,
no beaten hunt, the small want, wolflessness as cause, nothing from below, nothing resolved — are
followed exactly.

---

# 4. ROF-G — tested against RCPI2157 only

**One loser. Every DISCRIMINATES verdict in this section is a single data point.**

| # | Rule (rel_ROF-G.md) | RCPI2157 | Verdict |
|---|---|---|---|
| G1 | "Letting the Alpha see Talia inside the Q1. Neither script permits it" (§8.1, §7.1) | FOLLOWS — b17, the Alpha arrives and never registers her | **DOES NOT DISCRIMINATE** |
| G2 | "Having the Alpha intervene, rescue, notice the injustice, or appear in any beat of abuse" (§8.2) | FOLLOWS — the incoming Alpha is absent from b4–b13; b7's suited Alpha is the ratifying authority, the 2470 b5 role | **DOES NOT DISCRIMINATE** |
| G3 | "Giving Talia an ally, a confidant, or a sympathetic adult. Neither script contains one" (§8.3) | FOLLOWS — b5 the worker takes Marcy's side; b10's favouritism is never a conversation | **DOES NOT DISCRIMINATE** |
| G4 | "Letting Marcy know what the object really is" — the shape's private joke (§8.4, §2) | FOLLOWS — b4 she puts it on and laughs; b15 still wearing it as jewellery | **DOES NOT DISCRIMINATE** |
| G5 | "Letting Talia retaliate. Defiance is permitted only as a refusal over the object, never a strike back" (§8.5) | FOLLOWS — b5, she accuses over the ring; no strike back anywhere | **DOES NOT DISCRIMINATE** |
| G6 | "Ending on violence done to Talia" — both winners run five to six beats past the beating (§8.6) | FOLLOWS — the whipping peaks at b8 and the Q1 runs nine beats past it to b17 | **DOES NOT DISCRIMINATE** |
| G7 | "Resolving the object's meaning. Recovery is permitted; explanation is not" (§8.7) | FOLLOWS — b1's bloodline charge is never explained; b14's question is never answered | **DOES NOT DISCRIMINATE** |
| G8 | "Having Talia give the object up, bargain for it, or accept its loss. Compliance over the object is the one thing she never does" (§8.8) | **BREAKS** — b15 the ring is in sight; b16 "Talia flinches but stays silent"; b17 she retreats to the attic | **DISCRIMINATES** |
| G9 | "The charge must come from someone who cannot be consulted" (§8.9, §7.6) | FOLLOWS — b1 the charge, b2 the mother dies | **DOES NOT DISCRIMINATE** |
| G10 | "Granting Talia a wolf or any power inside the Q1. No awakening" (§8.10) | FOLLOWS — b14, the question is raised and left open | **DOES NOT DISCRIMINATE** |
| G11 | "Making Marcy suffer any consequence. Not one beat in either script costs her anything" (§8.11) | FOLLOWS — b4–b15, Marcy is never touched | **DOES NOT DISCRIMINATE** |
| G12 | "Distributing the harm across several antagonists. One hand does all of it… Two active tormentors is a shape no winner runs" (§8.12, §4) | **BREAKS** — b8 two workers, b9/b10/b16 Rosie and Anna, b11 an enemy pack, b13 the club patrons | **DISCRIMINATES** |
| G13 | "Her agency is object-triggered, never pain-triggered" (§2, job 4) | FOLLOWS — b5, her one open accusation is over the ring, not over the beatings | **DOES NOT DISCRIMINATE** |
| G14 | "It is the reason Talia and the Alpha end up in the same room… the only mechanism that closes the distance" (§2, job 5) | **BREAKS** — b15–b17, the ring closes no distance; b17's arrival belongs to Luna Layla and Talia is in the attic | **DISCRIMINATES** |
| G15 | "In both, the last movement of the Q1 is Talia moving under her own power toward the object" / "a heroine mid-motion, not mid-collapse" (§5, §7.8) | **BREAKS** — b16 she flinches and stays silent; b17 she retreats and whispers | **DISCRIMINATES** |
| G16 | "Talia is in the wrong by the house's law at the moment of delivery" (§7.4) | **BREAKS** — b17, she is in her own attic room, trespassing nowhere | **DISCRIMINATES** |
| G17 | "The lowest point of the arc is informational, not physical, placed roughly three-quarters through" (§5) | **BREAKS** — b13, the club, which the table itself calls "the emotional nadir"; no informational low exists | **DISCRIMINATES** |
| G18 | "Talia carries no warmth toward him — fear or scorn, not curiosity" (§7.2) | FOLLOWS — b16–b17, he is news that Marcy gets everything | **DOES NOT DISCRIMINATE** |
| G19 | "Marcy holds the public claim on him and does not know Talia is anywhere near him" (§7.3) | FOLLOWS — b16 the claim; b15 Marcy does not know she was seen | **DOES NOT DISCRIMINATE** |
| G20 | "The object is in play and unresolved. Never neutral, never settled" (§7.5) | FOLLOWS — b15, on Marcy's finger and out of reach | **DOES NOT DISCRIMINATE** |
| G21 | "Talia is physically marked… she walks into the base's first scene visibly injured" (§7.9) | UNTESTED — b8 and b11 give injuries, but b17 states nothing about her condition at the handover | **UNTESTED** |
| G22 | "Write the rank gap as manufactured… the abuser's standing and the heroine's loss are the same event" (§1) | FOLLOWS — b4 the theft, b7 the thief declared heir on it, b8 Talia whipped for it | **DOES NOT DISCRIMINATE** |
| G23 | "No pressure comes from below" (§4) | FOLLOWS — every tormentor at b8, b9, b13, b16 stands above her | **DOES NOT DISCRIMINATE** |
| G24 | The listener holds the object's real meaning and no character but Talia does (§3) | FOLLOWS — b1 the charge; b7 an Alpha crowns a thief on a token nobody understands | **DOES NOT DISCRIMINATE** |

**ROF-G result: 24 rules — 6 discriminate, 0 partly, 17 do not discriminate, 1 untested.**

The six that discriminate are not six independent findings. G8, G14, G15, G16 and G17 all resolve
on the same three beats — b15, b16, b17 — and all say the same thing in different vocabulary: the
Q1 reaches the object and then stops. Counted as mechanisms rather than as rules, ROF-G yields
**two** discriminating findings against this loser (the stalled final movement, and the distributed
harm at G12), not six.

---

# 5. SUMMARY

| Verdict | Count | Share |
|---|---|---|
| **DISCRIMINATES** — every loser tested breaks it | **19** | 21% |
| **PARTLY** — some break, some follow | **15** | 17% |
| **DOES NOT DISCRIMINATE** — every loser tested follows it | **53** | 59% |
| **UNTESTED** — beat tables cannot settle it | **3** | 3% |
| **Total rules tested** | **90** | |

Per shape:

| Shape | Rules | Discriminates | Partly | Does not discriminate | Untested | Losers |
|---|---|---|---|---|---|---|
| ROF-E | 26 | 1 | 8 | 17 | 0 | 4 (2 concepts) |
| ROF-F | 21 | 3 | 7 | 10 | 1 | 2 (2 concepts) |
| ROF-A | 19 | 9 | 0 | 9 | 1 | 1 |
| ROF-G | 24 | 6 | 0 | 17 | 1 | 1 |

### What this says, stated plainly

**Three rules in five are build requirements, not failure explanations.** Fifty-three of ninety
rules are followed exactly by every loser assigned to that shape. They describe how a ROF Q1 of
that family is assembled; they do not separate a winner from a loser, and a tool that checks them
will pass losers. The largest blocks of these are in ROF-E (17 of 26) and ROF-G (17 of 24).

**The discrimination is concentrated in two shapes with one loser each.** Fifteen of the nineteen
discriminating rules come from ROF-A and ROF-G, where n = 1. The two shapes with more than one
loser — ROF-E (four losers) and ROF-F (two) — yield four discriminating rules between them, and
one of those four (F17) is itself n = 1 because the second script could not be tested.

**Two ROF-E losers are winner-shaped against their own baseline, as the fault file said.**
RCPI3544 breaks three rules of twenty-six; RCPI3191 breaks one. Neither can be explained by this
rule set. Whatever cost them, the ROF-E relationship rules do not contain it.

**Fifteen PARTLY rows are the most actionable finding after the 53.** Every one of them is a rule
that one loser breaks and another follows — so none of them can carry a verdict alone. In ROF-F
the split is almost perfectly complementary: RCPI3487 breaks the triangle and keeps the affirmation
rules; RCPI6295 keeps the triangle and breaks the affirmation rules. Two arcs, opposite failures,
one signature.

**Four rules survive every test applied to them, across more than one loser:**
- **E17** — the listener is never asked to pity present-day Damon (4 losers, 2 concepts).
- **F4** — at the handover, Talia has never been told (2 losers, 2 concepts).
- **F20** — the largest fall is delivered by proximity to Damon (2 losers, 2 concepts).
- **A5 / A10 / A16 as one mechanism** — the supernatural tells her, in words, and the listener is
  left behind (1 loser, and it repeats F4's content on a different shape).

Note that **F4 and A5 are the same finding in two shapes**: the losing arcs tell the heroine what
the listener was supposed to hold alone. That is the only content-level rule in this file that
discriminates in more than one shape, against more than one concept.

---

## ACCURACY AUDIT

Every BREAKS and FOLLOWS call above was re-read against the beat table it cites after the table was
drafted. Items recorded rather than filled in:

- **Three rules are marked UNTESTED and were not guessed:** F14 (ROF-F's two-live-questions rule —
  neither loser opens the shape's own question, so it cannot be closed), A12 (Damon never appears
  in RCPI3411), G21 (RCPI2157 b17 states nothing about Talia's physical condition at the handover).
- **Two further cells inside otherwise-decided rules are UNTESTED and are marked in place:** F9 for
  RCPI3487 (the table does not state her position relative to her own opening baseline) and F17 for
  RCPI6295 (b25 does not say who is in the room). Both verdicts are labelled n = 1.
- **Four ROF-E cells are N/A because RCPI3191 contains no Marcy** (E3, E5, E10, E24). These are
  absences, not follows, and are not counted as either.
- **RCPI3567 does not reincarnate Talia.** b18 has her dragged to Red Moon and enslaved after the
  severing; there is no death and no century gap stated in its beats, unlike RCPI3544 b13→b15 and
  RCPI3409 b14→b15. E26 was scored on that distinction.
- **RCPI3544's prologue murder is ordered by the Council (b13); RCPI3409's by Marcy (b14).** Kept
  distinct in E24 and E26.
- **RCPI2157 b7's "Alpha in the expensive suit" is not identified as Alpha Edward**, who appears
  separately at b10. G2 was scored without merging them.
- **Winner-side evidence is quoted as the four `rel_` files record it.** The winners' beat tables
  were not re-read for this file.
- Unverifiable pairings flagged: **none.**
