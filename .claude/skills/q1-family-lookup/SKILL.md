---
name: q1-family-lookup
description: Look up a script's Q1 family from the TAB Way Fwd sheets, and determine base_id from tail signature. Two separate protocols — sheets for family only, script tail for base. Invoked at Step 0.5 (pre-batch) and Step 8.5 (per-script) in tab-script-coding. Always run before asking the user.
---

# Q1 Family + Base Lookup — Mechanical Protocol

## When this skill is invoked

| Invocation point | Who calls it | What triggers it |
|---|---|---|
| **Step 0.5** (pre-batch) | tab-script-coding | Any script in the batch has blank `q1_family` or `base_id` in status.csv |
| **Step 8.5** (per-script) | tab-script-coding | Script being coded has blank/unknown `q1_family` or `base_id` |
| **Ad-hoc** | Any session | User asks "what family is RCPI####?" or q1_family_mapping.json shows `unknown` |

Resolve ALL blanks at Step 0.5 for the entire batch before any individual coding begins.
Do not defer resolution to Step 8.5 unless a script was missed in the pre-batch pass.

---

## Hard rule: two completely separate lookups

| Field | Source | NOT from |
|---|---|---|
| `q1_family` | TAB Way Fwd sheets — Track Name only | Sheet base annotations, word count, script content |
| `base_id` | Script tail — match against `diagnostic/model/base_architectures.md` | Tracker sheets — one row can list scripts from multiple bases |

---

## STEP 1 — Fast path: check q1_family_mapping.json

```bash
python3 -c "import json; data=json.load(open('diagnostic/data/q1_family_mapping.json')); print(next((d for d in data if d['script_code']=='RCPIXXXX'),None))"
```

If `q1_family != 'unknown'` AND `base_id != 'unknown'` → use both. **Still cross-check
against status.csv** (Step 4) before trusting. Then done.

If either field is missing or `unknown` → proceed.

---

## STEP 2 — Q1 FAMILY: search both sheets

```bash
SCRIPT="RCPIXXXX"
grep -n "$SCRIPT" "diagnostic/data/WW CPI - Experiment Tracker - TAB - Way Fwd.csv"
grep -n "$SCRIPT" "diagnostic/data/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv"
```

Read ±8 lines around each match to find the **Track Name** (column 3 in the surrounding
header row). That is the Q1 family name. Normalize it using the table below.

> **Critical warning:** One TAB row can list scripts from multiple bases. The track
> tells you the Q1 concept only. Never read `base_id` from the sheet.

### Normalization: TAB track name → canonical `q1_family`

| TAB Sheet Track Name | Canonical `q1_family` |
|---|---|
| Marrying to Vicious Alpha | `MTVA` |
| CBF / CBF GT898 / CBF Q1 (any CBF track) | `CBF` |
| Wolfering Heights / Wolfering Heights Merge | `Wolfering Heights` |
| Cassendra's Prophecy | `Cassendra's Prophecy` |
| TAB_TheLycrarianMerge | `The_Lycarian` |
| WELL | `WELL` |
| Wine Draught | `Wine Draught` |
| Waterfall / Waterfall Short Promo Merge | `Waterfall` |
| Chopped / Pack Trial / Luna Trial / Wolfsbane | `Pack_Trial` |
| Snake Eyes / Crystal Wolf | `Crystal_Wolf` |
| Beta Gesserit / Beta Gasserite | `Diadom` |
| Magic Well Merge | `Magic_Mirror` |
| Painting | `Cinderluna_Wolfless` |
| Damon's Attic | `Damon's Attic` |
| Rogue Witch Merge | `Rogue_Witch` |
| Powerless Pet | `Broken_Prophecy` |
| Marcy POV | `Marcy_POV` |
| Talia Left for Wolves / Rejection | `Talia_Exile` |
| Last Unmated Omega Merge / Elder's Test / Cinderthrone | `Cinderluna` |
| Match Maker / Matchmaker | `Matchmaker` |
| Damon's Dream (any variant) | `Damon's Dream` |
| Release the Rogue | `Release the Rogue` |
| Twolfth Night / Twolf Night | `Twolf_Night` |
| Damon Wolf Vision / Dream Wolf | `Damon_Wolf_Vision` |
| Buried Alive / Burier Alive | `Pack_Trial` |
| Pack Run | `Pack_Trial` |
| Broken Necklace / Attic Servant / Dress of Colors / Dress of Matilda | `Broken_Necklace` |
| Second Chance Luna / Never the Luna | `Second_Chance_Luna` |
| Ring on Fire | `Ring_on_Fire` |
| Magician | `Magician` |
| Fate Never Forgets | `Fate Never Forgets` |
| Damon & Talia | `Damon's Dream` |

