# Review — `knowledge/12_system_prompt.md` (Bride of a Dragon Beat Evaluator)

Read as the tool would, step by step, against files 01–11 in `shows/boad/knowledge/`. Every finding quotes the prompt line and what the file actually has.

**Tally: 8 must fix · 13 should fix.**

---

## Must fix

### 1. The prompt asks for a fault "reach" that no fault in `09` carries — must fix
**Prompt (line 140):** "This scope is provisional. Each fault in the shape's *What breaks it* states its own reach; where the two disagree, say so and take the wider."
**File:** No fault in any of the five *What breaks it* lists states a reach. A search of `09_opening_shapes.md` for "beat-level", "arc-level", "concept-level" or "reach" returns nothing relevant. Each fault carries only an origin tag — *(from TAB)* / *(this show)* — and an evidence label.
**Correction:** Delete the sentence, or add a reach to every fault in `09`. Until then the fix scope comes from 2B alone.

### 2. No-shape openings have two different fallbacks and no route through 2D — must fix
**Prompt (line 94):** "Where no shape matches … the rest of Step 2 runs on what `10_shape_routing.md` says holds for every shape."
**Prompt (line 113):** "Where no shape was named, read these lines across the five shapes and use what they share."
**Prompt (line 158):** "run the named shape's *What breaks it* list in `09_opening_shapes.md` — that shape's and no other."
**File:** `10`, "When no shape matches", says what every shape shares is three things only: "the handover is at base scene 1, 2 or 3 …; the opening has a turn of its own before the handover; nothing in the PS or the opening sells what episodes 6–20 do not give." It gives no stage states. The five shapes' *The listener* / *Isobel* lines have very little in common (Bride Auction's Run-up is "the question of the buyer is answered"; Price already taken's Middle is a prayer; Two threads' Middle sits on Damon's side). So line 113 asks the tool to read something the files don't hold. Line 94 points at `10`'s three items instead, and the two lines contradict each other. In 2D a failing no-shape opening has no list to run, and the writing section ("the named shape's example path … gives the stages and the turn", line 319) has no source either. This is a common case: three of the thirteen openings in `07` route to no shape (RCPI8298, RCPI8819, RCPI9087; `10`, "Where each shape's evidence stands").
**Correction:** Keep line 94's route and delete line 113. For a no-shape opening, 2B runs no stage-boundary checks. It runs only `10`'s three items plus the Handover-stage checks against `01`'s "takes for granted" list for the merge scene. 2D runs the *(this show)* faults, which recur almost word for word in all five shapes, plus `05`'s "Claims that broke the promos". In the writing section, say what a no-shape opening is written from: the writer's beats, `01`'s merge-scene list, and RCPI8818's manner.

### 3. Handover at scene 2 or 3: the prompt allows it, but no shape describes it — must fix
**Prompt (line 14 and line 117):** "the merge points (scenes 1, 2 and 3)" · "Find the beat that reaches a merge point … scene 1, 2 or 3."
**File:** `09`, "What they share": "Every shape hands over at base scene 1, the throne room." All five *Handover* stages and handover sections describe scene 1 only. `10` says the opposite: "Every shape here hands over at base scene 1, 2 or 3." `11` habit 5 sets harder conditions for scenes 2 and 3: "An opening handing in here has to have covered the throne-room sale itself" and "has to have her sold, prepared and waiting, and Damon not yet seen".
**Correction:** Make `09` and `10` agree. In the prompt, say that for a scene-2 or scene-3 handover, Stage 4's checks run against `01`'s "takes for granted" list for that scene and `11` habit 5, not against the shape's *Handover* stage. That stage describes a walk to the throne room.

