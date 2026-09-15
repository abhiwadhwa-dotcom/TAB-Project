# Identifying which arc a submission is — the shared layer, and what is left

**Status: proposal, not built, not tested.** Written 2026-09-15. Nothing here is wired into any
prompt. The test that would validate it is described in the last section and has NOT been run.

**Why this exists.** The live tool identifies the arc from the handover door (`system_prompt_sandbox_mode3.md`,
"Merge point detection"), then compares the submission against that arc's requirement list. A submission
run through the twelve arcs on 2026-09-15 came back a STRONG MATCH to ROF-F and a PARTIAL MATCH to ROF-D
on the same ten beats. Neither the door nor the lists separated them.

---

## 1. The door cannot be the lever — the file says so itself

`winner_templates.md` Template A lists **"Where the Q1 ends"** under *WHERE THIS SHAPE'S WINNERS
DISAGREE — these are choices, not rules*. Template C lists **"PS slot and Q1 length"** in the same
place. The winners of a single shape hand over at different doors, so the door is a writer's choice
inside a shape, not a property of the shape.

Two further confirmations from the corpus:
- The prompt's own door list files the towel errand under **ROF-D/E** and gives ROF-F a **midnight
  kitchen**. The ROF-F match report claimed the guest-room door as ROF-F's. Both cannot be right.
- ROF-F's own list, item 11, records its six winners ending at six different places: Damon frozen as
  Talia is dragged off · a dead-end search · Talia in the kitchens · "the scent could wait" · cut
  mid-demand · Talia opening the door. One shape, six doors.

---

## 2. The requirement lists do not separate either — they overlap on *topic*

All twelve `WHAT EVERY WINNER OF THIS SHAPE DOES` lists were read in full (2026-09-15). They were each
written by reading the winners **of one shape**, never by setting them against the winners of the
others. The consequence: most items are true of the base, not of the shape.

**Eight topics carry the same answer in eight or more shapes.** These are base-level entry
requirements. They should be checked once for every submission and can never name an arc:

| # | Topic | The answer, everywhere | Shapes asserting it |
|---|---|---|---|
| BL1 | Does the rival change, or get interiority, or a private scene? | No | all 12 |
| BL2 | Is the listener invited to feel the rival's loss? | No | 10 |
| BL3 | Is the rival's cost of failure stated? | No | 6 |
| BL4 | Does the listener hold a decisive fact a lead lacks? | Yes | all 12 |
| BL5 | Is the rival's want anything but Damon or his position? | No | 8 |
| BL6 | Is the rival's relation to Talia stated? | No — rank plus an act | 7 |
| BL7 | Is the rival introduced by an act against Talia rather than a label? | Yes | 10 |
| BL8 | Do the leads name what they are to each other? | No | 8–10 |

**How much of each shape's list is base-level:**

| Shape | items in list | base-level | shape-specific |
|---|---|---|---|
| ROF-A | 24 | 6 | 18 |
| ROF-B | 15 | 4 | 11 |
| ROF-C | 11 | 6 | 5 |
| **ROF-D** | **11** | **8** | **3** |
| ROF-E | 12 | 7 | 5 |
| **ROF-F** | **11** | **6** | **5** |
| ROF-G | 12 | 4 | 8 |
| FITP-T1 | 17 | 5 | 12 |
| FITP-T2 | 13 | 5 | 8 |
| FITP-T3 | 18 | 5 | 13 |
| FITP-T4 | 10 | 5 | 5 |
| FITP-T5 | 14 | 4 | 10 |

**ROF-D and ROF-F are the two lists most made of base-level material.** That is the direct cause of the
double match: a count of "11 of 14 requirements met" was mostly counting things every ROF winner does.

**Same cause as the retired failure file** (see `failure_file_diagnosis.md`): knowledge built by reading
inside one group and never across groups.

---

## 3. The identifying feature of ROF-F is not in ROF-F's list

