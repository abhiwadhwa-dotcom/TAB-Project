export const meta = {
  name: '5b3-fitp-write',
  description: 'Write 15 FITP failure signature entries from confirmed cluster assignments — skips clustering phase',
  phases: [
    { title: 'Data prep', detail: '4 parallel agents: 3 FITP batch reads + 1 FITP context extraction' },
    { title: 'Write', detail: '15 parallel writing agents — one per confirmed FITP cluster' },
    { title: 'Consolidate', detail: '1 agent — replaces 15 stubs in failure_signatures.md' },
    { title: 'Review', detail: '1 depth reviewer checks all new FITP entries' },
    { title: 'Fix', detail: 'Targeted fix agents for THIN sections' },
  ],
}

// === PATHS ===
const BT_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/beat_tables'
const PS_DIR = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/ps_extractions'
const WINNER_TEMPLATES_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/winner_templates.md'
const FAILURE_SIGS_PATH = '/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/failure_signatures.md'

// === FITP SCRIPT LIST ===
const FITP_LOSERS = [
  {code: 'RCPI2600', cpi: 12.16, spend: 109},
  {code: 'RCPI2602', cpi: 11.33, spend: 102},
  {code: 'RCPI3259', cpi: 11.3, spend: 136},
  {code: 'RCPI3381', cpi: 8.01, spend: 152},
  {code: 'RCPI3449', cpi: 9.25, spend: 130},
  {code: 'RCPI3496', cpi: 7.29, spend: 153},
  {code: 'RCPI3777', cpi: 9.33, spend: 131},
  {code: 'RCPI3978', cpi: 8.6, spend: 155},
  {code: 'RCPI4027', cpi: 8.37, spend: 117},
  {code: 'RCPI4042', cpi: 8.05, spend: 153},
  {code: 'RCPI4057', cpi: 8.64, spend: 130},
  {code: 'RCPI4162', cpi: 7.0, spend: 154},
  {code: 'RCPI4643', cpi: 10.16, spend: 122},
  {code: 'RCPI4982', cpi: 10.18, spend: 112},
  {code: 'RCPI5311', cpi: 8.01, spend: 152},
  {code: 'RCPI5344', cpi: 8.45, spend: 152},
  {code: 'RCPI5345', cpi: 9.67, spend: 116},
  {code: 'RCPI5363', cpi: 8.76, spend: 105},
  {code: 'RCPI5430', cpi: 8.13, spend: 146},
  {code: 'RCPI5443', cpi: 8.75, spend: 105},
  {code: 'RCPI5605', cpi: 11.4, spend: 103},
  {code: 'RCPI5650', cpi: 7.31, spend: 154},
  {code: 'RCPI5782', cpi: 7.58, spend: 152},
]

// No missing PS extractions for FITP (all 23 scripts have PS files)
const MISSING_PS = []

