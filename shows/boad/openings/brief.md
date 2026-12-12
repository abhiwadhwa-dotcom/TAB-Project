# Opening read — brief

*Bride of a Dragon* promos run a PS (the ad text), then the writer's own opening, then the show's base,
which begins at the throne-room scene where her uncle Gareth tells Isobel she has been sold to the
Dragon King ("In exchange for you."). Every promo you read brought cheap downloads. You are recording
what each one's opening does, beat by beat, so that what draws a listener in can be compared across
them.

## Files

- Your scripts: `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/inputs/<CODE>.txt`. Read each in
  full. Text exported from Google Docs may carry `\` escapes and `**` markers; ignore them.
- The base as it begins: `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/inputs/base_RCPI8818.txt`
  (read its first scene, to recognise where each script's base begins).
- The story bible: `/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/story_bible/story_bible.md` —
  read sections 4 (the world's rules), 5 (the secrets timeline) and 7 (the payoff map).

## What to produce — one JSON object per script, in a list

```json
{
  "code": "RCPI0000",
  "ps_that_ran": "the PS number you are given",
  "ps_text": "the full text of that PS, copied word for word",
  "handover": {"q1_last_sentence": "...", "base_first_sentence": "...",
               "note": "where the base begins in this script, and anything unusual about it"},
  "beats": [
    {"n": 1, "what_happens": "...", "underlying_emotion": "the character's emotion beneath the action",
     "listener_state": "what the listener feels and wants at this beat"}
  ],
  "opening_turn": {"present": true, "who": "who or what turns toward Isobel", "beat": 7,
                   "position": "beat number as a share of the opening's beats", "quote": "..."},
  "damon_in_the_opening": {"role": "absent | threat | hope | both", "quote": "..."},
  "what_is_she": {"planted": true, "how": "what the opening suggests about her nature",
                  "explained": "whether the opening gives a cause — bloodline, mother, grandmother, pendant, curse — and which",
                  "quote": "..."},
  "true_to_show": [
    {"claim": "something the promo tells the listener as true",
     "against_bible": "consistent | contradicts | ahead_of_show",
     "bible_point": "the bible's section and chapter it is checked against"}
  ]
}
```

- `beats` cover the opening only — from the first line of the story body to the last line before the
  base begins. One beat per story event, in order. Three columns, every beat.
- `opening_turn`: the first moment inside the opening where someone or something powerful turns
  toward Isobel — recognises her, claims her, takes her side, or a power of hers acts. `present: false`
  when there is none.
- `true_to_show`: every claim the PS or the opening makes about the world, Isobel's nature, her family,
  or what lies ahead. `ahead_of_show` is a claim the show does make, but later than chapter 20.

Every quote is copied word for word from the script.

## Output

Write the list to the path you are given. Before writing, check every quote and the PS text against
the script word for word, and that each character named as doing something is the one who does it.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the
unfinished scripts with `"unfinished": "what remains"`, and stop.
