---
name: project-audio-prose-rules
description: "The tool's Q1 prose fails two ways: it is written for a reader rather than a listener, and nothing in the whole writing apparatus says what a scene is. writing_rules.md now opens with what a scene is and carries five measured habits under it. Figures measured 2026-09-26 and 2026-09-27 against the 24 winning openings."
metadata:
  node_type: memory
  type: project
---

# Writing a Q1 from beats — the measured audio habits

**Source.** Abhi's review doc "Luna's Dog" (Google Doc `18Mjrc4nPIuR-SIIu38Glkk4sCZhG_pGWSoWoR-WG6nU`),
17 inline comments on the first Q1 the tool wrote from a full 17-beat plan. Every figure below was
measured on 2026-09-26 against the 24 entries in `winning_openings.md` (~38,000 words of winning
prose) versus that draft (~2,600 words). Figures are reproducible with `beat_evaluator/tools/prose_scan.py`; its baseline is read live from
`winning_openings.md`, so it never goes stale. A second draft of the same beats (2026-09-27) is the
control for everything below.

## The root cause, in one line

**The tool writes for a reader, not a listener.** Every fault Abhi marked is a fault that exists only
in the ear — on a page a line break shows the speaker changed, a missed name is two inches up, and
you can re-read. In audio there is one pass, in order, with no way back.

## The measured habits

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
4. **A scene says where we are and who is there before anyone speaks.** Scenes opening on a line of
   speech: **most winners never do it, highest is 1 in 3; draft 20%.** Winners also bridge in the first sentence about a third of the time
   (*"That night…"*, *"On the other side of that very same palace…"*); draft 13%.
5. **A scene ends on the change it made.** Scenes ending on an italic interior question or musing:
   **half the winners never do it, highest is 1 in 6; draft 33%.** This is no longer a habit of its own
   — it sits inside "What a scene is", because the ending is part of the change rather than a separate
   subject. Winners exit on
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


## 2026-09-27 — WHAT A SCENE IS, and what the second draft showed

**The deeper flaw, verified by reading the whole writing half of both prompts and both habit files:
nothing anywhere said what a scene is.** "Scene" appeared only as the writer's scene breaks, the
base's handover scene, and two rules about a scene's first and last line. Every other rule was about a
line. That is why drafts read as a row of well-made paragraphs whoever's beats they are built from —
it is not a property of any one script.

`writing_rules.md` now **opens with "What a scene is"**: who is present and what each wants, what each
is allowed to do, what changes, and what the next scene takes from it — plus the swap test (if two
scenes could change places and nothing breaks, neither has changed anything). **Five habits follow, not
six**; the old scene-ending habit is folded into it. Both prompts gained one output item, written
BEFORE the prose: **the scenes, one line each.** Visible rather than privately settled, because
instructions here that wait on an invisible step have repeatedly measured dead. **No stop for
approval** — the beats were agreed a step earlier.

**Per-winner figures behind that section** (20 winners with 2+ scenes, measured per script): 14 end
most scenes on something that just happened · 16 open the next scene on something the last one used ·
16 build to a scene where the pressure comes out loud, median busiest scene 18 lines of speech,
loudest 50. Stated as what most winners do — six winners end most scenes on a settled state.

**A NEW DEFECT, measured: the second draft rewrote its source winner.** Told to take more from the
chosen entry, the tool took its sentences. Sentence-level closeness to RCPI3215: **draft 1 = 1 of 141;
draft 2 = 10 of 71.** *"Leader of the Dark Howlers, the fiercest pack in the realm"* is verbatim; so is
Nora's whole paragraph and Layla noticing *"the heat in Nora's stare and the flicker of fury in her
daughter's eyes."* The prompt already says the entry lends a manner and the facts are the writer's;
nothing checks it. **Rule not yet written.**

**The standing failure mode, now twice measured: the tool meets a count by subtraction.** Told a
quarter of sentences should be short, it shortened the dialogue and dropped the speakers. Told every
voice needs an owner, it had fewer voices — speech fell to half the winners' rate, Talia's questions to
a third. Any new habit stated as a target will be met the same way; state what the scene gains, with
the count as evidence.

**Tested and REJECTED — do not re-raise:** a rule that characters sound distinct. Only Talia's
signature survives (median 2-word spoken line across 39 lines) and **the failing draft already passes
it**, so it would catch nothing and push further toward clipping her lines. What was true in it — that
how much a person may say follows their standing — is inside the scene section instead. Also rejected
on measurement: antagonist continuity, causal joins, character carry-over across scene breaks, scene
length and name density — the draft matches or beats the corpus on all five.

## 2026-09-27 — ROUTING: LEFT UNCHANGED, DELIBERATELY

The tool routed the same beats to ROF-D where the first run said ROF-C. Cause, from its own output:
it answered the rival's-claim question **from the Powerstart** — *"R2's yes leans on the PS, because
the Q1 body never stages the theft."* **The Powerstart's only role in routing is the first question's
presence check — is there story beyond the spot.** After that it is never mentioned in
`arc_routing.md` again. It legitimately sets the listener's starting state for the trajectory step,
and nothing else. Reason it is kept out: across 53 winning and 61 losing spots nothing separates a
winner from a loser, one pair byte-identical at $5.03 and $8.53.

**Two fixes were designed and BOTH would have broken things:**
1. Removing the for-instances from the question — they may be what routes ROF-D's eleven winners.
2. "Name the beat behind each answer" — **would have put seven of the sixteen outcomes out of reach.**
   ROF-B has no beats at all; ROF-G, one branch of ROF-D, ROF-E, FITP-T4, FITP-V1 and FITP-V2 are all
   reached by something being ABSENT across the arc; ROF-F1 and two FITP arcs need more than one beat.

**Abhi's decision: change nothing.** `arc_routing.md` is byte-identical to how the session opened, and
so are the other eight knowledge files. The arc read is something a person checks. **What would end
the loop is a routing check that does not exist** — route the scripts whose arc the corpus already
records and get a number, so any future change is measured rather than argued. It needs agents, so
plan it with Abhi first.