### 4. A handover past scene 3 is described wrongly and given no route after the question — must fix
**Prompt (line 121):** "Where the opening hands over later than scene 3, it has replaced more of the base than any opening on this show has; say so and ask the writer before going further."
**File:** `07`: RCPI8442 and RCPI8645 join the base at "The next morning, I sat on the edge of the bed …", which is scene 6's first line in `01`. So two openings on this show have already done it. `10` words the claim correctly: "more of the base than any opening *that kept its listeners*." `07` also shows that RCPI8858 and NCPI8698 hand into the middle of scene 3 ("just before 'Lock it in the cage'"), and NCPI9469 hands into the middle of scene 1 (at "In exchange for you."). `10` counts all four Bride Auction losers as "past scene 3", which `07` contradicts for 8858 and 8698. The prompt also never says what the tool does once the writer answers. `01` gives no "takes for granted" list for scenes 4–12, and its handover report ("base scene [S]") and `11` habit 5 both assume the handover falls on a scene's first line.
**Correction:** Reword to "more of the base than the one opening that kept its listeners." After the writer confirms, evaluate against the last merge point the opening passes through, and report the base scenes it has rewritten as a finding. Add a route for a mid-scene handover: name the scene, then treat everything the opening retells from that scene as the writer's own text. Correct `10`'s "past scene 3" line for RCPI8858 and NCPI8698.

### 5. "Borrowed" is presented as "has not run on this show", which is wrong for two shapes — must fix
**Prompt (line 168):** "Where the named shape is borrowed, say so in the verdict: its build comes from *The Alpha's Bride* and has not run on this show."
**Prompt (line 213, HEADER):** "**Evidence** — whether the named shape ran on this show (RCPI8818) or is borrowed."
**File:** `09`, status lines: *The stolen throne* "ran in RCPI8820, NCPI9469 and RCPI8612 … all three lost their listeners"; *Two threads closing* "has run twice (NCPI8867, RCPI8967) … both lost their listeners." `10`: "Every shape that has run on this show has run in promos that lost their listeners."
**Correction:** Give the Evidence line (and the Step 3 "Shape" bullet) four states: ran here and kept its listeners (Bride Auction, RCPI8818; also four promos that lost theirs) · borrowed, ran here only in promos that lost their listeners, each with a held-back claim (The stolen throne, Two threads closing) · borrowed, not run here (The price already taken, The Retrieval) · no shape. Delete "and has not run on this show" from line 168.

### 6. The "true to the show" gate fails the one opening that kept its listeners — must fix
**Prompt (lines 147–150, 174, 196):** "**Contradicted** — the show tells it otherwise." · "*True to the show: no — … contradicted by ch N*" · "Rule 1 — Truth first. A promise the show holds back or contradicts … is the root cause" · "PASS when … *and* the opening is true to the show."
**File:** `09`, Bride Auction, *Not a fault on this show*: "Inventing a past that contradicts the show — Gareth sending her to an orphanage … RCPI8818 itself carries one passing line of this kind." Each *Not a fault* preamble says: "Where one also departs from the show, `05_true_to_show.md` still says what is true; it is not, on its own, what loses the listener." `05`, though, lists the orphanage under "Claims that broke the promos" ("Invented and contradicting the show"), and line 152 tells the tool to name it as a claim shared with a losing promo.
**Correction:** In 2C, separate a *promise* (a reason to keep listening) from a *contradicted fact* (backstory the show tells otherwise). Only a held-back or contradicted promise reads "no" and fails the gate. A contradicted fact is reported as a correction the writer should make, not as a gate failure. Then make `05` and `09` agree on which list the orphanage and the pyre belong to.

