<!-- Fill {SHOW}, {PROTAGONIST}, {HERO} and <show> (the show's folder, absolute path) before giving this to a helper. -->
# Opening read — brief

*{SHOW}* promos run a PS (the ad text), then the writer's own **opening**, then the show's **base** — a fixed run of scenes from the show. You are recording what each promo's opening does, beat by beat, so that openings can be compared with each other. You are told nothing about how any promo performed; describe what each one does.

## Files

- Your scripts: `<show>/inputs/<CODE>.txt`. Read each in full. Text exported from Google Docs may carry `\` escapes and `**` markers; read past them.
- The base and where it can take over: `<show>/knowledge/01_base_anchors.md` — its scene list and *Finding the handover*.
- The story bible: `<show>/story_bible/story_bible.md` — its sections on the world's rules, the secrets timeline and the payoff map.

## What to produce — one JSON object per script, in a list

```json
{
  "code": "RCPI0000",
  "ps_that_ran": "the PS number you are given",
  "ps_text": "the full text of that PS, copied word for word",
  "handover": {"q1_last_sentence": "...", "base_first_sentence": "...", "base_scene": 1,
               "note": "where the base begins in this script, and anything unusual about it"},
  "beats": [
    {"n": 1, "what_happens": "...", "underlying_emotion": "the character's emotion beneath the action",
     "listener_state": "what the listener feels and wants at this beat"}
  ],
  "opening_turn": {"present": true, "who": "who or what turns toward {PROTAGONIST}", "beat": 7,
                   "position": "beat number as a share of the opening's beats", "quote": "..."},
  "hero_in_the_opening": {"role": "absent | threat | hope | both", "quote": "..."},
  "promises": [
    {"claim": "something the PS or opening leads the listener to expect, wonder about or wait for",
     "reading": "given in the first episodes | held back | contradicted | invented and harmless",
     "bible_point": "the bible's section and chapter it is read against"}
  ]
}
```

- `beats` cover the opening only — from the first line of the story body to the last line before the base begins. One beat per distinct emotional shift, in order. Three columns, every beat.
- `opening_turn`: the first moment inside the opening where someone or something powerful turns toward {PROTAGONIST} — recognises them, claims them, takes their side, or a power of theirs acts. `present: false` when there is none.
- `hero_in_the_opening`: how {HERO} figures in the opening, if at all.
- `promises`: every claim the PS or opening makes about the world, {PROTAGONIST}'s nature, family, or what lies ahead, read against the bible. This is a record for later files, not a verdict.

Every quote is copied word for word from the script.

## Output

Write the list to the path you are given. Before writing, check every quote and the PS text against the script word for word, and that each character named as doing something is the one who does it.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the unfinished scripts with `"unfinished": "what remains"`, and stop.
