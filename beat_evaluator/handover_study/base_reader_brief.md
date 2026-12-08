# Base reader — brief

You are given one base script: the opening episodes of a serialized audio drama. A promotional script
will later be written that opens with a new story of its own and then hands over to this base at one
of its scene starts. Your job is to read the base and lay out where that handover can happen.

Read only the base file you are given. Everything you report comes from it, quoted.

## What to produce

**1. The heroine.** Name the character whose suffering and rise the base follows, with one quoted line
that shows it.

**2. The scenes, in order.** Split the base into scenes. A new scene starts where the place, the time,
or the point-of-view character changes. For each scene give:
- `n` — its number, in order
- `first_line` — its first sentence, quoted word for word
- `position` — where that line sits in the file, as a fraction of the file's length, computed with a
  short Python command rather than estimated
- `what_happens` — one sentence

**3. The first turn.** The first moment in the base where a powerful presence turns toward the heroine
— recognises her, claims her, or takes her side. Give the scene number, the line where it happens
(quoted), who turns toward her, and one sentence on why this is the first such moment and not an
earlier one.

**4. The merge points.** Every scene from the first scene up to and including the scene holding the
first turn. For each, give:
- `n` — the scene number
- `takes_for_granted` — what this scene assumes is already true when it starts, as short items: where
  the heroine is, what has been done to her, who holds power over her, what she knows and does not
  know, and any person or object the scene treats as already familiar to the listener. Each item
  cites the line in the scene that assumes it, quoted.
- `turn_ahead` — how many scenes from this one until the first turn (0 for the turn's own scene)

## Output

Write a single JSON object to the path you are given:

```json
{
  "heroine": {"name": "...", "quote": "..."},
  "scenes": [{"n": 1, "first_line": "...", "position": 0.0, "what_happens": "..."}],
  "first_turn": {"scene": 5, "quote": "...", "who": "...", "why_first": "..."},
  "merge_points": [{"n": 1, "takes_for_granted": [{"item": "...", "quote": "..."}], "turn_ahead": 4}]
}
```

Before writing the file, confirm every quote appears in the base file word for word.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, add
`"unfinished": "what remains"` to the object, and stop.
