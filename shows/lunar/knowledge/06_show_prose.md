# How Lunar Curse sounds

**What this file is.** The habits of the show's own prose, measured on its episodes, so an opening
written for it sounds like the episodes a listener hears next. Every figure is per 1,000 words and is
given as the median and the range across episodes, measured with the same scan used for TAB
(`beat_evaluator/tools/prose_scan.py`).

**What was measured.** Episodes 6–21 (the window a listener lands in), episodes 1–10, the base, and the
openings of the eleven promos that drew cheap downloads. On five of the six habits the openings'
median sits inside the episodes' range; on one, questions, it sits below it: they ask far fewer
questions than the episodes do.

---

## Who tells it

Merida tells the story in the first person, past tense — *"I never imagined an Alpha would choose me."*
(base, scene 1). Darian tells his own sections in the first person too, from episode 2 (headed *Told from Darian's
perspective*); from episode 3 they are headed *DARIAN'S POINT OF VIEW* — *"The Cooper Estate wasn't much to look at."* (ep 3). From episode 8 some
scenes are told in the third person — a servant's (ep 8), Wendy's (ep 9, 11), and from episode 15 some of
Merida's own.
The base crosses to Darian in five scenes (5, 16, 19, 23, 26), in the third person — *"Darian never liked the Lunar Ball."*
(scene 5); all five are told about him in the third person inside her looking-back voice — in scene 5, *"His eyes fell on me."* Ten of the eleven winning openings are told by Merida — RCPI9158 after three opening beats on her mother's side, in the third person — and six of those cut to Darian's side
in the third person, as the base does; RCPI8929 is told in the third person throughout.

## 1. People speak

Episodes 6–21 run a median of 26 lines of speech per 1,000 words (range 18 to 39); episodes 1–10, 21
(range 14 to 32). The base runs lower, at 14. The winning openings run a median of 20 (range 15 to 24) —
toward the low end of the episodes, above the base. RCPI8906's opening: 22. Orders, insults, the
rejection formula: the cruelty in this show is spoken aloud, in front of a crowd.

## 2. Merida asks — less in the openings than in the show

A median of 9 internal questions per 1,000 words in episodes 6–21 (range 5 to 12), 6 in episodes 1–10;
the base asks 16. The winning openings ask a median of 4 (range 3 to 8) — seven of the eleven below the
lowest episode. RCPI8906's opening: 4. The openings keep the questions for a few heavy places: *"Why?
Why was I cursed? Why had my inner wolf abandoned me?"* (base, scene 4, which most openings retell).

## 3. Say what the thing is

The negation pair — *"It was not X. It was Y."* — is almost absent: a median of 0 per 1,000 words in
episodes 6–21, never above 1.3. The winning openings: 0 (never above 0.5). Name the thing itself.

## 4. Short sentences carry the hits — a little more in the openings

About one sentence in six runs four words or fewer — median 16% in episodes 6–21 (range 10% to 23%),
19% in episodes 1–10, 21% in the base. The winning openings run a median of 23% (range 15% to 30%),
higher than the episodes and close to the base. RCPI8906's opening: 30%. *Weak. The whole lot of them.*
(ep 3).

## 5. No em-dashes

The episodes use none: a median of 0 per 1,000 words in episodes 6–21, never above 0; at most 2.1 in
any of episodes 1–10. The base: 0.3. The winning openings: a median of 0; three use a few (never
above 1.3). RCPI8906's opening: 0. A pause here is a full stop or a new line.

## 6. Almost no trailing off

Ellipses run a median of 0 per 1,000 words in episodes 6–21 (never above 0.7); the base, 1.9. The
winning openings run a median of 0.5, but range widely — none in RCPI8983, RCPI9205 and RCPI8942, 6 to 7.4
in RCPI8857 and RCPI8929. RCPI8906's opening: 0.5. A thought here ends rather than trails away.

---

## The scan

Run `beat_evaluator/tools/prose_scan.py` on a draft opening and compare each figure with the show's:

| Habit | Episodes 6–21, median | Episodes' range | Base | Winning openings, median (range) | RCPI8906 opening |
|---|---|---|---|---|---|
| Lines of speech | 26.4 | 18.1–39.2 | 13.5 | 20.2 (15.1–24.1) | 21.7 |
| Internal questions | 9.1 | 5.3–11.6 | 16.3 | 4.3 (2.8–7.5) | 4.4 |
| Negation pairs | 0.0 | 0.0–1.3 | 0.3 | 0.0 (0.0–0.5) | 0.5 |
| Sentences of four words or fewer | 16% | 10%–23% | 21% | 23% (15%–30%) | 30% |
| Em-dashes | 0.0 | 0.0–0.0 | 0.3 | 0.0 (0.0–1.3) | 0.0 |
| Ellipses | 0.0 | 0.0–0.7 | 1.9 | 0.5 (0.0–7.4) | 0.5 |

A draft is in the show's sound when it sits inside the range of the winning openings: those are what the
listener heard before the base took over and kept listening.
