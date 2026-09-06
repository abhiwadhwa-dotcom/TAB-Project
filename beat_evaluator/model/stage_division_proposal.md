# Stage division — four pointers for discussion

**Status: PROPOSAL. Nothing here is written into any file the tool reads.**
Agreed 2026-09-04 in conversation, written down so we can take them one at a time.
Close each one explicitly. Only then does it go into `tool_spec.md` and `system_prompt.md`.

**What this is about.** The tool needs to know which part of a submitted beat plan is the
opening, which is the middle, and which is the run-up to the handover — otherwise it cannot
tell which winner requirements apply to which beats, or which drawer of the failure library
to look in. We retired the old way of finding those divisions. These four pointers are the
replacement.

**What does NOT change.** Every beat still gets its own verdict — listener rising, holding or
falling; character register widening, holding or narrowing; and whether this is the beat where
it turns. That reading is the measurement, and it does not wait for any of this. Dividing the
plan into stages only decides **which entries get read**, never what the arc scores.

---

## Pointer 1 — The shape is identified first, from the beats themselves

The tool works out which of the twelve arc shapes the writer has built **before** it looks for
any division. It does this by reading the whole submission: is this a dramatised story at all,
whose feeling does beat 1 track, do the two of them ever share a room on screen, is there a
second supernatural storyline running alongside, how does she end up at the handover, what does
the first beat actually do.

**Why this is safe:** not one of those questions needs to know where the opening ends. Checked —
the words *Opening*, *Midpoint* and *Pre-merge* appear in the question files only inside the notes
recording which script each question came from, never inside a question anyone answers.

**This is why there is no circle.** Finding the shape does not need a division; the division comes
from the shape.

**Already true and already built.** Pointer 1 changes nothing — it is written down so the order is
on the record.

---

## Pointer 2 — The opening boundary comes from the identified shape's own signal

Each winner shape carries a field saying where its own opening ends. The tool reads that field for
the shape the arc routed to, and marks the boundary there.

**Why this is right by construction:** those are the definitions the templates were written
against. Applying a shape's own signal to an arc of that shape is using the requirement at the
moment it was written for — which is exactly what the old universal rule could not do.

**One condition, and it is not negotiable:** the tool reads that field from the winner file at run
time. **The wording never gets copied into the prompt or the spec.** A criterion quoted into the
plan is read on every run and quietly outranks the file it came from — that is the mechanism
behind the Template D contamination.

**Where it applies:** eleven of the twelve shapes. The twelfth has no Q1 story content to divide,
so an arc routed there is not divided at all.

**Changes needed:** `tool_spec.md` and `system_prompt.md` currently say the upstream boundaries
are not located at all. Both need to say they are located this way — and to keep saying, in the
same breath, that locating a boundary is not grading a state at one.

---

## Pointer 3 — The last upstream boundary comes from a count, not from the shape

On ROF, the boundary between the middle and the run-up to the handover sits at beat
`round(0.94 × N)`, where N is the number of beats submitted.

**Measured, not chosen:** on 29 ROF winner scripts this lands on the right beat in **28 of them**.

**Why it is worth having even though pointer 2 exists:** it needs no shape at all, so it still
works on an arc the router cannot place.

**ROF only.** The same method on FITP reaches 11 of 18 and is not good enough to adopt. On FITP,
use that shape's own middle signal; where the shape is undetermined on FITP, do not divide.

**Changes needed:** new rule in both files, with the ROF scope stated in the rule itself — an
unscoped count silently mis-files every FITP arc.

---

## Pointer 4 — Once the beats sit in stages, both libraries become addressable

With the divisions marked, each beat belongs to a stage, and the tool can go to the right place:
the winner stage cells describing that part of the arc, and the failure drawer for that stage.

**Selection only.** This decides which entries are read. The arc's verdict still comes from the
per-beat reading plus the handover check.

**Where the shape is undetermined** — the router returns novel, ambiguous, or not enough to go on —
**there is no opening boundary, and we do not substitute a proportion for it.** The per-beat reading
runs as normal, and the failure library is read across all three drawers instead of one, letting each
signature's own detection test decide whether it fires. That is honest and it costs little: only
6 of the 28 signatures name a stage inside their detection test; the rest read the whole plan.

**Changes needed:** the instruction to read "the failures file for the base and the stage" appears in
ten places across the two files. Each needs to say how the stage is determined, and what happens when
there isn't one.

---

## The measurement these rest on

Run 2026-09-04. Script and raw readings kept at
`beat_evaluator/tool/router/boundary_position_test.py` and `boundary_position_result.json`.

Ground truth was each shape's own transition signal, quoted verbatim and judged against the full beat
table, across 50 winner scripts, 11 shapes, both bases — 97 of 100 readings usable.

**A proportional rule cannot find the opening.** The corpus puts it at a median 70% of the plan,
ranging from 6% to 95%. A 25% cut lands within one beat on 8 of 50. Even the best possible single
cut — chosen by fitting to the answers — is 87%, and still only reaches 20 of 50. The two bases
disagree systematically: FITP openings close near 38%, ROF near 87%.

**A proportional rule does find the last boundary on ROF.** Median 92%; a 94% cut lands within one
beat on 28 of 29.

**The stages are not thirds.** Median shape: opening about 70% of the plan, middle about 22%, run-up
to the handover about 8% — roughly 13 / 4 / 2 beats on a 19-beat plan. Any even division is pointed
the wrong way round, which is why the retired position and proportion rules failed outright rather
than merely needing better numbers.

---

## What these four pointers do NOT settle — flagged, not decided

Locating the boundary by the shape's own signal removes the objection that retired the upstream
state gates. Those gates were dropped because one shape's requirement was being applied at a moment
it was never written for. If the boundary is now found using the arc's own shape, that objection no
longer holds, and the shape's own exit requirements could in principle come back as checks.

**Deliberately not decided here.** Routing is not certain, and checking an arc against a shape's exit
requirement after a wrong route rebuilds the exact contamination those gates were removed for. This
should be settled by measuring how often routing is right — never by reasoning from this document.

---

## Closing log

Mark each pointer closed here as we agree it, with the date and anything that changed in discussion.

| Pointer | Status | Closed on | Notes |
|---|---|---|---|
| 1 — shape identified first | open | — | — |
| 2 — opening from the shape's own signal | open | — | — |
| 3 — last boundary from the count, ROF only | open | — | — |
| 4 — libraries addressable once filed | open | — | — |
