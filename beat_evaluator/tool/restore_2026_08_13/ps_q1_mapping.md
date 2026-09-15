# PS Pattern → Q1 Template Mapping & Tool Routing Logic

**Date:** 2026-08-11
**Purpose:** Three tool-build references in one file:
1. PS pattern → Q1 template compatibility lookup (Gap 3)
2. How winning spots tend to be built — description of the corpus, not a test
3. "No match" routing path — what the tool does when a submitted PS doesn't match any pattern

Read this file before building any PS evaluation logic. The twelve PS patterns themselves are in `winner_templates.md`, under the PS PATTERN LIBRARY; this file holds the routing logic, the compatibility lookups, and the rules below.

---

## 1. PS PATTERN → Q1 TEMPLATE COMPATIBILITY TABLE

**How to use:** The tool checks the writer's declared Q1 template against the PS pattern matched. If the combination is not in this table's "Compatible" column, flag a compatibility warning — the PS exit state will not correctly set up the Q1 template the writer chose.

### ROF Patterns

| PS Pattern | Compatible Q1 Templates | Incompatible with (examples) | Reason for incompatibility |
|---|---|---|---|
| **RW1** Latent Omen Power Frame | Template A (Myth-Birth + Sacred Act + Prayer) | Template C, Template F | Template A requires omen-watching entry posture; C and F require different arc entry states (in-media-res collision; compulsion trail) |
| **RW2** Severed Starcrossed Bond | Template E (Dual-POV Oracle/Prophecy Intercut), Template B (PS-Only Ellipsis) | Template D, Template G | Template E's prophecy intercut and Template B's withheld inciting scene both accommodate restoration arcs; D and G require present-day origin arcs or stolen-object mechanics |
| **RW3** Witnessed Moment Single Question | Template C (In-Media-Res Inciting Collision), Template F (Damon-Compulsion / Dream-Scent) | Template A, Template D | Single event question aligns with in-media-res opening and compulsion trail; A requires myth-register entry; D requires 19-year arc compression |
| **RW4** Vindication Pre-Declared Reversal | Template D (Accumulated Origin Arc), Template G (Stolen Inheritance + Active Retrieval) | Template B, Template F | Co-conspirator + hidden identity requires accumulated origin; Templates B and F have different entry assumptions (withheld scene; compulsion trail) |
| **RW5** Alpha Seeking Pre-Contact | Template E (Dual-POV Oracle/Prophecy Intercut), Template D (Accumulated Origin Arc) | Template C | Double vector (seeker urgency + sought ignorance) aligns with prophecy intercut and origin arc; Template C requires in-media-res first contact which pre-contact PS cannot feed |
| **RW6** Mate-Bond Recognition Fired | Template C (In-Media-Res Inciting Collision) | Template D, Template E | Recognition already fired → in-media-res opening is the natural continuation; accumulated arc templates (D, E) cannot start where the fired recognition left off |
| **RW7** Listener Above Both Characters | Template B, Template F, Template G | None confirmed incompatible — widest compatibility | Dramatic irony posture is template-flexible; verify the specific irony type (identity vs. compulsion vs. stolen object) matches the template's entry state |

### FITP Patterns

| PS Pattern | Compatible Q1 Templates | Incompatible with | Reason for incompatibility |
|---|---|---|---|
| **FW1** Untameable Alpha Fate-Bound | FITP-T1 (Damon-Compulsion / Prophetic Dream Arc), FITP-T3 (Competition/Testing + Transformation) | FITP-T2, FITP-T5 | Immunity frame → compulsion mechanism maps to T1's disruption arc and T3's biological drive; T2 requires sacred object mechanics; T5 requires suppressed recognition (different irony type) |
| **FW2** Slave Holds Hidden Power | FITP-T2 (Sacred Object / Sacred Space Revelation), FITP-T4 (Parallel Convergence / Cosmic Stakes) | FITP-T1, FITP-T3 | Hidden internal power maps to sacred object/space revelation (T2) and convergent cosmic arc (T4); T1 and T3 require Damon's compulsion or competition as the Q1 driver |
| **FW3** Cosmic Selection Dramatic Irony | FITP-T1, FITP-T4, FITP-T5 | FITP-T3 | Cosmic selection aligns with compulsion arc (T1), parallel convergence (T4), and suppressed recognition (T5); T3's competition/testing structure requires a different entry state |
| **FW4** Forces Converging on Talia | FITP-T4 (Parallel Convergence / Cosmic Stakes), FITP-T2 | FITP-T1, FITP-T3 | Multi-force convergence aligns with parallel convergence (T4) and sacred space revelation (T2); T1 and T3 expect single-driver entry |
| **FW5** Distinctive or Aberrant Exit States | Determine per script — no reliable cluster-level pairing | — | Residual cluster; consult SCRIPTS + EVIDENCE for individual script template compatibility |

