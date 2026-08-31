# PROPOSAL — rebuilt identifying fields for ROF Template F
**Nothing here is applied. This is a sample of what a rebuild looks like, for one shape.**
Generated 2026-08-30 from all six member scripts, read blind from their beat tables.

---

## 1. WHAT THE CURRENT DESCRIPTION SAYS

> **WHAT THIS TEMPLATE ACHIEVES** — *"...establishing Damon's compulsion toward Talia through a
> sustained series of pre-encounter indicators — a recurring dream of a bruised girl with golden
> eyes, an unplaceable scent that will not leave him in peace, a seer's prophecy — **before any
> direct encounter with Talia is shown.**"*

> **CHARACTER entry state at Q1 beat 1** — *"**Damon** enters Q1 in a state of self-characterized
> invulnerability — pride in his own imperviousness (RCPI5956) or strategic control of his own
> responses (RCPI6370)."*

---

## 2. WHY IT IS WRONG — measured against its own six scripts

| | 5956 | 6370 | 6088 | 6975 | 6390 | 3294 |
|---|---|---|---|---|---|---|
| **who beat 1 tracks** | Damon | Damon | **Talia** | **Talia** | **narrator** | **Talia** |
| Damon's interiority on the page | yes | yes | yes | yes | yes | reported only |
| encounter shown on screen | yes | yes | yes | yes | yes | yes |
| opens on an origin legend | no | no | no | no | no | no |

**a. The beat-1 claim is true for two scripts out of six.** Four open elsewhere: the herald calling
Talia's name to the Luna Trials (6088, 6975), world-building about the sacred diadem (6390), and
Talia announcing she is in heat at the Harvest Moon Festival (3294).

**b. The field cites exactly the two scripts it is true of, and no others.** RCPI5956 and RCPI6370
are quoted. The other four are never tested against the sentence they are filed under. This is the
mechanism, visible in one field: written from what was in front of the writer, never read back.

**c. The document disagrees with itself on the encounter.** The achieves field says the compulsion
is built *"before any direct encounter with Talia is shown."* The routing appendix says *"an
encounter may occur late in Q1 but only after the pre-encounter compulsion is built."* All six
scripts show an encounter. The appendix is right; the achieves field's phrasing is not.

**d. The consequence is not cosmetic.** `WHAT BREAKS THIS TEMPLATE` — the field that tells a writer
what to avoid — rests on RCPI5956 alone, one script in six. A writer building a 6088-shaped arc is
handed a warning derived from a script that opens on a different character.

---

## 3. WHAT A REBUILD LOOKS LIKE

### 3.1 What all six actually share *(claims made here hold for 6/6)*

Damon's interiority reaches the page, and an encounter is shown on screen before the handover.
Neither character's arc is intercut with a separate supernatural thread, and none of the six opens
on an origin legend or a deathbed. **What the listener holds at the handover is Damon's knowledge
running ahead of Talia's** — he has registered something about her that she does not know he has
registered.

### 3.2 What splits them — three openings, not one

**F-1 · Damon's compulsion opens the arc** — RCPI5956, RCPI6370 *(2 scripts, 1 concept)*
Beat 1 sits inside Damon's self-image of control. The compulsion arrives as dream, scent or
prophecy and dismantles that self-image across the arc. *This is the group the current description
was written from, and it is accurate about it.*

**F-2 · A public mechanism names Talia** — RCPI6088, RCPI6975, RCPI6390 *(3 scripts)*
Beat 1 sits with Talia, or with the world. A selection mechanism she is forbidden to enter — the
Luna Trials herald reading her name, the sacred diadem judging worth — names her in public. Damon's
attention follows the mechanism rather than preceding it. **The current description covers none of
this.**

**F-3 · Talia's own body exposes her** — RCPI3294 *(1 script)*
Beat 1 sits with Talia at the moment her body betrays her publicly (in heat at the Harvest Moon
Festival). Damon is reported, not entered. **PROVISIONAL — one script, one concept.**

### 3.3 What must be decided by a human, not by this rebuild

F-2 is three scripts against F-1's two, and they do not share an opening, a point-of-view, or a
mechanism. The honest options are to **split F into two shapes**, or to **rename F to what all six
share** and carry the openings as variants beneath it. Both are defensible. **The one thing that is
not defensible is the present state, in which the heading describes a third of what sits under it.**

