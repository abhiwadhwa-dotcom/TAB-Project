# Rule test — ROF · power_destroyed

**Question:** the winner rules in `rel_ROF-A.md`, `rel_ROF-D.md`, `rel_ROF-E.md` were derived from winners
only. Do the losers in this signature actually break them? A rule the losers follow too cannot explain
why a script lost, however true it is of the winners.

**Shape assignments taken from `fault_ROF-power_destroyed.md` §1, not re-derived:**
- **ROF-E (E-2 sub-family)** — RCPI3567 (31 beats), RCPI3544 (31), RCPI3409 (26), RCPI3191 (26)
- **ROF-D** — RCPI3487 (19), RCPI6295 (25)
- **ROF-A** — RCPI3454 (27, `extended_rof` against a `rof`-built baseline)

**Sources read in full:** all three `rel_` files (eight parts each) and all seven beat tables
(all three columns, every beat). Beat numbers are positional (index in each table's `beats` array).

**Call definitions.** BREAKS / FOLLOWS carry a beat number. **N/A** = the rule's subject is absent from
that script, so there is nothing to test (the absence itself is tested by a separate row where the rel
file makes it a requirement). **UNTESTED** = the beat tables do not settle it.

**Verdicts.** DISCRIMINATES = every loser tested breaks it · PARTLY = some break, some follow ·
DOES NOT DISCRIMINATE = every loser tested follows it (a build requirement, not a failure explanation) ·
UNTESTED = nothing testable here.

---

## 1. ROF-E rules (losers: RCPI3567 · RCPI3544 · RCPI3409 · RCPI3191)

| # | Rule (source §) | RCPI3567 | RCPI3544 | RCPI3409 | RCPI3191 | Verdict |
|---|---|---|---|---|---|---|
| E1 | The Council can summon Damon and direct his travel but cannot make him take a mate — he refuses (§1, §6) | FOLLOWS B26 "I will not be forced", then directed to Red Moon | FOLLOWS B22 refuses; B24 directed | FOLLOWS B21 resists, sent to Red Moon | FOLLOWS B21 "I will not be forced"; B22 directed | DOES NOT DISCRIMINATE |
| E2 | No file shows a cost to Marcy for harming Talia (§1) | FOLLOWS B17 "It is done" with dark satisfaction; the gathering clouds are a promise, not a cost | FOLLOWS B27, B31 — no consequence | FOLLOWS B13–B14 — stands satisfied | N/A Marcy 0 mentions | DOES NOT DISCRIMINATE |
| E3 | Nobody lays a hand on present-day Damon; his suffering is a century old, suffered in chains (§1, §8-9) | FOLLOWS B1 chained (past); B25 untouched | FOLLOWS B4 (past); B20–B24 untouched | FOLLOWS B1 (past); B20 untouched | FOLLOWS B3 (past); B20 untouched | DOES NOT DISCRIMINATE |
| E4 | Nobody owes Talia anything; she has no defender at any stage (§1, §6, §8-4) | FOLLOWS B22–B23 nobody intervenes | FOLLOWS B17 "no one helps" | FOLLOWS B18 "no one to stand beside her" | FOLLOWS B18 "no one offers help" | DOES NOT DISCRIMINATE |
| E5 | Talia is invisible to Damon at every beat including the last; he never learns her name, face or identity (§1, §8-2, §7-1) | FOLLOWS B26 "a girl at the Red Moon Pack", unnamed; B30 arrives knowing nothing | FOLLOWS B24 "a Luna-worthy girl"; B28 | FOLLOWS B21; B25 | FOLLOWS B22; B25 | DOES NOT DISCRIMINATE |
| E6 | Marcy and Damon never share a scene and he never names her (§1, §8-3) | **BREAKS B4** — she confronts Damon directly | FOLLOWS — Marcy only at B27, B31, never with Damon | **BREAKS B4** — "I confessed my love to you" | N/A Marcy 0 mentions | PARTLY |
| E7 | The Council never addresses Talia (§1, §8-14) | FOLLOWS — B10 Edward speaks only to Cassandra | FOLLOWS B5 order is to Cassandra | FOLLOWS B7 | FOLLOWS B4, B6 | DOES NOT DISCRIMINATE |
| E8 | (E-2) The Oracle performs the severance and then vanishes — no present-day beat (§1, §2, §8-5) | FOLLOWS — last Cassandra beat B13; absent B18–B31 | FOLLOWS — last B9; absent B15–B31 | FOLLOWS — last B10; absent B15–B26 | FOLLOWS — last B12; absent B15–B26 | DOES NOT DISCRIMINATE |
| E9 | (E-2) The severance is the Council's institutional act; the Council coerces the Oracle (§1, §2) | **BREAKS B6** Marcy orders it, **B8** Marcy threatens Cassandra, **B10** Edward enforces | FOLLOWS B5 Council President orders; B7 council threatens | **BREAKS B5–B7** Marcy's order, Marcy's threat, Edward's authority | FOLLOWS B4 President orders; B6 threatens | PARTLY |
| E10 | (E-2, 3328 b11) The Council carries the memory of the severing into the present (§3) | **BREAKS B26–B27** — the Council's demand is exposed as Edward and Marcy's scheme; the memory sits with them (B21), not the institution | FOLLOWS B24 "unspoken guilt… and something colder: strategy" | FOLLOWS B21 "A bonded pair becomes unstoppable. We cannot risk that again" | FOLLOWS B22 same line | PARTLY |
| E11 | Leg (c) runs through the wolf, never the man — no line of desire or curiosity about Talia as a person (§2) | FOLLOWS B25 wolf refuses all candidates, searches | FOLLOWS B23 "searches… in the scent of strangers" | FOLLOWS B20 wolf searches | FOLLOWS B21 "not a single potential bride calls to his wolf" | DOES NOT DISCRIMINATE |
| E12 | The rival's claim is never contested because Damon never hears it (§2) | **BREAKS B4** — spoken to him and refused on the page | FOLLOWS B27 spoken only to Talia | **BREAKS B4** | N/A no rival | PARTLY |
| E13 | The leads never meet inside the present-day Q1 (§2, §8-1) | FOLLOWS B30/B31 — he is on the soil, she is in the kitchen | FOLLOWS B28/B29 | FOLLOWS B25 | FOLLOWS B25/B26 | DOES NOT DISCRIMINATE |
| E14 | A simultaneity beat — the body is the point of contact (§2) | FOLLOWS B31 bucket, breath, trembling | FOLLOWS B29–B30 "a name without sound" | FOLLOWS B25 | FOLLOWS B26 "a name without sound" | DOES NOT DISCRIMINATE |
| E15 | A mirrored image across the cut — golden-eyes dream and a scar she cannot explain (§2) | FOLLOWS B24 eyes; B28 scar | FOLLOWS B18; B25 | FOLLOWS B19; B22 | FOLLOWS B19; B23 | DOES NOT DISCRIMINATE |
| E16 | A third party holds both ends of the cut (in E-2, the Council) (§2) | FOLLOWS B26–B27 (Council, with Edward/Marcy behind it) | FOLLOWS B24 | FOLLOWS B21 | FOLLOWS B22 | DOES NOT DISCRIMINATE |
| E17 | (E-2) The crossing event happens on Damon's side and Talia's body receives it; Damon does not move on the bond (§2, §8-11) | FOLLOWS B30 → B31 | FOLLOWS B28 → B29 | FOLLOWS B25 | FOLLOWS B25 → B26 | DOES NOT DISCRIMINATE |
| E18 | Only the listener is present in both threads and holds the join (§3, §7-7) | FOLLOWS B26 listener knows the girl is Talia | FOLLOWS B19 "Dramatic irony at maximum" | FOLLOWS B21 "the listener knows more than anyone in the room" | FOLLOWS B24 "maximum dramatic irony" | DOES NOT DISCRIMINATE |
| E19 | Damon knows nothing of Talia or the bond at the handover (§3) | FOLLOWS B30 | FOLLOWS B28 | FOLLOWS B25 | FOLLOWS B25 | DOES NOT DISCRIMINATE |
| E20 | Talia knows nothing — a pulse, a dream, a scar, never connected (§3) | FOLLOWS B24, B28, B31 | FOLLOWS B18, B25, B29 | FOLLOWS B19, B22, B25 | FOLLOWS B19, B23, B26 | DOES NOT DISCRIMINATE |
| E21 | Marcy knows only that she is the intended match; nothing of the bond (§3) | **BREAKS B6, B21** — she ordered the severance and knowingly fears Talia's buried power | FOLLOWS B27 — knows only that Damon is coming to be hers | **BREAKS B4, B13** | N/A no rival | PARTLY |
| E22 | Harm reaches Talia from above and from her own level, never from below (§4) | FOLLOWS B22 unnamed she-wolf | FOLLOWS B17 | FOLLOWS B18 | FOLLOWS B18 | DOES NOT DISCRIMINATE |
| E23 | Marcy's targeting of Talia is never explained; her want is status, never a grievance against Talia (§8-6) | **BREAKS B4–B6** — three beats of motive: "he turned away from her to marry Talia instead" | FOLLOWS B27 — status only | **BREAKS B4–B5** | N/A no rival | PARTLY |
| E24 | (E-2) Marcy's only act against Talia is gloating in front of her; the physical harm is dealt by unnamed she-wolves and Omegas (§2) | **BREAKS B6, B18** — she authors the severance and runs the surveillance regime, and never gloats | FOLLOWS B27 gloat; B17 anonymous shove; B31 hand raised, cut before impact | **BREAKS B14** — she orders soldiers to throw Talia from the tower | N/A no rival | PARTLY |
| E25 | At least two escalators run; never a person-driven escalation alone (§5, §8-13) | FOLLOWS — worth line B19–B24 + Council motion B26 | FOLLOWS B15–B19 + B22–B24 | FOLLOWS B15–B19 + B21 | FOLLOWS B15–B19 + B22 | DOES NOT DISCRIMINATE |
| E26 | The worth line descends before anything lifts it; the lift is external and unexplained — she never reasons her way to hope (§5, §8-8) | FOLLOWS B19–B23 down, B24 unsourced stir | FOLLOWS B15–B17, B18 | FOLLOWS B15–B18, B19 | FOLLOWS B15–B18, B19 | DOES NOT DISCRIMINATE |
| E27 | She does not trust the lift (§5 rule 2) | UNTESTED — B24 records longing, not distrust | UNTESTED — B18 same | UNTESTED — B19 same | FOLLOWS B17 "She knew fairytales didn't come true. Not for her." | DOES NOT DISCRIMINATE (n=1) |
| E28 | The Q1 never hands over on relief, rescue or being seen (§5 rule 3, §8-7) | FOLLOWS B31 freeze + visions of bloodshed | FOLLOWS B31 blow about to land | FOLLOWS B26 "wonder and dread" | FOLLOWS B26 suspended | DOES NOT DISCRIMINATE |
| E29 | Where the abuse neither transports her nor transmits to Damon, a third party supplies the plot's motion (§5, §8-12) | FOLLOWS B26 Council summons | FOLLOWS B24 | FOLLOWS B21 | FOLLOWS B22 | DOES NOT DISCRIMINATE |
| E30 | Marcy is never in the middle of the Q1 unless she is also at both ends (§6) | **BREAKS** — opening B2, middle B17–B21, absent from the close (last mention B21 of 31) | FOLLOWS — close only (B27, B31) | FOLLOWS — both ends (B2, B24) and the middle (B13–B14), the 5981 configuration | N/A no rival | PARTLY |
| E31 | Talia is household property, so she can be sent into rooms (§7-2) | FOLLOWS B18–B19 enslaved, laundry | FOLLOWS B15, B27 "servant Talia" | FOLLOWS B15 | FOLLOWS B15, B18 (household property; no Marcy) | DOES NOT DISCRIMINATE |
| E32 | One of the two standings must hold at the handover — a social claim on Damon, or a prophetic obligation (§7-3) | FOLLOWS B27 social claim standing | FOLLOWS B27 | FOLLOWS B24 | FOLLOWS B14, B19 prophetic standing | DOES NOT DISCRIMINATE |
| E33 | (E-2) Marcy's social claim is spoken to or in front of Talia and unconfirmed by Damon (§2, §7-3) | **BREAKS B27, B29** — the claim exists as a conspiracy the listener sees; Talia hears only that "Alpha Damon is coming" and does not know what it means | FOLLOWS B27 gloat to servant Talia | FOLLOWS B24 gloat in front of Talia | **BREAKS** — no rival exists to hold a claim (Marcy 0 mentions) | PARTLY |
| E34 | Damon is in motion toward Red Moon or already on its soil (§7-4) | FOLLOWS B30 | FOLLOWS B28 | FOLLOWS B25 | FOLLOWS B25 | DOES NOT DISCRIMINATE |
| E35 | Talia's body has already reacted to him once, without explanation (§7-5) | FOLLOWS B31 "fingers tremble without knowing why" | FOLLOWS B29 | FOLLOWS B25 | FOLLOWS B26 | DOES NOT DISCRIMINATE |
| E36 | Nobody has told Talia she matters; the only voices that say otherwise are not people (§7-6) | FOLLOWS B24 narration only | FOLLOWS B19 narrator over her | FOLLOWS B19 | FOLLOWS B15, B17 | DOES NOT DISCRIMINATE |
| E37 | The listener is not asked to pity present-day Damon — his thread is a curiosity engine, hers the sympathy engine (§8-10) | **BREAKS B25** listener col: "he too is broken by the same loss… wounded him just as deeply" | **BREAKS B20** "both are incomplete; both unknowingly long for the same thing" | **BREAKS B20** "curiosity about what made him this way, and recognition that his coldness is itself a form of grief" (weakest of the four — curiosity is present alongside) | **BREAKS B20** "two people suffering the same wound from opposite ends" | **DISCRIMINATES** |
| E38 | Alpha Edward parades his daughter Marcy as the match (§1) | FOLLOWS B27 — Edward and Marcy drive the marriage proposal | **BREAKS** — Edward appears in 0 of 31 beats; the match is the Council's (B24) | UNTESTED — Edward present (B7, B13) but no present-day beat attaches Marcy to Damon | **BREAKS** — Edward 0 mentions, and no match is proposed to anyone | PARTLY |

**ROF-E tally:** 38 rules — **1 DISCRIMINATES · 10 PARTLY · 27 DOES NOT DISCRIMINATE · 0 UNTESTED.**

**Read this before using the ROF-E table.** Four losers were tested against 38 winner rules and exactly
one rule is broken by all four. Twenty-seven rules are followed by every loser — including the whole
delivery set (§7): the simultaneity beat, the scar, the golden-eyes dream, the wolf-only pull, the
listener's sole possession of the join, the property standing, Damon on the soil, the handover on
suspension. These are build requirements, not failure explanations. Of the ten PARTLY rows, **eight are
broken by RCPI3567 and RCPI3409 only, and both break them in the same place — the same three-beat
Marcy aria at B4–B6 / B4–B5.** That is one fault, counted eight ways, not eight faults.

---

## 2. ROF-D rules (losers: RCPI3487 · RCPI6295)

| # | Rule (source §) | RCPI3487 | RCPI6295 | Verdict |
|---|---|---|---|---|
| D1 | Tier 1 (Edward) controls status, not violence — he writes the record of who Talia is (§1) | **BREAKS B6, B7** — he shoots Charles dead on the page and twice tries to kill the infant himself (the status conversion is delivered at B8, "I'll mold you into my servant") | **BREAKS B14** — "Edward's sword comes down" on Jacob (status conversion delivered at B16, the dungeon) | **DISCRIMINATES** |
| D2 | Marcy's power over Talia is total and costs her nothing (§1) | FOLLOWS B12, B14 | FOLLOWS B9–B11, B15 | DOES NOT DISCRIMINATE |
| D3 | Tier 3 (Layla, Nora) engineers Marcy's proximity to Damon and never touches Talia (§1, §6) | N/A — no such character | N/A — no such character | UNTESTED |
| D4 | Anna is the only character who can put Talia in motion, and she does it (§1, §7-2) | FOLLOWS B19 | FOLLOWS B24 | DOES NOT DISCRIMINATE |
| D5 | Talia's status is outside the ranking — wolfless, caged, fed with animals (§1) | FOLLOWS B11–B13 | FOLLOWS B1, B21 "cursed, wolfless-servant", B22 | DOES NOT DISCRIMINATE |
| D6 | Talia is invisible to Damon (§1, §7-7) | FOLLOWS — no Damon scene at all | FOLLOWS B19 object unnamed; B25 cut on her freeze | DOES NOT DISCRIMINATE |
| D7 | Leg (a) — Damon is publicly attached to Marcy, as a stated fact, in all 11 (§2, §7-4) | **BREAKS B18** — it exists only as Talia's fear ("if Marcy secures Damon as a mate"); Marcy never claims him | FOLLOWS B23 "coming to Red Moon to claim Marcy as his Luna" | PARTLY |
| D8 | Leg (a) is one-directional — where Damon's view is given he is indifferent or hostile (§2, §7-5) | FOLLOWS B17 "rejecting every potential Luna as unworthy" | FOLLOWS B19 "My true mate is out there" | DOES NOT DISCRIMINATE |
| D9 | Leg (b) — Marcy holds power over or harms Talia (§2) | FOLLOWS B12, B14 | FOLLOWS B2, B10, B15 | DOES NOT DISCRIMINATE |
| D10 | Leg (c) — absent as contact; where present, in his body with no object (§2) | FOLLOWS — absent completely | FOLLOWS B19 present in his body, object unnamed | DOES NOT DISCRIMINATE |
| D11 | The arc is carried by one token holding her stolen identity — a script uses exactly one token family (§2) | FOLLOWS B9–B10 — the wolf spirit in the orb, one family | **BREAKS B9–B10 + B15** — two tokens run: Edward's ruby ring planted as a frame, then Talia's glowing dress claimed | PARTLY |
| D12 | The token is still in the wrong hands, unresolved, at the cut (§7-9, §8) | FOLLOWS B10 Edward keeps the orb | FOLLOWS B15 Marcy keeps the dress | DOES NOT DISCRIMINATE |
| D13 | Talia's knowledge of her identity follows one of the three documented regimes (§3) | FOLLOWS — does not know at all, stripped in infancy (B9, B13) | FOLLOWS — knows a destiny exists, not what it is (B3, B7) | DOES NOT DISCRIMINATE |
| D14 | The adults refuse Talia's account on the page; the theft is believed in reverse (§3, §5 rung 4) | N/A — no accusation scene; the token is taken from an infant | FOLLOWS B12 "ungrateful, treacherous thief", her pleas drowned out | DOES NOT DISCRIMINATE (n=1) |
| D15 | No character knows Talia and Damon are mates at the handover (§3) | FOLLOWS B16 "your mate is coming" — unnamed (cf. 3676 b11) | FOLLOWS B7, B19 — neither names the other | DOES NOT DISCRIMINATE |
| D16 | The listener alone holds the identity and the theft (§3, §7-8) | FOLLOWS B17 listener col: "begins assembling that this untameable man and this wolfless girl are about to meet" | FOLLOWS B23 "the listener knows Damon is Talia's fated mate" | DOES NOT DISCRIMINATE |
| D17 | The errand is forced by an immediate raised hand; Talia does not choose to go (§4, §8) | FOLLOWS B19 "Are you questioning me?" | FOLLOWS B24 "raising her hand to strike" | DOES NOT DISCRIMINATE |
| D18 | Do not give her an ally — every peer is an antagonist or a bystander; the one possible rescue exists to fail her in public (§4, §8) | FOLLOWS B12 friends cheering, B13 packmates hunt her | **BREAKS B4–B8** — Alpha Jacob asks her name, is more attentive to her than to Marcy (B5), gifts her the dress (B6), prophesies over her (B7) | PARTLY |
| D19 | Pressure from herself — survival means invisibility (§4) | FOLLOWS B15 she does not believe she deserves rescue | FOLLOWS B22 "Thinking was dangerous" | DOES NOT DISCRIMINATE |
| D20 | Rungs 1–2 — one person is her only source of worth, then is removed (§5) | FOLLOWS B4–B6 Clara and Charles | FOLLOWS B4–B8 then B14 (the breach is *who* he is — see D18) | DOES NOT DISCRIMINATE |
| D21 | Rung 8 — she stops wanting; every script reaches the floor (§5) | FOLLOWS B15 | FOLLOWS B22 | DOES NOT DISCRIMINATE |
| D22 | Rung 9 — one want returns privately, witnessed only by the listener (§5) | FOLLOWS B15–B16 | FOLLOWS B18 | DOES NOT DISCRIMINATE |
| D23 | Rung 10 — the want is placed beside the feast she is not at (§5) | FOLLOWS B18 kitchen while the house waits on Damon | FOLLOWS B24 "never seen by those who matter" | DOES NOT DISCRIMINATE |
| D24 | The inversion — her fear at the door is fear of the room, not hope about the man (§5, §7-3, §8) | FOLLOWS B19 dread of what Marcy will do | FOLLOWS B24 "obeys in fear, not intuition… pure dread, not recognition, not pull" | DOES NOT DISCRIMINATE |
| D25 | Talia ↔ Damon has no opening and no midpoint; the relationship exists only at the cut (§6) | FOLLOWS B17 reputation only | FOLLOWS B25 | DOES NOT DISCRIMINATE |
| D26 | Damon has not accepted Marcy and does not say he has (§6, §7-5) | FOLLOWS B17 | FOLLOWS B19, B23 | DOES NOT DISCRIMINATE |
| D27 | Do not give Marcy interiority the listener can sit inside — never alone on the page (§8) | FOLLOWS B12, B14 — no solo beat | **BREAKS B9, B10** — alone stealing the ring, alone planting it and whispering over the sleeping Talia | PARTLY |
| D28 | Do not let Damon and Talia speak — no line exchanged (§8) | FOLLOWS | FOLLOWS B25 | DOES NOT DISCRIMINATE |
| D29 | Do not let Marcy or Edward order the errand — all 11 use Anna (§8) | FOLLOWS B19 | FOLLOWS B24 | DOES NOT DISCRIMINATE |
| D30 | Do not let Talia win, or even finish, a confrontation (§8) | FOLLOWS B13–B14 treed and taunted | FOLLOWS B12 pleas drowned out | DOES NOT DISCRIMINATE |
| D31 | Do not let Edward suspect who she is (§3, §8) | **BREAKS B1, B8, B10** — he is told the prophecy names her, keeps her deliberately, and hoards her wolf "to claim its power when the time is right" | **BREAKS B11, B14** — Marcy's lie tells him Jacob declared Talia destined for greatness, and he acts on it by executing Jacob | **DISCRIMINATES** |
| D32 | Do not bring Damon in early — named no earlier than 62% of the beat count (§8) | FOLLOWS B17 of 19 = 89% | FOLLOWS B19 of 25 = 76% | DOES NOT DISCRIMINATE |
| D33 | The severance/strip is a single beat (6091 b2; 7000 b4; 6061 b4) (§2, §8) | **BREAKS B1–B10** — 10 of 19 beats before Talia's own life starts; the strip is staged across B9–B10 | N/A — ruby-ring family, no strip | **DISCRIMINATES (n=1)** |
| D34 | Damon's wolf is already unsettled by the house before he meets anyone (§7-6) | **BREAKS** — no Damon beat at all | **BREAKS B19–B20, B24** — he is hundreds of miles away, then in the house with no reaction beat | **DISCRIMINATES** — but see caveat below |
| D35 | Damon arrives with a functioning mated pair beside him (§7-10) | N/A — no Damon scene (absent in 3 winners too) | FOLLOWS B20 Caden present (not shown as a mated pair) | DOES NOT DISCRIMINATE (n=1) |
| D36 | Do not resolve the token — no winner wakes the wolf or restores the bond inside the Q1 (§8) | FOLLOWS — the wolf stays in the orb | FOLLOWS B18 shimmer is not a waking | DOES NOT DISCRIMINATE |

**ROF-D tally:** 36 rules — **4 DISCRIMINATES · 4 PARTLY · 27 DOES NOT DISCRIMINATE · 1 UNTESTED.**

**Caveat on D34, stated rather than buried.** `rel_ROF-D.md` §7-6 records this delivery in **six of
eleven** winners. Five winners do not deliver it either. A rule that 45% of winners skip cannot carry a
loss on its own, however cleanly both losers break it. D33 rests on a single testable loser. D1 and D31
are the two ROF-D rows where both losers break a rule that the rel file states for all 11.

---

## 3. ROF-A rules (loser: RCPI3454)

**Standing caveat for this whole table:** one loser, and it is `extended_rof` against a baseline built
from three `rof` winners. Every DISCRIMINATES verdict below is **n=1** and is a single observation, not
a pattern.

| # | Rule (source §) | RCPI3454 | Verdict |
|---|---|---|---|
| A1 | The Goddess answers before being asked; the final beat says she had already heard and already acted (§2) | **BREAKS B27** — the voice comes *after* the prayer, promises a future ("Your deliverance is coming"), and nothing is shown as already done | **DISCRIMINATES (n=1)** |
| A2 | The divine is cold — cracked, eroded, hollow-eyed, "cold, and watching"; no comfort from above (§1, §8) | **BREAKS B8** "You are my child. Destined for great things"; **B27** "Fear not, my child, for I have not forsaken you" | **DISCRIMINATES (n=1)** |
| A3 | Edward's desire for Talia is itself listed as a reason she is hunted (§1, §4) | UNTESTED — no desire of any kind appears in the 27 beats; he exploits her gift (B14) | UNTESTED |
| A4 | Rank-equal, power-unequal — the cruelty comes across the hierarchy, from Omega peers who have wolves (§1, §4) | **BREAKS B1, B2, B3** — the violence is Edward's and the WereLions'; the Omegas are terror-stricken spectators | **DISCRIMINATES (n=1)** |
| A5 | The law outranks every person — no individual has to decide to kill her (§1) | **BREAKS B2, B17** — Edward personally condemns her for praying and personally sentences her | **DISCRIMINATES (n=1)** |
| A6 | Nobody is below Talia; there is no downward direction (§1) | FOLLOWS B25 — she is the floor | DOES NOT DISCRIMINATE |
| A7 | Nobody owes Talia anything, and no character ever says otherwise (§1) | FOLLOWS B10 elders dismiss her; B14 Edward keeps her as a weapon | DOES NOT DISCRIMINATE |
| A8 | Leg (b) absent — Marcy never appears in Talia's Q1; they have no relationship (§2, §8) | **BREAKS B17** informs on her, producing the death sentence; **B26** watches and laughs | **DISCRIMINATES (n=1)** |
| A9 | Leg (c) absent — Damon is not drawn to Talia; no meeting, glimpse, scent or name (§2) | FOLLOWS — Damon 0 mentions in 27 beats | DOES NOT DISCRIMINATE |
| A10 | Leg (a) present in the final beat — Damon named, engaged to Marcy, delivered to the listener (§2, §7-3) | **BREAKS** — never delivered; Damon 0 mentions | **DISCRIMINATES (n=1)** |
| A11 | The petition is made from the floor (§2, §5) | FOLLOWS B18 "Goddess, save me. I am yours!"; B27 on the mattress | DOES NOT DISCRIMINATE |
| A12 | The petition is apologised for before it is spoken — "I know I shouldn't be asking you for anything" (§1, §5) | **BREAKS** — no apology in any beat; B6 asserts the opposite, "The prophecy of the Moon Goddess always wins" | **DISCRIMINATES (n=1)** |
| A13 | The Goddess → Damon dispatch is delivered to the listener (§2) | **BREAKS B27** — no instrument is named; the deliverance has no face | **DISCRIMINATES (n=1)** |
| A14 | The listener holds both ends and knows the answer is unworthy of the prayer (§2, §3, §7-7) | **BREAKS B27** listener col: "who or what is the deliverance? The listener leans forward" — the listener knows no more than Talia | **DISCRIMINATES (n=1)** |
| A15 | Damon has no knowledge of Talia and cannot be shown looking for her (§7-2) | FOLLOWS — 0 mentions | DOES NOT DISCRIMINATE |
| A16 | Talia does not hold, at any point, that Damon exists (§3, §7-1) | **BREAKS B15** she is told she is destined for the mightiest Alpha; **B16** she repeats it to Edward | **DISCRIMINATES (n=1)** |
| A17 | Talia does not hold that her prayer has been answered (§3, §8) | **BREAKS B19–B20** the wolf rises and the lions bow on the page; **B27** the Goddess confirms it aloud | **DISCRIMINATES (n=1)** |
| A18 | At the handover she holds only an atmospheric hint she does not dare believe (§3) | **BREAKS B27** — a direct spoken promise, not an atmosphere | **DISCRIMINATES (n=1)** |
| A19 | Her own body is a cause of the violence — wolflessness and heat (§4) | **BREAKS B5, B16** — the cause is her gift and her faith, not her deficiency; B2 she is condemned for praying | **DISCRIMINATES (n=1)** |
| A20 | The threat rises to a ceiling and stops — no second wave, no closer call (§5 Phase 1) | **BREAKS B23–B24** — the silencing ritual lands after the rescue and is worse than the lions | **DISCRIMINATES (n=1)** |
| A21 | The threat is withdrawn without her defeating it; the howls fade on their own (§5 Phase 2, §8) | **BREAKS B19–B20** — her wolf rises and the lions bow and retreat | **DISCRIMINATES (n=1)** |
| A22 | Self-worth descends to its floor (§5 Phase 3 step 1) | FOLLOWS B25, B26 — "wondering if the Moon Goddess has abandoned her"; her value is only her gift | DOES NOT DISCRIMINATE |
| A23 | Faith rises — the only upward step in the Q1 (§5 Phase 3 step 2) | FOLLOWS B6, B18 | DOES NOT DISCRIMINATE |
| A24 | Her worth never rises — only her faith does (§5, §8) | **BREAKS B20, B21** — "the man who has held absolute power over her is afraid of her" | **DISCRIMINATES (n=1)** |
| A25 | The ask escalates by getting smaller; the large ask is explicitly refused — not a throne (§5, §7-6, §8) | **BREAKS B15** the prophecy is power and the end of Edward's reign; **B18** the ask is rescue | **DISCRIMINATES (n=1)** |
| A26 | The price she will pay escalates to everything (§5 Phase 3 step 4) | FOLLOWS B16, B18 — she risks death to speak the prophecy, then offers herself entirely (the price is offered for rescue, not for love) | DOES NOT DISCRIMINATE |
| A27 | At the handover her standing in the pack is unchanged and no pack member has learned anything (§6) | **BREAKS B21, B22** — Edward has learned to fear her and reframes it publicly | **DISCRIMINATES (n=1)** |
| A28 | No rescuer; zero allies (§8) | FOLLOWS B10, B11 — the elders dismiss her, her family is killed, nobody intervenes | DOES NOT DISCRIMINATE |
| A29 | The antagonists get no scene, no POV and no voice — they exist only inside Talia's narration (§8) | **BREAKS B2, B12–B14, B22, B24** — Edward speaks, decides, spares, orders and laughs on the page | **DISCRIMINATES (n=1)** |
| A30 | The Q1 opens on the infant as folklore about someone else, then collapses into first person (§8) | **BREAKS B1** — opens in her present, with her as the subject of the action | **DISCRIMINATES (n=1)** |
| A31 | Damon is not likeable on arrival (§8) | UNTESTED — no arrival | UNTESTED |
| A32 | Marcy has no interior — a rank and an engagement in the closing beat (§3) | **BREAKS B17** — a motive is attributed to her, "the jealous informant"; B26 savouring | **DISCRIMINATES (n=1)** |

**ROF-A tally:** 32 rules — **21 DISCRIMINATES (all n=1) · 0 PARTLY · 9 DOES NOT DISCRIMINATE · 2 UNTESTED.**

**One disagreement with the fault file, disclosed.** `fault_ROF-power_destroyed.md` §1 reads B27 as
ROF-A's signature closing move ("the narration breaks ahead of Talia to say the Goddess had already
heard and already acted"). Tested as a rule (A1), B27 does not do that: the voice arrives *after* the
prayer, speaks *to* Talia, and promises a future deliverance rather than reporting a completed one.
The shape assignment is not disputed — only this one per-rule call.

---

## Summary

**106 rules tested across three shapes and seven losers.**

| Verdict | Count |
|---|---|
| **DISCRIMINATES** — every loser tested breaks it | **26** |
| **PARTLY** — some break it, some follow it | **14** |
| **DOES NOT DISCRIMINATE** — every loser tested follows it | **63** |
| **UNTESTED** — nothing testable | **3** |

**By shape:** ROF-E 1 / 10 / 27 / 0 · ROF-D 4 / 4 / 27 / 1 · ROF-A 21 / 0 / 9 / 2.

**Three findings, in the order that matters.**

**1. Sixty-three of 106 rules are followed by every loser that could test them.** This is the headline
and it is not a disappointment — it is the measurement the exercise was for. The rules these seven
scripts obey include most of what the rel files spend their length on: the delivery sets (§7), the
escalation ladders (§5), the knowledge ledgers (§3), the stage-by-stage arrangements (§6). A writer
following them is doing necessary work, and none of it explains why these scripts lost. **A tool that
grades an arc against the §7 delivery list will pass every script in this signature.**

**2. The ROF-E group — four of the seven scripts — breaks one rule out of 38 unanimously.** That rule
is §8-10: *do not ask the listener to pity present-day Damon*. All four listener columns on the
present-day Damon beat read as shared suffering (3567 B25, 3544 B20, 3409 B20, 3191 B20) where the
winners read as curiosity. Every other ROF-E divergence is PARTLY, and eight of those ten PARTLY rows
are the same single fault in RCPI3567 and RCPI3409 — the Marcy motive aria at B4–B6 / B4–B5 — scored
eight times under eight different rule headings. Counted as faults rather than as rule rows, the ROF-E
group has **two**: one shared (present-day Damon's pity register) and one in half the group (the rival
promoted to author).

**3. The two rules that discriminate cleanly outside ROF-E are both about Edward, and neither is in the
fault file's diagnosis.** In both ROF-D losers Edward kills on the page (D1 — 3487 B6/B7, 6295 B14)
where the winners' Tier 1 works through status, and in both he holds or is handed Talia's true standing
(D31 — 3487 B1/B8/B10, 6295 B11/B14) where the winners' Edward has stopped connecting the slave to the
girl. The signature's current "destruction spectacle" reading names the spectacle; it does not name who
is holding the knife or what he knows.

**What the exercise does not support.** RCPI3454's 21 discriminating rows are 21 observations of one
script, on a base its baseline was not built from. They are the most rule-breaking arc in the signature
and the weakest evidence in the file. D34 is broken by both ROF-D losers but is delivered by only six of
eleven winners, so it cannot carry a loss by itself.

---

## Accuracy audit

- Every BREAKS and FOLLOWS call carries a beat number and was re-read against the rendered beat table
  before this file was written. Character presence was checked by count, not memory: RCPI3191 Marcy 0 /
  Edward 0 in 26 beats · RCPI3544 Edward 0 in 31 · RCPI3454 Damon 0 in 27 · RCPI3487 and RCPI6295 one
  Anna reference each, both at the errand beat.
- **N/A is used where a rule's subject is absent, and the absence is tested separately** where the rel
  file makes the subject a requirement — RCPI3191's missing rival is N/A on E2/E6/E12/E21/E23/E24/E30
  (rules about what Marcy does) and **BREAKS** on E33 (the rule that requires her claim to stand).
- **E32 is deliberately not scored against RCPI3191 as a break.** `rel_ROF-E.md` §7-3 states the
  standing as a disjunction — "either a social claim or a prophetic one, but one of the two must be
  standing" — and RCPI3191 delivers the prophetic one (B14, B19). The fault file reads the same passage
  as a missing rival; that reading is scored at E33, where it is a break, rather than stretching E32.
- **The prologue is not counted as a present-day meeting.** All four ROF-E losers stage Damon and Talia
  together in the severance prologue; so do the E-2 winners (`rel_ROF-E.md` §6: "Contact existed a
  century ago and was destroyed," 3190 b1–b2, 3328 b1–b4). E13 is therefore tested on the present-day
  thread only.
- **E27 rests on one testable loser.** Three tables record longing without recording trust or distrust,
  so they are marked UNTESTED rather than guessed.
- Where a rule is followed in part and broken in part, the cell says which half is delivered rather
  than rounding the call — D1 (status conversion delivered, violence added), D20 (the rung runs, the
  person is wrong), A26 (the price escalates, the object differs).
