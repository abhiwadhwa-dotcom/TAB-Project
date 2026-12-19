<!-- Fill {SHOW}, {PROTAGONIST}, {HERO} and <show>, and name the files under review. A fresh reviewer for every round. -->
# Review — brief

Files have been written for *{SHOW}*'s Beat Evaluator. You did not write them. Your job is to find what is wrong in them before they go into the tool.

## Files — read all in full

- The files under review, named in your instructions.
- The show's other knowledge files: `<show>/knowledge/01_base_anchors.md` through `13_base_text.md`.
- The story bible: `<show>/story_bible/story_bible.md`.
- The show's chapters 1–20, to settle any fact: `<show>/inputs/chapters_001_020.txt`.
- The lessons every file is checked against: `pipeline/beat_evaluator/LESSONS.md`.

## What to look for

1. **Wrong about the show.** A fact, a person's action or feeling, a rule of the world, a chapter number or a scene number that the show's files do not support. Check every sentence where a named person does, says or feels something against its source.
2. **Contradiction.** Two places saying different things about the same fact — what {PROTAGONIST} knows at the handover, who holds power over her, what a base scene takes for granted, {HERO}'s stance — or a file contradicting another file.
3. **Overlap.** Two shapes a writer could not tell apart, or whose example paths follow the same beats. Name what, if anything, separates them.
4. **Another show showing through.** Any person, object or mechanic from a show this one borrows from; any move the borrowed arc depended on that this show's base does not deliver.
5. **The handover.** For each shape, whether its last beat sets up everything its merge scene takes for granted in `01`, item by item.
6. **Status and evidence.** Whether each status line, checklist and path states its evidence as its source states it; near-copies counted as one story; borrowed items marked borrowed.
7. **The lessons.** Any line that breaks an item in `LESSONS.md`.

For the system prompt, also: every file and section it points to exists under that name; it carries routes only — no story content, no script codes, no names; its output format describes fields, with no prohibitions.

## Output

A markdown file at the path you are given: one section per file, then *Across files*. Each finding: the file and the line (quoted), what is wrong, the source that shows it (file and line, quoted), and the correction. Mark each **must fix** (wrong, contradicting, breaks a lesson) or **should fix** (overlap, clarity).

Report only what you can show from the files. Where a file is clean on a point, say so in one line.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark what you did not reach, and stop.
