# The shared library — what each finished show offers the next

A new show borrows from every show listed here. It matches its base against each library base **by what the base needs the listener to feel** (the base curve), then runs the matching shows' arcs through its own guards (`pipeline/beat_evaluator/briefs/borrow_arc.md`). Every borrowed item stays marked borrowed until a winner on the new show plays it.

When a show's pack is finished and loaded, add its row here (Step 12 of `pipeline/beat_evaluator/PROCESS.md`).

## Shows

| Show | Bases, and their curves | Shapes / arcs | Lessons it confirmed |
|---|---|---|---|
| *The Alpha's Bride* (TAB) | ROF, FITP, Mating Ball — `shows/boad/borrowing/curve_TAB-ROF.json`, `curve_TAB-FITP.json`, `curve_TAB-MB.json` | 14 arcs — `beat_evaluator/tool/restore_2026_08_13/winner_templates.md` (each arc's section; the borrowable form, one file per arc, in `shows/boad/borrowing/tab_arcs/`) | the merge point rule (built here, 85 scripts); rules written as what winners do |
| *Bride of a Dragon* (BOAD) | one base — `shows/boad/borrowing/curve_BOAD.json` | 5 shapes, 1 its own and 4 borrowed from TAB — `shows/boad/knowledge/09_opening_shapes.md` | the merge point rule, applied blind; "true to the show" fails as a check (taken out of the process) |

## Rules that hold across shows

Each rule records the shows that confirm it. A rule confirmed on one show is a working rule; on two or more it carries more weight.

| Rule | Where it lives | Confirmed on |
|---|---|---|
| The base takes over before the first turn in the protagonist's favour, within the first quarter of the base | `beat_evaluator/handover_study/merge_point_rule.md` | TAB (ROF, FITP, Mating Ball); BOAD |
| Winners' shared habits are shared by losers too — a checklist describes, it does not judge | `pipeline/beat_evaluator/LESSONS.md` 16 | TAB; BOAD |
