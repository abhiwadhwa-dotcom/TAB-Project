# Door tasks — one per helper in Step 2

Each helper gets: "Follow the brief at `<show>/ideas/sources/brief.md` exactly. Read it first." (the filled copy of `ideas_source.md`), then its door's task below, filled in, then its output file and its tool-call limit. Fill every `{…}` from the show's own files before launching.

---

## SHOW — the show itself

Your source: THE SHOW ITSELF. Read `<show>/story_bible/story_bible.md` in full (cast, relationships over time, world rules, secrets timeline, payoff map, open threads). Draw ideas from people, places, events and relationships the show contains that sit before or around the start of the base — {the protagonist's past, the antagonist's household, the people she protects, the hero's side, the world's institutions the base names}. Where you need a chapter's exact wording, the chapters are in `<show>/inputs/{chapters file}` (search it; it is long).

SOURCE label: SHOW. Output: `<show>/ideas/sources/show.md`, starting "# Raw ideas — from the show itself". Tool-call limit: 30.

## TELL — ways of telling, swapped

Your source: WAYS OF TELLING, SWAPPED ONTO NEW SITUATIONS. Every opening is a situation plus a way of telling it. From the *Told* field of every full entry in `<show>/ideas/tried_map.md`, and from `<show>/knowledge/07_winning_openings.md` and `09_opening_shapes.md`, build two lists at the top of your file: (1) every way of telling the show's promos have used, and (2) every situation they have used; then (3) the show's own situations no promo has used, from `<show>/story_bible/story_bible.md`. Pair ways of telling with situations they have NOT been paired with on the map. Name both halves of the pairing in *Comes from*.

SOURCE label: TELL. Output: `<show>/ideas/sources/tellings.md`, starting "# Raw ideas — ways of telling, swapped". Tool-call limit: 25.

## ARC — a source show's arcs that were not borrowed

Your source: THE ARCS OF {SOURCE SHOW} that were NOT borrowed for this show. Read `<show>/borrowing/arc_verdicts/SUMMARY.md`, then the arc files in `<show>/borrowing/tab_arcs/` for each dropped arc, and the batch files in `arc_verdicts/` for why each was dropped; also the paths marked "Not carried over" in `<show>/knowledge/09_opening_shapes.md`. Each was dropped for a reason. For each, find what in the arc still works on this show once that reason is turned the way this show runs — {the show's equivalents: e.g. a pull toward her that becomes the hero's hostility; a question about what she is that the first episodes do advance, with chapters; the question of whether the hero turns, rather than its answer}. Name in *Comes from* the arc and what you changed. Where an arc has nothing left once its reason is turned, skip it and say so at the end of your file.

SOURCE label: ARC (or the source show's short name). Output: `<show>/ideas/sources/arcs_unborrowed.md`. Tool-call limit: 30 — or 40 where the arc files are long, so each is read in full.

## NEAR — promos that nearly worked

Your source: THE PROMOS THAT NEARLY WORKED on this show — cost per download between {win line} and {loss line}. {If their scripts are not saved: Load the Drive tool first with ToolSearch (query "select:mcp__claude_ai_Google_Drive__read_file_content"), then read each document by its file id:} {CODE — file id, one per line}. For each, read the topsheet, the PS blocks and the opening up to the handover, in full. At the top of your file, write a short entry for each in the shape of the full entries in `tried_map.md`. Then draw ideas: what its premise could become if the one thing that pulls it off the show — a promise the show holds back, a contradiction, a long way to the base — were replaced by something the first episodes give. Keep each idea's link to its promo in *Comes from*. If a document cannot be read, say which and why, and carry on.

SOURCE label: NEAR. Output: `<show>/ideas/sources/near_misses.md`. Tool-call limit: 25.

## COMP — competitors' ads

Your source: COMPETITORS' ADS for stories in the same territory, from Meta's public Ad Library. Load the tool with ToolSearch (query "select:mcp__claude_ai_Meta_MCP__ads_library_search"). On every call pass: client_conversation_id {one 20-character id for the session}, client_model {the model id}, advertiser_job "creative_insights_and_ideas", countries [{markets}], limit 50.

Run about 8–10 targeted searches, each on one situation from this genre: {the genre's situations — e.g. "sold as a bride", "captive princess", "enemy's daughter", the show's own premise in plain words}. These are targeted searches, not bulk collection.

The library gives no spend or results. Two signs that an advertiser keeps an ad because it works: how long it has run (ad_delivery_start_time, epoch; today is {date}) and how many copies of the same text the same page runs. At the top of your file, list the premises kept — page, ad text or title quoted, how long it has run, how many copies — keeping only those that have run for weeks or in many copies, and say which sign each has. Leave out the company's own pages ({own page names}). Then turn each kept premise into an idea for this show, told in its world with its people. Name the page and ad id in *Comes from*, and its sign.

SOURCE label: COMP. Output: `<show>/ideas/sources/competitors.md`. Tool-call limit: 30.
