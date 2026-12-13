# Story bible — join brief

Five readers each read 20 chapters of a serialized audio show (named in your instructions) and wrote
what they found as JSON, with quotes. Join them into one story bible for the show. It will be read by writers of promo scripts and
by the tool that checks those scripts, so it says what the show IS, in plain story terms.

## Inputs

- The five part files named in your instructions. Read all five in full.
- The chapter files named in your instructions — for section 6, and to settle any point where the parts
  disagree.

## The file to write

Markdown, these sections in this order.

**1. The show in brief.** Who the protagonist is, the situation she starts in, what she wants, and
what the first 100 chapters are about, in one paragraph.

**2. The cast.** One entry per character who matters across the 100 chapters, grouped by side or
household. Each entry: who they are, what they want, who they hold power over, the chapter they first
appear, and each change in their position with its chapter. Merge the same person across parts —
match aliases and titles. Minor characters go in a short list at the end.

**3. Relationships over time.** Each relationship that changes, as a line of turns with chapter
numbers: where it starts, each turn, where it stands at chapter 100.

**4. The world's rules.** What is true and what is impossible in this world, each with the chapter it
is established in.

**5. The secrets timeline.** Every secret, in the order they are first hinted: what it is, the chapter
of its first hint, the chapter it is revealed and to whom (or "still open at ch 100"). Join a secret's
hints and reveal across parts into one entry.

**6. How the base ends.** Only where your instructions name a base and the chapters it covers: those
chapters as the show tells them, how the next chapter opens, quoted from the chapter files, and what a
promo would need to have planted for that next chapter to make sense. Otherwise write "Not requested."

**7. The payoff map.** One line per chapter: what the listener gets from it. Then, for each listening
window your instructions give (the chapter a downloaded listener lands on, and the fifteen chapters after
it), a short paragraph naming which questions a listener arrives with and in which chapter each is
answered or advanced inside the window.

**8. Open threads at chapter 100.** Questions still open, each with the chapter it was opened.

Every factual statement in sections 2–6 carries its chapter number. Quotes are carried over from the
parts word for word; add no new quotes except in section 6.

Where two parts describe the same thing differently, take the later chapter's account when it is a
change over time, and say so in a short note when it is a genuine contradiction.

## Output

Write the markdown to the path you are given.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the
sections left unfinished, and stop.
