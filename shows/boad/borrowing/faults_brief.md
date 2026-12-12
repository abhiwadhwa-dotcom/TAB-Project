# Fault check — brief

Each of the five shapes in Bride of a Dragon's opening-shapes file ends with a list headed *What breaks
it*. Many of those faults were borrowed from another show. A fault only counts on this show if the
openings that worked here do not commit it. You are testing every fault against this show's thirteen
cheap-download openings.

## Files — read in full

- The shapes: `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/knowledge/09_opening_shapes.md`
- The thirteen openings, each with its PS, its turn and its full beat table:
  `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/knowledge/07_winning_openings.md`
- What the show holds back: `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/knowledge/05_true_to_show.md`

The thirteen all drew cheap downloads. One, RCPI8818, also kept its listeners. The other twelve lost
their listeners after download.

## For every fault in every shape's *What breaks it*

Decide, from the beat tables and PS texts in `07`:
- **RCPI8818** — does its opening commit this fault? If yes, quote the beat (number and text).
- **The twelve** — which of them commit it? For each, the code and the beat quoted.

A fault is committed when the opening does what the fault describes, at the stage the fault names.
Where a fault is written for one shape's particular events (for example, a ring), test what it does to
the listener, not the object: does the opening do the equivalent thing?

Then place the fault in one of four groups:
- **A — RCPI8818 commits it.** It cannot be a fault on this show as stated.
- **B — only some of the twelve commit it, and it concerns what the opening promises** (her nature, a
  secret, the curse, the bloodline, the grandmother, the pendant, a past the show contradicts). It is
  consistent with losing listeners after download.
- **C — some of the twelve commit it, and it concerns anything else** (timing, pacing, where the turn
  falls, who appears, how she arrives). Openings that commit it still drew cheap downloads, so it is
  not shown to cost downloads on this show.
- **D — none of the thirteen commit it.** Untested on this show.

## Output

A markdown file at the path you are given: one table per shape, columns *Fault* (its bold heading,
quoted), *RCPI8818* (no, or the beat quoted), *The twelve* (none, or codes with beats quoted),
*Group*. Then a short section per shape listing the group-A faults with one sentence each on what
RCPI8818 does.

Before writing, check every quoted beat against `07`.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark what
you did not reach, and stop.
