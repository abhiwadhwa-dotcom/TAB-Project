# The shared library — what each finished show offers the next

A new show borrows from every show listed here. It matches its base against each library base **by what the base needs the listener to feel** (the base curve), then runs the matching shows' arcs through its own guards (`pipeline/beat_evaluator/briefs/borrow_arc.md`). Every borrowed item stays marked borrowed until a winner on the new show plays it.

When a show's pack is finished and loaded, add it here (Step 12 of `pipeline/beat_evaluator/PROCESS.md`): its bases, a row for each of its shapes, and any rule it confirms. When a borrowed shape first runs on another show, add the result to that shape's row.

Results here use the company lines: a win is CPI under $5 at $100+ spend; a loss is over $6 at $50+.

## Bases

| Show | Base | Curve |
|---|---|---|
| *The Alpha's Bride* (TAB) | ROF | `shows/boad/borrowing/curve_TAB-ROF.json` |
| TAB | FITP | `shows/boad/borrowing/curve_TAB-FITP.json` |
| TAB | Mating Ball | `shows/boad/borrowing/curve_TAB-MB.json` |
| *Bride of a Dragon* (BOAD) | the one base | `shows/boad/borrowing/curve_BOAD.json` |
| *Lunar Curse* (LC) | the one base | `shows/lunar/borrowing/curve_LC.json` |

## Shapes — where each has won and lost

Each shape's full entry lives in its show's files: TAB's in `beat_evaluator/tool/restore_2026_08_13/winner_templates.md` (borrowable one-arc files in `shows/boad/borrowing/tab_arcs/`), BOAD's in `shows/boad/knowledge/09_opening_shapes.md`, LC's in `shows/lunar/knowledge/09_opening_shapes.md`. A near-miss is CPI $5–6 at $100+. "Won on" counts winners by script; near-copies are one story.

| Shape | Proved on | Won on | Ran and lost on | Borrowed by |
|---|---|---|---|---|
| ROF-A — myth-birth, the answered prayer | TAB | TAB: RCPI1626, RCPI2173, RCPI2174 (one story) | — | BOAD, as *The price already taken* — not yet run there; LC, as *The answered prayer* — not yet run there |
| ROF-B — PS-only ellipsis | TAB | TAB: RCPI1919, RCPI2245, RCPI3989 | — | LC, as *The ending told first* — not yet run there |
| ROF-C — in-media-res collision, compulsion trail | TAB | TAB: RCPI2246, RCPI2325, RCPI3388 (two stories) | — | LC: its final stage, inside *Darian on his way* (RCPI8929, a win) |
| ROF-D — accumulated origin, forced errand | TAB | TAB: 11 winners | LC, as *What was taken from her*: RCPI8879, RCPI8884, RCPI9079, RCPI9080 (four stories; RCPI8879 follows TAB's RCPI3676, RCPI8884 follows RCPI6091) | BOAD, as *The stolen throne* — ran in RCPI8820, NCPI9469, RCPI8612 (all CPI wins there); LC, as *What was taken from her* |
| ROF-E — dual-POV oracle intercut | TAB | TAB: 5 winners | — | LC, inside *Darian on his way* (RCPI8906, RCPI8929, wins) |
| ROF-F1 — the hunt | TAB | TAB: RCPI5956, RCPI6370 | — | LC, inside *Darian on his way* (RCPI8857, a win) |
| ROF-F2 — the stolen recognition | TAB | TAB: RCPI6088, RCPI6975 | — | — |
| ROF-G — stolen inheritance, active retrieval | TAB | TAB: RCPI2470, RCPI3256 | LC, as *The stolen keepsake*: RCPI9127 (one story; near-miss RCPI8881) | BOAD, as *The Retrieval* — not yet run there; LC, as *The stolen keepsake* |
| FITP-T1 — compulsion / prophetic dream | TAB | TAB: 7 winners | — | LC, inside *Darian on his way* (RCPI8857, a win) |
| FITP-T2 — sacred object revelation | TAB | TAB: RCPI3963, RCPI4013, RCPI4093 (two stories) | LC: RCPI9119 (the same opening as the win, another PS) | LC, as *A sign before the ball* (RCPI8932, a win) |
| FITP-T3 — competition failure, transformation | TAB | TAB: RCPI4397, RCPI4907, RCPI5030 | — | — |
| FITP-T4 — parallel convergence | TAB | TAB: RCPI3249, RCPI3362, RCPI3798, RCPI4272 (two stories) | — | BOAD, as *Two threads closing* — ran in NCPI8867, RCPI8967 (both CPI wins there); LC, inside *Darian on his way* (RCPI8906, RCPI8929, wins) |
| Bride Auction | BOAD | BOAD: RCPI8818, RCPI8858, NCPI8698, RCPI8442, RCPI8645 | — | — |
| Darian on his way — her night with his road cut beside it | LC | LC: RCPI8906, RCPI8857, RCPI8929, RCPI8900 (four stories) | LC: RCPI9203; near-misses RCPI9328, RCPI9349 (winners run again) | — |
| A rite turned against her | LC | LC: RCPI8983, RCPI9205, RCPI8853, RCPI9158 (four stories) | LC: RCPI8825, RCPI9134, RCPI9135, RCPI9177, RCPI9232, RCPI9233, RCPI9397 (RCPI9397 is RCPI8983 run again) | — |
| A sign before the ball | LC | LC: RCPI8932 | LC: RCPI9119 (the same opening, another PS) | — |
| The rejection told first | LC | LC: RCPI8942 | — | — |
| The night before the ball | LC | LC: RCPI8622 | LC: NCPI9048, RCPI9044 (both RCPI8622's beats run again) | — |

TAB's losers were read against these arcs before the company process changed; the losses recorded here start with the first show built under it.

## Rules that hold across shows

Each rule records the shows that confirm it. A rule confirmed on one show is a working rule; on two or more it carries more weight.

| Rule | Where it lives | Confirmed on |
|---|---|---|
| The base takes over before the first turn in the protagonist's favour, within the first quarter of the base | `beat_evaluator/handover_study/merge_point_rule.md` | TAB (ROF, FITP, Mating Ball); BOAD; LC |
| Winners' shared habits are shared by losers too — a checklist describes, it does not judge | `pipeline/beat_evaluator/LESSONS.md` 16 | TAB; BOAD |
