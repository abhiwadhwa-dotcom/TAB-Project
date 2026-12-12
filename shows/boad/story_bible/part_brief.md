# Story bible — part reader brief

You are reading 20 consecutive chapters of *Bride of a Dragon*, a serialized audio show told mostly
in the first person by its protagonist, Isobel. Four other readers are reading the other 80 chapters;
your part will be joined with theirs into one story bible. Report only what your chapters show, and
quote it.

Read your whole file, in order, before writing anything.

## What to produce — one JSON object

```json
{
  "chapters": "21-40",
  "chapter_lines": [
    {"ch": 21, "title": "...", "pov": "who narrates", "what_happens": "two or three sentences",
     "listener_gets": "the one thing a listener comes away with — a reveal, a turn, a new danger, a payoff"}
  ],
  "cast": [
    {"name": "...", "aliases": ["..."], "who": "role and position", "wants": "...",
     "power_over": ["who they hold power over, and how"],
     "changes": [{"ch": 24, "change": "...", "quote": "..."}],
     "first_seen": 21}
  ],
  "relationships": [
    {"between": ["A", "B"], "state_at_start": "...", "state_at_end": "...",
     "turns": [{"ch": 27, "turn": "...", "quote": "..."}]}
  ],
  "world_rules": [
    {"rule": "something that is true or impossible in this world", "ch": 22, "quote": "..."}
  ],
  "secrets": [
    {"secret": "something a character or the listener does not yet know",
     "hinted": [{"ch": 23, "quote": "..."}],
     "revealed": {"ch": 38, "to_whom": "who learns it", "quote": "..."},
     "status_at_end_of_part": "hinted | revealed | still open"}
  ],
  "threads": [
    {"thread": "a question the story keeps the listener holding", "opened_ch": 21,
     "advanced": [{"ch": 30, "how": "..."}], "closed_ch": null}
  ]
}
```

- `chapter_lines`: one entry for every chapter in your file, in order.
- `cast`: everyone named who acts or is acted upon in your chapters. People mentioned only in passing
  go in with `"who"` describing how they are mentioned.
- `secrets` includes things the listener is told but a character is not, and things the listener is
  not yet told. A secret that was revealed before your part and is only referred to is not listed.
- Every `quote` is copied word for word from your file, one or two sentences long.

## Before writing

Check every quote appears in your file word for word, and that each person named as doing or saying
something is the one who does it in the text.

## Output

Write the JSON to the path you are given.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, add
`"unfinished": "what remains"`, and stop.
