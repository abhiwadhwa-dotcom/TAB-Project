---
name: q1-family-lookup
description: Look up a script's Q1 family AND base from both TAB Way Fwd sheets. Use whenever q1_family or base_id is blank, "unknown", or uncertain in status.csv or q1_family_mapping.json. Always run this BEFORE asking the user what family or base a script belongs to.
---

# Q1 Family + Base Lookup — Mechanical Protocol

When a script's `q1_family` or `base_id` is blank, `unknown`, or uncertain, look it up
from the source sheets **before** asking the user. This skill covers both fields — family
and base — because both are resolvable from the sheets in most cases.

**Trigger conditions:**
- `q1_family` is empty or `"unknown"` in `data/status.csv` or `data/q1_family_mapping.json`
- `base_id` is empty or `"unknown"` in either file
- You are about to assign `q1_family_pending_segmentation` as a placeholder

---

## STEP 1 — Check q1_family_mapping.json (fast path)

```bash
python3 -c "
import json
with open('data/q1_family_mapping.json') as f:
    data = json.load(f)
match = next((d for d in data if d['script_code'] == 'RCPIXXXX'), None)
print(match)
"
```

If `match` exists AND `q1_family != 'unknown'` AND `base_id != 'unknown'` → use both. Done.

If missing, or either field is `unknown` → proceed to Step 2.

---

## STEP 2 — Search BOTH sheets in parallel

Search both files simultaneously with grep:

```bash
SCRIPT="RCPIXXXX"
grep -n "$SCRIPT" "raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv"
grep -n "$SCRIPT" "raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv"
```

### Sheet A: `raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv`

When the script code appears, read ±8 lines around each match to find the **Track Name**
in the header row of that block (column 3, typically the first non-blank row above the
script code). The Track Name is the Q1 family name.

Also look for the **NCPI/RCPI reference** in that same block — this is the Asset Base
(the parent content the Q1 was merged onto). Format: `NCPI####` or `RCPI####` alongside
the track name row.

### Sheet B: `raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv`

This sheet has an explicit **"Asset Base"** column (column 4). When the script appears
here (or when you know the track name from Sheet A), find the matching track row and
read column 4.

```bash
# Read surrounding context once you have the line number
sed -n 'NNN,MMM p' "raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv"
```

The New Base sheet is structured: `Week, Track No., Track Name, Asset Base, Writer, ...`

**CRITICAL: The track name in the New Base sheet often encodes the base type directly:**
- "... with ROF Base" → `base_id = rof`
- "... with FITP" → `base_id = fitp`
- "... with Extended ROF" → `base_id = extended_rof`
- "... Merge" (no qualifier) → base must be inferred from Asset Base (see Step 3)

---

## STEP 3 — Determine base_id from Asset Base reference

Once you have the Asset Base NCPI/RCPI from either sheet, determine the base type:

### 3A — Look for base keyword in the NEW BASE SHEET track name
This is the fastest path. New Base sheet track names often state the base directly:
- "Beta Gasserite **with ROF Base**" → `rof`
- "Damon's Dream **with ROF Base**" → `rof`
- "Q1 Short **for ROF Base**" → `rof`
- "FITP Skeleton Base" → `fitp`
- "CBF Q1 **with Mating Ball base**" → a separate base (confirm separately)

If no base keyword → continue to 3B.

### 3B — Cross-reference confirmed siblings in status.csv

Other scripts in the same TAB track have the same base. Find their `base_id`:

```bash
python3 -c "
import csv
# Replace with all script codes from the same TAB track
siblings = {'RCPI4952','RCPI5121','RCPI4643','RCPI5311'}
with open('data/status.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['script_code'] in siblings and row['base_id'] not in ('','unknown'):
            print(row['script_code'], row['base_id'])
"
```

If any sibling has a confirmed base → use it. Note: a sibling with base=`''` or
`'unknown'` is not a confirmed source; skip it and try 3C.

### 3C — Determine base from script content

Read the script from `raw/TAB_Phase2_259_Scripts__Scripts.csv`:

```bash
python3 -c "
import csv
with open('raw/TAB_Phase2_259_Scripts__Scripts.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Script Code'] == 'RCPIXXXX':
            body = row.get('Script Body','')
            words = row.get('Word Count','')
            print('Word count:', words)
            print('Base Start Method:', row.get('Base Start Method',''))
            # Find first appearance of key base markers
            for m in ['Edward','Marcy','Alpha Damon is coming','extend his hand','You are my mate','reject you']:
                pos = body.find(m)
                if pos != -1:
                    print(f'{m!r} @ char {pos}: ...{body[max(0,pos-30):pos+60]}...')
            break
"
```

**Base heuristics (calibrated against coded scripts):**

| Signal | Likely base |
|---|---|
| Track name contains "with ROF Base" | `rof` |
| Track name contains "FITP" | `fitp` |
| Word count < 8000 + no Edward/Marcy in Q1 section | `rof` |
| Word count 8000–10000 + Edward/Marcy in Q1 section | `fitp` or `extended_rof` (check Step 3D) |
| Word count > 10000 + Edward/Marcy in Q1 section | `extended_rof` (more likely) |
| "Short Promo Merge" in track name | base is inherited from the parent promo; check content |
| `Base Start Method = "BASE SCRIPT label"` | content has an explicit merge boundary — read from that boundary to identify base type |