ROF-F's engine is that **the Alpha's pull begins before he meets her**. No item in ROF-F's eleven says
so. It is stated in `relationships.md`: *"ROF-F — Runs, with (c) first. (a) 6/6, (b) 5/6, (c) 6/6 and
always beginning before Damon meets her."*

`relationships.md` opens with **"The triangle, shape by shape"** — a table built from all 54 winners
that already answers one question for all 14 shapes: which of the three legs run, which is withheld,
and what carries the withheld one. It is the only cross-shape instrument in the knowledge base, it was
written 2026-09-13, and **no identification step reads it.** Its own closing line says:

> "Does the arc have the triangle" is the wrong question. The question is which legs this shape runs,
> which it withholds, and what carries the withheld one instead.

---

## 4. The question set — v2, revised after the 8-script control

**v1 is superseded.** What the control (`arc_identification_control_result.md`) forced: one question
retired, five rewritten, two split in two. Thirteen questions now. Each is answerable from the three
columns of a beat table; none needs to know where the script stops.

**Q0 — THE FIRST QUESTION, promoted 2026-09-15 after reading all 11 ROF-D and all 5 ROF-F winners.**
*Does the Alpha perceive the heroine inside the Q1 — by sight, sound or scent — and is the arc's
recognition event his?* Four answers, and they sort the ROF shapes before any other question is asked:
- **he never perceives her, and the recognition belongs to someone else** (the house authority or
  another Alpha, reading an object of hers that the rival is holding) — ROF-D, 5 of 11
- **he never perceives her, and his pull has no object at all** — ROF-D's severed-bond pair
  (RCPI7000, RCPI6061)
- **he perceives her and the pull lands on her** — ROF-F group 1 (RCPI5956, RCPI6370) and ROF-C;
  separated from each other by Q3a, since ROF-C's fires at the instant of first perception and
  ROF-F group 1's runs for beats beforehand
- **he perceives her and the pull lands on the rival** — ROF-F group 2 (RCPI6088, RCPI6975, RCPI6390)

*Grounds: Damon never sees, hears or scents the heroine in 8 of ROF-D's 11 winners, and in all 5 of
ROF-F's he does. Evidence: `arc_identification_rofd_result.md`, `arc_identification_roff_result.md`.*

**Q1 — which legs run.** For each of (a) the Alpha is promised to or pursued by the rival, (b) the
rival holds power over her and harms her, (c) the Alpha is drawn to her: `runs on the page` /
`stated in narration only` / `absent`. Then: which leg is most withheld, and withheld from whom —
the listener, the heroine, or the Alpha.
*Scored 6 of 8 in the control. Kept, with "withheld from whom" added — two readers raised it unprompted.*

**Q2 — what carries the withheld leg.** a dream · an heirloom or keepsake · food she cooked · a
prophecy or oracle · the Alpha's wolf, body or senses · a divine voice or goddess · a sacred object ·
the listener alone, unaided · nothing carries it.
*Best performer. Separated all four FITP shapes on the first run. Kept unchanged.*

**Q3a — is there a pull before he perceives her at all?** yes, shown on the page · yes, but stated in
narration only · no.
**Q3b — when the pull first fires, where does it land?** on her · on the rival · on an object or place
she has left · on something she made · nowhere, it is not yet aimed.
*v1's "when does the pull begin" is RETIRED — it split ROF-F's own winners and collided across bases.
Q3b is new and is the property the winners actually differ on: RCPI6088's first firing lands on the
rival via a stolen glove, RCPI6390's on a pedestal she has left, RCPI4907's on a dish she made.*

**Q4 — closest contact between the two leads.** never in the same place · same place, neither
perceives the other · he perceives her, she does not perceive him · she perceives him, he does not
perceive her · both perceive each other, no words · one speaks and the other does not answer · they
exchange words · they name what they are to each other.
*v1 offered no slot for one-way speech, and three scripts turn on exactly that — "Wait", "Stop!",
"It can't be... You..." are all unanswered.*