const FITP_CLUSTERS = [
  {
    name: 'altitude_collapse',
    scripts: ["RCPI3449", "RCPI3381", "RCPI2600"],
    cpis: {"RCPI3449": 9.25, "RCPI3381": 8.01, "RCPI2600": 12.16},
    singleton: false,
    breaksAt: 'Pre-merge',
    psRole: 'neutral',
    severity: '$8.01–$12.16',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `Q1 builds sustained forward urgency through a supernatural, physical, or action peak, then descends through a persecution, re-imprisonment, or secondary-character-loss beat before the merge. The listener's peak forward-lean is actively drained by the descent rather than carried into the merge encounter, leaving the listener in a processing rather than leaning posture.`,
    charStateAtBreak: `Protagonist or POV character shifts from peak activation energy — power manifest, miracle survived, or sprint momentum — into a state of renewed captivity, social rejection, or grief. The body that was moving forward or witnessing power now registers loss, re-trapping, or shock.`,
    listenerStateAtBreak: `Forward urgency drains into dread, bittersweet recognition, or gut-drop shock. The listener remains emotionally engaged but is processing loss rather than leaning toward a live forward question.`,
    whyCluster: `All three Q1s reach a genuine urgency peak — supernatural power manifestation or physical escape momentum — and then immediately descend through a beat that re-asserts captivity, social rejection, or secondary-character loss before the merge. In each case the listener's forward-lean energy, built during the peak, is actively spent during the descent rather than carried into the encounter. The abstract beat sequence is: urgency peak → descent beat → listener arrives at merge in depleted rather than primed state. This cluster is distinct from altitude_collapse_grateful_retreat (where the post-peak descent is grateful prayer rather than persecution) and altitude_collapse_defeat_after_peak (where the break occurs at Midpoint rather than Pre-merge and produces passive protective solidarity rather than dread).`,
    beatEvidence: `RCPI3449 ($9.25): A supernatural power-manifestation peak (white-fire transformation) is immediately reclaimed by the social system branding the protagonist as enemy, draining listener awe into bittersweet irony before the urgency can load the merge. The power is real but the power's social consequence is renewed rejection.
  Break quote: "The pack reacts: some fall to their knees, others shrink back in terror, one spits the word 'Witch' like venom."
  Listener state: "Bittersweet recognition — the listener feels the tragic irony that even this triumph does not give her safety or acceptance; she has become more powerful and more alone simultaneously."

RCPI3381 ($8.01): Following a fire-miracle power awakening peak, the protagonist wakes shackled under a controlled interrogation — the miracle is physically revoked before it can function as a sustained forward question, and the listener's urgency collapses into dread of the coming violence.
  Break quote: "Talia wakes in the dungeon with chains biting into already-flayed wrists; Edward enters too calm, the way she knows means fury — he unchains her hands and asks softly how a body turns to ash and comes back whole"
  Listener state: "wrong-footed dread — the softness of his interrogation is more frightening than violence; the listener knows what is coming"

RCPI2600 ($12.16): The sprint-energy peak of the hospital escape collapses when a secondary character falls, shifting the listener from kinetic urgency to gut-drop grief; the protagonist's story cannot begin until that grief is absorbed, and the merge arrives before any forward question about the infant protagonist is established.
  Break quote: "Henry realizes Kimberly is no longer beside him; he turns to see her collapsed on the ground with the crying baby on her chest"
  Listener state: "gut-drop dread — we knew this was coming from beat 2; it is still devastating when it arrives"`,
  },
  {
    name: 'near_death_float',
    scripts: ["RCPI3777", "RCPI3978"],
    cpis: {"RCPI3777": 9.33, "RCPI3978": 8.6},
    singleton: false,
    breaksAt: 'Midpoint',
    psRole: 'neutral',
    severity: '$8.60–$9.33',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `Q1 peaks at a mate-recognition or power-manifestation beat, then immediately descends into a near-death floating state in which the protagonist's consciousness drifts in a void, finding the silence of approaching death more restful than living. The passive float beat converts peak forward urgency into aching sadness before any recovery can occur.`,
    charStateAtBreak: `Protagonist enters a dissociative near-death state in which physical suffering disappears into weightless stillness, and the character registers the absence of pain — even if that means death — as preferable to continued existence. The equanimity or faint domestic regret reveals how completely servitude has overwritten the protagonist's sense of self.`,
    listenerStateAtBreak: `Listener shifts from dramatic irony or anticipatory urgency into aching sadness or strange heartbreak. The involuntary domestic thought or deadpan equanimity of near-death makes the listener feel the full tragic weight of what has been done to this character, converting forward excitement into devastated recognition.`,
    whyCluster: `Both Q1s share an almost-identical break sequence: a mate-recognition or power-manifestation peak immediately succeeded by the protagonist's consciousness floating in near-death darkness, registering the absence of pain as preferable to survival. The beat type is highly specific — protagonist spirit in void, finding death restful — and produces the same listener shift in both scripts: from dramatic irony or anticipatory urgency to aching sadness. The float beat is not a narrative event but a state-of-being beat, which is why it drains urgency so completely. This is distinct from violence_saturation (dissociation caused by external accumulating violence rather than a single passive drift beat) and altitude_collapse_defeat_after_peak (defeat imposed by external agency rather than a willing release into death).`,
    beatEvidence: `RCPI3777 ($9.33): After a mate-recognition peak the protagonist immediately enters a near-death float; the involuntary domestic regret (unfinished dinner prep) reveals total identity erasure under servitude and converts listener anticipation into aching tenderness, draining kinetic forward urgency into stillness.
  Break quote: "Talia's spirit drifts in a void — weightless, numb, free from pain; she thinks idly that if this is death it isn't frightening, just quiet; a faint regret surfaces: she hadn't finished preparing the Red Moon's next meal"
  Listener state: "strange heartbreak — the listener feels the tragedy of a young woman whose last earthly thought is about someone else's dinner; tenderness and fury in equal measure"

RCPI3978 ($8.6): Following Damon's mate-recognition peak the protagonist's spirit floats in void, registering death as the first relief she has known; the deadpan equanimity ('a little boring, but peaceful') converts listener excitement into devastated recognition of accumulated suffering.
  Break quote: "Talia's spirit floats in total darkness — blackness, weightlessness, free from pain for the first time she can remember; she finds it quiet, a little boring, but peaceful"
  Listener state: "aching sadness — when death is a relief, the listener fully understands the weight of what she has been carrying"`,
  },
  {
    name: 'pure_victimhood_opening',
    scripts: ["RCPI3496", "RCPI4042"],
    cpis: {"RCPI3496": 7.29, "RCPI4042": 8.05},
    singleton: false,
    breaksAt: 'Opening',
    psRole: 'mixed',
    severity: '$7.29–$8.05',
    matchesSeed: 'New pattern — pure_victimhood',
    beatPatternType: `Q1 breaks within its Opening beats on a non-urgency beat — childhood nostalgia, tender sentiment, or an explicit death wish — that establishes no power signal, wolf stir, or forward mechanism. The listener receives only quiet grief or tender ache with nothing to lean toward; no irony gap is opened and no approaching power is established.`,
    charStateAtBreak: `Protagonist is in a state of extreme passivity with no agency or forward orientation — either tender sentimentality (fiercely private pride in a childhood object) or complete depletion to the point of wishing for death. Neither state produces any power signal or urgency question.`,
    listenerStateAtBreak: `Listener shifts into quiet, contemplative grief — nostalgic ache or grief-laced pity — rather than urgency or dread. No forward lean is established because there is nothing for the listener to lean toward; the protagonist is entirely without power or agency at the break.`,
    whyCluster: `Both Q1s break within their Opening beats on a non-urgency, non-agentic beat — one on nostalgic childhood tenderness, one on explicit death-wish passivity — before any power signal, irony gap, or forward mechanism is established for the protagonist. The listener receives only quiet grief or tender ache, with nothing to lean toward. Both arrive at the merge in a purely passive emotional state rather than urgency or dread. Classified separately from pure_victimhood_accumulated (which breaks at Midpoint after a sustained cruelty arc) because the failure here is an Opening-beat installation of passivity before the arc can establish any signal, which is a structurally earlier and more fundamental failure.`,
    beatEvidence: `RCPI3496 ($7.29): The Q1 opens on a nostalgic childhood memory — a rag-dress given by a deceased mentor — that installs tender grief before any power signal or forward urgency is established; the listener enters a quiet contemplative state with nothing to lean toward at the merge.
  Break quote: "The dress is described: colorful rags to anyone else, the most beautiful dress in the world to Talia"
  Listener state: "Nostalgic ache — recognizing the specific poverty of a child who must invest enormous meaning in scraps to have anything to cherish"

RCPI4042 ($8.05): The Q1 breaks at beat 2 on an explicit death-wish beat before any power signal or forward question can be planted; the listener enters grief-laced pity at the opening and the remaining Q1 threads (POV whiplash, Damon's arc, transformation) cannot overcome the passivity established at this initial break.
  Break quote: "Talia curls into a corner, hoping 'this last beating would end it all.'"
  Listener state: "Grief-laced pity — she does not even want to survive; the listener feels the weight of that"`,
  },
  {
    name: 'power_destroyed',
    scripts: ["RCPI4027"],
    cpis: {"RCPI4027": 8.37},
    singleton: true,
    breaksAt: 'Opening',
    psRole: 'amplifies_failure',
    severity: '$8.37',
    matchesSeed: 'New pattern — power_destroyed (Opening variant)',
    beatPatternType: `Q1 opens at the exact moment the fated bond is being severed in historical time. The forward mechanism (bond, silver light threads, love) is established and destroyed simultaneously in the Opening beats, preventing it from ever functioning as a sustained question. Both characters are fully conscious and pleading as the power is revoked, making the listener witness to a loss they cannot interrupt.`,
    charStateAtBreak: `Helpless love facing its own erasure while still conscious — both characters are present and pleading rather than passive during the destruction; they are not unaware victims but fully conscious participants whose agency is overridden by third-party authority.`,
    listenerStateAtBreak: `Emotional devastation — the listener watches two people plead for what is about to be taken from them while knowing the pleas will fail; the full consciousness of both characters during the severing makes the loss more devastating than if they were unaware.`,
    whyCluster: `Singleton. The beat type — bond established and destroyed simultaneously at Opening, both parties fully conscious — is distinct from other Opening-break patterns. In pure_victimhood_opening the protagonist lacks agency and a power signal was never established; here, a power signal (the bond) is explicitly established and then explicitly destroyed in the same beat sequence while both characters plead. The full consciousness of both characters during the severing is the defining feature: it converts the listener's energy from anticipatory investment into immediate devastating grief before the present-day story begins.`,
    beatEvidence: `RCPI4027 ($8.37): The Q1's first substantial beat establishes the fated bond at the exact moment of its destruction — both characters plead consciously while a third-party authority overrides them — so the bond-as-forward-mechanism is established and eliminated before any sustained forward question can form; the PS's reclamation energy is immediately spent on grief.
  Break quote: "Talia, despite bruises and chains, whispers 'Don't do this'; Damon warns in a guttural voice that breaking the bond will unleash chaos and doom them all — neither is heard."
  Listener state: "Emotional devastation — watching two people plead for what is about to be taken from them, knowing the pleas will fail."`,
  },
  {
    name: 'self_cancellation',
    scripts: ["RCPI3259"],
    cpis: {"RCPI3259": 11.3},
    singleton: true,
    breaksAt: 'Pre-merge',
    psRole: 'amplifies_failure',
    severity: '$11.30',
    matchesSeed: 'New pattern — self_cancellation (sardonic/death-moment variant)',
    beatPatternType: `Q1 builds through visceral suffering toward a transformative moment, and at the break the protagonist's own internal voice delivers a sardonic correction that cancels the forward question the listener was leaning toward. The cancellation arrives in the character's darkly ironic inner commentary at the exact moment of near-death, expressed in the character's own words rather than by external event.`,
    charStateAtBreak: `Bitter, exhausted irony — the protagonist's dying mind delivers a sardonic self-correction that is simultaneously a defense mechanism and a crushing of hope; the dark humor is the last assertion of consciousness at the moment everything is being lost.`,
    listenerStateAtBreak: `Gutted — the listener absorbs the sardonic correction as a real answer to the question they were leaning toward; the dark irony makes the death land harder than grief alone would because the character herself is the one who closes the question.`,
    whyCluster: `Singleton. The defining feature is the source of the cancellation: the character's own sardonic inner voice, not an external event or a passive physiological failure. This is distinct from violence_saturation (external overwhelm), pure_victimhood (absence of forward mechanism from the start), and near_death_float (passive dissolution rather than active self-cancellation). The sardonic correction requires the character to simultaneously pose the forward question and answer it negatively in a single internal beat, producing a gutted listener state specific to this mechanism.`,
    beatEvidence: `RCPI3259 ($11.3): At the moment of maximum forward tension — the listener leaning toward wolf-awakening — the protagonist's own internal voice delivers a sardonic negative answer ('No. It was my organs melting.'), converting the listener's anticipation into immediate devastation; the Q1's central question is cancelled by the character herself in the same beat that answers it.
  Break quote: "Something shifts inside Talia — she wonders for a moment if it is her wolf finally awakening. Then: 'No. It was my organs melting.' She goes limp, vision blurs, mind goes dark."
  Listener state: "Gutted — the listener absorbs her death as real; the sardonic correction makes it land harder than grief alone would."`,
  },
  {
    name: 'violence_saturation',
    scripts: ["RCPI2602"],
    cpis: {"RCPI2602": 11.33},
    singleton: true,
    breaksAt: 'Midpoint',
    psRole: 'amplifies_failure',
    severity: '$11.33',
    matchesSeed: 'New pattern — violence_saturation',
    beatPatternType: `Q1 builds toward a power-manifestation question, then an extended, choreographed violence sequence accumulates physical specificity past the protagonist's threshold, causing the protagonist's consciousness to fragment and seek refuge in dissociation. The break is a sensory overwhelm event rather than a narrative event — the listener cannot maintain forward urgency because the violence submerges all other emotional registers.`,
    charStateAtBreak: `Pain so comprehensive the mind fragments — the protagonist exits the scene through dissociation, cataloguing each physical insult separately while consciousness retreats elsewhere; stillness becomes the only form of control available when the body can absorb no more.`,
    listenerStateAtBreak: `Overwhelm and anger — the accumulation of precise physical detail makes emotional distance impossible; the listener cannot look away and cannot maintain forward urgency because the violence is comprehensive enough to submerge all other emotional registers.`,
    whyCluster: `Singleton. The break mechanism is sensory overwhelm rather than narrative descent: the violence is not a single event but an accumulating sequence whose physical specificity makes emotional distance impossible, converting listener forward-lean into submerged anger and overwhelm. This is distinct from altitude_collapse (narrative descent through mundane captivity/loss beats), near_death_float (passive dissociative state reached through a single state-of-being beat), and altitude_collapse_defeat_after_peak (defeat imposed in the aftermath of a peak rather than as an overwhelming accumulation). The PS amplifies the failure by entering the listener with a strong revenge-power promise, so the explicit 'no wolf' dissolution lands harder against that promise.`,
    beatEvidence: `RCPI2602 ($11.33): A sustained multi-beat violence sequence accumulates with escalating physical specificity — glass, whiskey, ribs, jaw, metal taste — until the protagonist's consciousness fragments into dissociation; the listener is submerged in visceral overwhelm rather than carried forward by the power-manifestation question the Q1 had been building toward.
  Break quote: "Edward throws her across the room into broken glass; shards pierce her back through her shirt; whiskey makes the cuts burn; he picks her up by the hair, throws her again; she hears her ribs snap; a kick to the jaw fills her mouth with metal; she doesn't dare move."
  Listener state: "overwhelm + anger — the accumulation of precise physical detail makes emotional distance impossible; the reader cannot look away"`,
  },
  {
    name: 'antagonist_pov_dominance',
    scripts: ["RCPI4162"],
    cpis: {"RCPI4162": 7},
    singleton: true,
    breaksAt: 'Opening',
    psRole: 'amplifies_failure',
    severity: '$7.00',
    matchesSeed: 'New pattern — antagonist_pov_dominance',
    beatPatternType: `Q1 assigns the narrative POV to the antagonist at the break beat, placing the listener inside the villain's cold strategic planning while the protagonist has no interiority and no agency in these beats. The only forward mechanism loaded is threat-dread — the antagonist's resolve to act — which is oriented toward harm rather than protagonist power or urgency.`,
    charStateAtBreak: `Antagonist's cold agency replacing frustrated helplessness — the villain has resolved on unilateral action; the protagonist is literally absent from the POV at the break beat. The character state at break belongs to the antagonist, not the protagonist.`,
    listenerStateAtBreak: `Dread locked in — something violent is coming for the protagonist, and the listener knows it while the protagonist does not; this is threatening dramatic irony, not hopeful dramatic irony, and it carries no protagonist-forward urgency.`,
    whyCluster: `Singleton. The defining feature is a structural POV decision: the antagonist takes over the narrative at the break beat, leaving the protagonist without interiority. This is distinct from both pure_victimhood_opening (protagonist present but passive) and midpoint_antagonist_interruption (antagonist arrives to discover an in-progress supernatural setup at Midpoint — different timing, different mechanism). The antagonist-POV break at Opening produces a specific listener state — threatening dread rather than hopeful dramatic irony or grief — that is not shared by any other failure mechanism in this map.`,
    beatEvidence: `RCPI4162 ($7): The break beat is owned entirely by the antagonist's POV — the villain resolves on unilateral violent action while the protagonist has no interiority or agency in beats 5 through 6 — installing only threat-dread as the forward mechanism; no protagonist-driven power question is available because Talia is absent from the narrative at the exact moment the listener's forward lean is being calibrated.
  Break quote: "Marcy storms out, her fury resolving into a plan: 'I'll have to deal with her myself.'"
  Listener state: "Dread locked in — something violent is coming for Talia and we know Talia doesn't"`,
  },
  {
    name: 'flashback_altitude_collapse',
    scripts: ["RCPI4057"],
    cpis: {"RCPI4057": 8.64},
    singleton: true,
    breaksAt: 'Opening',
    psRole: 'neutral',
    severity: '$8.64',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `Q1 opens at the peak forward-urgency moment established by the PS — a live high-stakes action — then immediately interrupts that live momentum by inserting a traumatic flashback. The flashback replaces kinetic forward urgency with backward-looking visceral horror through a structural device rather than through narrative descent, and the listener arrives at the break submerged in horror rather than carrying the suspended dread the live action promised.`,
    charStateAtBreak: `Primal terror layered with humiliation — in the flashback the protagonist is hunted for violation, not combat; she is denied even the dignity of being seen as a physical threat and is reduced to prey. The shift from suicidal commitment in the live action to helpless sexual prey in the flashback is the steepest possible state descent.`,
    listenerStateAtBreak: `Visceral horror — the sexual threat lands the depth of the protagonist's powerlessness more devastatingly than any battle scene; the listener is in her body, unable to look away, and the kinetic forward momentum of the live leap is structurally abandoned with no recovery path.`,
    whyCluster: `Singleton. The mechanism is structural — a flashback insertion that interrupts live action — rather than narrative descent through mundane beats (altitude_collapse, altitude_collapse_grateful_retreat) or passive dissolution (near_death_float). The live action peak is not followed by a lower-energy beat; it is replaced mid-fall by a backward-looking scene, preventing any continuity of momentum. The sexual threat content of the flashback also produces a visceral horror listener state distinct from the bittersweet/dread family found in other altitude collapse variants.`,
    beatEvidence: `RCPI4057 ($8.64): The live cliff-leap momentum — stomach-drop acceleration at beat 3 — is structurally abandoned at beat 4 by a traumatic flashback that inserts sexual threat; kinetic forward urgency is replaced by backward-looking horror through a structural device rather than narrative descent, and the listener's posture shifts from leaning forward to viscerally submerged in the past with no return path to the live action's urgency.
  Break quote: "Falling, Talia flashes back to the rogue ambush the morning before: Marcy's wolves hunt her through the forest, catch her, and one rogue begins undoing the laces of her shirt"
  Listener state: "Visceral horror — the sexual threat lands the depth of her powerlessness more devastatingly than any battle scene; the listener is in her body, unable to look away"`,
  },
  {
    name: 'altitude_collapse_grateful_retreat',
    scripts: ["RCPI5345", "RCPI5363"],
    cpis: {"RCPI5345": 9.67, "RCPI5363": 8.76},
    singleton: false,
    breaksAt: 'Pre-merge',
    psRole: 'neutral',
    severity: '$8.76–$9.67',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `A Q1 builds to a peak where the protagonist's latent power manifests under external threat and repels the antagonist. Immediately following this peak, the protagonist retreats into fragile grateful prayer or survival-routine beats rather than maintaining forward urgency, producing a tender-suspended-wonder listener state rather than the active forward lean toward the forthcoming encounter the base requires.`,
    charStateAtBreak: `Fragile, awed gratitude that cannot yet claim the power as its own — the character attributes the miracle to external divine agency and immediately folds back into invisible survival mode, retreating from the peak rather than building on it.`,
    listenerStateAtBreak: `Suspended in tender wonder or quiet tension — the listener is in the aftermath of the power surge, held in reflective exhaustion and enormity rather than active forward lean toward what comes next.`,
    whyCluster: `Both scripts follow an identical beat sequence: power manifests at a climactic moment to repel the antagonist, then the very next beats show the protagonist retreating into fragile grateful prayer or kitchen-routine survival rather than building forward urgency. The shared failure is not the power manifestation itself but the post-peak descent beat type — grateful surrender to divine agency rather than active engagement with what comes next — which produces the same tender-suspended-wonder listener state rather than the forward urgency the base encounter requires. This is distinct from altitude_collapse (where the post-peak descent involves persecution, captivity, or secondary-character loss rather than self-attributed retreat) and altitude_collapse_servant_montage (where the compression of time is the mechanism rather than a single prayer/surrender beat).`,
    beatEvidence: `RCPI5345 ($9.67): After the time-freeze power peak (Marcy repelled), the break beat is a prayer of grateful attribution to the Goddess rather than forward urgency — the character cannot yet claim the power as her own, and the listener settles into suspended wonder rather than active anticipation of the mate encounter.
  Break quote: "Talia is alone in the dungeon, checks that Marcy is truly gone, then says aloud: 'Moon Goddess, thank you for saving me. Thank you.' Then the vision flashes again — the silver wolf and behind it the black wolf, tall, powerful, watching."
  Listener state: "Tender, suspended wonder — the listener is in the aftermath of the power surge, holding both the exhaustion and the enormity of what just happened; the vision of the two wolves lands differently now."

RCPI5363 ($8.76): The same power-manifestation peak is immediately followed by the character folding back into invisible survival routine; the listener's relief converts to quiet tension rather than forward urgency, and the post-peak descent confirms nothing structurally has changed for the protagonist.
  Break quote: "Alone, Talia says out loud: 'Moon Goddess, thank you for saving me'; she catalogues the past twenty-four hours as 'nothing short of miraculous'; she returns to the kitchen, focuses on dinner to survive; at the dining hall table she keeps her eyes to the floor under murderous glares from Edward, Layla, Marcy, and Nora"
  Listener state: "Quiet tension — a beat of relief gives way immediately to the pressure of ongoing danger; the listener registers that nothing has structurally changed in Talia's circumstances despite everything that has happened"`,
  },
  {
    name: 'altitude_collapse_defeat_after_peak',
    scripts: ["RCPI4982", "RCPI5443"],
    cpis: {"RCPI4982": 10.18, "RCPI5443": 8.75},
    singleton: false,
    breaksAt: 'Midpoint',
    psRole: 'neutral',
    severity: '$8.75–$10.18',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `A Q1 builds to a strong action or contact peak — an escape, a confrontation, or a first-contact moment — and immediately descends into beats of defeat or punishment where the protagonist has no remaining options or agency. The listener's urgency converts to passive helpless solidarity or protective grief as the character absorbs consequences without any capacity to act, arriving at merge in a depleted passive empathy state.`,
    charStateAtBreak: `Complete loss of agency after a prior peak — either the flat despair of calculating that every option is closed, or the body absorbing punishment that the mind cannot process, going somewhere else to survive. The defining shift is from peak-agency action to zero-agency defeat in the same sequence.`,
    listenerStateAtBreak: `Passive protective solidarity — the listener wants to intervene and can see there is no way to; either helpless solidarity watching her run out of options, or protective grief hardening into anger at the injustice of defeat at the moment of highest prior momentum.`,
    whyCluster: `Both scripts establish a strong peak — one through direct physical action and escape, the other through first mate contact — and then immediately reverse that momentum through beats where the protagonist loses all agency and absorbs defeat or punishment without recourse. The shared failure mechanism is the immediate peak-to-zero-agency sequence at Midpoint, which converts the listener from active urgency to passive protective empathy at the exact point the base requires forward lean. This is distinct from altitude_collapse (which breaks Pre-merge with persecution/captivity producing dread rather than protective solidarity) and altitude_collapse_grateful_retreat (where the post-peak retreat is self-chosen prayer rather than externally imposed defeat).`,
    beatEvidence: `RCPI4982 ($10.18): After the council-chamber action peak (mate recognition, chaos, escape), the break beat is the protagonist running out of options with every door closed — the listener converts from engaged urgency to helpless solidarity at the exact point the base needs forward lean.
  Break quote: "Talia sprints through the dark forest, stripping off her male disguise as she runs, with nowhere to go — can't return to Red Moon, never even learned the Alpha's name."
  Listener state: "helpless solidarity — the listener wants her to find a way out and can see there isn't one"

RCPI5443 ($8.75): After the first mate-contact peak (wrist grip, scent recognition), the break beat is public punishment and dungeon sentencing that destroys the protagonist's agency; the listener shifts from tense engaged urgency to passive protective grief, carrying anger rather than forward anticipation into the base.
  Break quote: "Marcy and guards beat Talia publicly; Alpha Edward sentences her to the dungeon; she loses consciousness; she wakes alone on cold stone in the dark, face bruised in three places, ribs aching"
  Listener state: "protective grief hardening into anger — listener understands this is the punishment for having been touched by something impossible; the injustice is almost too clean to bear"`,
  },
  {
    name: 'altitude_collapse_servant_montage',
    scripts: ["RCPI5650"],
    cpis: {"RCPI5650": 7.31},
    singleton: true,
    breaksAt: 'Pre-merge',
    psRole: 'neutral',
    severity: '$7.31',
    matchesSeed: 'FITP_SEED_3',
    beatPatternType: `A Q1 builds through vision sequences and awakening signals to a genuine power-manifestation peak, then immediately collapses that peak into a compressed multi-period servant-abuse montage as the final arc beat before merge. The temporal compression converts the listener's single concentrated forward urgency into passive sustained rooting across two simultaneous narrative arcs rather than one dominant forward question.`,
    charStateAtBreak: `Survival held together by the thinnest thread — not hope exactly, but the discovery of one small thing worth staying alive for; the urgency of the prior peak has been absorbed into the sustaining discipline of daily routine.`,
    listenerStateAtBreak: `Sustained rooting across two simultaneous arcs — tracking the external abuse and the internal awakening simultaneously, waiting for the moment they collide, rather than holding a single concentrated forward question.`,
    whyCluster: `Singleton. The failure mechanism is unique in this scope: the temporal compression beat (multi-period servant montage) is positioned as the final Q1 arc beat, immediately after the power peak, and it is the compression itself — not any individual cruelty beat — that converts forward urgency into sustained passive rooting. No other script in this scope uses a time-skip montage as the break mechanism. Distinct from altitude_collapse_grateful_retreat (single prayer beat as descent, not time compression) and thread_overload (thread accumulation across the full arc, not a single compression device).`,
    beatEvidence: `RCPI5650 ($7.31): A single temporal-compression beat (six-week montage) positioned immediately after the power-manifestation peak converts the listener's concentrated urgency into passive dual-arc rooting — the exact state the FITP encounter cannot capitalize on, because the listener is waiting for an abstract future collision rather than leaning into the immediate encounter.
  Break quote: "The next six weeks: Alpha Edward comes to her room repeatedly, pack members mock and abuse her openly, five a.m. to midnight every day without exception — Sylvie, the voice inside her, is the only reason she keeps going; Sylvie tells her she is a daughter of the Moon Goddess and teaches her to find meaning in the early-morning quiet of kitchen prep"
  Listener state: "sustained rooting — the listener is now tracking two arcs simultaneously: the external abuse and the internal awakening; they are waiting for the moment those two arcs collide"`,
  },
  {
    name: 'thread_overload',
    scripts: ["RCPI4643", "RCPI5605"],
    cpis: {"RCPI4643": 10.16, "RCPI5605": 11.4},
    singleton: false,
    breaksAt: 'Pre-merge',
    psRole: 'neutral',
    severity: '$10.16–$11.40',
    matchesSeed: 'New pattern — thread_overload_sylvie_displacement',
    beatPatternType: `A Q1 packs five or more distinct major dramatic events — each generating its own forward thread — across an extended beat sequence, accumulating thread competition that prevents the listener from committing forward lean to any single dominant question. At merge, the interior-companion introduction displaces the mate-encounter question because the listener cannot prioritize among the competing threads already held.`,
    charStateAtBreak: `Varies by script (bodily shutdown to wry bitter irony beneath exhaustion) because the break beat is a symptom of accumulated thread overload rather than a single defining state shift — the failure mechanism is arc-level thread competition, not a single acute character state change.`,
    listenerStateAtBreak: `Varies by script (hollow horror to dark satisfaction) for the same reason — the break beat reflects the listener's current position in a thread-overloaded arc, not a consistent state type. What is consistent is that by merge, the listener holds interior-companion curiosity as the dominant question rather than mate-encounter urgency.`,
    whyCluster: `The break beat character and listener states differ significantly between these two scripts (hollow horror vs. dark satisfaction; punishment beat vs. partial-justice beat). The grouping is based on arc-level failure mechanism rather than break-beat state match: both Q1s accumulate multiple major dramatic events that each plant independent forward threads, and both arrive at merge with the listener holding interior-companion curiosity as the dominant question rather than mate-encounter urgency. The break beat is the first visible symptom of thread overload, not the mechanism itself; the mechanism is the sustained accumulation across the full arc. Distinct from altitude_collapse_servant_montage (single time-compression device rather than sustained thread accumulation across individual events).`,
    beatEvidence: `RCPI4643 ($10.16): In a 35-beat Q1 that has already planted prophecy reversal, transformation, time-freeze power, and multiple antagonist threats as separate forward threads, the beating-to-unconsciousness is one more thread-adding event; the listener arrives at merge curious about Sylvie's identity rather than the mate encounter, holding too many simultaneous questions to commit urgency to any one.
  Break quote: "The blows blur into one overwhelming burning weight. Talia's mind slips away from the pain in desperate self-preservation. Her body gives out; she loses consciousness."
  Listener state: "Hollow horror — the listener is left in silence with Talia's unconscious body, and the gap between prophecy and reality has never felt wider."

RCPI5605 ($11.4): Even at a partial-justice beat (lamp rejecting Marcy), the listener arrives at merge simultaneously holding lamp identity, incomplete prophecy, Marcy's ongoing threat, and Sylvie's just-introduced voice — the thread competition prevents the mate-encounter question from becoming dominant, regardless of the beat's positive emotional valence.
  Break quote: "Talia climbs out of the rubble into the night and is immediately ambushed by Marcy, who snatches the lamp — then rubs it and gets nothing; she rubs harder, and still nothing happens"
  Listener state: "dark satisfaction — the lamp chooses correctly; but Talia is still exposed, weaponless, and at Marcy's mercy"`,
  },
  {
    name: 'pure_victimhood_accumulated',
    scripts: ["RCPI5311", "RCPI5782"],
    cpis: {"RCPI5311": 8.01, "RCPI5782": 7.58},
    singleton: false,
    breaksAt: 'Midpoint',
    psRole: 'neutral',
    severity: '$7.58–$8.01',
    matchesSeed: 'New pattern — pure_victimhood_no_power_signal',
    beatPatternType: `A Q1 constructs its entire arc through cruelty and suffering beats without establishing any power signal, wolf awakening, or supernatural moment belonging to the protagonist. No irony gap is created — the listener has no hidden-significance knowledge that the character lacks — so the only available emotional register is passive grief and secondhand suffering, which drains listener forward lean into devastation rather than the anticipatory state the base requires.`,
    charStateAtBreak: `Complete external-cruelty depletion with no inner resource — either the shock of sudden public exposure after invisibility has been the only protection, or exhaustion so complete that even the emotional response to suffering has been stripped away. In both cases: no agency, no inner counter-force, no power signal.`,
    listenerStateAtBreak: `Grief and devastation from witnessing suffering with no irony gap to leverage — either visceral secondhand humiliation from the public exposure, or devastated recognition of what it means to have nothing left. The listener is fully inside the suffering rather than leaning forward from a position of knowing something the character does not.`,
    whyCluster: `Both Q1s construct their entire forward arc through cruelty and suffering beats without establishing any supernatural signal, wolf awakening, or inner resource belonging to the protagonist. The absence of a power signal means the listener has no irony gap to leverage — no gap between what the character knows and what the listener knows about her hidden significance — so the only available emotional register is passive grief and secondhand suffering. Classified separately from pure_victimhood_opening (which breaks at Opening before any arc is established) because these scripts sustain a cruelty arc through Midpoint before the cumulative absence of a power signal produces the break — a different failure timing and failure structure despite the same root cause.`,
    beatEvidence: `RCPI5311 ($8.01): In a Q1 that has established no power signal (only a brief unexplained tingle), the public humiliation beat drives the listener into passive secondhand suffering; without an irony gap the listener can leverage, the arc cannot generate forward urgency — only grief.
  Break quote: "Walking through the square, Marcy's gaze slides to Talia and her smile turns cruel; she calls out loudly to the crowd: 'have you all ever seen a prized Red Moon pig?' — making Talia the spectacle."
  Listener state: "visceral secondhand humiliation — the public setting makes the listener feel the exposure physically; it is no longer abstract cruelty but a crowd watching"

RCPI5782 ($7.58): Prolonged suffering accumulation without any power signal produces devastated recognition as the listener's dominant state — the counting of twelve steps to the dungeon is the arc's signal that no inner resource exists, and the listener has been placed fully inside the suffering with no irony gap to generate forward urgency.
  Break quote: "Talia crawls toward the dungeon, legs giving out in the hallway; she sits against the cold stone, presses her forehead to it, tries to breathe without moving her back. She does not cry — not because she is okay, but because crying requires energy she does not have."
  Listener state: "Devastated recognition — the listener understands what it means to have nothing left, not even the energy to feel what is happening."`,
  },
  {
    name: 'midpoint_antagonist_interruption',
    scripts: ["RCPI5344"],
    cpis: {"RCPI5344": 8.45},
    singleton: true,
    breaksAt: 'Midpoint',
    psRole: 'neutral',
    severity: '$8.45',
    matchesSeed: 'New pattern — midpoint_antagonist_interruption',
    beatPatternType: `A Q1 builds genuine supernatural forward momentum through environmental signals that indicate the protagonist's hidden significance — candles lighting, scents activating, rooms responding — and then at Midpoint the antagonist arrives and discovers these signals, collapsing the plan in a single beat. The listener's carefully built anticipatory lean converts instantly to stomach-drop dread about consequences rather than the mate-encounter forward lean the base requires.`,
    charStateAtBreak: `The collapse of a plan in an instant — the world narrows to a single terrible point and the character knows before the antagonist speaks that everything has gone wrong; the preceding involuntary awe is immediately cancelled by the recognition of discovery.`,
    listenerStateAtBreak: `Stomach-drop dread — the trap has closed and the listener can already see what the antagonist is going to conclude; the anticipatory lean built through the supernatural signals inverts to dread about the consequences of being discovered.`,
    whyCluster: `Singleton. The failure mechanism is unique in this scope: the antagonist's discovery of the supernatural setup at Midpoint is the break beat type, and no other script in this scope breaks on antagonist-discovery of an in-progress supernatural event. Distinct from antagonist_pov_dominance (which breaks at Opening with the protagonist absent, installing only threat-dread with no prior supernatural momentum to collapse) and altitude_collapse_defeat_after_peak (where defeat is imposed on the protagonist directly rather than through discovery of an environmental signal). The listener's state shift from anticipatory lean to stomach-drop dread in a single beat is also distinctive — other clusters show gradual drains, while this shows instant collapse.`,
    beatEvidence: `RCPI5344 ($8.45): At the exact midpoint of a Q1 that spent nine beats building genuine supernatural forward momentum (room responding to the protagonist's hidden significance), the antagonist's arrival and discovery collapses the forward mechanism in a single beat and converts anticipatory lean to consequence-dread — the remainder of the Q1 cannot rebuild the forward question the antagonist's discovery has just consumed.
  Break quote: "Marcy walks in — not Damon — and surveys the scene with the methodical focus of someone assessing a crime scene: the freesia, the candles, the champagne, Talia at the center of it all."
  Listener state: "stomach-drop dread — the trap has closed, and the listener can already see what Marcy is going to conclude"`,
  },
  {
    name: 'PS_primary',
    scripts: ["RCPI5430"],
    cpis: {"RCPI5430": 8.13},
    singleton: true,
    breaksAt: 'PS-primary',
    psRole: 'PS-primary',
    severity: '$8.13',
    matchesSeed: 'FITP_SEED_2',
    beatPatternType: `A pre-script narration reveals the central discovery or prophecy that the Q1 arc was designed to deliver — the protagonist's destined connection to the mate, the specific supernatural mechanism, or the key revelation — before the Q1 arc begins. The Q1 then re-enacts the journey toward that already-revealed discovery, converting genuine curiosity into lower-tension confirmation-seeking throughout all Q1 beats, producing spent urgency on the central discovery before the base encounter.`,
    charStateAtBreak: `N/A — PS-primary failure; no arc break occurs in the Q1 beats. Character state is intact through all Q1 beats.`,
    listenerStateAtBreak: `N/A — PS-primary failure; listener state consistently forward-leaning through all 17 Q1 beats with no passive shift. The failure is structural — urgency is reduced across the entire Q1 because the destination is already known — not localized to a single break beat.`,
    whyCluster: `Singleton. The failure mechanism is unique in this scope: the pre-script narration delivers the Q1's central discovery before the Q1 begins, which is structurally distinct from any Q1-internal failure. Unlike all other clusters where the Q1 arc builds forward urgency and then breaks it, this script's Q1 never achieves full urgency because the destination was disclosed before the arc started. The PS is the cause, not the Q1.`,
    beatEvidence: `RCPI5430 ($8.13): The PS reveals upfront that the protagonist has already found the supernatural tome and its prophecy shows her destined to the Alpha, pre-answering the Q1's central mystery before the arc begins; Q1 re-enacts the journey toward a discovery the listener already knows, converting genuine curiosity into confirmation-seeking and producing spent urgency on the discovery that is the Q1's core forward mechanism.
  Break quote: "N/A — PS-primary failure. Listener state is consistently forward-leaning through all 17 Q1 beats; no passive shift occurs in the Q1 arc itself."
  Listener state: "N/A — PS-primary failure; listener state consistently forward-leaning through all 17 Q1 beats with no passive shift."`,
  },
]
// === HELPERS ===

