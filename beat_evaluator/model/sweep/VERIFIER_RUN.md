# The verifier run — old file and all eleven new ones

**2026-09-14.** The check promised earlier in the day and not delivered until now: run the harness
over every attributed claim, in the retired file and in the eleven new section 8 files.

---

## The first instrument failed its own control, and was rebuilt

The first extractor attributed a quote to the single script code appearing on the same line.
It returned 272 absences out of 732 claims — and **none of the four known fabrications was among
them.** The known-bad cases are written with no script code on the line at all: the attribution comes
from the entry, or from a sub-group heading above the paragraph.

**So the tool was skipping precisely the errors it was built to find, while producing 272 confident
rows.** Reported as a failed control and discarded, not published.

The rebuilt instrument (`tools/audit_entries.py`) scopes a quote to its **entry** — or to the
sub-group heading in force — and **never guesses which member a quote belonged to.** A quote is
reported only when it is absent from **every** script in that scope, which removes the attribution
decision from the tool entirely.

**Control on the rebuild:** both known-bad quotes are caught. `"WHERE IS MY MATE?!"` is absent from
its entry's single member. `"Get up. Now."` is absent from **all eight** scripts its entry covers —
so it is a fabrication, not a mix-up.

---

## The bulk counts are NOT findings, and must not be quoted as any

| | quotes checked | absent from every script in scope |
|---|---|---|
| `failure_signatures.md` (retired) | 1,459 | 544 |
| the eleven new section 8 files | 1,411 | 170 |

**Ten of the flagged rows in the worst new file were checked by hand. One was a real error.** The rest
were:
- **the extractor's own noise** — markdown fragments caught between quote marks (`; RCPI2458 b21,`)
- **legitimate quotes of other sources** — PS text and base text, which are not in beat tables at all
- **legitimate quotes of the old file's own wording**, correctly attributed to the entry being
  criticised rather than claimed of a script
- **the extractor's own misattribution** — two flags were its error, not the file's: `"She's still
  wolfless?"` is genuinely in RCPI3676 and `"I… I can't say, sir"` is genuinely in RCPI2064; it had
  credited both to the nearest code instead

So the honest reading is that **both figures are roughly an order of magnitude above the real error
rate**, and the ratio between them (37% against 12%) is the only part worth anything. Per-claim
verification is the instrument that produces findings; the bulk sweep only produces candidates.

---

## What was actually wrong, verified per claim, and fixed

Six corrections, each confirmed by `tools/verify_claims.py` against the beat tables before the edit.

### The winner-rules files over-attribute quotes — four locations
This is the more serious half, because these files feed the tool **today**.

| quote | cited to | actually in | fixed |
|---|---|---|---|
| `"cold, and watching"` | RCPI1626, RCPI2173, RCPI2174 | **RCPI2174 only** | `rel_ROF-A.md` lines 30, 129, 170 |
| `"hollow sockets"` | RCPI1626, RCPI2173, RCPI2174 | **RCPI2173, RCPI2174** | same lines |
| `"who doesn't see her as filth"` | RCPI1626, RCPI2173, RCPI2174 | **RCPI1626, RCPI2173** | `rel_ROF-A.md` line 125 |
| `"Not interested."` | 7 FITP-T1 winners | **6 of the 7** — absent from RCPI3962 | `rel_FITP-T1.md` line 87 |

Each is now stated with the scripts that carry the wording, and the beat citation kept for the scripts
that carry the *beat* without it. Nothing was deleted — the observation was true; the attribution was
wider than the evidence.

### One error in the new work
`section8_ROF-D.md` had **"the whisper into the petals"** in quote marks. That phrase appears in no
beat table and in no rules file — it exists nowhere in the corpus except that one line. It was the
agent's own paraphrase, punctuated as a quote. De-quoted.

### Confirmed correct, so that they are not re-queried
`"days blur"` (RCPI6295) · `"cook, serve, clean"` (RCPI6126, **absent** from RCPI6295) · `"I'll deal
with her"` (RCPI6126, **absent** from RCPI6295) · `"Your mate is coming"` (RCPI3487) · `"She's still
wolfless?"` (RCPI3676) · `"I… I can't say, sir"` (RCPI2064) · `"Why should I believe you?"` (RCPI2064).

---

## What this says about the new files

**The errors that exist in them are mostly inherited, not created.** One genuine error was authored by
the eleven agents across 1,411 quotes; the four attribution faults came from the winner-rules files
they were reading. The agents' own verification sections had already flagged the upstream problems —
one machine-matched 59 of its own quotes with zero failures before I ran anything.

## What this run does not cover
- **Fix direction.** Whether a fix inverts its shape's own rules cannot be checked by any script. Six
  old prescriptions do; the new ones were each checked by their agent against the shape's guard rails,
  which is a judgment, not a proof.
- **The 0-of-33 count.** The corpus's strongest single claim is still carried second-hand. A keyword
  sweep is the wrong instrument for it — one returned 21% of winners yesterday on something a full
  read says never happens. **It needs a hand read of the winner tables.**
- **Concept counting.** Not machine-checkable.
- **`FITP-T2`'s losing quotes**, which its own agent recorded as second-hand. The bulk sweep flagged 21
  and they have not been resolved one by one.
