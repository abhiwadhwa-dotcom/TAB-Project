# Review — round 2 — Lunar Curse knowledge files

Reviewer: fresh (did not write the files, did not review round 1). Sources used: the files themselves, `13_base_text.md`, `story_bible/story_bible.md` (by search), `inputs/chapters_001_020.txt` (by search), `inputs/RCPI8622.txt`, `pipeline/beat_evaluator/LESSONS.md`.

Each finding: the line quoted, what is wrong, the source, the correction. **must fix** = wrong, contradicting, or breaks a lesson. **should fix** = overlap or clarity.

---

## 09_opening_shapes.md

### Shape 5 — The night before the ball

**F1 — must fix (wrong about the show's evidence; contradicts its own file).**
Line 834: *"The watcher stays unseen and unnamed in the opening, and nothing after the handover says the scent was Darian's."*
Wrong. The winner's own script names it as the same scent when Darian arrives: `inputs/RCPI8622.txt` lines 171–174 — *"But then something happened that I will never forget for as long as I live. / A new scent cut through the air. / Cedar. Cold mint. Rain on stone. / I knew that scent. I'd smelled it last night, through my bedroom window…"*. `07_winning_openings.md` (RCPI8622, *Hands over*) says the same: *"Darian's arrival scent is the cedar-and-cold-mint scent from the window, named as the same scent."* The same shape's own stage text, line 770, also says so: *"Only the script's retelling of the base, after its handover, says the scent was Darian's."*
Correction: line 834 to read *"The watcher stays unseen and unnamed in the opening; only the script's own retelling of the base, after the handover, names the scent as Darian's."* Note the consequence for a writer who hands over to the base's own text: the base never pays the scent off (13, scene 4 has *"a scent of pure power"*, not cedar and mint), so the watcher thread is left for the base to answer only by implication — say so in the handover section.

**F2 — must fix (contradiction inside the entry).**
Line 783 (Handover stage, *True to the show*): *"A writer who hands over to the base's own text inherits scene 2 as written. *The example path below is edited to fit it.*"*
Line 834 (example path): *"RCPI8622's own beats, unedited."* and the table's beats 3–7 keep Cora as a kind false friend who brings Marc's promise as news.
The two cannot both hold. The base's scene 2 has Cora as a known tormentor and Marc's promise made to Merida's face (`13_base_text.md` scene 2, quoted at line 783 itself; `01` scene 2, *treated as familiar: Cora, a known tormentor*). An opening built on the unedited path and handed into the base's own text gives the listener a kind Cora on the eve and a long-standing tormentor at the doors with no turn between.
Correction: decide one. Either (a) delete *"The example path below is edited to fit it."* and add to the handover section that a writer handing into the base's own text must retell scene 2 (as RCPI8622 did) or meet scene 2's list — with the item-by-item check against scene 2's *What it takes for granted* added; or (b) keep the path unedited per lesson 15 and move the warning into *What breaks it* as a base requirement. Option (a) keeps the winner's path unedited, which lesson 15 needs.

**F3 — should fix (clarity).** Line 713: *"Read from its one winner, RCPI8622 (`07`; `07`)."* The doubled citation is a slip. Correction: *"(`07`, RCPI8622)."*

**F4 — should fix (status states only half its source's record).** Line 703 says *"The same opening ran twice more and lost (NCPI9048, $14.66; RCPI9044, $6.03)"* but line 818 says *"No losing story sits on this shape: NCPI9048 is the winner's own opening run again with the same PS."* RCPI9044 is not mentioned at 818. Correction: name both re-runs at 818 (or say why RCPI9044 is excluded). See also F-X3 under *Across files*: `10`'s two evidence states report this shape as plainly *won* with no mention that the same story lost twice.

### Shape 1 — Darian on his way

**F5 — must fix (citation does not support the claim).** Line 101: *"The show has no seers (`02`)."* `02_world_rules.md` says nothing about seers either way. A search of `inputs/chapters_001_020.txt` and `story_bible/story_bible.md` for "seer" returns no hit, so the claim may be true, but `02` is not its source. Correction: cite the story bible (or add the rule to `02` — e.g. under *Rules the show introduces later* or a new line "No seers appear in the first 100 chapters (story bible)") and cite that.

**F6 — should fix (count unclear).** Line 140: *"What stirs in her is held back to ch 58 (`05` table). Seven winners hint at it and none names it."* The shape has four winners; "seven" must be a count across all eleven, unstated and unchecked here. Counting the turns and stirs named in `09` itself: RCPI8906 (*"Not yet"*), RCPI8929 (*"Something was waking"*), RCPI8857 (thread beneath her ribs), RCPI8853 (*"Walk."*), RCPI8932 (*Remember this*), RCPI8942 (*"Chin up, little moon."*), RCPI8622 (*something stirred*) = seven, across shapes 1–5. Correction: *"Seven of the show's eleven winners, three of them in this shape, hint at it and none names it."* (Lesson 32: state what was counted.)

**F7 — should fix (beat cited does not carry the item).** Line 167: *"beat 1: seven years as the runt."* Beat 1 of the example path (line 200) says *"The golden girl cursed at sixteen is now the runt who scrubs the streets"*; the "seven years" is in beat 2 (*"Something in Merida that has been on its knees for seven years stands up"*). Correction: *"beats 1–2."*

### Shape 2 — A rite turned against her

**F8 — should fix (lesson 7: near-copies counted as one).** Line 367: *"(Confirmed in 2 separate losing stories: RCPI9177 b1, b9–10; RCPI9233 b5, b7.) The two are worded closely and may share a writer."* A fault is "confirmed" only on two separate stories; the line itself raises doubt that they are separate. Correction: run the near-copy check (`pipeline/beat_evaluator/tools/near_copies.py`) on the pair and state the result; if they are one story the fault is *seen once*.

**F9 — should fix (source cited says something narrower).** Line 294: *"The pin is her grandmother's in the script — the grandmother is held back to ch 58–60 (`05_true_to_show.md`), so a writer keeps it nameless."* `05`'s table holds back *"Her grandmother Veronica knew, and the Fae"* — what she knew, not her existence; `03` lists Veronica under *Later arrivals* (ch 58–60). The chapters 1–20 have no mention of a grandmother (search: no hit), so the conclusion holds, but the cite should be `03`, *Later arrivals*, not `05`. Same wording in `11` (see below).

### Shape 3 — A sign before the ball

**F10 — must fix (lesson 7: near-copies counted as separate winners).** Line 457 names the source winners *"RCPI3963/RCPI4013 and RCPI4093"* — the slash marks RCPI3963 and RCPI4013 as one story. Yet line 470 says *"all three source winners make it (RCPI3963 b12, RCPI4013 b16, RCPI4093 b14)"* and line 522 says *"FITP-T2's source winners (RCPI3963, RCPI4013, RCPI4093) count as winners of the shape."* Correction: *"both source stories make it (RCPI3963/RCPI4013 b12/b16, RCPI4093 b14)"*; at 522, *"FITP-T2's two source stories (RCPI3963/RCPI4013, RCPI4093)"*.

**F11 — should fix (attribution).** Line 465: *"the Goddess's side gives her a sign within the base ('Soon.', `01` scene 9)"*. `01` scene 9 says only that *"in a flash of lightning [she] seems to hear a voice"*; the base does not attribute it to the Goddess. Correction: *"the base gives her an unattributed voice, 'Soon.' (`01` scene 9)"* — the wording the other shapes already use (lines 140, 336, 622).

### Shape 6 — The answered prayer

**F12 — must fix (lesson 6; contradicts the section's own heading).** Lines 1017–1020, under *"Not a fault on this show — a winner of this shape does it"*: *"This show's own winners of other shapes make two more of the base's moves: Hearing that Darian might come. RCPI8929… Darian senses her, dreams of her, or his wolf names her before the handover. RCPI8857 b3… RCPI8906 b5… RCPI8932 b8… RCPI8622 b8–9."* Lesson 6: a move is cleared only by a winner *of that shape*, on this show or the shape's source show. Winners of shapes 1, 3 and 5 do not clear a move for shape 6. Listing them under this heading tells the tool these moves are not faults in shape 6.
Correction: remove the two bullets from this section (they can stay in the build record). If they are kept anywhere in the entry, put them under *Where its winners differ* as "seen in other shapes' winners", not under *Not a fault*.

### Shape 7 — The ending told first

**F13 — should fix (contradicts `09`'s shared rule as worded).** Line 23–25 (*What they share*): *"Every shape hands over … always before his eyes land on her … In none does Darian reach her inside the opening."* Shape 7's last beat (line 1141, 1177): *"the moment named and cut off — his eyes finding her on the ballroom floor"*, and its first line declares *"the future Werewolf King claimed her"*. The opening tells the turn in narration, then hands over at scene 1. That is the source arc's design and can stand, but the shared rule as worded says the opposite, and `10`'s *When no shape matches* (lines 125–128) repeats it as a thing that holds for every winning opening. Correction: add to *What they share* "— shape 7 names that moment in narration and holds it back; nothing is played" (and the same qualifier in `10`).

### Shape 8 — What was taken from her

**F14 — must fix (lesson 7 / lesson 6: evidence counted by script, not by story).** Line 1183: *"rests on 11 winning scripts there; whether any two of them are near-copies is not settled."* and line 1193 *"the source does not say how many separate stories these are"*. Items then rest on *"all eleven"* (items 6–8, lines 1200–1202; paths at 1271–1273). Lesson 7: every count of evidence is a count of separate stories. Correction: run the near-copy check on the eleven TAB scripts and restate each count as separate stories; until then, replace "all eleven" with "all eleven scripts (separate-story count not yet checked)" so the tool does not report eleven stories.

**F15 — should fix (overlap / heading).** Line 1322: *"This show's own winners of other shapes also leave Darian out of the body of the opening: RCPI8983, RCPI9205 and RCPI9158 (shape 2), RCPI8942 (shape 4)."* Sits under *Not a fault … a winner of this shape does it*; same issue as F12, weaker because the move is also cleared by five TAB winners above it. Correction: delete the line or move it out of the section.

### Shape 9 — The stolen keepsake

**F16 — should fix (clarity).** Line 1429: *"Level with her, not ahead. (RCPI3256.) … On this show that needs an opening that does not retell the base's first line."* The example path retells scene 4's first line (beat 10) and hands over later, so a writer cannot tell what "the base's first line" means here or how the path meets it. Correction: name the line meant (scene 1's *"I never imagined an Alpha would choose me."*, which tells the listener an Alpha chooses her) and say that an opening level with her must hand over past it — i.e. inside scene 4 — as this example does.

### Clean in `09` on these points
- Every from-this-show example path is a winner's own beats (lesson 15) — clean except F1–F2 for shape 5.
- Borrowed shapes 6–9 each name their source scripts, are marked not yet run here, and list what every source winner had that the rebuild changes (lesson 14) — clean.
- Moves pointing at her wolf, the Wolf Queen, the curse's nature, or a keepsake's power are cut and listed *Not carried over* (lesson 23) — clean in shapes 1, 3, 6, 7, 8, 9.
- Fix-derived paths are not carried (lesson 15): shape 6 line 970, shape 8 line 1274 — clean.
- Handover lists: each shape's last beat covers its merge scene's five items in `01`; checked for shapes 1, 2, 3, 4, 6, 7, 8, 9 — clean. Shape 5 handover is clean against scene 1's list but not against scene 2 (F2).

---

## 01_base_anchors.md

**A1 — must fix (wrong about where the winners hand over; disagrees with `07`, `09`, `11`).**
Lines 27–29: *"most at "But then something happened that I will never forget for as long as I live.", a quarter of the way into the base, the rest a few lines either side of it."* and lines 46–48: *"most winners at "But then something happened…", one a few lines after it."*
The winners' handovers as `11` §5 (lines 88–103), `09` (lines 158, 345) and `07` (RCPI8853, *Hands over*) record them: six at *"But then something happened…"*; RCPI8929 a few lines after; RCPI8853 one line before, at *"It was over."* (`13_base_text.md` line 142, the line before 143); RCPI8932 and RCPI8942 at scene 4's first line, the boot (base position 0.18, not "a few lines" from 0.25); RCPI8622 at scene 1. "The rest a few lines either side" is wrong for three of the eleven.
Correction (lines 27–29): *"six at "But then something happened…", RCPI8929 a few lines after it and RCPI8853 one line before it; RCPI8932 and RCPI8942 at scene 4's first line, the boot; RCPI8622 at scene 1."* Lines 46–48: add *"one a line before it (RCPI8853, "It was over.")"*.

**A2 — should fix (clarity: who is "Beta Gabriel").** Line 106 (scene 6): *"Darian orders Beta Gabriel to make preparations and leaves."* Beta Gabriel is Merida's father (`13_base_text.md` line 225: *"Beta Gabriel. I will return tomorrow to claim your daughter as my wife. Make the necessary preparations."*); scene 11 (line 126) names Darian's own Beta as Jeffery. A reader of the scene list can take Gabriel for Darian's Beta. Correction: *"Darian orders her father, Beta Gabriel, to prepare for his return tomorrow, and leaves."*

**Clean:** the five *What it takes for granted* items for scenes 1–4 each carry a base quote that matches `13`; the merge-point reasoning (first turn in scene 5, first quarter ending inside scene 4 — *"But then something happened…"* sits at line 143 of 579) holds; *How the base ends* matches `05` (ch 6).

---

## 02_world_rules.md

**Clean** on the points checked: *"Mystic Force (the base, scene 20)"* (`13` line 449), *"Randalf (scene 23)"* (`13` line 481), *"A rejected she-wolf belongs to no one … (base, scene 6)"* (`13` line 199: *"That means she belongs to no one."*), Darian finds her by scent (`13` line 327). One gap: it carries no line on seers, which `09` line 101 cites it for (F5).

---

## 03_characters.md

**Clean** on the points checked: Merida the youngest daughter, Gerry, Monique and Mabel older (story bible lines 9, 18, 202, 204); silver-white hair and violet eyes (`13` line 175); Wendy green-eyed (`13` line 206); Darian's golden eyes (chapters line 98); Azul *"the only person in that entire house who ever protected me"* (chapters line 640); *"I am not some object to be passed around"* (chapters line 148); Rhovan's *"our mate"* in scenes 16 and 23 (`13` lines 401, 479 — it also appears in scene 12, line 317, which the file need not list).

---

## 04_relationships.md

**D1 — should fix (overstates what scene 3 assumes).** Lines 71–72: *"one that hands into scene 3 or 4 leaves her already facing his rejection (scene 3) or already rejected (scene 4)."* `01` scene 3 (line 87): *"she remembers his promise and does not know he has chosen Cora"*; its first line is *"Marc?"* — the rejection is scene 3's own content. Correction: *"one that hands into scene 3 leaves her face to face with Marc, still holding his promise, having just seen his hand on Cora's back; one that hands into scene 4 leaves her already rejected."*

**Clean** otherwise: the *What must be true* items match `01` scenes 1–4.

---

## 05_true_to_show.md

**Clean** on the points checked: the forced marriage, the purple moon, the voice (`01` *How the base ends*); the held-back table agrees with `03` (Valmora ch 58/70, sacrifice ch 50, Veronica ch 58–60). It is built for facts and states that an opening is not graded on it (lesson 22) — clean.

---

## 06_show_prose.md

**E1 — must fix (count wrong).** Lines 9–10: *"The openings sit inside the show's range on four habits and outside it on one: they ask far fewer questions than the episodes do."* The file measures six habits (§1–6 and the table, lines 70–75), so four plus one leaves one unaccounted for. By medians, five sit inside the episodes' range and one (questions, 4.3 against 5.3–11.6) below it. By ranges, the openings also run past the episodes on short sentences (to 30% against 23%), em-dashes (to 1.3 against 0.0) and ellipses (to 7.4 against 0.7). Correction: *"On five of the six habits the openings' median sits inside the episodes' range; on one, questions, it sits below it."*

**Clean:** tool paths exist (`beat_evaluator/tools/prose_scan.py`, `pipeline/beat_evaluator/tools/prose_scan_show.py`); the voice paragraph agrees with `09` (RCPI8929 third person throughout); *DARIAN'S POINT OF VIEW* headings are in the chapters (line 891).

---

## 07_winning_openings.md

*Not read in full within the call limit:* read lines 1–29 (header and the manner section), 214–252 (RCPI8853), 375–410 (RCPI8622) and every heading. The rest was not reached.

**J1 — should fix (another show showing through, unmarked).** RCPI8853 *Hands over* and beat 5: *"Cora's gang beat her in a corridor and tear her dress (… Cora calls her 'Talia')"* / *"slap her (calling her 'Talia')"*. Talia is TAB's heroine; the script carries a slip from the skeleton it was written on. The file records it without saying so, and the tool reads the other ten openings for craft. Correction: mark it once — *"('Talia' is a slip carried from the TAB skeleton; the show's name is Merida)"*.

**Clean** in what was read: the manner section names one winner and says what is taken from it (the section `12` routes to exists); the eleven are stated as separate stories; the base's own win (NCPI5886, $4.33 on $298.91) is given and agrees with `09` shapes 6–8.

---

## 10_shape_routing.md

**G1 — should fix (describes shape 8 as reaching the ball).** Q3, lines 57–59: *"the ball comes last, with Darian's side given a scene of its own before it."* Shape 8 hands over at scene 1, before the ball (`09` lines 1286–1288: *"Merida goes toward the doors of the Lunar Ball"*); its example path never reaches it. Correction: *"the opening ends as she goes to the ball, with Darian's side given a scene of its own before it"* — adding, if meant, *"or runs on through it"* for the losers `09` line 1299/1305 routes here.

**G2 — should fix (status narrower than its source).** Lines 110–112 put shapes 2, 3 and 5 under *Won on this show* with nothing more. In each, the winning story also lost when run again: `09` line 224 (RCPI9397, $6.58), lines 419/522 (RCPI9119), line 703 (NCPI9048, $14.66; RCPI9044, $6.03). Near-copies are one story (lesson 7), so each story's record is mixed, and the tool reports evidence only *"in one of `10`'s states"* (`12` line 150). Correction: add to that line *"— for shapes 2, 3 and 5 the winning story also lost when run again; give the shape's status line"*.

**Clean:** the nineteen no-shape stories (line 131) match `borrowing/routing_test.md` lines 76–80; the routing of RCPI8853 holds against `07` (the pin is ripped away at b10 and she does not go after it, so Q7 is No and Q8 names shape 2). Overlap: Q1–Q8 separate every pair of shapes; the closest pair, shape 2 (RCPI8853) and shape 9, both have Cora take something before the rejection, and Q7 states the one thing that separates them.

---

## 11_writing_rules.md

**H1 — should fix (wrong source; a criterion in two files).** Lines 39–40: *"(RCPI8853 names the grandmother; `09`, shape 2, keeps her nameless, since she is held back)"*. The grandmother is a later arrival (`03`, *Later arrivals*, ch 58–60; no mention in chapters 1–20); `05` holds back what she knew, not that she exists. And the rule about what a writer names belongs to `09` (shape 2, line 294), restated here (lesson 20). Correction: keep *"(RCPI8853)"* and drop the rest of the parenthesis.

**Clean** on the counts checked against the scripts: Cora given her title at her first appearance in six winners (RCPI8929 line 19, RCPI8900 line 68, RCPI8983 line 66, RCPI9205 line 87, RCPI8853 line 32, RCPI8932 line 17) and brought in on the act in the four named; Marc by title in nine, with RCPI8929 and RCPI9158 as stated. §5's handover groups add to eleven and agree with `07` and `09`. Rules are stated as what winners do, with exceptions named (lesson 17) — clean.

---

## 12_system_prompt.md

**I1 — must fix (asks for a field no file supplies).** Line 191 (Part 6): *"The losing stories behind the fault, what each did at this point, and its CPI"*. No knowledge file carries a losing story's CPI: `09`'s fault lines give codes and beats only (e.g. lines 175–177), and `07` holds winners only. Line 8 tells the tool *"never reason from memory"*, so the field can only be filled by invention. Correction: either add CPI and spend to each losing story where `09`'s *What breaks it* names it, or change Part 6 to *"…what each did at this point, named by its code as `09` gives it"*.

**Clean:** every file and section it routes to exists under that name (`10` *When no shape matches*; `09` *What every winner of this shape does*, *Where its winners differ*, *The listener*, *Who stands where*, *Leaving the stage*, *Illustrative paths*, *The turn*, *The handover*, *What breaks it*, *Not a fault on this show*, *An example path*; `01` *Where the handover falls*, *How the base ends*, *What it takes for granted*; `04` *What an opening is checked for, between people*; `07` *The opening the writing takes its manner from*; `13`). It carries no story content, script codes, character names or shape names (lesson 24). Its output format describes fields only, with no prohibitions (lesson 25). No instruction waits for an admission of absence (lesson 26). The PS is set aside (lesson 21); a submission that is one of `07`'s openings is left out of its own evidence (lesson 9).

---

## Across files

**X1 — must fix.** Where the winners hand over: `01` (A1) disagrees with `07`, `09` and `11`. Fix in `01`.

**X2 — should fix (lesson 13 / `FILES.md`).** `pipeline/beat_evaluator/FILES.md`: *"every *True to the show* line in `09` cites `02`, `03`, `04` or `05` with a chapter."* Many cite `01`, `07` or `13` instead — e.g. `09` line 741 (`13`, scene 4), lines 754 and 769 (`07`), line 783 (`13`, scene 2), line 270 (`07`). Correction: either cite the `02`–`05` line for each fact, or amend `FILES.md` to allow base citations (`01`/`13`) — a decision for the build, not a silent drift.

**X3 — must fix (lesson 6), shared by F12 and F15.** Two *Not a fault* sections (shapes 6 and 8) clear moves by citing winners of other shapes. Fix both in `09`.

**X4 — the scent thread (F1/F2).** `07` (RCPI8622) and `09` line 770 say the script names the scent as Darian's after the handover; `09` line 834 says it does not. `07` and the script are right.

**Clean across files:** no file carries edit history or dates (lesson 19; search for "corrected", "previously", "no longer", "round 1" finds only story uses of "used to"); the pack has no `08` (lesson 21); borrowed items carry their source scripts and *not yet run here* (lesson 14); the base-run record (NCPI5886 won; RCPI5668, RCPI5687, RCPI5927 lost) agrees between `07`, `09` and `losers.json`.

---

## Not reached within the call limit

- `07_winning_openings.md` beyond the parts listed above.
- `story_bible.md`, `chapters_001_020.txt` and `13_base_text.md` were searched for each fact checked, not read in full.
- `winners.json` was not opened; RCPI9205's flowers against routing Q7 were not checked.
- Whether each loser cited as *confirmed* in a fault is a loss (over $6 at $50+) rather than a near-miss (lesson 4) — no CPI for losers is in the knowledge files (see I1).

## Tally

**Must fix: 9** — F1, F2, F5, F10, F12, F14, A1, E1, I1. (X1 repeats A1, X3 groups F12 with F15, X4 repeats F1–F2; none is counted twice.)
**Should fix: 17** — F3, F4, F6, F7, F8, F9, F11, F13, F15, F16, A2, D1, J1, G1, G2, H1, X2.
