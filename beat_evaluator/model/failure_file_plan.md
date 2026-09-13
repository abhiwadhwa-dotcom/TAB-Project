# Every problem found, and the plan to fix them

**2026-09-13.** Compiled from a day of reading 54 winners and 30-odd losers. Each problem is marked
with how it was established. Nothing below is acted on yet.

---

## The problems

### Verified mechanically — a script confirms these

| | Problem | Evidence |
|---|---|---|
| **P3** | 8 of 34 failure clusters have no TEMPLATE NOTE at all | counted in `failure_signatures.md` |
| **P5** | `ROF — power_destroyed`'s script lists are inconsistent between its header and its SCRIPTS + EVIDENCE section | two different sets of codes; **the exact form still needs a hand look** — my check and the reading agent disagree on which codes differ |
| **P8** | **All five FITP templates have zero stage-level wrong moves.** ROF has six each | wrong-move count per template: 6, 2, 6, 6, 6, 6, 6, 0, 0, 0, 0, 0 |
| **P9** | ROF-B has 2 wrong moves and covers only the Opening; its peers have 6 across three stages | same count |
| **P10** | `RCPI3381` beat 14's emotion column describes Talia while the beat is about Marcy — column misalignment in our own data | read directly from the beat table |
| **P13** | Three winners belong to no template: JUN251355 ($2.87, our cheapest anywhere), RCPI3411, RCPI2157 | absent from every template roster |

### Established by reading — evidenced per script, not mechanically re-checkable

| | Problem | Evidence |
|---|---|---|
| **P1** | **Clusters group scripts that were aiming at different winning shapes.** Found in 4 of the 5 signatures tested. `ROF — altitude_collapse` spans four target shapes; `power_destroyed` spans three | the six `model/sweep/fault_*.md` diagnoses |
| **P2** | A named fault can be true of the winners too. `FITP — pure_victimhood_opening` does not separate RCPI4042 from its baseline — that shape's winners open on identical no-power-signal victimhood | fault_FITP-pure_victimhood_opening.md |
| **P4** | **One mechanism appears under six different names** — the Q1 finishes something the base needs still burning | all six fault files say it, each in its own words, in their COST section |
| **P6** | `RCPI3562`'s stated target is wrong. The note describes the oracle shape, whose rule is that the leads never meet; the script puts them in a room. It is a near line-for-line build of ROF-F's RCPI6390 | fault_ROF-structural_constraint_early.md, with the shared elements listed |
| **P7** | **Several member scripts are relationally sound and would be wrongly rebuilt** — 4 of 7 in `power_destroyed`, 2 of 4 in `structural_constraint_early`, 2 of 8 in `ROF — altitude_collapse` | the fault diagnoses |

### Carried from earlier today

| | Problem | Evidence |
|---|---|---|
| **P11** | Recorded `q1_pct` is late on at least four scripts — base text sits inside what we treat as the writer's Q1 | found while cutting `winning_openings.md`; fixed in that file only, not in the beat tables |

### Not yet tested — and it gates most of the rest

| | Problem | Status |
|---|---|---|
| **P12** | **Do losers actually break the winner rules?** Today's rules were derived from winners alone and have never been checked against a loser. The six diagnoses found several losers that follow the rules and lost anyway | never run |

---

## The root cause, restated

P1, P2, P3, P4 and P6 all follow from one thing, verified in the pipeline: **the failure signatures
were built by comparing losing scripts to each other, never to the winning shape each was trying to
be.** Full working in `failure_file_diagnosis.md`.

---

## The plan

### Stage 1 — the gate. Run P12 before anything else.

For each shape, take its winner rules and check them against the losers that aimed at that shape.
Every rule comes back as one of three things:

- **broken by losers** → it explains failure, and can carry a failure entry
- **followed by losers too** → it is a requirement for building, but explains nothing about losing
- **untestable** → no loser aimed at that shape

**Why first:** if a large share of today's rules turn out to be followed by losers, the whole
regrouping rests on rules that cannot diagnose. Better to know before rebuilding 29 entries on them.

### Stage 2 — the data corrections. Independent of the gate, can run alongside.

P5 (the inconsistent script list — hand-confirm first), P10 (the misaligned column), P13 (the three
unplaced winners), P9 (ROF-B's thin wrong-move set).

### Stage 3 — the regrouping. Depends on Stage 1.

- **P1** — assign every loser to the shape it was aiming at, read from the script rather than
  inherited from the cluster. This is the axis change; everything else in this stage follows it.
- **P3, P6** — fix the target assignments, including the eight clusters with no note.
- **P2** — requalify or drop faults that do not separate their scripts from their own baseline.
- **P4** — state the shared mechanism once, properly, and let each entry name only what it spends.
- **P7** — mark the scripts whose relationships are sound so no writer is told to rebuild them.

### Stage 4 — build the missing half. Depends on Stage 1.

**P8** — the five FITP templates need stage-level wrong moves, derived from their own winner rules
the way ROF's were.

### Stage 5 — connect the two systems.

Each wrong move points to the real scripts that committed it. Each observed failure points to the
rule it broke. The failure file stops being a parallel index and becomes the evidence underneath the
winner rules.

### Out of scope for now

**P11** — the boundary audit across all 136 beat tables. Abhi set this aside on 2026-09-13 and it
has not been reopened.

---

## What exists already to do this with

- `model/sweep/rel_*.md` — winner relationship rules, 14 shapes, 8 parts each
- `model/sweep/fault_*.md` — six failure diagnoses against those rules
- `model/sweep/_shape_summary.md` — the shape-identification aid
- `tool/restore_2026_08_13/relationships.md` — the assembled knowledge file, part 8 of each shape is
  already a what-breaks list, and it covers the FITP half that has no stage-level equivalent
