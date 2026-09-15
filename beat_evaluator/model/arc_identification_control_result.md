# Control result — 8 winners, 10 questions, answers read from beat tables alone

**Run 2026-09-15.** 8 agents, one winner each, each reading ONLY its own beat table in
`data/beat_tables/` — no access to `winner_templates.md`, `relationships.md` or any model file.
All 8 returned `success=true` within 2 tool calls. Answers in the session scratchpad
`control/<CODE>.md`. Scored against `arc_identification_key.md`, which was written before the
answers arrived.

Scripts: RCPI6091 (ROF-D) · RCPI6088 (ROF-F) · RCPI6390 (ROF-F) · RCPI2246 (ROF-C) ·
RCPI4013 (T2) · RCPI4907 (T3) · RCPI3798 (T4) · RCPI3713 (T5).

`✓` agrees with the key · `~` partly, or the reader chose `none fit` and named a better answer ·
`✗` disagrees.

| Script | Truth | Q1 legs | Q2 carrier | Q3 pull | Q4 meet | Q5 pressure | Q6 acts | Q7 object | Q8 divine | Q9 violence | Q10 cut |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RCPI6091 | ROF-D | ✓ | ✗ | ✓ | ✓ | ~ | ✓ | ✗ | ✗ | ✓ | *new* |
| RCPI6088 | ROF-F | ✓ | ✓ | **✗** | ✗ | ~ | *new* | ~ | ✗ | ✓ | ✗ |
| RCPI6390 | ROF-F | ✓ | ✓ | ✓ | ✗ | ✗ | ~ | ~ | ✗ | ✓ | ✗ |
| RCPI2246 | ROF-C | ✓ | ~ | ✓ | ~ | ✓ | ✓ | ~ | ✗ | ✓ | ✓ |
| RCPI4013 | T2 | ✓ | ✗ | ✗ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ |
| RCPI4907 | T3 | ✓ | ✓ | ✗ | ✓ | ✓ | ~ | ✓ | ✓ | ✓ | ✓ |
| RCPI3798 | T4 | ~ | ✓ | ✓ | ✓ | ✓ | ~ | ✗ | ✓ | ✓ | ~ |
| RCPI3713 | T5 | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ~ | ✓ | ✓ | ✓ |
| **agrees** | | **6** | **4** | **4** | **4** | **5** | **2** | **2** | **4** | **8** | **4** |

---

## 1. ROF-F does not have one profile — its two winners differ on five of the ten questions

| Question | RCPI6088 | RCPI6390 |
|---|---|---|
| Q3 pull begins | **at the moment he first sees her** (b9, "Wait", as she is dragged out) | **before he meets her** (b16, residual scent in an emptied temple) |
| Q5 pressure | the rival acting through a group she commands; **no older male authority anywhere** | the rival **plus** the older male authority |
| Q6 acts or sent | nothing, it happens to her | she asks — she touches the diadem herself |
| Q7 object | hers, now worn by the rival (the stripped gown and gloves) | a sacred object belonging to no one (the diadem) |
| Q10 at the cut | nothing has changed for her — back in the kitchens | jeopardy — sent into his room, fleeing in dread |

Two winners of the same shape disagree more than a ROF-D winner and a ROF-F winner do. **This, not
the handover door, is why one submission scored a strong match to ROF-F and a partial match to
ROF-D.** The D-vs-F head-to-head cannot be settled while ROF-F is this unstable.

## 2. A claim in `relationships.md` is wrong, and it is the claim ROF-F rests on

`relationships.md` states: *"ROF-F — Runs, with (c) first. (a) 6/6, (b) 5/6, (c) 6/6 and always
beginning before Damon meets her."*

**Verified false for RCPI6088 by hand** (beats 7–12 read directly, not via the agent). Nothing before
b9 shows any awareness of her; at b9 he says "Wait" while she is being dragged out in front of him;
at b10 the pull is misdirected onto her scent on Marcy's stolen glove. ROF-F's own every-winner list
files that same moment at b10, i.e. after he has seen her. So "always beginning before he meets her"
holds for at most 5 of 6, and the word "meets" is doing undeclared work — sight, speech, and scent
are three different onsets.

## 3. Q9 scored 8 of 8 and is still useless for the job

Who administers the worst violence: **the rival** in all four ROF scripts, **the older male
authority** in three of four FITP scripts. Perfect consistency — but it separates ROF from FITP, and
the writer already tells us the base. Inside either base it separates nothing. Keep it as a
consistency check; it identifies no arc.

## 4. Q2 is the strongest genuine identifier — inside FITP it separated all four shapes

What carries the withheld leg: **his wolf's senses** (T2) · **food she cooked** (T3) · **a prophecy
or oracle** (T4) · **nothing carries it** (T5). Four shapes, four answers, read from beats alone.
Inside ROF it is weaker — his wolf's senses for both ROF-F winners and for ROF-C.

## 5. Three questions must be thrown out or rewritten

- **Q8 (does a divine agency vouch for her) separates nothing.** Seven of eight answered "yes,
  named". The key said "no" for ROF-C, ROF-D and ROF-F and was wrong on all four ROF scripts —
  RCPI6091 has the Moon marking her at birth, RCPI6088 has Sylvie, RCPI6390 has the diadem, and
  RCPI2246 has his own wolf declaring her his mate. Retire it, or narrow it to a *named external
  deity or oracle* and re-test.
- **Q3 (when the pull begins) failed in both directions.** It splits inside ROF-F, and "before he
  meets her" was also the answer for T2, T3 and T4. It cannot be the lever.
- **Q5 and Q6 have wrong option lists.** Four of eight answered "none fit" on one or the other. The
  readings that came back and have no slot: the rival acting through a group she commands · three
  parties applying pressure in sequence (origin, long abuse, the final errand) · she reaches for her
  own fate rather than being sent, escaping, or praying · she is punished rather than sent, and
  chooses inside the punishment.

## 6. What the instrument did well

Every reader flagged what it could not verify rather than asserting it. Three examples worth keeping:
- RCPI6091's reader separated the **promotional spot's claim from the beats**: the spot asserts the
  scent pull outright, and no beat carries it. That distinction should be a permanent part of the
  method.
- RCPI6088's reader would not claim the leads made eye contact, because the beat records only his
  line and not his perception.
- RCPI2246's reader confirmed an **absence by reading all 19 beats** — no older male authority exists
  in that script — rather than inferring it.

## 7. Open, for the next step

1. **Read the other four ROF-F winners on Q3, Q5, Q6, Q7, Q10** before any D-vs-F comparison. If the
   split holds, ROF-F is two shapes or one shape defined by something not yet named.
2. **Correct the ROF-F line in `relationships.md`** — "always beginning before Damon meets her" is
   not true of RCPI6088.
3. Retire Q8; rewrite Q3, Q5, Q6; keep Q1, Q2, Q9 (Q9 as a base check only).
4. Only then run the remaining 46 winners.
