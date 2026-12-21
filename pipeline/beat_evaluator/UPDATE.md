# Updating a show's tools with new results — the process

**What it is.** When a show has tested more promos, its Writing Test and Ideas tool learn from them. The new scripts are read exactly as a new show's are, the show's learning is re-run over its old and new openings together, and the files gain what the new results add and lose what they disprove.

**The principle.** The show's evidence rules (`LESSONS.md` 4–9) decide every change, in both directions: additions, and subtractions — a fault a new winner makes, a move no longer made by every winner of a shape. A fresh verifier then confirms every subtraction from the scripts, and that the files still agree with themselves; a subtraction it cannot confirm is undone.

**How it runs.** Type `/update-show <short name>` in Claude Code, on a computer or at claude.ai/code. It runs every step without stopping, except when the sheet is missing, nothing new counts, or more than 15 new promos count. It works on shows built with `/build-show`, whose files follow `FILES.md`.

**Who reads this.** Anyone updating a show. Paths in the show's folder are written `<show>/`; each update works in its own folder, `<show>/updates/<YYYY-MM-DD>/` (written `<update>/` below), which keeps every read, check and change the update made.

---

## What a person gives

| Give | Notes |
|---|---|
| **The ad sheet, as it stands now, exported as CSV** | The whole tab, old promos and new. In a Google Drive folder (link in the message) or in `<show>/inputs/`. |
| **The base script and the chapters the show was built from** | Only where they are not already in `<show>/inputs/` — always, on the website. The checks read them. Same folder. |

The company lines decide every result, as in the build: **a win is CPI under $5 at $100+ spend; a loss is over $6 at $50+; $5–6 at $100+ is a near-miss and never decides a rule.**

## Helpers — the fixed split

| Job | Helpers | Cap each |
|---|---|---|
| Opening reads | about 3 scripts each, winners and losers mixed, at once | 20 |
| Rules update | 1 | 30 |
| Shape updates | 1 per shape that gains a new opening, at once | 30 |
| New shapes | 1 per new shape, at once (`briefs/shape_write.md`) | 30 |
| Fault test | 1 per shape that gains a winner or a loser, at once | 30 |
| Verification | 1, fresh, per round | 40 |
| Dry runs | 1 per submission, at once | 45 |

An update with more than 15 new promos that count is raised with the person running it before the helpers are launched.

---

## Step U0 — What is new

1. Put the sheet in `<show>/inputs/`, with the base and chapters where they are not there already (from a Drive folder, as in `PROCESS.md` Step 0, under the names `show.json` gives).
2. `python3 pipeline/beat_evaluator/tools/diff_intake.py <show> <sheet> <update>` — writes `<update>/new_results.json`: promos not in the files before, and promos whose group has changed with more spend (for example, a near-miss now a winner).
3. Where nothing new counts (only near-misses and promos with too little spend), say so and stop.
4. Copy `<show>/knowledge/` to `<update>/before/`, untouched, for the verifier.

## Step U1 — Fetch the scripts

Every new or changed promo that counts, from Drive by its link, into `<show>/inputs/<CODE>.txt`, as in `PROCESS.md` Step 1.

## Step U2 — Read the new openings, as the build does

1. Opening reads with `briefs/opening_read.md`, in batches that mix winners and losers, helpers told nothing about results, into `<update>/reads/batch_<nn>.json`.
2. Sort the reads by result, by script, into `<update>/reads/winners.json`, `losers.json` and `near.json`.
3. Near-copies: `python3 pipeline/beat_evaluator/tools/near_copies.py <show> openings/results openings/losers/results openings/near/results <update>/reads --out <update>/copies.json`, so the show's own `copies.json` is left as it is; settle each pair that includes a new opening by reading both beat tables. A new promo that is a near-copy of one already in the files is the same story; where their results differ, the opening has both won and lost, and decides no rule.

## Step U3 — Routing and writing rules, on the new openings

One helper with `briefs/rules_update.md`, into `<update>/rules_update.md`: every new opening routed blind by the questions in `10`, and every writing rule in `11` tested on every new winner. This places each new opening on a shape for Step U4, and gives each writing rule its new count.

## Step U4 — Re-learn each shape

1. **Each shape that gains a new opening:** one helper with `briefs/shape_update.md`, into `<update>/shapes/<shape>.md` — whether each new winner belongs, then the additions and subtractions to every section of the entry.
2. **A new winner that belongs to no shape** — the routing found none, or the shape update says it leaves a stage — starts a new shape. A shape with one winner is a shape, described at full depth and named by its script (`LESSONS.md` 8). Write it with `briefs/shape_write.md` into `<update>/shapes/new_<CODE>.md`, as in `PROCESS.md` Step 7, and add the routing question that separates it (`PROCESS.md` Step 8).
3. **The fault test:** for each shape that gained a winner or a loser, one helper with `briefs/fault_test.md`, given its winners and losers old and new, into `<update>/fault_tests/<shape>.md`. Faults move up as losers make them; a fault a new winner of the shape makes moves out (`LESSONS.md` 6); new faults *found in losers* are added.

## Step U5 — Write the changes

1. `<update>/changes.md` — every addition and every subtraction from Steps U2–U4, each with the file and section, the line before and after, the evidence (code and beat quoted), and the item of `LESSONS.md` that requires it.
2. Apply them where they live, each file stating what is true now (`LESSONS.md` 19, 20):
   - **`07_winning_openings.md`** — each new winner, as in `PROCESS.md` Step 5.
   - **`09_opening_shapes.md`** — every shape change and new shape; the contents and the file's opening notes where they count shapes or winners.
   - **`10_shape_routing.md`** — a question for each new shape; *Where each shape's evidence stands*.
   - **`11_writing_rules.md`** — each rule's winners it holds in and fails in; a rule that now fails in as many winners as it holds in is no longer stated as what winners do.
   - Every other file that names a changed line — so nothing still says what a change took out.
3. `check_shapes.py <show>`, and `check_quotes.py` on every changed file; fix every miss.

## Step U6 — The verifier

A fresh helper with `briefs/update_verify.md`, into `<update>/verify_<n>.md`: every subtraction confirmed from the scripts, every addition from its source, and the files read across for anything that disagrees. Fix every *must fix* — a subtraction not confirmed is undone, restoring its line from `<update>/before/`. Then a fresh verifier again, until a round comes back with no *must fix*.

## Step U7 — The tool, as the final check

Dry runs, blind, with `briefs/dry_run.md`: every new winner, and two winners that passed before the update — each should pass on its shape; one new loser that carries a confirmed fault — the tool should find it. A run that goes the other way sends that shape back to Step U4.

## Step U8 — Record, and what to upload again

1. **The show's openings:** the update's reads appended to `<show>/openings/results/`, `losers/results/`, `near/results/`; each new copy settled in Step U2 added to a group in `<show>/openings/copies.json`.
2. **The library** (`pipeline/library/README.md`): each shape's row gains the new wins and losses on this show, and a borrowed shape's first result. A rule in *Rules that hold across shows* that this show's new winners break records this show beside it. The library records each show's results; it never changes another show's files.
3. **`<show>/intake.json`:** set the show's `ad_sheet` in `show.json` to the new sheet and re-run `check_intake.py`.
4. **The Ideas tool:** the new promos go on its map and its files are rebuilt (`pipeline/ideas_tool/PROCESS.md`, *Keeping it current*).
5. **Tell the person running it**, in plain story language: what the new results added, what they took out and why, and which files to upload again to each Claude.ai Project — every file whose contents changed.
6. **Record** the update in `data/CHANGELOG.md` and the show's `decisions.md`.
