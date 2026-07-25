#!/usr/bin/env python3
"""
Generate Beat Evaluator script inventory.

Outputs: beat_evaluator/data/inventory.json

Rules:
- RCPI Long  → Pending (or Done if in pairs 1-10)
- RCPI Short → SKIP (Short)
- NCPI any   → SKIP (Other IP)
- Malformed  → SKIP (Malformed)
- Deduplicates by Script Code (first row wins)
- Base + Q1% populated for done scripts from hardcoded pair data
- For pending scripts: base/Q1% attempted from local cache via detect_bases
"""

import csv, sys, json, re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from detect_bases import detect_base_layered, SCOPE_BASES

# ── Known data from beat_learnings.md (pairs 1-10) ───────────────────────────
# JUN251355 (Pair 1 winner) omitted — not in RCPI dataset

PAIR_DATA = {
    'RCPI6994': {'base': 'rof',  'q1_pct': 18.2, 'pairs': [(1, 'Loser'), (5, 'Loser')]},
    'RCPI3793': {'base': 'fitp', 'q1_pct': 13.4, 'pairs': [(2, 'Winner')]},
    'RCPI3399': {'base': 'fitp', 'q1_pct': 28.7, 'pairs': [(2, 'Loser')]},
    'RCPI4488': {'base': 'fitp', 'q1_pct': 13.8, 'pairs': [(3, 'Winner')]},
    'RCPI3862': {'base': 'fitp', 'q1_pct': 18.1, 'pairs': [(3, 'Loser')]},
    'RCPI5761': {'base': 'fitp', 'q1_pct': 28.1, 'pairs': [(4, 'Winner')]},
    'RCPI5564': {'base': 'fitp', 'q1_pct': 46.0, 'pairs': [(4, 'Loser')]},
    'RCPI7000': {'base': 'rof',  'q1_pct': 24.0, 'pairs': [(5, 'Winner')]},
    'RCPI3251': {'base': 'rof',  'q1_pct': 20.8, 'pairs': [(6, 'Winner')]},
    'RCPI3191': {'base': 'rof',  'q1_pct': 22.6, 'pairs': [(6, 'Loser')]},
    'RCPI2325': {'base': 'rof',  'q1_pct':  0.4, 'pairs': [(7, 'Winner')]},
    'RCPI5954': {'base': 'rof',  'q1_pct': 16.7, 'pairs': [(7, 'Loser'), (10, 'Loser')]},
    'RCPI6240': {'base': 'rof',  'q1_pct': 32.7, 'pairs': [(8, 'Loser')]},
    'RCPI2246': {'base': 'rof',  'q1_pct':  0.3, 'pairs': [(9, 'Winner')]},
    'RCPI3256': {'base': 'rof',  'q1_pct': 17.9, 'pairs': [(10, 'Winner')]},
}

# ── Helpers ───────────────────────────────────────────────────────────────────

def strip_sluglines(text):
    return re.sub(r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]', '', text, flags=re.IGNORECASE)

def strip_ps_sections(text):
    match = re.search(r'\*{0,2}(?:BASE\s+)?Script:\*{0,2}', text, re.IGNORECASE)
    return text[match.end():] if match else text

def detect_from_cache(code):
    cache_dir = Path('beat_evaluator/data/script_cache')
    candidate = cache_dir / f'{code}.txt'
    if not candidate.exists():
        return None, None
    raw = candidate.read_text(encoding='utf-8', errors='ignore')
    body = strip_sluglines(strip_ps_sections(raw))
    total = len(body)
    base_id, merge_pos, *_ = detect_base_layered(body)
    if base_id == 'unknown' or merge_pos is None:
        return base_id, None
    q1_pct = round(100 * merge_pos / total, 1)
    return base_id, q1_pct

def format_pair_status(pairs):
    parts = []
    for pair_num, role in sorted(pairs, key=lambda x: x[0]):
        parts.append(f'Pair {pair_num} ({role})')
    return 'Done — ' + ', '.join(parts)

# ── Load CSV ──────────────────────────────────────────────────────────────────

csv_path = next(Path('beat_evaluator/data').glob('TAB Final Script Data*.csv'))
rows = []
seen = set()

with open(csv_path, encoding='utf-8') as f:
    for row in csv.DictReader(f):
        code = row.get('Script Codes', '').strip()
        if not code or code in seen:
            continue
        seen.add(code)

        length = row.get('Length', '').strip()
        name = row.get('Script Name', '').strip() or row.get('Ad name', '').strip()
        link = row.get('Script Links', '').strip()
        cpi_raw = row.get('Cost per Install', '').replace('$', '').replace(',', '').strip()
        spend_raw = row.get('Amount spent (USD)', '').replace('$', '').replace(',', '').strip()

        try:
            cpi = round(float(cpi_raw), 2)
        except Exception:
            cpi = None
        try:
            spend = round(float(spend_raw), 2)
        except Exception:
            spend = None

        # ── Classify ──────────────────────────────────────────────────────────
        if code.startswith('NCPI'):
            skip_reason = 'Other IP'
        elif length == 'Short':
            skip_reason = 'Short'
        elif length != 'Long':
            skip_reason = 'Malformed'
        else:
            skip_reason = None  # candidate

        if skip_reason:
            rows.append({
                'code': code, 'name': name, 'length': length,
                'status': f'SKIP ({skip_reason})',
                'base': 'N/A', 'q1_pct': 'N/A',
                'cpi': cpi, 'spend': spend, 'link': link,
            })
            continue

        # ── RCPI Long: check done/pending ────────────────────────────────────
        if code in PAIR_DATA:
            pd = PAIR_DATA[code]
            status = format_pair_status(pd['pairs'])
            base = pd['base']
            q1_pct = pd['q1_pct']
        else:
            status = 'Pending'
            base, q1_pct = detect_from_cache(code)
            if base is None:
                base = 'TBD'
                q1_pct = 'TBD'
            elif base == 'unknown':
                base = 'Unknown'
                q1_pct = 'TBD'

        rows.append({
            'code': code, 'name': name, 'length': length,
            'status': status,
            'base': base, 'q1_pct': q1_pct,
            'cpi': cpi, 'spend': spend, 'link': link,
        })

# ── Sort: Done first, then Pending (by code), then SKIP ──────────────────────
def sort_key(r):
    if r['status'].startswith('Done'):
        return (0, r['code'])
    elif r['status'] == 'Pending':
        return (1, r['code'])
    else:
        return (2, r['code'])

rows.sort(key=sort_key)

# ── Write output ──────────────────────────────────────────────────────────────
out_path = Path('beat_evaluator/data/inventory.json')
out_path.write_text(json.dumps(rows, indent=2), encoding='utf-8')

done = sum(1 for r in rows if r['status'].startswith('Done'))
pending = sum(1 for r in rows if r['status'] == 'Pending')
skip = sum(1 for r in rows if r['status'].startswith('SKIP'))
cache_detected = sum(1 for r in rows if r['status'] == 'Pending' and r['base'] not in ('TBD', 'Unknown'))

print(f"Inventory built: {len(rows)} total rows")
print(f"  Done (pairs 1-10):     {done}")
print(f"  Pending (RCPI Long):   {pending}")
print(f"  Cache-detected bases:  {cache_detected}")
print(f"  SKIP:                  {skip}")
print(f"Written to: {out_path}")