---

## 1a. What this table is, and what it is not

The pairing above describes which spot patterns sit naturally with which arcs. **It does not predict
the outcome.** Checked across 70 scripts with a known pattern, a known arc and a known cost: eleven
losing scripts paired compatibly and lost anyway at a median of $8.96, and one winning script paired
incompatibly and won at $4.96. Among the losers an incompatible pairing costs $0.44 more — against a
$2.68 spread measured between two runs of *identical* spot text. Use the table to understand a spot's
natural home. Do not fail a spot on it.

---

## 2. HOW WINNING SPOTS TEND TO BE BUILT

**Nothing in this section is a test. None of it separates a winning spot from a losing one.**

That is a measured statement, not a caution. Across all 53 winning spots and all 61 losing spots —
each the variant the script's own PS number identifies as the one that ran:

| tendency | winners doing it | losers doing it |
|---|---|---|
| Opens inside an act rather than from outside | 28 of 53 | 28 of 61 |
| Each middle move widens the gap rather than explaining it | 13 of 53 | 13 of 61 |
| The central question is still open at the last move | 13 of 53 | 19 of 61 |
| No payoff event stated anywhere in the spot | 8 of 53 | 7 of 61 |

Two of those run against the outcome: losing spots keep the central question open **more** often than
winning ones, and among spots that open from outside rather than inside an act, the three most
expensive spots in the whole corpus are ones that open inside.

**The reason no rule separates is visible in the corpus itself: the same spot text has run on both
sides of the win/loss line.** One pair is byte-for-byte identical — $5.03 as a winner, $8.53 as a
loser. Another is identical move for move across the whole spot. Four openings and six closing lines
appear word for word on both sides. And one identical text sits $2.68 from itself.

So the spot's words do not settle the outcome. What follows them does — which is the arc.

**What to do with this section:** read it to understand how these spots are made, and to recognise a
pattern. Then diagnose the arc. **Issue no verdict on the spot.**

---

## 2a. What a spot is allowed to do

Written down because the opposite is easy to reach by reasoning and is false.

**A spot may confirm the bond, the power, or the pursuit — anywhere in it, including its last line.**
Winning spots do, at every move position. One winner's wolf howls "Mate!" inside the spot and that
script runs at **$4.93**; a losing script uses the identical move at **$10.29**.

**A spot may state a payoff.** One winner closes on *"That's why he chose me"* at $4.41. Another
closes on *"this is the story of how I went from a lowly slave to the Alpha's Bride"* at $4.94. A
third closes on *"He unlocked the hidden power coursing through my veins"* at $4.23 — and its
near-twin loser closes on *"he could unlock it all"* at $12.37.

**A spot may open from outside the action, and may open on Damon.** One winner opens *"Alpha Damon was
more than the realm's wildest Alpha — he was its most desirable playboy"* at $5.88. Winners open on
Damon more often than losers do — 40% against 26%.

**A spot may stop on a bare confirmation.** Four winners close on the flat phrase *"Alpha Damon's
fated mate"*, at $4.23, $4.48, $4.88 and $5.17.

