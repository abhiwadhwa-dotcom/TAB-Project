# TAB Beat Evaluator — Failure Signature Library

**Date:** 2026-08-04
**Status:** Phase 2 IN PROGRESS — 5B-3 clustering COMPLETE (26 clusters). Phase 3 writing NEXT. Cluster map: `beat_evaluator/data/phase2_cluster_map.json`
**Sources:** 30 ROF loser beat tables + 23 FITP loser beat tables + PS extractions
**Purpose:** Q1 arc failure pattern detector. The tool scans a writer's submitted beat plan against these patterns — beat-first, not template-first.

---

## TABLE OF CONTENTS

### ROF Failure Signatures (11 clusters, 30 scripts)
- **power_destroyed** — RCPI3567, 3544, 3409, 3487, 6295, 3454 (6 scripts) | Breaks at: Midpoint | ☐ to be written
- **altitude_collapse** — RCPI3621, 1865, 3543, 6163, 6239, 6786, 2130, 5985 (8 scripts) | Breaks at: Pre-merge | ☐ to be written
- **self_cancellation** — RCPI2201, 6891, 5988 (3 scripts) | Breaks at: Midpoint | ☐ to be written
- **damon_pov_lockout** — RCPI6372, 6373, 6087, 6630, 6608 (5 scripts) | Breaks at: Midpoint | ☐ to be written
- **structural_constraint_early** — RCPI1956, 3562 (2 scripts) | Breaks at: Midpoint | ☐ to be written
- **grief_accumulation** ⚠️ singleton — RCPI3324 (1 script) | Breaks at: Pre-merge | ☐ to be written
- **premature_warmth_resolution** ⚠️ singleton — RCPI1937 (1 script) | Breaks at: Pre-merge | ☐ to be written
- **power_test_failure** ⚠️ singleton — RCPI3223 (1 script) | Breaks at: Midpoint | ☐ to be written
- **avoidance_posture_lock** ⚠️ singleton — RCPI6783 (1 script) | Breaks at: Pre-merge | ☐ to be written
- **initiative_self_trap** ⚠️ singleton — RCPI6414 (1 script) | Breaks at: Pre-merge | ☐ to be written
- **antagonist_arc_dominance** ⚠️ singleton — RCPI6126 (1 script) | Breaks at: Pre-merge | ☐ to be written

### FITP Failure Signatures (15 clusters, 23 scripts)
- **altitude_collapse** — RCPI3449, 3381, 2600 (3 scripts) | Breaks at: Pre-merge | ☐ to be written
- **near_death_float** — RCPI3777, 3978 (2 scripts) | Breaks at: Midpoint | ☐ to be written
- **pure_victimhood_opening** — RCPI3496, 4042 (2 scripts) | Breaks at: Opening | ☐ to be written
- **altitude_collapse_grateful_retreat** — RCPI5345, 5363 (2 scripts) | Breaks at: Pre-merge | ☐ to be written
- **altitude_collapse_defeat_after_peak** — RCPI4982, 5443 (2 scripts) | Breaks at: Midpoint | ☐ to be written
- **thread_overload** — RCPI4643, 5605 (2 scripts) | Breaks at: Pre-merge | ☐ to be written
- **pure_victimhood_accumulated** — RCPI5311, 5782 (2 scripts) | Breaks at: Midpoint | ☐ to be written
- **power_destroyed** ⚠️ singleton — RCPI4027 (1 script) | Breaks at: Opening | ☐ to be written
- **self_cancellation** ⚠️ singleton — RCPI3259 (1 script) | Breaks at: Pre-merge | ☐ to be written
- **violence_saturation** ⚠️ singleton — RCPI2602 (1 script) | Breaks at: Midpoint | ☐ to be written
- **antagonist_pov_dominance** ⚠️ singleton — RCPI4162 (1 script) | Breaks at: Opening | ☐ to be written
- **flashback_altitude_collapse** ⚠️ singleton — RCPI4057 (1 script) | Breaks at: Opening | ☐ to be written
- **altitude_collapse_servant_montage** ⚠️ singleton — RCPI5650 (1 script) | Breaks at: Pre-merge | ☐ to be written
- **midpoint_antagonist_interruption** ⚠️ singleton — RCPI5344 (1 script) | Breaks at: Midpoint | ☐ to be written
- **PS_primary** ⚠️ singleton — RCPI5430 (1 script) | Breaks at: PS-primary (structural) | ☐ to be written

### Seeds — Wrong Arrival Types (from 5B-2 Merge Targets)
These proto-signatures were written as part of 5B-2 merge target analysis. Each will be expanded to full 5B-3 format depth by a writing agent using the actual loser beat tables and PS extractions for the scripts in each cluster.

- GRIEF FRAME (ROF Kitchen)
- SURVIVAL/DREAD FRAME (ROF Kitchen)
- PLAN/HOPE-CRUSH FRAME (ROF Kitchen)
- ALTITUDE COLLAPSE (ROF Towel + FITP Hospital — base-invariant; will merge into one entry with BASE SCOPE = Both)
- AVOIDANCE STATE (ROF Towel)
- PRE-FRAMED DISCOVERY (ROF Towel)
- PREMATURE AWARENESS (FITP Hospital)
- CLOSED LOOP (FITP Hospital)

---

## ROF FAILURE SIGNATURES

### ROF — power_destroyed

BEAT PATTERN SIGNATURE
A supernatural or emotional power signal — a mating bond, a wolf's soul, a prophecy-validating relationship — is established across beats 1-N as physically real, cosmically significant, and witnessed by the listener. The listener holds it as the story's active forward question: what will this power do, and who will it affect? Then, within the same Q1, a single beat or beat cluster visually and completely destroys that signal on screen — it does not fade, it does not slip away, it is watched being annihilated. Subsequent beats in the Q1 do not restore an equivalent active power signal; instead they continue into present-day servitude. The listener's dominant emotional register shifts from forward urgency to retrospective grief before the merge point is reached.

BASE SCOPE
ROF (5 scripts: RCPI3567, RCPI3544, RCPI3409, RCPI3487, RCPI6295) and extended_rof (1 script: RCPI3454). The abstract beat pattern is base-invariant. The merge failure mode differs: for ROF, the listener arrives at the kitchen/towel threshold carrying grief for something already destroyed and cannot produce urgency toward what is about to happen; for extended_rof, the listener arrives in desolation from watching the miracle be undone, which undercuts the longer base arc's opening beats.

SEVERITY RANGE
CPI range across this cluster: $7.23 (RCPI3409) to $11.56 (RCPI6295), with four of six scripts clustering between $8–$10. This is medium damage — expensive CPIs but not catastrophic; the arc structure is worth surgical fixing rather than abandonment. Notably, RCPI6295 at $11.56 carries the cluster's worst CPI despite its power signal (the silver shimmer, the dreams) surviving the destruction — suggesting that destroying the human anchor of a prophecy may be as damaging as destroying the power signal directly.

FIX SCOPE
Arc-level — the Q1 opening section is built around destruction of the power signal (bond severance, wolf extraction ritual, or protector murder); no single beat adjustment resolves the failure — the entire opening section must be reoriented so the power signal survives into the merge rather than arriving as a record of what was eliminated.

WHAT THIS FAILURE IS
This cluster contains three structural variants of the same root failure. Sub-group A (RCPI3567, RCPI3544, RCPI3409): the entire Q1 Opening is a past-life bond-severance scene; the silver-thread snap is the arc's emotional peak. Sub-group B (RCPI3487, RCPI3454): the Q1 opens in present-day or near-past origin story; a power signal (wolf manifesting, wolf spirit) is established then physically taken in a ritual. Sub-group C (RCPI6295): a human protector who validated Talia's power is murdered; the power signal itself survives but its only anchor is gone. All three variants produce the same merge failure: the listener arrives in retrospective grief rather than forward urgency.

The writer creates a high-drama spectacle in Q1 — a past-life bond ceremony, a wolf-spirit extraction ritual, a murdered protector — and the spectacle is genuinely effective at producing listener emotion. The problem is the emotional direction: spectacle of destruction produces grief, not urgency. The listener watches something real be eliminated and carries the grief of that loss into the merge. When the writer then returns to present-day servitude and approaches the base, the listener is in the wrong temporal orientation: they are looking backward at what was destroyed rather than forward at what is about to be discovered. The base's first dramatic beat — the kitchen slap, Talia finding Marcy with Damon — requires a listener leaning toward revelation, holding a loaded question that the base is about to answer. Instead, the listener arrives holding a closed question (the power is gone, we saw it die) and asks a different, harder question: can something destroyed ever be reclaimed? The base cannot answer that question — it was designed to discharge a forward question, not to rehabilitate a backward one.

PS CONTRIBUTION
Scripts in this cluster use two PS structures. Sub-group A (RCPI3567, RCPI3544, RCPI3409) use cosmic love story PSs that explicitly narrate the destruction before the Q1 begins — "five hundred years ago, starcrossed lovers, their bond severed by the Council." The PS tells the listener about the destruction; the Q1 then shows it again in full visceral detail. The double exposure (heard then witnessed) over-saturates the listener with loss before any present-day arc begins. Sub-group B and C scripts (RCPI3487, RCPI6295, RCPI3454) use urgency-forward PSs that do not set up destruction — "no wolf, no life, no love, but the Alpha can unlock it all," or "the girl who survived the lions." These PSs establish a forward-lean contract the Q1 then breaks by spending its emotional peak on destruction sequences. RCPI3454 has the strongest PS of the cluster (clean survival-and-destiny frame), but the Q1's wolf-ripping at beats 22-24 directly undercuts what the PS spent its final move promising.

EARLY WARNING SIGNAL
The Q1 opens in a non-present-day scene — a past-life ceremony, an origin story, a childhood flashback — before any present-day character state is established. When a Q1 opens in the past, the emotional weight of what happened in that past scene determines what the listener carries into the present-day arc; if the past scene peaks at destruction, the listener arrives in the present in grief, not anticipation. The power signal is established through an external, physically visible mechanism (silver threads, a glowing dress, a wolf manifesting in light) rather than through Talia's interior state — external power signals can be destroyed on screen in ways that interior ones cannot. Within the first five beats of the destruction sequence, the listener's beat-by-beat annotations shift from "curiosity," "anticipation," or "forward pull" to "dread," "horror," or "devastation" — this shift is the clearest early signal that the arc is producing grief rather than urgency. Any destruction beat that receives more narrative space than the establishment beat is generating more emotional weight on the loss than on the promise, and will tip the listener's dominant register accordingly.

WHERE IT BREAKS

Arc stage: Opening (sub-group A) or Midpoint (sub-groups B and C).
Beat type / position: The destruction beat — the silver thread snap, the oracle wolf-extraction ritual, the protector's murder, the sorcerer wolf-ripping. In all cases, a single beat or cluster that eliminates the power signal established in the preceding beats.

What the beat is doing: The writer intends this as a high-stakes setback — the thing standing between Talia and her destiny is named and the cost of its theft made visceral. The assumption is that loss creates urgency: the bigger the thing taken, the more urgently the listener wants it back. But loss and urgency are not the same emotional state. Loss produces grief, which is retrospective. Urgency is prospective. A listener in grief-dominant state cannot produce urgency on demand when the base begins, regardless of how charged the base's first beat is.

Character state impact: Talia enters the destruction beat in whatever state the preceding arc gave her — defiant dignity in chains (RCPI3567), transparent hope in a prayer (RCPI3409), stunned wonder after the lion-pit miracle (RCPI3454). The destruction beat converts that state to erasure: she is unmade from whatever identity the arc gave her. What makes this unrecoverable is that the Q1 continues into present-day servitude, where Talia has no memory of what was taken. She arrives at the merge in compliance or routine — not because she is broken, but because the character who was broken is a past-life Talia or an infant or a girl years before the present. The present-day Talia approaching the base errand is not carrying any forward-lean internal state because the state that would generate that lean was destroyed before the present-day arc began.

Listener state impact: The listener enters the destruction beat holding the power signal as real and active — they watched it established, they held it as the story's primary forward question. The destruction beat forecloses that question: it did not become unclear, it was answered in the worst possible way. For sub-group A, this happens via the silver thread snap — "gut-punch horror; the screams make the listener feel the severing as if it is happening to them." For sub-group C (RCPI6295), it happens via Jacob's murder — "grief and a cold, settling fury — Jacob is gone; the listener needs someone to pay for this." In both cases, the listener's forward-lean collapses because the thing being tracked is gone. The subsequent beats offer recovery attempts (golden eyes stirring, Damon's wolf searching, silver shimmer under skin) but these are whispers against the scream of what the listener just watched die. The listener cannot convert from grief to urgency in 3-4 beats; the recovery window required is longer than any Q1 can sustain without losing the present-day arc entirely.

CHARACTER STATE CHAIN

Before break: Talia is in a state of active identity with direction — not passive suffering but a character who is positioned toward something. Sub-group A: "heads are lowered but spirits unbroken" (RCPI3544) — she is in defiant dignity, holding the certainty of the bond's reality against the physical powerlessness of chains. Sub-group B: she has just watched her wolf rise for the first time in a life defined by its absence, standing in the aftermath of a miracle she did not expect to survive to see. Sub-group C: she is receiving the first genuine recognition of her worth from the only authority figure who has ever looked at her directly — Jacob's "trembling hands" registering something he "couldn't fully explain." In all three cases, the character is in a state that has an internal direction: she is leaning toward something that the break beat is about to remove.

At the break: The destruction converts her active state to one of two things: erasure (bond severed, memories gone, she and Damon both collapse as the thing that made her who she was is deleted) or violation without recourse (wolf ripped from infant's body by Oracles, or protector murdered in front of her while she is held and forced to watch). In either case, the character cannot un-know what was just done — the loss is permanent and confirmed, not merely threatened. For sub-group A, the character's identity is erased at the break point; the present-day Talia has no memory of the loss. For sub-groups B and C, the character carries the loss consciously — Talia in the dungeon (RCPI6295), Talia enduring years of slavery with hollow faith (RCPI3454), or Talia living as wolfless from infancy onward (RCPI3487).

Compounding: For sub-group A, compounding happens through a century or more of degradation that the character doesn't know is degradation — she has no reference point for what she lost. For sub-groups B and C, compounding is the years of daily abuse that follow the destruction. In both cases, the Q1's remaining beats add weight to the loss rather than building toward forward lean; each additional degradation beat compounds the listener's grief without redirecting it. The character's dominant state approaching the merge is compliance, routine, and hollow endurance — states that cannot generate recognition-urgency when the base begins.

At merge: Talia approaches the base errand (kitchen delivery, towel errand) in one of two postures: fear-compliance (she was ordered to go, she will be punished if she doesn't — RCPI3487, RCPI6295, RCPI3454) or unaware routine (she has no consciousness of Damon's significance, the errand is simply the next task — RCPI3567/3544/3409). What is absent in both cases is PULL. A character who arrives at the base errand feeling a pull toward the person she's about to encounter — even an unnamed, uncomprehended pull — gives the base moment a foundation to build from. A character arriving in compliance or routine gives the base only the event itself, which must generate all the urgency alone.

LISTENER STATE CHAIN

Before break: The listener holds the power signal as real and active. For sub-group A: they are watching a past-life ceremony through the frame the PS established — "this bond was cosmic, divine, eternal." They believe the silver threads are real because the PS told them they were real and the Q1 showed them forming. For sub-groups B and C: they are watching an origin story and a specific power signal (the wolf rising, the prophecy being given, the dress glowing) and holding it as the story's central forward question.

At the break: The destruction event closes that forward question in the worst possible way. "With a sound like breaking bone and thunder, the thread snapped. Talia screams 'No!' — Damon roars her name. Both collapse motionless. Their mating bond, their memories, their love — gone." (RCPI3567/3544/3409) — the listener feels the snap as a physical event. "Edward's sword comes down. The courtyard stones drink Jacob's blood in silence." (RCPI6295) — the listener's grief is replaced by cold fury with no outlet. "Talia's wolf is ripped from her soul with a final howl; she screams in grief and hollow agony as Edward laughs." (RCPI3454) — the listener's cathartic awe from beats 18-19 is inverted. In all cases, the break beat produces a listener state that is closed and retrospective — the thing being held is no longer possible, and the listener is recalibrating to that fact rather than leaning forward.

Compounding: The beats that follow the break are degradation and survival beats — daily humiliation, years of servitude, hollow endurance. Each one confirms the loss rather than redirecting toward a new question. For sub-group A, the "golden eyes stirring" beats (RCPI3567, beat 24; RCPI3544, beat 18) are the most effective recovery attempts, but they arrive after 5-10 grief-dominant beats and land as whispers: "a faint echo, a thread of memory she couldn't name." The listener receives these as bittersweet rather than urgent. The attempt to redirect is real but insufficient.

At merge: The listener arrives holding grief for the destroyed signal (dominant), thin hope from a recovery beat (whisper-level), and whatever urgency the approaching-Damon beats generated (limited, because Talia herself is not in pull-state). They know the base moment is coming and they want the reunion — but they are watching it from a grief-forward position that orients them backward ("can this destroyed thing be reclaimed?") rather than forward ("what is she about to discover?"). The kitchen slap or the towel-room entry arrives to a listener who is emotionally available for the event but not leaning into it. The difference between a listener leaning forward and a listener standing back is the difference between the base working as designed and the base working at half power.

RECOVERY WINDOW
The arc is recoverable within the Q1 if a strong, specific forward-lean beat appears within 3-4 beats of the destruction and is strong enough to reorient the listener's dominant register. The recovery beat must do something the existing scripts' recovery attempts do not: install a NEW active question rather than merely referencing the destroyed signal's ghost. "A faint echo, a thread of memory she couldn't name" (RCPI3567, beat 24) references the destroyed bond but does not open a new question — it is retrospective comfort, not prospective urgency. A functional recovery would need to land something like "something is pulling her toward the main hall and she cannot name it — not memories, something alive and present" — a forward question with its own direction independent of the destroyed signal. Scripts that land this recovery beat before the final 3-4 Pre-merge beats have a chance at functional merge arrival; all six scripts in this cluster miss that window.

WHY THIS STATE FAILS AT MERGE
The ROF base's kitchen/towel entry moment is designed to discharge a loaded forward question: the listener should arrive holding something specific that the base moment answers or detonates. The kitchen slap (Marcy striking Talia in front of the kitchen that Damon has just entered) is designed to land as the first beat of a cosmic collision — it requires the listener to feel the collision's charge, not just observe its event. That charge comes from what the listener was holding before the door opened. A listener holding active urgency (what is she about to find?) or active irony (she doesn't know who that man is, but I do) feels the base's first beat as arrival. A listener holding retrospective grief (that bond was destroyed 100 years ago, can it come back?) receives the same beat as one more event in a long chain. The base cannot distinguish between these two listener states — it delivers the same beats either way — but the emotional experience they produce is entirely different. Arrival delivers the base's designed effect; continuation delivers a diluted version of it where the listener is present but not leaning in.

SCRIPTS + EVIDENCE

RCPI3567 ($8.98): Beat 14 establishes the power signal as physically visible — "Silver threads of light emerge from both Damon's and Talia's chests, twisting in the air toward each other — 'like lovers reaching out…desperate, unwilling to part.'" The listener holds the bond as alive, resistant, and real. Beat 15 destroys it on screen: "'With a sound like breaking bone and thunder,' the thread snapped. Talia screams 'No!' — Damon roars her name." Beat 16 confirms the erasure: "Both Damon and Talia collapse, motionless. Their mating bond, their memories, their love — gone." The power the listener was holding as an active forward question is closed definitively. The recovery attempt at beat 24 ("a faint echo, a thread of memory she couldn't name. A pair of golden eyes haunting her dreams") arrives after 8 beats of grief and degradation and registers as whisper-level nostalgia rather than urgency.

RCPI3409 ($7.23): Near-identical to RCPI3567 in structure. The break beat's listener annotation is maximally precise about the failure mechanism: "gut-punch; the listener absorbs the rupture viscerally, as if something inside them also snapped." The listener is not watching an event from a distance — they absorb the destruction in their own body. The Q1 then continues with present-day servitude beats (daily humiliation, Damon at Stormfang Court, Marcy gloating) for 12 more beats before the Pre-merge. By the time Talia freezes in the kitchen at beat 24, the listener has been in retrospective grief for 12 beats — the recovery window has closed.

RCPI6295 ($11.56): Power established through a different mechanism — Alpha Jacob's recognition. Beat 6: "the fabric glows faintly with silver light, pulsing as if alive and 'recognizing' her." Beat 7: Jacob prophesies directly — "there is something hidden in you, girl... you are going to blossom into a very powerful luna." The listener holds Jacob as the human anchor of the prophecy — the only person who has ever seen Talia truly. Break at beat 14: "Edward's sword comes down. The courtyard stones drink Jacob's blood in silence." The listener's state: "grief and a cold, settling fury — Jacob is gone; the listener needs someone to pay for this." The power signal (silver shimmer, beat 17) survives the break — but its human anchor is gone. The listener arrives at the Pre-merge errand holding grief for Jacob and cold fury at Marcy, not urgency toward Damon.

RCPI3487 ($8.95): The most distinctive sub-group B evidence — the wolf spirit is not destroyed but captured. Beat 9: "The oracles perform a ritual the next night that physically tears Talia's wolf spirit from her tiny body, sucking it into a glowing orb as she floats and screams above the altar." Beat 10: "Edward takes the orb with cold satisfaction, vowing to keep it always and claim the wolf spirit's power for himself when the time is right." The distinction matters: the listener does not hold "the power is gone" but "the power is held hostage by the man who controls Talia's life." This produces a specific form of dread — the forward question is not "can the destroyed thing be reclaimed?" but "will he use her own wolf against her?" — which is still not the urgency the base requires (what is she about to discover?) but is a different emotional texture. The listener arrives at merge holding dread-of-capture rather than grief-of-destruction. Both states fail the base for the same structural reason: they orient backward toward the power that was taken, not forward toward the person she is about to encounter.

RCPI3454 ($10.11): This script shows the recovery window's failure most clearly. The PS establishes survival-and-destiny frame ("the girl who survived the lions"). Beats 18-19 deliver the promised miracle: "Moonlight floods the pit; Talia's wolf — the one she thought was dead — rises from her chest, silver and magnificent, and stands between her and the lions. The WereLions bow." The listener's state: "cathartic release — the payoff of faith, the underdog moment the listener needed." Then beats 22-24 undo it: Edward orders the silencing ritual; "Talia's wolf is ripped from her soul with a final howl; she screams in grief and hollow agony as Edward laughs." The listener's state: "The cruelest reversal — the miracle is gone and the listener is left in desolation alongside her." The PS's survival promise was real, and the Q1 delivered on it — then took it away inside the same Q1. The listener arrives at the Goddess-promise close (beat 28) holding desolation, not urgency.

RCPI3191 ($8.97, medium confidence: $152 spend): Sub-group A. Structurally near-identical to RCPI3567 and RCPI3409 — the past-life bond destruction scene dominates the opening 13 beats, with the silver-thread severance and the cold declaration ("'It is done.'") at the same narrative position. The distinguishing feature is a more developed recovery mechanism: the scar ("her fingers brush a scar near her collarbone 'where something once powerful had lived and died'" — beat 22), the cosmic stirring as Damon approaches ("the skies darken 'not with storm but with memory'; a strange stillness sweeps through the air 'like a current pulling threads back into place'" — beat 24), and the kitchen freeze ("'something inside her…something long buried…was waking up. A pulse. A whisper. A name without sound.'" — beat 25). Despite this more visceral recovery, the failure mechanism holds: opening 13 beats spend so completely inside the destruction that even the kitchen-freeze awakening cannot redirect the listener from grief-orientation into urgency-orientation within the remaining present-day beats. The listener arrives at the merge holding both backward grief (the bond that was taken) and cosmic prophecy-anticipation (the prophecy that will restore it) — a divided state that dilutes the recognition beat's full force.

STRUCTURAL FIX
For sub-group A (past-life bond destruction as your opening): Move the bond-severance scene out of the opening entirely. Your opening section should not start in the past. It should start with Talia already in the present, already living the consequence of a destruction she cannot remember. One or two lines of narration establish what happened — "a century ago, an Oracle severed the most sacred bond the wolf realm had ever known, and the girl who held half of it was reborn without her memories" — and then the present-day story begins. The scripts that perform well with this story idea spend their opening section on Talia in the present: the scar she touches without knowing why, the golden-eyed face that surfaces in her dreams, the pull she cannot name as she walks toward the kitchen. The opening section's emotional peak should be a moment where Talia reaches toward something — her prayer, her approach to the errand, a pull she cannot explain — not a moment where something is taken from her. Leave the listener asking "what is she about to discover?" not "will she ever get back what was destroyed?"

For sub-group B (wolf-spirit taken in an origin-story ritual): The problem is that you build to a power manifestation — the wolf rising, the miracle arriving — and then undo it in the same section. If the wolf appears in your opening section, do not show it being taken. End the opening section on the wolf rising and leave the taking as backstory or as something the listener learns in the body of the script. The listener should arrive at your first big story moment still holding the question "what happened to her wolf?" — not already knowing the answer because you showed them. Alternatively, open in the present with Talia already wolfless, establish the fact of the wolf's absence as weight, and let the ritual backstory surface through the PS or through a one-line narration rather than as a witnessed scene.

For sub-group C (the protector-anchor killed): Do not spend your opening section on the murder sequence. The murder's emotional power is real — but it closes the listener's question (who validates her?) the moment it happens. Instead: establish Jacob's recognition as a living fact in Talia's present-day consciousness (she remembers the trembling hands, the dress that glowed, the prophecy she has been holding in silence for years) and let his death arrive as backstory weight rather than as a witnessed event. The listener should arrive at your first big story moment holding Jacob's prophecy as an active, unresolved promise — not grief at his death as a closed event.

TEMPLATE NOTE
Applies to sub-groups A (RCPI3567/3544/3409) only. Sub-groups B and C (wolf-captured and protector-killed openings) do not correspond to any established winning arc — writers working in those sub-groups should use the STRUCTURAL FIX section above as their complete guide.

Sub-group A writers are attempting the right story: Talia and Damon were bonded in a past life, the bond was destroyed by an outside force, and now in the present they are being drawn back toward each other without understanding why. That is the correct premise. The problem is where the script starts.

**What the winning version of this story does:** It opens in the present, after the destruction has already happened. Talia is already living with the consequence — a scar she cannot explain, fragments of a golden-eyed face in her dreams, a pull toward something she cannot name. The past-life destruction is delivered in one or two lines of narration before the present-day story begins: "A century ago, a bond was severed — and the girl who carried half of it was reborn without her memories." That is all it needs. The listener receives the weight of the loss without watching it happen. Then the present-day errand begins, and the listener is leaning forward — carrying a mystery they need resolved, asking what happens when she reaches him.

**What your script does instead:** It opens in the past, at the moment the bond breaks. We watch the threads snap. We hear the scream. We feel the collapse. By the time Talia's present-day life begins, the listener has already witnessed the loss in full. They are not leaning forward asking "what happens next?" — they are carrying grief for something already gone, watching the present through a backward lens, asking "will she ever get back what was taken?" That emotional position is harder to hold through to an install. The listener has already had the emotional moment the script was building toward. What follows feels like aftermath.

**The specific change:** Do not open in the past-life destruction scene. Keep the past-life story — it matters — but compress it to one or two lines of narration that establish the backstory before the present-day arc starts. Then open your script in Talia's present-day life, with her already carrying the consequences she cannot explain. Let the scar speak. Let the dreams surface. Let the unnamed pull toward the Alpha arrive as something she does not understand. The destruction's full weight lands harder when the listener carries it as an unresolved mystery — not as a scene they already watched.

RELATED FAILURES
altitude_collapse — similar in that both involve a peak followed by collapse, but altitude_collapse's peak is intact (the high drama of the inciting scene) and the failure is the gradual descent through subsequent beats before the merge. power_destroyed's failure is an acute destruction event rather than gradual loss of altitude. If both patterns are present — power destroyed, then further altitude lost through degradation beats — power_destroyed is the root cause and altitude_collapse is the downstream effect.
grief_accumulation — power_destroyed typically produces a single acute grief event at the break point; grief_accumulation produces sustained, distributed grief across many beats without any single break point. They can co-occur when the destruction is followed by a long degradation sequence (as in all 6 scripts here), but the primary diagnostic question is: is there a single beat where the listener's forward lean definitively collapses? If yes, power_destroyed. If the collapse is gradual, grief_accumulation.

---

### ROF — altitude_collapse

BEAT PATTERN SIGNATURE
The Q1 arc builds to a genuine dramatic peak — a supernatural vindication, a mate bond recognition, a Moon Goddess promise, or a high-stakes confrontation — and then continues through multiple beats before reaching the merge. The beats that follow the peak are lower in emotional stakes than the peak itself: servant routine resuming as if the miracle didn't change anything, backstory and exposition filling in history the listener doesn't urgently need, additional suffering sequences, or a POV shift to Damon's side of the story. The listener's urgency — real and active at the peak — erodes beat by beat during this descent. They arrive at the merge still emotionally invested but in aching patience rather than activated anticipation.

BASE SCOPE
ROF (all 8 scripts in this cluster). The cluster map flags this pattern as possibly base-invariant — a Q1 that peaks and then descends before the merge may produce the same failure in other bases. All confirmed instances are currently ROF.

SEVERITY RANGE
CPI range across this cluster: $7.25 (RCPI6163) to $10.38 (RCPI2130), with most scripts clustering in the $8.96–$9.95 range. Medium damage — the scripts are reaching a genuine peak, which means the story concept and the opening stakes are sound. The failure is structural timing rather than concept failure, making it worth fixing rather than abandoning.

FIX SCOPE
Arc-level — the Q1 reaches a genuine peak then continues through one or more descending stage sections; the fix requires structural surgery to end the Q1 at or immediately after the peak, not beat-level adjustments to the descent.

WHAT THIS FAILURE IS
This is not a failure of the peak. Every script in this cluster has a genuine high-stakes moment — a WereLion bowing in silence, a mate bond snapping "violent and cosmic" across a lakeside, a Moon Goddess naming Talia as divine blood, a rogue wolf backing down at a black wolf's roar. The peak works. The listener feels it. The failure is what happens after.

Every script keeps going after the peak. The Q1 continues through one or more of: life returning to servant routine as though the miracle changed nothing; backstory and exposition that fill in history the writer feels the listener needs; additional suffering sequences that add weight without redirecting urgency; POV shifts to Damon's history or search. By the time the listener arrives at the merge, the peak is behind them — not ahead of them — and the urgency it generated has been spent.

Two variants appear across the 8 scripts. In the first (RCPI3621, RCPI6239, RCPI1865), the peak resolves and life simply continues — Talia returns to scrubbing floors, she's sent back to work from the hospital, she wakes from the blood bond ceremony with no memories and resumes servant duties. The signal to the listener: the miracle happened but it didn't change anything yet. In the second (RCPI6786, RCPI3543, RCPI5985, RCPI6163, RCPI2130), the space between peak and merge is filled with information — Damon's origin story across 17 beats before Red Moon, the portrait traveling north while Talia is beaten for contaminating it, 8 beats of Moon Goddess backstory following the lion pit peak. Both variants produce the same result: the listener's peak-state urgency has drained before the merge arrives. They are patient, not urgent, when the collision begins.

One additional finding from the PS data: several scripts in this cluster have PSs that correctly identify where the story's tension lives — RCPI6163's PS identifies the portrait-as-dramatic-irony in four clean moves and exits with "fate has other plans"; RCPI6239's PS opens at the towel delivery scene (the merge itself) and frames it as the central mystery. These PSs have found the right hook. The Q1 then spends too many beats arriving at the moment the PS already promised. When the PS has correctly diagnosed the story's energy and the Q1 buries it under a long descent, the gap between what the PS promises and what the Q1 delivers is what the listener feels.

PS CONTRIBUTION
The PS amplifies the failure for the first variant (life-goes-on descent). When the PS opens at the dramatic peak — RCPI3621's PS opens with "They called it the Lion's Den. I call it my execution" and builds to "He thought this pit would be my grave. He didn't know it would awaken my true power" — the listener enters the Q1 expecting the vindication the PS promised. The Q1 delivers it (the WereLions bow, Edward's face drains). Then life returns to normal. The PS promised transformation; the Q1 delivered the vindication and then walked it back. RCPI6786's PS is entirely Damon's POV (his rejected mate bond, his years of searching), which primes the listener to track Damon's urgency — but the Q1 then shows 17 beats of Damon's history before arriving at Red Moon, which is the correct direction but takes so long that the PS's urgency cannot survive the journey intact.

EARLY WARNING SIGNAL
After the Q1's highest-stakes beat, count the beats remaining before the merge. If the count is more than three, altitude collapse is the likely outcome. More specifically: if the beat immediately following the peak shows Talia returning to a servant task, receiving an exposition beat, or the POV cutting to Damon's past, the collapse has begun. Within two to three beats of the peak, the listener's LS annotations will shift from urgency-type states ("breathless," "leaning forward," "electric") to patience-type states ("aching," "waiting," "deflated"). That shift is the clearest early signal.

WHERE IT BREAKS

Arc stage: Pre-merge. The break is not a single event — it is a gradual erosion across the beats between the peak and the merge.
Beat type / position: The first beat after the peak that drops to a lower emotional register than the peak itself. This beat begins the descent. From this point forward, each additional beat at a lower register further reduces the listener's urgency.

What the beat is doing: The writer is either (a) allowing the story to breathe after the peak, feeling that the high-stakes moment needs resolution before the merge, or (b) filling in context and history they believe the listener needs before the collision makes sense. Both instincts are reasonable. The problem is that both assume the listener can hold urgency in pause. They cannot — urgency is a live state that drains if not sustained by the story's beats. Every beat spent in "life goes on" or "here is some context" is a beat where urgency drains.

Character state impact: Talia arrives at the merge in whatever state the post-peak beats establish. In the first variant, this is resigned compliance — she is doing what she was ordered to do, no pull, no premonition. In the second variant, this is exhausted endurance — she has survived an additional sequence of suffering or exposition and is carrying its weight rather than the peak's urgency. What's absent in both cases: any internal state that is actively oriented toward the person she is about to encounter. The pull that would make the collision feel inevitable rather than coincidental.

Listener state impact: At the peak, the listener is leaning forward with urgency. What happens next depends on what the script gives them. If the script immediately transitions to the merge, the listener carries the peak's urgency directly into the collision — the kitchen slap or the towel-room eye-lock arrives while they are still inside the peak's momentum. If the script drops to a lower register, the listener processes the peak as a completed event. They become observers of an interesting story rather than participants in an urgent one. By the time the merge arrives, they want it but they are waiting for it rather than leaning into it.

CHARACTER STATE CHAIN

Before break: Talia is at her highest-activation state in the Q1 arc. Defiant in the lion pit as the WereLions bow and Edward's face drains. Gasping at the lakeside while the mate bond fires "violent, cosmic." Kneeling in the Moon Goddess temple in "naked desperation" while a sliver of moonlight pierces the storm. Watching the mate bond perform its blood ceremony with "solemn awe combined with dread." Each script has a different specific peak, but all are variations of the same character state: maximum vulnerability combined with maximum forward-lean, the character at the edge of something enormous that is about to change her.

At break: The peak resolves and the Q1 continues. In Variant A: "Life returns to outwardly 'normal'; Talia goes back to her enslaved existence in the pack" (RCPI3621, beat 9). "Talia returns to the kitchen, scrubbing floors, invisible again — the miracle forgotten by everyone but her" (RCPI1865). "Talia is still aching with healing wounds; she is ordered back to work immediately" (RCPI6239, beat 16). The character at her most activated is immediately returned to her least activated state. In Variant B: the character continues through additional beats — Moon Goddess dream, backstory of Edward's cruelty, POV cut to Damon, the painting traveling north — each of which has its own character state and none of which sustains the peak's activation level.

Compounding: Each beat between the peak and the merge is a beat where the activated state from the peak partially dissipates. Talia in servant-mode is in a structurally different character state from Talia-who-just-survived-the-lion-pit. The listener cannot hold the lion-pit character state while watching the servant-mode character state — they recalibrate to match what they are watching. By the time the merge beats arrive, Talia is in resignation or routine, and that is the state the listener carries into the collision.

At merge: Talia approaches the base errand in resigned compliance or fearful routine. "Anna threatens Talia with violence and forces her to deliver towels to Damon's room" (RCPI2130). "The Omegas force Talia to carry towels to Alpha Damon's forbidden quarters in the middle of the night" (RCPI2130, beat 19). "Half-asleep in the attic, Talia is woken by Marcy and two pack guards — 'Get up. Now.'" (RCPI2130). The pull that would give the merge its charge is absent. She is going because she was ordered. The collision is about to happen, but the character arriving at it is not leaning into it.

LISTENER STATE CHAIN

Before break: At maximum engagement. The emotional register varies by script — awe and wonder at the WereLions bowing (RCPI3621: "shock and wonder — the impossible has just happened"), electric tension at the mate bond firing across the lakeside (RCPI1865: "violent, cosmic — the universe just paired them"), breathless empathy at the temple prayer ("the listener wants to answer the prayer themselves"), building anticipation as Damon's wolf detects Talia's scent across hundreds of miles. All are variations of the same listener state: fully leaned in, tracking an active question with urgency.

At break: The peak resolves. What the listener does with their urgency depends on what the script gives them next. If the next beat is the merge approach, the urgency carries forward intact. If the next beat is servant routine resuming, the listener processes the peak as complete — the miracle happened, the mate bond snapped, the goddess promised — and recalibrates to the current scene's lower stakes. "Deflated aching — the supernatural peak is over and the listener is back in the mundane suffering that opened the arc, holding fading wonder rather than urgent anticipation" (RCPI1865 cluster evidence).

Compounding: Beat by beat, the listener adjusts their emotional register to match what they are watching. A servant-routine beat produces a "watching-someone-suffer" listener state. A backstory-exposition beat produces a "absorbing context" listener state. A Damon-POV beat produces an "interested in Damon's history" listener state. None of these is the activated-urgency state the peak produced. The listener doesn't forget the peak — they hold it as meaningful — but they cannot sustain its urgency across a long descent. "Tired resignation alongside suspended grief — time has passed and the urgency of the recognition moment has been buried under years of continued servitude" (RCPI6786 cluster evidence). "Ache of deep unfairness — she has power that keeps her alive but cannot liberate her; the Moon Goddess protects her while the world continues to punish her" (RCPI3621, beat 9).

At merge: The listener arrives in aching patience — emotionally invested, wanting the collision, but waiting for it rather than inside it. They know what is coming (the PS has told them, or they can feel the story building toward it). They are ready for it. But "ready and waiting" is not the same emotional state as "inside the peak's momentum." The base's first beat — the kitchen slap, the eye-lock across the towel room — requires a listener who is still inside something, not one who has been waiting for something. When waiting becomes the dominant state, the collision lands as arrival rather than as ignition.

RECOVERY WINDOW
Recoverable within the Q1 if the distance between the peak and the merge is reduced to three beats or fewer. Three beats is the outer edge of what the listener's urgency can bridge; one or two is better. The specific cuts will differ by script, but the principle is the same: after the peak beat, the next beat should create the conditions for the merge (the commotion in the hallway, the order to carry towels, the Alpha's name rippling through the pack), and the beat after that should be the merge itself. Do not allow life to return to servant routine as an intermediate state. Do not fill the gap with exposition or backstory. The peak's urgency is the fuel for the merge's ignition — it runs out if it is not used immediately.

