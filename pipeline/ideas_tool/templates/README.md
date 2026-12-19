<!-- Template. Fill {SHOW}; delete this line. -->
# The ideas tool — {SHOW}

A separate Claude.ai Project from the Beat Evaluator. It offers premises for new openings and turns a chosen one into a beat plan; the Beat Evaluator then judges the plan.

**Project Instructions:** paste `system_prompt.md`.

**Project knowledge — upload ten files:**
- from this folder: `I01_doors.md`, `I02_idea_bank.md`, `I03_shape_feelings.md`, `I04_tried_map.md`, `I05_story_bible.md`
- from the show's `knowledge/` folder: `01_base_anchors.md`, `02_world_rules.md`, `03_characters.md`, `04_relationships.md`, `05_true_to_show.md`

**Keeping it current.** `I01`–`I05` are built from their sources by `pipeline/ideas_tool/tools/build.py` (`python3 pipeline/ideas_tool/tools/build.py <show>`): the doors from `doors_method.md` and the helpers' source lists; the bank from `../raw_ideas.md` and `../sources/`; the shape feelings from `knowledge/09_opening_shapes.md`; the map from `../tried_map.md`; the bible from the show's `story_bible/`. Edit the source, re-run, re-upload.

**When new promos run,** add each to `../tried_map.md` with its door, so the map stays complete and the doors' results can be counted.
