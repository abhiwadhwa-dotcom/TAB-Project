# Opening re-read — brief

Read `/Users/abhiwadhwa/Documents/TAB-Project/shows/lunar/openings/opening_read_brief.md` in full first: produce exactly the object it describes, with every field, for each script you are given. This re-read changes one thing — **where the opening ends**.

## Where the opening ends

Read *Finding the handover* in `/Users/abhiwadhwa/Documents/TAB-Project/shows/lunar/knowledge/01_base_anchors.md` again: it has changed. The opening runs from the first line of the story body (after the PS block) to the line from which the script follows the base's own text (`/Users/abhiwadhwa/Documents/TAB-Project/shows/lunar/knowledge/13_base_text.md`), in order, to the end — small wording changes aside. Everything before that line is the opening, including the ball scenes the writer retells in their own words.

For each script you are given a hint: a sentence where a check found the base's own text running word for word. The handover is at or before it — find the exact first line from which the script follows the base, and set `handover.base_scene` to the base scene that line sits in (`partway` noted in `handover.note` when it is not the scene's first line).

## Two additions to each beat

```json
{"n": 1, "what_happens": "...", "underlying_emotion": "...", "listener_state": "...",
 "retells": "own | base scene N"}
```

`retells`: `own` when the beat is the writer's own material; `base scene N` when it retells that base scene in the writer's words. In `handover.note`, list what the retold scenes change from the base (who acts, what is added, what is left out).

`opening_turn` and `hero_in_the_opening` are read over the whole opening, the retold scenes included.

## Output

A list of objects, one per script, written to the path you are given. Every quote copied word for word from the script; check them with python3 before finishing, and check each character named as doing something is the one who does it.