function chunk(arr, n) {
  const out = []
  for (let i = 0; i < arr.length; i += n) out.push(arr.slice(i, i + n))
  return out
}

function extractScriptEntries(bundleStr, codes) {
  if (!bundleStr) return codes.map(c => `=== ${c} | [BUNDLE ENTRY NOT FOUND] ===`).join('\n\n')
  const result = []
  for (const code of codes) {
    const marker = '=== ' + code + ' |'
    const start = bundleStr.indexOf(marker)
    if (start === -1) {
      result.push('=== ' + code + ' | [NOT FOUND IN BUNDLE — check batch agent output] ===')
      continue
    }
    const nextStart = bundleStr.indexOf('\n=== ', start + 1)
    const entry = nextStart === -1 ? bundleStr.slice(start) : bundleStr.slice(start, nextStart)
    result.push(entry.trimEnd())
  }
  return result.join('\n\n')
}

// Build cluster entry text from FITP_CLUSTERS data for writing agent prompt
function buildClusterEntry(cluster) {
  const singletonNote = cluster.singleton
    ? '\n⚠️ SINGLETON — 1 script only. Label entry PROVISIONAL. RELATED FAILURES requirement waived.'
    : ''
  const psPrimaryNote = cluster.name === 'PS_primary'
    ? '\n⚠️ PS-PRIMARY — this is a PS failure, not a Q1 arc failure. The entry must note "PS-PRIMARY" in the BEAT PATTERN SIGNATURE and route writers to 5B-4 for PS rework. Q1 sections still apply.'
    : ''
  const scriptsList = cluster.scripts.map(code => `${code} ($${cluster.cpis[code]})`).join(', ')
  const beatEvBlock = cluster.beatEvidence
    ? `\nKEY BEAT EVIDENCE (identified during clustering — use verbatim quotes in SCRIPTS + EVIDENCE section):\n${cluster.beatEvidence}`
    : ''
  return `Cluster: ${cluster.name}
Base: FITP
Scripts: ${scriptsList}
Count: ${cluster.scripts.length}
Singleton: ${cluster.singleton ? 'Yes' : 'No'}
Breaks at: ${cluster.breaksAt} Stage
PS role: ${cluster.psRole}
Severity estimate: ${cluster.severity}
Matches seed: ${cluster.matchesSeed}${singletonNote}${psPrimaryNote}

Beat pattern type:
${cluster.beatPatternType}

Character state at break:
${cluster.charStateAtBreak}

Listener state at break:
${cluster.listenerStateAtBreak}

Why these scripts cluster:
${cluster.whyCluster}
${beatEvBlock}`
}

