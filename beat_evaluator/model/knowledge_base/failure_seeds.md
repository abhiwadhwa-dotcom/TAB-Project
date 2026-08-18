# TAB Beat Evaluator — Failure Signature Library

**Date:** 2026-08-04
**Status:** Phase 2 IN PROGRESS — 5B-3 clustering COMPLETE (26 clusters). Phase 3 writing NEXT. Cluster map: `beat_evaluator/data/phase2_cluster_map.json`
**Sources:** 30 ROF loser beat tables + 23 FITP loser beat tables + PS extractions
**Purpose:** Q1 arc failure pattern detector. The tool scans a writer's submitted beat plan against these patterns — beat-first, not template-first.

---

## TABLE OF CONTENTS

### ROF Failure Signatures (11 clusters, 30 scripts)
- **power_destroyed** — RCPI3567, 3544, 3409, 3487, 6295, 3454 (6 scripts) | Breaks at: Midpoint | ☑ written
- **altitude_collapse** — RCPI3621, 1865, 3543, 6163, 6239, 6786, 2130, 5985 (8 scripts) | Breaks at: Pre-merge | ☑ written
- **self_cancellation** — RCPI2201, 6891, 5988 (3 scripts) | Breaks at: Midpoint | ☑ written
- **damon_pov_lockout** — RCPI6372, 6373, 6087, 6630, 6608 (5 scripts) | Breaks at: Midpoint | ☑ written
- **structural_constraint_early** — RCPI1956, 3562 (2 scripts) | Breaks at: Midpoint | ☑ written
- **grief_accumulation** ⚠️ singleton — RCPI3324 (1 script) | Breaks at: Pre-merge | ☑ written
- **premature_warmth_resolution** ⚠️ singleton — RCPI1937 (1 script) | Breaks at: Pre-merge | ☑ written
- **power_test_failure** ⚠️ singleton — RCPI3223 (1 script) | Breaks at: Midpoint | ☑ written
- **avoidance_posture_lock** ⚠️ singleton — RCPI6783 (1 script) | Breaks at: Pre-merge | ☑ written
- **initiative_self_trap** ⚠️ singleton — RCPI6414 (1 script) | Breaks at: Pre-merge | ☑ written
- **antagonist_arc_dominance** ⚠️ singleton — RCPI6126 (1 script) | Breaks at: Pre-merge | ☑ written

### FITP Failure Signatures (15 clusters, 23 scripts)
- **altitude_collapse** — RCPI3449, 3381, 2600 (3 scripts) | Breaks at: Pre-merge | ☑ written
- **near_death_float** — RCPI3777, 3978 (2 scripts) | Breaks at: Midpoint | ☑ written
- **pure_victimhood_opening** — RCPI3496, 4042 (2 scripts) | Breaks at: Opening | ☑ written
- **altitude_collapse_grateful_retreat** — RCPI5345, 5363 (2 scripts) | Breaks at: Pre-merge | ☑ written
- **altitude_collapse_defeat_after_peak** — RCPI4982, 5443 (2 scripts) | Breaks at: Midpoint | ☑ written
- **thread_overload** — RCPI4643, 5605 (2 scripts) | Breaks at: Pre-merge | ☑ written
- **pure_victimhood_accumulated** — RCPI5311, 5782 (2 scripts) | Breaks at: Midpoint | ☑ written
- **power_destroyed** ⚠️ singleton — RCPI4027 (1 script) | Breaks at: Opening | ☑ written
- **self_cancellation** ⚠️ singleton — RCPI3259 (1 script) | Breaks at: Pre-merge | ☑ written
- **violence_saturation** ⚠️ singleton — RCPI2602 (1 script) | Breaks at: Midpoint | ☑ written
- **antagonist_pov_dominance** ⚠️ singleton — RCPI4162 (1 script) | Breaks at: Opening | ☑ written
- **flashback_altitude_collapse** ⚠️ singleton — RCPI4057 (1 script) | Breaks at: Opening | ☑ written
- **altitude_collapse_servant_montage** ⚠️ singleton — RCPI5650 (1 script) | Breaks at: Pre-merge | ☑ written
- **midpoint_antagonist_interruption** ⚠️ singleton — RCPI5344 (1 script) | Breaks at: Midpoint | ☑ written
- **PS_primary** ⚠️ singleton — RCPI5430 (1 script) | Breaks at: PS-primary (structural) | ☑ written

### PS Failure Signatures (pre-story failures — 5B-4)
**ROF:** RW4 Vindication Pre-Declared Reversal | RW5 Alpha Seeking Pre-Contact
**FITP:** FW1 Untameable Alpha Fate-Bound | FW3 Cosmic Selection Dramatic Irony | FW5 Distinctive or Aberrant Exit States
*(7 of 12 PS clusters have structurally sound PSes — no failure signature needed; failures are Q1-side)*

### Seeds — Wrong Arrival Types (from 5B-2 Merge Targets)
These seeds document wrong-arrival failure modes for each base merge point. Full entries below.

**ROF Kitchen Entry (ROF-A):** GRIEF FRAME | SURVIVAL/DREAD FRAME | PLAN/HOPE-CRUSH FRAME
**ROF Towel Entry (ROF-D/E):** ALTITUDE COLLAPSE (base-invariant) | AVOIDANCE STATE | PRE-FRAMED DISCOVERY
**ROF Kitchen Midnight (ROF-F):** COMPULSION NOT ESTABLISHED | PRIOR SEARCH SHOWN (REDUNDANCY) | TALIA FOREWARNED
**ROF Damon Searches (ROF-G/H):** SINGLE PRIOR CONTACT | COMPULSION RESOLUTION PRE-SHOWN | ALTITUDE SPENT ON BASE CONTENT
**ROF Attic (ROF-I):** SEARCH ARC INSUFFICIENT | TALIA'S FEAR DEFLATED | INTIMACY PRE-SHOWN
**FITP-pre-A (Wolfsbane Beating):** GRIEF DESCENT PAST PEAK | RETROSPECTIVE GRIEF FOUNDATION | RECOGNITION ABSENT
**FITP Hospital (FITP-A):** PREMATURE AWARENESS | CLOSED LOOP | ALTITUDE COLLAPSE
**FITP Sylvie First Contact (FITP-D):** POWER DISCLOSED | ALTITUDE COLLAPSE INTO DUNGEON | ROMANTIC TRACKING OVERRIDE
**FITP Servant Life (FITP-E):** SYLVIE UNKNOWN | POWER SPENT | HOPE DESTROYED
**FITP Delegation / Suite (FITP-F/G):** PREMATURE ENCOUNTER | ALTITUDE COLLAPSE | AWARENESS CONTAMINATION

