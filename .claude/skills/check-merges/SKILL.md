---
name: check-merges
description: Bulk pre-session merge detection across multiple scripts. Shows one confirmation table before any beat-pair work starts. Use at the start of any session with 2+ pairs planned.
---

> **TOOL BOUNDARY — DO NOT CROSS**
> This skill operates entirely within `beat_evaluator/`. Do NOT read from `diagnostic/` or `data/status.csv` for any reason during this task. Permitted sources: `beat_evaluator/data/script_cache/`, `beat_evaluator/tools/`, and the `TAB Final Script Data` CSV. Base assignment must come from `detect_bases` on the actual script text — never from base_id or any diagnostic metadata.

# check-merges — Bulk Merge Point Confirmation

Triggered when the user types `/check-merges` or asks to confirm merge points before starting pair analysis.

**Usage:** `/check-merges CODE1 CODE2 CODE3 ...`

Run this ONCE at the start of a session before any `/beat-pair` calls.
One confirmation table. One "yes." Then proceed to pair analysis without re-confirming.

---

## Step 1 — Verify all scripts are cached

Check `beat_evaluator/data/script_cache/` for each code. If any are missing, list them and stop:
> "The following scripts are not in cache: [LIST]. Run `/fetch-script CODE DRIVE_LINK` for each before proceeding."

Do not proceed until all codes are cached.

---

## Step 2 — Run bulk detection

Run this Python block:

```python
import re, sys
from pathlib import Path
sys.path.insert(0, 'beat_evaluator/tools')
from detect_bases import detect_base

def strip_sluglines(text):
    # Removes [Exterior ...] / [Interior ...] production notes
    return re.sub(r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]', '', text, flags=re.IGNORECASE)

def strip_ps_sections(text):
    # Returns only content after the "Script:" header (strips PS blocks above it)
    match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', text, re.IGNORECASE)
    return text[match.end():] if match else text

def extract_ps_blocks(raw):
    # Extracts PS 1, PS 2, etc. from the pre-Script section
    script_match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', raw, re.IGNORECASE)
    pre_script = raw[:script_match.start()] if script_match else raw[:4000]
    blocks = re.split(r'\n\s*\*{0,2}PS\s*[0-9]+[:.]\*{0,2}', pre_script, flags=re.IGNORECASE)
    results = []
    for b in blocks[1:]:
        cleaned = re.sub(r'[\s\*]+', ' ', b.strip()).strip()
        if len(cleaned) > 50:
            results.append(cleaned[:500])
    return results

codes = [CODE1, CODE2, ...]  # replace with actual codes from arguments
results = []

for code in codes:
    raw = Path(f'beat_evaluator/data/script_cache/{code}.txt').read_text(encoding='utf-8')
    ps_blocks = extract_ps_blocks(raw)
    body = strip_sluglines(strip_ps_sections(raw))
    base_id, merge_pos, match_counts, flags = detect_base(body)
    total = len(body)
    q1_pct = round(100 * merge_pos / total, 1) if merge_pos else None
    merge_scene = body[merge_pos:merge_pos+200].strip().split('\n')[0] if merge_pos else 'NOT DETECTED'
    conflicts = [b for b in match_counts if b != base_id]
    anomaly = (q1_pct is not None and q1_pct > 40) or bool(conflicts) or merge_pos is None
    results.append({
        'code': code, 'base': base_id.upper(), 'q1_pct': q1_pct,
        'merge_scene': merge_scene[:100], 'conflicts': conflicts,
        'ps_count': len(ps_blocks), 'anomaly': anomaly
    })
    print(f"{code} | {base_id.upper()} | Q1={q1_pct}% | conflicts={conflicts} | PS={len(ps_blocks)} | anomaly={anomaly}")
    print(f'  Merge: "{merge_scene[:110]}"')
    print(f'  Sluglines: stripped | PS blocks: {len(ps_blocks)} extracted')
    print()
```

---

## Step 3 — Present confirmation table

Format the results as a markdown table:

| Script | Base | Q1% | PS blocks | Merge scene (first line of base body) | Flag |
|--------|------|-----|-----------|---------------------------------------|------|
| RCPIXXXX | ROF | 22.6% | 2 | "jeweled hand cracked across..." | — |
| RCPIXXXX | FITP | 13.4% | 3 | "she found herself chained..." | — |
| RCPIXXXX | ROF | 47.2% | 1 | "..." | ⚠️ Q1>40% |

Mark any anomaly with ⚠️:
- Q1% > 40% — merge detected very late, likely wrong
- Q1% < 5% — merge detected very early, likely wrong
- Base conflicts — multiple bases matched, pick may be wrong
- NOT DETECTED — no probe matched at all

---

## Step 4 — Ask for confirmation

Write this exact line:
**"Please confirm the merge points above are correct. Any corrections? If all good, reply 'confirmed' and I'll proceed with pair analysis."**

Stop. Do not proceed until the user replies.

**If user confirms:** proceed to `/beat-pair` calls, no further merge confirmation needed this session.

**If user corrects a merge point:** note the corrected position (user will specify the text or % where the base actually starts). Use that corrected boundary when extracting Q1 for the affected script in `/beat-pair`. Record the correction in the beat-pair output.