**Q5a — every party who applies pressure to her, in order of first appearance.** the rival · a group
or clique the rival commands · a peer or servant of her own rank who gives her orders · an older male
authority of the household · a group with no named leader · an institution or a rule · nobody.
**Q5b — who issues the order or act that moves her into the final scene?** same list, or `nobody`.
*v1 forced "none fit" twice. The readings it could not hold: the rival acting through a group she
commands, and three parties in sequence — origin, long abuse, final errand. Q5b is the sharp half.*

**Q6 — the most self-originated thing she does, and what it is aimed at.** nothing is
self-originated · she prays or asks a power for something · she reaches for a forbidden or sacred
thing herself · she acts to recover something taken from her · she acts to escape or defend herself ·
she refuses or answers back · she makes something.
*v1's sent/retrieve/pray/escape/passive list forced "none fit" three times — it had no slot for
reaching for her own fate, or for being punished and choosing inside the punishment.*

**Q7a — is something of hers taken, denied or destroyed, and who holds it after?** an object she
owns · an object she made · a status, name or rank · her wolf or her power · a bond or lineage · a
hope or promise she was given · nothing is taken. Then: who holds it after.
**Q7b — is there a sacred or judging thing belonging to no one, which tests or answers people?**
yes / no.
*v1 asked for "a charged object" and forced three "none fit" answers, because what is taken is often
not an object — a Luna marking, a wolf, a severed bond — and because an instrument of degradation
(a collar, a leash) is charged but is not hers.*

**Q8 — which channel vouches for her worth on the page.** a named deity or her messenger · an
oracle, seer or prophecy · a sacred object · her own wolf or inner voice · the Alpha's wolf or
senses · nobody.
*The v1 yes/no is RETIRED — seven of eight answered "yes, named" and it separated nothing. The
channel is not uninformative: the control produced her own inner wolf, a sacred object, an oracle,
the Alpha's wolf, and a named messenger across the eight.*

**Q9 — who administers the worst violence or suffering.** the rival · the older male authority · a
group · no single person · nobody.
*Scored 8 of 8 and identifies no arc — the rival across all four ROF scripts, the house Alpha across
the FITP ones. Demoted to a BASE CONSISTENCY CHECK: if it disagrees with the base the writer
declared, something is wrong with the read.*

**Q10 — at the final beat, is she on the page, and what is her state?** she is not on the page ·
nothing has changed for her · jeopardy landing or imminent · holding a question about someone just
encountered · holding something she gained.
*"She is not on the page" is new — RCPI2246's last beat is the Alpha's alone, and v1 had no way to
say so.*

**Where the arc's ending still has a job:** after the shape is named, the door tells you whether the
ending written is compatible with the shape built. A check, not the identifier.

**Reporting rule:** never one shape's ratio on its own. The lists are different lengths, so the
fractions were never comparable. Report the two closest shapes against the same questions and say
which answers separate them.

## 5. The test that has not been run

Ground truth exists and is complete: 54 winners, every one with a three-column beat table in
`data/beat_tables/`, every one assigned to a shape in `winner_templates.md`.

**The control:** hide the shape label, answer the ten questions from the beat table alone, then match
the answer profile to the shape profiles. If the questions cannot put winners back into their own
shapes, they cannot place a submission.

Shape membership (54):

- ROF-A RCPI1626 2173 2174 · ROF-B 1919 2245 3989 · ROF-C 2246 2325 3388
- ROF-D 2064 3298 3676 6091 6176 3215 3251 3283 2458 7000 6061
- ROF-E 3213 3313 5981 3190 3328 · ROF-F 5956 6370 6088 6975 6390 (3294 contested)
- ROF-G 2470 3256 · T1 3793 3961 3962 3964 4080 4220 4488 · T2 3963 4013 4093
- T3 4397 4907 5030 · T4 3249 3362 3798 4272 · T5 5761 3713 5438 5510

**Confusable pairs the test must include:** D vs F (the open case) · C vs F (both stage the door) ·
T2 vs T3 (both end on a voice in her head) · T4 vs T5 (both run Edward's wolfsbane whip).