---

## 4. THE RULE THIS REBUILD FOLLOWS

1. A sentence describing the shape must hold for **every** script filed under it, or name the
   scripts it holds for.
2. Every member script is cited somewhere in the identifying fields — none is left untested.
3. A claim resting on one script is labelled **PROVISIONAL**, per the distinct-concept rule.
4. Where members genuinely disagree, the disagreement is **written down**, not averaged away.
5. Nothing is asserted that was not read this session.

---

# ANSWERS TO THE THREE QUESTIONS RAISED ON THIS EXAMPLE (2026-08-30)

## Q1 — Why two shapes when the analysis found three groups?

**I was loose, and the count of groups is not the count of shapes.** The split is three groups but
**two shapes**, and the reason is the corpus's own rule, not a preference.

F-3 is **one script** (RCPI3294). Under the distinct-concept rule, one script is one data point and
cannot carry a template's worth of prescription. The corpus already has the correct home for
exactly this case, and it is not a template:

> `fitp_winner_templates.md` → **STANDALONE OBSERVED VARIANTS (not prescriptive templates)**
> *"One script, one concept. Insufficient for a template; recorded as observed variant."*

**So the resolution is:** F-1 and F-2 become shapes. **F-3 moves to STANDALONE OBSERVED VARIANTS**,
recorded in full so nothing is lost, but never used to prescribe. If a second script of that kind
appears later, it is promoted then — on evidence, not on hope.

**The general rule this sets, for all twelve shapes:** a group becomes a shape at **two or more
distinct concepts**. A group of one becomes a standalone observed variant. Groups are found by
reading; the threshold is not a judgement call.

## Q2 — The field cites two scripts; it should cite all

**Agreed, and it is now a hard rule rather than an aspiration.** Every identifying field must cite
every member of its shape. A member that appears in no field was never tested against the
description it is filed under — which is precisely how this shape came to describe two of its six.

**Mechanically checkable, so it will be checked:** `audit_templates.py` check B already counts the
fraction of a shape's roster each field cites. After a rebuild, that check must report zero fields
below full coverage for the identifying fields. It is not a review step; it is a test that fails.

## Q3 — How is "the document disagrees with itself" solved?

**By deduplication, not by adjudication.** Do not decide which of the two sentences wins — that
leaves the losing sentence on the page, where the tool will read it again.

The two statements are:

- `WHAT THIS TEMPLATE ACHIEVES`: compulsion is built *"before any direct encounter with Talia is shown."*
- routing appendix: *"an encounter may occur late in Q1 but only after the pre-encounter compulsion is built."*

They are not opposite claims. They are **one fact stated at two levels of precision**, and the vaguer
one reads as a stronger claim than it is. All six scripts show an encounter, so the appendix is the
accurate half.

**The fix:** state the fact **once**, in the field the tool routes to, with the measured count —
*"an encounter is shown on screen in all six scripts; what defines the shape is that the compulsion
is built before it"* — and **delete the sentence from the other field**, leaving no summary of it
behind.

**The rule this sets: one fact, one home.** Any fact written in two places will drift, because only
one of them gets corrected. This is the same failure that put a base-level state into the prompt
while the corpus said otherwise. A correction note that restates the wrong version still leaves the
wrong version on the page.

## Q4 — Should `WHAT BREAKS THIS TEMPLATE` be one entry true of all, or several?

**Two tiers. Both, structured — and the structure is chosen for what the tool can do reliably.**

**Tier 1 — what breaks the shape. Must hold for EVERY member.** Always applied, whenever the arc
routes to this shape at all.

**Tier 2 — what breaks this variant. Named, with its scripts.** Applied only when the tool has
identified which variant the arc is, and labelled with how many scripts back it. One script →
PROVISIONAL.

**Why two tiers rather than one entry per group** — this is the load-bearing reason:

The router can fail to identify the variant. If every warning lives at variant level, an arc the
router could not place receives **nothing** — which is the exact hole that made novel arcs get a
thinner evaluation than routed ones. Tier 1 always fires, so every arc that reaches this shape gets
a sourced warning whether or not the variant is known.

It also mirrors how the rest of the tool already works, so there is one pattern to learn rather than
two: the merge gates always fire because they are merge-point-specific; the template gates fire only
when a template is identified. Tier 1 is the merge gate's equivalent here.

