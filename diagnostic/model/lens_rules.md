# TAB Diagnostic Tool — 10-Lens Operationalization Rules

**Status:** Locked 2026-07-15. Use this as the definitive reference for tool development
and for all future script coding. Do not modify without updating CHANGELOG.md.

**Lenses active:** L1, L2, L3, L4, L5, L6, L7, L9, L10, L11
**Lenses removed from tool:** L8 (Character Economy), L12 (Time & Fatigue)

**Read order (mandatory):** Text first → form all lens findings → then pull metrics.
Never look at metrics before writing a lens finding.

---

## LENS 1 — PS Science
**Metric:** ThruPlay% (target ≥ 0.20)
**What it measures:** Does the hook earn viewership past the first few seconds?

### Sub-lenses and flags:

**L1-A — Promise specificity**
Does the PS name the exact stake? Winning PSes are hyper-specific ("I'll die if they
find out what I'm hiding"). Losing PSes describe the situation from outside without
naming what to fear.
- FLAG: Vague or generic promise → *"No specific emotional hook — rewrite to name one
  exact stake: who is at risk, what specifically happens if they fail, what the viewer
  should fear."*
- RESOLUTION: Rewrite the opening clause of the PS to name one exact stake. The PS
  should be legible to a viewer who has never heard of TAB.

**L1-B — POV anchor in PS**
Is the PS anchored in Talia's subjective experience (what she feels, fears, discovers),
or written from outside her (describing the situation)?
- FLAG: PS describes Talia's situation from an external perspective → *"PS is a scene
  description, not an emotional hook — viewer has nothing to inhabit."*
- RESOLUTION: Replace third-person scene description with first-person fear or
  second-person stakes. The viewer should feel what she feels, not watch what she does.

**L1-C — Irony direction baked into PS**
Does the PS create dread (viewer sees danger Talia hasn't fully processed) or comfort
(Damon's power/mystery is the dominant feeling)?
- FLAG (fitp/rof base only): PS leads with Damon's allure or mystery → *"Comfort irony
  built into the hook before the script starts — converts the emotional register at the
  first moment of contact."*
- RESOLUTION: Flip the anchor. Identify what Talia is afraid of or doesn't yet know.
  Rewrite the PS around that gap, not around Damon's qualities.
- NOTE: This flag does NOT apply to extended_rof base, where comfort framing can win.

**L1-D — Promise-body alignment**
Does the PS promise something specific to this Q1 (the variable part), not to the base
(which is constant across all scripts on that base)?
- FLAG: PS promises base content → *"Undifferentiated hook — every script on this base
  makes this same implicit promise. Identify what is unique to this Q1 and rewrite
  the PS around that."*
- FLAG: PS promises something the body never delivers → *"Broken contract — viewer is
  set up for a beat that does not exist in the script."*
- RESOLUTION (broken contract): Option A — rewrite PS to promise something the body
  DOES deliver. Option B — add the promised beat to the body at the logical moment
  it should appear.

**L1-E — PS parsimony**
Is the PS making one emotional bet, or explaining context and compound-promising?
- FLAG: PS over-explains (multiple clauses, compound promises, contextual backstory)
  → *"Explains the situation instead of making a bet — cut to one sentence making one
  emotional bet. Remove everything that explains context rather than stakes."*
- RESOLUTION: Cut to one sentence. One stake. One emotional register. Everything else
  is exposition and belongs in the body.

**L1-F — Viewer entry point**
Can a cold viewer (who has never heard of TAB) understand the stakes from the PS alone?
- FLAG: PS references Talia by name without establishing who she is → *"Non-discoverable
  hook — cold viewer has no reference point. Rewrite the opening to establish the
  situation before naming the character, or replace the name with the emotion or danger."*
- RESOLUTION: Rewrite so the first clause establishes the situation. The character
  name can appear, but the stakes must be readable without prior knowledge.

### Metric cross-reference:
After all L1 flags are written, pull ThruPlay%. State whether it confirms or contradicts
the textual finding. A ThruPlay < 0.20 with a clean textual read is a mismatch — flag it.

### Resolution principle (L1 overall):
- If the current PS is structurally fixable (wrong POV, over-long, needs sharpening)
  → apply targeted rewrites per the specific flag above.
- If the PS promise itself is wrong (comfort irony built in, wrong premise, script cannot
  deliver it) → write an alternate PS grounded in what the script ACTUALLY delivers,
  using the strongest PS architecture from winning scripts in the same Q1 family
  (drawn from `model/ps_gallery.md`) as the template.

---

## LENS 2 — Q1 Architecture
**Metric:** 25/TP (target ≥ 0.20; per CLAUDE.md pre-registered lens→metric mapping — this overrides any prior CTRxCTI assignment to this lens)
**What it measures:** Is this Q1 built on an architecture that has produced winners?
Primary evaluation is text-against-L11-learnings. 25/TP is the metric cross-reference signal.

### Sub-lenses and flags:

**L2-A — Conflict immediacy**
Does the Q1 open with Talia in an active conflict, or with scene-setting/backstory?
- FLAG: Q1 opens with location/weather/backstory before conflict → *"Late conflict onset —
  emotional stake arrives after viewer attention is already lost."*
- RESOLUTION: Move the highest-stakes conflict beat to the Q1's opening line or opening
  exchange. Cut or compress anything before it.

**L2-B — Threat specificity and named stakes**
Is the threat specific and named (pack hierarchy survival, job at the packhouse, a specific
antagonist's action), or vague atmospheric mistreatment?
- FLAG: Threat is vague or atmospheric → *"Unnamed stakes — viewer has no specific thing
  to fear. Name what Talia stands to lose and who is threatening it."*
- RESOLUTION: Identify the most specific, highest-stakes version of the threat and make
  it explicit in the Q1.

**L2-C — Vulnerability endpoint**
Does Q1 end at Talia's point of maximum vulnerability, so the base's promise of Damon
arrives at exactly the right moment?
- FLAG: Q1 ends with Talia in partial resolution or stability → *"Wrong endpoint — base
  promise of Damon arrives when viewer is not maximally primed to receive it."*
- RESOLUTION: Identify the moment of maximum vulnerability in the Q1 and restructure
  the Q1 to end there.

**L2-D — Question carry-forward**
Does Q1 leave at least one question that the base will answer, and at least one that
will outlast the base?
- FLAG: Q1 resolves its own central question cleanly → *"Dead-end Q1 — base receives
  nothing to develop."*
- RESOLUTION: Identify what question remains open at Q1-end. If none exists, convert
  the Q1's ending beat from a resolution to an escalation.

**L2-E — Talia agency within suffering**
Does Talia attempt something (even if it fails) within the Q1?
- FLAG: Talia purely reactive throughout Q1 → *"No agency — suffering without tension.
  Add one attempt by Talia that fails — creates the gap between what she tries and
  what happens, which is where the dread lives."*
- RESOLUTION: Add one agency beat — a decision, a plan, a pushback — that fails but
  shows she is trying.

**L2-F — Q1-to-total word count proportion**
What percentage of the script's total word count is Q1?
- FLAG: Q1 > 40% of total word count → *"Over-long Q1 — insufficient room for the base
  to develop emotional beat sequencing and question architecture."*
- FLAG: Q1 < 10% of total word count → *"Q1 too thin — insufficient premise for the
  merge to be meaningful."*
- Optimal range: 15–30% of total word count
- RESOLUTION: If over-long, identify Q1 sections that can be compressed without losing
  the central premise. If too thin, identify where Q1 needs more development before
  the merge anchor.

### Metric cross-reference:
Pull **25/TP** after all L2 flags are written. State whether 25/TP ≥ 0.20 (PASS) or < 0.20 (FAIL).
A 25/TP FAIL with a clean textual Q1 read is a mismatch — flag it plainly.
CTRxCTI is NOT the L2 metric (it belongs to L3 and L4). Do not apply CTRxCTI here.

---

## LENS 3 — Q1 × Base Compatibility
**Metric:** CTRxCTI (clean-regime condition: only reliable when V_Q1 PASS AND V_Comp PASS)
**What it measures:** Does the Q1 hand off correctly to the base?
Evaluated in the same pass as Lens 2. Both grounded in Lens 11 learnings.

### Sub-lenses and flags:

**L3-A — Character knowledge state at merge**
Does Talia's knowledge state at Q1-end match what the base assumes she knows?
- FLAG: Q1 reveals mate bond or Damon's identity before the base's reveal beats →
  *"Knowledge state violation — base assumes Talia does not know yet; Q1 already told
  her. Remove or convert the Q1 revelation into a near-miss, hint, or misread."*
- RESOLUTION: Identify the information revealed early. Convert to a deflected hint that
  preserves the base's reveal intact.

**L3-B — Physical position at merge**
Is Talia in a location/situation at Q1-end that the base's opening can naturally pick up?
- FLAG: Q1 leaves Talia somewhere the base's standard opening cannot reach →
  *"Position break at merge — [specify where Q1 leaves Talia and what the base expects]."*
- RESOLUTION: Rewrite Q1's final scene to end at a position the base's opening is
  designed to receive.

**L3-C — Emotional continuity at merge**
Does Q1-end emotional state flow into base-start emotional state?
- FLAG: Q1 ends with resolved tension, base opens with fresh threat →
  *"Emotional continuity break — Q1 resolves [X], base opens with Talia in [Y state].
  Either sustain the Q1 threat through the merge, or add a transitional beat."*
- RESOLUTION: Add a transitional line at Q1-end that re-establishes the stakes before
  the base opens.

**L3-D — Information compatibility**
Has Q1 introduced any information that contradicts a base rule?
- FLAG: Q1 introduces a fact the base contradicts → *"Merge integrity failure:
  [specify the contradiction]. Remove or reframe the contradicting information in Q1."*
- RESOLUTION: Identify and remove the contradicting information, or reframe it so the
  base's internal logic holds.

---

## LENS 4 — PS × Q1 × Cliffhanger Chain
**Metric:** CTRxCTI (clean-regime condition)
**What it measures:** Is the full chain coherent and escalating?
Diagnose WHERE in the chain the break occurs — the fix follows the break point.

### Mandatory:
Quote the final 2 lines of the script verbatim before classifying cliffhanger type.
Classify only after the quote is in front of you.

### Cliffhanger taxonomy (permanent, do not modify):
- **Tension-injection (winning on fitp/rof):** New information or danger at/past the peak.
  Sub-types: war-freeze ("WHERE IS MY MATE?!" + freeze), revelation-interrupted (envelope
  tossed, letter revealed but unopened), recognition-freeze ("It's you!"), threat-injection
  (new antagonist or danger introduced at peak).
- **Soft canonical hand-extend (losing on fitp/rof):** Damon extends his hand or makes an
  offer; Talia has not yet said yes. The ROF base's natural resting point. Ends here or
  within ~50 words of here with no new information added.
- **Soft anticipation (losing on fitp/rof):** Implied tension, emotional charge, but no new
  information or danger injected. Feels tense on surface read but no new stake is added.
- **BASE CONDITION:** soft_handextend is the NORMAL WINNING ending on extended_rof.
  Always check base_id before classifying. Never apply this as a losing flag on extended_rof.

### Sub-lenses and flags:

**L4-A — Chain coherence**
Does each step in the chain develop the SAME central tension/question?
- FLAG: PS promises something Q1 never develops → *"Chain fragmentation at PS-Q1 boundary."*
- FLAG: Cliffhanger escalates a different question than Q1 established → *"Chain
  fragmentation at body-cliffhanger boundary."*
- RESOLUTION: Identify where the chains diverge. Rewrite the diverging section to
  develop the same central question the rest of the chain is building.

**L4-B — Cliffhanger type** (see taxonomy above)
- FLAG (fitp/rof): soft_handextend → *"Losing cliffhanger: script ends at base resting
  point with no new information injected. [Quote final 2 lines]"*
- FLAG (fitp/rof): soft_anticipation → *"Weak cliffhanger: implied tension but no new
  information. [Quote final 2 lines]"*
- RESOLUTION: Rewrite cliffhanger to inject new information or danger past the peak.
  Replace the hand-extend resting point with a revelation, freeze, or recognition beat.
  The specific type should be connected to the Q1's central question (see L4-C).

**L4-C — Cliffhanger-Q1 relevance**
Does the cliffhanger directly escalate the Q1's central question?
- FLAG: Cliffhanger escalates a base-level question with no connection to what Q1 built →
  *"Tension-injection not connected to Q1 promise — chain is technically intact but
  emotionally disconnected."*
- RESOLUTION: Rewrite the cliffhanger to escalate what the Q1 specifically set up,
  so the ending feels like the payoff to the opening.

### Break-point resolution logic:

| Break location | Diagnosis | Resolution |
|---|---|---|
| PS → Q1 | PS promises something Q1 never develops | Rewrite PS to match Q1, OR rewrite Q1 to develop what PS promises |
| Q1 → Base | Q1 architecture incompatible with this base | If Q1 type has worked on another base → recommend base switch. If Q1 fails on all tested bases → TERMINAL: Q1 concept not viable |
| Body → Cliffhanger | Chain intact but cliffhanger does not escalate | Rewrite cliffhanger to inject new information connected to the Q1's central question |

---

## LENS 5 — Question Architecture
**Metric:** Comp_Imp (target ≥ 0.90× benchmark) AND CTRxCTI (clean-regime)
**What it measures:** Is the full question chain intact from PS through to the cliffhanger?
Goal: at the cliffhanger, core question open and escalated, ≥2 secondary questions live.

### Sub-lenses and flags:

**L5-A — Core question identification and timing**
What is the core question? When is it planted? Is it still open and escalated at cliffhanger?
- FLAG: Core question not identifiable from PS and Q1 → *"No clear core question — viewer
  has nothing to track through the script."*
- FLAG: Core question answered before ~80% mark → *"Core question resolved pre-cliffhanger
  — no urgency to continue."*
- RESOLUTION (premature resolution): Find the exact beat that closes the question. Do NOT
  add complications after it — convert that beat itself into a near-miss, deflection, or
  escalation. Example: mate reveal in Q1 → replace with near-recognition interrupted or
  misread, deferring actual reveal to the cliffhanger.

**L5-B — Secondary question count and distribution**
How many secondary questions are planted, where, and are they open at the cliffhanger?
- FLAG: Zero secondary questions → *"Single-thread script — stalls the moment core
  question hits any delay."*
- FLAG: Secondary question planted then dropped without resolution or callback →
  *"Dead thread — planted at [location], dropped at [location]. Add a callback beat
  to keep it live."*
- RESOLUTION (dead thread): Find where the thread was last active. Add one callback
  beat at that location — one line in an existing scene. Do not build a new scene.

**L5-C — Question drought in second half**
Is there a stretch > ~2,000 words in the second half with no open question driving the reader?
- FLAG: Sustained question drought past 50% mark → *"Question desert at [location] —
  no open question driving the reader for [N] words. Completion risk."*
- RESOLUTION: Identify the question with the most narrative momentum at the drought's
  start. Plant a complication or new information beat at the drought's midpoint that
  reactivates it. Draw the specific beat type from what winning scripts in this Q1 family
  have used (see `model/q1_architecture_map.md`).

**L5-D — Cliffhanger question direction**
Does the cliffhanger escalate or answer the core question?
- FLAG: Cliffhanger answers the core question → *"Cliffhanger closes the loop — no
  reason to continue to Episode 1."*
- RESOLUTION: Convert the answer beat into an escalation. If the cliffhanger currently
  reveals and resolves (mate bond revealed AND accepted), rewrite so the revelation
  happens but acceptance is withheld, interrupted, or threatened by new information.
  Cross-reference with L4 resolution — same fix from two diagnostic angles.

---

## LENS 6 — POV & Narration Mechanics
**Metric:** CTRxCTI AND Carry_3s_TP (target ≥ 0.40)
**What it measures:** Is the POV anchor consistent? Is the irony direction creating dread?

### Base condition:
Damon-dominant POV + comfort irony can win on extended_rof. On fitp/rof, these are
losing patterns. Always check base_id before applying any POV or irony flags.

### Sub-lenses and flags:

**L6-A — Dominant POV anchor**
Is Talia-suffering dominant at ≥60% of the body?
- FLAG (**fitp base only**, with confidence): Damon-dominant POV → *"Dominant Damon POV on
  a tension-dependent base — losing pattern. Rewrite scenes from Damon's perspective to show
  only what Talia observes of his external behavior."*
- FLAG (**rof base — lower confidence, evidence mixed as of 2026-07-23**): Do NOT flag
  damon_dominant as a definitive loser on rof. Broken Necklace synthesis shows ALL 3 A0 rof
  winners (RCPI2488, RCPI2675, RCPI3256) are coded `damon_dominant`. If surfacing a note,
  label it: *"Damon-dominant POV on rof — signal is mixed. Check family-specific discriminants
  instead of relying on L6-A alone."*
- **extended_rof: no flag.** Damon-dominant POV is expected and wins here.
- RESOLUTION (fitp only): Identify every scene written from Damon's perspective. Rewrite to
  Talia's perception of Damon's behavior. The reader sees Damon only through what Talia observes.

**L6-B — Damon's sympathetic interiority timing**
Does Damon get internal perspective (thoughts, feelings, conflict) before Talia has any
reason to trust him?
- FLAG: Damon's internal conflict or warmth shown in first half → *"Comfort irony
  introduced early — reader knows he is safe before Talia does; dread collapses.
  Remove Damon's internal perspective from this section or defer to final third."*
- RESOLUTION: Find the passage. Remove entirely or defer to final third. Replace with
  external action only — Damon can be powerful and mysterious but never legible to the
  reader before he is to Talia.

**L6-C — Irony direction**
Is the dominant irony dread or comfort?
- FLAG (fitp/rof): Comfort irony dominant → *"Comfort irony in tension-dependent base —
  reader knows rescue is coming, weakening conversion. Identify what information creates
  comfort and reframe to create tension instead."*
- RESOLUTION: Identify what the reader knows that creates reassurance. Either remove
  that information or reframe so it creates dread (reader knows things are WORSE than
  Talia realizes, not better).

**L6-D — Tonal register stability**
Does the narration maintain urgency even in reflective or quiet moments?
- FLAG: Narration shifts to contemplative tone mid-dangerous-scene → *"Tonal mismatch
  at [location] — urgency disappears from the prose while the scene is still threatening."*
- RESOLUTION: Rewrite the narration at the flagged location to match the scene's danger
  level. If the scene is dangerous, sentence rhythm should be short, syntax urgent.
  Contemplative prose only in structurally calm moments.

**L6-E — Internal state over-explanation**
Does the script tell the reader how Talia feels rather than letting action/dialogue carry it?
- FLAG: Extended internal monologue labeling Talia's emotions → *"Over-explained interiority
  at [location] — reader is instructed rather than immersed."*
- RESOLUTION: Replace the emotion-labeling sentence with one concrete physical action or
  dialogue beat expressing the same state. The reader infers the emotion from behavior.

**L6-F — Passive Talia**
Does Talia attempt anything, or is she purely reactive throughout?
- FLAG: Talia has no active attempt, decision, or plan across any major scene →
  *"Passive protagonist — suffering without tension. Add one agency beat per scene where
  Talia is purely reactive."*
- RESOLUTION: Add one failed attempt in each major reactive scene. The attempt must fail
  or be thwarted — this is about creating the gap between what she tries and what happens,
  not about giving her power.

**L6-G — Secondary character POV intrusion**
Does any scene shift to a secondary character's internal perspective?
- FLAG: Scene written from Marcy's, a beta's, or any non-Talia internal perspective →
  *"POV anchor broken at [location] — convert to Talia's perception of that character's
  external behavior."*
- RESOLUTION: Rewrite: remove secondary character interiority; show only what Talia
  can observe, infer, or experience.

**L6-H — Narration person stability**
Does the narration person stay consistent throughout (all 1st person or all 3rd person)?
- FLAG: Switch from 1st to 3rd or vice versa without a scene break →
  *"POV instability at [location] — stabilise to dominant person."*
- RESOLUTION: Identify the switch point. Rewrite to the dominant narration person.
  Mid-scene switches are never acceptable.

**L6-I — Narration-to-dialogue ratio**
Is the script narration-heavy (winning pattern) or dialogue-heavy (losing pattern)?
Winning scripts use narration as the primary vehicle for suffering, dread, and interiority.
Dialogue appears at peak emotional moments but does not carry the bulk of the script.
- FLAG: Dialogue-heavy throughout, especially in Q1 → *"Dialogue-dominant script —
  character explanations are carrying the narrative instead of narration. Kills dread
  and slows emotional escalation."*
- FLAG: Dialogue used to explain world/backstory rather than to advance conflict →
  *"Expository dialogue at [location] — replace with narration-driven suffering or
  conflict action."*
- RESOLUTION: Identify the dialogue-heavy sections. For expository dialogue, convert
  to narration that shows the same information through Talia's experience. For
  conflict exchanges, keep dialogue but add narration beats between lines to maintain
  the dread register.

---

## LENS 7 — Emotional Beat Sequencing
**Metric:** Comp_Imp (target ≥ 0.90× benchmark)
**What it measures:** Is the suffering → micro-payoff → escalation structure calibrated
to carry viewers to the end?

### Sub-lenses and flags:

**L7-A — Suffering immediacy**
Does suffering onset within the first 2 scenes / ~500 words?
- FLAG: Suffering onset after scene 3 → *"Late stakes establishment — the emotional hook
  does not land before the viewer can disengage."*
- RESOLUTION: Move the first suffering beat to the opening scene. Cut or compress
  backstory/scene-setting before it.

**L7-B — Suffering escalation type (critical lever)**
Does the suffering ESCALATE in type and stakes (small humiliation → larger threat →
existential danger), or does it REPEAT (same category of suffering cycling)?
- FLAG: Repetitive suffering — same type cycling without escalation → *"Emotional flatline
  at [location] — viewer has already processed this pain. Introduce a qualitatively
  different category of threat at [location]."*
- RESOLUTION: Map suffering beats chronologically. Identify where the type stops changing.
  At that point, introduce a new category of danger — not more of the same, but a
  different kind (social humiliation → physical threat, rejection → survival danger).

**L7-C — Damon's first appearance timing**
When does Damon first appear in the script?
- FLAG: Before 20% mark → *"Damon appears too early ([X]% mark) — mystique and promise
  have no room to build."*
- FLAG: After 40% mark → *"Damon appears too late ([X]% mark) — reader has no central
  relationship anchor for the first half."*
- Optimal zone: 20–35% of script length
- RESOLUTION: If too early, move Damon's entry later by extending Talia's solo arc.
  If too late, move earlier by compressing setup sections.

**L7-D — Micro-payoff distribution**
Is there any sustained stretch > ~3,000 words with no emotional relief?
- Types that work (from winning scripts): Talia's own competence (small win, a moment
  of wit), a power hint (something stirring in her wolf), warmth from a secondary
  character (unexpected kindness), a charged moment with Damon (even if painful or misread)
- FLAG: Sustained suffering with no payoff > 3,000 words → *"Extended suffering desert
  from [location] to [location] — completion risk."*
- RESOLUTION: Insert one payoff from the working types above at the desert's midpoint.
  Draw the specific type from what winning scripts in this Q1 family have used
  (see `model/q1_architecture_map.md`). The payoff must be small enough not to resolve
  anything but real enough to give the reader a moment of release.

**L7-E — Power hint timing**
When does the first hint of Talia's latent power appear?
- FLAG: Power hint before 60% mark → *"Premature power signal — converts anticipation
  into partial resolution too early."*
- FLAG: No power hint before the cliffhanger → *"No anticipation built — cliffhanger
  has no narrative ground to stand on."*
- Optimal zone: 60–85% of script length
- RESOLUTION: If too early, move to the final third. If absent, add a brief ambiguous
  signal (a flicker, a sensation, something Talia cannot explain) in the 65–80% zone.

**L7-F — Emotional peak placement**
Is the cliffhanger the highest emotional intensity point, or does the script peak in the
body and plateau before the end?
- FLAG: Intensity peaks in the middle and declines toward the cliffhanger → *"Emotional
  peak misplaced at [location] — cliffhanger is anti-climactic."*
- RESOLUTION: Identify the mid-script peak beat. Reduce its intensity slightly (deflect
  rather than fully deliver) and transfer the released energy to the cliffhanger, where
  the full version of that beat should land.

**L7-G — First Damon-Talia direct interaction quality**
What is the quality of the first direct interaction between Damon and Talia?
- **Winning pattern:** Charged/threatening (Damon exercises power over her in a way she
  cannot refuse) or coldly formal (no warmth, pure hierarchy). This preserves dread
  and mystery.
- **Losing patterns:** Too warm (Damon is kind immediately, Talia feels comfortable) or
  too distant (they do not actually interact directly, Damon is only observed from afar).
- FLAG: First interaction is warm, protective, or openly kind → *"Comfort irony injected
  at first interaction — Damon feels safe before the story has earned it. The dread
  framework collapses at [location]."*
- FLAG: No direct interaction in Q1 — Damon only observed → *"No direct contact in Q1 —
  the central relationship has no live tension to carry into the base."*
- RESOLUTION (warm first interaction): Rewrite the first interaction to be charged or
  cold. Damon can be intriguing but must not be reassuring. Any warmth he shows should
  be ambiguous — legible as threat as much as protection.
- RESOLUTION (no direct contact): Add one brief, charged direct exchange in the Q1 —
  even a single line of dialogue from Damon that establishes power differential without
  revealing warmth.

---

## LENS 9 — Opening Device
**Metric:** 3Sec (target ≥ 0.40)
**What it measures:** Does the first line/scene earn the viewer past the 3-second threshold?

### Sub-lenses and flags:

**L9-A — First line type**
Is the first line an active conflict statement, a subjective fear/shock, or a passive
observation/description?
- FLAG: First line is passive observation or scene description → *"Weak opening line:
  '[quote first line]' — rewrite to lead with conflict or stakes. The first line should
  make a viewer who sees only one sentence feel something is at risk."*
- RESOLUTION: Replace with the highest-stakes moment or most striking image in the
  script's first 300 words. Active conflict or subjective fear only.

**L9-B — Conflict arrival time**
How many words before the first conflict beat?
- FLAG: > 150 words of setup/scene-setting before conflict → *"Slow open — conflict
  arrives [X] words in, past the 3-second window."*
- RESOLUTION: Cut everything before the conflict's first beat. Move directly to the
  moment something goes wrong or is already wrong.

**L9-C — Information density in first 300 words**
How many characters and narrative threads are introduced in the first 300 words?
- FLAG: > 3 characters introduced AND > 2 threads active → *"Overloaded opening —
  [N] characters and [N] threads in first 300 words. Viewer has no single thing to follow."*
- RESOLUTION: Strip the opening to protagonist + conflict. Secondary characters can be
  named but should not have independent threads introduced in the first 300 words.

---

## LENS 10 — Winner vs. Loser PS
**Metric:** None (internal validity check + action)
**What it measures:** Is the right PS variant deployed? If not, fix it.

### Sub-lenses and flags:

**L10-A — Variant performance**
Has more than one PS variant been tested? Which has the highest ThruPlay%?
- FLAG: Better-performing variant exists but is not deployed → *"Wrong PS variant deployed:
  [winning variant] outperforms [deployed variant] on ThruPlay. Swap to the winning variant."*
- RESOLUTION: Swap to the winning variant. No rewrite needed.

**L10-B — All variants underperforming**
If all tested variants have ThruPlay < 0.20, or only one variant has been tested and it
is failing:
- FLAG: → *"PS family failure — no tested variant is working. The hook concept itself
  needs rethinking."*
- RESOLUTION: Tool writes a new PS using signal from Lenses 1, 4, and 6:
  - What specific stake to promise (from L1 findings)
  - What POV and irony direction to anchor in (from L6 findings)
  - What the chain's central tension requires (from L4 findings)
  - Template: draw from `model/ps_gallery.md` for the winning PS architecture in this Q1 family
  The new PS is not generic — it is built from what these three lenses say this specific
  script needs.

---

## LENS 11 — Q1 Architecture vs. Base Compatibility
**Metric:** CPI (vs. family cohort — era-adjusted, not a fixed dollar figure)
**What it measures:** Does this Q1 type belong on this base? Terminal verdict authority.
Also the empirical source for Lens 2 and Lens 3 criteria.

### Sub-lenses and flags:

**L11-A — Winner pattern match on this base**
Has this Q1 architecture type produced A0 winners on this base?
Compare: what the Q1 promises, how it structures Talia's vulnerability, character positions
at merge, what question it carries forward.
- FLAG: Q1 architecture does not match any winning pattern on this base →
  *"No winning precedent for this Q1 type on [base]. Escalate to L11-B."*
- RESOLUTION: None at L11-A alone — escalate to L11-B to check cross-base history.

**L11-B — Cross-base testing**
Has this Q1 architecture been tested on other bases, and with what results?
- FLAG (has worked elsewhere): → *"Base mismatch: this Q1 architecture type has won on
  [base X] but not on [current base]. Recommend switching ending architecture to match
  [base X] conventions."*
- FLAG (only tested on one base): → *"Insufficient data: Q1 architecture only tested on
  [current base]. Cannot determine if the Q1 concept fails on all bases or only this one.
  Needs testing on [other bases] before a terminal verdict can be given."*
- FLAG (has failed on multiple bases): → Escalate to L11-C.
- RESOLUTION (base mismatch): Identify the base where this Q1 type has won. Recommend
  rewriting the script's ending section to match that base's architecture (different
  cliffhanger type, different merge anchor). Full body can remain; only the tail changes.

**L11-C — Terminal diagnosis**
Q1 architecture has failed on every base where it has been tested AND has been tested
on at least 2 distinct bases with n ≥ 2 distinct Q1 concepts per base.
- FLAG: → *"TERMINAL: This Q1 architecture has not produced winners on any tested base.
  No merge fix, cliffhanger rewrite, or PS change will save it. The Q1 concept itself
  needs replacement."*
- RESOLUTION: This is a KILL verdict. The brief should state clearly that the Q1 premise
  itself is the problem and no surgical fix will reach CPI target. The full rewrite
  option is not viable — a new Q1 concept is required.
- NOTE: A terminal verdict from a single data point (n=1 on one base) is NOT valid.
  Minimum evidence: failed on 2+ distinct bases with 2+ distinct Q1 concepts each.

### Metric cross-reference:
Pull CPI after all L11 flags are written. Compare to the family cohort quartile
(from `model/q1_architecture_map.md`), not a fixed dollar benchmark. Era-adjust
if script is pre-2024 (older benchmarks may be stale).

### Cross-base comparison basis:
What to compare in winning vs. losing Q1 families on the same base:
- What the Q1 promises vs. what the base delivers — do they build the same central question?
- How much emotional leverage the Q1 carries into the merge — does Talia arrive at the
  base in a state of maximum need?
- Whether character positions at the merge enable the base's opening beats — or fight them.

---

## REMOVED LENSES

**Lens 8 — Character Economy:** Removed from tool. Data collected in wiki files remains
valid for historical analysis but generates no actionable diagnostic output. Character
count cannot be surgically reduced without a full structural rewrite, which is
out of scope for the diagnostic tool.

**Lens 12 — Time & Fatigue:** Removed from tool. Era fatigue is a production and
scheduling decision; no script-level text change addresses it.

---

## Backfill Protocol

For scripts already coded (coding_status = lens_complete_verified), the sub-lens codes
(L1-A, L1-B, etc.) are NOT retroactively added to existing wiki files. The information
is already in the wiki prose — unlabeled but present.

During family synthesis passes, extract from existing wiki prose:
- `suffering_type` → from L7 section of wiki
- `damon_appearance_timing` → from L7 section of wiki
- `q1_architecture_verdict` → from L11 section of wiki
- L2-F (Q1 proportion), L6-I (dialogue ratio), L7-G (first interaction quality) →
  from respective wiki sections, add as note under that lens

Future wiki files for new scripts should use sub-lens codes explicitly
(e.g., "L7-C: Damon appears at scene 4 (~28% mark)") so findings are structured
from the start.

See `model/backfill_tracker.md` for the per-script backfill status.