WHY THIS STATE FAILS AT MERGE
The ROF base's kitchen or towel-room entry moment is designed to discharge a loaded forward question: the listener should arrive holding something alive and pointed toward the person in the room. When the listener is in aching patience — when they have been waiting through a descent rather than accelerating through a peak — the base's first beat lands as "finally, here it is" rather than as ignition. Both responses see the collision. But only the second response delivers the base at its designed emotional intensity. The difference is not in what happens — both listeners watch the same kitchen slap, the same eye-lock — but in what they were carrying when it happened. A listener still inside the peak's urgency is structurally positioned to feel the collision as the release of something that has been building. A listener in patient waiting is positioned to feel it as the beginning of something interesting. The base was designed for the first position, not the second.

SCRIPTS + EVIDENCE

RCPI3621 ($8.96): Peak at beats 5-8 — four starving WereLions circle Talia, a divine light bursts from her, the WereLions retreat completely, Edward's face drains of color. Listener at peak: "awe held in suspension — the silence after the threat is as powerful as the threat itself." Beat 9 begins the descent immediately: "Life returns to outwardly 'normal'; Talia goes back to her enslaved existence in the pack, but every time a firebird passes overhead she feels Edward's fear tighten around her like a shadow." Listener state: "Ache of deep unfairness — she has power that keeps her alive but cannot liberate her." The recovery attempt runs beats 10-11 (Moon Goddess dream, promise of a mate), which briefly restores urgency, then beats 12-16 descend again through backstory (Edward's cruelty, years of degradation). By beat 17 ("Commotion erupts through the packhouse — Alpha Damon is coming!"), the listener has been through 9 beats of descent after the peak. They want Damon's arrival, but they are waiting for it.

RCPI1865 ($9.15): Most complex script in the cluster — goes through multiple peaks before the merge. Peak at beats 6-7 (rescue from the lake + mate bond snapping "violent, cosmic"). Beat 8 begins first descent: the Alpha runs, Talia gasps alone on the lakeside ("aching loss"). Beats 9-16 then build through another sequence (wedding → George cheating → prayer → blood bond ceremony → Caden declares war) — this is effectively a second Q1 arc inside the first. Beat 17-18: memory wipe, Talia wakes in attic with no memory of Damon. The Q1 goes through an entire arc and erases it before the merge. The listener arrives at beats 20-22 (towel delivery, eye-lock) holding dramatic irony from the memory wipe but their urgency is not from the original peak — it is from the irony of knowing what Talia cannot know. That irony is real, but it is colder than peak-urgency. Multiple-peak scripts overload the listener's emotional tracking; they arrive at the merge managing complexity rather than carrying urgency.

RCPI3543 ($9.54): Past-life bond destruction (beats 1-8) plus a Moon Goddess dream (beats 10-11) before the pre-merge. The Moon Goddess dream is the cluster's clearest secondary peak attempt — "anticipation and urgency — who is this mate? When? The promise transforms everything." But beat 12 immediately drags the listener back: "the single word 'suffering' drags Talia back from the dream's promise." Beats 13-16 are pure degradation backstory. The secondary peak (the promise) was not strong enough to override the descent that followed. Arrives at the merge (beat 17-18) with the listener in dramatic irony and ache, not urgency. Note: this script's Q1 also contains a past-life bond destruction (beats 1-8), which overlaps with the power_destroyed failure pattern — the altitude_collapse pattern governs the final pre-merge state, but the bond destruction also contributes to the listener's retrospective orientation.

RCPI6163 ($7.25): Lowest CPI in the cluster. Long Q1 — 28 beats before the merge. The arc is a portrait delivery: Talia carries Marcy's portrait to Oren's studio (beats 1-10), the portrait travels north and Damon's wolf activates on Talia's scent (beats 11-17), then Damon announces a visit (beats 17-18), then Talia is beaten for "contaminating" the portrait (beats 19-22), then Damon approaches (beats 23-27), and Talia works in the kitchen while the feast proceeds above (beat 28). The altitude is the portrait scent scene (beats 11-17: "Damon cups the canvas, presses it to his face, traces the invisible shape of the scent"). The descent is the punishment sequence and the parallel-world tension of the feast. The PS correctly identifies the dramatic irony ("his wolf chose me instead / she thinks he's coming for Marcy") in four moves. But the Q1 takes 28 beats to deliver what the PS summarized in four. The length itself produces the altitude collapse — not any single descent beat, but the sheer distance from peak to merge.

RCPI6239 ($9.95): PS opens at the towel delivery moment ("I walked into his room with a stack of towels") — the PS has correctly identified where the story's energy lives. The Q1 then builds from a rogue wolf attack through a rescue to the mate bond firing (beats 12-14: "An enormous midnight-black wolf crashes through the undergrowth... Even through agony, Talia feels inexplicably drawn to the black wolf"). Peak listener state: "bittersweet release — the listener wants her to survive and wants to know who he is." Beat 15 begins the descent: hospital wing, told she "crashed" from the battle, bruises. Beat 16: ordered back to work immediately. Beat 17: opens the door to find Damon with Marcy (the merge). The descent is only two beats (15-16), which is the cluster's shortest — and RCPI6239 has the second-best CPI in the cluster ($9.95 vs $7.25 for RCPI6163). This supports the recovery window finding: two beats of descent is near the limit; 28 beats produces the worst CPI.

RCPI6786 ($9.44): Entire Q1 is Damon's POV — 18 beats of Damon's origin story (orphaned, first shift, Moon Goddess prophecy, 3-year search for his mate) before arriving at Red Moon. The altitude is Damon's emotional peak at beats 5-7 (his first shift, his wolf manifesting as black as space, the Moon Goddess's prophecy: "When the black wolf stands at his full height, his fated mate will come"). Listener state: "spine-tingle of inevitability — the enormity of what has been set in motion is palpable." Beats 8-15 descend through Damon's years of searching — the laugh fading, the first scream, the bond becoming a transmission of abuse, the secret search, the failed search. Beat 15: "In the three years that follow, Damon becomes the realm's most feared Alpha — exactly the performance of strength he has weaponised as armour." The PS opens with "the mate bond he'd rejected came roaring back" — a different framing than the Q1, which shows him unable to reject it. Three-year time-skip at beat 15 with no equivalent emotional peak to restart the urgency before Red Moon.

RCPI2130 ($10.38): Longest Q1 in the cluster — 32 beats including the merge encounter (beats 20-24) AND the aftermath (beats 25-32). The script effectively continues past the merge and does not treat the first towel-room eye-lock as the end of Q1. Peak candidates: beat 10 (temple prayer, "listener wants to answer the prayer themselves") and beats 20-22 (mate bond firing in the candlelit room). But beats 25-32 — Talia alone in the attic, Marcy threatening her, two days without food, the kitchen midnight encounter — are a second descent after the merge that the Q1 never fully exits. The listener's urgency is maintained at high levels through the script because the stakes are consistently high, but the sheer length means the listener has processed enormous amounts of information before the final kitchen scene. The $10.38 CPI is consistent with a script that works but overstays.

RCPI5985 ($9.34): Ghost-origin opening (Jacob's ghost visits Damon, reveals the curse and the fated mate directive — beats 1-6) then Damon at the Red Moon welcoming ball (beats 7-8) then towel delivery (beats 9-10). The peak is Jacob's ghost scene (beats 1-4: "Damon... She is one of theirs. She is bound by that old curse too"). Listener state: "stunned alongside Damon — the ground just dropped out from under them." Transition to the ball (beats 7-8) drops the register — "darkly amused and slightly tense — watching someone deeply uncomfortable trying to perform social grace." The descent is short (2-3 beats) but the Damon-POV origin opening means the listener arrives at the towel delivery already carrying Damon's mission and urgency rather than Talia's. The merge is experienced from Damon's search-frame rather than Talia's-pull-frame.

STRUCTURAL FIX
The fix is the same for both variants, and it works in three beats: peak → external trigger → collision.

**Peak** is your highest-stakes moment — the WereLions bowing, the mate bond snapping, the Moon Goddess naming her, Damon's wolf locking onto her scent. Whatever that beat is, it is the last beat where the listener is fully inside urgency.

**External trigger** is the beat immediately after the peak. This beat must not show Talia processing what just happened, returning to servant routine, or the story cutting away to backstory or Damon's history. It must show the world moving before Talia has time to settle — an order given ("Take these towels to the Alpha's room"), a name announced through the pack ("Alpha Damon is coming"), a commotion from the floor above that forces her into motion. The trigger puts Talia in motion toward the Alpha before her activated state has time to drain. This is the beat writers most commonly get wrong: they either skip it entirely (going from peak straight back to routine) or fill it with something low-stakes (Talia reflecting on what just happened, additional suffering). The trigger's job is to make the collision feel inevitable rather than coincidental — the universe is moving her toward him before she has made any conscious choice.

**Collision** is the merge scene itself — the towel delivery, the kitchen entry, the eye-lock across the room. It arrives while the listener is still inside the peak's momentum because there was only one beat between the peak and this moment.

If after your peak, your script shows life returning to normal (Talia back to scrubbing floors, sent back from the hospital, resuming invisible routine): that is the trigger beat being replaced with a reset. Cut the reset. Replace it with the trigger — an order, an announcement, a commotion — and go straight to the collision.

If after your peak, your script fills multiple beats with backstory, Damon's POV, or additional suffering before the merge: audit every beat between your highest-stakes moment and the collision. For each one, ask: is this beat making the listener more urgently need the collision to happen, or is it giving them more context? Context beats erode urgency — the listener cannot hold peak urgency while absorbing information. If a beat is answering a question rather than sharpening one, compress it to a single line of narration or move it later in the script, and get to the collision while the listener is still leaning forward.

A practical check: count the beats between your highest-stakes moment and the merge scene. The two-beat descent in this cluster (RCPI6239) produced the best CPI at $9.95. The eleven-beat descent (RCPI6163) produced the worst at $7.25. Three beats is the outer limit; one external trigger beat is the target.

RELATED FAILURES
power_destroyed — both patterns involve a dramatic peak followed by a collapse in listener urgency, but the mechanisms differ. In power_destroyed, a single destruction event definitively closes the listener's active question. In altitude_collapse, there is no single closing event — the urgency erodes gradually across multiple descent beats. If a script has both a destruction event and a long post-peak descent, power_destroyed is the root cause; altitude_collapse is the downstream effect. Treat power_destroyed first.
grief_accumulation — altitude_collapse requires a genuine peak FOLLOWED by descent. Grief_accumulation is a sustained flat or declining emotional register without a preceding high-altitude moment. If the script never reaches a real peak before the merge — if it opens at a moderate register and stays there or descends steadily — it is grief_accumulation. The diagnostic question: did the listener's urgency have anywhere to fall from? If yes and it fell, altitude_collapse. If it never rose, grief_accumulation.
premature_warmth_resolution — both involve listener urgency collapsing before the merge, but through different mechanisms. Altitude_collapse has a genuine peak followed by descent (the listener loses urgency they once had); premature_warmth_resolution delivers emotional satisfaction (warmth, belonging, safety) that closes the listener's forward question without any preceding peak-and-fall structure. The diagnostic signal: if the beat table shows a sustained dramatic peak followed by clearly lighter beats, altitude_collapse. If it shows progressive warmth accumulation with a warmth-payoff beat as the final pre-merge beat and no dominant peak, premature_warmth_resolution.

---

### ROF — self_cancellation

BEAT PATTERN SIGNATURE

The listener enters carrying a protagonist whose vulnerability and accumulated suffering have made a genuine signal possible — she has reached a state of openness, whether through prayer, through proximity, or through the universe's own initiative. A genuine power signal arrives: direct mate bond recognition, a prophetic oracle vision, or a cascade of supernatural physical phenomena that mark her as chosen. The beat lands correctly — the listener feels the claim alongside the protagonist, the signal is real, and a forward pivot seems imminent. Then the protagonist turns away. She names the signal, applies reasoning to it (status, unworthiness, practicality), and closes it. The dismissal is the arc's closing note, not the signal. The listener exits the Q1 not in the excited urgency of an irony they are holding, but in aching frustration — they watched the protagonist throw back exactly what she was asking for, and they cannot retrieve it for her.

---

BASE SCOPE

All three scripts are confirmed ROF (run-of-fate) — verified against the "base" field in each beat table JSON: RCPI2201 "rof," RCPI6891 "rof," RCPI5988 "rof." The cluster map label "possible base-invariant" is speculative. Whether this failure pattern appears in FITP or other bases is unconfirmed from available scripts.

---

SEVERITY RANGE

CPI ranges from $8.26 (RCPI2201) to $12.71 (RCPI6891), with RCPI5988 at $8.79. The range spans from poor to severely damaging — no script in this cluster approaches a borderline CPI. This suggests the self-cancellation mechanism produces consistently substantial failure rather than a marginal one. The spread also indicates that severity does not depend on whether the dismissal is verbalized or structural: both variants produce outcomes well above acceptable cost thresholds.

---

FIX SCOPE
Beat-level — the dismissal is a specific post-signal beat; replacing that beat with a forward-lean response that leaves the supernatural question active and unresolved recovers the arc without structural changes to anything before or after.

---

WHAT THIS FAILURE IS

These scripts share a structural error in how they handle the signal beat. In each case, a genuine supernatural signal arrives and lands correctly on the listener — the mate bond fires, an oracle reveals a destiny, the universe sends physical recognition to a protagonist who was not looking for it. The signal beat itself is often compelling. What fails is what comes next: instead of the signal carrying the protagonist toward the base in a state of unresolved productive tension, the script gives her processing time in isolation, and she uses that time to argue herself out of what happened.

The dismissal is not incidental — it is the arc's deliberate emotional culmination. In the scripts where the dismissal is explicit (RCPI2201, RCPI6891), the protagonist's self-erasure reasoning is the most emotionally developed beat in the sequence after the signal. In the script where the dismissal is structural (RCPI5988), the protagonist never consciously connects the signals to herself; she redirects her energy back into engineering her oppressor's success, which functionally enacts the same erasure. In all three cases, the listener watches the protagonist cancel a real signal, and the frustration this produces is specific and damaging: it is not the forward-lean frustration of "will they find their way to each other?" but the closed frustration of watching someone refuse a door they have already opened.

This produces two structural variants in the cluster:

Sub-group A — Explicit post-recognition self-erasure (RCPI2201, RCPI6891): The protagonist experiences the signal directly — the bond fires, the oracle speaks — and then, alone in an isolated space (an attic, a private room), she reasons her way out of it. The reasoning is always status- or unworthiness-based: she is not enough, she could not survive the person, she is just an omega who must get to work. The closing note of the Q1 arc is the dismissal verdict, not the signal.

Sub-group B — Structural self-redirection without recognition (RCPI5988): The protagonist receives signals (supernatural physical responses the universe sends directly to her) but does not connect them to herself. Operating within a self-defeating plan — engineering someone else's romance to secure her own escape — she processes the signals as inexplicable phenomena and redirects her energy back into the plan. The act of writing the Alpha's summons under her oppressor's name, using her own authentic voice and genuine intelligence, is the arc's structural self-cancellation: her real self reaches him disguised as someone else's identity.

---

PS CONTRIBUTION

In all three scripts, the PS builds an expectation that the protagonist is chosen — cosmically, supernaturally, fated. The Q1 break then enacts the direct contradiction of that expectation inside Q1 itself.

RCPI2201's PS (PS 3) establishes the most aggressive version of this contract: the protagonist survives as a newborn because predators recognize something in her, silver lightning claims her through the chest, and the PS closes on a retributive prophecy — "the world would burn for leaving me alive." The listener enters Q1 expecting this protagonist to be vindicated. When the Q1's self-cancellation beat arrives — she concludes the Moon Goddess never answers the prayers of the worthless — it breaks not just Q1's own signal but the PS's cosmic promise. The PS said she would burn the world; the Q1 shows her absorbing her abuser's verdict that she is the worthless one.

RCPI6891's PS (PS 1) is built on the inversion mechanism: the protagonist agrees with her oppressor ("Marcy was right. A wolfless omega like me was never meant to have a destiny") and then the universe overrules them both — the oracle vision shows her fate, the Alpha's scent belongs to her. The listener exits the PS in pleasurable dramatic irony, knowing she is chosen. The Q1 then replays the dismissal from inside the protagonist: she wakes haunted by the vision and returns herself to omega-mode reasoning, forcing the question aside because she is just an omega and must not be late for work. The Q1 has the protagonist do to herself precisely what the PS said the universe would not allow — erase her own destiny.

RCPI5988's PS (PS 2) sets up a different contract. It opens in dramatic irony — the protagonist unknowingly set up the Alpha's arrival while he has already caught her scent — and closes with the Alpha at her door claiming her with the word "MINE!" The listener enters Q1 expecting an imminent collision. Instead, Q1 delivers a long arc of self-defeating scheming in which supernatural signals arrive and are not recognized as relevant to herself, and the protagonist writes the Alpha's invitation under her oppressor's name. The PS promised the collision was already in motion; Q1 reveals how completely the protagonist has structured her life to redirect it toward the wrong person.

---

EARLY WARNING SIGNAL

1. The beat immediately following the signal is an isolation beat: the protagonist retreats to a private space (attic, locked room, interior monologue) rather than being carried forward by external motion. When the next beat after signal-arrival puts the protagonist alone with her own thoughts, the underlying emotion annotation is likely to shift from bewilderment or wonder toward self-argumentation — the reasoning process that produces dismissal. The transition from "signal lands" to "she is now alone and thinking" is the flag.

2. The underlying_emotion field for the processing beat contains active cognitive reasoning rather than pure emotional state. The annotations that signal this failure: "denying the possibility is the only way to keep it from destroying her" (RCPI2201); "she suppresses a genuine supernatural signal not through ignorance but through conditioned unworthiness" (RCPI6891). When the underlying emotion is a self-argument ("if X then Y, therefore not X"), the listener state is converting from urgency to ache rather than building toward forward lean.

3. The listener_state annotation at the break beat explicitly names the gap: "the listener holds both truths simultaneously" or "the listener sees the dismissal as tragedy." These formulations appear in Sub-group A scripts at their break beats and confirm that forward lean has converted from urgency to aching stasis — the listener is watching someone be wrong, not watching someone build toward something.

---

WHERE IT BREAKS

Arc stage: Midpoint (following the signal beat, before the merge approach).

Beat type / position: An isolation-and-processing beat following the signal — the protagonist alone, forming a conclusion about what the signal meant.

What the beat is doing: The writer intends to show the protagonist's self-protective instinct and the depth of her conditioned self-erasure. The goal is sympathetic — demonstrate how thoroughly abuse has damaged her ability to receive good things. The actual effect is to close the question the signal opened. The signal asked "is she chosen?" The dismissal answers "no." The listener needed the question to remain open; the dismissal ends it.

Character state impact: The protagonist exits the break beat having reached a verdict. She is no longer in productive uncertainty about the signal; she has resolved it in a self-defeating direction and returned to the mental posture she arrived in. She carries this verdict — "that couldn't be real, I am not enough for this" — into the pre-merge approach.

Listener state impact: The forward lean converts from anticipatory urgency (holding an irony) to aching frustration (watching someone be wrong). The listener knows the signal was real. The protagonist has decided it wasn't. The listener cannot correct her, and the merge scene must now land on a protagonist who has already pre-decided against the bond.

---

CHARACTER STATE CHAIN

Before break:
The protagonist arrives at the signal beat in a state of maximum vulnerability and openness — stripped of her normal defenses by exhaustion, prayer, or desperate hope. In RCPI2201, she has crossed a forbidden threshold and found herself in the same room as the Alpha, and when the bond fires her state is "bewilderment colliding with physical recognition — her body knows what her mind cannot yet hold; she cannot breathe; the mate bond landing in a person who has never been touched with anything but violence." In RCPI6891, she is drawn to the oracle chair by compulsion operating below conscious decision — "not ambition or hope but something older and involuntary"; when the vision arrives she enters "stunned, trembling disbelief crashing into terrified wonder — 'No… that's not… I'm just an omega… I'm nobody.'" In RCPI5988 (Sub-group B), she stands in a room she built with genuine care and craft, and when the petals move toward her without wind she experiences "startled disorientation shading into wordless dread — this should not happen; the world has stepped outside its rules and she doesn't know what it means."

At break:
The signal breaks open into processing, and processing resolves into dismissal. In RCPI2201, the underlying emotion is "bewilderment resolving into self-erasure as defense — if she is his mate she is catastrophically unprepared; denying the possibility is the only way to keep it from destroying her." In RCPI6891, the break is framed explicitly as survival strategy: "active self-erasure as survival strategy — she suppresses a genuine supernatural signal not through ignorance but through conditioned unworthiness; hope is more dangerous than hopelessness." In RCPI5988, the break is less verbalized — she pulls her hand back from the supernatural signals and stands very still, and her later attic reflection enacts the same structure: "the almost-philosophical acknowledgment that hope is lethal for someone in her position; resignation threaded with a grief she won't let herself name."

Compounding:
In Sub-group A, violence or humiliation arrives after the dismissal and confirms the verdict the protagonist has already reached. In RCPI2201, the abuser's physical blow compounds the attic self-dismissal into full faith collapse: "she turns the wound into a verdict against herself... the violence has undone the exact thing the temple built." In RCPI6891, the second attic dismissal is framed as deliberate and permanent: "not innocent denial but a deliberate ceiling she places on her own hope, because hope without armor is the most dangerous thing she knows." In RCPI5988, the compounding is environmental — imprisoned in the attic after her oppressor's accusation, she accepts that "she had accelerated her own punishment; she still hasn't learned that hope is the most dangerous thing she can feel."

At merge:
All three protagonists arrive at the merge in a posture of active self-management rather than ordinary servant-mode openness. In RCPI2201, her state at the kitchen scene is one of profound inability to receive: "she cannot receive it; her history converts every offer of help into a trap; lying to protect herself is the only survival tool she has ever been allowed." In RCPI6891, her approach is dominated by pure survival reflex: "the survival reflex that has kept her alive for years fires at the exact wrong moment, carrying her away from the one person who just recognized her as irreplaceable." In RCPI5988 (Sub-group B), she arrives at the letter-writing task in "wary, intelligent pragmatism — she's been given a tool under constraint, and she approaches it with the careful calculation of someone who has learned not to trust gifts"; her own authentic voice and genuine intelligence will reach the Alpha, but disguised as her oppressor's identity.

---

LISTENER STATE CHAIN

Before break:
The listener arrives at the signal beat in a state of excited urgency, having accumulated investment in the protagonist's vindication. In RCPI2201, the mate bond's arrival produces: "the electric moment — the listener feels the claim alongside her; the scene has been built to this and it delivers." In RCPI6891, the oracle vision creates "revelation electricity — the listener sees Talia's destiny before she can accept it; the gap between what she sees and what she believes about herself creates aching, urgent tension." In RCPI5988, the supernatural recognition signals generate a specific intrigue: "supernatural intrigue spiking — the universe is responding to HER, not to Marcy; the first crack in the story's surface; the listener feels the wrongness of the plan she's constructed."

At break:
The listener's urgency converts to ache the moment the protagonist's self-dismissal lands. In RCPI2201, "the listener holds both truths simultaneously — the bond is real, she is denying it; the dramatic irony creates an ache." In RCPI6891, the listener state is explicitly labeled as the tragedy of the dismissal: "'Was he real?' is the most important question she will ever ask, and she is turning away from it to go cook and clean." In RCPI5988, the dread-curiosity of the supernatural signals collapses when violence intervenes: "the listener sees it too; the beautiful trap she built has caught her instead of Marcy." In all three, the listener's productive forward lean — they were holding something — converts to frustrated helplessness.

Compounding:
The compounding beats deepen the ache without restoring urgency. In RCPI2201, "heartbreak — the listener watched her pray and believes in her more than she believes in herself; her self-verdict is wrong and the listener knows it." This is a state of passive, pained witness, not a forward-leaning state. In RCPI6891, the second dismissal produces "grief and impatience — the listener feels the tragedy of someone suppressing her own story out of self-protection; wants to reach through and say: stop erasing yourself." In RCPI5988, the attic imprisonment produces "deflated and quietly furious on her behalf — the cost of hoping was this; the listener feels the injustice settle into something heavier than anger."

At merge:
The listener arrives at the merge carrying ache rather than urgency. In RCPI2201, when the Alpha asks who hurt her and she says "I fell," the listener state is: "the listener aches — he is asking the right question, she cannot answer it; the gap between his intent and her ability to trust is painful to watch." In RCPI6891, the towel delivery collision creates "peak dramatic irony — the listener experiences both Damon's revelation and Talia's terror simultaneously; the gap between them is almost unbearable" — a state that should be sharp forward lean but is complicated by the listener having already watched her dismiss the destiny twice. In RCPI5988, the listener's state at the letter-writing scene is alert but bittersweet: "alert interest — what will she do with this? the listener senses the hidden potential in the moment." In all three, ache dominates over urgency; the listener is not holding a question that needs answering but a sadness they cannot resolve.

---

RECOVERY WINDOW

The Q1 is recoverable if the isolation beat following the signal is eliminated or compressed below the threshold where the protagonist's self-dismissal can land as a completed verdict. The signal beat in all three scripts is functioning — the bond recognition, oracle vision, and supernatural physical signals are present and landing correctly on the listener. What needs to change is not the signal but what immediately follows it: the protagonist needs to be carried forward by an external force before she has time to form a self-defeating conclusion. A summons, an errand, a sound from the corridor — anything that interrupts the processing space. The question "was that real?" should arrive at the base unanswered, not pre-resolved in a self-defeating direction inside Q1.

For Sub-group B specifically, the recovery window is also open in how the supernatural signals are framed. If the petals and candles register as an active, unresolvable question the protagonist explicitly cannot put aside — rather than inexplicable phenomena she retreats from — the listener retains the dramatic irony of watching her approach the base carrying an open signal rather than a closed one. The Moon Goddess speaking in the attic (RCPI5988 beat 18: "Only a child of the Moon Goddess could stand beside the Alpha") is the signal that should be the Q1's unanswered carry; the arc needs that beat to land on a protagonist who is actively listening for an answer, not one who has already concluded that hope is lethal.

---

WHY THIS STATE FAILS AT MERGE

The ROF base's kitchen entry or towel delivery requires the listener to hold a specific double awareness: the protagonist approaching in ordinary servant-mode, not knowing who she is walking toward, while the listener knows the bond is already in motion. The recognition beat — when the Alpha's eyes find her, when the mate bond's physical response arrives for both of them — must land as the first firing of something the listener has been holding but the protagonist has not yet encountered. The merge's emotional force comes from the collision of her unawareness with his involuntary recognition.

What this cluster provides instead: a listener holding frustrated ache. They have already watched the bond fire (RCPI2201) or the destiny be revealed (RCPI6891) or the universe signal directly (RCPI5988), and they watched the protagonist dismiss it. The kitchen entry or towel delivery does not land as the first firing of a withheld irony — it lands as the second attempt of something that was already refused. The listener cannot hold the double awareness the base requires because the protagonist has already been inside the recognition moment and exited it in a self-defeating direction.

The protagonist's established character state at merge also undermines what the base needs. The base's recognition mechanics work best when the protagonist arrives in pure servant-mode openness — no anticipation, no prior conclusion about the Alpha. All three cluster scripts deliver a protagonist carrying prior self-cancellation. In RCPI2201, she has already decided "I could never handle a male like him." In RCPI6891, she has already twice deliberately suppressed the question of who the black wolf was. In RCPI5988, she has already redirected her own authentic voice toward her oppressor's romantic case. The base's recognition beat cannot undo a prior verdict without a beat that explicitly reopens it — and the ROF base does not provide that reopening beat. It assumes the protagonist arrives without a prior conclusion to overcome. The base's hand-extended scene, the Alpha's fixed stare, the involuntary mate-bond response — all of these fire into a protagonist who has already answered the question they are trying to ask.

---

SCRIPTS + EVIDENCE

RCPI2201 ($8.26)

Break beat (beat 17): "She asks three questions in the attic: 'What's happening to me?' / 'What did the Alpha do to me?' / 'What does the Goddess want with my body?' — then diminishes herself: 'That beast can't be my mate. I could never handle a male like him.'"

Listener state at break (beat 17): "The listener holds both truths simultaneously — the bond is real, she is denying it; the dramatic irony creates an ache."

What this demonstrates: The bond fired directly in beat 14 ("a cord yanks tight around her heart, her spine, her womb; he shoves Marcy aside and takes a step toward her"). The protagonist experienced the full physical bond recognition — her body knew before her mind could process it. The Alpha command in beat 15 drove her from the room, but the recognition had already happened. In the attic, she processes three genuine questions and then answers them herself with a self-defeating verdict — "I could never handle a male like him" — which closes the question before the base can deliver the answer. When the kitchen scene arrives (beat 21-22, the Alpha asks who hurt her and she says she fell), the listener is not in the sharp ironic position of watching a bond begin — they are watching a protagonist who has already pre-decided against the bond try to navigate the first act of care she has ever received.

---

RCPI6891 ($12.71)

First break beat (beat 14): "Talia wakes haunted by the image of the black wolf with glowing blue eyes — 'Was he real? And if so, who was he?' — then forces herself to dismiss it because she is just an omega and must not be late for work."

Listener state at first break (beat 14): "Aching frustration — the listener sees the dismissal as tragedy; 'Was he real?' is the most important question she will ever ask, and she is turning away from it to go cook and clean."

Second dismissal (beat 20): "In the attic she circles through unanswerable questions — the vision, the Alpha's strange behavior, what it all means — then deliberately dismisses everything: she is just an omega."

What this demonstrates: The oracle vision in beats 8-9 delivered everything a prophetic signal should — the crystal ball showed two wolves paired (her fate), Cassandra witnessed it with trembling hands, the ball shattered from the force of the recognition. The dramatic irony the listener holds from the PS (the Alpha's scent belongs to her, not to the princess) should make the oracle question feel electric and unresolved. Instead, beat 14 delivers a morning dismissal, and beat 20 delivers a second, more deliberate one in which she does not simply push the question aside but actively decides it does not apply to her. By the time of beats 16-18 (the towel delivery, the Alpha's gaze, the protagonist's terrified flight), the listener is not carrying the thrilling irony of "she doesn't know what the oracle showed her" — they are carrying the ache of having watched her refuse the oracle's answer twice before the merge even begins.

---

RCPI5988 ($8.79)

Break beat (beat 15): "The candles flicker simultaneously in a breezeless room; the champagne flutes rattle against the table like a warning; she pulls her hand back and stands very still."

Underlying emotion at break (beat 15): "Fear she cannot interpret — the accumulation of impossible signals turns individual strangeness into something that feels like a message she cannot read; the not-knowing is more frightening than a known danger."

Listener state at break (beat 15): "Dread-curiosity — run or stay? what is the warning about? the listener is held in suspension between wanting to know and fearing what comes next."

Listener state at signal beat (beat 14): "Supernatural intrigue spiking — the universe is responding to HER, not to Marcy; the first crack in the story's surface; the listener feels the wrongness of the plan she's constructed."

Compounding (beat 17, attic): Protagonist reflects that "she still hasn't learned that hope is the most dangerous thing she can feel" — flat, bitter self-indictment rather than the open question the signals should have produced.

Structural self-cancellation (beat 19-20): She writes a letter to the Alpha on her oppressor's behalf — "her genuine voice, her real intelligence, her authentic way of seeing emerge completely — and she assigns them to the person who imprisoned her; she signs away her own identity one final time."

What this demonstrates: The universe's recognition signals (petals moving toward her without wind in beat 14, candles and flutes responding in beat 15) landed correctly — the listener's state was "the universe is responding to HER, not to Marcy." The protagonist retreats physically (pulls her hand back and stands still) and the external trigger that arrives next is not an errand carrying her forward but her oppressor's accusatory return. Violence and imprisonment follow. By beat 17, the protagonist has processed the signals into the resigned conclusion that hope is lethal. The Moon Goddess speaking directly in beat 18 ("Only a child of the Moon Goddess could stand beside the Alpha") arrives to a protagonist who is not open for answers — she is in a state of flat self-indictment — and the supernatural pronouncement passes through her defeated state without opening the question it should have seeded. The final structural self-cancellation is the letter itself: her authentic voice, intelligence, and genuine capacity reach the Alpha under her oppressor's name. The listener's state at that beat — "piercing recognition — the listener understands what she doesn't yet: she just wrote a portrait of herself and signed the wrong name" — describes the same core failure in structural terms: the protagonist enacts her own erasure at the precise moment the universe is trying to claim her.

---

STRUCTURAL FIX

Sub-group A fix (RCPI2201, RCPI6891):

Peak = The signal beat: direct mate bond recognition in RCPI2201 (physical bond fires, both characters in the same room, the cord-yanking-tight beat); oracle vision in RCPI6891 (two wolves in the crystal ball, the ball shatters from the recognition). These beats must be present and landing — both scripts already have them.

External trigger = The beat immediately after the peak must show the world moving before the protagonist has time to settle into a processing posture. Not a retreat to an attic. Not flight followed by an isolated space. An errand arrives at the door before she has formulated the first self-argument. A summons fires. A sound from the corridor demands her feet move before her mind finishes asking "what was that?" The protagonist must not cross the threshold from "what was that?" to "what that meant is:" inside Q1. The question is the carry; the answer is the base.

What each beat must do: The signal beat must land as the protagonist's peak of bewilderment-wonder. The external trigger beat must immediately place her body in motion toward the merge. Any internal processing beat between signal and merge must be cut or rewritten so that the question remains open ("I don't know what that was; I cannot think about it now; there are towels to deliver") rather than resolved in either direction. The dismissal verdict — "I could never handle a male like him" (RCPI2201), "she is just an omega" (RCPI6891) — must not land as a completed thought. The protagonist should arrive at the kitchen, the Alpha's door, the towel delivery holding an uninterpreted physical or supernatural experience she has not yet named. The base's recognition beat names it for her.

Collision = The base entry. The protagonist arrives at the threshold not carrying a prior verdict but carrying an unresolved physical or supernatural question she has not yet answered. The base's recognition beat is now the first answer to that question — not the second attempt of something she already refused.

---

Sub-group B fix (RCPI5988):

Peak = The supernatural recognition signals: petals responding to the protagonist's presence without wind (beat 14), candles and champagne flutes stirring in a closed room (beat 15). The listener's state at beat 14 is already correct — "the universe is responding to HER, not to Marcy." This beat is functioning.

External trigger = The beat immediately after the supernatural signals must register them as a question the protagonist explicitly cannot dismiss. The problem is not that an external trigger fires at beat 16 (the oppressor returns) — an external trigger does fire. The problem is that this external trigger produces violence and imprisonment rather than forward movement carrying an open question. The fix is in one or two beats before beat 16: even a single internal beat in which the protagonist notices she cannot explain what happened, and the not-knowing sits in her chest like something unresolved, establishes an open question that persists through the imprisonment and into the base. She does not need to understand the signals; she needs to be unable to put them away.

What each beat must do: The signal beats must generate a question the protagonist carries. The external trigger (the oppressor's arrival, the violence, the imprisonment) must not close that question — the question should survive the violence. The Moon Goddess speaking in the attic (beat 18: "Only a child of the Moon Goddess could stand beside the Alpha") must land on a protagonist who is still asking the unanswered question, not one who has foreclosed hope as a category. The attic reflection ("hope is the most dangerous thing she can feel") is the wrong closing note for this arc — the supernatural voice is the closing note. The structural self-cancellation (writing the letter under the oppressor's name) can remain only if it carries an undertow: she writes it, and something about the act disturbs her in a way she cannot explain — her own voice emerging and feeling like it belongs somewhere else. Without that undertow, the letter-writing enacts the self-erasure the signals were trying to interrupt.

Collision = The base entry. Whatever mechanism brings the protagonist to the merge point, she arrives carrying one unresolved question — what were those signals? why did the letter feel wrong? — rather than the foreclosed conclusion that hope is dangerous. The base's recognition beat answers that question.

---

TEMPLATE NOTE

RCPI2201 attempts the story shape built on a cosmic origin and a sincere prayer. In the winning version of this shape, the protagonist is marked at birth by a supernatural event — predators circle but do not touch, lightning claims her through the chest — endures 19 years of accumulated suffering under that mark, and arrives at the Q1's midpoint in an act of sincere, stripped prayer, asking into what she genuinely believes is silence for the one thing the mark has never given her: to be loved, once, by someone who does not flinch. The listener knows, from a narrator intrusion that breaks the mythic register, that the answer to that prayer was already dispatched before she spoke it. The question the listener carries is not "will the prayer be answered?" but "how does this specific, contemptuous, dangerous man become what she prayed for?" The protagonist exits Q1 in ordinary servant-mode unawareness — she has prayed, received no visible answer, and approaches the base completing a routine errand. The mate bond fires IN the base, not inside Q1. What gives the base its force is the gap between 19 years of accumulated prayer-weight and the answer's current character — every moment of the base is the irony beginning to close.

RCPI2201 breaks this by firing the mate bond recognition inside Q1 directly and physically — a cord yanking tight, eyes meeting, both characters in the same room — and then giving the protagonist an isolated attic space in which she processes what happened and reaches a self-defeating verdict ("I could never handle a male like him"). This is not a feature of the winning version of this story shape; it is a structural error in the execution. The winning version specifically keeps the bond deferred to the base because the listener's forward lean requires an unanswered irony, not a processed and rejected one. The attic dismissal does not deepen the dread-irony; it cancels it. The concrete change: the direct bond-recognition beat (cord yanking tight, mate confirmed physically in the Alpha's room) should be cut or replaced with a supernatural physical manifestation the protagonist cannot yet interpret — an inexplicable warmth, an involuntary pull she has no name for — followed immediately by an external trigger that prevents the processing space in which the dismissal currently forms. She exits Q1 carrying the uninterpreted sensation as an open question, not a verdict about it. The base delivers the answer.

RCPI6891 attempts the story shape built on a prophetic oracle seen by a proxy observer, with the Alpha misattributing a scent to the wrong woman. In the winning version of this shape, the oracle moment creates dramatic irony: the listener sees what the protagonist's fate holds before she can understand it, and then the POV shift to the Alpha — who is already drawn by the right scent but has assigned it to the wrong person — deepens the irony. The protagonist should carry the oracle question ("was he real? who was he?") as unresolved, active tension into the base. The listener's forward lean depends on holding the gap between what the oracle showed and what the protagonist has yet to understand about it. RCPI6891 breaks this by giving the protagonist two explicit dismissal beats — a morning dismissal (beat 14) and a deliberate attic dismissal (beat 20) — that close the oracle question before the base delivers the answer. A protagonist who has twice concluded she is "just an omega" cannot arrive at the merge in the open, unknowing servant-mode the base requires. The concrete change: the morning dismissal beat should be rewritten so the question remains uncomfortable and open — she cannot answer "was he real?" and the not-knowing sits in her chest with a weight she cannot identify — and she carries that weight through the errand to the Alpha's room without resolving it. The oracle question should close when the Alpha's eyes find her across the threshold, not in an attic the morning before.

---

RELATED FAILURES

Scripts where the protagonist is physically driven away from the signal by external force — an Alpha command, another character's intervention, a pack summons — rather than choosing to dismiss it herself produce a different diagnostic picture: the protagonist exits the scene wanting to return but unable to, which generates frustrated urgency rather than aching stasis. When the listener's state at the break beat is "she wants this but cannot have it" rather than "she is telling herself she doesn't want it," the failure is a forced-retreat pattern and the fix involves removing the external force rather than shortening the processing space.

Scripts where the protagonist receives the signal but interprets it as threat rather than recognition — reading the bond sensation as danger from a powerful Alpha, the oracle vision as something that will be used against her — produce a misread-signal pattern. The diagnostic distinction: misread-signal scripts maintain the protagonist's active engagement (she is afraid, investigating, moving toward understanding, even if in the wrong direction), while self-cancellation scripts produce a protagonist who has concluded the investigation and returned to her prior posture. Listener urgency survives misreading because the protagonist is still in motion; it does not survive self-cancellation because she has stopped.

---

### ROF — damon_pov_lockout

## BEAT PATTERN SIGNATURE

The Q1 opens in close first-person interiority with the dominant male protagonist: his compulsion, his internal reasoning, his wolf's commands, his shame at his own unraveling. The female protagonist is introduced — if she appears at all — as the object of that compulsion: a scent to track, a figure glimpsed and lost, a face seen once before she runs. When the first encounter occurs, every beat processes through the male protagonist's perception — his body's shock, his wolf's eruption, his helplessness at her flight — while the female protagonist's terror, her survival logic, and her experience of the encounter remain outside the frame. The listener arrives at Midpoint holding one character's complete emotional architecture and the other's silhouette. By the merge point, the listener is positioned as a witness to the male protagonist's urgency rather than as an emotional participant carrying both characters' interior weight — the state the base's first beat requires.

---

## BASE SCOPE

ROF (run-of-fate) only. Verified from the "base" field in all five beat table JSON files: RCPI6372, RCPI6373, RCPI6087, RCPI6630, and RCPI6608 all read "rof." No base conflicts with the cluster map label.

---

## SEVERITY RANGE

$8.46–$9.60. The tight five-script band indicates the failure mechanism is uniform enough to resist incidental recovery. No script approaches the zone where improvements to pacing, PS sharpness, or antagonist characterization could compensate for the POV configuration problem. The scripts at the lower end of the range ($8.46, $8.53) do not show materially different Q1 architecture from those at the upper end — the damage is consistent across Q1 lengths ranging from 2.5% to 67.8% of script, which suggests the failure operates on structure rather than duration.

---

## FIX SCOPE
Arc-level — the Midpoint and Pre-merge stage sections are built inside the male protagonist's perspective; restoring female protagonist interiority across these two stages is a section-level change that cannot be achieved by adjusting one or two beats.

---

## WHAT THIS FAILURE IS

**Sub-group A — Male protagonist interiority dominates throughout; female protagonist interiority absent or purely external**
RCPI6372, RCPI6373, RCPI6087, RCPI6630

These four scripts spend the entirety of their Q1 inside the male protagonist's perspective. His obsession is the first thing the listener receives, his internal logic drives every subsequent beat, and even when the female protagonist physically appears — glimpsed at a refrigerator, bolting from a room, lying about a bruise — she is perceived from outside. The listener learns what her scent does to his body, what the sight of her injuries does to his rage, what her absence does to his vigil. They never learn what his presence does to her: what she calculates in the three seconds before she runs, how she reads the danger in a room before her body responds to it, what the night feels like from inside the experience of being hunted by a man whose intentions she cannot interpret. The writer's intent appears to be generating maximum identification by immersing the listener in the male protagonist's compulsion — making him sympathetic, vulnerable, even self-mocking. The intent succeeds: the listener understands the male protagonist completely. But the base's opening beat requires the listener to be holding both characters, not one.

The specific mechanism differs across the four scripts. In RCPI6372, the female protagonist never appears in Q1 at all. The Q1 is brief (2.5% of script) and the entire arc is the male protagonist waiting in enemy territory through the night: his wolf's binary reactions, his self-deprecating awareness of his own humiliation, and finally asking a stranger whether she has seen the girl. The listener forms an image of the female protagonist entirely through his longing — her copper hair, her oversized clothes, the shape of her absence — but she has no inner life in Q1 because she has no presence in Q1. In RCPI6373, RCPI6087, and RCPI6630, she appears but only as an observed external figure. Her flight, her bruise, her whispered apology, her locked door — every detail of her fear arrives through his horror at it, not through her experience of it. The encounter beats describe her behavior from outside while giving the male protagonist's body, wolf, and internal logic in close detail.

**Sub-group B — Female protagonist interiority front-loaded in Opening, abandoned at action beats**
RCPI6608

This script attempts a structurally different approach: the Q1 opens entirely from the female protagonist's perspective. Her cosmic birth, her theft by a hostile figure, her years of abuse and malnourishment, her internalized belief that she is defective — all of this is rendered from inside her experience for the Opening arc. The listener accumulates genuine interiority for her before the male protagonist is introduced. But when the recognition sequence begins — his arrival at the enemy pack, the banquet, the moment she enters his room carrying towels — the Q1 transfers almost entirely to his perspective. One exception: beat 21 briefly re-enters her interiority from inside the attic — Talia shoves a cabinet against the door, collapses hyperventilating, 'Is this the day I die?' — before returning to him for nine consecutive beats (22–30). Her subsequent appearance in the kitchen encounter, the garden, and the other characters' schemes are all rendered through his observation of her, not from inside her experience. By the Midpoint and Pre-merge beats, the female protagonist has become as external to the listener as in Sub-group A, despite having been fully present in Opening.

The front-loaded interiority creates a specific failure that is different in character from Sub-group A's. The listener knows her backstory — her divine origin, her stolen wolf, eighteen years of accumulated abuse — but loses access to her present-tense experience at the exact moment the story's action begins. They carry the information about her (who she is, what was done to her) without carrying the living interiority they would need to feel the merge as her experience rather than as something happening to an absent character they once knew. The biographical file does not substitute for the present-tense thread.

---

## PS CONTRIBUTION

In all five scripts, the PS leads from the male protagonist's perspective, or from a narrator voice that foregrounds his discovery. The PSs for RCPI6372 and RCPI6373 are identical and open with the revenge mission ("I, Alpha Damon, accepted the Red Moon Alpha's marriage proposal for one reason: revenge"), escalating through tactical intent before arriving at the pivot: "But then a lowly red-headed omega stumbled into the room… and something I thought dead inside me stirred" and closing on "I'd never truly desire another she-wolf again." The listener enters Q1 pre-loaded with his emotional architecture and holding his question — what broke him before? what does this omega represent? The Q1 then delivers exactly what the PS contracted: more of his interiority, more of his urgency, sustained to the merge. The PS amplifies the failure by keeping its contract faithfully: the listener was correctly promised his perspective, and the Q1 honors that promise completely.

The PS for RCPI6087 creates a wider gap: "a wolfless omega stepped into my path… My fated mate!" names the female protagonist as a figure of enormous narrative significance. But the Q1 then delivers her significance entirely through his experience of her, never through her experience of herself. The PS sets up a dual expectation the Q1 honors only on one side.

The PS for RCPI6630 closes on "A lowly, wolfless, powerless slave girl. My fated mate." — naming her in his terms, through his possessive pronoun, as an object of fate. The Q1 opens entirely in his pre-mission arc (grief, solitude, the witch curse) and sustains his perspective through every encounter beat. His framing ("my fated mate") is the lens through which she is seen throughout: always his, never her own.

The PS for RCPI6608 comes closest to a dual contract. The narrator announces both his absence of mate-pull and her stolen divine origin — "his true fate was tied to an omega servant… Or that she was stolen at birth from the Moon Goddess." This creates an expectation of dual significance, which the Q1's Opening arc attempts to honor by opening from her perspective. But the Midpoint and Pre-merge abandon her entirely. The PS makes a promise the Q1 partially keeps in Opening and then breaks. In all five cases, the PS role is amplification of the failure — it primes the listener in a POV configuration the Q1 sustains, either by matching Damon-only (6372, 6373, 6087, 6630) or by creating a dual expectation that the Q1 abandons mid-arc (6608).

---

## EARLY WARNING SIGNAL

1. No beat in the first third of Q1 carries a listener_state annotation rooted in the female protagonist's experience. All listener states in early beats are externally positioned — tracking the male protagonist's compulsion, moved by his vulnerability, waiting to see when he reaches her. No listener state reads anything like "inside her fear" or "feeling what she cannot say." This is detectable at beat 1: if every listener state in the Opening arc is oriented toward him, the female protagonist's interiority has not been established and will likely not appear.

2. The female protagonist's first appearance beat produces a listener state framed as observation rather than identification. In RCPI6087, it reads: "protective horror — the listener wants to step between them and shield her even from this man who does not yet intend harm." In RCPI6630: "Charged shock — two timelines collide at once; listener feels the weight of the timing and the cruelty of what she sees." "Wants to step between," "feels the weight of the timing" — these are witness positions, not co-experiencer positions. The diagnostic signal is the phrase "on her behalf" or "for her" in the listener state: sympathy does not produce the same merge-readiness as identification.

3. All underlying_emotion annotations at the encounter beats belong to the male protagonist. The beat table's underlying_emotion column reveals whose interior the scene is inside. In this failure pattern, every encounter beat's underlying_emotion tracks his rage, possessiveness, or self-reproach — none tracks her survival calculation, her reading of the room, or her decision logic before she runs. Her states are inferred from behavior (she trembles, she lies, she runs) but not annotated because they were not written into the scene.

---

## WHERE IT BREAKS

Arc stage: Midpoint — specifically the first encounter beat, or in RCPI6608, the transition from Opening to Midpoint when the scene shifts from her POV to his.

Beat type / position: The mate recognition or first contact beat — when the male protagonist's wolf fires and the female protagonist is physically present. In Sub-group A scripts, this is the moment she appears (towel delivery, kitchen, or in RCPI6372's case, the failed substitution of a blonde omega confirming she will not appear at all). In RCPI6608, the break is the transition beat immediately after the female protagonist's brief moment of accessed interiority ("Talia recognizes that specific look — it is the look that precedes a beating") when the scene cuts to his reaction and does not return to her.

