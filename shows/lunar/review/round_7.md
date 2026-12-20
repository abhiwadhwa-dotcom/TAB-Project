# Lunar Curse: review, round 7

Files reviewed in full: 01, 02, 03, 04, 05, 06, 07, 09 (all 1,507 lines, read in seven parts), 10, 11, 12, and LESSONS.md.
Sources checked by search, not read whole: 13_base_text.md, chapters_001_020.txt, story_bible.md, and losers.json (three entries).

Each finding is marked **must fix** (wrong, contradicting, or breaks a lesson) or **should fix** (overlap, clarity).
Line numbers are the file's own.

---

## 01_base_anchors.md

**1. should fix. Lines 26–29 say the base text takes over at scene 1 for one winner, but that winner never uses the base's text.**
- **The line:** "the base's own text takes over late in scene 4 … eight at … one a few lines after it and one a line before it … ; one at scene 1."
- **Why it is wrong:** the one winner that hands over at scene 1 is RCPI8622, and it never follows the base's own text. Line 213 says so: "RCPI8622, which retells the base in its own words". So does 07 line 398: "The base begins at scene 1 retold in the writer's words … Scene 1's own first line is absent." By line 24's own definition (the handover is "the line from which the script follows the base's own text, in order, to the end"), RCPI8622 has no such line. Its handover is found by line 35's rule, by situation.
- **Correction:** replace "one at scene 1" with "and one (RCPI8622) retells the whole base in its own words, so its handover is read by situation at scene 1 (below)".

**Clean on these points.** Every scene's first line and summary that I checked against 13 matches:
- scene 4's first line (13 line 110);
- "Even I, the wolfless runt, knew that name." (13 line 155);
- the pheromones vanishing (13 line 158);
- "Beta Gabriel" (13 line 225);
- Rhovan's "our mate" in scenes 12, 16 and 23 (13 lines 317, 401, 479);
- her mother giving her Azul (13 line 491).

---

## 02_world_rules.md

**2. must fix. Line 24 states as a fact of the world that the curse took her wolf. The show says she has a wolf all along.**
- **The line:** "At sixteen the Lunar Curse took Merida's wolf and left a crescent mark on her shoulder".
- **What contradicts it:**
  - 02's own line 77: "Merida's wolf needed mating with her mate to wake (ch 58); a dormant wolf can stay hidden even from another wolf (ch 99)".
  - 03 lines 20–22: "that she has a wolf … revealed to her at ch 58".
  - The base's own words, 13 line 118: "when I turned sixteen, my wolf never came."
- **Why it matters:** a world-rules file that the tool writes from states as true what the show later reveals is false. It is the pack's reading, not a rule.
- **Correction:** "At sixteen Merida's wolf never came and a crescent mark appeared on her shoulder (ch 1; base, scene 4); everyone reads it as the curse taking her wolf. That her wolf is dormant is held back to ch 58 (`05`)."
- **Also in 09:** the same wording is copied at lines 276, 464, 615 and 755 ("At sixteen the Lunar Curse took her wolf"), and at 1080 ("no wolf, taken by the curse at sixteen"). Correct all five where they live. Lines inside 07's beat tables are the scripts' own words and stay.

**Clean otherwise.** "No seer" (line 37) agrees with the bible and with 07's reading of the RCPI8857 and RCPI8929 seers as invented. The Heat and brew rule (line 74) matches story bible line 365.

---

## 03_characters.md

**Clean.** Facts checked against their sources:
- Azul as "the only person in that entire house who ever protected me" is in ch 6 (chapters line 640).
- The poultry shed is ch 2 (chapters line 247).
- Gerry is the one who drags her to the coop (13 line 246, scene 8).
- "I am not some object to be passed around" is also in base scene 6 (13 line 201).
- Marc is mentioned again at ch 58 (bible line 206).

---

## 04_relationships.md

**3. must fix. Lines 78–80 state a handover check as true of every opening, but a winner fails it.**
- **The line:** "one that hands in partway into scene 4 has her being dragged toward the exit by her father, believing the night is lost."
- **The winner that fails it:** RCPI8929 hands in partway into scene 4 (01 line 29, "one a few lines after it"). Its father does not drag her:
  - 07 line 311: "her father does not drag her to the exit but orders her to kneel and apologise to Cora and Marc";
  - 07 line 338 (beat 22): "her father's hand has nearly forced her knees to the floor".
- **Lessons broken:** 17 (a rule is written as what winners do, with the winners it fails in named). Written this way, the check flags a winner.
- **Correction:** "Ten of the eleven winners that hand in partway into scene 4 have her … dragged toward the exit; RCPI8929 has her father forcing her to kneel, and hands over after the room has gone silent."
- **Also in 09, shape 1:** the same claim appears at line 143 ("her father has her by the arm") and line 165 ("with her father dragging her"). RCPI8929 is a shape-1 winner, so both lines need the same exception.

