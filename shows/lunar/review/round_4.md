# Lunar Curse — review round 4

Reviewer did not write the files and did not review rounds 1–3. All of `01`–`07`, `09`–`12`, `13`, the story bible and `LESSONS.md` were read in full. Chapter facts were settled by grep on `inputs/chapters_001_020.txt`. Every quote in `09` and `11` attributed to a winner that was put to a script (about 60) was checked by script against `inputs/<CODE>.txt`, and all were found. Openings of the loser groups cited as separate stories were compared by 4-word overlap, with the base text removed. Every pair scored under 0.05, so none is a near-copy.

**Totals:** 11 *must fix* and 11 *should fix*. The 11 *should fix* count "our mate" (in 02, 03 and 05) once and Marc after the ball (in 03 and 09) once.

---

## 01_base_anchors.md

Clean. Every scene summary, first line and *What it takes for granted* quote matches `13_base_text.md`. The handover counts at lines 26–29 add up to the eleven winners. A script check confirms line 213, *"Ten of the eleven winning promos run the base to the end of scene 28"*: ten winner scripts contain *"Do I accept?"*, and RCPI8622 alone contains her "No" but no override. For the turn wording, see *Across files* A2.

## 02_world_rules.md

- **should fix** — line 88–89: *"before his wolf names it a bond — in the base itself (scenes 16, 23)"*. The base's first "our mate" comes earlier, in scene 12: *"He insults our mate! Kill him!"* (`13` line 317). Correction: "(scenes 12, 16, 23)". The same omission is in `03` and `05`; see *Across files* A3.

The other rules checked against the bible §4 and the base are clean.

## 03_characters.md

- **should fix** — line 70: *"Gone from the story after the ball."* The bible's line 206 says *"Mentioned again ch 58."* `09` line 637 repeats the claim. Correction: "Gone from the story after the ball; mentioned once more at ch 58."
- **should fix** — lines 43–44: *"calls her 'our mate' (scenes 16, 23)"*. Scene 12 comes first; see 02.

All other entries are clean against the bible §2.

## 04_relationships.md

Clean. Every arc step checked against the bible §3 and the base.

## 05_true_to_show.md

- **should fix** — lines 56–57: *"call her 'our mate' (scenes 16, 23)"*. Scene 12 comes first; see 02.

All other entries are clean: the window answers and the held-back table match the bible §5 and §7.

## 06_show_prose.md

- **must fix** — lines 19–20: *"From episode 11 some scenes are told in the third person, for people neither of them can see (Wendy in Darian's study, ep 11)."* Episode 9 already opens in the third person on Wendy (`chapters_001_020.txt` lines 1087–1088: *"Ep 9 - Reggie Felton / The click of Wendy's heels echoed…"*). Episode 15 tells Merida herself in the third person (lines 1645–1647: *"THIRD PERSON POINT OF VIEW / The night left Merida feeling hollowed out."*), so the third person is not reserved for people neither lead can see. Correction: "From episode 9 some scenes are told in the third person — Wendy's (ep 9, 11), and from ep 15 some of Merida's own."
- **should fix** — lines 21–22: *"scenes 19 and 26 are led in by Merida's own looking-back voice"*. All five Darian-side scenes keep her looking-back "me". Scene 5: *"His eyes fell on me."* (`13` line 169). Scene 16: *"But while fear raged through me like wildfire…"* (`13` line 398). Scene 23: *"He remembered the state he had found me in."* (`13` line 475). Correction: "all five are told about him in the third person inside her looking-back voice; scenes 16 and 19 are led in by her own 'But…' line."

The figures and the six-habit table are internally consistent.

## 07_winning_openings.md

- **must fix** — the *Ahead of the show* entries that cite the scar's origin (§5 secret 13, ch 14) or the scar kept open (§5 secret 3, ch 2). These are line 87 (RCPI8983), line 126 (RCPI9205), line 202 (RCPI8932), line 358 (RCPI9158) and line 433 (RCPI8900).
  - Line 8–9 defines *Ahead of the show* as *"what it promises that the show holds back past episode 21"*.
  - `05` lines 38–40 put both inside the window: *"the scar's true origin — an attempted assault at school (ch 14), and Merida's habit of reopening the scar (to the listener, ch 2…)"*.
  - `09` line 276 agrees: *"given at ch 14, inside episodes 6–21"*.

  Correction: take these items out of *Ahead of the show*. If they are kept, put them under a note that they are given inside the window.