---

## SEEDS — FULL CONTENT

### ROF-F Wrong Arrival Seeds (Kitchen Midnight Entry)

**Wrong Arrival Type 1 — COMPULSION NOT ESTABLISHED**

*Construction mistake:* The writer shows the ROF-E suite discovery — Talia walks in on Marcy with Damon, freezes, flees — but the Q1 does not render Damon's internal recognition sequence. His wolf's "Mate" howl and the imperative "Find her" are either cut for pacing, implied by the camera staying with Talia as she runs, or replaced by an external observation (another character noting "the Alpha seemed disturbed"). The Q1 ends at the discovery's public chaos — Marcy's wrist being snapped, Alpha Edward roaring — and moves to the base.

*What the listener holds:* A witnessed collision — Talia walked in, something clearly happened — but no mechanism. The listener knows Damon was affected by the encounter, but without the wolf's "Mate" recognition rendered as a specific, named compulsion, the listener cannot distinguish between a shaken Alpha reacting to an intrusion and an Alpha whose body is now governed by an irresistible mate-bond drive. The midnight kitchen scene then opens with "his body moving before his mind caught up, drawn to the scent like a predator to prey" — but there is no prior compulsion for this to be a consequence of.

*What the base moment does:* The "Mhm" — "his voice came unbidden, dark, possessive" — cannot land as an involuntary compulsion signal because the compulsion was never established. The listener receives it as a deliberate, predatory choice rather than something that escaped Damon before he decided. The wildfire and sparks beat ("His wolf howled, triumphant. Mate.") must introduce the mate bond for the first time inside the base rather than confirming it, which means the base is doing setup work that the Q1 was supposed to complete. The ring bruise recognition and protective rage still fire, but they land as a man responding to a stranger's bruise rather than a mate responding to harm done to his mate — a substantial charge reduction.

*Failure type:* COMPULSION NOT ESTABLISHED — the base's "his body moving before his mind caught up" is a payoff beat, not a setup beat; if the compulsion mechanism was never installed in Q1, the payoff has no precedent to discharge.

---

**Wrong Arrival Type 2 — PRIOR SEARCH SHOWN (REDUNDANCY)**

*Construction mistake:* The writer extends the Q1 past the ROF-E discovery into the ROF-G/H search arc: Damon's fruitless canvass of the omega buildings with Nora as escort ("Three buildings later, Damon lost hope that he would find the mysterious copper haired girl. Not a single whiff of freesia appeared. … It was like the girl simply disappeared."). The Q1 ends there — Damon having searched and failed — and the base opens with the midnight kitchen encounter.

*What the listener holds:* A spent search. The listener has already watched Damon try to find Talia and fail, building by building. His urgency has been dramatized and then frustrated. The ROF-G/H search arc does not end on forward-lean urgency — it ends on the deflation of a man who "lost hope." The listener's primary impression is failed search rather than live, building compulsion.

*What the base moment does:* The midnight kitchen scene opens as the continuation of a search that already happened rather than as the compulsion's first unwitnessed private moment. "His body moving before his mind caught up" reads as resumption of the building-to-building canvass rather than as a new and urgent body-level pull. The "And there she was" discovery beat cannot deliver threshold surprise because the listener already spent an entire arc watching Damon fail to find her; finding her now is resolution of prior plot, not the private breakthrough the base was designed to deliver.

*Failure type:* PRIOR SEARCH SHOWN (REDUNDANCY) — a Q1 that runs the ROF-G/H search arc before merging at ROF-F converts the midnight kitchen encounter from the compulsion's first private breakthrough into a continuation beat; listener urgency built for the search is not the right register for the intimate two-in-the-morning asymmetry the base requires.

---

**Wrong Arrival Type 3 — TALIA FOREWARNED**

*Construction mistake:* The writer adds a beat after the ROF-E discovery in which Talia learns the Alpha is specifically looking for her. The mechanism varies: a whisper from another omega she trusts ("He asked Anna where you sleep"), an overheard fragment of conversation between packhouse staff, or an explicit threat from Marcy in the aftermath of the ROF-E chaos ("He will find you — he always does"). Talia reaches the kitchen carrying this knowledge.

*What the listener holds:* A Talia in motion with the Alpha's search as a known reality. Her kitchen visit is now colored — even if she went there for food, some layer of her awareness is attuned to whether he might appear. This is not the same as the "unaware of the danger lurking just behind her" state the base requires.

*What the base moment does:* The "Mhm" — "his voice came unbidden, dark, possessive" — and "Talia gasped, jerking back—right into him" are designed to land as a pure ambush: Talia in the most ordinary possible mode, caught by something she had no reason to expect. A forewarned Talia cannot produce that ambush effect. The dread-irony gap (she went for food; his whole being is already responding to a pull she cannot feel) collapses because Talia's state is no longer ordinary-task — it is ordinary-task with a background current of awareness.

*Failure type:* TALIA FOREWARNED — the "unaware of the danger lurking just behind her" quality is not a stylistic detail; it is the operational condition for the dread-irony the base delivers. Forewarning Talia in any form compromises it.

---

