# PS Pattern → Q1 Template Mapping & Tool Routing Logic

**Date:** 2026-08-11
**Purpose:** Three tool-build references in one file:
1. PS pattern → Q1 template compatibility lookup (Gap 3)
2. 5-rule standalone diagnostic — universal fallback for any submitted PS (Gap 4)
3. "No match" routing path — what the tool does when a submitted PS doesn't match any pattern

Read this file before building any PS evaluation logic. The entries in `ps_winner_patterns.md` and `ps_failure_signatures.md` contain the full pattern content; this file contains the routing logic and compatibility lookups the tool needs to navigate between them.

---

## 1. PS PATTERN → Q1 TEMPLATE COMPATIBILITY TABLE

**How to use:** The tool checks the writer's declared Q1 template against the PS pattern matched. If the combination is not in this table's "Compatible" column, flag a compatibility warning — the PS exit state will not correctly set up the Q1 template the writer chose.

**EXCEPTION (added 2026-08-18) — do not warn on RW7 or FW5.** RW7's Reason column reads "None confirmed incompatible — widest compatibility" yet its Compatible column lists only three templates; FW5's reads "Determine per script — no reliable cluster-level pairing" with no cluster-level list at all. Applied literally, the rule above fires a false warning on every unlisted template for the most flexible pattern in the corpus, and on every possible combination for FW5. Where the Reason column states no confirmed incompatibility or per-script determination, the absence of a template from the Compatible column carries no information — suppress the warning.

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

## 2. 5-RULE STANDALONE DIAGNOSTIC

**When to use:** Run on EVERY submitted PS — matched or unmatched. For a matched PS, the 5-rule diagnostic supplements the pattern-level guidance. For an unmatched PS, it IS the primary feedback.

The five rules are listed by description only (never by number in output). Each check has a diagnostic question and a failure indicator.

---

### Rule: Drop inside, not outside

**What it requires:** The first line drops the listener mid-thought or mid-scene, not from a narrator establishing context from outside.

**Diagnostic check for the tool:** Does Move 1 position the listener INSIDE an ongoing condition, scene, or act — or does it describe who the character is or what the world looks like from the outside?

**Failure indicators:**
- Move 1 opens with "There once lived…" or equivalent fairy tale/narrator summary frame
- Move 1 names the character and their role before putting the listener inside any experience ("Talia was an omega who lived in…")
- Move 1 establishes backstory or world-context before delivering any sensory or emotional entry point
- Move 1 opens from a different character's POV than the one the PS will be about (e.g., FW1 pattern opening from Talia when the cluster requires Damon's world)

**Fix guidance:** Rewrite Move 1 to start mid-act, mid-sensation, or mid-wound. The listener's first impression must be something happening or being felt, not something being explained.

---

### Rule: Deepen, don't explain

**What it requires:** Each move after Move 1 makes the gap between Talia's current state and her destined/fated state MORE impossible — never beginning to bridge it or explain how the gap will close.

**Diagnostic check for the tool:** Does each middle move add a new layer to the impossibility, or does it start to narrow the gap? Does any move explain the mechanism of the resolution?

**Failure indicators:**
- A middle move names the specific mechanism of how the power awakens, the mate bond activates, or the reversal arrives ("because of her bloodline, she would…")
- A pivot move bears too many items at once — introduces a character AND confirms their bond AND names the timeline all in one move (collapsing multiple open loops simultaneously)
- Any move explains WHY the gap will close rather than WIDENING the felt distance between current state and destined state
- Middle moves become increasingly reassuring or hopeful rather than increasingly impossible

**Fix guidance:** At each middle move, ask: has the gap gotten harder to close, not easier? Each move should add one more reason why the resolution seems impossible, never start to make it feel inevitable through explanation.

---

### Rule: Open and maintain

**What it requires:** The central question opens in Move 1 and stays active — unanswered — at the final move. The PS never closes its own central question.

**Diagnostic check for the tool:** What is the central question the PS opens in Move 1? Is that question still alive at the end of the PS — or has the PS given the listener a full or partial answer to it?

**Failure indicators:**
- The question planted in Move 1 is answered inside the PS ("will her wolf awaken?" → "it did")
- A later move closes the mate bond question before Q1 ("his wolf howled, 'mate'") — **only when no pattern matched.** In RW6 this is the pattern's defining requirement, not a failure.
- The final move confirms both the question and its resolution ("and so she became…")
- Secondary questions planted in middle moves are answered inside the PS, even if the primary question stays open — each closed loop reduces the listener's forward-lean count

**Fix guidance:** List every question the PS opens. If any of them are answered inside the PS, identify which move answered them and rewrite it to open further rather than close. The rule is not just "don't answer the final question" — it's "don't answer ANY question the PS planted."

---

### Rule: Watch-for final line

**What it requires:** The last line installs a specific future moment to watch for — not a declaration that something has occurred, not a rhetorical question, and not a vague promise.

