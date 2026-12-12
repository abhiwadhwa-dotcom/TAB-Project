# Check of the fixes — `knowledge/12_system_prompt.md` against `borrowing/prompt_review.md`

Read in full: the review (21 findings), the corrected prompt, and knowledge files 01–11. Line numbers are the corrected prompt's unless a file is named.

**Tally: 16 fixed · 5 partly fixed · 0 not fixed. New problems: 2 must fix · 5 should fix.**

---

## Part 1 — The 21 findings

### 1. Fault "reach" that no fault carries — **fixed**
The sentence is gone. FIX SCOPE (lines 144–150) now derives scope from the two channels and from 2C only; no line asks for a reach from `09`.

### 2. No-shape openings: two fallbacks, no 2D route — **fixed**
- Line 100: "The rest of Step 2 then runs on what `10_shape_routing.md` ("When no shape matches") says every shape shares — the handover at scene 1, 2 or 3 meeting what that scene takes for granted, a turn of the opening's own before the handover, and nothing sold that episodes 6–20 do not give — with no stage-by-stage checks". The old "read these lines across the five shapes" line is gone.
- Line 170: "Where no shape matched, run the faults tagged *(this show)*, which recur across all five lists, and `05`'s 'Claims that broke the promos that lost their listeners'."
- Line 333: "Where no shape matched, write from the writer's beats, `01`'s list for the merge scene, and RCPI8818's manner."
(What the stage-based output fields still need for a no-shape opening is new problem M2.)

### 3. Handover at scene 2 or 3 — **fixed**
- Line 125: "The shapes' *Handover* stages describe a walk to the throne room, scene 1. Where the opening hands over at scene 2 or 3, run the Handover checks against `01`'s list for that scene and `11_writing_rules.md` habit 5 instead."
- `09` line 14 now reads "Every shape's example path hands over at base scene 1, the throne room; scenes 2 and 3 are also merge points", which agrees with `10` line 20 ("Every shape here hands over at base scene 1, 2 or 3").

### 4. Handover past scene 3 — **fixed**
- Line 127: "it has replaced more of the base than the one opening that kept its listeners on this show; say so and ask the writer before going further. Once they confirm, evaluate the handover against the last merge point the opening has passed through, and report the base scenes it has rewritten as a finding."
- Line 129: "**Mid-scene.** Where the base begins partway into a scene, name the scene, and treat everything the opening retells from that scene as the writer's own text."
- `10` line 94 corrected: "RCPI8442 and RCPI8645 handed over at scene 6, past every merge point; RCPI8858 and NCPI8698 midway through scene 3." `09` line 40 says the same.
(The mid-scene route leaves one gap — new problem S5.)

### 5. "Borrowed" presented as "has not run on this show" — **fixed**
- Line 182: "ran here and kept its listeners (Bride Auction — RCPI8818; it also ran in four promos that lost theirs); borrowed, and run here only in promos that lost their listeners on what they sold (The stolen throne, Two threads closing); borrowed and not run here (The price already taken, The Retrieval); or no shape."
- Line 227 (HEADER Evidence) and line 205 (Step 3 Shape) use the same four states. "and has not run on this show" no longer appears.

### 6. The "true to the show" gate fails RCPI8818 on the orphanage — **partly fixed**
- Prompt, line 160: "A fact the show tells otherwise is reported as a correction for the writer to make (RCPI8818 carries one such line, an orphanage, and kept its listeners); it does not decide the reading. Only promises do." Line 162 lists contradicted facts as corrections.
- `05` lines 76–79 now agree: "The last two are facts stated in passing … a contradicted fact is a correction for the writer, not on its own what loses the listener".
- **Still wrong:** the review asked that `05` and `09` agree on where the pyre belongs. `05` now calls the pyre a fact (a correction). `09`'s Stolen throne still lists it as a fault with the strongest label: line 479, "**His mother on a pyre.** *(this show)* … *(On this show: consistent with what lost listeners after download.)*" Under Rule 1 and Rule 4 (lines 188, 194), a Stolen throne opening that mentions the pyre gets a top-ranked fault for something the prompt's own 2C (line 160) says does not decide the reading.
- The orphanage itself, the case that failed RCPI8818, is now handled. The pendant, a second line in RCPI8818 that is ahead of the show, is not handled — see new problem M1.

