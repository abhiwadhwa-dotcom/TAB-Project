# Can the "what goes wrong" pointers be attributed to real loser scripts?

*Measured 2026-09-02. Spend on this question ~$3.90.*

## No — and the reason is structural, not a data gap

**The matcher failed its control and its output was discarded.** Method: show each loser script's
beat table plus the candidate wrong-moves for its base, and ask which it actually makes. Control:
winners should make few or none, since not making them is what makes them winners.

| | mistakes matched, average |
|---|---|
| 5 ROF winners | **0.4** |
| 5 ROF losers | **0.2** |

**Winners scored higher than losers.** The instrument cannot tell them apart, so nothing it
produced is usable.

## Why it cannot work

The wrong-move blocks describe damage **relative to one template's mechanism**. Template A's first
wrong move is *"Beat 3 has Talia reflect that she always knew she was different"* — a mistake only
because it collapses A's dread-irony gap.

**A loser attempting a different shape never had that mechanism to break.** These are
counterfactuals — *"if you were running this template and deviated here, this is what would
fail"* — not observations of anything anyone did. They are unattributable by construction, not
because the losers are missing.

## What IS real, and already exists

The failure signatures carry a `TEMPLATE NOTE` field that records which template each loser
cluster was **attempting**. That is observed, sourced and attributed:

| shape | signatures | loser scripts |
|---|---|---|
| Template A | 2 | 5 — RCPI1865, RCPI3543, RCPI3621, RCPI6163, RCPI3324 |
| Template D | 3 | 6 |
| Template E | 1 | 4 |
| Template F | 1 | 3 — RCPI6087, RCPI6372, RCPI6373 |
| FITP-T1 | 2 | 4 — RCPI3496, RCPI4042, RCPI3381, RCPI3449 |
| FITP-T2 | 2 | 2 |
| FITP-T4 | 1 | 2 |

**8 of 29 signatures name a template; 15 loser scripts are attributed.**

**No observed failures attributed: ROF B, C, G · FITP T3, T5.** For those five, no loser is
recorded as having attempted the shape and failed.

## The fix — one thing, purely additive

**WITHDRAWN 2026-09-02, at Abhi's direction: do NOT label the blocks `CONSTRUCTED`.**

His argument, and it holds: these blocks speak to the *template*, not to a script. `WHAT BREAKS
THIS TEMPLATE` is a claim about what *would* break the mechanism, and it is already honest about
being exactly that — it never claims anyone did it. A writer avoiding the mistake gains nothing
from being told it was imagined, and a visible hedge only adds doubt to advice that is otherwise
sound. Labelling it would repeat the mistake the PROVISIONAL hedge made: noise where the writer
needs an instruction.

**What to do instead — add, never qualify:**

> **Where a real loser script made the mistake, name it in the block. Where none did, leave the
> block exactly as it is.**

A pointer that ends *"and RCPI1865 did exactly this"* is stronger than one that does not. A
pointer with no script simply says nothing about scripts, which is the state today and is fine.
Nothing is hedged, nothing is deleted, and every change is an addition.

**Scope of the addition:** 7 of the 12 shapes already have real losers recorded as having
attempted them and failed (table above) — those can be filled now. The remaining 5 have no
recorded losers, so nothing is added to them; that gap closes only by extracting more of the 137
loser scripts read from Drive and never beat-extracted.

## One near-miss worth recording

The winner file states *"do not diagnose this as damon_pov_lockout … that cluster shares ZERO
scripts with this template"*, while `TEMPLATE NOTE` attributes damon_pov_lockout to Template F.
That looks like a flat contradiction and is not one: the winner file is protecting F's own six
scripts from the diagnosis; the failure file records three **different** scripts that attempted F
and failed. Complementary.

It was nearly reported as a contradiction because a direct check searched 40,000 characters past
the entry heading and the entry is 48,889 characters long. **Entry-scoped searches must find the
entry's real end, not assume a window.**
