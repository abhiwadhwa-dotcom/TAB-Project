# Review round 1 — the Beat Evaluator process against what was agreed

Sources: `prev_session.txt` (8–13 December) and `this_session.txt` (13–20 December), quoted with their timestamp lines. Process files are quoted with file and line.

Ten findings: 1 OVERRIDDEN, 4 CONTRADICTS, 5 MISSING.

---

## 1. OVERRIDDEN — borrowing still drops what the show holds back, which is the "true to the show" check the company process took out

**Conversation.**
- The earlier guard, 12 December: `===== ASSISTANT 2026-12-12T12:18` — "**The secrets timeline.** Does it give away something the show holds back, like her blood, her grandmother or the pendant? … **The payoff map.** Does it promise something episodes 6 to 20 actually deliver?"
- Overridden, 13 December: `===== USER 2026-12-13T08:17` — "if you mark most of winning scripts of TAB as not true to the show but those are working so then we should not keep it as it will limit the results of the tool". Then `===== ASSISTANT 2026-12-13T08:38` — "The company pipeline leaves this check out entirely."
- Evidence that the dropped material is what wins: `===== ASSISTANT 2026-12-13T09:04` — "her hidden nature showing: **77% of winners, about 40% of losers**".
- The assistant named this exact problem in the borrowing: `===== ASSISTANT 2026-12-13T09:46` — "The hidden-nature parts (her bloodline, her keepsake's power, changes in her body) I left out because the show holds them back. … So by leaving them out, I may have removed what makes downloads cheap, using a rule you had already downgraded."
- `===== ASSISTANT 2026-12-19T18:58` — "Left out for now: … the 'true to the show' check (it failed 28 of 32 TAB winners, so it was taken out of the company process)."

**Process.**
- `briefs/borrow_arc.md` line 26: "3. **The first episodes** (`05`). Does it lead the listener to expect something the first episodes give, or something the show holds back?" — one of "three guards" every element must pass (line 23), deciding keep / rebuild / drop.
- `LESSONS.md` line 29: "A move that depends on something this show lacks — a recognition its base does not deliver, **a power the show holds back** — is listed as *not carried over*".

**Correction.** Take "a power the show holds back" out of LESSONS 14, and take guard 3 out of the borrowing decision: a borrowed element that leads toward something the show holds back is kept, and that is noted beside it. Guards 1 (world rules) and 2 (the base) stay. Abhi's reply "no let's run it & check" (`===== USER 2026-12-13T10:05`) answered the question for BOAD only, so ask him once whether new shows keep these elements.

---

## 2. MISSING — a winner on any show protects a move. The fault test only checks this show's winners

**Conversation.** `===== ASSISTANT 2026-12-13T08:55` — "**a move only becomes a fault if no winner does it, on this show or on any show in the library.** … Winners from any show protect a move. Losers from one show can't condemn it alone." Abhi answered "yes" (`===== USER 2026-12-13T08:56`), and the rule test used it: "56 of the 57 are done by at least one winner, on Bride of a Dragon or on TAB" (`===== ASSISTANT 2026-12-13T09:04`). The later wording, "Keep a fault only when no winner of that shape makes the move" (`===== ASSISTANT 2026-12-19T19:01`), does not limit this to the new show's winners. For a borrowed shape, the source show's winners are winners of that shape.

**Process.** `briefs/fault_test.md` lines 11–13 give the helper this show's winners only (`<show>/openings/results/`, `07`). Line 25: "**Confirmed** — no winner of this shape commits it, and two or more separate losing stories do." `LESSONS.md` line 15: "A fault counts only when no winner of that shape makes the move". A borrowed shape has no winners on the new show, so any move two losers share is "confirmed" even when every source winner of the arc makes it.

**Correction.** Give the fault test the source show's winners of each borrowed shape (`<show>/borrowing/source_arcs/`). A move any of them makes goes under *Not a fault on this show*, naming the source winner. Add "on this show or the shape's source show" to LESSONS 6.

---

## 3. CONTRADICTS — candidate faults that no loser commits are kept as "untested". The agreed rule keeps a fault only when a loser commits it

**Conversation.** `===== ASSISTANT 2026-12-19T19:01` — "2. **Read the losers against those candidates.** Keep a fault only when no winner of that shape makes the move and at least one separate losing story does." The same message gives the reason: "Without them, 'what breaks' is only guesswork from the base and the shape, and nothing checks it." Abhi: "Yes" (`===== USER 2026-12-19T19:01`).

