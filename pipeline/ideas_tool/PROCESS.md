# Building a show's ideas tool — the process

**What it is.** A Claude.ai Project, separate from the show's Beat Evaluator, that offers writers premises for new promo openings and turns a chosen premise into a beat plan the Beat Evaluator can judge. A premise is a situation and a way of telling it.

**Why it is separate.** A tool whose knowledge is winning openings invents from winning openings: asked for something new, it returns the winners rearranged. The ideas tool holds no winning beat tables and no example paths. Its new material comes from several *doors*, each named on every idea, and every idea is checked against a map of everything the show has already run.

**Who reads this.** Anyone building the ideas tool for a new show. Every file named below lives in `pipeline/ideas_tool/`; every path in the show's own folder is written `<show>/` — for example `shows/boad/`.

---

## Before starting — what the show must already have

| Needed | Where it sits | Built by |
|---|---|---|
| The show's knowledge pack: base anchors, world rules, characters, relationships, what the first episodes give and hold back, opening shapes | `<show>/knowledge/01–05`, `09` | the show's Beat Evaluator build |
| A story bible of the show's chapters, quotes verified | `<show>/story_bible/story_bible.md` | `pipeline/briefs/story_bible_*.md` |
| The scripts of every promo the show has run, as text | `<show>/inputs/<CODE>.txt` | export from Drive |
| The ad sheet: name, spend, cost per download, script link | `<show>/inputs/<sheet>.json` | export from the numbers sheet |
| The openings already described in depth, if any | `<show>/knowledge/07_winning_openings.md` | the show's Beat Evaluator build |

Where the show is new and its pack borrows from other shows, the borrowed shapes and the source show's unborrowed arcs come with it (`<show>/borrowing/`).

---

## Step 1 — The map of what has been tried

Every promo the show has run, as one line — the situation and the way it is told — then a full entry for each.

1. **List the promos.** From the ad sheet, every code. Split them three ways: already described in depth (in `07`); script saved, to be read; no script saved, kept by ad name only and marked unread.
2. **Read the saved scripts with helpers.** Brief: `briefs/map_read.md`. Four helpers at once, about twelve scripts each, 25 tool calls each, each writing to its own file in `<show>/ideas/map_reads/`. Helpers see no results — no spend, no cost per download — so the entries describe openings, not outcomes.
3. **Write one line by hand for each opening already described in `07`,** into `<show>/ideas/known_lines.json` (`{"CODE": "one line"}`).
4. **Build the map:** `python3 pipeline/ideas_tool/tools/build_map.py <show> inputs/<sheet>.json "<Show title>"`. Cost per download and spend are added here, after the reading. Output: `<show>/ideas/tried_map.md`.
5. **Check the helpers' quotes:** `python3 pipeline/ideas_tool/tools/check_quotes.py <show>/ideas/map_reads/group_*.md --scripts <show>/inputs`. Every quote is matched against its own script. Open each miss in the script and fix it by hand; misses from line breaks and links are not errors.
6. **Read the map for what the show keeps returning to** — the topsheets' *Adapted from* lines show how many promos rework earlier ones. Report it in one sentence to the person who owns the show.

## Step 2 — Raw ideas from the doors

| Door | Draws on | Task text |
|---|---|---|
| SHOW | the story bible and chapters | `briefs/door_tasks.md` § SHOW |
| TELL | the map's ways of telling, paired with situations they have not carried | § TELL |
| ARC | arcs from a source show that were not borrowed, turned the way this show runs | § ARC |
| NEAR | promos that nearly worked (cost per download between the win line and the loss line), read in full | § NEAR |
| COMP | competitors' ads in the genre, from Meta's public Ad Library | § COMP |

1. **Agree the helper setup with the person who owns the show** before launching (standing rule): one helper per door, all at once, capped tool calls, each writing to `<show>/ideas/sources/<door>.md`.
2. **Every helper follows `briefs/ideas_source.md`** plus its door's task text, filled in for the show. Each idea comes back as a situation and a telling, with its door, its handover, what it sells read against `05`, and the nearest promo on the map. A helper drops its own repeats and says which.
3. **Check:** quotes taken from the show and the promos against their texts (`check_quotes.py` with the chapters, bible, base, knowledge and scripts as the corpus); misses in ARC and TELL ideas are usually the source show's text or proposed wording, and are labelled so.
4. **Merge** into `<show>/ideas/raw_ideas.md`: an index by territory, ideas found by two or more doors written on one line as one idea, and the helpers' flags gathered at the end — invented details, people the base introduces later, anything that spends what the base reveals, anything resting on what the show holds back, possible repeats of unread promos.

