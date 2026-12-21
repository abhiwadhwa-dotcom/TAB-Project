# /update-show — teach a show's tools from its new results

Triggered when the user types `/update-show <short name>`, or asks to update a show's tools with new promo results.

The show's folder is `shows/<short name>/`, built with `/build-show`. Run `pipeline/beat_evaluator/UPDATE.md`, Steps U0 to U8. Read it in full first, with `pipeline/beat_evaluator/LESSONS.md` and `pipeline/beat_evaluator/FILES.md`.

**The principle.** New results add to the show's files; they never quietly overrule them. Every proposed change is sorted into *Fits what is there*, which is applied, or *Goes against what is there*, which is held for the owner.

**Where to stop.** Run every step without asking, using the helper split in `UPDATE.md`. Stop and ask the show's owner only:
1. when the sheet is missing, or nothing new counts (Step U0);
2. before launching helpers, when more than 15 new promos count;
3. at Step U6, for each item in *Goes against what is there*, one at a time.

**On the website (a cloud session).** The sheet comes from the Google Drive folder the person gives. A website session saves only to the branch it was given; tell the person its name at the first message, commit and push at the end of every step, and at the end tell them to press *Create PR* and let Abhi know.

**How to report.** In plain story language: what the new results taught, what was added, each held item as what the files say now against what the new winner did, and which files to upload again to each Claude.ai Project. Record each decision in the show's `decisions.md` and the update in `data/CHANGELOG.md`.
