# Do losers actually break the winner rules?

**The test Abhi asked for, 2026-09-13.** Six failure signatures, ~30 losing scripts, every one read
in full and checked rule by rule against the winner rules for the shape it was aiming at.

**580 rules tested. The answer is mostly no.**

---

## The result

| signature | rules | discriminates | partly | **does NOT discriminate** | untested |
|---|---|---|---|---|---|
| ROF damon_pov_lockout | 99 | 39 | 16 | **43** | 1 |
| ROF altitude_collapse | 90 | 19 | 15 | **53** | 3 |
| ROF power_destroyed | 106 | 26 | 14 | **63** | 3 |
| ROF structural_constraint_early | 103 | 26 | 15 | **52** | 10 |
| FITP altitude_collapse | 78 | 42 | 11 | **24** | 1 |
| FITP pure_victimhood_opening | 104 | 37 | 6 | **55** | 6 |
| **TOTAL** | **580** | **189** | **77** | **290** | **24** |

**Half of all rules — 290 of 580 — are followed exactly by the losers.** They are true of winners and
true of losers. They tell a writer what to build. They explain nothing about why a script failed.

One agent put it plainest: *a tool grading an arc against those lists passes every script in this
signature.*

## The 189 that "discriminate" do not survive their own scrutiny

Each agent was asked to be hard on its own result, and each was:

- **`pure_victimhood_opening`** — all 37 are n=1. One loser per shape, so nothing could return
  PARTLY. Those verdicts mean *not contradicted*, not *validated*.
- **`power_destroyed`** — 21 of 26 rest on a single script.
- **`damon_pov_lockout`** — of 39, "only five survive scrutiny": 24 tested on one script, 7 rest on
  rules only 2–3 of 6 winners follow, 3 on a single cell.
- **`ROF altitude_collapse`** — only 4 hold against more than one loser, and 2 of those 4 are the
  same finding on different shapes.
- **`FITP altitude_collapse`** — 12 of its 19 strongest fire only because a character is *absent*
  (no Damon in 22 beats, no Beta, no betrothal). Five are craft-level.
- **`structural_constraint_early`** — exactly one rule is broken by all three losers of its shape.

**And the counting itself overstates.** One agent found eight of its fourteen partial rows were the
same fault scored eight times under eight headings. Another: 21 breaks collapsing to ~5 root causes,
15 to ~6.

**Honest total: roughly 15–20 real findings out of 580 rules.**

## Exactly one rule has replicated

**ROF-E: do not ask the listener to pity present-day Damon.**

Found by two agents, independently, on different scripts, in different signatures. All four oracle-shape
losers read as shared suffering where winners read as curiosity. It is the only rule in this test that
came back twice.

## Other findings that held within their own test

- All four `damon_pov_lockout` losers end on Marcy's humiliation without charging it back to Talia;
  all four create a debt where the shape says nobody owes Talia anything; all four close both live
  questions.
- `structural_constraint_early`: the compulsion must reach the handover live, unspent and unnamed —
  broken by all three of its ROF-F losers.
- `power_destroyed`: two clean discriminators about Edward that the fault diagnosis had missed — he
  kills on the page where winners work through status, and he is handed Talia's true standing where
  the winners' Edward never connects the slave to the girl.
- Knowledge rules are where the surviving discriminators cluster, in both bases — but no single
  knowledge rule replicated. *Do not explain the revelation* is broken by both losers in one
  signature and followed by both in another.

## Corrections this test forced

- **RCPI6087 b14 is not a fault.** The pilot called it "the sharpest divergence in the five scripts";
  under the shape that script is actually assigned to, `rel_ROF-F.md` §8 permits Marcy's interiority
  at exactly that beat. Reported to Abhi as a finding; withdrawn.
- **RCPI6372 contributes zero evidence** — assigned to no winning shape, so none of the 99 rules is
  testable against it.
- **RCPI3562's leg (a) is absent until b23** — the same fault the diagnosis named only for RCPI5954.
- One agent disagreed with a fault file's per-rule reading (A1) and said so rather than aligning.

## What this means

**The relationship rules are sound as build requirements and weak as diagnostics.** That is exactly
the distinction Abhi drew earlier: prevalence in winners tells a writer what to build; only absence in
losers explains a loss. We measured the first and assumed it gave us the second. It does not.

**So the plan changes.** Stage 3 of `failure_file_plan.md` — regrouping the failure file on these
rules — should NOT proceed as written. Roughly half the rules would pass every loser, and the failure
entries built on them would fire on winners too.

**What the failure file can be rebuilt on** is the 15–20 that survived, plus whatever the remaining 23
signatures yield under the same test. That is a much smaller, much sharper file than the one we have —
and every line in it would be earned.

**What this does not touch.** The winner side is unaffected. Nothing here says the rules are wrong
about winners; the reading that produced them was thorough and is unchallenged. They are simply not
the right instrument for diagnosing a failure.
