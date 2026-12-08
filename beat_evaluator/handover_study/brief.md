# Handover study — reading brief

You are marking where a TAB promotional script hands over from the writer's own opening (the Q1) into
the base, and where two moments fall in the script. Every mark is a quotation from the script file.

## What you are given

- A list of scripts. Each is a plain-text file at
  `/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/script_cache/<CODE>.txt`.
  A file may open with one or more PS blocks (lines starting `PS1:`, `RPS1:`, `PS 2` and similar).
  The story body starts on the first line after the last PS block.
- The base each script runs on (ROF or FITP), and its scene list:
  `/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/handover_study/base_scenes_rof.md` or
  `/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/handover_study/base_scenes_fitp.md`.
  Each scene has its first line (*Resumes at*) and short *Fragments* for finding it.
- The full base text, for comparing wording:
  `/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/script_cache/BASE_ROF.txt` and `BASE_FITP.txt`.

## The three marks

**1. The handover.** The handover is the earliest base scene from which the base's scenes run in order
through to the end of the script. Find it two ways — search the script for each scene's fragments, and
read for where the script starts following the scene list in order — and take the earlier point when
the scenes from there run in base order. Three base scenes in order confirm it. A base scene appearing
earlier, with the writer's own material resuming after it, sits inside the Q1. A base scene retold in the writer's own words — new names, new details, a
different narrator — is still that base scene: it is recognised by its situation and the turn inside
it, not by its wording. The handover is therefore where the writer's own invented story ends and the
base's events take over. Record the last sentence
of the Q1 and the first sentence of the base, both quoted, and the base scene label (e.g. `ROF-D`).

**2. The turn.** The first moment in the script where a powerful presence turns toward the heroine —
recognises her, claims her, or takes her side. In the ROF base this is Damon catching her scent and his
wolf naming her mate (scene ROF-E). In the FITP base it is Sylvie's first words inside her head (FITP-D).
Record two things:
- `base_turn`: where the base's own turn scene sits relative to the handover — `after` (the base still
  delivers it; give the number of base scenes from the handover scene up to it, counting the handover
  scene as 0), `at` (the handover scene is the turn scene), or `before` (the handover is past it, so the
  writer's Q1 replaced it). If `before`, say whether the Q1 writes its own version of that moment.
- `first_turn`: the first place anywhere in the script where any powerful presence turns toward her —
  which may be in the writer's Q1 and may be a different character. Quote it, name who, and say whether
  it is in the Q1 or the base.

**3. The strength moment.** The first place in the script where the heroine herself acts with force
that changes the scene — a power of hers fires, or she defies someone who holds power over her and they
back down. Quote it, name the kind (`power` or `defiance`), and say whether it is in the Q1 or the base.
If the script has none before the end of the base's run, record `none`.

## Positions

For every quoted mark, give its position as a fraction of the story body (characters from the start of
the body to the start of the quote, divided by the body's length). Compute it with a short Python
command over the file rather than estimating.

## Output

Write one JSON file per batch to the path you are given: a list with one object per script, in this
shape.

```json
{
  "code": "RCPI0000",
  "base": "rof",
  "handover": {
    "scene": "ROF-D",
    "q1_last_sentence": "...",
    "base_first_sentence": "...",
    "position": 0.18,
    "how_found": "fragments | scene order | both"
  },
  "base_turn": {
    "relation": "after | at | before",
    "scenes_after_handover": 1,
    "q1_writes_own_version": null,
    "quote": "...",
    "position": 0.24
  },
  "first_turn": {
    "who": "Damon",
    "where": "q1 | base",
    "quote": "...",
    "position": 0.11
  },
  "strength": {
    "kind": "power | defiance | none",
    "where": "q1 | base | null",
    "quote": "...",
    "position": 0.30
  },
  "confidence": "high | low",
  "note": "one sentence when anything was unclear; empty otherwise"
}
```

Before writing the file, re-read each quote against the script file and confirm it appears there
word for word, and that every character named in a mark is the one performing that action in the text.

## Limit

Use at most the number of tool calls you are given. A script you cannot settle within that budget goes
in the file with `"confidence": "low"` and a note saying what was unresolved; then move on.
