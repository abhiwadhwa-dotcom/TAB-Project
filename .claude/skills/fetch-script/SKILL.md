---
name: fetch-script
description: Fetch a single TAB script from Google Drive (no cache), run layered base detection, and report Q1 boundary. Use for inspecting a specific script before adding it to a pair, or when check-merges flags a script for manual review.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> Operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv`. Permitted sources: `beat_evaluator/tools/`, `beat_evaluator/data/`, and the `TAB Final Script Data` CSV. Base detection must come from `detect_bases` on the fetched text — never from diagnostic metadata.

# fetch-script — Fetch and Inspect Single Script

**Usage:** `/fetch-script SCRIPT_CODE`

Fetches the script from Google Drive using the link in the TAB Final Script Data CSV,
runs layered base detection, and reports Q1 boundary. Does **not** write to disk.

---

## Step 1 — Look up Drive link from CSV

```python
import csv
from pathlib import Path

code = 'SCRIPT_CODE'  # replace with actual code
csv_path = next(Path('beat_evaluator/data').glob('TAB Final Script Data*.csv'))
meta = None

with open(csv_path, encoding='utf-8') as f:
    for row in csv.DictReader(f):
        if row.get('Script Codes', '').strip() == code:
            meta = {
                'link': row.get('Script Links', '').strip(),
                'length': row.get('Length', '').strip(),
                'cpi': row.get('Cost per Install', '').strip(),
            }
            break

if meta is None:
    print(f"ERROR: {code} not found in CSV.")
elif meta['length'] == 'Short':
    print(f"EXCLUDED: {code} is a Short asset — out of scope for Phase 1.")
elif not meta['link']:
    print(f"ERROR: {code} has no Drive link in CSV.")
else:
    print(f"{code}: length={meta['length']} | CPI={meta['cpi']} | link={meta['link'][:60]}")
```

If excluded or no link: stop and report. Do not proceed.

---

## Step 2 — Fetch from Drive

Extract file ID from the link:
- `https://drive.google.com/open?id=FILE_ID` → FILE_ID
- `https://docs.google.com/document/d/FILE_ID/edit` → FILE_ID

Fetch via `mcp__claude_ai_Google_Drive__read_file_content`.

Store content as `raw` (in-memory string). Report character count.

---

## Step 3 — Run layered base detection

```python
import re, sys
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base_layered, PROBES, SCOPE_BASES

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
            results.append(cleaned[:700])
    return results

ps_blocks = extract_ps_blocks(raw)
body = strip_sluglines(strip_ps_sections(raw))
total = len(body)

base_id, merge_pos, match_counts, flags, tier = detect_base_layered(body)
# If 'unknown': check merge_detection_overrides.md before asking the user (see Step 4)

q1_pct = round(100 * merge_pos / total, 1) if merge_pos is not None else None
q1_preview = body[:merge_pos].strip()[-200:] if merge_pos else body[:200]
merge_scene = body[merge_pos:merge_pos+200].strip().split('\n')[0] if merge_pos else 'NOT DETECTED'
tier_label = f"Tier {tier}" if tier > 0 else "Tier 0 (manual override)"

print(f"\nBase: {base_id.upper()} ({tier_label})")
print(f"Q1%: {q1_pct}% | In Phase 1 scope: {base_id in SCOPE_BASES}")
print(f"Merge scene: {merge_scene[:150]}")
print(f"Q1 preview (last 200 chars before merge): {q1_preview}")
print(f"Conflicts: {[b for b in match_counts if b != base_id]}")
print(f"Flags: {flags}")
print(f"\nPS sections ({len(ps_blocks)} found):")
for i, ps in enumerate(ps_blocks, 1):
    print(f"  PS {i}: {ps[:300]}")

# For anomalous Q1% or NOT_DETECTED: show all probe hits
if q1_pct is None or (q1_pct is not None and (q1_pct > 40 or q1_pct < 5)):
    body_lower = body.lower()
    print(f"\nProbe hits (for anomaly diagnosis):")
    for base_name, probe_groups in PROBES.items():
        all_p = probe_groups.get('early', []) + probe_groups.get('any', []) + probe_groups.get('pov_variant', [])
        for p in all_p:
            pos = body_lower.find(p)
            if pos >= 0:
                pct = round(100 * pos / total, 1)
                print(f"  {base_name}: {pct}% — \"{p}\" → \"{body[pos:pos+80].strip()}\"")
```

---

## Step 4 — Report and confirm

| Field | Value |
|-------|-------|
| Script | `{CODE}` |
| Base detected | (base name + tier) |
| In Phase 1 scope | Yes / No |
| Q1% | X% |
| Q1 preview | "last ~200 chars of Q1 body" |
| Merge scene | "first line of base body" |
| PS blocks | N found |
| Conflicts | (list or "none") |
| Flags | (list or "none") |

Then:
**"Does this merge point look correct? Reply 'yes' to proceed, or tell me where the base actually starts."**

**If base = UNKNOWN:** flag explicitly. Show probe hits. Ask for merge point text.
**If user provides merge text:** record in `beat_evaluator/model/merge_detection_overrides.md` (same format as check-merges).
**If out of scope (Short or MTVA):** state clearly and stop.