### 7. *Not a fault* lists holding real faults — **partly fixed**
- Fixed: both ring items moved into The Retrieval's faults (`09` lines 716–717). Stolen throne's pyre fault now carries its label (line 479). "Camera lingers" now names RCPI8818's move: `09` line 849, "RCPI8818's beats 11–12 rest on Gareth smiling at the sale". Prompt line 172 now reads: "Each item there is a move RCPI8818 makes and still kept its listeners; where the submission makes the same move in the same way, it is not a fault".
- **Still wrong:**
  - The pyre is still listed as *Not a fault* in three shapes, though RCPI8818 never mentions it. Bride Auction (`09` line 227): "or Damon's mother's body burned on a pyre". Price already taken (line 365): "or Damon's mother burns on a pyre". Two threads (line 850): "Damon's mother burned on a pyre (her grave is empty, ch 49)". Each of these lists opens with "RCPI8818 does each of these" (lines 224, 363, 847), so the preamble is false for the pyre. Stolen throne (line 479) calls the same pyre a fault, *consistent with what lost listeners*. One claim, two opposite rulings, depending on the shape.
  - The review asked for "The ring can be found again" to be labelled from the pendant evidence. Instead it is labelled (line 716) "*Not tested as a fault on this show: RCPI8818 loses its keepsake whole … in this shape the ring is.*" That label is defined for "faults that define a shape" (`09` line 22; prompt line 180: "what the shape is built on; a different shape does without it"). This fault does not define the shape. Under that label, Part 6 (line 278) tells the writer "no opening on this show has tested it", even though five losing promos sold a pendant as a key.

### 8. Fix scope when the only failure is truth to the show — **fixed**
Line 150: "**Where the only failure is in 2C** — the trajectory holds but the opening sells what the show does not give — the scope is the reach of the beats carrying the promise: a promise planted in one or two beats is beat-level; a promise the turn is built on is arc-level, from the turn's stage; a promise the PS and the whole opening build toward is concept-level."

### 9. Labels glossed as if from TAB — **fixed**
- Lines 176–179: "*openings that drew cheap downloads do this — not shown to cost downloads* — openings on this show did it and still drew cheap downloads." · "*not seen on this show* — no opening on this show has done it, so it is untested here." · "A fault's origin is its other tag — *(from TAB)* or *(this show)* — and is read separately from its label."
- Part 6, line 278: "For a fault labelled *not shown to cost downloads*: name an opening on this show that did it and still drew cheap downloads."
(Where the origin sentence was inserted breaks the label list — new problem S1.)

### 10. "Gareth's hold" requiring the brother binding before scene 1 delivers it — **fixed**
Line 134: "Is her brother introduced as alive and out of reach? For a scene-3 handover, is his life also established as what binds her — scene 1 delivers that threat itself."

### 11. "Central question still open" failing Bride Auction's Run-up — **fixed**
Line 117: "Active question: is a specific forward question open at the stage end? Where the stage answers one, has a larger one replaced it in the same beat?"

### 12. "Exactly one question" vs The Retrieval's handover — **partly fixed**
- Fixed in 2B: line 142, "does one specific question lead into the base, with any others pointing the same way?"
- **Still wrong:** the forward-lean reference the prompt tells the tool to use "when evaluating listener state" was not changed. Line 375: "At the handover the listener holds one unresolved question". Line 381: "**Scattered** — several questions are open at once, so the lean has no single direction." The Retrieval's handover (`09` line 608, "What they carry into the throne room is whose bride, and her brother") still reads as Scattered under the reference, while it passes under line 142.

### 13. Turn definition too narrow; no route for "no turn" — **fixed**
Line 119: "the named shape's *The turn* section gives its form — a sale she watches, a settlement away from her, a narrator's look-ahead, a tribute leaving for the Dragon King's bride … Where the turn is something other than the Dragon King's claim on her, run it through 2C first, then the shape's faults. Where no beat carries a turn, report it as a failure at the stage where the shape's turn falls." (For a no-shape opening, which has no stages, see M2.)

### 14. "Two shapes remain" with no route — **fixed**
Line 98: "evaluate on the shape the earlier question names, and say what would change if the writer settles the deciding question the other way."

### 15. "Fewer than ten rows" vs the example paths — **fixed**
Line 59: "The openings in `07_winning_openings.md` run thirteen to twenty-eight rows and the shapes' example paths seven to fourteen; where you have fewer than seven, re-read". This matches `09`: Stolen throne has 7 rows, Retrieval 9, Two threads 9, Price 13, Bride Auction 14. It is a different correction from the one the review proposed, but it resolves the conflict.

### 16. "Irony frame" — **fixed**
Line 80: "LISTENER entry state: the emotional posture, the active question, and what the listener knows that Isobel does not, carried into beat 1".

### 17. No route for a PS on its own — **partly fixed**
- Line 38: "where the writer submits only a PS, run Step 1 and the 2C reading on its promises, report PART 1 and the *True to the show* line, and say which shape its last line points toward (`08_ps_patterns.md`, 'What it goes with')."
- **Still wrong:**
  - Line 218, "Output format — six sections, always in this order", and line 317, "On any other turn the reply is Steps 1–4 and the six output sections above", contradict a PS-only reply of PART 1 plus one line.
  - `08` has a "What it goes with" paragraph only for the situation PS (line 38). Every destiny PS (lines 41–83) has none, so for any PS other than RCPI8818's the step points to text that does not exist.
  - Step 1 Read 4 (line 77) compares the PS with "the state beat 1 opens on", and there is no beat 1.