What the beat is doing: The writer uses this beat to establish the male protagonist's overwhelming compulsion and the involuntary nature of the mate bond — showing that his wolf takes control before his rational mind can intervene. This is the intended emotional peak: the most powerful man in the realm stripped of agency by a serving girl he cannot reach. The intent is effective and the beat achieves what it sets out to achieve for his arc. The failure is not in this beat itself but in the absence of a corresponding beat from her perspective.

Character state impact: The male protagonist's forward lean is fully established — every subsequent beat now serves his mission to find her, understand her, and eventually earn her trust. His goal is urgent and clear. The female protagonist's forward lean is undefined: the listener cannot track what she wants or fears because she has never been entered as a subject. She can only appear as an obstacle or a prize, not as a character with her own momentum.

Listener state impact: The listener's urgency is real but single-channeled. They are tracking one character's drive. The dread-irony required by the ROF base — where the listener holds both the male protagonist's compulsion and the female protagonist's terror simultaneously — cannot form because the listener has only one of the two required interior states.

---

## CHARACTER STATE CHAIN

**Before break:**

Sub-group A (RCPI6372, RCPI6373, RCPI6087, RCPI6630): The male protagonist is in a state of compulsive urgency that has already overridden every layer of rational self-governance. His controlled exterior has fractured: in RCPI6372, he has been "sitting alone in the dark kitchen of his enemy's packhouse, lights off, waiting — because that's where he last saw the copper-haired girl," with every muscle tense and his mind running rehearsals of a conversation he cannot control. In RCPI6087, he "throws open the guest bedroom window at night and snaps 'No' to his wolf's demand to find her, insisting he lives by control and this mate bond feels like betrayal." The mate bond is described in all four scripts as operating below conscious will — "his animal self has already surrendered, dragging his human half along whether he consents or not" (RCPI6372). The female protagonist has no character state before the break because she has no presence in Q1 before the break.

Sub-group B (RCPI6608): The female protagonist is in a state of accumulated, internalized defeat before the male protagonist is introduced. She has been robbed of her wolf, her name, and her divine origin. The beat table records: "Princess Marcy labels Talia defective for having no wolf; the entire pack follows; after enough years, Talia believes it herself" — the underlying emotion is "the internalization of a lie into self-identity — she has moved from being hurt by others to being hurt by the voice she has made her own." She carries no forward lean toward the mate encounter because she has no framework in which an Alpha's attention means anything but punishment. The male protagonist enters Q1 as someone "who never had nightmares" and who has built his entire identity on immunity to exactly the compulsion that is about to dismantle him.

**At break:**

Sub-group A: The encounter beat processes entirely through the male protagonist's body and wolf. From RCPI6087: the underlying emotion is "Damon's predator certainty — his wolf surging, hungry to touch and claim — collides with the shock of her reflexive submission, her apology before he has even spoken a word." The female protagonist's state at this exact beat is observed in summary — she jolts, drops her gaze, whispers "I'm sorry" — but her interiority at this moment is not entered. What she is calculating, what she reads in him, what form her survival logic takes in this specific moment: all absent. In RCPI6372, the break beat is the substitution failure — a blonde omega with a duster appears at dawn instead of her — with the male protagonist's underlying emotion described as "hope detonating into flat deflation in a single beat." The female protagonist has still not appeared at all.

Sub-group B: The recognition beat in RCPI6608 occurs when the female protagonist enters the male protagonist's room and sees what is happening: "Talia opens Damon's door and sees Marcy between his knees; Marcy's rage blazes; Talia recognizes that specific look — it is the look that precedes a beating — and her body moves to flee." The underlying emotion is "Conditioned survival fear activating in the body before the mind — she doesn't evaluate the situation, she reads one face and knows what follows it; eighteen years of beatings have wired this response." This is one of the very few beats in this cluster where the female protagonist's interiority is accessed. But the scene immediately cuts to his reaction — "Damon's command 'Stop!' cracks through the room; his eyes find Talia's for one charged second; she turns and flees anyway" — and all subsequent beats return entirely to his POV. The break is the abandonment of her interiority precisely when it had briefly appeared.

**Compounding:**

Sub-group A: Every beat after the first encounter continues the same pattern. The male protagonist pursues her scent and loses it; confronts antagonists on her behalf; takes a substitute partner and recognizes the emptiness; asks trusted figures oblique questions about the mate bond. Each beat deepens his interiority while the female protagonist remains external. Compounding occurs because each beat that adds to his character without entering hers widens the gap the listener would need to hold her. From RCPI6087: "Damon's wolf tells him her inner wolf has not awakened — 'It could be abuse. Starvation. Or something darker'" — the underlying emotion is "protective outrage curdling into mourning," which is his emotional response to information about her condition, not her experience of that condition. By the pre-merge beats, the listener has an intimate portrait of his character through many self-revealing moments while the female protagonist is still only a silhouette defined by his description.

Sub-group B: The compounding in RCPI6608 is different in quality. The listener knows the female protagonist's backstory (divine origin, stolen wolf, eighteen years of abuse) but loses access to her present-tense experience. One exception: beat 21 briefly re-enters her interiority from inside the attic — Talia shoves a cabinet against the door and collapses hyperventilating ('Is this the day I die?'), underlying emotion: 'Accumulated trauma flaring into fresh terror — she has no framework in which an Alpha's fixation means safety.' This beat correctly accesses her present-tense experience. But the nine beats that follow (22–30) return entirely to Damon's POV: his search of the corridors, the kitchen encounter at 2am, Nora, the conversation with Caden about the mate bond, the confrontation with Edward, and the envelope reveal. Not one of these beats enters Talia's interiority. The listener has one flash of her present-tense terror and then loses her for the remainder of the Q1.

**At merge:**

Sub-group A: The listener arrives at the ROF base carrying the male protagonist's fully developed urgency and the female protagonist as a longed-for image. When the base's first beat requires the listener to hold the lived weight of her experience — the kitchen slap, the towel delivery — what they have is an imagined figure, not a carried inner life. The base expects the listener to feel the injustice of her situation from inside; the Q1 has positioned them to feel it from outside.

Sub-group B: The listener arrives at the merge carrying biographical information about the female protagonist's origin and suffering but without her present-tense interiority. From RCPI6608's final beat: "Maya reveals they found something else — an envelope about 'another girl from the Red Moon Pack, a servant girl with copper hair'; Damon's eyes widen and his body stills" — the listener state is "Suspended breath — the Q1 ends on the brink of a revelation about who Talia really is." The listener is at the merge pulled forward by his question and her mystery. That is the wrong orientation for the base: the base requires the listener holding her experience, not his discovery of her significance.

---

## LISTENER STATE CHAIN

**Before break:**

Sub-group A: The listener is in close identification with the male protagonist's compulsion. From RCPI6372: "immediate intrigue at the reversal — the most feared Alpha is the one doing the desperate waiting; we want to know what broke him." From the vigil beats: "warmth and identification — his honesty about his own idiocy makes him likeable; the listener roots for him rather than dismissing the obsession" and "genuine sympathy — the long vigil collapsing into a cold sunrise hits harder than open grief; the listener feels the weight of the failed wait." They have formed no corresponding emotional relationship with the female protagonist's inner life because she has not appeared.

Sub-group B: The listener has formed a strong relationship with the female protagonist in Opening. The beat table records: "sorrowful identification — the loneliness of the attic mattress and the hollow interior are specific enough to pull anyone who has ever felt fundamentally outside" and "protective grief — the listener holds information Talia doesn't; the desire to correct the record she will never hear is almost physical." When the scene shifts to the male protagonist, the listener carries this concern for her into his arc. But they are about to track his experience of the story, not hers.

**At break:**

Sub-group A: From RCPI6087: "protective horror — the listener wants to step between them and shield her even from this man who does not yet intend harm." This is the diagnostic listener state. "Wants to step between" is observer language: the listener is watching her be afraid from outside, not from inside. From RCPI6630 at the towel delivery encounter: "Charged shock — two timelines collide at once; listener feels the weight of the timing and the cruelty of what she sees." "Feels the weight of the timing" — his timing, the irony of his situation. Her experience of this moment is inferred from posture and expression, not accessed.

Sub-group B: From RCPI6608 at the break beat: "Gut-tightening dread on Talia's behalf — she is trapped between the Alpha's room and Marcy's rage with no safe exit." "On Talia's behalf" names the observer position directly. The brief interiority moment ("Talia recognizes that specific look") had moved the listener one step toward identification — but the listener state immediately reverts to witness positioning as the scene cuts to his reaction. The one moment of access is not sustained.

**Compounding:**

Sub-group A: The listener accumulates urgency through beats that consistently position them as witness. From RCPI6087: "aching frustration — the listener felt how close this was and feels the loss of her disappearance as a physical thing." "Felt how close this was" — they are tracking the gap between his reach and her presence, not carrying her forward lean themselves. From RCPI6630: "Tender ache — listener is fully on his side now; the gap between his intentions and her terror is genuinely painful to sit inside." "Fully on his side" — the listener is inside his orientation. The accumulation of empathy for her situation deepens, but it deepens as witnessed injustice, not as felt urgency from inside her experience.

Sub-group B: Beat 21 briefly restores the listener to Talia's present-tense experience. Listener state at the attic beat: 'Aching dramatic irony — she is hiding from the man fated to protect her, and she cannot know it; the listener holds both truths and the gap is unbearable.' This is the correct listener orientation for the base. But the nine beats that follow (22–30) progressively distance the listener from her present experience. By the pre-merge beats, listener states are oriented toward his strategy and search: 'Satisfied and alert — the political maneuver is satisfying; the near-slip adds a frisson of danger.' The female protagonist has become the subject of other characters' actions rather than an interiority the listener is tracking. One correctly-oriented beat surrounded by nine Damon-POV beats does not produce a listener who holds her thread to the merge.

**At merge:**

Sub-group A: The listener arrives at the merge carrying the male protagonist's urgency at high intensity and the female protagonist's image at emotional distance. The ROF base's kitchen entry or towel delivery requires the listener to feel the lived weight of her daily reality — the specific calculus of absorbing violence without reacting, the practiced suppression of her own response. Instead, the listener is positioned to watch it happen to a figure they know through his longing. They can be horrified on her behalf; they cannot feel the stakes from inside the character whose stakes they are. "On behalf of" is the wrong orientation. The base requires a listener who is horrified as if it is happening to them.

Sub-group B: From RCPI6608's final beat: the listener is in "Suspended breath — the Q1 ends on the brink of a revelation about who Talia really is; the listener is pulled forward to find out what the envelope contains." This is forward lean without interiority — curiosity about her significance rather than connection to her experience. The base's opening beat requires the second; this cluster delivers the first.

---

## RECOVERY WINDOW

For Sub-group A, the window is the first encounter beat — specifically the moment the female protagonist's fear registers. Instead of describing her flinch and flight from outside ("she jolts, drops her gaze, whispers 'I'm sorry'"), the scene would need to enter her decision-making: what she reads in him, how she calculates her options, what her survival logic tells her in the specific seconds before she runs. This does not require a full POV shift — a single internal moment from her perspective, even two or three sentences, gives the listener an emotional anchor point the Midpoint and Pre-merge beats can sustain. For RCPI6372, where she never appears in Q1 at all, the recovery requires adding her presence — not a full scene, but a brief POV intrusion that lets the listener feel what she experiences through the same night the male protagonist is spending in vigil. Without any moment of access to her interiority, the listener arrives at the merge holding his side of the night only.

For Sub-group B (RCPI6608), the recovery window is the transition beat where the Q1 shifts from her Opening arc to his arrival. The Opening correctly establishes her interiority across ten beats; the failure is that every subsequent beat hands entirely to him. Adding one sustained beat from her perspective at the transition point — specifically at the moment she enters his room (what she reads in the scene, what survival logic fires before she runs) — converts the biographical knowledge from Opening into present-tense identification. Note: the attic beat (beat 21) already provides one moment of this re-access. The gap is the nine beats that follow it (22–30), where she disappears entirely. The highest-leverage fix point is the kitchen encounter (beat 24): when Damon cups her chin, the writer should enter her body's response — what the sparks mean to someone with no framework for an Alpha's touch meaning safety. These beats do not need to be long; they need to be present. They convert biographical knowledge about her into forward-lean identification — which is the difference between a listener who knows her story and a listener who is inside it when the base begins.

---

## WHY THIS STATE FAILS AT MERGE

The ROF base's entry point is the kitchen slap — Marcy striking the female protagonist in front of other pack members, the female protagonist absorbing the blow and continuing her task. This beat requires the listener to feel the lived weight of her daily reality: the specific calculus of absorbing violence without reacting, the practiced suppression of her own response, the cost of appearing unmoved. This is not a beat about what someone witnesses happening to her. It is a beat about what it costs her to be her in this pack.

A listener who arrives at the merge carrying her interiority — her fear, her survival logic, her internalized belief that she is defective and cannot change her circumstances — experiences the kitchen slap as a landing point for everything they have been carrying. The injustice of it lands inside their existing relationship to her. They already know what it took to survive the years that produced this moment.

A listener who arrives at the merge carrying only the male protagonist's urgency experiences the kitchen slap as an event they observe. They are horrified on her behalf — but "on her behalf" is the wrong orientation. The base requires a listener who is horrified as if it is happening to them, not for her sake. The dread has to be intimate rather than compassionate.

This cluster consistently delivers the second orientation. The listener who watched the male protagonist search, wait, ache, and fail throughout Q1 is perfectly positioned to care about the female protagonist as the object of his mission — but not positioned to feel the base's opening beat from the inside. The merge lands as a plot event rather than an emotional collision.

---

## SCRIPTS + EVIDENCE

**RCPI6372 ($8.53)**

Break beat: The substitution failure — a blonde omega with a duster appears at dawn instead of the female protagonist.

Verbatim from beat table: "Footsteps approach from the hallway — Damon jumps to his feet — but it is a blonde omega with a duster. Not her." Underlying emotion: "hope detonating into flat deflation in a single beat — the body's involuntary surge, then the hollow landing." Listener state: "vicarious letdown — we wanted it to be her as much as he did; the two-word punch 'Not her' lands for the listener exactly as it lands for him."

What this demonstrates: Talia never appears in Q1 in this script. Every listener state in the beat table is oriented toward the male protagonist's experience — "immediate intrigue," "charmed amusement," "recognition and pull," "genuine sympathy," "vicarious letdown." The listener's "vicarious letdown" is his letdown: they are tracking his vigil, not her absence. They have no access to what Talia experiences through the same night when a feared Alpha is waiting in the kitchen for her. Two characters experience the same night from opposite sides; the Q1 gives the listener only one side.

---

**RCPI6373 ($9.38)**

Break beat: The mate recognition scene — Talia enters with towels, their eyes meet, she flees.

Verbatim from beat table: "In the guest suite with Marcy on her knees, Talia enters carrying towels; their eyes meet for exactly one second before terror floods Talia's face and she bolts — then Damon's mate bond detonates: freesia and citrus hits his veins, his wolf surges so violently he nearly staggers, and a single irrevocable word fires through his skull: 'Mate.'" Listener state: "Electrifying shock — the irony of the mate bond activating at the worst possible moment, in an enemy's house, with another woman present, is both darkly funny and structurally devastating; the listener is fully in."

What this demonstrates: "Terror floods Talia's face" is observed through Damon's perception, not accessed. The listener state "fully in" refers to the irony of his situation — the timing, the impossibility — not to Talia's experience. "Fully in" to his situation; outside hers. The Q1 is the longest in the cluster (51.2% of script, 18 beats) and every beat is from his perspective: the flash-forward to him on his knees in an attic, the political mission, the banquet reads, the scent-chase through corridors, the Nora distraction, the oblique conversation with his beta. Talia appears twice (this beat and later in the kitchen) but only as an external figure whose responses are described from outside.

---

**RCPI6087 ($8.82)**

Break beat: The kitchen encounter — Damon finds Talia at the refrigerator.

Verbatim underlying emotion from beat table: "Damon's predator certainty — his wolf surging, hungry to touch and claim — collides with the shock of her reflexive submission, her apology before he has even spoken a word." Listener state: "protective horror — the listener wants to step between them and shield her even from this man who does not yet intend harm."

What this demonstrates: "Wants to step between them" is observer positioning — this is the diagnostic listener state for this failure. The listener is watching Talia be afraid from outside her experience, not from inside it. Damon is the subject whose internal state is described in the underlying emotion; Talia's internal state at this moment — what she reads in his approach, what she calculates before she whispers "I'm sorry" — is absent from the beat table because it was absent from the scene. The "protective horror" is real and valid as an emotional response, but it positions the listener as a third party to the encounter rather than as someone carrying Talia's interior urgency into the merge.

---

**RCPI6630 ($8.46)**

Break beat: Mate recognition — Talia enters with towels, Damon identifies her.

Verbatim from beat table: "Something stops Damon cold mid-scene — a presence, a scent — and there is the red-headed omega slave, frail and trembling in the doorway with golden honey eyes, clutching towels, seeing everything." Damon's underlying emotion: "Overwhelm bypassing all rational defenses — his wolf goes mad, his world freezes; the woman he has been chasing without knowing it has just walked in at the worst possible moment." Listener state: "Charged shock — two timelines collide at once; listener feels the weight of the timing and the cruelty of what she sees."

What this demonstrates: "Frail and trembling," "seeing everything" — Talia is described through observable behavior. Her interiority at the moment she appears in the doorway — what she reads in the scene, the calculation that runs before her body moves to flee — is absent. The listener "feels the weight of the timing" — this is his timing, the irony of his situation. Her experience of this charged moment is inferred from posture and expression, not accessed. The Q1 is the second-longest in the cluster (67.1% of script, 34 beats), and in every one of those beats the underlying emotion belongs to Damon.

---

**RCPI6608 ($9.60)**

Break beat: The transition from the female protagonist's Opening arc to the male protagonist's POV — specifically the one brief interiority moment before the scene abandons her.

Verbatim from beat table: "Talia opens Damon's door and sees Marcy between his knees; Marcy's rage blazes; Talia recognizes that specific look — it is the look that precedes a beating — and her body moves to flee." Underlying emotion: "Conditioned survival fear activating in the body before the mind — she doesn't evaluate the situation, she reads one face and knows what follows it; eighteen years of beatings have wired this response." Listener state: "Gut-tightening dread on Talia's behalf — she is trapped between the Alpha's room and Marcy's rage with no safe exit."

What this demonstrates: This beat briefly enters Talia's interiority ("Talia recognizes that specific look") — this is what interiority access looks like when it functions. But the very next beat abandons it: "Damon's command 'Stop!' cracks through the room; his eyes find Talia's for one charged second; she turns and flees anyway." Underlying emotion at that beat: "The first crack in Talia's flight — something in his voice registered differently, but survival instinct overrides it." Listener state: "Electric charge — the meeting has happened; it lasted less than a breath, but it changed everything." All subsequent beats are from Damon's POV. The listener state "gut-tightening dread on Talia's behalf" marks the transition back to observer positioning. The one moment of access is not sustained through the Midpoint or Pre-merge.

---

## STRUCTURAL FIX

**Sub-group A (RCPI6372, RCPI6373, RCPI6087, RCPI6630):**

Peak — The highest-stakes urgency beat for the male protagonist: the mate recognition moment when his wolf fires and his compulsion exceeds rational control. This beat is already working in these scripts. It is not the problem.

External trigger — The beat immediately after the peak must show the world moving from inside the female protagonist's experience before she has time to process what she has seen. This is where all four scripts fail: after his peak, they follow with his pursuit — chasing her scent, confronting others, deciding on strategy. The external trigger should instead enter her experience of the same moment. Not: "he chased her scent into the garden." Instead: what she thinks and calculates in the seconds before she reaches safety — where she can hide, how much time she has, what Marcy will do when she discovers what the Alpha saw. This beat should show her decision, not his perception of her decision. It need not be long: two or three sentences from inside her survival logic are sufficient to give the listener an anchor point they can carry through the remainder of the Q1 in his perspective.

Cut prescription — Adding the interiority beat is necessary but not sufficient. After the peak beat, the very next beat must show the female protagonist's survival decision in her own interiority: where she can hide, how much time she has, what Marcy will do when she discovers what the Alpha saw. Then, for all beats between that interiority beat and the merge: any beat that processes the encounter exclusively through the male protagonist's pursuit logic — chasing her scent, confronting packhouse members, deciding on strategy — should be cut or compressed, leaving no more than one such beat in the window. In RCPI6373, the window between the proposed interiority beat and the merge at beat 19 contains seven beats (beats 12–18). Four of those seven process exclusively through Damon's pursuit and strategy logic: Damon searches the garden and loses Talia's scent to the hydrangeas and roses (beat 13); tells himself to treat the situation as "an operational complication" and move on, then immediately knows he will not leave without seeing her one more time (beat 14); asks Caden obliquely about the mate bond, framing it as a hypothetical about danger and protection (beat 17); and challenges Alpha Edward on omega treatment while planting Marcy as a political liability (beat 18). Adding one Talia interiority beat at position 11 and leaving these four pursuit beats intact restores the lockout the interiority beat was added to break. The gap between the interiority beat and the merge must not contain more than one Damon-perspective pursuit beat; a second consecutive pursuit beat returns the listener to observer positioning before they reach the merge.

For RCPI6372 specifically: no external trigger beat is possible because Talia never appears in Q1. The fix requires bringing her into Q1 — even a single brief beat from inside her experience of the same night (she is awake, she is aware something is wrong in the packhouse, she is calculating her options). Without any Talia presence in Q1, no external trigger is available and the listener arrives at the merge having held only one side.

Collision — With one Talia interiority beat established after the peak, the merge scene (kitchen entry, towel delivery) lands as a convergence of two forward leans rather than a plot event observed from one side.

---

**Sub-group B (RCPI6608):**

Peak — The first encounter beat: Talia entering his room and recognizing the danger in Marcy's expression. This script has a brief interiority moment here ("Talia recognizes that specific look — it is the look that precedes a beating") that is the correct type of beat. The peak is almost working.

External trigger — Beat 21 already performs this function: Talia runs to the attic, shoves a cabinet against the door, collapses hyperventilating — 'Is this the day I die?' This beat is present and working. The failure is not that it is missing; the failure is that it is immediately abandoned. Nine consecutive beats (22–30) follow beat 21 without a single moment of Talia's interiority: Damon searches the packhouse, the kitchen encounter at 2am, Nora in his bed, the conversation with Caden, the confrontation with Edward, the envelope reveal about Talia. Not one of these beats enters her experience.

The fix is not to add a post-recognition attic beat — it exists. The fix is to add one Talia interiority beat somewhere in the 22–30 window. The highest-leverage point is the kitchen encounter (beat 24): when Damon cups her chin and she feels sparks, the writer should enter her experience of that moment — what the sparks mean to her body when her eighteen-year framework gives her no context in which an Alpha's touch means anything other than danger. One beat of her present-tense response here would sustain her thread through the second half of the Q1 and let the listener hold both characters simultaneously when the base begins.

Collision — With the Talia thread sustained through the recognition beat, the base's kitchen entry arrives with the listener holding both characters simultaneously. The kitchen slap lands inside the listener's existing relationship to her — not as new information but as the confirmation of what she has been surviving.

---

## TEMPLATE NOTE

RCPI6608 is clearly attempting the structure that produces the myth-birth arc: cosmic origin, divine stolen destiny, years of suffering rendered from inside the female protagonist's experience, and the narrator announcing that fate has begun to act through a proxy thousands of miles away. The Q1's Opening arc (beats 1 through approximately 10) executes this structure competently — the birth, the theft by a hostile figure, the years of abuse and malnourishment, the internalized lie, and the narrator pivot to the male protagonist being set in motion. This is the same arc that appears in winner scripts using this story shape.

In the winning version of this structure, the female protagonist's interiority is sustained through all three stages. The Opening arc establishes her mythic origin and suffering. The Midpoint sustains her present-tense experience — her errand, her ordinary willed endurance — even as the male protagonist's arc is introduced. The Pre-merge delivers her approaching the merge point in ordinary servant-mode, unaware of who is on the other side, with the listener holding her inner life in one hand and the irony of what is coming in the other. The winning version achieves double-occupancy: the listener holds both characters simultaneously through the Midpoint because the female protagonist's interiority is maintained alongside the male protagonist's introduction.

RCPI6608 executes the Opening correctly and then fails at the Midpoint transition. The script correctly front-loads her interiority; it then hands entirely to his POV at the moment the Midpoint requires double-occupancy. The specific change needed is concrete: at the moment she enters his room, the scene should sustain her interiority for one additional beat after she registers the danger — what she thinks as she runs, what specific fear fires before the door closes behind her, what she believes will happen when Marcy discovers what the Alpha saw. These beats do not need to be long. They convert biographical knowledge about her into forward-lean identification — the difference between a listener who knows her story and a listener who is inside her story when the base begins.

---

## RELATED FAILURES

**comfort_irony:** Scripts in the comfort_irony cluster also fail at POV configuration, but on the opposite register. Those scripts do access the female protagonist's interiority — but that interiority is oriented toward warmth, hope, or growing trust in the male protagonist, discharging the dread-pressure the base requires before the listener arrives. Damon_pov_lockout never establishes the female protagonist's interiority at all; comfort_irony establishes it but pitches it toward comfort rather than dread. Diagnostic distinction: if the beat table shows the female protagonist's underlying emotions tending toward reassurance or hope, that is comfort_irony. If the female protagonist's interiority never appears in the critical beats regardless of register, that is damon_pov_lockout. See **ROF — comfort_irony** (theoretical entry, 0 confirming ROF scripts) for the full routing protocol, primary signal, and structural fix.

