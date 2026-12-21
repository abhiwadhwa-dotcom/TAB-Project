<!-- Fill {SHOW}, <show>, {CODE}, {SHAPE}, {READ FILE}, {DRY RUN FILE} and the output path. One helper per new winner. -->
# Update check — brief

*{SHOW}* has a new winning promo, **{CODE}**. Its opening has been read into a beat table, and the show's Beat Evaluator has judged it blind. You are checking the new winner against everything the show's files already say about openings like it, line by line, so that what it teaches is added where it agrees with the files and set before the show's owner where it goes against them.

## Files — read in full

- The new winner's opening read, with its beat table: {CODE}'s entry in `{READ FILE}`, and its script `<show>/inputs/{CODE}.txt`.
- The tool's blind verdict on it: `{DRY RUN FILE}`.
- Its shape's entry in `<show>/knowledge/09_opening_shapes.md` — **{SHAPE}** — every section: the stages, the checklist, *Illustrative paths*, *What breaks it*, *Not a fault on this show*, its status line.
- The routing questions: `<show>/knowledge/10_shape_routing.md`.
- The writing rules: `<show>/knowledge/11_writing_rules.md`.
- The handover: `<show>/knowledge/01_base_anchors.md`.
- The rules that hold across shows: `pipeline/library/README.md`, *Rules that hold across shows*, and the shape's row in *Shapes*.
- Which openings are near-copies: `<show>/openings/copies.json`.

## What to check, in order

1. **The verdict.** PASS or FAIL, and the shape the tool named. Where the tool named a different shape from {SHAPE}, or none, say so, and which routing question sent it there.
2. **The checklist.** For each move the entry says every winner of the shape makes: does {CODE} make it? Quote the beat.
3. **What breaks it.** For each fault: does {CODE} commit it, at the stage the fault names? Quote the beat. Test what the fault does to the listener, not the object it names.
4. **The paths.** For each stage of the shape: the path {CODE} takes through it, in one line, with its beats — a candidate for the stage's *Illustrative paths*. Where the entry already holds a path the same as this one, name it.
5. **The writing rules.** For each rule in `11`: does {CODE} follow it? Quote the line where it does not.
6. **The handover.** Where {CODE} hands over, by `01`, and whether it does so before the first turn in the protagonist's favour (the merge point rule).
7. **Borrowed items.** Each item of the entry marked borrowed or not yet run here that {CODE} plays: quote the beat.
8. **Near-copies.** Whether {CODE} is a near-copy of an opening already in the files (`copies.json`, or reading both), and that opening's result.

## Sort every finding into one of two lists

**Fits what is there** — adds to the files without changing anything they already say:
- a stage path not yet in *Illustrative paths*;
- a borrowed item {CODE} plays, which becomes this show's own;
- a checklist move, writing rule or routing question {CODE} bears out — the winner joins those it holds in;
- a near-copy of an opening already in the files, with the same result.

**Goes against what is there** — would change something the files say:
- the tool's verdict is FAIL, or it named a different shape or none;
- {CODE} skips a move the checklist says every winner of the shape makes;
- {CODE} commits a fault under *What breaks it* — by the show's own rule, a move a winner of the shape makes is not a fault of that shape;
- {CODE} does not follow a writing rule in `11`;
- {CODE} hands over after the first turn in the protagonist's favour, or the library's row or rules say otherwise of this shape;
- {CODE} is a near-copy of an opening the files hold with a different result.

For each finding in the second list give: **the line now in the files**, quoted, with file and section · **the new evidence**, code and beat quoted · **what the show's rules say follows** (from `pipeline/beat_evaluator/LESSONS.md`, by number) · **what would change in the files** if the owner accepts it, in one line.

## Output

A markdown file at the path you are given: *Verdict*, then *Fits what is there* and *Goes against what is there*, each finding numbered. Before finishing, check every quoted beat and line against its file, and every sentence where a named person does, says or feels something against the script.

## Limit

Use at most 30 tool calls. If you reach the limit, write what you have, mark what you did not reach, and return success=false with error='not_finished_within_tool_limit'.

Return only: the verdict, the shape, and how many findings are in each list.
