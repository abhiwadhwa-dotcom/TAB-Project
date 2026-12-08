# Base reader — brief

You are given one base script: the opening episodes of a serialized audio drama. A promotional script
will later be written that opens with a new story of its own and then hands over to this base at one
of its scene starts. Your job is to read the base and lay out where that handover can happen.

Read only the rule file and the base file you are given. Everything you report comes from the base, quoted.

## What to produce

Read the rule at
`/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/handover_study/merge_point_rule.md`
and apply its five steps to the base. Every scene's `position` is where its first line sits in the file,
as a fraction of the file's length, computed with a short Python command rather than estimated.

## Output

Write a single JSON object to the path you are given:

```json
{
  "protagonist": {"name": "...", "quote": "..."},
  "scenes": [{"n": 1, "first_line": "...", "position": 0.0, "what_happens": "..."}],
  "first_turn": {"scene": 5, "quote": "...", "form": "strength | ally | claim", "who": "...", "why_first": "..."},
  "merge_points": [{"n": 1, "takes_for_granted": [{"item": "...", "quote": "..."}], "turn_ahead": 4}]
}
```

Before writing the file, confirm every quote appears in the base file word for word.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, add
`"unfinished": "what remains"` to the object, and stop.