The one observation that describes the winners well, while still not separating them: where a spot
ends on a confirmation, something is usually left un-arrived after it. Same prophecy, two spots — the
winner at $5.63 closes *"I just had to survive the viper first"*; the loser at $9.18 closes *"She had
been claimed."* Read it as a craft observation. Losing spots have the same shape.

---

## 2b. How to read a winning spot

The script's PS number identifies which variant won; read the text from **that numbered spot in the
script document itself**. The summary column is wrong on several scripts and is not a source. Read the
whole spot before deciding what it is — a spot can open on one frame and close on another, and the
full arc decides.

---

## 3. WHEN A SPOT MATCHES NO PATTERN

One path, not three.

1. Say that the spot matches none of the twelve patterns in the corpus.
2. Read its exit state — what the listener is left holding — and say which arc that exit state sets up.
3. Give the writer that arc's opening requirements, and ask whether the spot delivers what the arc's
   entry needs.
4. **Issue no verdict on the spot itself.** Whether a spot is sound is not something this corpus can
   currently answer, and a spot matching no pattern is not evidence against it — three of the
   twelve patterns rest on very few scripts, and the corpus is not a complete map of what works.

---

## 4. TOOL BUILD NOTES — GAPS 2, 4, 5

These are documented here so the Phase 3 build doesn't forget them.

### Gap 2 — Cross-cluster disambiguation (addressed in DETECTION SIGNALS)

The disambiguation is built into each DETECTION SIGNALS field in `winner_templates.md` via the `*Disambiguation:*` note. Key pairs that need active disambiguation during matching:

| Pair | Key distinguishing signal |
|---|---|
| RW4 vs RW7 | RW4: one secret on Talia's side + declared destination. RW7: mutual unknowing on both sides simultaneously, no declared destination. |
| RW5 vs RW6 | RW5: recognition has NOT fired. RW6: recognition has ALREADY fired. Test: has Damon's wolf responded to Talia yet? |
| RW5 vs RW2 | RW5: current-timeline biological compulsion. RW2: restoration of prior-life severed bond. |
| FW1 vs FW3 | FW1: Damon's immunity is the structure; fate overrides it. FW3: Goddess's selection is the structure; listener holds it as dramatic irony. |
| FW2 vs FW3 | FW2: power is internal to Talia (she carries it). FW3: selection is external (Goddess has acted on her). |
| FW4 vs FW5 | FW4: specific named forces in active defined tension. FW5: exit state doesn't fit FW1-FW4 at all. |

If the submitted PS sits on a boundary between two pairs, run the disambiguation question in the matching agent's prompt before committing to one cluster.

### Gap 4 — the universal spot check

There is no universal spot check. Nothing measurable in a promotional spot separates a winning
script from a losing one in this corpus — the same spot text has run on both sides. The spot is
named and described; the diagnosis is made on the arc. See section 2.

### Gap 5 — FW5 structural fragility (addressed in DETECTION SIGNALS + routing note)

FW5 is documented explicitly in its DETECTION SIGNALS as PROVISIONAL. The tool build must enforce:
- FW5 is never a primary confident match
- FW5 is a residual grouping: decide the arc from the spot's exit state, script by script
- Individual script evidence in FW5's SCRIPTS + EVIDENCE field is more reliable than the cluster pattern for guidance
- If a submitted PS could almost fit FW1, FW2, FW3, or FW4, route to the closest of those four (with a deviation note) rather than defaulting to FW5

---

## 5. ARCHITECTURE.MD REFERENCE

The tool evaluation flow in architecture.md Section 5C references PS pattern matching. When building the PS layer (Mode 1, Check 5 and Check 6):

- **Check 5 (PS→Q1 compatibility):** Use Section 1 of this file (the compatibility table) to verify the declared Q1 template is in the matched PS pattern's compatible list.
- **PS matching:** Use DETECTION SIGNALS in each `winner_templates.md` PS pattern entry as the first-pass matching signal, then read the full pattern entry for confirmation.
- **No spot verdict:** name the pattern, describe the exit state, and diagnose the arc. The spot itself is not graded.
- **No-match routing:** Follow Section 3 of this file.

