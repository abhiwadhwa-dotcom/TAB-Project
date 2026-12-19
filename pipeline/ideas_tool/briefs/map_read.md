<!-- Fill {SHOW}, {PROTAGONIST} and <show> (the show's folder, as an absolute path) before giving this to a helper. -->

# Brief — one map entry per promo

You are reading promo scripts for the audio show *{SHOW}* and writing a short, factual entry for each, so a team can see at a glance what situations and ways of telling have already been used.

## What a promo script is
Each file is one promo: a topsheet (title, notes), one or more PS blocks (short ad texts that play first), then the story body. The body is an **opening** written for the promo, followed by the show's **base** — a fixed run of scenes from the show itself. The opening is what you describe. Read ``<show>/knowledge/01_base_anchors.md`` once, before your first script: its scene list and "Finding the handover" tell you where an opening ends and the base begins. Some promos have little or no opening of their own and run the base almost from the start — say so when that is the case.

## Read
For each script in your list, open `<show>/inputs/<CODE>.txt` and read the topsheet, every PS block, and the whole opening up to the handover, in full. Read a little past the handover to confirm where it is.

The files you need are those two. The rest of the project — results, spreadsheets, other knowledge files, other folders — is outside this task.

## Write
One block per script, in this exact shape:

```
### <CODE> — <title from the topsheet>
- **Adapted from:** what the topsheet says the opening was adapted from (another show, another script), quoted; or "not stated".
- **PS:** each PS block in one line — what it tells and the hook it ends on.
- **Situation:** where {PROTAGONIST} is, who is with her, what is happening to her in the opening — two or three sentences.
- **Told:** person and POV; whose sides the opening shows (hers, the hero's, the antagonist's, a narrator's); any device — told from outside then her voice, flash-forward, prologue on another side, two threads cut together, frame narrator.
- **Sells:** every reason to keep listening the PS and opening give — what the listener is led to expect, wonder about or wait for — each with a short quote.
- **Turn:** the beat where something powerful turns toward {PROTAGONIST}, quoted, and where it falls (beat N of roughly M); or "no turn".
- **Handover:** the opening's last line, quoted, and the base scene it reaches.
- **In one line:** the situation and the way it is told, in 20 words or fewer.
```

Describe; leave out judgements of quality or likely performance.

## Before you finish
Re-read your file. For every sentence that says a character did, said or felt something, check it against the script text. Fix anything you cannot find in the text.

## Limits
Write all your blocks to the output file named in your task, appending as you go so nothing is lost. If you have not finished within 25 tool calls, stop, make sure every finished block is in the file, and end your reply with `UNFINISHED: <codes>`.

Reply with only: the number of blocks written, and any unfinished codes.
