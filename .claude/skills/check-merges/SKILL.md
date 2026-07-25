---
name: check-merges
description: Bulk pre-session merge detection. Reads scripts directly from Google Drive (no cache), pre-filters shorts and MTVA, runs layered base detection, presents a confirmation table with Q1 preview before any beat-pair work starts.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> This skill operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv`. Permitted sources: `beat_evaluator/tools/`, `beat_evaluator/model/merge_detection_overrides.md`, and the `TAB Final Script Data` CSV. Base assignment must come from `detect_bases` running on fetched script text — never from any diagnostic metadata.

# check-merges — Bulk Merge Point Confirmation

**Usage:** `/check-merges WINNER1 LOSER1 WINNER2 LOSER2 ...`

Codes in pair order: (winner, loser, winner, loser...). Pair N = (codes[2N], codes[2N+1]).

Run ONCE at session start. One confirmation table. One "confirmed." Then proceed to beat-pair without re-confirming.

**Phase 1 scope:** FITP, ROF, Extended ROF, Mating Ball only. Shorts and MTVA are excluded at Step 0.

---

## Step 0 — Pre-filter from CSV

Load metadata and apply exclusions before fetching anything.

```python
import csv, re
from pathlib import Path

codes_raw = [CODE1, CODE2, ...]  # replace with actual codes from arguments

csv_path = next(Path('beat_evaluator/data').glob('TAB Final Script Data*.csv'))
meta = {}
excluded = []

with open(csv_path, encoding='utf-8') as f:
    for row in csv.DictReader(f):
        code = row.get('Script Codes', '').strip()
        if code not in codes_raw or code in meta:
            continue
        length = row.get('Length', '').strip()
        cpi_raw = row.get('Cost per Install', '').replace('$','').replace(',','').strip()
        spend_raw = row.get('Amount spent (USD)', '').replace('$','').replace(',','').strip()
        link = row.get('Script Links', '').strip()
        try:
            meta[code] = {
                'cpi': float(cpi_raw), 'spend': float(spend_raw),
                'link': link, 'length': length,
            }
        except:
            meta[code] = {'cpi': None, 'spend': None, 'link': link, 'length': length}

# Exclude Short scripts
for code in codes_raw:
    if meta.get(code, {}).get('length') == 'Short':
        excluded.append((code, 'Short — out of scope for Phase 1'))

in_scope = [c for c in codes_raw if c not in [e[0] for e in excluded]]

# Rebuild pairs from in-scope codes only
pairs = []
for i in range(0, len(in_scope) - 1, 2):
    pairs.append((in_scope[i], in_scope[i+1]))

print("=== Pre-filter results ===")
if excluded:
    for code, reason in excluded:
        print(f"  EXCLUDED {code}: {reason}")
print(f"In-scope codes: {in_scope}")
print(f"Pairs to analyze: {len(pairs)}")
for i, (w, l) in enumerate(pairs, 1):
    wm, lm = meta.get(w, {}), meta.get(l, {})
    if wm.get('cpi') and lm.get('cpi'):
        contrast = round(lm['cpi'] / wm['cpi'], 1)
        print(f"  Pair {i}: {w} (${wm['cpi']:.2f}) vs {l} (${lm['cpi']:.2f}) — contrast {contrast}x")
    else:
        print(f"  Pair {i}: {w} vs {l} — CPI lookup failed")
```

Report exclusions clearly before proceeding.

---

## Step 1 — Fetch scripts from Drive (in-memory, no cache)

For each in-scope code:
1. Get its Drive link from `meta[code]['link']`
2. If link is blank: stop and report — do not guess
3. Extract file ID:
   - `https://drive.google.com/open?id=FILE_ID` → FILE_ID
   - `https://docs.google.com/document/d/FILE_ID/edit` → FILE_ID
4. Fetch via `mcp__claude_ai_Google_Drive__read_file_content`
5. Store raw content in a dict: `scripts[code] = raw_content`
6. Report: `Fetched {CODE} ({char_count:,} chars)`

Do **not** write files to disk. Content lives in `scripts` dict for the rest of this session's processing.

After fetching all, report one-line summary:
> "Fetched N scripts. Total chars: ~X."

---

## Step 2 — Run layered base detection

Run detection on all in-scope scripts:

```python
import re, sys
from pathlib import Path
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base_layered, SCOPE_BASES, OUT_OF_SCOPE_BASES

def strip_sluglines(text):
    return re.sub(r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]', '', text, flags=re.IGNORECASE)

def strip_ps_sections(text):
    match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', text, re.IGNORECASE)
    return text[match.end():] if match else text

def extract_ps_blocks(raw):
    script_match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', raw, re.IGNORECASE)
    pre_script = raw[:script_match.start()] if script_match else raw[:4000]
    blocks = re.split(r'\n\s*\*{0,2}PS\s*[0-9]+[:.]\*{0,2}', pre_script, flags=re.IGNORECASE)
    results = []
    for b in blocks[1:]:
        cleaned = re.sub(r'[\s\*]+', ' ', b.strip()).strip()
        if len(cleaned) > 50:
            results.append(cleaned[:500])
    return results

detection = {}

for code in in_scope:
    raw = scripts[code]  # in-memory from Step 1
    ps_blocks = extract_ps_blocks(raw)
    body = strip_sluglines(strip_ps_sections(raw))
    total = len(body)

    base_id, merge_pos, match_counts, flags, tier = detect_base_layered(body)

    q1_pct = round(100 * merge_pos / total, 1) if merge_pos is not None else None
    q1_preview = body[:merge_pos].strip()[-120:] if merge_pos else ''  # last 120 chars before merge
    merge_scene = body[merge_pos:merge_pos+200].strip().split('\n')[0] if merge_pos else 'NOT DETECTED'
    conflicts = [b for b in match_counts if b != base_id]

    anomalies = []
    if base_id == 'unknown':
        anomalies.append('NOT_DETECTED')
    elif base_id in OUT_OF_SCOPE_BASES:
        anomalies.append(f'OUT_OF_SCOPE:{base_id.upper()}')
    elif q1_pct is not None and q1_pct > 40:
        anomalies.append('Q1>40%')
    elif q1_pct is not None and q1_pct < 5:
        anomalies.append('Q1<5%')
    if conflicts:
        anomalies.append(f'CONFLICT:{conflicts}')
    if tier == 2:
        anomalies.append('TIER2:pov_variant')
    if tier == 3 and base_id != 'unknown':
        anomalies.append('TIER3:beat_event — verify merge scene')

    detection[code] = {
        'base': base_id, 'q1_pct': q1_pct, 'q1_preview': q1_preview,
        'merge_scene': merge_scene[:120], 'ps_count': len(ps_blocks),
        'conflicts': conflicts, 'anomalies': anomalies, 'tier': tier,
        'in_scope': base_id in SCOPE_BASES,
    }
    tier_label = f"T{tier}" if isinstance(tier, int) else str(tier)
    print(f"{code} | {base_id.upper()} ({tier_label}) | Q1={q1_pct}% | anomalies={anomalies}")
```

**Tier 3 — Beat-sequence comparison (for any code still 'unknown' after the loop):**

For each script where `detection[code]['base'] == 'unknown'`:

1. Read the script body (already in `scripts[code]`)
2. Load the known base beat sequences: `from detect_bases import BEAT_SEQUENCES`
3. Extract beats from the first ~40% of the script body (the Q1 + early base section) — use the same 3-column format: **What happens / Underlying emotion / Listener state**
4. Compare your extracted beats against each base's `BEAT_SEQUENCES` entry
5. Identify the closest match: which base's scene sequence does this script most resemble?
6. If confident (2+ beats clearly match one base): assign that base, set tier='T3', flag `beat_sequence_detection` and `verify_merge_scene`
7. If ambiguous (beats match multiple bases or nothing clearly): leave as 'unknown', proceed to override check below

This is a qualitative judgment call — you are reading the story events and matching them to the known scene fingerprints, not doing substring search.

After Tier 3, apply manual overrides ONLY for scripts still 'unknown':

```python
import re
from pathlib import Path

override_path = Path('beat_evaluator/model/merge_detection_overrides.md')
if override_path.exists():
    text = override_path.read_text(encoding='utf-8')
    override_map = {}
    for m in re.finditer(r'\|\s*(\w+)\s*\|\s*(\w+)\s*\|\s*(.+?)\s*\|', text):
        override_map[m.group(1).strip()] = {'base': m.group(2).strip(), 'merge_text': m.group(3).strip()}

    for code, d in detection.items():
        if d['base'] != 'unknown':
            continue  # Only apply override if all 3 tiers failed
        if code not in override_map:
            continue
        ov = override_map[code]
        body = strip_sluglines(strip_ps_sections(scripts[code]))
        pos = body.lower().find(ov['merge_text'].lower())
        if pos >= 0:
            total = len(body)
            d['base'] = ov['base']
            d['merge_pos'] = pos
            d['q1_pct'] = round(100 * pos / total, 1)
            d['q1_preview'] = body[:pos].strip()[-120:]
            d['merge_scene'] = body[pos:pos+200].strip().split('\n')[0][:120]
            d['tier'] = 'override'
            d['anomalies'] = [a for a in d['anomalies'] if a != 'NOT_DETECTED']
            d['in_scope'] = ov['base'] in SCOPE_BASES
            print(f"Override applied: {code} → base={ov['base']} | Q1={d['q1_pct']}%")
        else:
            d['anomalies'].append('OVERRIDE_MISS')
            print(f"Override MISS: {code} — text not found in body")
```