### 18. Base rewrites in a shape-3 submission excluded unread — **partly fixed**
- Line 52: "For a document that runs on into the base, compare the base text after the cut with `01_base_anchors.md`. Any line the writer has added to or changed in the base is part of what the promo sells: run it through 2C with the opening's own promises, and read the scene-12 ending against `01`'s 'How the base ends'."
- **Still wrong:**
  - The required cut report two lines above still says the opposite. Line 50: "Everything after this is base and is excluded from the evaluation."
  - No output field receives the result of reading scene 12 against "How the base ends", and no step says what follows when the ending fails to plant `01`'s seven items (`01` lines 118–125).
  - `01`'s scene 12 summary (line 97) is RCPI8818's rewritten ending ("an emerald dragon scale like her grandmother's pendant"), not the show's. Comparing a submission's base text "with `01`" therefore treats that rewrite as the base (see M1).

### 19. Incomplete list of RCPI8818 lines to drop — **fixed**
Line 335: "Every line `09`'s Bride Auction example path marks *[drop]* or corrects stays out, and the two seams it names — the pendant lost twice, the sale heard as news in scene 1 — are not carried over."

### 20. Cast instruction pointing to a field most of `03` lacks — **fixed**
- Line 341: "write them as `03_characters.md` has them at their first appearance, and keep within each one's *Held back* line where it has one. Anyone the base introduces after the merge scene is left for the base."
- Line 136: "The same holds for anyone the base introduces after the merge scene — Lira (scene 6), Selene and the council (scene 7): where the opening brings them on, name the base scene it spends."

### 21. Fix scope leaving one case unclassified — **fixed**
Line 147: "**Arc-level:** one or both channels hold through at least one stage boundary, then fail from a specific beat across a section."

---

## Part 2 — New problems

### M1. 2C fails RCPI8818 on its pendant — **must fix**
**Prompt, line 160:** "A **promise** is a reason to keep listening — something the listener is led to expect, wonder about or wait for. … A fact the show tells otherwise is reported as a correction … Only promises do."
**Prompt, line 156:** "**Held back** — the show keeps it past chapter 20".
**Prompt, line 188:** "Rule 1 — Truth first. A promise the show holds back … is the root cause".
**Evidence:**
- `07`, RCPI8818 beat 6, listener state: "A quiet object is planted; wonders whether the pendant will matter." Beat 13: "the pendant is fixed in mind as something taken." By line 160's own definition ("wonder about"), this is a promise.
- `05`'s held-back table: "The pendant | — | ch 76"; "Her grandmother | — | first mentioned ch 43". So the tool reads "True to the show: no — the pendant, held back to ch 76". Line 210 then makes it a FAIL, and the one opening that kept its listeners fails the gate.
- `07` line 42 rules on exactly this case: "**Ahead of the show, and harmless here:** … this opening plants it in passing — it is neither in the PS nor what the opening builds to." The prompt has no category for it. Line 160's fact route covers only facts the show "tells otherwise" (contradicted), not facts that run ahead of it (held back). "Invented and harmless" (line 158) does not fit either, because the show does contain the pendant.
- For a shape-3 submission of RCPI8818, line 52 sends the rewritten scene-12 line ("an emerald dragon scale like her grandmother's pendant", `01` line 97; `09` line 108, "RCPI8818's own ending of scene 12, which the writer invented") through 2C as well, with the same result.
**Correction:** In 2C, add the reading `07` already uses: a held-back thing planted in passing, not in the PS and not what the opening builds to, is reported as a correction, like a contradicted fact. Only a held-back thing the PS, the turn or the handover question sells decides the reading. Also make `01`'s scene 12 summary the show's own version, or mark the pendant line as RCPI8818's rewrite.

