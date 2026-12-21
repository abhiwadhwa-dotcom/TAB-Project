<!-- Fill {SHOW}, <show>, {SHAPE}, {UPDATE}, {NEW WINNERS} and {NEW LOSERS} (the codes on this shape), and the output path. One helper per shape that gains a new opening. -->
# Shape update — brief

*{SHOW}* has new tested promos, and the routing places some of them on the shape **{SHAPE}**. You are re-learning this shape from all its winners, old and new, the way it was first built, and setting out exactly what the new openings add to its entry and what they take away.

## Files — read in full

- The shape's entry: `<show>/knowledge/09_opening_shapes.md` — **{SHAPE}**, every section.
- How shape entries are laid out: `pipeline/beat_evaluator/templates/shape_entry.md`.
- The shape's existing winners' beat tables: `<show>/openings/results/` and `<show>/knowledge/07_winning_openings.md`; for a borrowed shape, its source show's winners (`<show>/borrowing/source_arcs/`).
- The new openings on this shape: {NEW WINNERS} and {NEW LOSERS}, in `{UPDATE}/reads/`, each with its script in `<show>/inputs/<CODE>.txt`.
- The routing result for them: `{UPDATE}/rules_update.md`.
- The handover: `<show>/knowledge/01_base_anchors.md`.
- Near-copies: `{UPDATE}/copies.json` — near-copies count as one story.
- The show's evidence rules: `pipeline/beat_evaluator/LESSONS.md`, items 6–9 and 14–18.

## First: does each new winner belong here?

Read each new winner's beats against the shape's stages. Where it moves the listener the same way through the same stages, it belongs. Where it does not, say so, and say which stage it leaves — it may be another shape, or a new one.

## Then, for the winners that belong — every section of the entry

- **The stages.** Does each new winner pass through each stage as the entry describes it? Quote the beats.
- **The checklist.** For each move the entry says every winner makes: does each new winner make it? A move a new winner skips is no longer made by every winner of the shape.
- **Illustrative paths.** Each new winner's path through each stage, in one line with its beats. Name any path already in the entry that is the same.
- **What breaks it.** For each fault: does a new winner make the move? By `LESSONS.md` 6, a move a winner of the shape makes is not a fault of that shape; it moves under *Not a fault on this show*, naming the winner and beat.
- **Borrowed items.** Each item marked borrowed or not yet run here that a new winner plays; it becomes this show's own (`LESSONS.md` 14).
- **The status line.** The shape's evidence as it now stands, in separate stories.

## Output

A markdown file at the path you are given:
- *Belongs here* — each new winner, yes or no, with the stage that decides it.
- *Additions* — numbered; each: the section, the line to add, the evidence (code and beat quoted).
- *Subtractions* — numbered; each: the line now in the entry (quoted), what replaces it, the evidence (code and beat quoted), and the item of `LESSONS.md` that requires it.

Before finishing, check every quoted beat and line against its source, and every sentence where a named person does, says or feels something against the script.

## Limit

Use at most 30 tool calls. If you reach the limit, write what you have, mark what you did not reach, and return success=false with error='not_finished_within_tool_limit'.

Return only: how many new winners belong, and how many additions and subtractions.
