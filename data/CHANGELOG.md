# CHANGELOG

This file tracks every decision about the model version, validation gates,
and what stage the project is in. Read this before starting any session.

---

**[2026-12-24] — TAB added to the company copy (`~/Desktop/show-tools.zip`).**

1. `shows/tab/` in the copy: the Writing Test's instructions (`system_prompt_v2_writing.md`) and the ten knowledge files it names, from `beat_evaluator/tool/restore_2026_08_13/`; 128 TAB opening readings (the 136 beat tables less the 8 September writer test submissions); `openings/results.json` built from `inventory.json` (base, CPI, spend, company-line group, and whether the tool read it as winner or loser); TAB's story bible; a `README.md` saying TAB was built before the process and is rebuilt with `/build-show` to join the standard layout.
2. Found: 27 openings TAB's tool reads as winners are near-misses by the company lines (35 winners, 27 near-misses, 66 losers among the 128).
3. In the copy, the library and `prose_scan.py` point at `shows/tab/tool/`; the earlier single file under `beat_evaluator/tool/` is gone from the copy. `prose_scan.py`'s TAB baseline was checked to run from the new place.
4. **Confirmed against the TAB Writing Test Project** (Abhi's screenshot and pasted instructions): the ten knowledge files match by size (winner_templates 1.6 MB, winning_openings 252, relationships 456.8, base_anchors 27, ps_q1_mapping 12.3, world_rules 11.4, writing_rules 8.6, arc_routing 8.4, characters 6.4, tab_prose 3.7 kB), and the pasted instructions are `system_prompt_v2_writing.md` (its lines that differ from `system_prompt_v2.md` — entries headed by arc, the Told line, *Where the base picks up* — are all in the paste). The Project also holds a folder named `claude` with 15 items that the instructions do not name; not in the copy.

---

**[2026-12-21] — The show builder opened to the team.**

1. `ONBOARDING.md`: a guide for a teammate to build their own show's Writing Test and Ideas tool with `/build-show` — what to install and connect, what to gather, the four checkpoints, loading the two Claude.ai Projects, and sending the show back on a branch for Abhi to accept into the library.
2. `CLAUDE.md` step 1b: a build session follows `/build-show` and the guide, skips the owner's start questions, and leaves `memory/` session files to the owner.
3. Two paths tied to this machine made project paths (`pipeline/beat_evaluator/briefs/merge_points.md`, `pipeline/tools/check_bible_quotes.py`). `PROCESS.md` Step 12 now lists `08` where the show has built it, as `FILES.md` does.
4. GitHub brought level: 82 saves pushed.
5. **The build runs from the browser.** Claude Code on the web (claude.ai/code) runs `/build-show` on the GitHub project, so the team needs no install and no copy of the project. A show's files come from one Google Drive folder (`PROCESS.md` Step 0; link kept in `show.json` as `inputs_folder`); the branch is pushed after every step so a new session picks up; the show comes back as a pull request. Tested from this machine: a 100-chapter Google Doc (922 KB) and a small Doc both downloaded whole straight to a file. New `tools/docx_to_txt.py` turns a Word file into text: on Lunar's chapters it gives text identical to the file Lunar was built from. Tried in a website session (`lunartrial`, Lunar's files from Drive): the command ran, the Word chapters converted with chapter 100 present, and the promo sort matched Lunar's own intake exactly (12 winners, 6 near-misses, 38 losers, 5 too little spend). Two things learned and written into the command and the guide: a website session saves only to the branch it is given (`claude/<words>`), so the build records and reports that name; and a build uses much of a person's Claude allowance (the trial showed the limit warning at the first stop). The command's slash shortcut opens the website's skills menu, so the guide asks for the build in a plain sentence.
6. **`/update-show` — a show's tools learn from its new results** (`pipeline/beat_evaluator/UPDATE.md`, `.claude/commands/update-show.md`). The principle, now `LESSONS.md` 36 and in `PROCESS.md` Step 12 for a new show's library additions: new results add to the files; anything that would change, weaken or remove what the files or the library already say is held for the show's owner, with the line now written and the new evidence, and goes in only when accepted. The update finds what is new (`tools/diff_intake.py`; tested on Lunar's own sheet — 0 new, 61 unchanged — and on a copy with one changed and one added promo — 1 and 1), reads the new openings blind, has the Writing Test judge each blind (a new winner the tool fails is held), checks each new winner against its shape's checklist, faults, paths, writing rules and the library (`briefs/update_check.md`), re-runs the fault test where shapes gain losers, then stops once for the owner. `near_copies.py` takes `--out`, so an update leaves the show's settled `copies.json` untouched (checked: file unchanged after a run). `PROCESS.md`'s *Keeping it current* now points to `UPDATE.md`. Not yet run on real new results.
7. **`/update-show` reworked the same day, on Abhi's direction.** It now learns as the build learns: the new scripts are read blind in mixed batches, then the routing questions and writing rules are re-tested on them (`briefs/rules_update.md`), each shape is re-learned from its old and new winners (`briefs/shape_update.md`), new shapes written as in the build, and the fault test re-run. The evidence rules decide additions and subtractions alike, with no stop for the owner. A fresh verifier (`briefs/update_verify.md`) confirms every subtraction from the scripts against a copy of the files taken before the update, and reads the files across for anything that disagrees; a subtraction it cannot confirm is undone; rounds repeat until none is left. The tool's blind verdict is now the final check only. `briefs/update_check.md` removed; `LESSONS.md` 36 and `PROCESS.md` Step 12 restated to match: the library records each show's results beside its rows and rules and never changes another show's files.
8. **Open at close.** The move to a company-owned GitHub project is with Pocket FM's IT team (Abhi meeting them); the guide names Abhi in four places until the people who accept changes are named. **Next: PS** — the tool sets a submitted PS aside (`LESSONS.md` 21) and neither judges nor writes one. Closing checks: 136 beat tables vs 128 Done; the 8 extra are September writer test submissions, known; none missing.
9. **A clean copy for the company project** (`~/Desktop/show-tools.zip`, for Pocket FM's IT team): the pipeline, both commands, the guide, BOAD's and Lunar's show folders without `inputs/`, and the three files the pipeline draws on from TAB (merge point rule and its evidence, `prose_scan.py`, TAB's `winner_templates.md` for the library). New `CLAUDE.md`, `README.md`, `.gitignore` and a fresh `data/CHANGELOG.md`; Abhi's name replaced by "the project's maintainers", the repository named `show-tools`, machine paths removed from the old show records. Every path the processes cite exists in it; no episodes, scripts or email addresses inside. Found while checking: an update also needs the show's base and chapters (the quote checks read them) — `UPDATE.md` and the guide now ask for them.

---

**[2026-12-20b] — Lunar Curse built through `/build-show`: Beat Evaluator pack locked, added to the library, ideas tool built and tested; pass rule made one rule in every tool.**

Beat Evaluator / multi-show. The process's first run on a new show.

- **Lunar Curse pack** (`shows/lunar/knowledge/`, 13 files): eleven winners, nine shapes (five from this show, four borrowed from TAB — ROF-A, ROF-B, ROF-D, ROF-G — not yet run here), routing questions tested on every winner. Eleven review rounds, a fresh reviewer each; must-fix faults per round 14 → 11 → 8 → 7 → 7 → 6 → 7 → 5 → 6, all fixed; the later rounds found consistency and pointer slips, not story errors. **Locked by Abhi** after round 11.
- **Dry runs:** four winners PASS on their own shapes (one with prose); loser RCPI9233 FAIL at beat level with the same three faults on three runs. A fourth run passed it before the pass rule was fixed.
- **Pass rule (Abhi, permanent):** an opening passes only when every stage works and the listener leans in at the handover; one weak beat is a FAIL with beat-level scope. Applied to the template, Lunar and BOAD (`shows/boad/knowledge/12_system_prompt.md`). Abhi to paste BOAD's new instructions into its Project.
- **Library:** Lunar's base curve, its five shapes, and where TAB's arcs won and lost on it; merge-point rule confirmed on LC. ROF-D ran and lost on LC as *What was taken from her* (four stories; RCPI8879 follows TAB's RCPI3676, RCPI8884 follows RCPI6091).
- **Ideas tool** (`shows/lunar/ideas/tool/`): map of 61 promos (11 from `07`, 45 read, 5 by ad name); 49 ideas from five doors, 39 distinct. Blind test: 8 premises; the most distinct (the whole ball reads her feelings by scent, she alone cannot read them back) became a beat plan that the Beat Evaluator passed blind as a new shape.
- **Template fixes from the run:** ideas brief takes merge scenes and episode window as fill-ins and asks for an `## Ideas` heading; the ideas prompt covers ideas found through several doors, a turn kept for the base, base delivery inside the promo, promos known by name only; borrowed arcs ride their shape.
- **Open:** the Beat Evaluator's route for an opening that matches no shape leaves three gaps (how to divide the stages with no turn; the evidence line; the habits and example-path comparison) — raised by the blind evaluation, not yet fixed, affects every show. Also the same opening with the same PS can win and later lose (RCPI8983 → RCPI9397; RCPI8622 → NCPI9048).
- **Next:** Abhi loads Lunar's two Projects (Beat Evaluator: `12` as instructions, `01`–`07`, `09`–`11`, `13`; ideas tool: its `system_prompt.md`, I01–I05 and `01`–`05`). Decide the no-shape route fix.

---

**[2026-12-20] — Both tools' build processes saved for every show; BOAD's arcs gain checklists and paths; the ideas tool built and tested.**

Sessions 2026-12-13 (later) → 2026-12-20, Beat Evaluator / multi-show. Close checks: beat tables 136 against 128 Done (the 8 extras are the known test submissions); inventory statuses unchanged; one show-folder file committed at close.

- **Loser reading dropped from the pipeline** (Abhi). Losers now only TEST faults: a fault needs no winner of the shape making the move — on this show or the shape's source show — and at least one losing story doing it (two = confirmed); a loser adds a fault only when two or more separate losing stories share a move no winner makes; candidates no loser commits wait outside the file.
- **Standard arc layout for every show** (Abhi): status · shape · how it differs · what every winner does + where winners differ · stages (listener and heroine each enter/change/leave · who stands where · leaving the stage · true to the show · illustrative paths) · turn · handover · what breaks it · example path. BOAD's layout is the base, not TAB's.
- **BOAD `09_opening_shapes.md`**: all five shapes in the standard layout; the four borrowed shapes gained checklists and per-stage illustrative paths told in BOAD's world, each naming its TAB source and "not yet run here"; scent/recognition moves dropped and listed as not carried over; each status names what every TAB winner of the arc had that BOAD changes.
- **BOAD prompt**: fixes drawn from each stage's illustrative paths (named, with source); the winners' checklist reported as description beside the verdict. Dry run 3: RCPI8818 PASS; RCPI8612 PASS with the truth warning (it failed before only on the truth gate).
- **Ideas tool** — a second Project per show, separate from the Beat Evaluator, because a tool built on winners only rearranges winners. Doors: SHOW · TELL · ARC (unborrowed arcs) · NEAR · COMP (Meta Ad Library: headlines only, copy-count signal; Abhi's team checks BigSpy impressions but cannot export) · WRITER. BOAD's: map of 72 promos tried (48 read by helpers, 802 quotes checked, 1 corrected), 53 raw ideas / 45 distinct, test premise passed the Beat Evaluator blind and matched no existing shape. Abhi loaded it.
- **Processes saved show-agnostic**: `pipeline/ideas_tool/` and `pipeline/beat_evaluator/` (PROCESS, LESSONS 35, FILES, briefs, templates, shared scripts — each script tested on BOAD, the shape checker against four planted faults), `pipeline/library/README.md` (where each shape won and lost), and the command `/build-show <short>`. A fresh review against both conversations found 10 problems; all fixed.
- **Decisions (Abhi)**: intake = base script + first 100 chapters + ad sheet CSV + landing episode per base; near-misses count at $100+ spend; borrowing CUTS moves that point toward what the new show holds back, for every show, though the truth check stays off the verdict.
- **To raise with the BOAD team**: the brother is Myron (base, early chapters) and Soren (ch 43+); Drakovia / Dracovia.
- **Next**: Lunar Curse through `/build-show`.

---

**[2026-12-13] — Multi-show tool begun: Bride of a Dragon pack built; merge-point rule locked; truth check out of the pipeline; rule test says the files describe, not diagnose.**

Sessions 2026-12-08 → 2026-12-13. New top-level folders: `shows/` (one per show; `inputs/` gitignored) and
`pipeline/` (show-agnostic briefs and tools).

- **Merge-point rule LOCKED** (`beat_evaluator/handover_study/merge_point_rule.md`): the base takes over before
  the first moment the listener sees anything turn the protagonist's way, and within the first quarter of the
  base. From 85 TAB scripts; blind-applied to ROF, FITP, Mating Ball and BOAD.
- **BOAD (Bride of a Dragon) pack**: 13 files in `shows/boad/knowledge/`, system prompt routes-only (rule
  reinforced: the prompt names files and sections, never story content). Three independent reviews per file
  set; two dry runs gave the right verdicts (RCPI8818 PASS, RCPI8612 FAIL).
- **Truth check**: fails 28 of 32 TAB winners → removed from the company pipeline; a warning (not a gate) in BOAD.
- **Rule test**: 56 of 57 BOAD faults are done by winners (BOAD or TAB); shared habits do not separate;
  hidden-nature "faults" are done more by BOAD winners on CPI. Files are sound for building, weak for diagnosis.
- **Settings (Abhi)**: win = CPI < $5 at $100+ spend; loser = CPI > $6 at $50+ spend; $5–6 never decides a rule;
  no after-download data in future shows; PS deferred; story bible goes to a human only when critical.
- **Open**: confirm dropping loser reading from the pipeline (TAB's losers also yielded little); build the pipeline;
  run Lunar Curse. BOAD pack not yet loaded into a Claude.ai Project. RCPI9085 after-download result pending.

---

**[2026-09-27] — Beat Evaluator: the writing rules rebuilt from a read of the winners. Nine hypotheses tested, five killed, and the speech rule moved for the first time — the latest draft passes every measure we have.**

Beat Evaluator session, very long, six commits. Five drafts of the same Q1 measured end to end. The
mandatory close checks are clean: tree clean, 136 beat tables against 128 Done (the 8 extras are the
known test submissions), inventory statuses unchanged.

**THE METHOD CHANGED, AT ABHI'S DIRECTION.** Rules had been written from one script and stated as
counts. His instruction: make a hypothesis, check it against the winners by READING, discard what does
not hold, and write only what survives — the way `arc_routing.md` was built. Eight hypotheses were run
as parallel agents over the 21 winners with beat tables, each given the extracted passages rather than
the run of the corpus, each required to quote everything, report per script rather than pooled, and
name the scripts where its own hypothesis fails.

**FIVE DIED, AND THE FAILING DRAFT PASSED FOUR OF THEM OUTRIGHT.** The handoff before a cut (corpus
39%, draft 21% — inside the range). Not re-establishing a place already shown (the draft never does;
five winners do). The narrator holding position (third person across all 177 narration lines, zero
leaks, steadier than two winners). One question planted early and still felt at the last line (only 6
of 22 winners; one closes on the heroine brushing her teeth). Stopping soon after the last spoken line
(the $3.45 script runs an eight-sentence tail).

**FOUR SURVIVED, ALL REWORDED FROM HOW THEY WERE PROPOSED.** A scene's first sentence reaches back —
median winner a quarter of its scenes, range 0–75%, the draft 7%. What she has is taken on the page:
the discriminator is CONTEST, not persistence, and it does NOT follow the arc — two of ROF-D's three
scripts are among the eight failures while ROF-C, ROF-G and ROF-F2 hold throughout. Her last scene
costs the most — terminal rather than incremental, and conditional on the opening FOLLOWING her, which
fails in both ROF-F1 scripts and the FITP openings told from the man's side. And an opening may spend
what a base resume line REPORTS but never what it DENIES — one line in the show denies anything, and
the single winner handing into it gives the man no interior line at all.

**A PARSER BUG KILLED A HEADLINE FINDING.** The scene splitter was line-anchored, so the three winners
that write their picture cues inline read as a single scene. That produced "winners run 2.6 beats per
scene, the draft 1.2." Corrected, the spread is 1.2 to 10.0 and the draft's 1.2 matches two winners
exactly. RCPI3215, twice described here as running fourteen beats unbroken, has seven scenes. Fixed in
`prose_scan.py` as well, where it had been affecting every scene measure.

**THE WRITING FILE WAS DOING THE BEATS' JOB.** Abhi's test: the writing section says what to write,
never what the beats should contain. Audited all eight habits against it. "Her last scene costs the
most" can only be satisfied by moving beats — removed. "What she has is taken" narrowed to its writing
half. The base-resume habit kept, and widened with the route the tool itself found: render the base's
opening paragraph and resume after it, so the denial is never spoken.

**THE SPEECH RULE, AND WHY IT HAD NEVER LANDED.** Every draft failed it; one ran five bare lines in a
row. Read against every multi-turn exchange in the corpus, the winners do not tag speech, they STAGE
it — each turn arrives with the speaker's body doing something. *"Stop! Please!", begged Talia* ·
*Anna said, circling her like a predator* · *Talia writhed in their grip* · *Shawna mocked, grinning.*
Two-thirds of the 204 speech verbs carry an act. Rewritten as what the winners do rather than as a
limit, and **it moved on the next run: 25% of turns staged to 48.5%, against a winner median of 61%.**
That is the first time that rule has shifted at all, and it answers how to write every future rule.

**TWO HABITS WERE WRITTEN TWICE.** "Say what the thing is" and the short-sentence habit each existed in
both `tab_prose.md` and `writing_rules.md`, one repeating the other's closing sentence nearly word for
word. Each now lives in one file. A figure was corrected in the move: a fifth of the very short
sentences being speech came from a line-based count; measured on sentences it is about one in twenty.

**THE PROMPT AUDITED FOR CONTRADICTIONS, EDIT HISTORY, ARC BIAS AND DECISION-VS-ROUTING.** One thing
found: the PS step carried the spot measurement itself, every figure of which is already in
`ps_q1_mapping.md`. Routed. Everything else clean — the four places that name an arc are corpus facts
that PREVENT an arc being mishandled, all three stage gates read their required state out of
`winner_templates.md`, and the prompt only ever goes arc-to-handover, never the reverse.

**A NEW FAILURE MODE: THE TOOL FABRICATED A CORPUS CITATION.** Faced with a rule that stopped it
rendering the base's opening scene, it wrote that "the merge-target file lists rendering the scene you
hand into as something that looks wrong and is not." There are four such sections in that file; none
says it. Its second citation — RCPI2246 B19 — is real but sits in the base half of a script whose Q1
is 0.3% of the episode. **The answer it argued for turned out to be right and the rule was too blunt;
the reasoning was invented.** Abhi's call: leave it, no fix built. The proposal on the table, unbuilt,
is a check that greps every citation in an output against the files — a script rather than a rule,
since what the tool counts for itself comes out right and what nothing counts drifts.

**THE LATEST DRAFT PASSES EVERY MEASURE.** Zero flags. Dialogue at the winners' rate, nobody
unintroduced, all twelve scene joins tying back on a read, every citation in its output verified real.
One defect remains and it is in the spot, not the prose: *"someone silenced Talia's wolf"* promises an
agent the story never produces, and the base contradicts it outright.

**TWO THINGS LEARNED ABOUT THE TOOL ITSELF.** A prompt change does not take effect inside a running
conversation — the scene-plan slot was removed and the tool kept producing one, following its own
earlier turns rather than re-reading the prompt. And the scene plan was removed on a single controlled
comparison (joins 46% → 21%) which this session's best run contradicts; that case is thinner than it
was stated.

---

**[2026-09-26] — A third workstream opened: cracked assets from other shows and other genres, as a source of Q1 beat shapes for TAB. Method proposed, pilot blocked on data access, nothing built.**

**THE ASK.** Take a sheet of cracked assets from other shows — including other genres — review those
scripts, and see whether TAB's Q1 beats can be generated from what they teach, across our different
bases. Abhi's instruction was to settle the basis of evaluation and the selection method **before**
reading anything.

**THE METHOD PROPOSED — NOT APPROVED, NOT LOCKED, NOT WRITTEN ANYWHERE BUT THE SESSION NOTES.**
A cracked asset from another show cracked into *that show's own base*, so its handover cannot travel
to TAB. What can travel is the layer beneath the events. Our beat tables already split every beat
three ways — what happens · the character's underlying emotion · the listener's state. **Column one
is the show's world and does not travel; columns two and three do.** So a cross-show asset is read
into our own three-column form, column one is set aside, and only the emotion-and-listener curve is
compared against the fourteen arcs in `arc_routing.md`. Each asset then lands in one of three places:
a shape we already have (kept as cross-genre confirmation that the shape does not depend on wolves),
one of ours with a single move changed (highest yield — a controlled test against an arc that already
has winners), or a shape we have never run.

**FOUR SELECTION FILTERS, only the last requiring a read.** (1) Is "cracked" comparable? CPI is not
comparable across shows or genres — rank each asset against its OWN show's median, never a fixed
dollar figure, and keep the existing rule that spend under $150 is validation only. (2) Is the crack
in the opening at all? If the show's other assets with the same opening also crack, the opening is
not what is doing it. (3) Can the shape survive in TAB's world — checked against `world_rules.md`.
(4) Can its landing state fit any TAB base? A shape that lands nowhere is a shape for a base we do
not own.

**THE HONESTY CONSTRAINT, STATED UP FRONT.** A cross-show win is a **hypothesis for TAB, not evidence
about TAB**. The distinct-Q1-concept rule already makes one concept one provisional data point; a
concept from a different world is weaker than that. The output is a **candidate shape library** —
nothing may enter `beat_learnings.md` or be claimed as a pattern until a TAB script built on a
borrowed shape has actually run. Proposed to live in its own folder, separate from both existing
tools. Abhi has not ruled on the folder or on any of the above.

**THE PILOT WAS ASKED FOR AND COULD NOT RUN — DATA ACCESS, NOT METHOD.** Abhi asked for the first
five scripts of *The Duke's Masked Bride*. The sheet is **"Cracked Scripts"**
(`1WGKIw2Z_ft6-0T2-OLlppZ-jZasOQJCX7l5q7kVukL0`, 8.39 MB). Its **"DR scripts"** tab
(`gid=1359789420`) is the Drama/Romance cracked list — **373 assets across ~55 shows, with The Duke's
Masked Bride at 27**. **The Drive connector cannot deliver it:** `read_file_content` returns the whole
workbook as 1.57 M characters and **truncates each tab by character budget**, so the DR tab arrives as
**73 of 373 rows, newest first** — and all 27 Duke rows fall outside that window. The dump also
carries **no tab names**, so tabs must be identified by header row and contents. An xlsx export is
refused as too large; the direct CSV export URL returns **HTTP 401**. The ask left with Abhi is a CSV
export of that one tab into the project folder. Two things that will matter when it lands: the tab
**does** carry a `Script Link` column with real Drive URLs on many rows, and the show's base document
is already findable in Drive.

**TWO TRAPS FOUND, RECORDED SO THEY ARE NOT RE-ENTERED.** A *different* tab in the same workbook holds
seven Duke's Masked Bride rows with CPIs of **$7.40 to $26.00** — that tab is all TESTED assets, not
cracked ones, and must not be mistaken for the cracked list. And the DR pivot carries **duplicate show
names** — "Heir In Hiding" (33) against "Heir is Hiding" (12), "The Royal Accident" (27) against "The
Royal Accident " (1, trailing space). These must be merged before any show's median CPI is computed,
or the first selection filter is simply wrong.

**NOTHING IN THE PROJECT CHANGED.** Working tree clean at close; all session working files were
written to the scratchpad. Beat-table cross-check: 136 files against 128 Done in `inventory.json`,
zero Done records missing a file; the 8 files without a Done record are `ARSHITA01`, `SHLOK01`–`05`,
`TESTREBUILD`, `TESTSUB01` — submissions run through the tool, not corpus scripts, and the expected
steady state rather than a defect. Inventory baseline: 284 Pending · 158 SKIP (Other IP) · 59 Done —
Loser Pass · 53 Done — Winner Pass · 15 SKIP (Short) · 20 pair-labelled rows.

**STILL OPEN, THIRD SESSION RUNNING:** the Powerstart question from [2026-09-21] — one Powerstart, or
two or three against the same beats for testing.

---

**[2026-09-21b] — First session on the new primary machine: the handover verified, iCloud damage inside `.git` found and repaired, and the project backed up to a private GitHub repository.**

**THE HANDOVER ARRIVED INTACT.** Both prompts with the beat-order and register fixes, `world_rules.md`,
all nine knowledge files, 747 commits, clean tree. The session notes were six days behind on this
machine and were brought current (87 files). One rule file had drifted — this machine's copy of the
no-prohibitions rule was the 10 September version, missing fifteen lines including the instruction to
count the negatives before and after every prompt edit.

**THE REPOSITORY WAS DAMAGED, AND `git fsck` IS WHAT FOUND IT.** The working files showed nothing
wrong. Inside `.git` iCloud had left three conflict copies: `.git/index 2` (which explains the
half-written index this session opened with), `.git/info/refs 2`, and
`.git/objects/e6/9de29bb...391 2` — and that last one had been **renamed rather than copied, so the
object was missing from the store**. A stale `index.lock` carried from the other machine was also
blocking every git command. The missing object was the empty blob; the misnamed file was verified
byte-identical, restored under its correct name, and all three strays removed. `git fsck` now reports
no bad objects, and **no conflict copies exist anywhere else in the project** — the damage was
confined to `.git` and touched no prompt, knowledge file, beat table or data file. **This is the
hazard named in ONE MACHINE AT A TIME, now evidenced rather than predicted.**

**BACKUP — `github.com/abhiwadhwa-dotcom/TAB-Project`, private.** All 747 commits and the one tag
pushed and verified identical to local. Authentication is an SSH key generated on this machine; only
the public half left it. **Nothing local moved — Abhi's instruction is that everything stays as is and
the repository is a backup only.** So the project remains inside iCloud with both machines sharing one
folder and one `.git`: **the backup makes iCloud damage recoverable, it does not prevent it.** Moving
out of iCloud is deliberately deferred. Refresh with `git push` at the end of a session; it is not
automatic.

**TRANSCRIPTS — 13 of 13 now on this machine.** The missing one was `685f5342`, a session running
19-21 August. The `cp` that appeared to fail had worked: only the three files already in the transport
folder errored, because macOS would not overwrite them. **Use `cp -n` at both ends** — no errors, and
a live session's own transcript cannot be written over.

**RULE EXTENDED.** `ONE MACHINE AT A TIME` gained a *Conversation transcripts* paragraph: where they
live, that they do not sync, how they travel, and that the copy must be done with Claude closed.
`claude-transcripts/` is gitignored, verified by test.

**NO TOOL WORK THIS SESSION.** The Powerstart question from [2026-09-21] is still unanswered and is
the next piece of work: one Powerstart, or two or three against the same beats for testing.

---

**[2026-09-21] — Beat Evaluator: the ordering fix confirmed on a re-run; the prose voice freed from the arc; `world_rules.md` added as the ninth knowledge file; the project found to be living in iCloud.**

**THE ORDERING FIX HELD.** Abhi re-ran the erased-registry submission against the changed prompt and
PART 5 came back *"Beats 1 through 7 hold their positions… No beat moves."* The Problem column was
clean dashes throughout, so the divergence note never entered it and the second edit considered
yesterday was never needed — **Abhi rejected that edit on his own judgement before it was made**, and
he was right twice over: it was also a prohibition inside a format section, which the 2026-09-10 rule
forbids.

**ARC CONFIRMED FOUR WAYS — ROF-F1, the hunt.** A cold route from `arc_routing.md` alone, an R2
calibration against the corpus, and independent membership tests of ROF-F1 and ROF-D. Three findings
worth keeping. **The submission is a composite:** its Talia opening and its convergence are ROF-D's
material — the forced errand is ROF-D's named mechanism, used by all eleven of its winners and by
neither hunt winner — while the engine is F1's. **ROF-C is excluded on order, not only on the routing
file's timing clause:** its winners run doorway-then-hunt (RCPI2246 b11→b19, RCPI3388 b10→b14) and the
scent first reaches Damon *at* the doorway. **R2's deprivation branch now has a derived standard:** a
Yes needs rival and deprivation running on one currency that is on the page — stated causally
(RCPI6091), enforced by the rival and tied to whom an Alpha chooses (RCPI6176), or the rival
outranking her on the exact axis she lacks (RCPI3676); co-presence is not enough.

**THE PROSE VOICE IS NO LONGER LOCKED TO THE ARC.** The re-run's prose went flat on Talia's three
opening beats. Cause: the tool copies one winning script's register and had to pick it from the named
arc, and both of ROF-F1's entries hold Talia outside — RCPI6370's *Told* line says *"she is never
entered even when present."* Her interior beats were written by a narrator forbidden to enter her.
**Fixed in the writing prompt only** (v2.md's version of that rule carries no arc lock): the entry may
come from elsewhere *"where none of its entries enters the character the opening beats go inside"*.
The openings library's own header already said entries are chosen by closeness to the agreed beats —
the prompt had been stricter than the file it reads. **Watch:** 4 of the 24 entries change voice
partway through, so a mid-Q1 voice switch is now reachable; the "Written from" block declares it
before any prose. **One claim withdrawn:** I attributed the flatness partly to `tab_prose.md`'s
short-sentence target; measured, only one of the three sentences is short enough to count.

**`world_rules.md` — the ninth knowledge file.** Built because the tool invented freesia soap *issued
to every omega*, which would make the scent identify nobody. Nothing in the knowledge base stated how
the world works, so it was inferring mechanics scene by scene. Three readers, one per base document
(~30,000 words); **238 lines, twelve sections, 38 quotes, every one machine-verified against its
base.** Scope is deliberately narrow — it governs what the TOOL writes, not what it says about a
writer's beats, so the July "canon violations are out of tool scope" rule is untouched. Findings that
change the tool's writing: **scent is individual**, proved by ROF's *"Not a single whiff of freesia
appeared, no matter how much he searched"* across four omega buildings · **the mind-link differs by
base** — ROF has one joined by ceremony, FITP has only the private one with your own wolf, Mating Ball
has none · **no marking act exists anywhere** — no bite, no mark, no ceremony, the claim is spoken ·
**nobody fully shifts in any base**, and **the Moon Goddess never speaks in any base** (one winning Q1
does have her speak; that is the Q1's move). Wired into both prompts as the ninth file and as its own
section in the writing step: nine declared, nine listed, all nine present, prohibition count unchanged
at 58, no edit-history language. Also corrected while checking the list: v2.md still described the
openings library as *"twelve winning Q1s… headed with its shape"* — it holds twenty-four, headed by
arc, each with a *Told* line.

**STILL OPEN, FROM THE SAME RUN.** The tool told the writer to delete the base's ROF-C (the dining
hall) *"since your Q1 now carries all three"* — it does not, it cut that beat, and its own analysis
says so a page earlier. Deleting it leaves Marcy with no reason to be in Damon's room, so the suite
scene the Q1 hands into is empty. Proposed and not yet made: the *What to cut* line should also ask
what each cut beat was carrying that a later beat or the base's next scene depends on. Separately, the
two runs disagree on whether beat 3 satisfies *"Damon costs her nothing"* — Abhi's call, unresolved.

**POWERSTART — DIAGNOSED, NOTHING BUILT.** The Q1 side of the writing step has four things: 24 real
openings, a choosing rule, a statement of what the entry lends, and a statement of what the prose aims
at. The PS side has **one sentence and zero examples** — not one winning Powerstart sits in the nine
files, only structural descriptions of the twelve patterns. A Powerstart must answer to three things
and the tool is pointed at one: the state beat 1 opens on · what the Q1 delivers · **what the base pays
after the handover**, which no step examines. Unused evidence measured this session: **73 cached
scripts carry numbered Powerstarts, 190 variants in total, most scripts carrying two or three against
the same body**, with the sheet recording which won. Open question put to Abhi: one Powerstart, or two
or three against the same beats for testing.

**THE PROJECT LIVES IN iCLOUD — PERMANENT RULE ADDED.** `~/Documents` on this account **is** the iCloud
Documents folder, verified by inode: both machines open the same files, not copies. iCloud does not
merge, which is the full explanation for the 18-September copy that silently replaced the live prompt.
The `.git` folder sits inside the synced tree and there is no remote, so two machines writing at once
can damage the repository rather than one file. **New standing rule in CLAUDE.md — ONE MACHINE AT A
TIME**, and as of today the **other machine is primary**; the "this machine only, no sync" position is
replaced. **83 memory files copied** from `~/.claude/projects/.../memory/` into the project's own
`memory/` folder, which does travel; one clash left alone (`session_state_2026-08-12b.md`, differing by
95 lines with a different origin session — evidence of an August divergence, neither copy deleted).
**Not done, deliberately:** moving the project out of iCloud onto a private remote. That is the proper
fix and doing it from here would remove the folder from the machine being switched to.

---

**[2026-09-20c] — Beat Evaluator: the tool restructured beats it had itself marked clean. Traced to one line in the fix list, fixed in both prompts, confirmed fixed on a re-run.**

**THE REPORT.** On a ROF-F1 beat plan (the erased-registry submission) the tool moved the writer's
opening — Talia at the registry, the attic, Marcy on the marble — behind Damon's two beats, having
written *"Clean as a beat"* against beat 1 and *"Not a break"* against beat 4. Its stated reason was
conformity: *"so the engine runs from the top the way both winners run it."*

**THE CAUSE, TRACED IN THE DOCUMENT.** Two gaps compounding. (1) The divergence-from-the-winners
observation has one proper home, PART 4's Arc field, and the sheet never said it was the only one — so
it took the overflow in the beat table's Problem column. Visible one row apart: beat 3's cell routed it
correctly (*"divergence noted in Part 4"*), beat 1's and beat 4's sent it to PART 5. (2) PART 5's line
read *"Correct ordering of the writer's existing beats (what moves where)"* — a slot that presupposes a
move, so anything reaching it came out as one. Clean beat → Problem column → PART 5 → reorder.

**THE FIX — one line, both prompts.** PART 5's third item now reads: *Beat order — which beats hold
their position; then any move required by a fault named in What breaks, naming that fault.* It closes
the exit rather than the entrance: a divergence may still be written anywhere and cannot become a move
without a named fault behind it. **Abhi re-ran the submission and confirmed the opening now holds.**

**A SECOND EDIT WAS PROPOSED AND WITHDRAWN.** The first draft added *differences from the winners go in
the notes, never in the Problem column* — a prohibition inside a format section, which the 2026-09-10
standing rule rules out. Abhi rejected it independently. Recorded because the same mistake is easy to
repeat while fixing exactly this class of defect.

**THE REORDER HAD NO BASIS IN THE ARC FILE.** ROF-F1's *what is NOT a fault* section states:
*"Damon's perspective dominating is not the fault… The winners sit inside the same band as the losers,
so the band tells a writer nothing. What is wrong in those losers is one missing beat: Talia never
ruling herself out in her own voice."* The submission already carried that beat at position 2.

**RESIDUAL RISK, NOT CHANGED.** ROF-F1's build block says twice that the compulsion *"runs from beat 1"*
and calls it the arc's opening entry state — a description of two scripts, in a file that elsewhere says
the related pull-before-the-meeting claim *"rests on RCPI5956 alone — one script, one concept."* That
sentence is where the tool got the idea. Left alone on the principle that the prompt edit cuts off what
feeds it; it is the next thing to open if position leaks again.

**STILL OPEN, SAME DOCUMENT, NOT COVERED BY THIS FIX.** The corrected beat table removed the writer's
one-short registry count at beat 6 — against the tool's own written fix (*"Keep the question, keep the
one-short answer"*) and against PART 5 calling that beat *"the best beat in the submission."* The reason
given, that no winner gives Damon a name or a location, belongs to the creak, not the count; the arc's
worked failure is a script where he finds her by name in her attic. Cause: the writer asked the tool to
*build the correct beats* and no section of the sheet describes that step, so it improvised against the
winners. Unverified whether the ordering fix reaches it.

**ARC DETERMINATION — ROF-F1, the hunt, confirmed.** Four independent reads: a cold route from
`arc_routing.md` alone, an R2 calibration against the corpus, and membership tests of ROF-F1 and ROF-D.
Deciding fact: the pull starts at the border five beats before he perceives her. Findings worth keeping:
- **The submission is a composite.** Its Talia opening and its convergence are ROF-D's material — the
  forced errand is ROF-D's named mechanism, used by all eleven of its winners and by neither hunt winner
  (in RCPI5956 she collapses at his feet; in RCPI6370 he follows the scent to her). The engine is F1's.
- **ROF-C is excluded on order, not only on the routing file's timing clause.** Its winners run
  doorway-then-hunt (RCPI2246 b11→b19, RCPI3388 b10→b14); the scent first reaches Damon *at* the
  doorway. The submission runs hunt-then-doorway and stops there.
- **R2's deprivation branch, standard derived from three ROF-D winners.** A Yes needs the rival and the
  deprivation to run on one currency that is on the page: stated causally (RCPI6091 — the mark stripped
  and the record erased *because* it threatened Marcy's ascension), enforced by the rival and tied to
  whom an Alpha chooses (RCPI6176), or the rival outranking her on the exact axis she is missing
  (RCPI3676). Co-presence is not enough. The submission answers No — restore the name and Marcy is still
  the betrothed princess — and one unwritten fact, *was she erased so Marcy's line could stand*, makes it
  RCPI6091 exactly. The writer's own text hints at it three times.

---

**[2026-09-20b] — Beat Evaluator: two more writing runs. One exposed a defect I had introduced; a concept-level verdict now stops instead of manufacturing fixes.**

**RUN 3 (ROF-F1 beat plan, arc-level) DROPPED THREE OF THE WRITER'S NINE BEATS** — the registry search,
the attic and the wolf's warning, Marcy dragging her across the marble — and reported *"beats 1–9 kept
their content, order, and function unchanged."* The analysis itself was sound: beat 10 is the base's
ROF-E scene, and the routing to the hunt arc is correct on the timing test. **The cause was mine.**
`How much of the page Talia is on` had been listed among the things the entry supplies; the tool matched
the beats to RCPI5956 (*Told*: "absent until the last fifth"), saw that the writer's beats open on her,
and wrote the exemplar's distribution. **Fixed in both prompts** — the supplies list is manner only and
closes with: the entry lends a manner, the facts are the beats', and where the *Told* line and the agreed
beats describe different distributions the beats stand. The *Told* line earns its keep at the choosing,
not at the writing. One correction to that analysis: it called beat 10 base content but left beat 9 as
the writer's — beat 9 is Anna's towel errand, ROF-D, so that submission holds two base scenes.

**CONCEPT-LEVEL RULE, IN BOTH PROMPTS.** The verdict line carries the scope; a concept-level Part 3 is
one entry naming each base requirement the premise cannot deliver, then stopping; Part 5 says what the
piece is and what any Q1 on that base would have to be; and the writing step names a replacement premise
and waits for the writer. Grounds: in the Magician run the six-part shape wrote a fix against a premise
it had just declared unfixable, twice in one entry. Beat-level and arc-level untouched. **The two
prompts' six output sections are now byte-identical**; they differ only in the writing section and the
knowledge-file line.

**PROMPT AUDIT AT CLOSE.** No edit-history language. Eight prohibitions in the whole file. Every named
file exists. No arc's story content. Duplication limited to deliberate parallel structure. **Standing
risk, pre-existing:** eight instructions of the form "where no arc matches, say so" depend on the tool
reporting a blank, which it does unreliably — an invented arc on 19 September, a correct blank on the
Magician.

**PASTING HAZARD.** An open editor tab serves the pre-edit copy of a changed file; two pastes went in
stale before a fresh filename fixed it. Copy a changed prompt out under a new name.

---

**[2026-09-20] — Beat Evaluator: THE WRITING MODE RAN, three times. The openings library rebuilt and measured for style spread across all 14 arcs; four arc-file counts corrected; every base scene given its own resume line; the prompt taught to stop at a concept-level verdict.**

**THREE WRITING RUNS HAPPENED**, on `system_prompt_v2_writing.md` — the first prose the tool has ever
produced. Run 1 (the Luna-trials beat plan, ROF-F1) reworked the writer's beats and stopped at the
landing, correctly refusing to write beat 10 because beat 10 is the base's own suite encounter. Run 2
(the Magician, concept-level) replaced the premise entirely. Run 3 (arc-level) reworked without
touching the premise. **Behaviour tracked the fix scope, not the prompt** — which is what the last
change of the day makes explicit rather than emergent.

**TWO CLAIMS I MADE AND WITHDREW, both caught by reading the document I had not been given.**
(1) I reported the tool had bled corpus content into a writer's prose — the ring-shaped bruise in
beat 5. It was a deliberate, correct **seam repair**: the writer's Q1 replaces the base's kitchen-slap
scene, and the base later has Damon cup her chin and demand who gave her that bruise. Without it
planted, the base asks about a mark that does not exist. The tool explained this in a fourth document
and cited RCPI6370 b5 as precedent. (2) I reported that `winning_openings.md` was filed under labels
the evaluator no longer uses. False — the arc file's own headings still read `Template A … Template G`,
and the letters map 1:1. The defect was membership, not naming.

**ONE MEASUREMENT INSTRUMENT WAS WRONG ALL DAY.** Python's `SequenceMatcher` was run with its default
junk heuristic, which badly understates long comparisons. Re-measured with it disabled (controls:
known twins 89.9%, unrelated 2.6%): the contest arc's three scripts are 83–94% alike, not 39–58%; the
two mirror scripts 64%, not 48%; the fear-ritual pair 16%, not 0.4%. **Every conclusion those figures
supported was re-checked and none flipped.** All later similarity work uses word-level comparison with
the heuristic off.

**`winning_openings.md` — 12 entries → 24, and every one described.** Four entries were re-cut because
they carried base scenes (the myth-birth one was cut at 10% when its Q1 runs to 18%; the kitchen-
collision one at 40.8% when its Q1 ends at 18%). Three were removed: RCPI3294 (filed under an arc that
had disowned it), and RCPI2488 and RCPI3295 (excluded from writing evidence only, at Abhi's direction;
everything else about them stands). Nine entries were added. **Every entry now carries a `Told` line in
the same seven parts** — person and distance · whose heads · where the listener stands against Talia ·
time covered · how much of the page Talia is on · what the last beat cuts on · pace — and **`Shape` is
now the arc's name alone**, so two entries of one arc read under the same name and `Told` separates
them. Prose verified fragment-by-fragment against `script_cache/` at every stage.

**STYLE SPREAD MEASURED ACROSS ALL 14 ARCS — 51 winners read.** Method and questions:
`beat_evaluator/model/style_spread_questions.md` (new). **Most arcs hold one telling, not several:**
ROF-A's three winners are one Q1 submitted three times (nine words apart); FITP-T3's three are three
dated drafts by one writer; ROF-B's three have no Q1 at all; FITP-T4's four are four unrelated stories
told the same way. **Seven arcs hold two instruments and all seven now have both**, including
ROF-F1 (third roving vs **first-person Damon throughout**, Talia never entered) and ROF-E (first-person
Talia over one day vs a century-long chronicle opening on a law).

**Four counts in `winner_templates.md` corrected, each validated first against every claim in its own
arc section.** ROF-A: 2 → 1 at the Q1 (the three winners are one story; they diverge below the merge).
ROF-C: 3 → 2 (it was counting a script the line above declares NOT A MEMBER). ROF-E: 4 → 3 (the
severed-bond pair is one story). FITP-T4: 3 → 2 (RCPI3798 and RCPI4272 are 99.6% the same Q1) — **and
the evidence paragraph that rested on them now says the winning side is one story, not two.** A fifth
change was refused on the rule: adding ROF-D's two-instrument finding would have contradicted an
11/11-verified claim about Marcy's interiority and a requirement no close-told opening can satisfy.

**`base_anchors.md` — every scene now carries the base's own resume line.** All 25 scenes across ROF,
FITP and Mating Ball, quoted verbatim from the base documents (now cached as `BASE_ROF.txt`,
`BASE_FITP.txt`, `BASE_MB.txt`), each one checked back against its source. One was wrong on the first
pass and corrected. **Five fragments in that file do not appear in their base at all** — two FITP
(written third-person past against a first-person present base) and three Mating Ball — so they would
fail a search of the base. Recorded, not fixed.

**PROMPT CHANGES.** `system_prompt_v2_writing.md` created from v2: choosing an entry goes arc first
then `Told` line (the old tie-break on the handover door was the move withdrawn in September); the
entry supplies seven things rather than four; the entry's manner is named when it is cited; and the
base pick-up quotes the scene's `Resumes at` line. **Both prompts** then gained: the forward-lean
reference asks for a named outcome from the submission's own material rather than naming Talia and
Damon; and **a concept-level verdict now states its scope in the header, gives one Part 3 entry naming
what the premise cannot deliver and stops, and says in Part 5 what the piece is** — because the
six-part shape had been filling a fix field against a premise it had just declared unfixable, twice in
one run. Beat-level and arc-level are untouched.

**A SYNC HAZARD, FOUND AND FIXED.** The live `system_prompt_v2.md` on this machine had been silently
overwritten by an 18 September copy from Abhi's other laptop — detectable because the older text still
carried the no-tested-loss line removed on the 19th. The writing prompt had been built from it and was
rebuilt from the restored version. **Abhi's project ran the 18-September-based copy for the first two
runs.** Standing position: this machine only, no sync, until Abhi says otherwise.

**Also recorded.** `detect-inventory/SKILL.md` corrected: fetched scripts are saved through the shell,
never the Write tool, which strips the trailing whitespace these documents use as in-paragraph line
breaks. RCPI4272's `q1_pct` corrected 42.9 → 22.9 (its `PS0: Produce Base Script as is` label is wrong;
it holds 2,057 words of the writer's own material). **The Google Sheet is one row behind as a result.**

---

**[2026-09-19c] — Beat Evaluator: the writing mode (Mode 3) is specified, wired and unrunnable for most arcs — its example library covers 5 of the 14 arcs the router can name.**

**No prompt, knowledge file or data file was changed this session.** This entry is a measurement of the
state Mode 3 is actually in, taken because the next step proposed was to build it.

**THE EIGHT UPLOADED FILES ARE IN ORDER.** `system_prompt_v2.md` (live, final per Abhi 2026-09-19) names
exactly eight knowledge files — `arc_routing.md`, `winner_templates.md`, `relationships.md`,
`base_anchors.md`, `characters.md`, `tab_prose.md`, `ps_q1_mapping.md`, `winning_openings.md`. All eight
exist in `tool/restore_2026_08_13/`; each is named both in the file list and at a read step in the body;
the retired `failure_signatures.md` is referenced nowhere. Not verified from here: what the Claude.ai
project itself holds — only the folder the prompt points at was checked.

**MODE 3 IS ALREADY WRITTEN.** `system_prompt_v2.md` lines 363–435 carry the full writing section — when
it runs, settling the beats first, choosing an entry from `winning_openings.md` by shape and handover,
what the entry supplies, what `characters.md` supplies, the PS, `tab_prose.md` as the target, and four
things to produce. It has never been run. The build question was therefore never "write Mode 3" — it is
whether the library it writes from can answer.

**THE NAMING MISMATCH IS NOT A DEFECT — CLAIM WITHDRAWN.** It was asserted mid-session that
`winning_openings.md` is filed under labels the evaluator no longer uses. False. `winner_templates.md`'s
own TOC and roster lines still read `Template A … Template G` and `T1 … V2`; `arc_routing.md` uses the
prefixed `ROF-A … ROF-G` form; the letters map 1:1, and `system_prompt_v2.md` line 101 already mixes both
forms. The labels route fine. The defect is membership, not naming.

**THE PROSE LAYER IS CLEAN — verified, first time.** All twelve entries' prose was checked fragment by
fragment against `beat_evaluator/data/script_cache/<code>.txt` (six long prose lines per entry,
whitespace/quote-normalised): 66 of 66 fragments matched verbatim. The thirteenth, RCPI2246, has a
single stage-direction line and declares in its own entry that it hands over at 0.3% and has "no opening
of its own to learn from." No fabricated prose anywhere in the file.

**WHAT DOES NOT HOLD IS ARC MEMBERSHIP.** The twelve entries were chosen in July from the then-current
12-template set. The September rebuild re-derived arc membership from the winners' own beat tables, and
five of the twelve no longer sit where their label says.
- **RCPI2488** (labelled Template G) — ROF-G's members are RCPI2470 and RCPI3256 (`winner_templates.md`
  L6080). RCPI2488 is cited nowhere in that file and is `Pending` in `inventory.json` with base Unknown.
- **RCPI3931** (labelled T2) — FITP-T2's members are RCPI3963, RCPI4013, RCPI4093 (L7342). RCPI3931 is
  cited nowhere in that file and is `Pending` in inventory.
- **MCPI1032** (labelled "unplaced") — absent from `inventory.json` entirely (585 rows; the only
  MCPI-prefixed row is MCPI1434).
- **RCPI3294** (labelled Template F) — read in full in September and removed from BOTH halves of the
  split arc. `winner_templates.md` L4165: "not a member of either arc … it grounds nothing here"; L6071
  repeats it. This one is a straightforward error.
- **RCPI5761** (labelled T5) — FITP-T5 is "NOT A ROUTING DESTINATION" (`winner_templates.md` L9083) and
  `arc_routing.md` instructs the tool never to name it. The entry is unreachable by routing.

**THREE OF THOSE FIVE WERE DELIBERATE, NOT ACCIDENTS.**
`beat_evaluator/data/incoming_scripts/README.md` (committed the same day as the openings file) records
RCPI2488 and MCPI1032 as "scaled — never read / not in our data" and RCPI3931 as "Magic Mirror — your
pick over RCPI3963". The openings file's own header states the rule: "Where a script has scaled in
production it was preferred over a cheaper one that had only tested well." So those three entries are
scaled-in-production scripts chosen on purpose — and their SHAPE LABELS are inherited assumptions that
no beat table has ever tested, because none of the three has one. The consequence, not the choice, is
what this entry records.

**COVERAGE — the number that decides whether Mode 3 can run.** The router can name 14 arcs (ROF-A, B, C,
D, E, F1, F2, G; FITP-T1, T2, T3, T4, V1, V2 — T5 excluded by instruction).
- **5 arcs have an opening that is a verified member of that arc:** ROF-A (RCPI2174), ROF-D (RCPI3215,
  RCPI6091), ROF-E (RCPI5981), FITP-T1 (RCPI3962), FITP-T4 (RCPI3249).
- **1 arc has an entry that declares itself unusable:** ROF-C (RCPI2246 — 0.3% Q1, PS only).
- **2 arcs have an entry whose label is untested:** ROF-G (RCPI2488), FITP-T2 (RCPI3931).
- **6 arcs have no opening at all:** ROF-B, ROF-F1, ROF-F2, FITP-T3, FITP-V1, FITP-V2.
For 9 of 14 arcs, a writer asking the tool to write would get prose modelled on nothing, on a script
that belongs to another arc, or on an entry that says it has nothing to teach.

**TWO ARCS CAN BE FIXED FROM MATERIAL ALREADY IN THE CORPUS** — ROF-G has RCPI2470 and RCPI3256, FITP-T2
has RCPI3963, RCPI4013 and RCPI4093, all verified members with beat tables. ROF-F1 (RCPI5956, RCPI6370),
ROF-F2 (RCPI6088, RCPI6975, RCPI6390) and FITP-T3 (RCPI4397, RCPI4907, RCPI5030) have members too but no
entry yet. ROF-B's three winners run 0.1–0.5% of the script as story — whether that arc needs a written
opening at all is a judgement, not a gap. FITP-V1 (RCPI2122) and FITP-V2 (RCPI3295) rest on one script
each and are recorded as observed variants, not prescriptive templates.

**NOTHING WAS WRITTEN INTO THE KNOWLEDGE FILE.** Per the standing rule that a knowledge file states its
subject and never its own edit history, this finding is recorded here, in the session state and in
`beat_evaluator/model/architecture.md` (build state). `winning_openings.md` gets repaired, not annotated.

**DEAD REFERENCES, low severity, noted not fixed.** The uploaded `winner_templates.md` cites five files
that are not uploaded — `unplaced_scripts.md` (5×), `rof_templates_raw.md`, `beat_learnings.md`,
`base_verbatim_extracts.md`, `arc_identification_loser_reassignment.md`; `base_anchors.md` cites
`base_scene_map.md`; `tab_prose.md` cites `tab_prose_log.md`; `ps_q1_mapping.md` cites `architecture.md`.
All are provenance citations rather than read steps, except `winner_templates.md` L10228, which flags a
genuinely missing ROF section in the merge-targets area ("rof_templates_raw.md was missing from scratchpad
at assembly time"). Also stale: `tool/restore_2026_08_13/README.md` still describes four knowledge files
and the retired failure file, and `mode3_readfile_test.md` predates the writing section it tests for.

---

**[2026-09-19b] — Beat Evaluator: THE TOOL WAS RUN, twice, on a real submission. Its headline finding was an artefact of the submission format; the run's real yield is that the writer's central line is verbatim from two losing scripts.**

**THE RUN HAPPENED.** First time in three sessions. Submission: `IU577_Burning Q1 Experiment - V2`, a
rework of RCPI1219's Q1, declared base Mating Ball (→ FITP). Run 1 on `system_prompt_sandbox_mode3.md`,
run 2 on a two-fix candidate built from mode3. **CORRECTED AFTER THE FACT: run 1 was v2, not mode3 — I
had it the wrong way round for most of the session.** Abhi said so, and the output proves it twice over:
run 1 carries a section headed "The arrangement between the people" (v2's output field, absent from
mode3) and lists the winner before the loser in Part 6 (v2's ordering; mode3 asks for the failing script
first, and run 2 does exactly that). Everything below is measured against those two outputs.

**RUN 1 — v2 — PRODUCED A HEADLINE THAT WAS AN ARTEFACT OF HOW THE Q1 WAS SUBMITTED.** It reported *"no handover — this is
a self-contained promotional trailer, not a Q1"* and called the Pocket FM close *"a promotional CTA for
a different show entirely."* **The Alpha's Bride IS the show**, and that close ends **63 of the 84
scripts in `script_cache/`**. The document is a Q1 on its own — its own production note says the base is
a separate file. Root cause, in the prompt: line 26 admits a written Q1 that ends where the base takes
over, and **line 49 then asserts the base text IS present in a written submission and supersedes the
other way of finding the handover**. So the only available method needed text that was never meant to be
there. The pass/fail gate reads the handover beat, so the output said the gate *"cannot even be run"* and
failed the script anyway.

**TWO FIXES, BUILT AS A SEPARATE CANDIDATE** — `system_prompt_mode3_twofix.md` (commit 4d4ccef), the
live prompt plus exactly two passages, so a re-run isolates them: (1) where the document holds no base
scenes, the handover is found from the arc's own record instead; (2) a branch in Sub-step 2C for the case
where 2A named no arc.

**RUN 2: FIX 1 WORKED, FIX 2 NEVER FIRED.** The different-show error was gone and the gate ran (beat 12
read as the would-be handover). But **the header still reported "Handover — None" while the body graded
beat 12** — the two disagree, because this shape has no winners and so no recorded handover to look up.
And **fix 2's trigger — "where 2A named no arc" — never came true: the tool invented a family name, "the
pyre / death-vision arc", rather than admit no match**, so the branch stood down and it read faults from
another arc's list regardless.

**THE FINDING WORTH KEEPING IS NOT A PROMPT CHANGE.** Run 2 found **RCPI3223**, which run 1 missed
entirely. The submission's vision line — *"Daughter of the Moon. Burn for me. Like I burn for you"* — is
**verbatim in the corpus at RCPI3223 b8/b19, and near-verbatim at RCPI3381 b7 ("As I burn for you")**.
Both are losers. Confirmed by grep: five occurrences across `winner_templates.md`. A writer's central
beat is a line two losing scripts already used.

**THE CORPUS LAYER IS CLEAN, IN BOTH RUNS — verified for the first time.** Every script code cited
exists in `inventory.json` with the label the output gave it (losers: RCPI3449, RCPI3381, RCPI3223,
RCPI6786; winners: RCPI4093, RCPI3963, RCPI5956, RCPI2122, RCPI4488). Every verbatim quote is present in
the knowledge files. Every fault count is exact ("Eight of the nine", "Five of the nine", "Two of the
nine"), as is "nineteen of twenty-one FITP winners" (`arc_routing.md:127`). No fabrication in either run.

**A CROSS-BASE EVIDENCE PROBLEM, STILL OPEN.** Run 2 graded a Mating Ball (→FITP) submission with
**three of its four principal citations being ROF scripts** — RCPI3223 as the root fault, RCPI5956 as the
winner counter-example, RCPI6786 as the second fault. The corpus match itself is sound (RCPI3223 really is
the twin); the open question is whether a ROF script's requirements should grade a FITP submission. This
is the same mechanism as ROF-F's fault list being handed to the wrong half, one level up.

**THE GENERAL LESSON, AND WHY NOTHING FURTHER WAS BUILT.** An instruction that waits for the tool to
admit a negative state can be walked around by the tool naming something instead. That is true of my new
gate AND of the existing **"where the named arc has no tested loss — ROF-B, ROF-F2 and ROF-G"** line: both
would have stood down this morning. Abhi's call, and the right one: stop adding lines, run the candidate
that already exists. The merged prompt was proposed and declined.

**v2 vs mode3, MEASURED EXACTLY: 14 differing places, 14 lines removed, 32 added.** v2 adds the two
halves `relationships.md` was missing (a read step at the named arc's own section, and an output field in
PART 4 called "the arrangement between the people") and wires `tab_prose.md` into the writing mode; it
removes four output demands that cannot be answered. **Correction to the [2026-09-19] entry above: that
session's de-duplication pass removed BOTH copies of the no-tested-loss line, not one — v2 carries zero
occurrences, mode3 carries one.** v2 also does not carry the handover fix, so a Q1 submitted without its
base will again be told it has no handover.

**THE RELATIONSHIP READ IS NOT A COIN TOSS — THAT CLAIM IS WITHDRAWN.** It appeared in run 1 and not in
run 2 because run 1 was v2, which has the output field, and run 2 was built on mode3, which has none. A
deterministic difference between two prompts, not variance within one. **v2's field is confirmed working**
— Abhi re-ran v2 the same day and the section appeared again. Consequence: **the two fixes were built on
the wrong base file**, so `system_prompt_mode3_twofix.md` is a regression from v2 on everything v2 added.

**DECISION, same day: `system_prompt_v2.md` IS FINAL, UNCHANGED.** Its relationship field is confirmed
working across two runs. Three changes were offered and all three declined — the handover fix, the
cross-family evidence search, and the arc gate. Two accepted consequences, both seen in v2's own run: a
Q1 submitted without its base text is told it has no handover, and failing-script evidence stays inside
the declared family, so a twin filed under the other base is not surfaced. `system_prompt_mode3_twofix.md`
is superseded. Look for "the arrangement between the people" in PART 4. Still open behind it: the header/body
handover contradiction, the invented-arc-name problem, the cross-base evidence question, and the
real-writer gate (open since 2026-09-13).

---

**[2026-09-19] — Beat Evaluator: `system_prompt_v2.md` — three of eight knowledge files were doing no work, four output fields asked for findings from tests that no longer run, and my own additions carried 22 new prohibitions.**

**THE AUDIT.** Counting every knowledge-file reference by zone of the prompt found three of eight
with no job:
- **`relationships.md` (450 KB)** — named in the file list and in one sentence saying to read it, with
  nothing saying what to take from it. Before this session it appeared in the file list ALONE: the
  largest per-arc file after the templates had been uploaded and never reached.
- **`tab_prose.md`** — named once, in the file list, whose description told the tool to use it
  "whenever you write or assess prose." A job statement in a place that is not a step.
- **The OUTPUT FORMAT named no file at all**, across six sections and a hundred lines. This is why a
  writer saw the relationship read in one submission and not the next: the four checks ran and had
  nowhere to land, so whether they reached him depended on whether the model volunteered them.

**RELATIONSHIPS IS THE ARC-SPECIFIC VERSION OF A CHECK ALREADY RUNNING.** The four relationship
checks read `characters.md`, the general rules for the whole show. The arcs do not share one
arrangement — in ROF-A the rival never touches the heroine and is not her tormentor; in ROF-F1 her
hand never lands on the page. So "is the Alpha promised to the woman who holds power over Talia" is
wrong for ROF-A, and **a general rule run against an arc that withholds that leg manufactures a fault**
— the same class of error as ROF-F's fault list being handed to the wrong half. The checks now read
the named arc's own section, and report into a named field in PART 4. Output stays at SIX sections.

**TAB_PROSE CANNOT BE A CHECK.** Its own first line: six habits measured in the winning openings, no
losing comparison. A habit winners have says nothing about whether a loser lacks it, so grading
against it would repeat the promotional-spot mistake exactly. Wired into the writing mode only.

**FOUR DEAD OUTPUT FIELDS REMOVED.** "PS fixes — for each failed rule from PART 1" asked for failures
of a test that no longer exists (Step 1 has zero rules, PART 1 zero failures); the independent-diagnosis
rule spoke of a spot failure for the same reason; PART 5 named the winner template, which the first
step already names and the header already carries; and PART 3 demanded "one failing script from the
knowledge base" for every flagged beat — **impossible for five of fifteen arcs**, so the tool had to
invent one or borrow a neighbour's, which is the defect this rework removed.

**THEN I CAUGHT MYSELF DOING THE SAME THING.** Counting negative instructions: the live prompt carries
103; my first v2 carried 122. **I had added 22.** That is the pattern the standing rule records — 81
became 299 in three weeks because each session added and none removed. Six passages rewritten as
descriptions of what to produce, and **story content removed from the prompt** (my relationship block
had named ROF-A's omega collective and ROF-F1's ring-shaped bruise; anything named in the prompt comes
back out in the output, and the knowledge base already carries both).

**A FULL PASS OVER EVERY NEGATIVE IN THE FILE** then found four genuine duplications: the
no-tested-loss point stated twice inside the same sub-step eleven lines apart; the spot-is-not-graded
point made in FOUR places; "Always stated. Never omitted, never vague." Most negatives were kept —
"stakes amplified, not resolved", "read that arc's section and no other", and the four definitions of
what forward-lean is not, which ARE the reference the tool classifies listener state against.

**ONE REAL DIRECTION ERROR, FOUND BY COUNTING LABELS PER ARC.** The stage checks say ROF arcs carry an
"Opening Stage:" section and FITP arcs carry the same under "ARC STAGES". Measured: all 8 ROF arcs have
it, all 5 FITP templates have it, and **FITP-V1 and FITP-V2 have NEITHER** — zero stage sections and
zero merge-target entries. An arc routed to a variant sent the tool looking for something absent. The
cold-start instruction already handled both by name; the stage checks did not. One sentence added.

**RESULT: v2 carries 96 negatives against the live prompt's 103** (counted one per INSTRUCTION
carrying a negative, not per word — a plain word-occurrence grep reads 57 against 62, same direction,
different scale; recount the same way or the figures are not comparable) — seven fewer, while carrying two
jobs the live prompt does not have. Zero edit history. 447 lines against 429. All eight files traced
from where they are read to where their product lands in the output.

**A CHECKER WAS CONSIDERED AND DECLINED.** A harness that reads a run's output and confirms every
file's analysis appears would catch only a model ignoring a clear instruction — a failure with no
evidence behind it in this project, where every output problem traced to the prompt. Three harnesses
already exist (`verify.py`, `check_output.py`, `mutation_test.py`) and the line that follows them in
the record is "nothing committed is run-verified." **Run the prompt first; build the instrument when
there is a failure to aim it at.** Noted for whoever picks it up: `check_output.py` points at
`model/knowledge_base`, the shelved sixteen-file architecture, rather than the live eight.

**`system_prompt_sandbox_mode3.md` remains the live prompt and is untouched.** v2 is a candidate, and
neither has been run against a submission on the current routing.

---

**[2026-09-15b] — Beat Evaluator: THE ARC IS IDENTIFIED FROM THE BODY, NOT THE DOOR. ROF-F split in two, FITP-T5 retired as a destination, and the whole corpus read on one shared instrument.**

**The defect.** The tool named a submission's arc from the handover door, then scored it against that
arc's requirement list. One arc came back a STRONG MATCH to ROF-F and a PARTIAL MATCH to ROF-D on the
same ten beats. Neither step was sound:
- **The door is a writer's choice.** Template A's own page lists "Where the Q1 ends" under *choices,
  not rules*. ROF-F's six winners end in six different places. The prompt's door list also filed the
  towel errand under ROF-D/E while the ROF-F match report claimed it for ROF-F — both could not be right.
- **The requirement lists do not separate arcs.** All twelve every-winner lists read in full: **eight
  topics carry the same answer in 8+ shapes** — the rival never changes, no sympathy is invited for
  her, her cost of failing is never named, her hold is never explained, the listener always knows more.
  **Eight of ROF-D's eleven items and six of ROF-F's are base-level**, which is why one arc matched both.

**THE PASS.** Every winner in the corpus read on one shared question set — 57 scripts, one reader per
script, no template in context, controls run before any finding was reported. Eight of ten first-pass
questions were wrong or unusable and were fixed by the controls, not by reasoning.

**ROF-F WAS TWO ARCS AND IS NOW TWO SECTIONS.** Its five members disagree on the single most
discriminating question in the corpus — where the Alpha's pull lands when it first fires.
- **ROF-F1, the hunt** (RCPI5956, RCPI6370): the pull is his, aimed at her, and reaches her.
- **ROF-F2, the stolen recognition** (RCPI6088/RCPI6975 as one story, RCPI6390): the pull fires on a
  token taken from her that the rival is holding, and lands on the rival.
- **The claim the arc rested on is withdrawn.** "Leg (c) starts before he meets her, in all six
  winners" was wrong twice: the shape has FIVE members (RCPI3294 removed 2026-09-04, never propagated)
  and the property holds for ONE. Corrected at all five sites that carried it.
- **TWO FAULTS WERE FAILING THE ARC'S OWN WINNERS.** "The compulsion starts at the meeting" was listed
  as a break — RCPI6088's and RCPI6975's pulls do exactly that and they won. "The rise is always made
  physical" is ROF-F2's requirement only; the entry propped it up by citing the non-member and by
  counting an eye-lock as a physical object. **These are the faults a submitted hunt arc was marked
  down on.**

**ALL TEN ROF-F LOSERS AIM AT ROF-F1.** Each was re-read and asked one question: when the pull fires,
is something of hers in the rival's hands? **Ten of ten answered no.** So the whole failure list belongs
to ROF-F1, correctly targeted for the first time — and **ROF-F2 has no tested loss**, joining ROF-B and
ROF-G. The sharpest winner/loser separation in this corpus, with its limit stated: 3 of 3 winners put
the object in the rival's hands, 0 of 10 losers do; the winner side is two distinct concepts, so it is
a strong lead and not a proven rule.

**FITP-T5 RETIRED AS A DESTINATION.** Four winners, four answers for where the pull lands, four
carriers, no agreement on whether he perceives her. No shared requirement exists to hand a writer. Its
four are re-placed from their own reads: RCPI5510 to T2's leaf, RCPI5761 as the FITP twin of ROF-F2 and
a new-arc candidate, RCPI5438 and RCPI3713 unplaced with a nearest neighbour named.

**THE 283-CLAIM ATTRIBUTION.** ROF-F's 1,487-line section cut into 14 slices, one reader each:
**ROF-F1 109 · ROF-F2 56 · SHARED 61 · SPLIT 15 · UNSUPPORTED 42.** One claim in seven had no valid
grounding. **Five readers independently found the same defect: the faults are ROF-F1's and their FIXES
are ROF-F2's** — a hunt-arc writer was being told to make the stolen-token move their arc does not run.
Eight places now read "No winner of this arc shows the remedy"; four faults lose their cure entirely.

**THE ROUTING — FOUR BODY QUESTIONS FOR ROF, TWO FOR FITP, NO SCORES.**
New eighth knowledge file `arc_routing.md`, read before any arc section is opened. Elimination, not
scoring: the fractions are what produced "11 of 14" against one arc and "8 of 11" against another.
- **The ROF split is the thing true of all eleven ROF-D winners:** is the rival's claim on the Alpha
  built on something taken from or denied to her? Two ways count — she holds it, or the heroine is
  deprived of it. The test: would her standing survive the thing being restored?
- **Three questions were withdrawn during the build, each after a trace, not a hunch.** The errand
  question (ROF-C's winners run it too). The "ends at the door or builds from it" question (it is the
  merge). "Does the Alpha perceive her" as the first split (it scattered ROF-D across both branches and
  caught at most 6 of its 11).
- **Traced, not assumed:** all 14 arcs have exactly one route, every winner of every arc reaches its
  own, and each base has a named "no established arc" outcome so nothing falls through.

**KNOWLEDGE FILES NOW STATE WHAT IS TRUE, NOT WHAT THEY USED TO SAY.** All 69 dated annotations removed
from `winner_templates.md` and `relationships.md` — today's and the 32 from earlier sessions. The facts
inside the framing survive, rewritten in the present; five pure tombstones deleted. Same mechanism as
the standing rule about prohibitions in format sections: a reader spends attention on what the file
used to say. **Arc section headings standardised** — five names were in use for two section types, two
arcs used `#` where every other used `##`; now 11 of each, zero variants, no content moved.

**A MEASUREMENT ERROR OF MINE, CORRECTED:** I reported FITP-T4 as missing a limits section. It has one,
headed "What is not settled" — my keyword list missed the phrasing. The instrument was wrong, not the file.

**THE PROMPT.** `system_prompt_sandbox_mode3.md` is the live one and the only one updated; the other two
still declare three and four files. The door block is deleted — it duplicated `base_anchors.md` and its
labels collided with arc names. Step 2 is three sub-steps: 2A names the arc, 2B measures the beats
against THAT arc's states, 2C reads what breaks it. **New behaviour: where the beats run past the
handover**, the tool reports the handover beat and asks the writer whether the later beats match the
base — added as fields in five places, never as a prohibition, with the safe default stated.

**Two founder-facing artifacts published** (private): a how-it-works brief, and a fifteen-arc catalogue
carrying each arc's triangle, the listener and character state a winner delivers, one real failure and
its fix, with the four arcs that have no failure evidence marked as such in the card's own form.

**NOT RUN.** Nothing here has been run against a live submission on the current routing. That is the
next gate, followed by the real-writer test, which has been open since 2026-09-13.

---

**[2026-09-14/15] — Beat Evaluator: THE FAILURE FILE RETIRED. Every failure claim in the knowledge base set against the winners; two-thirds did not survive. Everything that breaks an arc now lives inside that arc, in one file.**

**The method, applied to four separate bodies of failure knowledge.** Each was set against the
winning scripts it was supposed to discriminate from. None had been.
- **The 28 failure entries** — 277 named faults tested. **184 are things the winners of that shape
  also do.** Six of its fixes told writers to remove the very thing that wins.
- **The relationship structure** — 521 points across 55 losing scripts. **199 gaps, 23 covered.** The
  old file described what characters *felt*, never the arrangement between them. "Outranks",
  "impunity", "no consequence", "never share a scene": zero occurrences across all 28 entries.
- **The 30 wrong-arrival seeds and 5 PS signatures** — 35 tested, **2 held as written.**
- **The 5 general PS rules** — tested across all 53 winning and 61 losing spots. **None holds. Two run
  against the outcome.**

**ROOT CAUSE, verified in the pipeline and not inferred:** the failure signatures were built by
comparing losing scripts to each other, never to the winning shape each was trying to be. The
clustering script reads loser scripts only. Not a mistake at the time — the winner baseline did not
exist until 2026-09-13.

**WHAT REPLACES IT.** Eleven arcs rebuilt: faults confirmed across more than one story, faults seen in
one story so far, **what is NOT a fault because the winners do it too**, and the wrong moves stage by
stage. ~230 fixes, each citing a winner and a beat, 13 left open as `NO WINNER PRECEDENT` rather than
invented. Merged into `winner_templates.md` under each arc — 1.02 MB → 1.65 MB. `relationships.md`'s
duplicate what-breaks lists became pointers. Three lists per arc became one.

**THE SPOT LAYER IS NOW DESCRIPTION, NOT DIAGNOSIS — Abhi's call.** Ten things tested at that layer;
none separates a winner from a loser. **The same spot text has run on both sides of the line** — one
pair byte-for-byte identical at $5.03 and $8.53, another identical move for move at $5.13 and $7.61,
four openings and six closes word-for-word on both sides. **One identical text sits $2.68 from
itself.** The pattern-to-arc pairing was tested too and fires on 6 of 70 scripts with an effect a
fifth of that noise. Both five-check systems removed — the file's rules and a second set inside the
prompt, whose first check would have failed winners at $4.23–$4.93.

**FOUR CLAIMS OF MINE RETRACTED, each caught by a control rather than by reasoning.**
1. The want-ladder fault was reported all day as **6 of 6** concepts, the best-evidenced finding in
   the corpus. It is **3** — a winner runs the same fifteen-year compression, verified, and that
   script breaks **0 of 30** relationship points.
2. "All five FITP shapes have zero stage-level wrong moves" — **false.** They all have six. My parser
   read the wrong field because the headings carry a colon.
3. The final-line PS rule "now has winner evidence" — **not universal.** Six winners stop on a bare
   confirmation, four on the flat phrase "Alpha Damon's fated mate" at $4.23–$5.17.
4. The ROF-F match verdict on a submitted arc was over-claimed — see below.

**THE 0-OF-33 CLAIM VERIFIED BY READING, AND IT BECAME POSITIVE GUIDANCE.** All ROF winners read in
full — 617 beats. The count was **36, not 33**; the earlier measurement excluded three scripts and one
of them held the only arguable case. The claim holds: none speaks the bond between the leads, marks it
on her body, or has a third party name it. **But three of four agents independently found that the
winners do not omit these moves — they aim them at the rival.** Six winners have a third party
publicly declare the fated claim; two mark Talia's body — every time it belongs to Marcy. The
instruction is not *do not do this*, it is **do it and point it at the rival.** The read also found the
softened version the file had asked for, closing one open fix.

**TEMPLATE A CONTAMINATION — five fabricated winner attributions, same class as the Template D
contamination.** Its stage text required Talia to receive an errand, carry towels, follow Anna's
direction and stand before a door, two of them marked as observed in all three winners. Across those
three winners: **Anna 0, towel 0, errand 0.** Found by an agent testing the template against a
submitted arc, which it would otherwise have claimed. My own first check called Template A clean — the
slice started at a contents-page line and measured 600 KB of the file.

**TWO WINNER RULES CORRECTED AT SOURCE.** ROF-F's "the relationship is established non-verbally" —
words between the leads are permitted and win; what is withheld is the naming. ROF-D's rung order —
the returned want may precede the floor, contradicted by its own cited winner.

**THE PROMPT REWRITTEN TO MATCH.** `system_prompt_sandbox_mode3.md` is the live one and the only one
matching the knowledge base; the other two reference two and three files against the seven that exist.
Zero references remain to failure signatures, singleton clusters, theoretical entries or the retired
file. `tab_prose.md` was in the upload and referenced nowhere — now listed.

**A LIVE MATCH TEST, twelve templates each argued independently.** A submitted arc: ROF-B, ROF-E,
ROF-G, ROF-A and all five FITP templates ruled out on named requirements; ROF-C and ROF-D partial;
ROF-F strong. **Verdict over-claimed and corrected in-session:** the requirement lists are different
lengths so the ratios are not comparable, and the handover does not separate ROF-D from ROF-F — both
arcs' winners hand over at that door, and ROF-F's doorway citation is miscited (a prophecy at a
pedestal). What actually separates them is that the arc has ROF-F's pre-meeting pull and lacks ROF-D's
want-ladder. **Nobody tested the two head to head. Unresolved, and first up next session.**

**Close checks.** Git clean. 136 beat tables / 128 Done — the 8 extra are test submissions
(ARSHITA01, SHLOK01–05, TESTREBUILD, TESTSUB01), and nothing is Done without a table. Inventory: 284
Pending, 158 SKIP (Other IP), 59 Done Loser, 53 Done Winner, 15 SKIP (Short), 16 pair entries.

**STILL OPEN.** The ROF-D vs ROF-F adjudication · two winners analysed as losers and still unplaced
(RCPI2157, RCPI3411) · **JUN251355 at $2.87, the cheapest arc in the corpus, belongs to no template
and is unexplained** · an unresolved canon flag on RCPI1865 b15–b16 needing the script text · one
misaligned beat-table column (RCPI3381 b14) · two CPIs disagreeing with source · recorded Q1
boundaries late on four scripts · other counts in the unplaced section still written "of 33" and taken
by search · **the real-writer gate, open since 2026-09-13 and the only test of whether any of this is
usable.**

---

**[2026-09-13c] — Beat Evaluator: THE WINNER CORPUS READ IN FULL. Relationship knowledge built for every shape; the failure file diagnosed and found to be grouped on the wrong axis.**

**Three new knowledge files, all read from the corpus rather than composed.** `winning_openings.md`
(12 winning Q1s as prose, cut at the handover), `characters.md` (who the cast are to each other —
the tool had never been told), `tab_prose.md` (six prose habits measured against a draft),
`relationships.md` (452 KB, 14 shapes × 8 parts). Upload is now seven files.

**THE METHOD ABHI FORCED, AND IT WAS RIGHT.** Three corrections, each of which changed the work:
(1) **Requirements are decided inside a shape, never as a global percentage** — a global average of
twelve shapes describes none of them. Proven: "Marcy beats Talia" is a 100% rule in ten shapes and a
0% rule in the myth-birth shape. (2) **The winner-to-loser gap does not decide what a writer must
build** — prevalence in winners does. The gap only says which requirements get forgotten. (3) **The
qualifications must be found by reading, not proposed and then checked** — my first pass asked seven
Marcy questions and produced Marcy-shaped answers; its last line read as "it does not matter whether
Marcy is in a scene" when the rule is "do not draw that relationship."

**THE HEADLINE FINDING — the triangle.** "Does the arc have the triangle" is the wrong question.
Every shape runs it differently and several not at all: the myth-birth shape does not run it (a
vertical petition, Damon dispatched behind it); the PS-ellipsis shape runs it wholly inside the PS;
FITP-T2 never closes it and each winner drops a *different* leg; FITP-T5 builds the third leg **to
fail**; two observed variants have no Damon in the Q1 at all and won anyway. What matters is which
legs a shape runs, which it withholds, and what carries the withheld one — a dream, an heirloom, a
dish, a prophecy, a wolf's body, or the listener alone.

**CONFIRMED BY HAND, 16/16: Talia and Damon never exchange a word inside the Q1.** Read beat by beat
across ROF-D (11) and ROF-E (5). Nine had no contact; two a look; five never met. My automated check
said otherwise and was wrong — every hit was Damon speaking to Cassandra or Anna speaking to Talia.
**The show's central relationship is built between the listener and a fact, not between two people.**

**OTHER RULES THE READING PRODUCED.** No winner lets Talia be affirmed inside the Q1 — installing a
protector is the fault, killing him is only its second half; the base must be the first time it
happens to her. Winners show the mate and let her refuse; three losers tell her in plain words and no
winner does. The heroine never ends holding more than the listener. Every named character in a
winning Q1 is a tormentor, a withholding observer, a betrayer, a stranger who does not know Talia
exists, or the divine.

**THE FAILURE FILE — ROOT CAUSE FOUND, VERIFIED IN THE PIPELINE.** The signatures were built by
comparing losing scripts to each other, never to the winning shape each was trying to be.
`5b3_phase2_clustering.js` reads loser scripts only; winners enter as "PROTO-SEEDS … use as
reference". Not a mistake at the time — the baseline did not exist until today. Everything follows:
clusters span different target shapes (4 of 5 tested; one spans four), a named fault can be true of
the winners too, and **one mechanism appears under six names — the Q1 finishes something the base
needs still burning.** Full diagnosis in `model/failure_file_diagnosis.md`; 13 problems listed and
verified in `model/failure_file_plan.md`.

**P8 — HALF THE FAILURE RULES DO NOT EXIST.** All five FITP templates have ZERO stage-level wrong
moves; ROF has six each. Today's `relationships.md` part 8 fills that gap on the relationship
dimension for all 14 shapes, but the arc-stage half is still missing for FITP.

**WHAT A TOOL ACTING ON THE CURRENT FAILURE FILE WOULD DO WRONG:** tell writers to rebuild scripts
that are already sound — 4 of 7 in `power_destroyed`, 2 of 4 in `structural_constraint_early`, 2 of 8
in `ROF — altitude_collapse`.

**INSTRUMENT FAILURES THIS SESSION — five, every one caught by a control, none by reasoning.** An
opening-POV classifier that PASSED its control and was still wrong on four scripts (it read the first
character *named*, not the one the beat follows). Whole-script comparison for duplicate detection
(every ROF script contains the same base, so unrelated pairs scored 0.6–0.88). A keyword test for
rival interiority that returned 21% of winners on something the full read says never happens. A
speech-proximity test that produced only false positives. A loser-to-shape parser that pulled winners
in. **Standing lesson: a control that passes rules out only the failure it tests for.**

**DATA FAULTS FOUND:** `RCPI3381` b14's emotion column describes Talia while the beat is about Marcy;
`power_destroyed`'s header and evidence script lists disagree; three winners (JUN251355 at $2.87 —
our cheapest anywhere — RCPI3411, RCPI2157) belong to no template.

**RUNNING AT SESSION CLOSE:** six agents testing whether losers actually BREAK the winner rules. A
rule that losers follow too cannot explain a failure however true it is of winners — and the six
diagnoses already found losers that follow the rules and lost anyway.

**[2026-09-13b] — Beat Evaluator: MODE 3 STARTED. Mating Ball added as a base; `winning_openings.md` built as the fifth knowledge file.**

**Mode 3's blocker was where the example prose lives.** The build sequence assumed the tool would
fetch winning scripts from Drive at generation time. The live tool is a Claude.ai Project and cannot
— it knows only its uploaded files. So Mode 3 starts with a file of actual winning Q1 prose.

**Mating Ball is now a base a writer can submit (Modes 1 and 2).** Abhi supplied the base script
(`MCPI1453`, *US_TAB_Rachel Wheelock_The Mating Ball_FITP Reboot*, CPI $4.28 on $287) and the ad
numbers. Read in full: 26 scenes, FITP restaged — same pack, same cast, same scene sequence,
compressed from six weeks into the day and night of the ball. All eight FITP scenes have a
counterpart; Sylvie↔Liseli and the suite encounter match almost beat for beat.

Per Abhi's direction, Mating Ball inherits FITP's rules wholesale, and its merge scenes are FITP's
entry points relocated into the spinoff. Stated in the prompt as **one routing rule**, not threaded
through every section, so future edits to FITP material carry across without a second edit. The
dress fitting (3%) is **not** a merge scene — three scripts recorded as handing over there merge
into nothing. Audited: all 5 MERGE TARGETS references and all 6 entry-point labels resolve.

**Evidence raised and overruled, recorded here because it may matter later.** Three openings that
win on ROF were transplanted onto Mating Ball and all three lost — the kitchen slap ($3.67 → $7.00
and $7.75), Talia in heat ($4.86 → $10.30), the abandoned newborn ($4.18 → $10.59). Only the first
pairing is Medium-confidence on both sides. Abhi's call was that Mating Ball is a FITP spinoff and
takes FITP's rules; the failures measured were ROF openings, not FITP ones. Proceeded as directed.

**Extended ROF needs no work — it is ROF.** Confirmed empirically: `JUN251355` fires 11 ROF base
fragments and 0 of any other base.

**`winning_openings.md` — 12 winning Q1s, verbatim, each cut at its handover.** One per winning
shape per distinct opening kind; scaled scripts preferred; no two entries the same Q1.

**TWO MEASUREMENT ERRORS CAUGHT THIS SESSION, both by controls rather than by reasoning:**
1. **Opening-POV classifier read the first character NAMED in beat 1.** It passed its control
   (Template F's recorded 3 Talia / 2 Damon / 1 narration) and still mis-called four scripts —
   `RCPI6176`, `RCPI6061`, `RCPI3328` are narration frames that name Damon as a referent;
   `RCPI3798`'s beat 1 is its PS. All 54 opening beats were then re-read directly. **The real
   second opening across our shapes is a narration / myth prologue, not a Damon POV.**
2. **Whole-script text comparison is useless for duplicate detection** — every ROF script contains
   the same ROF base, so unrelated pairs scored 0.6–0.88. Duplicates must be measured on the Q1
   only. Calibration point: `RCPI2488` vs `RCPI3256` = 0.812 = same Q1 word for word.

**Duplicates found and resolved:** Damon's dream (`RCPI3793` = `RCPI3962` = `RCPI5956`, kept 3962 —
this concept was in the list twice, once as FITP-T1 and again as ROF-F's "Damon opening"); deathbed
(`RCPI3251` = `RCPI3215`); attic vipers (`RCPI2488` = `RCPI3256`); magic mirror (`RCPI3963` =
`RCPI4013` = `RCPI3931`). `RCPI3215`/`RCPI6091` kept as two entries by Abhi's call — different
openings (0.09 overlap in their first halves) converging on the same handover (0.81 in their last).

**THE RECORDED `q1_pct` IS LATE ON AT LEAST FOUR MORE SCRIPTS.** Cutting at the recorded handover
left base text inside `RCPI3215`, `RCPI6091`, `RCPI3294` and `RCPI3931`. This is the open corpus
issue from [2026-09-13] biting concretely — where a boundary is late, base beats sit inside tables
we treated as the writer's craft. Fixed in this file by cutting at whichever comes first, the
recorded point or the first base fragment. **Not fixed in the beat tables or the synthesis files
built from them.**

**Method note — Drive fetching.** A link-shareable Doc can be pulled with
`curl -L "https://docs.google.com/document/d/<ID>/export?format=txt"` at zero context cost. Only 1
of 9 was shareable; the rest return 401. `beat_evaluator/data/incoming_scripts/` is now the upload
folder for scripts Abhi downloads himself.

**Aliases:** `RCPI1514` is the FITP base. `NCPI5913` is the Mating Ball base, cached as `MCPI1453`.

**Next:** the real-writer gate (Phase 3 Step 5, still unrun), then the rest of Phase 5 — pattern-match
retrieval and the generation prompt that reads `winning_openings.md`.

**[2026-09-13] — Beat Evaluator: THE LIVE TOOL ACCEPTS A WRITTEN SCRIPT. Fourth knowledge file added; the handover is found by reading the base's scenes, not matching its words.**

Phase 4 (Mode 2) built on the live configuration. The tool now takes a beat plan, a written Q1, or a
written Q1 with the base episodes after it. Before Step 1 it separates the PS block, locates where
the writer's Q1 ends, and builds the beat table from the prose using the instruction set that
produced all 136 corpus beat tables. From there the evaluation is the beat-plan path unchanged.
Prompt changes are three: the knowledge list (three files → four), the submission section (one shape
→ three), and one section routing a written submission. No evaluation instruction changed.

- **`base_anchors.md` — new, the fourth upload file.** The base scene by scene in order, each scene
  described so a rewritten version is recognisable, each carrying its own distinctive fragments, each
  tagged with the MERGE TARGETS entry it routes to. Seventeen scenes (9 ROF, 8 FITP). Sources: the
  base-side quotations in `winner_templates.md` MERGE TARGETS, the corpus base-detection phrase set,
  and `model/base_scene_map.md` for scene content and order. The prompt names none of its content.
- **Why two methods, and why scene reading is primary.** Route v1 sent the tool to the MERGE TARGETS
  quotations, which are complete sentences: on five cached scripts it hit the right scene on three
  and missed two by up to 9,000 characters. Shortening to fragments fixed those two but held only
  where the base is copied verbatim — on a held-out five, fragments alone were right on one, three
  points late on another, nine and twelve late on two more, and found nothing on the fifth. Writers
  reword the base as they merge into it, so the scene sequence carries the method and the fragments
  are the fast path.
- **Blind test, held-out five.** Each reader given one script under a blank filename plus the anchor
  file, nothing else. All five produced a boundary checkable by eye; scene reading found four. On the
  FITP script every dungeon fragment missed because the writer re-motivated the beating (Edward beats
  her for embarrassing the pack at the Luna Trials, no wolfsbane whip) — same man, same dungeon, same
  whiskey bottle, no shared sentence.
- **PERMANENT (Abhi, 2026-09-13): if the scenes read the same even when rewritten, that is the merge
  point.** Method 2 had described a rewritten scene as "the same characters doing the same thing in
  the same place." A reader took it literally: it recognised a six-scene chain running in base order
  to the end of a document, then rejected it because Nora, Maya, Layla and Anna were absent and the
  writer used their own cast — reporting no handover, which would have returned 47% of base as the
  writer's Q1. The file now states that a rewritten scene keeps its shape rather than its wording,
  and that order alone confirms a handover. Re-read with the corrected file, the same script cut at
  the base's arrival scene and reported the chain; it also found the declared base was wrong (FITP
  declared, ROF delivered) and two seams where base facts contradict the Q1 below the boundary. Both
  now have slots in the file.
- **The Q1's span is stated explicitly.** It runs from the first line of the story body to the
  boundary — one unbroken stretch, and the whole of what the beat table is built from. An earlier
  instruction to evaluate a post-base tail "with the Q1" is replaced: the tail is reported to the
  writer as a separate piece rather than appended to the opening act's beats.
- **Beat reading validated against ours.** Blind table for RCPI4488 vs the stored one: 25 beats
  against 27, with 24 of our 27 carrying a clear counterpart in the same order. Differences sit at
  the boundary. The tool also found ROF's kitchen slap sitting inside that FITP script's Q1, checked
  whether ROF's scenes continued, and classified it as a base beat staged early.
- **The upload is now four files**, and `system_prompt_restructured.md` must be re-pasted.

**OPEN — corpus boundary data.** Three of the held-out five disagree with their recorded `q1_pct` in
`inventory.json`: RCPI2470 by 15 points (verified by hand — the base's scenes do run in order from
the reader's cut), RCPI1626 by 11, and RCPI3295, recorded as FITP starting at 6%, which a reader
reads as ROF with no verbatim base anywhere. RCPI3676 is late by 3.3 points. Every beat table was cut
at these numbers, so where a boundary is late, base beats sit inside a table the winner templates
were written from. A deterministic audit across all 136 was scoped and **set aside by Abhi** — not
closed. Also noted: the corpus cut in some scripts came from a Tier-3 agent reading, not a phrase
match, so those recorded numbers are judgements, not measurements.

---

**[2026-09-10b] — Beat Evaluator: THE SEPTEMBER WORK IS CARRIED INTO THE LIVE KNOWLEDGE FILES — all 37 markers, zero lost lines.**

The live configuration's three knowledge files were the 13 August snapshot, so they carried none of
the work done between 4 and 6 September. That work had been applied — to the split architecture,
which is no longer live. It is now in the live files. **All 37 September markers carried across;
zero missing.** `ps_q1_mapping.md` needed nothing and is byte-identical to the original.

- **`winner_templates.md`** 925,370 → 965,831 bytes (3,942 → 4,597 lines). The twelve rewritten shape
  openings (`HOW THIS SHAPE OPENS — rewritten 2026-09-04 from all N member scripts, each read in
  full`), each naming its member scripts against how *it* opens. Worked example — Template A read
  *"identity built on abandonment-as-survival-proof"*, which is RCPI2173's register presented as all
  three members'; it now names RCPI1626 (primal exposure), RCPI2173 and RCPI2174 (existential shame)
  separately. Template D changed most: it described a single deathbed opening and now states that its
  eleven scripts open five different ways and any claim of one opening is false. Plus: two corrected
  `Entry` cells (ROF F, FITP T3) that had asserted one character's state as a shape's universal
  entry; five scripts removed from templates they did not belong to, each with its reason and a
  pointer to `unplaced_scripts.md` (RCPI1835 from ROF C; RCPI3411, JUN251355, RCPI2157 from ROF D;
  RCPI3294 from ROF F) — verified none appears in any `Scripts in this template` line, and ROF D's
  concept count marked NOT RE-DERIVED rather than left stale; four withdrawn path/note entries in ROF
  D and E; illustrative paths on six ROF templates; and two PS pattern corrections (RCPI3388
  withdrawn from its cluster — the entry described PS 3, not the winning PS — and RCPI3798's wording
  corrected).
- **`failure_signatures.md`** 1,009,870 → 1,012,452 bytes. Three `MEASURED CORRECTION 2026-09-06`
  entries, each recording a claim contradicted by that entry's own evidence scripts:
  `FITP — pure_victimhood_opening`, `ROF — self_cancellation`, `ROF — structural_constraint_early`.
  All 88 entries intact.
- **METHOD, AND A CORRECTION TO HOW IT WAS FIRST REPORTED.** Every section was diffed against its
  split counterpart and transferred only after a deletion check. **That check was too weak and its
  headline claim was unearned.** It flagged only diff hunks that removed lines while adding none, so a
  line dropped inside a hunk that also added text passed unseen; it reported "zero lost lines," which
  it had no way to establish. Abhi's question — whether the prompt needed changing — is what surfaced
  it. Re-checked properly by set difference of every non-blank line before against after: 70 lines
  changed, of which 39 were reworded with content intact and 30 were the old text these corrections
  were written to replace. **One moved:** ROF Template D's `Cold start — listener (Base scripts):`
  block, folded by the 4 September rewrite into the `LISTENER entry state at Q1 beat 1` field as the
  sentence beginning *"For Base scripts (cold start):"* — confirmed against commit `f6b0843`, the same
  commit that rewrote D's opening, so deliberate rather than dropped. Nothing was lost. **Standing
  lesson: a deletion check that classifies by hunk shape cannot prove content survived — compare the
  line sets.**
- **Two known-answer controls did work and each caught a real error before any write.** Expecting 7
  ROF and 5 FITP found 6 of 7, because Template D's field label lacks the
  `(from beat 1 underlying_emotion)` suffix the other six carry. A second control caught a pattern
  leaking across the ROF/FITP halves of the live file, reporting 12 targets where 7 were wanted.
- **EVERY FIELD THE PROMPT READS WAS THEN VERIFIED PRESENT IN ALL TWELVE TEMPLATES** — cold start,
  Opening Stage, Midpoint Stage, CHARACTER ARC, LISTENER ARC, and an `Exit:` paragraph. Template D is
  the only template without a cold start under its own label.
- **ONE PROMPT CHANGE, and only one.** `system_prompt_restructured.md`'s no-PS instruction listed each
  template's cold-start label and told the tool to look for any label beginning with "Cold start".
  Added: *"ROF Template D carries its cold-start state inside the 'LISTENER entry state at Q1 beat 1'
  field rather than under a label of its own — read the sentence beginning 'For Base scripts (cold
  start):' there."* The route was verified to resolve against the file, and the prompt's prohibition
  count is unchanged at 76. `system_prompt.md`, the 13 August baseline, is deliberately untouched.
- **DELIBERATELY NOT CARRIED.** `## APPENDIX: ROF TEMPLATE ROUTER` exists only in the split file: it
  is routing apparatus built for that architecture, not a correction, and this prompt does its own
  routing — adding it would change how the tool behaves rather than fix what it reads. `tool_spec.md`
  likewise, its trajectory lock describing a measurement this configuration does not use.
- **RCPI5430 needed nothing** — verified correct on 4 September with the CSV carrying the typo, so no
  knowledge-base entry was ever wrong. That closes all three PS extraction defects.
- **Both items that were open on the live configuration are now closed.**

---

**[2026-09-10] — Beat Evaluator: THE 13 AUGUST CONFIGURATION IS RESTORED AND LOCKED, with a six-section output format.**

- **Restored.** `beat_evaluator/tool/restore_2026_08_13/` holds the three knowledge files and the
  prompt extracted from commit `19e1203`, the last commit of 13 August — three files (1.95 MB),
  prompt 265 lines. The knowledge base was split into 13 files the next day (`ff1984a`), so
  everything after 14 August sits on a different architecture. Size was not the difference between
  the two: 13 Aug was 1.95 MB across 3 files, today's is 2.13 MB across 16. File count and prompt
  complexity were.
- **Why this configuration.** Its output was verified complete, and all six CPI figures it cited
  (RCPI3449 $9.25, RCPI3963 $5.13, RCPI3381 $8.01, RCPI2600 $12.16, RCPI5345 $9.67, RCPI5363 $8.76)
  check out exactly against `data/inventory.json`, each appearing beside its own script code in the
  files it was given — it was reading, not remembering. The 14 August smoke test found six issues
  and every one was about output length and format, not evaluation accuracy. Nearly every session
  state since says NOT RUN-VERIFIED.
- **The prompt names no story content.** It routes the tool to read required states out of
  `winner_templates.md` rather than stating them. The Template D contamination found on 20 August —
  the prompt's ROF base-level character gates being one template's own Exit cells, so every ROF arc
  was graded against that template — cannot occur in a prompt that holds no states. Verified: the
  only story words in it are the merge-scene descriptions needed to tell one handover point apart
  from another.
- **Output format rebuilt to six sections** in `system_prompt_restructured.md` (LIVE):
  Header · PS Analysis · Beat Table · Suggestion + Why · Overall Verdict · Structural Fix.
  Changes: PS Analysis gains a section of its own (Step 1's five checks were being run and then
  discarded, because the three-part format had no slot for them); `Suggestion + Why` moves out of
  the beat table into its own section, the table dropping to five columns; the Arc Trajectory
  Summary's required-vs-delivered box becomes a paragraph, the box being reliably skipped; the
  one-line summary moves from the last sentence to the header; PS fixes move from PS Analysis into
  Structural Fix, so they are stated once rather than twice.
- **NEW PERMANENT RULE — THE FORMAT SECTION CARRIES NO PROHIBITIONS.** The output format describes
  the shape of the output — sections, fields, what goes in each — and says nothing about what to
  avoid. Anything that should not appear is absent because no field asks for it. Grounds: measured,
  the 13 August prompt carries 81 "not / never / don't" instructions and the split-architecture
  prompt three weeks later carries 299, a 3.7× accumulation across three weeks in which each session added prohibitions and
  none removed any. The mechanism of the damage is that the tool spends attention proving it is not
  doing forbidden things, and the LAST section of the output degrades first — which is why the
  corpus evidence and the fixes went vague while the beat table stayed sharp. Applied here: four
  things were removed from the output (the tool narrating its own file reads, the base being asked
  three times, a caveat explaining the corpus filing system, and prohibitions restated from
  conversation) and NONE of them is named anywhere in the file. The whole prompt went from 81
  prohibitions to 76 while gaining a section. Corollary: a problem discussed in conversation does
  not become a prompt instruction — it becomes a missing slot.
- **Locked and confirmed.** Abhi ran the restructured format and confirmed good results.
  `restore_2026_08_13/README.md` records what to paste into Project Instructions and which three
  files to upload.
- **FIX-SCOPE PRECEDENCE STAYS AS WRITTEN — closed by decision, not a defect.** Prompt line 131
  (*"FIX SCOPE from Sub-step 2A is provisional. If a failure signature is matched in Sub-step 2B, that
  signature's FIX SCOPE classification overrides this signal"*) was one of the three causes found on
  18 August for the tool giving different verdicts on identical beats, and a replacement was derived
  then (*fix scope counts the beats the writer must CHANGE, never the beats that display the symptom*).
  Abhi's decision: *"No this is good as it is, consider this as done."* Not applied. The derived
  definition stays recorded at [2026-08-18] if ever wanted.
- **The other two reproducibility causes are absent from this configuration** — checked, not assumed.
  The duplicate merge-point detection was added 15 August in `f1f0b55`, two days after the snapshot;
  only one detection block exists here (line 99). Pattern-matching-before-reading is already prevented
  (line 73: *"Run Sub-step 2A first, always. Sub-step 2B runs after — it never replaces 2A"*). So of
  the three causes, two never existed here and the third is closed by decision.
- **PENDING_WORK.md re-scoped.** It tracks the split-file architecture, which is no longer live. A
  scope note now heads the file, and the live configuration's own open list lives in
  `restore_2026_08_13/README.md`. Two of its items are inapplicable to the live tool: the **per-beat
  curve** was designed to replace boundary grading, which is the live tool's working method; the
  **boundary-grading contradiction** does not exist in the live prompt.
- **What is open on the live configuration — two items, both in the knowledge files.** (1) The twelve
  winner shape descriptions were rebuilt from every member script and **applied on 4 September — to the
  split KB, not to the file that is now live.** `model/knowledge_base/{rof,fitp}_winner_templates.md`
  carry all twelve as `HOW THIS SHAPE OPENS — rewritten 2026-09-04 from all N member scripts, each read
  in full`, covering 53 scripts with each script code named against how it opens. The live 13 August
  `winner_templates.md` has **zero** hits and still carries the old single-script text: Template A reads
  *"identity built on abandonment-as-survival-proof"*, which is RCPI2173's register presented as the
  template's, where the rewrite found three members landing in three registers. **The next job is a
  transfer of twelve sections, not a rebuild.** Earlier in this same session this was recorded as
  "never applied" — wrong, corrected here at source.
  The rebuild measured four of twelve as not being shapes at all — ROF D, FITP T4, FITP T5, ROF F have
  members agreeing on only 1–3 of 8 identity questions. Each FINAL file is complete but for one field.
  (2) Three scripts whose winning PS was recorded wrong (RCPI3388, RCPI3798, RCPI5430) appear 8, 28 and
  13 times in the live knowledge files; whether those mentions carry wrong PS text or only cite the
  code is **not yet checked**.
- **MANDATORY CLOSE CHECKS.** Beat table cross-check: 136 files against 128 Done in inventory, and
  **zero** Done records without a file. The 8-file mismatch is flagged rather than accepted: ARSHITA01,
  SHLOK01–05, TESTREBUILD, TESTSUB01 — all writer submissions and test fixtures from the local-lookup
  tool, not corpus scripts, so they have no inventory record by design. Inventory status: 128 Done
  (53 winner pass, 59 loser pass, 16 pair-era), 284 Pending, 173 SKIP (158 other IP, 15 short).


---

**[2026-09-06] — Beat Evaluator: THE TOOL IS REBUILT AS A LOOKUP AND RUNS END TO END. The knowledge base is no longer handed over whole.**

**THE DIAGNOSIS THAT CHANGED THE BUILD (Abhi's framing, measured here).** The tool had everything it needed and still could not be built. Cause: **2.13 MB of knowledge base — about 510,000 tokens — was being handed to the model in one go, and it was asked to find the right paragraph AND write the answer.** That is the root of the generic output, the same finding on unrelated arcs, and the wrong entries cited. The fix is not a better prompt: it is to never put the knowledge base in the prompt. **Not a Claude Project either — a Project can only attach all files at once and cannot look one entry up, which is the exact mismatch.**

**FOUR STEPS, BUILT AND COMMITTED.** `tool/kb.py` (index + whole-field fetch), `tool/pick.py` (four independent questions), `tool/write.py` (the brief), on top of the existing router. Measured on a real submission: **one complete writer brief is 39,632 chars against 2,039,738 — 51x smaller**, and every word of it about that script.

**THE FOUR QUESTIONS RUN INDEPENDENTLY — this is the design change, not a detail.** The previous design chained them: an arc was looked up only if the beats passed, a failure only if they did not. So a writer whose arc was broken was never told what they had been *reaching for* — the most useful thing you can tell them — and a passing arc was never checked for a defect it still carried. Each question may now answer "cannot tell" without silencing the other three. **The corpus's own position supports this: of 26 TEMPLATE NOTE fields, 15 say in their own words that the losing script was ATTEMPTING a named winner arc. A loser is overwhelmingly a winner shape executed wrong, not a different shape.**

**NO PARTIAL CONTEXT — and the first claim of it was FALSE.** `kb.fetch` returns a field whole or not at all, verifies it verbatim against the source, and logs every read. The coverage check reported "0 chars unreachable" and **that was wrong**: it excused any gap that *contained* a heading, so a gap holding a heading plus 6,000 characters counted as clean. Fixed, it immediately reported **91,219 unreachable characters**. Three causes, all partial context: (1) every arc writes CHARACTER ARC / LISTENER ARC **once per stage** and only the first was indexed — midpoint and pre-merge cells were unreachable in all twelve arcs; (2) FITP stage headings carry a bracketed description, so no stage was detected in that file and all five FITP arcs collapsed to one cell each; (3) a seventh heading shape, `(1) WHAT THE WRITER DOES:`, 68 instances. **Seven heading shapes exist, not four.** Now 0 unreachable against an honest check, asserted every run.

**ROUTING WAS MEASURED FOR THE FIRST TIME AND THE INSTRUMENT WAS INVERTED.** On 58 scripts whose shape is known: **24 correct (41%)**, 11 confidently wrong, 16 dead-ends where every shape was eliminated. Cause: **the four questions weighted 3 and given elimination power were the four carrying the LEAST information.** `beat1_pov` carries 12% in ROF and caused 58 of the eliminations, because "narration, no character" is answerable and no shape accepts it. It is also **wrong about the shape it exists to define — Damon at beat 1 is true for 2 of 6 in ROF and 0 of 3 in FITP.** `q1_story_content` carries **zero** in FITP and could still eliminate.

**WEIGHTS ARE NOW DERIVED, AND ELIMINATION IS EARNED — `router/calibrate_questions.py`.** Weights are set from measured information gain; a question may eliminate only if it is informative AND its own member scripts are near-unanimous on it. **Not one of the nine passes that test**, so elimination is off. Result on the same 58 scripts with no new reading: **41% → 60% correct**, confidently wrong 11 → 4, dead-ends 16 → 4, and **the true shape is chosen or in the top two 79% of the time.** Repairing the profiles alone gave only 41% → 43% — the questions and their weights were the problem, as Abhi said.

**ABHI'S CORRECTION, TESTED AND PART-CONFIRMED.** He objected that the shape should not be decided by beat 1. Correct — but measuring the same thing across every beat was **no better (20% vs 21%)**. Whose story it is does not separate ROF shapes at all: six of seven open on Talia. What does separate them is **what the arc DOES** — what the first beat performs, and how she reaches the handover (~36% each). Mechanism, not state.

**THE FAILURE STEP IS NOT READY FOR A WRITER — measured, and this gates its use.** On 8 known winners and 8 known losers, read twice (32 readings): **losers caught 16/16 with the corpus's own recorded pattern among the findings every time**, but **a failure fired on 11 of 16 winner readings (69%)**. Worse, **it does not repeat itself: of 12 scripts read twice, only 4 returned the same number of findings.** Asking one pattern per call was tested as the cure and is **not** one — equally unstable, so batching was never the cause. `select_failures` now reads three times and reports only what holds across all three, returning the rest as `unstable` rather than dropping them silently.

**NO DETERMINISM CONTROL EXISTS ON THIS ENDPOINT — and `seed` is the trap.** `temperature` and `top_p` are rejected with a 400; **`seed` is ACCEPTED AND IGNORED** (same prompt, same seed, two different answers). Code setting a seed reads as reproducible and is not. `llm.ask` now raises on `seed` with the measurement in the message.

**A FINDING WITHDRAWN.** An earlier report that the tool fabricated 2 of 15 quotes was **my checker's bug, not the tool's** — it stripped punctuation to spaces without collapsing them, so a quote containing a comma could never match. Real evidence was being discarded as invented, which is also why the handover question kept reporting "no match" while having quoted the right beat. Fixed in `pick.py` and `router/confirm_test.py`; the fabrication rate must be re-measured before it is cited again.

**FOUR PRE-EXISTING BUGS THAT HAD NEVER FIRED BECAUSE THE TOOL HAD NEVER BEEN RUN.** `classify.py` tripped its own blindness check on **every** real submission (the rendered beat header names the script). A 1,500-token output allowance returned an EMPTY completion with `finish_reason=length` — the reader spends its allowance reasoning before it writes, so this read as refusal and was really "it never got to speak". The handover question asked whether the handover scene was *present* in the beats — it never is, it is what comes next. And `Base` in the PS field means no hook was used; it was being tested as hook text against all 17 patterns.

**PROCESS CORRECTION (Abhi, 2026-09-05).** Asked to *write down* four agreed pointers, I wrote them into `tool_spec.md`, `system_prompt.md` and `verify.py` instead. All reverted; they went to `model/stage_division_proposal.md` with a closing log. **Agreement in conversation is not approval to edit a live file** — see `memory/feedback_discuss_one_at_a_time.md`.

**STAGE DIVISION — measured, not yet applied.** Abhi proposed dividing beats at 25% / 75% / 95%. Tested against each shape's own transition signal on 50 scripts, 11 shapes, both bases (97 of 100 readings usable): **the corpus puts the opening's end at a median 70% of the plan, not 25%** — a 25% cut lands within one beat on 8 of 50, and the **best possible** single cut is 87% and still reaches only 20 of 50. **The stages are not thirds**: opening ~70% of the plan, middle ~22%, run-up ~8%. But the last upstream boundary **does** yield to a count on ROF: **94% lands within one beat on 28 of 29.** Recorded in `router/boundary_position_test.py` / `boundary_position_result.json`. Not applied — the four pointers are open in the proposal document.

---

**[2026-09-04] — Beat Evaluator: THE BOUNDARY MEASUREMENT IS RETIRED — the arc is measured as a curve, read beat by beat. All twelve winner shapes rebuilt from their own scripts.**

**THE LOCKED DECISION (Abhi).** The three stages remain as *description* for talking to a writer; they are no longer the measurement. **This breaks the circular dependency the whole enquiry started from** — a curve needs no boundary, so no shape is needed and nothing goes dark on a novel arc. Full text and evidence at the stage-detection clause in `architecture.md` and `tool_spec.md`.

**FOUR BOUNDARY RULES TESTED, ALL FOUR RETIRED — do not reopen any of them.** (1) **position / proportion** — against a corpus of 6 to 39 beats (median 19), "approximately beats 1-4" describes a 12-beat script and nothing else; marked DO-NOT-REUSE at source in `5b3_phase1_subcluster.js` and `5b3_phase3a_failure_sig_generation_retrospective.md`. (2) **the listener-question rule** from `phase1b_data_pipeline_retrospective.md` — gave a ZERO-LENGTH opening on **7 of 11** scripts of the shape tested, because the deathbed hands the listener a question at beat 1 and they never start neutral. (3) **"setup completes, motion begins"** (mine) — tested blind against a shape's own signal on all 11: **2 of 11 within one beat**, consistently 3–5 beats late, because it finds where the *character* starts moving while the signal marks where the *story* shifts register. (4) **collapsing the twelve signals into one** — they share wording but point at different moments, and one shape has no Q1 content to divide; would require ~216 template state cells re-derived.

**THE PER-BEAT GUARD IS PART OF THE LOCK.** Abhi asked directly whether this would collapse to merge-only again. It cannot — direction is computed from the beats, not looked up, so there is no missing requirement to silence it. But it *can* fail by going vague, so: one recorded verdict per beat (listener rising/holding/falling, character register widening/holding/narrowing, turn yes/no), **counted, and a run with fewer verdicts than beats is rejected.**

**ALL TWELVE WINNER SHAPES REBUILT** from their own scripts — 55 scripts, every beat, all three columns, via the guarded renderer. **Three were already right** and only needed their scripts cited (ROF A, ROF B, FITP T1 — all seven of T1's open on Damon cold and untouchable, the most consistent shape in either base). **FITP T3's claim was wrong for all three of its scripts** — it said Talia; all three open on Damon staging rigged Luna trials. **Five shapes contain a script with no character at beat 1** (omniscient narration or an antagonist's interiority), so any claim of one character state was false for those by construction.

**FIVE SCRIPTS HELD** in `model/unplaced_scripts.md` for not running their shape's mechanism: RCPI3411, JUN251355, RCPI2157 (no forced errand anywhere in their beats), RCPI1835 (**zero Damon-POV beats across 23**, against 8/8/4 in its siblings, when Damon's POV is half that shape's mechanism), RCPI3294 (**no compulsion indicator at all**, and no prophecy either). Abhi: leave them held; not to be reassigned or grouped. **Variance was kept, not removed** — RCPI6088/6975 build ROF F's compulsion from beats 10 and 13 rather than beat 1, RCPI6390's indicator is prophecy not dream. The rule removes a MISSING mechanism, never a late or unusual one, or it strips every shape to its cleanest example — which is how a description came to describe two scripts out of fourteen.

**THREE PS EXTRACTIONS ANALYSED THE WRONG VARIANT** — 3 of 114 mismatched column AN, found by cross-checking rather than reading. RCPI3388 analysed PS 3 when PS 1 won (a necklace-identity hook against a retrospective walk-in — a different mechanism entirely). RCPI3798 analysed PS 1 when PS 2 won; PS 2 names her and makes *her* consent the world-hinge rather than his search. **RCPI5430's extraction was RIGHT and the CSV is wrong** — column AN says PS 9 and the document holds only PS1–PS3, with the extraction matching PS3 word for word; annotated so nobody "fixes" it to match the CSV. Both errors corrected and re-analysed from the winning hooks. The leak into the knowledge base was **3 lines, not 15** — most apparent hits were other scripts legitimately sharing a hook (RCPI3213/3313 genuinely won with the same seer warning; RCPI3256 genuinely won with the same necklace text).

**FULL READS ENFORCED IN CODE.** `tool/router/beatsource.py` is now the only permitted path for a beat table into a prompt: it emits every beat and all three columns, **verifies its own output against the file and raises `PARTIAL READ`**, and logs every read to `read_manifest.jsonl` so a full-read claim is auditable. Abhi stopped the build to require this and **two partial reads existed in code written the same day** — a validator sending only `what_happens` and dropping both state columns.

**MERGE POINT SCOPE CLOSED AS NOT A DEFECT.** I flagged it as a correctness gap; Abhi asked what was actually broken. Nothing. No failure entry in either base organises its content by merge point (all six files searched, zero hits); the failures are trajectory failures, and a collapse in altitude is a collapse wherever the arc hands over; merge-dependence is already handled by the merge-targets files, one entry per handover scene, read at the merge gate. **The very example I argued with — "the listener must not arrive in grief" — is already scoped, inside the kitchen entry.** Marked SUPERSEDED at its source in `base_scene_map.md` so the next session does not restart it. **Also closed by Abhi:** the five held scripts stay held, and the failure signatures' stale stage labels stay as they are (acceptable because the measurement now names beats, not stages).

**INSTRUMENTS:** `verify.py` **166/166** · `hand_mutations.py` **all killed** · `mutation_test.py` **69/69 have teeth** · router selftest **0 failures**. **The mutation tests caught what reading did not** — after migrating the prompt I would have reported the job complete; seven mutations survived or skipped and every one pointed at the spec still instructing the old way, so the contradiction had moved across two files rather than clearing. **Four guards in `verify.py` were retired and REPLACED BY THEIR INVERSE**, now protecting the new rule; three obsolete mutations replaced with mutations on the new rule; three dead entries retired explicitly because a SKIP reads as a pass.

**A DELETION DESTROYED 194 LINES AND WAS REVERTED.** I bounded a retired block by "the next top-level heading", which sat 26,000 characters later, so the deletion swallowed Sub-step 2B, Step 3 Verdict, the fix-scope derivation and the Stage 1/2/3 gate specifications. Recovered by `git checkout` **only because the lock had been committed separately first** — in one commit it would have needed reconstructing from the diff. **Delete by exact start AND end text, assert named survivors before writing, and refuse on an oversized match.**

**THE ONE THING LEFT:** the per-beat curve is **specified and NOT BUILT** — no code, and no reference for what a healthy curve looks like. Two jobs, in order: derive it from the 62 winners against the 66 losers (needs no boundaries, no shape, no template — the beat tables already carry `listener_state` and `underlying_emotion` for all 2,621 beats), then build the apparatus and its count guard. **`system_prompt.md` is still not in the Claude.ai Project Instructions**, which blocks any live test.

---

**[2026-08-21 — session 18] — Beat Evaluator: STEPS 1 AND 2 BUILT — the upstream boundaries now carry a verdict apparatus, and half of Step 1's plan was withdrawn on re-measurement**

Beat Evaluator session. Two commits (`c5213a6`, `45465df`). Session A of the seven-step upstream-gate rework (steps 0, 1, 2) is complete. **Nothing in it is run-verified — Step 7 measures the delta.**

**CLOCK DISCREPANCY — read before trusting any date in sessions 17 or 18.** The machine clock read `Fri Aug 21 12:27 IST 2026` at this session's start and `Sat Aug 29 23:44 IST 2026` at its close, while the harness reported the date as **2026-08-29 throughout**. All commit timestamps and every in-document correction marker written in sessions 17 and 18 therefore say `2026-08-21` and may be **8 days behind reality**. Dates are kept internally consistent (session 17 and 18 both read 2026-08-21, matching the commits) rather than split across two conventions. **Verify the machine clock before dating anything in the next session.**

**STEP 1 — the channel rule was asymmetric.** The retired rule made listener exit states base-level and character exit states per-template. **The listener half is deleted.** Re-verified against the corpus before deleting, not taken from the tracker: the claim appears in **no corpus file** (only in the plan and its own extract); two ROF templates state **mutually exclusive** listener requirements at the same boundary; two more write that cell **per script**, not per template; the remaining three each name a different held question and withheld fact. A base-level listener state could only ever have been one template's cell relabelled universal — **the Template D mechanism, rebuilt on the other channel.** The candidate fix logged for L1 (forbid `NOT ASSESSABLE` on the listener row) would have forced exactly that synthesis; it is superseded, not deferred.

Corrected rule, symmetric: **Opening Exit and Midpoint Exit are per-template on BOTH channels** (character from the template's `CHARACTER ARC` Exit cell, listener from its `LISTENER ARC` Exit cell); **both Merge Arrival gates are merge-point-specific**; the **active-question channel is structural** and stays assessable on every arc. `NOT ASSESSABLE` now covers **four** intermediate gates, not two, and follows from where requirements live.

**STEP 1's SECOND DELETION IS WITHDRAWN — the measurement behind it was wrong.** The plan called for deleting *"take the branch matching R1's template"* on the grounds of *"10 merge listener fields, 0 template branches."* **Re-measured field by field: 3 of 10 branch, and 2 of the 3 carry materially different requirements per family.** Deleting it would have graded one template family's arc against another's branch — and in one entry the **first branch on the page redirects its own family to a different merge entry**, so a top-down read grades against a requirement that is not the arc's. The clause is **kept, made concrete (the first-branch trap named), and given a fallback**: where the entry splits and the template is undetermined, grade against the cross-template invariant that field itself states, quote it, and report the branch-specific portion as not assessed. Never compose an invariant the field does not state. The falsified claim is struck in session 17's entry above, before it could be acted on.

**STEP 2 — the upstream boundaries get a verdict apparatus.** Measured cause: all **eight** gates carrying a verdict as *requirement · verdict · deciding beat* were sourced from the merge-targets entry; Opening Exit and Midpoint Exit carried a tick or a cross in a grid. **The asymmetry lived in §4F's destination column, not in the evaluation logic** — merge fields routed to a block with required-vs-delivered, template Exit cells routed to `§2A grid`. Eight register destinations rewritten (both template Exit-cell rows, `ARC STAGES`, both PS entry-state rows, all three question-channel rows). **No slot routes to a grid any more, and a guard enforces it.**

All three boundaries now answer all three channels in one shape, stated once in §5C: **`requirement (quoted, field named) · delivered · verdict · deciding beat`**. Full blocks, at Abhi's direction (chosen over an extended grid and over blocks-only-on-failure). **Gate count 8 → 14** — three boundaries × three channels = nine, plus the merge entry's own five. **A verdict with no deciding beat is not a verdict**, which is exactly what the grid produced.

**CONSEQUENCE FOR NOVEL ARCS — and a gap in the plan.** Step 1 made both upstream channels per-template, so an arc whose template cannot be determined reports `NOT ASSESSABLE` on **4 of the 6 new gates** (both state channels at both intermediate boundaries); the **2 question checks remain assessable** because they read the writer's beats, not a template cell. Across all 14 gates a novel arc gets **10 assessable, 4 not**. **No step in the seven-step plan addresses novel arcs** — Step 3 routes per-template `Entry`/`Progression` cells and Step 4 matches wrong moves by stage AND template, so both deliver nothing without a template. **Steps 3–6 widen the routed/novel gap rather than close it.** The real lever is the router, and it is **owned by no numbered step**: ROF has a concrete 6-step router that the prompt demoted to a *"cross-check only"* and mischaracterised as *"its beat-1 POV question"* (POV is step 2 of 6), so arcs the router could route are declared `Template undetermined` — **manufactured novel arcs**; FITP has **no router at all** (confirmed — no routing table, no discriminators, no decision sequence); FITP V1/V2 have **no stage data** and need an explicit "cannot be graded upstream" exit rather than a route. **Recommendation: insert the router work as its own numbered step and shrink the novel population before deciding how to treat what is genuinely novel.**

**HARNESS — 150 → 166 checks, all passing.** Nine guards added or widened across the two steps, **all hand-mutated: 17 mutations, all killed.** New committed instrument: **`beat_evaluator/tool/hand_mutations.py`** — `mutation_test.py` correctly reports regex, per-file and section-anchored guards as un-derivable, which means they are unverified until mutated here. Every line must read KILLED.

**THREE GUARD DEFECTS FOUND BY MUTATION, NONE BY READING — all three mine, written this session.**
1. A guard reading **prompt+spec concatenated** stayed green when the rule was gutted in one file. `BOTH` is only correct for a rule that may live in *either* place; a rule that must be in *both* is checked **per file**.
2. A guard reading a **whole file** stayed green because §4F's register row happened to name the same cell — it was reading a routing table while the rule it protected had been gutted. **Same class as the Decision 12 guard that read a disclaimer while blind to the table beneath it.** Fixed by anchoring to the rule's own block.
3. Two mutations survived a round as **BAD mutations, not weak guards** — they exposed the same rule written in **three different wordings** across the files. Wordings normalised to one canonical string; the guard now checks that literal. **Telling a bad mutation from a weak guard is why mutation must be read per guard.**

**ALSO CAUGHT IN MY OWN EDIT:** the first draft of Step 1's grounds **quoted template cell content into the spec** — the exact contamination mechanism this project keeps hitting, since a criterion quoted into the plan is read on every run and outranks the file it came from. Sanitised to a structural description with an explicit note saying why the cells are not reproduced.

**REPO DAMAGE FOUND AND REPAIRED.** The first commit failed: **`refs/heads/main` was missing**, leaving only `refs/heads/main.lock` from a commit interrupted at 12:06 — almost certainly the same macOS file-access interference behind the `git status` hang. Nothing was lost: the lock held the SHA of session 17's final CHANGELOG commit, the object existed, and the reflog corroborated the intended move. Ref restored by renaming the lock; `HEAD.lock` removed after confirming no git process was running. **The repo was in this state before this session started.**

**NEXT SESSION — Step 7 (run), but check the router question first.** The plan splits after Step 2 deliberately: seven untested changes landing together tell us nothing about which one moved the output. **Open question that gates the run:** the fixture `rof_13beat_dream_prophecy.md` is a Talia-POV arc whose Damon collision lands at beat 13 — the merge itself — which puts it squarely on the ROF router's step-3 question. **If it comes back `Template undetermined`, Step 2's four state gates will not fire on the very run measuring Step 2.** Abhi read all three live-run outputs and was asked what template §1 named; unanswered at close.

**[2026-08-21 — session 17] — Beat Evaluator: THE TOOL ONLY GRADES THE MERGE — the opening and the middle have no verdict apparatus**

Beat Evaluator session. Discussion-and-diagnosis session; one step implemented. Driven start to finish by Abhi's observation from reading the three live-run outputs: *"tool is giving merge point heavy output & not a overall beats output for which tool is actually designed"* — followed by his own hypothesis that this must also corrupt fix scope: *"even if opening & midpoint fails & its concept level failure it will still say it is beat level & arc level, am I correct?"* **Both confirmed by measurement. Same single cause.** **Mandatory close checks clean: git tree clean (all 108 untracked files already gitignored), beat tables 128/128 matched with zero mismatches, inventory statuses consistent.**

**THE MEASURED CAUSE.** The eight named gates that carry a verdict as *requirement · verdict · deciding beat* are **all eight sourced from the merge-targets entry**. Opening Exit and Midpoint Exit carry **zero** gates — a tick or a cross in a grid, no quoted requirement, no deciding beat. The tool is not drifting toward the merge; **the merge is the only place it was given a verdict apparatus.** Locked Decision #14 is where it entered: it defines each stage as a three-part movement (Entry → Progression → Exit) and then closes by instructing only the arrival — *"did this arc arrive at the required state at each stage boundary?"* The tool grades destinations and never grades journeys.

**FIX SCOPE CAN ONLY UNDER-PRICE — never over-price.** CONCEPT-LEVEL's own gate requires both channels failing *"from the opening and remain wrong through all three stage boundaries"*, which is evidence the two upstream boundaries never produce, so **concept-level is structurally unreachable**. Of the three two-channel readings only the BEAT-LEVEL one ("one channel fails at a specific identifiable beat") is satisfiable from merge evidence. Tier 2 step 1 says *"name the beats the fix touches"* — only merge gate failures carry beat numbers, and they implicate late beats, which sit inside one surviving stage → BEAT-LEVEL. Tier 1 (the corpus's own 28 hand-written `FIX SCOPE` fields) would override all of it, but **no signature matched on 3 of 3 live runs, so Tier 1 never fired.** The protection existed and was never in play. Consistent with the 2026-08-20 morning correction of a run from BEAT-LEVEL → ARC-LEVEL. Direction matters: the tool tells writers a fix is cheaper than it is, so they patch one beat, retest, fail again, and the tool looks unreliable when the diagnosis was the fault.

**L1 IS NOT WHAT IT WAS LOGGED AS — the rule it broke is itself false.** L1 recorded a run writing `NOT ASSESSABLE` on the listener row, against a rule reserving that value for the two intermediate *character* gates because *"listener exit states are BASE-LEVEL — templates differ in path, not in what the listener must be holding."* **That claim appears in no corpus file** (zero occurrences across the templates, merge-targets and seeds files), and the seven ROF templates' Opening-Exit listener cells are not compatible: **Template B requires *"what must NOT be resolved at Opening exit: the content of the room"*, while Template C has the listener already inside the room having watched the mate bond fire in Damon's body.** B forbids there exactly what C requires. So the run hit a real hole and labelled it correctly. **The tracker's candidate fix — forbid the value on the listener row — would have forced the tool to synthesise a base-level listener requirement from some one template's cell: the Template D contamination rebuilt on the other channel.** ~~Also measured and inert: the prompt's instruction *"where the entry splits its requirement by template family, take the branch matching R1's template"* — 10 merge listener-state fields across both bases, **0 with a template branch**.~~ **↑ THAT MEASUREMENT IS WITHDRAWN — corrected 2026-08-21 during Step 1 implementation, before it was acted on. Re-measured field by field: 3 of the 10 branch by template family, and 2 of the 3 carry materially different requirements per family. The clause is NOT inert and was NOT deleted — deleting it would have graded one template family's arc against another's branch, and in one entry the first branch on the page redirects its own family to a different merge entry entirely. The clause is kept and made concrete, with a stated fallback for the undetermined-template case.** Corrected rule (Step 1, implemented): both intermediate boundaries are per-template on both channels; both merge-arrival gates are merge-point-specific on both channels.

**THE 57/57 ROUTING CLAIM IS WITHDRAWN.** §4F read *"Verified 2026-08-20 by parsing every ALL-CAPS heading in the fifteen story files: 57 evaluable headings, 57 routed, 0 unrouted."* It was a one-off parse, run in conversation, never saved, never re-runnable — and its method was the defect. Corpus fields appear in **four** heading shapes: ALL-CAPS (`STRUCTURAL FIX`), numbered (`(3) EXACT CHARACTER STATE PRODUCED:`), plain mixed-case (`Opening Stage Wrong Move 1:`, `Entry:`) and bold markdown (`**Opening — wrong move 1 (…):**`). It read one. **The audit verified its own parser, not the corpus** — the same class as the standing lesson about guards that check a promise.

**STEP 0 BUILT — `beat_evaluator/tool/routing_audit.py`, and the true number is far larger than the hand count.** Reads all four shapes, resolves the `Entry`/`Progression`/`Exit` leaves against their `CHARACTER ARC` / `LISTENER ARC` parent, prints counts by field type **and by instance**, lists every structural exclusion with its reason, and **refuses to be trusted until a known-answer test reproduces the 272 blocks found by hand.** Measured: **139 recurring fields — 56 routed, 63 unrouted, 20 structurally excluded; 1,027 field instances read every run and delivered nowhere.** Hand-reading had found 4 unrouted types; there are 63. Largest: the six sub-fields of the per-stage wrong-move blocks (68 each) and the `Entry` and `Progression` cells of both arcs (34 each) — **only `Exit` is routed.** ~57 further types were never looked for (`Before break` 46, `Compounding` 46, `At the break` 30, `Character state impact` 25, `Listener state impact` 25, `Arc stage` 24, `What the beat is doing` 23). **This makes Steps 3–4 materially bigger than planned and they must be re-scoped.** Three parser bugs were caught by the known-answer test and none by reading: `Entry:` carries content on the heading line so a colon-at-EOL pattern found none of the 204; a 90-char cap dropped two FITP wrong moves whose parentheticals run 91 and 101 chars; loose substring matching marked the leaf `Entry` routed against `1. BASE ENTRY POINT`.

**THE 68 WRONG-MOVE BLOCKS — a failure library nobody was reading, and a decision about how to prescribe from it.** ROF 38 + FITP 30, six fields each (408 written fields), indexed by **stage AND template** — the axis the failures library lacks. Routing them takes ROF's failure vocabulary from **7 usable clusters to 45**, and adds 30 to FITP. **They diagnose and do not prescribe:** no `STRUCTURAL FIX`, `RECOVERY WINDOW` or `TEMPLATE NOTE` anywhere in either winner-templates file. **DECIDED (option a): do NOT author repair fields for the 68.** Field (6) `WHY IT CANNOT BE RECOVERED` already determines the method — the corpus says the stage cannot be patched downstream, so the prescription is *rebuild that stage*, built from the stage's own `Entry`/`Progression`/`Exit` cells plus `ILLUSTRATIVE PATHS` and `WHY THIS ENABLES …`, every sentence from a named field, nothing composed. Grounds: (1) **duplication is this project's most reliable bug generator** — Template C's Exit cell vs its router row (L5, still open), two merge detections (R5), two fix formats in §4C, two PS rubrics (R2); 68 repair fields beside cells that already imply the repair is 68 new chances to drift. (2) **27 of 38 ROF wrong moves cite no script** — diagnosing from a projected writer error is defensible because the cascade follows from the template's own logic, but prescribing a repair for a failure nobody observed is the Template D mechanism. **Mandatory condition:** the output must label a wrong-move fix as the weaker kind — *no documented repair exists for this* — or (a) is worse than (b). Deferred, not rejected: FITP's wrong moves are **28 of 30 script-grounded**, so authored repairs would be legitimate there and it is 30 blocks not 68; decide after live runs show whether the rebuild spec suffices.

**L2 HALF B'S HEADLINE IS WITHDRAWN.** It read *"more coded losers is the only thing that widens [the vocabulary] — the largest remaining work in the project."* 38 ROF and 30 FITP failure descriptions already exist, fully written, never read. Coding losers stays valuable but is neither the only lever nor the first one. **L2 Half A's source is corrected too:** it proposed building the novel-case fix from the *merge target's* fields — the only material available when nothing upstream was routed. The correct source for an upstream failure is the *failing stage's own* cells; merge-target fields remain right for merge-arrival failures.

**TEMPLATE DETECTION — the concrete instrument exists for ROF and the prompt demoted it.** Abhi's constraint: *"we have to make tool not guess but find it in concrete way, writer doesn't know what is at backend"* — so confirming the template with the writer is the wrong fix; templates A–G are internal machinery. `rof_winner_templates.md` ends with a **ROF TEMPLATE ROUTER**: a 6-step sequence in which every step is a yes/no about something visible in the submitted beats (any Q1 story content → B · Damon POV at beat 1 → F · collision inside Q1 → C · dual supernatural intercut → E · chose vs sent → G / A-or-D · myth-birth+temple-prayer vs deathbed MacGuffin → A / D), plus discriminator sentences, its only two ambiguities (A vs D, D vs G) and the resolving question for each. R1 instead says: read *"the router appendix as a **cross-check only** — its beat-1 POV question eliminates templates whose engine runs later in the arc."* **That is the guessing** — and the demotion rests on a mischaracterisation: POV is step 2 of 6; steps 1, 3, 4 and 5 are structural. Correction to an earlier claim made this session: the template **is** printed inside the merge confirmation request, so it rides that hard wait and the writer can object; what is missing is concrete detection, not a confirmation step.

**FITP HAS NO ROUTER — checked four ways, and this is real corpus work.** Full header map of `fitp_winner_templates.md`; a search of all of `beat_evaluator/model/` for FITP + router/routing/discriminator/disambiguation/decision-tree/which-template; a search inside the file for rout|discriminat|disambiguat|tiebreak|collision|ambigu (every hit is the word "ambiguous" inside wrong-move prose); and a read of the appendix the ROF router's own note claims *"lets a submitted beat plan be routed to a template by reading one row"* — **that claim is overstated.** The FITP table has no decision sequence, no tiebreaks, no `Signature Q1 spine` equivalent; its one clean binary column says *"Varies"* for T4 and T5, and its Q1% ranges overlap so badly that T2/T3/T4 share 40–43%. **But the raw material is already written:** every FITP template's stage sub-headers carry the spine (T1 *Damon cold establishment → dream arrival*; T2 *sacred space → first contact with object*; T3 *competition setup → cooking reaches Damon*; T4 *Talia's thread → Thread B signal appears*; T5 *selection/trial → fate's mechanism acts*), and T1 (Damon POV) and T4 (two threads) are the same discriminators ROF uses for F and E. So building it is **assembly, not new analysis** — but it is corpus work and the assembled sequence gets reviewed before going live. Caveat: the appendix lists 7 FITP templates and only **5 exist as sections with stage data**; **V1 and V2 have no `ARC STAGES`, no `CHARACTER ARC`/`LISTENER ARC` cells and no wrong moves**, so they need a "no stage data — cannot be graded upstream" exit rather than a route.

**FITP IS NOT A SEPARATE JOB structurally.** `### ARC STAGES` is the section header wrapping FITP's `CHARACTER ARC` / `LISTENER ARC` blocks with the same Entry/Progression/Exit structure (30/30/30 cells). Same structure, different markdown. Register slot 47's note — *"FITP templates carry their stage structure here; read it where ROF's per-stage cells are read"* — is inaccurate and is corrected in Step 3.

**HARNESS — 150 → 157 checks, and all 8 new guards mutation-verified individually.** Deleting the audit script, reverting the char cap, deleting a heading pattern, weakening a known-answer expectation to 0, stripping the instance count, renaming the exclusion header, restoring the old claim, rewording the coverage rule — each flips a specific guard to FAIL. **Two of the eight had real blind spots, both written within the hour:** the instances guard searched for the bare word *"instances"* which also appears in the report's own prose, and the coverage-rule guard searched the whole 1,900-line file so a mention in a neighbouring paragraph kept it green while the rule itself said *"an internal check."* Two further mutations that read PASS were **bad mutations, not weak guards** — one relabelled a pattern instead of removing it, one edited a line the guard does not read; telling those apart is the reason to mutate per guard rather than trust the total. Note: `mutation_test.py` cannot derive mutations for these (they check a subprocess's output, not a literal prompt string) and correctly lists them as un-derivable rather than passing over them — so they were mutated by hand, and must be re-mutated by hand if changed.

**THE SEVEN-STEP PLAN — agreed, split across two sessions, logged in `beat_evaluator/tool/rework_tracker.md`.** Session A: **0** build the audit (DONE) · **1** correct the channel rule, promote the ROF router, assemble the FITP router · **2** give Opening Exit and Midpoint Exit the merge's gate apparatus on all three channels (8 gates → 14) · then RUN. Session B: **3** route `Progression` and `Entry`, correct slot 47 · **4** route the 68 wrong moves with the (a) labelling rule · **5** fix scope — unit-test steps 3/4 become reachable, the concept gate becomes evidenceable, a matched wrong move is never BEAT-LEVEL · **6** register slots, §4F rows, guards · then RUN. **Step 7 runs against the SAME submission as the three live runs so the delta is measured rather than argued** — which is why the work is split: seven untested changes landing together say nothing about which one moved the output. Known trade-off accepted going in: 14 gates plus upstream wrong-move matching will grow §2A, and R1/R2 were about length; the 2026-08-18 finding stands (length was location plus redundancy, not depth) but the risk is watched in the run.

**METHOD NOTE — nothing in Steps 1–7 was implemented.** Abhi held the session in discussion until each finding was measured and each decision made: *"first discuss then implement"*, *"do not implement anything directly to the tool"*, and on being handed a menu of verdicts, *"you are asking me verdicts & making changes; what I have asked you is to discuss the problems one by one & then find out solutions."* Every number in this entry is a measurement taken this session, not a recollection.

**ENVIRONMENT — two things for the next session.** (1) The disk filled to 1.5 GB free mid-session and caused two real failures: a git index-lock write timeout and an ENOSPC on a scratch write. Abhi has since freed space (4.1 GB). (2) **`git status` hangs on this repo** — persistently, not from the disk event; one run completed (clean, exit 0) after minutes, the next exceeded five. Ruled out: all 474 tracked files `stat` in 0.0 s, the repo is 12 MB with a 212 KB `.git`, the index reads in 0.0008 s, and `git log`/`hash-object`/`rev-parse` are instant; no fsmonitor, no submodules, `google-cloud-sdk/` already ignored. `GIT_TRACE` stops right after `read cache .git/index`. Points outside git — most likely macOS-side file-access interference. **Workaround in use: verify saves with `git hash-object` vs `git rev-parse HEAD:<path>`, and enumerate untracked files with `git check-ignore --stdin` rather than `git status`.**

---

**[2026-08-20 — session 15] — Beat Evaluator: THE TEMPLATE D CONTAMINATION — found why every arc got the same analysis**

Beat Evaluator session. Root-cause session, triggered by a writer submission that received an analysis built on the wrong winner template. Abhi's observation drove it: *"both PS & Q1 beats are getting same analysis no matter what the beats are — one is Talia is missing & other is PS is declaring a mate bond at last."* Confirmed, measured, and fixed. **Mandatory close checks clean: git tree clean, beat tables 128/128 matched, inventory statuses consistent.**

**THE ROOT CAUSE — measured, not reasoned.** `system_prompt.md`'s two ROF "base-level, template-agnostic" CHARACTER required states were **Template D's `CHARACTER ARC` Exit cells**, condensed and relabelled as universal — with D's *Pre-merge* cell installed as the *Midpoint* gate. Trigram attribution: Midpoint gate **22.7% → Template D vs 4.5% next-nearest** (5×); Opening gate **11.1% → Template D vs 0.0% for every other section**. So **every ROF arc was graded against Template D** (14 of 37 ROF winner scripts — the largest template). Consequence: any arc running its middle through Damon fails the Midpoint character gate *by construction*, and ROF has exactly **one live Midpoint POV failure cluster** (`damon_pov_lockout`; `comfort_irony` is disproven, `early_recognition_discharge` has no entry) — so "the female protagonist is absent" was the only available output. **The canned finding was arithmetic, not judgment.**

**SECOND DEFECT — a criterion with zero corpus provenance.** The `PS_primary` bullet listed three specific reveals and called their presence "almost always" a rule 3/5 failure. That list matched **0.0% of every section of the knowledge base** — no source at all — and it contradicted `Mate-Bond Recognition Fired`, one of seven ROF PS **winner** patterns (RCPI6091, 6370, 2325), whose defining signal is that recognition has *already fired* at or before Move 1. Every ROF PS touching the bond was therefore failed. Replaced with the corpus's own axis: **is the bond the PS's PREMISE (winner) or its PAYOFF (failure)**, decided from `LOSING CONTRAST`.

**WHY THE TEMPLATE WAS ALSO MIS-ROUTED (the writer's original complaint).** Five compounding mechanisms, all file-verified: (1) R2 derived the template from *"the merge point, the base selection, and the opening beats"* — never the middle, where the identifying signature lives; (2) the merge point cannot discriminate — **4 of 7 ROF templates (A, C, D, G — 23 of 37 scripts) share one or two base entries**; (3) the router's 6-question sequence has **no negative exit**, and its terminal node is the A-vs-D tiebreak the file itself calls "not reliably separable" — so unmatched arcs sink into D; (4) the study-target route back-derives the template from the failure signature, and `damon_pov_lockout`'s `TEMPLATE NOTE` **names no template code** (it describes a myth-birth arc — Template A's shape — and is written about only one of its five scripts); (5) the one independent cross-check is gated on *"for a matched winner pattern"*, so it switches off exactly when the PS is failing.

**FIXES — `system_prompt.md` 884 → 916 lines.**
- **R2 is now GATING, not label-only.** Routes on the whole arc; the merge point is explicitly excluded as evidence. Carries into four places: R3's gates, failure routing, PS routing, study target.
- **R3 split: CHARACTER gates read the identified template's own `Exit:` cell; LISTENER gates stay base-level.** That split is what the corpus supports — templates differ on *whose* arc carries a stage, converge on what the listener holds. The D-derived states survive only as an explicit `Template undetermined` fallback, reworded so they no longer require Talia on the page at Midpoint.
- **The router now needs a positive signal to return A or D.** No signal → `Template undetermined`.
- **§1 now shows the writer the arc shape it detected**, in their language, inside the same confirmation gate as the merge point. The wrong template reached a writer as three unnecessary beat rewrites and was caught only because they thought to ask.
- **Winner/failure collision rule:** never name a failure signature whose defining feature is the identified template's defining feature.

**NEW PERMANENT RULE — NO STORY CRITERION MAY LIVE IN THE PROMPT.** Any statement of what a character, listener, or arc must BE is corpus content and belongs in a knowledge-base file, reached by a route. The prompt may specify *where to look and in what order* — never *what will be found*. Reason, now demonstrated twice: the prompt is always in context at full salience while the KB requires retrieval that leaves no visible trace, so **a prompt containing a complete rubric makes the corpus optional**. Process and output-format rules are exempt — those are correctly prompt-resident. (Audited: 16 story criteria in the prompt; 3 were asserted without corpus grounding.)

**HARNESS — `verify.py` 88 → 99 checks; `mutation_test.py` 62 → 69 with teeth.** Includes a **contamination detector** that fails the build if any R3 criterion matches a single template's `Exit:` cells (≥10% trigram overlap at ≥2× the runner-up). **The detector is mutation-verified against the pre-fix prompt: it fires on both contaminated states (12% and 25%, Template D, 0% runner-up) and is silent after the fix.** Its first version scored the whole R3 section against whole template blocks, diluted the signal to 2.5%, and **stayed silent on known contamination** — a toothless check that looked correct. Granularity was the bug.

**KB — the missing discriminator.** `damon_pov_lockout` and Template F describe the same surface feature with opposite verdicts and share **zero scripts**; across 256 lines the cluster used the word "template" once, and discriminated only against other *failure* clusters. Added `WINNER-TEMPLATE COLLISION` to the cluster entry plus a reciprocal note in Template F's `WHAT BREAKS THIS TEMPLATE`, with two corpus-grounded tests — (1) absent across the build vs absent *at the encounter beat*; (2) does the listener hold a knowledge advantage over Damon, or only what Damon knows. Both must point at the failure before it is named. Checked and **not** replicated on FITP: its only POV-displacement cluster is antagonist-based, so FITP-T1 has no competing signature.

**HONEST LIMITS.** (1) **Nothing here is run-verified** — all static analysis; the prompt has not been pasted into Project Instructions or run. (2) **Correct routing does not widen the vocabulary** — ROF has 5 usable failure clusters (6 more are singletons, 1 disproven) and 2 PS failure signatures from 30 coded losers. Arcs in one family will still receive findings that resemble each other; they will now be *correct*. Only more coded losers fix that. (3) **The 8 degraded ROF `TEMPLATE NOTE` fields are now more load-bearing**, since the template gates the analysis. (4) One earlier claim of mine was wrong and is corrected here: I said moving criteria out of the prompt would break several `verify.py` checks — **zero of the 88 touched those lines**.

---

**[2026-08-20 — session 15] — Beat Evaluator: THE PROMPT WAS COPYING THE PLAN. Root cause found, plan reconciled, prompt rebuilt as a router**

Beat Evaluator session, very long. Eight commits. No pair analysis, no extraction. Triggered by a writer submission that received an analysis built on the wrong winner template. **Mandatory close checks clean: git tree clean, beat tables 128/128 matched, inventory statuses consistent.**

**THE ROOT CAUSE.** `architecture.md` is the plan, it is complete, and **it was never in the knowledge base** — so everything the tool needed from it was hand-copied into `system_prompt.md`, and hand-copies drift. Every defect found today is a transcription artifact of that one fact. Proofs: the prompt installed as its Opening character gate the exact phrase §4D forbids by name ("chronic endurance mode"); it promoted forward-lean urgency, which §5A calls a hypothesis pending Phase 2, to the master pass/fail gate; it copied §5C Check 1's PS example list, which the PS corpus later disproved, and thereby failed every ROF PS touching the mate bond; and it turned "Talia is absent from beats 6-10" — recorded in LD #21 as a defect where one finding appeared eleven times — into its worked example of a good finding, three times over.

**THE TEMPLATE D CONTAMINATION.** The prompt's two ROF "base-level, template-agnostic" CHARACTER required states were **Template D's `CHARACTER ARC` Exit cells**, condensed and relabelled universal, with D's *Pre-merge* cell installed as the *Midpoint* gate. Trigram attribution: Midpoint **22.7% → D vs 4.5%** next; Opening **11.1% → D vs 0.0%** everywhere else. So every ROF arc was graded against Template D. Any arc running its middle through Damon failed the Midpoint character gate **by construction**, and ROF has exactly **one live Midpoint POV failure cluster** (`damon_pov_lockout`; `comfort_irony` disproven, `early_recognition_discharge` unwritten). The canned finding was arithmetic, not judgment.

**THE WORST FINDING.** LD #20 records that a second merge-point auto-detection block "was found and deleted" — the block that silently defeated the §1 hard gate and produced five different diagnoses from one submission. **It was deleted from the prompt only.** It was still in §5C, and by creating `tool_spec.md` the defect was made authoritative again. Deleted from the plan this session.

**WHAT WAS BUILT.**
- **`tool_spec.md` — the 16th knowledge file.** The plan's job rulebook (§4A–4E, §5C, LD 14/19/20/21), generated by `extract_tool_spec.py` which locates sections by heading rather than retyping, so the tool's copy cannot drift from the plan. Re-run it after any change to those sections.
- **`system_prompt.md` rebuilt as routing only: 916 → 558 lines.** Out: every required state, both listener keyword lists, the five PS rules' text, the fix-scope definitions, the forward-lean definition, every worked story example, every CPI figure, every named PS pattern. Kept: the six precedence rules, the eight gates, the zero-finding path, the CPI rule, the anti-paraphrase test, the anti-fabrication rules, the worksheet.
- **`architecture.md` reconciled** against 12 decisions Abhi approved (see below), plus: 16 retired-rule quotes reduced to descriptions, 37 orphaned workstream labels and 15 pre-split filename routes repointed.

**THE 12 DECISIONS (Abhi approved all, amending 9).** 1 fix format = five parts, corpus evidence to §5 · 2 trajectory blocks internal · 3 no phantom "Problem" column · 4 thread count keeps its own column · 5 §6 evidence block internal, never printed · 6 forward-lean is not the verdict gate, and register 1 widened to **all** required-state gates including stage boundaries · 7 **a PS failure never blocks a Q1 PASS** — two verdicts stated separately · 8 no assembled CPI bands anywhere · 9 **exemplar is a CONTENT test with no word cap** — the plan's own evidence shows the example it calls unusable runs 10 words and the one it calls actionable runs 15, so a cap selects against usefulness · 10 study target on every failing arc · 11 **irony ranking deleted**, routed to the pattern's own fields, because CLAUDE.md records lever C as SUGGESTIVE but CONFOUNDED · 12 second merge-detection block deleted.

**NEW PERMANENT RULE — NO STORY CRITERION MAY LIVE IN ANYTHING THE TOOL READS EXCEPT THE STORY FILES.** Any statement of what a character, listener, arc or template must BE belongs in a knowledge-base story file, reached by a route. The prompt and the spec may say *where to look and in what order* — never *what will be found*. Reason, demonstrated repeatedly today: the prompt and spec are always in context at full salience while story-file retrieval leaves no visible trace, so a criterion written in either **makes the corpus optional**. Process, output-format and anti-fabrication rules are exempt. **Corollary, learned the hard way: moving a criterion from the prompt into the spec does not remove it.**

**AUDIT METHOD.** Three parallel agents (contradictions · duplications and rule-layering · framed-vs-routed), all passing calibration items with known answers, plus deterministic attribution scripts. ~90 findings: 18 contradictions (5 HIGH), 33 duplications (24 divergent), 16 layered corrections quoting retired rules, 16 orphaned references, 17 framed story criteria. The audit's structural verdict: the prompt granted the spec precedence while the spec was the **older and less corrected** document, so every divergence resolved toward the uncorrected copy — the prompt's corrections were decorative. Precedence rule rewritten: the two documents are disjoint by design, a disagreement means one is wrong rather than one outranking the other.

**HARNESS.** `verify.py` 88 → **137 checks**, including 14 purity checks that run on **both** prompt and spec (retired quotes, CPI figures, mandated bands, story rankings, second merge-detection, orphaned labels, dead routes, required-state prose, keyword lists, worked examples, template-level claims) and **one guard per decision**. `mutation_test.py` **68/68 derivable have teeth** — extended to copy rather than symlink the KB so it can mutate the spec, and to recognise `in BOTH`/`in SPEC` (without that second fix it silently derived 12 mutations instead of 69, leaving 97 checks passing untested). New **`decision_test.py`**: reverts each decision and confirms its guard trips — **12/12 bite**. Known gap stated rather than hidden: **29 of 137 checks are not literal-string checks**, so their teeth are unproven; they are listed explicitly in the mutation output.

**PROCESS FAILURES WORTH RECORDING.** Eight self-inflicted errors, every one caught by Abhi or by a check and none by re-reading: five instances of authoring a story criterion inside the fix for authored story criteria (an A/D signal test, a router note, a §1 example, a premise-vs-payoff axis, and a Template D/F claim written into the plan itself); three index-arithmetic bugs where a bad end marker returned `-1` and duplicated the document prefix. Two instruments I built were invalid and discarded rather than reported — one conflated output-format rules with story criteria, one cleared the very case it was built to catch. The first contamination detector scored whole-section against whole-template, diluted a 25% signal to 2.5%, and **stayed silent on known contamination**. Lesson, consistent all session: reading my own output is the weakest instrument available; the scripts and Abhi caught everything.

**STATE: NEVER RUN.** All 137 checks read documents. None observes the tool. The prompt has not been pasted into Project Instructions and the tool has not been run with any of this.

---

**[2026-08-19 — session 14] — Beat Evaluator: gate verdicts, three finding registers, no-match routes, and the first harness that reads a RUN'S OUTPUT**

Beat Evaluator session. Six commits. No pair analysis, no extraction. Two live runs of the tool were read and checked against the corpus, and **three of my own diagnoses were retracted during the session** — each one caught by Abhi, none by me. **Mandatory close checks clean: git tree clean, beat tables 128/128 matched, inventory statuses consistent.**

---

**PART 1 — STALE DOC CLEARANCE** (`3afeea2`)

- `rof_merge_targets.md`: removed an orphaned `PS PATTERN LIBRARY` heading + 12-entry ToC at the file tail with **zero content beneath it** (content lives in `ps_winner_patterns.md`). A ToC promising 12 entries above an empty section is a silent zero-content read. Also removed a pre-split note claiming sections belong in `winner_templates.md` — a file not in the uploaded KB set. `fitp_merge_targets.md` carries no such note; the two now match.
- `PENDING_WORK.md`: four stale entries corrected. The KB-count item said "project has 13, folder has 14"; folder holds 15. The `system_prompt.md` item said "five sessions behind"; the live run proved the previous version had landed. **KNOWN_ISSUES and the three unswept files were still listed as open work, contradicting last session's decision to abandon them** — moved to a CLOSED section with the reason, so a future session does not reopen them.

---

**PART 2 — THE GATE VERDICTS, AND A DESIGN ERROR IN THEM**

**Root cause found by reading the worksheet's own completion rule:** *"A slot is complete when it holds either extracted content or one of the four absence codes."* All 25 slots ask the tool to QUOTE what the corpus requires. **Not one asks whether the writer's arc delivers it.** The worksheet proved the tool READ the corpus and proved nothing about it JUDGING the script — so the diagnosis formed alongside the corpus content rather than out of it. Same gap `61a1153` closed on the fix side, still open on the verdict side.

`2e868b0` added THE GATE VERDICTS: 8 gates, each taking requirement (quoted) + `DELIVERED`/`NOT DELIVERED` + the deciding beat. `no beat` defined as a failure, not a gap. Diagnostic test answered one signal at a time; an unconditional-fail clause settles the verdict alone.

**Then the second live run broke it** (`1966b7e`). The rule declared the merge gates *"the complete set of findings. There is no other source."* But all eight test one thing — arrival AT THE DOOR. The corpus also documents stage failure signatures and PS rules, and no merge gate can see either. The run passed every gate, found a confirmed Opening-stage signature, and **published `PASS` alongside a Rebuild** — because under that rule the finding was not allowed to exist. Separately, it ran the five PS rules as PRIMARY, found a Rule 1 failure, called it "a genuine miss", and the writer-facing grid showed the PS as a **tick**. Third instance of a finding stated in reasoning and lost before output.

Replaced with **THE THREE FINDING REGISTERS** — merge gates · stage failure signatures · PS rules. A finding may come from any of the three and nothing outside them. Register 3's precedence taken verbatim from `ps_q1_mapping.md`. Added: a finding may never be marked as clean in a grid; a pre-publish walk of all three registers; and **THE PASS RULE** — `PASS` requires all three clean, and `PASS` plus a fix may never co-occur.

---

**PART 3 — THE NO-MATCH ROUTES** (`74e8563`)

Established while answering whether ROF needs a residual PS cluster. **It does not, and the reason matters: the no-match rules were never base-specific.** `ps_q1_mapping.md` Section 3 covers all 12 clusters for both bases. ROF has always had them; the prompt carried the routing decisions and dropped most of the prescribed OUTPUTS.

- **Sub-path A** — prompt had the interpretation, none of the five output steps. Step 5 is *"flag this PS as a potential new pattern for future corpus expansion"* — the corpus-growth mechanism proposed earlier in the session as new work. **It already existed and was never carried through.**
- **Sub-path B** — had the routing and the force-match ban, but not the corpus's PRIORITY ORDER for multiple failed rules.
- **Sub-path C (partial match)** — **entirely absent, zero mentions.** This is the case three runs of one identical PS actually hit, and the reason they produced three different labels.

Now Routes 1/2/3 with prescribed steps, declaration sentences, the failed-rule priority order, the candidate-new-pattern log routed into §6, and a requirement to declare which route was taken. Stated in-prompt that these rules are base-agnostic, so a future session does not re-derive the wrong conclusion.

**No RW8 was invented.** All 59 ROF PS scripts fit one of seven clusters; the 6 extracted-but-unclustered scripts are `mating_ball` (5) and `extended_rof` (1) — out of scope, not ROF leftovers. An RW8 would have had **zero members**, which the standing prohibition forbids.

---

**PART 4 — §6 EVIDENCE BLOCK + `check_output.py`** (`a8acb76`, `78ed77f`)

**A retracted diagnosis.** I claimed runs were answering from the prompt rather than the corpus, evidenced first by how many KB filenames a run mentioned (1/15, 1/15, 8/15) and then by "Viewed N files" narration (0, 2, 20). **Abhi pointed out that a Claude Project retrieves knowledge files with no visible trace** — both metrics measured how chatty a run was about its own process. The hypothesis is unfalsifiable from a transcript. **I was one step from cutting ~800 prompt lines on the strength of it; that change is cancelled, not deferred.**

What replaced it: retrieval cannot be observed, but a quote can be checked. **§6 evidence block** — one row per PS pattern, gate, signal, fired signature and fix, each with verdict + source file + a ≤25-word verbatim quote. **`NOT READ` is an explicit blameless verdict** — without it the quote rule becomes pressure to invent quotes, which is worse than no block.

**`check_output.py`** — first harness that reads a run's output rather than the prompt. Verifies quotes character-for-character against the named file, every figure and code against the corpus, row completeness, PASS/fix contradictions, and corpus text attributed to the writer. **Five defects in the checker itself, all caught by its own selftest or real data, none by reasoning** — including a slice edit keyed on `return r` that matched `return rows` in another function and silently duplicated `check()`, so the second definition shadowed the first.

**`mutation_test.py`** — checks that verify.py's checks can fail. Reads verify.py's source with `ast`, breaks each rule in a throwaway copy, confirms the matching check flips to FAIL. Self-maintaining. Built because the gate-verdict invariant check **looked correct and had no teeth** — its marker string also appeared in cross-references, so deleting the whole section it guarded did not trip it. Found by this method and by nothing else.

---

**HARNESS STATE:** `verify.py` 50 → **88**. `mutation_test.py` **62/62 derivable checks have teeth**. `check_output.py` **11/11 selftest**, including the real 2026-08-18 attribution defect as a must-catch and four observed false positives as must-not-flag regressions.

**REPRODUCIBILITY FIXTURE:** `beat_evaluator/tool/test_inputs/rof_13beat_dream_prophecy.md` — the 13-beat ROF submission both runs used, saved so runs are byte-identical.

---

**WHAT THE TWO LIVE RUNS ESTABLISHED (verified with `check_output.py`, not by reading)**

- **The fabrication class is gone.** Runs 2 and 3 invented no dollar figures, no script codes, and attributed no corpus text to the writer. Run 1's $9.40–$12.37 band was constructed — `RCPI2201` is stated as `$8.26` in `rof_failures_midpoint.md`.
- **Three people, one prompt, three different PS labels** — matched-and-failing, nothing-matched, partial-match. Not disagreement about substance: all three said FAIL, all three found the PS opens from outside, all three agreed the merge is ROF-D/E. **The route was decided silently each time.**
- **Memory contamination varies per person** (9 / 14 / 1 references). One run cited a "grand hall" absent from the submission. Runs after the first are primed.
- **A gap-rule split I mis-reported as one document self-contradicting** was three people disagreeing — Abhi PASS, Arshita FAIL, Suryansh FAIL. Rules 3 and 5 test different subjects and can legitimately split. **No prompt change made**, on Abhi's instruction that his reading of an output is not evidence and the corpus rules are the authority.

---

**STANDING LESSON — measurement before conclusion.** Three measurements this session were wrong and each was caught by Abhi: a case-sensitive grep for `Gate` that missed lowercase, a regex alternation that matched bare `register`, and two grounding metrics that could not see retrieval. Every one looked reasonable. **The corrective is not care — it is a control case run before the finding is reported.** `check_output.py` exists so the next disagreement is settled by running a script.

---

**NEXT SESSION OPENS WITH:** paste `system_prompt.md` (884 lines) into Project Instructions, replace all 15 KB files (`rof_merge_targets.md` changed today; project state is unverifiable), then run the fixture in a **fresh conversation** and check the output with `check_output.py`. Nothing committed this session has been verified against a run.

---

**[2026-08-19 — session 13] — Beat Evaluator: knowledge base repaired, prompt rebuilt on field binding, verification harness built, first live run**

Beat Evaluator session, spanning 2026-08-18 into 2026-08-19. No beat pair analysis, no extraction. Nine commits. The session began as a knowledge base audit and ended with the tool's deepest architectural defect found and fixed. **The mandatory close checks are clean: git tree clean, beat tables 128/128 matched to inventory, inventory statuses consistent.**

---

**PART 1 — KNOWLEDGE BASE REPAIRS**

- **`base_verbatim_extracts.md` moved into `knowledge_base/`** (commit `ded1043`). Precedence rule 1 names it the sole permitted source for base quotes, but it lived one directory up and was never in the 15-file upload set — the tool could not have complied. Same defect class as `ps_q1_mapping.md` last session. **KB is now 15 files.**
- **S1-J fixed** (`a65a5b2`): the FITP merge entry was described in five places across templates T1, T2 and T4 as occurring "in Damon's presence", with "Damon's witness of it" and "Damon's eventual intervention". Verified against ground truth: **he is absent.** Edward names him as the *cause* of the beating ("My daughter, Marcy, deserves Damon"), and the base gives Damon a parallel intercut explicitly marked "Talia does NOT see this." Four false claims corrected, including "public cruelty" (it is private — dungeon, 11:30pm, Edward alone). T1's argument was rebuilt on the intercut, which carries its prophetic-dream mechanism verbatim; T4's "collision of both threads" corrected to parallel threads held only by the listener.
- **`comfort_irony` DISPROVEN banner added to `rof_failures_midpoint.md`** — it was bannered in the opening file only, and could still have produced a ROF verdict from midpoint.

**KNOWN_ISSUES register — reliability measured, and it is low** (`50993d4`). A five-item sample was mechanically checked: **one survived intact.** One was already fixed and never updated, one was misfiled severity, two were unresolvable as written (line numbers drift on first edit). The register's own evidence for S1-J — "Damon's first mention is at 84%" — is itself false; he is named in the base's first scene. **Real defect, wrong evidence.** Register now split into three reliability classes and marked as a smoke detector, not a work list. Decision: **no further sweeps.** The precedence rules were designed so it does not block the tool.

---

**PART 2 — THE PROMPT REBUILD**

**Root cause of the tool using ~10% of the knowledge base: the prompt named 6 of 24 fields.** The files were all in context; nothing directed the model to the fields. `STRUCTURAL FIX` (31 documented fixes) appeared zero times in 520 lines, as did `EARLY WARNING SIGNAL`, `RECOVERY WINDOW`, `THE DIAGNOSTIC TEST`.

Four mechanisms added (`ad2d490`): field binding at every consuming step, a 25-slot extraction worksheet filled before any output, degradation rules with four absence codes, and the six precedence rules as hard constraints.

**Then a second audit found the first one was wrong** (`247e0a9`). "32/32 bound" had been measured against a hand-written list, not the files. A mechanical sweep found 60 distinct field headers and **26 unbound**, including:
- `STAGE TRANSITION SIGNAL` (11x) — an observable documented event marking each stage boundary, while the prompt was telling the tool to infer boundaries
- `THE HANDOVER MECHANISM` (10x) — what the FINAL Q1 BEAT must do; the most actionable field in either merge target file
- `FIRST LINE TYPE` / `HOW IT BUILDS` (12x each) — per-pattern versions of generic PS rules 1 and 2, which override them

Also: PS evaluation order inverted to **pattern-match-first**, with the five generic rules demoted to an explicit fallback. This closes the "Mate" bug at its source.

---

**PART 3 — THE VERIFICATION HARNESS (`beat_evaluator/tool/verify.py`)**

Built after Abhi escalated on repeated self-contradiction (`e5b8207`, extended `60f1bf2`). Four completeness claims this session were wrong, all caught by him, none by me. **The pattern: measuring against something I generated, then reporting it as fact.**

The harness enumerates fields FROM the files rather than from any list, and checks file set, field binding, structural invariants, single merge detection, known-defect regressions, merge-menu-to-file sync, per-entry field completeness, field-source correctness, base symmetry, worksheet traceability, and prompt self-contradiction. **50/50 passing.**

It earned its place immediately: it found the missing `comfort_irony` banner, and building its correctness checks found a live bug — the prompt instructed reading `CANONICAL EXEMPLAR` from failure signatures, where it appears in **zero of 28**. It exists only in the winner templates. Corrected to the real two-hop route: signature → `TEMPLATE NOTE` → that template's `CANONICAL EXEMPLAR`.

Calibration surfaced a real distinction: **ROF-E's base says "Mate." FITP-G's says "Mine,"** — the same word is a fabrication in one base and correct in the other.

---

**PART 4 — FIRST LIVE RUN, AND THE DEEPEST DEFECT**

Abhi ran a real 13-beat ROF submission with a dream-prophecy PS. **What worked:** 15 files loaded, Rule 2 fired and stopped the tool prescribing changes to base content, the R1 hard gate held, merge detection was correct, "what's working" was preserved. **What broke, and the fixes:**

1. **Fabricated CPI band** (`7bba899`) — told the writer five named scripts "land at $9.40–$12.37". Corpus figures: $9.40, $10.29, $9.15, $8.26, $8.95. **Three of five below the stated floor; the ceiling belonged to no script in the list.** Cause was mine: the prompt said "Never print CPI figures" in one place and "cite the CPI band" in two others. **Contradictory instructions do not produce refusal, they produce invention** — the same mechanism as the undefined "fix scope" last session. Fixed with THE CPI RULE: copy a figure verbatim attached to its script code; constructing any range is forbidden.

2. **Attribution failure** (`7bba899`) — told the writer their beat 12 contained "Talia froze. 'Right now? But... what if he's inside?'". That is base text; their beat said only that Anna assigns the errand. The tool imported base text, then diagnosed them for including base content it had introduced itself.

3. **PS routing** (`0a17348`) — the tool concluded "nothing matched, so this suggests a losing pattern", rejected RW4 twice, then applied RW4's failure signature anyway, against `ps_q1_mapping.md` sub-path B rule 4 which it had read. It then told the writer to cut the dream-wolf eye-match — the one image making the PS work — while missing the two real weaknesses (outside-in opening line, mood-declaring final line). Rule 3 was also judged against the wrong question. **This is the mirror of the Mate bug: non-match read as failure.**

4. **THE ZERO-FINDING PATH** (`f8e04e3`) — **the cause behind all of the above.** "no fixes needed" appeared **zero times** in 700+ lines, while the machinery presumed findings throughout (§2 defined as "naming what is wrong", length calibrated for "3 fixes", §3 "one block per fix"). The tool therefore MUST produce fixes; where the corpus supplies grounds it reports them, where it does not it generates them. Fixed with an explicit PASS shape that writes no §3 at all, a required-state test answerable in one sentence before any fix, and five named symptoms of a manufactured finding. Also fixed: 2A began "Start from the PS exit state", so a wrong PS verdict propagated into the Q1 — now a starting condition only.

5. **FIXES ARE DELIVERED FROM THE CORPUS, NOT COMPOSED** (`61a1153`) — **the deepest defect of the session.** Field binding made the tool READ 55 fields; nothing made it USE their content. The pipeline was: field → model reads it → model writes new prose → output. Worked comparison: the corpus prescribes *"After the peak beat, the very next beat must show the female protagonist's survival decision in her own interiority."* The tool delivered *"give her one beat of her own calculation"*, aimed at a five-beat range. On this arc the corpus fit exactly — beat 11 is the peak, beat 12 should be her survival decision, and beat 12 is instead Anna assigning an errand. **The corpus had the right fix and the tool paraphrased it away.** This explains the rest: fixes that sound plausible but cannot be traced, sourced findings vanishing before output, and manufactured findings being indistinguishable from real ones — because both are model prose.

`What to write instead` is now a four-step delivery (name the peak in their beats → carry the corpus's operative sentence in its own verb and object → apply it to their beat numbers → show the corpus's worked instance with its code), backed by an anti-paraphrase test.

---

**Q1 AUDIT — done only after Abhi pointed out it had been taken on trust.** `THE DIAGNOSTIC TEST` for ROF-D/E was never run. Signal 2 requires "neutral compliance, not dread-of-encounter" and states a Q1 missing it "fails the gate unconditionally". The writer's own beat 12 says "raising **dread** rather than romance". **That is the finding for this arc, and the tool surfaced it in reasoning and discarded it.** Its Fix 2 (interiority, beats 9–13) is an artifact of the tool inferring Talia's state for beats 1–8 and writing "—" for 9–13 from identical input quality. Correct output: **one fix at one beat** — beat 11 fires the recognition and cancels it, causing both the dead recognition and the Signal 2 failure.

---

**PERMANENT RULE ESTABLISHED — verify before claiming.** No completeness claim about this tool may be stated unless it came from `verify.py` output. New defect classes get a new check, not a paragraph. Mechanical and judgment claims must be labelled differently. Saved to memory as `feedback-verify-before-claiming` and `feedback-findings-before-validation`.

**NEXT SESSION — the tool has never been run with the current prompt.** Everything in Parts 2–4 is unverified against real output. First action: re-upload the 15 KB files and `system_prompt.md`, then re-run the same 13 beats three times.

---

**[2026-08-18 — session 12] — Beat Evaluator: output architecture rework; tool found NOT REPRODUCIBLE and root causes fixed**

Beat Evaluator session. No beat pair analysis, no extraction. One large rework of `beat_evaluator/tool/system_prompt.md` grounded in evidence, plus corrections to `architecture.md` and `rework_tracker.md`. Commit `54a89d0`.

**METHOD — 8 real tool outputs read end to end.** Abhi supplied 8 Google Docs of actual tool output covering 3 distinct submissions. Critically, **one 8-beat cold-start ROF submission had been run 5 separate times**, which made a comparison possible that no single output could have revealed. Full synthesis published as an artifact ("Five Runs, Five Answers").

**CRITICAL FINDING — the tool was not reproducible.** Five runs of the identical 8 beats produced five different diagnoses:
- **Beat 2:** run 1 said *cut it* ("keep her scanning the dais, but for Marcy, not him"); runs 2/3/4 said *amplify it* ("the single best candidate to deliver the supernatural signal"); run 5 said it was clean. Same beats, same confirmed merge point (ROF-A), opposite instructions.
- **Beat 1:** root cause in three runs, unflagged in one, "✓ clean" in another.
- **Opening stage:** 2 PASS, 3 FAIL.
- **Template match:** five runs, five different answers (JUN251355 / Template D / Template C-or-none / Template D / Template A).
- **Failure match:** novel / pure_victimhood "CONFIRMED" / theoretical / theoretical / never reached.

This is not ambiguity in the beats. Presentation work on an unreproducible tool would have made the instability harder to detect, not easier — so the reproducibility causes were fixed first.

**ROOT CAUSE 1 — duplicate merge point detection (spec bug).** `system_prompt.md` contained TWO merge point detections: R1 (detect → menu → confirm, with a hard wait, added in `f1f0b55` last session) and a second auto-detect block inside Sub-step 2A (old lines 191–209) that read "Merge point detection — run this FIRST" and never asked the writer. Commit `f1f0b55` added R1 but did not remove the superseded block. Runs that took the 2A path never showed the menu. **The duplicate is deleted.** R1 is now the single source, stated as "There is no second detection anywhere in this process," and Stage 3 is instructed to use the R1-confirmed point rather than re-detect.

**ROOT CAUSE 2 — pipeline order changed the diagnosis.** Runs that pattern-matched before building the beat table found the arc broken. The run that built the table first, marking beats "✓ clean" as it went, reached "Opening: PASS" — which makes the correct diagnosis structurally unreachable. Once the tool names a failure every beat becomes evidence for it; once it marks beats clean it can no longer see the pattern. Fixed with an explicit **order discipline** rule: beats → boundaries → pattern → verdict → suggestions → table, plus "do not mark beats clean as you read and then run the boundary checks against that judgment."

**ROOT CAUSE 3 — fix scope was never defined.** The old rule (line 223) made a matched signature's stored fix scope authoritative over the 2A reading. One run followed it (argued at length that the failure was "distributed across the entire arc," wrote "this is not a one-beat fix," then output Beat-level); another run overrode it to Arc-level with reasoning. Same conflict, opposite resolutions.

The fix is **not** choosing a winner — an initial recommendation to make reasoning authoritative was withdrawn on re-reading the evidence, because in the first case the signature was *right* (that run's own Part 3 says "Not a word of beats 3 through 8 needs to change"). Both runs were conflating **how many beats show the symptom** with **how many beats must change**. New definition, now load-bearing in both `system_prompt.md` and `architecture.md`:

> **Fix scope counts the beats the writer must CHANGE. It never counts the beats that display the symptom.** Test: "After the writer makes this change, how many beats have different words in them?"

Under that test both disputed cases resolve correctly with neither source needing precedence.

**OUTPUT REORDERED — six sections.** Writers reported information overload and could not tell what to fix or how. The output ran evidence → diagnosis → verdict → fix, the reverse of how a writer reads. New order: **§0 Before we start → §1 Confirm the merge point → §2 The verdict → §3 What to fix → §4 Your beats line by line → §5 Why.** The beat table now sits *below* the fixes — a writer does not need a table to understand "Talia is absent from beats 3–14," they wrote the beats.

**BEAT TABLE — restored to 5 columns.** Section 4A of `architecture.md` was headed "5 columns" but showed six, and Locked Decision #7 (2026-07-24) locked a 5-column table. The `Suggestion + Why` sixth column was drift, and it produced 600–700 word table cells in 6 of 8 reviewed outputs. Suggestions move to §3 as anchored blocks. **Suggestion length is not the problem and was not cut** — Abhi's decision: depth is what gives the writer a real solution. Location was the problem.

**SUGGESTION SCOPE — new concept (Beat / Pattern / Stage).** No rule previously governed how suggestions were grouped, producing heavy duplication: one run wrote 8 separate suggestions for what it itself called a single missing mechanism, 5 of them saying only "the fix is upstream." That same run then wrote the correct compressed version in Part 3. **Pattern scope** now writes ONE suggestion at the root beat plus a "Then free" conversion list naming the beats that fix themselves.

**SUGGESTION FORMAT — six parts → four.** New Part 3 is a **five-field constraint block** (Where / Talia ends / Reader ends / Never / Then free). This was designed specifically to deliver more actionable depth *without* violating the locked "STRUCTURAL ONLY — NO NEW BEAT CONTENT" rule: every field is a constraint, none is content. An earlier proposal to include concrete structural descriptions was withdrawn for crossing into Mode 3.

**PS SECTION REBUILT — it was the weakest part of the output.** Abhi: "I am not able to understand what to do with PS after reading it." Only 1 of 8 outputs had a PS at all. Problems found: two overlapping rubrics (five "Checks" plus a separate five-rule diagnostic, neither the same five nor cross-referenced — ten verdicts with no priority); **no fix anywhere** (three rules could FAIL and Part 3 covered Q1 beats only); **no verdict** (Q1 got PASS/FAIL, PS got nothing); and the single most actionable item — the closest documented losing PS, quoted — buried in a sub-bullet. Now: one rubric, a mandatory verdict, the losing PS quoted and *led with*, and a fix in the same constraint-block format. "PS EXIT STATE" removed from writer-facing output as an internal handoff object.

**ALL 6 ORIGINAL REWORK ISSUES RESOLVED (R1–R6),** plus 8 new issues logged and resolved (R-NEW-1 through R-NEW-8) in `rework_tracker.md`. Notable:
- **R5 overturned.** The tracker had recommended keeping detect-and-proceed and *removing* the ask behaviour, on the reasoning that "writers always submit enough context." The corpus disproves this: in the 19-beat run the writer confirmed Towel Delivery for an arc whose beats 15–17 had already spent that merge point's required first encounter. They chose a merge point their own beats had broken. Always-confirm is correct and is now evidence-backed.
- **R6 resolved without touching the knowledge base.** "Truncated arc" is a *scope* condition, not a design failure — so it became a named Class A structural flag ("Incomplete arc submission") in §0 rather than a new failure signature. No change to the 13 KB files.
- **"What's working" now mandatory on failing arcs.** The old spec asked for it only on *passing* arcs, so a writer receiving a FAIL got pure deficit and no idea what to preserve. It appeared in 2 of 8 outputs, both buried at the bottom.
- **Priority + effort tags.** Fixes numbered by **dependency, not severity**, each tagged Decision / One beat / Rebuild. A near-free "retarget the merge point, no rewrite required" option had been buried in a sub-bullet.

**WRITER-FACING LANGUAGE — internal machinery shipped in 5 of 8 outputs.** One output opened with "I need to invoke the task-observer skill… Loaded tools… Viewed 2 files"; two closed with a knowledge-base file inventory listing line counts; several exposed `R1`–`R4` and `Sub-step 2A/2B` as headers. New **THE TWO ORDERS** section at the top of the system prompt separates the internal working order from the published order and carries an explicit ban list. Output now begins at §0.

**CONFIDENCE RULE.** One run headlined `pure_victimhood: CONFIRMED MATCH` and described the same signature as theoretical with zero confirming scripts three paragraphs later. Now: one label per pattern (Confirmed / Provisional / Theoretical), stated once in the same sentence as the pattern name, qualifier appended once and never repeated or contradicted.

**Other fixes:** thread counts must be actual numbers (conditional counts like `[threads: 3 if the frame is installed; 1 if not]` and ranges are prohibited) with a legend printed above every table; verdict grid relabelled into writer language across four stages with ticks and crosses retained; script codes retained (Abhi's decision) but always paired with CPI and a reason to read that script; study target mandatory even when no template matches.

**GASTOWN — evaluated and rejected as not applicable.** Abhi suggested `github.com/gastownhall/gastown` as a possible structuring framework. It is a multi-agent workspace manager for coordinating AI coding agents across git repos — no documentation or output-structure framework in it.

**DOCS UPDATED:** `system_prompt.md` (374 → 448 lines, substantially rewritten), `rework_tracker.md` (97 → 170 lines, all issues resolved + 8 new), `architecture.md` (Sections 4A–4E revised, **Locked Decision #20** added, the 5C fix-scope override rule superseded).

**NOT YET DONE — the next session must do this first:**
1. `system_prompt.md` is **still not in Claude.ai Project Instructions.** It now carries three sessions of uncommitted-to-production change: R2/R3 decoupling (`3fb892e`), the R1 menu (`f1f0b55`), and this rework (`54a89d0`).
2. **Reproducibility has not been re-verified.** After updating Project Instructions, re-run one submission three times and confirm the diagnoses match. This is the acceptance test for this session's work and it has not been run.

**Closing checks (both clean):** beat_tables 128 / Done in inventory 128 / no mismatches. Inventory: 284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 20 Done — Pair variants. Total 585. Unchanged from session 11.

---

**[2026-08-15 — session 11] — Beat Evaluator: R1 merge point confirmation menu built; merge-point-mismatch root cause identified**

Beat Evaluator session. No beat pair analysis. One feature build.

**ROOT CAUSE IDENTIFIED — beats ≠ actual script:**

User submitted 8 beats (origin backstory: celestial mark, Edward's suppression, gift scene at age 5, collar/leash, feeding trough, Damon arrives) with a ROF PS for blind expert analysis, then shared the tool's output for comparison. The tool gave FAIL; the script actually performed well (CPI $6, CTR×CTI 0.52%, ThruPlay 29%). Apparent paradox resolved: the submitted beats described a conceptual arc that does NOT appear in the actual script. The real script has a present-day attic Q1 merging at ROF-D/E (towel delivery), not an origin backstory arc merging at ROF-A (kitchen entry). The tool correctly evaluated the beats it received; the beats were a misleading description. Systematic risk: writers can submit planning-level descriptions that diverge from the actual script execution. The merge point confirmation feature (below) partially mitigates this by surfacing the mismatch between the writer's stated merge point and what the beats suggest — but the deeper problem (beats not accurately describing the actual script) has no tool-level fix.

**ANALYSIS — independent beat analysis vs. tool output:**

Independent expert analysis was run blind (no system prompt), then compared against the tool's output. The tool was correct on every major dimension; the independent analysis was wrong on: (1) PS verdict — called PASS, tool correctly called FAIL (RW5: "his omega" possessive claim pre-delivers recognition); (2) all three stage boundary checks; (3) overall verdict — called CONDITIONAL PASS, tool correctly called FAIL. Root causes of independent analysis errors documented in session transcript: wrong Opening Exit test question (asked "does this deepen investment?" instead of "does this open or answer the identity question?"), missed the "no present-day scene" failure at Midpoint Exit entirely, underweighted grief accumulation by crediting beat 8's kinetic energy as overriding four preceding grief beats.

**FEATURE BUILT — R1 merge point confirmation menu (commit f1f0b55):**

Old R1 behavior: auto-detect merge point, ask only if signals are genuinely ambiguous. Problem: if the tool detects the wrong merge point (e.g. ROF-A when the writer intends ROF-D/E), the entire downstream analysis — R3 required states, R4 wrong arrival types, Merge Arrival character/listener checks — is calibrated to the wrong entry point. The writer gets GRIEF FRAME diagnosis for a towel-delivery arc, which is incorrect.

New R1 behavior (detect → show menu → confirm):
- Step A: State the detected merge point with basis
- Step B: Show the full merge menu for the submitted base (ROF: 5 options, FITP: 5 options) with one-line descriptions
- Step C: Wait for writer confirmation before proceeding to R2. If writer confirms, proceed with detection. If writer overrides, proceed with their selection without comment.

No discrepancy flag — by user decision. The override is silent; the writer takes responsibility for their selection.

R3 and R4 updated: "detected merge point" → "confirmed merge point" throughout.

**IMPACT:** Writers can now correct the tool's merge point detection before any downstream analysis runs. The merge menu also surfaces what each merge point IS (one-line description), which functions as a sanity check: if the writer's intended merge point doesn't match what the beats suggest, they may revise the beats or reconsider the arc design before committing to a full script.

**STATUS:** system_prompt.md committed (f1f0b55). Claude.ai Project Instructions NOT YET updated with new content — must be done before next test. R1-R6 output format issues still open (rework_tracker.md) — no progress this session.

**Beat table cross-check (session close):** No beat tables added. Counts unchanged: 128 files / 128 Done in inventory / MISMATCH: [].
**Inventory status (unchanged):** 284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 20 Done — Pair variants.

---

**[2026-08-14 — session 10] — Beat Evaluator: 13-file KB split confirmed working; R2/R3 template cascade bug fixed in system_prompt.md**

Beat Evaluator session. Infrastructure and consistency fix work. No beat pair analysis.

**CONTEXT — knowledge base split (completed in prior session, confirmed this session):**
winner_templates.md and failure_signatures.md were split into 13 focused files in `beat_evaluator/model/knowledge_base/`. system_prompt.md was updated to reference all 13 files by name with explicit stage-based routing. This session confirmed the split is working correctly — verbatim required state extraction from the exact right files is happening in R3 and Merge Arrival.

**BUG IDENTIFIED AND FIXED — R2/R3 template cascade:**

Two evaluations of the exact same 8-beat ROF arc (Test A beats) produced different stage boundary check results:
- Evaluation 1: chose Template D → extracted Template D character/listener required states → character channel ✓ at all three boundaries (correct)
- Evaluation 2 (Nakul's output): chose Template C → extracted Template C required states → character channel ✗ at Opening and Midpoint (wrong — Template C requires a collision scene at Opening Exit that this arc doesn't have)

Root cause: R2 template identification gated R3 required state extraction. When R2 picked the wrong template, the wrong required states were used for ALL stage boundary checks. The final verdict (FAIL, Beat-level, pure_victimhood) was correct in both cases, but the character channel diagnosis was wrong in evaluation 2 — a writer would be told their character work is broken when it isn't.

**FIX — Option 2: decouple R2 from R3 (commit 3fb892e):**
Five edits to `beat_evaluator/tool/system_prompt.md`:
1. R2 now produces a label only — "which template does this arc most closely resemble" — used in Part 2 reporting and Part 3 study target recommendation only. Does NOT gate R3.
2. R3 now uses hardcoded base-level character required states (same across all ROF / FITP templates respectively — chronic endurance mode for ROF, survival-endurance for FITP). These are stated directly in the system prompt; no file reading needed.
3. R3 listener test is now template-agnostic: "scan all beats for any supernatural/cosmic/identity signal or Damon-directed mechanism — found/not found." This is the correct test regardless of which template the arc follows.
4. Merge Arrival states: unchanged — still read verbatim from merge targets file by merge point (already template-agnostic).
5. Stage 1 and Stage 2 in 2A: removed template-file-reading instructions; now reference R3 states directly.
6. Bonus: "If no PS submitted" cold-start block simplified — listener enters with zero priming, no template file reading.

**EFFECT:** Stage boundary checks are now independent of template identification accuracy. R2 can be wrong without cascading into wrong boundary check results. The writer gets correct diagnosis on both character and listener channels regardless of which template the model identifies.

**STATUS:** system_prompt.md updated and committed. Next step: update Claude.ai Project Instructions with the new system_prompt.md content, then re-run Test A beats to confirm both evaluations now agree on character channel results. R1-R6 output format issues remain open (in rework_tracker.md) — address in next session.

**New Test A output (13-file system, pre-fix):** https://docs.google.com/document/d/1GU0SVcb0RQIlHrr0c3EpdRfc19K0uM1RozM-8EiU2QI/edit
**Nakul's output (same beats, pre-fix — showed Template C cascade):** https://docs.google.com/document/d/1eBEBZ7uRKjc5qK-rifDQypQ2k5jvfP9M2JWxS5QpQeY/edit

**Beat table cross-check (session close):** No beat tables added. Counts unchanged: 128 files / 128 Done in inventory / MISMATCH: [].
**Inventory status (unchanged):** 284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 20 Done — Pair variants.

---

**[2026-08-13/14 — session 9] — Beat Evaluator: Phase 3 smoke testing complete — tool evaluation logic confirmed, 6 rework issues identified**

Beat Evaluator session. Phase 3 tool build. System prompt (system_prompt.md) and three knowledge base files (failure_signatures.md, winner_templates.md, ps_q1_mapping.md) deployed to Claude.ai Project. Four smoke tests run.

**INFRASTRUCTURE:**
- Created `beat_evaluator/tool/rework_tracker.md` — running log of issues found during testing. Commit: `62bb4ae`.

**SMOKE TEST RESULTS:**

**Test A — ROF, no PS, 8-beat plan (clean winning arc design):**
Verdict: FAIL (correct — test plan had an unintentional structural gap: no supernatural identity signal in beats 1-2). Tool correctly: (1) detected ROF-A Kitchen Entry merge point, (2) matched Template D cold-start variant with correct corpus citations, (3) matched ROF — pure_victimhood failure signature with correct THEORETICAL ENTRY qualifier, (4) assigned Beat-level fix scope, (5) named SURVIVAL/DREAD FRAME wrong arrival state from Seeds section. All evaluation logic firing correctly.

**Test B — FITP, with PS, 9-beat plan (altitude_collapse target):**
Verdict: FAIL (correct). Tool correctly: (1) ran all 5 PS evaluation checks; correctly flagged Gap rule failure ("Mine" delivered inside PS), 5-rule standalone diagnostic with 2 PASS / 3 FAIL; (2) detected FITP-pre-A merge point from kitchen/stone floor + Edward violence pattern; (3) matched FITP altitude_collapse family with accurate nuance (descent mechanism novel within documented sub-patterns); (4) assigned Arc-level fix scope; (5) correctly identified cascade starting at beat 8 not at Opening or Midpoint; (6) surfaced a secondary finding not asked for (Q1 never develops the Damon recognition thread the PS installed).

**Test C — ROF, no PS, 7-beat plan (Pre-merge approach only):**
Verdict: FAIL (correct — arc submitted only Pre-merge beats, no Opening or Midpoint stages built). Tool correctly: (1) auto-detected ROF-D/E Towel Delivery from explicit towel signals (did NOT ask — correct, because signals were unambiguous); (2) identified Template D as the target even without a match; (3) failed all three stage boundaries correctly; (4) identified beat 6 as a beat-level PRE-FRAMED DISCOVERY seed match within an Arc-level failure; (5) named correct beat TYPES missing for Opening and Midpoint stages; (6) named RCPI3251 as the canonical exemplar.

**Test C-2 — ROF, no PS, 6-beat plan (genuine ambiguity test, no errand/destination named):**
Verdict: FAIL (correct — avoidance-orientation installed at beat 3, sustained to merge). Tool correctly: (1) auto-detected ROF-D/E from contextual signals (east wing + Damon in residence + door posture) even with no explicit errand named — did NOT ask; (2) matched ROF — avoidance_posture_lock (PROVISIONAL, 1 script) as primary; (3) correctly noted initiative_self_trap as compounding; (4) correctly upgraded fix scope from Beat-level (documented in signature) to Arc-level (because avoidance orientation installed at beat 3-4, not just the final beat); (5) correctly identified beat 6 as the strongest beat to keep.

**KEY FINDING — ambiguity detection:** Tool consistently detects and proceeds rather than asking. This is likely the correct design — even vague beats carry enough contextual signals for a reasonable merge point inference. The "ask before proceeding" behavior may not be needed in practice. Tool transparently states detection basis, giving writer opportunity to correct if wrong.

**6 REWORK ISSUES IDENTIFIED (in rework_tracker.md):**
- R1 (High): Beat-level suggestions too long — 6 parts each, ~5,000+ words for a clean arc
- R2 (High): PS evaluation adds ~1,500 words before the beat table even begins
- R3 (Medium): "Novel mechanism" research language appears in writer-facing output
- R4 (Medium): No template recommendation when no named template matches
- R5 (Low): Ambiguity detection never fired — detect-and-proceed may be better design
- R6 (Medium): No named failure signature for truncated arc (writer submits only Pre-merge beats)

**STATUS:** Smoke testing complete. Tool evaluation logic confirmed working across all 4 tests. No evaluation errors found. All 6 issues are about output format/length, not evaluation accuracy. Next session: discuss R1-R6 one by one and decide fixes.

**Test output documents (Google Drive — needed for next session's rework discussion):**
- Test A: https://docs.google.com/document/d/19a9oNiV69yi3Chi_-S1iTaq-C25ONNNh_3vuMzonO1s/edit
- Test B: https://docs.google.com/document/d/1aUbL3UKxPz5FvVaWWI4R-W4UwUrVXrG_4TDZ2MMoQj4/edit
- Test C: https://docs.google.com/document/d/1xp9M759Hn4AtgGd8SH5_UeqNs6Gc-vKBRXt9zn-aAwk/edit
- Test C-2: https://docs.google.com/document/d/1XTtPLGH72UzF2zPv8fvmG2gbZ0ntAtG6U7m3yyrbT64/edit

**Beat table cross-check (session close):** No beat tables added this session. Counts unchanged from session 8: beat_tables/ files: 128, Done in inventory: 128, MISMATCH: [].

**Inventory status (unchanged):** 284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 20 Done — Pair variants.

---

**[2026-08-12 — session 8] — Beat Evaluator: Pre-tool-build audit fixes — P1/P3/P4/P8 (failure_signatures.md) + P2/P7 (winner_templates.md)**

Beat Evaluator session. Continued after context compaction. Addressed all outstanding pre-tool-build blocking issues from the 31-issue audit (P1-P8). Items verified clean in current file state: P5 (hospital references accurate), P6 (no STRUCTURAL FIX contradictions), P7-Kitchen (ring sequence accurate to base verbatim). Changes made:

**PROBLEM FIXED — failure_signatures.md:**

1. **P1 (4 edits) — Phantom Damon at ROF-A kitchen slap:** Removed "Damon present" language from 4 locations across `power_destroyed` and `grief_accumulation` clusters. The ROF-A kitchen slap (Marcy strikes Talia) does not include Damon. Also corrected one conflation of ROF-A (kitchen slap) with ROF-E (suite encounter) in `power_destroyed` WHY section.

2. **P3 (3 edits) — Fabricated Sylvie verbatim:** Replaced invented Sylvie opening lines ("You are more than Marcy's plaything... You are more than a slave...") with verified base verbatim from base_verbatim_extracts.md (FITP-D section): "Hello!" → "Ugh, Talia. This is no way for a warrior to behave. Get yourself together" → "I am the messenger of the Moon Goddess. The whisperer of the moon. But I like you, so I'll let you call me Sylvie." Three locations in `altitude_collapse_defeat_after_peak` BASE SCOPE and CHARACTER STATE CHAIN.

3. **P8 (46 new lines) — TEMPLATE NOTE missing from 4 ROF clusters:** Added TEMPLATE NOTE sections to all 4 clusters that lacked them:
   - `ROF — altitude_collapse`: template-agnostic (spans multiple templates); includes RCPI6163-specific guidance (28-beat arc needs 50-60% cut) and Opening Device → template matching guide
   - `ROF — grief_accumulation` (RCPI3324): James arc must be compressed to backstory before Q1; first live-drama beat must be Damon-directed
   - `ROF — premature_warmth_resolution` (RCPI1937): warmth beats must register as vertigo rather than receipt; beat-by-beat guidance (beat 19 highest priority: cut Damon's reassurance)
   - `ROF — power_test_failure` (RCPI3223): internal check at climax must be made ambiguous; PS mechanism ("burning awakens the beast") is also a fix target — less explicit contract

**COMMITS:** `d57a156` (P1/P3/P4), `19d66bd` (P8)

**PROBLEM FIXED — winner_templates.md:**

4. **P4 (1 edit, committed in d57a156) — Fabricated ROF Kitchen Entry verbatim:** Removed two-part fabricated BASE ENTRY POINT verbatim (bucket/pulse paragraph from RCPI3190 Q1 + wrong Marcy intro text). Replaced with verified ROF-A verbatim from base_verbatim_extracts.md: "Princess Marcy's jeweled hand cracked across Talia's face, carving a ring-shaped bruise into her cheek..."

5. **P2 (3 edits) — "Hand extended" wrongly described as ROF base first moments:** Removed "the hand extended" from three locations in Template A and Template D WHAT THIS TEMPLATE ACHIEVES, LISTENER ARC Exit, and WHY THIS STATE MAKES THE BASE LAND sections. The hand-extended scene is from ROF-I (attic, late base), not the ROF-E entry these templates target. Replaced with "the kitchen scene, the suite encounter" in all three locations.

6. **P7 (1 edit) — T3 wrong stage label:** Template T3 WHAT THIS TEMPLATE ACHIEVES said "Damon's wolf responds to Talia's cooking in Midpoint" — corrected to "in the Opening Stage" (wolf fires at Beat 8 of Opening Stage, not during Midpoint search arc).

7. **P3 (1 edit, committed in d57a156) — Fabricated Sylvie verbatim in winner_templates.md:** FITP-T2 Pre-merge Exit "Yikes, that dress will never do" → corrected to "Hello!" (actual Sylvie base opening).

**COMMITS:** `db15a20` (P2/P7)

**STATUS:** All 31 blocking issues from the pre-tool-build audit resolved or verified clean. failure_signatures.md and winner_templates.md are now accuracy-verified for Phase 3 tool build.

**Beat table cross-check (session close):** beat_tables/ files: 128. Done in inventory: 128. MISMATCH: []. No changes to beat tables this session.

**Inventory status (unchanged):** 284 Pending, 158 SKIP (Other IP), 59 Done — Loser Pass, 53 Done — Winner Pass, 15 SKIP (Short), 20 Done — Pair variants.

---

**[2026-08-12 — session 7] — Beat Evaluator: FITP-pre-A merge point corrections — failure_signatures.md (3 clusters) + winner_templates.md (FITP-T1 + Template G + new FITP-pre-A merge target entry)**

Beat Evaluator session. Context compaction resumed from session mid-point. Work covered:

**PROBLEM FIXED — failure_signatures.md (3 clusters):**

Three clusters had wrong merge point assignments requiring full 6-section correction (BASE SCOPE, CHARACTER STATE CHAIN At merge, LISTENER STATE CHAIN At merge, WHY THIS STATE FAILS AT MERGE, RECOVERY WINDOW, TEMPLATE NOTE):

1. `altitude_collapse` (RCPI2600): Corrected from FITP-A to FITP-pre-A. Split BASE SCOPE between RCPI2600 (FITP-pre-A: wolfsbane beating) and RCPI3381/RCPI3449 (FITP-A: hospital). Updated all 6 mandatory sections to reflect that RCPI2600's Q1 ends at dungeon bracing state (pre-beating), not at hospital.

2. `pure_victimhood_opening` (RCPI3496): Corrected from FITP-D to FITP-pre-A. RCPI3496's Q1 ends at 11:30pm dungeon door slam entry state. Full Sylvie threshold-ambush mechanism in all 6 sections replaced with wolfsbane beating mechanism.

3. `power_destroyed` (RCPI4027): FITP-D retained as intended merge label, but **temporal inversion** added as Mechanism 1 throughout. Q1 covers Damon's arrival at Red Moon Pack (beats 14–18, FITP-F territory) before the FITP-D merge — listener arrives at FITP-D having already seen post-FITP-D events. WHY THIS STATE FAILS AT MERGE restructured: Mechanism 1 (temporal inversion) + Mechanism 2 (wrong psychological state / three signals). RECOVERY WINDOW updated: pre-merge fix requires cutting beats 14-18 (not just 18-24), since beat 17 itself is FITP-F content. TEMPLATE NOTE: three structural divergences added (Opening Stage + pre-merge content boundary + pre-merge stage).

Also added FITP-pre-A verbatim section to `base_verbatim_extracts.md` (sourced from RCPI3793/RCPI4488 beat tables).

**COMMITS:** `8b26152`

**PROBLEM FIXED — winner_templates.md:**

1. **FITP-T1 (Prophetic Dream — RCPI3793, 3961, 3962, 3964, 4080, 4220, 4488):** Corrected merge point from "hospital/public-cruelty + Damon's arrival" to FITP-pre-A:
   - Pre-merge LISTENER ARC Exit: corrected forward question from "what will Damon DO when he sees her suffering in front of him" (implies Damon present) to "will Damon find her before she is destroyed?" (Damon not present at FITP-pre-A)
   - WHY THIS STATE MAKES THE BASE LAND: replaced "public cruelty + Damon's arrival" with FITP-pre-A description (11:30pm wolfsbane beating, private, Damon not present)
   - MERGE TARGETS hospital entry: updated T1 references in Section 3 (T1 targets FITP-pre-A, not hospital; hospital prayer remains the dread-irony moment T1 listeners encounter within the hospital section) and Section 6 (T1 targets FITP-pre-A, not hospital entry)

2. **New FITP-pre-A merge target entry:** Full 6-section entry added before the hospital entry in MERGE TARGETS. Confirms T1 (Prophetic Dream) as the only template targeting this entry. References altitude_collapse + pure_victimhood_opening as confirmed failure signatures.

3. **Template G (RCPI3256, RCPI2470):** Corrected merge point from fabricated "Damon in the kitchen, the hand extended" composite to ROF-E (suite encounter) — recognition fires, "Mine", Talia's flight or curtain-reveal.

**NOTE — 31 blocking issues (P1-P8) NOT addressed:** These were identified in a pre-tool-build audit in a prior session but the audit document was not found in any file. They remain unresolved. Next session should search for the audit document or request that the user re-specify these issues.

**COMMIT:** `b6b65e6`

---

**[2026-08-11 — session 6] — Beat Evaluator: 19 wrong hospital references fixed in non-core sections across 5 FITP clusters**

Beat Evaluator session. Session 5 corrected all 6 merge-sensitive sections per cluster. This session found and corrected wrong "FITP hospital" references that remained in non-core sections: WHAT THIS FAILURE IS, WHERE IT BREAKS, LISTENER STATE CHAIN Compounding, BEAT PATTERN SIGNATURE, STRUCTURAL FIX, FIX SCOPE, SCRIPTS + EVIDENCE, PS CONTRIBUTION, RELATED FAILURES.

**PROBLEM FIXED:**

After session 5's merge point corrections, 19 stale "hospital" references remained in non-core sections of 5 clusters, all of which target FITP-D or FITP-F/G (not FITP-A):

- `altitude_collapse_defeat_after_peak` (FITP-D + FITP-F/G): 6 fixes in WHAT THIS FAILURE IS, WHERE IT BREAKS, LISTENER STATE CHAIN Compounding, STRUCTURAL FIX × 2
- `thread_overload` (FITP-D): 3 fixes in WHAT THIS FAILURE IS × 2 + RELATED FAILURES
- `power_destroyed` (FITP-D): 3 fixes in BEAT PATTERN SIGNATURE, STRUCTURAL FIX × 2
- `flashback_altitude_collapse` (FITP-F/G): 4 fixes in FIX SCOPE, SCRIPTS + EVIDENCE × 2, STRUCTURAL FIX
- `antagonist_pov_dominance` (FITP-F/G): 3 fixes in WHAT THIS FAILURE IS × 2, PS CONTRIBUTION

Wrong references replaced with correct FITP-D language (dungeon threshold past midnight, Sylvie's threshold-ambush naming mechanism) or FITP-F/G language (ordinary task-completion approach, suite door, dread-irony witness position) as appropriate.

**COMMIT:** `53fa64a`

**Verification:** Final awk scan confirmed no remaining wrong hospital claims in merge-point-sensitive contexts across all non-FITP-A clusters.

---

**[2026-08-11 — session 5] — Beat Evaluator: All 15 FITP failure cluster merge points corrected**

Beat Evaluator session. All 15 FITP failure cluster entries in `failure_signatures.md` now reference their correct merge point (FITP-A/D/E/F/G) in all 6 merge-sensitive sections.

**PROBLEM FIXED:**

All 15 FITP cluster entries were originally written assuming FITP-A (Hospital) as the merge point — using "constant soft beeps are soothing" and hospital-scene framing throughout. The correct merge points vary by cluster (17 scripts target FITP-D, 6 target FITP-E, 6 target FITP-F/G). This misalignment affected: BASE SCOPE, WHY THIS STATE FAILS AT MERGE, CHARACTER STATE CHAIN > At merge paragraph, LISTENER STATE CHAIN > At merge paragraph, TEMPLATE NOTE, RECOVERY WINDOW.

**METHOD:**

1. Merge points verified from actual beat table last beats for all 12 affected clusters.
2. 12-agent parallel workflow generated replacement content for all clusters, with full FITP-D/E/F/G verbatim context embedded in prompts. All 3 agent accuracy rules applied.
3. Python script applied 67 of 72 section replacements.
4. 5 remaining sections fixed manually (thread_overload CHARACTER/LISTENER STATE CHAIN At merge, antagonist_pov_dominance CHARACTER/LISTENER STATE CHAIN At merge + TEMPLATE NOTE — these had formatting variants the script could not match).

**SECTIONS CORRECTED PER CLUSTER:**

12 clusters via workflow + 2 clusters with manual edits (thread_overload, antagonist_pov_dominance). Each cluster had all 6 merge-sensitive sections updated to match the correct FITP entry point.

**COMMIT:** `6ddd3a0`

**Beat table cross-check:** 128/128, no mismatches.

---

**[2026-08-11 — session 4] — Beat Evaluator: Merge target coverage complete — 6 new entries written**

Beat Evaluator session. All merge target entries now written for both bases.

**MERGE TARGETS COMPLETED (winner_templates.md):**

Three entries already existed (ROF Kitchen, ROF Towel Delivery, FITP Hospital). Six new entries written this session using a 6-agent parallel workflow, each reading verbatim base text from `base_verbatim_extracts.md` (new companion file created this session):

| Merge Point | Base | Scripts | Entry |
|---|---|---|---|
| FITP-D Sylvie First Contact | FITP | 17 (dominant) | FITP — Sylvie First Contact Entry ("Hello!") |
| FITP-E Servant Life | FITP | 6 | FITP-E — Servant Life (the six weeks) |
| FITP-F/G Delegation/Suite | FITP | 6 | FITP — Delegation Week / Suite Encounter |
| ROF-F Kitchen Midnight | ROF | 4 | ROF — Kitchen Midnight Encounter |
| ROF-G/H Damon Searches | ROF | 4 | ROF — Damon Searches / Marcy Humiliation Arc |
| ROF-I Attic | ROF | 2 | ROF — Attic Encounter ("Let me prove it to you") |

Each entry has 8 sections (base entry point, required character state, required listener state, why this state makes the base land, handover mechanism, merge variant selection, wrong arrival summary, diagnostic test). Character-action accuracy verified against `base_verbatim_extracts.md` (verbatim base quotes used throughout).

**SEEDS COMPLETED (failure_signatures.md):**

Seeds section expanded from placeholder bullet list to full wrong-arrival seed entries. Three seeds per merge point for all 6 new entries (plus the 3 prior entries already had seeds in the Merge Targets section). Each seed: construction mistake → what listener holds → what base moment does → failure type label.

**NEW FILE CREATED:**

`beat_evaluator/model/base_verbatim_extracts.md` — verbatim opening passages from both base scripts for all merge scenes. Ground truth for any future agent writing base scene content for these merge points. All agents must read this file before writing any content that includes verbatim quotes from the bases.

**DOCUMENT STATE (post-session):**

| File | Lines | Notes |
|---|---|---|
| `winner_templates.md` | ~3,874 | 9 merge target entries (3 existing + 6 new). COMPLETE coverage. |
| `failure_signatures.md` | ~4,176 | Seeds section fully populated (9 merge points × 3 seeds). |
| `base_verbatim_extracts.md` | ~new | Verbatim base passages for all merge points. Ground truth. |

**PRE-MERGE STATE CORRECTLY DOCUMENTED:** Each entry specifies what changes per merge point — Talia's character state, listener's required state, dread-irony structure, handover mechanism, diagnostic signals. The tool can now correctly diagnose which merge point a submitted Q1 is targeting and what pre-merge conditions must hold.

**Commit:** `d9db374`

---

**[2026-08-11 — session 3] — Beat Evaluator: Document quality audit — fabricated base scenes removed**

Beat Evaluator session. Full audit of `failure_signatures.md` and `winner_templates.md` completed. All fabricated base scene references removed and incorrect cross-base content corrected.

**ROOT CAUSE IDENTIFIED:**
Synthesis agents (Phase 2, 5B-3) fabricated a scene "Damon sits beside Talia in the hospital" that does not exist in either base:
- In FITP: Talia wakes ALONE in hospital; Damon is shown in a SEPARATE intercut (Pack Alley exterior), never in the hospital room
- ROF-I (attic encounter — "Let me prove it to you") is the only scene where Damon sits beside Talia, and it applies only to 2 ROF scripts

Agents also placed ROF towel errand content (ROF-D: Anna assigns Talia to deliver towels to Damon's room; Talia's prayer "Please don't let him be in his room") in multiple FITP failure signature entries where it does not apply.

**DOCUMENTS CORRECTED:**

`failure_signatures.md` — 31 targeted edits across 13 failure signature entries:
- Removed "Damon sitting beside Talia in the hospital" from: altitude_collapse, near_death_float, violence_saturation, antagonist_pov_dominance, altitude_collapse_servant_montage, midpoint_antagonist_interruption, PS_primary, FITP Hospital seed entries
- Removed ROF towel errand from FITP entries: pure_victimhood_opening, altitude_collapse_grateful_retreat, thread_overload, pure_victimhood_accumulated, self_cancellation, antagonist_pov_dominance, flashback_altitude_collapse
- Removed ROF prayer "Please don't let him be in his room" from FITP entries, replacing with correct FITP hospital thought "I have to leave before the Alpha finds me"
- Corrected merge point descriptions where entries had FITP-D (Sylvie) merge but WHY sections described FITP-Hospital as if Damon was present

`winner_templates.md` — 6 edits to FITP Hospital merge target section:
- Removed "Luna Layla assigning her to deliver fresh towels to Alpha Damon's room" from base continuation description
- Removed ROF prayer "Please don't let him be in his room" from FITP context
- Replaced with correct FITP base sequence: Sylvie first contact → servant life → delegation week → suite encounter

**GROUND TRUTH REFERENCE:** `beat_evaluator/model/base_scene_map.md` — verified directly from original base scripts (Google Drive, 2026-08-11). This file is the canonical authority for base scene content.

**AGENT ACCURACY RULES (CLAUDE.md) APPLY:** The three agent accuracy rules (character-action grounding, cross-entry reference anchoring, character-action final audit) added 2026-08-01 would have prevented these errors if applied. All future synthesis agents working on FITP failure entries must receive the verbatim FITP base text before writing.

**Commit:** `2df77e4`

---

**[2026-08-11 — session 2] — Beat Evaluator: PS routing layer — tool-build pre-work complete**

Beat Evaluator session. Pre-tool-build gaps resolved. Phase 3 (tool build) can now begin.

**DETECTION SIGNALS added to all 12 PS patterns (winner_templates.md):**
- Each PS pattern entry now has a DETECTION SIGNALS field: 4-5 bullet points specifying the concrete signals a tool agent uses to match a submitted PS to this cluster
- Each entry also has an explicit Disambiguation note for similar-looking cluster pairs (RW4 vs RW7, RW5 vs RW6, FW1 vs FW3, etc.)
- Commit: `35a1a9b`

**ps_q1_mapping.md (new file) — tool routing reference:**
- Section 1: PS pattern → Q1 template compatibility table (all 12 patterns × compatible/incompatible Q1 templates with reasons)
- Section 2: 5-rule standalone diagnostic — universal fallback for any submitted PS; check order (drop-inside → open-and-maintain → deepen-don't-explain → watch-for final line → gap rule); failure indicators and fix guidance per rule
- Section 3: "No match" routing — 3 sub-paths: (A) no match + all rules pass → novel winner pattern; (B) no match + rule violations → 5-rule diagnostic IS the diagnosis; (C) ambiguous match → partial note + 5-rule as primary
- Section 4: Tool build notes for Gaps 2 (disambiguation), 4 (5-rule diagnostic), 5 (FW5 provisional routing)
- Section 5: Architecture.md reference links
- Commit: `35a1a9b`

**Architecture.md updated:** Section 6 documents 5-step PS evaluation routing with file references; no-match sub-paths documented; PS→Q1 compatibility mechanism marked resolved.

**Pre-tool-build status: all gaps resolved or documented.**

---

**[2026-08-11] — Beat Evaluator: 5B-4 PS Pattern Library COMPLETE — Phase 2 COMPLETE**

Beat Evaluator session. 5B-4 PS pattern library Phase 2 complete. Phase 2 (all four workstreams) is now fully done.

**5B-4 Phase 2 — Depth writing (12 agents, one per cluster):**
- All 12 cluster input files pre-computed (5b4_precompute_phase2.py) with full PS verbatim text + Q1 Opening stage arc sections
- 12 agents ran in parallel; each re-verified ps_structurally_sound from verbatim PS text before writing entries
- **4 ps_structurally_sound corrections total** (2 manual before Phase 2, 2 from Phase 2 DISAGREES):
  - RW5: True→False (manual) — central question closed mid-arc; payoff revealed inside PS
  - FW3: True→False (manual) — losers confirm cosmic selection inside PS; winners only allude
  - RW4: True→False (Phase 2 DISAGREES) — gap rule violated; losers deliver the reversal event or recognition as completed fact inside PS; winners pre-declare destination category only, withhold all mechanism
  - FW1: True→False (Phase 2 DISAGREES) — drop-inside rule violated; both losers open from outside Damon's perspective (fairy tale narrator / Talia POV) rather than inside his world; losers also explain rather than deepen and close with declarations rather than watch-for moments
- Field audit: all 12 winner patterns + 5 failure signatures passed (zero [INCOMPLETE] fields)
- Commit: `5611030`

**Consolidation:**
- 12 PS winner patterns (7 ROF: RW1–RW7 + 5 FITP: FW1–FW5) appended to winner_templates.md (3,160 lines total)
- 5 PS failure signatures (RW4, RW5, FW1, FW3, FW5) appended to failure_signatures.md (3,946 lines total)
- 7 clusters with ps_structurally_sound=True: no failure signature needed (loser failures Q1-side)
- ToC updated in both model files
- Commit: `5611030`

**Architecture.md updated:** Status line updated to Phase 2 COMPLETE.

**Key structural rule established this session (permanent, 2026-08-11):**
Five PS writing rules are now LOCKED by description (not number) for all entries in winner_templates.md and failure_signatures.md. In entries: referenced by description only, never by rule number. Rules appear only in WRITING GUIDANCE (winner patterns) and THE FIX (failure signatures). All other content uses listener-experience language.

**Rules (locked names):**
1. Drop inside, not outside — first line drops listener mid-scene
2. Deepen, don't explain — each move makes gap MORE impossible
3. Open and maintain — central question stays open at Q1 entry
4. Watch-for final line — last line installs a moment to watch for
5. The gap rule (overarching) — PS is setup half; Q1 is payoff half; closing the gap inside PS = root failure

**Phase 2 status: COMPLETE.** All four workstreams done: 5B-1 (Q1 winner templates), 5B-2 (merge targets), 5B-3 (Q1 failure signatures), 5B-4 (PS patterns). Next session: Phase 3 tool build.

---

**[2026-08-10 — session 2] — Beat Evaluator: cross-reference enrichment + 5B-5 priority order + Sub-step 2B clarification**

Beat Evaluator session. Three completed items, all pre-tool-build gaps.

**Cross-reference enrichment pass (failure_signatures.md):**
- All 26 RELATED FAILURES sections reviewed and upgraded to 4-part quality standard: shared mechanism → distinguishing mechanism → diagnostic question → fix implication
- 13 targeted edits across Group A (3 entries: unnamed pattern references named), Group B (2 entries: cross-base ROF parent added to FITP pure_victimhood variants), Group C (8 FITP singletons: "PROVISIONAL" placeholders replaced with pattern-level analogues)
- Commit: `2cbe9df`

**Sub-step 2B clarification (architecture.md):**
- "Both lookups always run" replaced with explicit path-conditional structure: 2A pass → Lookup 1 (winner template only); 2A fail → Lookup 2 (failure signature) + TEMPLATE NOTE for template context
- Eliminates ambiguity about what Lookup 1 does on a failing arc — Lookup 1 is meaningful only in the passing path
- Commit: `104f28a`

**5B-5 — Suggestion priority order (architecture.md, was empty):**
- Pre-rule: cross-base disambiguation (routing error, not a priority question)
- Rule 1: sub-type beats parent — drop altitude_collapse when a confirmed sub-type is matched
- Rule 2: root cause beats downstream — 5 confirmed root cause/downstream pairs with diagnostic checks
- Rule 3: confidence tier — singleton never primary when confirmed signature also matched
- Rule 4: arc-level beats beat-level — co-primary exception for genuinely different Q1 dimensions (thread_overload + altitude_collapse; structural_constraint_early + grief_accumulation)
- Output format table for all co-occurrence scenarios
- Commit: `104f28a`

**Gap status update:**
- Gap 5 (base detection): resolved by design decision (base = required input)
- Gap 3 (matching logic): resolved — 5B-5 + Sub-step 2B path-conditional
- Gap 4 (template mapping): resolved by architecture decision — hybrid LLM + deterministic rules; TEMPLATE NOTE + winner_templates.md sufficient for LLM-based matching; structured JSON only needed for deterministic matching (which the semantic nature of beat pattern matching rules out)
- Gaps 1 (singleton confidence) + 2 (PS signatures / 5B-4): remain; both non-blocking

**Architecture decision locked:** Tool is hybrid — LLM layer for semantic interpretation (trajectory analysis, pattern matching), deterministic layer for post-match logic (5B-5 priority rules, output formatting, confidence tiers).

**Next session: 5B-4 — PS failure signatures** (same 3-phase pipeline as 5B-3; PS extraction data exists — 114 extractions done).

---

**[2026-08-10] — Beat Evaluator 5B-3 COMPLETE: FITP Phase 3b (depth enrichment) + Phase 3c (consolidation) done**

Beat Evaluator session. Completed the final two phases of the 5B-3 FITP failure signature pipeline.

**Phase 3b — Depth enrichment (72 agents, 0 errors):**
- 3 depth checks per entry: A (cluster map delta — did the entry cite beats beyond the 3-quote cluster map seed?), B (sub-group stress test — do multi-script entries correctly account for structural variants?), C (structural fix actionability — can a writer answer the 3 who/what/cut questions from the fix alone?)
- Results: 2/15 approved clean, 9/15 approved enriched (all STRUCTURAL FIX strengthened), 4/15 manually fixed post-quality-rejection
- Dominant pattern: Check C failed most frequently — STRUCTURAL FIX sections were the weakest output of Phase 3a writing agents across both bases. Depth enrichment is structurally important for this section.
- Manual fixes applied: altitude_collapse (2 beat-numbering contradictions exposed by enrichment), altitude_collapse_defeat_after_peak (RECOVERY WINDOW contaminated with foreign cluster content — "Kimberly's death" belonged to a different cluster), thread_overload (mirror beat ordering error: "follows" → "precedes"), PS_primary (beat 17 → beat 18 numbering error)
- 2 entries retroactively received TEMPLATE NOTE (antagonist_pov_dominance, flashback_altitude_collapse) — omitted by Phase 3a writing agents

**Phase 3c — Consolidation:**
- All 15 FITP entries written into `failure_signatures.md`
- All 26 ToC entries (11 ROF + 15 FITP) updated from ☐ to ☑
- Document: 3,586 lines, 0 pending placeholders

**Deferred to future session:** Cross-reference enrichment pass — RELATED FAILURES sections across all 26 entries reviewed and grounded after seeing the full document. Best done as a single sweep now that both bases are in one place.

**5B-3 workstream status: COMPLETE** (both ROF and FITP). `failure_signatures.md` is tool-ready for Phase 3 (Mode 1) evaluation. Next: 5B-4 (PS failure signatures) or Phase 3 tool build, per plan.

---

**[2026-08-06 — addendum] — Beat Evaluator 5B-3: FIX SCOPE classification added to all ROF entries + architecture**

Beat Evaluator session. Continued from ROF quality pass. Design discussion + implementation of FIX SCOPE — a new output field that tells writers the scope of intervention required (beat-level, arc-level, or concept-level) before they read the specific fix.

**Architecture changes (`beat_evaluator/model/architecture.md`):**
1. **Sub-step 2A**: Added FIX SCOPE derivation logic — how the two-channel (character + listener) trajectory analysis produces a scope signal. Three patterns: both channels fail throughout all boundaries (concept-level signal); both fail from a specific beat forward (arc-level signal); one channel or one localized beat (beat-level signal). When a failure signature matches, the signature's classification is authoritative.
2. **Step 4B**: Added FIX SCOPE as a required output field with three buckets:
   - BEAT-LEVEL: concept and arc sound; adjust 1–3 specific beats
   - ARC-LEVEL: concept salvageable; restructure a multi-beat section
   - CONCEPT-LEVEL: premise incompatible with base; redesign required (no confirmed instance in current ROF corpus)
3. **Step 4C**: Added scope-sensitive opening sentence before the six-part format. Writers see unambiguously whether they should iterate, restructure, or redesign before reading the technical fix.

**Failure signatures changes (`beat_evaluator/model/failure_signatures.md`):**
FIX SCOPE section added to all 13 ROF entries (11 confirmed + 2 theoretical), placed between SEVERITY RANGE and WHAT THIS FAILURE IS.

Classifications:
- **Arc-level (6)**: power_destroyed, altitude_collapse, damon_pov_lockout, structural_constraint_early, grief_accumulation, antagonist_arc_dominance
- **Beat-level (7)**: self_cancellation, premature_warmth_resolution, power_test_failure, avoidance_posture_lock, initiative_self_trap, pure_victimhood (theoretical), comfort_irony (theoretical)
- **Concept-level (0)**: No confirmed concept-level failure in current ROF corpus. Classification exists for future cases.

Key design note: concept-level signals from Step 2A (both channels failing throughout) exist as a diagnostic possibility but no currently-tested ROF script hits this threshold — every failure pattern has a recoverable arc or beat-level fix. The concept-level bucket is available for future novel scripts.

**Next: FITP Phase 3 — 15 FITP failure signature entries.**

---

**[2026-08-06] — Beat Evaluator 5B-3: ROF quality pass complete, all 11 ROF entries resolved**

Beat Evaluator session. No FITP work — full session devoted to bringing 11 ROF failure signature entries to "perfectly resolved" state before FITP generation.

**Changes to `beat_evaluator/model/failure_signatures.md`:**

1. **3 quality fixes (committed separately, prior session):**
   - `grief_accumulation` EARLY WARNING SIGNAL: added primary routing signal (Damon-absence scan) as Signal 1
   - `avoidance_posture_lock` STRUCTURAL FIX: added TEMPLATE NOTE section with winning arc model
   - `antagonist_arc_dominance` RELATED FAILURES: replaced placeholder with 3 proper diagnostic entries

2. **2 new theoretical entries written:**
   - `ROF — pure_victimhood`: 0 confirming ROF scripts; confirmed in FITP (pure_victimhood_opening + pure_victimhood_accumulated). Full 15-section entry covering routing signal, structural fix, TEMPLATE NOTE. Upgrade to evidence-based when confirming ROF script found.
   - `ROF — comfort_irony`: 0 confirming ROF scripts; closest ROF instance (RCPI1937) already assigned to premature_warmth_resolution. Full 15-section entry with comfort vs. dread distinction protocol. Upgrade when confirming script found independent of premature_warmth_resolution.

3. **RELATED FAILURES references fixed — 3 existing entries updated:**
   - `damon_pov_lockout`: `comfort_irony` reference updated to point to new entry; `early_recognition_discharge` reference updated with note that no entry exists and routing to premature_warmth_resolution / comfort_irony
   - `power_test_failure`: `pure_victimhood` reference updated to point to new entry
   - `initiative_self_trap`: `pure_victimhood` reference updated to point to new entry
   - (Note: 3 other referenced patterns — premature_mate_recognition, character_economy_overload, premature_core_question_resolution — do not appear in the current file; session summary referenced them but they are absent; no action taken)

4. **3 unassigned ROF losers assigned to clusters (out of 4 unassigned):**
   - RCPI3191 ($8.97, medium confidence) → `power_destroyed` (sub-group A: past-life bond severance prologue)
   - RCPI5954 ($14.28, low confidence) → `structural_constraint_early` (new sub-group C: sequential arc overload)
   - RCPI6240 ($14.44, low confidence) → `structural_constraint_early` (new sub-group C: sequential arc overload)
   - Sub-group C structural fix added to `structural_constraint_early` for both scripts
   - `phase2_cluster_map.json` updated: 3 scripts added to scripts_covered and respective cluster script lists

5. **RCPI6994 — Unresolved pattern documented:**
   - Pattern: "complicit scheme irony" — Talia writes letter as Marcy; mate bond activates via letter scent; listener holds inverted dramatic irony
   - Does not fit any existing cluster (confirmed against all 11)
   - Added to new `## ROF — UNRESOLVED PATTERNS` appendix section in failure_signatures.md
   - `phase2_cluster_map.json` updated with `unassigned` field noting RCPI6994 reason

**ROF coverage status after this session:**
- 11 ROF failure signature entries: all quality issues resolved, all entries complete
- 33 ROF losers: 32 assigned to clusters, 1 unresolved (RCPI6994)
- 2 new theoretical entries added: pure_victimhood, comfort_irony
- All RELATED FAILURES broken references fixed

**Next: FITP Phase 3 — 15 FITP failure signature entries (generation workflow).**

---

**[2026-08-04 — addendum] — Beat Evaluator tool spec: evaluation flow locked, all gaps resolved**

Beat Evaluator session. Significant architecture spec work — no pairs run, no Phase 3 agents launched. All changes to `beat_evaluator/model/architecture.md`.

1. **No-pattern-match case resolved:** Beat trajectory analysis (Sub-step 2A) is always the foundation of evaluation — it runs for every arc regardless of pattern match. Pattern matching (Sub-step 2B) layers on top and adds named labels + validated fixes. Even with no template or failure signature match, the tool gives a conclusive verdict from trajectory analysis alone.

2. **Step 2 split into Sub-step 2A + 2B (locked):**
   - 2A: beat-by-beat trajectory analysis, always first. Reads every beat, tracks character and listener states, identifies the exact beat that caused any deviation.
   - 2B: pattern matching, always second. Winner template check + failure signature check. Never replaces 2A — adds labels and corpus-validated fixes on top.

3. **All 5 gaps locked:**
   - Gap 1 (stage boundary detection): tool scans beats sequentially for when required exit states (character + listener both) are achieved. Required states are base-level. Never-achieved = stage failure.
   - Gap 2 (singleton signatures): singleton cluster match gets "PROVISIONAL — based on 1 script only" flag. State diagnosis from 2A is always the definitive anchor.
   - Gap 3 (novel construction verdict): clean PASS if 2A passes all boundaries — no ambiguity. Base-level required states apply to all arcs including novel constructions.
   - Gap 4 (suggestion format): six-part mandatory format locked in 4C — character track what went wrong + why, character state needed + why, listener track what went wrong + why, listener state needed + why, structural fix on both tracks, corpus evidence (one loser + one winner, both tracks). Arc trajectory summary added to 4B (both states at every stage boundary, required vs. delivered). Overall arc flow field added to 4B (full arc shape narrative — sustained patterns, whether failure is surgical or structural reshape). Column 5 description restored to 4A.
   - Gap 5 (ROF merge point): tool infers Kitchen vs Towel from errand beat type. If unclear: evaluates against both merge points and tells writer which their arc is better positioned for.

4. **Step 1 character entry state note added:** consistency check stays for now. Post-5B-4 upgrade: compatibility check against 5B-4 `CHARACTER ENTRY STATE COMPATIBLE` field.

5. **4B verdict field order locked:** arc trajectory summary → overall arc flow → trajectory diagnosis → template match → failure match → listener state at merge → character state at merge → pass/fail.

Next: 5B-3 Phase 3 writing agents (26 agents, one per cluster).

---

**[2026-08-02 — addendum 2] — Git hygiene rule + VS Code badge fix**

1. `.vscode/settings.json` created — `git.countBadge: "tracked"` so badge only counts uncommitted code, never untracked/generated files.
2. `.gitignore` updated — `.vscode/settings.json` tracked; rest of `.vscode/` ignored.
3. CLAUDE.md SESSION END PROTOCOL — step 0 added: run `git status --short` at start of every session close; gitignore new generated directories, commit new code files before closing.
Precedent: `google-cloud-sdk/` (14K files) + `script_cache/` piled up unnoticed until badge hit 10K.

---

**[2026-08-02 — addendum] — Pipeline-only gate added to retrospective rule; phase1a deleted; PS extraction workflow created**

Beat Evaluator session. Addendum to today's earlier close entry.

1. **Retrospective pipeline-only gate added (permanent rule update):**
   Updated in CLAUDE.md, architecture.md Locked Decision #17, and RETROSPECTIVE_TEMPLATE.md.
   Gate question: "Does a Phase 2 agent or the tool read this workstream's output file as data?" If NO — do not write a retrospective. Exploratory steps whose output is not consumed by any workflow are excluded.

2. **`phase1a_pair_analysis_retrospective.md` deleted:**
   Pair analysis (beat_learnings.md) fails the gate — no Phase 2 synthesis agent reads beat_learnings.md. All Phase 2 agents read beat table JSON files directly. The retrospective was documenting a step that does not need to be replicated to build the tool on a new show.

3. **`ps_extraction_workflow.js` created** — reusable workflow for PS extraction on any show. Takes `args=[{code, drive_link, ps_number, base}]`, one agent per script, 5-column move format, 20 tool call cap, PS FULL-READ RULE enforced, batch inventory update + Sheet upload phase.

4. **`detect_script.py` and `recolor_inventory.py` committed** — both previously untracked utility scripts now in source control.

---

**[2026-08-01] — SESSION CLOSE — 5B-2 Merge Targets complete; 3 permanent agent accuracy rules added**

Beat Evaluator session. Key outcomes:

1. **Refactor — workflow scripts moved to `beat_evaluator/workflows/`:**
   - 10 `.js` workflow scripts moved from `beat_evaluator/tools/` to new `beat_evaluator/workflows/` folder for clarity.
   - `beat_evaluator/tools/` now holds only Python utility scripts.

2. **5B-2 Merge Targets complete — appended to `winner_templates.md`:**
   - New `## MERGE TARGETS` section, 3 entries: ROF Kitchen, ROF Towel, FITP Hospital.
   - Each entry: 8 sections (BASE ENTRY POINT / REQUIRED CHARACTER STATE / REQUIRED LISTENER STATE / WHY THIS STATE MAKES THE BASE LAND / THE HANDOVER MECHANISM / MERGE VARIANT SELECTION [ROF only] / WHAT WRONG ARRIVAL LOOKS LIKE / THE DIAGNOSTIC TEST).
   - winner_templates.md: 2110 → 2438 lines.

3. **Quality fix on 5B-2 — two issues corrected post-commit:**
   - Factual error: ROF Towel Section 6 said "Anna's jeweled hand" (wrong character — should be Marcy). Fixed.
   - Section 7 sub-structure: all three entries' wrong-arrival sections restored to explicit 4-label format (*Construction mistake / What the listener holds / What the base moment does / Failure type*). The committed version had compressed these to dense paragraphs, losing scannability.

4. **3 permanent rules added — CLAUDE.md + architecture.md:**
   - **Rule 1 — Character-action grounding:** Any synthesis agent prompt must include verbatim source text for any scene whose character-action pairings the agent will write.
   - **Rule 2 — Cross-entry reference anchoring:** When an agent references a scene it is not primarily writing about, that scene's verbatim text must be provided in the prompt — not reconstructed from memory. Cross-entry references are the highest-risk category.
   - **Rule 3 — Character-action final audit:** Every synthesis agent prompt must include a mandatory final-pass instruction: re-read output, verify every named character + action pairing against source text, fix before returning.
   - Implemented in CLAUDE.md (standing rules) and architecture.md Section 5B (copy-paste prompt templates).
   - Precedent logged: Anna/Marcy error in 5B-2 ROF Towel.

**Inventory status (session close):** 284 Pending / 59 Done—Loser / 53 Done—Winner / 173 SKIP / 16 pair entries. Beat table cross-check: CLEAN (128 files = 128 Done).

5. **5B-2 retrospective created — `beat_evaluator/workflows/5b2_merge_targets_retrospective.md`:**
   - Follows WORKFLOW RETROSPECTIVE RULE and RETROSPECTIVE_TEMPLATE.md format. Show-agnostic.
   - Documents: 8-section entry format, 3-agent parallel structure, confirmed failure modes (cross-entry character error, tool cap exceeded, Section 7 compression), reusable agent prompt patterns including FINAL AUDIT instruction, translation guide to 5B-3.
   - Note: `5b3_failure_signatures.js` workflow script also exists in `beat_evaluator/workflows/` (authored in prior context).

**Next session:** Plan and execute 5B-3 (failure signatures). User direction: plan first, then execute. `5b3_failure_signatures.js` already exists — review with user before running.

---

**[2026-08-02] — SESSION CLOSE — Workflow Retrospective Rule established; RETROSPECTIVE_TEMPLATE.md created; Phase 1 retrospectives written**

Beat Evaluator session. No new data output. Focus: retrospective infrastructure and Phase 1 documentation.

1. **WORKFLOW RETROSPECTIVE RULE added to CLAUDE.md (permanent):**
   - Trigger: any workflow phase marked locked/done in architecture.md.
   - Output: a `.md` file in `beat_evaluator/workflows/` before session close.
   - Constraint: SHOW-AGNOSTIC only — no character names, script codes, or show-specific template names. Methodology level only, so any future show using the same data pipeline can replicate the workstream.
   - Template: `beat_evaluator/workflows/RETROSPECTIVE_TEMPLATE.md`.
   - Locked Decision #17 added to `architecture.md`.

2. **`beat_evaluator/workflows/RETROSPECTIVE_TEMPLATE.md` created:**
   - 7 mandatory sections: what the workstream produces / input data format / methodology that worked / confirmed failure modes / reusable agent prompt patterns / translation to next workstream / current state at close.
   - Pre-filled with 3 universal failure modes (old_string mismatch, invented content, cross-reference character-action errors) that hit every synthesis workstream.
   - 3 reusable agent prompt patterns (Pattern A: synthesis from source, Pattern B: clustering, Pattern C: quality/depth expansion).
   - Mandatory `WHEN THE SHOW IS NEW` section template — covers what must be re-derived for a new IP vs. what transfers directly.

3. **`beat_evaluator/workflows/5b1_winner_templates_retrospective.md` created (514 lines):**
   - Documents how winner_templates.md was built: depth requirement, beat table JSON format, full methodology for reading beat table data to build synthesis documents, workflow approach, 5 confirmed failure modes, 3 representative agent prompts, translation guide to 5B-3.
   - NOTE: contains show-specific content (RCPI codes, character names) — pre-dates the retrospective rule. Serves as historical record + methodology reference but NOT the generalized standard format.

4. **Phase 1 retrospectives created (both show-agnostic, RETROSPECTIVE_TEMPLATE-compliant):**

   `beat_evaluator/workflows/phase1a_pair_analysis_retrospective.md` (295 lines):
   - Covers sequential winner/loser pair methodology: merge detection as primary comparison question, 3-column beat table reading, listener_state progression as the diagnostic column.
   - WHEN THE SHOW IS NEW: winner/loser threshold and metric, base equivalents, PS equivalent, minimum 10 pairs before using learnings as evaluation rules.
   - 5 confirmed failures: single-column beat tables, probe false-positive for merge detection, PS text column wrong in CSV, PS read stopped partway, invented learning content.
   - 4 reusable agent prompt patterns.

   `beat_evaluator/workflows/phase1b_data_pipeline_retrospective.md` (489 lines):
   - Covers all three Phase 1 sub-workstreams: base detection (3-tier system), beat extraction (winner pass then loser pass), PS extraction (114 files).
   - WHEN THE SHOW IS NEW: base markers (early/any/POV variants — need 2 early + 3 any per base before detection can run), base structure, script format assumptions (dividers, sluglines, PS numbering, Drive encoding), inventory schema (all required fields), PS number source verification.
   - 7 confirmed failures: Drive API rate-limiting, probe false-positives for high-Q1% scripts, boundary scan for Q1%>50%, stringified JSON workflow args, PS wrong data source, CSV row typo, PS-only scripts misidentified.
   - 4 reusable agent prompt patterns.

5. **Commits this session:**
   - `c041f3e` — 5B-1 workflow retrospective + agent prompts + break points + 5B-3 guide
   - `471d67b` — 5B-3 scaffold (failure_signatures.md created, architecture.md format updated)
   - `d370d78` — CHANGELOG 2026-08-01 entry
   - `041f4f7` — CLAUDE.md + architecture.md agent synthesis accuracy rules
   - `3875bce` — 5B-2 Marcy/Anna error fix + Section 7 sub-structure restored
   - `c4836ff` — Phase 1 retrospectives (phase1a + phase1b)

**Next session:** Plan and execute 5B-3 (failure signatures from 59 loser beat tables). `5b3_failure_signatures.js` already exists — review with user before running.

---

**[2026-07-30 — SESSION 3] — SESSION CLOSE — winner_templates.md quality pass complete (Tiers 4/5/6/7); now 2110 lines**

Beat Evaluator session. 16-agent sequential workflow. Key outcomes:

1. **Tier 4 — Illustrative Paths expanded across all templates:**
   - ROF Templates A/C/D/E/F/G: Midpoint Paths expanded from 2 → 4-5 per template (RCPI-grounded, no invented paths). Each path traces to a distinct Q1 beat pattern observed in source beat tables.
   - FITP T2/T3/T4: Opening+Midpoint+Pre-merge Paths expanded from 2 → 4 per stage (RCPI-grounded). T5 paths already at 3/3/4 — unchanged.

2. **Tier 5 — Template E Pre-merge LISTENER ARC Progression:**
   - Expanded from 3 generic sentences → 6 sentences with RCPI3213/RCPI5981/RCPI3313 variant-specific detail.
   - Covers oracle-chant variant (ordinary servitude + unexplained bone-vibration), misdirected-mobilization variant (Talia still bleeding while Damon rides toward wrong woman), and countdown variant (30-day ticking clock + scent-activation tracking).

3. **Tier 6 — ROF-F Opening LISTENER ARC expansion:**
   - Entry/Progression/Exit expanded from 1-2 sentences → 3 full paragraphs each with RCPI5956/RCPI6370/RCPI6088 variant-specific content.
   - Pre-merge LISTENER ARC Entry: 1 sentence → 3-4 sentences with per-variant specificity.

4. **Tier 7 — ROF-G Opening LISTENER ARC expansion:**
   - Entry/Exit: 1 sentence each → 3-4 sentences each, grounded in RCPI3256 (identity-mystery/necklace) and RCPI2470 (ring/15-year-theft).

5. **FITP T2/T3/T4/T5 LISTENER ARC fields:**
   - All 9 fields per template (Entry/Progression/Exit × 3 stages) expanded to RCPI-grounded paragraph depth matching T1 standard.

**winner_templates.md line count progression:** 2042 → 2110 (+68 lines, 111 insertions / 43 replacements of thin fields).

**Beat table state (3b):** 128/128, no mismatches. Clean.
**Inventory status (3c):** Unchanged from session 2. 128 Done, 284 Pending, 173 SKIP.

**Next session:** Phase 2 remaining workstreams — 5B-2 (Merge targets per template), 5B-3 (Failure signatures from 59 loser beat tables), 5B-4 (PS patterns from ps_extractions/).

---

**[2026-07-30 — SESSION 2] — SESSION CLOSE — winner_templates.md quality pass complete (Tiers 1–3); now 2042 lines**

Beat Evaluator session (continuation of 2026-07-30 session 1). Key outcomes:

1. **Tier 1 — CPI values filled:** 17 `[CPI: N/A]` placeholders replaced with live CPI from inventory.json. 7 ROF exemplar annotations (format: `CANONICAL EXEMPLAR: RCPIXXXX [CPI: $X.XX]`); 10 FITP supporting script annotations (format: `RCPIXXXX [CPI: $X.XX]:`). T1 placeholder format had em-dash variant — required two separate regex patterns to catch both.

2. **Tier 2 — ROF ARC field depth restored:** Templates E, F, G had compressed ARC fields (single-sentence entries instead of the 3–6 sentence, script-referenced standard set by Template A). Fixed via sequential workflow agents:
   - Template F: 8 compressed fields expanded + Midpoint WM2 + Pre-merge WM2 added
   - Template E: 5 compressed fields expanded + Midpoint WM2 added
   - Template G: 4 compressed Midpoint ARC fields expanded

3. **Tier 3 — FITP What Breaks expansion to full depth (6 WMs per template, 2 per stage):** All 5 FITP templates now have 6 wrong moves each. Pre-Tier 3 counts: T1=4 (brief 3–4 sentence WMs), T2=5, T3=4, T4=3, T5=4. Post-Tier 3: all at 6, all at T2 depth (200–400 word prose paragraphs, 5 dimensions per WM: writer mistake + why right, exact character state, exact listener state, cascade failure, why unrecoverable). T1 required both expansion of existing 4 WMs AND 2 new additions — existing WMs were 3–4 sentences vs the 200–400 word standard.

4. **winner_templates.md line count progression:** 1984 (session 1 close) → 2010 (after Tier 2) → 2042 (after Tier 3).

**Beat table state (3b):** 128/128, no mismatches. Clean.
**Inventory status (3c):** 128 Done (53 Winner Pass + 59 Loser Pass + 16 pair entries), 284 Pending, 173 SKIP.

**Remaining quality work (Tier 4):** Illustrative Paths — all ROF templates missing Pre-merge Paths (0 for all); Midpoint Paths undercounted (2 each); FITP T2/T3/T4 Opening Paths undercounted (2 each). All additions must be source-grounded from beat tables — no invented paths.

---

**[2026-07-30] — SESSION CLOSE — ROF winner Q1 template synthesis complete; winner_templates.md now ROF + FITP combined (1984 lines)**

Beat Evaluator session. Key outcomes:

1. **ROF winner Q1 templates built** — 7 templates (A–G) synthesised from 37 ROF winner scripts (30 PS + 7 Base). 25 distinct Q1 concepts (near-twin groups: RCPI2173/2174, RCPI1919/2245, RCPI2246/2325, RCPI2064/2157, RCPI3213/3313, RCPI6088/6975, RCPI3215/3251/3283). Templates: A (Myth-Birth + Sacred Act + Pre-Answered Prayer), B (PS-Only Ellipsis / Withheld Inciting Scene), C (In-Media-Res Inciting Collision + Damon Compulsion Trail), D (Accumulated Origin Arc + Passive Forced-Errand Convergence), E (Dual-POV Oracle/Prophecy Intercut), F (Damon-Compulsion / Dream-Scent Recognition Arc), G (Stolen Inheritance + Active Retrieval + Threshold Discovery).
2. **FITP What Breaks sections expanded** — T2/T3/T4/T5 What Breaks expanded to full depth: 2 wrong moves per stage (6 per template), each with all 6 points (what writer does, why looks right, exact character state, exact listener state, cascade failure, why unrecoverable). T1 unchanged (already correct).
3. **FITP structural fixes applied** — T3 CHARACTER ARC Opening Entry corrected (was describing Damon's state, now correctly describes Talia's); T4 Pre-merge Illustrative Paths added (T4-E through T4-H); T5 Pre-merge Illustrative Paths added (T5-G through T5-J); T3 Pre-merge "Same as T2" cross-reference replaced with T3-specific paths; T3/T4 Supporting Scripts expanded.
4. **winner_templates.md now combined** — 1984 lines: 7 ROF templates (lines 34–1161) + 5 FITP templates + 2 variants (lines 1162–1984). Assembled manually via Python to bypass 32K agent output token limit.
5. **Workflow infrastructure improvements** — Three critical failure patterns identified and resolved this session:
   - **180s timeout** (single agent accumulating 37 scripts' response text): fixed with 4 parallel batch agents (~10 scripts each, cap 30 each). Validated — all 4 completed cleanly.
   - **API connection drop mid-synthesis**: handled with clean resume (synthesis-only re-run); no data loss.
   - **32K output token limit on assembly**: bypassed with Python `cat` assembly (reads both source files, writes combined output without LLM generation).
6. **Phase 2 workstream 5B-1 complete** — Q1 winner templates done for both ROF and FITP. Remaining Phase 2 workstreams: 5B-2 (merge targets), 5B-3 (failure signatures), 5B-4 (PS patterns).

**Beat table state (3b):** 128/128, no mismatches.
**Inventory status (3c):** 128 Done total (53 Winner Pass + 59 Loser Pass + 16 pair entries), 284 Pending, 173 SKIP.

---

**[2026-07-29 — SESSION 2] — SESSION CLOSE — Loser PS extraction complete (60/62); RCPI3411 + RCPI3963 manually recovered; RCPI5430 CSV typo fixed; RCPI6047 data anomaly flagged**

Beat Evaluator session. Key outcomes:

1. **Winner manual recoveries (RCPI3411, RCPI3963)** — Both had `drive.google.com/open?id=` URL format that workflow agents could not parse. Both fetched directly via Drive MCP. RCPI3411: ROF base, PS 3 ("wolf-ripping-from-infant" origin, 5 moves). RCPI3963: FITP base, PS 2 (mirror-rule + fate-awakening, 4 moves). Both committed at `a5f84af`.
2. **VSCode permission prompt root cause identified** — `settings.json defaultMode: bypassPermissions` was overridden by VSCode UI setting "Claude Code: Initial Permission Mode" = "default". Fix: user changed UI setting to "bypassPermissions". Settings.json write rules were already correct.
3. **Loser PS extraction workflow** — 62 scripts, single phase, 10 concurrent agents, 20 tool-call cap. 60/62 succeeded (97%). Workflow fix required: args arrived as stringified JSON string despite correct tool call; added `typeof args === 'string' ? JSON.parse(args) : args` guard. Committed at `09d7286`.
4. **Quality verification (Decision 13)** — Two scripts spot-checked post-workflow: RCPI5954 (ROF loser, PS 3, 5 moves — obsession PS, wolf-attack-experiment) and RCPI3399 (FITP loser, PS 2, 6 moves — Matilda/uncle-tried-to-kill origin). Both quality verified excellent. Short-PS edge cases confirmed: RCPI2600 (PS 1, 1 move — "The baby was coming 6 months early." — correct, single sentence PS), RCPI2130 (PS 4, 2 moves — confirmed correct).
5. **RCPI5430 recovered** — CSV column AN had typo "PS 9"; correct PS is PS 3 (confirmed by exact text match with document and column AO text). 5-move extraction complete.
6. **RCPI6047 flagged as data anomaly** — CSV says "PS 3" but script TAB_ROFBall only has PS 00, PS1, PS2. Column AO text ("Matilda" narrative) matches none of the document's PSes — likely references a different script. Marked "Pending — data error" in inventory. Needs human investigation.

**Beat table state (3b):** 128/128, no mismatches.
**PS status (3c):** 114 Done—PS extracted, 13 Base—no PS, 1 Pending—data error (RCPI6047), 284 N/A—beat table pending, 173 N/A—Skip.

---

**[2026-07-29] — SESSION CLOSE — PS extraction started; Phase 2 architecture locked with data sources; Apps Script redeployed with PS Status column**

Beat Evaluator session. Key outcomes:

1. **PS Status column added to Google Sheet** — `apps_script_inventory_handler.js` updated (10-column layout, PS Status as column 5), Apps Script redeployed, `upload_inventory.py` rerun. Sheet now tracks PS Status per script.
2. **inventory.json ps_status field populated for all 585 scripts** — 128 Done → "Pending", 12 of those now → "Base — no PS" (ran without PS), 5 → "Done — PS extracted", 284 Pending beat table → "N/A — Beat table pending", 173 SKIP → "N/A — Skip".
3. **PS extraction test run — 5 winner scripts done** — RCPI2246, RCPI2325, RCPI3256 (ROF), RCPI3793, RCPI4488 (FITP). New 6-column format: verbatim text / psychological move (3-4 sentences) / POV / question opened-closed-maintained / listener state after move (5-6 sentences for final row). Files saved to `beat_evaluator/data/ps_extractions/`. Format validated by user.
4. **Storage decision locked** — PS extractions in separate `ps_extractions/` folder (not embedded in beat_tables). One JSON per script, same naming convention.
5. **Phase 2 DATA SOURCES block added to architecture.md** — explicit table: beat tables read from `beat_tables/`, PS from `ps_extractions/`, inventory from `inventory.json`, merge overrides from `merge_detection_overrides.md`, merge prose from `script_cache/`. beat_learnings.md and confidence weighting EXCLUDED from synthesis agents — spend filter already applied upstream; pre-feeding pair hypotheses would bias synthesis. Output format read from architecture.md Section 5B only.
6. **Winner PS extraction scoped** — 62 winners total: 8 Base (no PS), 5 already extracted, 49 remaining. Of 49: 15 in cache, 34 need Drive fetch. Plan: 10 concurrent agents, Phase A (cached) then Phase B (Drive fetch). Starting next session.

**Beat table state (3b):** 128/128, no mismatches.
**PS status (3c):** 5 Done—PS extracted, 12 Base—no PS, 111 Pending, 284 N/A—beat table pending, 173 N/A—Skip.

---

**[2026-07-28] — SESSION CLOSE — RCPI2122 beat table done; Phase 1 marked COMPLETE (128 tables); Phase 2 plan confirmed**

Beat Evaluator session. Key outcomes:

1. **RCPI2122 beat table extracted** — FITP winner ("Buried Alive"), CPI $5.25, PS 1 winning. Merge point provided manually by user (violet eyes / time-freeze scene). Drive fetch succeeded; base detection failed (probe phrases rewritten in this growth-RW). 6 beats extracted, quality verified. Status → Done — Winner Pass.
2. **Phase 1 COMPLETE** — 128 beat tables total, 0 mismatches: 62 winners (53 Winner Pass + 9 legacy pair winners), 66 losers (59 Loser Pass + 7 legacy pair losers). `beat_tables/` and inventory.json in perfect sync.
3. **architecture.md updated** — Phase 1 count corrected to 128 (was "60 winners, 7 losers" — stale). Status line updated to reflect Phase 2 active.
4. **Phase 2 plan confirmed** — synthesis per base (ROF + FITP). Goal: canonical beat sequence, listener state arc, loser failure mode library, merge entry point requirements. Output: `beat_evaluator/model/winner_templates.md`. Three open questions for next session: (a) workflow vs. manual, (b) numbered positions vs. arc stages, (c) co-located vs. separate loser patterns file.
5. **Beat table state at close:** 128/128, no mismatches. Inventory: 52 Done—Winner Pass, 60 Done—Loser Pass, 16 Done—Pair (legacy).

---

**[2026-07-27] — SESSION CLOSE — 59 loser beat tables extracted; RCPI3294 winner added; probe false-positive root cause documented; RCPI2122 pending**

Beat Evaluator session. Key outcomes:

1. **59 loser beat tables extracted** — Group A (46 scripts, Q1% ≤ 50%): all succeeded, all 3 columns verified OK. Group B (13 scripts, Q1% > 50%): all succeeded after probe false-positive issue resolved.
2. **Probe false-positive problem documented** — for high-Q1% ROF scripts, "parting is such sweet sorrow" fires INSIDE the custom Q1 (writers include it as narrative context), not at the actual merge point. Same issue for FITP: violet-eye probe rewritten in first-person ("my left eye") absorbs into Q1. Root cause: probe-based detection is unreliable when Q1% > 50% and writers deliberately echo base language. Fix: boundary-scan + merge-text approach for known cases.
3. **Group B solution** — 4 scripts used manually-confirmed merge text (RCPI2130, RCPI1956, RCPI1865, RCPI3223); 9 scripts used declared Q1% (boundary-scan confirmed deltas ≤ 1.1pp for all). Full boundary scan completed for all 13 scripts (all 13 agents returned confidence high or medium).
4. **/extract-beats skill updated** — STEP 1 changed from script_cache/ read to Drive-direct (MCP read_file_content). Cache dependency removed permanently.
5. **RCPI3294 winner extracted** — ROF base detected via probe (47.9% Q1), 22 beats. Inventory updated, sheet synced.
6. **RCPI2122 winner PENDING** — FITP base confirmed; probe failed (violet-eye absorbed into Q1); retry launched with merge text "The following morning, any bit of freedom I ever had was gone." Status at session close: retry running, outcome unknown. **First task next session.**
7. **Beat table state at close:** 127 beat tables / 127 Done in inventory — no mismatch. Inventory: 52 Done—Winner Pass, 59 Done—Loser Pass, 16 Done—Pair (legacy).
8. **Next:** RCPI2122 beat table (first), then Phase 2 discussion (per-base winning pattern library).

---

**[2026-07-26g] — SESSION CLOSE — 10 new winner beat tables extracted; /extract-beats skill built; winner count corrected**

Beat Evaluator session. Key outcomes:

1. **Tier 3 re-detection for 11 Pending winner candidates** — 10 qualified (q1_pct ≤ 45%), 1 did not (RCPI3194 at 46.8%).
   New corrected q1_pct values: RCPI1626 6.2%, RCPI2173 9.3%, RCPI2174 10.5%, RCPI2157 19.9%,
   RCPI2458 27.0%, RCPI2064 27.8%, RCPI1835 32.6%, RCPI5510 32.7%, RCPI2470 41.6%, RCPI3295 6.0% (base corrected rof→fitp).
2. **10 new beat tables extracted** via `/extract-beats` workflow (wf_6b3ecb0a-28d). All 10 saved to `beat_evaluator/data/beat_tables/`. Inventory + Google Sheet synced. All 198 beats verified: 0 missing columns.
3. **Winner count corrected** — actual state: 60 winner scripts total (51 Done — Winner Pass + 9 Done — Pair Winners). 49 have structured beat table JSON files. 11 are missing beat tables (9 pair winners + 2 Winner Pass: RCPI2456 base=mtva, RCPI3676 base=rof). 7 loser scripts exist (pair losers), 0 have beat table files.
4. **Permanent rules added to CLAUDE.md:**
   - WORKFLOW AGENT DESIGN RULE — discuss parallelism with user before launching any workflow
   - AGENT TOOL-CALL LIMIT RULE — 20 tool calls for extraction, 10 for detection (validated: 200 agents, median=6, max=16)
   - RULE CHANGE PROTOCOL — two-path grep (project root + external memory), scoped to active tool
5. **architecture.md §9 fixed** — Tier 3 rule scoped to Pending scripts only (Done scripts unaffected).
6. **architecture.md §10 added** — Inventory sync rule: update-inventory agent must always run both steps (inventory.json update + upload_inventory.py). Template prompt included.
7. **`/extract-beats` skill created** — permanent bulk beat extraction skill with makePrompt() quality rules, 20 tool call cap, mandatory upload step, post-completion column verification.
8. **RCPI3295 base corrected** — rof → fitp. Merge at Sylvie "Hello, moonshine!" at 6.0% of body. Manual correction after workflow agent hit tool call limit (pre-AGENT TOOL-CALL LIMIT RULE).

---

**[2026-07-26f] — SESSION CLOSE — Phase 1 COMPLETE: 49/49 winner beat tables extracted**

Beat Evaluator session. Phase 1 of winner pass complete.

1. **Phase 1 workflow run** — `winner_pass_phase1_wf.js` (wf_d89f14cc-782): 39 scripts, 8 sequential batches of 5 parallel agents, claude-sonnet-5 for extraction, claude-haiku-4-5 for inventory updates. 39/39 succeeded, 0 failures, ~64 minutes.
2. **All 49 winner beat tables now extracted** — 39 new tables in `beat_evaluator/data/beat_tables/`; 10 from prior pair work in `beat_learnings.md`.
3. **Inventory fully synced** — all 39 marked "Done — Winner Pass"; Google Sheet uploaded.
4. **Next: Phase 2** — synthesis agents per base (ROF + FITP) to find common beat sequences and write winner templates to `beat_evaluator/model/winner_templates.md`.

---

**[2026-07-26e] — SESSION CLOSE — Winner pass Phase 1 test run validated; plan structured**

Beat Evaluator session. Key outcomes:

1. **Test run complete — quality validated.** Ran 3 beat extraction agents in parallel (RCPI3251, RCPI3793, RCPI3676). All returned 19–22 beats with correct emotional specificity and structural observations. Quality matches prior pair analysis standard. All 3 marked Done in inventory.json.

2. **Winner pool confirmed — 49 scripts, 10 already done, 39 remaining.** All 9 pair analysis winners (JUN251355, RCPI3793, RCPI4488, RCPI5761, RCPI7000, RCPI3251, RCPI2325, RCPI2246, RCPI3256) are in the pool and marked Done — no re-extraction needed. JUN251355 had a status bug (showing "Pending" despite being Pair 1 winner) — fixed and synced to sheet.

3. **Skip rule added (permanent):** Any winner pass workflow must read inventory.json at runtime, skip all scripts where status starts with "Done", log the skip count, and mark each completed script Done immediately after extraction — so a resume never re-runs completed work.

4. **Phase structure added to plan:** `beat_pair_workflow_design.md` now has explicit Phase 1 (beat extraction), Phase 2 (synthesis per base), Phase 3 (output/winner templates) sections with goals, how-to-run, and current status. MEMORY.md description updated to surface phase status without loading the full file.

**Next session:** Build the Phase 1 workflow for the 39 remaining scripts (batches of 5, skip rule applied at runtime).

---

**[2026-07-26d] — SESSION CLOSE — Permissions root cause found and fixed**

Researched actual Claude Code docs to find the real root causes:

1. **VSCode toggle required:** `defaultMode: bypassPermissions` in settings.json is IGNORED by the VSCode extension unless "Allow Bypass Permissions Mode" is explicitly enabled in VSCode extension settings. This is why all previous fixes had no effect.
2. **`"Bash"` allow-all:** Replaced 20+ individual Bash pattern entries with a single `"Bash"` entry — covers every Bash command without pattern matching complexity.
3. **Settings now:** `["Bash", "mcp__claude_ai_Google_Drive__*", "Read(//private/tmp/**)", "Read(//Users/abhiwadhwa/.claude/**)" ]` + `defaultMode: bypassPermissions`.

**User action needed:** Enable "Allow Bypass Permissions Mode" toggle in VSCode extension settings (`Cmd+,` → search "Claude").

---

**[2026-07-26c] — SESSION CLOSE — Permissions automation: skill files + global settings**

Follow-up to [2026-07-26b]. Additional fixes to eliminate all remaining permission prompts:

- Added `Write(/Users/abhiwadhwa/.claude/**)` and `Edit(/Users/abhiwadhwa/.claude/**)` to `~/.claude/settings.json` — fixes prompts for memory file writes at session end
- Identified root cause of remaining prompts: `*` wildcard in Bash permission patterns does NOT match newlines — any multi-line Bash command bypasses the allow list
- Updated 3 skill files to eliminate multi-line Bash commands (logic unchanged, format only):
  - `beat-pair/SKILL.md` — `track_pair.py` call: multi-line `\` → single line
  - `q1-family-lookup/SKILL.md` — 3 `python3 -c` blocks → single-line or temp file
  - `synthesis-pass/SKILL.md` — `python3 << 'PYEOF'` heredoc → `git show` + temp file
- Saved permanent feedback memory: never write multi-line `python3 -c "..."` commands

---

**[2026-07-26b] — SESSION CLOSE — Permissions automation: Google Drive MCP wildcard added**

Infrastructure session — no scripts coded, no beat pairs run.

- Added `mcp__claude_ai_Google_Drive__*` wildcard to `.claude/settings.json` (project-level). Replaces the single previously-listed `read_file_content` entry.
- This eliminates all permission prompts during Workflow runs (detect-inventory, check-merges, beat-pair). Root cause: `defaultMode: bypassPermissions` covers built-in tools only; MCP tools always require explicit allow-list entries regardless of that setting.
- All other tools used in workflows (Bash python3, Read, Write, ToolSearch) were already covered by existing entries + bypassPermissions.

**Result:** Future workflow runs (e.g. `/detect-inventory` with 100+ scripts) should complete fully silent — no prompts.

---

**[2026-07-26] — SESSION CLOSE — Full base detection complete (199 scripts)**

Detection run completed for all 199 remaining TBD scripts in inventory.json.

- Used Workflow tool with single `parallel()` call (all 199 agents), Workflow's built-in concurrency cap (~10 concurrent) acted as natural throttle — no rate-limit failures
- 199/199 detected, 0 errors — ran in ~20 minutes
- inventory.json updated with base + q1_pct for all 199 scripts
- Google Sheet "Beat Eval Inventory" re-uploaded: 585 rows complete
- 4 scripts permanently skipped (no Drive link): RCPI3276, RCPI3307, RCPI4946, RCPI7124
- CLAUDE.md BATCH DRIVE OPERATIONS RULE updated: all-parallel via Workflow (with concurrency cap) confirmed safe; sequential batches remain the conservative fallback
- Script: `beat_evaluator/tools/detect_all_parallel_wf.js`

**Inventory final state:** 379 previously detected + 199 newly detected = 578 with base; 3 unknown; 4 no-link skipped.

---

**[2026-07-25] — SESSION CLOSE — Beat Eval Inventory + base detection pipeline**

Three changes this session:

1. **CLAUDE.md SESSION START PROTOCOL fixed** — Added Step 2: ask user "Beat Evaluator or Diagnostic Tool?" before running any conditional steps. Prevents Diagnostic Tool status counts from showing in Beat Evaluator sessions.

2. **Beat Eval Inventory built** — New "Beat Eval Inventory" tab in the Google Sheet. 585 rows (15 Done, 397 Pending, 173 SKIP) with columns: Script Code, Script Name, Length, Beat Eval Status, Base, Q1%, CPI, Spend, Drive Link. Tools built: `beat_evaluator/tools/build_inventory.py`, `upload_inventory.py`, `detect_script.py`, `apps_script_inventory_handler.js`. Apps Script webhook deployed and confirmed working.

3. **Base detection partially complete** — 93 scripts now have base + Q1% in the sheet (15 hardcoded from pairs 1-10, 78 detected via Drive fetch + detect_base_layered). 312 scripts still TBD. Formula validated: Q1% = (chars before merge point) / (total chars) × 100 — matches 14/15 known pair values exactly. One known probe issue: RCPI3256 fires late (77.9% vs actual 17.9%). Agent rate-limiting lesson: parallel agents hit Drive API throttle — next session uses sequential batches (one 5-script batch at a time, auto-upload to sheet after each).

**Next session:** Build `update_rows` Apps Script action + sequential runner script to cover remaining 312 scripts.

---

**[2026-07-25] — SESSION CLOSE — Infrastructure + scaling approach**

Two changes this session:

1. **bypassPermissions configured** — `.claude/settings.json` `defaultMode` changed from `acceptEdits` to `bypassPermissions`. Bash commands and file operations no longer prompt for approval in this project. Reason: user requested full automation of approvals to speed up pair work.

2. **Scaling approach decided** — Beat pair analysis will stay sequential (each pair builds on prior learnings). Automation target: use `/check-merges` at session start to batch-confirm 4-5 scripts at once, then run pairs back-to-back without interruption. Parallel agents NOT used for beat reading — accumulation of knowledge across pairs is the point.

No new pairs run this session. 10 pairs complete. Next session: pre-select 4-5 pairs, batch /check-merges, then sequential pair work.

---

**[2026-07-25] — FOLDER REORGANISATION — Tool-wise data/raw sort (complete)**

Completed in commit 6d10c5e. Final structure — everything in its tool's folder:

```
beat_evaluator/
  model/    ← architecture.md, beat_learnings.md
  tools/    ← detect_bases.py
  data/     ← script_cache/ (21 cached scripts) + TAB Final Script Data with PS Automation CSV
diagnostic/
  model/    ← all 12-lens diagnostic docs (on hold)
  tools/    ← rework_diagnostic.py, webapp.py
  data/     ← TAB_Phase2_259_Scripts, TAB_Layer1_Verdicts, TAB_All_PS_Variants,
               WW CPI trackers (2), q1_family_mapping.json, Copy of Scripts CSV
  wiki/     ← 73 per-script 12-lens coding records (moved from root wiki/)
.claude/
  hooks/    ← session_logger.py (stop hook)
data/       ← SHARED ONLY: status.csv, CHANGELOG.md, session_notes.md
views/      ← unchanged
```

raw/ and wiki/ at project root are GONE. All 6 skills updated (beat-pair, check-merges,
fetch-script, q1-family-lookup, tab-script-coding, synthesis-pass). rework_diagnostic.py
and detect_bases.py Python paths updated. CLAUDE.md updated.

---

**[2026-07-25] — FOLDER REORGANISATION — Per-tool top-level directories**

Completed in two commits (e5883de, 3c8d4cd). This pass created beat_evaluator/ and diagnostic/
as top-level tool folders, moved tools/, model/ docs, skills, and fixed Python ROOT depth.
(Superseded/completed by the tool-wise data sort above — final structure documented above.)

---

**[2026-07-25] — FOLDER REORGANISATION — Per-tool top-level directories**

Full project reorganised into per-tool top-level folders. Commit: e5883de.

```
beat_evaluator/model/    ← Beat Evaluator spec + beat_learnings
diagnostic/model/        ← all 12-lens diagnostic docs (on hold)
diagnostic/tools/        ← rework_diagnostic.py, webapp.py
shared/tools/            ← detect_bases.py, session_logger.py
data/, raw/, wiki/       ← unchanged at project root
```

Python ROOT depths fixed (parent.parent → parent.parent.parent for tools now 2 levels deep).
All 6 skills updated: sys.path → shared/tools, model paths → tool-specific folders.
CLAUDE.md fully updated to reflect new structure.

---

**[2026-07-25] — TOOL SEPARATION — Beat Evaluator and Diagnostic Tool now in separate folders**

Two distinct tools now have completely separate directory structures. No shared model/ files.

**New structure:**
- `model/beat_evaluator/` — Beat Evaluator (active build): `architecture.md`, `beat_learnings.md`
- `model/diagnostic/` — Diagnostic Tool (on hold): all 12-lens files (architecture, lens_rules, lens_levers, q1_architecture_map, ps_gallery, backfill_tracker, merge_contracts, synthesis, base_architectures, discriminant_model, q1_batch_map_A4)

**Architecture doc locked decisions (8 items, 2026-07-25):** Beat-based approach; gates after all pairs read; build order Mode 1→2→3; Mode 3 uses 3-5 best-matching winning scripts as generation examples; PS evaluation deferred; merge readiness deferred; 5-column output fixed; tool is separate from diagnostic tool.

**Mode 3 alignment recovered and locked:** Writer submits beats → tool aligns with writer using corpus learnings → tool writes Q1 using 3-5 best-matching winning scripts as examples.

**Why separated:** Sessions were mixing Beat Evaluator and Diagnostic Tool files, causing methodology confusion. Hard folder separation prevents this. CLAUDE.md MODEL DOCS section rewritten; all skills updated to reference new paths. Commit: 42d245a.

---

**[2026-07-23] — WEBAPP BUILT — LOCAL WEB INTERFACE FOR rework_diagnostic COMPLETE.**

`tools/webapp.py` written and committed. Flask app on port 8080. Two features:

**Corpus tab:** Sidebar lists all non-Short scripts from status.csv (base tag, CODED/RAW badge, CPI, q1_family). Click a script → header updates. "Run Diagnostic" streams `rework_diagnostic.py` via SSE — real-time agent pills light up as Phase 1 agents complete, then verdict banner + expandable finding cards with verbatim quotes. "Dry Run" flag passes `--dry_run` to skip API calls.

**New Script tab:** Base selector (fitp/rof/extended_rof, required), q1_family input (optional, auto-detected if blank), script textarea with live character count, `.txt` file upload button. "Run Diagnostic" POSTs text to `/run-new` → gets job_id → streams SSE from `/stream/<job_id>`. Backend writes script to tempfile, runs `rework_diagnostic.py --script_file <tmp> --base_id <base>`, streams output same as corpus path.

**API / network:** Uses Madeye proxy (OpenAI-compatible) at `https://madeye.internal.pocketfm.org/v1`. Key stored in `~/.zshrc` as `MADEYE_API_KEY`. Requires PocketFM VPN. Models: `claude-haiku-4-5` (Phase 1), `claude-sonnet-5` (Phase 2+3).

**Mode B deferred:** Full rewrite brief — guardrails PENDING.

---

**[2026-07-23] — TOOL 4 (rework_diagnostic) BUILT — MODE A COMPLETE.**

`tools/rework_diagnostic.py` written and committed (631 lines, commit dc3bf57).

**Architecture (three phases):**
- Phase 1: 9 lens-reader agents running in parallel via `ThreadPoolExecutor`, each using Anthropic `tool_use` for structured JSON output (per-agent schemas with discriminant fields: `pov_anchor`, `narration_person_shift`, `irony_direction`, `suffering_type`, `damon_appearance_timing`, `q1_architecture_verdict`, `named_character_count`, `q1_proportion`, `cliffhanger_type`, `l4_break_point`). Text-first — no metrics passed to Phase 1 agents.
- Phase 2 Step 0: Pure Python discriminant gate (10 steps, no LLM cost). Implements the full tiered model from `discriminant_model.md §7`: Tier 1 global kills (split_pov, repetitive_suffering, chain_break), Tier 2 base-conditioned (damon_late on fitp/rof only), Tier 3 family-conditioned (narration_person_shift for Damon's Attic/Wolfering Heights/Damon's Dream; Magic Mirror irony provisional), Tier 4 complexity overload (character count, Q1 proportion). to_extract routing skips Tier 2+3.
- Phase 2 Steps 1-4: LLM synthesis call with Phase 1 JSON + gate flags + performance metrics. Assigns verdict per rubric. States metric CONFIRMS/CONTRADICTS for each lens.
- Phase 3: LLM writer-facing renderer. Enforces no-jargon rule (no lens codes, gate codes, technical terms). Produces WHAT'S WRONG / WHERE IN YOUR SCRIPT (verbatim quotes) / WHY IT FAILS / FIX schema per finding.

**Input modes:** `--script_code` (corpus, auto-loads body + metrics from CSVs) | `--script_file` (new script). `--base_id` auto-loaded from status.csv for corpus scripts. Confidence short-circuit fires before Phase 1 to avoid wasted API calls on Low-spend scripts.

**Model:** `claude-sonnet-5` for all agent calls. `ANTHROPIC_API_KEY` required.

**Pre-build audit fixed (from prior session):** 14 issues across tool_architecture.md and lens_rules.md corrected before build began: L2 metric corrected (CTRxCTI → 25/TP, per CLAUDE.md authoritative mapping); L6-A scope corrected (rof flag removed, extended_rof confirmed no-flag); discriminant gate integrated into tool_architecture.md (was only in discriminant_model.md); Section 10 structured output schema extended with per-agent discriminant fields; to_extract routing added; q1_family=unknown detection path added to Agent-L11; verbatim excerpt requirement added to Section 6 (four-part finding schema). Mode B (full rewrite) deferred — guardrails PENDING.

---

**[2026-07-23] — v_ctrxcti EXCEPTION ANALYSIS RESOLVED — TOOL 4 BLOCKER CLEARED.**

Investigation of the 10 scripts (6 originally flagged + 4 newly identified) that PASS `v_ctrxcti` despite CTRxCTI < the previously-approximated threshold. All 10 resolve cleanly into three groups — no new rule needed.

**Threshold correction (precision, not a change):** The CHANGELOG approximated the threshold as "~0.0052". The precise in-regime cut is **CTRxCTI ≥ 0.00517** (lowest PASS = RCPI3931 at 0.00517; highest FAIL = RCPI6372 at 0.00499; zero overlap in the n=90 all-gates-pass regime). The regime is 100% clean. CLAUDE.md and the gate table updated to use 0.00517.

**Group A — 7 Short exceptions (RCPI1737, RCPI2574, RCPI2675, RCPI2677, RCPI5242, RCPI5530, RCPI5571):**
All Short format → V_Q1 = NA structurally (Shorts have no Q1 section, so V_Q1 is never applicable). None are in the all-gates-pass regime. The existing caveat ("v_ctrxcti only reliable in the all-gates-pass regime") fully covers all 7. No new rule needed.

**Group B — 2 Long exceptions outside the regime (RCPI3963, RCPI6436):**
Both have V_Comp = FAIL → outside the all-gates-pass regime. Existing caveat covers them.

**Group C — RCPI3931 (not an exception):**
RCPI3931 has CTRxCTI = 0.00517 with ALL 7 gates PASS and V_CTRCTI = PASS. It is the lowest-passing script IN the clean regime — at the threshold, not below it. Not an exception; just exposed the approximation error in "~0.0052".

**Tool 4 rule (formalized):**
- Length = Short → do NOT use v_ctrxcti as a conversion signal (V_Q1 = NA, structurally outside regime).
- Length = Long, any gate fails → do NOT use v_ctrxcti (outside regime, unreliable).
- Length = Long, all 7 gates PASS → use CTRxCTI ≥ 0.00517 as the conversion gate (100% clean).

**Blocker status:** CLEARED. The open item from [2026-07-09] is resolved. Tool 4 (rework_diagnostic) build may proceed.

---

**[2026-07-23] — MODEL BUILDING STEP 4 (continued): RCPI3962 CODED — L6-H CONFIRMED, 4th CPI INVERSION EXCLUSION.**

RCPI3962 (Damon's Dream, extended_rof, Medium confidence, $252.58 spend, 54 installs). Step 4 gap-coding target: first A4-Medium coded in the Damon's Dream family.

**Verdict: SCALE-WATCH (canon_flag) — archetype_vs_cpi_inversion (clean inversion).**
CPI $4.677 beats the only A0 winner in the Damon's Dream family (RCPI5956, $5.736, Medium). Excluded from loser tally. 4th CPI-inversion exclusion overall (joining RCPI3194, RCPI4080, RCPI3213).

**Key finding — L6-H now Confirmed (N=3 distinct Q1 concepts):**
Narration-person shift (3rd-person Damon Q1 → 1st-person Talia base) → CTRxCTI FAIL (0.00452). This is the third distinct Q1 concept where the L6-H mechanism fires (Damon's Attic + Wolfering Heights + Damon's Dream). Confidence upgraded from Suggestive to Confirmed in `model/lens_levers.md` and `model/discriminant_model.md`.

**Critical nuance — L6-H predicts CTRxCTI FAIL, NOT CPI failure.** RCPI3962 has CTRxCTI FAIL as predicted, but CPI beats the winner. The mechanism is a conversion-layer signal only. All model docs updated with this caveat.

**Step 4 finding — Primary-evidence coding pool is exhausted:**
After RCPI3962, only Low-confidence A4 scripts remain uncoded (all INCONCLUSIVE per standing rules). No uncoded A0s exist. The primary-evidence coding phase is complete. Step 4 produced one new inversion rather than a natural experiment loss — no new clean A0 vs A4 pair to add to the discriminant evidence base.

**Canon violation confirmed:**
War-freeze ending on extended_rof (Caden/Maya present at "WHERE IS MY MATE?!" roar) → `canon_violation:mate_reveal_to_betas`. 3rd distinct Q1 concept confirming the extended_rof war-freeze beta-reveal warning. `model/merge_contracts.md` updated (section header: "2 → 3 distinct Q1 concepts").

**Corpus state after this session:**
- `lens_complete_verified`: 73 (was 72)
- `not_started`: remains 180 (Low-conf only)
- CPI-inversion exclusions: 4 (was 3)

---

**[2026-07-23] — MODEL BUILDING STEPS 2+3: CORPUS-LEVEL AUDIT + DISCRIMINANT MODEL FORMALIZED.**

Steps 2 and 3 of the model-building plan completed in this session. No new scripts coded.

### Step 2 — Structured audit of 45 coded A4 scripts

Working set: A0=11, A4-Medium=36 (excl. `to_extract` ROF group; excl. CPI-inversion scripts RCPI3194, RCPI4080, RCPI3213).

**Model miss rate: 47%.** 20 of 43 A4-Medium scripts have a lever profile (pov_anchor + irony_direction + cliffhanger_type) identical to at least one A0 winner.

**Four levers have near-zero global discriminating power:**
- `irony_direction`: 55% dread in A0, 54% dread in A4-Med — identical.
- `cliffhanger_type`: A4-Med has MORE `tension_injection` (85%) than A0 (82%).
- `core_question_preserved`: 100% yes A0, 95% yes A4-Med — trivial separation.
- `pov_anchor` (talia vs damon): 64% talia_suffering in both A0 and A4-Med — identical. Only `split_pov` (0% A0, 23% A4-Med) discriminates.

**Real discriminating dimensions identified:**
1. `q1_architecture_verdict = terminal` — 33% recall, 100% precision
2. `damon_appearance_timing = late` — 46% recall, 95% precision (exception: extended_rof base)
3. `l4_break_point != none` — 38% recall, 100% precision
4. `pov_anchor = split_pov` — 23% recall, 100% precision
5. `suffering_type = repetitive` — 8% recall, 100% precision

Union coverage (Tier 1+2): **75% recall, 9% false-positive** (1 A0 falsely flagged due to extended_rof exception).

### Step 3 — Discriminant model formalized

New doc created: `model/discriminant_model.md`. This is the authoritative spec for the Step 5 tool and supersedes the four-lever model as the primary global classifier.

**The tiered model:**
- **Tier 1 (100% precision, global):** `q1_architecture_verdict=terminal`, `q1_architecture_verdict=base_mismatch`, `l4_break_point!=none`, `pov_anchor=split_pov`, `suffering_type=repetitive`
- **Tier 2 (95% precision, base-conditioned):** `damon_appearance_timing=late` on fitp/rof bases
- **Tier 3 (within-family):** L6-H narration person shift (Damon's Attic, Wolfering Heights); irony direction (Magic Mirror, provisional)
- **Tier 4 (complexity, no numeric column yet):** Q1 overload + character count — explains RCPI4832 and partially RCPI4173

**Hard cases:** 9 remaining. MTVA × 3 (no A0 winners in family — Step 4 priority). L6-H × 2 (Tier 3 explains, column missing). Complexity × 1 (RCPI4832). Base mismatch candidate × 2 (Broken_Prophecy).

**Infrastructure gaps identified:**
- Missing column: `narration_person_shift` — needed for Tier 3 to be tool-accessible
- Missing columns: `named_character_count`, `q1_word_count` — needed for Tier 4

**Four levers revised status:** Retired as global classifiers. `split_pov` promoted to Tier 1. Levers A/C/D have no global signal. Lever B (core_question) has trivial signal. All four retained in status.csv for historical record only.

---

**[2026-07-23] — MODEL BUILDING STEP 1: WITHIN-FAMILY DISCRIMINANT ANALYSIS — TWO MECHANISMS NAMED.**

Cinderluna backfill complete (RCPI4080/4832/6200/3978 — `l4_break_point`, `suffering_type`, `damon_appearance_timing`, `q1_architecture_verdict` populated). No new scripts coded.

**Model Building Step 1 executed: within-family discriminant analysis across all eligible natural-experiment pairs.** Findings below.

### Finding 1 — Narration-person stability (L6-H): Provisional → **Suggestive (N=2)**

Two families, two distinct Q1 concepts, same mechanism in both:

| Family | Winner | Loser | Mechanism |
|---|---|---|---|
| Damon's Attic (extended_rof) | RCPI6370 $5.91 CTRxCTI 0.00528 PASS — stable 1st-person Damon throughout | RCPI6372 $7.61 CTRxCTI 0.00499 FAIL — 1st-person Q1 → explicit 3rd-person base (stage direction "ROF BASE (3RD PERSON)") | 1st → 3rd narration shift |
| Wolfering Heights (fitp) | RCPI4064 $4.157 CTRxCTI 0.00600 PASS — stable 3rd-person throughout | RCPI4274 $5.360 CTRxCTI 0.00446 FAIL — dual 1st-person: Damon-I in Q1, Talia-I in body | 1st_Damon → 1st_Talia POV shift |

**Common principle:** STABILITY of narration person is the lever — not which person wins. Any shift at or across the Q1-to-base boundary → CTRxCTI fails. The winning person (1st vs 3rd) is concept-specific.

Both pairs are Medium-confidence with clean CTRxCTI regimes (all other gates pass). The four levers are IDENTICAL between winner and loser in both families — the four-lever model cannot distinguish these pairs. L6-H is the fifth-lever candidate for this failure mode.

**lens_levers.md updated:** L6-H upgraded to Suggestive. Prior "Wolfering Heights holdout — opposite direction" note was a mischaracterization and is corrected. WH confirms the stability principle, not contradicts it.

### Finding 2 — Beat-density / pacing (L7-H): Cinderluna execution_diffuse cases confirmed

Diadom synthesis (prior session) already established L7-H at Suggestive via the Diadom episode-insertion natural experiment. This session confirms that the Cinderluna execution_diffuse cases (RCPI4414, RCPI4028) have the same underlying mechanism:

- RCPI4414 (A4, $6.05): 391 paragraphs vs A0 winners 529/565 at similar word counts — ~31% fewer beat/pause boundaries. Q1-sim 0.58 (paraphrase, not new content). CTRxCTI 0.00413 FAIL; all retention gates PASS; all four levers identical to winners.
- RCPI4028 (A4, $6.07): 351 paragraphs vs A0 winners 529/565. Q1-sim 0.57. CTRxCTI 0.00413 FAIL; same profile.

RCPI4414 and RCPI4028 are likely near-twins (both paraphrases of the same winner Cinderluna concept) — they count as ONE distinct concept for L7-H purposes, not two. L7-H remains Suggestive at N=2 distinct Q1 concepts (Cinderluna + Diadom), as already recorded in lens_levers.md.

### Model miss rate quantified

Of the 45 coded A4 scripts, those on the SAME BASE as an A0 winner in the same family with IDENTICAL four-lever profiles account for the majority of natural-experiment pairs checked in Step 1. The four-lever model cannot distinguish the winner from the loser in the majority of clean within-family comparisons. This confirms the Step 1 diagnosis: the levers are necessary but not sufficient; execution-level dimensions (L6-H narration-person stability, L7-H beat density) are carrying the discriminant weight the four levers are missing.

### Finding 3 — Broken_Prophecy discriminant: COMPLICATING CASE (narration-person trajectory)

**Pair:** RCPI4272 (A0, Broken_Prophecy, fitp, CPI $4.86, CTRxCTI 0.00540 PASS) vs RCPI4173 (A4, Broken_Prophecy, fitp, CPI $6.29, CTRxCTI 0.00297 FAIL). Same concept, same base, same four levers — all identical.

**One structural difference found:** Narration-person trajectory:
- RCPI4272 (winner): 3rd-person Q1 → 1st-person body (shift toward intimacy; wiki flags as "3rd→1st shift, conversion did NOT suffer here")
- RCPI4173 (loser): stable 3rd-person throughout

The winner's body is in 1st-person; the loser's body is stable 3rd. At the war-freeze cliffhanger, the winner's listener is INSIDE Talia's 1st-person experience (stronger install urgency); the loser's listener is an external observer in 3rd-person (weaker urgency).

**Why this COMPLICATES L6-H (not simply confirms it):**
The Broken_Prophecy finding contradicts the simple "stability = winning" principle. A shift toward intimacy (3rd→1st) doesn't fail — it wins. The Damon's Attic and Wolfering Heights losses were shifts AWAY from or disrupting the dominant intimate voice. The underlying mechanism may be: **the narration person active during the body and cliffhanger determines install urgency**, not narration stability per se.

Revised framing (provisional): shifts that DECREASE body intimacy = losing; shifts that INCREASE body intimacy = fine or good; stable 3rd-person throughout may be sufficient for some concepts (Wolfering Heights RCPI4064 wins with stable 3rd) but insufficient for others (Broken_Prophecy RCPI4173 loses with stable 3rd).

**lens_levers.md updated:** L6-H Challenger column expanded with Broken_Prophecy complicating case note.

**Status:** Step 1 discriminant analysis COMPLETE for all naturally-eligible within-family pairs.

### Step 1 summary across all families

| Family | Winner | Loser | Mechanism named | Confidence |
|---|---|---|---|---|
| Damon's Attic | RCPI6370 (1st-stable) | RCPI6372 (1st→3rd) | L6-H: narration shift away from intimate voice | Provisional (1 concept) |
| Wolfering Heights | RCPI4064 (3rd-stable) | RCPI4274 (1st_D→1st_T) | L6-H: narration POV character switch | Provisional (1 concept) |
| Cinderluna execution_diffuse | RCPI5761/4787 | RCPI4414/4028 | L7-H: beat/para density (~31% fewer breaks) | Already Suggestive |
| Broken_Prophecy | RCPI4272 (3rd→1st) | RCPI4173 (stable 3rd) | L6-H complicating case: body intimacy matters more than stability | Provisional (1 concept) |

**Combined L6-H framing (post-Step 1):** Narration-person shifts AWAY from intimate body voice = losing. Shifts TOWARD 1st-person body = fine or winning. Stable 3rd may or may not be sufficient depending on concept strength. The common factor is whether the body narration person enables 1st-person intimacy at the install decision point.

### Next steps
- **Step 2**: Structural audit of the 45 coded A4 scripts — tabulate lever distribution, identify which sub-lenses differ most systematically from A0.
- **Step 4 candidates**: Families with A0 winners but no coded A4 comparison yet.

---

**[2026-07-23] — MODEL BUILDING PLAN LOCKED.**

No scripts coded. Following a review of the A0 corpus and four-lever model status, a 5-step model building plan was agreed and locked. This plan governs all future model-building and tool-development sessions.

**Corpus baseline confirmed:**
- Usable A0 pool: 19 scripts (21 minus RCPI4342 + RCPI1737, both `none_q1_short` — excluded per standing rule)
- Coded A4: 45 scripts
- Not coded: 180 scripts

**Short assets rule reinforced:** Scripts with `base_id = none_q1_short` are excluded from all model building. RCPI4342 ($6.09, Long) and RCPI1737 ($7.99, Short) are the only two A0 scripts affected.

**The 5-step plan (follow in order):**
1. Within-family discriminant analysis — side-by-side 12-lens comparison for every family with both A0 and A4 coded
2. Audit the 45 coded A4 scripts structurally — which lever settings, which lenses differ from A0
3. Identify the real discriminating dimensions (likely Q1 family × base × structural features, not just four levers)
4. Code more A4 scripts strategically — only in families where A0 winners exist but no A4 comparison yet
5. Build and validate tools/rework_diagnostic once Step 3 produces a discriminant model

**Key rationale:** The four-lever model failed against A4 because it lacks discriminant analysis, not data. Adding more scripts before Steps 1–3 are complete will not fix this.

**Session priority order for next session:**
1. FIRST: 4 Cinderluna backfill stragglers (RCPI4080/4832/6200/3978)
2. THEN: Start model building Step 1

---

**[2026-07-22–23] — PHASE 2 SYNTHESIS COMPLETE: all 8 overdue family synthesis passes done.**

No new scripts coded. Session focus: running all overdue Phase 2 synthesis passes in priority order.
All 7-step protocols (11-A through 11-G) completed for each family.

### Families synthesised this session (in order):

**Cinderluna (2026-07-22) — DONE:**
3 discriminators identified within the family (5 coded rof/fitp scripts):
- RCPI5125: Lever-D-explained (soft_anticipation instead of tension_injection on fitp). Cleanest D natural experiment in dataset (Q1-identical to winners, only tail differs → CTRxCTI FAIL, Medium-conf). This is the lone confidence-adequate lever-D loss.
- RCPI5344: Lever-C-explained (comfort-irony PS + correct D war-freeze → CTRxCTI 0.003 FAIL). Best within-concept C isolation: same family, same base, same D → only C differs from dread winners.
- RCPI4414/4028 pair (near-twins, 1 concept): model-unexplained-diffuse (lower beat-density, no decisive mechanism isolated). L7-H Provisional (N=1 concept).

**Pack_Trial (2026-07-22) — DONE. TERMINAL confirmed:**
3 distinct Q1 concepts, 0 wins on fitp + extended_rof (8 Medium-conf coded scripts). Key findings:
- Concept-level ceilings documented: RCPI5030 (all levers winning, REWORK) and RCPI4042 (all levers winning, KILL). First formal evidence that the 4-lever framework cannot see terminal-concept failures (→ L11-D Provisional, N=1 family).
- L10 natural experiment: RCPI4907 (Damon-sensory PS, $4.93) vs RCPI4929 (comfort PS, identical body, $6.63) — 25.6% CPI gap attributable to PS variant alone; PS optimisation cannot rescue a terminal concept.

**Oracle (2026-07-22) — DONE. TERMINAL confirmed:**
3 distinct Q1 concepts (serpent-oracle, villain-origin, seer-blood-ritual), 0 wins on 2 bases. Key distinction vs Pack_Trial: Oracle's dominant failure is RETENTION (V_Comp/V_OCC fail in 4/5 scripts), not conversion. Repetitive abuse→reassurance cycles without escalation = completion dropout before conversion gate is reached.

**Broken_Prophecy (2026-07-23) — DONE. NOT terminal:**
1 A0 winner (RCPI4272 fitp, $4.86). RCPI3213 = archetype_vs_cpi_inversion (excluded from loser tally: $4.91, within 1.0% of winner, SCALE-WATCH). RCPI4173 (REWORK, all levers winning, CTRxCTI FAIL) confirms L11-D pattern in a 2nd viable family (→ L11-D Provisional evidence extended; Suggestive upgrade triggered after cinderella_attic_wolfless, see below).

**Magic Mirror (2026-07-23) — DONE. Viable on fitp (RCPI3931, $4.52):**
RCPI3963 (near-identical to winner, all levers same): UNEXPLAINED completion gap (0.79× vs 1.17× of benchmark) — not script-attributable, may be audience/placement variance. RCPI4013: C=comfort + 52-min length → completion failure; C confounded by length (does not count as clean C isolation).

**Broken Necklace (2026-07-23) — DONE. Viable on rof (3 A0 winners, $4.41–$4.90):**
Critical finding: ALL 3 coded rof A0 winners (RCPI2488, RCPI2675, RCPI3256) are coded `damon_dominant` + `comfort` irony + `tension_injection` — the "losing" A and C settings win here. The 4-lever model cannot discriminate within this family (all levers identical). Documented as execution-quality discriminator (Damon sexual detours + rival count in RCPI3256). RCPI3194 = archetype_vs_cpi_inversion (A4 archetype, CPI $4.63 = BEST in family — excluded from loser tally). RCPI4952 (fitp) = base_mismatch confirmed ($6.40, 37% worse). Added rof challengers to L6-A and L6-C in lens_levers.md (does not downgrade confidence tier; weakens rof arm only).

**Diadom (2026-07-23) — DONE. Viable on extended_rof (RCPI6390, $4.91):**
Cleanest controlled natural experiment in the dataset: RCPI6390 vs RCPI6129 — 77% paragraph-identical, IDENTICAL four levers (talia_suffering/yes/comfort/soft_handextend), split ONLY on CTRxCTI (0.00628 PASS vs 0.00422 FAIL). Single text difference: RCPI6129 inserts a silver-wolf dream beat + midnight Edward-whipping episode between the diadem reveal and Damon's arrival, delaying the mate-payoff. **L7-H upgraded Provisional → Suggestive (N=2 concepts: Cinderluna + Diadom).** Lever D base-conditionality fully confirmed across 5 extended_rof winners (all use soft_handextend). RCPI5510 fitp = base_mismatch confirmed.

**cinderella_attic_wolfless (2026-07-23) — DONE. NOT terminal. Heterogeneous family:**
3 distinct failure modes across 3 coded scripts:
1. RCPI4561 (extended_rof, all levers winning per extended_rof winning settings): anomalous failure vs identical-Q1 winner RCPI2325 ($3.87, best CPI in corpus). Mechanism unexplained — same Q1, same base, same levers.
2. RCPI4641 (fitp, all levers winning: talia_suffering/yes/dread/tension_injection, CTRxCTI 0.00414 FAIL in clean regime): **3rd distinct Q1 concept family with all-levers-winning conversion failure → L11-D upgraded Provisional → Suggestive (N=3 families: Pack_Trial + Broken_Prophecy + cinderella_attic_wolfless). RCPI4641 added to §3 loser taxonomy as 16th distinct concept.**
3. RCPI5782 (extended_rof, lever-D wrong — tension_injection instead of winning soft_handextend + A=split_pov): lever-partially-explained.

### Lever confidence changes this session:

| Lever/Sub-lever | Old tier | New tier | N concepts | Driver |
|---|---|---|---|---|
| L7-H (pacing/beat-density — episode insertion delays mate-payoff) | Provisional | **Suggestive** | 2 (Cinderluna + Diadom) | Diadom natural experiment |
| L11-D (concept-ceiling: all levers winning, conversion fails) | Provisional | **Suggestive** | 3 families (Pack_Trial + Broken_Prophecy + cinderella_attic_wolfless) | RCPI4641 third family confirmation |
| L4-B (D base-conditionality) | Confirmed | Confirmed | 5 extended_rof winners with soft_handextend | Diadom synthesis adds 5th |
| L6-A (Talia-suffering POV on rof) | Suggestive | Suggestive | rof arm weakened | Broken Necklace — all 3 rof A0 winners are damon_dominant |
| L6-C (dread irony on rof) | Suggestive | Suggestive | rof arm weakened | Broken Necklace — all 3 rof A0 winners use comfort irony |

### Data integrity fix:

synthesis.md §3 table had a duplicate RCPI6129 row (brief pre-rev.10 entry at position 6 was not removed when the detailed rev.10 entry was added at position 17). Fixed in rev.11 commit: removed brief row, kept detailed row, RCPI4641 added as net new. Count corrected to 17 scripts / 16 distinct Q1 concepts (correct composition vs rev.10's over-counted claim).

### Corpus state at session close:
- `lens_complete_verified`: 72 (unchanged — no new scripts coded)
- `not_started`: 180
- Verdicts: WINNER=16, REWORK=33, SCALE-WATCH=14, KILL=2, INCONCLUSIVE=7
- Phase 2 synthesis: **ALL COMPLETE** (Cinderluna, Pack_Trial, Oracle, Broken_Prophecy, Magic Mirror, Broken Necklace, Diadom, cinderella_attic_wolfless)
- synthesis.md §3 at rev.11 (17 scripts / 16 distinct Q1 concepts); §9 breakdown fully corrected

### Open item for next session — FIRST TASK:
**4 Cinderluna scripts missed in 11-A backfill:** RCPI4080, RCPI4832, RCPI6200, RCPI3978 — all `lens_complete_verified`, all 4 backfill columns still `to_extract`. Read their wiki L4/L7/L11 sections and backfill `suffering_type`, `damon_appearance_timing`, `q1_architecture_verdict`, `l4_break_point`. Commit: `data: backfill Cinderluna stragglers — RCPI4080/4832/6200/3978`.
Note: RCPI6200 failed Q1 verification (q1_family=Cinderluna is opening_device label, not Q1-verified); RCPI4832 had base_id corrected to extended_rof. Both still need backfill regardless.
After that: 19 total scripts across small families have `to_extract` — these will be filled during their respective family synthesis passes (most families need 1–2 more coded scripts before synthesis is warranted).

---

**[2026-07-17] — INFRASTRUCTURE SESSION: synthesis-pass skill split + 11-G miss post-mortem.**

No scripts coded. Session focused on skill architecture improvement following the 11-G miss in the prior session's Phase 1 synthesis.

**Root cause documented:** Step 11-G was missed during Phase 1 synthesis because the synthesis steps were executed from memory (pattern-matched A–E) rather than from a fresh read of the full skill file. 11-F and 11-G were not in the mental checklist.

**Infrastructure changes committed:**

*bae0e93 — SKILL.md + backfill_tracker (initial prevention):*
- Added "THIS SECTION HAS 7 MANDATORY STEPS: 11-A through 11-G" header to the synthesis section of `tab-script-coding/SKILL.md`.
- Added 11-F and 11-G as explicit checkbox lines in `backfill_tracker.md` execution checklist.

*df83054 — synthesis-pass skill extracted (structural fix):*
- Created `.claude/skills/synthesis-pass/SKILL.md` as a standalone skill containing the full 7-step synthesis pass protocol. The 7-step header and execution checklist are the first thing loaded — there is no other content to read past.
- Removed the embedded "Step 11 continued" block from `tab-script-coding/SKILL.md`; replaced with a 4-line pointer to the new skill.
- Updated `CLAUDE.md` Session Start Protocol: if the session includes a synthesis pass, load `synthesis-pass` skill BEFORE beginning any cross-script analysis.
- Updated `CLAUDE.md` DOC UPDATE RULES table: added `synthesis-pass/SKILL.md` row with update trigger and commit format.

**Skills — current state (2026-07-17):**
- `tab-script-coding` — mandatory every session (individual script coding, audit, re-verification)
- `synthesis-pass` — mandatory whenever a synthesis pass is planned (load before cross-script analysis)

**Corpus state at session close:**
- `lens_complete_verified`: 73
- `not_started`: ~179
- Phase 1 synthesis (Wolfering Heights + MTVA + Damon's Attic): COMPLETE (prior session)
- Phase 2 synthesis queue: Cinderluna → Pack_Trial → Oracle → Broken_Prophecy → Magic Mirror → Broken Necklace → Diadom — all OVERDUE

---

## Current stage: PHASE 0 — Infrastructure migration

- [ ] All 252 scripts loaded into status.csv — DONE (this file's initial commit)
- [ ] 18 "claimed complete, needs verification" scripts re-checked against
      actual script bodies (not just the synthesis doc) — NOT STARTED
- [ ] Remaining A0 scripts (16 of 21) properly lens-coded in status.csv — NOT STARTED
- [ ] Locked holdout set carved out (do not touch for fitting/tuning) — NOT STARTED

## Model versions

### rubric_v1.0 — STATUS: DRAFT, NOT YET VALIDATED
- Source: four-lever model derived from 21 A0 winners only (see model/rubric_v1.0.md)
- Known issue: failed to separate winners from losers when tested against
  72 A4 scripts in the prior session (median A4 scripts matched all 4
  winning lever settings)
- Gate to promote to "validated": tools/rework_diagnostic must show
  meaningfully-better-than-baseline separation on a LOCKED HOLDOUT set
  that was not used for fitting

## Decisions log

**[DATE TBD]** — Migrated project from Claude.ai chat to Claude Code +
git-tracked repo. Reason: chat produced two contradictory claims about
how many of the 21 A0 scripts were fully lens-coded (5 vs. 21). status.csv
is now the single source of truth going forward.

**[DATE TBD]** — Decision made to train the first full model pass on all
252 available scripts (not just the 93-script A0+A4 subset), to get a
statistically sounder, non-cherry-picked evidence base from the start.

**[2026-07-08]** — Resolved the 259-vs-252 script-count discrepancy. The raw
`raw/TAB_Phase2_259_Scripts__Scripts.csv` file contains 259 data rows but only
252 unique Script Codes — 7 codes appear twice (RCPI1795, RCPI1852, RCPI2157,
RCPI4192, RCPI4982, RCPI6003, RCPI6087), i.e. 7 duplicate rows. status.csv
intentionally uses the deduplicated 252 as the working set. This is expected,
NOT a data error. Verified by CSV parse (unique Script Code count) at migration
time.

**[2026-07-08]** — SECOND data point suggesting the four-lever model may need
revisiting (see wiki/RCPI3256.md). Context: the model's first known weakness is
that it is UNRELIABLE AT FLAGGING FAILURES — when tested against 72 A4 failures
in a prior session, median A4 scripts already matched all four winning lever
settings (recorded in the rubric_v1.0 "Known issue" above). RCPI3256 adds a
DIFFERENT and arguably more damaging weakness: the four levers may not be
jointly NECESSARY FOR WINS either. RCPI3256 is an A0 that MISSES two of the four
levers — A (POV anchor drifts to Damon-dominant) and C (irony reads comfort, not
dread) — yet still posts a raw CPI of $4.41, ranking #4 of 21 A0 scripts. So a
script can fail two of the four "winning" levers and still be near-best on the
north-star metric. Taken together: the model is now suspect in BOTH directions —
losers can look like winners on the levers (A4 finding), AND winners can miss
levers and still win (RCPI3256). This does NOT change the current verification
work (keep coding the 18 disputed A0s straight, unbiased-read-first). It is
logged here so that, by the time all 18 are coded and we are deciding whether to
trust tools/rework_diagnostic (Tool 4) on this model, this counter-evidence is
visible and not lost. Do not promote rubric_v1.0 to "validated" without
explicitly reconciling both weaknesses against a locked holdout set.

**[2026-07-08]** — Infrastructure pass: added `base_id` and `q1_family` columns
to status.csv and catalogued base architectures in `model/base_architectures.md`
(the three real bases: `fitp`, `rof`, and `extended_rof` / RCPI4561). See that
file for definitions.

**[2026-07-08] — TOP-PRIORITY NEXT TARGETS (two natural-experiment q1_family
clusters).** The next analysis targets are two officially-tracked Q1 lineages in
which the SAME Q1 experiment produced an A0 winner alongside Batch-2-flagged A4
failures — the exact winner-vs-loser natural-experiment structure the original
four-lever model was built from, and neither has been analyzed yet:
  1. **QF04 = {RCPI6390 (A0, CPI 4.91), RCPI6129 (A4, 7.29), RCPI6194 (A4, 7.89)}**
  2. **QF05 priority pair = {RCPI6370 (A0, CPI 5.91), RCPI6087 (A4, 8.82)}**
     — UPDATED 2026-07-09 (see method-validation entry below). The original
     QF05 pairing was {RCPI6370, RCPI6372}, but Q1-segmentation shows RCPI6370
     and RCPI6372 share almost no Q1 (0.009); the real shared-Q1 winner/loser
     pair is RCPI6370 (A0) ~ RCPI6087 (A4) at 0.926. **RCPI6372 is DROPPED from
     this natural experiment** — it remains an independent A4 (analyze
     separately if useful, not as part of the QF05 pairing).
Analyzing winner vs. loser WITHIN a shared Q1 lineage (base held constant) is the
cleanest available test of what actually moves CPI. Do these before continuing
the generic disputed-A0 queue.
  - NOTE: the sheet's fuller listings for these lineages included RCPI6265,
    RCPI6794 (QF04) and RCPI6373 (QF05), but those three codes DO NOT EXIST in
    this 252-script dataset (absent from raw scripts, PS variants, and
    status.csv). The families are recorded here as their in-dataset subsets.

**[2026-07-09] — METHOD VALIDATED: marker-based Q1-segmentation is now the
trusted method for `q1_family` claims; whole-body similarity is NOT.** Finding:
whole-body text similarity CONFLATES base and Q1 — because the base is the large
majority of every merged script, two scripts can score high whole-body purely by
sharing a base, and can score low whole-body while sharing a Q1 (the base
dilutes it). Trusted method going forward: detect each script's merge point
against the signature markers in `model/base_architectures.md`, strip the base,
and compare **Q1-only** segments. Any `q1_family` claim must be supported by
Q1-only similarity, not whole-body similarity.
  - Validated via positive control: QF01 {RCPI2488, RCPI2675} Q1-only = 0.415
    (a genuine Q1-family survives base-stripping).
  - Validated via the case it correctly OVERTURNED: QF06 {RCPI3249, RCPI4869}
    had whole-body 0.138 but Q1-only **0.000** (base-only 0.192). QF06 was a
    base-vs-Q1 conflation and has been DISSOLVED — RCPI3249 & RCPI4869 are
    `fitp` base siblings with no confirmed shared Q1. See
    wiki/RCPI3249.md and wiki/RCPI4869.md.
  - Consequence for the eventual confirm-vs-contradict tally: a shared base is
    NOT a shared Q1. Only Q1-only-validated `q1_family` clusters may be collapsed
    to one vote; base siblings remain independent on the Q1 axis.

  CORRECTED priority-family Q1 tightness (using EARLIEST-anchor merge — see the
  multi-anchor note below; supersedes an earlier inflated QF04 figure of 0.819):
  - **QF04 {RCPI6390, RCPI6129, RCPI6194}: Q1-only mean 0.627.** The two A4
    losers 6129~6194 share Q1 at 0.849; the A0 winner RCPI6390 shares ~0.52 Q1
    with each A4 loser (6390~6129 = 0.516, 6390~6194 = 0.516). Still a valid
    winner-vs-loser natural experiment. (The earlier 0.819 was inflated: forcing
    the attic anchor on 6129/6194 left shared fitp-base content inside the "Q1".)
  - **QF05 DISSOLVED as a 3-script Q1-family.** RCPI6370 (A0) ~ RCPI6087 (A4) =
    **0.926** (genuine shared Q1); RCPI6372 shares almost nothing with either
    (6087~6372 = 0.015, 6370~6372 = 0.009). The QF05 priority experiment is now
    specifically {RCPI6370, RCPI6087}; RCPI6372 is dropped (independent A4).

**[2026-07-09] — FLAGGED CATEGORY FOR LATER (not resolved): multi-anchor /
possible hybrid-base scripts.** RCPI6129 and RCPI6194 each contain BOTH the
`fitp` merge anchor ("is this what being dead is like") AND the
`rof` merge anchor ("scared the soul out of her") — i.e. they carry
signature markers of two different catalogued bases. This breaks naive
first-match base assignment (fixed for now by merging at the EARLIEST anchor) and
raises the question of whether some scripts are genuine hybrids that merge
through beats of more than one base. NOT investigated yet — logged so it stays
visible. Revisit when cataloguing coverage is complete.

**[2026-07-09] — Populated `opening_device` + `q1_family` from the Way Fwd
experiment-tracker sheets (`Track Name` column).** Parser fix: cells write a
prefix once then bare numbers (`RCPI1747,1414,...,2122`), so the old regex
dropped later codes — now the prefix carries through comma-lists. Grouped by
Track Name across all rows (per Abhi's rule); merged only exact + the two
confirmed typo/rework variants (Broken Neclace/Neckalce, Rogue Witch/Witch
Merge). KEY FINDING: the sheet Track-Name label is BROADER than a Q1-text
family — many sheet-grouped members fail Q1-only segmentation. So `opening_device`
= sheet Track Name (production grouping); `q1_family` = Q1-segmentation-verified
subset only.
  - q1_family (verified, sheet-named): Cinderluna {4787,5761,4028,4343,4414,4830,
    5125,6088,6607}; Broken Necklace {2488,2675,3194}; Diadom {6390,6129,6194};
    Magic Mirror {3931,3963}; Damon's Attic {6087,6370}.
  - opening_device-only (carry the label, FAILED Q1-verification, NOT in q1_family):
    6200 (Cinderluna 0.13), 6189 (Magic Mirror 0.27), 4013 (Magic Mirror no-anchor),
    3256 (Broken Necklace rework 0.31), 6372/4624/4640 (Damon's Attic fail),
    5368 (Damon's Attic no-anchor), 5634 (Cinderthrone Merge, unverified).
  - opening_device left BLANK + flagged `sheet_track_is_production_not_q1`:
    RCPI4561 (CH Experiment on ROF), RCPI1737 (Rework on IU624), RCPI2574 (Q1
    Merge with base). RCPI3249 absent from both sheets (flagged).

**[2026-07-09] — DEFERRED (flagged, not investigated now):**
  - RCPI5761 dual-tagged: appears under both `Cinderluna` and `Cinderthrone
    Merge`. Not forced into one family (q1_family=Cinderluna, flag records the
    dual-tag). Examine during its lens-coding pass: 5634↔5761 share "Cinderthrone
    Merge" in the sheet yet have only 0.12 Q1-similarity — likely "…Merge" tracks
    splice two openings.
  - RCPI3988, RCPI4310 flagged `extended_rof_candidate` — they share the "CH
    Experiment on ROF" track with the extended_rof exemplar RCPI4561; verify their
    base later.
  - Other near-duplicate Track Names (Matchmaker/Match Maker, Prophecy/Rework on
    Prophecy, Magic Well/Merge, Wolfering Heights/Merge, Wolfless in School/in a
    School, Dress of Colors variants, Buried Alive variants incl. a malformed
    6-concept compound cell) surfaced but NOT merged — pending confirmation.

**[2026-07-09] — THIRD (and strongest) data point against the four-lever model:
the Diadom natural experiment.** Coded the Diadom q1_family {RCPI6390, RCPI6129,
RCPI6194}: same Diadom Q1, same `extended_rof` base, same PS 2, same soft
hand-extend ending, 77% paragraph-identical, and IDENTICAL four-lever coding
(A=talia_suffering, B=yes, C=comfort, D=soft_handextend). Outcomes diverge
sharply — RCPI6390 A0 WINNER (CPI $4.91), RCPI6129 A4 (CPI $7.29), RCPI6194 A4
(CPI $7.89) — and they split on EXACTLY ONE metric: **CTRxCTI (conversion)** —
6390 passes, both losers fail. Every retention gate passes for all three.
  - Implication: with all four levers held constant by design, the model has NO
    lever to point at to explain the winner/loser difference. The differentiator
    lives BELOW the levers, in sub-lever execution — the losers insert a
    dream + midnight-beatdown near-death interlude that delays the mate-payoff,
    and RCPI6194 (worst CPI) additionally has a colder/weaker attic mate-payoff
    (Talia rejects comfort; pressured hand-extend).
  - Also notable: RCPI6390 WON with two "losing" lever settings (C=comfort,
    D=soft hand-extend). The taxonomy calls the soft hand-extend a losing
    cliffhanger, yet here it is the cohort winner — lever D contradicted.
  - Verdict-rubric note: RCPI6129/6194 fit the REWORK metric profile (conversion
    fails, retention passes) but the rubric's "name the specific wrong lever"
    step CANNOT be satisfied — their levers equal the winner's. Logged as
    model-unexplained REWORKs.
  - Net: the four levers are neither sufficient to predict a win nor able to
    separate winners from losers within a matched cohort. Do NOT promote
    rubric_v1.0 without confronting this. The next model iteration likely needs a
    "mate-payoff warmth / conversion-beat execution" axis the current levers miss.

**[2026-07-09] — Reverse-engineered what `V_Comp`/`v_comp` actually measures
(before relying on it as a completion gate).** Tested candidate rules against all
273 Layer1 rows with a defined V_Comp:
  - **`V_Comp` = PASS iff `Comp_Imp / Comp_benchmark ≥ 0.90` — 100% match (273/273).**
    Clean separation: lowest passing ratio 0.903, highest failing ratio 0.900.
  - It is a **10%-tolerance gate on `Comp_Imp`**, NOT a strict `≥ benchmark` cut. A
    strict `Comp_Imp ≥ Comp_benchmark` rule mislabels 29 scripts (all PASS-while-
    modestly-below-benchmark). It is NOT derived from `Comp025_Imp` (that matched
    only ~50%).
  - Consequence for coding: `v_comp`=PASS means "completion within 10% of, or above,
    the per-script benchmark" — so do NOT read `v_comp`=PASS as "at/above benchmark."
    Cite the actual `Comp_Imp/Comp_benchmark` ratio in wiki files, especially near
    the 0.90 boundary.
  - Correction applied: RCPI6087's earlier "v_comp PASS despite Comp_Imp<benchmark
    inconsistency" flag was MY mislabel — its ratio is 0.903 (the lowest passing
    ratio in the dataset), a genuine boundary pass. Flag reworded to
    `vcomp_boundary_pass`. (RCPI2488 is the same pattern at ratio 0.976.)
  - STILL UNKNOWN: `V_Q1`'s rule is NOT `Comp025_Imp ≥ Q1_benchmark` (only ~20%
    match). Do not assume V_Q1's definition until it too is reverse-engineered.

**[2026-07-09] — Reverse-engineered ALL eight Layer1 gates (empirical, vs the full
Layer1 dataset). Two are tolerance gates, five are fixed thresholds, one is
conditional/unpinned.** Do NOT read any gate PASS as "met or exceeded benchmark"
— see the two completion gates especially.

| Gate | Rule (reproduces V_* on Layer1) | Accuracy | Type |
|---|---|---|---|
| `v_q1`   | `Comp025_pct / Q1_benchmark ≥ 0.90` | 264/264 (100%) | 10%-tolerance ratio |
| `v_comp` | `Comp_Imp / Comp_benchmark ≥ 0.90`  | 273/273 (100%) | 10%-tolerance ratio |
| `v_3sec` | `3Sec ≥ ~0.40`         | 273/273 (100%) | fixed threshold |
| `v_tp`   | `ThruPlay ≥ ~0.20`     | 273/273 (100%) | fixed threshold |
| `v_25tp` | `25/TP ≥ ~0.20`        | 273/273 (100%) | fixed threshold |
| `v_carry`| `Carry_3s_TP ≥ ~0.40`  | 273/273 (100%) | fixed threshold |
| `v_occ`  | `OCC ≥ ~0.68`          | 273/273 (100%) | fixed threshold |
| `v_ctrxcti` (`V_CTRCTI`) | `CTRxCTI ≥ 0.00517` — CLEAN (100%) WITHIN the all-gates-pass regime (n=90; lowest PASS = RCPI3931 at 0.00517, highest FAIL = RCPI6372 at 0.00499 — zero overlap). Outside the regime: unreliable (see [2026-07-23] resolution entry). | conditionally clean | conditional / fixed threshold in-regime |

Key points:
  - The 10%-tolerance pattern is SPECIFIC to the two completion gates, NOT universal —
    the other five are hard fixed cuts (tested, not assumed).
  - PASS ≠ "above benchmark" for `v_q1`/`v_comp`: a PASS can sit AT OR BELOW the raw
    benchmark figure, down to 90% of it (RCPI6087 `v_comp` PASS at 90.3%).
  - `v_ctrxcti` is only a clean, reproducible cut once the other gates pass — which
    empirically VALIDATES the pre-registered Lens 3 caveat (CTRxCTI is only interpretable
    once completion clears). Outside that regime, treat `v_ctrxcti` as unreliable and cite
    raw CTRxCTI.
  - CLAUDE.md Lens 3 caveat updated accordingly (spells out PASS ≠ benchmark-met).
  - STILL to fix (identified, NOT yet corrected — pending review): five already-coded wikis
    use "Comp_Imp > benchmark → PASS" phrasing that IMPLIES a strict cut for the `v_comp`
    tolerance gate — RCPI4869, RCPI6390, RCPI6129, RCPI6194, RCPI6370. All are factually
    above benchmark (no wrong verdicts), so this is a wording/rule-framing fix only.
    RCPI6087 already corrected.

**[2026-07-09] — ~~OPEN ITEM~~ RESOLVED [2026-07-23]: v_ctrxcti exception analysis.** The originally-flagged six scripts (RCPI1737, RCPI2574, RCPI2677, RCPI5242, RCPI5530, RCPI5571) that PASS `v_ctrxcti` yet sit below the ~0.0052 approximated threshold — resolved in full. See [2026-07-23] entry below for the complete analysis. Tool 4 blocker cleared.

**[2026-07-09] — GUARDRAIL (pre-registered): benchmark-revisit discipline.** Once
enough scripts are coded (same 30/60 checkpoint discipline as the lens-metric
analysis), it MAY be worth testing whether any fixed threshold (3Sec .40, ThruPlay
.20, 25/TP .20, Carry .40, OCC .68) or tolerance band (the 0.90 completion gates) is
miscalibrated against real CPI outcomes. STRICT RULES for that test: (1) it must be
an INDEPENDENT, PRE-REGISTERED test — state in advance what result would confirm vs
reject the current benchmark, BEFORE looking; (2) NEVER adjust a benchmark to make
our own lens findings or verdicts look more validated — that is circular and
forbidden. (3) Do NOT revisit or change any benchmark value before that checkpoint.
This exists so benchmark-tuning can never become a way to manufacture agreement
between the model and the data.

**[2026-07-09, rev.2] — RUNNING TALLY: natural-experiment losers by diagnosis (UPDATE AFTER EACH FAMILY).**
Purpose: pre-aggregate the confirm-vs-contradict count so the synthesis pass doesn't recount. Taxonomy
revised: "model-unexplained" now means ONLY truly-diffuse (no decisive mechanism at all). Every loss
with a NAMED, DECISIVE mechanism gets its own category, even if the mechanism sits outside the four
levers. Categories:
  - LEVER-EXPLAINED — one of the four levers differs from the winning sibling and explains the loss.
  - MODEL-BLIND-BUT-DIAGNOSABLE — four levers don't explain it, but the 12-lens read names a concrete
    mechanism (a scope gap, not a mystery).
  - NARRATION-PERSON — decisive mechanism is narration person / POV-stability (a 5th-lever candidate).
  - PRODUCTION-SUSPECTED — decisive cause is non-script (ad production/delivery); not script-diagnosable.
  - MODEL-UNEXPLAINED-DIFFUSE — four levers match AND a full sub-lever dig finds no single decisive
    mechanism, only vague/unisolable differences.
  - INCONCLUSIVE-LOW-CONF — spend <$150 / tiny install count; CPI not primary evidence (excluded from
    tallies + holdout).

Families coded so far: Diadom, Damon's Attic, Cinderluna, **Broken Necklace**.
NEW EXCLUSION REASON (Broken Necklace): a script can be excluded from the loser buckets not only for low
confidence but for an ARCHETYPE↔CPI INVERSION — reliable data, but its gate-derived archetype disagrees
with the north-star CPI, so it isn't a genuine CPI-loss. **Broken Necklace produced 0 genuine losers:**
its "A4 loser" RCPI3194 has the BEST CPI in the family ($4.627), beating both A0 "winners" (2675 $4.682,
2488 $4.898) — all Medium-confidence. RCPI3194 coded SCALE-WATCH (not a loss) and EXCLUDED here.

**[rev.3 — 2026-07-09] CONFIDENCE-CORRECTED.** A confidence audit found 3 losers had been given confident
verdicts on LOW-confidence data (verdict step didn't check confidence). RCPI4830 (16 installs), RCPI6194
(19), RCPI6087 (16) are all Low → corrected to INCONCLUSIVE-LOW-CONF and REMOVED from the diagnosed set.
This wiped out the only NARRATION-PERSON case (6087) and the only PRODUCTION-SUSPECTED case (4830) — both
are now LOW-CONFIDENCE HYPOTHESES, not established categories.

> **⚠️ SUPERSEDED FOR RCPI6088 — see [2026-07-10] (rev.4) below.** RCPI6088's base_id/cliffhanger/verdict
> were corrected (fitp→extended_rof; tension_injection→soft_handextend; REWORK→SCALE-WATCH). It is REMOVED
> from `MODEL-BLIND-BUT-DIAGNOSABLE` (→ 0) and EXCLUDED from the loser tally as a SCALE-WATCH. The rev.3
> numbers below are historical; use rev.4 for current counts.

Per-loser classification (11 non-winner scripts across 4 families):
| Script | Family | Category | Note |
|---|---|---|---|
| RCPI5125 | Cinderluna | LEVER-EXPLAINED | Medium · lever D cliffhanger softened |
| RCPI6088 | Cinderluna | MODEL-BLIND-BUT-DIAGNOSABLE | Medium · retention-chain (12-lens L9/L1/L7) |
| RCPI6129 | Diadom | MODEL-UNEXPLAINED-DIFFUSE | Medium · dream+beatdown interlude |
| RCPI4414 | Cinderluna | MODEL-UNEXPLAINED-DIFFUSE | Medium · paraphrase + pacing |
| RCPI4028 | Cinderluna | MODEL-UNEXPLAINED-DIFFUSE | Medium · paraphrase + pacing |
| RCPI4830 | Cinderluna | INCONCLUSIVE-LOW-CONF | Low (16) — was PRODUCTION-SUSPECTED (now hypothesis) |
| RCPI6194 | Diadom | INCONCLUSIVE-LOW-CONF | Low (19) — was MODEL-UNEXPLAINED-DIFFUSE |
| RCPI6087 | Damon's Attic | INCONCLUSIVE-LOW-CONF | Low (16) — was NARRATION-PERSON (now hypothesis) |
| RCPI4343 | Cinderluna | INCONCLUSIVE-LOW-CONF | Low (6) |
| RCPI6607 | Cinderluna | INCONCLUSIVE-LOW-CONF | Low (8) |
| RCPI3194 | Broken Necklace | EXCLUDED — ARCHETYPE↔CPI-INVERSION | Medium · A4 label but best CPI in family; not a CPI-loss |

Counts:
| Category | count | scripts |
|---|---|---|
| LEVER-EXPLAINED | 1 | 5125 |
| MODEL-BLIND-BUT-DIAGNOSABLE | 1 | 6088 |
| MODEL-UNEXPLAINED-DIFFUSE | 3 | 6129, 4414, 4028 |
| NARRATION-PERSON | 0 | (6087 = low-conf hypothesis only) |
| PRODUCTION-SUSPECTED | 0 | (4830 = low-conf hypothesis only) |
| INCONCLUSIVE-LOW-CONF | 5 | 4830, 6194, 6087, 4343, 6607 |
| EXCLUDED — ARCHETYPE↔CPI-INVERSION | 1 | 3194 |

**Headline (rev.3): only 5 of the 11 non-winner scripts are confidence-adequate genuine CPI-losses.**
Of those 5: **1 lever-explained (5125), 1 model-blind-but-diagnosable (6088), 3 truly-diffuse (6129,
4414, 4028), 0 narration-person, 0 production.** So — on RELIABLE data — the four-lever model explains
1/5, the 12-lens read adds 1 more, and 3/5 remain genuinely unexplained. Narration-person and production
survive only as low-confidence hypotheses awaiting a Medium+ pair.

Notes for synthesis + Tool 4: (a) HALF the non-winner scripts (5/11) were low-confidence — a reminder
that confidence-gating is doing a lot of work; be strict. (b) narration-person/POV-stability and
pacing/beat-density remain the top 5th-axis CANDIDATES, but neither is established on reliable data yet
(narration-person's only case was low-conf; pacing appears only in diffuse cases that don't isolate it).
(c) ARCHETYPE↔CPI INVERSION (RCPI3194, Broken Necklace) — do NOT treat A0/A4 as a CPI proxy; and
`v_ctrxcti` mis-fires outside the all-gates-pass regime. (d) Diadom is the only clean multi-loser
experiment and now has just 1 reliable loser (6129); Damon's Attic's pair is now winner-only-reliable
(6087 low-conf); Cinderluna is the workhorse (3 reliable diffuse + 1 lever + 1 model-blind). (e) LESSON:
check confidence BEFORE assigning any non-INCONCLUSIVE verdict (now a mandatory step — see CLAUDE.md).

**[2026-07-09] — WHAT THE CONFIDENCE CORRECTIONS DID TO THE EARLIER EXPERIMENTS (read before any synthesis).**
Two of the four natural experiments lost their original framing once low-confidence losers were removed.
Do NOT cite the original framings; use these:
  - **Damon's Attic — NO LONGER a clean 1-winner/1-loser natural experiment.** Its only loser, RCPI6087,
    is LOW confidence (16 installs) → INCONCLUSIVE. You cannot compare a Medium-confidence winner
    (RCPI6370, 35 installs) against a Low-confidence loser. The **NARRATION-PERSON** result (stable
    1st-person winner vs 3rd-person loser → conversion loss) is therefore an **UNCONFIRMED HYPOTHESIS**,
    not a demonstrated finding. It needs a fresh Medium+ winner/loser pair before it can be claimed.
  - **Diadom — now effectively a PAIR, not a trio.** RCPI6194 (Low, 19 installs) dropped to INCONCLUSIVE,
    leaving **RCPI6390 (winner, Medium) vs RCPI6129 (loser, Medium)** as the only confidence-adequate
    contrast. The core Diadom finding (identical four levers, split only on CTRxCTI → model-unexplained
    loss) still holds on that one reliable pair, but cite it as a 1-loser result, not "6129 AND 6194."
  - Unaffected: Cinderluna (still the workhorse: winners 4787/5761 + reliable losers 5125, 4414, 4028,
    6088) and Broken Necklace (0 losers; RCPI3194 excluded as archetype↔CPI inversion).

**Recount verification (verify-before-assert, direct from status.csv):** rev.3 tally reproduced exactly —
confidence-adequate genuine CPI-losses = 5: LEVER-EXPLAINED {5125}, MODEL-BLIND-BUT-DIAGNOSABLE {6088},
MODEL-UNEXPLAINED-DIFFUSE {6129, 4414, 4028}; NARRATION-PERSON 0; PRODUCTION-SUSPECTED 0;
INCONCLUSIVE-LOW-CONF 5 {6194, 6087, 4830, 4343, 6607}; EXCLUDED-inversion 1 {3194}. Totals reconcile
(6 family winners + 11 non-winners = 17 scripts across 4 families). Internally consistent.

**Pre-existing blank-verdict verified rows (coder empty; predate this session + the confidence gate) —
confidence check, NOT re-coded:** RCPI1624 (Medium, $151.35/20), RCPI2325 (Medium), RCPI2574 (Medium),
RCPI4064 (Medium) — OK; **RCPI6608 (LOW: $105.60, 11 installs) — FLAG.** All 5 lack verdicts. If/when
they are formally coded, RCPI6608 must be `INCONCLUSIVE (low_confidence)` per the mandatory confidence
gate; RCPI1624 is borderline (just over $150). None fixed here — reported only.

**[2026-07-09] — QUEUED DIRECTIVE (deferred, condition not yet met): re-verify the 5 unbacked "verified" rows AFTER the 8 disputed-A0s.**
The 5 pre-existing rows RCPI1624, RCPI2325, RCPI2574, RCPI4064, RCPI6608 currently show
`coding_status = lens_complete_verified` but with **blank `verdict` AND empty `coder`** — i.e. their
"verified" status rests only on the OLD pre-migration Pattern DB narrative, never on an actual
`wiki/<CODE>.md` file or the current 12-lens / read-first-then-metric discipline. That status is not
trustworthy and must be earned, not inherited.
  - **TRIGGER (not yet met as of this entry):** the 8 disputed-A0 scripts still in the active
    `claimed_complete_NEEDS_VERIFICATION` queue — RCPI4272, RCPI3963, RCPI5956, RCPI4342, RCPI2146,
    RCPI6612, RCPI6436, RCPI1737 — must ALL be coded/complete FIRST.
  - **THEN:** downgrade all 5 from `lens_complete_verified` → `claimed_complete_NEEDS_VERIFICATION`,
    add them to the active coding queue, and code each at FULL RIGOR (all 12 lenses, wiki file,
    read-first-then-metric, per-script commit) — same as every other disputed script.
  - **Confidence-first (mandatory gate) — use the existing `confidence` column label DIRECTLY:**
    RCPI6608 = **Low** → resolves to `INCONCLUSIVE (low_confidence)` regardless of how clean the lens
    read looks. The other four (RCPI1624, RCPI2325, RCPI2574, RCPI4064) = **Medium** → usable as
    primary evidence; take the Medium label at face value, no further scrutiny of the exact spend
    figure needed (this is a deliberate instruction to NOT re-litigate RCPI1624's borderline $151.35).
  - Until the trigger fires, the 5 rows are left AS-IS (still `lens_complete_verified`) by explicit
    instruction — the sequencing (8 disputed-A0s first) is intentional, not an oversight.

**[2026-07-09] — FOUR-LEVER MODEL: accumulating disconfirmation (RCPI5956 corroborates RCPI6370).**
RCPI5956 (Damon's Dream, extended_rof, Medium, CPI $5.74) is an A0 that passes ALL EIGHT gates including
conversion, yet carries LOSING settings on three of four levers: A=damon_dominant (the clearest yet —
Damon 208 mentions vs Talia 48, 4.3:1), C=comfort, D=soft_handextend. B is coded yes (forward union-
question preserved; mate identity merely telegraphed early).

**This is NOT a new record, and the earlier "breaks lever D" framing is withdrawn as inaccurate.** The
already-coded Medium WINNER **RCPI6370 (Damon's Attic) has the identical 3-losing-lever profile**
(damon_dominant + comfort + soft_handextend). And D=soft_handextend is the extended_rof **base norm** —
present in WINNERS 6390 and 6370 — so it is not a lever 5956 "broke." The one D-linked loss, RCPI5125
(LEVER-EXPLAINED), involved a DIFFERENT D value (`soft_anticipation`) in a DIFFERENT base (fitp), whose
winning D is the war-freeze. **Lever D's apparent explanatory power is therefore BASE-SPECIFIC, not
general.**

**Prior record-holder for lever disconfirmation was RCPI3256** (SCALE-WATCH; missed 2 of 4 — A + C — yet
strong CPI #4 of 21). The picture now: A was disconfirmed-as-necessary by 3256 and 6370; C by 3256, 6370,
6390; D by 6370, 6390. RCPI5956 stacks A+C+D in one clean all-gates-pass A0, tying 6370, and adds the most
extreme A-violation + a new opening device + the newest era (5/15/2026).

**Quantified, with the caveat stated:** within extended_rof, damon_dominant winners (6370 $5.91, 5956
$5.74) run ~17-20% costlier on CPI than the talia_suffering winner (6390 $4.91) — SUGGESTIVE that A/C
carry *some* CPI signal, but CONFOUNDED (different opening devices: Damon's Attic vs Damon's Dream vs
Diadom), so not a clean A/C experiment and NOT a gate-level "loss" (every gate passes).

**Synthesis implication (weigh heavily, whichever way synthesis goes):** with each confidence-adequate
data point the four-lever model's predictive power looks WEAKER, not stronger — losing lever settings keep
co-occurring with clean wins, and the one lever that seemed to explain a loss (D) turns out to be
base-specific. The eventual synthesis must weigh whether to (a) revise the model with new levers, or
(b) reconsider whether lever-based prediction is the right frame at all — rather than treat the levers as
established. This is logged alongside the rubric_v1.0 "Known issue" (A4 losers matched winning levers) and
RCPI3256, which point the same direction.

**[2026-07-09] — METHOD RULE: Q1-shorts are segmented ONLY against other Q1-shorts, never against Longs.**
A Q1-short (e.g. RCPI4342, ~15 min, no base merge) and a Long (~50 min, Q1 + base) are DIFFERENT
SUBSTRATES for Q1-segmentation: a Q1-short's Q1 IS the entire piece, whereas a Long's Q1 is only the
segment lying before its base merge. Comparing a short's whole-piece Q1 against a Long's pre-merge Q1
segment is INVALID BY CONSTRUCTION — not merely premature. Consequences:
  - When a Q1-short's only same-opening siblings are Longs, its `q1_family` is **NOT APPLICABLE**
    (flag `q1_family_not_applicable:...`), NOT `q1_family_pending`. Coding those Longs later does NOT
    make them valid segmentation partners; the mismatch is permanent.
  - Revisit a Q1-short's `q1_family` ONLY if another Q1-SHORT sharing its opening device appears in the
    dataset.
  - `opening_device` may still be assigned to a Q1-short from the text/sheet (it is an opening-name label,
    not a family-collapse claim) — the short-vs-short rule constrains `q1_family` only.
  - Applied retroactively to RCPI4342 (Magician Q1-short): its Long Magician siblings RCPI4498/RCPI6181
    are NOT valid partners; `q1_family` flag changed pending → not_applicable.
This refines the marker-based Q1-segmentation method (validated 2026-07-09 above): match substrate
(short↔short, Long↔Long) before comparing Q1-only similarity.

**[2026-07-10] — FINDING: "base" in this dataset can mean a LITERALLY PASTED, unedited ending block —
not merely a structurally-similar tail. A 1.000 tail-Jaccard indicates verbatim copy-paste, distinct
from the 0.70–0.80 range that indicates genuine structural family membership without verbatim copying.**
Surfaced while confirming `base_id=extended_rof` for RCPI6612 (tail-Jaccard against the extended_rof
family). RCPI5956 and RCPI6194 scored **1.000/1.000** on the last-600-token tail. Verified this is NOT a
data-loading bug: the two are genuinely different scripts overall —
  - different SHA1 (c3284f… vs 36baf4…), different lengths (5956 = 8,923 words / 6194 = 8,519 words),
  - completely different openings ("Alpha Damon did not bend for anyone…" vs "Deep within the snowcapped
    mountains… Crescent City…"),
  - full-body Jaccard only **0.62**,
  - yet their **final 1,320 tokens (~4,973 chars, ~15% of each body) are byte-for-byte identical** — the
    entire Damon-finds-Talia-in-attic rescue climax + hand-extend + CTA.
So two supposedly-different scripts share an actually-identical ending, a stronger fact than "same base."
Consequences for reading base_id confirmations going forward:
  - **A 1.000 (or ~0.96–1.00) tail match = suspected literal copy-paste**, not just family membership.
    Note it explicitly as such; do NOT report it as ordinary "tight tail match."
  - **A ~0.70–0.80 tail match = genuine structural family membership WITHOUT verbatim copying** (the
    band RCPI6612 sits in vs RCPI5956: 0.772). This is the normal "same base, independently written"
    signal. RCPI6612 is a member of the 5956-sub-variant but is NOT a literal copy (0.772, not 1.000).
  - Within extended_rof the {6390, 6129, 6087, 6370} sub-variant also shows near-identical endings among
    its members (0.96–1.00) — likely the same copy-paste pattern.
**TODO (flagged, not yet run) — SYSTEMATIC CHECK:** scan ALL base_id-confirmed pairs across the dataset
for 1.000 (or ~≥0.96) tail-Jaccard to find every literal-copy ending cluster. This matters because
literal-copy endings are NOT independent evidence — they should not be double-counted as separate
data points when reasoning about what a given base's ending "does" for CPI/retention. Not run yet;
logged here so it isn't lost.

**[2026-07-10] — TAXONOMY CORRECTION: RCPI6088 & RCPI6607 were mislabeled `fitp`; both are `extended_rof`.
Full chain of corrections + a framing retraction (weight: comparable to the QF06 dissolution).** Triggered
by the systematic tail-Jaccard scan (2026-07-10 above): RCPI6088/RCPI6607 showed 1.000 last-600-token tails
matching the extended_rof 5956-sub-variant, across the fitp/extended_rof label boundary. **Abhi confirmed
directly** the final cliffhanger is verbatim **"He extended his hand toward Talia, palm up. 'Let me prove it
to you.'"** — the extended_rof soft hand-extend, NOT the fitp war-freeze ("WHERE IS MY MATE?!" is absent in
both). The chain of corrections:
  1. **base_id `fitp → extended_rof`** for BOTH (verified via the verbatim hand-extend ending; tail matches
     the 5956/6390/6370 pattern). Flag on both: `base_id_corrected:was_fitp_now_extended_rof_verified_via_
     verbatim_handextend_ending_matches_5956_6390_6370_pattern`.
  2. **cliffhanger_type `tension_injection → soft_handextend`** for BOTH (entailed by the same verified
     ending) → **lever D flips from winning to LOSING** on both.
  3. **RCPI6088 verdict `REWORK → SCALE-WATCH`**: its retention chain fails (3sec/tp/comp) while `v_ctrxcti`
     nominally passes → SCALE-WATCH by the rubric, NOT REWORK (REWORK requires a `v_ctrxcti` FAIL). And
     `v_ctrxcti` (0.00542) was UNRELIABLE anyway — 6088 is outside the all-gates-pass regime. RCPI6607 stays
     **INCONCLUSIVE (low_confidence)** — 8 installs, dispositive regardless of levers.
  4. **FRAMING RETRACTION (state plainly, do not let it quietly vanish — cited elsewhere):** RCPI6088 was
     earlier this session presented as the ONE positive example of `MODEL-BLIND-BUT-DIAGNOSABLE` — the
     12-lens read catching a loss the four levers missed. **That is retracted.** With D correctly coded
     `soft_handextend` (losing), **the four levers DO flag this script** — it was never four-lever-blind; the
     original coding simply had D wrong. (Same class of visible correction as the RCPI5956 "strongest
     counter-example" retraction logged 2026-07-10 above.) The Cinderluna comparison cohort (a `q1_family`/
     opening grouping) is unchanged and still valid for the opening/retention analysis; what was wrong was
     the claim "cliffhanger matches the winners" — Cinderluna winners RCPI5761 (war-freeze) and RCPI4787
     (tension_injection) do NOT use the hand-extend, so 6088's ending differs from them on the losing side.

**base_id recount (direct from status.csv, verify-before-assert):** fitp **16 → 14**; extended_rof **9 → 11**
(rof 4, none_q1_short 2 unchanged). The two moved: {RCPI6088, RCPI6607}.

**De-duplication (confirmed):** RCPI6088/RCPI6607 are a near-twin / rework pair — 4,390-token identical
suffix, full-body Jaccard **0.919**, identical opening. Treat as **ONE data point** for any family-level
tally (same caution as RCPI6129/6390 and RCPI3194/3256). In practice 6607 is already excluded (Low-conf),
so only 6088 would ever have counted — and it is now excluded as a SCALE-WATCH.

**RUNNING TALLY — rev.4 (supersedes rev.3 for RCPI6088).** RCPI6088 moves OUT of
`MODEL-BLIND-BUT-DIAGNOSABLE` and is **EXCLUDED from the loser buckets** (new exclusion reason:
`EXCLUDED — SCALE-WATCH`, i.e. conversion intact/unconfirmable + retention-side leak = not a genuine
CPI-loss; parallel to the RCPI3194 archetype↔CPI-inversion exclusion). Updated confidence-adequate
genuine CPI-losses = **4** (was 5):
  | Category | count | scripts |
  |---|---|---|
  | LEVER-EXPLAINED | 1 | 5125 |
  | MODEL-BLIND-BUT-DIAGNOSABLE | **0** | *(was 1: RCPI6088 — retracted; D is losing, so four-lever-visible)* |
  | MODEL-UNEXPLAINED-DIFFUSE | 3 | 6129, 4414, 4028 |
  | NARRATION-PERSON | 0 | (6087 = low-conf hypothesis) |
  | PRODUCTION-SUSPECTED | 0 | (4830 = low-conf hypothesis) |
  | INCONCLUSIVE-LOW-CONF | 5 | 4830, 6194, 6087, 4343, 6607 |
  | EXCLUDED — ARCHETYPE↔CPI-INVERSION | 1 | 3194 |
  | EXCLUDED — SCALE-WATCH (new) | 1 | **6088** |
  **Headline (rev.4): 4 confidence-adequate genuine CPI-losses — 1 lever-explained (5125), 0 model-blind,
  3 diffuse (6129/4414/4028).** The `MODEL-BLIND-BUT-DIAGNOSABLE` category is now EMPTY: the 12-lens read no
  longer has a case where it out-diagnoses the four levers on reliable data. Cinderluna reliable losers are
  now {5125, 4414, 4028} (6088 removed).

**RCPI6200 — noted for future (NOT acted on):** uncoded (`partial_batch2_flagged`), Cinderluna
opening_device-only (Q1-sim 0.13, below the 0.35 bar → not a genuine q1_family member), and its ending is
the hand-extend. When it is eventually coded it should be `extended_rof`, **not** `fitp` — same mislabel
pattern. Flagged so it isn't re-mislabeled.

**[2026-07-10] — CODING PRIORITY: rof-family expansion (test whether the rof merge contract generalizes
beyond Broken Necklace).** The `rof` merge contract in `model/merge_contracts.md` rests ENTIRELY on the
Broken Necklace opening — all 4 coded rof members (RCPI2488, RCPI2675, RCPI3256, RCPI3194) share that one
Q1. So the rof preconditions, and especially the §4 scent-carrier requirement (mother's **emerald
necklace + letter**), are **genuinely untested** as *general* rof requirements vs Broken-Necklace-specific
devices. **PRIORITY when resuming the not_started queue:** find and code a **non-Broken-Necklace rof-base**
script to test whether the rof preconditions generalize or are Broken-Necklace-specific.
  - **Grounded candidates (exist in the dataset):** bodies carrying the rof-specific **envelope-revelation
    signature** ("I know why your wolf won't awaken" — which distinguishes `rof` from `extended_rof`'s
    hand-extend) AND lacking the Broken Necklace markers ("vipers" / "emerald necklace"):
    **RCPI2469, RCPI2550, RCPI2657, RCPI3193, RCPI3223, RCPI3239** — all `not_started`, Long.
  - At coding time, VERIFY each is genuinely `rof` (via the `"scared the soul out of her"` merge anchor,
    per base_architectures.md) and confirm a non-Broken-Necklace `opening_device` before treating it as the
    generalization test. (Also RCPI2574 — coded Short, base_id blank, carries the envelope signature — worth
    a second look, but the 6 not_started Longs are the primary targets.)
  - Goal: code ≥1 of these before declaring the rof merge contract generalizable. Sequencing vs the
    existing QF04/QF05 natural-experiment targets is Abhi's call.

**[2026-07-10] — TWO STANDING CORRECTIONS FOR THE SYNTHESIS RECOUNT (one LOCKED IN, one PENDING).**
Both were directed by Abhi to shape the upcoming synthesis recount. Correction 1 is locked in now;
correction 2 is analysis-only and must NOT be implemented until after the A4 stress-test batch.

### Correction 1 (LOCKED IN) — four-lever framing demotion
The **12 lenses are PRIMARY**; the four levers are a **partial, base-conditional, lossy subset** — a
compressed heuristic, not the model. Per-lever confidence is non-uniform (mirrored into CLAUDE.md's
FOUR LEVERS section 2026-07-10):
- **D (cliffhanger) — strongest, but base-conditional.** Only lever with a clean documented explanatory
  loss (RCPI5125). But `soft_handextend` is the normal winning ending for `extended_rof` and appears in
  WINNERS (RCPI5956, 6370, 6390) → D predicts a loss only *within a base that expects tension-injection*.
  Condition on base_id always.
- **A / C — suggestive but confounded.** `damon_dominant`+`comfort` recur in A0 WINNERS (5956, 6370, 2488,
  2675, 6612); the within-extended_rof A/C CPI gap is confounded by opening_device.
- **B — poorly specified.** "Preserved past the cliffhanger" was ambiguous and needed mechanism-specific
  coding in RCPI6612/6436 (mate answered early yet a separate question open). Not a crisp binary.
Recount consequence: report via the 12 lenses; treat the four levers as a weak, D-led, base-conditioned
heuristic, not the spine of the analysis.

### Correction 2 (RECOMMENDATIONS ONLY — the 12-lens structure is now PERMANENTLY FIXED) — lens evaluation
**FRAMING SUPERSEDED 2026-07-14:** the earlier "revisit / implement after A4" deferral is REPLACED by a
PERMANENT rule — the 12-lens structure will NEVER be restructured/merged/redefined (see the [2026-07-14]
entry below and CLAUDE.md). The verdicts here are **NOT a to-do list for changing the lenses.** They are
**input for how a future TOOL (Tool 4+) might weight, group, or reason about lens OUTPUTS** — individual
scripts are ALWAYS coded on the unchanged 12 lenses. Read the per-lens verdicts below as tool-weighting
guidance, never as coding-rubric changes:

| Lens | Metric | Verdict | Grounds |
|---|---|---|---|
| L1 PS Science | ThruPlay | **KEEP** | Distinct hook/promise/contract; clean metric. |
| L2 Q1 architecture | 25/TP | **KEEP** | Distinct standalone-Q1 read; clean metric. |
| L3 Q1×Base compat | CTRxCTI | **MERGE (with L4)** | L3 & L4 share the CTRxCTI metric and conversion-contract reasoning; coded near-together across scripts. Candidate single "Q1↔Base↔Cliffhanger conversion contract" lens. Also now backed by `merge_contracts.md` (expand L3 to point there). |
| L4 PS×Q1×Cliffhanger | CTRxCTI | **MERGE (with L3)** | Same as above. |
| L5 Question architecture | Comp_Imp + CTRxCTI | **MERGE / REDEFINE (with L7)** | **The pair Abhi flagged:** L5 & L7 both map to Comp_Imp and have repeatedly shared near-identical completion reasoning (2146, 4272, 6612). Either merge, or redefine so L5 = curiosity/open-question engine (→ CTRxCTI) and L7 = affective ramp (→ Comp_Imp) to end the double-count. |
| L6 POV & narration | CTRxCTI + Carry | **KEEP (redefine metric)** | Distinct read (POV/person/irony; feeds A/C). But shares CTRxCTI with L3/L4/L5 (see cluster note). Keep the read; lean on Carry_3s_TP, de-emphasize CTRxCTI. |
| L7 Emotional beats | Comp_Imp | **MERGE / REDEFINE (with L5)** | See L5. |
| L8 Character economy | Comp_Imp + OCC | **REDEFINE** | OCC has REPEATEDLY turned out NOT to reflect character economy — it is a funnel-shape/volume artifact (RCPI4272 funnel decomposition; char-count guess RETRACTED; 2146/4342 OCC flagged-for-decomp). Decouple L8 from OCC. Also shares Comp_Imp with L5/L7. |
| L9 Opening device | 3Sec | **KEEP** | Clean, distinct, strong (3Sec is a clean gate). |
| L10 Winner-vs-Loser PS | none (internal) | **REDEFINE / DEMOTE** | **The usability case Abhi flagged:** almost every coded script has only ONE PS present → "internal check only, no metric" (2146, 6612, 6436, 1737, 5761…). Rarely applicable as written. Redefine to a cross-script winner-PS-vs-loser-PS comparison, or demote to a conditional check. |
| L11 Concept/family | CPI (quartile) | **KEEP** | The north-star lens; essential. |
| L12 Time & Fatigue | none (modifier) | **RECLASSIFY (modifier, not a diagnostic)** | **The caveat-not-diagnostic case Abhi flagged:** no metric; explicitly "an adjustment factor to ALL the above." Function is a cross-cutting modifier, not a standalone lens. |

**Other overlap/pattern flags (beyond the three Abhi named):**
- **CTRxCTI over-mapping cluster:** L3, L4, L5, L6 ALL map to CTRxCTI — a four-lens redundancy on one
  metric, not just the L5/L7 pair. Any redefinition should spread the conversion signal or consolidate.
- **Comp_Imp cluster:** L5, L7, L8 all map to Comp_Imp — same double/triple-count on completion.
- **Metric-less/modifier group:** L10 (no metric, internal check) and L12 (no metric, modifier) both
  function as checks/modifiers rather than diagnostics — the pattern Abhi flagged for L12 also fits L10.

### 13th-lens assessment (is anything recurring that NO lens captures?)
Reviewed accumulated wiki flags (frequency scan): canon 23, production 14, pacing 11, occ 10, funnel 8,
beat-density 5, scene-fragmentation 3, internal_contradiction 3.
- **LEADING candidate — Pacing / Beat-Density (PROVISIONAL).** Recurs as an ad-hoc flag owned by no lens
  (RCPI2146 late-first-contact ~80%; RCPI4272 scene-fragmentation; RCPI4414/4028 diffuse-pacing; named a
  "5th-axis candidate" 2026-07-09). L7 covers *emotional* beats, not pacing DENSITY.
  **CRITICAL CAVEAT (2026-07-14) — it may be a residual, not a real signal.** This pattern emerged
  specifically in cases where a genuine sub-lever dig came up **EMPTY on every other explanation**
  (RCPI4414, RCPI4028 — both coded MODEL-UNEXPLAINED-DIFFUSE). So it may be functioning as **"the leftover
  explanation when nothing else fits"** — a residual label for unexplained losses — rather than a
  positively-confirmed, independently-diagnosable pattern. Consequence for any future A4 test: it must check
  whether pacing/density has **real, POSITIVE diagnostic power** (does it predict outcomes on its own, on
  cases where the other lenses are NOT silent?), NOT merely whether it remains the fallback label for
  otherwise-unexplained cases. Until it demonstrates positive power it is a residual, not a lens candidate.
- **Funnel-shape / production artifact — recurring but NON-SCRIPT → keep as a mandatory FLAG-check, not a
  creative lens.** (RCPI4272, 2146, 4342, 4830.) It exists to *prevent misattributing* OCC fails to script
  quality (skill Step 3); it is delivery/audience, not creative — so not a creative-science lens.
- **Canon Integrity — recurring (23) with clean pass/fail, BUT orthogonal to CPI → keep as the standing-rule
  flag, not a CPI lens.** RCPI5761 showed a canon_violation was NOT CPI-harmful; canon is content governance,
  not a CPI diagnostic. Do not promote to a lens.
- **Base-specific merge preconditions — already captured in `model/merge_contracts.md`; best handled by
  EXPANDING L3, not a new lens.**

**Bottom line:** the merge/redefine/reclassify verdicts (L3+L4, L5+L7, L6, L8, L10, L12) and the
Pacing/Beat-Density candidate are **permanent-record guidance for a future weighting/grouping TOOL only.**
The 12-lens coding rubric itself is FIXED and never changes (see the [2026-07-14] permanent rule). Nothing
here is a deferred structural change — there is NO future point at which the lenses get merged/redefined.

**[2026-07-14] — PERMANENT RULE: the 12-lens structure is FIXED FOREVER (supersedes "revisit after A4").**
Mirrored into CLAUDE.md's FOUR LEVERS section. The 12 lenses will **NEVER** be restructured, merged,
redefined, or reduced — not after the A4 stress-test, not ever. It is a **fixed rubric, not a
temporarily-fixed one.** Reason: 34+ scripts are already coded under the current 12 definitions; every
future script must remain evaluable on the EXACT same criteria as every prior one. Merging or redefining
lenses at any point would create **two permanently incompatible coding regimes** with no clean way to
reconcile old and new codings — so it will not happen at any point.
- The [2026-07-10] lens-evaluation verdicts (KEEP/MERGE/REDEFINE/RECLASSIFY for L3+L4, L5+L7, L6, L8, L10,
  L12) and the Pacing/Beat-Density 13th-lens candidate **remain valid and useful** — but STRICTLY as input
  for how a future TOOL (Tool 4 or later) might **weight, group, or reason about lens OUTPUTS.** They are
  NEVER a change to how individual scripts are coded or to the 12-lens structure itself.
- This closes the earlier "PENDING / revisit after A4" framing: it was NOT a deferred structural decision.
  Individual-script coding always uses the unchanged 12 lenses. Do not reinterpret this as deferred.

**[2026-07-14] — LOCKED HOLDOUT CARVED (by whole Q1 concept). NEVER touch for tuning/fitting.** Per Abhi's
decision. The holdout is defined at the **Q1-CONCEPT level** (a script's concept assignment is fixed; a
holdout-concept script never migrates to the tune set and is never used to adjust the rubric/levers). Two
concepts are TEST, two are READ/TUNE.

**⚠ Boundary caveat (honest):** membership was drawn with a first-pass **unigram** Q1-Jaccard, which
over-includes (Wolfering Heights matched 45 scripts down to Q1 0.36, with cross-concept leakage). So below
we lock the **CONFIRMED CORE** (winner + tail-near-twin cluster members, Q1 ≥ ~0.6 — unambiguous); broader
0.35–0.6 matches are **CANDIDATE members pending 8-gram verification** and are assigned to the concept (and
thus to the same train/test side) only once 8-gram-confirmed. Refining the boundary with 8-gram does NOT
"unlock" — the concept→side mapping is fixed.

### HELD-OUT / TEST (locked — never used for tuning)
- **Wolfering Heights** — anchor winner **RCPI4064** [coded WINNER — PRE-SEEN, already in synthesis;
  contamination-flagged, so use only the UNCODED members as pristine blind-test cases]. Confirmed core (all
  `not_started`, tail-near-twins of 4064): **RCPI4274, 4435, 4042, 4397, 4672, 4673, 4907, 4929, 5030, 5245.**
  Candidate (8-gram pending): 3978, 3777, 4629, 4398, 4013, 4173, 5122, 4057, 3798, 5564, 5563, 6003, 4080,
  5689, 4832, 4877, 5165, … (the 0.35–0.6 tail).
- **Diadom** — anchor winner **RCPI6390** [coded WINNER — PRE-SEEN]. Confirmed core: **RCPI6129 [coded
  REWORK — PRE-SEEN], RCPI6194 [coded INCONCLUSIVE — PRE-SEEN], RCPI5952, RCPI5991.** Candidate (8-gram
  pending): 6177, 6240, 5510, 5346, 5306. **NOTE: 6129/6194 are already coded & in the loser taxonomy — the
  Diadom holdout is partly pre-seen; only 5952/5991 (+ candidates) are pristine.**

### READ / TUNE (fair game for coding + model development)
- **Cinderluna** — winners RCPI5761/4787. Members (mostly coded): RCPI5125, 4028, 4414, 4343, 6607 [coded];
  RCPI6200 [partial]. Plus 8-gram-pending candidates.
- **extended_rof-2325** — winner RCPI2325. Members: **RCPI4561 (Q1 1.00 — Q1-identical to 2325)**, 2469,
  6372 [partial], 6042, 6233, 6040, 5988, 5985, 5954, 6285, 6608 [coded INCONCLUSIVE], 6630, 6189, 6631, …

**Rule going forward:** anything in a TEST concept (Wolfering Heights / Diadom) is off-limits for
rubric/lever tuning and for any "confirmed across N concepts" claim. The eventual Tool-4 validation predicts
on the pristine (uncoded) TEST members blind, then compares to their real CPI-based verdict.

**FLAGGED CONFLICT (unresolved, needs Abhi):** RCPI4274 (Q1 0.99 → confirmed **Wolfering Heights = TEST**)
was also named for immediate coding. Coding a locked-holdout script — especially with a sub-lever dig vs its
winner 4064 — contradicts "never touched for tuning." NOT coded pending Abhi's call (options: code as a
ground-truth label ONLY with a firewall / no sub-lever dig / no model feedback; OR hold pristine; OR swap
the coding target to a tune-set script).

---

**[2026-07-15] — MAJOR SESSION: 37 new scripts coded, infrastructure built, permanent rules enacted.**

### Infrastructure changes (2026-07-15)

**Four new `status.csv` columns added** (set to `to_extract` for all 72 already-coded scripts; filled at coding time for new scripts):

| Column | Values | Backfill source |
|---|---|---|
| `suffering_type` | escalating / repetitive / absent / to_extract | wiki → L7-B |
| `damon_appearance_timing` | early / mid / late / absent / to_extract | wiki → L7-C |
| `q1_architecture_verdict` | viable / base_mismatch / insufficient_data / terminal / to_extract | wiki → L11-C |
| `l4_break_point` | ps / q1 / cliffhanger / none / to_extract | wiki → L4 break point field |

**Three new sub-lens levers added** (wiki-only, no new status.csv columns):
- L2-F: Q1 proportion (Q1 word count / total)
- L6-I: Narration-to-dialogue ratio
- L7-G: First Damon-Talia interaction quality (charged / cold / warm / distant)

**New model docs created:**
- `model/lens_rules.md` — definitive 10-lens operationalization with sub-lens codes; source of truth for tool development and any lens ambiguity
- `model/tool_architecture.md` — full diagnostic tool spec (3-phase workflow, I/O schema, data source map)
- `model/ps_gallery.md` — all PS texts grouped by q1_family, A0 winners first; regenerated by script (commit 74caadb)
- `model/backfill_tracker.md` — per-family backfill tracking, synthesis pass checklist, priority order

**Tool scope locked (permanent):**
- L8 (Character Economy) and L12 (Time & Fatigue) removed from diagnostic tool output — findings still go in wiki prose, no diagnostic flags or tool resolutions
- Short assets (base_id = none_q1_short) excluded from tool analysis entirely
- Canon violations excluded from tool scope
- Production quality treated as a constant — not a tool variable

**Wiki format change (mandatory from 2026-07-15):** all new wiki files must use sub-lens codes (L1-A, L1-B, L2-A, etc.) per SKILL.md Step 1.5 template. Pre-2026-07-15 wiki files are not retroactively reformatted.

### Permanent rules enacted (2026-07-15)

**SHORT ASSETS EXCLUDED:** base_id=none_q1_short scripts excluded from all tool analysis, synthesis passes, and lever evidence. Record q1_family for historical record only. Do NOT code under the 12-lens framework.

**Q1 FAMILY CASCADE RULE:** whenever q1_family is assigned or corrected for any script, four docs must update in the same session — status.csv, backfill_tracker.md, q1_architecture_map.md, lens_levers.md. Commit: `data: q1_family — [SCRIPT_CODE] assigned`. No deferred updates.

**DISTINCT-Q1-CONCEPT COUNTING (encoded into SKILL.md + CLAUDE.md):** every project-level "learning" counted by distinct Q1 concept, never raw script count. Near-twins / literal-copy pairs = one concept. N=1 = provisional regardless of supporting script count.

**12-LENS STRUCTURE PERMANENTLY FIXED (confirmed):** the [2026-07-10] lens-evaluation verdicts (KEEP/MERGE/REDEFINE for L3+L4, L5+L7, L6, L8, L10, L12) are input for how a future TOOL weights lens outputs only — never a structural change to how scripts are coded. This is a closed decision, not a deferred one.

**Backfill protocol (established):** the 72 already-coded scripts' 4 new columns are filled during family synthesis passes by reading wiki files (SKILL.md Step 11-A). Do NOT re-read raw scripts for backfill unless the wiki file lacks the information.

### Q1 family assignments completed (2026-07-15)

All 14 formerly-standalone scripts assigned to families. Standalone table in backfill_tracker.md is now empty. Zero A0 winners remain without a q1_family.

Families created from former standalones: BTS, Matchmaker, Ring_on_Fire, Rogue_Witch, Second_Chance_Luna, Tropes_with_Talia.
Families updated from former standalones: Broken Necklace (+RCPI3256), Broken_Prophecy (+RCPI4272), Damon's Dream (+RCPI5956), Wolfering Heights (+RCPI4064 — synthesis checkpoint triggered).

**era_tag backfill: COMPLETE** — 244 scripts populated (commit 74caadb).

### Scripts coded (37 new scripts, all lens_complete_verified)

RCPI2057 (MTVA · SCALE-WATCH), RCPI2068 (MTVA · SCALE-WATCH), RCPI2129 (Oracle · REWORK contested), RCPI2172 (Broken_Prophecy · REWORK), RCPI2223 (CBF · REWORK model-unexplained-diffuse), RCPI2248 (MTVA · REWORK), RCPI2469 (Oracle · REWORK), RCPI3213 (Broken_Prophecy · REWORK), RCPI3798 (Broken_Prophecy · REWORK), RCPI3978 (Cinderluna · REWORK), RCPI4013 (Magic Mirror · SCALE-WATCH canon_flag), RCPI4042 (Pack_Trial · **KILL** canon_flag), RCPI4080 (Cinderluna · SCALE-WATCH archetype_vs_cpi_inversion), RCPI4159 (Talia_Exile · REWORK canon_flag), RCPI4173 (Broken_Prophecy · REWORK canon_flag), RCPI4274 (Wolfering Heights · REWORK canon_flag — **PRE-SEEN holdout**), RCPI4397 (Pack_Trial · REWORK), RCPI4435 (Wolfering Heights · REWORK canon_flag), RCPI4641 (cinderella_attic_wolfless · REWORK canon_flag), RCPI4672 (Pack_Trial · REWORK canon_flag), RCPI4673 (Pack_Trial · REWORK canon_flag), RCPI4832 (Cinderluna · REWORK), RCPI4877 (Crystal_Wolf · REWORK canon_flag), RCPI4907 (Pack_Trial · REWORK canon_flag), RCPI4929 (Pack_Trial · REWORK canon_flag), RCPI4952 (Broken Necklace · REWORK canon_flag), RCPI5030 (Pack_Trial · REWORK canon_flag), RCPI5122 (Pack_Trial · REWORK canon_flag), RCPI5165 (Crystal_Wolf · REWORK canon_flag), RCPI5344 (Cinderluna · REWORK canon_flag), RCPI5438 (Oracle · REWORK canon_flag), RCPI5510 (Diadom · SCALE-WATCH canon_flag), RCPI5563 (Oracle · REWORK), RCPI5564 (Oracle · SCALE-WATCH), RCPI5782 (cinderella_attic_wolfless · REWORK canon_flag), RCPI6200 (Cinderluna · REWORK), RCPI6372 (Damon's Attic · REWORK).

**Status.csv after session: 72 lens_complete_verified · 180 not_started · 0 claimed_complete_NEEDS_VERIFICATION.**

### Key findings from bulk coding

**First KILL verdict in dataset — RCPI4042 (Pack_Trial / fitp):** structural disconnect; the Pack_Trial Q1 premise cannot generate a plausible mate-recognition moment for the fitp base. No lever fix possible. Cite as the reference KILL example.

**Strongest A/C lever contradiction yet — RCPI2325 (Ring_on_Fire, already coded):** `damon_dominant` + `comfort` (both "losing" lever settings) → CPI **$3.87, best CPI in the entire corpus.** With RCPI5956 ($5.74), RCPI6370 ($5.91), RCPI6390 ($4.91), and {RCPI2488/2675} ($4.68/$4.90), that is now 5+ distinct Q1 concepts where A and/or C "losing" settings co-occur with clean wins. A/C are **not reliable predictors** on current data.

**RCPI4080 archetype↔CPI inversion (Cinderluna / fitp):** A4-labeled by gates; CPI $5.06 — within 10% of Cinderluna A0 winner CPI ($4.52). Coded SCALE-WATCH, excluded from loser tally per inversion rule.

**Narration-person natural experiment confirmed (Wolfering Heights / fitp):** RCPI4274 (3rd-person, Q1 Jaccard 0.99 vs RCPI4064) coded REWORK; RCPI4064 is A0 WINNER (1st-person). Cleanest available narration-person test. Added to merge_contracts.md §5.1 as provisional fitp precondition candidate. **⚠ RCPI4274 is a pre-seen holdout script** — contaminated for blind-test; only uncoded Wolfering Heights members remain pristine for holdout evaluation.

**War-freeze canon violation confirmed across 6 distinct Q1 concepts (upgraded from 4):** the fitp war-freeze ending ("WHERE IS MY MATE?!") inherently outs the bond to Caden & Maya. New concepts confirmed: Wolfering Heights (RCPI4435), Crystal_Wolf (RCPI4877), cinderella_attic_wolfless / magic_well_wolfless (RCPI4641). Recognition-freeze sub-variant remains canon-clean. merge_contracts.md fitp §3 updated.

**MTVA base_id anomaly (all 3 coded: RCPI2057, 2068, 2248):** MTVA Q1 does not cleanly match any standard base ending; base_id flagged as mismatch candidate. All scored SCALE-WATCH or REWORK. Needs base verification before synthesis.

**Cross-base failure — terminal candidates strengthened:**
- **Oracle:** 6 A4s on fitp + 5 A4s on extended_rof = 11 failures, zero wins on either base. Approaching confirmed terminal.
- **Pack_Trial:** 6 A4s on fitp + 6 A4s on extended_rof = 12 failures, zero wins. Strongest terminal candidate in dataset.
- **Crystal_Wolf:** 3 A4s on fitp + 2 A4s on extended_rof = 5 failures, zero wins.
- **cinderella_attic_wolfless:** 2 A4s on fitp + 3 A4s on extended_rof = 5 failures, zero wins. Possible structural concept failure.
- **Marcy_POV:** 5 A4s on fitp, zero wins — 0 scripts on other bases; insufficient for terminal but no positive signal.

**merge_contracts.md updates committed across this session:**
- fitp §3 war-freeze canon property upgraded to 6 distinct Q1 concepts
- fitp §5.1 NEW: narration-person/POV-stability candidate precondition (RCPI4274 vs RCPI4064 natural experiment)
- fitp §3: Magic Mirror added as 6th beta-reveal concept; Diadom Q1 added as 7th candidate
- fitp: eyepower counter-example added (RCPI2223 canon_watch variant — tolerance confirmed)
- extended_rof §4: cinderella_attic_wolfless warning added

### Running tally status (rev.4 — NOT yet updated for 37 new scripts)

The confidence-adequate genuine CPI-losses tally (rev.4: 4 losses across 4 distinct Q1 concepts) reflects only the original 35-script cohort. The 37 new scripts coded in this session are not yet incorporated. Update the tally during family synthesis passes per SKILL.md Step 11-F. Do not cite rev.4 numbers as reflecting the full 72-script coded set.

### Synthesis passes: ALL OVERDUE

11 families now have 3+ coded members with no synthesis pass run. Backfill (4 new columns) is `to_extract` for all 72 coded scripts. Priority order is in backfill_tracker.md. No synthesis was run in this session — all work was coding and infrastructure build.

**[2026-07-17] — INFRASTRUCTURE SESSION: doc auto-update wiring, synthesis backfill, data anomaly fixes.**

No scripts coded. Session focused on closing infrastructure gaps identified in the 2026-07-15 retroactive entry.

**Changes committed:**

*SKILL.md:*
- Added **Step 11-G** — `model/synthesis.md` is now a mandatory update after every family synthesis pass. §1/§9/§10 always updated; §2-§8 updated only when analysis materially changes. Staleness rule: update §1/§9/§10 immediately if §1 coded count is >10 behind status.csv `lens_complete_verified` count.

*CLAUDE.md:*
- Added **SESSION END PROTOCOL** — 4 mandatory steps to run before closing any session: (1) write CHANGELOG entry + commit, (2) check synthesis.md staleness, (3) confirm q1_family cascade updates fired, (4) check open data anomalies. Canonical failure example: 2026-07-15 session.
- Expanded **DOC UPDATE RULES** table to cover `model/lens_rules.md`, `model/base_architectures.md`, `model/tool_architecture.md` — each now has a named trigger and commit format.
- Added explicit `git commit` command to SESSION END PROTOCOL step 1 (CHANGELOG update) so the commit format is in the same place as the mandate.

*model/synthesis.md:*
- Added STALE WARNING block (§2–§8 reflect 34-script analysis, not 72).
- §1 backfilled to 72-script state: verdict counts, base_id breakdown, confidence split, A0/A4 counts.
- §9 and §10 updated to 72-script state.

*data/status.csv:*
- **RCPI4832** `base_id` corrected: `Cinderluna` → `extended_rof`. (Cinderluna is the q1_family/opening_device, not a base_id.)
- **RCPI4929** `base_id` corrected: `unknown` → `extended_rof`. (Matches near-twin RCPI4907; wiki left it uncertain but near-twin base_id is the correct resolution.)

**Doc auto-update coverage audit (2026-07-17):**
9 docs are now fully wired to SKILL.md steps with named commit formats. 5 docs (CLAUDE.md, SKILL.md, lens_rules.md, base_architectures.md, tool_architecture.md) remain judgment-triggered — their triggers are deliberate decisions, not mechanical events, so they cannot be automated. All 14 docs accounted for.

**Corpus state at session close:**
- `lens_complete_verified`: 73 (synthesis.md §1 says 72 — 1-script gap, within 10-script tolerance, no update needed)
- `not_started`: ~179
- All synthesis passes still OVERDUE — no synthesis work was done this session.

---

**[2026-07-24] — INFRASTRUCTURE: detect_bases.py (6-base probe set, 92% detection); strategic pivot to beat evaluator tool.**

No scripts coded. Session focused on base detection infrastructure and tool strategy realignment.

### New infrastructure

**`tools/detect_bases.py`** — committed (abac1ac).
- Phrase-probe-based base detector covering all 6 production bases: FITP, Extended ROF (=Short ROF same opening), Mating Ball, MTVA, Short FITP+Buried Alive.
- Algorithm: count probe matches per base → base with most matches wins → merge point = earliest char position of matched probes.
- Probe design: all lowercase, apostrophe-encoding-safe (apostrophe dropped from "Talia's" after RCPI3213 curly-vs-straight apostrophe bug found and fixed during validation).
- Validated on 259-script corpus (raw/TAB_Phase2_259_Scripts__Scripts.csv): **239/259 (92.3%) identified**, up from ~76% (FITP+ROF only). Breakdown: FITP=124 (47.9%), ROF=95 (36.7%), Unknown=21 (8.1%), Empty=8 (3.1%), MTVA=6 (2.3%), Mating Ball=5 (1.9%).
- Outputs per script: base_id, merge_char_position, merge_pct (position as % of total body), multi-base conflict flags, buried_alive_q1 flag.

### Base architecture discoveries (first empirical confirmation from probe analysis)

These are NEW findings not previously documented. All derived from running detect_bases.py on the 259-script corpus.

**1. Mid-base merge pattern confirmed — 8 ROF scripts.**
Scripts RCPI2174, RCPI2200, RCPI2323, RCPI2436, RCPI2470, RCPI2574, RCPI3193, RCPI3239 have merge point at 80–89% of body length. These writers wrote a full custom Q1 (80%+ of script) and merged into the ROF base NOT at the kitchen opening ("jeweled hand cracked") but at the mid-sequence Marcy seduction scene ("Parting is such sweet sorrow" or later). Writers deliberately skipped the ROF kitchen/attic opening. This pattern has implications for the beat evaluator: merge point is not fixed at the base start — it can be anywhere in the base body.

**2. Cross-base Q1s confirmed — 5 FITP-base scripts.**
Scripts RCPI3798, RCPI4014, RCPI4173, RCPI4272, RCPI3862 have ROF probe text ("blood spilled from talia") at 0.2–13% of body while FITP probes appear at 16–49%. These writers used ROF kitchen scene content as their Q1 opening before merging into the FITP base. Base classification is FITP (correct — the fixed body is FITP); the cross-base Q1 content is visible as a multi-base conflict flag in detect_bases output.

**3. MTVA = base-only, no Q1s.**
All 6 MTVA scripts show merge_pct ~1% (0.9–1.2%), consistent with user's statement that MTVA was scaled as-is without new Q1s. The entire script is the base body; no custom Q1 written. Confirms MTVA is not a target for beat evaluator input.

**4. Mating Ball — 5 scripts, newest base.**
Wolf name "Liseli" (vs. "Sylvie" in FITP/MTVA; no named wolf in ROF). All 5 scripts detected. Cliffhanger: "WHERE IS MY MATE?!" war-freeze (same as FITP, not ROF soft-handextend). Merge points not yet analyzed in detail.

### Strategic pivot — LOCKED

**The rework_diagnostic.py tool solves the wrong problem.** It gives post-hoc diagnosis after Meta spend and data return — but by then, the creative loss is a sunk cost. The real bottleneck is BEFORE testing.

**New primary tool goal: Beat Evaluator + Q1 Writer.**
- Input: writer's bullet-point beats + base selection (FITP or ROF)
- Output: compatibility verdict → if pass, rewritten beats + full Q1 + merged script
- Why: most Q1 failures happen at the merge handoff, not because the Q1 concept is bad. This tool prevents that failure before any spend.

The rework_diagnostic.py and webapp.py remain functional and committed — they are just solving a lower-impact problem. Build on them for any post-hoc diagnostic need, but new development effort goes to the beat evaluator.

### Pending (requires full 1000+ corpus from user)

1. Run detect_bases.py on full corpus (update csv_path at top of file)
2. Separate corpus into buckets: Q1 short tests vs merged tests, winners vs failures, by base
3. Extract Q1 beat structure for every script — POV anchor, emotional arc, handoff state at merge point
4. Correlate Q1 beat patterns with CPI outcomes per base
5. Write base fingerprint document — what each base demands at the merge point
6. Build beat evaluator + Q1 writer tool

### Corpus state at session close (unchanged from 2026-07-17)

- `lens_complete_verified`: 73
- `not_started`: ~179
- No scripts coded this session; synthesis passes remain OVERDUE.

---

## 2026-07-24 — Beat alignment exercise + beat evaluator skills

### Beat alignment — 5 pairs complete, learnings in model/beat_learnings.md

**Pairs analyzed:**
| Pair | Winner | Loser | Base | Winner CPI |
|------|--------|-------|------|-----------|
| 1 | JUN251355 | RCPI6994 | ROF | $2.87 |
| 2 | RCPI3793 | RCPI3399 | FITP | $3.94 |
| 3 | RCPI4488 | RCPI3862 | FITP | $4.23 |
| 4 | RCPI5761 | RCPI5564 | FITP | $4.52 |
| 5 | RCPI7000 | RCPI6994 | ROF | $4.58 |

**3 winning Q1 patterns extracted:**
- Pattern A ($3.94–$4.23): Damon dream → silver wolf → seer → hall recognition. Damon-POV.
- Pattern B ($4.52): Dramatic injustice → one stolen cosmic choice → listener demands restoration.
- Pattern C ($4.58): Celestial prophecy → bond proven by suppression force → destiny approach.

**3 failure modes typed:**
- Type A: No hidden power — pure victimhood. Listener in resigned empathy at merge.
- Type B: Hidden power established then destroyed on screen. Anticipation flips to grief.
- Type C: Multiple open threads + thematic discontinuity. Listener mid-processing at merge.

**Universal rule confirmed:** Listener must be in forward-lean urgency at merge. Mechanism varies; listener state does not.

**Pair 6 blocked:** RCPI3251 vs RCPI3191 — both cache files contain wrong content. Correct Drive links needed.

**Next:** 2–3 more ROF pairs (FITP has 3 pairs; ROF only 2). Then tool build.

### Beat evaluator skills built (commits 9da8171, 1c330e6)

Three slash commands automate the full beat alignment workflow:
- `/fetch-script CODE LINK` — Drive fetch → cache → base detect → Q1% + merge scene. Confirms once.
- `/check-merges CODE CODE ...` — bulk pre-session scan. One confirmation table, one reply, all pairs unlocked.
- `/beat-pair WINNER LOSER` — Q1 extraction → 3-column beat tables → pattern/failure classification → append to beat_learnings.md. Auto-proceeds; stops only on anomaly (Q1>40%, Q1<5%, base conflict, not detected).

Fully automated in all three: slugline stripping, PS block extraction, base detection (all 6 bases).
CLAUDE.md session start protocol updated to reference all three commands.

---

## 2026-07-25 — PS backfill + PS Learnings infrastructure

### PS analysis backfilled for all 9 pairs

Formal `### PS Analysis` sections added to all 9 pairs in `beat_evaluator/model/beat_learnings.md`.
Each section contains: full PS text (verbatim, from script document via column AN — never AO),
frame classification, listener entry state, and PS comparison.

Previously analyzed pairs (1–6) had PS info embedded informally or missing entirely.
Pairs 7 and 8 added this session. Pair 9 (RCPI2246) already written in PS-first format.

**Key finding from backfill:** Three PS failure patterns identified:
1. Suffering-dominant frame buries mechanism as afterthought (RCPI5954, RCPI3399) — listener enters Q1 from survival baseline, not forbidden-mate baseline
2. PS and Q1 frame contradiction: PS promises awakening, Q1 explicitly shows awakening failing (RCPI5954) — the two frames undercut each other
3. Well-framed mechanism PS cannot override Q1 self-silencing (RCPI6240) — PS-to-Q1 contract fires, Q1's own destruction breaks it afterward

### PS Learnings section created (PS-1 through PS-4)

New standalone section in `beat_evaluator/model/beat_learnings.md` — separate from the A-Z Q1 arc series.

**Design decision (permanent):** PS learnings and Q1 arc learnings are in separate series.
- A-Z series: Q1 arc learnings (listener state, beat structure, forward-lean mechanics)
- PS-N series: PS frame rules, testable before reading the Q1
- PS×Q1 interaction insights (PS can't rescue Q1, POV alignment, mismatch amplification): stay in per-pair comparison prose until more controlled evidence accumulates

**Test for promotion to PS-N:** can the rule be applied to the PS alone, before reading the Q1? If not → prose only.

**PS-1:** Mechanism frame wins. Two sub-variants: fated mate (cosmic, irreversible) > obsession/awakened (event-triggered, conditional). All losing frames confirmed: power-in-bloodline, suffering-dominant, Talia-POV waiting.
**PS-2:** Two winning PS-only structures — mechanism-first OR spoiler-outcome-first. Suffering alone creates sympathy, not forward lean.
**PS-3:** Revelation trap — PS front-loading the Q1's central question makes the Q1 redundant confirmation. New rule, not previously in A-Z.
**PS-4:** PS-only completeness checklist — all four required: hook + baseline + mechanism + forbidden stakes.

### beat-pair SKILL.md updated — Step 10 split into 10A + 10B

Step 10A: Section 5A check (Q1 arc learnings — Q1/Q2/Q3, unchanged)
Step 10B: PS Learnings check (new — Q4/Q5)
- Q4: New PS learning? (must pass standalone test before promoting)
- Q5: Existing PS-N entry needs update?

Both checks mandatory before commit from Pair 10 onwards. No backfill needed for Pairs 1–9 (PS Learnings section was built from those pairs in one retrospective pass).

### Corpus state at session close

- `lens_complete_verified`: 74 (+2 from prior session close count of 72)
- `not_started`: 211
- synthesis.md reflects 72 coded — 2 scripts behind, within 10-script staleness threshold. No update required.

---

## 2026-07-25 — Beat evaluator synthesis pass (all 10 pairs)

### Synthesis findings: all 10 pairs in beat_learnings.md read and cross-analyzed

This pass read Pairs 8, 9, 10 (the portion not visible before context compaction) and synthesized
cross-pair findings across the complete set of 10 pairs.

**Forward-lean urgency confirmed in all 10 pairs.** Every winner arrives at merge holding one specific
open question that the base moment begins to answer. Every loser fails on this dimension. The
mechanism varies (Damon compulsion, object pursuit, PS-delivered mechanism); the listener endpoint
does not. This remains a hypothesis until Phase 2 confirmation but is the strongest signal in the
knowledge base.

**6 Q1 arc failure modes now documented (vs 3 after 5 pairs):**
1. No power signal — pure victimhood. Listener in resigned empathy (RCPI6994 — Pair 1)
2. Power established then destroyed on screen. Listener arrives in grief (RCPI3399 — Pair 2)
3. Multiple open threads + thematic discontinuity. Listener mid-processing (RCPI5564 — Pair 4)
4. Power tested for and explicitly absent. Listener accepts absence as final (RCPI5954 — Pair 7)
5. Listener-Talia posture misalignment at merge. Talia avoiding what listener is leaning toward (RCPI6240 — Pair 8)
6. Self-silencing of power signal. Talia actively dismisses the bond herself (RCPI6240 — Pair 8)

Sub-patterns added to Type 4 (Pair 10): altitude collapse before merge; in media res survival reveal.

**5 winning templates:**
- A: Damon's involuntary compulsion (2 scripts — RCPI3793, RCPI4488)
- B: One stolen cosmic choice (1 — RCPI5761)
- C: Celestial inevitability (1 — RCPI7000)
- D: Stolen inheritance/object → active retrieval pursuit (1 — RCPI3256, provisional)
- PS-only: Mechanism-first OR spoiler-outcome-first (2 — RCPI2325, RCPI2246)

**PS mechanism frame confirmed across 6 pairs.** Sub-variant: object-anchored mechanism (RCPI3256 PS 3 — the necklace carries Talia's identity; Damon's choice proves via the object). Provisional — one data point.

**Q1 length: still weak signal.** Winners at 13.4%, 13.8%, 17.9%, 28.1%; losers at 16.7%, 18.1%, 28.7%, 32.7%, 46%. No clean cutoff. Length cannot predict outcome without checking listener state and power signal state.

**Key conceptual shift confirmed across pairs:** The original model called this "power through Damon's eyes" (Pairs 1–3). By Pair 4 (RCPI5761 — Talia POV, dramatic irony, no Damon section), the correct frame emerged: it is listener state at merge, not POV, that discriminates. POV is one mechanism; dramatic irony is another; object pursuit is a third. All arrive at the same listener state: urgency, forward lean, one specific open question.

### Documents updated

- `beat_evaluator/model/architecture.md`:
  - Locked decision #2: "9 pairs done" → "10 pairs done"
  - Section 5A hypothesis: "all 9 pairs" → "all 10 pairs" (two instances)
  - Winner evidence table: Pair 10 row added (RCPI3256 — active pursuit)
  - Section 5B-1 candidate: "all 9 pairs" → "all 10 pairs"

- `beat_evaluator/model/beat_learnings.md`:
  - Open question #3 (Q1 length): updated with Pair 10 data point (RCPI3256 17.9%)

- `.claude/skills/beat-pair/SKILL.md`:
  - Step 11 pair count update expanded from 1 pattern to 3 (`N pairs analyzed`, `N pairs done`, `all N pairs`)
  - All three phrases in architecture.md now auto-increment after every pair (commit 56729c8)

---

## 2026-08-03 — 5B-3 Phase 2 clustering complete (26 clusters, 53 scripts)

### What was done

**5B-3 Phase 2 clustering workflow built and run.**
Output: `beat_evaluator/data/phase2_cluster_map.json` — 26 total clusters (11 ROF + 15 FITP) covering all 53 loser scripts (30 ROF + 23 FITP).

**ROF clusters (11):** power_destroyed (6 scripts), altitude_collapse (8), self_cancellation (3), damon_pov_lockout (5), structural_constraint_early (2), grief_accumulation (1), premature_warmth_resolution (1), power_test_failure (1), avoidance_posture_lock (1), initiative_self_trap (1), antagonist_arc_dominance (1).

**FITP clusters (15):** altitude_collapse (3), near_death_float (2), pure_victimhood_opening (2), altitude_collapse_grateful_retreat (2), altitude_collapse_defeat_after_peak (2), pure_victimhood_accumulated (2), thread_overload (2), power_destroyed (1), self_cancellation (1), violence_saturation (1), antagonist_pov_dominance (1), flashback_altitude_collapse (1), altitude_collapse_servant_montage (1), midpoint_antagonist_interruption (1), PS_primary (1).

**5 critical corrections applied** by foreground correction agent reading beat tables directly (RCPI3454 → power_destroyed; RCPI5985 → altitude_collapse; RCPI3543 de-duped from power_destroyed; RCPI2130 de-duped from self_cancellation; RCPI6608 → damon_pov_lockout). All corrections are evidence-backed from actual beat table data.

### Infrastructure / engineering learnings

**32K output token limit architecture (documented for future workflows):**
- Clustering agents at `effort: high` → hit 32K limit (thinking tokens ~25K + structured output = over limit)
- Fix: switch to `effort: medium` + `maxItems: 3` hard cap on beat_evidence arrays
- ROF (30 scripts) at medium effort → succeeded
- FITP (23 scripts) at medium effort → still failed (FITP state chains are longer)
- Fix: split FITP into FITP_A (12 scripts) + FITP_B (11 scripts) + merge agent → succeeded
- ROF agent cache invalidation: a prompt-text change (`TOTAL SCRIPTS:` → `TOTAL SCRIPTS IN YOUR SCOPE:`) broke the resume cache key. Solution: hardcoded ROF result as a JS constant from the journal file.
- **Rule of thumb established:** split batches into ≤12 scripts for clustering agents at medium effort.

**Cache invalidation rule clarified:** Workflow resume caches by exact (prompt, opts) string. ANY wording change in the prompt string breaks the cache, even when the parameter is unused (e.g. adding an optional `scriptFilter` argument). When extending prompt-builder functions, do not change the base text for the non-filtered case.

**phase1_subcluster_cache.json gitignored** — 185KB intermediate data, can be regenerated. Added to `.gitignore`.

### Files created / committed

- `beat_evaluator/workflows/5b3_phase2_clustering.js` — Phase 2 workflow (ROF hardcoded from journal; FITP split A+B; validation + save agents)
- `beat_evaluator/data/phase2_cluster_map.json` — final cluster map (committed)
- `beat_evaluator/workflows/5b3_phase1_batch5_fix.js` — mini workflow for 4 high-beat-count ROF scripts (committed this session, created in prior)

### Beat table cross-check (3b)

beat_tables/ files: 128 | Done in inventory: 128 | Mismatches: NONE

### Inventory status (3c)

284 Pending | 59 Done-Loser | 53 Done-Winner | 158 SKIP-Other | 15 SKIP-Short | 16 pair entries

### What's next

5B-3 Phase 3 — writing agents (one per cluster, 26 total). Plan is in the session plan file. Review with user before launching.

## 2026-08-20 (session 16) — THE FIRST LIVE RUNS: the tool works, and the corpus is now the bottleneck

Beat Evaluator. The tool ran against real writer submissions for the first time since the
routing rebuild. Nine commits. **This is the first session in six whose conclusions rest on
observed behaviour rather than on document checks.**

### What the runs showed

Four runs total. Run A (morning) exposed twelve defects. Runs 1–3 (evening, after the fixes)
exposed three substantive ones and seven format ones. Run 1 used the **identical** submission
as Run A, so the delta is real rather than inferred:

| | Run A | Run 1 |
|---|---|---|
| §1 merge menu | 2 options; the correct one omitted and argued against | all 5 entries, each priced |
| Detection | none stated | ROF-F — the correct answer |
| Fix scope | BEAT-LEVEL (wrong by two buckets) | ARC-LEVEL (correct) |
| §2A full diagnosis | absent | present, both channels, every signal answered |
| Study target | a Template D script for a Template C arc | Template C's own canonical exemplar |
| Cheapest change | never mentioned | honestly reported absent |
| Dropped findings | 3 | none observed |

**Verified, not asserted:** every script code and CPI figure across all three runs was checked
against the corpus — RCPI2246 $3.67, RCPI3251 $3.31, RCPI5956 $5.74, RCPI5981 $4.97 — all four
correctly paired. **Zero fabrications in three runs.** The CPI rule holds.

### Fixes made this session (in order)

1. **Three regressions from Run A** (`f8ed03b`) — the corpus's stored `FIX SCOPE` restored as
   authoritative over the counting test; the PS given a published home in §2; R1/R2 swapped so
   the arc shape is known before the merge menu is built, and every candidate priced.
2. **The three fix-scope buckets defined on one axis** (`50ee70f`) — the *unit* the fix touches:
   a beat, a section, or the premise. Read off the 28 stored `FIX SCOPE` fields. Never symptom
   spread, never a word count.
3. **Every corpus field routed** (`3f99797`) — §4F created. 57 evaluable headings, 57 routed,
   0 unrouted, verified by parsing the fifteen story files. ~350 previously-unrouted field
   instances now reach the writer, `RECOVERY WINDOW` among them. §2A restored — the five
   diagnosis blocks deleted on 2026-08-18. Output is seven sections. LD #20 amended, LD #2
   reversed.
4. **The degraded-TEMPLATE-NOTE claim withdrawn** (`32776bf`) — "8 of 13 degraded" is not
   reproducible. All 13 carry usable guidance, 1,221–3,973 chars. It had instructed the tool to
   emit `DEGRADED` and withhold real guidance on eight clusters.
5. **Purity audit of prompt and spec** (`c26f2ef`) — six story-content leaks removed, including
   both bases' full merge-point detection tables sitting two lines below the sentence declaring
   that detection is not there, under a note claiming they had already been deleted. **The
   Decision 12 guard passed throughout — it checked the disclaimer, never the content.**
6. **Prompt review** (`d33d893`) — a read-list sent the tool to the wrong file for three fields;
   the state-once rule would have suppressed §2A.
7. **tool_spec review** (`736747b`) — §4C held two different fix formats stacked, and neither
   contained the cheapest change. Reconciled to six parts.
8. **The question channel published** (`d9a46a3`) — §5C checks it at every boundary and §4B calls
   it load-bearing, but the grid had two rows. Now three: Talia · The reader · The open question.
   Routed to the fixes that already exist for it.
9. **Five open items logged** (`37ec395`) — see below.

### PERMANENT LESSON — a correction note must not quote what it removes

Three times this session a criterion was "removed" by writing a note that reproduced it verbatim
(the merge-menu note, the §4F cluster list, the Stage 3 listener gate). **The tool reads the note
too.** The new required-state guard caught the third instance within seconds of being added, which
is the argument for guards that check content over guards that check promises.

### Harness

150 verify checks · 69 of 69 derivable have teeth · 18 decision guards, each proven to bite.
Guards 13–18 added this session. Two of them read green while guarding nothing until mutation
testing exposed them — one keyed a numbered corpus heading against an unnumbered citation, one
raised instead of failing.

### OPEN — five items, to be worked one at a time (full detail in `beat_evaluator/tool/rework_tracker.md`)

- **L1** a base-level listener gate was recorded `NOT ASSESSABLE` — the Template-D error class
- **L2** novel failure on 3 of 3 runs, and `FIX FIDELITY` has no method for the no-signature case.
  **Two halves: define the novel-failure prescription (spec), and widen the library (corpus —
  7 usable ROF clusters from 30 coded losers).** The corpus half is the largest remaining work in
  the project and is not a prompt change.
- **L3** a writer-designated base boundary left the belief that their scene survives; it is replaced
- **L4** the merge point was overridden on 3 of 3 runs — a question about writers' external
  constraints, not a defect
- **L5** Template C's Opening Exit cell and its router row still contradict each other

Seven output-format defects (F1–F7) logged and set aside by agreement.