- **should fix** — line 245, RCPI8853 beat 5: *"slap her (calling her 'Talia')"*. This is the TAB heroine's name, in a beat table the tool reads for craft and may copy. Line 233 already explains the slip. Correction: drop the parenthesis from the beat row and keep the note at line 233.

The CPIs, spends, the "cheapest first" order, the handover lines (checked against `01`) and the "six of the eleven" bond count at line 22 are all clean.

## 09_opening_shapes.md

### Wrong about the show

- **must fix** — line 746 (shape 5): *"Her heat starting the night before and her mother's bitter herbs are invented and harmless."* Both are the show's:
  - The bible's line 200 has *"ch 48 — Merida brews her mother's herbal concoction to dull her Heat"*, and line 365 has *"a bitter herbal brew cuts the scent by about half (ch 48)"*.
  - `02` line 74 lists the Heat under *Rules the show introduces later* (ch 48), and `02` lines 6–7 say such a rule *"is something the show holds back"*.
  - `07` line 400 reads RCPI8622's heat as *"outside the Ep 6–21 window"*.

  Correction: say that the Heat and the mother's herbs are the show's (ch 48) and are held back past the window, and that this winner reaches ahead for them. Keep the item under *Not a fault* (line 830).
- **must fix** — line 123 (shape 1): *"here Wendy wants him, and no one before the ball expects him to choose her (`03`, Wendy Felton, ch 2, 5)"*. The cited chapters do not support it, and the bible points the other way:
  - Bible line 251: King Alderic *"Asks why Darian chose Merida over Wendy"* (ch 11).
  - Bible line 141: his mother wants him *"not to marry Wendy or anyone his father chose"* (ch 12).
  - Bible line 237: Reggie wants *"Wendy made Darian's wife"* (ch 25).

  Correction: "here no one is promised to him; Wendy wants him and her father means her for him (ch 25)". Delete *"no one before the ball expects him to choose her"*.
- **must fix** — line 1105 (shape 7): *"hunger has no source in this show's files"*. The files do give a source:
  - Ep 4: *"my stomach was a knot of hunger pangs"* (`chapters_001_020.txt` line 433).
  - Ep 8: *"I hadn't eaten a real meal all day"* (line 995).
  - Bible line 279: the wine servant *"Denies Merida food"* (ch 6). Bible line 444: the empty table, *"No one, apparently, eats before the Alpha."*

  Correction: keep the scar as the rung if wanted, and give the reason that the scar and the rag are what base scene 1 plants. Drop the "no source" claim.
- **must fix** — line 292 (shape 2): *"Her mother's care is held back and open through ch 100 — … `05_true_to_show.md`, What the show holds back."* The table under that heading (`05` lines 44–54) does not list it. `05` places it under *What episodes 6–21 deliver*: *"Her mother's hidden care is advanced (ch 6, 8, 13)."* (line 30). Correction: cite `05`, *What episodes 6–21 deliver*, and `03` Margaret Cooper.
- **must fix** — line 800 (shape 5): *"(`07`, RCPI8622 `opening_turn` note)"*. `07` has no such note; a grep for `opening_turn` across the pack finds only this line. It is a leftover build field name. Correction: cite `07`, RCPI8622, *The turn inside the opening* (line 396).

### Contradiction inside the file

- **must fix** — the faults tagged *(the base)* are not carried to every shape that hands over in scene 4.
  - Three base faults appear in every scene-4 shape: the order broken, the boot given to someone else, and the heat breaking loose (lines 180–182, 380–382, 530–532, 668–670, 1458–1460).
  - Four others appear in one shape only:
    - *"Her family is shown sorry for her…"* — line 371, shape 2 only.
    - *"Her father is not established as the one who holds power over her"* — line 529, shape 3 only.
    - *"Moves the night off the Lunar Ball…"* — line 378, shape 2 only.
    - *"The curse is not told before the handover"* (tagged *the shape; the base*) — line 379, shape 2 only.
  - Line 37–38 says *"a fault about the base counts any losing opening that hands over at the same base scene"*.
  - `12` line 108 runs only the named shape's list, *"that shape's and no other"*. A shape 1, 3, 4 or 9 opening that softens her family, or never shows her father hurting her, is therefore never checked.

  Correction: copy each *(the base)* fault into shapes 1, 2, 3, 4 and 9, or retag it *(the shape)*. Before copying, confirm that no winner of the receiving shape makes the move. None was found: in RCPI8906 b6 the mother objects only to the audience, and RCPI8942's father is cold at b2 and b7.