> **Known calibration points:**  
> fitp A0 winners: RCPI4787/5761 → edward@2660 chars, ~10.5k words  
> extended_rof A0: RCPI6370 → edward@3466 chars, ~8.7k words  
> extended_rof: RCPI6390 → edward@711 chars, ~10.6k words (Q1 ceremony involves Edward)  
> The position of Edward's *first* mention alone does NOT distinguish fitp from extended_rof — both can have Edward early when the Q1 setting is Edward's pack.

### 3D — When word count alone is ambiguous (8k–10k range)

Look for the base transition signature in the script body. In fitp, the base starts
when Damon arrives at Edward's pack. In rof/extended_rof, the base involves Damon
rejecting Talia and the ROF sequence. Find which marker appears:

```python
# fitp base signature
fitp_markers = ['Damon arrived', 'Alpha Damon stepped', 'Damon extended his hand', 'You are dismissed', 'welcome to Dark Howlers']
# rof base signature
rof_markers = ['I reject you', 'your mate bond', 'You are free to go', 'release you from']
```

If fitp markers appear → `fitp`. If rof markers appear → `rof` or `extended_rof`.

---

## STEP 4 — Normalize family name

| TAB Sheet Track Name | Canonical `q1_family` | Notes |
|---|---|---|
| Marrying to Vicious Alpha | `MTVA` | base: `mtva` |
| CBF (any CBF track) | `CBF` | base: `fitp` (confirmed) |
| Wolfering Heights / Wolfering Heights Merge | `Wolfering Heights` | base: `fitp` (confirmed) |
| Cassendra's Prophecy | `Cassendra's Prophecy` | base: `fitp` (inferred from sibling RCPI4952 + early Edward/Marcy in scripts; no explicit "ROF Base" qualifier in New Base sheet) |
| TAB_TheLycrarianMerge | `The_Lycarian` | base: `fitp` (inferred from early Edward at char 447, fitp-style Q1 content in RCPI5430) |
| WELL | `WELL` | base: `extended_rof` (confirmed RCPI5163) |
| Wine Draught | `Wine Draught` | base: `fitp` (confirmed RCPI5511) |
| Waterfall / Waterfall Short Promo Merge | `Waterfall` | base: `unknown` — atypical "Short Promo Merge" structure; read script to confirm before assigning |
| Chopped / Luna Trial / Pack Trial variant | `Pack_Trial` | |
| Snake Eyes / Crystal Wolf | `Crystal_Wolf` | |
| Beta Gesserit / Beta Gasserite | `Diadom` | |
| Magic Well Merge | `Magic_Mirror` | |
| Painting | `Cinderluna_Wolfless` | |
| Damon's Attic | `Damon's Attic` | base: `extended_rof` |
| Rogue Witch Merge | `Rogue_Witch` | |
| Powerless Pet | `Broken_Prophecy` | |
| Marcy POV | `Marcy_POV` | |
| Talia Left for Wolves / Rejection | `Talia_Exile` | |
| Last Unmated Omega Merge | `Cinderluna` | |
| Elder's Test | `Cinderluna` | |
| Cassendra's Prophecy | `Cassendra's Prophecy` | |
| Match Maker / Matchmaker | `Matchmaker` | base: `extended_rof` |
| Damon's Dream / Damon's Dream with ROF Base | `Damon's Dream` | base: `rof` (explicit in New Base sheet) |
| Release the Rogue with ROF Base | `Release the Rogue` | base: `rof` (explicit) |
| Twolfth Night / Twolf Night | `Twolf_Night` | |
| Damon Wolf Vision / Dream Wolf | `Damon_Wolf_Vision` | |

**Note:** This table grows as new tracks are confirmed. When a track name maps ambiguously,
check the New Base sheet Asset Base and track name first, then siblings in status.csv.

---

## STEP 5 — Update both files (mandatory, same session)

Once family AND base are identified:

**A. Update `data/q1_family_mapping.json`** — set `q1_family`, `base_id`, and
`opening_device`. If missing, add an entry:

```json
{
  "script_code": "RCPIXXXX",
  "q1_family": "Family Name",
  "base_id": "fitp|rof|extended_rof|mtva|unknown",
  "opening_device": "Family_Name_or_specific_device",
  "confidence": "high|medium|low",
  "notes": "Source: TAB Way Fwd Track39 [Track Name] + New Base Way Fwd Row N. Base inferred from [method: track name / sibling / content]. Script not yet read — family and base assigned from sheet lookup."
}
```

**B. Update `data/status.csv`** — if `q1_family` or `base_id` is blank or `unknown`.

The Q1 FAMILY CASCADE RULE (CLAUDE.md) requires four docs updated together when a
`q1_family` is assigned: status.csv, backfill_tracker.md, q1_architecture_map.md,
lens_levers.md. This skill handles A and B; the coder handles the other two at coding time.

---

## STEP 6 — If still unresolvable after all steps

Only then ask the user. State exactly:
> "I searched both TAB Way Fwd sheets and found [what you found] but could not determine
> [family / base] because [specific reason]. Can you confirm?"

Do NOT leave both fields as `unknown` without surfacing the gap. A partial resolution
(family known, base unknown) is better than nothing — record it with a note explaining
what is still needed.
