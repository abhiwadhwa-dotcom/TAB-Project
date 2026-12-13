# Rule audit — brief

You are checking promo openings against a fixed list of rules, so that we can see which rules separate
openings that won from openings that lost. You are not told which openings won.

## Files

- The rules: `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/rule_test/rules.md` — 62 rules, each with
  an ID. They were written for the show *Bride of a Dragon* (heroine Isobel, her uncle Gareth, the Dragon
  King Damon), and some of your openings are from another show. Test what each rule does to the listener,
  not its names or objects: for another show, a rule about the pendant applies to that show's equivalent
  keepsake; a rule about Gareth applies to whoever holds that place over the heroine; a rule about the
  Dragon King applies to the man she is bound to.
- Your openings: named in your instructions.

## For each opening

**1. Where needed, build its beat table.** Your instructions say whether to. If so: the opening only —
from the first line of the story body (after any PS blocks) to the last line before the show's base
begins — one row per story event, in three columns: what happens, the heroine's underlying emotion, the
listener's state. The base begins where the script starts following the show's own opening scenes; your
instructions name a file describing them.

**2. Mark every rule.** For each of the 62 rule IDs, one of:
- **does** — the opening does what the rule describes. Give the beat number and a short quote.
- **does not** — the rule's situation arises in the opening, and the opening does the opposite.
- **n/a** — the rule's situation never arises in this opening.

For a rule that describes a fault, *does* means the opening commits that fault.

## Output

One JSON list, one object per opening, at the path you are given:

```json
{"code": "...", "beats": [{"n": 1, "what_happens": "...", "underlying_emotion": "...", "listener_state": "..."}],
 "marks": {"S1": {"mark": "does", "beat": 7, "quote": "..."}, "F01": {"mark": "n/a"}}}
```

Leave `beats` empty where your instructions say not to build it. All 62 IDs appear in `marks` for every
opening. Check every quote against the opening's text word for word before writing.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the
openings you did not reach, and stop.