**Normalization rules (apply in order):**
1. Strip: `"Merge"`, `"Short Promo Merge"`, `"with ROF Base"`, `"with FITP"`, `"with Extended ROF"`
2. Strip: `"TAB_"`, `"US_The Alpha's Bride_"` prefixes
3. Strip: `"GT###"`, `"NCPI###"`, `"RCPI###"` references
4. Strip: trailing whitespace, version suffixes (` 2.0`, ` 3.0`, ` LA`)
5. Keep the core concept name
6. When still ambiguous: check sibling scripts' `q1_family` in status.csv
7. When ambiguous after that: ask the user — cite what you found and what's unclear

**Families with different bases are separate architectural rows — do NOT collapse.**
`Pack_Trial/fitp` and `Pack_Trial/extended_rof` are distinct rows in `q1_architecture_map.md`.
The `q1_family` name is the same; `base_id` distinguishes them.

---

## STEP 3 — BASE ID: read the script tail

Read `diagnostic/model/base_architectures.md` if you haven't already this session.

Base is defined by the tail/ending. **Not word count. Not Edward/Marcy timing. Not the sheet.**

Write the following to `/tmp/tab_tail.py` using the Write tool, then run `python3 /tmp/tab_tail.py`:
```python
import csv
with open('diagnostic/data/TAB_Phase2_259_Scripts__Scripts.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Script Code'] == 'RCPIXXXX':
            print(row.get('Script Body', '')[-2000:])
            break
```

### Tail signature table

| base_id | Definitive closing signature | Preceding tail markers |
|---|---|---|
| `fitp` | `"WHERE IS MY MATE?!"` | Edward: `"How dare you! This is war!"` · Damon snaps Marcy's wrist · George/Caden/Maya present · Talia crawling away bloodied |
| `rof` | `"I know why your wolf won't awaken"` | Attic rescue / wrist-lick · Nora subplot · wine closet · kitchen/fridge · mother's necklace + letter · Caden/Maya beta scene |
| `extended_rof` | `"Let me prove it to you"` (Damon extends hand, palm up) | Shares rof machinery (attic, Nora, wrist-lick, Caden/Maya, Edward office, Marcy strip) · calm departure · Edward gives Marcy "one week" |
| `mtva` | No war-freeze, no envelope-reveal, no hand-extend | Forced marriage ceremony · Elder vows · Talia shocked by Damon's identity |
| `broken_prophecy_reveal` | Distinct — verify by reading tail (RCPI3798 is the only confirmed exemplar) | Not a standard fitp/rof/extended_rof pattern |
| `none_q1_short` | N/A — Length = Short/NCPI in status.csv | No 12-lens coding. Record q1_family for historical completeness only. |

**When the tail doesn't match any signature:** set `base_id = 'unknown'`. Add to notes:
`"Tail does not match any known base signature — [describe what the tail contains]. Needs human confirmation."` Do not guess.

**Merge anchors** (locate where Q1 ends and base begins — use to isolate the tail if needed):
- `fitp`: `"alpha edward what can i do for you"` / `"is this what being dead is like"` / `"marcy reaches forward and claps the back of my neck"`
- `rof`: `"scared the soul out of her"`

---

## STEP 4 — Cross-check against status.csv (mandatory before writing anything)

Write the following to `/tmp/tab_status.py` using the Write tool, then run `python3 /tmp/tab_status.py`:
```python
import csv
with open('data/status.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['script_code'] == 'RCPIXXXX':
            print('q1_family:    ', row['q1_family'])
            print('base_id:      ', row['base_id'])
            print('opening_device:', row['opening_device'])
            print('archetype:    ', row.get('archetype', ''))
            break
```

