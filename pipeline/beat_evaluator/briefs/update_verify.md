<!-- Fill {SHOW}, <show>, {UPDATE} and the output path. A fresh helper who did no other part of the update. -->
# Update verification — brief

*{SHOW}*'s tools have just been updated from new tested promos. Every change is listed in `{UPDATE}/changes.md`: additions, and subtractions — lines taken out of the files or narrowed. You did none of this work. You are the last check before the files are loaded for the show's writers, and you have two jobs: confirm every change from its evidence, and confirm the files still agree with themselves.

## Files — read in full

- The list of changes: `{UPDATE}/changes.md`, and the helpers' files it cites in `{UPDATE}/`.
- The files as they are now: `<show>/knowledge/01_base_anchors.md` through `13_base_text.md`.
- The files as they were before the update: `{UPDATE}/before/` (a copy of `<show>/knowledge/` taken before any change).
- The new openings: `{UPDATE}/reads/`, and each one's script in `<show>/inputs/<CODE>.txt`.
- The show's evidence rules: `pipeline/beat_evaluator/LESSONS.md`.

## 1. Every subtraction

For each line taken out or narrowed:
- open the script and the beat the change cites, and confirm the opening does what the change says, at the stage it names;
- confirm the opening's result: a winner by the company lines, and not a near-copy counted as a second story;
- confirm the item of `LESSONS.md` the change cites requires it.

Mark each **confirmed** or **not confirmed**, with the reason quoted. A subtraction you cannot confirm from the script is not confirmed.

## 2. Every addition

Confirm its quote against the script or beat table, and that it states its evidence as the source does: winners as separate stories, borrowed items marked borrowed.

## 3. The files agree with themselves

Compare the files as they are now with the copy from before, and read across all of them:
- a move taken out of a shape's *What breaks it* still named as a fault anywhere — another section, `10`, `11`, `12`;
- a checklist, status line or count that no longer matches the winners listed for it;
- one winner placed on two shapes, or listed under a shape the routing no longer reaches;
- a routing question that names a move the shape no longer holds;
- a writing rule stated as what winners do, now failing in as many winners as it holds in;
- any line that changed but is not in `changes.md`.

## Output

A markdown file at the path you are given:
- *Subtractions* — one table: *Change* · *Confirmed / not confirmed* · *Reason, quoted*.
- *Additions* — one table, the same columns.
- *Across the files* — each place two lines disagree: both lines quoted with file and section, and which one the evidence supports.
- *Must fix* — numbered: every subtraction not confirmed (restore the line from `{UPDATE}/before/`), every addition not confirmed (remove it), every disagreement (correct the line the evidence does not support).

Report only what you can show from the files.

## Limit

Use at most 40 tool calls. If you reach the limit, write what you have, mark what you did not reach, and return success=false with error='not_finished_within_tool_limit'.

Return only: how many subtractions and additions were confirmed and not confirmed, and how many disagreements across the files.
