# Lessons — what every show's build is checked against

Each line was learned the hard way on *The Alpha's Bride* or *Bride of a Dragon*, and each is built into the process so no show re-learns it. Every review round checks the files against this list (`briefs/review.md`, point 7), and the build is not finished while any line is broken.

## What a person gives, and what they decide

1. **A person gives the intake once** — the base script, the first 100 chapters, the ad sheet. The tool asks for anything missing once, in one message, before work starts.
2. **A person decides at four points only:** the intake is complete; the story bible, only where a contradiction would change what a writer writes (the same character under two names, a base fact two chapters disagree on, the base's real ending differing from the promos'); the list of borrowed shapes kept and dropped; the final pack before it is loaded.
3. **Explanations to the show's owner are in plain story language** — the thing named before any number, one idea at a time, one question at the end.

## The evidence

4. **A win is CPI under $5 at $100+ spend; a loss is over $6 at $50+; $5–6 is a near-miss and never decides a rule.** These lines are company-wide.
5. **No after-download data.** A promo's result is its cost per download.
6. **Winners build the files. Losers test faults.** A fault counts only when no winner of that shape makes the move — on this show or the shape's source show — and at least one separate losing story does; two or more make it confirmed. A candidate no loser commits waits outside the file until one does. A loser adds a new fault only when two or more separate losing stories make a move no winner of the shape makes. A loser's failure no fault explains is listed as unexplained.
7. **Near-copies count as one story.** Every count of evidence is a count of separate stories.
8. **A shape resting on one story is described at full depth and named by its script;** it never claims that openings built this way win.
9. **No script is cited as evidence about itself.** A submission that is one of the files' own openings is left out of its own evidence.

## The base

10. **The merge point rule:** the base takes over before the first moment the listener sees anything turn the protagonist's way, and within the first quarter of the base (`beat_evaluator/handover_study/merge_point_rule.md`). The tool finds it from the base alone.
11. **Nothing at or near the handover decides which shape an opening is.** Where an opening stops is the writer's choice; the routing questions read the body of the opening.
12. **An opening ends at the threshold the merge scene's first line opens on.** The base brings the protagonist through its own door.

## The files

13. **Every show's pack has the same files, numbers and section headings** (`FILES.md`); every shape follows the standard layout (`templates/shape_entry.md`).
14. **Borrowed material is told in the receiving show's world,** names its source scripts, and is marked not yet run here until a winner on this show plays it. A move that depends on something this show lacks — a recognition its base does not deliver, a power the show holds back — is listed as *not carried over*, with the reason. Each borrowed shape's status names what every source winner had that this version changes.
15. **Illustrative paths come only from winning scripts.** A path derived from a fix is never carried.
16. **The winners' checklist describes; it does not judge.** Habits winners share are shared by losers too, so the checklist is reported beside the verdict, not inside it.
17. **Rules are written as what winners do,** each with the winners it fails in — never as a limit or an average. A rule stated as what winners do moved the writing; the same rule as a limit did not.
18. **Rules are found by reading, not counting:** a hypothesis, tested script by script against the winners, discarded where it fails, kept with its exceptions named.
19. **A knowledge file states what is true now** — no dates, no "corrected", no record of what it used to say.
20. **A defect is corrected where it lives.** A second rule negating the first is never added; moving a criterion to another file the tool reads is not removing it.
21. **PS learning and PS writing are a later step.** The pack has no `08`; the tool sets a submitted PS aside.
22. **"True to the show" is not a check on a writer's opening.** It failed 28 of 32 TAB winners. `05` is built for facts and for the ideas tool; the tool does not grade an opening on it.
23. **Borrowing does use it.** A borrowed arc's moves that point toward what the receiving show holds back — what the protagonist secretly is, a keepsake's power, a change in her body — are cut and listed as *not carried over*, even where the source show's winners make them. This is the show owner's decision for every show.

## The instructions

24. **The instructions carry routes only** — which file, which section, in what order, and the output's fields. No story content, no script codes, no character names, no shape names, no examples. Anything named in the instructions becomes the output.
25. **The output format describes the shape of the output only;** nothing in it is a prohibition. What should be absent is absent because no field asks for it.
26. **No instruction waits for the tool to admit something is absent.** The tool always names something; an instruction asks for a positive act — answer from this list, name the list.
27. **Fixes are delivered from the files, not composed.** The fix for a flagged beat comes from that stage's illustrative paths, named with its source; where none fits, the tool says the fix is its own.
28. **The order holds:** beats, then stage boundaries, then the pattern, then the verdict, then the fixes. Marking beats clean while reading makes the right diagnosis unreachable.
29. **Writing is for the ear.** The prose rules (`11`) are measured on the show's own winners with its own cast.

## Checking the work

30. **Every beat table has three columns:** what happens, underlying emotion, listener state. Every beat table and script is read in full; nothing is sampled.
31. **Every quote a helper writes is checked by script against its source** (`tools/check_quotes.py`, `pipeline/tools/check_bible_quotes.py`). Every sentence where a named person does, says or feels something is checked against its source by the helper before it finishes.
32. **Every count is tested on a known answer first.** A checker run on a case whose answer is already known, before its count is trusted.
33. **Every fix round gets a fresh review,** by a reviewer who did not write the files and did not review the last round. Fix rounds introduce new faults.
34. **Helpers write to files and return a few lines;** results are compared by script. Each helper has a tool-call cap and returns `success=false` when it runs out, rather than guessing.
35. **The finished tool is run blind** before it is loaded: on this show's winners it should pass, and on a loser chosen to test a fault it should find that fault; the same submission twice should give the same verdict.
36. **New results are learned as the build learns, and the files stay in agreement with themselves.** A show's new promos are read blind and the show's learning re-run over old and new openings together; the evidence rules decide additions and subtractions alike. A fresh verifier confirms every subtraction from the scripts and reads the files across for anything that disagrees; a subtraction it cannot confirm is undone (`UPDATE.md`). The library records each show's results beside its rows and rules, and never changes another show's files.
