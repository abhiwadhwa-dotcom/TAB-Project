<!-- Fill {SHOW}, <show>, {UPDATE} (the update's folder) and the output path. One helper. -->
# Rules update — brief

*{SHOW}* has new tested promos. Their openings have been read into beat tables and sorted by result. You are testing the show's routing questions and writing rules on the new openings, the way they were first tested on the show's winners.

## Files — read in full

- The routing questions: `<show>/knowledge/10_shape_routing.md`.
- The writing rules: `<show>/knowledge/11_writing_rules.md`.
- The shapes, for what each shape's stages hold: `<show>/knowledge/09_opening_shapes.md`.
- The new openings: `{UPDATE}/reads/winners.json`, `{UPDATE}/reads/losers.json`, `{UPDATE}/reads/near.json`, and each one's script in `<show>/inputs/<CODE>.txt`.

## 1. Routing — every new opening, blind

Take each new opening's beat table and answer the routing questions in order, from the body of the opening, as `10` sets them out. Record, per opening: each question's answer with the beat that decides it (quoted), and the shape the questions land on — or *two shapes remain*, or *no shape matches*, as `10` describes. Do this before reading any shape's *Contents* list of winners, so the questions alone decide.

## 2. Writing rules — every new winner

For each rule in `11`: does the new winner follow it? Quote the line that shows it either way. A rule a new winner does not follow gains that winner among those it fails in.

## Output

A markdown file at the path you are given:
- *Routing* — one table: *Opening* · *Result group* · *Answers, with deciding beats* · *Shape landed on*.
- *Writing rules* — one table per rule: *Winner* · *Follows it?* · *Line quoted*. Under each, the rule's count before and after: winners it holds in, winners it fails in.

Before finishing, check every quoted beat and line against its source.

## Limit

Use at most 30 tool calls. If you reach the limit, write what you have, mark what you did not reach, and return success=false with error='not_finished_within_tool_limit'.

Return only: how many openings landed on each shape, how many on none, and any writing rule that now fails in as many winners as it holds in.
