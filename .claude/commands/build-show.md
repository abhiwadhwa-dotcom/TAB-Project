# /build-show — build a show's Beat Evaluator and ideas tool

Triggered when the user types `/build-show <short name>` (for example `/build-show lunar`), or asks to build the tools for a new show.

The show's folder is `shows/<short name>/`. Run the process in `pipeline/beat_evaluator/PROCESS.md`, Steps 0 to 12, then `pipeline/ideas_tool/PROCESS.md`. Read both in full first, with `pipeline/beat_evaluator/LESSONS.md` and `pipeline/beat_evaluator/FILES.md`.

**Where to stop.** Run every step without asking, using the fixed helper split in `PROCESS.md`. Stop and ask the show's owner only at the four checkpoints:
1. the intake is complete — after Step 0, one message listing exactly what is missing;
2. the story bible — after Step 2, only the contradictions that would change what a writer writes;
3. the borrowed shapes, kept and dropped — after Step 6;
4. the final pack, before it is loaded — after Step 11.

A show that falls outside the helper split (for example, many more promos than the split assumes) is raised before launching those helpers.

**Where it picks up.** Each step writes its outputs into the show's folder. When the command is run again for a show already started, check which step's outputs exist and continue from the first step whose outputs are missing; say which step that is before starting.

**On the website (a cloud session).** The show's files come from the Google Drive folder the person gives (`PROCESS.md` Step 0); record its link in `show.json` as `inputs_folder`. A website session saves only to the branch it was given (named like `claude/<words>`); record that branch name in `show.json` as `branch` and tell the person it at the first stop. Commit and push at the end of every step, so a new session started on that branch picks up where the last one stopped, downloading the inputs again from `inputs_folder`. At the end, push the branch and tell the person to press *Create PR* and let Abhi know.

**How to report.** At each checkpoint and at the end, in plain story language: where the build stands, what the person is asked to decide, and nothing else. Record each finished step in `data/CHANGELOG.md` at the end of the session, and each checkpoint's decision in the show's own `<show>/decisions.md`.
