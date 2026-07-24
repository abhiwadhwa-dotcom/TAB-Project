"""
Base detection for a small sample of scripts fetched from Google Drive.

Usage:
    1. Add script code + local text file path to SAMPLE list below.
    2. Run: python3 tools/detect_bases_sample.py

Fetch workflow (done manually before running this script):
    - Use Google Drive MCP tool to fetch each script's text content.
    - Save the text to: data/script_cache/<SCRIPT_CODE>.txt
    - Then run this script.

Scaling:
    This script is for the beat alignment sample (10-15 scripts).
    Full corpus automation comes after this sample is validated.
"""

import os
import re
import sys
from pathlib import Path
from typing import Optional

# Add parent dir so we can import PROBES from detect_bases.py
sys.path.insert(0, str(Path(__file__).parent))
from detect_bases import detect_base, PROBES

CACHE_DIR = Path(__file__).parent.parent / "data" / "script_cache"


def strip_sluglines(text: str) -> str:
    """
    Remove production sluglines from script text before analysis.
    Sluglines match: [Exterior/Interior, ..., Day/Night/Morning/Evening/Dusk]
    They are NOT part of the script — production notes only.
    """
    # Match lines starting with [ and containing location/time markers
    cleaned = re.sub(
        r'\[(?:Exterior|Interior|EXT|INT)[^\]]*\]',
        '',
        text,
        flags=re.IGNORECASE
    )
    return cleaned


def strip_ps_sections(text: str) -> str:
    """
    Remove PS variant sections from the top of script documents.
    Scripts often list PS 1, PS 2, PS 3 etc. before the 'Script:' header.
    When reading for base/Q1 analysis, we always start from the Script: section.

    If 'Script:' header is found, return only the content after it.
    If not found, return the full text (script may not have PS sections).
    """
    # Find the Script: header (case-insensitive, may have markdown bold **)
    match = re.search(r'\*{0,2}Script:\*{0,2}', text, re.IGNORECASE)
    if match:
        return text[match.end():]
    return text


def load_script(script_code: str) -> Optional[str]:
    """Load script text from cache. Returns None if not found."""
    path = CACHE_DIR / f"{script_code}.txt"
    if not path.exists():
        return None
    return path.read_text(encoding='utf-8')


def analyze_script(script_code: str, raw_text: str) -> dict:
    """
    Full analysis pipeline for a single script:
    1. Strip PS sections (read from Script: header only)
    2. Strip sluglines
    3. Run base detection
    4. Find probe phrase that confirmed the base (for validation)
    """
    # Step 1: Strip PS sections — start from Script: header
    script_body = strip_ps_sections(raw_text)

    # Step 2: Strip sluglines
    script_body = strip_sluglines(script_body)

    # Step 3: Base detection
    base_id, merge_pos, match_counts, flags = detect_base(script_body)

    # Step 4: Find which probe phrase actually matched (for manual validation)
    body_lower = script_body.lower()
    matched_probes = []
    if base_id in PROBES:
        all_probes = PROBES[base_id].get('early', []) + PROBES[base_id].get('any', [])
        for p in all_probes:
            if p in body_lower:
                pos = body_lower.find(p)
                pct = round(100 * pos / len(body_lower), 1) if body_lower else 0
                matched_probes.append({'phrase': p, 'position': pos, 'pct': pct})

    # Step 5: Estimate Q1 length
    total_chars = len(script_body)
    q1_chars = merge_pos if merge_pos is not None else None
    q1_pct = round(100 * q1_chars / total_chars, 1) if (q1_chars and total_chars) else None

    return {
        'script_code': script_code,
        'base_id': base_id,
        'merge_pos': merge_pos,
        'q1_pct': q1_pct,
        'total_chars': total_chars,
        'matched_probes': matched_probes,
        'all_match_counts': match_counts,
        'flags': flags,
        'conflicts': [b for b in match_counts if b != base_id] if len(match_counts) > 1 else [],
    }


def print_result(r: dict):
    """Print a single script's analysis in a readable format."""
    print(f"\n{'='*60}")
    print(f"Script:   {r['script_code']}")
    print(f"Base:     {r['base_id'].upper()}")
    if r['flags']:
        print(f"Flags:    {', '.join(r['flags'])}")
    if r['conflicts']:
        print(f"WARNING:  Also matched {r['conflicts']} — possible rewrite/hybrid")
    if r['q1_pct'] is not None:
        print(f"Q1 ends:  ~{r['q1_pct']}% into script body ({r['merge_pos']:,} of {r['total_chars']:,} chars)")
    else:
        print(f"Q1 ends:  could not determine merge point")
        print(f"          Script length: {r['total_chars']:,} chars")
    print(f"Matched probes:")
    for p in r['matched_probes']:
        print(f"  [{p['pct']:5.1f}%] \"{p['phrase']}\"")
    if not r['matched_probes']:
        print(f"  (none — base returned as '{r['base_id']}' with match_counts={r['all_match_counts']})")


def main():
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    # Find all cached scripts
    cached = sorted(CACHE_DIR.glob("*.txt"))

    if not cached:
        print(f"No scripts found in {CACHE_DIR}")
        print("Fetch scripts via Google Drive MCP and save to data/script_cache/<CODE>.txt")
        return

    print(f"Analyzing {len(cached)} cached scripts from {CACHE_DIR}\n")

    results = []
    for path in cached:
        code = path.stem
        raw = path.read_text(encoding='utf-8')
        r = analyze_script(code, raw)
        results.append(r)
        print_result(r)

    # Summary
    print(f"\n{'='*60}")
    print(f"SUMMARY — {len(results)} scripts")
    base_counts = {}
    for r in results:
        base_counts[r['base_id']] = base_counts.get(r['base_id'], 0) + 1
    for b, c in sorted(base_counts.items(), key=lambda x: -x[1]):
        print(f"  {b:<20} : {c}")

    unknown = [r for r in results if r['base_id'] == 'unknown']
    if unknown:
        print(f"\nUNKNOWN ({len(unknown)}) — need manual review:")
        for r in unknown:
            print(f"  {r['script_code']} — {r['total_chars']:,} chars")

    conflicts = [r for r in results if r['conflicts']]
    if conflicts:
        print(f"\nCONFLICTS ({len(conflicts)}) — possible rewrites/hybrids:")
        for r in conflicts:
            print(f"  {r['script_code']} — detected {r['base_id']}, also matched {r['conflicts']}")


if __name__ == '__main__':
    main()
