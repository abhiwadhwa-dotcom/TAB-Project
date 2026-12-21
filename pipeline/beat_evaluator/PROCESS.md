# Building a show's Beat Evaluator — the process

**What it is.** A Claude.ai Project for one show. A writer submits an opening — the story a promo tells before the show's base takes over — as a beat plan or as a script. The tool names the shape it is built on, judges whether it brings the listener to the base leaning forward, gives fixes drawn from the ways this show's winners have played each stage, and, when the writer asks, writes the opening with them.

**How it is made.** The same fixed engine for every show — this process, its briefs, its scripts, the instructions template — and a knowledge pack built for each show from its own base, chapters and tested promos, borrowing from every show already in the library (`pipeline/library/`).

**How it runs.** Type `/build-show <short name>` in Claude Code: it runs every step below and stops only at the four checkpoints (`.claude/commands/build-show.md`).

**Who reads this.** Anyone building a show's tool. Every path in the show's own folder is written `<show>/` — for example `shows/boad/`. Every file of the process lives in `pipeline/beat_evaluator/`. Before starting, read `LESSONS.md` (what every build is checked against) and `FILES.md` (what each file of the pack holds).

---

## What a person gives — once per show

| Give | Notes |
|---|---|
| **The base script** — the cracked promo whose base the show's promos run, with its code | The tool finds where the base can take over itself (Step 3). |
| **The show's first 100 chapters** | The tool builds the story bible from them and the base. |
| **The ad sheet, exported as CSV** — every tested promo: code, script link, spend, cost per download, which PS ran | Exported as a file (*File → Download → CSV* on the show's tab), not linked: long sheets come back cut short through the connector. |
| **The episode a downloaded listener lands on, for each base** | It sets the window of episodes a new listener hears first (landing episode to landing + 15). |

These come as one **Google Drive folder** holding the three files, with the landing episode in the message; or, on a computer with the project, put straight into `<show>/inputs/`.

Nothing else is asked for. The company lines decide every result: **a win is CPI under $5 at $100+ spend; a loss is over $6 at $50+; $5–6 at $100+ is a near-miss and never decides a rule.** No after-download data is used.

## Where a person decides — four points only

1. **The intake is complete** (end of Step 0).
2. **The story bible**, only where a contradiction would change what a writer writes — the same character under two names, a base fact two chapters disagree on, the base's real ending differing from the promos' (end of Step 2). Everything else the tool settles and records.
3. **The borrowed shapes, kept and dropped** (end of Step 6).
4. **The final pack**, before it is loaded (end of Step 11).

## Helpers — the fixed split

Helpers read and write to files and return a few lines; their results are compared by script. Each has a tool-call cap and returns `success=false` rather than guessing when it runs out. The split below is agreed once for every show; a show that falls outside it (for example, far more promos) is raised with its owner before launching.

| Job | Helpers | Cap each |
|---|---|---|
| Story bible parts | 5, twenty chapters each, at once | 20 |
| Story bible join | 1 | 30 |
| Merge points | 1 | 25 |
| Base curve | 1 | 15 |
| Opening reads | about 3 scripts each, at once | 20 |
| Borrowing | 1 per three source arcs, at once | 30 |
| Shape entries | 1 per shape, at once | 30 |
| Fault test | 1 per shape, at once | 30 |
| Review | 1 per round, a fresh reviewer each round | 40 |
| Dry runs | 1 per submission, at once | 45 |

Fill every `{…}` and `<show>` in a brief before giving it to a helper.

---

## Step 0 — Intake

1. Make the show's folder: `shows/<short>/` with `inputs/` (gitignored), and copy `templates/show.json` to `<show>/show.json`. Fill it: title, short name, protagonist, hero, cast, role words, the shows it may borrow from and their world words, the words for what it holds back (fill these after Step 2), the input file names, the landing episode and the window a new listener hears first (landing episode to landing + 15).
2. Put the base, the chapters and the ad sheet CSV in `<show>/inputs/`. From a Drive folder: list its files with the Drive connector (`search_files`, `parentId = '<folder id>'`), download each with `download_file_content` (a Google Doc as `text/plain`), and copy the file the connector saves into `<show>/inputs/` under the name `show.json` gives it. The file is copied as it arrived, never retyped; a Word file arrives as `.docx` and becomes text with `python3 pipeline/beat_evaluator/tools/docx_to_txt.py <in.docx> <out.txt>`. Check the chapters file holds the last chapter's heading.
3. Run `python3 pipeline/beat_evaluator/tools/check_intake.py <show>`. It checks the files and the sheet's columns, counts the chapters, sorts every promo into winner, near-miss, loser or too little spend, lists the scripts to fetch, and writes `<show>/intake.json`.
4. Ask the team for anything missing, in one message. **Checkpoint 1.**

## Step 1 — Fetch the scripts

Fetch every winner's, near-miss's and loser's script from Drive by its link into `<show>/inputs/<CODE>.txt` (the Drive connector's read by file id; a script that will not read is listed and the team asked once). Scripts with too little spend to count are not needed.