**Process.** `PROCESS.md` line 101: every candidate is placed as "**confirmed** …, **seen once**, **untested**, or **not a fault on this show**". `briefs/fault_test.md` line 27: "**Untested** — no winner and no loser commits it. It stays, labelled untested, because it comes from the base or the shape."

**Correction.** Either drop candidates no losing story commits from *What breaks it*, as agreed, or ask Abhi to agree to keeping them labelled untested. The process should not keep them without that agreement.

---

## 4. CONTRADICTS — the ad sheet was agreed as a CSV export, but the intake script reads only a JSON format

**Conversation.** `===== ASSISTANT 2026-12-08T13:48` — "For the numbers, a CSV export of the sheet is safer." `===== ASSISTANT 2026-12-13T08:06` — "**The ad sheet**, exported as CSV rather than linked." `===== ASSISTANT 2026-12-19T18:58` — "3. **The ad sheet as a CSV:** code, script link, spend, cost per download, which PS ran."

**Process.** `templates/show.json` line 21: `"ad_sheet": "inputs/<ad sheet>.json"`. `tools/check_intake.py` line 26: `d = json.load(open(S + cfg['inputs']['ad_sheet']))['values']`. This reads the Sheets connector's JSON, so a CSV the team exports will crash Step 0. (`PROCESS.md` line 17 says only "exported as a file".)

**Correction.** Make `check_intake.py` read a CSV (and keep JSON as an option), set the template to `inputs/<ad sheet>.csv`, and say "CSV" in `PROCESS.md` line 17.

---

## 5. MISSING — the landing episode is a fact only a person can give, but it is not on the intake list

**Conversation.** Abhi gave it for BOAD unprompted: `===== USER 2026-12-12T11:24` — "when user was landing at episode 6". For TAB the assistant had to ask: `===== ASSISTANT 2026-12-13T08:17` — "**Where does a downloaded listener land for each of TAB's three bases (ROF, FITP and Mating Ball)?**". Abhi answered at `===== USER 2026-12-13T08:18` — "FITP & Mating Ball at episode 11 … ROF at episode 22". So it can differ by base.

**Process.** `PROCESS.md` line 19: "Nothing else is asked for." But line 51 says to fill in "the landing episode and the window a new listener hears first", and `templates/show.json` lines 23–24 need it. `FILES.md` line 11 builds `05` "at the listener's landing episode".

**Correction.** Add "the episode a downloaded listener lands on, for each base" to *What a person gives* and to `check_intake.py`'s missing-items list. Otherwise the second ask that Abhi's "files at once" (`===== USER 2026-12-13T08:05`) rules out will happen anyway.

---

## 6. CONTRADICTS — near-misses have no spend floor. The last agreed position put them at $100+

**Conversation.** `===== ASSISTANT 2026-12-13T08:44` — "**$5 to $6:** near-misses. … All three buckets count only scripts with $100 or more of spend." The change at `===== ASSISTANT 2026-12-13T08:50`/`08:51` lowered the floor for **losers only**: "winners need $100 or more of spend, losers $50 or more."

**Process.** `tools/check_intake.py`: `elif cp is not None and L['win_cpi'] <= cp <= L['loss_cpi']: g = 'near-miss'`. This applies no spend test, so a $5.40 promo at $12 of spend is a near-miss and is fetched (Step 1) and read (Step 5). `PROCESS.md` line 19 does not state a floor for near-misses.

**Correction.** Use the $100 floor for near-misses in `check_intake.py` and state it in line 19, or ask Abhi.

---

## 7. CONTRADICTS — the instructions template contains an example

**Conversation.** `===== USER 2026-12-13T07:50` — "I hope prompt doesn't have any examples & have to pick from kb what is right or what is wrong". `===== USER 2026-12-13T08:11` — "system prompt mentioning the rules in it instead of directing".

**Process.** `templates/system_prompt.md` line 76: "Open thread count, inside the Listener state column, **e.g. "dread of what waits upstairs [threads: 2]"**." `LESSONS.md` line 41 says: "No story content … no examples." `PROCESS.md` line 110 checks only "no story content, no script codes, no names", so the example would pass Step 10.

