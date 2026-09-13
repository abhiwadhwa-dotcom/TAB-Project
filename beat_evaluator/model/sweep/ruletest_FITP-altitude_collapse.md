# Rule test — FITP · altitude_collapse

**Question:** our winner rules were derived from winners alone. Do the losers in this signature actually BREAK them? A rule the losers follow too is a build requirement, not an explanation of the loss.

**Signature:** `### FITP — altitude_collapse` — members **RCPI3449, RCPI3381, RCPI2600**.

**Shape assignments taken as given from `fault_FITP-altitude_collapse.md` §1 (not re-derived):**
- **RCPI3449 → FITP-T2**
- **RCPI3381 → FITP-T2 for B1–B12, then FITP-T1 from B16** — tested against BOTH shapes
- **RCPI2600 → FITP-T1**, with **FITP-V2** as the second baseline

**Rules read from:** `rel_FITP-T2.md`, `rel_FITP-T1.md`, `rel_FITP-V2.md` — all eight parts of each, in full.
**Losers read from:** `beat_evaluator/data/beat_tables/RCPI3449.json` (26 beats), `RCPI3381.json` (19 beats), `RCPI2600.json` (22 beats) — all beats, all three columns.

**Conventions**
- `B<n>` is a positional index into that script's own beat array.
- A rule that requires an element to be PRESENT and to do X scores **BREAKS** when the script has no such element at all (the shape's party is missing). A rule that only CONSTRAINS how an element behaves scores **N/A** when the element is absent — nothing can violate it.
- **Accuracy flag honoured:** RCPI3381 B14's `underlying_emotion` column describes Talia, not Marcy (source-table misalignment). No call below rests on that cell; Marcy calls at B14 rest on `what_happens` only.
- Where a rule is not universal among that shape's winners, the winner coverage is stated in the rule text — e.g. *(2 of 3 winners)*.
- RCPI2600's B20–B22 are labelled **Post-merge** in its own beat table. Where a call touches those beats it is said so; Q1 evidence is B1–B19.

---

## 1. FITP-T2 rules — tested against RCPI3449 and RCPI3381

| # | Rule (FITP-T2) | RCPI3449 | RCPI3381 | Verdict |
|---|---|---|---|---|
| T2-1 | Talia sits under the bottom tier — no character she outranks, no one she can command, no one who owes her anything | **FOLLOWS** — B3 the Omega crowd is dragged there as audience, not as hers; B5 she is shoved to her knees | **FOLLOWS** — B2 thrown naked before a crowd dragged there as a warning | **DOES NOT DISCRIMINATE** |
| T2-2 | Marcy accuses; Edward sentences — the escalation to bodily destruction passes through Edward's authority, never Marcy's | **FOLLOWS** — B5 Marcy shoves, B8 Edward lights the pyre; Marcy never sentences | **FOLLOWS** — B3 Marcy catches her at prayer (the accusation); B2/B5 Edward condemns and burns | **DOES NOT DISCRIMINATE** |
| T2-3 | Marcy has free physical access to Talia and impunity, and harms her with her own hands | **FOLLOWS** — B5 shoves her to her knees; B10 present at the fire | **BREAKS** — no beat shows Marcy touching Talia; B3 is a narrated past act, B14 is a look | **PARTLY** |
| T2-4 | Talia reaches the sacred thing herself — unnoticed while the room watches Marcy, or by leaving the room; no permission, invitation, or escort | **BREAKS** — she never reaches it; B12–B13 the wolf arrives to her while she is bound at the pyre in front of a conscripted audience | **BREAKS** — B7 the vision arrives inside the smoke while Edward holds her by the hair | **DISCRIMINATES** |
| T2-5 | The temple office may be empty — the shape works with no temple official *(1 of 3 winners: RCPI4093)* | **FOLLOWS** — no temple official in any beat | **FOLLOWS** — no temple official in any beat | **DOES NOT DISCRIMINATE** |
| T2-6 | The triangle is deliberately incomplete — exactly two of three legs run, and Marcy and Damon never share a beat | **FOLLOWS** — (a) absent, (b) B5/B10, (c) B22 | **FOLLOWS** — (a) absent, (b) B3/B14, (c) B7/B11 | **DOES NOT DISCRIMINATE** |
| T2-7 | Leg (b), Marcy over Talia, is the densest relationship on the board | **BREAKS** — Marcy occupies 2 of 26 beats (B5, B10), speaks in neither, and is gone from B11 onward | **BREAKS** — Marcy occupies 2 of 19 beats (B3 narrated past, B14 a look) | **DISCRIMINATES** |
| T2-8 | Marcy's harm runs two registers in a fixed order: public and verbal first, then private and physical, aimed at the eyes | **BREAKS** — B5 and B10 are neither verbal nor private, and nothing is aimed at her eyes | **BREAKS** — no physical register exists at all | **DISCRIMINATES** |
| T2-9 | The sacred thing refuses the person with rank *(2 of 3 winners)* — it ranks Talia above Marcy and cannot be argued with | **BREAKS** — B13 the wolf refuses no one; it addresses only Talia. Nobody is ranked below her | **BREAKS** — B7 the vision addresses only Talia; no one is refused | **DISCRIMINATES** |
| T2-10 | The one who asks about her own existence is answered; the mate-request is the losing request | **FOLLOWS** — B14 "How could there be a plan for a worthless omega slave…" is exactly the existence question, answered at B13/B23 | **BREAKS** — B7 delivers a mate unasked: "Daughter of the Moon. Burn for me. As I burn for you." | **PARTLY** |
| T2-11 | The sacred thing asks nothing and promises nothing enforceable — no bargain, no condition, no price | **FOLLOWS** — B13 and B23 state a claim about her, demand nothing | **BREAKS** — B7 is an imperative addressed to her: "Burn for me" | **PARTLY** |
| T2-12 | Every character who could act is missing exactly one piece; the listener alone holds an assembled picture | **BREAKS** — B20 Edward holds the event, B24 the pack holds a verdict, B26 the guards hold an official account | **BREAKS** — B11–B12 the pack holds it; B16 Edward is actively working on it | **DISCRIMINATES** |
| T2-13 | Edward's authority is undamaged and **uninformed** — he never learns of the eyes, the hair, the power or the voice; no character with power acknowledges the change before the handover | **BREAKS** — B20 Edward: "How is this possible!? What is she!?" | **BREAKS** — B12 Edward rips off his mask, pale; B16 he unchains her and asks how a body turns to ash and comes back whole | **DISCRIMINATES** |
| T2-14 | What happened is a secret with no witnesses; Talia tells no one; her only spoken account is to the Moon Goddess, alone | **BREAKS** — B20 the crowd gasps; B21 a column of fire signals the fates; B24 the pack spits "Witch"; B26 the guards announce it | **BREAKS** — B11 the crowd gasps and the column goes up; B12 "she's chosen"; B15 the crowd whispers "she's not wolfless after all" | **DISCRIMINATES** |
| T2-15 | Leg (c) stays one-way: Damon reaches only the object she touched, they never meet or speak, and Talia carries no part of the bond | **FOLLOWS** — B22 he feels a pulse, whispers "She's awake"; Talia never learns of it | **BREAKS** — B7 he speaks to her and names her by title; B8 "she belongs to the fire and to him"; B14 "still feeling him like a heartbeat inside her veins" | **PARTLY** |
| T2-16 | Marcy and Damon never appear in a scene together | **FOLLOWS** — B22 Damon is alone and far away | **FOLLOWS** — B11 Damon alone; B14 Marcy alone | **DOES NOT DISCRIMINATE** |
| T2-17 | Edward's violence is private — he acts alone, at night, in her own room, with no audience and no ceremony | **BREAKS** — B2 ceremonial circle; B3 conscripted audience; B4 a verdict spoken to witnesses; B25 he is still masked | **BREAKS** — B1–B2 ceremonial circle and crowd; B4 an Elder mask and a declaration | **DISCRIMINATES** |
| T2-18 | Edward is drunk when he beats her (all 3 winners) | **UNTESTED** — no beat states his condition | **UNTESTED** — B17 a whiskey bottle is hurled, but no beat states he is drunk | **UNTESTED** |
| T2-19 | Talia does not resist, retaliate, argue or refuse — she stands frozen, offering no resistance | **BREAKS** — B15 she tears free of Edward's grip and hurls herself into the pyre; B25 she cries out "Why do you chain me?" | **BREAKS** — B8 she tears free; B18 "Maybe the Moon Goddess is real"; B19 "then why can't you take it?" | **DISCRIMINATES** |
| T2-20 | The power fires at the rival, never at the Alpha — the Alpha's violence is survived, the rival's is answered | **BREAKS** — B19 fires inside Edward's execution; B20 its audience is Edward and the crowd; Marcy is not in the beat | **BREAKS** — B11 fires at Edward's pyre; B18 the glow makes Edward step back afraid | **DISCRIMINATES** |
| T2-21 | Fixed order: degradation → sacred contact → the Alpha's whip → the mark on the body → the involuntary power → the voice | **BREAKS** — the Alpha's violence (B2–B11) precedes the sacred contact (B12–B13); no mark stage | **BREAKS** — Edward's violence (B1–B6) precedes the vision (B7); no mark stage | **DISCRIMINATES** |
| T2-22 | The mark appears on her body after the beating and before the power — visible to others, and she cannot undo it | **BREAKS** — no mark stage; B19 goes straight from the fire to the power, B23's glow is post-power | **BREAKS** — no mark stage; B10's silver veins are inside the power surge | **DISCRIMINATES** |
| T2-23 | Step 1 — her worthlessness is stated by someone with standing and she agrees with it | **FOLLOWS** — B1 shame at her wolfless body; B9 Edward snarls "a wolfless abomination" | **FOLLOWS** — B1 shame at her anomalous body; B2 she will burn for praying | **DOES NOT DISCRIMINATE** |
| T2-24 | Step 2 — the sacred thing contradicts it privately, explains nothing, and nobody else hears the claim | **FOLLOWS** — B13's words are heard by Talia alone and never explained (B23 repeats, still unexplained) | **FOLLOWS** — B7's summons reaches her alone | **DOES NOT DISCRIMINATE** |
| T2-25 | The power fires involuntarily — never summoned, never aimed | **FOLLOWS** — B19 the surge floods through her unbidden | **FOLLOWS** — B10–B11 unbidden; B18 the veins glow on their own | **DOES NOT DISCRIMINATE** |
| T2-26 | It fires exactly once | **FOLLOWS** — B19 only | **BREAKS** — B10–B11, then again B18 | **PARTLY** |
| T2-27 | The beat after the power converts it into a gift or a hazard — never left neutral | **FOLLOWS** — B24–B26 convert it into a hazard (the "Witch" verdict, the Council label) | **FOLLOWS** — B13 Edward strikes her and orders her locked away | **DOES NOT DISCRIMINATE** |
| T2-28 | The low point comes after the first hope — do not front-load the despair | **FOLLOWS** — first hope B13, the burning B17 | **FOLLOWS** — first hope B7, the burning B9 | **DOES NOT DISCRIMINATE** |
| T2-29 | The voice is the last tread and the Q1 cuts inside its introduction | **BREAKS** — the voice returns at B23 and the Q1 runs three more beats (B24–B26) | **BREAKS** — no voice returns; the last tread is Edward's violence (B19) | **DISCRIMINATES** |
| T2-30 | No character offers a theory of the revelation that holds — the revelation is never explained | **FOLLOWS** — B24's "Witch" and B26's "dark magic" are supplied, and B26's listener column marks both as not the real answer | **FOLLOWS** — B12's "she's chosen" is a label; B16 is a question, not an answer | **DOES NOT DISCRIMINATE** |
| T2-31 | No ally acts — nobody helps her | **FOLLOWS** — B3 the witnesses cannot intervene; B4 no one will stop it | **FOLLOWS** — B4 the ritual framing signals there will be no rescue | **DOES NOT DISCRIMINATE** |
| T2-32 | Marcy survives the Q1 — not killed, exiled, publicly exposed or reconciled | **FOLLOWS** — last seen B10, alive and unexposed | **FOLLOWS** — B14, alive and unexposed | **DOES NOT DISCRIMINATE** |
| T2-33 | Marcy is defeated in private by the power and carries a private grievance into the base | **BREAKS** — she is never defeated; B10 is her last beat and she simply leaves the page | **BREAKS** — never defeated; B14 `what_happens` gives opportunism ("how to twist this miracle into her own advantage"), not a grievance | **DISCRIMINATES** |
| T2-34 | Talia's social standing at the handover is exactly what it was at beat one — no character has acknowledged or granted her anything | **BREAKS** — B20 Edward acknowledges her; B24 some of the pack kneel; B26 she is relabelled by the state | **BREAKS** — B12 the pack kneels and whispers "she's chosen"; B15 "she's not wolfless after all" | **DISCRIMINATES** |
| T2-35 | The sacred thing relocates inside her by the handover — from a thing she may not touch to a thing she cannot get away from | **FOLLOWS** — B18 a heartbeat that is not hers; B23 the voice returns from within | **FOLLOWS** — B10 a heartbeat not hers; B14 the glow pulsing in her chest | **DOES NOT DISCRIMINATE** |
| T2-36 | Talia's power is proven and uncontrolled — the base receives someone dangerous who does not know how to be | **FOLLOWS** — B19, B23; B25 sparks jump from her skin and still cannot protect her | **FOLLOWS** — B11, B18 | **DOES NOT DISCRIMINATE** |
| T2-37 | The listener enters the base holding one question: the voice's identity and what it enables | **BREAKS** — B26's listener column: the question is "which version of her is true", chosen or witch — a public verdict | **BREAKS** — B19's listener column: "something larger has been set in motion that Edward cannot stop" | **DISCRIMINATES** |
| T2-38 | Talia does not ask the sacred thing for a mate — she asks about her own existence, or asks nothing | **FOLLOWS** — B14 asks about her own existence | **FOLLOWS** — she asks nothing; B8 she wonders if she has gone mad (the mate arrives unasked — scored at T2-10) | **DOES NOT DISCRIMINATE** |
| T2-39 | Talia's self-worth ends as belief begun, not achieved | **FOLLOWS** — B23 "she does not feel victorious; she feels lost in the question of what she is"; B26 between identities | **FOLLOWS** — B15 "a small, terrifying seed of identity — the crowd sees something she cannot yet claim" | **DOES NOT DISCRIMINATE** |
| T2-40 | Damon's own information stays thinner than a name — he holds a category, never a person | **FOLLOWS** — B22 a pulse and "She's awake"; no name, no place | **FOLLOWS** — B11 he stirs at "something calling him" (the vision's Alpha at B7 is unnamed) | **DOES NOT DISCRIMINATE** |

**T2 subtotal (40 rules):** DISCRIMINATES 16 · PARTLY 5 · DOES NOT DISCRIMINATE 18 · UNTESTED 1

---

## 2. FITP-T1 rules — tested against RCPI3381 (its B16-onward half) and RCPI2600

| # | Rule (FITP-T1) | RCPI3381 | RCPI2600 | Verdict |
|---|---|---|---|---|
| T1-1 | Damon has a Beta who sees the crack and is refused — "I said I'm fine" (all 7) | **BREAKS** — no Beta in any beat; Damon appears once, B11 | **BREAKS** — no Damon and no Beta in any of 22 beats | **DISCRIMINATES** |
| T1-2 | Marcy's power is derivative of Edward's and total — she strikes Talia in the face, with no consequence (all 7) | **BREAKS** — Marcy never touches Talia (B3 narrated past, B14 a look) | **BREAKS** — no Marcy in any of 22 beats | **DISCRIMINATES** |
| T1-3 | Talia is at the floor of the second hierarchy — a slave everyone ignores, protected by no one | **FOLLOWS** — B1–B2 stripped, drugged, made an example; B3 years of whippings | **FOLLOWS** — B19 fifteen years in the dungeon; B17 kept because she will serve him | **DOES NOT DISCRIMINATE** |
| T1-4 | The two invisibilities swap in one beat — Talia becomes visible to Marcy at the instant Damon looks at her | **BREAKS** — no such beat; Damon and Marcy never co-occur, and Damon never sees her in the room | **BREAKS** — neither party is on the board | **DISCRIMINATES** |
| T1-5 | The seer outranks Damon in knowledge, speaks first, gives the frame, refuses the name, and dissolves unreachable | **BREAKS** — no seer; the frame is delivered to Talia directly at B7 | **BREAKS** — no seer; the prophecy is held by Henry (B6, B15) | **DISCRIMINATES** |
| T1-6 | All three triangle legs run, in all seven scripts | **BREAKS** — (a) absent: no betrothal anywhere | **BREAKS** — no leg runs; no Damon, no Marcy | **DISCRIMINATES** |
| T1-7 | Leg (c) is the story's opening condition — nightly dreams in Damon before the other legs are live | **BREAKS** — B7 gives the vision to Talia at the point of death; B11 gives Damon a sleep-reflex only | **BREAKS** — absent entirely | **DISCRIMINATES** |
| T1-8 | Leg (c) is one-directional and silent — Talia carries no part of it; the ceiling is unexplained feeling, never information | **BREAKS** — B7 a summons addressed to her by title; B8 "she belongs to the fire and to him"; B14 feeling him in her veins | **N/A** — no bond exists in any beat | **DISCRIMINATES** *(1 loser tested)* |
| T1-9 | Leg (b) carries all the live force — how much Talia is hurt by Marcy is the only thing that can still change | **BREAKS** — the live force is Edward's (B16–B19); Marcy does nothing after B3 | **BREAKS** — no Marcy at all | **DISCRIMINATES** |
| T1-10 | Edward is a separate axis — no interest in Damon's attention, no knowledge of the hall scene, in all seven | **BREAKS** — B16 he unchains her to interrogate her about the day's event | **FOLLOWS** — B17 he acts on her usefulness alone; no bond exists for him to know of | **PARTLY** |
| T1-11 | Damon's knowledge arrives in two steps — the seer names her as his mate, the eye-lock identifies her — and stops short of her name | **BREAKS** — neither step exists; B11 is a reflex in sleep | **BREAKS** — no Damon | **DISCRIMINATES** |
| T1-12 | Talia knows nothing — not the dream, not the prophecy, not the search, not the bond | **BREAKS** — B7, B8, B14 | **N/A** — no bond exists (note: she does hold a *different* prophecy about herself, B19) | **DISCRIMINATES** *(1 loser tested)* |
| T1-13 | The listener holds the assembled chain — dream → prophecy → search → recognition → punishment — while every character holds one link | **BREAKS** — no chain; Talia holds more about the bond (B7, B8) than the listener holds about Damon (B11) | **BREAKS** — the prophecy's only holders are Henry (B6, B15) and Kimberly (B1), both dead by B16; no living character holds a link | **DISCRIMINATES** |
| T1-14 | Marcy acts on a glance and a symptom she will not name — never on the cause | **BREAKS** — B14 `what_happens` has her present at the miracle itself and planning from it | **N/A** — no Marcy | **DISCRIMINATES** *(1 loser tested)* |
| T1-15 | Talia's suffering is established as routine, not incidental — it pre-dates the Q1 | **FOLLOWS** — B3 years of whippings and beatings | **FOLLOWS** — B19 fifteen years in the dungeon | **DOES NOT DISCRIMINATE** |
| T1-16 | Marcy's harm is NEW — it begins inside the Q1, punishes the meeting, and is paired with an injunction to stay invisible | **BREAKS** — her only act is narrated past (B3); no blow, no injunction | **BREAKS** — no Marcy | **DISCRIMINATES** |
| T1-17 | Edward's harm is OLD — untriggered, routine, and never references Damon, Marcy, or the day's events | **BREAKS** — B16 and B19 both reference the day's event ("how a body turns to ash"; "something is unnaturally wrong with her") | **FOLLOWS** — B19 fifteen years of routine captivity, untriggered and referencing nothing (post-merge B20–B21 confirms the drill) | **PARTLY** |
| T1-18 | Damon applies no pressure to Talia — his surge is directed outward | **FOLLOWS** — B11 is his only beat; he applies nothing to her | **N/A** — no Damon | **DOES NOT DISCRIMINATE** *(1 loser tested)* |
| T1-19 | Escalation A — Damon's compulsion tightens across twelve steps, immunity → … → new capacity, in all seven | **BREAKS** — Damon holds one beat (B11); no steps run | **BREAKS** — no Damon | **DISCRIMINATES** |
| T1-20 | Escalation B — Talia's exposure rises, driven by A; every increase in Damon's proximity increases her danger | **BREAKS** — her exposure rises (B12, B13, B16–B19) but is driven by the transformation, not by Damon | **BREAKS** — no A to drive it; no rising present-tense exposure inside the Q1 | **DISCRIMINATES** |
| T1-21 | The eye-lock is the crossing point — the peak of A and the trigger of B in the same beat | **BREAKS** — no eye-lock beat exists | **BREAKS** — no eye-lock beat exists | **DISCRIMINATES** |
| T1-22 | Talia's relationship to her own worth is flat at entry and flat at exit — do not plan movement in it | **BREAKS** — B15 "a small, terrifying seed of identity"; B18 "Maybe the Moon Goddess is real" | **FOLLOWS** — B19 bitter self-erasure, flat ("she has come to believe it is all lies") | **PARTLY** |
| T1-23 | The Q1 does not end on the peak — all seven run past it into live harm to Talia | **FOLLOWS** — B19 cuts with Edward's violence live and unresolved | **BREAKS** — B19 cuts on a verdict, with no live harm; the beating (B20–B21) is on the base's side of the merge | **PARTLY** |
| T1-24 | Damon has seen her and reacted physically and done nothing else — no word spoken to her, no claim made | **BREAKS** — B7 he speaks to her: "Daughter of the Moon. Burn for me. As I burn for you." | **N/A** — no Damon | **DISCRIMINATES** *(1 loser tested)* |
| T1-25 | Damon crosses into the base alive, protective and uninformed — a man whose fury has no target yet | **FOLLOWS** — B11 he is alive, uninformed, holding only "something calling him" | **BREAKS** — absent from all 22 beats; nothing crosses | **PARTLY** |
| T1-26 | A prophecy exists, is unfinished and unshareable, and survives inside Damon across the merge | **BREAKS** — no prophecy; what exists (B7) is held by Talia | **BREAKS** — the prophecy exists (B6, B15) but both holders die (B12, B16); it crosses held by nobody alive | **DISCRIMINATES** |
| T1-27 | Marcy is publicly betrothed and publicly ignored, and has already escalated against Talia by the handover | **BREAKS** — no betrothal, no escalation | **BREAKS** — no Marcy | **DISCRIMINATES** |
| T1-28 | Do not let Damon intervene — in all seven he is turned away, frozen, or led out when the blow lands | **FOLLOWS** — B11 he is far away and asleep; he intervenes in nothing | **N/A** — no Damon | **DOES NOT DISCRIMINATE** *(1 loser tested)* |
| T1-29 | Do not let Talia resist, answer back, or appeal to anyone — she kneels, flinches, absorbs, complies | **BREAKS** — B18, B19 she answers Edward back twice | **FOLLOWS** — B17–B19 she resists no one; B19's verdict is narration to the listener, not defiance of a character | **PARTLY** |
| T1-30 | Do not put Damon and Alpha Edward in a scene together | **FOLLOWS** — they never share a beat | **N/A** — no Damon | **DOES NOT DISCRIMINATE** *(1 loser tested)* |

**T1 subtotal (30 rules):** DISCRIMINATES 19 · PARTLY 6 · DOES NOT DISCRIMINATE 5 · UNTESTED 0

---

## 3. FITP-V2 observations — tested against RCPI2600 only

**Standing caveat, carried from the source file:** `rel_FITP-V2.md` rests on ONE script (RCPI3295) and its own header states that nothing in it is a rule, a pattern, or a requirement. The rows below are therefore **observations tested**, not rules validated. A one-script baseline cannot make a "DISCRIMINATES" verdict mean what it means in §1 and §2.

| # | Observation (FITP-V2, n=1, provisional) | RCPI2600 | Verdict |
|---|---|---|---|
| V2-1 | The listener is handed the ending-shaped fact about Talia's own worth in beat one, before Talia is on stage | **BREAKS** — B1's claim is a character's ("Kimberly insists the child is special"); B2's narrator secret is a death, not Talia's worth; the prophecy arrives at B6 | **DISCRIMINATES** *(n=1)* |
| V2-2 | No antagonist is ever on stage — the only staged scene in the Q1 is a kind one | **BREAKS** — B10 the hunters close in, B16 they tear Henry apart, B17 Edward stands over the infant | **DISCRIMINATES** *(n=1)* |
| V2-3 | The Damon/Marcy/Talia triangle is not assembled; Damon is absent from every beat | **FOLLOWS** — no Damon and no Marcy in any of 22 beats | **DOES NOT DISCRIMINATE** |
| V2-4 | Not one character learns anything — every disclosure runs narrator → listener, and in-story knowledge is static | **BREAKS** — B5 Kimberly learns he is a wolf; B10 Henry learns the hunters are near; B17 Edward reads her usefulness; B19 Talia holds the prophecy | **DISCRIMINATES** *(n=1)* |
| V2-5 | The one warm relationship is left intact and simply not returned to — never destroyed | **BREAKS** — B12 Kimberly dies; B16 Henry is torn apart within the infant's hearing | **DISCRIMINATES** *(n=1)* |
| V2-6 | The pressure is disclosure, not events — nothing happens to Talia during the Q1 | **BREAKS** — B10 the escape, B12 the death, B16 the killing | **DISCRIMINATES** *(n=1)* |
| V2-7 | The listener/character gap stays open because no character can close it — Talia never learns what she is | **BREAKS** — B19 she closes it herself: "has come to believe it is all lies — she has no powers" | **DISCRIMINATES** *(n=1)* |
| V2-8 | The lowest-ranked beings are the source of relief, and she refuses rank over them | **BREAKS** — no such relationship exists; the only living relationship at the handover is Edward's ownership (B17) | **DISCRIMINATES** *(n=1)* |

**V2 subtotal (8 observations):** DISCRIMINATES 7 · PARTLY 0 · DOES NOT DISCRIMINATE 1 · UNTESTED 0

---

## 4. Summary

**78 rules tested.**

| Verdict | Count |
|---|---|
| **DISCRIMINATES** — every loser tested breaks it | **42** |
| **PARTLY** — some break it, some follow it | **11** |
| **DOES NOT DISCRIMINATE** — every loser tested follows it | **24** |
| **UNTESTED** — the beat tables cannot settle it | **1** |

By shape: T2 — 16 / 5 / 18 / 1 (40). T1 — 19 / 6 / 5 / 0 (30). V2 — 7 / 0 / 1 / 0 (8).

### What the DOES NOT DISCRIMINATE column is saying

**On FITP-T2 — the shape both RCPI3449 and RCPI3381 were actually aiming at — nearly half the rules (18 of 40) are followed by both losers.** These are build requirements, not failure explanations. They include the whole opening of T2's staircase: worthlessness stated and internalised (T2-23), the sacred contradiction arriving privately and unexplained (T2-24), the low point placed after the first hope (T2-28), the power firing involuntarily (T2-25), the power converted into a hazard rather than left neutral (T2-27), the revelation never explained by any character (T2-30), no ally acting (T2-31), Marcy surviving unexposed (T2-32), the sacred thing relocating inside her (T2-35), the power proven and uncontrolled (T2-36), Talia ending in belief-begun (T2-39), Damon holding a category and not a person (T2-40), and the triangle running only two legs (T2-6). A tool that scores an arc on any of these will pass both of these losers.

**Two adjacent rules split, and the split is the finding.** "Do not explain the revelation" (T2-30) is FOLLOWED by both losers — the "Witch" verdict and the Council label are supplied but the beat table's own listener column marks them as not the real answer. "Do not let anyone with power *know*" (T2-13) is BROKEN by both. The losers did not break the explanation rule; they broke the ledger rule. Only the second one carries the loss.

**The T2 discriminators cluster in exactly two places, not across the shape.** Knowledge and witness — T2-12, T2-13, T2-14, T2-34, T2-37 — and the rival — T2-7, T2-8, T2-9, T2-33. Every other T2 discriminator (T2-4, T2-17, T2-19, T2-20, T2-21, T2-22, T2-29) is a consequence of one decision both scripts made: staging the sacred event inside a public ceremonial execution instead of a private beating plus a private object.

**Most of the T1 "discriminators" are coarse.** 12 of the 19 (T1-1, 2, 4, 5, 6, 7, 9, 11, 16, 19, 21, 27) fire because the shape's required party is simply absent — RCPI2600 has no Damon and no Marcy in 22 beats, RCPI3381 has no Beta, no seer and no betrothal. These flag a mis-aimed arc, not a subtle fault, and they will fire on any script that is not built on this shape at all. The T1 rules that discriminate on *craft* rather than on presence are T1-8 (leg (c) two-directional), T1-13 (the chain the listener should hold), T1-20 (exposure not driven by the compulsion), T1-24 (Damon speaks to her), and T1-26 (the prophecy's holders die).

### Caveats to carry forward

1. **T2-9 is a 2-of-3 winner statement** (the object refuses the person with rank — cited in RCPI3963 and RCPI4013 only). It is kept because the rel file names it the shape's centre, but a rule one winner does not run cannot carry a loss on its own.
2. **Two further T2 statements were excluded as non-universal** and are therefore not rules of the shape: the sacred object leaving a physical artefact that later testifies (absent in RCPI4093), and the beating being prosecuted on the object's damage (ambient and uncharged in RCPI4093).
3. **The eight V2 rows are n=1 and provisional by their own source's instruction.** Seven read as DISCRIMINATES, and that count should not be added to the T1/T2 evidence as if it were of the same kind.
4. **T2-18 (Edward drunk) is UNTESTED, not passed** — neither beat table states his condition. RCPI3381 B17 has a whiskey bottle hurled, which is not the same claim.
5. **RCPI3381 B14's emotion column is misaligned in the source data** (it describes Talia). T2-33 and T1-14 rest on that beat's `what_happens` column only.
6. **RCPI2600's B20–B22 are post-merge.** T1-17 and T1-23 note where the merge line falls, because the Edward beating that would satisfy T1's handover in that script belongs to the base, not to the Q1.
