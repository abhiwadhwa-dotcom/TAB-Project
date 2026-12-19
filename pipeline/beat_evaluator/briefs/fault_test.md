<!-- Fill {SHOW} and <show> before giving this to a helper. One helper per shape, or per two small shapes. -->
# Fault test — brief

Each shape in *{SHOW}*'s opening-shapes file ends with a list headed *What breaks it*: candidate faults, written from what the base needs and from what every winner of the shape does. You are testing each candidate against this show's winning and losing openings, and looking in the losers for faults the list does not have.

A losing promo can lose for many reasons — its hook, its PS, its opening, its handover. A move found in one loser does not show the move caused the loss. So losers here test faults; they do not, on their own, make them.

## Files — read in full

- The shapes: `<show>/knowledge/09_opening_shapes.md` — your shape's entry.
- The routing: `<show>/knowledge/10_shape_routing.md` — which losers sit on your shape.
- The winning openings, each with its beats: `<show>/openings/results/` (winners) and `<show>/knowledge/07_winning_openings.md`.
- For a borrowed shape, its source show's winners: the source arc's entry in `<show>/borrowing/source_arcs/<ARC>.md` and its winners' beat tables where the source show keeps them. A move a winner of the shape makes on any show protects it.
- The losing openings, each with its beats: `<show>/openings/losers/results/`.
- Which winners and losers are near-copies of each other: `<show>/openings/copies.json` — near-copies count as one story.

## For every candidate fault in your shape's *What breaks it*

From the beat tables:
- **Winners of this shape** — on this show and, for a borrowed shape, on its source show: does any commit the fault? Quote the beat (show, code, number, text).
- **Winners of other shapes** — does any commit it? Quote the beat.
- **Losers** — which commit it? Code and beat quoted, and how many separate stories that is. For a fault labelled *(the shape)*, count the losing openings the routing places on your shape. For a fault labelled *(the base)*, count any losing opening that hands over at the same base scene; a winner of any shape that hands over at that scene and makes the move protects it, as a winner of your shape does.
- **The shape's source** — where your shape's status line says it follows a TAB arc, that arc's winners are winners of your shape, on another show.

A fault is committed when the opening does what the fault describes, at the stage the fault names. Where a fault is written around one shape's particular events, test what it does to the listener, not the object.

Place it in one group:
- **Confirmed** — no winner of this shape commits it, and two or more separate losing stories do.
- **Seen once** — no winner of this shape commits it, and one losing story does.
- **Waiting for a loser** — no winner and no loser commits it. It stays out of *What breaks it* and is listed in your file, so it can join when a losing story commits it.
- **Not a fault on this show** — a winner of this shape commits it, on this show or the source show. It moves under *Not a fault on this show*, with the winner and beat.

## Then, faults the list does not have

Read every loser that the routing (`<show>/knowledge/10_shape_routing.md`) places on your shape. List each move it makes that no winner of the shape makes. A move made by two or more separate losing stories, and by no winner of the shape, is proposed as a new fault, labelled *found in losers*, with every story quoted. A move made by one story is listed as a lead, not a fault.

Where a loser's opening carries no fault on the list and no move a winner lacks, write it under *Unexplained* with one line on what it does — its loss may lie in its hook or PS, outside the opening.

## Output

A markdown file at the path you are given: one table for the candidate faults (*Fault* quoted · *Winners of the shape* · *Other winners* · *Losers, as stories* · *Group*), then *Proposed from losers*, *Waiting for a loser*, *Leads*, *Unexplained*. Every beat quoted from the beat tables.

Before writing, check every quoted beat against its beat table.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark what you did not reach, and stop.
