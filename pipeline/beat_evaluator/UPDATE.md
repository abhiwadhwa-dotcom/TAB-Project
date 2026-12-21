# Updating a show's tools with new results — the process

**What it is.** When a show has tested more promos, its Writing Test and Ideas tool learn from them: new winners join the files, new losers test the faults, and the shared library records where each shape has won and lost.

**The one principle.** New results add to the files; they never quietly overrule them. Every change an update proposes is sorted into one of two lists:
- **Fits what is there** — it adds without changing anything the files already say. Applied.
- **Goes against what is there** — it would change, weaken or remove something the files say. Held, and set before the show's owner with the line now in the files, the new evidence, and what the show's own rules say should follow. Only what the owner accepts goes in.

**How it runs.** Type `/update-show <short name>` in Claude Code, on a computer or at claude.ai/code. It runs every step below and stops once, at Step U6, for the owner's decisions. It works on shows built with `/build-show`, whose files follow `FILES.md`.

**Who reads this.** Anyone updating a show. Paths in the show's folder are written `<show>/`; each update works in its own folder, `<show>/updates/<YYYY-MM-DD>/` (written `<update>/` below), which keeps every read, verdict and check the update made.

---

## What a person gives

| Give | Notes |
|---|---|
| **The ad sheet, as it stands now, exported as CSV** | The whole tab, old promos and new. In a Google Drive folder (link in the message) or in `<show>/inputs/`. |

The company lines decide every result, as in the build: **a win is CPI under $5 at $100+ spend; a loss is over $6 at $50+; $5–6 at $100+ is a near-miss and never decides a rule.**

## Helpers — the fixed split

| Job | Helpers | Cap each |
|---|---|---|
| Opening reads | about 3 scripts each, at once | 20 |
| Blind verdicts | 1 per new winner and per new loser, at once | 45 |
| Update checks | 1 per new winner, at once | 30 |
| Fault test | 1 per shape that gains a loser, at once | 30 |
| Review | 1 | 40 |
| Dry runs | 1 per submission, at once | 45 |

An update with more than 15 new promos that count is raised with the show's owner before the helpers are launched.

---

## Step U0 — What is new

1. Put the sheet in `<show>/inputs/` (from a Drive folder, as in `PROCESS.md` Step 0).
2. `python3 pipeline/beat_evaluator/tools/diff_intake.py <show> <sheet> <update>` — writes `<update>/new_results.json`: promos not in the files before, and promos whose group has changed with more spend (for example, a near-miss now a winner).
3. Where nothing new counts (only near-misses and promos with too little spend), say so to the owner and stop.

## Step U1 — Fetch the scripts

Every new or changed promo that counts, from Drive by its link, into `<show>/inputs/<CODE>.txt`, as in `PROCESS.md` Step 1.

## Step U2 — Read the new openings

1. Opening reads with `briefs/opening_read.md`, helpers told nothing about results, into `<update>/reads/winners.json`, `<update>/reads/losers.json` and `<update>/reads/near.json`.
2. Near-copies: `python3 pipeline/beat_evaluator/tools/near_copies.py <show> openings/results openings/losers/results openings/near/results <update>/reads --out <update>/copies.json`, so the show's own `copies.json` is left as it is; settle each pair that includes a new opening by reading both beat tables. A new promo that is a near-copy of one already in the files is the same story. Where the two results differ, both are recorded under *Fits what is there* as one opening that has both won and lost; it decides no rule.

## Step U3 — The tool judges every new opening, blind

One helper per new winner and per new loser with `briefs/dry_run.md`, the opening submitted as a written script, into `<update>/verdicts/<CODE>.md`. This is the first test of agreement: on a new winner, the files are expected to PASS it on a named shape.
- A new loser the tool fails is explained by the files. A new loser the tool passes is listed as unexplained (its loss may lie in its hook or PS).
- The shape each new loser is placed on is the shape it is tested against in Step U5.

## Step U4 — Check every new winner against the files

One helper per new winner with `briefs/update_check.md`, given its read, its verdict and its shape, into `<update>/checks/<CODE>.md`. Each sorts its findings into *Fits what is there* and *Goes against what is there*.

## Step U5 — Test the faults with the new losers

For each shape that gained a loser in Step U3, one helper with `briefs/fault_test.md`, given all the shape's losers, old and new, into `<update>/fault_tests/shape_<n>.md`. Compare with the shape's present *What breaks it*:
- a fault moving up — waiting for a loser to seen once, seen once to confirmed — **fits**;
- a new fault *found in losers* — **fits**, because no winner of the shape makes the move;
- any fault the test would move down or out — **goes against**.

## Step U6 — The two lists, and the owner's decisions

1. Write `<update>/changes.md`. **Fits what is there:** every finding from Steps U2–U5 in that list, with the file and section each will change. **Goes against what is there:** every finding from Steps U3–U5 in that list, each with the line now in the files (quoted, file and section), the new evidence (code and beat quoted), what the show's rules say follows (`LESSONS.md`, by number), and the one-line change if accepted. Also list in it any new winner the tool failed, and each new loser it passed.
2. **Checkpoint — the owner decides each item in *Goes against*,** one at a time, in plain story language: what the files say now, what the new winner did, and what would change. Record every decision and its reason in `<show>/decisions.md`. A rejected item is applied nowhere; its evidence stays in `<update>/`.

## Step U7 — Apply

Write the accepted changes where they live, each file stating what is true now (`LESSONS.md` 19, 20):
- **`07_winning_openings.md`** — each new winner, as in `PROCESS.md` Step 5.
- **`09_opening_shapes.md`** — new stage paths under *Illustrative paths*; borrowed items a new winner plays become the show's own; *What breaks it* and *Not a fault on this show* as the fault tests and decisions give; a shape's status line where its evidence changed.
- **`10_shape_routing.md`** and **`11_writing_rules.md`** — only as decisions give.
- **The show's openings** — the update's reads appended to `<show>/openings/results/`, `losers/results/`, `near/results/`; each new copy settled in Step U2 added to a group in `<show>/openings/copies.json`.
- **`pipeline/library/README.md`** — each shape's row: the new wins and losses by show; a borrowed shape's first result.
- **`<show>/intake.json`** — set the show's `ad_sheet` in `show.json` to the new sheet and re-run `check_intake.py`.

## Step U8 — Check, and what to re-upload

1. `check_shapes.py <show>` and `check_quotes.py` on every changed file; fix every miss.
2. One fresh review round with `briefs/review.md` over the changed files; fix every *must fix*.
3. Dry runs, blind: two winners that passed before the update (they should still pass) and one new winner.
4. **The Ideas tool:** the new promos go on its map and its files are rebuilt (`pipeline/ideas_tool/PROCESS.md`, *Keeping it current*).
5. Tell the owner, in plain language, what the update added and which files to upload again to each Claude.ai Project — every knowledge file and ideas file whose contents changed.
6. Record the update in `data/CHANGELOG.md`.