**early_recognition_discharge:** In scripts with early recognition discharge, the mate bond fires and both characters' emotional states are briefly held simultaneously — but the tension is immediately discharged through resolution or comfort beats, leaving the listener without forward lean at the merge. Damon_pov_lockout is upstream of this: the listener never holds both characters simultaneously at all, so there is no discharge problem — only an absence. Diagnostic distinction: if the beat table shows a moment where both characters are inside the scene and the tension resolves too quickly, that is early recognition discharge. If the female protagonist's interiority never appears at critical beats, that is damon_pov_lockout. Note: no separate cluster entry exists for early_recognition_discharge in the current library. If a script presents this pattern — female interiority IS present at the critical beats, but the dual-occupancy moment resolves into comfort too quickly — the closest existing entries are **premature_warmth_resolution** (if warmth is delivered as a payoff beat before the merge) or **ROF — comfort_irony** (if the female protagonist's interiority is oriented toward warmth throughout Q1, not only at the discharge moment).

---

### ROF — structural_constraint_early

## BEAT PATTERN SIGNATURE

The opening arc establishes multiple distinct emotional threads — past trauma, bond premonition, supernatural contact, external threat, spiritual crisis — in rapid succession, without resolving or elevating any single thread to dominance before the next is introduced. Each new thread competes for attentional bandwidth rather than deepening the one the listener is already tracking. By the midpoint, the listener is holding three or more unresolved questions simultaneously, no single one pulling them toward the merge with unified urgency. The protagonist is present in multiple simultaneous emotional registers — grief, threat, longing, desolation, crisis — with no clear dominant forward mechanism. At merge, the listener arrives in a state of dispersed attention: aware of many concerns, committed to none, and unable to bring full force to the recognition beat the base requires.

---

## BASE SCOPE

ROF only. Both scripts confirmed: RCPI1956 base field = "rof"; RCPI3562 base field = "rof".

---

## SEVERITY RANGE

$7.61 (RCPI3562) to $11.39 (RCPI1956). The range implies limited recoverability through surface editing alone — thread overload is a structural problem that requires beats to be removed or compressed, not adjusted. The $7.61 lower bound suggests some partial recoverability where the core arc contains one well-developed thread underneath the proliferation; the $11.39 upper bound suggests near-total dispersal, where no single thread ever achieved sufficient momentum to carry the listener forward.

---

## FIX SCOPE
Arc-level — thread overload accumulates across the full Q1 arc; the fix requires removing or compressing entire preceding arc sections to reduce attentional load, not adjusting individual beats within those sections.

---

## WHAT THIS FAILURE IS

This cluster contains two distinct structural variants of thread proliferation. Both produce the same dispersed-attention state at merge, but through different mechanisms. They are treated as sub-groups below.

**Sub-group A — Personal Arc Overload (RCPI1956)**

The writer builds out Talia's personal history and present condition through multiple distinct crisis events in sequence: a devastating wedding betrayal that dissolves a fabricated mate bond; grief-paralysis and spiritual abandonment; a bond premonition surfacing three months later (a name triggering involuntary physical response); recurring dream contact with an unnamed man; a crisis of existential loneliness; moon ceremony violence escalating to near-drowning. Each of these events would constitute the emotional load of an entire Q1 arc in isolation. The failure is that the writer treats them as sequential chapters in a single arc when the listener experiences them as simultaneous concerns. Because no thread is resolved or handed off before the next opens, each new crisis adds to the listener's held-weight rather than replacing it. The wedding wound, the bond signal, the spiritual desolation, the dream longing, and the near-drowning surrender are all active in the listener's attention at merge. The listener reaches Damon's door carrying five unresolved emotional states — none of them the clean forward-lean urgency the base entry requires.

**Sub-group B — Parallel Track Overload (RCPI3562)**

The writer builds out a dual-POV oracle architecture — Talia's mirror vision and Damon's independent scent recognition at the temple — and then layers additional parallel tracks alongside these two: a shaman who registers Talia with reverence rather than punishment (generating a third confirmation track), an antagonist threat (Marcy's immediate retaliation, generating a fourth track), a bond stirring on the carriage ride home (generating a fifth thread), and a suffering-continuation beat the following morning (fresh bruises alongside the dismissed vision, generating a sixth). Each track is competently established; the problem is that they run simultaneously rather than resolving into a single dominant question. The listener must track: cosmic validation (what did the vision show?), external authentication (what does Gideon know?), Damon's compulsion (when does he find her?), Marcy's threat (what punishment comes next?), and bond-stirring (is the warmth she feels the bond?). These are not variations on a single question — they are five independent questions, each with its own internal logic. The merge arrives before any of them has achieved sufficient weight to serve as the sole forward-lean engine.

---

## PS CONTRIBUTION

**RCPI1956 (no PS — base script):** The absence of a PS means the listener enters Q1 with no anchoring question from a pre-established frame. The first thread (George's wedding-day betrayal) is the only hook available, and it is powerful — fabricated mate bond revealed in public, catastrophic betrayal — but it is established and then immediately crowded by the next thread (grief-paralysis, then spiritual abandonment, then bond premonition) before the listener has had the wedding wound confirmed as the central question. With no PS narrowing, every new Q1 thread has equal claim on the listener's attention. The failure is not caused by the absent PS, but the absence removes the one mechanism that could have pre-focused attention before the thread proliferation began.

**RCPI3562 (PS 2):** The PS is technically strong — it uses the oracle-paradox frame effectively, establishing that the wrong person accessed the sacred mirror, opening three distinct questions (what she saw, what the fate means, what the stepsister will do), and closing with the compelled Alpha whose wolf refuses to forget her scent. The PS's listener exit state is: "tracking three live questions (what was seen, what the fate means, what the stepsister will do) and anxious for Talia's safety." This means the listener enters Q1 already holding three questions before the script adds its own thread proliferation. The PS amplifies the failure rather than causing it: it pre-loads the listener with more questions than a single forward question, and Q1 then compounds this with additional tracks (Gideon's recognition, Damon's wolf at the cracked mirror, fresh bruises) on top of an already-divided entry state. The PS's oracle-paradox hook is the right register for this story, but its three-question exit works against the consolidation the Q1 needs to perform.

---

## EARLY WARNING SIGNAL

**Signal 1 — Thread addition without prior thread resolution:** A new beat type (threat, revelation, crisis, premonition, supernatural contact) opens while the beat sequence that preceded it has not produced a resolved forward question. In the beat table, this appears as a listener_state annotation shifting registers entirely from one beat to the next — not deepening the same concern but opening an orthogonal one. In RCPI1956, this signal fires repeatedly: beat 6 opens the bond premonition thread while the wedding wound (beats 1-5) has produced grief-paralysis but no forward question; beat 10 opens the Marcy threat thread while the bond premonition (beats 6-9) has not been developed to a clear question; beat 17 opens the near-drowning crisis while the spiritual desolation thread (beats 12-13) is still unresolved.

**Signal 2 — Protagonist in multiple simultaneous emotional registers:** The underlying_emotion annotations across consecutive beats name categorically different emotional states — catastrophic grief in one beat, involuntary longing in the next, spiritual abandonment in the next — without a transition beat that integrates these into a single state. In RCPI3562, beat 16 names "a warmth, a pull" (bond stirring) while beat 17 names "defensive collapse of fragile hope" — two genuinely different emotional positions arising from the same supernatural event, which signals that the script has not committed to one emotional register for Talia's response to the vision. A listener tracking two responses to the same event is already in a dispersed state.

**Signal 3 — Multiple listener state annotations naming competing concerns:** Where a listener state annotation lists more than one distinct thing the listener is holding — "three live questions," "multiple concerns," "several competing questions" — the dispersal is explicit in the beat table itself. In RCPI3562's PS exit: "tracking three live questions (what was seen, what the fate means, what the stepsister will do)." This annotation at PS exit is the earliest possible flag that the listener will arrive at Q1 beat 1 already divided.

---

## WHERE IT BREAKS

**Arc stage:** Midpoint.

**Beat type at break:** Thread-addition beat — a beat that opens a new emotional concern or confirmation track when prior threads are unresolved.

**What the beat is doing (writer's intent vs. actual listener effect):**
In RCPI1956, the writer intends beats 10-13 (Marcy's cruelty, Marcy dropping George for Damon, Talia's existential loneliness, spiritual desolation) as escalation — showing the full depth of Talia's isolation before the dream sequence offers her the first genuine connection. The listener experiences this as accumulation of simultaneous unresolved concerns rather than as deepening of one concern.
In RCPI3562, the writer intends beats 18-19 (Damon's POV at the cracked mirror, wolf confirmation) as parallel validation — the dual-POV structure confirming both sides of the bond simultaneously. The listener experiences this as a new independent track (now they must also track Damon's state) rather than as intensification of the oracle question already established.

**Character state impact at break:**
Sub-group A (RCPI1956): Talia enters the break in simultaneous grief (wedding wound), spiritual abandonment, and Marcy-threat response — three states that each require different kinds of attentional forward lean. No single state is the engine. The character has no clear dominant forward mechanism.
Sub-group B (RCPI3562): Talia enters the break in a defensive-collapse state about the vision while also carrying the carriage-ride bond stirring ("a warmth, a pull") from beat 16 — two simultaneous responses to the same oracle event, neither resolved into a single forward state.

**Listener state impact at break:**
Sub-group A: The listener holds righteous fury (Marcy's cruelty), bitter clarity (understanding the casualness of cruelty), deep ache (wanting Talia to be chosen), and suspended grief (cosmic abandonment) — all simultaneously. No single listener concern is dominant.
Sub-group B: The listener holds "certainty" about the collision's inevitability (beat 19 annotation) alongside "suspense deepens into prophecy-territory" (beat 15 annotation) alongside "protective anguish" (beat 20 annotation) — three listener states from three different emotional registers, all live simultaneously.

---

## CHARACTER STATE CHAIN

### Sub-group A (RCPI1956)

**Before break:** Talia is in a state of barely-stable resolve following total devastation — she has absorbed the wedding betrayal, the grief-paralysis, and the conversion of wound into self-blame ("the Moon Goddess's mistake"), and has emerged with a single private vow: "this level of suffering will never happen to her again." Three months later, involuntary bond signals begin — Damon's name triggers chest tightening and involuntary heat before she can stop it. The listener has a single clean question: who is this man, and why does his name do that to her?

**At break:** Marcy corners Talia in the grand hall, calling her "a wolf-less bitch and a slut in front of other she-wolves" and threatening expulsion. Simultaneously: Marcy reveals she has dropped George and is pursuing Damon — the specific cruelty being that Talia was collateral damage in a power game she was never the actual target of. Then: Talia alone in the arena, in spiritual desolation, asking "whether she is a wolfless abomination doomed to rejection or whether the Moon Goddess never existed at all." Talia is now in simultaneous registers: threat-response to Marcy's cruelty, ironic desolation at the casualness of the cruelty, existential abandonment, and the raw arithmetic of unclaimed loneliness. No single state is dominant. The forward-lean mechanism from before break (who is this man?) is submerged beneath three new threads.

**Compounding:** The dream sequence (beats 14-15) adds a fourth register: in the dream, a raven-haired man with ice-blue eyes meets Talia as an equal and tells her to take her fate into her own hands. Talia experiences "the shock of being treated as someone capable of choosing." When he walks away without waiting for her response, she feels "loss-without-reason — wanting to hold onto a presence she has no claim to." Then the moon ceremony violence (beat 17): Talia speaks back to Marcy with audacity; Marcy retaliates by having her beaten and thrown off the dock into the lake, knowing she cannot swim. A fifth register opens: terror that punishment has arrived exactly when she decided to try, "the cruelest possible punishment for courage." Then the near-drowning (beat 18): Talia asks herself "Is this how I was meant to die? Mateless? Rejected? Alone?" and stops fighting — "the terrible relief of surrender."

**At merge:** Nora pulls Talia from the water and immediately extracts a towel-delivery promise before Talia has stopped shaking. Talia approaches Damon's door gripping the towels, hands shaking, recalling rumors he kills without blinking. The character carries simultaneously: the wedding wound (shame converted into identity), the bond premonition (involuntary heat at his name), the spiritual desolation (cosmically abandoned), the dream-connection longing (loss-without-reason from the walking-away dream-man), the near-drowning trauma (surrender exhaustion), and the rescue-debt obligation. No single state is the active forward-lean engine. When Talia finds Damon's ice-blue eyes — "the exact eyes from her dream" — the recognition fires into a cluttered internal landscape rather than a clear one.

### Sub-group B (RCPI3562)

**Before break:** Talia is in a state of pre-emptive self-erasure — "I'm wolfless… I'm weak" — about to touch the mirror. When the mirror responds (beat 11), she freezes "in disbelief — this is the first time the universe has ever answered her." The listener holds one clean question: what do the wolves in the vision mean for her?

**At break:** Gideon's gaze on Talia is "steady, almost reverent — 'It wasn't anger in his eyes… it was recognition.'" Talia cannot read this (beat 15). On the carriage ride home, Marcy threatens Talia privately ("I'll carve that same crack across your face") while "something in Talia's chest stirs: a warmth, a pull" (beat 16). Alone on the ride, Talia turns the vision over and immediately shuts the thought down: "No. That was impossible." (beat 17). Then Damon's POV opens (beats 18-19): he touched the cracked mirror, felt the pulse against his hand, his wolf howled confirmation — "She was here. Our mate." — and stiffened: "No. That's not possible." Talia is simultaneously carrying: disbelief at the vision, Gideon's unreadable reverence, the bond stirring she cannot name, her own defensive dismissal, and the wolf dream (beat 17) of the silver wolf howling beneath a blood-red moon.

**Compounding:** Beat 20: "The next morning, Talia wakes haunted by dreams of the mirror and frames the vision as 'a cruel joke' — 'the Moon Goddess abandoned me long ago' — while fresh bruises bloom beneath her skin." The "fresh bruises" image adds a suffering-continuation thread while all prior threads remain unresolved. The listener who was tracking the mirror question, Gideon's recognition, Damon's confirmation, and the bond stirring now must also hold the image of Talia's wounded body and her renewed self-erasure.

**At merge:** At the Moon ceremony, Talia privately wonders "Is it possible? Could there be someone here at the ceremony for me?" before Anna forces the towel delivery. Talia enters Damon's room, finds Marcy in a sexual encounter with him, and bolts in "pure terror — not jealousy, not any understanding of the bond, just the visceral certainty that Marcy's retribution will now be certain and severe." In the split second Talia was visible, Damon's scent recognition fires: "freesia and citrus hits his veins 'like a spark of kindling.'" The character is in pure terror at the merge — which is the correct fearful state — but the listener tracking her simultaneously holds the mirror vision, Gideon's reverence, Damon's prior wolf confirmation, the bond stirring, and the fresh bruises. No single thread is dominant.

---

## LISTENER STATE CHAIN

### Sub-group A (RCPI1956)

**Before break:** "Curiosity sharpening — who is this man, and why does his name do that to her?" (beat 6). One clean question directed at the bond premonition. The listener is tracking a single forward mechanism.

**At break:** The listener holds righteous fury at Marcy's cruelty ("the listener wants Talia to fight back and feels the injustice of her restraint" — beat 10 annotation), bitter clarity about power dynamics ("it was never personal; the cruelty was just what powerful people do to powerless ones" — beat 11 annotation), deep ache for Talia's unclaimed loneliness ("the listener wants someone to see her and choose her" — beat 12 annotation), and suspended grief from spiritual desolation ("the listener holds the weight of being cosmically abandoned alongside her" — beat 13 annotation). Four simultaneous listener states from four different emotional registers.

**Compounding:** Dream sequence produces "electric attention — the listener is pulled into the dream-space, half-believing this is more than sleep" (beat 14 annotation) and then "urgency — the listener wants her to run after him, feels the same pull she does" (beat 15 annotation). Dream-longing is added to the accumulated threads. Then the moon ceremony violence and near-drowning produce "shock and horror — the violence escalates far beyond what the listener expected; they feel the trap spring shut" (beat 17 annotation) and "anguished helplessness — the listener fears it is over and cannot look away" (beat 18 annotation). Each new listener state coexists with prior states rather than replacing them.

**At merge:** "Maximum voltage tension — the listener is simultaneously screaming 'run!' and desperate to know what happens if she stays" (beat 20 annotation). This is correctly annotated as high-voltage tension, but the tension is scattered across five separate sources: the wedding wound, the dream-connection (ice-blue eyes recognition), the spiritual desolation, the near-drowning trauma, and the present threat from Marcy's presence. The listener's full attentional bandwidth is not focused on a single question at the merge point.

### Sub-group B (RCPI3562)

**Before break:** "Held breath — the listener is already ahead of Talia, wanting her to touch it, dreading the consequences, and unable to look away" (beat 9 annotation). One clean anticipatory thread directed at the mirror.

**At break:** "Suspense deepens into prophecy-territory — even the keeper of the mirror is in awe; the listener now believes there is something cosmic at work beyond what Talia can see" (beat 15 annotation — Gideon's recognition). This sits alongside "The listener feels the bond stirring before the story names it; there is new weight behind Talia's silence" (beat 16 annotation) and "Certainty — the collision is not a question of if but when; the listener's tension shifts from 'will they meet?' to 'what will it cost them when they do?'" (beat 19 annotation — Damon's wolf confirmation). Three simultaneous listener states from three separate confirmation tracks.

**Compounding:** "Protective anguish — the image of fresh bruises alongside the dismissed vision is devastating; the listener wants to intervene in a story they cannot stop" (beat 20 annotation). This is a fourth distinct listener state. The listener is now simultaneously: in prophecy-awe (Gideon's recognition), in certainty-dread (Damon's confirmed compulsion), in bond-awareness (the warmth/pull), and in protective anguish (fresh bruises). The clarity of the single oracle question from before break ("what do the wolves in the vision mean?") has been entirely replaced by competing concerns.

**At merge:** "Shock and protective alarm — the listener knows Talia is about to be punished for something fate arranged without her consent; the wrongness is total" (beat 22 annotation). The listener's attention at this moment is split between: the mirror vision's cosmic validation (still unresolved), Damon's prior confirmed compulsion (he already named her as his mate in beat 19), Gideon's unresolved recognition, the fresh bruises, and now the sexual encounter discovery. The listener is shocked — but shocked at multiple layers simultaneously rather than shocked within a single focused question.

---

## RECOVERY WINDOW

**Sub-group A (RCPI1956):** The Q1 is recoverable at the point just after the bond premonition signals are established (after beat 7 — the blurted "I've been having dreams" and the hairpin discard). At this point the listener holds one clean question (who is the man in the dreams?) and the character is in a coherent forward state (numb detachment from the wedding wound, involuntary curiosity about the dream-man). Instead of opening the Marcy threat thread (beat 10), the writer should develop this single bond-premonition question through to the dream encounter (beats 14-15) and then drive directly to the near-drowning crisis — the crisis arrives as the consequence of the dream-inspired courage (Talia speaks back, gets punished), which would consolidate the bond thread and the crisis into a single arc rather than treating them as separate threads.

**Sub-group B (RCPI3562):** The Q1 is recoverable at the point immediately after Marcy's slap following the mirror vision (beat 14). At this point the listener holds two threads (what the vision showed, whether Marcy's threat is credible) — a manageable load. The Gideon recognition (beat 15) should either be cut entirely or collapsed into the Marcy-slap beat as a single moment of one person punishing, one person seeing the truth. The Damon POV (beats 18-19) should be cut from Q1 entirely — the listener does not need external confirmation of the bond from Damon's side within Q1; the mirror already provided the oracle confirmation, and adding Damon's wolf response creates redundant confirmation that generates a new independent track rather than strengthening the existing one. The recovery window is: one confirmation source (the mirror), one threat (Marcy), one internal response (bond stirring), and direct delivery to the towel errand.

---

## WHY THIS STATE FAILS AT MERGE

The ROF base's towel delivery entry — Talia finds Damon with Marcy, his eyes lock onto her, and in that moment his wolf fires recognition — requires the listener to arrive holding one unresolved forward question: what happens in the first moment of proximity with this man? The base's entry beat functions as the release of accumulated tension focused through a single channel. When that single channel does not exist — when the listener has been accumulating tension across five separate threads — the base's recognition beat cannot function as a release. It arrives as one more event in a field already crowded with unresolved events.

In the ROF base's towel delivery entry, Damon's eyes lock onto Talia and his scent recognition fires — "freesia and citrus hits his veins 'like a spark of kindling'; his wolf howls confirmation that she is his fated mate." This is a maximum-intensity single beat. A listener who has been tracking one question all Q1 (whose are the ice-blue eyes? what does the bond premonition mean? what did the mirror show?) receives this beat as the answer arriving. A listener tracking five simultaneous questions receives it as the answer to one of five, while the other four remain unresolved — and the partial answer lands at partial force.

The specific state the base requires at entry: the listener holding the weight of one sustained unanswered question, pointed entirely at the first proximity encounter. The specific state this cluster delivers: the listener holding five separate sustained questions, pointed at five simultaneous concerns, experiencing the recognition beat through divided attention.

---

## SCRIPTS + EVIDENCE

**RCPI1956 ($11.39)**

Break beat (beat 10):
"Marcy corners Talia in the grand hall, calls her a wolf-less bitch and a slut in front of other she-wolves, and threatens expulsion once she becomes Damon's Luna"
Listener state: "Righteous fury — the listener wants Talia to fight back and feels the injustice of her restraint"
This beat opens the antagonist threat thread when the listener is already holding: wedding betrayal wound (beats 1-5), bond premonition signal (beat 6 — "Nora says his name aloud and Talia's chest tightens and heat rises within her"), guarded vulnerability about the dreams (beat 7 — "Talia blurts 'I've been having dreams' and immediately waves it off"), and the pre-conscious premonitory alertness (beat 9 — "a soft buzzing under her skin — like something or someone is getting closer"). The new threat thread does not replace or resolve any of these — it adds a fifth.

Catastrophic compounding beat (beat 18):
"Sinking and held down by unseen hands, Talia asks herself 'Is this how I was meant to die? Mateless? Rejected? Alone?' and stops fighting"
Listener state: "Anguished helplessness — the listener fears it is over and cannot look away"
Talia's surrender arrives when the listener is already holding: wedding wound, bond premonition, spiritual desolation ("asks whether she is a wolfless abomination doomed to rejection or whether the Moon Goddess never existed at all" — beat 13), dream-connection longing ("loss-without-reason — wanting to hold onto a presence she has no claim to" — beat 15), and moon-ceremony violence shock. The near-drowning opens a sixth simultaneous thread: existential surrender. This demonstrates that the beat sequence has been adding without closing.

Merge beat (beat 20):
"Talia approaches Damon's door gripping the towels, her hands shaking so badly she nearly drops them... she knocks, enters, and finds Damon with Marcy — then his piercing ice-blue eyes, the exact eyes from her dream, lock onto her"
Listener state: "Maximum voltage tension — the listener is simultaneously screaming 'run!' and desperate to know what happens if she stays"
The ice-blue eyes recognition fires into a listener holding wedding wound, bond premonition, spiritual desolation, dream-connection longing, near-drowning trauma, and rescue-debt obligation. The tension is maximum but dispersed. The recognition cannot be received at full force because the listener's attentional bandwidth is divided among six live concerns.

**RCPI3562 ($7.61)**

Break beat (beats 18-19):
Beat 18: "That night, Talia dreams of the silver wolf from the mirror; it turns its head toward her and howls beneath a blood-red moon" — underlying emotion: "the vision refuses to be dismissed even in sleep"
Beat 19: "POV shifts to Damon at the temple — the most powerful Alpha in the realm catches a scent in the air (freesia, citrus) and his wolf immediately names it: 'That scent… that is the one of our fated mate.'" Damon calls the bond "childish" and the wolf's claim "nonsense," then touches the cracked mirror: "the frame pulses against his hand, his wolf howls confirmation — 'She was here. Our mate.' — and Damon stiffens: 'No. That's not possible.'"
Listener state: "Certainty — the collision is not a question of if but when; the listener's tension shifts from 'will they meet?' to 'what will it cost them when they do?'"
These two beats open Damon's compulsion as an independent POV track when the listener is already holding: the mirror vision question (beats 9-12), Marcy's retaliation threat (beat 14), Gideon's unreadable recognition (beat 15 — "It wasn't anger in his eyes… it was recognition"), the bond stirring (beat 16 — "a warmth, a pull"), Talia's defensive dismissal (beat 17), and the wolf dream (beat 17's follow-up). Damon's POV generates a separate forward question (when does he reach her?) rather than strengthening any of the existing threads.

Compounding beat (beat 21):
"The next morning, Talia wakes haunted by dreams of the mirror and frames the vision as 'a cruel joke' — 'the Moon Goddess abandoned me long ago' — while fresh bruises bloom beneath her skin"
Listener state: "Protective anguish — the image of fresh bruises alongside the dismissed vision is devastating; the listener wants to intervene in a story they cannot stop"
The fresh bruises image adds a suffering-continuation thread — protective anguish pulling the listener toward wanting to intervene — while all prior threads remain live. This is the observable break beat: a new thread added to an already-overloaded field.

Merge beat (beats 23-24):
"Talia enters Damon's room and finds Marcy in a sexual encounter with him; Marcy's eyes lock onto Talia's with blazing fury; Talia bolts from the room in pure terror."
"In the split second Talia was visible, Damon's world shifted — her scent (freesia and citrus) hits his veins 'like a spark of kindling'; his wolf howls confirmation that she is his fated mate; he orders Marcy to 'Find her. Now.'"
Listener state: "Shock and protective alarm — the listener knows Talia is about to be punished for something fate arranged without her consent; the wrongness is total"
The scent recognition fires (correctly, as a single maximum-intensity beat) into a listener holding simultaneously: the mirror vision question, Gideon's recognition, Damon's prior wolf confirmation from beat 19, the bond stirring, the fresh bruises, and the sexual encounter shock. The "wrongness is total" annotation confirms that the listener is responding to the situation's injustice broadly rather than to the recognition beat specifically.

**RCPI5954 ($14.28, low confidence: $71 spend)** ⚠️ Low confidence — spend below $150; CPI directional only, not primary evidence. Sub-group C (Sequential Arc Overload). The Q1 runs a complete rescue-and-betrayal arc (beats 1-15) before the errand arc begins (beats 16-21). The rescue arc: Talia, dying and being carried, pivots to a flashback — Marcy's shriek, Talia advancing alone on a rogue wolf with a branch (Omega boys refuse to help), Marcy escaping while the wolf attacks Talia, the pack watching and laughing. Catastrophic beat 12: the listener learns the attack was orchestrated — "a forced awakening ritual... the Omegas were following orders, Edward was observing the experiment." Rescue arc peak (beat 14): an unknown black wolf with midnight fur and blue eyes crashes through the underbrush; even through agony, Talia feels drawn to it "in a way I couldn't understand" — listener annotation: "this is the mate pull, felt one-sidedly through her wolflessness." By the time Talia wakes in the hospital wing (beat 17), the listener is holding four simultaneous threads: (1) institutional betrayal — the pack orchestrated her near-mauling; (2) stranger-rescuer identity — a powerful unknown wolf saved her and she felt an inexplicable pull toward it; (3) cover-up — Luna Layla fabricates the official story and orders immediate return to work; (4) injury cost — Talia still healing, stopping several times to catch her breath (beat 19). The errand arc adds a fifth thread at beat 19: Talia prays silently that Alpha Damon won't be in his room. The mate recognition fires (beat 21) into a listener whose attentional bandwidth is divided across all five — the recognition cannot be received at full force because the listener already holds the stranger-identity question from 6 beats earlier.

**RCPI6240 ($14.44, low confidence: $72 spend)** ⚠️ Low confidence — spend below $150; CPI directional only, not primary evidence. Sub-group C (Sequential Arc Overload). The Q1 is 32.7% of the total script — the longest Q1 percentage in the ROF loser dataset — reflecting a structural decision to run a complete spy-mission arc before the errand delivery. The mission arc: Marcy forces Talia to disguise herself as a male omega and infiltrate the Alpha Council to identify Marcy's future husband. Peak (beat 12): Damon seizes Talia's disguised wrist — "heat burning through her skin and settling in her bones; she doesn't understand it; it terrifies her." His wolf fires the mate recognition internally; the listener witnesses it. Listener annotation: "agonized wanting — listener wants her to feel it; her terror and his certainty create unbearable dramatic tension." Edward's misidentification ("claim his daughter's scent travels through the servant") saves her cover. This Council scene fires the mate-bond signal in partial form while the merge is still 13 beats away. Post-Council burial sequence (beats 16-21): Talia dismantles the wrist burn beat by beat — "He was drunk. Or angry. Or reaching for the chalice and missed." She presses her wrist to cold stone. Weeks pass. She buries "the name she never learned." When the letter arrives announcing Alpha Damon's visit (beat 22), she does not connect the name to the Council man. When the errand is assigned (beat 24), she prays Damon won't be in his room without knowing she has already encountered him. The merge fires as the second physical encounter in a Q1 that already contains a first one. The listener's recognition-anticipation is diffused: they have already watched the bond fire once, in fragment, and watched Talia bury it over weeks. The collision reads as "fate overriding the burial" rather than "first recognition" — a subtly different emotional experience that reduces the merge's force.

---

## STRUCTURAL FIX

### Sub-group A — Personal Arc Overload (RCPI1956)

The wedding betrayal with George is the right origin wound — but it needs to be compressed to two beats: the betrayal itself (fabricated bond revealed, public rejection) and the resolve (the private vow that this will never happen again). These two beats establish the wound and the protective armor Talia carries without requiring the grief-paralysis, the spiritual abandonment sequence, and the existential loneliness calculations that currently follow. The wound is established; the next priority is the bond premonition.

**Peak:** The near-drowning (Talia sinking and asking "Is this how I was meant to die?") is the correct peak — it is the Q1's highest-stakes beat and should function as the single accumulated crisis toward which all prior beats build. To reach this peak with the listener carrying a single focused thread, the intervening beats must be structured as a single unbroken arc: the bond premonition (his name triggers involuntary heat) → the dream encounter (ice-blue eyes, the man who treats her as capable of choosing) → the moon ceremony audacity (inspired by the dream-man's "take your fate into your own hands") → the punishment (Marcy retaliates) → the near-drowning (courage punished at its most dangerous). Bond awakening leads to dream courage, dream courage leads to punished courage, punished courage leads to surrender. The listener holds one question throughout: what happens when the bond pulling her forward collides with the world that keeps punishing her for trying? The spiritual desolation thread (beats 12-13 — existential abandonment, asking whether the Moon Goddess exists) should be folded into the near-drowning surrender rather than developed as a separate sequence — "Is this how I was meant to die? Mateless? Rejected? Alone?" already contains it.

**External trigger:** Nora pulls Talia from the water and immediately — before Talia has stopped shaking, before she has had time to sit with the near-drowning — extracts the towel-delivery promise. The near-drowning is the ending of one arc and the errand opens the next arc within the same breath. The world moves before the character can settle.

**Collision:** Talia approaches Damon's door carrying one question — whose are the ice-blue eyes from the dream? — and the listener's full attentional bandwidth is on this single question. The recognition fires at full force.

### Sub-group B — Parallel Track Overload (RCPI3562)

The mirror vision (beats 9-12) is the correct peak — the universe answering the question Talia was not supposed to ask ("Is there a future for me?") is the Q1's most emotionally charged beat. The crack in the mirror as physical proof and the immediate punishment (Marcy's slap, Edward dragging Talia away) is the correct immediate consequence.

**Peak:** The mirror's response — "a radiant silver wolf, then a dark powerful wolf emerging behind it, the image pulsing like a heartbeat" — is the single oracle confirmation. One confirmation source. This is the peak.

**External trigger:** After the peak beat, the very next beat must be an external-trigger beat — a second character forces the errand on the protagonist before she has had time to process what just happened (an order given, a task assigned on the spot, a physical pull back into motion). In RCPI3562, this beat is Anna's command at the Moon ceremony: "Talia works in the kitchen while privately wondering — 'Is it possible? Could there be someone here at the ceremony for me?' — before Anna forces her to deliver towels to Damon's room." The world moves — Anna's command, Marcy already establishing herself in Damon's room — before Talia can settle back into her servant-mode self-protective state. The towel delivery is forced before the mirror vision has been processed. The listener is holding one unresolved question: will the dark powerful wolf in the vision be the man she is about to find?

The cuts required: between the peak and the external-trigger beat, remove any beat that falls into either of two categories. (a) A beat where a secondary character appears to know something — a beat that opens an independent "what does X know?" track, requiring the listener to begin tracking a new information source alongside the oracle question. (b) A beat that switches POV to the mate. Both types belong in the base body, not in Q1. Keep only beats that move the protagonist physically or emotionally closer to the errand — beats where the world is pushing her forward, not beats where a new tracking thread is opened. Gideon's recognition (beat 15 — "Gideon's gaze on Talia is 'steady, almost reverent' — 'It wasn't anger in his eyes… it was recognition'"; listener state: "the listener now believes there is something cosmic at work beyond what Talia can see") is a type-(a) beat: the shaman appears to know something the story has not yet named, and the listener must now track a new "what does Gideon know?" thread alongside the oracle question. It should be removed entirely, or compressed into a single half-beat within the Marcy-slap scene so it does not generate an independent track. The Damon POV (beats 19-20 — "POV shifts to Damon at the temple — the most powerful Alpha in the realm catches a scent in the air (freesia, citrus) and his wolf immediately names it: 'That scent… that is the one of our fated mate'"; "Damon touches the cracked mirror — the frame pulses against his hand, his wolf howls confirmation — 'She was here. Our mate.'") are type-(b) beats: they switch POV to the mate before the merge. The listener does not need external confirmation from Damon's side within Q1; the mirror already provided the oracle confirmation. Damon's wolf confirmation should fire at the merge point — not before it. The fresh bruises beat (beat 21) should be cut. The surviving beats from this region are the bond stirring (beat 16 — "a warmth, a pull") and Talia's private dismissal (beat 17 — "Could I have a fated mate?! No. That was impossible."), which move Talia emotionally toward the errand without opening new external tracks.

**Collision:** Talia enters Damon's room holding one question — is the bond stirring she felt real? — and the listener holds the same single question. The scent recognition fires as the answer.

### Sub-group C — Sequential Arc Overload (RCPI5954, RCPI6240)

Both sub-group C scripts run a complete narrative arc — with its own peak, crisis, and aftermath — before the errand delivery. The listener finishes that prior arc and then begins the errand arc carrying the prior arc's unresolved threads alongside the errand context. The overload is sequential rather than simultaneous: these scripts do not open many threads at once; they close one arc incompletely and open a second.

For sub-group C scripts, the fix question is not "which threads to remove" but "how to compress the prior arc so it delivers its emotional payload without leaving threads open at the merge."

**Sub-group C / RCPI5954 (heroic rescue arc before errand delivery):**

The rescue arc is the script's actual opening emotional peak — the institutional betrayal (beat 12) is the Q1's most charged moment, and the unknown wolf's rescue is the arc's resolution. The problem is that the rescue creates an unresolved question (who is the black wolf?) that the errand arc cannot answer until the merge fires it. The fix: compress the post-rescue section into two beats that close out the rescue arc cleanly. (1) Talia wakes from the rescue, registers that she was saved by something extraordinary, and makes an active decision to bury the inexplicable pull she felt — not because it doesn't matter, but because "a wolfless omega cannot afford to ask questions about powerful wolves." This decision converts the open stranger-identity question into a deliberately sealed compartment: the listener now watches her bury the thread rather than watching it remain accidentally open. (2) Anna's errand assignment arrives immediately — before Talia has rested, before she has processed anything — and the listener carries her to the merge holding one active question: the compartment she just sealed. The collision fires when Damon's presence makes the compartment impossible to keep closed.

**Peak:** The institutional betrayal beat (beat 12) — when Talia learns the attack was orchestrated as a forced awakening ritual. This is the Q1's highest-stakes revelation and should function as the single accumulated crisis. Keep it. Everything after it should compress toward the errand arc without opening new threads.

**External trigger:** Anna's errand assignment fires before Talia has recovered — she is still physically injured, still processing the betrayal, still carrying the unidentified pull she felt toward the black wolf. The assignment catches her in an unresolved state and puts her in motion before she can settle.

**Collision:** Talia enters Damon's room carrying the pull she sealed away, the injury she is still recovering from, and the institutional betrayal she has not been allowed to process. When Damon's presence opens the compartment she deliberately closed, the listener holds both what she buried and what she is about to discover.

**Sub-group C / RCPI6240 (spy mission with proto-recognition before errand delivery):**

The Council scene is the Q1's structural problem and its strongest dramatic asset simultaneously. The scene is strong — Damon seizing her wrist, the mate heat, his wolf firing internally, the listener watching the recognition from both sides while Talia cannot feel it — and it should exist somewhere in the script. The problem is that it exists BEFORE the merge, discharging the recognition event the merge is designed to deliver.

The fix: move the Council scene out of Q1 and into the body of the script, where it can function as a pre-history that the listener learns about after Talia has already met Damon at the merge. The Q1 should establish only: Marcy's control (the coercion), Talia's wolflessness and hopelessness (the condition), and the errand assignment. The Council mission becomes backstory that the body reveals — "you were at the Council" — which retroactively charges the wrist scene rather than pre-discharging it.

If the Council scene must remain in Q1 (if the writer cannot restructure the body): the burial sequence (beats 16-21) must be compressed from six beats to one and a half. Talia seals the wrist burn in one beat — "she told herself nothing. Nobody grabs nothing on purpose." — and the letter announcing Damon's visit arrives immediately (the same day) rather than weeks later, giving the listener no time to settle into the burial before fate announces itself. The collision then arrives while the burial is still fresh, which increases rather than decreases the dramatic irony of her not connecting the visitor's name to the Council man.

**Peak:** The Council wrist-grab (beat 12) — Damon's wolf fires, the listener watches it from both sides. If this scene is kept in Q1, it IS the peak. Everything after it must compress toward the merge without burial beats that drain its urgency.

**External trigger:** Anna's errand assignment, arriving before Talia has connected "Alpha Damon" to the Council man. The trigger must fire before the wrist-heat fades from the listener's active attention.

**Collision:** Talia enters Damon's room carrying a wrist sensation she buried and a name she never connected to its source. The listener holds both: the wrist recognition the merge is about to repeat, and the name she is about to understand.

---

## TEMPLATE NOTE

RCPI3562 is clearly attempting a winning arc structure in which the listener receives visible evidence that two parallel arcs have supernaturally connected — Talia through the mirror's response, Damon through the scent recognition — before either character encounters the other in person. In the winning version of this arc, the oracle event generates ONE dominant forward question: how long before what the oracle confirmed becomes visible to the characters in proximity? The winning arc then delivers the characters toward a single physical encounter that the listener experiences as the oracle firing in real-time rather than in symbol.

What RCPI3562 does instead: after the oracle event (mirror vision), the writer opens two additional external confirmation tracks — the shaman's reverent recognition and Damon's wolf confirming the bond at the cracked mirror from his own POV. Each is a coherent story element in isolation. But each one opens its own forward question: what does the shaman know? What will Damon do now that his wolf has confirmed she is here? These questions do not deepen the original oracle question — they replace it with additional authentication questions. The listener finishes the Q1 tracking multiple confirmation sources rather than tracking a single confirmed bond toward its first proximity test.

The specific change needed: choose one confirmation channel and develop only that one. The mirror vision is the strongest — it uses Talia's own hand, her own question, the universe's response to the wrong person — and generates the richest dread-irony (she immediately dismisses what the listener knows is real). The shaman's recognition and Damon's wolf confirmation should not appear in Q1; they are redundant authentication layered over an already-confirmed oracle moment. Use the saved beats to develop the single physical consequence — the bond stirring Talia feels on the carriage ride home ("a warmth, a pull"), which she cannot explain and immediately suppresses. Deliver this one thread to the towel-errand merge. The listener arrives holding the mirror confirmation (the oracle, from outside) and the bond stirring (the physical signal, from inside) as two faces of the same question rather than as two separate tracks.

---

## RELATED FAILURES

**Premature core question resolution:** A Q1 that establishes one dominant forward question and then answers it too early — before the merge — leaving the listener without a forward-lean engine. The diagnostic distinction: premature resolution produces an empty channel (the question has been answered, nothing has replaced it); structural_constraint_early produces an overloaded field (too many questions, none dominant). The listener's experience is the inverse: in premature resolution the listener has too little to hold; in structural_constraint_early the listener holds too much.

**Character economy overload:** A Q1 that disperses the listener's attention by introducing too many named characters in rapid succession, each requiring attentional tracking of social relationships and threat assessments. The diagnostic distinction: character economy failure disperses attention through social architecture (who threatens whom, who knows whom); structural_constraint_early disperses attention through simultaneous emotional events (what is happening to Talia, what signals are arriving). A script can fail both ways simultaneously, but they require different fixes — character economy failure requires removing characters, structural_constraint_early requires removing event threads.
**grief_accumulation:** Both clusters produce a listener arriving at the merge without an active forward-lean engine, but through different mechanisms. Structural_constraint_early disperses listener attention across multiple competing question tracks of different types (bond premonition, supernatural contact, external threat, spiritual crisis) — the listener holds too much at once, and no single concern achieves dominance. Grief_accumulation does not proliferate question tracks; it repeats the same emotional register across many beats (loss, suffering, grief) until the listener becomes numb to it. The diagnostic question: is the listener overwhelmed by competing concerns (→ structural_constraint_early) or numbed by repeated beats in the same emotional key (→ grief_accumulation)?

---

### ROF — grief_accumulation

**BEAT PATTERN SIGNATURE**

The Q1 opens with a signal of hidden power and dramatic irony — the listener is given insider knowledge that the protagonist carries a concealed identity the world misreads. This opening irony is real and creates initial forward lean. But instead of crystallizing into a Damon-directed question, the arc expands backward through multiple life stages: childhood trauma and imprisonment, years of abuse, identity concealment, a first-mate recognition and formal rejection, and one year of aftermath. Each stage adds another loss to the listener's emotional register. The arc contains recognizable peaks — spiked alertness at mate recognition, moments of quiet joy at wolf identity — but none of these peaks opens a question about Damon or redirects the listener's urgency toward the merge. By the final beats, the listener holds only accumulated grief and a directionless passive question about when anything will change, arriving at the merge carrying the emotional weight of a completed arc rather than the anticipatory urgency of an uncompleted one. Pattern confirmed from one script — treat as provisional until a second script with this failure is found.

---

**BASE SCOPE**

ROF only. Confirmed by the beat table (base: "rof"). The failure is specific to the ROF base's requirement that the listener arrive holding a Damon-directed forward question.

---

**SEVERITY RANGE**

Single script at $9.01 CPI. This sits approximately $4–6 above the ROF winner range ($3.31–$5.03), indicating the failure creates substantial conversion drag rather than marginal loss. A base-only script (no PS) at this CPI level suggests the grief-accumulation pattern is actively costly. Range is provisional — cannot be confirmed until a second script exhibits this failure.

---

**FIX SCOPE**
Arc-level — the Midpoint and Pre-merge stages are dominated by a backward-facing arc of loss (mate rejection, years of aftermath) with no Damon-directed forward question; reorienting these stage sections to install one forward question requires structural reorganization across multiple beats.

---

**WHAT THIS FAILURE IS**

The writer builds a long biographical arc across multiple life stages. The Q1 covers childhood trauma and years of dungeon imprisonment, the wolf's late awakening and forced concealment, years of identity suppression under whispered social cruelty, a first-mate recognition, a formal public rejection, the discovery that the rejection was politically engineered, and one year of emotional aftermath. The intent appears to be maximum emotional investment: give the listener Talia's complete history so that whatever mate encounter follows carries the weight of everything she has endured. The accumulation is structurally disciplined — each beat genuinely adds something specific to Talia's portrait, and the rejection sequence is emotionally precise.

The problem is directional, not dramatic. Every addition to the listener's emotional register points backward toward a completed arc of loss rather than forward toward an uncompleted question about Damon. The strongest listener states generated by this Q1 — visceral hurt, cold anger, anguish, cold fury — emerge from the James rejection sequence and are oriented entirely toward James and Marcy. Damon is never named, positioned, or established as the listener's anticipated destination anywhere in the thirty beats. When the ROF base begins, Damon appears as a figure the listener has no specific context for. The kitchen slap reads as one more cruelty in a world that keeps punishing Talia, not as the opening beat of a collision the listener has been building toward.

The Q1 also extends past its own natural high point. The mate-scent recognition (beat 20) and rejection sequence (beats 21–24) constitute a complete emotional arc with a peak and closure. The Q1 continues for five more beats after this closure — covering the political betrayal, Marcy's announcement as Luna, ceremony avoidance, theological questioning, and a one-year coda — all of which descend from the rejection's emotional charge into calcified bitterness and passive resignation. The listener arrives at the merge holding "unresolved weight" with a single directionless question: when does this change, and who will be the agent of change?

---

**PS CONTRIBUTION**

No PS was used — this script ran as a base script without overlay. The absence of any PS means no priming mechanism establishes Damon as a destination and no forward question is installed before the Q1 begins. In a base-only script, the first beat is the listener's entire entry frame. Beat 1 establishes Talia's hidden power through narrator-delivered dramatic irony (the silver wolf, the Moon Goddess lineage), which is a real opening move — but without a PS establishing Damon's existence or the mate bond as a forward signal, the irony has no specific destination. The listener holds the secret (her hidden wolf) but has no frame for what it will collide with, and nothing in the Q1 provides that frame before the merge.

---

**EARLY WARNING SIGNAL**

**Primary routing signal (applies regardless of Q1 content):** Scan the full beat table for any beat whose listener_state or underlying_emotion annotation is directed at Damon, the mate bond between Talia and Damon, or an open question about who the Alpha is and what Talia's relationship to him will be. If no such beat exists anywhere in Q1 — if every forward-lean moment is oriented toward a past mate, a third party, a general supernatural question, or Talia's suffering alone — the script has grief_accumulation's root cause regardless of which surface variant (James arc, general wolflessness, spiritual crisis, accumulated oppression) it presents through. A Q1 that never installs a Damon-directed question cannot build the listener urgency the ROF base needs to fire. The three supplementary signals below confirm the pattern and identify the variant present in RCPI3324.

Three supplementary signals are identifiable from the beat table:

First: By beat 20 — the mate-scent recognition — the Q1's strongest forward-lean moment is generated by spiked alertness about James, not Damon: "the listener knows this is not going to be the reunion Talia has imagined through four years of college." This state expires within two beats as James rejects her. No equivalent alertness state directed at Damon is ever installed.

Second: The rejection sequence (beats 21–24) produces a chain of emotionally charged listener states — visceral hurt, cold anger, anguish, grim satisfaction — all entirely oriented toward James and Marcy. Each beat discharges urgency into a closed arc rather than building urgency toward an open one. Beat 24 ends in "grim satisfaction" when James also feels bond-snap pain: this provides a small emotional release on the James arc, further closing it out rather than opening a new question.

Third: Beat 29 ends the Q1 with a time jump — "one year after the rejection, Talia still avoids the packhouse" — landing in stasis. A time jump that arrives in the same passive register as the beats before it signals no forward question has been planted. The listener ends the Q1 holding the same grief state they occupied immediately after the rejection.

---

**WHERE IT BREAKS**

Arc stage: Pre-merge.

Beat type / position: Accumulation across beats 25–29. The break is not a single event but the cumulative effect of five consecutive grief-dominant beats with no forward-question counterweight installed in any of them.

What the beat is doing: The writer intends the post-rejection beats to complete Talia's emotional portrait — showing the full cost of the rejection, its political dimension, the spiritual collapse, and the year of survival that follows. The assumption is that maximum suffering maximizes the eventual payoff.

Character state impact: By beat 29, Talia has "learned not to want things" — distrust of everyone who claimed to have a plan for her, including the Goddess. She is not leaning toward any revelation. She enters the ROF base in a state that has no directional pull.

Listener state impact: The listener's dominant register at pre-merge is passive heaviness. They are holding Talia's accumulated losses — first mate, theological certainty, social belonging — with a single passive question about an unspecified future agent of change. This is empathy-based patience, not urgency-based forward lean.

---

**CHARACTER STATE CHAIN**

Before break: Talia has just smelled James's mate scent — "evergreen and blackberries" — and looked up to find herself facing the pack's future alpha. Sylvie surges forward eagerly, then immediately withdraws with the warning "Don't worry, Talia. I'll protect us." Talia is caught between the instinctive recognition of the mate bond and the certainty that something is going wrong. The underlying emotion is "the split second between hope recognized and something going wrong — Talia feels the mate-bond recognition but Sylvie's abrupt retreat signals danger before Talia can even process whether she is happy." She is braced for impact, in a state of suspended recognition.

At break: James pronounces the formal rejection by name — "I, James Thorne, future Alpha of the Blue River pack, reject Talia as my mate and Luna" — and Talia forces out "…I, Talia…accept your rejection" through the physical agony of the bond snap, managing her pain so James does not see her fully break. Two weeks later, she discovers Marcy has been announced as James's Luna as a political maneuver by Alpha Edward. The underlying emotion of beat 26 is "spiritual desolation — not just heartbreak but loss of belief that the Goddess is present or cares; the bright hope that sustained Talia through dungeon years and college has gone dark at the moment it was supposed to be fulfilled." Talia feels her "inner light dimming, fading, as though the Moon Goddess Herself were pulling farther away."

Compounding: Talia cries to Sylvie and asks "How could the moon goddess be so cruel? Has she forgotten about me? Did I do something wrong?" She continues to feel residual pain whenever James and Marcy are together. She cannot bring herself to attend the mandatory Alpha Succession and Luna ceremonies. The compound shame of rejection made public, combined with the obligation to witness her replacement, drives her into avoidance as survival. The one hope that sustained her through the dungeon years — the theological certainty that the Goddess had a plan — has collapsed into intimate self-questioning.

At merge: Talia enters the ROF base in a state of "cold, carried grief — not rage but a distrust of everyone who ever claimed to have a plan for her, including the divine authority she once anchored herself to." Sylvie remains her only companion. Her bitterness has calcified, directed at James, Marcy, and the Moon Goddess equally. She has no anticipation of change and no active lean toward any new encounter.

---

**LISTENER STATE CHAIN**

Before break: The rejection sequence generates a rapid succession of charged states — "spiked alertness" at Sylvie's warning, "visceral hurt" at James's contempt, "cold anger" at the formal rejection pronounced in legal language, "anguish" at the physical embodiment of rejection as bodily pain. These are strong states, but they are all oriented toward James and Marcy. The listener is holding a completed arc of betrayal, not a live question. The flicker of "grim satisfaction" when James also bends over in pain provides a small emotional release — the listener gets a partial payment on the injustice debt — which further closes the James arc rather than opening a new question.

At break: "Heaviness — the listener feels the specific weight of hope being extinguished not by one blow but by years of accumulation reaching a new floor; this is the lowest point of the Q1." The discovery that the rejection was political (beat 25) adds "cold fury — the listener now has the full villain architecture; the scale of what was done to Talia is clarified." But this fury has no specific outlet and no active mechanism for resolution. The listener holds fury at a system, not urgency toward a destination.

Compounding: "Heartbreak — the listener feels this as the most intimate suffering: not just pain from another person, but the loss of faith in the design she trusted; the question 'did I do something wrong?' is devastating in its smallness." The theological dimension of this beat converts outward-directed cold fury into inward-directed doubt — an emotional register that is even less forward-facing than grief. The listener experiences Talia's suffering as intimate and real but has no specific mechanism to watch for.

At merge: "The Q1 ends on unresolved weight — the listener is holding Talia's accumulated suffering and the single unanswered question hanging in the air: when does this change, and who will be the agent of change?" This is empathy without urgency — the listener cares deeply about Talia but is waiting rather than anticipating. They are not leaning toward any specific revelation; they are patiently holding the weight of everything she has lost.

---

**RECOVERY WINDOW**

The Q1 contains one genuine forward-facing moment that could serve as the launch point for the merge: beat 20, where Sylvie surges forward at the mate scent and then immediately withdraws with the warning "Don't worry, Talia. I'll protect us." The listener state here is "spiked alertness — Sylvie's warning is unmistakable; the listener knows this is not going to be the reunion Talia has imagined." This is an active forward-leaning state with a specific open question: why is Sylvie protecting them, what danger has the mate bond sensed, what does this warning mean for what comes next? If the Q1 ended at this beat or within two beats of it, the listener would arrive at the merge carrying a live question that Damon's presence can answer. Instead, the script runs ten more beats, discharging this question into a completed rejection arc and then a year of grief. The recovery window is the mate-scent warning beat — everything after it is irretrievable descent.

---

**WHY THIS STATE FAILS AT MERGE**

The ROF base's first entry moment — Marcy striking Talia in the kitchen with Damon present — requires a listener leaning toward a specific revelation about Damon: who he is, what his presence means, what the mate-bond recognition will feel like when it fires. The base is designed to detonate a question the listener has been holding. A listener who has never been given a reason to watch for Damon and who is holding grief from a completed relationship with James cannot supply the anticipatory urgency the kitchen slap requires. The slap lands as one more beat in a world that keeps punishing Talia — accurate and emotionally true — but not as the opening beat of a cosmic collision. Damon's presence in the room is neutral information to a listener who has no Damon-directed frame. The base's hand-extended scene, designed to fire as the answer to a live question, arrives into a listener who has no live question about him to discharge.

---

**SCRIPTS + EVIDENCE**

RCPI3324 — $9.01

Break beat (beat 26, what_happens): "The nightmare materializes: Talia's childhood torturer will stand as Luna and her rejector as Alpha, holding power over her life; Talia feels her 'inner light dimming, fading, as though the Moon Goddess Herself were pulling farther away.'" Listener state at beat 26: "Heaviness — the listener feels the specific weight of hope being extinguished not by one blow but by years of accumulation reaching a new floor; this is the lowest point of the Q1."

This beat demonstrates the failure mechanism precisely: the listener's dominant state has shifted from any forward urgency the Q1 ever held to retrospective grief. The discovery that Marcy will stand as Luna over Talia — the same torturer who defined her childhood — is not a planted question but a closed door. The Goddess-framework that sustained Talia has been publicly invalidated.

Accumulation evidence (beat 28, what_happens): "Even after the bond is severed, Talia continues to feel residual pain whenever James and Marcy are together; she cries to Sylvie and asks 'How could the moon goddess be so cruel? Has she forgotten about me? Did I do something wrong?'" Listener state at beat 28: "Heartbreak — the listener feels this as the most intimate suffering: not just pain from another person, but the loss of faith in the design she trusted; the question 'did I do something wrong?' is devastating in its smallness."

The question "did I do something wrong?" is not a narrative forward question — it is a character's internal collapse. The listener absorbs it as devastating intimacy, not as a mystery to pursue into the merge.

Final state (beat 29, what_happens): "One year after the rejection, Talia still avoids the packhouse; the bitterness has calcified — it is directed not just at James and Marcy but at the Moon Goddess for the shape of her fate; Sylvie remains her only companion." Listener state at beat 29: "The Q1 ends on unresolved weight — the listener is holding Talia's accumulated suffering and the single unanswered question hanging in the air: when does this change, and who will be the agent of change?"

The passive framing of the listener's question confirms the failure: a listener in an urgency-forward state holds a specific active question about what is about to happen. A listener holding a question about an unspecified future agent is waiting, not leaning.

---

**STRUCTURAL FIX**

Peak = The mate-scent recognition and Sylvie's warning at beat 20. Talia smells the mate bond, Sylvie surges forward and immediately withdraws: "Don't worry, Talia. I'll protect us." This is the Q1's highest-stakes live moment because it is the only beat that opens a question specifically relevant to the mate bond and its danger. The listener state — "spiked alertness" — is the correct pre-merge state. This is the peak beat to protect and to build toward.

External trigger = The beat immediately after the mate-scent recognition, before James has time to speak or reject, the world must move. A commotion from within the packhouse, an announcement of an arriving Alpha, Anna's voice summoning Talia to a kitchen task — any signal that forces Talia into motion before the rejection can land and close the question the warning just opened. The critical requirement: this trigger must interrupt the James arc before his rejection speech can complete. The listener's question ("what is Sylvie protecting us from?") must stay alive and unresolved through the trigger beat and into the merge. The James arc — however emotionally real — must not be allowed to close out and be replaced by grief before the base begins.

Collision = The ROF base entry — Marcy slapping Talia in the kitchen, with Damon present. The listener arrives holding the unresolved mate-scent warning and Sylvie's protective withdrawal. Damon's presence detonates the held question: this is what the warning was for, this is who the mate bond was signaling toward. The slap lands as the first beat of the collision the listener has been anticipating, not as confirmation of a cruel world they already know.

This fix requires structural surgery: the James rejection arc (beats 21–29) must be removed from the Q1 or compressed entirely to backstory narration. A single line of narration — "James rejected her without warning and chose Marcy instead" — can carry the backstory weight without generating the grief arc that closes out the listener's forward lean. The year of aftermath, however emotionally authentic, must not precede the merge.

---

**RELATED FAILURES**

power_destroyed: Both clusters produce a listener arriving at the merge in grief rather than urgency. The diagnostic distinction: power_destroyed has a single acute break event — a bond snap, a physical destruction on screen — that closes the listener's forward question within one beat; grief_accumulation has no single break event but a progressive emotional descent across many beats, each adding another loss layer without any one moment producing definitive closure. The question to ask: is there a beat where the listener's forward lean definitively collapses in real time, witnessed? If yes, power_destroyed. If the collapse is gradual and distributed across five or more beats, grief_accumulation.

altitude_collapse: Both clusters show listener urgency draining before the merge arrives. The diagnostic distinction: altitude_collapse requires a Damon-relevant peak — a moment where the listener's urgency is specifically directed toward Damon or the mate bond — followed by descent from that peak. In grief_accumulation, the peaks that occur are either not Damon-directed (all strong states in RCPI3324 are oriented toward James) or are immediately displaced by grief in the same or following beat. The listener never builds Damon-directed urgency to lose — they simply never build it. If the beat table shows a genuine Damon-relevant peak followed by descent, the cluster is altitude_collapse. If no such peak exists, the cluster is grief_accumulation.
**structural_constraint_early:** Both clusters show too much simultaneous content reaching the listener before the merge, but the mechanisms differ. Grief_accumulation stacks the same emotional register repeatedly — each beat adds another loss layer without new information, producing listener numbness from repetition. Structural_constraint_early opens multiple competing threads of different types simultaneously (past trauma, bond premonition, supernatural contact, external threat) — each requires different attentional tracking, producing listener overwhelm from competing concerns. The diagnostic question: does the listener feel numb from repetition of the same emotional beat, or overwhelmed by too many different concerns arriving at once? Numb → grief_accumulation. Overwhelmed → structural_constraint_early.

---

### ROF — premature_warmth_resolution

### BEAT PATTERN SIGNATURE

The arc opens with the protagonist already committed to the bond — the dangerous choice made under desperation rather than desire — and establishes forward urgency through survival anxiety, self-reproach, and shame. A flashback sequence then delivers the first contact between protagonist and mate, including beats of being seen, spoken to with care, marked, and physically sheltered with reverence. Rather than holding these warmth moments as unfinished promise, the arc continues into a present-tense arrival sequence where belonging is confirmed by public naming, shelter is confirmed by physical warmth, and a gesture of pure gentleness produces the collapse of the protagonist's last remaining defenses — all before the merge begins. The listener arrives at the base encounter having already received multiple versions of the payoff they were tracking: they have felt the warmth, the protection, the naming, and the tenderness. Forward urgency at the merge is reduced because the listener has already been delivered to the emotional destination. Pattern confirmed from one script — treat as provisional until a second script with this failure is found.

---

### BASE SCOPE

ROF (run-of-fate). Confirmed by the `"base"` field in the RCPI1937 beat table JSON.

---

### SEVERITY RANGE

CPI: $9.87 (single script). This is significantly above the ROF winner range, suggesting structural rather than marginal failure. A singleton cluster cannot establish a range, and recoverability cannot be assessed comparatively; the severity at this price point indicates the warmth delivery produces an urgency deficit severe enough to suppress conversion well below viable threshold.

---

### FIX SCOPE
Beat-level — specific warmth payoff beats (public naming, physical tenderness, belonging confirmation) are delivered before the merge; removing those payoff beats resolves the urgency deficit without restructuring the arc's shape or reducing the Q1's emotional investment.

---

### WHAT THIS FAILURE IS

The writer is working from an unusual Q1 premise: rather than the classic unknown-Omega-approaching-her-destiny arc, the protagonist has already agreed to the bond and is riding toward the mate's estate. This compressed starting position requires the Q1 to do double work — establish who Talia was before the consent (her suffering, her survival mode, her fear of hope) while simultaneously building forward urgency toward what the bond actually means in practice. The flashback structure handles the backstory; the arrival sequence is intended to handle the forward urgency. The failure is that the arrival sequence becomes a warmth delivery mechanism instead.

The warmth accumulates across three distinct phases. During the flashback (beats 9–15), Talia experiences being accurately perceived for the first time — "You're hurt. No, you're not. Come with me." — and something stirs in her chest, a warmth like a forgotten heartbeat waking up. She is then marked and physically lifted with reverence: placed in the trunk to be hidden until safe, handled as something sacred. Each of these beats deposits a version of the belonging payoff into the listener's emotional account. The return to the present temporarily restores tension (a buzzing phone, the fear of Red Moon Pack pursuit), but then dissipates that tension almost immediately through reassurance before the arrival sequence resumes its warmth delivery. Being named Luna Talia by the beta produces an emotional elevation beat. Finally, in the Moon Room, a gesture of pure gentleness — fingers brushing knuckles — produces the full collapse: "the listener understands exactly what that touch means to someone who has been handled only with violence." The listener has received the emotional destination.

The failure mechanism is distinct from altitude collapse, where a high-stakes dramatic peak is followed by descent. Here there is no single dramatic peak that falls; instead, warmth is distributed across the arc in accumulating deposits, and the final pre-merge beat functions as the culminating release of accumulated urgency rather than as a suspension point that requires the base to resolve. The listener does not experience a drop from tension to flatness — they experience a soft, progressive accumulation of warmth that arrives at a full payoff before the base has begun its work.

---

### PS CONTRIBUTION

This script ran without a PS: the `"ps"` field in the beat table is `"Base"`, indicating the ad used the base script directly with no promotional stinger. No PS extraction file exists for this script. The absence of a PS amplifies the warmth-delivery problem. A PS that established a forward-leaning question — an irony the listener was tracking, a threat the protagonist does not yet know about, a promise made by the universe rather than by any character — would have created an external question that the warmth beats could not fully discharge. The listener would arrive at each warmth beat holding a residual question from the PS, which keeps warmth from functioning as resolution. Without that external question, each warmth beat is its own complete release rather than a waystation toward something still outstanding. The Q1 bears the full burden of generating forward urgency, and instead it discharges it.

---

### EARLY WARNING SIGNAL

1. A flashback sequence that resolves its central question before returning to the present: when the protagonist's core fear ("can she trust him, will this be ripped away?") is answered inside the flashback through warmth beats rather than being brought forward as an unresolved question into the present timeline, the arrival sequence has no urgency to build on.

2. A public naming or welcoming beat before the merge — being addressed as Luna, being told "we're home" — that delivers the belonging resolution before the base's hierarchy has established her invisibility. The listener holds the belonging payoff when the base requires them to feel the belonging absence.

3. A final pre-merge beat whose listener_state annotation contains "warmth," "exhale," or "devastation and warmth at once." These signal that the listener has already received the payoff rather than being held in suspension before it.

---

### WHERE IT BREAKS

**Arc stage:** Pre-merge.

**Beat type / position:** Final pre-merge beat — a gesture of pure physical gentleness (a brush of fingers across knuckles) from a man the protagonist has known only as dangerous.

**What the beat is doing:** The writer intends this as maximum-stakes vulnerability — the protagonist's last defense collapsing, the listener feeling the weight of that collapse just before the merge begins. The intent is to heighten investment at the threshold.

**Character state impact:** The protagonist's defenses have been explicitly and fully dissolved. She is in bed, physically pressed against his warmth, having internally confessed that she wants him deeply. The emotional goal of her arc — safety, gentleness, being handled with care — has been briefly achieved before the base has begun. She does not enter the merge in survival-mode forward lean; she enters in provisional resolution.

**Listener state impact:** "Emotional devastation and warmth at once — the listener understands exactly what that touch means to someone who has been handled only with violence." This is an emotionally complete state. The listener has arrived at the understanding they were tracking and felt the payoff of that understanding. The base must now restart urgency from a reduced baseline rather than inheriting it from the Q1.

---

### CHARACTER STATE CHAIN

**Before break:**
Talia opens the Q1 in acute anxiety threaded with reluctant relief — she grabbed Damon's offer "like a lifeline, not from desire but because desperation erased hesitation" — and immediately moves into self-reproach, questioning whether she was "tricked by her own desperation." The bone-deep shame layered over exhaustion established in the Omega-origin beats (she has "so fully internalized her pack's verdict that she barely registers herself as a person") anchors the character in survival posture, holding invisibility as her settled reality. She distrusts even the concept of rescue as "fairy tale nonsense." The character state entering the pre-merge section is a survivor who cannot permit herself hope because hope has always been punished.

**At break:**
By beat 27, Talia has reached wordless trust: she "climbed into bed quietly, and pressed her body to his warmth" — a physical choice her body made before her mind could authorize it. When his fingers brush her knuckles, "the collapse of all remaining defenses in one small gesture" occurs. The character's forward-lean has resolved: she is no longer in survival posture but has made the most vulnerable physical choice of the arc. The underlying emotion at the break beat is "the collapse of all remaining defenses — she has no armor against gentleness; cruelty she knows how to endure, but kindness breaks her open." The emotional goal of her arc is briefly achieved.

**Compounding:**
Multiple warmth beats across the Q1 progressively advance the character toward this resolved state before the final break. In the flashback, Damon's voice makes Talia "feel seen and safe for the first time in years; her fear pauses, as if listening to him" (beat 13) — a state of terrified surrender to safety. Being lifted "like she was something sacred and placed her in the SUV trunk to shield her" (beat 15) takes fragile trust its first real step. Being publicly named "Luna Talia — welcome home" by Caden (beat 21) produces "impostor shame so acute it overwhelms" in the character — but the naming is real, the belonging is conferred, and the listener receives it regardless of Talia's internal resistance. Each compound beat advances the protagonist toward provisional resolution.

**At merge:**
Talia enters the merge in bed, physically close to Damon, having confessed internally that she wanted him "deeply." She is not in the servant posture the ROF base requires — eyes down, body compliant from habit, invisible by training. She has been named, sheltered, and touched with care. The invisible Omega status the base's kitchen or towel-delivery entrance depends on cannot coexist with the character state the Q1 has produced.

---

### LISTENER STATE CHAIN

**Before break:**
The listener opens holding "the tension of a choice already made — will she regret this?" and moves through "unsettled curiosity" (what was she escaping that made this dangerous stranger preferable?), "calibrating the danger" (this is no ordinary Alpha, and she is alone with him at close range), and "lean-in curiosity" (what would it take for her to become that princess?). The "tension of unearned grace — is this real, or will it be ripped away?" at beat 6 and "rooting for her to let herself hope, while dreading what happens if she does" at beat 8 are productive suspension states: the listener is inside the not-yet, holding something unresolved.

**At break:**
The listener state at beat 27 is "Emotional devastation and warmth at once — the listener understands exactly what that touch means to someone who has been handled only with violence." This is an emotionally complete state. The listener has understood the significance of the gesture, felt the payoff of that understanding, and arrived somewhere. Forward urgency does not survive an "emotional devastation and warmth at once" beat that has no interruption or complication following it; the listener has received the resolution.

**Compounding:**
Beat 13 delivers "Emotional exhale — the listener breathes with her into this unfamiliar warmth." Beat 15 delivers "Warmth and protectiveness — a man who handles her with reverence when she has known only roughness." Beat 18 momentarily restores urgency: "Sudden alertness — danger may be closing in on the fragile safety she's only just allowed herself to feel." But beat 19 ("Bittersweet — the listener wants her to believe him and understands exactly why she can't") partially discharges that alertness rather than escalating it. Beat 21 delivers "Emotional elevation — the listener wants her to accept this." Each annotation signals receipt of something — an exhale, warmth, elevation — rather than suspension in the absence of it.

**At merge:**
The listener arrives holding warmth, protectiveness, and an "emotional devastation and warmth" payoff. The ROF base's kitchen entry — Marcy strikes Talia in front of witnesses — requires the listener to feel Talia's invisible Omega status as a source of urgency: she is unprotected, easily violated, not yet visible to the hierarchy as what she is. That urgency depends on the listener holding the gap between her true status and how the world treats her. This listener has already been delivered the true-status side of the gap in full: she is named, sheltered, and touched with care. The base's violence must restart urgency from a warmth baseline, which demands more from the base than the ROF structure provides.

---

### RECOVERY WINDOW

The warmth payoff at beat 27 (the gentle touch) is irreversible as a listener experience — the payoff has landed and the beat is the final Q1 beat. Recovery within the existing arc requires beat 27 to be interrupted before the listener can settle into it: a sound from outside the Moon Room, a change in Damon's posture, an arrival of new information that forces his attention away before the warmth can complete as resolution. Without that interruption, the gentle touch functions as an arrival rather than a waystation. The earlier compounding beats (13, 15) could be re-registered rather than removed: rather than ending on "Emotional exhale" or "Warmth and protectiveness," these beats should produce the specific vertigo of unfamiliar safety in someone with no framework for it — something closer to "the listener holds this moment with her, knowing she has no way to trust it yet." The warmth is real; the exhale is premature. The recovery is to make warmth produce dread of its loss rather than its receipt.

---

### WHY THIS STATE FAILS AT MERGE

The ROF base's entry point — the kitchen slap (Marcy strikes Talia in front of witnesses) or the towel delivery (Talia walks in on Damon and Marcy) — requires the listener to be inside Talia's invisible Omega status: unprotected, easily violated, her true status unknown to the hierarchy. The listener's urgency runs on the gap between what she is (fated mate, destined Luna) and what the world treats her as (disposable servant). That gap is the engine the base runs on.

This cluster delivers the wrong side of the gap before the merge. The listener has received: Damon marking her in the snow as his mate, a beta publicly naming her Luna Talia at the estate entrance, Damon sheltering her with physical reverence, and a gesture of pure gentleness that breaks her last defenses. When Marcy strikes Talia in the kitchen, the dramatic irony that should power the scene — the listener knowing what Marcy does not — is replaced by a structural discontinuity: Marcy is slapping a woman who was named Luna Talia by Damon's own beta at the estate gate, before whom Damon was tender in his own Moon Room bed. The violence registers as incongruous rather than unjust, because the listener cannot hold the warmth-delivered reality and the cold-servant-hierarchy reality as compatible frames for the same story. The urgency gap the base needs to open is already closed.

---

### SCRIPTS + EVIDENCE

**RCPI1937 — CPI $9.87**

*Break beat (beat 27):*
What happens (verbatim from beat table): "He reaches over — just a brush of his fingers across her knuckles. That is what does it. Not his voice. Not the bed. The touch. Because no one had touched her gently in years."
Underlying emotion (verbatim): "The collapse of all remaining defenses in one small gesture — she has no armor against gentleness; cruelty she knows how to endure, but kindness breaks her open."
Listener state at break (verbatim): "Emotional devastation and warmth at once — the listener understands exactly what that touch means to someone who has been handled only with violence."

*Compounding warmth beat 13 (flashback):*
What happens (verbatim): "His voice makes her feel seen and safe for the first time in years; her fear pauses, as if listening to him. Something stirs in her chest — not quite her wolf, but a flicker, a warmth, like a forgotten heartbeat waking up."
Listener state (verbatim): "Emotional exhale — the listener breathes with her into this unfamiliar warmth."

*Compounding warmth beat 15 (flashback):*
What happens (verbatim): "He lifted her like she was something sacred and placed her in the SUV trunk to shield her — not because she was cargo, but to hide her until it was safe."
Listener state (verbatim): "Warmth and protectiveness — a man who handles her with reverence when she has known only roughness."

*Compounding belonging beat 21 (arrival):*
What happens (verbatim): "Caden, Damon's beta, names her 'Luna Talia — welcome home.' The word wraps around her like enchantment, unreal, undeserved. An Alpha's Luna is not a princess — she is a queen."
Listener state (verbatim): "Emotional elevation — the listener wants her to accept this; the gap between who she is and who she now is told she is creates productive tension."

*Tension spike that was not sustained (beat 18):*
What happens (verbatim): "Damon's phone buzzes; he ignores it without flinching. Talia's heart skips — who was calling? Had the Red Moon Pack discovered her escape?"
Listener state (verbatim): "Sudden alertness — danger may be closing in on the fragile safety she's only just allowed herself to feel."

This demonstrates the full failure pattern: beat 18 opens a threat that could have driven the Q1 toward its merge on a note of unresolved danger, but beats 19–21 immediately resolve the threat through reassurance and belonging delivery, and beats 26–27 complete the warmth payoff. The listener's alertness is opened and closed within three beats, leaving warmth as the final pre-merge state.

Character-action verification: Every character-action pairing above is verified against the verbatim beat table. Damon's finger-brush is stated in the beat table as "a brush of his fingers across her knuckles." Damon lifting Talia is stated as "He lifted her like she was something sacred and placed her in the SUV trunk to shield her." Caden naming Talia is stated as "Caden, Damon's beta, names her 'Luna Talia — welcome home.'" Talia pressing her body to his warmth is stated in beat 26 as "climbed into bed quietly, and pressed her body to his warmth." All pairings verified against source.

---

### STRUCTURAL FIX

The failure is a warmth payoff delivered as the final pre-merge beat, compounded by warmth deposits across the arrival sequence. The fix addresses both the culminating break beat and the lost tension spike at beat 18.

**Peak:** The correct peak beat already exists in this arc: beat 18, where Damon's phone buzzes and Talia's heart spikes — "Had the Red Moon Pack discovered her escape?" This produces "Sudden alertness — danger may be closing in on the fragile safety she's only just allowed herself to feel." This is the right type of peak: a threat signal arriving at the exact moment of fragile, newly-established safety, which tells the listener that safety can be ripped away before it is confirmed. The peak beat should be developed rather than defused — it should escalate (Damon goes cold, his body changes register, his alpha-mode activates) rather than receive a reassurance from him. "Don't worry, my pet. No one can hurt you ever again" (beat 19) is the wrong response because it delivers warmth in direct answer to the threat, discharging the alertness.

**External trigger:** The beat immediately after the peak must show the world moving before the character or listener has time to settle into safety. Damon does not reassure; instead, something external forces a shift. Possibilities grounded in what the arc has already established: Damon receives a second call and this time answers in a clipped, alpha register that Talia cannot fully hear — and his expression when he ends the call is not the softness she has begun to recognize; OR the SUV slows before the gates and a pack scout approaches Damon's window with news that requires him to harden before the welcome can happen; OR the arrival at the estate is marked by an atmosphere of controlled tension among the pack that tells Talia this household is not the safety she was hoping for. The function of this beat is: the world moves in a direction that holds warmth as conditional and threatened, not delivered.

**Middle span (beats between external trigger and merge):** After the external trigger beat, every beat between that point and the merge must be tested against one rule: does the listener state annotation contain "exhale," "warmth," "elevation," "acceptance," or "relief"? If yes, that beat is delivering warmth as arrival rather than holding it as conditional; cut it or rewrite it so the listener state becomes "vertigo of unfamiliar safety — she has no framework for this and no way yet to know if it can be trusted" or "dread of loss rather than receipt." Applied to RCPI1937: beat 21 — what happens (verbatim): "Caden, Damon's beta, names her 'Luna Talia — welcome home.' The word wraps around her like enchantment, unreal, undeserved. An Alpha's Luna is not a princess — she is a queen"; listener state (verbatim): "Emotional elevation — the listener wants her to accept this; the gap between who she is and who she now is told she is creates productive tension" — triggers the rule on "elevation" and must be cut or rewritten. Belonging cannot be publicly conferred and received by the listener before the merge hands the character into the base's hierarchy where that belonging is invisible. Beats 23–26 in RCPI1937, by contrast, do not trigger the rule: their listener states are "Suspended tension — the listener waits with her in the uncertainty about what he expects," "Sensory pull — the listener is drawn in alongside her," "Intimate tension — the crux of the night; the listener leans in," and "Held breath — waiting for what comes next, afraid to move." These are forward-lean states — the listener is still watching, still waiting, not yet arrived. They are permitted in the span. Beat 27 (the gentle touch; listener state verbatim: "Emotional devastation and warmth at once — the listener understands exactly what that touch means to someone who has been handled only with violence") triggers on "warmth" and is the break beat itself, already addressed above. The only beats permitted in the span between the external trigger and the merge are beats that sustain or escalate the threat signal, or beats that show the character in forward-lean survival posture — still braced, still watching, not yet arrived. Any beat whose function is reassurance, belonging confirmed, or safety received belongs after the base has done its work, not before the merge begins.

**Collision:** The merge scene. The listener arrives holding the phone-call fear, Damon's hardened-alpha register, and Talia's fragile hope still suspended in the not-yet. The base's kitchen slap or towel delivery lands on a listener who is tracking whether safety is real — which is the correct incoming state for the ROF base to begin its work of complicating and ultimately confirming what is real.

For the compounding warmth beats in the flashback (beats 13, 15): register-adjustment rather than removal. Beat 13 (being seen and safe for the first time) should produce vertigo of unfamiliar safety rather than exhale — "the listener holds this moment with her, knowing she has no framework for it and no way yet to know if it can be trusted." Beat 15 (being lifted and hidden in the trunk) carries a dual register that the arc does not exploit: being sheltered is warmth, but being hidden in a trunk is also concealment, a signal that being his mate is dangerous and cannot yet be public. The listener should hold both registers — warmth and threat — rather than warmth alone.

---

### RELATED FAILURES

**Altitude collapse:** In altitude collapse, the arc builds to a defined dramatic peak and then descends through beats of lower intensity — the listener feels the drop from high stakes to resolution. In premature warmth resolution, there is no single dominant peak followed by descent; warmth accumulates softly across multiple beats without a climactic rise-and-fall structure. The diagnostic signal: if the beat table shows a sustained dramatic peak followed by clearly lighter beats, that is altitude collapse. If it shows progressive warmth accumulation with no dominant peak and a warmth-payoff beat as the final pre-merge beat, that is premature warmth resolution.

**Premature mate recognition:** When the listener learns the bond or mate identification too early in the arc, forward urgency collapses because the central dramatic question — will they recognize each other? — is answered before the merge. Premature warmth resolution is a different failure: the bond may be established early without this being the primary problem. What this cluster identifies is not the timing of recognition but the delivery of emotional payoff — warmth, belonging, safety received — before the merge. A script can establish the bond early and still hold the listener in urgent suspension if the warmth is not yet delivered. The diagnostic distinction: recognition failure produces an information collapse; warmth resolution produces an emotional satisfaction collapse.

---

### ROF — power_test_failure

### BEAT PATTERN SIGNATURE

The arc opens on a protagonist whose supernatural power — her wolf — is the explicit central unknown activating listener investment. A formal test occurs: the arc deliberately stages a moment where the power should manifest (a ritual, fire, an extreme physical threshold) and the protagonist herself checks for it mid-event. The result is unambiguous. The power does not appear, and the negative verdict is delivered on-screen with deliberate ironic force — not merely implied, but confirmed through the protagonist's own internal check at the moment of maximum primed expectation. A partial recovery follows, introducing a new external mystery and a different forward-lean vector, but the original power question — "does she have it?" — was definitively answered before recovery begins. The listener arrives at the merge carrying the knowledge of absence rather than the tension of an unresolved question. Pattern confirmed from one script — treat as provisional until a second script with this failure is found.

---

### BASE SCOPE

ROF (run-of-fate). The "base" field in RCPI3223's beat table JSON reads rof. No other scripts in this cluster.

---

### SEVERITY RANGE

Single script: $7.97 CPI. This places the failure at the higher-cost end of Q1 failures — not catastrophic, but expensive enough to signal a structural problem rather than a marginal one. No range can be established from one script; the figure should be treated as a provisional data point until a second script with this mechanism is found.

---

### FIX SCOPE
Beat-level — the definitive negative verdict on the protagonist's power is delivered at one specific beat inside the fire ritual; restructuring that beat to leave the power question ambiguous (something stirred, but was it the wolf or dying?) rather than answered definitively resolves the forward-lean failure without changing anything else in the arc.

---

### WHAT THIS FAILURE IS

The writer's intent is ambitious. The design stages a crucible event — a fire ritual that tests the protagonist's supernatural nature at mortal stakes — so that the listener experiences the power question at maximum intensity before the mate enters. If her wolf was ever going to appear, it should appear here, while her body is literally being destroyed. The logic is structurally sound, and the beats through the ritual arc build genuine investment: humiliation, moral outrage, a planted seed of the mate's name, an involuntary physical response she cannot explain, a vision of the Alpha during near-death, and finally a deliberate choice to throw herself into the fire. The listener arrives at the ritual's climax fully caught and primed for transformation.

The failure arrives at a single beat. Inside the fire, the protagonist registers something shift inside her, wonders if her wolf is finally awakening — and immediately understands that what she is feeling is her organs melting. This is not an ambiguous beat. The arc stages a check, delivers a clear negative result, and wraps it in the darkest possible irony. The listener registers the verdict as fact: she has no wolf. Whatever she is, the fire did not awaken her. The question that was the arc's primary tension driver is answered definitively at the arc's highest-stakes moment, in exactly the wrong direction.

A partial recovery follows. She survives (mystery: how?), discovers the pyre torn apart with massive claw marks and scattered fur — evidence that something enormous intervened — sees Damon arrive, and eventually approaches his room at night, arriving at a genuine cliffhanger. These beats do real work, and the listener's engagement meaningfully recovers. The Q1 closes on functional tension. But the recovery works around the power question rather than restoring it. The listener's forward-lean into the merge is grounded in the mate-recognition dynamic and the social-romantic impossibility (slave watching royalty claim what she cannot want), not in the supernatural question that occupied the arc's most extreme beats and then was definitively closed.

---

### PS CONTRIBUTION

The PS amplifies the failure by making the power-awakening mechanism explicit before the Q1 begins. The PS's fourth move states verbatim: "The only way to awaken the beast inside me was to burn for him." This is the load-bearing promise — burning is the mechanism, the beast (her wolf) is the intended result. The PS then delivers the act in compressed past-tense fragments ("So I did. Naked. Screaming. On fire.") and closes with "And now he's coming" — implying, through past-tense narration, that the mechanism worked.

The listener enters Q1 primed with a specific contract: burning will awaken her wolf. When the fire ritual stages exactly this moment and beat 11 delivers a negative result — the wolf does not awaken, it is her organs melting — the listener holds two incompatible pieces of information: the PS said burning awakened the beast, the Q1 showed it did not. A winner arc would use this gap to create productive irony. Here it creates confusion the Q1 cannot fully resolve. The PS's specificity about the mechanism is what makes the mechanism's on-screen failure so damaging: a more elliptical PS would have left the listener less certain about what to expect, and the negative result would have been less deflating. Because the PS names burning-as-wolf-awakening explicitly, the beat that tests exactly this and returns a negative verdict lands as a contract break rather than a story complication.

---

### EARLY WARNING SIGNAL

1. A power-check beat appears inside the climax rather than leaving the climax open. The protagonist's internal question ("is my wolf awakening?") during the fire ritual is a monitoring beat nested inside the arc's highest-stakes moment. In winner arcs, the power question is held open at the climax — not monitored and answered. A power-check-with-immediate-internal-resolution inside a scene that should be creating maximum unresolved tension signals the arc is about to close a question it should leave open.

2. The negative result is delivered with ironic humor. The listener state at the break beat is verbatim: "devastation edged with dark humour — the worst punchline imaginable, and it lands." Dark irony at a power-test moment signals the arc has inverted the expected emotional register. Power questions at their climax should generate suspense or dread; ironic comedy closes questions rather than deepening them. When a listener's response to the power-test moment is "darkly funny," the question has been resolved, not suspended.

3. The recovery arc introduces a different mystery to replace the one it just closed. After the power test fails, the arc immediately pivots to a new question (whose wolf saved her? — claw marks, scattered fur, broken pyre). Substituting a new question for the closed one is a structural signal that the original question was resolved too early and the arc is compensating with a new hook rather than restoring the original.

---

### WHERE IT BREAKS

Arc stage: Midpoint — inside the fire ritual sequence, after the protagonist has thrown herself voluntarily into the flames and is experiencing physical destruction.

Beat type / position: Internal-check beat — the protagonist actively monitors whether her power is manifesting and receives an immediate, unambiguous answer.

What the beat is doing: The writer intends this as the crucible moment — maximum suffering, maximum stakes, the precise condition under which the power should emerge. The intent is to hold the power question open at peak tension. The actual effect is to close the question by having the protagonist conduct and complete the test on-screen, within the scene, before any external evidence can carry the question forward.

Character state impact: The protagonist's forward-lean through the fire is grounded in the possibility of awakening. Once the internal check delivers a negative result, her forward-lean loses its supernatural vector. She continues forward — survival, approaching Damon — but from confirmed powerlessness rather than unresolved potential. Her self-understanding shifts from "something might be awakening" to "I am dying of organ failure."

Listener state impact: The listener held the power question as a source of urgent suspense through ten beats of escalating stakes. At the break beat, the question is answered. The listener's urgency does not vanish — they remain invested in her survival and the mate dynamic — but the specific suspense of "will she awaken?" is replaced by the weaker question of "why is she alive given that she didn't?" The forward-lean narrows.

---

### CHARACTER STATE CHAIN

**Before break:**
Talia enters the ritual arc in layered degradation — drugged, stripped, thrown to the ground at the base of the Moon Goddess statue, made a ritual object for Edward's political ambitions. Beneath the humiliation, something stranger is active: her body is responding to something she cannot name, desire rising from her skin at the moment of near-death, "reaching toward something she has no language for" (beat 5). The vision of Damon during loss of consciousness crystallizes this pull — "not madness but the first moment she has ever felt named and claimed" (beat 8). She throws herself into the fire not from despair but from ecstatic self-surrender: "her body acts from a certainty her mind cannot yet articulate, as if it knows it will not truly die" (beat 9). Her forward-lean through the fire is grounded in recognition — she is burning toward something real, toward him.

**At break:**
Inside the physical destruction, something shifts inside her — she wonders if her wolf is finally awakening, then immediately understands: it is her organs melting. The underlying emotion in the beat table is verbatim: "Bitter, darkly ironic despair — even in this transcendent moment, the cruelest joke lands. The one thing she has hoped for her whole life turns out to be her death." Her forward-lean collapses from supernatural awakening to biological shutdown. She has conducted the test at the moment of maximum stakes and received the definitive negative result.

**Compounding:**
She "dies" — floating in darkness, in "strange ecstasy of pain mixed with pleasure, thinking death may be better than the hell she has been living" (beat 12). She then wakes in the dirt not dead, in "stunned, tentative wonder at her own continued existence — terrified, fragile gratitude she cannot quite hold" (beat 13). The claw marks and scattered fur partially restore forward-lean as a mystery, and Damon's arrival triggers involuntary recognition ("magnetic recognition that arrives before understanding," beat 17). But her speculation about the Moon's long silence and "maybe there is a reason. A readiness she cannot name" (beat 22) is tentative and self-doubting — not the activated supernatural awareness the arc built toward. Her approach to Damon's room is driven by the bond pull, not by any internal power she is aware of possessing.

**At merge:**
Talia arrives at Damon's doorknob in "final surrender to the pull — not recklessness, but the gravity of the bond drawing her body forward while her mind still hesitates at the edge" (beat 26). She is a confirmed wolfless slave following an unnameable compulsion toward an Alpha who arrived to claim someone else. Her state is forward-leaning but entirely externally powered — the bond pulling her, not any supernatural resource of her own. She opens the door at beat 27, and the cliffhanger lands, but her character state at merge is confirmed powerlessness approaching something larger than herself.

---

### LISTENER STATE CHAIN

**Before break:**
The listener enters the ritual sequence carrying "dread and moral disgust" (beat 4) and the planted weight of Damon's name. The beats escalate in a clean sequence: "disorientation shading into fascination — the bond is making itself felt even before she knows it exists" (beat 5), "dread at the edge of despair — is she going to die here, in this dirt, for someone else's ritual?" (beat 6), then revelation as the vision appears (beat 7: "listener leans forward"), and full catch at beat 8: "if this is the bond, then all her suffering has been a prelude. Listener cannot look away." By beat 9, when she chooses the fire, the listener is in "shock that reframes everything — she chose this. The act is both horrifying and strangely triumphant." The listener enters beat 11 primed for transformation, expecting the mechanism the PS promised.

**At break:**
The listener state at beat 11 is verbatim from the beat table: "Devastation edged with dark humour — the worst punchline imaginable, and it lands." The PS primed the listener to expect the wolf to awaken through fire; the beat table delivers the opposite result with deliberate irony. The listener's forward-lean toward the power question is closed — they hold the answer. What remains is the survival question, which is a weaker pull than the power question was.

**Compounding:**
The listener moves through "aching, protective sorrow — what kind of life makes a girl welcome death?" (beat 12), then "relief mixed with urgent curiosity — how is she alive? What saved her?" (beat 13), then "mystery fully activated — whose wolf? The listener suspects but cannot be certain" (beat 14) as the pyre evidence arrives. The recovery arc meaningfully rebuilds engagement: "recognition pleasure — they are meeting, even if she does not know it" (beat 17), "electric tension — he found her" (beat 18), "full hook — the bond is real, it is here, and listener is completely locked in" (beat 19). The listener is reengaged, but the engagement has migrated from the power question to the mate-recognition dynamic and the social-romantic conflict.

**At merge:**
The listener arrives at beat 27 in "suspended at the threshold — the moment before everything changes" shifting to "snap of dread — the setup is perfect for devastation." This is genuine forward-lean. But it is powered by the mate-recognition dynamic and the coming devastation (Damon is not alone), not by the power question. The listener knows she has no wolf, and the merge encounter will not resolve that. The suspense is interpersonal and situational — a narrower hook than the supernatural question the arc spent its most extreme beats building toward and then closed.

---

### RECOVERY WINDOW

The failure is not structural at the macro level — the Q1 recovers significantly, and the cliffhanger functions. The specific recovery window is beat 11 itself: the verdict must be made ambiguous rather than definitive. If the protagonist registers something shifting inside her during the destruction, cannot identify what it is, and the question remains open — "is that her wolf, or is that death?" — the forward-lean survives through the survival beats and arrives at the merge still active. The arc's dark humor (the worst punchline) signals that the writer chose to close the question with irony rather than hold it open. The alternative is to hold the question exactly at that beat: she feels something she cannot name — and the not-knowing drives the urgency into survival and merge. The recovery arc that follows (claw marks, Damon's arrival, her new sense of readiness) would then function as evidence feeding an open question rather than as compensation for a closed one.

---

### WHY THIS STATE FAILS AT MERGE

The ROF base's entry point — whether the kitchen scene (Marcy slaps Talia) or the towel delivery (Talia finds Marcy with Damon) — requires the listener to arrive holding an unresolved supernatural question about the protagonist. The base's power comes from the listener's awareness that these two people are cosmically bound while neither knows it — the mate bond operating invisibly, about to be made visible. The forward-lean into the base is the listener waiting for the moment Damon's wolf overrides his social context and registers what she is. That forward-lean requires the listener to hold genuine uncertainty about what she is.

RCPI3223's listener arrives at the ROF base entry knowing Talia has no wolf — the test was staged and the answer was delivered on-screen. The question of whether the bond will register is still live, but it is one-sided. The listener knows she cannot generate recognition from her side. The forward-lean question has narrowed from "when do they recognize each other?" to the more specific and more uncertain "what does his wolf do when it encounters someone who has no wolf but who is cosmically his?" This is a less taut question because the mystery of her nature has been foreclosed on her side. The ROF base's kitchen moment or towel moment works best when the listener holds maximum uncertainty about both parties' supernatural states and the magnitude of what is about to collide. RCPI3223 delivers partial certainty that reduces the width of the ironic gap the base needs to operate.

---

### SCRIPTS + EVIDENCE

**RCPI3223 — CPI $7.97**

Break beat (beat 11, verbatim from beat table):

"Something shifts inside her — she wonders if her wolf is finally awakening, then immediately understands: it is her organs melting."

Underlying emotion (verbatim): "Bitter, darkly ironic despair — even in this transcendent moment, the cruelest joke lands. The one thing she has hoped for her whole life turns out to be her death."

Listener state at break (verbatim): "Devastation edged with dark humour — the worst punchline imaginable, and it lands."

What this demonstrates: The protagonist actively checks for her wolf during the fire ritual — the precise moment where the power question should be at maximum unresolved tension — and the beat table delivers a clear negative result with an ironic frame. The check is conducted by the protagonist herself; the answer arrives immediately; the listener holds it as fact. This is the distinguishing mechanism of this failure pattern: not the absence of power throughout the arc (pure_victimhood) nor the presence of power that is then stripped (power_destroyed), but a formal test conducted by the protagonist, returning an explicit on-screen negative verdict.

Supporting context — what precedes the break (beat 9, verbatim):

"For the first time she understands what her heat has been for — this Alpha, in the fire. She rips herself from Edward's grip and throws her body into the flames as an offering."

Listener state: "Shock that reframes everything — she chose this. The act is both horrifying and strangely triumphant."

The listener enters beat 11 primed for transformation — she chose the fire deliberately, the vision was real, the act was an offering. Beat 11's negative verdict therefore lands against maximum primed expectation. The PS reinforced this expectation with its explicit contract (burning awakens the beast). The combination of PS contract and arc priming means the negative verdict at beat 11 hits with maximum deflating force rather than operating as a manageable mid-arc complication.

---

### STRUCTURAL FIX

**Peak** = the fire sacrifice beat (beat 9): the protagonist throwing herself voluntarily into the flames as an offering, understanding for the first time what her heat has been for. This is the arc's highest-stakes moment — maximum commitment, maximum stakes, listener fully caught. The peak beat is functioning correctly and should not be changed.

**External trigger** (immediately after the peak — currently absent): The arc currently follows the peak with physical destruction beats and then an internal power check (beat 11) that answers the power question from the inside. The fix is to introduce an external trigger between the peak and the destruction sequence — something in the world moves before the protagonist has time to settle into what is happening to her body. Specifically: a sound from a direction outside the pyre (a howl at a distance, something that cannot come from Edward or anything present at the ritual), a change in the fire itself that the protagonist cannot explain internally (the flames shift direction, the heat alters, something external responds), or a sudden silence that is more wrong than the noise was. The critical requirement is that the trigger comes from outside the protagonist — it is not her internal check, not her body's report on itself, but the world responding before she can ask the question. The listener now holds an unresolved external event alongside the survival question, entering the recovery arc with two open threads rather than one closed one.

**Survival beats (beats 12–18) — what to cut:** Cut any beat between the external trigger (beat 11) and the collision (merge) where the protagonist internally assesses her own supernatural state and reaches any conclusion — however tentative. Specifically: any beat where she monitors for her wolf, registers its absence, or settles into a self-diagnosis of confirmed powerlessness belongs elsewhere. Physical destruction and survival beats are acceptable in beats 12–18 only if the protagonist's attention remains directed outward — toward the unexplained external trigger, not toward her own body's verdict on itself. The test: if the beat ends with the protagonist knowing more about what she is than she knew at beat 11, cut it or rewrite it so the new knowledge comes from the external world, not from internal monitoring.

**Collision** = the ROF base entry (kitchen or towel delivery). With an external trigger that was not explained during the Q1, the listener arrives at the merge still holding the open question of what responded when she burned. When Damon enters or they encounter each other in the base, the listener's active hypothesis ("his wolf felt it at a distance") is available to charge the encounter with significance that extends beyond the social-romantic conflict. The connection between what happened at the pyre and what is about to happen in the base gives the collision a supernatural dimension the Q1 currently closes rather than transfers.

The governing principle: the power question must not be answered by the protagonist's internal check during the climax. It must remain open through the climax and into the survival beats, carried forward as an external mystery the merge encounter will resolve. The answer — if it comes — should arrive through the world's response, deferred to the merge.

---

### RELATED FAILURES

**pure_victimhood**: The protagonist never has a power signal established — no arc stages the possibility of awakening, and the power question is never opened. In power_test_failure, the possibility is explicitly staged, formally tested by the protagonist herself, and returned a negative verdict; pure_victimhood never stages the test at all, so the listener never holds the specific forward-lean of waiting for a power question to resolve. See **ROF — pure_victimhood** (theoretical entry, 0 confirming ROF scripts; confirmed in FITP as pure_victimhood_opening and pure_victimhood_accumulated) for the full routing protocol and structural fix.

**power_destroyed**: The arc establishes that the protagonist has supernatural power — a shift happens, a wolf is felt — then removes or suppresses it through circumstances or antagonist action before the merge. In power_test_failure, the power was never confirmed as present; the arc tests for it at maximum stakes and finds it absent. The emotional difference is significant: power_destroyed creates grief for something that was real and then lost; power_test_failure creates deflated certainty about an absence that was suspected all along.

---

### ROF — avoidance_posture_lock

BEAT PATTERN SIGNATURE
The protagonist enters the Q1 as prey inside a high-stakes threat system. The opening beats establish the rules of the hunt and the existential cost of being caught, building a listener who is in protective identification and active survival urgency alongside the protagonist. The mid-arc beats deliver a physically grounded run sequence — sensory terror, disorientation, a moment of near-paralysis, then a fragile idea. The failure crystallizes at the pre-merge stage: the protagonist's last expressed internal desire before the merge is active avoidance — she is executing a hide strategy to escape a predator directly behind her. The listener arrives at the merge holding the protagonist's escape logic and rooting for the avoidance to succeed, which is the opposite orientation from what the base's entry moment requires. Pattern confirmed from one script — treat as provisional until a second script with this failure is found.

BASE SCOPE
ROF. Confirmed from the "base" field in RCPI6783's beat table JSON: "rof". The failure mechanism — an avoidance-oriented protagonist at the pre-merge stage — is a structural mismatch with the ROF base's entry scenes (kitchen slap; towel delivery encounter). Whether the pattern extends to FITP is unconfirmed.

SEVERITY RANGE
Single script at $10.66. For a singleton cluster, this is expensive enough to confirm a real directional failure — the avoidance posture is actively working against the merge — but the damage is not catastrophically structural. The Q1's individual beats through the midpoint are well-constructed; the failure is concentrated in the pre-merge direction of agency rather than in the full arc. Recoverability is moderate: a targeted restructuring of the final two beats can redirect the protagonist's agency without discarding the chase sequence that precedes them.

FIX SCOPE
Beat-level — the failure is concentrated in the final one or two pre-merge beats where the protagonist's agency is pointed entirely away from encounter; redirecting those specific beats from escape-seeking to willed compliance moving toward the merge resolves the direction failure without changing the chase sequence that precedes them.

WHAT THIS FAILURE IS
The Q1 is set entirely within a ritual forest hunt — a life-or-death event in which the protagonist is one of ten servants released into the woods to be chased by drunk, moon-crazed wolves. Servants caught never come back; the last one taken suffers "something even worse" than the others. The story device produces genuine listener engagement: the stakes are concrete and escalating, the sensory beats are specific, and the protagonist's fragile idea (the beat immediately before the wolf closes in) gives the listener a moment of forward lean. The problem is not tonal — it is structural and directional.

The writer's intent is to establish Talia as a survivor under extreme duress: someone whose resilience and ingenuity emerge even when the world is designed to destroy her. This is a sound instinct. The failure is that survival-under-duress, when the survival strategy is avoidance and concealment, locks the protagonist's agency in the opposite direction from the base. The Chase is the inciting event that, per the PS, eventually brings Damon and Talia into encounter — the PS frames it as Damon hunting Talia specifically. But the listener is positioned inside Talia's escape logic throughout the Q1, not inside Damon's pursuit. The listener is actively rooting for Talia to NOT be found — which is the opposite of what the base's first moment requires.

At the pre-merge stage, the wolf is fifteen feet behind, Talia grabs bark and climbs into the dense foliage. Her agency is compressed into a single physical action pointed entirely away from any encounter: she is ascending, hiding, going silent. The listener's suspended question — "will she make it before the wolf reaches the tree?" — is a closed binary about escape, not an open encounter question. When the base opens on domestic servant life (kitchen, corridor, errand assignment), the listener must perform a full context reset — abandoning the unresolved escape question, relocating Talia from forest to household, and re-engaging with a completely different dramatic frame — without any bridge beat. That reset consumes attention the base cannot afford to spend.

PS CONTRIBUTION
The PS exits with the listener holding a specific question: when the hunter catches his prey, will Talia be afraid, or will she feel the bond she doesn't yet know exists? This frames the incoming Q1 as a Damon-specific pursuit. The listener enters the Q1 primed to see Damon tracking Talia through the forest.

The Q1 delivers a different hunt. Talia is chased by wolves generally — the wolf in beat 13 ("I can scent you, little mouse") is unnamed and unidentified. The PS-primed question — "is this Damon finding her?" — is neither answered nor resolved within the Q1; it becomes an undischarged expectation the listener carries alongside the survival urgency. At the merge, the listener holds two simultaneous open questions: "did she escape the wolf?" and "was that wolf Damon?" The base's entry scene can only address the second indirectly and cannot address the first at all. The PS creates a mild but real tension where its specific promise (Damon hunts Talia through The Chase) is not fulfilled by the Q1's pre-merge content (Talia evades an unnamed wolf by hiding).

EARLY WARNING SIGNAL
The Q1's setting — a forest hunt at night — has no geographic or contextual path that naturally leads to the ROF base's domestic servant entry scenes. When the Q1 location is physically incompatible with the base's opening scene, the merge requires a setting discontinuity that compounds whatever emotional discontinuity the final beats have already created. Any Q1 placed in an extreme-survival context (forest, dungeon, ritual ground) rather than in the world continuous with the base should be examined closely for whether the protagonist's final direction of agency bridges to the base or requires a reset.

Two of the three pre-merge beats (beats 11 and 13) are oriented away from encounter: beat 11 is the protagonist against a tree facing her own helplessness, and beat 13 is the protagonist climbing to conceal herself. When two of the final three beats are avoidance or retreat beats, the listener's forward lean has been structurally reversed regardless of how good the midpoint beats were. The brief recovery in beat 12 (an idea blooms) is overridden before it can anchor.

The listener-state annotation at the final beat reads: "Suspended breath — the Q1 ends at the moment of the climb, will she make it before the wolf reaches the tree?" When the final listener-state annotation is a closed binary question about an avoidance action — will she escape yes or no — rather than an open encounter question, the Q1 has sealed the listener into a resolved-or-not-moment rather than an open one. A closed binary requires the listener to wait for the answer to a question the base does not answer.

WHERE IT BREAKS
Arc stage: Pre-merge.
Beat type / position: The break crystallizes at beat 13, the final beat — a flight-to-cover action beat in which the protagonist executes a hide strategy under direct predator threat.
What the beat is doing: The writer closes the Q1 on maximum danger (wolf fifteen feet behind, direct verbal address to Talia) to create a strong hook question. The execution produces tension. But the hook is about escape, not encounter — the tension is about whether the hide succeeds, not about what is about to be found.
Character state impact: The protagonist's agency, which briefly turned forward-leaning in beat 12 (the idea), is immediately redirected into avoidance execution. The climactic act of her Q1 agency is climbing up and going silent. Her forward-lean collapses into concealment at the exact moment the merge begins.
Listener state impact: The listener is pulled physically upward with Talia into the tree and arrives at the merge suspended inside the escape question. Their urgency is directed away from the base — they are rooting for the hide to work, which means rooting against the encounter the base is about to deliver.

CHARACTER STATE CHAIN
Before break (beats 1-10): Talia moves from collective dread — she is one of ten servants about to be released into a forest of moon-crazed wolves — through ground-level resignation established across beats 4-6, where daily beatings and Marcy's casual cruelty in sending her as a sacrifice are her normal floor. By beat 8, the thinking self has surrendered entirely: "didn't have any thoughts" — her body takes over from her mind. She is in pure survival mode, still moving forward physically, but with no goal except not being the last servant caught. The run beats (8-10) deliver hypervigilance collapsing into sensory overload; she cannot distinguish a breeze on her neck from the hot breath of a wolf about to take her.

At break (beat 11): Talia slams her back against a tree and faces the wall of her own helplessness — the canopy is too thick to see stars, there is no way to navigate, orientation has failed completely. This is the Q1's emotional nadir: not a forward-leaning crisis but a total cessation of directional agency. She is not moving toward anything; she is against a surface, facing inward, unable to form a plan. Her character state is maximal passivity and disorientation.

Compounding (beat 12): An idea blooms "like the first crop after a drought" — the only forward-leaning moment in the pre-merge sequence. The ingenuity is fragile and unnamed (the reader never learns what the plan is). The idea is in service of survival in the forest, not of encounter with anyone in the base setting. It is immediately overridden in beat 13 by the wolf's direct threat, collapsing the brief forward lean before the listener can anchor on it.

At merge (beat 13): Talia grabs the bark and climbs into the dense foliage. Her entire character state is compressed into a single physical action pointed away from encounter: ascending, hiding, going silent. The protagonist who arrives at the merge has just made the decision to conceal herself from a predator. Her agency at the merge is oriented 180 degrees away from what the base requires — the base needs a protagonist moving toward Damon's world, however reluctantly and without knowing what she is moving toward; Talia arrives actively moving away from anything that could find her.

LISTENER STATE CHAIN
Before break (beats 1-10): The listener's beat-by-beat state tracks: "immediate threat activation," "leaning in to understand the full stakes," "sick dread — actively hoping Talia is not the last one caught," "protective identification — wants her to escape not just the Chase but her entire life," "outrage at the transactional coldness," "helpless identification — willing Talia to find another way," "tension ratcheting toward breaking point," "sprint — pulled physically forward into the run alongside her," "horror grounding in the cost of failure," "empathic physical tension — feeling the vulnerability of her body in the dark." By beat 10, the listener is fully inside Talia's physical experience of the run.

At break (beat 11): "Suspended in her paralysis — waiting alongside her for something to break." The listener has followed Talia's surrender to the tree and is equally directionless. Both listener and protagonist are waiting for an external intervention. The listener's forward lean has been arrested alongside the protagonist's.

Compounding (beat 12): "Lean-in curiosity — what is the plan? Will it work?" This is the strongest pre-merge listener state and the last positive forward-lean moment. But it lasts one beat. The wolf's growl in beat 13 converts it immediately to suspended breath before the listener can settle into what the plan might accomplish. The idea is planted but never delivered — the listener exits the Q1 curious about a plan they never see executed.

At merge (beat 13): "Suspended breath — the Q1 ends at the moment of the climb, will she make it before the wolf reaches the tree?" The listener arrives at the merge in suspension about an avoidance action. They are rooting for Talia to successfully hide from the wolf — which is to say, rooting for the encounter to fail. The base's opening scene (domestic servant context, Marcy-Damon dynamic, errand assignment) requires the listener to abandon the suspended-breath question without any answer, locate Talia in a completely different setting, and re-engage with a different dramatic frame. This reset consumes the listener's attention at the precise moment the base most needs that attention for its own inciting event.

RECOVERY WINDOW
The Q1 has a single viable recovery point: beat 12 (the idea blooms). The fragment of forward lean this beat produces is the mechanism the writer needs — it is the moment the protagonist's mind reasserts itself over pure survival instinct. If the idea that blooms in beat 12 is one that REDIRECTS Talia's agency toward encounter rather than toward pure evasion — if the plan involves reaching something continuous with the base setting (a light, a boundary, a building, voices that signal the household entry) — then the wolf's arrival in beat 13 can still be the source of maximum tension without closing the listener into avoidance. What changes is Talia's response to the wolf: instead of climbing up and going silent, she moves TOWARD the direction the idea identified. The listener arrives at the merge holding "will she reach X?" rather than "will the wolf find her?" — urgency pointed forward into the base rather than backward into the forest.

WHY THIS STATE FAILS AT MERGE
The ROF base's entry moment — whether the kitchen slap (Marcy strikes Talia) or the towel delivery (Talia finds Marcy with Damon) — requires a listener who is oriented toward the domestic-servant world and ready for the first encounter with the Damon dynamic. The kitchen slap requires the listener to find Talia in servant mode within the household hierarchy; the towel delivery requires the listener to follow Talia through a corridor toward an errand completion. Both assume a listener who knows, at some level, where Talia is and what she is about to encounter.

This cluster delivers a listener who is suspended inside a forest escape, holding the question "did she make it up the tree?" and then — without any bridge — must locate Talia in a household setting performing a servant errand. The setting discontinuity alone (forest at night to domestic interior) requires a mental reconstruction the base cannot budget for. Beyond the geography, the emotional discontinuity is the larger problem: the kitchen slap requires the listener to find Marcy striking a servant meaningful within the hierarchy of the household; the listener who has been rooting for Talia to survive moon-crazed wolves finds a domestic slap trivially less urgent than a predator fifteen feet behind. The base's inciting event cannot compete with the survival stakes the Q1 established but did not resolve, and arrives flat.

SCRIPTS + EVIDENCE

RCPI6783 | CPI $10.66

Break beat: Beat 13.
Verbatim from beat table: "A wolf's growling voice sounds fifteen feet behind her — 'I can scent you, little mouse…Come out, come out, wherever you are…' — and Talia, with no time to think, grabs the bark and climbs into the dense foliage."
Character-action verification: Talia grabs bark and climbs. Her action is concealment — ascending into foliage to avoid detection. Confirmed directly from the verbatim beat text.

Listener state at break beat (verbatim from beat table): "Suspended breath — the Q1 ends at the moment of the climb, will she make it before the wolf reaches the tree?"

What this demonstrates: The final beat's listener annotation ends on a closed binary question about an avoidance action. The listener is positioned inside the escape logic — rooting for the hide to work — which is the opposite orientation from what the ROF base entry requires. The wolf's direct address ("I can scent you, little mouse") and Talia's immediate physical response (no deliberation, pure instinct) together confirm that the protagonist's final act of agency is concealment, not approach. All character-action pairings in this entry have been verified against the beat table text: Talia grabbing bark and climbing (beat 13); the thinking self shutting off mid-run, "didn't have any thoughts" (beat 8); the idea blooming unnamed before the wolf arrives (beat 12); Marcy yanking Talia by the hair to announce the sacrifice (beat 5); Talia pleading, "I know that servants taken for The Chase don't come back" (beat 6).

STRUCTURAL FIX
The Q1 has strong bones: sensory specificity in the run beats, a genuine emotional nadir (beat 11), and a fragile-ingenuity moment (beat 12) that shows the protagonist's mind still functioning under extreme pressure. The failure is entirely in the direction of the final beats. No structural dismantling is required — the fix is directional.

Peak = Beat 13 (wolf directly threatening, fifteen feet behind, verbal address to Talia): this is the correct peak placement. Maximum danger at the right moment. Keep this beat.

External trigger (the beat immediately after the peak, or beat 13 restructured): The world must move before Talia has time to execute the avoidance plan. The external trigger is not Talia deciding to do something — it is a world-event that cuts off the concealment option and points a direction. What the trigger must DO: make the hide option impossible or insufficient and redirect her movement toward something continuous with the base's entry scene. Examples of the beat's function: a second wolf enters from the opposite direction, making the tree a trap rather than a shelter and forcing a run in the only clear direction toward the household boundary; a sound from the estate (a bell, an announcement, voices she recognizes) identifies the one safe direction as toward the domestic setting; the wolf that found her reveals or implies an identity that makes "being caught" suddenly different from what she feared, pulling her toward rather than away. The trigger's required quality is that it must come from outside her, it must arrive before the avoidance plan fully executes, and it must make her movement toward the merge point feel like the only available option rather than a choice.

Transit span (beats between external trigger and collision): Each beat in this span carries only physical movement toward the merge point — advancing location, not internal state. No beat in this span shows Talia's mind re-engaging with the concealment option: no deliberation about whether hiding was a sound plan, no rehearsal of what she will say or do when she reaches the base setting, no emotional processing of the danger just survived. Those beat types belong earlier in the arc, before the peak. The run beats prior to the peak in the original arc demonstrate what transit-span beats look like: beat 8 has Talia "runs face-first into the forest," with "didn't have any thoughts" — the thinking self already gone; beat 10 has her "runs without thinking, ducking branches and jumping boulders" — physical location-advancing beats carrying no new interior processing. Cut any beat in the transit span that shows Talia's mind settling into a new plan. The original arc's beat 12 — "an idea blooms in Talia's head 'like the first crop after a drought' — a desperate, fragile plan forming in the middle of chaos" — is exactly the beat type the transit span cannot contain: it is an internal-state beat, its underlying emotion is "fragile ingenuity piercing through panic — the first moment where her mind rather than her fear is driving." In the original arc, beat 12 sits before the peak (peak = beat 13), which is the correct location for an internal-state beat. In a rewritten arc, any similar idea-forming or plan-making beat that appears after the external trigger — in the transit span — belongs before or at the peak, not in the transit span. Once the external trigger fires, the only valid beat content is movement. Once the external trigger fires, the only valid beat content is movement.

Collision = The merge scene. If the external trigger redirects Talia toward the household entry, the base's opening (kitchen slap; corridor errand) is a natural physical arrival rather than a discontinuous cut. The listener arrives asking "what happens when she gets there?" rather than "did she survive the tree?"

TEMPLATE NOTE
Provisional — applies to RCPI6783 only. One confirming script.

What a winning arc of this type does: A Q1 set in a high-stakes pursuit scenario — whether a Chase, a hunt, or a ritual threat — can reach the merge successfully if the protagonist's final direction of agency is toward the base rather than away from it. In the winning arc, the peak danger moment (the predator closing in) does not produce a protagonist concealing herself. Instead, an external trigger — a sound from the estate boundary, a voice she recognizes from the household, an identity implied by the pursuing wolf — makes forward motion the protagonist's only available option. Her last beat before the merge is not "I will hide" but "I will run toward X." The listener arrives holding "will she make it to X in time?" which the base's first scene answers by showing her there.

What your script does instead: Your Q1 establishes maximum danger and a genuine peak, then closes with a protagonist executing a concealment plan. Her final agency-beat is avoidance: ascending, hiding, going silent. The listener's suspended question is a closed binary about whether the hide succeeds — a question the base cannot answer and does not try to.

The specific change: Find the beat where your protagonist executes the avoidance plan (the climbing beat, the hiding beat, the going-still beat). That is the beat to replace. Substitute an external trigger that makes concealment impossible or insufficient — something from outside her that cuts off the hide option and identifies one forward direction continuous with the base setting. Her response becomes forward motion, not upward motion. She doesn't escape the threat by disappearing; she runs toward the one place the threat either cannot follow or is already waiting. The listener's question shifts from "will she hide successfully?" to "what happens when she gets there?" — urgency pointed forward into the merge rather than backward into the forest.

RELATED FAILURES

altitude_collapse (ROF, pre-merge): The protagonist arrives at the merge depleted and directionless, having slid from a Q1 peak and arrived without forward lean. The diagnostic distinction: altitude_collapse produces a listener in retrospective grief or resigned flatness — the character has stopped; avoidance_posture_lock produces a listener holding active urgency directed against the base encounter — the character is moving, but in the wrong direction. Altitude collapse is a loss of energy; avoidance posture lock is a misdirection of energy.

initiative_self_trap (ROF, pre-merge): The protagonist takes a forward-leaning action in the Q1 that creates a constraint trapping her before the merge. The diagnostic distinction: initiative_self_trap scripts have a protagonist whose agency was oriented toward something before the trap formed; avoidance_posture_lock scripts have a protagonist whose agency was never oriented toward the base encounter at all. The listener in initiative_self_trap is frustrated on behalf of a protagonist who was trying to move forward; the listener in avoidance_posture_lock is rooting for a protagonist to successfully avoid.

---

### ROF — initiative_self_trap

BEAT PATTERN SIGNATURE

The listener enters Q1 holding a myth of predestined identity — a protagonist marked at birth for power she has never been allowed to access. The opening beats accumulate suffering across time, each episode confirming that the world has successfully suppressed the protagonist's true nature. As the merge encounter approaches, a coerced action — a task the protagonist cannot refuse without immediate physical consequence — commits her to entering the merge space before she has processed what compliance actually means. The final beat shows the protagonist frozen in anxious awareness that she is about to encounter someone powerful while in a state of total defenselessness: no wolf, no protection, no real choice. The listener arrives at the merge point holding the weight of that frozen dread rather than the forward lean of anticipatory curiosity. Pattern confirmed from one script — treat as provisional until a second script with this failure is found.


BASE SCOPE

ROF only. The beat table JSON for RCPI6414 confirms base: "rof."


SEVERITY RANGE

Single script: $11.07. This severity level represents a substantially impaired Q1 — well above standard performance targets. The gap between this script's CPI and typical ROF benchmarks suggests the Q1's anxiety-dread exit state is causing meaningful drop-off before the base's emotional machinery has time to engage.

FIX SCOPE
Beat-level — a specific errand assignment beat reveals that the protagonist already knows (or suspects) she will enter the Alpha's space, converting routine task into consciously loaded approach; withholding destination information at that beat so she approaches as an ordinary task resolves the anxiety-dread exit without restructuring the arc.


WHAT THIS FAILURE IS

The writer's intent is legible and structurally defensible: a long accumulated-suffering origin arc, followed by a forced errand that delivers the protagonist to the merge encounter. This shape works in winning scripts — the errand mechanism is one of the ROF base's canonical entry points, and the accumulated origin arc is one of the genre's most reliable suffering-compression structures. What fails is the emotional register of the pre-merge beat. In the winning version of this structure, the protagonist approaches the merge point in a state of ordinary willed endurance — she is completing a task, not anticipating who she will find. In this script, the errand beat explicitly triggers the protagonist's awareness that she might be entering the powerful stranger's space, and her response is frozen dread rather than ordinary routine.

The failure is not the errand mechanism but the protagonist's relationship to the errand at the moment she receives it. Talia's awareness that something consequential is about to happen — "What if he's inside?" — converts the errand from a transparent servant task into a consciously loaded approach. She is not walking toward destiny unknowingly; she is being coerced into walking toward a situation she already partially understands will cost her. The listener tracks her into that awareness and exits the Q1 in the same frozen-dread state rather than in forward-leaning curiosity about an unknown encounter.

The "initiative" component is subtle but present. Talia will ultimately comply with the errand, and her compliance is an act of will — however coerced — that creates the structural conditions of the merge encounter. She is not entirely passive: the Q1 makes her calculation explicit, showing her weighing the cost of refusal (Anna's fist) against the cost of compliance (entering an Alpha's private space without a wolf). This conscious reckoning is what distinguishes this cluster from pure passivity. The protagonist has some minimal agency in committing to the errand, and that agency becomes the trap: she agrees — under duress, without fully understanding what she's walking into — to enter a space that her wolflessness makes dangerous in ways ordinary servant errands are not.

This is a singleton cluster covering a single mechanism: a coerced-consent action that commits the protagonist to the merge encounter while she is in a state of active awareness — rather than ordinary unawareness — of its potential consequences.


PS CONTRIBUTION

The PS for RCPI6414 (PS 2) functions as an amplifier of the Q1 failure rather than a corrective. Its third move delivers the mate bond recognition ("But the moment he caught my scent… / his wolf howled, 'mate.'") before the Q1 has even begun, which means the listener enters Q1 already knowing the biological recognition will happen. The discovery moment is removed before the first beat. By the time Talia receives the towel errand in beat 19, the listener is not moving toward an unknown convergence — they are moving toward a convergence whose outcome they already know.

The PS's final move deepens the amplification. "If Princess Marcy didn't kill me first" establishes Marcy's physical threat — already grounded in move 1 ("yanked until I bled") — as the dominant tension vector the listener carries into Q1. The listener's primary question becomes survival-focused: will Talia reach the mate recognition before Marcy eliminates her? When the Q1's final beat shows Talia frozen and defenseless at the prospect of entering Damon's room ("without her wolf, she is defenseless against the bullies"), the listener processes this through the PS's survival-threat frame. This is not a discovery moment approaching — it is a danger point approaching, colored by Marcy's proximity and her demonstrated willingness to cause physical harm. The PS converts what should be forward-anticipation into survival-anxiety, and the Q1's ending beat confirms that conversion rather than correcting it.


EARLY WARNING SIGNAL

1. The protagonist's first response to the merge setup is fear-framing rather than any register of hope or possibility. Beat 15 ("Talia fears that if Marcy becomes Luna to this Alpha, her cruelty will only intensify") positions Damon's arrival as a threat to Talia's already-precarious survival — more power for Marcy means more violence for her — rather than as a neutral or ambiguous presence. The listener inherits this fear-framing before any proximity to the merge encounter begins.

2. The listener's forward-lean sharpens into strategic threat-tracking rather than discovery anticipation through beats 16–18. As Damon's predatory vigilance ("he already knows no one here can be trusted"), the dining hall's competing agendas (Nora's predatory hunger, Marcy's ambition, the mother's maneuvering), and the feast-vs-kitchen contrast accumulate, the listener is tracking multiple vectors of social danger around an Alpha who has already registered that something is wrong. The scene is built around threat, not around pull.