**Correction.** Replace the example with a field description (for example, "the listener's state, then `[threads: N]`"). Add "no examples" to the Step 10 check.

---

## 8. MISSING — the standard layout dropped the stage-by-stage journey (enter, change, leave) agreed for both the protagonist and the listener

**Conversation.** `===== ASSISTANT 2026-12-13T09:28` — "1. **The heroine's journey through the stage** (how she enters, how she changes, how she leaves). … 2. **The listener's journey through the stage**, in the same three steps." Then: "**Keep:** heroine's journey, listener's journey, the sign a stage is done, who holds power, the turn, the handover, and illustrative paths". Abhi: "Yes" (`===== USER 2026-12-13T09:30`).

**Process.** `templates/shape_entry.md` line 30: "*The listener* — what they feel and want by the end of the stage." Line 31: "*<Protagonist>* — what she feels beneath what she does." Both are single states, with no entry and no change. (BOAD's own entries do carry the movement, e.g. `09_opening_shapes.md` line 326: "moves from … By the end …".)

**Correction.** Line 30: "how the listener enters the stage, how that changes, and what they feel and want by its end". Line 31: the protagonist in the same three steps.

---

## 9. MISSING — the library does not record which show proved each shape and where it failed

**Conversation.** `===== ASSISTANT 2026-12-13T08:06` — the library holds "**its opening shapes**, each saying which show proved it and where it failed"; Abhi: "yes you should" (`===== USER 2026-12-13T08:11`). `===== ASSISTANT 2026-12-13T08:53` — "**The library keeps a count.** Every borrowed item records which shows confirmed it and which flagged it."

**Process.** `library/README.md` has the columns "Show | Bases, and their curves | Shapes / arcs | Lessons it confirmed". Shapes are given as counts only ("5 shapes, 1 its own and 4 borrowed from TAB"). The per-show confirmation count exists only for *rules* ("Confirmed on"). `PROCESS.md` line 127 adds "its bases and curves, its shapes, and any rule it confirms". *Keeping it current* (lines 133–134) updates the show's own files, not the library.

**Correction.** Give each library shape a line saying which shows it won on and which shows' openings built on it lost. Add to *Keeping it current*: "a borrowed shape's first result is written into the library row of the shape's source show".

---

## 10. MISSING — the process was promised as one reusable command. It exists only as a guide

**Conversation.** `===== USER 2026-12-13T08:05` — "how can we make it possible where in human only gives you files at once that you ask for & everything at backed should be handled by the tool". `===== ASSISTANT 2026-12-13T08:06` — "**How I'd build it.** Package the process as one reusable command, with the instructions and checking scripts we've already written". Abhi: "yes you should" (`===== USER 2026-12-13T08:11`). The later restatements (`===== ASSISTANT 2026-12-13T08:51`, `2026-12-19T18:55`) list four parts and drop the command without saying so.

**Process.** `pipeline/README.md` and `PROCESS.md` are a written guide for "Anyone building a show's tool" (`PROCESS.md` line 7). There is no command or skill for it (`.claude/commands/` holds only beat-pair, check-merges, fetch-script, save).

**Correction.** Add a command that runs Steps 0–12 and stops only at the four checkpoints. Or tell Abhi that the guide replaces the command and get his agreement.

---

### Noticed in passing (not from the conversations)

The steps run in the wrong order. `briefs/fault_test.md` line 32 reads "every loser that the shapes' routing places on your shape", but routing (`10_shape_routing.md`) is built in Step 9, after the fault test in Step 8.

---

## Checked and carried correctly

- A person gives the base script, the first 100 chapters and the exported ad sheet, once (`===== USER 2026-12-08T11:51`; `===== ASSISTANT 2026-12-19T18:58`) — `PROCESS.md` lines 13–17.
- The tool finds the merge points from the base alone (`===== USER 2026-12-08T12:53`) — `PROCESS.md` line 15, Step 3.
- Merge point rule: before the first turn, and within the first quarter of the base (`===== USER 2026-12-12T12:41` "yes"; `2026-12-13T08:11` "25% of the base") — `LESSONS.md` 10, `briefs/merge_points.md`.
- Win under $5 at $100+; loss over $6 at $50+; $5–6 never decides a rule (`===== USER 2026-12-13T08:17`, `08:51`) — `PROCESS.md` line 19, `check_intake.py`.
- No after-download data (`===== USER 2026-12-13T08:11`) — `PROCESS.md` line 19, `LESSONS.md` 5.
- PS learning and PS writing deferred; a submitted PS is set aside (`===== USER 2026-12-13T08:11`) — `LESSONS.md` 21, `system_prompt.md` line 33.
- The story bible is built by the tool, and a person is involved only where it is critical (`===== USER 2026-12-13T08:11`) — Checkpoint 2.
- The "true to the show" check is out of the tool's verdict (`===== USER 2026-12-13T08:17`) — `LESSONS.md` 22, `pipeline/README.md` (see finding 1 for where it survives).
- The prompt carries routes only (`===== USER 2026-12-13T07:50`) — `LESSONS.md` 23, Step 10 (see finding 7 for the one example left in).
- Helper splits fixed once by the assistant (`===== USER 2026-12-13T08:17` "Yes that you can decide") — `PROCESS.md` lines 28–43.
- Four human checkpoints, with the story bible checkpoint narrowed as directed (`===== ASSISTANT 2026-12-13T08:06`, `2026-12-19T18:58`) — `PROCESS.md` lines 21–26.
- Losers test faults, add a fault only from two or more separate stories, and leave unexplained losses unexplained (`===== USER 2026-12-19T19:01` "Yes") — Step 8, `briefs/fault_test.md` (see findings 2–3).
- A fault a winner of the shape makes is not a fault (`===== USER 2026-12-13T08:52`) — *Not a fault on this show*.
- The faults in *What breaks it* come from the base and the shape, labelled by source (`===== ASSISTANT 2026-12-19T18:58`/`19:01`) — Step 7.3, `shape_entry.md`.
- Every show uses the same headings and the same standard layout (`===== USER 2026-12-13T09:30` "Yes") — `LESSONS.md` 13, `templates/shape_entry.md` (see finding 8).
- The winners' checklist sits in every shape and is borrowed and marked where needed (`===== ASSISTANT 2026-12-13T09:28`) — `shape_entry.md` line 15.
- Borrowed material is told in the new show's world, names its source scripts, and is marked "not yet run here" (`===== USER 2026-12-13T09:30`) — `LESSONS.md` 14, `briefs/shape_write.md`.
- Each borrowed shape's status names what every source winner had that it changes (`===== USER 2026-12-13T09:45`; `===== ASSISTANT 2026-12-13T10:05`) — `shape_entry.md` line 7, `briefs/borrow_arc.md` line 38.
- Illustrative paths come only from real winners, and none from fixes (`===== ASSISTANT 2026-12-13T09:28`) — `LESSONS.md` 15, `shape_write.md` line 24.
- The paths are used for fixes and for writing; a fix from no path is named as the tool's own (`===== USER 2026-12-13T09:43` "Do as you think is right") — `system_prompt.md` lines 190, 220, 249.
- The checklist is a description beside the verdict, not part of it (`===== ASSISTANT 2026-12-13T09:42`) — `LESSONS.md` 16, `system_prompt.md` line 93.
- Both evaluation and writing are covered (`===== USER 2026-12-19T18:55`) — `system_prompt.md` "Writing the opening with the writer", and the writing dry run in Step 11.
- Bases are matched by feeling against every show in the library (`===== ASSISTANT 2026-12-08T11:41`, `2026-12-13T08:06`) — Step 6.1.
- Arcs are borrowed at the same depth with the source world left behind (`===== USER 2026-12-12T12:55` "yes") — `borrow_arc.md`, `shape_write.md`.
- Agents' work is checked for errors, overlap and contradiction (`===== USER 2026-12-12T12:56`) — `briefs/review.md` points 1–3, LESSONS 30–32.
- The intake is checked first, and missing items are asked for once (`===== ASSISTANT 2026-12-13T08:06`) — Step 0.
- The ideas tool is built after the Beat Evaluator, and each guide points to the other (`===== ASSISTANT 2026-12-19T18:58`) — Step 12.3, `pipeline/README.md`.
- A borrowed item stays borrowed until a winner on the new show plays it (`===== ASSISTANT 2026-12-08T13:46`) — `library/README.md`, *Keeping it current*.
- The same file set and system prompt are built at the same depth as TAB's (`===== USER 2026-12-08T13:46`) — `FILES.md` (08 left out, as LESSONS 21 directs).