### 7. The *Not a fault on this show* lists hold real faults, and the prompt tells the tool to clear them — must fix
**Prompt (line 160):** "Read its *Not a fault on this show* part first. Those are moves the opening that kept its listeners makes; a match there is not a fault — name it as such."
**File:**
- `09`, The Retrieval, *Not a fault*: "**The ring can be found again.** … Episodes 6–20 never return to it. It ends at the turn, destroyed." and "**The ring reads as the pendant.** … the show holds the pendant back to ch 76." RCPI8818 has no ring. Both are written as warnings and belong in the faults list.
- `09`, Two threads closing, *Not a fault*: "Damon's mother burned on a pyre (her grave is empty, ch 49)". RCPI8818 doesn't do this; NCPI8867, a losing promo, does (`05`). *The stolen throne* lists the same pyre as a fault, **His mother on a pyre**, and its label has come loose from the fault: it sits after a horizontal rule (`--- *(On this show: consistent with what lost listeners after download.)*`), so the fault itself has no label.
- `09`, Two threads closing, *Not a fault*: "The camera lingers on Gareth's or the jailer's pleasure. *(from TAB, one story only)*" This is attributed to TAB, not shown to be something RCPI8818 does.
**Correction (file `09`):** Move the two ring items into The Retrieval's faults list, labelled *consistent with what lost listeners* (the pendant evidence). Move the pyre out of Two threads' *Not a fault* list, and reattach Stolen throne's label to its pyre fault. Check that the "camera lingers" item really is something RCPI8818 does before keeping it there. **Prompt:** have the tool match a *Not a fault* item only where the item names RCPI8818's own move.

### 8. Fix scope can't be filled when the only failure is truth to the show — must fix
**Prompt (lines 134–138, 195, 212):** fix scope is "derive[d] … from 2B", defined only by which of the two channels fails at which beats. It is a required field in Step 3 and in the HEADER Verdict line.
**File:** `05`: "Twelve of the thirteen cheapest promos drew downloads and lost the listener. Read against the chapters, they had sold something the first episodes do not give." This is the show's main failure. An opening whose trajectory holds but which sells a held-back promise fails on 2C with neither channel failing, so the 2B rules give no scope.
**Correction:** Add a rule: where 2C reads no, the scope is the reach of the beats carrying the promise. A promise planted in one or two beats is beat-level. A promise the turn is built on (a hidden-nature turn) is arc-level, from the turn's stage. A promise the PS and the whole opening build toward is concept-level.

---

## Should fix

### 9. The labels are glossed as if they came from TAB — should fix
**Prompt (line 164):** "*openings that drew cheap downloads do this — not shown to cost downloads* — the fault comes from *The Alpha's Bride* …"
**Prompt (line 264):** "For any other fault: say it comes from *The Alpha's Bride* and has not been tested on this show"
**File:** Several faults carrying that label are tagged *(this show)*, not *(from TAB)*. Examples: The Retrieval's "**Damon appears or softens** *(this show)*" and Two threads' "**Damon softens, or the two meet, before scene 3.** *(this show)*". The label itself reports something observed *on this show*. Some *(from TAB)* faults instead carry "consistent with what lost listeners" (Price already taken: "Something answers her on the page", "She knows she is special").
**Correction:** Read the origin from the *(from TAB)* / *(this show)* tag and the evidence from the label, as two separate things. In Part 6, say "from TAB, untested here" only for faults labelled *not seen on this show*. For *not shown to cost downloads*, say openings on this show did it and still drew cheap downloads.

### 10. The "Gareth's hold" check requires something scene 1 delivers itself — should fix
**Prompt (line 124):** "**Gareth's hold.** Is Gareth established as her uncle who murdered her parents and sits on her father's throne, and is her brother's life what binds her?"
**File:** `01`, scene 1's "takes for granted" list doesn't include the brother. Scene 1 *delivers* the threat: "threatens her brother Myron if she refuses". Only scene 3 takes it for granted ("Because my brother, Myron was still out there."). RCPI8818's opening (`09` example path, beat 5) says only that "her brother Myron escaped". `09` Two threads says the brother pressure is left for scene 1, and Stolen throne says it "should stay general".
**Correction:** Require the brother-binding only for a scene-3 handover. For scenes 1–2, ask only that the brother has been introduced as alive and out of reach.

