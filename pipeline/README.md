# The company pipeline — building a show's tools

Two tools per show, each built by its own process from the same show folder (`shows/<short>/`). `/build-show <short>` runs both, stopping only where a person decides. `/update-show <short>` teaches both a show's new promo results (`beat_evaluator/UPDATE.md`).

| Tool | What it does | Process |
|---|---|---|
| **Beat Evaluator** | Judges a writer's opening against the show's base and shapes, gives fixes from the winners' paths, and writes the opening with the writer | `beat_evaluator/PROCESS.md` — with `LESSONS.md`, `FILES.md`, `briefs/`, `templates/`, `tools/` |
| **Ideas tool** | Offers new premises through named doors, checked against everything already tried, and turns one into a beat plan for the Beat Evaluator | `ideas_tool/PROCESS.md` — built after the Beat Evaluator, from its files |

Shared by both:
- `briefs/story_bible_part.md`, `briefs/story_bible_join.md`, `tools/check_bible_quotes.py` — the story bible.
- `library/README.md` — every finished show's bases, shapes and confirmed rules, for the next show to borrow from.

`briefs/truth_check.md` is kept as a record; the "true to the show" check is not part of either process.
