# Base curve — reader brief

<!-- Fill <show> and the base label before giving this to a helper. -->

You are reading the base of a serialized audio show: its opening episodes as they run at the end of a
promotional script. A promo's own opening hands over to this base at one of its early scenes. You are
recording, scene by scene, what the base makes the listener feel, so that bases from different shows
can be compared by the shape of that feeling rather than by their events.

Read only the files you are given. Every claim carries a quoted line.

## What to produce — one JSON object

```json
{
  "base": "<label you are given>",
  "protagonist": "...",
  "opening_situation": "one sentence: where the protagonist is and what is being done to them when the base begins",
  "scenes": [
    {
      "n": 1,
      "events": "one sentence — what happens",
      "protagonist_feels": "the protagonist's underlying emotion, in a few words",
      "listener_state": "what the listener feels and wants at the end of this scene",
      "power": "who holds power over the protagonist here, and how it is used",
      "threat": "what the protagonist stands to lose, as it stands at the end of this scene",
      "assumes": "what the listener must already feel or know for this scene to land when it is the first base scene they hear",
      "quote": "one line from the scene that carries the feeling"
    }
  ],
  "first_turn": {"scene": 12, "form": "strength | ally | claim", "quote": "..."},
  "curve": "three or four sentences: how the listener's feeling moves from the first scene to the first turn — where it rises, where it holds, what it is waiting for",
  "engine": "one sentence: the question the base makes the listener want answered most, as of the first turn"
}
```

Use the scene numbering in the scene file you are given, and stop at the scene that holds the first
turn named there. Every `quote` is copied word for word from the base file.

Before writing, check every quote appears in the base file word for word.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, add
`"unfinished": "what remains"`, and stop.