### 11. The "central question still open" check fails Bride Auction's own Run-up — should fix
**Prompt (line 111):** "from the Middle on, is the central one still open rather than answered?"
**File:** `09`, Bride Auction, Run-up, *The listener*: "the question of the buyer is answered, and a bigger fear opens." Its example path at beat 10 reads the same way. The shape is built to answer the Middle's question at the turn and replace it.
**Correction:** "Is a specific forward question open at the stage end? Where the stage answers one, has a larger one replaced it in the same beat?"

### 12. "Exactly one question" at the handover conflicts with The Retrieval's handover — should fix
**Prompt (line 132):** "Active question: is exactly one specific question active and leaning toward the base to answer it?"
**File:** `09`, The Retrieval, Handover: "What they carry into the throne room is whose bride, and her brother." The example path's beat 9 says the same ("carries 'whose bride?' and her brother into the room"). Under the prompt's own reference, two questions read as "Scattered".
**Correction:** Either have one question that leads, with any others pointing the same way (here, toward the throne room), or change The Retrieval's handover to one question.

### 13. The turn definition is too narrow, and there is no route for "no turn" — should fix
**Prompt (line 115):** "Every shape has a turn of its own before the handover: the Dragon King's claim on Isobel arriving, by sale, bid or settlement. Name the beat … say whether it is that event or something else."
**File:** `09`'s turns also include a narrator jumping ahead (Price already taken, beat 12) and a tribute leaving "For the Dragon King's bride" when neither she nor the listener knows it is her (Retrieval, beat 8). Neither is a "sale, bid or settlement" the listener watches. `07` shows openings whose turn is something else entirely (a grandmother's voice, a pendant burning). The prompt gives no route for an opening with no turn, or for a turn that is "something else" but is not a hidden-nature claim.
**Correction:** Point to the named shape's "### The turn" section for its form. Add: where no beat carries a turn, report it as a failure at the stage where the shape's turn falls (`10` lists the turn among what every shape shares). Where the turn is something else, run it through 2C first, then the shape's faults.

### 14. "Two shapes remain" has no route for 2B–2D — should fix
**Prompt (lines 94, 96):** "Where two shapes remain, name both …" · "Everything after this reads the named shape's entry … and no other shape's."
**File:** `10` routes by stopping at the first Yes, so two shapes remain only when an answer is uncertain. The prompt doesn't say which entry 2B–2D then read.
**Correction:** "Evaluate on the shape the earlier question names, and say what would change if the writer settles the deciding question the other way."

### 15. The "fewer than ten rows" re-read conflicts with the shapes' own example paths — should fix
**Prompt (line 55):** "The openings in `07_winning_openings.md` run thirteen to twenty-eight rows; where you have fewer than ten, re-read for shifts you compressed."
**File:** `07` is correct (13–28). But `09`'s example paths run 7 rows (The stolen throne), 9 (The Retrieval, Two threads closing) and 13 (Price already taken), so an opening built faithfully on the Stolen throne example path would be sent back to re-read.
**Correction:** Tie the re-read to the shape: "fewer rows than the named shape's example path".

### 16. "Irony frame" is a term from the other show's apparatus — should fix
**Prompt (line 76):** "LISTENER entry state: the emotional posture, active question, and irony frame the listener carries into beat 1"
**File:** No BOAD file defines an irony frame. The dread/comfort irony split is a *The Alpha's Bride* coding term. `09` uses "dread-irony" only in two Stolen throne cells.
**Correction:** Replace it with what the BOAD files do define: "what the listener knows that Isobel does not". This matches the prompt's own fourth people-check.

### 17. No route for a PS submitted without an opening — should fix
**Prompt (lines 27, 36):** "The writer gives you their opening in one of three shapes, and optionally a PS."
**File / gap:** Writers often test a PS on its own. `08` is a full reference for a PS read without an opening, and `05` covers its promises. The prompt always runs Step 2 and the full output.
**Correction:** Add: "PS only — run Step 1 and 2C on its promises, report PART 1 and the true-to-the-show line, and say which shape the PS's last line points toward (`08`, 'What it goes with')."