- **must fix** — two borrowing decisions disagree on whether Darian's wolf may claim her before the base.
  - Shape 8, line 1259, says *"Not carried over: Darian meets her, sees her, or is drawn to her before the base … because … his wolf's recognition in scene 5 is the base's first turn"*.
  - Shape 1 carries the borrowed ROF-C path, line 137: *"Rhovan surges and names her: Mine."*
  - The header, lines 27–30, allows it: *"His wolf's claim can be heard from his side before then, while he has not yet seen her"*.

  Correction: narrow shape 8's line to "meets her or sees her before the base", with the reason from `04` line 18 (*"Darian is a stranger to her"*). Leave a claim heard from his side before he sees her to the header's rule, or drop the ROF-C path. The two must not give opposite answers.
- **must fix** — two decisions disagree on whether an opening can end on Darian's side and hand into scene 1.
  - Shape 6, line 974, says *"Not carried over: a hard cut into the hero's own room … This base opens on Merida's own first line, not on Darian (`01_base_anchors.md`, scene 1)."*
  - Shape 1, line 151, carries a borrowed path that does exactly that: *"Run Darian's road alone … and hand over at base scene 1"*.
  - RCPI8857 (a winner) also plays scenes in Darian's chambers (`07` line 281).

  Correction: give shape 6 its true reason — its last beat is the narration's look-ahead, item 16 at line 887 — and drop the "base opens on Merida" reason.

### Status, evidence, lessons

- **should fix** — lines 182, 382, 532, 670 and 1460: *"No winner's scent breaks loose before the ball."* RCPI9158, a shape 2 winner, tells exactly that:
  - Its script, line 51: *"a scent that came in waves I couldn't stop, so the whole pack knew my shame before I ever walked into a room"*.
  - Its line 30: *"my heat that had clung to her for weeks"*.
  - The base takes it for granted too: *"My pheromones regularly leaked out against my will"* (`13` line 125).

  The fault is a burst *played* in a room before the ball; RCPI9158 only tells of one. Correction: add "RCPI9158 tells her scent as a standing shame before the ball without playing a burst, and that is not the fault." Without this line, a tool may fault an opening built the way RCPI9158 is (lesson 6).
- **should fix** — two kinds of build-file pointer the tool cannot open. Lines 39, 178, 367, 527, 666, 823, 1008, 1154, 1305 and 1454 point to the build record (`borrowing/fault_tests/…`). Line 1084 points to *"(source `relationships.md` ROF-B §5–6)"*, a TAB build file. Neither is among the uploaded files (`12` line 2: *"upload files 01–07, 09–11 and 13"*). Correction: keep "kept in the build record" without a path, and drop the line-1084 parenthesis.
- **should fix** — line 339: *"holds her at the bottom from beat 8 to the handover (14 beats)"*. This reads as fourteen beats counted from beat 8. Correction: "(beats 8–14 of 14)".
- **should fix** — line 637: *"Marc is gone from the story after the ball"*. See 03.

### The handover, shape by shape

Every shape's list was checked against `01` item by item. Shapes 1–9 each cover all five items of their merge scene. Two gaps:

- **should fix** — line 151, shape 1's borrowed FITP-T1 path that hands over at scene 1. It plays Darian's road alone, so nothing in it sets up scene 1's list: her mother controlling how she is seen (`01` line 70), or her going in hoping for Marc (`04` line 71). Correction: say which items the base's own scene 1 states for itself and which the opening must plant, as shapes 6–8 do (e.g. lines 996, 1002).
- **should fix** — shape 9, line 1411: *"The veil stays on the floor; the base needs it there for Darian to cover her face."* The base text she hands into has her *"clutching a dirty rag"* in scene 6 (`13` line 187), but here she holds the comb, not the rag. Correction: note the seam, or close her fist on the comb and a scrap of the rag.

### Overlap

Clean, with one note. Shapes 6 and 8 share several features:

- a scene-1 handover;
- the curse at sixteen;
- Marc's promise as her one hope;
- a late look at Darian under his father's order;
- no turn of her own before the end.

What separates them is what is played. Shape 6 gives the years in one line, then plays the hunt and the prayer at a shrine, and carries its look-ahead in narration. Shape 8 plays the years from before sixteen as scenes, gives Darian two beats of his own, and shows the house dressing for the ball. Routing questions Q3 and Q4b separate them.

Shapes 1 and 3 are separated by the number of cuts to Darian (RCPI8932 has one, at b8). Shapes 4 and 7 are separated by Q1 and Q2.

### Another show showing through

Clean. Every borrowed shape (6–9) marks its paths *not yet run here*, names its TAB source scripts, lists what it changes in its status line, and lists as *not carried over* the moves that point at her wolf, the Wolf Queen, a keepsake's power or the Goddess choosing her (lessons 14 and 23). No TAB person, object or name appears in `09`.