An idea found independently through two or more doors is a small sign the idea is natural to the show; say which ones in the report.

## Step 3 — The tool's files and instructions

1. **Copy the templates into `<show>/ideas/tool/`:** `templates/system_prompt.md`, `templates/doors_method.md`, `templates/README.md`. Fill every `{…}` placeholder from the show's own files: its title, its protagonist, its world's people and places in the SHOW door, its first-episode answers in the ARC door.
2. **Build the five generated files:** `python3 pipeline/ideas_tool/tools/build.py <show> "<Show title>" "<Protagonist>" "<Source show>"`. They are `I01_doors.md` (door methods plus each door's reference lists), `I02_idea_bank.md` (the index plus every idea in full), `I03_shape_feelings.md` (each shape's status, paragraph, and the listener's and protagonist's feeling at each stage — no example paths, no illustrative paths, no checklists, no faults), `I04_tried_map.md`, `I05_story_bible.md`.
3. **The Project holds ten files:** I01–I05, and `01`–`05` from the show's knowledge folder. Instructions: `system_prompt.md`, pasted.

The instructions carry routes, never story content: what to read, in what order, and the shape of the output. The output format describes fields only.

## Step 4 — The test

1. **One helper runs the tool blind** — the instructions and the ten files only — on *"Give me some fresh ideas for a new opening"*, writing its reply and an *Unclear points* section to `<show>/ideas/test/`.
2. **Check every new premise against the map yourself:** new, or a winner in disguise — same situation, or same turn device.
3. **Choose the most distinct new premise** and have the same helper turn it into a beat plan.
4. **A second helper runs the show's Beat Evaluator blind** on that beat plan, as a beat-plan submission with no PS.
5. **Read both tools' unclear points;** fix the instructions where a field was missing or a route was unclear, and record the run.

## Keeping it current

- **New promos** go on the map: add their codes to the sheet export and their scripts to `inputs/`, read the new ones (`briefs/map_read.md`), re-run `build_map.py`.
- **Any source changes** — the bible, the shapes, the bank, the doors — re-run `build.py` and re-upload the changed files.
- **Results by door.** When a promo built from an idea runs, note its idea code on the map. Counting cheap downloads by door shows which doors to draw on.

---

## Worked example

*Bride of a Dragon* (`shows/boad/ideas/`), built 2026-12-13: 72 promos on the map (13 from `07`, 48 read by four helpers, 11 by ad name); 53 raw ideas from five doors, 45 distinct; the test's chosen premise passed the Beat Evaluator blind and matched none of the show's five shapes. The shared scripts rebuild its files line for line.

## What went wrong once, and the fix now built in

- **A helper misquoted a line** while summarising a scene (one in 802). *Fix:* every quote is checked against its source by script, after every helper run.
- **A first quote check reported a fifth of quotes missing** — the checker read the text between two quotes as a quote. *Fix:* `check_quotes.py` pairs quotes line by line; run it on a file with a known answer before trusting a count.
- **Banked ideas can fail a check the helper did not run** — naming a person the base introduces later, or spending a line the base uses. *Fix:* the tool's instructions ask for a *From the bank* line naming any change made to a banked idea and why.
- **Hand-written lines kept only in a temporary script were lost** when the scratch folder was cleared. *Fix:* they live in `<show>/ideas/known_lines.json`, saved with the show.
- **The first beat plan ran into the merge scene** — the protagonist was shoved through the doors the base then opens. *Fix:* the instructions end the handover beat at the threshold the merge scene's first line opens on.
- **The competitor door is thin** — the public library returns headlines, newest first, with no spend; long-running story ads did not surface. *Fix:* the door is labelled least certain on every idea; impressions from a paid spy tool, where a team has it, replace the copy count.
- **The ARC door's helper read arc summaries, not whole arc files,** to stay within its cap. Acceptable for raw ideas; a door that will be judged on its ideas gets a higher cap or two helpers.