### 18. A submission that also rewrites the base ending is excluded unread — should fix
**Prompt (line 48):** "Everything after this is base and is excluded from the evaluation."
**File:** `01`, "How the base ends": "Promos rewrite the last lines of scene 12." It lists what "a promo has to have planted for episode 6 to make sense". `07`: RCPI8819 and RCPI8612 insert pendant and curse lines *inside* the base run (the Crucible; Damon's "running out of time"). These are promises a listener downloads for. `09` Retrieval also warns about RCPI8818's own scene-12 pendant line.
**Correction:** For shape-3 submissions, compare the base text after the handover with `01`. Run any line the writer has added or changed through 2C, and check the scene-12 ending against `01`'s "How the base ends".

### 19. The list of RCPI8818 lines to drop is incomplete — should fix
**Prompt (line 321):** "Its own lines that `09` marks for dropping — the orphanage, the grandmother's name — stay out."
**File:** `09`'s example path also drops "the true heir" (beat 5) and "emerald" (beat 6), and changes "years" to "months" (beat 7, ch 1). It also records two seams: the pendant lost twice, and the sale "heard as news" in scene 1.
**Correction:** "Every line `09`'s Bride Auction example path marks *[drop]* or corrects, and the two seams it names."

### 20. The cast instruction points to a field most of `03` lacks — should fix
**Prompt (line 327):** "write them as they stand when the base begins, and keep within each one's *Held back* line."
**File:** `03` has "When the base begins" only for Isobel, Damon and Gareth. Lira and Selene have "In the base". The Dowager and Kaelion have "By chapter 5", and Ronan has "By chapter 20". The council and the brother have no *Held back* line for the opening's purposes. `01` places Lira (scene 6), Selene and the council (scene 7) inside the base, so an opening that uses them spends base scenes. The prompt checks this only for Damon.
**Correction:** Point to each person's first-appearance line in `03`. Add a check that anyone the base introduces after the merge scene (Lira, Selene, the council) is left for the base, as with Damon.

### 21. Fix scope leaves one case unclassified — should fix
**Prompt (lines 136–138):** beat-level is "one channel fails at one localized beat … or both fail at a single beat"; arc-level needs "both fail from a specific beat across a section."
**Gap:** One channel failing across several beats while the other holds fits neither definition. This happens often, for example when the listener's pull dies across the Middle while Isobel's track stays sound.
**Correction:** Make arc-level "one or both channels fail across a section after holding through at least one stage boundary."

---

## Clean

- The file list (lines 10–21): all eleven files exist under these names, and each description matches its file. The section names cited from `05` ("What episodes 6–20 deliver", "Claims that broke the promos …") and `04` ("What must be true when the base begins") exist as cited.
- Preparing a written submission, (a)–(c): consistent with `01`'s method ("Three scenes in order confirm it"; a retold scene is still that scene).
- Step 1, PS reading: the situation and destiny split and "matching no pattern is not a fault" match `08`.
- 2A, the five routing questions: the order and stop rules match `10`.
- 2B stage field names: all five shapes have the four stages Opening, Middle, Run-up and Handover, each with *The listener*, *Isobel*, *Who stands where* and *Leaving the stage*, as the prompt says.
- The handover check against `11` habit 5: the habit exists, and covers scenes 1–3 as described.
- 2C categories and citations: these work against `05`'s table and `03`'s *Held back* lines (apart from finding 6).
- The 2D priority rules and the four evidence labels: the label wording matches `09` exactly (apart from what they are said to mean, finding 9).
- Output PART 1, PART 2 and PART 4: every field is produced by a step.
- The forward-lean reference: self-consistent.
- The writing section on `02`, `05`, `06` and `11`: the summaries match the files ("contract, blood rite, debt and fear" matches `02`; first person past tense matches `06`; the five habits match `11`).
- Other-show contamination: none of *The Alpha's Bride*'s characters, world or mechanics appear in the prompt as if they belonged to this show, apart from "irony frame" (finding 16).
