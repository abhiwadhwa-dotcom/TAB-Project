---
name: q1-family-lookup
description: Look up a script's Q1 family from the TAB Way Fwd sheets, and determine base_id from tail signature. Two separate protocols — sheets for family only, script tail for base. Use whenever q1_family or base_id is blank or unknown. Always run before asking the user.
---

# Q1 Family + Base Lookup — Mechanical Protocol

Two completely separate lookups. **Never use the tracker sheets to determine base_id.**

| What you need | Where to look |
|---|---|
| `q1_family` | TAB Way Fwd sheets (Step 2) |
| `base_id` | Script tail — match against `model/base_architectures.md` (Step 3) |

---

## STEP 1 — Fast path: check q1_family_mapping.json

```bash
python3 -c "
import json
with open('data/q1_family_mapping.json') as f:
    data = json.load(f)
match = next((d for d in data if d['script_code'] == 'RCPIXXXX'), None)
print(match)
"
```

If `q1_family != 'unknown'` AND `base_id != 'unknown'` → use both. Done.

If either is missing or `unknown` → proceed to the relevant step below.

---

## STEP 2 — Q1 FAMILY: search both sheets in parallel

```bash
SCRIPT="RCPIXXXX"
grep -n "$SCRIPT" "raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv"
grep -n "$SCRIPT" "raw/WW CPI - Experiment Tracker - TAB New Base Way Fwd.csv"
```

Once you have line numbers, read ±8 lines around each match:

```bash
sed -n 'NNN,MMM p' "raw/WW CPI - Experiment Tracker - TAB - Way Fwd.csv"
```

**The Track Name in the surrounding block (column 3) is the Q1 family name.**
The NCPI/RCPI reference in the same block is the parent asset — useful for cross-checking
sibling scripts, but **NOT** for determining base_id.

> **Warning:** One TAB row can list scripts from multiple bases. The track tells you the
> Q1 concept only. A single track may have fitp variants AND extended_rof variants listed
> together. Do not read base from this data.

### Normalization table: TAB track name → canonical `q1_family`

| TAB Sheet Track Name | Canonical `q1_family` |
|---|---|
| Marrying to Vicious Alpha | `MTVA` |
| CBF (any CBF track) | `CBF` |
| Wolfering Heights / Wolfering Heights Merge | `Wolfering Heights` |
| Cassendra's Prophecy | `Cassendra's Prophecy` |
| TAB_TheLycrarianMerge | `The_Lycarian` |
| WELL | `WELL` |
| Wine Draught | `Wine Draught` |
| Waterfall / Waterfall Short Promo Merge | `Waterfall` |
| Chopped / Pack Trial / Luna Trial variant | `Pack_Trial` |
| Snake Eyes / Crystal Wolf | `Crystal_Wolf` |
| Beta Gesserit / Beta Gasserite | `Diadom` |
| Magic Well Merge | `Magic_Mirror` |
| Painting | `Cinderluna_Wolfless` |
| Damon's Attic | `Damon's Attic` |
| Rogue Witch Merge | `Rogue_Witch` |
| Powerless Pet | `Broken_Prophecy` |
| Marcy POV | `Marcy_POV` |
| Talia Left for Wolves / Rejection | `Talia_Exile` |
| Last Unmated Omega Merge / Elder's Test | `Cinderluna` |
| Match Maker / Matchmaker | `Matchmaker` |
| Damon's Dream (any variant) | `Damon's Dream` |
| Release the Rogue | `Release the Rogue` |
| Twolfth Night / Twolf Night | `Twolf_Night` |
| Damon Wolf Vision / Dream Wolf | `Damon_Wolf_Vision` |

**Normalization rules:**
- Strip "Merge", "Short Promo Merge", "with ROF Base", "with FITP" suffixes
- Strip "TAB_", "US_The Alpha's Bride_" prefixes  
- Strip "GT###" / "NCPI###" references
- Keep the core concept name
- When ambiguous: check sibling scripts' `q1_family` in status.csv

**Keep base-separate families separate.** If a Q1 concept like `Pack_Trial` or `Damon's Attic`
appears on both fitp and extended_rof, those are distinct architectural rows in
`q1_architecture_map.md` and remain separate entries. Do NOT collapse them into one.

---

## STEP 3 — BASE ID: read the script tail

**Read `model/base_architectures.md` first if you haven't already this session.**

The base is defined by the tail/ending of the script — NOT by word count, NOT by when
Edward or Marcy first appears, NOT by anything in the tracker sheets.