**Applied to this shape, as it stands today:** the current `WHAT BREAKS THIS TEMPLATE` rests on
RCPI5956 alone — one script in six. Under this structure it is **Tier 2 for F-1, PROVISIONAL**, and
Tier 1 is currently **empty and must be written** from what all six members share. An empty Tier 1
is a fact to report, not a gap to fill by promoting a Tier 2 entry — promoting one is exactly how
Template D's cell became a universal rule.


---

# TWO RULE CHANGES (2026-08-30, Abhi's direction)

## Change 1 — the provisional clause is REMOVED; a one-script match gets the same analysis as any other

**Superseded and strengthened 2026-08-30 (Abhi):** an earlier draft of this section still said
"state the match but do not prescribe from it". That was still a hedge. The rule is now simply:

> **A variant or signature resting on one script is written and delivered at exactly the same depth
> as one resting on five. No confidence label. No "PROVISIONAL". No softened prescription.**

The writer gets the full analysis either way: what the arc does at each stage, what must be
delivered at each boundary, what breaks it. **The matched script is named — that naming is the
disclosure**, and it is more useful than a doubt label because the writer can go and read it.

Removed at source, in all five places it lived: `CLAUDE.md` (the distinct-concept rule),
`architecture.md` (confidence tiers, the multi-match table, the verdict table, the failure-match
field) and `tool_spec.md` (the verdict table, the failure-match field). Ordering among *competing*
matches is unchanged — a better-evidenced match still leads. Only the hedge is gone.

**What is still forbidden from one concept:** the *outcome* claim. "Arcs built this way win" remains
a generalisation and needs more than one data point. Describing at full depth is not predicting.

### The earlier, weaker draft of this rule (kept visible, superseded)

**Replaces the earlier PROVISIONAL treatment.** If a writer's arc matches a variant that rests on
one script, the tool **says so plainly and names that script**. It does not attach a doubt label.

**Why this does not break the distinct-concept rule.** CLAUDE.md holds that N=1 is provisional and
that this "binds ... any tool reasoning". That rule governs **generalisations about what wins**. It
does not govern **statements of what exists**. Two different sentences:

- *"Your arc is built the way RCPI3294 is built — here is what that script does at each stage."*
  A factual match. Stated plainly. No hedge.
- *"Arcs built this way win."*  A claim about outcome from one data point. Still forbidden.

So the tool states the match and shows the script; it never converts one script into a promise about
performance. **A hedge on a match statement helps nobody** — it adds doubt without adding help, and
a writer cannot act on "possibly".

**One consequence to accept deliberately:** the single-script variant is no longer visually marked
as thin. The script count travels with it instead — naming the one script IS the disclosure, and it
is more useful than the word PROVISIONAL because the writer can go read it.

## Change 2 — a variant is only written if the tool can actually identify it

**This is a test, not an intention.** `variant_check.py` runs before any variant is written.

**Test 1 — separability.** Do the variants' member scripts have distinguishable answers? If two
variants share an answer signature, the tool can never tell them apart and the split does not happen.

**Test 2 — the separation must be DEFINITIONAL, not incidental.** With a handful of scripts and eight
questions, many groupings separate by coincidence. A coincidental separator will not hold on the next
script the router sees. So each variant must name the question that *defines* it, and that question
must be among the separators.

**Measured on this shape, and it changes the answer:**

| variant | separable | definitional | may be written |
|---|---|---|---|
| **F-1** Damon's compulsion opens | yes | **yes** — `beat1_pov` asks exactly this | **YES** |
| **F-2** a public mechanism names her | yes | **no** | **NOT YET** |
| **F-3** her own body exposes her | yes | **no** | **NOT YET** |

F-2 and F-3 are separated only by agency, legacy frame and Damon's presence — questions that happen
to differ across these six scripts and say nothing about *a public mechanism naming her* versus *her
body exposing her*. The tool would be matching on a coincidence.

**So the resolution for F is:** write F-1 now. Before writing F-2 and F-3, add one question — *is
Talia singled out by a public or institutional mechanism, or exposed by her own body or
circumstance?* — and validate it on their scripts. Until then they stay inside the parent shape.

**The general rule: a variant the router cannot identify is a variant the tool can never apply.**
Writing one anyway produces advice that is real on the page and unreachable at run time — which is
worse than not splitting, because it looks like coverage.