3. The break point is flagged by the protagonist's explicit verbalization of the encounter's danger before it happens. "What if he's inside?" is not a passing thought that the listener observes from outside — it is Talia naming the precise danger she fears in direct speech, giving the listener the same information at the same moment she has it. Once the listener has that awareness alongside Talia, the errand cannot function as ordinary servant-mode approach.


WHERE IT BREAKS

Arc stage: Pre-merge.

Beat type / position: The forced-errand receipt beat — the moment the protagonist receives the task that will deliver her to the merge encounter.

What the beat is doing: The writer is deploying the ROF base's canonical towel-delivery entry mechanism. The intent is a coerced-errand approach that delivers Talia to Damon's room in the role of servant completing a routine task. This mechanism works in winner scripts. Here, the beat adds Talia's explicit awareness of who might be inside, converting the errand from transparent routine to conscious approach-to-danger.

Character state impact: Talia freezes rather than proceeding in ordinary endurance. She names the danger explicitly ("What if he's inside?") and flinches at Anna's raised hand. Her forward-lean is blocked by the awareness of her wolflessness and the specific stakes of Damon's private space. She is caught in calculation rather than motion.

Listener state impact: The listener inherits Talia's frozen calculation. The Q1 ends on a precipice that pulls forward, but the coloring is lethality — "her defenselessness makes the next moment feel lethal" — rather than the dread-irony of an ordinary encounter about to become cosmic. Both the listener and the protagonist know, at the same moment, what the errand means. The information asymmetry the base requires is never established.


