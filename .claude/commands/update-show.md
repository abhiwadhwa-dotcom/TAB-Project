# /update-show — teach a show's tools from its new results

Triggered when the user types `/update-show <short name>`, or asks to update a show's tools with new promo results.

The show's folder is `shows/<short name>/`, built with `/build-show`. Run `pipeline/beat_evaluator/UPDATE.md`, Steps U0 to U8. Read it in full first, with `pipeline/beat_evaluator/LESSONS.md` and `pipeline/beat_evaluator/FILES.md`.

**The principle.** The new scripts are read exactly as a new show's are, and the show's learning is re-run over old and new openings together. The show's evidence rules decide every change, additions and subtractions alike; a fresh verifier confirms every subtraction from the scripts and that the files agree with themselves, and undoes any subtraction it cannot confirm.

**Where to stop.** Run every step without asking, using the helper split in `UPDATE.md`. Stop and ask the person running it only:
1. when the sheet is missing, or nothing new counts (Step U0);
2. before launching helpers, when more than 15 new promos count.

**On the website (a cloud session).** The sheet comes from the Google Drive folder the person gives. A website session saves only to the branch it was given; tell the person its name at the first message, commit and push at the end of every step, and at the end tell them to press *Create PR*.

**How to report.** In plain story language: what the new results taught, what they added, what they took out and why, and which files to upload again to each Claude.ai Project. Record the update in the show's `decisions.md` and in `data/CHANGELOG.md`.
