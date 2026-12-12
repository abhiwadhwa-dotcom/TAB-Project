# Bottom-funnel read — brief

Bride of a Dragon is a serialized audio show. A promo script runs as an ad: a PS (the ad's text), then
the writer's own opening, then the show's base (chapters 1 to 5, sometimes edited), ending on a
cliffhanger and "Download now". A listener who downloads lands at **episode 6**. Some promos bring
cheap downloads, but those listeners stop before paying. You are reading one promo to find what it
leads a listener to expect, and whether episodes 6 to 20 give them that.

## Files

All in `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/inputs/`:
- your promo: `<CODE>.txt` (the code you are given). The PS that ran is named in your instructions.
- `RCPI8818.txt` — a promo on the same base whose listeners do go on to pay. Use it only for comparison.
- `chapters_01_05.txt` — the show's chapters 1–5, the source of the base.
- `chapters_06_20.txt` — chapters 6–20, what a downloaded listener hears next.

Read all four in full. Text exported from Google Docs may carry `\` escapes and `**` markers; ignore them.

## What to produce

**1. The promises.** Every question or expectation the promo leaves the listener holding when it ends:
what the PS that ran asks or teases, what the writer's opening sets up, and what the final cliffhanger
and closing questions ask. For each: quote the line from the promo, and say which part it comes from
(`ps`, `opening`, `base`, `ending`).

**2. The payoff.** For each promise, the first place in chapters 6–20 where the show picks it up —
chapter number and a quoted line — and whether that answers it, advances it, or leaves it untouched.
`not in 6–20` when it never appears.

**3. The changes.** Every place where the promo tells the story differently from chapters 1–5 and the
difference matters to a listener arriving at episode 6: a fact, a character, a relationship, an event,
a name, a cause, a motive. Quote the promo line and the chapter line it differs from, and say what
episode 6 onward assumes instead.

**4. Whose story.** Who the opening follows and how it frames them — and who chapters 6–20 follow and
how. Quote one line from each side.

**5. Against RCPI8818.** In a few sentences: what this promo does that RCPI8818 does not, judged
on points 1–4 only, with a quote for each difference.

**6. Your reading.** One paragraph: the most likely reason a listener who downloaded from this promo
would stop within the first few episodes, resting on points 1–5. Name the point it rests on. Where
the evidence is thin, say so.

## Output

Write a markdown file to the path you are given, with the six numbered sections above as headings,
starting with a line giving the code and the PS that ran.

Before writing, re-read every quote against its file and confirm it appears there word for word, and
that every character named as doing or saying something is the one who does it in the text.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the
sections left unfinished, and stop.