CHARACTER STATE CHAIN

Before break: Talia's baseline throughout the Q1 is degradation-normalized endurance. She has been erased at the identity level before she could speak (beat 3: "an infant is unmade at the identity level; there is no one to protest or mourn this"), trained to move without standing upright (beat 7: "from that day forward she no longer walks upright"), fed from a trough with her wrists handcuffed behind her (beat 10: "if she hesitates, Marcy shoves her face in"), and reduced to praying for tomorrow not to come (beat 11: "fifteen years of praying for tomorrow not to come is not drama, it is exhaustion"). By the time Damon arrives, Talia's relationship to her situation is total exhaustion without remainder. His arrival is not hope — it is immediately catalogued as a threat to her already-precarious survival (beat 15: "Talia fears that if Marcy becomes Luna to this Alpha, her cruelty will only intensify").

At break: Talia freezes. The beat table shows the state precisely: she is ordered to deliver towels to Damon's room, she freezes with the explicit question "What if he's inside?", and then she flinches when Anna raises her hand to strike. Her forward motion — physical and emotional — stops. The character state is paralysis caught between two directions of danger, with no capacity to protect herself in either direction ("without her wolf, she is defenseless against the bullies").

Compounding: Her wolflessness — established in beat 3 as a deliberate stripping of identity performed by Edward before she could resist it — is now the decisive factor in the break beat's trap. She cannot refuse Anna because she has no physical protection. She cannot safely comply because she would be entering a powerful Alpha's private space with the same absence of protection. The condition that was done to her as an infant is now the mechanism that makes her compliance inescapable. Her prior existence has created the terms of her current impossibility.

