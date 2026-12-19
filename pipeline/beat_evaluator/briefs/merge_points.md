<!-- Fill {SHOW} and <show> before giving this to a helper. -->
# Merge points — brief

You are finding where promo openings for *{SHOW}* may hand over to the show's base. Apply the rule in `/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/handover_study/merge_point_rule.md` exactly, every step, to the base in `<show>/inputs/<base file>`. Read the rule in full first, then the base in full.

## What to produce — one JSON object

```json
{
  "protagonist": {"name": "...", "suffering_quote": "..."},
  "scenes": [
    {"n": 1, "first_sentence": "...", "start_fraction": 0.00, "place": "...", "pov": "..."}
  ],
  "first_turn": {"scene": 12, "form": "strength | ally | claim", "quote": "...", "brought_by": "...",
                 "why_nothing_earlier": "..."},
  "quarter_line": {"last_scene_starting_within_first_quarter": 3},
  "merge_points": [
    {"n": 1, "first_sentence": "...", "start_fraction": 0.00,
     "takes_for_granted": [
       {"item": "where the protagonist is | what has been done to them | who holds power | what they know and do not know | who or what is treated as familiar",
        "assumed": "...", "quote": "the line that assumes it"}
     ]}
  ],
  "base_ending": {"last_scene": "...", "what_it_plants_for_the_next_episode": "...", "quote": "..."}
}
```

`start_fraction` is computed from the text's length, not estimated: the character offset of the scene's first sentence divided by the base's length. Every quote is copied word for word from the base.

## Output

Write the object to the path you are given. Before writing, check every quote against the base word for word.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, add `"unfinished": "what remains"`, and stop.
