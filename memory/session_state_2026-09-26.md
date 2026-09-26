# Session state — 2026-09-26

**A THIRD WORKSTREAM OPENED: cross-show cracked assets.** Nothing was built and nothing in the
project changed — the working tree is clean. The session produced a proposed method and one blocked
pilot. Both are recorded below.

---

## What the workstream is

Abhi's ask: take a sheet of cracked assets from OTHER shows and other genres, review those scripts,
and see whether we can automate creating beats for TAB's Q1s across our different bases. His
instruction was to settle the basis of evaluation and the selection method **before** reading
anything.

## The method proposed (PROPOSED ONLY — not approved, not locked, not written to any file)

**What can travel between shows.** A cracked asset from another show cracked into *that show's own
base*, so its handover cannot come to TAB. What can travel is the layer under the events. Our beat
tables already split every beat three ways — what happens, the character's underlying emotion, the
listener's state. Column one is the show's world and does not travel. Columns two and three do. So
a cross-show asset is read into our own three-column form, column one is set aside, and only the
emotion-and-listener curve is compared against the fourteen arcs in `arc_routing.md`.

**Three outcomes per asset:** we already have the shape (worth keeping as cross-genre confirmation
that the shape does not depend on wolves) · it is one of ours with a single move changed (highest
yield — a controlled test against an arc we already have winners for) · we have never run it
(the actual prize).

**The four selection filters**, only the last requiring a read:
1. Is "cracked" comparable? CPI is not comparable across shows or genres — rank each asset against
   its OWN show's median, never a fixed dollar figure. Apply the existing spend rule: under $150 is
   validation only, never the reason to pick something.
2. Is the crack in the opening at all? If the show's other assets with the same opening also crack,
   the opening is not what is doing it.
3. Can the shape survive in TAB's world? Checked against `world_rules.md`.
4. Can its landing state fit any TAB base? ROF's kitchen slap, FITP's dungeon beating, Mating Ball's
   balcony. A shape that lands nowhere is a shape for a base we do not own.

**The honesty constraint stated up front:** a cross-show win is a HYPOTHESIS for TAB, not evidence
about TAB. Our own distinct-Q1-concept rule already makes one concept one provisional data point; a
concept from a different world is weaker than that. Output is a **candidate shape library** — nothing
may enter `beat_learnings.md` or be claimed as a pattern until a TAB script built on a borrowed shape
has actually run. Proposed to live in its own folder, separate from both existing tools, for that
reason. **Abhi has not ruled on the folder or on any of this.**

## The pilot — asked for, and blocked

Abhi asked for the first five scripts of **The Duke's Masked Bride** to be read as a test of whether
the method works. It could not be run. The reason is data access, not method.

### Hard facts about the sheet (verified this session — do not re-derive)

- Sheet is **"Cracked Scripts"**, id `1WGKIw2Z_ft6-0T2-OLlppZ-jZasOQJCX7l5q7kVukL0`, owner
  `suryansh.agarwal@pocketfm.com`, 8.39 MB, shared with Abhi.
- Tab **"DR scripts"** (`gid=1359789420`) is the Drama/Romance cracked list: **373 assets across
  ~55 shows**. Its own pivot gives **The Duke's Masked Bride = 27 cracked assets**.
- **The Drive connector cannot deliver the tab.** `read_file_content` returns 1,570,681 characters
  for the whole workbook and truncates **each tab by character budget** — the DR tab came back as
  **73 of 373 rows, newest first**, and all 27 Duke rows fall outside that window. The dump carries
  **no tab names**; tabs must be identified by their header row and contents.
- `download_file_content` as xlsx → **"File too large for export."**
- The direct CSV export URL → **HTTP 401**; it needs a sign-in the connector cannot do.
- **Good news for later:** the DR tab does carry a `Script Link` column holding real
  `drive.google.com/open?id=…` URLs on many rows. (Some rows repeat the display name instead — those
  are hyperlinked-text cells whose URL was never extracted.) So a CSV export WILL yield usable links.
- The show's base is in Drive: **"The Duke's Masked Bride 1-100 episodes"**, id
  `1-cxA0Vhga6EAoOx02pd_rkJK3XkUPC0c3BDW26KCOeo`. Needed to locate where each cracked opening stops.

### Two traps found, worth not falling into again

- **A different tab in the same workbook holds seven Duke's Masked Bride rows with CPIs of $7.40 to
  $26.00.** That tab is all TESTED assets, not cracked ones. Do not mistake it for the cracked list.
- **The DR pivot has duplicate show names** — "Heir In Hiding" (33) vs "Heir is Hiding" (12), and
  "The Royal Accident" (27) vs "The Royal Accident " (1, trailing space). These must be merged before
  any show's median CPI is computed, or filter 1 above is wrong.

### The ask left with Abhi

Export the **DR scripts** tab alone as CSV (File → Download → Comma-separated values with that tab
active) and drop it anywhere in the project folder. Stated assumption, uncorrected: "first five"
will be taken as **the five best CPI for that show**, not the sheet's own row order.

---

## Closing checks (run this session)

- `git status --short` — **clean**, 0 lines. No new code files, no new generated directories. All
  session working files were written to the scratchpad, outside the project.
- **Beat table cross-check:** 136 files in `beat_tables/`, 128 Done in `inventory.json`. Zero Done
  records without a file. The 8 files without a Done record are `ARSHITA01`, `SHLOK01`–`SHLOK05`,
  `TESTREBUILD`, `TESTSUB01` — **submissions run through the tool, not corpus scripts. Benign, and
  this is the expected steady state**, not a defect to chase.
- **inventory.json status baseline:** 284 Pending · 158 SKIP (Other IP) · 59 Done — Loser Pass ·
  53 Done — Winner Pass · 15 SKIP (Short) · 20 rows carrying individual pair labels. Nothing
  unexpected.

## What the next session does first

1. **Check whether the DR scripts CSV has landed in the project.** If it has, run the pilot: top five
   by CPI for The Duke's Masked Bride, read each Q1 against the show's base document, build the
   three-column tables, and report whether the emotion-and-listener curve actually separates from
   column one cleanly enough to be usable. That is the whole test.
2. If it has not landed, do not improvise a substitute — reading assets that did not crack defeats
   the method. Ask again.
3. **Still open from [2026-09-21], untouched for three sessions:** the Powerstart question — one
   Powerstart, or two or three against the same beats for testing.
