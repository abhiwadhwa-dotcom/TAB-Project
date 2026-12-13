---
name: project-cross-show-shapes
description: Third workstream (opened 2026-09-26) — read cracked assets from other shows and genres to harvest Q1 beat shapes for TAB. Method proposed, not approved. Output is a candidate library, never evidence about TAB.
metadata:
  type: project
---

**Opened 2026-09-26, alongside the Beat Evaluator.** Abhi's ask: take a sheet of cracked assets from
other shows — including other genres — review those scripts, and see whether TAB's Q1 beats can be
generated from what they teach, across our different bases.

**The method (PROPOSED — Abhi has not approved it, and it is written nowhere else).** A cracked asset
from another show cracked into *that show's own base*, so its handover cannot travel to TAB. What can
travel is the layer beneath the events. Our beat tables already split every beat three ways: what
happens · the character's underlying emotion · the listener's state. **Column one is the show's world
and does not travel; columns two and three do.** So a cross-show asset is read into our own
three-column form, column one is set aside, and only the emotion-and-listener curve is compared
against the fourteen arcs in `arc_routing.md`. Each asset lands in one of three places — a shape we
already have (cross-genre confirmation it does not depend on wolves), one of ours with a single move
changed (highest yield, a controlled test against an arc that already has winners), or a shape we
have never run.

**Four selection filters, only the last requiring a read.** (1) Is "cracked" comparable? Rank each
asset against its OWN show's median, never a fixed dollar figure; spend under $150 stays validation
only. (2) Is the crack in the opening at all — if the show's other assets with the same opening also
crack, the opening is not what is doing it. (3) Can the shape survive in TAB's world, checked against
`world_rules.md`. (4) Can its landing state fit any TAB base — ROF's kitchen slap, FITP's dungeon
beating, Mating Ball's balcony. A shape that lands nowhere is a shape for a base we do not own.

**THE HONESTY CONSTRAINT — this is the part that must not erode.** A cross-show win is a **hypothesis
for TAB, not evidence about TAB**. [[feedback-measure-before-concluding]] and the distinct-Q1-concept
rule already make one concept one provisional data point; a concept from a different world is weaker
than that. The output is a **candidate shape library**. Nothing from it may enter `beat_learnings.md`
or be claimed as a pattern until a TAB script built on a borrowed shape has actually run.

**Scope.** Proposed to live in its own folder, separate from both `beat_evaluator/` and `diagnostic/`,
so the TOOL SEPARATION RULE keeps holding. Abhi has not ruled on the folder. Source data:
[[reference-cracked-scripts-sheet]].

**2026-12-08 — the reverse direction, now the main ask.** Abhi wants the tool to reach NEW shows without
first gathering ~54 winners. Proposed (not yet run): keep a fixed engine plus a per-show knowledge pack.
For a new show with a cracked base and only failed attempts, read the base's first scene, name the
listener state it demands, match it to a known base (TAB's ROF/FITP now; more shows later), and borrow
that base's arcs as emotion-and-listener curves, rebuilt with the new show's cast. **Validation without winners:**
read each failed attempt using the borrowed arcs, predict why it failed (hook, watch-through,
or install), and compare with the recorded funnel result before writing new Q1s. Abhi confirmed the
team can share full data for every tested script. Same honesty constraint: borrowed knowledge is a
hypothesis until it explains the new show's failures.
