# What the tool needs to know, what it has, and what is missing

**Why this document exists.** The sweep kept changing shape because it had no objective — each new
observation added another thing to check. This maps the tool end to end first: every step, what
knowledge that step needs, whether we have it, and where each thing is checked. The sweep is then
scoped from the gaps and stops moving.

**The test every item must pass.** For anything we propose to identify, name the tool behaviour it
changes. If no behaviour changes, we do not look for it. Interesting is not a reason.

---

## 1. What the tool does, step by step

A writer arrives with an idea. The tool runs these in order:

| # | Step | What it produces |
|---|---|---|
| 0 | Reads the submission — beat plan, or prose, or prose plus base | The Q1's span, the base, the handover point |
| 1 | Evaluates the PS, if there is one | Whether the PS sets the listener up for this Q1 |
| 2A | Reads the arc beat by beat | Character state and listener state at every beat |
| 2B | Matches against winner templates and failure signatures | The shape it is, the failure it matches |
| 3 | Verdict | Pass or fail, and why |
| 4 | Output | Six sections for the writer |
| 5 | Iterates with the writer on revised beats | Agreed beats |
| 6 | Writes the Q1 | Prose |

Steps 0–4 exist and work. Step 5 is specified. Step 6 is built in the sandbox and has run once.

---

## 2. The two jobs, and the rule that separates them

The tool does two different things with the same material, and confusing them is why our fixes have
been the wrong size.

**Judging** asks: is this right? It runs on a beat plan (is the plan right?) and again on prose (did
the prose deliver the plan?).

**Writing** asks: what do I produce? It runs once, on agreed beats.

**The separating rule.** A thing is checked at the beat level if a beat plan can already be wrong
about it. It is checked at the writing level if only the prose can be wrong about it. Several things
are both — the plan can omit them, and the prose can drop them — and those get checked twice, for
different reasons.

Worked example. *The Alpha is promised to the rival* can be missing from a beat plan, so it is a beat
check. It can also be present in the plan and lost in the prose, so it is a writing check too. *Where
the em-dashes fall* can only be wrong in prose, so it is a writing check only.

---

## 3. What each step needs, and whether we have it

| Step | Needs to know | Have it? |
|---|---|---|
| 0 Read | Where the base begins, scene by scene, in every base | **Yes** — `base_anchors.md`, three bases |
| 1 PS | Which PS families pair with which Q1 shape | **Yes** — `ps_q1_mapping.md` |
| 1 PS | How to judge a PS's own craft | **No** |
| 2A Arc | What listener state each beat produces | **Yes** — the method is in the prompt |
| 2A Arc | What the arc must deliver at each stage, per shape | **Yes** — `winner_templates.md` |
| 2B Match | Named ways arcs fail | **Yes** — `failure_signatures.md`, 26 entries |
| 2B Match | What every winner of a given shape has — as checkable requirements | **No** |
| 3 Verdict | The pass condition | **Yes** |
| 6 Write | Prose to write in the manner of | **Yes** — `winning_openings.md`, 12 Q1s |
| 6 Write | The show's prose habits | **Yes** — `tab_prose.md`, six habits |
| 6 Write | Who the characters are and what they are to each other | **No** |
| 6 Write | How to write a PS | **No** |
| 6 Write | Whether the prose delivered what the beats promised | **No** |

---

## 4. The five gaps, and what each one changes

Ordered by what it costs us today.

### Gap 1 — The tool does not know who anyone is

There is no character file anywhere in the knowledge base. The tool has never been told that Edward
is Marcy's father, that Anna outranks Talia among the omegas, that Maya is the first person in the
story to be kind to her.

**What it costs.** In the one Q1 it has written, Anna appears as "the head omega" — a generic
functionary. The tool cannot use a relationship it does not know exists, so every character it writes
is flat by default.

**What changes.** With a character map, the writing step gives each character their actual standing
and history; the beat step can ask whether a plan establishes the relationships its arc depends on.

**Where checked.** Both. A plan can fail to establish a relationship. Prose can establish it and then
contradict it.

### Gap 2 — There is no per-shape requirement list

`winner_templates.md` describes what each shape achieves and how. It does not say *what every winner
of this shape has* in a form that can be checked against a submission.

**What it costs.** The tool can say an arc resembles Template D. It cannot say "every Template D
winner establishes X and yours does not."

**What changes.** The beat step gains a concrete pass list per shape. The writing step gains the same
list as things the prose must contain.

**Where checked.** Both.

### Gap 3 — Nothing checks that the prose delivered the beats

Mode 3 writes, and nothing reads back. A beat can be agreed, written weakly, and pass unnoticed.

**What it costs.** Unknown, and that is the point — we have no measurement of it.

**What changes.** A read-back step after writing, comparing the prose against the agreed beats and
the shape's requirements.

**Where checked.** Writing only.

### Gap 4 — No guidance on writing a PS

`ps_q1_mapping.md` routes: which PS family suits which Q1 shape. Nothing says how a PS is built, how
long it runs, how it ends, or how it hands into beat one.

**What it costs.** Mode 3 is specified to produce a PS alongside the Q1 and currently cannot.

**What changes.** The writing step can produce a PS. The PS step can judge craft, not just fit.

**Where checked.** Writing mostly; the pairing is already a beat-level check.

### Gap 5 — No spine check

The base has a fixed scene order. A Q1 that hands over should meet it in the right state, at the
right scene. We check the handover point; we do not check that the arc approached it in the base's
own order where it overlaps.

**What it costs.** Unmeasured. Abhi has the FITP spine broken into 29 beats with types; nothing in
the tool reads it.

**What changes.** The beat step can compare an arc's late beats against the spine it is merging into.

**Where checked.** Beats mostly.

---

## 5. What the sweep is for

**Objective: fill gaps 1 and 2.** Those are the two that block Mode 3 today, and both are answered by
reading the same material — our 62 winning beat tables.

Gaps 3, 4 and 5 are real and are *not* in this sweep. Gap 3 is a step to build, not knowledge to
find. Gap 4 needs the PS texts, which are a different corpus. Gap 5 needs the spine sheet compared
against arcs, which is a different comparison. Each gets its own pass.

**What the sweep produces, and nothing else:**

1. **A character and relationship map.** Every named character in the winners, who they are to each
   other, what each relationship gives the listener, and which shapes establish it.
2. **Twelve requirement lists.** For each winning shape, what all of its winners have.

**How the requirement is decided.** Inside a shape, not across all winners. Where a shape's winners
all do something, it is a rule for that shape. Where they disagree, it is a choice and the tool says
so. Global percentages are not used — they average shapes that differ, and describe none of them.

**Why reading rather than counting.** Shapes hold three to eleven winners. At that size a keyword
search that misses one script reads as a third of the evidence. Two of this session's measurements
passed a first check and were still wrong. So the pass is a full read of every winner, and counting
happens afterwards, against what the reading found.

---

## 6. What this sweep will NOT do

- It will not produce prose rules. Those come from drafts, and the loop for that is already running
  in `tab_prose_log.md`.
- It will not judge losers. The requirement is what winners have; losers answer a different question
  and are not needed for this one.
- It will not set thresholds or scores. It produces lists of what is present. Turning those into
  gates is a separate decision, taken with Abhi, after we can see them.
- It will not touch the live tool. Everything lands in the sandbox first.
