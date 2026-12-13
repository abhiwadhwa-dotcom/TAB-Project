# True-to-the-show check — brief

A promo for a serialized audio show runs a PS (the ad text), then the writer's own opening, then the
show's base. A listener who downloads lands on a set episode and hears the episodes after it. You are
checking openings against the show: does each one lead the listener to expect something the show gives
them in the episodes they hear first?

## What you are given (paths in your instructions)

- The show's story bible. Read in full: the cast, the world's rules, the secrets timeline, and the payoff
  map with its listening windows — the episode a listener lands on for each base, and what the window
  answers, advances and holds back.
- A folder of openings, each a labelled text file: the base it runs on, which PS ran, and the text up to
  the handover into the base. Some are a PS alone.

## For each opening

**1. The promises.** Every reason to keep listening that the PS that ran and the opening give — what the
listener is led to expect, wonder about or wait for. Quote each. A promise is distinct from a **fact**:
backstory or circumstance stated in passing (where she was held, how long, who did what).

**2. Each promise against the show,** in the listening window for the opening's base:
- **Given** — the window gives or advances it. Cite the episode.
- **Held back** — the show keeps it past the window, or never gives it. Cite where it first comes, or
  "never in 100".
- **Contradicted** — the show tells it otherwise. Cite the episode.
- **Invented and harmless** — a circumstance the show does not contain, carrying no promise.

Facts the show tells otherwise, and held-back things named once in passing — not in the PS, not what the
opening builds toward or hands over on — are **corrections**, listed separately. They do not decide the
reading.

**3. The reading.** *True to the show: yes* — every promise it makes, the window gives. Or *True to the
show: no* — the promise that decides it, quoted, and where the show holds it back or contradicts it.

## Output

A markdown file at the path you are given: one section per opening label, with parts 1–3. Then a final
table: label, reading (yes / no), the deciding promise for each *no*.

Before writing, check every quote against its opening file word for word.

## Limit

Use at most the number of tool calls you are given. If you reach it, write what you have, mark the
openings you did not reach, and stop.
