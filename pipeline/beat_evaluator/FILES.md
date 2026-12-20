# The knowledge pack — what each file holds

Every show's Beat Evaluator holds the same files, with the same numbers and the same section headings, so the tool's instructions route the same way for every show and borrowed material drops into matching slots. A section with nothing in it yet keeps its heading and says so. *Bride of a Dragon*'s pack (`shows/boad/knowledge/`) is the worked example of each.

| File | What it holds | Sections, in order | Built in | From |
|---|---|---|---|---|
| `01_base_anchors.md` | Where a promo hands over to the base, and what each merge scene assumes | What the Q1 is · Finding the handover · Where the handover falls — how each case is read · The base — scenes in order (each: the scene, its first line, merge point or not, what it takes for granted, quoted) · How the base ends — the show's version | Step 3 | the base, by the merge point rule |
| `02_world_rules.md` | How the world works | One section per rule the base and first chapters rely on, each with the chapter that establishes it · What bonds the people of this world · Spelling (names the show spells two ways) | Step 4 | the story bible and chapters |
| `03_characters.md` | Who the cast are | One section per person: who they are at the base's start, what they want, what they hold over the protagonist, what the show holds back about them and until when · Later arrivals | Step 4 | the story bible |
| `04_relationships.md` | What must be true between people | What must be true when the base begins · one section per relationship and how it moves · What an opening is checked for, between people | Step 4 | the story bible and the base |
| `05_true_to_show.md` | What a new listener's first episodes give, and what the show holds back | What episodes <window> deliver (each question a listener arrives with, and how the show feeds it) · What the show holds back, and until when · Promises and facts — how each is read | Step 4 | the story bible, at the listener's landing episode |
| `06_show_prose.md` | How the show sounds | Who tells it · the show's habits, numbered, each measured · The scan | Step 4 | the chapters, by the prose scan |
| `07_winning_openings.md` | This show's winning openings in full | The opening the writing takes its manner from · one section per winner: CPI and spend, PS that ran, the turn, the handover, the full beat table | Step 5 | the opening reads |
| `08_ps_patterns.md` | *Not built for now.* PS learning and PS writing are a later step. | — | — | — |
| `09_opening_shapes.md` | The shapes an opening can follow | What this file is · Where the evidence comes from · Borrowed and confirmed · What they share · How to read *What breaks it* · Contents · one entry per shape in the standard layout (`templates/shape_entry.md`) | Steps 6, 7, 9 | winners, borrowed arcs, the fault test |
| `10_shape_routing.md` | Which shape an opening is built on | Before the questions — where the base begins · what the questions' words mean · the questions, in order · Where a shape's evidence stands (its states) · When two shapes remain · When no shape matches · Where each shape's evidence stands | Step 8 | the shapes, tested on the winners |
| `11_writing_rules.md` | How an opening is followed by ear and joins up | Each rule that holds on this show, measured with its cast, stated as what winners do · The scan | Step 8 | the winners, by the prose scan |
| `12_system_prompt.md` | The tool's instructions | `templates/system_prompt.md`, filled | Step 10 | — |
| `13_base_text.md` | The base text, for line-by-line comparison | The base as it runs, scene by scene, with the scene numbers of `01` | Step 3 | the base |

**What the Project holds:** `12` pasted as the instructions; `01`–`07`, `09`–`11` and `13` uploaded, and `08` where the show has built it (BOAD has).

**What the shapes cite for facts:** every *True to the show* line in `09` cites `02`, `03`, `04` or `05` with a chapter for a fact of the show, `01` or `13` with a scene for what the base does, and `07` for what a winner did. The tool reads `05` for facts only; it does not grade an opening on it.