At merge: Talia will enter Damon's room in a state of coerced compliance — aware of the danger of the encounter, physically marked by her wolflessness, and psychologically still holding the calculation she just made at Anna's threat. She is not approaching the merge encounter in ordinary servant-mode; she is approaching it as someone who weighed costs and found none of the options survivable, and went anyway.


LISTENER STATE CHAIN

Before break: The listener accumulates emotional weight through the sustained dehumanization arc. Beat 6 delivers "shock crystallizing into fury" as the birthday debasement lands. Beat 8 produces "helpless outrage — the listener is positioned alongside the silent, horrified servants." Beat 10 generates "visceral bodily distress — the trough image is specific enough to produce a physical reaction." By beat 11, the state is named as "weight of duration — fifteen years of praying for tomorrow not to come is not drama, it is exhaustion." This pre-break state is suppressed outrage and accumulated grief — not forward-lean anticipation.

At break: The listener's state at beat 19 is named directly in the beat table: "the Q1 ends on a precipice — the listener is pulled forward by the question of what Talia will find in that room; her defenselessness makes the next moment feel lethal." The forward pull is real but the coloring is survival-threat rather than discovery-anticipation. The listener is not leaning forward into an encounter they don't know; they are leaning forward in dread of what a defenseless encounter with a powerful stranger will cost.

Compounding: The PS's survival-threat frame ("If Princess Marcy didn't kill me first") sits beneath everything in the Q1. By beat 19, when the wolflessness is explicitly named as the reason Talia cannot refuse, the listener connects the dots: the person who yanked the leash until she bled (from the PS) has assigned Talia to the space of the person Marcy wants for a political marriage. The merge encounter is not just consequential — it is threaded through with the proximity of the specific person the PS identified as the credible mortal threat.

At merge: The listener arrives holding consequence-dread — the weight of Talia's coerced compliance, the lethality of her wolflessness, the political danger of the encounter — rather than the dread-irony of an ordinary servant walking unknowingly toward a cosmic collision. Their urgency is anxiety-colored rather than anticipation-colored. The question is not "what will his wolf do when it recognizes her?" but "how badly will this cost her before that happens?"


RECOVERY WINDOW

The failure is locatable in a single beat, which means the recovery window is narrow but specific. The 18 preceding beats have built a substantial emotional arc; none of them require revision. Only the final beat's register needs to change: from explicit-awareness-of-danger to transparent-routine-completion. If the towel errand in beat 19 were received and carried out in ordinary servant-mode — if Talia did not know or had not yet registered that Damon was the one whose room she was entering — her approach to the merge point would shift from frozen-dread calculation to willed ordinary endurance. A Talia who doesn't know she's walking toward the visiting Alpha is a Talia who approaches the door in the same state she's been in for fifteen years. The same setup — Anna's coercion, the towel delivery, the wolflessness as background condition — can produce a very different listener exit state if the protagonist's relationship to the errand is routine rather than calculated.


WHY THIS STATE FAILS AT MERGE

The ROF base's towel delivery entry requires the listener to arrive in a specific state: holding the ironic gap between who Talia is (the Moon's chosen Luna) and who she appears to be (a wolfless servant completing a task), watching for the first involuntary recognition response from Damon — the moment his wolf identifies what his mind hasn't registered yet. The listener needs to be ahead of Talia, watching her walk toward something she doesn't know is her destiny.

What this cluster provides instead: a listener who is alongside Talia's awareness, not ahead of it. Talia already knows — or fears — that Damon is behind the door. The listener is not holding dramatic irony; they are holding shared anxiety with the protagonist. The base's towel delivery moment requires the listener to occupy the position of knowing what Talia doesn't, so that the recognition scene can land as the irony completing rather than as the next event in a sequence they've already been dreading alongside her. When the listener arrives carrying consequence-dread alongside a protagonist who already fears the encounter, the base's first beat doesn't deliver irony — it delivers arrival at a danger both parties have been bracing for. The cosmic machinery becomes visible in a way that deflates rather than amplifies its force.


SCRIPTS + EVIDENCE

RCPI6414 — $11.07

Break beat (beat 19, verbatim): "Anna, the cruel omega ringleader, orders Talia to deliver towels to Alpha Damon's room. Talia freezes: 'What if he's inside?' Anna raises her hand to strike. Talia flinches — without her wolf, she is defenseless against the bullies."

Listener state at break (verbatim): "the Q1 ends on a precipice — the listener is pulled forward by the question of what Talia will find in that room; her defenselessness makes the next moment feel lethal"

Underlying emotion at break (verbatim): "trapped between two dangers with no protection — she cannot refuse Anna without a beating, and cannot comply without entering an Alpha's private space as a wolfless servant; her vulnerability is total"

Immediately preceding beat (beat 18, verbatim): "While the pack feasts, Talia works in the kitchen until sweat stings her eyes, dreaming only of the scraps she might scavenge afterward" — listener state: "contrast cuts deep — the juxtaposition of feast-hall ambition against Talia's scrap-arithmetic is the sharpest social image in the Q1; the listener feels the distance as a moral wound"

What this demonstrates: The failure is not in the errand mechanism but in the protagonist's explicit, verbalized awareness of the encounter's stakes. Beat 18 confirms that Talia was in ordinary exhausted endurance immediately before the errand arrived — scrap-arithmetic, not anticipation. The break beat contains three distinct signals of the failure: (1) Talia freezes rather than proceeding, (2) she names the danger in direct speech before complying, and (3) the underlying emotion identifies total vulnerability as the operative condition. These three signals together convert the listener's exit state from forward-anticipation to consequence-dread. The transition from beat 18 (ordinary endurance) to beat 19 (frozen calculation) marks the exact moment and cause of the failure.


STRUCTURAL FIX

Peak: The natural emotional peak of this Q1 is beat 18 — the feast-vs-kitchen contrast ("while the pack feasts, Talia works in the kitchen until sweat stings her eyes, dreaming only of the scraps she might scavenge afterward"). The beat table marks this as "the sharpest social image in the Q1" with the listener experiencing "the distance as a moral wound." This is the arc's highest-stakes beat: maximum social injustice made visceral, maximum gap between Talia's condition and everyone else's. It requires no revision.

External trigger (immediately after the peak, before the character has time to settle): Anna's order to deliver the towels must arrive as an interruption of ordinary exhaustion — before Talia has time to register who else is in the packhouse tonight, before she has connected "the Alpha visiting for Marcy's political match" to "the room I'm being sent to." The order comes, the task sounds routine (towel delivery is a servant's task, not a special assignment), and Talia moves. The trigger must not give Talia — or the listener — the beat of processing needed to make the connection. If Anna names the destination as "the east wing guest quarters" or "room four" rather than "Alpha Damon's room," Talia proceeds without the triggering awareness. The beat's emotional coloring shifts from explicit-danger-calculation to transparent-errand-mode. The coercive quality of Anna's manner remains (the listener has already seen what Anna does when Talia hesitates) — only the information content of the destination changes.

Gap rule (between the errand assignment and the door): After the peak beat, the very next beat must be the errand assignment itself — an order delivered in a flat, routine tone naming a room number or wing rather than the person inside. The collision follows immediately: Talia arrives at the door in servant-mode, her mind still on the scraps she has not eaten (beat 18: "dreaming only of the scraps she might scavenge afterward"). Any beat placed between the errand assignment and the door arrival must be cut if it contains Talia calculating who might be inside, connecting the visiting Alpha to her destination, voicing fear or hesitation, or reprocessing the emotional weight of the prior scene. The gap between the order and the door must contain only physical movement — no internal awareness of consequence. If the current draft has beats in this gap, they belong earlier in the arc as part of the origin suffering sequence, or they do not belong in the Q1 at all. A writer who retitles the destination but leaves processing beats in the gap will preserve the failure mode: the listener will still arrive at the door alongside a protagonist who has had time to make the connection, and the information asymmetry the base requires will not be established.

Collision: Talia arrives at the door carrying towels, in ordinary servant-mode, not knowing who is inside. The listener is ahead of her — they know who is behind the door. Talia doesn't. The base's first beat delivers the irony: an ordinary servant completing a routine task collides with the most consequential moment of her life, and the collision happens before she can prepare for or dread it. This is what the base requires: not a character who approached knowingly and fearfully, but a character who walked into her destiny while her mind was still on the scraps she hadn't eaten yet.


TEMPLATE NOTE

The winning version of this story shape uses a long accumulated-origin arc to build the protagonist's suffering history, then delivers her to the merge encounter through a forced errand — a task assigned by someone in the household's serving structure, executed in ordinary willed endurance. The critical quality of the winning approach: the protagonist does not know she is walking toward the convergence. She has received an assignment, she completes it, and the collision happens while her mind is still in servant-mode. The listener is ahead of the protagonist — they know who is behind the door, and what that moment means — and this gap between what the listener knows and what the protagonist knows is the source of the dread-irony that makes the base's opening land as revelation rather than as arrival at a braced-for danger.

This script uses the same origin arc and the same errand delivery mechanism but breaks the template at the final beat. The errand is named explicitly as delivery to Alpha Damon's room, which causes the protagonist to vocalize the danger she is about to enter ("What if he's inside?") and freeze. The listener learns alongside the protagonist that this errand is consequential — the information asymmetry the template requires is never established. Both protagonist and listener approach the merge point with awareness of what the encounter might mean, which converts the listener's exit state from dread-irony forward lean to shared consequence-dread.

The specific change needed in concrete writing terms: the destination of the errand must be withheld from the protagonist at the moment she receives it. She should not know she is delivering to the visiting Alpha's room until she arrives at the door, or she should not have registered that the visiting Alpha is someone whose space she would have reason to fear. If Anna assigns "the guest quarters" without naming Damon, or if Talia is too exhausted from kitchen labor to connect the destination to the political visitor she's been dreading, the final beat produces ordinary-errand approach rather than frozen-dread calculation. The revision requires no restructuring of the arc — only changing what information Talia holds at the moment she begins moving toward the door.


RELATED FAILURES

avoidance_posture_lock: A protagonist who spends Q1 attempting to evade or escape the merge encounter — actively creating distance from the convergence rather than walking toward it. The diagnostic distinction: initiative_self_trap features a protagonist committing to the merge approach (however coerced), while avoidance_posture_lock features a protagonist explicitly trying to prevent or delay it. Both produce listener states that fail to deliver forward-lean anticipation, but from opposite directions of protagonist relationship to the encounter.

pure_victimhood: A protagonist who is entirely passive throughout Q1 — acted upon without any moment of calculation, decision, or agency. The diagnostic distinction: initiative_self_trap contains a specific beat where the protagonist reckons with the cost of compliance and proceeds anyway (making a coerced choice whose implications she has partially registered), while pure_victimhood contains no such beat — the protagonist is simply delivered to the merge encounter without any volitional participation in that delivery. See **ROF — pure_victimhood** (theoretical entry, 0 confirming ROF scripts; confirmed in FITP) for the full routing protocol and structural fix.

---

### ROF — antagonist_arc_dominance

## BEAT PATTERN SIGNATURE

The arc opens with the protagonist in a state of accumulated suppression, building listener urgency through witnessed injustice across many beats. A pivot beat introduces a cosmic revelation — a supernatural space responding to the protagonist in ways it refused the antagonist — producing a brief shift to listener awe and the protagonist's involuntary, fragile engagement with her own significance. Then, instead of following that revelation into the protagonist's interiority or forward desire, the arc pivots entirely to the antagonist's systematic response: labeling, punishing, orchestrating. The antagonist's moves occupy the remaining pre-merge beats, each of which keeps the listener in a posture of dread-witness rather than protagonist-forward-desire. At merge, the listener holds fear for the protagonist's survival and mounting horror at the trap that has been built, rather than the anticipation of the protagonist's own forward lean. Pattern confirmed from one script — treat as provisional until a second script with this failure is found.

---

## BASE SCOPE

ROF only. The beat table JSON for RCPI6126 has `"base": "rof"` — confirmed. No cross-base instances in this cluster.

---

## SEVERITY RANGE

$10.22 (single script). At this CPI level, the script performs significantly worse than ROF winners (Template A exemplars: $3.83–$5.03). The severity suggests the listener state mismatch at merge is substantial enough to suppress both completion and conversion — not a marginal miss but a fundamental misalignment in what the listener is tracking when the ROF base opens.

---

## FIX SCOPE
Arc-level — six or more post-revelation beats are occupied by the antagonist's response, punishment, and orchestration sequence; compressing that section and restoring protagonist interiority across those beats is a section-level change across the Midpoint and Pre-merge stages, not a one-beat fix.

---

## WHAT THIS FAILURE IS

The writer's intent is to establish the stakes of the protagonist's secret — the oracle has revealed something enormous about her, and the antagonist's power now threatens to crush that revelation before it can be realized. The arc is structured around a revelation (something supernatural responded to the protagonist; she is chosen; the antagonist cannot accept this) and a subsequent threat (the antagonist knows, and will punish). The writer is trying to generate urgency by showing how dangerous the protagonist's situation has become after the oracle chose her. This is a sound instinct — the threat to a cosmic revelation is a legitimate source of urgency. The failure is in how many beats the threat is allowed to occupy and what happens to the protagonist's interiority during those beats.

What the listener actually experiences is a complete authority transfer in the arc's second half. The oracle sequence builds to maximum listener engagement — a supernatural space choosing the person the antagonist most wants to exclude. But when the antagonist's response becomes the dominant narrative thread across six or more subsequent beats, the listener's attention shifts from inhabiting the protagonist's interiority to tracking the antagonist's moves. The protagonist is, by the punishment sequence, literally unconscious — her interiority inaccessible not just structurally but narratively — and then enters a days-passing survival sequence where she "keeps her head down and her mouth shut, staying invisible while the world moves around her." The oracle revelation, which peaked in the middle of the arc, recedes behind survival calculation. By the time the forced errand arrives, the listener is not carrying the oracle's promise into the merge — they are carrying the antagonist's trap.

The structural problem is that the oracle revelation peaks and then is buried rather than carried. Instead of the oracle's unresolved question remaining the dominant note through the pre-merge beats, the punishment and orchestration sequence actively closes it — the antagonist's final words ("You have no future. You will die exactly as you have lived. Broken. Worthless. Alone.") are explicitly designed to negate what the crystal briefly opened. The protagonist internalizes this negation: she moves "not from hope but from the calculation that if she doesn't cook, Edward will come back." The merge therefore arrives on a listener in survival-horror mode rather than desire-with-oracle-weight mode.

---

## PS CONTRIBUTION

The PS amplifies the failure. PS 2 describes the oracle encounter: Marcy's humiliation of Talia at the seer's shop, the crystal ball's response to Talia but not to Marcy (reversal), Damon's wolf freezing at the scent with the wrong assumption ("It has to be Marcy"), and the narrator's payback promise: "Marcy's going to wish she'd let that seer finish what she started." The PS correctly establishes the listener as co-conspirator holding knowledge Damon lacks. Its final move delivers a future-consequence promise tied to Marcy's cruelty — explicitly promising vindication for the protagonist.

This promise loading is what amplifies the failure. The PS orients the listener to expect Talia's cosmic significance to remain central — the promise is about what happens when the truth about the scent surfaces, which requires Talia to reach Damon. When the Q1's later beats then show Marcy and Edward systematically crushing Talia across multiple beats — labeling her a problem, beating her unconscious, orchestrating a trap — the listener holds the PS's vindication promise against mounting evidence of destruction. The listener's state is suspended between "the PS promised Marcy would regret this" and "the protagonist may not survive long enough for the promise to come true." This suspension makes the antagonist's dominance feel more threatening than it otherwise would, amplifying the dread without restoring the protagonist's interiority as the arc's forward-lean vehicle.

---

## EARLY WARNING SIGNAL

Signal 1: After the oracle peak, the very next beat shows the antagonist physically removing the protagonist from the oracle space — not the protagonist processing or departing on her own terms, but Edward seizing her arm and hauling her out. When the antagonist immediately terminates the protagonist's access to the oracle's aftermath (the space, Cassandra's recognition, the shattered glass), it signals that the antagonist is about to take over the arc's remaining beats. The transition from oracle-space to antagonist-removal in consecutive beats is the earliest reliable signal.

Signal 2: In the beat immediately following removal, both the antagonist's labeling language ("She's a problem") and the authority figure's confirmation ("I'll deal with her") appear alongside the protagonist's interiority only as a secondary note — she is wrestling with the vision but the beat's emotional weight belongs to the antagonist's coordination. When antagonist-planning language first appears as a beat's dominant emotional content, and the listener state annotation reads as dread rather than protagonist-forward-desire, the break has started.

Signal 3: A punishment beat that takes the protagonist to unconsciousness — where her interiority is literally inaccessible — appearing before the forced errand. If unconsciousness precedes the errand setup, the listener has been trained into survival-horror mode before the protagonist steps toward her destiny. The oracle revelation cannot be carried into the merge by a protagonist who has been physically emptied of forward lean.

---

## WHERE IT BREAKS

Arc stage: Pre-merge.

Beat type / position: The break accumulates across a sequence of antagonist-execution beats (labeling, physical punishment, days-passing survival) that follow the oracle peak. The decisive break point is the punishment beat where the protagonist collapses unconscious — after which her interiority is permanently shifted to survival-calculation rather than oracle-engagement through the merge.

What the beat is doing: The writer uses the punishment sequence to establish the stakes and the antagonist's power. The intent is to make the oracle revelation feel dangerous and precious. The actual listener effect is that the protagonist's engagement with her own significance — the oracle's brief opening of what she might be — is actively closed by the punishment, and the listener's emotional register converts from anticipatory-desire to protective-dread.

Character state impact: The oracle briefly gave the protagonist a moment of involuntary compulsion overriding her trained self-erasure — "something older than her will; her defenses simply do not apply here." After the punishment sequence, this opening has been sealed. The protagonist moves "not from hope but from the calculation that if she doesn't cook, Edward will come back." Her forward-lean has been replaced with survival-compliance, and the oracle's question is suspended rather than carried.

Listener state impact: The listener enters the pre-merge stage in a posture of anxious anticipation at a trap closing, not forward-desire for the protagonist's revelation to be realized. The urgency is protective-dread ("please let her survive") rather than anticipatory-desire ("I need to see her world change"). The listener is tracking the antagonist's moves — where Marcy went, what Edward will do, what Anna's order means — rather than the protagonist's interiority or forward desire.

---

## CHARACTER STATE CHAIN

Before break: The protagonist enters the oracle/seer sequence with learned dread — "her stomach sinks" because "Nothing Marcy found amusing ever ended well for her." She has no positive expectation. Inside the shop, she experiences "bewildered recognition — something dormant inside her is responding to something ancient; she cannot name it but cannot deny it." At the oracle chair, she moves "not from courage or curiosity but from something older than her will; her defenses simply do not apply here" — involuntary compulsion overriding her trained self-erasure. For the first time in the arc, the protagonist's survival-architecture fails to prevent her from occupying her own significance. She is claimed by something enormous before she can refuse it.

At break: When the crystal shatters and Marcy storms back, the protagonist's state collapses into "guilt-drenched terror compounded by Cassandra's unreadable gaze — Talia is certain she has broken something sacred, confirming her fear that she taints everything she touches." Edward's physical removal converts the oracle's brief sovereign moment back into the familiar register: she is a body being dragged. In the car ride, her interiority is described as wrestling with the vision ("I can't be real… I'm just a wolfless omega") while simultaneously registering the threat from Marcy and Edward — but she cannot hold both, and the threat is more immediately actionable. The vision is present but losing ground.

Compounding: After the whipping, the protagonist's forward-lean is explicitly survival-only: she forces herself upright "not from hope but from the calculation that if she doesn't cook, Edward will come back." The oracle is not processed or integrated — it surfaces involuntarily in the night ("the vision of the wolves keeps surfacing") but is immediately overridden by Edward storming in with the whip. Days pass in compressed survival: "cook, serve, clean, survive." She "keeps her head down and her mouth shut, staying invisible while the world moves around her" — her active self-erasure reinstated at full strength. The brief crack the oracle produced has been sealed.

At merge: She enters the towel errand in "trapped compliance — she knows this errand is dangerous but without her wolf she has no defense; the flinch is pure reflex, the obedience not chosen but compelled." This is not the protagonist moving toward her destiny carrying any portion of the oracle's question. It is the protagonist being pushed by the same compulsive forces that have always pushed her, in survival-compliance mode with zero accessible oracle-connection.

---

## LISTENER STATE CHAIN

Before break: The listener builds through the oracle sequence to "electric anticipation — the servant girl no one sees is about to be seen by something that cannot be deceived; listener holds their breath." At the crystal ball vision, the listener is in "awe punctured by dread — something enormous is being revealed; listener feels the weight of what this will cost her." At the protagonist's denial of the vision, the listener is in "painful recognition — listener wants to contradict her; watching her turn away from her own rescue is almost unbearable." These are all states centered on the protagonist's significance and the listener's forward desire for that significance to be realized.

At break: When Marcy storms back and Edward hauls the protagonist out, the listener state shifts to "tension spikes into dread — 'deal with her when we return home' is unmistakably a threat; listener needs her to survive." The shift from "listener wants to see her destiny realized" to "listener needs her to survive" marks the break point. The listener's forward lean has converted from desire to protective-dread. In the car ride, the listener is in "mounting dread — listener is ahead of Talia and can see both threats she cannot; the dramatic irony creates helpless urgency." The listener's information advantage — knowing the scent belongs to Talia, knowing what the oracle showed — is now a burden rather than pleasure because it makes the antagonist's moves feel more dangerous.

Compounding: Through the punishment sequence, the listener's state escalates to "visceral pain and rage — listener needs her to survive so the story can prove Edward catastrophically wrong." After the whipping, the listener is in "aching admiration — the will to continue under these conditions is almost incomprehensible; listener is fully committed to her survival." These listener states are exclusively survival-oriented. The listener is not tracking the protagonist's forward desire — they are watching for the protagonist to endure. The admiration state, while emotionally engaged, is not a forward-lean state aimed at the merge; it is a suspended state of witness-to-endurance.

At merge: By the forced errand, the listener is in "anxious anticipation — listener knows exactly what Talia will walk into; the trap is closing and she cannot see it." At the collision itself, the listener reaches "grip-tightening dread and rising excitement in parallel — two threads now: listener fears for Talia's safety and simultaneously feels the enormous force that has just recognized her." The parallel threads produce a split listener state — dread and excitement held simultaneously — rather than the focused forward-desire the ROF base's opening requires. The dread thread was built across six beats of antagonist dominance; the excitement thread was established in a brief Damon POV beat and the narrator's vindication announcement. The dread thread is heavier.

---

## RECOVERY WINDOW

The arc is recoverable if the punishment sequence is compressed to a single beat and the oracle connection is allowed to resurface involuntarily before the forced errand. The specific mechanism: after the whipping, one beat where the oracle vision surfaces despite survival-mode — not a conscious processing beat, but an involuntary intrusion the protagonist cannot suppress. The oracle breaks through survival-calculation because something in her has been changed by the crystal's contact. This beat restores the oracle as an active note alongside survival-compliance, so the listener enters the forced errand holding both the dread and the oracle's unresolved question. The antagonist's systematic moves become context rather than dominant arc — the protagonist is moving toward the merge carrying the oracle's question involuntarily, even if she cannot name it.

The current arc has the raw material for this beat: "That night in her dungeon cot, Talia cannot sleep — the vision of the wolves keeps surfacing" (beat 21). But this beat is immediately terminated by Edward storming in with the whip, which closes the involuntary surfacing before it can register as forward-lean. Moving this involuntary-resurfacing note to a beat after the whipping — even briefly — would restore the oracle as a carried thread rather than an erased one.

---

## WHY THIS STATE FAILS AT MERGE

The ROF base's entry point requires the listener to be tracking the protagonist's forward desire — some version of interiority that makes the listener want to know what she wants next, not just whether she survives. RCPI6126 targets the towel delivery entry: the listener knows the protagonist is walking into Damon's room, Damon has the wrong assumption about the scent, and the oracle chose her. This configuration can support strong forward lean — but only if the listener's dominant state is "anticipation of collision" rather than "dread of survival."

The towel delivery entry requires the listener to be in a gap-irony state: they are ahead of the protagonist (knowing what she will find), holding the oracle's promise (knowing the scent belongs to her), watching a destined collision she cannot see coming. What this cluster provides instead is a listener split between protective-dread built across six beats of antagonist dominance and destiny-excitement built in two beats of Damon POV and narrator vindication. The dread thread is the heavier of the two.

The ROF base's first moments — Talia's freeze as she enters the room, Marcy's blazing eyes, Damon's "Stop!" — are designed to land on a listener carrying forward-desire energy. When they land on a listener primarily carrying protective-dread, the base's first beat ("suspended horror — the scene freezes listener too; something irreversible has just happened") is already the correct listener state from the Q1's dread-loading rather than produced by the collision's own force. The collision cannot deliver its own listener-state-shift because the listener has already arrived in the state the collision was supposed to produce. The merge's emotional work has been pre-done by the antagonist sequence — which means the merge itself has nothing left to give.

---

## SCRIPTS + EVIDENCE

**RCPI6126 ($10.22)**

Break beat sequence (beats 17–18):

Beat 17 verbatim: "Marcy storms back inside, shrieking that an omega has no right to sit in the oracle chair; Edward seizes Talia's arm and hauls her out of the shop with a cold promise: 'We'll deal with her when we return home'"

Beat 18 verbatim: "Silent car ride home: Talia wrestles internally with the vision ('I can't be real… I'm just a wolfless omega'); Marcy whispers to Edward 'She's a problem'; Edward replies 'I'll deal with her'; a chill slides down Talia's spine as their eyes fix on her"

Listener state at break: "tension spikes into dread — 'deal with her when we return home' is unmistakably a threat; listener needs her to survive" (beat 17). "mounting dread — listener is ahead of Talia and can see both threats she cannot; the dramatic irony creates helpless urgency" (beat 18).

What this demonstrates: The break is the moment "listener needs her to survive" displaces "listener wants to see her destiny realized." Marcy's labeling of Talia as "a problem" and Edward's "I'll deal with her" are antagonist-planning language claiming the beat's emotional center. The protagonist's oracle-wrestling is present ("I can't be real… I'm just a wolfless omega") but is subordinated — it reads as the protagonist unable to process the vision rather than as the listener tracking her forward desire. The antagonist has taken the arc's wheel.

Compounding beat (beat 22) verbatim: "Edward whips Talia repeatedly, snarling she embarrassed his daughter and made a mockery of their family; the blows continue until she collapses unconscious onto cold stone, his final words: 'You have no future. You will die exactly as you have lived. Broken. Worthless. Alone.'"

Listener state at compounding: "visceral pain and rage — listener needs her to survive so the story can prove Edward catastrophically wrong."

What this demonstrates: Edward's final words ("You have no future. You will die exactly as you have lived. Broken. Worthless. Alone.") are the antagonist's explicit attempt to close what the oracle briefly opened — a direct verbal counter to the crystal ball's vision of paired wolves and cosmic destiny. The listener's state ("listener needs her to survive") confirms that protective-dread is now the dominant listener register. The admiration in the recovery beat ("aching admiration — the will to continue under these conditions is almost incomprehensible") is an endurance-witness state, not a forward-desire state aimed at the merge.

Forced errand beat (beat 25) verbatim: "omega ringleader Anna corners Talia and orders her to deliver towels to Alpha Damon's room; when Talia hesitates, Anna raises her hand to strike; Talia flinches and obeys without another word"

Listener state at forced errand: "anxious anticipation — listener knows exactly what Talia will walk into; the trap is closing and she cannot see it."

What this demonstrates: The listener's anticipation state at the errand is trap-watching — "the trap is closing" — rather than oracle-carrying. The protagonist flinches and obeys under threat; she is not approaching her destiny carrying any forward desire. The merge entry is being set up as a listener-watches-a-trap rather than a listener-tracks-a-protagonist's-desire.

---

## STRUCTURAL FIX

Peak = the oracle/crystal ball activation. The crystal ball fills with the vision of paired wolves — "the crystal ball darkens, deepens, and fills with a massive black wolf paired with a luminous silver wolf — two forms together, balance and fate; the vision fills the sphere as if it cannot be contained." This is the arc's highest-stakes beat: the supernatural space responding to the protagonist, claiming her significance before she can refuse it.

External trigger = the beat immediately after the oracle peak must show the world responding to what just happened before the antagonist re-enters. Beat 16 is already present in the arc and serves this function: Cassandra's recognition response — "stares at her with trembling hands and an expression of recognition — not anger, not amusement, but the look of someone who has seen something they cannot fully understand." The external trigger's function is: something in the world has recognized the protagonist's oracle contact as significant, and the listener receives this recognition before the antagonist claims the arc back. The fix is to expand beat 16 so that Cassandra's response lands with full weight as a world-recognition beat — Cassandra has seen what the oracle showed, and her trembling, unreadable response is the world confirming that what just happened was real and large — before Marcy's return in beat 17 terminates the oracle-space.

After the external trigger: Marcy re-enters and the protagonist is removed — this should be a single compressed threat beat. "Marcy storms back, Edward hauls Talia out, 'We'll deal with her'" is one beat. The antagonist's threat is stated. It does not need to become a sustained sequence of labeling, punishment, and orchestration. One threat beat is sufficient to establish the danger.

After the threat beat: one involuntary oracle-resurfacing beat. The oracle vision breaks through the protagonist's survival-mode not because she chooses to engage with it but because she cannot suppress it — it surfaces without her permission, confirming that the crystal's contact has changed something inside her that the antagonist cannot whip out. This beat's function is: the oracle is not erased; it is carried. The protagonist's interiority contains both survival-calculation and the involuntary oracle-weight, simultaneously. The listener receives both and holds both into the merge.

Collision = the merge scene. The protagonist enters the towel delivery holding survival-compliance, the antagonist's threat (known but not yet fully executed), and an involuntary oracle-connection she cannot suppress. The listener holds dramatic irony (Damon's wrong assumption about the scent), the oracle's promise, and the protagonist's vulnerability. This split — oracle promise plus vulnerability — produces more productive forward desire than the current state of survival-horror plus trap-watching.