---

## 05_true_to_show.md

**Clean.** The held-back table agrees with the story bible:
- secret 4, Margaret's care: first hint ch 3, open at ch 100 (bible line 384);
- secret 13, the scar's origin: ch 14 (bible line 393);
- secret 48, the curse: hinted ch 58, open at ch 100 (bible line 428).

---

## 06_show_prose.md

**Clean.** The narration claims match the chapters:
- Darian tells his own sections in the first person from ep 2 under "Told from Darian's perspective." (chapters lines 105–106);
- the heading "DARIAN'S POINT OF VIEW" appears from ep 3 (line 263);
- Merida is told in the third person from ep 15 (line 1679);
- the base's "His eyes fell on me." (13 line 169).

The scan figures were not re-measured.

---

## 07_winning_openings.md

**4. must fix. Line 431 (RCPI8900's handover) says the base's text takes over at the curse passage, which contradicts the handover the same entry names.**
- **The line:** "Partway into scene 4: the base's own text takes over at the curse passage ('I should have felt angry. I should have felt shocked.' …) and runs word for word to 'my pheromones exploded.' Then twelve lines … retell the rest of the pheromone burst and the drag in the writer's words … From there the base runs to the end".
- **What it contradicts:**
  - The same entry's arrow, which names "But then something happened" as the handover.
  - 01 line 24's definition of the handover.
  - 07's own treatment of the same pattern in RCPI8906 (line 41): "the base's resignation passage … runs near word for word but is followed by the writer's own rewrite … so it sits inside the opening".
- **Risk:** a tool reading line 431 could set RCPI8900's cut at the curse passage.
- **Correction:** "Partway into scene 4, at *But then something happened…*. Before it, the base's curse passage runs word for word to 'my pheromones exploded.' and is then followed by twelve lines of the writer's own …, so it sits inside the opening."

**5. must fix. Line 87 lists a promise under *Ahead of the show* that the show already gives inside episodes 6–21.**
- **The line:** RCPI8983's *Ahead of the show*: "her mother's hands shake as she lights the last flame — a care the first episodes hint and the show never confirms by ch 100".
- **Why it contradicts:** lines 8–9 define *Ahead of the show* as "what it promises that the show holds back past episode 21". The hint is given inside the window:
  - 05 line 30: "Her mother's hidden care is advanced (ch 6, 8, 13)";
  - 09 line 296: "Her mother's care is hinted inside the first episodes";
  - 07's own wording: "a care the first episodes hint".
- **Correction:** drop the item from *Ahead*. If the line is kept, say that the window hints this care and never confirms it.

**6. should fix. Lines 313 and 358 list the mate bond as *Ahead of the show*, but 05 says it is not held back from the listener.**
- **The lines:**
  - RCPI8929, line 313: "The woman fate chose for him is Merida — his fated mate (§5 secret 2 …)";
  - RCPI9158, line 358: "Is Darian drawn to her as his destined bride … (§5 secret 2 …)".
- **What contradicts them:** 05 line 56: "The mate bond is not held back from the listener: the base itself has Darian's wolf claim her (scene 5) and call her 'our mate'". What 05's table holds back is the bond "as a bond both know".
- **Correction:** say what actually reaches ahead (a Seer telling Darian, or Merida being told). Otherwise move both items out of *Ahead*.

**Clean otherwise.**
- The eleven handovers agree with 01 and 11 (eight at "But then…", RCPI8853 at "It was over.", RCPI8929 a few lines after, RCPI8622 by situation).
- RCPI8853's "Talia" slip is disclosed at line 233.

---

## 09_opening_shapes.md

### Shape 1, Darian on his way

**7. should fix. Line 75 (winners' checklist, item 1) says Darian is in a scene of his own by the third beat. One of the four winners fails this.**
- **The line:** "Darian is on the page by the third beat, in a scene of his own … RCPI8900 b1–2 (his record, told from after the fact)."
- **Why it is wrong:** 07's RCPI8900 table has b1 as "The narrator opens from after the fact", b2 as "Darian's record", and b3 as "The liars", all narrated. His first scene is b4, in the car.
- **Lessons broken:** 17.
- **Correction:** name RCPI8900 as the winner whose first scene of his comes at b4, after three narrated beats.

**8. should fix. Line 79 (item 5) cites a winner whose next blow does not follow from her answering back.**
- **The line:** "Merida answers back once before she is broken, and the next blow is worse for it … RCPI8857 b13 ('I'm not here for you, Cora,' and then she sees Marc's hand on Cora's back)".
- **Why it is wrong:** in RCPI8857, seeing Marc with Cora (b13) and the rejection (b14) are not a punishment for answering back (07 beats 13–14).
- **Correction:** name RCPI8857 as the winner where the answer back carries no cost of its own.

The RCPI8929 exception at lines 143 and 165 is covered in finding 3.

### Shape 2, A rite turned against her

**9. should fix. Line 253 (item 9) overstates what all four winners do.**
- **The lines:** line 243 says "every item below holds in all four". Item 9 reads: "Her pheromones burst, the crowd calls her shameless, and her father drags her toward the way out."
- **Why it is wrong:**
  - RCPI8983 b13: "the hall recoils, and her father snarls that the dead don't do that";
  - RCPI9158 b13: "the whispers say she is doing it on purpose".
  - In neither does the crowd call her shameless.
- **Correction:** "the room turns on her", or name the two winners where no one says shameless.

### Shape 5, The night before the ball

**10. must fix. Line 800 says a scene-1 handover that conflicts with scene 2 "is read against scene 2's list", but no file says how to run that check.**
- **The line:** "Such an opening either retells scene 2 in its own words, as RCPI8622 did, or is read against scene 2's list (`01` scene 2)."
- **Why the check never runs:** 01 lines 40–42 read a scene-1 handover against scene 1's list only, and 12 lines 86 and 94 check only the merge scene's list.
- **What the shape sets up against scene 2:**
  - Item 3 (line 734) and *Not a fault* (line 845) have Cora bring Marc's promise as news.
  - The base text a writer then hands into says the opposite. Scene 2 has Marc make the promise himself, "He'd looked me in the eyes and told me" (13 line 52), and Cora as a long-standing tormentor, "Cora and her friends had already made my life at the Academy a living hell" (13 line 48).
- **Correction:** put the check in this shape's *Handover* section as items. For example: "Scene 2, which follows, takes for granted that Marc made the promise to her face and that Cora has always tormented her; an opening that hands to the base's own text leaves both standing". Alternatively, add a case to 01's "Where the handover falls" that 12 already reads.

**11. must fix. Line 758 says her mother's bitter herbs are the show's. The show's sources do not support it.**
- **The line:** "Her heat starting the night before and her mother's bitter herbs are the show's, held back to ch 48".
- **What the sources say:**
  - 02 line 74 gives "a bitter herbal brew cuts the scent by about half (ch 48)", with no mother.
  - Story bible line 365 says the same.
  - The bible's only herbs of Margaret's are for sealing the scar (line 200, ch 2).
- **Correction:** "a Heat and a bitter brew against it are the show's, held back to ch 48; her mother giving her the brew is the winner's own."

### Shapes 6 and 8, The answered prayer and What was taken from her

**12. should fix. Shapes 6 and 8 overlap, and neither names the other as a neighbour (lines 876 and 1199).**
- **What both have:**
  - both are borrowed;
  - both hand over at scene 1 with her still hoping for Marc;
  - both have the curse at sixteen and the years after it;
  - both hold one private want, Marc's promise, together with a prayer to the Goddess (shape 6 beats 13–14; shape 8 beat 6);
  - both give Darian only through his father's order, wanting no wife (shape 6 beat 17; shape 8 beats 7–8);
  - neither has a turn of hers.
- **What separates them:** shape 8 plays the taking and the years as scenes (10 Q3) and cuts twice to Darian's side. Shape 6 tells the years in a line and plays a hunt and a prayer at a shrine (10 Q4b).
- **Correction:** add each shape to the other's neighbours paragraph, with that separator.

**13. should fix. Lines 872 and 1195 count runs of one text as separate losses, in status lines where the base's record says nothing about the shape.**
- **The line (both status lines):** "The base itself, run with no opening, won once (NCPI5886) and appears among the losers three times (RCPI5668, RCPI5687, RCPI5927)".
- **Why it is wrong:**
  - These are runs of one text, so the count goes against lesson 7.
  - Neither shape rests on the base's record.
- **Correction:** drop the sentence from both status lines, or say "the base alone is one story: it won once and lost on three other runs".

### Shape 8, What was taken from her

**14. must fix. Line 1330 counts scripts, not stories.**
- **The line:** "Not naming what the night will cost her as her death. Nine of the eleven scripts do not, from all six stories."
- **Lessons broken:** 7.
- **What the file's own record shows:** line 1255 names the two that do name her death, RCPI3251 and RCPI3298. Both are runs of the envelope-and-orphanage story.
- **Correction:** "Five of the six stories never do; the envelope-and-orphanage story does in two of its four runs (RCPI3251, RCPI3298) and not in the other two."

**15. should fix. Line 1320 counts RCPI9079 and RCPI9080 as separate stories without showing they are.**
- **The line:** "Confirmed in 3 separate losing stories: RCPI8879 b8, RCPI9079 b4, RCPI9080 b4".
- **Why it needs showing:** the two run the same sequence in losers.json. Both open on her father's public pride, carrying her on his shoulders (b1). Both reach the sixteenth-birthday rite (RCPI9079 b2, RCPI9080 b3), send her to a blind grandmother (b4), and have her father bring her back (b5). Both ran PS 3.
- **What the file does elsewhere:** for the pack-link fault it reads the two stories side by side and says why they are separate (line 376).
- **Correction:** give that reading here. If they are one story, the count becomes 2, and the fault is still confirmed.

### Shape 7, The ending told first

**16. should fix. The example path ends on an ellipsis that the shape's own path advises against.**
- **The line:** beat 9 (line 1189) ends "*…on the ballroom floor…*".
- **What contradicts it:** the stage's own path, line 1139: "The trailing off … departs from this show's prose, where a thought ends rather than trails away (`06`); a full stop holds the moment back as well". Also 06 habit 6.
- **Correction:** end beat 9 on a full stop. Otherwise, mark the ellipsis as the source's move.

### Shape 9, The stolen keepsake

**17. should fix. The example path's last row (line 1507) has two empty columns.**
- **The line:** "| base **— THE TURN** | A scent of pure power … | | |".
- **Lessons broken:** 30 (every beat table has three columns).
- **Correction:** move the base's turn out of the table into a sentence under it, or fill both columns.

**Clean on these points.**
- **Handover:** every shape's handover list, set against 01's list for its merge scene, accounts for every item (point 5). The one gap is finding 10.
- **Borrowed items:** each names its source scripts, is marked as not yet run here, and lists the moves that point at what the show holds back as *not carried over* (lessons 14 and 23).
- **Paths from fixes:** the three paths built from fixes for losing scripts are listed as not carried (lines 987 and 1286, lesson 15).
- **Base faults:** they are repeated word for word in every shape that hands over in scene 4, and the same evidence is cited in each.

---

## 10_shape_routing.md

**Clean on routing.** I ran Q1–Q8 by hand on each of the eleven winners' beat tables in 07, and each lands on the shape line 147–151 gives it:
- RCPI8622 at Q4a;
- RCPI8942 at Q2;
- RCPI8932 at Q6;
- RCPI8857 through Q4 to Q5;
- RCPI9205 and RCPI9158 through Q4 to Q8;
- RCPI8983 and RCPI8853 at Q8 (RCPI8853's pin is taken but not pursued, so Q7 is No);
- RCPI8906, RCPI8929 and RCPI8900 at Q5.

Each borrowed example path lands on its own shape (6 at Q4b, 7 at Q1, 8 at Q3, 9 at Q7).

**Not reached.** I did not recount line 141's "nineteen separate losing and near-miss stories match none".

---

## 11_writing_rules.md

**18. should fix. Line 21 opens with "every winner" and then names a winner that fails it.**
- **The lines:** line 21: "In every winner, each named person enters with what they are to Merida — in the same sentence or the next". Lines 36–37: "RCPI8853 is the one winner where the tie comes later".
- **Lessons broken:** 17.
- **Correction:** "In ten of the eleven winners …; in RCPI8853 Cora's tie comes a scene later."

**Clean otherwise.** The handover lines in section 5 agree with 01 and 07 (six plus two at "But then…", RCPI8853, RCPI8929, RCPI8622).

---

## 12_system_prompt.md

**Clean.**
- Every file it names exists.
- Every section it points to exists under that name: 09's "What every winner of this shape does", "Where its winners differ", "Illustrative paths", "The listener", "Who stands where", "Leaving the stage", "The turn", the *Handover* stage, "What breaks it", "Not a fault on this show" and the example path; 10's "When no shape matches" and its two states; 01's "Where the handover falls", "What it takes for granted" and "How the base ends"; 04's "What an opening is checked for, between people"; 07's manner section.
- It carries routes only, with no names, script codes or story content.
- The output format describes fields and contains no prohibitions.
- The upload list (01–07, 09–11, 13) matches the pack, which has no 08 (lesson 21).

---

## Across files

- **"The curse took her wolf":** stated as a rule in 02 line 24 and copied into five places in 09 (finding 2).
- **RCPI8929's kneel in place of the drag:** contradicted by 04 lines 78–80 and by 09 lines 143 and 165 (finding 3).
- **The scene-2 conflict a scene-1 handover inherits:** 09 shape 5 sends it to a check that no file runs; 01 and 12 read only the merge scene's list (finding 10).
- **Where the base takes over in RCPI8900:** 07 line 431 says it differently from 01 line 24 and from 07 itself (finding 4).
- **Another show showing through:** none found beyond what is already disclosed. That is RCPI8853's "Talia" (07 line 233); every borrowed item is told in this show's world, with its TAB source named.

**Totals: 7 must fix, 11 should fix.**