### M2. No-shape openings: the stage-based output fields have nothing to fill them — **must fix**
**Prompt, line 100:** a no-shape opening runs "with no stage-by-stage checks, since no shape's stages apply."
**Fields and rules that still assume stages:**
- Line 204: "**Trajectory diagnosis:** which stage boundary failed, at which beat".
- Line 284: "**Trajectory summary (always first):** … at each stage end — Opening, Middle, Run-up, Handover — required against delivered."
- Lines 147–148: arc-level is "hold through at least one stage boundary"; concept-level is "through every boundary". With no boundaries, neither can be decided, yet fix scope is required (lines 209, 226).
- Line 190: "Rule 2 — Stage priority … Opening → Middle → Run-up → Handover."
- Line 119: "Where no beat carries a turn, report it as a failure at the stage where the shape's turn falls". A no-shape opening has no shape and no stages, yet `10` lists the turn among what every shape shares.
- Line 172: "Read its *Not a fault on this show* part first". "Its" has no referent when line 170 has just routed a no-shape opening to faults pooled from all five lists.
**Why it matters:** three of the thirteen openings in `07` route to no shape (`10` line 98: RCPI8298, RCPI8819, RCPI9087).
**Correction:** Give a no-shape opening its own reading. Split it into three spans — up to the turn, the turn, and from the turn to the handover. Report the trajectory, the fix scope (arc-level = one span) and the missing-turn failure on those spans. Point its *Not a fault* reading at the Bride Auction list, since that is the one built on RCPI8818's own moves.

### S1. The origin sentence splits the label list — **should fix**
**Prompt, lines 175–180:** three label bullets, then the line "A fault's origin is its other tag — *(from TAB)* or *(this show)* — and is read separately from its label.", then the fourth label bullet "- *not tested as a fault on this show* — what the shape is built on; a different shape does without it."
**Evidence:** The fourth label now sits under the origin sentence, where it reads as a kind of origin rather than the fourth label. `09` line 22 lists all four labels together. Part 6 (line 278) relies on the tool recognising all four as labels.
**Correction:** Move the origin sentence below the fourth bullet.

### S2. Step 1 Read 4 reports a continuity break on RCPI8818 — **should fix**
**Prompt, line 77:** "Is the state the PS leaves Isobel in the state beat 1 opens on? Where the two differ, that is a continuity break". Line 214 then reports it "as a finding about the opening's first beat."
**Evidence:** RCPI8818's PS (`07`; `08` lines 17–28) runs the whole auction and ends "And suddenly, I knew exactly who Gareth had been waiting for. / The Dragon King." Beat 1 opens with her hooded, "she does not know where she is" (`07`, beat 1). The two states differ, so the tool raises a false break against the one opening that kept its listeners. The PS has also given the listener the buyer before the Middle asks "who is Gareth waiting for?" (`09` line 84), which the line-117 stage check may read as no question open.
**Correction:** In Read 4, recognise a PS that tells the opening's own scene ahead of it, as RCPI8818's does. Its end is not beat 1's starting state; compare it with the beat the PS stops at.

### S3. People check 4 reports a gap on Bride Auction — **should fix**
**Prompt, line 137:** "**The listener ahead.** What does the listener hold that Isobel does not, and which beat installs it?" Line 290 reports each check "with the beat that installs it or the gap."
**Evidence:** `10` line 40, Bride Auction: "The listener learns the sale with her, not ahead of her." `09` line 473 calls "The listener holds nothing she does not" not a fault, because "RCPI8818, a different shape, does this and kept its listeners." For RCPI8818 the check returns a gap that no file treats as a fault.
**Correction:** "Where the named shape puts the listener level with her (Bride Auction), say so; no gap."

### S4. The handover check fails Two threads closing's own example path — **should fix**
**Prompt, line 121:** read the merge scene's first line "against `11_writing_rules.md` habit 5".
**Evidence:** `11` line 73: "The opening ends with her outside the throne room — on the stair, at the doors — and leaves the entrance to the base. An opening that has already brought her inside makes the base enter the room a second time." `09`, Two threads, Handover: *Isobel* — "Hatred rising at the sight of her father's throne with her uncle on it" (line 799). The last beat "drags her through the doors" (line 823). Example beat 9: "as the doors of her father's throne room open" (line 868). A writer who builds faithfully on the shape gets a handover fault.
**Correction (file `09`):** End the Two threads handover at the closed doors, without the sight of the throne, as Stolen throne and The Retrieval do.

### S5. A mid-scene handover has no list or first line to check against — **should fix**
**Prompt, line 129:** "Where the base begins partway into a scene, name the scene, and treat everything the opening retells from that scene as the writer's own text."
**Evidence:** The Handover checks (lines 121, 125) run against "what that scene takes for granted" and that scene's first line under habit 5. Both describe a scene's start. NCPI9469 hands over at "In exchange for you." (`07` line 532), after the opening has itself played the throne-room arrival. Habit 5 for scene 1 then reports "makes the base enter the room a second time" (`11` line 73), which is false, because the base's arrival was cut. For mid-scene 3 (RCPI8858, NCPI8698), nothing says whether scene 3's list, including "Because my brother, Myron was still out there", must be met by the opening.
**Correction:** "For a mid-scene handover, check the opening against the named scene's 'takes for granted' list, and in place of habit 5 read the first base line the opening hands to: what it reports, the opening may spend."