// Compute the exact stub header line for each cluster as it appears in failure_signatures.md
function stubHeader(cluster) {
  const singletonSuffix = cluster.singleton ? ' ⚠️ singleton' : ''
  return `### FITP — ${cluster.name}${singletonSuffix}`
}

function stubPlaceholder(cluster) {
  if (cluster.name === 'PS_primary') {
    return '*(to be written — Phase 3; structural failure — breaks at PS level, no Q1 arc break point)*'
  }
  return '*(to be written — Phase 3)*'
}

// === SCHEMAS ===

const CONTEXT_SCHEMA = {
  type: 'object',
  properties: {
    winner_templates: {type: 'string', description: 'FITP winner template entries T1-T5 from winner_templates.md'},
    merge_targets: {type: 'string', description: 'FITP Hospital merge target entry from failure_signatures.md'},
    seeds: {type: 'string', description: 'FITP Hospital wrong arrival type seeds from failure_signatures.md'},
  },
  required: ['winner_templates', 'merge_targets', 'seeds'],
}

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    entries: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          signature_name: {type: 'string'},
          overall: {type: 'string', enum: ['PASS', 'THIN']},
          thin_sections: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                section: {type: 'string'},
                issue: {type: 'string'},
              },
              required: ['section', 'issue'],
            },
          },
        },
        required: ['signature_name', 'overall', 'thin_sections'],
      },
    },
    overall_summary: {type: 'string'},
  },
  required: ['entries', 'overall_summary'],
}

