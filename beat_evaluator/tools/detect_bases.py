"""
Base detection across 259-script corpus using distinctive phrase probes.
Covers all 6 bases: FITP, Extended ROF, Short ROF, Mating Ball, MTVA, Short FITP+Buried Alive.
"""
import csv
import statistics
import sys

# Probe phrases — all lowercase for case-insensitive search.
# 'early': appear at the START of the base body → best for merge point estimation.
# 'any':   appear anywhere in the base body → used only for base identification.
#
# Probe selection criteria:
#   - Verbatim text from the base document that is specific enough to NOT appear in Q1 content.
#   - Drawn from the base narrative body, NOT from the PS or TOPSHEET.

PROBES = {
    'fitp': {
        'early': [
            'packhouse has a dungeon',         # Opening line of FITP base
            'alpha edward is an alcoholic',    # Very early — unique FITP characterization
        ],
        'any': [
            'surgery and hospital stays',      # Edward confrontation after hospital
            'that little stunt you pulled cost me a lot of money',
            'i even scored a lamp out of the trash',
            'constant soft beeps',             # Hospital scene
            'whisperer of the moon',           # Sylvie's self-description (unique to FITP — MTVA uses "my name is Sylvie")
        ],
        'q1_probe': [
            # Buried Alive Q1 flag — marks Short FITP+Buried Alive scripts
            'buried alive in a coffin',
            'it was a hazing ritual',
        ],
    },
    'rof': {  # Covers both Extended ROF and Short ROF (same opening)
        'early': [
            "jeweled hand cracked across talia",
            "blood spilled from talia",            # Curly-apostrophe-safe; covers "Talia's mouth" variants
        ],
        'any': [
            'there was marcy. on her knees. between damon',  # Towel delivery scene — merge point for long Q1s
            'parting is such sweet sorrow',        # Mid-base: Damon rejects Marcy
            'there is a girl living in the attic', # Mid-base: blonde omega tells Damon
            "i'll be back in ten minutes",         # Late-base: Damon to betas after envelope
            'a serving girl without a friend, was his fated mate',  # Damon's realization
        ],
    },
    'mating_ball': {
        'early': [
            'eve of the mating ball',
            'wolfless runt of the red moon pack',
        ],
        'any': [
            'liseli',                              # Wolf name — UNIQUE to Mating Ball (FITP/MTVA use Sylvie; ROF has no named wolf)
            "moon's breath within you",
            'not a witch, my girl',
        ],
    },
    'mtva': {
        'early': [
            'marrying me off to the most vicious alpha',  # Opening line of MTVA
        ],
        'any': [
            'cold-blooded killer alpha damon',
            "i don't care about his wolf, sylvie! this is a trap",
            'can you move any faster',                    # Damon in car
            "why didn't you kiss me",                     # Talia in car
            "i'd like to get home sometime today",        # Damon in car
            'foster mother decided her spoiled',          # MTVA-specific backstory
        ],
    },
}


def detect_base(body: str):
    """
    Returns (base_id, merge_char_pos, match_count, flags).
    base_id: 'fitp' | 'rof' | 'mating_ball' | 'mtva' | 'unknown'
    merge_char_pos: int position where base likely starts (None if can't determine)
    match_count: dict of {base_id: count} for all matching bases
    flags: list of extra flags (e.g. 'buried_alive_q1')
    """
    body_lower = body.lower()
    match_counts = {}
    flags = []

    for base_id, probes in PROBES.items():
        all_probes = probes.get('early', []) + probes.get('any', [])
        count = sum(1 for p in all_probes if p in body_lower)
        if count > 0:
            match_counts[base_id] = count

        # Check Q1-specific flags (FITP only for now)
        for q1p in probes.get('q1_probe', []):
            if q1p in body_lower:
                flags.append('buried_alive_q1')
                break

    if not match_counts:
        return 'unknown', None, match_counts, flags

    # Winning base = most probe matches; tie-break by highest probe specificity (longer phrases preferred)
    best_base = max(match_counts, key=match_counts.get)

    # If there's a tie, use deterministic tie-break (alphabetical)
    top_count = match_counts[best_base]
    tied = [b for b, c in match_counts.items() if c == top_count]
    if len(tied) > 1:
        best_base = sorted(tied)[0]

    # Merge point: earliest 'early' probe position for the winning base
    early_probes = PROBES[best_base].get('early', [])
    positions = []
    for p in early_probes:
        pos = body_lower.find(p)
        if pos >= 0:
            positions.append(pos)

    # Fall back to 'any' probes if no early probe found
    if not positions:
        for p in PROBES[best_base].get('any', []):
            pos = body_lower.find(p)
            if pos >= 0:
                positions.append(pos)

    merge_pos = min(positions) if positions else None
    return best_base, merge_pos, match_counts, flags