**Save the `archetype` value from this read** — you will need it at Step 5C to know whether to
increment the A0 or A4 count in backfill_tracker.md.

**status.csv is the source of truth.**
- If status.csv already has a confirmed, non-blank value → use it. Do not overwrite with a
  sheet-derived value without investigating any conflict first.
- If status.csv has `''` or `'unknown'` → your lookup is the best available source. Record it.
- If your tail-read conflicts with a confirmed status.csv base → the tail read may be wrong.
  Investigate; do not silently override status.csv.

---

## STEP 5 — Record: update ALL five targets

When `q1_family` or `base_id` is being **set for the first time** (status.csv was blank/unknown),
the **Q1 FAMILY CASCADE** fires. All five targets must be updated in the same session — no exceptions.

### 5A — `diagnostic/data/q1_family_mapping.json`

Add or update the entry. The `notes` field must state HOW each value was determined:

```json
{
  "script_code": "RCPIXXXX",
  "q1_family": "Family Name",
  "base_id": "fitp",
  "opening_device": "Specific_device_or_family_name",
  "confidence": "high|medium|low",
  "notes": "q1_family: TAB Way Fwd [Track Name] (Sheet A, line NNN). base_id: fitp — tail confirmed 'WHERE IS MY MATE?!' war-freeze per base_architectures.md."
}
```

Confidence levels:
- `high` — track name unambiguous AND tail signature clean match
- `medium` — one of the two required some inference
- `low` — both required inference, or only one source available

### 5B — `data/status.csv` (shared)

Update `q1_family`, `base_id`, and `opening_device` columns for the script row.
**Deriving `opening_device`:** default to the `q1_family` name (e.g. `q1_family = Pack_Trial` → `opening_device = Pack_Trial`). Override only if Abhi has assigned a more specific device name — check `diagnostic/model/base_architectures.md` §opening_device axis for known named devices (e.g. `buried_alive`, `magic_mirror`). If none of those match and the family name is the best available label, use the family name.

### 5C — `diagnostic/model/backfill_tracker.md`

- If script was on the standalone table: move it off. Update the standalone count.
- Update the family's row count — increment the **A0 count** if `archetype = A0` (read at Step 4),
  or the **A4 count** otherwise. Do not guess; read the value from Step 4.
- If the family now has 3+ coded members: flag the synthesis checkpoint.

### 5D — `diagnostic/model/q1_architecture_map.md`

- Find the row for this `q1_family × base_id` combination.
- If it doesn't exist: add a new row with A0/A4 count and `insufficient_data` verdict.
- If it exists: increment the A0 or A4 count based on this script's archetype.
- Update the Notes column if the new script changes the family picture.

### 5E — `diagnostic/model/lens_levers.md`

- **Only update if this script is an A0 winner being added to a family for the first time.**
- If the family already had A0 winners, check whether this one confirms or contradicts
  existing lever confidence. Update framing only if the evidence base changes.
- If the script is A4 or lower: no lens_levers.md update (A4s don't drive lever confidence).

### Cascade commit format

```bash
git add diagnostic/data/q1_family_mapping.json data/status.csv diagnostic/model/backfill_tracker.md \
        diagnostic/model/q1_architecture_map.md diagnostic/model/lens_levers.md
git commit -m "data: q1_family — RCPIXXXX assigned to [family] on [base]"
```

This commit is **separate from the script coding commit** (Step 10 of tab-script-coding).
The cascade fires when assignment happens; the coding commit fires when all 12 lenses are done.

If only `base_id` is being updated (family was already correct): commit format is
`data: base_id — RCPIXXXX confirmed [base] via tail signature`.

---

## STEP 6 — If still unresolvable after all steps

Ask the user. State exactly:
> "I searched both TAB Way Fwd sheets for the Q1 family. Found: [what you found / why ambiguous].
> I read the script tail for the base. Found: [what the tail contains / why it doesn't match].
> Can you confirm [family / base / both]?"

Never leave both fields `unknown` silently. A partial result with an honest note beats a blank.
A script with unknown q1_family will never appear in synthesis counts, architecture map verdicts,
or lever evidence — that is silent data loss.
