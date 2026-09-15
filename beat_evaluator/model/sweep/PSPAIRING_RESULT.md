# Does the spot's pattern have to fit the arc behind it?

**2026-09-15.** The last untested claim about the promotional spot. The file carries a table pairing
each of the twelve spot patterns with the arcs it is said to be compatible and incompatible with. It
had never been checked against outcomes.

The idea came from a real observation: **the same spot text has run on both sides of the win/loss
line, and in each identical pair the two scripts were building different arcs.** The byte-identical
pair was a myth-birth arc at $5.03 and a doorway-collision arc at $8.53. So the spot's fate might
depend not on its own text but on what it hands over to.

---

## The join

Seventy scripts have a recorded spot pattern, an arc, and a price: **44 winners and 26 losers.** For
losers the arc used is the one the script was **aiming at**, which is the right comparison.

| | n | median price |
|---|---|---|
| winner · pairing compatible | 32 | **$4.91** |
| winner · pairing incompatible | 1 | $4.96 |
| winner · combination not in the table | 11 | $5.32 |
| loser · pairing compatible | 11 | **$8.96** |
| loser · pairing incompatible | 5 | $9.40 |
| loser · combination not in the table | 10 | $8.79 |

---

## It does not separate either

**Eleven losing scripts paired compatibly and lost anyway**, at a median of $8.96. **One winning
script paired incompatibly and won at $4.96.**

Among losers, an incompatible pairing costs $0.44 more than a compatible one. **The noise floor
measured on this corpus is $2.68** — the spread between two runs of identical spot text. A $0.44
difference sits well inside it and cannot be read as an effect.

**And the table almost never fires.** Six incompatible pairings in seventy scripts. A diagnostic that
flags 8% of cases, with an effect a fifth of the noise floor, is not a diagnostic.

The six, for the record:

| script | | price | pattern | arc it aimed at |
|---|---|---|---|---|
| RCPI6091 | winner | $4.96 | Mate-Bond Recognition Fired | ROF-D |
| RCPI5430 | loser | $8.13 | Untameable Alpha Fate-Bound | FITP-T2 |
| RCPI5344 | loser | $8.45 | Forces Converging on Talia | FITP-T3 |
| RCPI3223 | loser | $9.40 | Vindication Pre-Declared Reversal | ROF-F |
| RCPI6239 | loser | $10.03 | Alpha Seeking Pre-Contact | ROF-C |
| RCPI4982 | loser | $10.18 | Forces Converging on Talia | FITP-T3 |

---

## What this means for the spot layer, taken together with the rule test

Three things have now been tested at the spot layer and none separates a winner from a loser:

1. **Five spot-level failure patterns** — none held.
2. **Five general construction rules** — none held; two ran against the outcome.
3. **The pattern-to-arc pairing** — fires on 8% of cases, with an effect inside the noise floor.

**The honest position: nothing we can measure at the promotional spot predicts the outcome.** The
twelve patterns remain a good description of the kinds of spot that exist, and the construction rules
remain fair descriptions of what many winners do. Neither is a test, and the tool should not issue a
spot-level failure verdict.

That is a real result rather than an absence of one. The same spot text has won and lost; the
difference lies in what follows it, and what follows it is the arc — which is where all the
separating evidence in this corpus has actually been found.

---

## Limits, stated plainly

- **The table is permissive.** Most pattern-arc combinations appear in neither column, so 21 of the 70
  scripts could not be scored either way. A stricter table might separate; this one does not.
- **Only 6 incompatible cases exist.** That is too few to disprove the underlying idea — it disproves
  this table as a diagnostic, which is a narrower claim.
- **Pattern coverage is 84 of 114 spots**, taken from the exemplar lists inside each pattern entry.
- **The losers' arc assignments were assembled by hand** from this session's per-arc reading rather
  than from a stored field. They match what each arc's own file records, but they are not machine-read.