**Diagnostic check for the tool:** What specific moment does the final line ask the listener to watch for? Can a listener read the final line and name something specific they are entering Q1 to witness?

**Failure indicators:**
- Final line is a rhetorical question with no specific moment attached ("What would happen next?")
- Final line declares a past or confirmed event ("And so it was decided" / "He came for her")
- Final line makes a general promise without a specific moment ("Everything would change")
- Final line names a general arc ("She would rise") rather than a specific act or threshold ("She was about to find out exactly what it felt like to be chosen")

**Fix guidance:** The final line must name a specific act, a specific sensory experience, or a specific threshold — not a category. Replace general promises with the specific moment the writer wants the listener to be watching for when Q1 begins.

---

### Rule: The gap rule (overarching)

**What it requires:** PS is the setup half; Q1 is the payoff half. Any move inside the PS that delivers the payoff Q1 was supposed to carry violates this rule — regardless of whether it also violates any of the four rules above.

**Diagnostic check for the tool:** Does any move inside the PS deliver:
- The mate recognition (Alpha's wolf responding to Talia) — **only counts as a violation when no pattern matched.** RW6, FW1 and FW5 require or permit this.
- The power awakening or transformation completing
- The cosmic selection being explicitly confirmed
- The vindication arriving (mate choosing her, world recognizing her, reversal completing)

**PATTERN-CONDITIONAL (corrected 2026-08-18).** This check applies ONLY when no PS pattern matched. If a pattern matched, the gap rule is judged by that pattern's own FINAL LINE DELIVERY and LOSING CONTRAST fields in `ps_winner_patterns.md` — not by the list above.

Why this changed: the previous wording read "the gap rule is violated — even if the final line is a watch-for, even if the question stays nominally open, even if individual rules above pass." Combined with the "mate recognition" bullet above, that made three documented WINNING patterns structurally unpassable: RW6 (Mate-Bond Recognition Fired), whose detection signal REQUIRES "recognition has ALREADY activated at or before Move 1"; FW5, whose exemplar RCPI4907 ($4.93) ends on the wolf howling "Mate!"; and FW1, whose winning final lines include "My fated mate" (RCPI4220) and "Alpha Damon's fated mate" (RCPI3964, RCPI4488). `ps_failure_signatures.md` lines 13-18 independently certify RW6 as `ps_structurally_sound=true`. The tool was failing PSes its own knowledge base certifies as sound.

Proof that no lexical rule can work here: the sentence "She's out there. His mate. And he'll cross any border to claim her" is a WINNING element in RCPI3963 ($5.13) and the cited BREAKING move in RCPI5345 ($9.67) and RCPI3562 ($7.61). Identical words, opposite verdicts. The verdict is pattern-conditional, never string-conditional.

**Failure indicators:**
- "His wolf howled, 'mate'" inside the PS — **only when no pattern matched.** This exact construction appears in winning exemplars.
- "So I did. Naked. Screaming. On fire. / And now he's coming." — transformation completed + arrival confirmed
- "The Goddess has spoken" — cosmic selection confirmed, not alluded to
- Any variant of "and he chose her" / "and she became" inside the PS

**Fix guidance:** Identify the payoff event. Remove it from the PS entirely. Replace with the setup condition that makes the payoff feel necessary — the impossibility that Q1 will then resolve.

---

## 3. "NO MATCH" ROUTING PATH

**When this path fires:** The tool cannot confidently match a submitted PS to any of the 12 cluster patterns using the DETECTION SIGNALS in each entry.

Three sub-paths depending on 5-rule diagnostic result:

---

### Sub-path A: No match + all 5 rules pass

**Interpretation:** The writer has written a structurally sound PS that doesn't match any known pattern in the corpus. This is a novel winner pattern.

**Tool output:**
1. State explicitly: "Your PS doesn't match any known PS pattern in the current corpus, but it passes all five structural rules."
2. Assess the exit state from the PS and identify which Q1 template it most closely aligns with, using the PS EXIT STATE field descriptions in the matched Q1 template entries as reference.
3. Output: "Based on your PS's exit state, you appear to be setting up [Q1 Template X]. Here's what that template's Opening stage requires at listener arc entry: [verbatim from template's listener_arc_entry]. Confirm your PS delivers a listener to that state."
4. Do NOT issue a failure diagnosis — the PS is structurally sound.
5. Note for tool log: flag this PS as a potential new pattern for future corpus expansion.

---

### Sub-path B: No match + one or more rules fail

**Interpretation:** The PS has structural violations but doesn't match any known failure signature specifically. The 5-rule diagnostic IS the diagnosis.

**Tool output:**
1. State explicitly: "Your PS doesn't match any known PS failure pattern in the corpus. Running rule-level diagnosis."
2. For each failed rule: name the rule by description, identify the specific move that violates it, give the fix guidance from that rule's entry above.
3. Priority order if multiple rules fail: gap rule first (overarching), then open-and-maintain, then watch-for final line, then deepen-don't-explain, then drop-inside-not-outside.
4. Do NOT attempt to force-match to a failure signature if the fit is weak — a rule-level diagnosis is more accurate and more actionable than a weak pattern match.

---

### Sub-path C: Ambiguous match + uncertain rule status

**Interpretation:** The PS partially resembles one or more patterns but the match is weak; the rule diagnostic is inconclusive because the submitted PS is ambiguous.

**Tool output:**
1. State explicitly: "This PS shows partial similarities to [cluster X] but the match isn't confident enough for pattern-level guidance."
2. Name the specific signals that produced the partial match and the signals that don't fit.
3. Run the 5-rule diagnostic as the primary feedback layer.
4. Optionally: ask the writer a clarifying question that would resolve the ambiguity ("Is the mate-bond recognition meant to have already fired in this PS, or is it still pending?")

---

## 4. TOOL BUILD NOTES — GAPS 2, 4, 5

These are documented here so the Phase 3 build doesn't forget them.

### Gap 2 — Cross-cluster disambiguation (addressed in DETECTION SIGNALS)

The disambiguation is built into each DETECTION SIGNALS field in `ps_winner_patterns.md` via the `*Disambiguation:*` note. Key pairs that need active disambiguation during matching:

| Pair | Key distinguishing signal |
|---|---|
| RW4 vs RW7 | RW4: one secret on Talia's side + declared destination. RW7: mutual unknowing on both sides simultaneously, no declared destination. |
| RW5 vs RW6 | RW5: recognition has NOT fired. RW6: recognition has ALREADY fired. Test: has Damon's wolf responded to Talia yet? |
| RW5 vs RW2 | RW5: current-timeline biological compulsion. RW2: restoration of prior-life severed bond. |
| FW1 vs FW3 | FW1: Damon's immunity is the structure; fate overrides it. FW3: Goddess's selection is the structure; listener holds it as dramatic irony. |
| FW2 vs FW3 | FW2: power is internal to Talia (she carries it). FW3: selection is external (Goddess has acted on her). |
| FW4 vs FW5 | FW4: specific named forces in active defined tension. FW5: exit state doesn't fit FW1-FW4 at all. |

If the submitted PS sits on a boundary between two pairs, run the disambiguation question in the matching agent's prompt before committing to one cluster.

### Gap 4 — 5-rule diagnostic (addressed in Section 2 above)

**ORDERING — CORRECTED 2026-08-18. Match FIRST, then judge.**

1. Run DETECTION SIGNALS from `ps_winner_patterns.md` to identify the pattern.
2. **If a pattern matched:** evaluate against THAT pattern's FINAL LINE DELIVERY, PS EXIT STATE and LOSING CONTRAST. The 5 rules do not override a matched pattern.
3. **If no pattern matched:** the 5 rules become the primary diagnosis — Section 3 sub-paths A/B/C.
4. The 5 rules may still be reported as supplementary observations on a matched PS, but they cannot produce a FAIL that the matched pattern's own criteria would pass.

The previous instruction read: "Build it as a checklist the matching agent runs BEFORE assigning a pattern label, so that any rule violation is caught even when the pattern match is confident." That ordering guaranteed the tool condemned a legitimate mate-declaration before it knew which pattern legitimised it. It also contradicted line 43 ("supplements the pattern-level guidance") and line 220 ("DETECTION SIGNALS ... as the first-pass matching signal") — three different orderings in one file.

**Implementation note:** The 5 rules are ordered from highest to lowest severity for output purposes (gap rule first), but they should be CHECKED in this order: drop-inside (Move 1 only), open-and-maintain (any move), deepen-don't-explain (middle moves), watch-for final line (final move only), gap rule (any move — the final synthesis check). This order minimizes re-reading: each check applies to a different part of the PS.

### Gap 5 — FW5 structural fragility (addressed in DETECTION SIGNALS + routing note)

FW5 is documented explicitly in its DETECTION SIGNALS as PROVISIONAL. The tool build must enforce:
- FW5 is never a primary confident match
- Any routing to FW5 always triggers the 5-rule diagnostic as co-primary
- Individual script evidence in FW5's SCRIPTS + EVIDENCE field is more reliable than the cluster pattern for guidance
- If a submitted PS could almost fit FW1, FW2, FW3, or FW4, route to the closest of those four (with a deviation note) rather than defaulting to FW5

---

## 5. ARCHITECTURE.MD REFERENCE

The tool evaluation flow in architecture.md Section 5C references PS pattern matching. When building the PS layer (Mode 1, Check 5 and Check 6):

- **Check 5 (PS→Q1 compatibility):** Use Section 1 of this file (the compatibility table) to verify the declared Q1 template is in the matched PS pattern's compatible list.
- **PS matching:** Use DETECTION SIGNALS in each `ps_winner_patterns.md` PS pattern entry as the first-pass matching signal, then read the full pattern entry for confirmation.
- **Universal diagnostic:** Always run Section 2 (5-rule check) alongside the pattern match — even if the match is confident.
- **No-match routing:** Follow Section 3 of this file.
