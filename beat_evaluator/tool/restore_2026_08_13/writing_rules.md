# Writing rules — how the prose keeps a listener with it

**What this file is.** Six habits measured in the winning Q1s in `winning_openings.md`, all of them
about one thing: whether someone hearing the script, once, in order, can follow who is speaking, who
that person is, and where they now are.

**What it is for.** Writing a Q1 as prose from beats the writer has agreed. It sits beside
`tab_prose.md`, which carries how the prose sounds; this file carries how it is followed.

**Why these are separate from the sound of the prose.** The show is heard. A reader sees a line break
and knows the speaker changed, meets a name and can look back for it, and can re-read a sentence that
did not land. A listener gets one pass. Every habit below is a place where prose that reads well is
lost in the ear.

Figures are measured script by script across the twenty-four winners, never on the scripts
concatenated — joining them makes the seam between two scripts look like one line following another.

---

## 1. Every voice has an owner

In the winners a bare line of speech almost never follows another bare line. Of 183 stretches of
unattributed speech, 180 are a single line and three are a pair. **Three bare lines in a row occurs in
none of the twenty-four.**

Give each exchange its owner — a tag (*"Count," Marcy said*), a name in the narration beside it, or a
line of narration between two speeches saying what just happened.

A winner runs the punishment count as its own scene: *"Twenty lashes," decreed Alpha Edward* — and
then between every counted line sits one line of narration.

> *The whip cracked.* · *The first strike hit, and the scream ripped out of me before I could stop
> it.* · *The second strike came faster, harder, stealing the air from my lungs.* · *By the third, my
> body was shaking so badly I could barely hold myself up.*

"One." and "Two." survive there because the room is rebuilt around them each time.

The one-word order is where this bites hardest. Speech of one or two words with nobody attached runs
at a median of 5% of a winner's dialogue, and the highest any winner reaches is 16%. Where a character
gives a short order, put a hand on it: who said it, or what it did.

## 2. A person or a thing arrives with what it is

Ninety-five of every hundred first mentions in the winners carry the role or the relation in the same
breath as the name:

> *Anna the Omega ringleader* · *Talia's new sister, Anna* · *his daughter, Princess Marcy* ·
> *Leader of the Dark Howlers, fiercest pack in the realm*

A listener meeting a name with nothing attached has nowhere to put that person, and by the time the
name comes back they have lost them.

Objects work the same way. A thing the scene will use enters whole — what it is, whose it is, where it
sits — before anyone picks it up or is struck with it. *A slim riding crop lay on the dressing table*
does work that *Black leather* cannot, because a fragment names a texture while the listener is still
waiting for the noun.

## 3. A scene puts the listener in the room before anyone speaks

Most winners never open a scene on a line of speech, and the highest any of them reaches is one scene
in three. The rest open on narration that says where we are and who is here, and about a third carry
the link to the scene before in the first sentence:

> *That night, The Red Moon Pack had spared no expense…* · *On the other side of that very same
> palace, there were whispers through the pack.* · *The moment Alpha Damon stepped onto Red Moon Pack
> grounds with his mated Betas, Caden and Maya…*

The bracketed scene line is a production note. The listener never hears it, so the place, the hour and
the company are established in the prose or not at all.

## 4. A scene leaves something running

A scene ends on something that happened, or on something the listener now holds and the character does
not:

> *The seam tore.* · *Then came the night of the Blood Moon.* · *Damon gave a brief nod… and walked
> away.* · *And Talia knew, whatever came next would be worse.* · *What Talia didn't know was that The
> Goddess had already heard her prayer…*

Half the winners never close a scene on the character's private thought, and the highest any of them
reaches is one scene in six. An interior question points inward and hands the next scene nothing to
pick up; a scene that ends with her going back to her work has shut its own door. Talia's questions
belong inside a scene, where they are the show's irony engine.

## 5. The very short lines are narration

About a quarter of winning sentences run four words or fewer, and only a fifth of those are someone
speaking. The rest report what just happened — *The whip cracked.* · *Marcy saw.* · *Then it was
gone.* — which is what lets a listener stay oriented while the rhythm tightens.

Long sentence to build, short sentence to land, and the short one carries the room.

## 6. Say what the thing is, not what it resembles

The sentence that compares a thing to itself — *"the kitchen went quiet in the pleased way a kitchen
goes quiet"* — appears zero times in the winners' 38,000 words.

Where a room goes quiet, say what the quiet was: who stopped talking, who looked away, who enjoyed it.
Where the character cannot name a feeling, give the sensation — what it felt like, where in the body
it sat, what it reminded her of.

---

## The scan

Before handing prose to a writer, read the draft four more times, each time for one thing:

1. The dialogue alone. Does any stretch run more than one line with no name and no action attached?
   Does a one-word order stand on its own?
2. Every name and every object at its first appearance. Does it arrive with what it is?
3. The first sentence of each scene. Is the listener in the room before anyone speaks?
4. The last line of each scene. Does something happen in it, or does it close the door?

`beat_evaluator/tools/prose_scan.py` prints all six figures for any draft beside the winners' range.

---

*This file grows. Each new draft is measured against the winners and anything it gets wrong is added
here. Working notes and the per-draft record are in `beat_evaluator/model/tab_prose_log.md`.*