// === FORMAT SPEC (plain caps section headers — matches existing ROF entry format) ===

const FORMAT_SPEC = `
FAILURE SIGNATURE ENTRY FORMAT — include ALL sections in order, meet ALL minimum sentence counts.
Use PLAIN CAPS for section headers (no bold, no markdown ##) — this matches the existing ROF entry format.
Start the entry with the exact header line for this cluster (provided below), then a blank line, then the first section.

[EXACT HEADER LINE — provided in YOUR CLUSTER block]

BEAT PATTERN SIGNATURE
[2-3 sentences: abstract beat TYPE sequence the tool scans for in any submitted beat plan. Written in terms of beat types (categories of what happens), not script-specific content. This is what the tool pattern-matches against writer submissions. For PS_primary cluster: include "PS-PRIMARY — see 5B-4" and note this is a PS failure with Q1 sections still applicable.]

BASE SCOPE
[FITP] — [1-2 sentences: is this pattern base-specific or base-invariant? For pure FITP patterns: note what FITP-specific mechanics make this failure possible.]

SEVERITY RANGE
[2 sentences: CPI range from actual scripts in this cluster (cite specific CPIs by code). Does this failure produce near-miss ($7-10) or catastrophic ($11+) outcomes?]

FIX SCOPE
[One sentence beginning with the bucket label, then a rationale sentence. MANDATORY — never omit. Three buckets:]
Beat-level — [concept and arc structure sound; fix targets 1-3 specific beats; explain which beat and why it is targeted]
  — OR —
Arc-level — [concept salvageable but requires restructuring a multi-beat section; explain which section and why section-level change is needed]
  — OR —
Concept-level — [premise incompatible with base mechanics; both character and listener channels fail from opening through all three stage boundaries; explain why no execution adjustment resolves it]

Derivation: classify based on two-channel failure pattern in CHARACTER STATE CHAIN and LISTENER STATE CHAIN — both channels failing throughout all boundaries → concept-level; both failing from a specific multi-beat section onward → arc-level; one channel or a localized single beat → beat-level.

WHAT THIS FAILURE IS
[3-4 sentences: the psychological mechanism — why does this specific beat sequence produce this specific state damage? What was the writer usually trying to achieve, and why does it produce the opposite effect?]

PS CONTRIBUTION
[2-3 sentences: what PS entry state do scripts in this cluster typically deliver? Sourced from PS exit state data in the beat bundles — not generic. Does the PS set up conditions that make this Q1 failure more likely, or is it PS-neutral? If PS-primary failure: flag "PS-PRIMARY — see 5B-4"]

EARLY WARNING SIGNAL
[4-5 sentences: what specific beat TYPES in beats 1-3 signal this failure is developing? Concrete enough that the tool can detect these early. Not abstract labels — describe what is actually happening in the beats.]

WHERE IT BREAKS

Arc stage: [Opening Stage / Midpoint Stage / Pre-merge Stage]
Beat type / position: [specific beat position and what type of content it introduces]
What the beat is doing: [the writer's intent behind this beat]

Character state impact: [3-4 sentences: character's state going INTO this beat; what the beat does to her internal state; what she now believes/feels/expects that she cannot un-feel; why subsequent beats cannot restore the required character trajectory]

Listener state impact: [4-5 sentences: listener's state going INTO this beat; what this beat does to that state; WHY the arc cannot recover even if later beats try to course-correct; the specific mechanism of the state damage]

CHARACTER STATE CHAIN

Before break: [2-3 sentences: what character state was present — what she believed, felt, expected]

At the break: [3-4 sentences: the specific shift — what she now believes or feels that she cannot un-feel]

Compounding: [2-3 sentences: do subsequent beats deepen the wrong character state? At what point does it become unrecoverable?]

At merge: [3-4 sentences: exact character state at merge — what she knows, doesn't know, feels, expects. Specific enough that the base entry point's effect is predictable]

LISTENER STATE CHAIN

Before break: [2-3 sentences: what state the listener was holding, what they were watching for]

At the break: [3-4 sentences: what specifically changed, what question closed or hope died, why THIS specific beat caused it]

Compounding: [2-3 sentences: do subsequent beats make it worse? What does each subsequent beat do to an already-damaged state?]

At merge: [3-4 sentences: exact state the listener arrives in — what they hold, what they do NOT hold, why the base moment cannot land at the FITP Hospital scene]

RECOVERY WINDOW
[2-3 sentences: after the break point, is damage recoverable or terminal? If recoverable: name the specific beat TYPE that restores trajectory and the arc stage boundary it must appear before. If terminal: explain why no subsequent beat can restore forward-lean state once this break has occurred]

WHY THIS STATE FAILS AT MERGE
[4-5 sentences: connect BOTH character AND listener arrival states to the FITP Hospital scene — "constant soft beeps are soothing" / the moment Damon sits beside her. What the base moment requires them to be holding; what they are actually holding; why the gap means the base moment lands wrong.]

HOW THE TOOL EXPLAINS THIS TO THE WRITER
[2-3 sentences: exact plain language the tool uses — no jargon, no corpus references. Specific enough that a writer knows exactly which beat broke their arc]

SCRIPTS + EVIDENCE
[For each script in this cluster — show HOW the abstract pattern from BEAT PATTERN SIGNATURE manifested in THIS script's specific beats. NOT just citation — show the manifestation.]
RCPIXXXX ($X.XX): [3-4 sentences quoting specific beat content from the source data and explaining exactly which beats embody the abstract pattern and why they produce the stated mechanism]

STRUCTURAL FIX
[Can this failure be fixed by reordering or pruning existing beats? If yes: name which beat moves where and what that reordering restores. If no: explain why a new beat type is required and what psychological function it must serve — not what it should say]

ARC TYPE
TEMPLATE-ADJACENT [T1 / T2 / T3 / T4 / T5]: Writers attempting this template's arc diverge at [stage] when [specific beat type]. The tool can redirect them back to the template's correct path.
— OR —
NOVEL ARC: This beat approach has no established winning path in the corpus. Writers using this arc type are in uncharted territory. The tool flags both the structural failure AND the absence of any proven winner using this approach.

TEMPLATE NOTE
[Template-adjacent only — at which specific stage does the arc diverge from the named template's path, and what does the template require at that stage that this arc fails to deliver? Omit entirely for NOVEL ARC entries.]

RELATED FAILURES
[At least 1 cross-reference: which other failure signature this resembles or co-occurs with, and which is root cause vs downstream effect. WAIVED for PROVISIONAL / singleton entries — write "PROVISIONAL — insufficient corpus for cross-reference" instead]
`

