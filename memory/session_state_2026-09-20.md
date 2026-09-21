---
name: session-state-2026-09-20
description: "CURRENT. The writing mode ran three times — the first prose the tool has ever produced. Behaviour tracked the fix scope, not the prompt. Openings library 12 → 24 entries with a seven-part Told line each; style spread measured across all 14 arcs from 51 winners; four arc-file counts corrected; all 25 base scenes given a verbatim resume line."
metadata:
  node_type: memory
  type: project
---

# Session state — 2026-09-20 (Beat Evaluator)

## What changed, in one line

**The writing mode ran, three times** — the thing every session state since 2026-09-13 has said to do
first. And the library it writes from was rebuilt, measured and corrected underneath it.

## THE RUNS, AND WHAT THEY SHOWED

Run 1 (Luna-trials beat plan, ROF-F1, beat-level): reworked the beats and **stopped at the landing**,
refusing to write beat 10 because beat 10 is the base's own suite encounter. Run 2 (the Magician,
**concept-level**): replaced the premise entirely. Run 3 (arc-level): reworked, premise untouched.
**Behaviour tracked the fix scope, not the prompt version** — nothing instructed it to. The last change
of the day makes that explicit.

## TWO OF MY CLAIMS WITHDRAWN — both from not having the fourth document

1. I reported corpus content bleeding into a writer's prose (a ring-shaped bruise). It was a **correct
   seam repair**: the writer's Q1 replaces the base's kitchen-slap scene, and the base later has Damon
   demand who gave her that bruise. The tool had explained it and cited RCPI6370 b5.
2. I reported the openings file was filed under labels the evaluator no longer uses. **False** — the arc
   file's own headings still say `Template A … G`; the letters map 1:1. The defect was membership.

See [[feedback-verify-before-claiming]]. Abhi caught both by refusing the first answer.

## AN INSTRUMENT THAT WAS WRONG ALL DAY

`SequenceMatcher` ran with its default junk heuristic, which understates long comparisons badly.
Re-measured with it off (controls: twins 89.9%, unrelated 2.6%) the contest trio is 83–94% alike, not
39–58%. **Every conclusion built on the bad figures was re-checked and none flipped.** See
[[feedback-measure-before-concluding]].

## THE LIBRARY

`winning_openings.md`: **24 entries**, each with a `Told` line in seven fixed parts, and `Shape` is now
the arc's name alone so a pair reads under one name. Four entries re-cut (they carried base scenes),
three removed, nine added. **Style spread measured across all 14 arcs, 51 winners read** — method in
`beat_evaluator/model/style_spread_questions.md`. Most arcs hold **one** telling, not several: ROF-A is
one Q1 submitted three times; FITP-T3 is three drafts by one writer; ROF-B has no Q1 at all. Seven arcs
hold two instruments and all seven now have both.

## THE ARC FILE

Four counts corrected, each validated against every claim in its own section first: ROF-A 2→1, ROF-C
3→2, ROF-E 4→3, FITP-T4 3→2 — **and T4's evidence paragraph now says the winning side is one story.**
A fifth was **refused on the rule**: ROF-D's two-instrument finding would have contradicted an
11/11-verified claim and a requirement no close-told opening can satisfy.

## THE BASE ANCHORS

**All 25 scenes now carry the base's own resume line**, verbatim from the base documents — cached as
`BASE_ROF.txt`, `BASE_FITP.txt`, `BASE_MB.txt`. One was wrong on the first pass and fixed. **Five
fragments in that file do not appear in their base at all** (two FITP, three MB) — they would fail a
search. Recorded, not fixed.

## THE PROMPTS

`system_prompt_v2_writing.md` is the one to paste. It is v2 plus: entry chosen by arc then `Told` line;
seven things the entry supplies; the entry's manner named; and the base pick-up quoting `Resumes at`.
**Both prompts** gained the forward-lean correction and the **concept-level rule**: state the scope in
the header, one Part 3 entry naming what the premise cannot deliver, then stop — because the six-part
shape had been filling a fix field against a premise it had just called unfixable. Beat and arc level
untouched.