Scripts still showing 'unknown' after this block have no override entry — they go to the user fallback in Step 4.

---

## Step 3 — Present confirmation table grouped by pair

For each pair, output a header + two-row table:

---

**Pair N — WINNER ($X.XX) vs LOSER ($X.XX) — CPI contrast: Y.Yx**

| Script | Role | Base | Tier | Q1% | Q1 preview (last ~120 chars before merge) | Merge scene (first line of base) | Flags |
|--------|------|------|------|-----|-------------------------------------------|----------------------------------|-------|
| WINNER | Winner | ROF | T1 | 22.6% | "...she clung to the letter, knowing it held the truth about her mother" | "jeweled hand cracked across..." | — |
| LOSER  | Loser  | ROF | T1 | 31.4% | "...she had searched every drawer, desperate to find it before dawn" | "jeweled hand cracked across..." | — |

Then one of:
- ✅ **Base match — ready for `/beat-pair`**
- ⚠️ **BASE MISMATCH — winner={base}, loser={base}. This pair cannot be analyzed.**
- ⛔ **OUT OF SCOPE — {CODE} detected as MTVA. Replace before proceeding.**
- ❓ **NOT DETECTED — {CODE} could not be matched to any base. See Step 5.**

**Q1 preview interpretation:** Both previews should describe the same concept (same setting, same emotional hook). If the previews look different, the pair likely has a concept mismatch — flag it now before running beat-pair.

Flag any anomaly in the Flags column with ⚠️:
- `Q1>40%` — merge very late, likely wrong
- `Q1<5%` — merge very early, likely wrong
- `CONFLICT:[bases]` — multiple bases matched
- `NOT_DETECTED` — no probe matched
- `TIER2` — POV-variant detection (review merge scene carefully)

---

## Step 4 — Handle still-UNKNOWN scripts (if any)

Scripts still 'unknown' after Tier 1, Tier 2, Tier 3 (beat comparison), and the override check.
Run a Tier 1+2 probe diagnostic to show what partial hits exist, then show the body start:

```python
from detect_bases import PROBES

for code, d in detection.items():
    if d['base'] != 'unknown':
        continue
    body = strip_sluglines(strip_ps_sections(scripts[code]))
    body_lower = body.lower()
    print(f"\n{code} — all tiers + override failed. Probe hits (Tier 1+2 only):")
    any_hit = False
    for base_name, probe_groups in PROBES.items():
        all_probes = probe_groups.get('early', []) + probe_groups.get('any', []) + probe_groups.get('pov_variant', [])
        for p in all_probes:
            pos = body_lower.find(p)
            if pos >= 0:
                pct = round(100 * pos / len(body), 1)
                print(f"  {base_name}: {pct}% — \"{p}\" → \"{body[pos:pos+80].strip()}\"")
                any_hit = True
    if not any_hit:
        print("  No probe hits at all. Body start:")
        print(f"  {body[:400].strip()}")
```

Then for each still-UNKNOWN, write:

> **"{CODE} could not be auto-detected (all 3 tiers failed, no override). Where does the Q1 end and the base begin? Paste the first distinctive line of the base body. I'll record it as a manual override."**

Wait for user input. When the user provides the text:
1. Append to `beat_evaluator/model/merge_detection_overrides.md`
2. Apply the override inline to update the detection dict
3. Update the confirmation table for that code only

---

## Step 5 — Session health summary

```
Session health:
  ✅ Clean pairs ready: [Pair N, ...]
  ⚠️  Base mismatches (cannot run): [Pair N — winner_base vs loser_base]
  ⛔ Out of scope: [CODE — MTVA / Short]
  ❓ Still undetected: [CODE — reason]
  📊 Contrast range: Xx – Xx
```

---

## Step 6 — Confirmation gate

Write this exact line and stop:

**"Merge points and Q1 previews shown above. Any corrections? If all clean pairs look right, reply 'confirmed' and I'll proceed with beat-pair analysis."**

Stop. Do not proceed until the user replies.

**If user confirms:** proceed to `/beat-pair` for all clean pairs. No further merge confirmation needed this session. Pass the `scripts` dict content (or re-fetch) to each beat-pair call.

**If user corrects a merge point:** note the corrected text, re-detect, update the table for that script only. Then re-ask for confirmation.

**If a base mismatch or NOT_DETECTED is unresolved:** skip that pair. Do not run `/beat-pair` for it.

---

## merge_detection_overrides.md format

When recording a manual override, append to `beat_evaluator/model/merge_detection_overrides.md`:

```markdown
| CODE | base_id | merge_text |
|------|---------|------------|
| RCPI3978 | fitp | The iris of her left eye was violet |
```

Commit: `git add beat_evaluator/model/merge_detection_overrides.md && git commit -m "data: merge override — CODE base_id"`