// === MANDATORY AGENT ACCURACY RULES ===

const ACCURACY_RULES = `
MANDATORY AGENT ACCURACY RULES (permanent — do not skip):

Rule 1 — Character-action grounding: Every character + action pairing you write must come directly from the beat table data provided in this prompt. Do not reconstruct character actions from memory, summary, or inference — only from verbatim beat content provided.

Rule 2 — Cross-entry reference anchoring: If you reference a scene or script in RELATED FAILURES or SCRIPTS + EVIDENCE that is not your primary cluster, its beat data must be in the prompt and sourced from it. Do not reference scripts whose data you don't have — flag "cross-reference data not provided" instead.

Rule 3 — Character-action final audit (MANDATORY before returning output):
Re-read your complete output. For every sentence of the form "[Character] did / said / felt / [action] X", confirm that pairing against the beat table data provided in this prompt. If you find any character-action pairing you cannot directly verify in the source data, correct it before returning — do not flag it, fix it.
`

// === PROMPT BUILDERS ===

function batchPrompt(scripts) {
  const codeLines = scripts.map(s => `  ${s.code} | CPI: $${s.cpi} | Spend: $${Math.round(s.spend)}`).join('\n')
  return `You are a data extraction agent for the TAB Beat Evaluator project.

TASK: Read beat table and PS extraction JSON files for the ${scripts.length} FITP scripts below. Format them into a data bundle. This is pure extraction — copy verbatim, do not analyze or summarize.

SCRIPTS (${scripts.length}):
${codeLines}

FILE PATHS:
- Beat tables: ${BT_DIR}/RCPIXXXX.json
  Fields: {code, base, q1_pct, ps, beats: [{what_happens, underlying_emotion, listener_state}]}
- PS extractions: ${PS_DIR}/RCPIXXXX.json
  Fields: {code, base, ps_number, moves: [{move_number, verbatim_text, psychological_move, pov, question, listener_state}]}

For each script, produce EXACTLY this format (preserve the === markers):

=== RCPIXXXX | Base: fitp | CPI: $X.XX | Spend: $NNN | PS: [beats[0].ps field value] ===
PS exit state: [moves[last_index].listener_state from PS extraction file]
CHARACTER entry state at Q1 beat 1: [beats[0].underlying_emotion]
Beat 1: [beats[0].what_happens] | [beats[0].underlying_emotion] | [beats[0].listener_state]
Beat 2: [beats[1].what_happens] | [beats[1].underlying_emotion] | [beats[1].listener_state]
[... all beats ...]
Total beats: [beats.length]

[one blank line between scripts]

ACCURACY RULES:
- Copy ALL beat content VERBATIM from JSON fields — no paraphrase, no reconstruction
- PS exit state = the listener_state field of the LAST element in moves[] (index -1)
- CHARACTER entry state = beats[0].underlying_emotion, verbatim
- PS value in header = the "ps" field from the beat table JSON (may be a number or "Base")

TOOL CALL LIMIT: 20. You have ${scripts.length} scripts × 2 files = ${scripts.length * 2} reads maximum needed. This is well within the limit.
If you run out of tool calls before finishing, note at the end: "NOTE: [N] scripts not processed: [code list]"

Return the complete formatted bundle for all ${scripts.length} scripts.`
}