### ROF-G/H Wrong Arrival Seeds (Damon Searches / Marcy Humiliation Entry)

**Seed 1 — SINGLE PRIOR CONTACT**

*Construction mistake:* The Q1 ran through ROF-E (suite encounter — Marcy on her knees, Damon's wolf recognizes the mate, Talia bolts in terror) but not ROF-F (kitchen midnight encounter — Damon tracks the freesia scent, finds Talia at the open refrigerator, cups her chin, sees the ring-shaped bruise, and then loses her in the garden). The script targets ROF-G/H as if two prior contacts had been established, but the listener has witnessed only one.

*What the listener holds:* A single failed contact's urgency. The listener watched Damon's wolf fire once and Talia bolt once; they hold curiosity about whether proximity will recur, but not accumulated pattern-urgency. One contact produces a "watch for" posture; two produce the specific "how many more before the pattern breaks?" question that the search arc requires. The listener has no framework for reading Damon's behavior as an established pattern of compulsion-and-failure.

*What the base moment does:* The Nora scene ("Did that make you forget her? No") arrives to a listener who has not accumulated the weight of a second contact-and-failure. Damon's extreme frustration and the wolf's disgust read as disproportionate reaction to one brief suite encounter. The search arc — three buildings, Nora escort, an Alpha reorganizing his day to find a slave girl whose name he does not know — feels sudden rather than inevitable. The attic tip ("The attic. There is a girl living in the attic.") lands without a pattern behind it; its urgency must be generated by the scene's tone alone rather than by listener accumulation.

*Failure type:* SINGLE PRIOR CONTACT — the search arc's desperation register requires two confirmed failed contacts; a listener holding only one cannot receive the arc as the compulsion's escalating pattern.

---

**Seed 2 — COMPULSION RESOLUTION PRE-SHOWN**

*Construction mistake:* The Q1 includes a beat where Damon explicitly names or accepts the mate bond — telling Caden or another character "she is my mate," or the narrator confirming this framing directly and unambiguously. The script then continues to the ROF-G/H merge expecting the base's oblique Caden conversation to function as Damon working through what the compulsion means.

*What the listener holds:* Damon has already answered the question the base's morning scene is designed to ask. The Caden conversation — "How did you feel when you met Maya? … What if Maya was in danger because of you? Would you pick her safety over your happiness?" — is framed as oblique inquiry; its function is to show Damon circling the mate bond question without naming it. If the Q1's final beats established that Damon knows and has accepted this bond, the Caden conversation reads as a man asking a question he resolved privately the night before.

*What the base moment does:* Every scene in the arc loses its compulsion-evidence function. The Nora scene is no longer evidence that substitutes cannot discharge the pull; it is Damon making a choice before acting on a bond he has already acknowledged. The Marcy humiliation is no longer misdirected displacement rage but purposeful action by an Alpha managing a prior entanglement. The search arc is no longer desperation but implementation of a known objective. The attic tip is confirmation of a plan rather than the inflection point of an escalating compulsion.

*Failure type:* COMPULSION RESOLUTION PRE-SHOWN — the base's search arc is built for a listener tracking a mechanism Damon is still resisting; if the Q1 resolves his acceptance before merge, the mechanism frame is gone and the entire arc reads as agency, not compulsion.

---

**Seed 3 — ALTITUDE SPENT ON BASE CONTENT**

*Construction mistake:* The Q1 directly rendered either the Nora scene ("Nora was already there, draped across his bed like she belonged … 'Did that make you forget her? Did she feel like our mate?' Damon clenched his jaw. No.") or the Marcy humiliation scene ("Undress. … Smack! … he walked to the bathroom, washed his hands as if cleansing himself of her, and left without looking back. Marcy stood there, naked, humiliated. He. Just. Left.") as part of its content — building either scene in Q1 at altitude, before the merge.

*What the listener holds:* One or both scenes were produced for the listener before the base; the listener arrives at merge having already received the emotional impact of whichever was rendered. If the Nora scene was shown, the listener carries "the compulsion is so strong Damon tried and failed to substitute Nora" as a settled fact, not a discovery. If the Marcy humiliation was shown, the listener carries the displacement rage dynamics as prior content that has already discharged at altitude.

*What the base moment does:* The base's equivalent scenes land as repetition with no new information. Neither delivers the diagnostic information — compulsion exclusivity (Nora scene), misdirected displacement rage (Marcy scene) — because both were already delivered in Q1. The search arc and attic tip are then the base's only new content, and if the listener's altitude was already spent on humiliation or Nora, the tip's urgency ("The attic. There is a girl living in the attic.") must generate its own momentum without accumulated listener state behind it.

*Failure type:* ALTITUDE SPENT ON BASE CONTENT — scenes that the base uses as evidence of the compulsion's exclusivity and scope must arrive fresh at the base's delivery; rendering them in Q1 removes their evidence function and forces the base to do its work against a listener whose altitude has already been partially spent.

---

### ROF-I Wrong Arrival Seeds (Attic Encounter Entry)

**Wrong Arrival Type 1 — SEARCH ARC INSUFFICIENT**

*Construction mistake:* The Q1 ends before the full search arc has accumulated — typically at the towel delivery (ROF-D/E) or the kitchen midnight encounter (ROF-F) — with no subsequent search passes established in the Q1. Damon's presence at Talia's attic door has no accumulated weight: the listener has not watched him search three empty omega buildings, has not been present for the Nora regret or the Caden conversation or the Marcy humiliation, has not received the attic tip as the final narrowing of a sustained hunt. The base's "Damon climbed to the attic faster than the wind" arrives as a jump cut rather than the discharge of a search the listener has been tracking.

*What the listener holds:* Damon's initial recognition that Talia is his mate (or a strong compulsion toward her), plus Talia's flight, plus no knowledge of what happened in between. The forward question is diffuse: "What happens when they meet again?" — not the specific, urgent "What happens when the compulsion finally produces a sustained encounter after a full, failing search?" The listener cannot feel the weight of accumulated failure because they were not present for it.

*What the base moment does:* The attic's intimacy — sitting beside her, wrapping his arm around her, the sparks, the lick, the extended offer — arrives without the earned quality that the search arc would have installed. Damon's awkward "Hi..." reads as an Alpha being charming rather than an Alpha who has been nearly broken by a week of failed searching and is finally standing at the right door. "Let me prove it to you" reads as a recruitment pitch rather than the compulsion's verbal expression after its physical expression has already fired.

*Failure type:* SEARCH ARC INSUFFICIENT — the attic encounter is the end of a search; without the search, it is a meeting.

---

**Wrong Arrival Type 2 — TALIA'S FEAR DEFLATED**

*Construction mistake:* The Q1 showed Talia receiving information — through a narrator intrusion, through Sylvie's guidance, or through Maya's explicit assurance — that Damon means her well, that he is safe, or that the Dark Howlers Alpha is not like the Alphas she has known. Talia arrives at the attic already believing, at some level, that Damon does not intend harm. The base's "Please, leave," said in a shaky voice, reads as token resistance rather than genuine dread.

*What the listener holds:* A Talia who is afraid of Damon but also carrying partial positive information. The listener knows that Talia's resistance is not fully genuine — she has been told the outcome, at some level. The dread-irony gap, in which Talia sees only danger while the listener holds the full picture of Damon's intentions, is collapsed from Talia's side: she is not fully ignorant, she is performing ignorance.

*What the base moment does:* "Please, leave" arrives without its required emotional charge. The base's extended negotiation — Damon asking to hold her for a minute, Talia withholding her name, the pack mind link revelation, the offer's specifics — lands as a transaction being completed rather than a wall being dismantled. "How do I know that you are not tricking me?" arrives from a character who has been given partial reassurance and is therefore not genuinely asking but gesturing at asking.

*Failure type:* TALIA'S FEAR DEFLATED — the base's "Please, leave" and "How do I know that you are not tricking me?" require genuine, grounded distrust at the attic door. Prior positive information about Damon's character, from any source Talia trusts, deflates that distrust before the scene can discharge it.

---

**Wrong Arrival Type 3 — INTIMACY PRE-SHOWN**

*Construction mistake:* The Q1 showed a prior intimate moment between Damon and Talia — a touch in the kitchen that produced sparks, a held gaze that the narrative marked as significant, a physical proximity without immediate flight — that pre-fires the mate bond's physical expression before the attic. The attic's "Without a word, Damon sat on the futon next to Talia and wrapped her in his arms" is then a second intimate moment, not the first. The base specifies: "Talia froze. She was not used to physical contact of any kind." If the Q1 included any scene where Talia experienced physical contact from Damon and did not immediately flee, this claim cannot hold.

*What the listener holds:* A prior sparks-firing scene, in which the mate bond's physical expression has already manifested. The listener arrives at the attic carrying the memory of a first contact that already happened. The attic's seated proximity is then a second firing — structurally coherent but emotionally redundant.

*What the base moment does:* "Talia froze. She was not used to physical contact of any kind" arrives undercut. If the listener watched a prior Q1 scene in which Damon touched Talia and she froze or felt sparks, the identical base beat reads as a repetition rather than a revelation. The attic's extended intimacy cannot register as the first expression of the bond through sustained physical contact.

*Failure type:* INTIMACY PRE-SHOWN — the attic encounter's mechanism is that it is the first sustained physical contact between Damon and Talia without flight. Any prior Q1 scene that qualifies as sustained physical contact eliminates that mechanism before the base can deploy it.

---

### FITP-D Wrong Arrival Seeds (Sylvie First Contact Entry)

**Wrong Arrival Type 1 — POWER DISCLOSED**

*Construction mistake:* The writer includes a beat in Q1 where Sylvie's voice is heard before the merge — Talia hears a whisper, an internal voice that identifies itself, or is told by any figure (oracle, elder, narrator voiceover) that she is "a child of the Moon Goddess," "a warrior," or has a specific supernatural identity. Alternatively, a narrator explains the transformation directly: "This was the power of the Moon Goddess awakening within her." The Q1 answers the power question before the base begins.

*What the listener holds:* The power has been named. Talia knows — or the listener knows from narrator framing — that the transformation has a specific source and identity. The open power question has been answered before Sylvie speaks.

*What the base moment does:* Sylvie's "I am the messenger of the Moon Goddess... I'll let you call me Sylvie" is not threshold revelation — it is confirmation of an already-established identity. Talia's bewilderment ("worried that I've gone insane") reads as inconsistent with what was already established: the listener knows Talia should already know this is a real supernatural ally, not a sign of mental breakdown. The base's naming function is discharged, but into an already-answered container. Sylvie's orientation beat — "You are a child of the Moon Goddess, you are a warrior" — lands as repetition rather than the arrival of the entity who finally names what happened.

*Failure type:* POWER DISCLOSED — the threshold ambush of Sylvie's "Hello!" requires the power question to be open at merge. A Q1 that names or explains the power before the base begins produces confirmation where threshold delivery is required.

---

**Wrong Arrival Type 2 — ALTITUDE COLLAPSE INTO DUNGEON**

*Construction mistake:* The Q1 peaks at the beating or the power activation — a genuine high-drama moment with maximum emotional altitude — and then descends through a dungeon-return sequence that runs past the dramatic peak into servant-routine resignation. The descent may include multiple beats: Talia completing the slave assignment's first tasks, adapting to the new daily schedule, cooking or cleaning in the packhouse, enduring beats of ordinary servitude before the scene cuts to the dungeon and midnight. The dramatic altitude of the power activation has been spent down before the merge fires.

*What the listener holds:* The urgency installed at the power-activation peak has been drained by the routine beats that followed. The listener arrives in listlessness — they remember the power event but the energy has been walked down to resignation. Talia adapting to her slave assignment is the last emotional register the listener holds, not Talia's hands glowing with the force that burned Marcy's hands.

*What the base moment does:* Sylvie's "Hello!" arrives to a listener in a spent, low-altitude state. The scramble around the room registers as Talia being jumpy rather than the alarm of someone who has never heard an internal voice before. The naming — "I am the messenger of the Moon Goddess" — lands as new information the listener must process from a low-energy state rather than the threshold delivery of the answer to a live, high-urgency question.

*Failure type:* ALTITUDE COLLAPSE INTO DUNGEON — the Q1's climactic moment must be its terminal beat or its terminal condition at merge. A Q1 that peaks at the power activation and then descends through multiple servant-routine beats before merge cannot recover listener urgency at the dungeon door.

---

**Wrong Arrival Type 3 — ROMANTIC TRACKING OVERRIDE**

*Construction mistake:* The Q1 establishes Damon's recognition of Talia so specifically and prominently that it becomes the Q1's primary emotional conclusion. The wolf's confirmation ("Mate"), Damon's explicit compulsion toward a girl he cannot identify, or a direct near-miss encounter where Damon senses Talia and is shown actively tracking her — these become the Q1's dominant forward signal. The power activation, if present at all, is subordinate to the Damon-tracking thread. The Q1's terminal beats are Damon-POV beats about the mate-recognition, not Talia-POV beats about the unresolved power.

*What the listener holds:* The dominant forward question is romantic: "When does Damon find her? How does the mate-recognition fire fully?" The power activation, if the listener has seen it, is framed as interesting secondary evidence about Talia — not the primary thing the listener is tracking.

*What the base moment does:* Sylvie's "Hello!" arrives as a supernatural interruption of the romantic thread the listener was following. The listener's attention is on Damon's search, not on what the power means for Talia's identity. The naming — "You are a child of the Moon Goddess, you are a warrior. Which means you are strong. You will get through this" — is interesting supernatural information, but the listener's dominant question is still "when does Damon find her?" Sylvie's orientation beat reads as setup for the arrival the listener is actually waiting for rather than the answer to the question they are holding.

*Failure type:* ROMANTIC TRACKING OVERRIDE — a Q1 whose dominant terminal forward question is romantic cannot receive Sylvie's first contact as the primary revelation. The listener's tracking thread must be power-oriented at merge for the naming function to fire with full charge.

---

### FITP-E Wrong Arrival Seeds (Servant Life Entry)

**Wrong Arrival Type 1 — SYLVIE UNKNOWN**

*Construction mistake:* The Q1 ends before Sylvie's introduction has been delivered. The writer established the power's existence — the time-freeze event, Talia's hands glowing purple, the tops of Marcy's hands burnt — but did not include the FITP-D sequence in which a woman's voice arrives in Talia's mind and introduces herself as Sylvie. The Q1 closes with Talia knowing she has a power but not knowing its source, its nature, or that an ally has made contact.

*What the listener holds:* A confirmed power with no alliance. The listener knows something in Talia is active and supernatural, but they have no frame for the named relationship that is Talia's only reason to survive the six weeks. They have not heard "I am the messenger of the Moon Goddess. The whisperer of the moon. But I like you, so I'll let you call me Sylvie." They do not know that the power and the ally are connected.

*What the base moment does:* The six-week sequence opens with "Thank Goddess for Sylvie. She keeps me going" — a direct personal reference to a named character the listener cannot place. Every subsequent base beat that depends on Sylvie as an established presence fails to anchor: the roof sequence's "I can't do it to Sylvie. I can't take her life because I want to take mine" reads as abstract moral constraint rather than a concrete felt obligation to a specific named being; the George incident's "Let her go! The voice comes from me, but it isn't my voice. It's Sylvie" introduces a character mid-action rather than escalating a known presence.

*Failure type:* SYLVIE UNKNOWN — the base's central sustaining-alliance thread has no established anchor in the listener's memory; every Sylvie-dependent beat is a partial introduction competing with the escalation structure it should be charging.

---

**Wrong Arrival Type 2 — POWER SPENT**

*Construction mistake:* The Q1 includes a confrontation in which Sylvie speaks through Talia's voice and physically controls Talia's body to protect her from an aggressor — equivalent in structure and scale to the George incident. George's precise structure: George charges in, grabs Talia by the throat, pins her against the wall; Sylvie takes over Talia's voice and body; Talia's hands glow violet and grab George's wrists; George releases Talia's neck; Sylvie speaks through Talia: "I'm a warrior child of the Moon Goddess. If you tell anyone what has happened here today, I WILL MAKE YOU SUFFER." If the Q1 delivers any version of this — a named aggressor physically threatening Talia, Sylvie taking full voice-and-body control, a physical response in Talia's hands, the aggressor backing down — the base's George incident is a second instance of the same event structure.

*What the listener holds:* The power has been deployed at its most complete level the listener has seen. Thread 2's forward question — "how far does this power go?" — has been answered. The listener exits Q1 with altitude descended to post-climax endurance: the peak was inside the Q1, not at its edge.

*What the base moment does:* The six-week sequence escalates through George, then the roof, then the Marcy hallway confrontation. But for this listener, the George incident is the base's second delivery of the same event structure. The George incident cannot escalate past the Q1's equivalent event; it can only confirm what was already established. The listener's engagement with the base's primary escalation incident is degraded: it is a known pattern repeating rather than an unresolved question being answered.

*Failure type:* POWER SPENT — the base's primary power-escalation event has been pre-empted by a Q1-delivered equivalent at the same or greater scale; the six-week sequence's first charged incident arrives as confirmation of a known pattern rather than escalation of an unresolved question.

---

**Wrong Arrival Type 3 — HOPE DESTROYED**

*Construction mistake:* The Q1 explicitly establishes two things in combination: (1) Talia's will to survive or hold on is shown to be extinguished — either through a specific witnessed collapse or through repeated hope-crush cycles that leave her in confirmed despair; AND (2) Sylvie's sustaining function is shown to fail or be absent — either Sylvie attempts to orient or encourage Talia and the attempt explicitly fails to hold her, or Sylvie is absent at the moment Talia needs her most and the resulting collapse is shown as evidence that the alliance is insufficient.

*What the listener holds:* Talia's despair is established as genuine and total. The Sylvie alliance has been witnessed to fail or be inadequate. The listener exits Q1 with both threads in a closed or compromised state.

*What the base moment does:* The six-week sequence opens with "Thank Goddess for Sylvie. She keeps me going." But the listener has already watched a version of this moment collapse. The opening affirmation reads as the base asserting something the listener's Q1 already disproved. The roof sequence's "I can't do it to Sylvie. I can't take her life because I want to take mine" — the six-week sequence's most critical beat — arrives into a listener who has already seen a version of this moment where Sylvie's argument was not sufficient to hold her. The listener cannot receive the line as a live conviction; they hold it as the narrator asserting something that contradicts the Q1's evidence.

*Failure type:* HOPE DESTROYED — the base's sustaining-alliance thread has been closed by a Q1 that showed the alliance insufficient; the base cannot reopen a thread it inherits as spent.

---

### FITP-F/G Wrong Arrival Seeds (Delegation Week / Suite Encounter Entry)

**Seed 1 — PREMATURE ENCOUNTER**

*Construction mistake:* Writer includes a scene where Damon and Talia occupy the same space with mutual awareness before the suite encounter — a hall crossing where he saw her, a close-range scent moment she decoded as personal, or a dream encounter in which Damon was present and visible. The FITP-G base requires the suite encounter to be the first time their paths cross directly.

*What the listener holds:* An already-established Damon-Talia interaction in their mental model. The suite encounter then reads as a second meeting, not first contact.

*What the base moment does:* The threshold-ambush quality cannot fire. Talia is walking into a space associated with a man she has already encountered, not a complete stranger. The "Stop!" bark and the "Mine" recognition arrive into a listener tracking a development rather than witnessing a first contact. The base must do the work of making this feel charged without the structural advantage of genuine first-contact irony.

*Failure type:* PREMATURE ENCOUNTER — the suite encounter's mechanism depends on first-contact threshold ambush; any prior direct encounter with mutual awareness discharges that mechanism before the base opens.

---

**Seed 2 — ALTITUDE COLLAPSE**

*Construction mistake:* Writer builds Q1 to a genuine high-drama peak — power activation (hands glowing purple, Marcy burned), George incident, Sylvie revelation, a major Edward confrontation — and then descends through several ordinary servant-life beats before the merge point. The Q1's most dramatic moment is not its last moment. Common pattern: the writer uses the high-drama peak as a mid-Q1 escalation and then uses the final Q1 beats to "settle" into the delegation week context or to establish Talia's resigned acceptance of the new regime.

*What the listener holds:* The memory of the peak moment, but the emotional energy has been drained through the descent. The listener arrives at the pantry approach in listlessness or exhausted resignation rather than forward-lean urgency.

*What the base moment does:* The midnight pantry restocking reads as one more servant chore among many. Even if the listener remembers that Damon is significant, the altitude drop has converted urgency into resigned observation. The "Stop!" and "Mine" arrive as significant events but cannot carry the weight of a fully-loaded listener state — the base is doing recovery work rather than discharge work.

*Failure type:* ALTITUDE COLLAPSE — the Q1's climactic moment must be its last beat. A Q1 that peaks and then descends through routine before merge cannot recover listener urgency at the suite door.

---

**Seed 3 — AWARENESS CONTAMINATION**

*Construction mistake:* Writer shows Talia learning that Damon is specifically significant to her in the Q1 — a prophecy that names this Alpha specifically (not just "your mate" but "the Alpha of Dark Howlers" or "the one who is coming"), a Sylvie warning specifically about this Alpha ("he will recognize you"), or a moment where Talia decodes her own physical or emotional response to his scent or presence as personal and specific rather than ordinary. The contamination can also come from a secondary character informing Talia that the Alpha has been asking about her.

*What the listener holds:* Talia with partial awareness of Damon's significance. When the pantry approach begins, the listener knows that Talia knows (or suspects) something different is behind this door.

*What the base moment does:* The ordinary-servant-task irony collapses. Talia's approach posture shifts from willed-compliance-toward-unknown to approach-toward-something-she-already-suspects. The scent of coffee and dark chocolate at the open door — "The smell of coffee and dark chocolate filled the air, and my mind went hazy as I froze" — reads as recognition of something already identified rather than the body's first overwhelming signal. The "Stop!" and "Mine" sequence loses its shock because the listener was watching for recognition rather than watching for the collision.

*Failure type:* AWARENESS CONTAMINATION — the base requires Talia to approach the suite as a completely ordinary task; any specific awareness that this Alpha, this door, or this scent is personally significant to her collapses the irony structure before the encounter fires.

---


---

## SEEDS MIGRATED FROM fitp_failures_premerge.md (2026-08-18)

*These twelve seeds were indexed in this file's table of contents but their bodies lived in `fitp_failures_premerge.md`. That is why the index promised thirty seeds and the body held eighteen. Moved here verbatim — no content changed. Four of the twelve have no confirming script anywhere in the knowledge base and are marked THEORETICAL below.*

**Evidence caution:** RCPI5954 ($14.28) is cited as the confirming script for three of these seeds — ROF Kitchen SURVIVAL/DREAD FRAME, ROF Towel ALTITUDE COLLAPSE, and FITP Hospital ALTITUDE COLLAPSE. Under the distinct-Q1-concept counting rule that is ONE data point, not three.

**Known duplicate:** the two ALTITUDE COLLAPSE seeds are the same failure. The source says so twice — *"treat as one entry with BASE SCOPE = Both"*. They are kept separate here pending that merge.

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

### FITP-pre-A — Wrong Arrival Types (Wolfsbane Beating Entry)

---

**Wrong Arrival Type 1 — GRIEF DESCENT PAST PEAK**

*Construction mistake:* The Q1 builds to a genuine kinetic or emotional peak — a hospital escape sprint, a power activation, a moment of supernatural vindication — and then continues through a secondary-character death or sustained origin-story grief sequence before arriving at the dungeon. The writer uses the peak as a mid-arc climax and then descends through grief beats (a cherished figure collapsing, a sacrifice completed, fifteen years of bitter disillusionment with a failed prophecy) before establishing the present-day dungeon context. The Q1 arrives at Talia's dungeon room at 11:30 pm having spent its accumulated urgency across the grief descent.

*What the listener holds:* Hollow shock or processed grief. The listener remembers the peak moment but the energy has been drained through the descent. The most recent emotional register is retrospective — absorbing loss, processing sacrifice, sitting in bitter disillusionment with what the prophecy promised — not forward-facing urgency about Talia's present-moment survival. The dominant impression is not "what happens next" but "how much has already been destroyed."

*What the base moment does:* The dungeon door slams open at 11:30 pm. FITP-pre-A requires the listener to arrive holding terror-forward orientation about Talia's survival so the immediate violence (throat grab, wall slam, glass shards through her shirt, boot to ribs, then the wolfsbane whip until she loses consciousness) lands as the highest-danger moment before something changes. A listener in hollow shock or processed grief receives the same violence as compounded suffering — not "the moment before transformation" but "the system continues to destroy her." Edward's declaration ("My daughter Marcy deserves Damon — no one else has the right to catch his attention") cannot land as dramatic irony; without the listener holding Damon's recognition as private forward-lean, the declaration reads as ordinary pack jealousy rather than as the charged gap between what Damon's wolf already knows and what Edward does not. The hospital that follows cannot land as the beginning of transformation when the listener is still absorbing the origin story's grief — the soft beeps, doctor's examination, and cryptic mirror hint register as medical recovery from witnessed violence rather than as cosmically charged threshold entry.

*Failure type:* GRIEF DESCENT PAST PEAK — the Q1's kinetic urgency is a live state that drains against a lower register within two to three beats; a peak followed by a secondary-character death or sustained grief descent cannot recover listener urgency at the dungeon door.

*Evidence: RCPI2600 ($12.16) — the highest-cost script in the FITP altitude_collapse cluster. Q1 peaks at beat 10 (Kimberly tears out her IV tubes, hospital escape sprint begins — "sprint energy"). Beat 11: Kimberly collapses. Beat 12: Kimberly dies. Beats 13–21: Henry runs without mourning, weeks of hiding, Henry abandons baby Talia in the forest, hunters tear Henry apart, Edward captures the infant, "that child was me" reveal, fifteen years of dungeon captivity, Talia concludes the prophecy is lies. Listener at merge: hollow shock and grief processing. Wolfsbane beating reads as compounded suffering rather than threshold violence. CPI $12.16.*

---

**Wrong Arrival Type 2 — RETROSPECTIVE GRIEF FOUNDATION**

*Construction mistake:* The Q1's foundational emotional register — installed in the Opening Stage before any power signal, antagonist pressure, or urgency mechanism is established — is nostalgic grief: a cherished figure (a mentor, a mother-figure, a deceased protector) is introduced and then lost, with the grief arc running through the Opening and Midpoint stages before the forward-lean mechanism fires. The writer's intent is to establish emotional stakes before building urgency, but because the grief foundation is installed first and urgency arrives as a recovery attempt on top of it, the grief becomes the Q1's dominant register. Last-beat urgency recovery (a door slam, a prophecy line, a time-jump) sits on top of the grief foundation but cannot overwrite it in a single beat.

*What the listener holds:* Sorrowing observer mode. The listener is in sympathetic distance — feeling for Talia rather than with her, oriented toward the relational past (the lost figure's sacrifice, the promise made to a dead woman) rather than toward the approaching danger. A last-beat tense anticipation at the door slam cannot bridge the gap between eighteen beats of grief accumulation and the terror-forward urgency FITP-pre-A requires. The dominant register entering the base is "patient, sorrowing witness" rather than "alive to Talia's present-moment danger."

*What the base moment does:* The dungeon door slam arrives to a listener in grief-observer mode. The wolfsbane beating reads as confirmation of the cycle the Q1 already thoroughly established as tragic background: the system is cruel, Talia endures, the promise to the lost figure sustains her — and that is the register the base receives, not the terror-forward urgency that makes the threshold violence land as "the charged moment before everything changes." What FITP-pre-A requires — terror-forward co-experience, the listener bracing alongside Talia — cannot be delivered to a listener who has spent the entire Q1 watching Talia's suffering from sympathetic distance. The listener cannot convert to urgent co-presence in the single beat of the dungeon door slam; the sorrow and the observer position are too established. The hospital that follows reads as medical recovery from documented cruelty rather than as the cosmically charged threshold the base is designed to open.

*Failure type:* RETROSPECTIVE GRIEF FOUNDATION — the grief register is installed before any urgency mechanism is established; because it is the Q1's foundational emotional register, subsequent urgency-generating beats cannot overwrite it within the remaining runtime, and the listener arrives at the dungeon door in sorrowing observer mode rather than terror-forward urgency.

*Evidence: RCPI3496 ($7.29). Beat 1: eight-year-old Talia in the dungeon room with Matilda's dress (warm curiosity). Beat 3: "The dress is colorful rags to anyone else, the most beautiful dress in the world to Talia" — listener state: "nostalgic ache, recognizing the poverty of a child who must invest enormous meaning in scraps." Beats 4–18: Matilda's burned face, her martyrdom, Luna Layla forcing Talia to watch the beating, Matilda's death ("One day, one day..."). Beats 19–21: self-blame, bow discovery, promise to survive long enough to fulfill Matilda's dream. Beat 22: "It is 11:30 pm, the dungeon door slams open" — listener state: thin tense anticipation sitting on top of eighteen beats of grief accumulation. Wolfsbane beating reads as compounded suffering rather than threshold violence. CPI $7.29.*

---

**Wrong Arrival Type 3 — RECOGNITION ABSENT**

*Construction mistake:* The Q1 establishes Talia's suffering and the packhouse's cruelty but does not include a Damon POV sequence in which his wolf recognizes Talia as his mate — or includes only an ambiguous near-miss (Damon sensing a scent, a wordless disturbance) without confirming the recognition as specific, named, and directed at Talia. The Q1 ends at the dungeon with Talia's suffering established and the listener holding forward concern for her survival, but no private listener knowledge about Damon's recognition. The writer assumes the base's wolfsbane beating will generate its own urgency without a prior dread-irony frame loaded by the Q1.

*What the listener holds:* Sympathy for Talia's suffering, but no dread-irony charge. The listener does not hold the private knowledge that Damon's wolf has already named her as his mate — the recognition exists only in the base's sequence (where it becomes the driver of the hospital convergence, the transformation significance, and every base beat that follows), not in the listener's prior knowledge from the Q1. There is no gap between what the Q1 established and what the base immediately delivers, because the Q1 established only suffering, not the recognition that is supposed to be the listener's private forward-lean at the dungeon door.

*What the base moment does:* The wolfsbane beating cannot carry dread-irony. Edward's declaration — "My daughter Marcy deserves Damon. No one else has the right to catch his attention" — reads as ordinary pack jealousy rather than as the devastating irony of a man asserting control over exactly the attention his Luna's captive has already received without his knowledge. The wolfsbane whip is brutal, but it is brutal in a vacuum: the listener holds no private knowledge projecting forward onto the violence, nothing that makes the beating land as violence happening to someone who has already been cosmically recognized. Every subsequent base beat carries the same deficiency — the hospital's soft beeps, the cryptic doctor's warning, and the transformation reveal all deliver information the listener has no irony frame to receive. The base's designed mechanism — dread amplified by the gap between Damon's private recognition and Talia's unknowing — cannot fire because the recognition was never established in the Q1 for the listener to carry.

*Failure type:* RECOGNITION ABSENT — the wolfsbane beating's irony charge requires the listener to hold Damon's mate recognition as established private knowledge from the Q1; without it, the base delivers irony beats to a listener without the irony frame, and the violence reads as ordinary cruelty rather than as threshold escalation in the gap between what is privately known and what has not yet converged.

---

### FITP Hospital — Wrong Arrival Types

---

**SEED: PREMATURE AWARENESS**

*Construction mistake:* Writer includes a beat where Talia observes Damon watching her in the hall, or the narrator reveals that Damon's recognition gaze fell specifically on her. Talia enters the hospital scene carrying the knowledge that a powerful Alpha paid attention to her.

*What the listener holds:* Talia aware of Damon's attention → the irony gap is partially collapsed. The listener knows Talia knows, which removes the information asymmetry the base requires.

*What the base moment does:* The hospital's "I have to leave before the Alpha finds me" reads as evasion of an established connection rather than the ironic misread of a convergence she cannot see. The base's cryptic doctor's warning and transformation discovery arrive into a character who is already alert and watching rather than genuinely unknowing — the information asymmetry is already partially collapsed before the base's irony architecture can fire.

*Failure type:* PREMATURE AWARENESS — the dread-irony required by the base cannot fire because the information asymmetry has been partially collapsed in Q1.

---

**SEED: CLOSED LOOP**

*Construction mistake:* Q1 establishes Talia's suffering and then shows the power mechanism failing or being destroyed — power ritually sealed (RCPI3399), or wolf awakening test explicitly fails on screen. No hidden-power signal survives into the merge.

*What the listener holds:* The last impression is absence or loss — the power was tested and wasn't there, or it was shown and then destroyed. There is nothing specific to wait for.

*What the base moment does:* The hospital scene is just more ordinary suffering. The cryptic doctor's warning and violet-eye mirror are received without a prior irony frame to attach them to — standalone mystery beats without a loaded question to answer. The hospital's "I have to leave before the Alpha finds me" and the base's approach sequence produce avoidance-posture rather than urgency because Talia's dread mirrors the listener's own flat state.

*Failure type:* CLOSED LOOP — nothing was loaded for the base to discharge. The base delivers its first beats to a listener with no forward-lean question.

*Evidence: RCPI3399*

---

**SEED: ALTITUDE COLLAPSE (FITP Hospital)**

*Construction mistake:* Q1 peaks at a high-drama moment (rogue wolf battle, spectral rescue), then descends through routine servant beats before merge: three-day time skip, hospital wake-up, dungeon return. The high-drama peak and its aftermath were placed INSIDE the Q1, draining the altitude before the merge fires.

*What the listener holds:* Urgency installed at the Q1's high-drama peak, then actively drained by the descent through three days of survival routine. The listener arrives at the base's starting point in listlessness — they remember the peak but the energy has been spent down to resignation.

*What the base moment does:* The base opens into an already-spent emotional state. Even though the listener may technically know Damon is significant, the altitude drop has converted urgency to avoidance. The walking-in scene arrives without the listener's forward-lean to meet it — it is a new event rather than the discharge of a loaded question.

*Failure type:* ALTITUDE COLLAPSE — the Q1's climactic moment must be its LAST beat. A Q1 that peaks and then descends to servant-compliance before merge cannot recover listener urgency at the door.

*Evidence: RCPI5954 ($14.28) — canonical example for both ROF Towel and FITP Hospital.*

*Note: See ALTITUDE COLLAPSE seed in ROF Towel section. These two seeds will be merged into ONE full failure signature entry with BASE SCOPE = Both.*


---