## THE SYNC HAZARD — read this before touching the prompts

The live v2 on this machine **had been overwritten by an 18 September copy from the other laptop**.
Found because the old text still carried the no-tested-loss line removed on the 19th. Restored, and the
writing prompt rebuilt from it. **Abhi's project ran the 18-September-based copy for the first two
runs.** Standing position: **this machine only, no sync, until Abhi says.** Also: after a file changes,
an already-open editor tab serves the stale copy — that cost three failed pastes. Close and reopen.

## LATE IN THE SESSION — a third and fourth run, and a defect I introduced

**A third writing run exposed the cost of my own change.** On a ROF-F1 beat plan the analysis was
sound — beat 10 really is the base's ROF-E scene, and the routing was right — but the written Q1
**dropped three of the writer's nine beats**: the registry search, the attic with the wolf's warning,
and Marcy dragging her across the marble. Talia's whole opening. It then reported *"beats 1–9 kept
their content, order, and function unchanged."*

**Cause: mine.** I had listed *how much of the page Talia is on* among the things the entry supplies.
The tool matched the beats to RCPI5956, whose `Told` line reads *"absent until the last fifth"*, noticed
the writer's beats open on her, and wrote the exemplar's distribution anyway. **Fixed in both prompts:**
the supplies list is manner only, and it closes with — the entry lends a manner, the facts are the
beats', and where the `Told` line and the agreed beats describe different distributions the beats stand.
The `Told` line earns its keep at the choosing, not at the writing.

**Also corrected in that analysis:** it called beat 10 base content but left beat 9 as the writer's.
Beat 9 is Anna's towel errand — ROF-D — so that submission holds two base scenes, not one.

**Concept-level rule added to BOTH prompts.** A concept-level verdict now states its scope in the
header, gives ONE Part 3 entry naming what the premise cannot deliver and stops, and says in Part 5
what the piece is. Grounds: in the Magician run the six-part shape filled a fix field against a premise
it had just called unfixable — twice in one entry. Beat-level and arc-level are untouched, and the two
prompts' six output sections are now byte-identical.

**Prompt audit at close.** No edit-history language. **Eight prohibitions in the whole file** (299 in the
September version that degraded). Every named file exists. No arc's story content. Three near-duplicate
line pairs, all deliberate parallel structure. **The standing risk is unchanged and pre-existing:** eight
instructions of the form "where no arc matches, say so" depend on the tool reporting a blank, and it
does so unreliably — it invented an arc on 19 September and reported the blank correctly on the
Magician. Watch it in the output; adding lines does not fix it.

**Pasting hazard, twice today.** An editor tab open on a file serves the pre-edit copy. Copying a
changed file into the project needs a **fresh filename**, or the paste is silently stale.

## NEXT SESSION

1. **Re-paste `system_prompt_v2_writing.md`** and re-upload `winning_openings.md`,
   `winner_templates.md`, `base_anchors.md`. The other five knowledge files are untouched.
2. **The Google Sheet is one row behind** (RCPI4272's q1_pct 42.9 → 22.9).
3. Run the writing mode again with the concept-level rule live, and watch whether it stops.
4. Carried: five bad fragments in `base_anchors.md` · the corpus-wide handover question (four of four
   checked were wrong, and every beat table was cut at those figures) · ROF-D's two instruments
   recorded only in the library, not the arc file · the real-writer gate, open since 2026-09-13.

## Close checks

git clean, nothing untracked · `script_cache/` gitignored · 136 beat tables / 128 Done, the 8 extra are
the known test submissions, nothing Done without a table · inventory 585 rows: 284 Pending, 158 SKIP
Other IP, 59 Done Loser, 53 Done Winner, 15 SKIP Short, 16 pair entries.
