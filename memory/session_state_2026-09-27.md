---
name: session-state-2026-09-27
description: "CURRENT. The writing rules rebuilt from a read of the winners rather than from counts. Nine hypotheses tested, five killed, and the failing draft passed four of them. The speech rule moved for the first time — 25% to 48.5% — once written as what winners do rather than as a limit. The latest draft passes every measure. A parser bug killed the beats-per-scene claim. The tool fabricated a corpus citation."
metadata:
  node_type: memory
  type: project
---

# Session state — 2026-09-27 (Beat Evaluator)

## What changed, in one line

**The writing rules were rebuilt by reading the winners, at Abhi's direction, and the speech rule moved
for the first time in the project's history.**

## THE METHOD, WHICH IS THE LASTING PART

Abhi's instruction, after catching a rule built from one script and stated as an average: make a
hypothesis, test it against the winners **by reading**, discard what does not hold, write only what
survives — the way `arc_routing.md` was built. Eight agents, one hypothesis each, over the 21 winners
with beat tables. Each got the extracted passages rather than the run of the corpus, had to quote
everything, report per script rather than pooled, and **name the scripts where its own hypothesis
fails** — a clean sweep was to be treated as untested.

**Five hypotheses died and the failing draft passed four of them outright.** The handoff before a cut ·
not re-establishing a place · the narrator holding position (third person, 177 lines, zero leaks) · one
question held to the last line (6 of 22 winners; one closes on the heroine brushing her teeth) ·
stopping soon after the last spoken line (the $3.45 script runs an eight-sentence tail).

## THE RULES AS THEY NOW STAND — five habits in `writing_rules.md`

1. A line of speech arrives with the body it came out of
2. A person or a thing arrives with what it is
3. A scene's first sentence reaches back
4. A thing the beats give you changes hands on the page
5. What the base's first line denies

`tab_prose.md` keeps its six, and now also holds the self-referential simile and the point that the
very short sentences are narration — both of which had been written twice, once in each file.

## THE SPEECH RULE — the finding that matters most

It had failed in every draft; one ran five bare lines in a row. Read against every multi-turn exchange
in the corpus, **the winners do not tag speech, they stage it** — each turn arrives with the speaker's
body doing something. *"Stop! Please!", begged Talia* · *Anna said, circling her like a predator* ·
*Talia writhed in their grip* · *Shawna mocked, grinning.* Two-thirds of the 204 speech verbs carry an
act. Rewritten that way, **it moved: 25% of turns staged to 48.5%, winner median 61%.**

**That is the general lesson: a rule written as what the winners DO lands where the same rule written
as a limit does not.** Apply it to every future rule.

## WHAT ABHI CORRECTED, AND HE WAS RIGHT EACH TIME

- **A rule built from one script is not a rule.** "2.6 beats per scene" was an average over a range of
  1.2 to 10.0, and the draft's 1.2 matched two winners.
- **The writing file must say what to WRITE, never what the beats should contain.** Audited on that
  test: "her last scene costs the most" removed (structural), "what she has is taken" narrowed to its
  writing half.
- **Length is not the problem** — dropped after being raised.
- **Check the corpus before drafting an attribution rule; it will be qualitative.** It was.

## A PARSER BUG THAT INVALIDATED A HEADLINE FINDING

The scene splitter was line-anchored, so the three winners writing their picture cues **inline** read
as one scene. RCPI3215 was twice described here as running fourteen beats unbroken; it has seven
scenes. Fixed in `prose_scan.py` too, where it had affected every scene measure. **Run a known-answer
control on any parser before reporting a count.**

## A NEW FAILURE MODE — THE TOOL FABRICATED A CITATION

Stopped by a rule from rendering the base's opening scene, it wrote that *"the merge-target file lists
rendering the scene you hand into as something that looks wrong and is not."* Four such sections exist
in that file; none says it. Its other citation, RCPI2246 B19, is real but sits in the base half of a
script whose Q1 is 0.3% of the episode. **The answer it argued for was right and the rule was too
blunt; the reasoning was invented.** Abhi's call: leave it. The unbuilt proposal is a script that greps
every citation in an output against the files — a check rather than a rule.

## THE LATEST DRAFT (V6) PASSES EVERY MEASURE

Zero flags. Dialogue at the winners' rate, nobody unintroduced, all twelve joins tying back on a read,
every citation verified real. **One defect remains and it is in the spot, not the prose:** *"someone
silenced Talia's wolf"* promises an agent the story never produces, and the base contradicts it —
Damon's wolf diagnoses her wolf as having withdrawn under abuse and starvation.

## TWO THINGS LEARNED ABOUT THE TOOL

- **A prompt change does not take effect inside a running conversation.** The scene-plan slot was
  removed and the tool kept producing one, following its own earlier turns. **Test prompt changes in a
  fresh chat.**
- **The scene plan was removed on one controlled comparison** (joins 46% → 21%) **which V6
  contradicts** — it has a plan and the best joins yet. That case is thinner than it was stated.

## WHAT THE NEXT SESSION DOES FIRST

1. **Ask whether the spot's third sentence was replaced.** It is the one live defect.
2. **The measure to watch is turns with the speaker staged** — 48.5% against a winner median of 61%.
   Whether it closes further tells us how far the staging formulation goes.
3. **Open, unbuilt:** the citation check. **Open, unresolved:** whether the scene plan should return.
4. Carried: the Powerstart apparatus (190 unused PS variants across 73 cached scripts) · the Google
   Sheet one row behind (RCPI4272 q1_pct 42.9 → 22.9) · five bad fragments in `base_anchors.md` ·
   the real-writer gate, open since 2026-09-13.

## Close checks

Tree clean · 136 beat tables / 128 Done, the 8 extras are the known test submissions, nothing Done
without a file · inventory 585 rows unchanged: 284 Pending, 158 SKIP (Other IP), 59 Done Loser,
53 Done Winner, 15 SKIP (Short), 16 pair entries.