function fitpContextPrompt() {
  return `You are a context extraction agent for the TAB Beat Evaluator project.

TASK: Extract specific sections from two files for FITP (First-In-The-Pack) base analysis.

FILE 1: ${WINNER_TEMPLATES_PATH}
Extract:
(a) All content for Templates T1 through T5 (FITP-T1 through FITP-T5) — full entries including all sub-sections, verbatim
(b) The MERGE TARGET section for FITP Hospital — the full entry including all sub-sections

FILE 2: ${FAILURE_SIGS_PATH}
Extract:
(c) All SEED entries under "FITP Hospital — Wrong Arrival Types" — the full seed text including construction mistake, what listener holds, failure type, evidence

Return these as three separate fields:
- winner_templates: content from (a) — the full T1-T5 entries
- merge_targets: content from (b) — the full FITP Hospital merge target entry
- seeds: content from (c) — the full FITP Hospital seed entries

Preserve all formatting, headers, and line breaks exactly as in the source files.

TOOL CALL LIMIT: 10. You are reading 2 files — this is well within the limit.`
}

function writingPrompt(cluster, filteredBundle, ctx) {
  const isProvisional = cluster.singleton
  const provNote = isProvisional
    ? '\n\n⚠️ PROVISIONAL ENTRY: This is a singleton cluster (1 script). Label the entry PROVISIONAL in the name. The RELATED FAILURES cross-reference requirement is waived — write "PROVISIONAL — insufficient corpus for cross-reference" instead.'
    : ''
  const psPrimaryNote = cluster.name === 'PS_primary'
    ? '\n\n⚠️ PS-PRIMARY ROUTING: This cluster represents a PS failure, not a Q1 arc failure. Include "PS-PRIMARY — see 5B-4" in the BEAT PATTERN SIGNATURE. Q1 sections (CHARACTER STATE CHAIN, LISTENER STATE CHAIN, etc.) still apply — they document how the PS failure affects the Q1 entry state.'
    : ''
  const clusterEntry = buildClusterEntry(cluster)
  return `You are a failure signature writing agent for the TAB Beat Evaluator project.

YOUR TASK: Write ONE complete failure signature entry for the FITP cluster below.

This is the loser-side knowledge base for a pre-script beat evaluation tool. Writers submit beat plans; the tool scans for known failure patterns. Your entry must be precise enough that the tool can recognize this failure pattern in any new submission — not just in the scripts you analyze here.${provNote}${psPrimaryNote}

=== YOUR CLUSTER (write the failure signature for this cluster ONLY) ===
${clusterEntry}
=== END CLUSTER ===

EXACT HEADER LINE FOR YOUR ENTRY: ${stubHeader(cluster)}
Start your output with this exact header line, followed by a blank line, then the first section.

=== BEAT SOURCE DATA (verbatim from beat tables — use this as your primary evidence) ===
${filteredBundle}
=== END BEAT SOURCE DATA ===

=== REFERENCE: FITP WINNER TEMPLATES (use for ARC TYPE section — determine TEMPLATE-ADJACENT vs NOVEL ARC) ===
${ctx.winner_templates}
=== END WINNER TEMPLATES ===

=== REFERENCE: FITP HOSPITAL MERGE TARGET (use for WHY THIS STATE FAILS AT MERGE section) ===
${ctx.merge_targets}
=== END MERGE TARGET ===

=== REFERENCE: FITP HOSPITAL PROTO-SEEDS (expand if this cluster matches a seed) ===
${ctx.seeds}
=== END PROTO-SEEDS ===

Now write the complete failure signature using the format below. Meet ALL minimum sentence counts.

${FORMAT_SPEC}

${ACCURACY_RULES}`
}

function buildConsolidatePrompt(clusterSignatureMap) {
  const entryCount = Object.keys(clusterSignatureMap).length
  const replacementList = Object.entries(clusterSignatureMap).map(([name, content], i) => {
    const cluster = FITP_CLUSTERS.find(c => c.name === name)
    const header = stubHeader(cluster)
    const placeholder = stubPlaceholder(cluster)
    return `--- REPLACEMENT ${i + 1}: ${name} ---
FIND EXACTLY (2 lines):
${header}
${placeholder}

REPLACE WITH (full entry starting from the header):
${content}`
  }).join('\n\n')

  return `You are a file-writing agent for the TAB Beat Evaluator project.

YOUR TASK: Insert ${entryCount} FITP failure signature entries into failure_signatures.md by replacing placeholder stubs.

FILE: ${FAILURE_SIGS_PATH}

INSTRUCTIONS:
1. Read the current failure_signatures.md
2. For each of the ${entryCount} replacements below: find the exact 2-line stub (header + placeholder) and replace it with the full entry content
3. The FULL ENTRY already includes the header line — replace BOTH the stub header AND placeholder lines together
4. Preserve all other content exactly (ROF entries, TOC, Seeds section, all separators and spacing)
5. After all replacements, write the updated file

IMPORTANT:
- Do NOT change any ROF entries
- Do NOT change the TOC section
- Do NOT change the Seeds section
- Add a blank line between the header line and the first section of each entry
- Preserve the --- separators between entries

${replacementList}

TOOL CALL LIMIT: 10. Read file (1 call) + write file (1 call) = 2 calls.`
}

function reviewPrompt() {
  return `You are a depth reviewer for the TAB Beat Evaluator project.

YOUR TASK: Read failure_signatures.md and check ONLY the FITP failure signature entries against the depth checklist. Skip all ROF entries.

READ: ${FAILURE_SIGS_PATH}

Focus on entries under "## FITP FAILURE SIGNATURES" only.

For each FITP entry, check every section against these criteria:

| Section | PASS criteria | THIN criteria |
|---|---|---|
| BEAT PATTERN SIGNATURE | Beat type sequence, abstract (not script-specific), 2+ sentences | Script-specific only, or fewer than 2 sentences |
| BASE SCOPE | Scope stated, 1-2 sentences | Missing |
| SEVERITY RANGE | Actual script CPIs cited, 2 sentences | Placeholder, generic range, or missing |
| FIX SCOPE | One of three buckets (Beat-level / Arc-level / Concept-level) + rationale sentence. Derivable from CHARACTER STATE CHAIN + LISTENER STATE CHAIN | Bucket label only with no rationale, or MISSING |
| WHAT THIS FAILURE IS | Psychological mechanism, 3+ sentences | Label only, or 1-2 sentences |
| PS CONTRIBUTION | Sourced from actual PS data, 2+ sentences | Generic, unreferenced, or missing |
| EARLY WARNING SIGNAL | Specific beat types, 4+ sentences | Abstract, or fewer than 3 sentences |
| WHERE IT BREAKS — Character | 3+ sentences, unrecoverable path explained | Just "character feels X" with no mechanism |
| WHERE IT BREAKS — Listener | 4+ sentences, unrecoverable path explained | Just "listener feels X" with no mechanism |
| CHARACTER STATE CHAIN | All 4 sub-parts present, each 2+ sentences | Any sub-part missing or under 2 sentences |
| LISTENER STATE CHAIN | All 4 sub-parts present, each 2+ sentences | Any sub-part missing or under 2 sentences |
| RECOVERY WINDOW | States recoverable or terminal, 2+ sentences | Missing or vague |
| WHY THIS STATE FAILS AT MERGE | Character + listener + named FITP Hospital merge point, 4+ sentences | Generic or fewer than 3 sentences |
| HOW TOOL EXPLAINS | Plain language, 2-3 sentences, no jargon | Jargon, or restates mechanism |
| SCRIPTS + EVIDENCE | Pattern manifestation shown (not just cited), 3+ sentences per script | Citations only or single script with insufficient detail |
| STRUCTURAL FIX | Specific reorder/prune OR named new beat type | "Fix the arc" generics |
| RELATED FAILURES | 1+ cross-reference OR "PROVISIONAL" note for singletons | Missing for non-provisional entries |
| CPI values | No placeholder CPIs, actual values cited | Any [CPI: N/A] placeholder |

Return structured results for every FITP entry. For each THIN section, describe the specific issue.

TOOL CALL LIMIT: 10.`
}

