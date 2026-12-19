<!-- Fill {SHOW}, {PROTAGONIST}, {SOURCE SHOW} and <show> before giving this to a helper. One helper per shape. -->
# Opening shape — writer brief

You are writing one entry of *{SHOW}*'s opening-shapes file: the shapes a promo's opening can follow before the show's base takes over. A writer reads your entry to build an opening; the evaluator reads it to judge one and to draw fixes from it. Everything in it is about this show.

## Files

Your shape's sources are named in your instructions: this show's winning scripts of the shape (with their beat reads), or a borrowed arc's verdict and rebuilt table. Read them in full. Also read in full:
- `<show>/knowledge/01_base_anchors.md`
- `<show>/knowledge/02_world_rules.md`
- `<show>/knowledge/03_characters.md`
- `<show>/knowledge/04_relationships.md`
- `<show>/knowledge/05_true_to_show.md`
- `<show>/openings/FINDINGS.md`
- The layout, with every heading and what goes under it: `pipeline/beat_evaluator/templates/shape_entry.md`

## The entry

Follow `shape_entry.md` exactly — the same headings, in the same order, for every shape of every show. Where a section has nothing yet, it keeps its heading and says so in one line.

What goes in the sections that need judgement:

- **What every winner of this shape does** — only what is true of every winning script of the shape, each item with the scripts and beats that show it. For a borrowed shape: read from the source show's winners, rewritten in this show's terms, the source scripts named once at the top and the whole list marked borrowed; items about something this show lacks are dropped, with the count of dropped items and why.
- **Illustrative paths**, under each stage — the different ways winners have played that stage, each naming its script. Only from real winning scripts. For a borrowed shape, each path names its source scripts and says it has not yet run here; a source path that depends on something this show lacks is listed as *Not carried over*, with the reason. A path the source show derived from a fix rather than a winner is not carried.
- **What breaks it** — built as `pipeline/beat_evaluator/PROCESS.md` Step 7 sets out: candidate faults from what the base needs and from what every winner of the shape does, each labelled by its source. The fault test (Step 9) keeps those a losing story commits and adds any faults found in losers.

## Every line is about this show

People, places, objects and events in the entry are {SHOW}'s. Where a source describes something by its own scenes, characters or quotes, carry over what it does to the listener and write it with this show's people.

## Before writing the file

1. Every claim about the show carries the file and chapter it rests on. Open the file and confirm it says so.
2. For every sentence where a named person does, says or feels something, confirm it against the source you took it from.
3. Read the entry for any name, object or mechanic from another show's world, and rewrite it.

## Output

Write the entry to the path you are given.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the unfinished parts, and stop.
