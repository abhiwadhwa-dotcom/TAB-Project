# The ideas tool — Bride of a Dragon

A separate Claude.ai Project from the Beat Evaluator. It offers premises for new openings and turns a chosen one into a beat plan; the Beat Evaluator then judges the plan.

**Project Instructions:** paste `system_prompt.md`.

**Project knowledge — upload ten files:**
- from this folder: `I01_doors.md`, `I02_idea_bank.md`, `I03_shape_feelings.md`, `I04_tried_map.md`, `I05_story_bible.md`
- from `shows/boad/knowledge/`: `01_base_anchors.md`, `02_world_rules.md`, `03_characters.md`, `04_relationships.md`, `05_true_to_show.md`

**Keeping it current.** `I01`–`I05` are built from their sources by the shared script: `python3 pipeline/ideas_tool/tools/build.py shows/boad "Bride of a Dragon" "Isobel" "TAB"` — the doors from `doors_method.md` and the helpers' source lists; the bank from `../raw_ideas.md` and `../sources/`; the shape feelings from `knowledge/09_opening_shapes.md`; the map from `../tried_map.md`; the bible from `story_bible/`. Edit the source, re-run, re-upload.

**When new promos run,** add their scripts to `inputs/`, read the new ones with `pipeline/ideas_tool/briefs/map_read.md`, and rebuild the map: `python3 pipeline/ideas_tool/tools/build_map.py shows/boad inputs/boad_tab_raw.json "Bride of a Dragon"`. Note on the map which idea and door a new promo was built from, so the doors' results can be counted.

The full process, for any show: `pipeline/ideas_tool/PROCESS.md`.