The cut is approximately four to five beats from the current antagonist-dominance sequence: the whipping can remain as a single beat (the threat's execution), the days-passing sequence should compress to one beat rather than two, and the oracle-resurfacing beat should replace the gap. The total beat count is maintained; the emotional content of the pre-merge stage is restored to protagonist-forward-desire rather than antagonist-threat-dominance.

---

## TEMPLATE NOTE

The winning version of a dual-POV oracle story keeps the oracle revelation as the arc's dominant emotional register through the merge. The protagonist's encounter with the supernatural space — the oracle, the seer, the cosmic recognition event — peaks in the middle of the arc, and the beats that follow are organized around the listener tracking what that revelation means: from the protagonist's interiority (her involuntary, fragile engagement with her own significance, even as she denies it), and from a secondary character's POV (his wrong assumption about the source of what he is sensing, which the listener holds as dramatic irony). The listener exits the winning version holding the oracle's unresolved promise and the dramatic-irony gap simultaneously — two forward-lean engines working in parallel, aimed at the merge point. The secondary character's wrong assumption is crucial: it tells the listener that the collision will happen, and that when it does, the protagonist's significance will force itself into the open against everyone's expectations.

RCPI6126 attempts this story shape and executes its oracle sequence with genuine strength — the crystal ball's response to the protagonist but not to the antagonist is a well-constructed reversal, and Damon's subsequent investigation with the wrong assumption ("It has to be Marcy") establishes the required dramatic irony. But after the oracle peak, the arc gives the antagonist six or more beats of systematic threat-execution — labeling, physical punishment, days of survival compression, and orchestrated errand — before arriving at the merge. By the time the protagonist enters the towel delivery, the oracle's promise has been buried under the punishment sequence. The listener is tracking the trap, not the oracle. The merge entry arrives on a listener split between protective-dread and destiny-excitement rather than carrying the oracle's unresolved question as the dominant forward-lean note.

The specific change needed: after the oracle peak and the external world-recognition beat (Cassandra's trembling recognition), the antagonist's threat should compress to a single beat — stated, not extended. Then one beat where the oracle vision resurfaces involuntarily despite the protagonist's survival-mode, confirming the oracle contact has changed something that cannot be erased. This keeps the oracle as a carried thread into the merge. The winning version of this story does not erase the oracle's revelation before the merge arrives; it carries the revelation — unprocessed, involuntary, impossible to suppress — into the collision, so that when Damon's scent-recognition fires and the listener sees the gap between his wrong assumption and what actually happened, the oracle's promise and the dramatic irony land together at full weight.

---

## RELATED FAILURES

**power_destroyed**: This cluster also involves an event that destroys the protagonist's access to something significant before the merge. The diagnostic distinction is mechanism and agent: in power_destroyed, a single event — often supernatural in scale or instantaneous in execution — produces the destruction, the protagonist is present and conscious of her own loss, and the listener's state is gut-punch shock at a witnessed destruction happening in real time. In antagonist_arc_dominance, the destruction is sequential across many beats, the antagonist orchestrates it rather than a supernatural force delivering it, and the protagonist is either absent or in survival-only mode during the key planning beats — the listener watches a trap being built across time rather than witnessing a single destruction event.

**altitude_collapse**: Both clusters produce a listener arriving at the merge with reduced urgency. The diagnostic distinction is what depletes the urgency: altitude_collapse requires a genuine Q1 peak — a specific high-stakes moment of forward lean — followed by descent beats that drain the listener from that peak before the merge arrives. antagonist_arc_dominance does not require a descent sequence; it operates by occupying narrative space with antagonist strategic beats that prevent the protagonist's arc from building sufficiently, or by displacing the protagonist after a peak with threat-execution beats rather than internal-state descent. The diagnostic question: did the listener's urgency fall from somewhere high because the story moved downward? → altitude_collapse. Did the antagonist's planning and punishment track crowd out the protagonist's arc, burying the oracle's promise under survival beats? → antagonist_arc_dominance.

**structural_constraint_early**: Both clusters produce a listener holding too many simultaneous narrative threads before the merge. The diagnostic distinction is the type of threads: structural_constraint_early disperses attention across different protagonist-facing emotional types — bond premonition, supernatural contact, external threat, spiritual crisis — each opening simultaneously without prior resolution. antagonist_arc_dominance does not disperse attention across different emotional types; it redirects listener attention from the protagonist's interiority to the antagonist's strategic execution, reducing the protagonist to a reactive figure while the antagonist drives plot. The diagnostic question: is the listener overwhelmed by too many different protagonist-facing concerns arriving at once? → structural_constraint_early. Is the listener watching an antagonist execute a trap across multiple beats while the protagonist recedes into survival-only mode? → antagonist_arc_dominance.

**damon_pov_lockout**: Both clusters involve a non-protagonist taking over arc space at the listener's expense. The diagnostic distinction is who displaces and what the displacement produces: damon_pov_lockout replaces the female protagonist's interiority with the male protagonist's interiority — the listener is still inside a protagonist's perspective, just the wrong one, and arrives at the merge carrying Damon's urgency. antagonist_arc_dominance replaces protagonist interiority with antagonist strategic action — the listener is not inside any protagonist's perspective; they are watching external threat-execution from the outside, and arrive at the merge carrying protective dread for the protagonist's survival rather than any protagonist's forward lean. The oracle's promise — unprocessed and involuntary — is what antagonist_arc_dominance buries; damon_pov_lockout does not involve a buried cosmic promise, only a misoriented identification.

---

### ROF — pure_victimhood

BEAT PATTERN SIGNATURE
⚠️ THEORETICAL ENTRY — 0 confirming ROF scripts in current dataset. This pattern is confirmed in FITP (see FITP entries: pure_victimhood_opening, pure_victimhood_accumulated — two scripts each). In ROF, every script in the current loser dataset retains some supernatural identity signal; pure_victimhood as a zero-signal arc has not yet been confirmed from a tested ROF script. This entry documents the failure mechanism from first principles so the tool can route writers who submit Q1s matching this pattern. Upgrade to evidence-based when a confirming ROF loser script is identified.

The protagonist exists in Q1 as a body to which things happen. The opening beats establish the conditions of her oppression: beatings, humiliation, wolflessness used as proof of worthlessness, pack hierarchy that assigns her no agency and no future. The beats continue accumulating: another punishment, another indignity, another confirmation that no power exists within her to change her situation. No beat establishes any supernatural identity signal — no wolf stir, no narrator reveal about hidden bloodline, no oracle recognizing her nature, no anomalous physical sensation signaling the mate bond is present. The listener accumulates protective empathy for a protagonist who is defined entirely by what has been done to her. The forward-lean question is "when will the suffering stop?" — not "what IS she?" or "what happens when she meets the Alpha?" The Q1 ends with the protagonist moving toward the merge as a passive body completing a task, carrying no active supernatural question. The base's recognition mechanics require a listener holding a specific anticipatory state that this Q1 never installs. Pattern confirmed 0 ROF scripts — treat as theoretical until a confirming script is found.

BASE SCOPE
ROF. Theoretical — the pattern is structurally incompatible with ROF base entry mechanics regardless of confirming script count. The ROF merge (kitchen slap; towel delivery encounter) is designed to fire as the listener's first experience of the mate-bond collision. For that moment to land at full force, the listener must arrive holding some version of "this is the meeting that will change everything" — a question about Talia's nature, a sense that the universe has been building toward this moment. A listener holding only accumulated grief about a protagonist with no supernatural identity has no question for the merge to answer. The failure mechanism applies to any Q1 on the ROF base that installs zero supernatural identity signals.

SEVERITY RANGE
Theoretical — CPI not yet quantified from a confirmed ROF loser script. From FITP confirming scripts (pure_victimhood_opening: 2 scripts, pure_victimhood_accumulated: 2 scripts), the pattern produces CPIs in the higher range of the loser distribution. Recoverability is moderate: a single well-placed supernatural identity beat can install the forward question the merge needs, without dismantling the oppression arc.

FIX SCOPE
Beat-level — a single supernatural identity signal beat is absent from the arc; inserting one well-placed beat anywhere in the Q1 installs the forward question the merge needs without restructuring the oppression arc that surrounds it.

WHAT THIS FAILURE IS
The writer's intent is to maximize listener empathy for the protagonist before the Alpha encounter begins. The instinct is correct — a listener who deeply cares about Talia will feel the mate recognition more forcefully when it arrives. The failure is that empathy and anticipation are distinct listener states, and the ROF merge needs anticipation, not only empathy.

Empathy requires a listener who has been positioned alongside the protagonist's suffering and who wants her pain to end. Anticipation requires a listener who has been given a specific open question about the protagonist's nature or future that the upcoming encounter will answer. A listener holding pure empathy-without-anticipation experiences the kitchen slap or the towel delivery as "another event in a world that keeps punishing Talia." The dramatic irony — the listener knowing Damon is her mate before Talia does — cannot operate if the listener has been given no cosmic frame for who Talia is and what Damon's arrival means. The cosmic frame must be installed in Q1, even minimally, for the merge to fire as cosmic collision rather than narrative event.

The defining marker of this failure: scan the full beat table for any listener_state or underlying_emotion annotation that positions Talia's identity as a question — something the listener holds as unresolved and expects the story to answer. If no such annotation exists — if every beat's listener state is about what is being done to Talia rather than about what Talia is — pure_victimhood is active.

PS CONTRIBUTION
When a PS is used, it typically exits with the listener holding a specific question about the Alpha-protagonist dynamic: "when the hunter catches his prey, will she be afraid, or will she feel the bond?" or "who is the wolfless girl who doesn't know she is the Alpha's mate?" A PS that exits on a supernatural frame creates a forward question the Q1 must then develop. A pure_victimhood Q1 receives this PS-primed question and then fails to develop it — the Q1 proceeds entirely through suffering beats without any beat that picks up the supernatural thread the PS installed.

When no PS is used (base script), the first beat of Q1 must carry the entire frame-setting load. A pure_victimhood Q1 with no PS opens on the suffering condition directly, never establishing any supernatural identity question, and the listener has no cosmic frame for the merge that follows.

EARLY WARNING SIGNAL

Primary routing signal: Scan the full beat table. Find any beat whose listener_state or underlying_emotion annotation contains any of the following: wolf, bond, mate, supernatural, power, destiny, chosen, bloodline, goddess, recognition, cosmic, oracle, silver, or any variant suggesting the protagonist has a hidden nature that the world has not yet seen. If no such beat exists in the entire Q1 — if listener_state annotations contain only suffering, empathy, outrage at injustice, protective identification, grief, and patience — the Q1 is pure_victimhood regardless of how compelling the individual beats are.

Supplementary signals identifiable from the beat table:

First: Every listener_state annotation answers the question "what is being done to Talia?" rather than "what is Talia?" When the dominant register is injustice-witnessing rather than identity-questioning, the Q1 is generating the wrong forward-lean type.

Second: The beat that should carry the supernatural reveal — the wolf stir, the narrator aside about bloodline, the anomalous physical sensation at the mate boundary — is absent entirely, replaced by another punishment or humiliation beat. Writers using this pattern often have more suffering beats than the arc needs because the supernatural identity beat was cut or never written.

Third: The listener's question at the final pre-merge beat is a passive version of "when will this change?" — open about a future agent, not active about a specific mechanism. "Someone must save her eventually" is empathy-patience. "What happens when the Alpha arrives and the bond activates?" is urgency-anticipation. The passive form confirms pure_victimhood.

WHERE IT BREAKS
Arc stage: Distributed across the entire Q1. Unlike altitude_collapse (which has a genuine peak followed by descent) or grief_accumulation (which has a James arc that closes out a live question), pure_victimhood has no single break event — it never builds the forward-lean state that other failure patterns start from and then lose.

What the arc is doing: The writer stacks suffering beats to maximize the protagonist's oppression portrait — each beat adds another confirmation of how completely the pack has defined her as worthless. The cumulative effect is intended to make the Alpha's eventual recognition more powerful. The structural problem is that cumulative suffering generates cumulative empathy without generating cumulative anticipation. By the Q1's end, the listener has maximum empathy and minimum active forward lean toward the specific upcoming event.

Character state impact: The protagonist arrives at the merge defined entirely by her oppression — what the pack has decided she is. She has no internal evidence that she is anything other than what her oppressors have told her. This state is emotionally real and cinematically sympathetic, but it is not the state the ROF base's first beat requires. The kitchen slap needs a protagonist who has something concealed — the listener needs to feel the irony of the slap landing on someone who IS the Alpha's mate. If Talia has no supernatural identity established in Q1, the listener cannot feel that irony.

Listener state impact: The listener arrives at the merge in passive protective stance. They want Talia's suffering to end. When the merge begins — when Marcy strikes Talia in the kitchen, or when Talia enters the towel delivery corridor — the listener is positioned to feel "the cruelty continues" rather than "the collision begins." The base's first beat lands as continuation of established oppression rather than as rupture of it.

CHARACTER STATE CHAIN
The arc has no distinct phases — it is characterized by the absence of a break event. The protagonist moves from oppression beat to oppression beat, accumulating suffering without any beat that pivots her arc toward a supernatural identity question. Before, during, and at the merge: the protagonist is defined by what has been done to her. The character state at the merge is the same category as the character state at beat 1 — only the specific indignity has changed.

The structural contrast with grief_accumulation: in grief_accumulation, the protagonist has a past event (rejection by James) that generates grief, which closes a forward question rather than opening a Damon-directed one. In pure_victimhood, there is no past event that generated hope and then loss — there was never hope to lose. The protagonist enters the Q1 at the floor and stays there.

LISTENER STATE CHAIN
Beats 1 through N (entire Q1): The listener accumulates protective empathy. Each beat adds another layer of "this is wrong and should not be." The emotional register deepens in intensity but does not change in type. The listener is not building urgency toward a specific encounter — they are building outrage at a condition. The forward-lean question "when does this change?" is open and passive, not pointed toward Damon specifically.

At merge: The listener arrives holding diffuse protective urgency. They want something to intervene. The base's kitchen scene shows them Damon intervening (via the Marcy-slap dynamic), but the listener's state — "intervention needed" — is satisfied by any intervention, not specifically by mate-bond recognition. The cosmic significance of who is intervening and what it means is invisible to a listener who has been given no cosmic frame for Talia's identity.

RECOVERY WINDOW
Single intervention: add one beat in the first quarter of Q1 that installs a supernatural identity signal. The beat does not need to be dramatic or conclusive — a narrator aside ("what no one in the Red Moon pack knew was that her wolf was not absent, only sealed"), a brief physical anomaly (a warmth at her wrist when the Alpha's name is spoken), or a secondary character's private recognition ("the pack healer had seen Talia's birth records; she never told anyone what bloodline she saw") is sufficient. The beat installs the identity question the listener needs to hold. All subsequent suffering beats then carry a new valence: the listener is not only outraged by the injustice, they are waiting for the moment the hidden nature surfaces. That waiting-state is what makes the merge land as revelation rather than as continuation.

WHY THIS STATE FAILS AT MERGE
The ROF base's recognition mechanics are built on a specific listener state: the listener knows (from the PS or Q1's supernatural signal) that Talia is Damon's mate before Talia knows it. The kitchen slap's dramatic power comes from the listener watching Marcy strike the Alpha's fated mate without knowing what she is doing. The mate-scent activation, the recognition beat, the dramatic irony — all of these require the listener to already hold a specific question: "what happens when Damon senses his mate?" Without that question, the listener watches the kitchen scene as domestic violence with a powerful stranger present, not as cosmic irony detonating.

The base was designed for a listener arriving in anticipatory dread: they know something momentous is about to happen, they know Talia doesn't know it, and the gap between what they know and what she knows IS the dramatic irony that makes the merge's recognition beat land. Pure_victimhood removes this gap entirely. The listener and Talia arrive at the merge with exactly the same knowledge: none.

SCRIPTS + EVIDENCE
No confirming ROF scripts in current dataset. See FITP entries (pure_victimhood_opening, pure_victimhood_accumulated) for confirmed instances on the FITP base — the failure mechanism (zero supernatural identity signal, listener holds only empathy-patience) is structurally identical across both bases; the specific merge mechanics differ.

To contribute a confirming ROF script: identify a tested ROF Q1 where the beat table contains no listener_state or underlying_emotion annotation referencing the protagonist's supernatural nature, wolf, mate bond, bloodline, or hidden identity. Confirm: CPI above the ROF loser median. Add script code and CPI to this section with verbatim evidence quotes.

STRUCTURAL FIX
The fix is a single beat addition, not a structural overhaul. The suffering arc does not need to be reduced — the listener's protective empathy is not the problem. The problem is the absence of a supernatural identity signal. Adding one installs the forward-lean question without disturbing the arc's emotional texture.

Peak = The moment of maximum oppression clarity in the Q1 — the beat where the listener most fully understands what has been done to Talia and how completely the pack has suppressed her nature. This beat already exists and is doing its job. Keep it.

Supernatural identity signal (the addition) = One beat, placed in the first half of Q1, that establishes a question about Talia's nature the listener cannot yet answer. What this beat must do: tell the listener that Talia IS something more than what the pack has decided, without resolving what that something is. Three valid forms:

Form 1 — Narrator-delivered dramatic irony: The narrator reveals the hidden fact directly to the listener ("what none of them knew — what Talia herself did not know — was that her wolf had not failed to emerge; it had been sealed by the same curse that destroyed the original bond"). The listener now holds the secret and watches subsequent suffering beats with anticipatory irony.

Form 2 — Anomalous physical signal: A moment when Talia's body responds to something the pack cannot see — a warmth that moves through her when an Alpha's name is spoken, a pull toward a direction that has no rational explanation, a flash of silver at the edge of her vision that no one else sees. The listener registers this as a signal the story will eventually explain.

Form 3 — Secondary character recognition: Someone in Talia's world privately recognizes something about her that the pack hierarchy has suppressed — a pack healer who saw birth records, an older Omega who watched her as a child and knows what color she should have turned, an antagonist who privately fears her for a reason they refuse to name aloud.

Collision = The merge scene. The listener now arrives carrying "something in her is hidden" alongside "the world has punished her for being hidden." The kitchen slap lands as "here is the world striking the person it has been suppressing, not knowing what it is suppressing." That is the ironic gap the base requires.

TEMPLATE NOTE
Theoretical — no confirming ROF scripts. No winner arc comparison available from the ROF loser dataset. See FITP winner templates for confirmed supernatural-identity-signal beats in FITP-base Q1s. For ROF-base writers: winning ROF arcs consistently install the supernatural identity signal in the first 20% of Q1 (see winner templates in 5B-1 documentation). A writer whose Q1 has no such beat in the first 20% should add one before the first major suffering escalation beat.

What your script does instead: Your Q1 spends every beat establishing and deepening the oppression condition. Each beat confirms that the world has decided Talia is worthless. No beat tells the listener that the world is wrong in a specific, supernatural way — only in a moral and emotional way. The moral wrong is visible; the supernatural wrong is invisible.

The specific change: Find the beat that establishes the first (or most significant) act of oppression in your Q1. Add a one-beat supernatural signal before or within two beats after it: narrator-delivered dramatic irony, an anomalous physical sensation, or a secondary character whose reaction betrays suppressed knowledge. That beat reframes everything that follows.

RELATED FAILURES

grief_accumulation (ROF, pre-merge): Both clusters arrive at the merge without a Damon-directed forward question. The diagnostic distinction is the mechanism: grief_accumulation has a James-directed past arc that closes out a live question before a Damon-directed one can form — a specific event (rejection, loss) produces the forward-lean drought. pure_victimhood never had a live forward question to close out — it simply never installed one. The diagnostic question: was there ever a Damon-directed question in the beat table, even one that expired? If yes → grief_accumulation (or altitude_collapse). If no Damon-directed question was ever present → pure_victimhood.

altitude_collapse (ROF, pre-merge): altitude_collapse requires a genuine peak — a beat of maximum Damon-relevant urgency — followed by descent. pure_victimhood has no such peak to fall from. The diagnostic question: find the beat with the highest listener urgency in the Q1. Is that urgency directed toward Damon or toward the mate encounter? If yes → altitude_collapse (the question is whether the urgency was maintained or lost). If no → pure_victimhood.

power_destroyed (ROF, pre-merge): power_destroyed establishes a genuine power signal — typically a supernatural event showing the protagonist's true nature — and then destroys it before the merge. pure_victimhood never establishes the power signal in the first place. The diagnostic question: was there any beat where the protagonist's supernatural identity was established as present and real, even briefly? If yes then destroyed → power_destroyed. If the signal was never established → pure_victimhood.

---

### ROF — comfort_irony

BEAT PATTERN SIGNATURE
⚠️ THEORETICAL ENTRY — 0 confirming ROF scripts in current dataset as a distinct pattern. The closest confirmed ROF instance (RCPI1937) is assigned to premature_warmth_resolution, which captures the version where warmth is delivered as a completed payoff beat before the merge. comfort_irony as a distinct pattern — female protagonist's interiority present and active throughout Q1, but oriented toward warmth, trust, or positive anticipation of the encounter rather than dread — has not yet been confirmed from a tested ROF script independent of premature_warmth_resolution. This entry documents the failure mechanism from first principles. Upgrade to evidence-based when a confirming ROF loser script is identified that meets the pattern definition without being classifiable as premature_warmth_resolution.

The Q1 establishes the female protagonist's interiority fully and with craft — this is NOT damon_pov_lockout, where interiority is absent. The protagonist has an active inner life throughout Q1. The failure is in the direction of that interiority: she is oriented toward Damon with warmth, curiosity, growing attraction, or positive anticipation rather than with dread, fear, or conflict. Her arc moves toward wanting to be found, wanting the encounter to proceed, feeling increasingly drawn to the Alpha rather than increasingly alarmed. The listener's identification with the protagonist's inner life produces a listener who arrives at the merge positioned to WANT the collision to happen in a positive way — to be excited for Talia rather than in dread on Talia's behalf. The base's recognition mechanics require dread-irony, not comfort-irony: the listener must feel "something terrible/cosmic/irrevocable is about to happen to this protagonist" not "something wonderful is about to happen for this protagonist." Pattern confirmed 0 ROF scripts as distinct from premature_warmth_resolution — treat as theoretical until a confirming script is found.

BASE SCOPE
ROF. Theoretical — the pattern is structurally incompatible with the ROF base's irony mechanics regardless of confirming script count. The ROF merge (kitchen slap; towel delivery encounter) is built on dread-irony: the listener knows what Talia does not, and that knowledge produces dread (something is about to happen that will upend her world) rather than comfort (something is about to happen that she has been hoping for). If the listener arrives at the merge in comfort-anticipation mode — already wanting the encounter, already positioned as supporter of the protagonist's growing feelings — the kitchen slap registers as a setback to be overcome rather than as the first beat of a cosmic collision.

SEVERITY RANGE
Theoretical — CPI not yet quantified from a confirmed ROF loser script. The structural mechanism (wrong irony direction) is one of the most fundamental failures in the library: it inverts the base's designed emotional architecture at the listener level. Severity is likely high. Recoverability is moderate: the fix is not to remove female interiority (which is an asset) but to reorient its direction from comfort-toward-encounter to dread-toward-encounter.

FIX SCOPE
Beat-level — specific interiority beats orient the protagonist toward the encounter with warmth, attraction, or positive anticipation; reorienting those beats from comfort-seeking to avoidance-seeking (protagonist trying to stay invisible, not approaching the encounter willingly) resolves the irony direction without removing female interiority.

WHAT THIS FAILURE IS
The ROF base's dramatic irony runs in a specific direction: the listener knows Damon is Talia's fated mate before Talia does. The emotional valence of this irony must be dread, not comfort. Dread-irony means: the listener watches a protagonist who has no idea that the powerful, dangerous Alpha whose world is about to intersect with hers IS cosmically bound to her — and this knowledge fills the listener with anticipatory tension, not happiness. The listener is not rooting for a romance; they are watching a cosmic event arrive for a protagonist who is not ready for it.

comfort_irony inverts this valence. A protagonist whose interiority shows growing attraction, curiosity, or positive anticipation toward the Alpha experience positions the listener to root for the romance rather than to feel dread-irony about the collision. The listener's question becomes "will she get what she's hoping for?" instead of "what happens when this collision that she can't prevent finally lands?" The answer to the comfort-irony question — "yes" — is delivered by the base's recognition sequence, but it arrives as wish-fulfillment rather than as cosmic revelation. Wish-fulfillment produces lower emotional force than cosmic-revelation.

The key diagnostic distinction from premature_warmth_resolution: premature_warmth_resolution is about warmth being DELIVERED to the protagonist as a payoff beat (she receives protection, public naming, tenderness) before the merge. comfort_irony is about the protagonist's interiority being oriented TOWARD warmth — she is seeking it, anticipating it, feeling growing attraction — without necessarily receiving it yet. Both undermine the merge's dread-irony, but through different mechanisms. The fix differs: premature_warmth_resolution requires removing the payoff beats; comfort_irony requires reorienting interiority from comfort-seeking to dread-of-the-encounter.

PS CONTRIBUTION
A PS that exits on the frame "when the hunter finds his prey, will she feel the bond?" positions the listener to watch the Q1 for signs of the bond activating and for signs of danger to the protagonist. A comfort_irony Q1 receives this PS and then develops the protagonist's interiority in a direction that answers the PS's forward question too positively — she is already feeling something like the bond, already oriented toward it warmly. The PS's question (will she feel it?) is answered by the protagonist's own internal state (yes, and she welcomes it) before the merge delivers the cosmic answer. The PS-primed anticipation is discharged into the protagonist's warming interiority rather than held in tension through the merge.

EARLY WARNING SIGNAL

Primary routing signal: Read the female protagonist's listener_state and underlying_emotion annotations across the full Q1. Apply this test: when the protagonist thinks about the Alpha or about the upcoming encounter (directly or indirectly), does her internal register contain comfort-oriented words — warmth, attraction, curiosity about him, hope, safety, drawn to, wondering about, wanting to see — OR does it contain dread-oriented words — fear, terror, dread, avoidance, hoping NOT to see, not wanting to draw attention, alarm? If comfort-oriented words dominate the protagonist's Damon-directed inner life, comfort_irony is active.

Supplementary signals:

First: The protagonist's strongest emotional moment in Q1 is oriented toward the encounter as something she wants rather than as something she fears. If the Q1's peak urgency-state is "lean-in curiosity about the Alpha" or "wanting to be seen by him" rather than "dread of the encounter," the irony direction is wrong.

Second: The listener state at mid-arc shows the listener positioned as supporter of the protagonist's feelings ("rooting for her to feel hope," "wanting her to let herself believe," "invested in whether he will find her") rather than as dread-holder ("knowing something terrible and irrevocable is approaching," "watching a protagonist who doesn't see what's coming").

Third: The final pre-merge beat shows the protagonist moving toward the encounter with positive internal orientation — she is not executing a coerced task while carrying dread; she is moving toward an encounter she anticipates, however cautiously, with some version of hope or warmth.

WHERE IT BREAKS
Arc stage: Distributed across Q1 — the irony direction is wrong throughout, not at a single break point.

Character state impact: The protagonist arrives at the merge in a state of positive anticipation or warmth-seeking — she is not in the servant-mode openness the base requires, because "openness" in her case means openness toward the encounter as a positive event rather than the required state: a protagonist who has no frame for what is about to happen to her and who arrives in her ordinary condition without expecting anything cosmic.

Listener state impact: The listener arrives at the merge already positioned on the protagonist's side in a warmth-seeking orientation. The kitchen slap requires the listener to feel cosmic irony: Marcy striking the Alpha's fated mate. If the listener has been positioned to root for the protagonist to find warmth, the slap reads as "her hope is interrupted" rather than "a cosmic collision has begun." The difference is between a setback in a romance arc and the opening beat of a cosmic event.

CHARACTER STATE CHAIN
Before break (full Q1): The protagonist moves through oppression beats with an inner life that includes, consistently, some version of warming interest in the Alpha — even if cautious, even if self-corrected. The self-correction ("she told herself this was foolish") does not fix the problem because the underlying emotion driving the self-correction is still warmth. The arc form is: warmth → self-denial of warmth → brief neutrality → warmth returning.

At merge: The protagonist arrives in a state of suppressed positive anticipation — she is going toward something she both fears and wants, with the wanting component equally weighted or larger. Dual-orientation (wanting + fearing) is not the same as dread-irony. Dread-irony requires fearing-and-not-knowing-what-she-is; the protagonist in comfort_irony knows at some level that she is moving toward something significant and welcomes it at some level.

LISTENER STATE CHAIN
Throughout Q1: The listener identifies with the protagonist's interiority and absorbs its comfort-orientation. They begin to root for the encounter to go well — to produce the warmth the protagonist is cautiously anticipating. This is investment in the protagonist's emotional arc rather than dread-irony positioning.

At merge: The listener holds "I want this to go well for her" rather than "something cosmic is about to happen to her." The base cannot use the first state — it needs the second. The kitchen slap arrives as an obstacle in a warmth-arc the listener has been rooting for, not as the opening beat of a collision the listener has been dreading.

RECOVERY WINDOW
The recovery intervention does not remove female interiority — it reorients it. Find the beat in the Q1 where the protagonist's inner life first turns toward warmth, attraction, or positive anticipation of the encounter. That beat needs to be replaced with a dread-oriented equivalent.

Dread-oriented equivalents for common comfort beats:
— "Warmth moves through her when his name is spoken" → "A warning moves through her when his name is spoken — instinct, not attraction; whatever this pull is, it will not be safe"
— "She finds herself hoping he will notice her" → "She finds herself dreading that he will notice her — a servant without a wolf cannot afford the Alpha's attention"
— "The thought of his presence makes her feel something she has no name for" → "The thought of his presence makes her feel something she has no name for, and this is exactly why she must not be anywhere near him"

The governing principle: the protagonist's interiority toward the Alpha should be AVOIDANCE-SEEKING, not ENCOUNTER-SEEKING. Her failure to avoid the encounter — because the universe forces the collision — is what makes the merge feel cosmic. If she is approaching the encounter with warmth, the collision loses its cosmic force because it appears to be what she wanted, not what was imposed on her.

WHY THIS STATE FAILS AT MERGE
The ROF base's dramatic irony is built from the gap between what Talia knows and what the listener knows. The listener knows she is Damon's mate; Talia does not. This gap generates dread (not comfort) because the mate recognition will change Talia's life fundamentally and irreversibly — and she is arriving at the merge without preparation for this. The listener's dread comes from knowing the collision is coming for a protagonist who doesn't know it is coming and who is not equipped to handle it.

comfort_irony reduces this gap. A protagonist who is oriented toward the encounter with warmth knows at some level that something is coming. The listener who identifies with her comfort-orientation is not holding the full dread-irony gap — they are rooting for a romance that the protagonist herself seems to be half-welcoming. The base cannot deliver "cosmic ambush" to a listener positioned to receive "wish-fulfillment." The irony is inverted, and the CPI impact follows.

SCRIPTS + EVIDENCE
No confirming ROF scripts in current dataset that meet the definition of comfort_irony as distinct from premature_warmth_resolution. RCPI1937 (the closest ROF match) is assigned to premature_warmth_resolution — it delivers warmth as a completed payoff (protection bond granted, estate arrival, being named Luna) rather than showing the protagonist in a purely warmth-seeking interiority orientation.

To contribute a confirming ROF script: identify a tested ROF Q1 where the beat table shows female protagonist interiority consistently oriented toward the Alpha with warmth, attraction, or positive anticipation — WITHOUT warmth being delivered as a payoff beat before the merge. Confirm: CPI above the ROF loser median. Add script code and CPI with verbatim evidence quotes.

STRUCTURAL FIX
Locate every beat in the Q1 where the protagonist's inner life contains warmth-oriented language directed at the Alpha or at the upcoming encounter. Apply the reorientation rule: convert warmth-seeking to avoidance-seeking in the protagonist's interiority, while leaving the external events unchanged.

The three-beat formula applies:
Peak = The beat of maximum dread-irony in the Q1 — the moment when the protagonist is most clearly moving toward the encounter against her will or without knowing what it means. If this beat exists in the Q1 but is undermined by surrounding comfort beats, it is recoverable. If no such beat exists, the peak must be built.

External trigger = Something that forces the protagonist toward the merge encounter before she has processed what is about to happen. The trigger must catch her in avoidance-mode, not in approach-mode. She is trying to complete her task and disappear; the trigger puts her in Damon's world before she can execute the disappearing.

Collision = The merge. The listener arrives holding the protagonist's dread (she was trying not to be noticed by the Alpha) and the listener's knowledge (she IS his mate). That gap — her trying to be invisible vs. the listener knowing she cannot be — is the dread-irony the base requires.

TEMPLATE NOTE
Theoretical — no confirming ROF scripts. No winner arc comparison available from the ROF loser dataset.

What a winning arc of this type does: A Q1 that establishes strong female interiority while maintaining dread-irony orientation shows the protagonist actively avoiding the Alpha encounter — completing tasks while hoping to remain invisible, feeling alarm rather than warmth when his name is mentioned, recoiling internally from the possibility of drawing his attention. Her interiority is rich and specific but the direction of that richness is away from the encounter, not toward it. The listener, knowing she is his mate and that she cannot avoid him, feels the cosmic pressure building. When the merge fires, the listener's dread is vindicated.

What your script does instead: Your Q1 shows the protagonist's inner life orienting toward the Alpha with warmth, attraction, or growing positive anticipation. The merge arrives as the beginning of something the protagonist (and listener) have been half-hoping for — not as the cosmic ambush the base was built to deliver.

The specific change: Find the warmth beat in the protagonist's inner life that is most clearly oriented toward the Alpha or toward the encounter. Convert its underlying_emotion from warmth to avoidance-alarm: instead of being drawn toward him, she is alarmed by what the pull means and instinctively moves away from it. Apply this conversion to every warmth-orientation beat in the Q1. The events do not change; only the protagonist's inner relationship to those events changes.

RELATED FAILURES

damon_pov_lockout (ROF): In damon_pov_lockout, the female protagonist's interiority is absent — the arc is dominated by the male protagonist's perspective. In comfort_irony, the female protagonist's interiority is fully present but oriented in the wrong direction. The diagnostic question: is female interiority present at all? If no → damon_pov_lockout. If yes but warmth-oriented → comfort_irony.

premature_warmth_resolution (ROF): The two most similar patterns in the library. The diagnostic distinction is mechanism: premature_warmth_resolution delivers warmth as a completed payoff beat — an external event (public naming, protection bond granted, tenderness received) gives the protagonist warmth she experiences as an arrival. comfort_irony shows the protagonist's interiority as warmth-seeking — she is approaching the encounter with positive orientation, but warmth has not yet been delivered as a payoff. In premature_warmth_resolution, something happened that gave her warmth; in comfort_irony, she wants warmth and is moving toward it. The fix differs: premature_warmth_resolution requires removing the payoff beats; comfort_irony requires reorienting the protagonist's directional desire away from encounter-seeking.

power_destroyed (ROF): power_destroyed creates a listener in grief at a loss of the cosmic promise; comfort_irony creates a listener in warmth-anticipation toward the cosmic promise. Both fail to produce dread-irony at the merge, but from opposite directions (loss vs. anticipation). If the dominant register is grief at what was taken → power_destroyed. If the dominant register is warmth toward what is approaching → comfort_irony.

---

## ROF — UNRESOLVED PATTERNS

The following ROF loser scripts do not fit any existing cluster. They are documented here so the pattern is not lost. Each warrants its own entry once a second confirming script is found.

### RCPI6994 — Complicit Scheme Irony

**Status:** Unresolved — single ROF loser with no matching cluster. q1_pct=18.2, CPI unknown (spend: see inventory), PS=Base.

**Pattern description:** Talia is coerced by Marcy into writing a love letter on Marcy's behalf to Alpha Damon. The scheme requires Talia to use her own authentic voice and genuine feeling — the emotional quality of the letter is real, only the attributed sender is false. The mate bond activates via the letter's scent (Talia's scent on the paper, Damon responding to it). The listener holds a specific form of dramatic irony: they know the "real" sender is Talia, but the story has made Talia complicit in directing Damon's attention toward Marcy. When the mate pull activates via scent, both Damon (misled about the sender) and Talia (unaware her scent is doing the work) are acting without full information. The listener holds both sides of the irony.

**Why it doesn't fit existing clusters:**
- Not damon_pov_lockout: female interiority is present and active throughout
- Not structural_constraint_early: the Q1 has one coherent arc (the letter-writing scheme), not competing threads
- Not self_cancellation: Talia does not dismiss the signal — she doesn't know she sent one
- Not comfort_irony: she does not approach the encounter with warmth; she is writing for Marcy's benefit
- Not grief_accumulation: no James arc, no backward-oriented grief
- Not initiative_self_trap: the coercion is real; she doesn't fully grasp what she is walking into

**What makes it distinctive:** The listener's dramatic irony is inverted from the standard ROF setup. Normally: listener knows Talia is Damon's mate, Talia doesn't. Here: listener knows Talia's scent is reaching Damon through the letter, Talia doesn't know the letter's scent is the real communication. The scheme designed to benefit Marcy is actually Talia's mate bond introducing itself. This "complicit scheme irony" is a mechanically distinct failure mode.

**Second confirming script:** When a second ROF loser with this mechanism is found, convert this note into a full 15-section entry.

---

## FITP FAILURE SIGNATURES

### FITP — altitude_collapse
*(to be written — Phase 3)*

---

### FITP — near_death_float
*(to be written — Phase 3)*

---

### FITP — pure_victimhood_opening
*(to be written — Phase 3)*

---

### FITP — altitude_collapse_grateful_retreat
*(to be written — Phase 3)*

---

### FITP — altitude_collapse_defeat_after_peak
*(to be written — Phase 3)*

---

### FITP — thread_overload
*(to be written — Phase 3)*

---

### FITP — pure_victimhood_accumulated
*(to be written — Phase 3)*

---

### FITP — power_destroyed ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — self_cancellation ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — violence_saturation ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — antagonist_pov_dominance ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — flashback_altitude_collapse ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — altitude_collapse_servant_montage ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — midpoint_antagonist_interruption ⚠️ singleton
*(to be written — Phase 3)*

---

### FITP — PS_primary ⚠️ singleton
*(to be written — Phase 3; structural failure — breaks at PS level, no Q1 arc break point)*

---

## Seeds — Wrong Arrival Types (from 5B-2 Merge Targets)

These entries are **proto-signatures** — written at 5B-2 depth (3-4 sentences describing the construction mistake and arrival state). They are SEEDS, not complete entries. Each will be expanded to full 5B-3 format depth by a writing agent using the actual loser beat tables and PS extractions for the scripts in each cluster.

Status: SEED (will be expanded)

---

### ROF Kitchen — Wrong Arrival Types

---

**SEED: GRIEF FRAME**

*Construction mistake:* The writer opens Q1 by showing Talia and Damon as adults already bonded, then has an Oracle sever the bond on screen — silver threads of light, Talia screams "No!", Damon roars "Talia!" The only forward signal installed is abstract: "fate never forgets."

*What the listener holds:* Grief + muted hope with no specific forward thread. The listener's first emotional experience was watching a love destroyed before they had any investment in it.

*What the base moment does:* The slap confirms that Talia's world is cruel, but there is nothing specific to watch for — only a vague promise of reversal. Marcy striking Talia lands as one more beat in a pattern of loss rather than the beginning of a cosmic correction.

*Failure type:* GRIEF FRAME — an abstract forward signal exists but the listener's dominant register is grief, not urgency.

*Evidence: RCPI3191 ($8.97)*

---

**SEED: SURVIVAL/DREAD FRAME**

*Construction mistake:* The writer opens with Talia near-dying in a rogue wolf attack engineered to force her wolf to awaken. The wolf test explicitly fails on screen. Talia is saved by an unrecognized Damon, then ordered to deliver towels while still recovering.

*What the listener holds:* Survival relief + disconnected curiosity about the mysterious black wolf. No mechanism has been established, no forward question planted. The dominant frame is compliance-and-hope-to-go-unnoticed.

*What the base moment does:* The kitchen slap — or in this case, the towel merge — lands into a listener watching Talia try to complete a task without incident. There is no cosmic reading available; the slap is just more cruelty.

*Failure type:* SURVIVAL/DREAD FRAME — Q1 opened with danger and closed with dread; urgency was spent on survival, not redirected toward a forward question.

*Evidence: RCPI5954 ($14.28)*

---

**SEED: PLAN/HOPE-CRUSH FRAME**

*Construction mistake:* The writer builds Q1 around Talia's plan to engineer Marcy's romance with Damon. The Q1 runs through multiple hope-crush cycles: Talia hopes, tries, gets punished, retreats to numbness, receives an unexpected opening, tries again.

*What the listener holds:* By the kitchen entry, the listener has watched Talia declare "hope is the most dangerous thing I can feel" and retreat to numbness. The dominant state is grief + muted hope with no specific mechanism or thread.

*What the base moment does:* The slap reads as another confirmation of the pattern, not as the opening beat of the answer. Despite a reasonably constructed PS (dramatic irony + plan), the Q1's repeated hope-crushing erases the PS's forward lean before the base begins.

*Failure type:* PLAN/HOPE-CRUSH FRAME — a plan-based Q1 that cycles through hope and defeat leaves the listener in exhausted resignation, not forward-lean urgency.

*Evidence: RCPI6994 ($7.61)*

---

### ROF Towel — Wrong Arrival Types

---

**SEED: ALTITUDE COLLAPSE (ROF Towel)**

*Construction mistake:* Q1 contains a genuine high-drama peak — rogue wolf attack, supernatural revelation, major confrontation — but then resolves to a three-day time-skip and the towel errand assigned as a recovery chore. The errand follows the dramatic collapse rather than being the direct continuation of urgency.

*What the listener holds:* Survival relief from the drama peak, followed by emotional descent to mundane servant routine. RCPI5954 produces this exactly: Damon's black wolf crashes through brush to defeat the rogue (spectacular), then three-day hospital wing, Luna Layla ordering towels delivered. The listener has been walked from epic to resignation; Talia's final beat before the door is "Please don't let him be in his room" — pure avoidance.

*What the base moment does:* The visual shock ("Marcy. On her knees.") arrives to a listener whose posture is avoidance-mirroring rather than forward-lean. The shock lands but cannot convert the state — the base must do all the work of re-establishing urgency that the Q1 gave up.

*Failure type:* ALTITUDE COLLAPSE — the Q1's climactic moment must be its last beat, not a beat from which the Q1 then descends to servant-compliance before merge.

*Evidence: RCPI5954 ($14.28)*

*Note: ALTITUDE COLLAPSE also appears in FITP Hospital wrong arrivals. The Q1 beat pattern that creates this failure is base-invariant. The merge failure manifests differently per base (ROF Towel: avoidance-mirror arrival; FITP Hospital: spent urgency arrival). When expanded to a full failure signature, treat as one entry with BASE SCOPE = Both.*

---

**SEED: AVOIDANCE STATE**

*Construction mistake:* The Q1 makes Talia's hope for the errand explicit — she prays or hopes or wills that Damon will not be in the room. Her last expressed desire is to complete the task without incident.

*What the listener holds:* Avoidance-mirroring. When Talia is hoping for absence, the listener enters the base hoping for absence — the exact opposite of the forward-lean state the visual shock requires.

*What the base moment does:* The base delivers the opposite of what the listener was hoping for. The shock registers as a disappointment of the wrong expectation rather than the arrival of a charged moment the listener was leaning toward. The mate-recognition beat that follows must reverse the listener's entire orientation inside the base itself — which is too late to function as the entry mechanism.

*Failure type:* AVOIDANCE STATE — a Q1 that ends on Talia's explicit dread-of-encounter installs the wrong emotional posture at the threshold, regardless of what the earlier Q1 beats built.

---

**SEED: PRE-FRAMED DISCOVERY**

*Construction mistake:* A beat before the errand tells Talia (or shows the listener) that Damon and Marcy are together in the guest suite — a servant whispers, an Omega makes a joke, a scene cut shows Marcy already in position.

*What the listener holds:* Anticipation of confirmation, not threshold ambush. If Talia knows what she is walking toward, the door-opening is entry into an expected scene rather than a disorienting collision.

*What the base moment does:* The visual delivers correctly ("Marcy. On her knees.") but the threshold ambush has already been discharged. The "world tilted" beat cannot fire because the world was already tilted in the listener's mind. The mate-recognition sequence is received as continuation of a known setup rather than an unexpected pivot.

*Failure type:* PRE-FRAMED DISCOVERY — the ambush quality of the threshold crossing is the towel entry's mechanism; pre-framing neutralizes it before the base begins.

---

### FITP Hospital — Wrong Arrival Types

---

**SEED: PREMATURE AWARENESS**

*Construction mistake:* Writer includes a beat where Talia observes Damon watching her in the hall, or the narrator reveals that Damon's recognition gaze fell specifically on her. Talia enters the hospital scene carrying the knowledge that a powerful Alpha paid attention to her.

*What the listener holds:* Talia aware of Damon's attention → the irony gap is partially collapsed. The listener knows Talia knows, which removes the information asymmetry the base requires.

*What the base moment does:* The hospital's "I have to leave before the Alpha finds me" reads as evasion of an established connection rather than the ironic misread of a convergence she cannot see. Luna Layla's towel errand becomes an implicitly charged assignment Talia is trying to dodge. The base's recognition beats arrive into a character who is already alert and watching rather than genuinely unknowing.

*Failure type:* PREMATURE AWARENESS — the dread-irony required by the base cannot fire because the information asymmetry has been partially collapsed in Q1.

---

**SEED: CLOSED LOOP**

*Construction mistake:* Q1 establishes Talia's suffering and then shows the power mechanism failing or being destroyed — power ritually sealed (RCPI3399), or wolf awakening test explicitly fails on screen. No hidden-power signal survives into the merge.

*What the listener holds:* The last impression is absence or loss — the power was tested and wasn't there, or it was shown and then destroyed. There is nothing specific to wait for.

*What the base moment does:* The hospital scene is just more ordinary suffering. The cryptic doctor's warning and violet-eye mirror are received without a prior irony frame to attach them to — standalone mystery beats without a loaded question to answer. The towel errand and "Please don't let him be in his room" produce avoidance-posture rather than urgency because Talia's dread mirrors the listener's own flat state.

*Failure type:* CLOSED LOOP — nothing was loaded for the base to discharge. The base delivers its first beats to a listener with no forward-lean question.

*Evidence: RCPI3399*

---

**SEED: ALTITUDE COLLAPSE (FITP Hospital)**

*Construction mistake:* Q1 peaks at a high-drama moment (rogue wolf battle, spectral rescue), then descends through routine servant beats before merge: three-day time skip, hospital wake-up, mundane towel errand. The hospital and towel dispatch were placed INSIDE the Q1, draining the altitude before the merge fires.

*What the listener holds:* Urgency installed at the Q1's high-drama peak, then actively drained by the descent through three days of survival routine. The listener arrives at the base's starting point in listlessness — they remember the peak but the energy has been spent down to resignation.

*What the base moment does:* The base opens into an already-spent emotional state. Even though the listener may technically know Damon is significant, the altitude drop has converted urgency to avoidance. The walking-in scene arrives without the listener's forward-lean to meet it — it is a new event rather than the discharge of a loaded question.

*Failure type:* ALTITUDE COLLAPSE — the Q1's climactic moment must be its LAST beat. A Q1 that peaks and then descends to servant-compliance before merge cannot recover listener urgency at the door.

*Evidence: RCPI5954 ($14.28) — canonical example for both ROF Towel and FITP Hospital.*

*Note: See ALTITUDE COLLAPSE seed in ROF Towel section. These two seeds will be merged into ONE full failure signature entry with BASE SCOPE = Both.*