function fixPrompt(signatureName, section, issue) {
  return `You are a targeted fix agent for the TAB Beat Evaluator project.

YOUR TASK: Fix ONE specific section of ONE FITP failure signature entry in failure_signatures.md.

Target entry: "${signatureName}"
Target section: ${section}
Issue identified by reviewer: ${issue}
Base: FITP

FILE TO READ AND EDIT: ${FAILURE_SIGS_PATH}

STEPS:
1. Read failure_signatures.md
2. Find the entry "${signatureName}"
3. Find the section "${section}" within that entry
4. Rewrite ONLY that section to meet the depth requirement listed below
5. Source all character-action claims from the beat data already in the entry's SCRIPTS + EVIDENCE section
6. Do NOT change any other section
7. Edit failure_signatures.md with the fix

DEPTH REQUIREMENT FOR ${section.toUpperCase()}:
${section === 'BEAT PATTERN SIGNATURE' ? '2-3 sentences: abstract beat type sequence (not script-specific). The tool will scan for this pattern in writer submissions.' : ''}
${section === 'BASE SCOPE' ? '1-2 sentences: state whether FITP only or base-invariant.' : ''}
${section === 'SEVERITY RANGE' ? '2 sentences: cite actual script CPIs from SCRIPTS + EVIDENCE section. No placeholder ranges.' : ''}
${section === 'FIX SCOPE' ? 'One sentence with bucket label (Beat-level / Arc-level / Concept-level) + one rationale sentence. Derive from CHARACTER STATE CHAIN and LISTENER STATE CHAIN: both channels failing throughout all boundaries → concept-level; both failing from a specific multi-beat section → arc-level; one channel or localized single beat → beat-level.' : ''}
${section === 'WHAT THIS FAILURE IS' ? '3-4 sentences: psychological mechanism. Why does this beat sequence produce this state damage? What was the writer trying to achieve and why did it fail?' : ''}
${section === 'PS CONTRIBUTION' ? '2-3 sentences: sourced from PS exit state data in the entry. Not generic.' : ''}
${section === 'EARLY WARNING SIGNAL' ? '4-5 sentences: specific beat types in beats 1-3. Concrete enough for the tool to detect early.' : ''}
${section.includes('Character state impact') ? '3-4 sentences: character state before the break; what the beat does to her internal state; why she cannot un-feel it; why subsequent beats cannot restore trajectory.' : ''}
${section.includes('Listener state impact') ? '4-5 sentences: listener state before the break; what this beat does; WHY the arc cannot recover; the specific mechanism of state damage.' : ''}
${section.includes('CHARACTER STATE CHAIN') ? 'All 4 sub-parts (Before break / At the break / Compounding / At merge), each 2-3 sentences minimum.' : ''}
${section.includes('LISTENER STATE CHAIN') ? 'All 4 sub-parts (Before break / At the break / Compounding / At merge), each 2-3 sentences minimum.' : ''}
${section === 'RECOVERY WINDOW' ? '2-3 sentences: states whether recoverable (with specific beat type + stage boundary) or terminal (with explanation).' : ''}
${section === 'WHY THIS STATE FAILS AT MERGE' ? '4-5 sentences: both character AND listener arrival states connected to the FITP Hospital merge point. What base moment requires vs what they actually hold.' : ''}
${section === 'HOW THE TOOL EXPLAINS THIS TO THE WRITER' ? '2-3 sentences: plain language, no jargon, specific enough that a writer knows exactly which beat broke their arc.' : ''}
${section === 'SCRIPTS + EVIDENCE' ? 'Each script must show HOW the abstract pattern manifested — not just citation. 3-4 sentences per script with verbatim beat quotes.' : ''}
${section === 'STRUCTURAL FIX' ? 'Specific reorder/prune that restores trajectory, OR explanation of what new beat type is required and what function it serves. Not "fix the arc."' : ''}
${section === 'RELATED FAILURES' ? '1+ cross-reference naming which other failure signature this resembles and which is root cause vs downstream effect. For PROVISIONAL entries: write "PROVISIONAL — insufficient corpus for cross-reference."' : ''}

${ACCURACY_RULES}

TOOL CALL LIMIT: 10. Read the file, make the edit — that is 2 tool calls.`
}

// === MAIN WORKFLOW ===

phase('Data prep')
log('Launching 4 parallel agents: 3 FITP batch reads + 1 FITP context extraction')

const fitpBatches = chunk(FITP_LOSERS, 8)  // 3 batches: [8, 8, 7]
log(`FITP batches: ${fitpBatches.length} (sizes: ${fitpBatches.map(b => b.length).join(', ')})`)

const prepAgents = [
  ...fitpBatches.map((scripts, i) => () =>
    agent(batchPrompt(scripts), {label: `batch:fitp:${i + 1}`, phase: 'Data prep', effort: 'low'})
  ),
  () => agent(fitpContextPrompt(), {label: 'context:fitp', schema: CONTEXT_SCHEMA, phase: 'Data prep', effort: 'low'}),
]

const prepResults = await parallel(prepAgents)

const fitpBatchResults = prepResults.slice(0, fitpBatches.length).filter(Boolean)
const fitpCtx = prepResults[fitpBatches.length]

if (!fitpCtx) {
  log('ERROR: Context agent failed. Cannot proceed without FITP context data.')
  return {error: 'Context agent failed', fitpBatchResults}
}

const fitpBundle = fitpBatchResults.join('\n\n')
log(`FITP bundle assembled: ${fitpBundle.length} chars from ${fitpBatchResults.length}/${fitpBatches.length} batches`)
log(`FITP context: winner_templates=${fitpCtx.winner_templates.length} chars, merge_targets=${fitpCtx.merge_targets.length} chars, seeds=${fitpCtx.seeds.length} chars`)

// === WRITING AGENTS (15 in parallel — one per confirmed FITP cluster) ===
phase('Write')
log(`Launching ${FITP_CLUSTERS.length} writing agents in parallel — one per FITP cluster`)
log('Singletons: ' + FITP_CLUSTERS.filter(c => c.singleton).map(c => c.name).join(', '))
log('Multi-script: ' + FITP_CLUSTERS.filter(c => !c.singleton).map(c => c.name).join(', '))

const signatures = await parallel(
  FITP_CLUSTERS.map(cluster => () => {
    const filteredBundle = extractScriptEntries(fitpBundle, cluster.scripts)
    return agent(
      writingPrompt(cluster, filteredBundle, fitpCtx),
      {label: `write:${cluster.name.slice(0, 30)}`, phase: 'Write'}
    )
  })
)

const writtenSignatures = signatures.filter(Boolean)
log(`${writtenSignatures.length}/${FITP_CLUSTERS.length} signatures written`)

// Build map: cluster_name → written content
const clusterSignatureMap = {}
FITP_CLUSTERS.forEach((cluster, i) => {
  if (signatures[i]) {
    clusterSignatureMap[cluster.name] = signatures[i]
  } else {
    log(`WARNING: No signature produced for cluster: ${cluster.name}`)
  }
})

// === CONSOLIDATION ===
phase('Consolidate')
log(`Consolidating ${Object.keys(clusterSignatureMap).length} entries into failure_signatures.md`)

const consolidationResult = await agent(
  buildConsolidatePrompt(clusterSignatureMap),
  {label: 'consolidate-write', phase: 'Consolidate'}
)
log('Consolidation: ' + (consolidationResult || '[no result]').slice(0, 150))

// === REVIEW ===
phase('Review')
log('Launching depth reviewer — checking FITP entries only')

const review = await agent(reviewPrompt(), {label: 'reviewer', schema: REVIEW_SCHEMA, phase: 'Review'})

if (!review) {
  log('ERROR: Reviewer agent failed')
  return {error: 'Review failed', signaturesWritten: writtenSignatures.length}
}

log(`Review complete: ${review.overall_summary}`)
const thinEntries = review.entries.filter(e => e.overall === 'THIN')
log(`THIN entries: ${thinEntries.length} | PASS entries: ${review.entries.length - thinEntries.length}`)

// === TARGETED FIX AGENTS ===
phase('Fix')
const thinSections = thinEntries.flatMap(e =>
  e.thin_sections.map(s => ({signatureName: e.signature_name, section: s.section, issue: s.issue}))
)

if (thinSections.length === 0) {
  log('No THIN sections — all FITP entries passed depth review')
} else {
  log(`Launching ${thinSections.length} targeted fix agent(s)`)
  await parallel(
    thinSections.map(ts => () => agent(
      fixPrompt(ts.signatureName, ts.section, ts.issue),
      {label: `fix:${ts.signatureName.slice(0, 20)}:${ts.section.slice(0, 15)}`, phase: 'Fix'}
    ))
  )
  log('Fix agents complete')
}

return {
  totalSignatures: writtenSignatures.length,
  singletons: FITP_CLUSTERS.filter(c => c.singleton).length,
  review: {
    total: review.entries.length,
    pass: review.entries.filter(e => e.overall === 'PASS').length,
    thin: thinEntries.length,
    thinFixed: thinSections.length,
  },
  summary: review.overall_summary,
}