## Step 2 — The story bible

1. `python3 pipeline/beat_evaluator/tools/split_chapters.py <show>` — twenty chapters to a file.
2. Five readers with `pipeline/briefs/story_bible_part.md`, then one joiner with `pipeline/briefs/story_bible_join.md`, into `<show>/story_bible/story_bible.md`.
3. `python3 pipeline/tools/check_bible_quotes.py` on it; fix every miss against the chapter.
4. Raise only the critical contradictions with the show's owner. **Checkpoint 2.** Then fill `held_back_words` in `show.json` from the bible's secrets timeline.

## Step 3 — The base

1. One helper with `briefs/merge_points.md`: the merge point rule applied to the base — the first turn in the protagonist's favour, the quarter line, every merge point with what it takes for granted, the base's real ending. Output `<show>/results_merge_points.json`.
2. Write `01_base_anchors.md` from it (`FILES.md`), and `13_base_text.md` from the base, scene-numbered as in `01`.
3. One helper with `briefs/base_curve.md`: the base's feeling scene by scene up to its first turn. Output `<show>/borrowing/curve_<SHORT>.json`.

## Step 4 — The show's own files

Write `02_world_rules.md`, `03_characters.md`, `04_relationships.md` and `05_true_to_show.md` from the story bible and the base, each with the sections `FILES.md` gives, every claim with its chapter. Measure the show's prose for `06_show_prose.md` with `python3 pipeline/beat_evaluator/tools/prose_scan_show.py <show> <chapter files>`.

## Step 5 — Read every tested opening

