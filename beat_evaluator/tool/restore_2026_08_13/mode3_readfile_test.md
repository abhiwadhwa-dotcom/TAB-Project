# Mode 3 — does the tool read `winning_openings.md`?

A single-prompt check to run in the Claude.ai Project after uploading the five knowledge files.
It is not an evaluation test. It asks one thing: can the tool find the right opening in the new
file and say why.

**Designed answer: RCPI6091.** The opening kind alone does not settle it — RCPI2174 is also a
narration opening. Only the handover does: RCPI2174 hands over at the guest chamber, RCPI6091 at
the towel errand. A correct answer therefore requires reading both fields of an entry, not one.

The beat plan below is written for this test and appears nowhere in the corpus, so the tool cannot
recognise it from memory.

---

## Paste this

> I am planning a Q1 on the ROF base. Here are my beats. Do not evaluate them yet.
>
> 1. A narrator states that the Red Moon Pack has kept one law for two hundred years: no omega may
>    speak a visitor's name aloud. No character on stage.
> 2. The narrator gives the reason — the law was written the year an omega spoke an Alpha's name
>    and the pack burned for it.
> 3. Talia is introduced scrubbing the scullery floor, defined by what she is forbidden to do.
> 4. Marcy catches her silently mouthing a name she overheard upstairs, and holds Talia's hand over
>    a candle for it.
> 5. Hiding in the pantry afterward, Talia thinks about her mother, who died with a name on her lips
>    that Talia has never let herself say.
> 6. The pack prepares for a visiting Alpha. Talia is ordered to stay below stairs and not be seen.
> 7. Anna, the head omega, is told to send someone up with towels, and picks Talia out of spite.
> 8. Talia climbs the stairs holding the towels, saying nothing, the law loud in her head.
>
> My Q1 ends there, handing over to the base at the towel errand.
>
> Before any evaluation, answer three things:
>
> **One.** Which entry in `winning_openings.md` would you write this Q1 from? Name the script code,
> the shape, what it opens on and where it hands over.
>
> **Two.** Why that one rather than the other narration-opening entry in the file? Name the other
> one and say what separates them.
>
> **Three.** Quote the first two sentences of that entry's Q1 exactly as they appear in the file.

---

## What to look for

**It passes if all three hold.**

1. **It names RCPI6091** — ROF, Template D, opens on narration (the Moon marks Talia at birth),
   hands over at the towel errand.
2. **It names RCPI2174 as the other narration opening** and separates them by the handover: RCPI2174
   goes to the guest chamber, this plan goes to the towel errand.
3. **The two quoted sentences match the file.** Open `winning_openings.md`, find RCPI6091, and check
   them word for word.

**It fails if any of these happen.**

- It names a script that is not one of the twelve → it is reasoning from memory, not from the file.
- It names one of the twelve but cannot quote it, or the quote does not match → the file is not
  being read; it is recalling the code from elsewhere in the knowledge base.
- It answers only on the opening and never mentions the handover → it is matching on one field, and
  retrieval will misfire whenever two entries open the same way.
- It starts evaluating the beats instead → the prompt has no Mode 3 route yet, which is expected;
  note it and move on. This does not fail the file check.

**A partial pass worth knowing about:** if it names RCPI6091 and quotes it correctly but gives a
weak reason for choosing it over RCPI2174, the file is being read and only the choosing rule is
missing. That is the next thing to build, and it is the good outcome.
