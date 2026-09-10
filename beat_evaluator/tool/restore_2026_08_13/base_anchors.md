# Base Anchors — where a submitted script hands over to the base

**What this file is for.** When a writer submits a written Q1 with the base episodes after it, the handover point has to be located in their document. The base text is the same in every script, so it can be found by its own words. This file holds those words as short fragments, listed in base order, each tagged with the base scene it belongs to and the MERGE TARGETS entry that scene corresponds to.

**How to match.** Match the fragment case-insensitively, treating curly and straight quotes as the same character and collapsing runs of whitespace. The fragments are deliberately short. Writers reword the base opening as they merge into it, and a reworded scene keeps the distinctive fragment while losing the rest of the sentence — one confirmed script moved the whole opening scene from the kitchen to the attic and kept "blood spilled from Talia's mouth" while changing every other clause around it. Matching a whole quoted sentence finds that script's handover thousands of characters too late; matching the fragment finds it.

**How to read the result.** The earliest fragment appearing in the document marks where the base begins, and everything above it is the writer's Q1. The Scene column names the handover scene and the Entry column gives the MERGE TARGETS entry whose required states the Stage 3 checks then run against.

**Where the earliest hit stands alone.** Writers sometimes lift a single base line into their own Q1 as a ramp into the handover. The signature is one isolated fragment with the writer's own material continuing after it, rather than the base's following scenes in base order. Where that is what the document shows, take the earliest point from which the hits run in base order through to the end of the document, and say in the header which earlier line the writer had borrowed.

**Where the handover scene has no entry of its own.** Three scenes carry anchors and no MERGE TARGETS entry: the ROF-B/C arrival-and-dining sequence, FITP-B (transformation discovery) and FITP-C (return to the packhouse and the Edward confrontation). The cut is still correct — name the scene in the header, and ask the writer which of the two neighbouring entry points their Q1 is aiming at before running the Stage 3 checks.

**Where nothing matches.** Read the whole submission as the Q1, and say so in the header.

---

## ROF base — fragments in base order

| # | Scene | Entry (MERGE TARGETS) | Fragments |
|---|---|---|---|
| 1 | ROF-A — Kitchen / Marcy slap | ROF — Kitchen Entry | `jeweled hand cracked across` · `jeweled ring cracked across` · `carving a ring-shaped bruise` · `blood spilled from talia` · `blood spilled from her mouth` · `"clean it up," marcy ordered` |
| 2 | ROF-B — Damon's arrival at Red Moon | *(none — see the no-entry note above)* | *(no distinctive fragment recorded)* |
| 3 | ROF-C — Dining hall & setup | *(none — see the no-entry note above)* | `show alpha damon to his room so you two can` |
| 4 | ROF-D — Anna assigns the towel errand | ROF — Towel Delivery Entry | `deliver towels to alpha damon's room` · `took the towels and hurried off` |
| 5 | ROF-E — Suite encounter | ROF — Towel Delivery Entry | `on her knees. between damon` · `clutching the towels like a shield` |
| 6 | ROF-F — Kitchen midnight encounter | ROF — Kitchen Midnight Encounter | `the clock struck two` · `bathed in the cold glow of the open fridge` |
| 7 | ROF-G — Nora scene / next morning | ROF — Damon Searches / Marcy Humiliation | `draped across his bed like she belonged` · `i figured you'd need company` |
| 8 | ROF-H — Marcy humiliation & Damon's search | ROF — Damon Searches / Marcy Humiliation | `there is a girl living in the attic` · `take me to where omegas stay` |
| 9 | ROF-I — Attic encounter | ROF — Attic Encounter | `you are probably wondering why i'm here` · `our saliva has analeptic properties` · `come with me to my pack` · `let me prove it to you` |

**Later ROF base lines, position not recorded.** These confirm base text is present without fixing the handover point, so use them only where no fragment above matches: `parting is such sweet sorrow` · `i'll be back in ten minutes` · `a serving girl without a friend, was his fated mate`

---

## FITP base — fragments in base order

| # | Scene | Entry (MERGE TARGETS) | Fragments |
|---|---|---|---|
| 1 | FITP-pre-A — Dungeon / wolfsbane beating | FITP — FITP-pre-A Entry | `the packhouse has a dungeon` · `edward is an alcoholic` · `when i hear the dungeon door` · `whiskey bottle explodes against the wall` · `the whip dripping wolfsbane` · `my daughter, marcy, deserves damon` |
| 2 | FITP-Hospital — Hospital recovery | FITP — Hospital Entry | `constant soft beeps` · `after four endless days` · `alpha damon was searching the entire pack` |
| 3 | FITP-B — Transformation discovery | *(none — see the no-entry note above)* | `iris of her left eye was violet` |
| 4 | FITP-C — Return to the packhouse / Edward confrontation | *(none — see the no-entry note above)* | `surgery and hospital stays` · `that little stunt you pulled cost me a lot of money` · `i even scored a lamp out of the trash` |
| 5 | FITP-D — Sylvie first contact | FITP — Sylvie First Contact Entry | `almost asleep when i hear a woman's voice` · `messenger of the moon goddess` · `whisperer of the moon` · `you are a child of the moon goddess` |
| 6 | FITP-E — Servant life (the six weeks) | FITP-E — Servant Life | `month and a half are the worst of my life` · `what you saw in george's office` |
| 7 | FITP-F/G — Delegation week / suite encounter | FITP — Delegation Week / Suite Encounter | `delegation coming from the dark howlers pack next week` · `everyone will be here on monday` |

---

## Where these fragments come from

Rows 1 and 4–9 of the ROF table and rows 1–7 of the FITP table are verbatim base text, taken from two verified sources: the base-side quotations in the MERGE TARGETS entries of `winner_templates.md`, and the phrase set used to detect the base across the corpus, which located the handover within two percent of the recorded boundary on every script it was checked against. Scene labels and scene order follow `beat_evaluator/model/base_scene_map.md`, which was read directly from the original base scripts.
