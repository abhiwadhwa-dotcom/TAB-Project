# Building a show's tools — a guide for the team

This project builds two writing tools for any of our shows, from that show's own episodes and its promo results:

- **The Writing Test.** A writer gives it an opening, as a beat plan or as a script, and it judges whether the opening hands the listener to the base leaning forward. It gives fixes drawn from this show's winning promos, and it can write the opening with the writer.
- **The Ideas tool.** It offers new premises for openings, checked against everything already tried on the show, and turns a chosen premise into a beat plan.

Both tools are finished as Claude.ai Projects that writers simply open. Building them happens here, in Claude Code, with one command. The Alpha's Bride, Bride of a Dragon and Lunar Curse have all been built this way. Every new show borrows from what those shows learned, and adds to it.

## What you need, once

1. **Claude Code** in VS Code: install the Claude Code extension and sign in with your work Claude account.
2. **Connectors**, switched on in your Claude settings:
   - **Google Drive**, to fetch each promo's script from its link;
   - **Google Sheets**;
   - **Meta Ads**, which the Ideas tool uses to read competitor ad titles.
3. **Access to the project on GitHub.** Ask Abhi to add you.
4. **Your own copy of the project.** In VS Code, open the command bar and choose *Git: Clone*. Paste `https://github.com/abhiwadhwa-dotcom/TAB-Project.git`. Save it in a folder that is **not** synced by iCloud, OneDrive or Dropbox: syncing services overwrite files without warning. Your home folder is fine.

## What you gather for your show

| What | Notes |
|---|---|
| **The base script**, with its code | The cracked promo whose base the show's promos run on. Save as a `.txt` file. |
| **The show's first 100 chapters** | One `.txt` file. |
| **The ad sheet, exported as CSV** | Every tested promo: code, script link, spend, cost per install, and which PS ran. Export the file; don't paste a link, because long sheets come through cut short. |
| **The landing episode, for each base** | The episode a listener lands on after downloading. |

The results lines are fixed for every show:
- **a win** is CPI under $5 at $100+ spend;
- **a loss** is over $6 at $50+;
- **$5–6 at $100+** is a near-miss.

## Building it

1. **Get the latest.** Open the project folder in VS Code, open Claude Code and say: *"Get the latest from GitHub, and start a branch for my show, `<short name>`."* The short name is a lowercase folder name, such as `lunar`.
2. **Put your files in place.** Make the folder `shows/<short name>/inputs/` and put the base, the chapters and the CSV inside it. This folder is never uploaded anywhere: the episodes and scripts stay on your computer.
3. **Run `/build-show <short name>`.** It works through every step on its own and stops four times to ask you:
   - **what is missing** from your files;
   - **contradictions in the story** that would change what a writer writes, such as one character with two names, or two chapters disagreeing on a fact;
   - **which openings borrowed from other shows to keep**;
   - **the final pack**, before you load it.

   Answer from what you know of the show. These are the calls only someone who knows it can make.
4. **Stopping is fine.** A build is long and runs across several sessions. Run `/build-show <short name>` again and it picks up from the first unfinished step, telling you which step that is.

## Loading the finished tools

Make two Claude.ai Projects for the show.

- **Writing Test.**
  - Paste `shows/<short>/knowledge/12_system_prompt.md` as the instructions.
  - Upload the other numbered files in `knowledge/`, as `pipeline/beat_evaluator/FILES.md` lists them.
- **Ideas.**
  - Paste `shows/<short>/ideas/tool/system_prompt.md` as the instructions.
  - Upload the ten files listed in `shows/<short>/ideas/tool/README.md`.

Then share both Projects with the writers on the show.

## Sending your show back

When the pack is final, say to Claude Code: *"Commit my show and push my branch to GitHub."* Then tell Abhi. Once it is accepted, your show's openings and confirmed rules join the shared library, and the next show borrows from them.

## Working alongside others

- **One person builds a show.** Your work goes in your own `shows/<short name>/` folder. The build also adds your show to the shared library (`pipeline/library/README.md`) and the project log (`data/CHANGELOG.md`); that part is expected.
- **The build process is shared by every show.** If a step seems wrong for your show, tell Abhi rather than changing the files in `pipeline/`.
- **Questions:** Abhi.