## 10_shape_routing.md

- **must fix** — lines 69–71 and 82, the Q4 "No" branch. The text says: *"An opening whose first run of scenes is set before the ball night and then runs on through the ball is read at Q4a and Q4b on those first scenes; where one of them names a shape…"*. It does not say what happens when neither names one, and Q4b's own arrow is *"No → no shape in this file."*
  - Two winners run that branch. RCPI9205 plays eleven beats before the feast night; RCPI9158 plays eight beats before the crossing (`09` line 254).
  - Read literally, both end at "no shape", yet line 145 routes both to shape 2.

  Correction: add "where neither names a shape, go on to Q5."

The evidence lists at lines 142–149 match `09`'s status lines and `07`. Line 138, *"nineteen separate losing and near-miss stories match none"*, was not checked: the pack holds no routing record of the losers.

## 11_writing_rules.md

Clean. Every quote was found in the script it is attributed to: *"Gerry came for me…"* in RCPI9205; *"Inside Darian, Rhovan would not settle"* and the forty-miles line in RCPI8906; *"Cora slid the pin…"* in RCPI8853; and the others. The handover counts in habit 5 (6 + 1 + 2 + 1 + 1) match `01`. Both scan paths exist.

## 12_system_prompt.md

Every file and section it names exists under that name:

- `01`: *Where the handover falls*, *How the base ends*.
- `04`: *What an opening is checked for, between people*.
- `10`: *When no shape matches*, plus the two evidence states.
- `09`: *What every winner of this shape does*, *Where its winners differ*, *The listener*, *Who stands where*, *Leaving the stage*, *Illustrative paths*, *The turn*, *The handover*, *What breaks it*, *Not a fault on this show*, *An example path*.
- `07`: the manner section.

It carries routes only: no character names, script codes or shape names. The output format describes fields and carries no prohibitions.

- **should fix** — line 84: *"Otherwise, where no beat carries one, report it as a failure…"*; line 88: *"Where the handover cannot be found, ask: …"*. Both wait for the tool to admit that something is absent (lesson 26). Correction:
  - Line 84: "Name the beat that carries the turn, quoting it, and say whether it falls at the stage the shape's *The turn* section gives."
  - Line 88: "Name the last beat before the base text begins, quoting it."

---

## Across files

- **A1 — must fix — the Heat** (`09` line 746 against `02` line 74, `07` line 400 and the bible lines 200 and 365). One file calls RCPI8622's heat and the mother's herbs invented; three call them the show's, held back to ch 48. Fix in `09`, as above.
- **A2 — should fix — where the base's first turn is.**
  - `01` lines 12–19 and `10` line 7 put it in scene 5, the wolf's *"Recognition. Possession. Mine."* `01` reads the scene-4 gaze as the nearest earlier moment, when *"no one has taken her side yet"*.
  - `09` shape 7, line 1133, calls the turn *"Darian's gaze landing on her and her pheromones going quiet at the end of scene 4, and his wolf's … in scene 5"*.
  - `09` shape 9, lines 1433 and 1491, marks the scene-4 doorway as *"THE TURN"*.

  Correction: in `09`, "the base's first turn is his wolf's claim in scene 5; his gaze at the end of scene 4 leads into it."
- **A3 — should fix — "our mate" first in base scene 12**, not 16 (`02` line 89, `03` lines 43–44, `05` lines 56–57; source `13` line 317).
- **A4 — must fix — the scar's origin and the scar kept open.** `05` and `09` place both inside the window; `07` lists them as *Ahead of the show*. Fix in `07`, as above.
- **A5 — must fix — Darian's wolf claiming her before the base** (`09` shape 1 line 137 and header lines 27–30, against shape 8 line 1259). Fix as above.
- **A6 — must fix — a Darian-side last beat into scene 1** (`09` shape 1 line 151, against shape 6 line 974). Fix as above.
- **A7 — should fix — Marc after the ball** (`03` line 70 and `09` line 637, against the bible line 206).

**Lessons:** beyond the items above, no breach was found.

- Lessons 4, 7 and 8: statuses give CPI and spend; near-copies are counted as one, and the cited loser groups were checked as separate openings.
- Lessons 15 and 27: fix-derived TAB paths are listed as not carried (lines 975 and 1274).
- Lesson 19: no file records what it used to say.
- Lesson 22: `05` is not used to grade an opening.
- Lessons 24 and 25: `12` carries routes only, and its output format has no prohibitions.