```bash
python3 -c "
import csv
with open('raw/TAB_Phase2_259_Scripts__Scripts.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Script Code'] == 'RCPIXXXX':
            body = row.get('Script Body', '')
            print('=== LAST 2000 CHARS (tail) ===')
            print(body[-2000:])
            break
"
```

### Tail signature matching (from `model/base_architectures.md`)

**`fitp`** — ending is the war-freeze cliffhanger:
- `"WHERE IS MY MATE?!"` — the definitive fitp closing line
- Preceded by: Edward `"How dare you! This is war!"`, Damon snaps Marcy's wrist,
  George/Caden/Maya in the scene, Talia crawling away bloodied
- Merge anchor (Q1 ends here, base begins): `"alpha edward what can i do for you"` /
  `"is this what being dead is like"` / `"marcy reaches forward and claps the back of my neck"`

**`rof`** — ending is the envelope-revelation cliffhanger:
- `"I know why your wolf won't awaken"` — the definitive rof closing line
- Preceded by: attic rescue / wrist-lick, Nora subplot, wine closet, kitchen/fridge encounter,
  Damon tracks scent, mother's necklace + letter, Caden/Maya beta scene
- Merge anchor: `"scared the soul out of her"`

**`extended_rof`** — ending is the soft hand-extend (LOSING cliffhanger per CLAUDE.md):
- `"Let me prove it to you"` — Damon extends hand, palm up
- Followed by a calm leave-together denouement (Damon and betas depart Red Moon;
  Edward gives Marcy "one week")
- Shares rof machinery (attic, Nora, wrist-lick, Caden/Maya, Edward office, Marcy strip)
  but DIFFERENT ending
- Note: extended_rof's ending is the ROF base's natural resting point — it is the
  losing cliffhanger pattern

**`mtva`** — own base, own ending. Scripts RCPI2057/2068/2248/2020 — forced marriage
ceremony opening, no standard rof/fitp/extended_rof tail. Confirm by checking for
ceremony hall setting + Elder's vows + no war-freeze and no envelope-reveal ending.

**`broken_prophecy_reveal`** — provisional separate base (RCPI3798 only so far).
Distinct from standard fitp/rof/extended_rof — verify by reading the tail.

**`none_q1_short`** — short promo assets (Length=Short/NCPI). No 12-lens coding.

### When the tail is atypical / doesn't match any signature:
Set `base_id = 'unknown'` and add a note: `"Tail does not match any known base signature — [describe what the tail contains]. Needs human confirmation."` Do NOT guess.

---

## STEP 4 — Cross-check against status.csv (mandatory)

**status.csv is the source of truth.** Before writing any base_id to the JSON:

```bash
python3 -c "
import csv
with open('data/status.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['script_code'] == 'RCPIXXXX':
            print('status.csv base_id:', row['base_id'])
            break
"
```

- If status.csv has a confirmed base → use it, regardless of what the tail read suggests.
  If they conflict, the tail read may have been wrong — investigate, don't override.
- If status.csv has `''` or `'unknown'` → your tail-read is the best available source.
  Record it with confidence level.

---

## STEP 5 — Update both files (mandatory, same session)

**A. `data/q1_family_mapping.json`** — update `q1_family`, `base_id`, and `opening_device`.
For the `notes` field: always state HOW the base was determined:
```json
{
  "script_code": "RCPIXXXX",
  "q1_family": "Family Name",
  "base_id": "fitp",
  "opening_device": "Family_Name_or_opening_device",
  "confidence": "high|medium|low",
  "notes": "q1_family: TAB Way Fwd Track39 [Track Name]. base_id: fitp CONFIRMED by tail — 'WHERE IS MY MATE?!' war-freeze ending per base_architectures.md."
}
```

**B. `data/status.csv`** — update `q1_family` and `base_id` if blank or `unknown`.

Q1 FAMILY CASCADE RULE (CLAUDE.md): when `q1_family` is assigned, four docs must be
updated in the same session — status.csv, backfill_tracker.md, q1_architecture_map.md,
lens_levers.md. This skill handles the JSON and status.csv; the coder handles the rest
at coding time.

---

## STEP 6 — If still unresolvable

Only then ask the user. State:
> "I searched both TAB Way Fwd sheets for the Q1 family and found [result]. I read the script
> tail for the base and [describe what the tail contains — why it doesn't match any signature].
> Can you confirm [family / base / both]?"

Never leave both fields `unknown` silently. A partial result with an honest note beats a blank.
