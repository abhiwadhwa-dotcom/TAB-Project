---
name: q1-family-lookup
description: Look up a script's Q1 family and base from the TAB Way Fwd sheets. Use whenever q1_family is blank, "unknown", or uncertain in status.csv or q1_family_mapping.json. Always run this BEFORE asking the user what family a script belongs to.
---

# Q1 Family Lookup — Mechanical Protocol

When a script's `q1_family` is blank, `unknown`, or uncertain, look it up from the
source sheets **before** asking the user. This skill is mandatory whenever any of these
conditions apply:
- `q1_family` is empty or `unknown` in `data/status.csv`
- `q1_family` is `unknown` in `data/q1_family_mapping.json`
- You are about to assign `q1_family_pending_segmentation` as a placeholder

---

## Step 1 — Check q1_family_mapping.json first (fast path)

```python
import json
with open('data/q1_family_mapping.json') as f:
    data = json.load(f)
match = next((d for d in data if d['script_code'] == 'RCPIXXXX'), None)
```

If `match` exists AND `q1_family != 'unknown'` → use it. Done.

If missing or `unknown` → proceed to Step 2.

---

## Step 2 — Search the TAB Way Fwd sheets

Two sheets to check, in order:

### Sheet A: `raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv`
### Sheet B: `raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv`

**Search method (use grep or python — grep is faster):**

```bash
grep -n "RCPIXXXX" "raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv"
```

If the script code appears, note the **line number(s)**. Then read ±5 lines around
each match to find the Track Name in the row that introduced that script block.

```bash
sed -n '90,100p' "raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv"
```

**The Track Name column (column 3 in most rows) is the Q1 family name.** Examples:
- "Wolfering Heights" → `q1_family = Wolfering Heights`
- "Cassendra's Prophecy" → `q1_family = Cassendra's Prophecy`
- "WELL" → `q1_family = WELL`
- "Wine Draught" → `q1_family = Wine Draught`
- "TAB_TheLycrarianMerge" → normalize to `q1_family = The_Lycarian`
- "Waterfall Short Promo Merge" → normalize to `q1_family = Waterfall`
- "Marrying to Vicious Alpha" → `q1_family = MTVA`
- "CBF GT898 Adaptation" or any "CBF" track → `q1_family = CBF`

**Normalization rules:**
- Strip "Merge", "Short Promo Merge" suffixes
- Strip "TAB_" prefixes
- Strip "GT###" / "NCPI###" references
- Keep the core concept name
- If the track name uses a format like "US_The Alpha's Bride_[concept]", extract the concept

If the script code appears in multiple rows (one per variant/update), the Track Name
from the **first** row in the block is the canonical family.

---

## Step 3 — Check TAB New Base Way Fwd if not found in Sheet A

```bash
grep -n "RCPIXXXX" "raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv"
sed -n 'NNN,MMM p' "raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv"
```

Same Track Name extraction logic applies.

---

## Step 4 — If still not found in either sheet

Only then ask the user. Say exactly:
> "I couldn't find RCPIXXXX in either TAB Way Fwd sheet. Can you tell me which Q1 family it belongs to?"

Do NOT assign `unknown` or leave it blank — the unresolved case must surface.

---

## Step 5 — Update both files (mandatory, same session)

Once the family is identified, update both:

**A. `data/q1_family_mapping.json`** — update `q1_family`, `base_id`, and `opening_device`
fields for the script. If the script is not in the file, add it with a minimal entry:
```json
{
  "script_code": "RCPIXXXX",
  "q1_family": "Family Name",
  "base_id": "fitp|rof|extended_rof|mtva|unknown",
  "opening_device": "Family_Name_or_specific_device",
  "confidence": "high|medium|low",
  "notes": "Source: TAB Way Fwd sheet, Track39, [Track Name]. Script not yet read — family assigned from sheet lookup."
}
```

**B. `data/status.csv`** — if `q1_family` column is blank or `unknown`, update it there too.
The Q1 FAMILY CASCADE RULE in CLAUDE.md requires FOUR docs to be updated; this skill
handles the JSON; the coding flow handles the other three (status.csv, backfill_tracker,
q1_architecture_map, lens_levers).

---

## Known family name mappings (TAB sheet → canonical name used in this project)

| TAB Sheet Track Name | Canonical q1_family |
|---|---|
| Marrying to Vicious Alpha | MTVA |
| CBF (any CBF track) | CBF |
| Wolfering Heights | Wolfering Heights |
| Cassendra's Prophecy | Cassendra's Prophecy |
| TAB_TheLycrarianMerge | The_Lycarian |
| WELL | WELL |
| Wine Draught | Wine Draught |
| Waterfall / Waterfall Short Promo Merge | Waterfall |
| Chopped / Luna Trial / Pack Trial variant | Pack_Trial |
| Snake Eyes / Crystal Wolf | Crystal_Wolf |
| Beta Gesserit | Diadom |
| Magic Well Merge | Magic_Mirror |
| Painting | Cinderluna_Wolfless |
| Damon's Attic | Damon's Attic |
| Cassendra's Prophecy | Cassendra's Prophecy |
| Rogue Witch Merge | Rogue_Witch |
| Powerless Pet | Broken_Prophecy |
| Marcy POV | Marcy_POV |
| Talia Left for Wolves / Exile | Talia_Exile |
| Broken Necklace / Attic Servant variants | Broken_Necklace |
| Last Unmated Omega Merge | Cinderluna |
| Elder's Test Merge | Cinderluna |

**Note:** This table is not exhaustive. Always verify against the sheet for unfamiliar tracks.
When a track name maps ambiguously (e.g. a variant of Cinderluna or Pack_Trial), check
whether the track's NCPI parent has been coded and what family it was assigned in
`q1_architecture_map.md`.

---

## Base ID lookup (secondary)

The `base_id` is NOT always in the track name. Use these signals:

| Signal | base_id |
|---|---|
| Edward + Marcy present in Q1; fitp-length (5–8k words) | fitp |
| Extended Q1 before ROF body (10k+ words) | extended_rof |
| ROF-length (5–6k words), no Edward/Marcy in Q1 | rof |
| MTVA family scripts | mtva |
| Short / NCPI scripts | none_q1_short |
| Not determinable from opener alone | unknown |

When base cannot be determined: set `unknown` and note it for the coder to resolve
when they read the full script.
