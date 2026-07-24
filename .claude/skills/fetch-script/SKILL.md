---
name: fetch-script
description: Fetch a TAB script from Google Drive, save to cache, run base detection, and report Q1 boundary. Use before beat-pair whenever a script isn't already in beat_evaluator/data/script_cache/.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> This skill operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv` for any reason during this task. Permitted sources: `beat_evaluator/data/`, `beat_evaluator/tools/`, and the `TAB Final Script Data` CSV. Base detection must come from `detect_bases` running on the fetched script — never from base_id in status.csv.

# fetch-script — Fetch, Cache, and Detect Base

Triggered when the user types `/fetch-script` or provides a Google Drive link + RCPI code
and asks you to fetch the script.

**Usage:** `/fetch-script RCPI_CODE DRIVE_LINK`

---

## Step 1 — Fetch from Google Drive

Use the Google Drive MCP tool (`mcp__claude_ai_Google_Drive__read_file_content`) to read
the file at the provided link. Extract the file ID from the URL:
- `https://drive.google.com/open?id=FILE_ID` → use FILE_ID
- `https://docs.google.com/document/d/FILE_ID/edit` → use FILE_ID

Read the full content as plain text.

## Step 2 — Save to cache

Write the raw content to: `beat_evaluator/data/script_cache/{RCPI_CODE}.txt`

Confirm the save (character count).

## Step 3 — Run base detection

Execute this Python block:

```python
import re, sys
from pathlib import Path
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base, PROBES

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

code = '{RCPI_CODE}'
raw = Path(f'beat_evaluator/data/script_cache/{code}.txt').read_text(encoding='utf-8')
ps_blocks = extract_ps_blocks(raw)
body = strip_sluglines(strip_ps_sections(raw))
base_id, merge_pos, match_counts, flags = detect_base(body)
total = len(body)
q1_pct = round(100 * merge_pos / total, 1) if merge_pos else None
merge_scene = body[merge_pos:merge_pos+200].strip().split('\n')[0] if merge_pos else 'NOT DETECTED'

print(f"Base: {base_id.upper()} | Q1={q1_pct}% | Conflicts: {[b for b in match_counts if b!=base_id]}")
print(f"Merge scene: {merge_scene[:150]}")
print(f"Body: {total:,} chars | Q1: {(merge_pos or 0):,} chars")
print(f"\nPS sections ({len(ps_blocks)} found):")
for i, ps in enumerate(ps_blocks, 1):
    print(f"  PS {i}: {ps[:300]}")
```

## Step 4 — Report and confirm

Present the results as a table, then ask for explicit confirmation. This is the moment
of first uncertainty — always confirm here, regardless of whether the detection looks clean.

**Output table:**

| Field | Value |
|-------|-------|
| Script | `{RCPI_CODE}` |
| Cached at | `beat_evaluator/data/script_cache/{RCPI_CODE}.txt` |
| Base detected | (base name) |
| Q1% | X% |
| Merge scene | "first line of base body — where Q1 hands off" |
| PS blocks found | N (auto-extracted from pre-Script section) |
| Sluglines | stripped ✓ |
| Conflicts | (list or "none") |

**PS blocks** (each on its own line, first 300 chars):
> PS 1: "..."
> PS 2: "..."

Then write this exact line and stop:
**"Does this merge point look correct? Reply 'yes' to cache this and proceed, or tell me where the base actually starts."**

**If base = UNKNOWN:** flag it explicitly. Do not force a match.

**If Q1% > 40% or < 5%:** show all probe hit positions (each probe, position %, and
surrounding text) so the user can identify the correct merge point.

## Rules

- Always check all 6 bases (FITP, ROF, Extended ROF, Mating Ball, MTVA, Short FITP+Buried Alive).
  Never assume FITP or ROF just because they're most common.
- Always show the merge scene text — not just the percentage. The text is how the user
  confirms the detection is correct.
- If the file already exists in cache, warn the user before overwriting.
