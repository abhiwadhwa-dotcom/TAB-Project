---
name: project-multi-show-tool
description: Abhi's goal (stated 2026-12-08) — a multi-show Beat Evaluator. Each show gets the same full knowledge pack as TAB (md files at TAB's depth, system prompt, everything). Shows with learnings feed a shared library; a new show arriving with only base script + episodes borrows from all of them.
metadata:
  type: project
---

**The goal, in Abhi's words (2026-12-08):** a tool where for each show I am given the base script,
the show's episodes, and winners/losers if any, and I build the md files "same as TAB in same depth" —
system prompt and everything. Abhi will first share more shows that HAVE learnings, then shows with ONLY
a base script and episodes. For those, the tool borrows from ALL the shows whatever can be used to
build that show's learnings — it is not TAB's learnings applied to everything.

**Order of work:** (1) more shows with tested scripts → their own packs, built the way TAB's was;
(2) a shared, show-agnostic layer of what holds across shows, each rule recording which shows confirm
it; (3) new shows with only base + episodes → pack assembled by borrowing, every borrowed item marked
as borrowed until that show's own results confirm it.

**First show-agnostic rule already built:** [[project-merge-point-rule]] — finds merge points from the
base script alone. Rule logic gets retested as each new show arrives (Abhi: "when we test on more shows
you can test the logics").

**Points raised with Abhi 2026-12-08 as possibly missing:** results from the first tests of borrowed
openings must come back, or borrowed rules can never be confirmed or dropped; a show with no winners
cannot reach TAB's depth on day one — its winner-based files start as borrowed; each show needs
genre/market/audience recorded to decide what to borrow; winner/loser labels need the numbers (spend,
CPI, funnel, PS used) and that show's own definition of a win; someone who knows each show checks its
story bible. Related: [[project-cross-show-shapes]].

**BOAD (Bride of a Dragon) — first show, started 2026-12-12.** Folder `shows/boad/`. Chapters 1–100: `~/Documents/Show Scripts/Bride of a Dragon.docx` → `shows/boad/inputs/boad_chapters_1_100.txt` (100 chapters verified). Numbers: sheet 1kZvhBUT50J7gAzJSZJTNATuyyqdcAMApSmSJ8fsZ5cU, tab BOAD (70 ads) → `inputs/boad_tab_raw.json`; tracker CSV in Downloads. Cracked bases: RCPI8818 (Bride Auction, Derek; CPI $3.34 on $114 spend) and RCPI9085 (Damon's compulsion rework, Arshita; not in the BOAD tab). **An earlier BOAD pack exists**: `~/Downloads/BOAD_md_files.zip`, 14 files dated 2026-11-11, built from 6 scripts on base BTSv3 with the handover set by Abhi at "sold to the Dragon King". Asked Abhi whether to build fresh or start from it.

**BOAD bottom-funnel reading (2026-12-12):** the five cheap-download promos that do not convert all sell a hidden-destiny mystery (blood secret, grandmother, bloodline, pendant, curse) that the show does not open until ch 27+; RCPI8818 (converts) sells a situation its eps 6–7 pay off. **Open prediction:** RCPI9085 shares RCPI8612's failing PS ("secret in my blood") and should convert like RCPI8612 — it was still in bottom-funnel testing on 2026-12-12; ask Abhi for the result. `shows/boad/bottom_funnel/FINDINGS.md`.

**BOAD story bible built 2026-12-12:** `shows/boad/story_bible/story_bible.md` (8 sections, 47 secrets, payoff map ch 1–100; 328 part quotes verified by `check_quotes.py`, control passed). Merge point rule on RCPI8818 base: first turn is the LAST scene (the Crucible), so all 12 scenes are merge points — the rule narrows nothing on this base. Show-text inconsistencies to raise with the team: brother Myron (base, ch 21) vs Soren (ch 43+); Drakovia vs Dracovia. Bible awaiting a check by someone who knows the show.

**BOAD winner definition (Abhi, 2026-12-12):** CPI < $5 win, $5–6 crackable, > $6 loss — BUT only the two cracked scripts (RCPI8818, RCPI9085) pass the bottom funnel; every other sub-$5 script "has appeal but is not true to the show". So BOAD has two kinds of evidence: what draws downloads (13 sub-$5 scripts) and what keeps listeners (only 1–2). The tool needs a second check beyond appeal: the promo promises only what eps 6+ deliver (story bible). Abhi had said earlier the same day that RCPI9085 was still in bottom-funnel testing — asked him to confirm whether it has now passed (it bears on the recorded prediction).

**BOAD knowledge files 1–6 written 2026-12-12** in `shows/boad/knowledge/` (base anchors, world rules, characters, relationships, true to the show, show prose), all from the show itself. Openings read: all 13 cheap-download openings carry a mid-opening turn (TAB habit confirmed on BOAD); only RCPI8818's turn is the show's own premise (the Dragon King buys her), the other 12 build it on her hidden nature or a curse-cure premise. Prose: all 13 openings sit inside the show's ranges — voice did not separate them. Next: files 7–12 (winning openings, PS patterns, run 14 TAB arcs through the three guards, routing, writing rules, system prompt).

**BOAD files 7–9 done 2026-12-12.** 07 winning openings, 08 PS patterns (situation PS vs destiny PS), 09 opening shapes = Bride Auction (RCPI8818, ran once) + 4 borrowed TAB arcs rebuilt (ROF-A "price already taken", ROF-D "stolen throne", ROF-G "the retrieval", FITP-T4 "two threads closing"); 11 TAB arcs dropped. 09 went through writer self-check + mechanical checker (`borrowing/check_shapes.py`, control passed) + THREE independent reviews (12 must-fix, then 12 new, then 10). **Correction made:** the kind of turn does NOT separate RCPI8818 — RCPI8858/NCPI8698 had the same turn and lost; what separates it is the whole opening selling nothing the show holds back. Lesson: every fix round introduced new faults — a fresh review after each fix round was necessary. Next: file 10 routing, 11 writing rules, 12 system prompt.

**BOAD files 10–12 written 2026-12-13.** 10 shape routing (5 questions; known-answer test 5/5; real 13: 5 Bride Auction, 3 stolen throne, 2 two threads, 3 no shape — every shape that ran here ran in losing promos too); 11 writing rules (measured with BOAD cast via `shows/boad/knowledge_tools_prose_boad.py`, which reproduces TAB's scanner exactly on TAB text; staged speech and reaching-back scene openings do NOT hold on BOAD); 12 system prompt (two independent reviews: 8+13, then 2+5 — key fixes: promise vs fact in the truth check so RCPI8818 passes; held-back-in-passing = correction; no-shape openings read in three spans). **Blind check:** reader without outcomes matched 12/13 (missed NCPI9469). Abhi declined adding a "no hinted power" rule — one script, and RCPI8818's own ending hints she is special. **TAB losers check (Abhi asked):** TAB's failure file was retired 2026-09-15 (184 of 277 faults were things winners do); rule = a fault counts only if no winner of that arc does it; applied to BOAD file 9 labels. Dry run of the BOAD tool on RCPI8818 (expect PASS) and RCPI8612 (expect FAIL on truth) launched.

**Dry run 2026-12-13:** the BOAD tool (prompt 12 + files 01–11, 13) run as written: RCPI8818 PASS (corrections only), RCPI8612 FAIL on truth ("secret in my blood") — both match real outcomes. 14 unclear points logged; the verdict-changing ones fixed (base text added as file 13; PASS has no fix scope; base-ending lines are corrections; concept-level wording for truth failures). BOAD pack = 13 files in `shows/boad/knowledge/`, NOT yet uploaded to a Claude.ai Project, NOT yet tested on a new opening.

**BOAD prompt made routes-only 2026-12-13 (Abhi asked):** it had carried RCPI8818 x16, character names/roles, shape names, turn forms, orphanage/pendant examples and RCPI8818's style. All moved into files 01 (handover cases), 04 (people checks), 05 (promises vs facts), 07 (manner to write from), 08 (destiny PS goes with), 10 (four evidence states, no-shape route). Rescan: zero codes/names/shape names/story details/chapter numbers. Second dry run: same verdicts (8818 PASS, 8612 FAIL on truth), every route found; remaining unclear points are edge cases, not broken pointers.

**Company pipeline — Abhi's directions (2026-12-13):** build the reusable process, then run show 3 through it. (1) The process must carry every lesson learned so far (e.g. merge within first quarter of base; prompt = routes only, never rules/examples restated) — not re-learn them per show. (2) PS: the tool has NO PS learning yet; PS learning + PS writing is a later, separate step — skip it in the pipeline for now. (3) No after-download data: bottom funnel was a BOAD-only concern; future shows will not have it. (4) Win = CPI < $5; build learning from that. (5) Story bible: ask for human involvement only where very critical. Doubts sent to Abhi before building.

**Pipeline settings (Abhi 2026-12-13):** loser = CPI > $6; evidence threshold = $100 spend (was $150); helper splits are mine to decide. **The truth check stays only if it passes TAB winners** — test running: TAB chapters = `~/Downloads/The Alpha's Bride - Ep1-100 (1) new.docx` (April 2026, ep 1 opens in the FITP dungeon). TAB listener lands at ep 11 (FITP, Mating Ball) and ep 22 (ROF); window = landing + 15 eps.

**Truth check REMOVED from the company pipeline (2026-12-13):** blind test on 32 TAB winners → 28 read "not true to the show" (they sell hidden power, Moon Goddess heritage, prophecies, centuries-old love — none given in the window; TAB had no after-download problem). Abhi's criterion: if it fails most TAB winners, drop it. Also: TAB eps 1–10 are the FITP version; Ep 11 restarts as ROF and the FITP world (Sylvie, violet eyes, powers) never returns. Open question to Abhi: what to do with the truth gate inside the BOAD pack. `shows/tab/truth_test/RESULT.md`.

**BOAD truth check = WARNING, not a gate (Abhi 2026-12-13).** PASS/FAIL rests on the pull into the base alone; the true-to-show reading is reported beside the verdict.

**Spend floors (Abhi 2026-12-13):** winners (CPI < $5) need $100+ spend; losers (CPI > $6) need $50+ — the campaign rules switch ads off early (CPI > $14 at $50, > $10 at $100, > $4.50 at $250, all at $350), so a $100 floor would keep only mild losers. $5–6 = near-miss: listed, never decides a rule. Losers are read in full for EVERY show, only to test (never to build) — a fault counts only if no winner of that shape does it and losers do it more. BOAD losers (46 at $50+) have NOT been read yet; to be run through the pipeline's loser step as a test. Next show: Lunar Curse (tabs LC, LC_, "Lunar Curse all ads" in sheet 1kZvhBUT50J7gAzJSZJTNATuyyqdcAMApSmSJ8fsZ5cU).

**BOAD rule test (2026-12-13) — RETHINK TRIGGER HIT.** 13 BOAD winners + 32 TAB winners + 44 BOAD losers vs 62 rules: 56/57 faults done by a winner (1 never seen); shared habits (turn, turn past middle, early handover, premise turn) do not separate; "Damon unsoftened" done more by losers; hidden-nature / keepsake-power / Damon-drawn "faults" done MORE by BOAD winners (77% vs ~40%). Files describe what all openings do — sound for building, weak for diagnosing (same as TAB). Awaiting Abhi's direction before building the pipeline. `shows/boad/rule_test/RESULT.md`.

**Losers on TAB, counted 2026-12-13:** TAB's files still carry 150 loser-derived faults (73 multi-story, 77 one-story) + 63 "not a fault"; the failure file was retired (184/277 were winner moves); ~15–20 real findings out of 580 rules. When borrowed into BOAD, the TAB faults fell too. Losers helped mainly by DISPROVING rules. Recommended to Abhi: drop routine loser reading from the pipeline — awaiting his confirmation.