1. Opening reads with `briefs/opening_read.md` — winners into `<show>/openings/results/`, losers into `<show>/openings/losers/results/`, near-misses into `<show>/openings/near/results/`. Helpers are told nothing about results.
2. `python3 pipeline/beat_evaluator/tools/near_copies.py <show>` (and with the losers' folder): near-copy groups, and pairs to settle by reading — settle each pair by reading both beat tables and add copies to a group in `<show>/openings/copies.json`.
3. Write `<show>/openings/FINDINGS.md` — what the winners do, read script by script: where each turns, who turns toward the protagonist, where each hands over, what each promises. Every finding names the winners it holds in and those it fails in.
4. Write `07_winning_openings.md` (`FILES.md`): every winner with its turn, its handover and its beat table, and the winner the writing takes its manner from — the one whose opening carries least that departs from the show.

## Step 6 — Borrow from the library

1. **Match the base by feeling.** Compare `<show>`'s base curve with every base curve in `pipeline/library/README.md`: what each base needs the listener to feel when it begins, how the feeling moves to the first turn, the question it makes the listener want answered. Write `<show>/borrowing/base_match.md`: the nearest library bases and what separates them.
2. **Run the arcs.** Copy each arc of the matching shows into `<show>/borrowing/source_arcs/<ARC>.md` (its entry in full), and give them to helpers with `briefs/borrow_arc.md`. Each arc comes back kept, rebuilt or dropped, with what every source winner had that the rebuilt version changes.
3. **The list of kept and dropped arcs goes to the show's owner. Checkpoint 3.**

## Step 7 — The shapes

1. **Group this show's winners into shapes** by reading `FINDINGS.md` and the beat tables: winners that move the listener the same way through the same stages are one shape. A shape with one winner is a shape; it is described at full depth and named by its script.
2. **One helper per shape** with `briefs/shape_write.md`, writing to `<show>/borrowing/shapes/shape_<n>.md` in the standard layout (`templates/shape_entry.md`) — this show's own shapes from its winners, borrowed shapes from Step 6.
3. **What breaks it — the candidate faults,** written into each entry from two sources only, each labelled, for the fault test in Step 9 to keep or set aside:
   - *(the base)* — an opening that leaves out something the merge scene takes for granted, or sets up a relationship the base contradicts (`01`, `04`);
   - *(the shape)* — an opening that drops a move every winner of the shape makes (its checklist).
4. Assemble `09_opening_shapes.md`: the file's opening notes (`FILES.md`), the contents, the entries. Run `python3 pipeline/beat_evaluator/tools/check_shapes.py <show>` and fix every problem; look over the lines it lists to review.

## Step 8 — Routing and the writing rules

1. **`10_shape_routing.md`** — questions, in order, that name a shape from the body of an opening (never from its handover): each question separating one shape from the rest, by what the opening does. Test them on every winner by reading, blind to which shape it is: each should land on its own shape. Name every winner the questions miss, and set out *When two shapes remain* and *When no shape matches*.
2. **`11_writing_rules.md`** — hypotheses about how this show's winners are written, each tested by reading the winners script by script, kept only where they hold, stated as what winners do with the winners each fails in. `prose_scan_show.py` measures the habits it can count, with the show's cast.

## Step 9 — Test the faults with the losers

The routing from Step 8 places each loser on a shape. One helper per shape with `briefs/fault_test.md`, given the shape's winners on this show and, for a borrowed shape, its source show's winners too — a move any winner of the shape makes, on any show, is not a fault. Every candidate fault is placed: **confirmed** (no winner of the shape makes the move; two or more separate losing stories do), **seen once** (one losing story does), or **not a fault on this show** (a winner of the shape makes it — it moves under *Not a fault on this show*, naming the winner). A candidate no losing story commits stays out of *What breaks it*, on the fault test's list of candidates waiting for a loser. Moves two or more separate losing stories make and no winner of the shape makes are added as faults *found in losers*. Losers no fault explains are listed as unexplained. Write the results into each shape's *What breaks it*, with each fault's evidence.

## Step 10 — The instructions

Copy `templates/system_prompt.md` to `<show>/knowledge/12_system_prompt.md` and fill `{SHOW}`. Check that every file and section it points to exists under that name in the pack (`grep` each one), and that it carries no story content, no examples, no script codes, no names.

## Step 11 — Check everything

1. **Quotes:** `python3 pipeline/beat_evaluator/tools/check_quotes.py <files> --corpus <chapters, base, scripts>` on every file of the pack; fix every miss.
2. **Review rounds:** a fresh reviewer each round with `briefs/review.md`, over the whole pack; fix every *must fix*; repeat until a round comes back with no *must fix*.
3. **Dry runs**, blind, with `briefs/dry_run.md`:
   - three winners, one per shape where possible, as written scripts — each should pass;
   - one loser that carries a confirmed fault — the tool should find that fault;
   - one of those submissions run twice — the verdicts should match;
   - one beat plan, then *"write it"* — the writing reply should come from the example path and paths, named.
   Read each run's unclear points; fix the files or instructions where a route was unclear, and re-run what the fix touches.
4. **The final pack goes to the show's owner. Checkpoint 4.**

## Step 12 — Load, and add to the library

1. The Project holds `12` as the instructions and `01`–`07`, `09`–`11`, `13` as knowledge, and `08` where the show has built it.
2. Add the show to `pipeline/library/README.md`: its bases and curves, a row for each of its shapes (the shows it has won on, the shows whose openings on it lost), and any rule it confirms.
3. Build the show's ideas tool: `pipeline/ideas_tool/PROCESS.md`.
4. Record the build in `data/CHANGELOG.md`.

## Keeping it current

- **New promos:** fetch, read (`briefs/opening_read.md`), add winners to `07` and their stage paths to their shape's *Illustrative paths*; a borrowed item a new winner plays becomes this show's own. Re-run the fault test for a shape that gains losers.
- **A borrowed shape's first results** decide it: a winner on it confirms it; openings built on it that lose are read against its faults. Each result is written into the library (`pipeline/library/README.md`), on the shape's row: the show it won on, or the show whose openings on it lost.
- **A candidate fault waiting for a loser** joins *What breaks it* when a losing story commits it.

---

## Worked example

*Bride of a Dragon* (`shows/boad/`), built 2026-12-08 to 12-20, before this process was written down — it is the build this process is drawn from. Its files differ from a new build in three ways that later decisions changed: it has `08_ps_patterns.md` (PS is now a later step), it carries a "true to the show" warning (now out of the process), and its *What breaks it* faults come from TAB's losers and from its own promos that lost listeners after download (now built as Steps 7–8 set out). The shared scripts reproduce its checks: `check_intake.py` finds its 13 winners, the same 13 in its `07`; `check_shapes.py` passes its reviewed shapes file and catches four faults planted in a copy; `near_copies.py` finds its three known near-copy pairs; `prose_scan_show.py` matches its own prose scan.