def main():
    csv_path = 'diagnostic/data/TAB_Phase2_259_Scripts__Scripts.csv'
    print(f"Reading: {csv_path}\n")

    results = []
    base_counts = {}

    with open(csv_path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            code = row.get('Script Code', '').strip()
            length = row.get('Length', '').strip()
            body = row.get('Script Body', '') or ''
            total_chars = len(body)

            if not body.strip():
                results.append({'code': code, 'length': length, 'base': 'empty',
                                 'merge_pos': None, 'merge_pct': None,
                                 'body_len': total_chars, 'conflicts': [], 'flags': []})
                base_counts['empty'] = base_counts.get('empty', 0) + 1
                continue

            base, merge_pos, match_counts, flags = detect_base(body)
            merge_pct = round(100.0 * merge_pos / total_chars, 1) if (merge_pos is not None and total_chars > 0) else None

            # Flag multi-base conflicts
            conflicts = [b for b in match_counts if b != base] if len(match_counts) > 1 else []

            results.append({
                'code': code,
                'length': length,
                'base': base,
                'merge_pos': merge_pos,
                'merge_pct': merge_pct,
                'body_len': total_chars,
                'match_counts': match_counts,
                'conflicts': conflicts,
                'flags': flags,
            })
            base_counts[base] = base_counts.get(base, 0) + 1

    total = len(results)

    print("=" * 65)
    print(f"BASE DETECTION RESULTS — {total} scripts")
    print("=" * 65)
    for base, count in sorted(base_counts.items(), key=lambda x: -x[1]):
        pct = 100.0 * count / total if total else 0
        print(f"  {base:<20} : {count:4d}  ({pct:.1f}%)")

    print()
    unknowns = [r for r in results if r['base'] == 'unknown']
    print(f"UNKNOWN: {len(unknowns)} scripts")
    if unknowns:
        print("  (first 30):")
        for r in unknowns[:30]:
            print(f"    {r['code']:<14} len={r['body_len']:6d}  length_tag={r['length']}")

    conflicts_list = [r for r in results if r.get('conflicts')]
    print(f"\nMULTI-BASE CONFLICTS: {len(conflicts_list)} scripts")
    for r in conflicts_list[:15]:
        print(f"  {r['code']}: detected={r['base']}, also matched {r['conflicts']}, counts={r['match_counts']}")

    flagged = [r for r in results if r.get('flags')]
    print(f"\nFLAGGED (e.g. buried_alive_q1): {len(flagged)} scripts")
    for r in flagged:
        print(f"  {r['code']}: {r['flags']}")

    detected = [r for r in results if r['base'] not in ('unknown', 'empty') and r['merge_pct'] is not None]
    print(f"\nMERGE POINT STATS — {len(detected)} detected scripts with merge position")
    if detected:
        pcts = [r['merge_pct'] for r in detected]
        print(f"  Min:    {min(pcts):.1f}%")
        print(f"  P25:    {sorted(pcts)[len(pcts)//4]:.1f}%")
        print(f"  Median: {statistics.median(pcts):.1f}%")
        print(f"  P75:    {sorted(pcts)[3*len(pcts)//4]:.1f}%")
        print(f"  Max:    {max(pcts):.1f}%")
        print(f"  Mean:   {statistics.mean(pcts):.1f}%")

    # Suspicious merge points (>80% or <5%)
    suspicious = [r for r in detected if r['merge_pct'] > 80 or r['merge_pct'] < 5]
    print(f"\nSUSPICIOUS MERGE POINTS (>80% or <5%): {len(suspicious)}")
    for r in suspicious[:20]:
        print(f"  {r['code']:<14} base={r['base']:<14} merge={r['merge_pct']:5.1f}%  body_len={r['body_len']}")

    print("\nPer-base merge point stats:")
    for base_id in ['fitp', 'rof', 'mating_ball', 'mtva']:
        subset = [r for r in detected if r['base'] == base_id]
        if subset:
            p = [r['merge_pct'] for r in subset]
            print(f"  {base_id:<14}: n={len(subset):3d}  median={statistics.median(p):.1f}%  "
                  f"min={min(p):.1f}%  max={max(p):.1f}%")


if __name__ == '__main__':
    main()
