<!-- Fill {SHOW}, {PROTAGONIST}, {MERGE SCENES} (the base scenes `01` marks as merge points, e.g. "1, 2, 3 or 4"), {WINDOW} (the episodes `05` names, e.g. "6–21") and <show> (the show's folder, as an absolute path) before giving this to a helper. -->

# Brief — raw ideas for new openings

You are collecting raw ideas for new promo openings for the audio show *{SHOW}*. A promo plays an **opening** written for it, then hands over to the show's **base** — a fixed run of scenes from the show. Your task names one **source** to draw ideas from. Other helpers are working other sources at the same time.

## Read first, in full
All paths are under `<show>/`.
- `knowledge/01_base_anchors.md` — the base scene by scene. An opening hands over at scene {MERGE SCENES}, and arrives with what that scene takes for granted.
- `knowledge/04_relationships.md` — what must be true between people when the base begins.
- `knowledge/05_true_to_show.md` — what the first episodes a new listener hears give them, and what the show holds back.
- `ideas/tried_map.md` — every promo this show has already run, one line each, then full entries. Read the table and as many full entries as you need.

Then read the files your source names.

## What an idea is
A situation and a way of telling it. One idea = one opening a writer could build, in this shape:

```
### <SOURCE>-<N> — <a short title>
- **Comes from:** where in your source this idea starts — chapter, script code, arc name, or ad — specific enough to find.
- **Situation:** what is happening, to whom, where, in the opening — two or three sentences.
- **Told:** whose voice, whose sides are shown, any device.
- **Turn:** the moment something powerful turns toward {PROTAGONIST}, and roughly where it falls.
- **Hands over:** base scene {MERGE SCENES}, and how she arrives there as that scene takes for granted.
- **Sells:** each reason to keep listening it gives, each read against `05`: given in episodes {WINDOW} (with chapter), held back (to which chapter), or contradicted.
- **Nearest on the map:** the closest promo in `tried_map.md`, by code, and what this idea does that it does not.
```

## What makes an idea useful here
- Its situation, or its way of telling, or the pairing of the two, is absent from `tried_map.md`. Write the *Nearest on the map* line honestly; an idea whose nearest promo is the same idea is a repeat, and a repeat is dropped.
- It can hand over into the base as `01` describes, with the relationships `04` requires when the base begins.
- What it sells is something `05` lists as given in episodes {WINDOW}. Where an idea's pull rests on something held back, keep it only if it is strong, and say so in *Sells*.
- It is specific: named people from the show, a place, an object, a moment — not a theme.

## Before you finish
Re-read your file. For every sentence that says a character from the show did, said or felt something, check it against the file you took it from. Fix anything you cannot find.

## Output and limit
Write to the output file your task names, appending as you go: first any lists or entries your task asks for at the top, then a heading `## Ideas`, then the ideas. Aim for 10–15 ideas. Your task gives your tool-call limit; if you reach it, stop, make sure every finished idea is in the file, and end your reply with `UNFINISHED`.

Reply with only: the number of ideas written, how many you dropped as repeats, and anything that blocked you.
