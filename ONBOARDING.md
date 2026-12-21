# Building a show's tools — a guide for the team

This project builds two writing tools for any of our shows, from that show's own episodes and its promo results:

- **The Writing Test.** A writer gives it an opening, as a beat plan or as a script, and it judges whether the opening hands the listener to the base leaning forward. It gives fixes drawn from this show's winning promos, and it can write the opening with the writer.
- **The Ideas tool.** It offers new premises for openings, checked against everything already tried on the show, and turns a chosen premise into a beat plan.

Both tools are finished as Claude.ai Projects that writers simply open. They are built with one command, run from your browser. The Alpha's Bride, Bride of a Dragon and Lunar Curse have all been built this way. Every new show borrows from what those shows learned, and adds to it.

## What you need, once

1. **A Claude account with Claude Code.** Our Team plan includes it.
2. **Connectors.** At *claude.ai → Settings → Connectors*, switch on:
   - **GitHub**;
   - **Google Drive**;
   - **Google Sheets**;
   - **Meta Ads**.
3. **Access to the project on GitHub.** Ask Abhi to add you.

## What you gather — one Google Drive folder

Put three files in one Drive folder.

| File | Notes |
|---|---|
| **The base script** | The cracked promo whose base the show's promos run on. A Google Doc, a Word file or a `.txt` file. |
| **The show's first 100 chapters** | One Google Doc, Word file or `.txt` file. |
| **The ad sheet, as a CSV file** | Every tested promo: code, script link, spend, cost per install, and which PS ran. On the show's tab, choose *File → Download → Comma-separated values*, then upload that file into the folder. A link to the sheet is not enough, because long sheets come through cut short. |

Also know **the landing episode for each base**: the episode a listener lands on after downloading.

The results lines are fixed for every show:
- **a win** is CPI under $5 at $100+ spend;
- **a loss** is over $6 at $50+;
- **$5–6 at $100+** is a near-miss.

## Building it

1. **Open [claude.ai/code](https://claude.ai/code)** and start a session on the **TAB-Project** repository.
2. **Ask for the build in one message**, with your show's short name (a lowercase name such as `tower`), the folder link and the landing episode. Choose **Opus** as the model. For example:

   `Build the show tools for tower, following .claude/commands/build-show.md. Files are in this Google Drive folder: <link> — listeners land on episode 6.`

3. **Answer at the four stops.** The build works through every step on its own and stops four times to ask you:
   - **what is missing** from your files;
   - **contradictions in the story** that would change what a writer writes, such as one character with two names, or two chapters disagreeing on a fact;
   - **which openings borrowed from other shows to keep**;
   - **the final pack**, before you load it.

   Answer from what you know of the show. These are the calls only someone who knows it can make.
4. **Leave and come back.** A build is long and uses a lot of your Claude allowance; if you reach your limit, carry on in the same session once your allowance resets. You can close the tab: it keeps running, and you return to it from your session list. At the first stop the build tells you the name of the branch it saves to, which starts with `claude/`; note it. If a session ends, start a new one on that branch and ask again to build the show tools for your show. It picks up from the first unfinished step and tells you which step that is.

## Loading the finished tools

The finished files are on your show's branch on GitHub. Open the TAB-Project page on GitHub, switch to your branch, and choose *Code → Download ZIP*. Inside, your files are in `shows/<short name>/`.

Make two Claude.ai Projects for the show.

- **Writing Test.**
  - Paste `knowledge/12_system_prompt.md` as the instructions.
  - Upload the other numbered files in `knowledge/`, as `pipeline/beat_evaluator/FILES.md` lists them.
- **Ideas.**
  - Paste `ideas/tool/system_prompt.md` as the instructions.
  - Upload the ten files listed in `ideas/tool/README.md`.

Then share both Projects with the writers on the show.

## Sending your show back

When the build finishes, press **Create PR** in the session and tell Abhi. Once he accepts it, your show's openings and confirmed rules join the shared library, and the next show borrows from them.

The episodes and scripts you gave are used during the build and are never added to GitHub.

## Updating your show when new promos have run

When your show has tested more promos, its tools can learn from them.

1. **Put the ad sheet, as it stands now, in a Drive folder,** as a CSV file: the whole tab, old promos and new. Add the base script and the chapters the show was built from.
2. **Start a session on TAB-Project at claude.ai/code** and ask, for example:

   `Update the show tools for tower with its new results, following .claude/commands/update-show.md. The ad sheet is in this Google Drive folder: <link>.`

3. **It reads the new scripts the way a new show's are read,** then re-learns the show from its old and new openings together.
4. **It adds what the new results teach, and takes out what they disprove.** For example, a new winner may make a move the tools called a fault, so that move stops being one.
5. **A separate checker goes over every change at the end.** It confirms each change from the scripts and makes sure the tools' files still agree with each other. Anything it cannot confirm is put back as it was.
6. **At the end it tells you what changed and which files to upload again** to your two Claude.ai Projects. Then press **Create PR**, as with a build.

## Working alongside others

- **One person builds a show.** Your work goes in your own `shows/<short name>/` folder. The build also adds your show to the shared library (`pipeline/library/README.md`) and the project log (`data/CHANGELOG.md`); that part is expected.
- **The build process is shared by every show.** If a step seems wrong for your show, tell Abhi rather than changing the files in `pipeline/`.
- **Questions:** Abhi.
