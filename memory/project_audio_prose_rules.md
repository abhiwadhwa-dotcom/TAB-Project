---
name: project-audio-prose-rules
description: "The tool's Q1 prose fails because it is written for a reader, not a listener. Six measured habits separate the winning openings from the tool's draft — attribution, first-mention labelling, scene entry, scene exit, and one banned construction. All figures measured 2026-09-26 against the 24 winning openings."
metadata:
  node_type: memory
  type: project
---

# Writing a Q1 from beats — the measured audio habits

**Source.** Abhi's review doc "Luna's Dog" (Google Doc `18Mjrc4nPIuR-SIIu38Glkk4sCZhG_pGWSoWoR-WG6nU`),
17 inline comments on the first Q1 the tool wrote from a full 17-beat plan. Every figure below was
measured on 2026-09-26 against the 24 entries in `winning_openings.md` (~38,000 words of winning
prose) versus that draft (~2,600 words). Figures are reproducible with `beat_evaluator/tools/prose_scan.py` (habits 7-10 added 2026-09-26); its baseline is read live from `winning_openings.md`, so it never goes stale.

## The root cause, in one line

**The tool writes for a reader, not a listener.** Every fault Abhi marked is a fault that exists only
in the ear — on a page a line break shows the speaker changed, a missed name is two inches up, and
you can re-read. In audio there is one pass, in order, with no way back.

## The six habits, measured

1. **Speech carries its owner.** Winners, measured SCRIPT BY SCRIPT: of 183 untagged stretches, 180 are
   a single line and 3 are a pair — **three bare lines in a row occurs in none of the 24.** Draft: a run
   of four, and 28% of its speech sits in runs of 3+. *(An earlier figure of "4 places run three" was an
   artefact of concatenating the 24 scripts before measuring — the joins created false adjacencies.
   Always measure per script.)*
2. **The bare short command is not a house habit.** One- and two-word speech lines with nobody
   attached: **winner median 5%, no winner above 16%, draft 38%.** ("Brush." "Count." "One." "Father.")
3. **A person or object arrives with what it is.** Winners: **95% of first mentions (83 of 87)** carry a
   role or relation in the same breath — *"Anna the Omega ringleader"*, *"Talia's new sister, Anna"*,
   *"his daughter, Princess Marcy"*. The draft's only two bare first-mentions were Anna and Nora — the
   exact two Abhi flagged. Same fault on objects: the crop enters as the fragment *"Black leather."*
   before it is ever named.
4. **A scene places the listener before anyone speaks.** Scenes opening on a line of speech:
   **most winners never do it, highest is 1 in 3; draft 20%.** Winners also bridge in the first sentence about a third of the time
   (*"That night…"*, *"On the other side of that very same palace…"*); draft 13%.
5. **A scene exits on something that happens — NOT on the character's private thought.** Scenes ending
   on an italic interior question or musing: **half the winners never do it, highest is 1 in 6; draft 33%.** Winners exit on
   movement, arrival, a decision, or a fact the listener now holds that the character does not
   (*"The seam tore."* · *"Then came the night of the Blood Moon."* · *"What Talia didn't know was…"*).
   **This is the real mechanism behind Abhi's "jerky transitions" comments — he located it in the entry
   to the next scene; it is the exit from the previous one.** Over half the draft's scenes close the
   loop (5 italic musings + 3 returns-to-routine of 15).
6. **One construction the show never uses:** the self-referential simile — *"the kitchen went quiet in
   the pleased way a kitchen goes quiet"*. **Zero instances in 38,000 words of winning prose**, one in
   the draft's 2,600. Simile *density* is NOT the issue (2.2 vs 1.4 per 1,000 — close).

## Why the tool thought it had passed

`tab_prose.md` holds six habits and **all six are density counts** (dialogue rate, Talia's internal
questions, short sentences, negation pairs, em-dashes, ellipses). The tool hit all six and said so.
**None asks who is speaking, how a scene starts or ends, or how a person enters.**

**Two of the six actively reward the defect.** "A quarter of sentences four words or fewer" was
satisfied by making the *dialogue* short. Winners hit the same target with short *narration* —
only **21%** of their very-short lines are speech; **53%** of the draft's are. The tool met its
instruction by deleting the speaker.

## The positive control

Abhi approved exactly one line: *"You're going to tear this house apart over a serving girl, his wolf
said."* It is the one place in the draft where a voice carries its owner.

## The worked example (use this when writing the rules)

A winner runs the identical beat — Alpha Edward orders twenty lashes, the girl counts them. There,
the order is attributed in full (*"Twenty lashes," decreed Alpha Edward*) and **a line of narration
sits between every pair of counted lines** (*"The whip cracked." · "The second strike came faster,
harder, stealing the air from my lungs."*). The draft's crop scene runs four untagged lines with the
strokes reduced to the fragments *"The second."* / *"The third."*

## Hypotheses tested and REJECTED — do not re-raise without new evidence

- **Name density** — corpus 32.3 vs draft 31.2 per 1,000 words. No difference.
- **Sentence length** — median 9 words in both.
- **Scene length** — draft scenes are *longer* (151 vs 129 words median), not choppier.
- **Scene markers** — corpus markers are richer (median 14 words vs 5) but they are production
  notes the listener never hears, so this is an art-department point, not a comprehension one.
- **SFX cues** — only 4 of 24 winners use them (7 cues total). NOT a house habit.
- **Narrator irony asides** — the draft uses *more* than the corpus, not fewer.
- **Ambiguous "she"** — real but weak (2.96 vs 1.28 per 1,000 words). Secondary, not a headline.

Related: [[feedback-no-prohibitions-in-format]] — these go into `tab_prose.md` as habits stated
positively with their corpus figure, never as "don't". [[feedback-measure-before-concluding]].

## WHERE THESE RULES LIVE — and why NOT in tab_prose.md (settled 2026-09-26)

**`tab_prose.md` is byte-for-byte unchanged and must stay that way.** Both live prompts read it, and
the writers' prompt reads it when a writer asks Claude to implement the analysis and correct their
existing Q1. Anything added to it reaches that rewrite and changes the writer's own script. Abhi's
instruction: do not affect the writers' path.

So the six habits above live in **`beat_evaluator/tool/restore_2026_08_13/writing_rules.md`**, a new
tenth knowledge file named ONLY by the writing prompts in the repo. `prose_scan.py` measures both files.

## THE TWO LIVE PROMPTS ARE NOT THE SAME VERSION (found 2026-09-26)

Abhi runs two different system prompts. Both are in the Google Doc "Prompts"
(`1MQ-dIBKoDeJlD8IYnGkWN6-0zmEHdPAjy-C429L1aEI`).

- **The one Abhi uses for writing** matches the current repo prompts on every marker checked.
- **The one the WRITERS use is the pre-2026-09-21 version** and is missing all three of that
  session's fixes: the beat-order fix (it still carries *"Correct ordering of the writer's existing
  beats (what moves where)"* — the exact line that made the tool reorder beats it had found nothing
  wrong with), the prose-register fix, and `world_rules.md`, which is not in its file list at all. It
  also describes the openings library as *"twelve winning Q1s… headed with its shape"*; the library
  holds twenty-four headed by arc.

**`prose_scan.py` was never removed** — added 2026-09-13 in commit `40093b7`, modified only since. It
is a local script, never part of the live tool, which has no shell. What WAS removed on 2026-09-19 is
`tab_prose.md` **as a CHECK**: the habits are measured on winners only with no losing comparison, so
grading a writer's prose against them repeats the promotional-spot error. Wired into writing only.
That decision stands.
