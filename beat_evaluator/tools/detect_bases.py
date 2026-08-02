"""
Base detection across the TAB script corpus using layered phrase probes.
Phase 1 scope: FITP, ROF, Extended ROF, Mating Ball.
MTVA: detected but out-of-scope (flagged, not returned as a valid result).

Detection tiers:
  Tier 1 — Exact phrase probes (early/any groups)
  Tier 2 — POV-variant probes (third-person reworks of the same base events)
  Tier 3 — Beat-event probes (future expansion; currently returns unknown)
  Tier 0 — Manual override (highest priority; set via merge_detection_overrides.md)
"""
import csv
import statistics
import sys

# Phase 1 scope
SCOPE_BASES = ['fitp', 'rof', 'extended_rof', 'mating_ball']
OUT_OF_SCOPE_BASES = ['mtva']

# Probe phrases — all lowercase for case-insensitive search.
# 'early'      : appear at the START of the base body → best for merge point estimation.
# 'any'        : appear anywhere in the base body → used only for base identification.
# 'pov_variant': third-person POV reworks of the same base-specific events.
# 'q1_probe'   : mark Q1-concept flags (not used for base ID).
PROBES = {
    'fitp': {
        'early': [
            'packhouse has a dungeon',         # Opening line of FITP base
            'alpha edward is an alcoholic',    # Very early — unique FITP characterization
        ],
        'any': [
            'surgery and hospital stays',
            'that little stunt you pulled cost me a lot of money',
            'i even scored a lamp out of the trash',
            'constant soft beeps',             # Hospital scene
            'whisperer of the moon',           # Sylvie's self-description (unique to FITP)
        ],
        'pov_variant': [
            # Third-person POV reworks of FITP-specific events (Tier 2 detection)
            'the iris of her left eye was violet',   # "whisperer of the moon" scene in 3P
            'iris of her left eye was violet',
            'edward is an alcoholic',                # Without "alpha" prefix
            'the packhouse has a dungeon',           # With article
        ],
        'q1_probe': [
            'buried alive in a coffin',
            'it was a hazing ritual',
        ],
    },

    'rof': {
        # Covers both Short ROF and Extended ROF (same opening, shared probes)
        'early': [
            "jeweled hand cracked across talia",
            "blood spilled from talia",
        ],
        'any': [
            'there was marcy. on her knees. between damon',
            'parting is such sweet sorrow',
            'there is a girl living in the attic',
            "i'll be back in ten minutes",
            'a serving girl without a friend, was his fated mate',
        ],
        'pov_variant': [
            # Third-person POV reworks of ROF-specific events (Tier 2 detection)
            "jeweled hand cracked across her cheek",
            "a jeweled hand cracked across",
            "jeweled ring cracked across talia",
            "blood spilled from her mouth",
            "jeweled hand cracked across her face",
        ],
    },

    'mating_ball': {
        'early': [
            'eve of the mating ball',
            'wolfless runt of the red moon pack',
        ],
        'any': [
            'liseli',                              # Wolf name unique to Mating Ball
            "moon's breath within you",
            'not a witch, my girl',
        ],
    },

    'mtva': {
        'early': [
            'marrying me off to the most vicious alpha',
        ],
        'any': [
            'cold-blooded killer alpha damon',
            "i don't care about his wolf, sylvie! this is a trap",
            'can you move any faster',
            "why didn't you kiss me",
            "i'd like to get home sometime today",
            'foster mother decided her spoiled',
        ],
    },
}

# ---------------------------------------------------------------------------
# BEAT_SEQUENCES — Tier 3 reference data for Claude-driven scene comparison.
# Used when Tier 1 + Tier 2 both fail. Claude reads the script body, extracts
# beats in the same 3-column format, and matches against these known sequences.
#
# Format per beat: (scene_name, what_happens, underlying_emotion, listener_state)
# ---------------------------------------------------------------------------

BEAT_SEQUENCES = {

    'fitp': [
        (
            'Hospital confrontation',
            'Edward summons Talia and coldly itemises the cost of her hospital stay, threatening her for the financial burden she has caused the pack',
            'Contempt and dominance from Edward; shame, fear, and helplessness from Talia',
            'Outrage at the injustice; dread for what Edward will do next',
        ),
        (
            'Dungeon punishment',
            'Edward has Talia thrown or locked in the cold packhouse dungeon as punishment, cutting her off from the rest of the pack',
            'Cruelty and control from Edward; degradation and despair from Talia',
            'Horror; deep compassion for Talia',
        ),
        (
            'Sylvie speaks',
            'Talia\'s inner wolf (Sylvie) speaks to her for the first time, revealing herself and hinting at hidden power',
            'Wonder and disbelief from Talia; quiet strength from Sylvie',
            'Sudden hope and intrigue — something powerful is waking inside Talia',
        ),
        (
            'Edward drunk',
            'Edward arrives drunk or is revealed to be an alcoholic, making his cruelty toward Talia feel even more unstable and dangerous',
            'Unpredictable aggression from Edward; heightened fear from Talia',
            'Disgust; escalating dread',
        ),
    ],

    'rof': [
        (
            'Dinner table strike',
            'Edward strikes Talia in front of guests or pack members at the dinner table, drawing blood; Talia does not retaliate',
            'Public humiliation and entitlement from Edward; suppressed pain and dignity from Talia',
            'Shock; visceral outrage; immediate sympathy for Talia',
        ),
        (
            'Marcy kneels before Damon',
            'Marcy is discovered on her knees in a submissive or intimate position in Damon\'s room, making clear she is pursuing him sexually',
            'Calculated seduction from Marcy; detachment or mild contempt from Damon',
            'Discomfort; the listener understands this is not the right woman for Damon',
        ),
        (
            'Attic girl passes note',
            'A girl living hidden in the attic slips Damon a note or message revealing information about Talia or herself',
            'Secrecy and quiet desperation from the attic girl; growing curiosity from Damon',
            'Intrigue; the listener senses a hidden ally and an incoming revelation',
        ),
        (
            'Damon realises Talia is his mate',
            'Damon has a moment of recognition — the serving girl, the omega, the forgotten one is his fated mate',
            'Disbelief crashing into certainty; the weight of what this means for his position',
            'Anticipation and dread; the listener knows this changes everything',
        ),
    ],

    'extended_rof': [
        # Extended ROF shares all ROF beats above, then continues with:
        (
            'Damon returns to prove himself',
            'After the hand-extend moment, Damon does not simply wait — he takes action to prove his intent to Talia, going back for her',
            'Determination and vulnerability from Damon; guarded disbelief from Talia',
            'Cautious hope; the listener wonders if Talia will let herself trust him',
        ),
    ],

    'mating_ball': [
        (
            'Talia declared wolfless',
            'At or before the mating ball ceremony, Talia is publicly exposed as wolfless — her wolf has never awakened — making her an outcast and a target',
            'Shame and exposure from Talia; contempt and mockery from the pack',
            'Humiliation by proxy; fierce protectiveness for Talia',
        ),
        (
            'Liseli speaks',
            'Talia\'s wolf (Liseli) speaks to her for the first time, awakening in a moment of crisis or connection',
            'Shock and wonder from Talia; calm, ancient strength from Liseli',
            'Relief and excitement — the wolf was there all along; hope surges',
        ),
        (
            'The ceremony itself',
            'The mating ball takes place — alphas and she-wolves pair off; Talia participates, unwanted or overlooked, until fate intervenes',
            'Longing and quiet grief from Talia; the pack\'s indifference',
            'Ache for Talia; anticipation of the moment everything changes',
        ),
    ],

    'mtva': [
        (
            'Forced marriage announced',
            'Talia learns her family is marrying her off to Alpha Damon — the most feared and vicious alpha — without her consent',
            'Betrayal and panic from Talia; cold authority from the family',
            'Outrage; dread of what Damon will be like',
        ),
        (
            'Damon introduced as killer',
            'Before Talia meets him, Damon is described or shown as cold-blooded, ruthless, a killer — the reputation lands before the man does',
            'Fear and resignation from Talia; the pack\'s awe and terror of Damon',
            'Dread; the listener braces for a monster',
        ),
        (
            'Silent car journey',
            'Talia and Damon travel together in a car in near-silence — the tension between them building without words',
            'Suppressed fear from Talia; controlled indifference or cold authority from Damon',
            'Mounting tension; the listener is hyperaware of every small movement between them',
        ),
    ],
}

# Extended ROF sub-detection: phrases that appear ONLY in Extended ROF's continuation
# section, past the Short ROF endpoint (the hand-extend / "prove it" scene).
# These are checked AFTER ROF is confirmed, to upgrade to extended_rof.
EXTENDED_ROF_PROBES = [
    'a serving girl without a friend, was his fated mate',  # Damon's realization — deep extended content
]

# Minimum chars past the ROF merge point for a probe to count as Extended ROF evidence
EXTENDED_ROF_MIN_OFFSET = 800


def detect_base(body: str):
    """
    Tier 1 exact-phrase detection.
    Returns (base_id, merge_char_pos, match_counts, flags).
    base_id: 'fitp' | 'rof' | 'mating_ball' | 'mtva' | 'unknown'
    merge_char_pos: int position where base likely starts (None if not determined)
    match_counts: {base_id: hit_count} for all matching bases
    flags: list of string flags (e.g. 'buried_alive_q1')
    """
    body_lower = body.lower()
    match_counts = {}
    flags = []

    for base_name, probe_groups in PROBES.items():
        all_probes = probe_groups.get('early', []) + probe_groups.get('any', [])
        count = sum(1 for p in all_probes if p in body_lower)
        if count > 0:
            match_counts[base_name] = count

        for q1p in probe_groups.get('q1_probe', []):
            if q1p in body_lower:
                flags.append('buried_alive_q1')
                break

    if not match_counts:
        return 'unknown', None, match_counts, flags

    best_base = max(match_counts, key=match_counts.get)
    top_count = match_counts[best_base]
    tied = [b for b, c in match_counts.items() if c == top_count]
    if len(tied) > 1:
        best_base = sorted(tied)[0]

    early_probes = PROBES[best_base].get('early', [])
    positions = [body_lower.find(p) for p in early_probes if body_lower.find(p) >= 0]
    if not positions:
        for p in PROBES[best_base].get('any', []):
            pos = body_lower.find(p)
            if pos >= 0:
                positions.append(pos)

    merge_pos = min(positions) if positions else None
    return best_base, merge_pos, match_counts, flags


def detect_base_layered(body: str):
    """
    Layered base detection. Tries each tier in order; stops at first success.
    Override (manual merge entry) is NOT handled here — it is the caller's responsibility
    to check overrides AFTER this returns 'unknown'. This keeps all 3 detection tiers
    active and prevents override from short-circuiting probe development.

    Tier 1: Exact phrase probes (early + any groups).
    Tier 2: POV-variant probes (third-person reworks of base-specific events).
    Tier 3: Claude-driven beat-sequence comparison (caller's responsibility).
            Trigger when: base == 'unknown' OR returned q1_pct > 50%.

    Returns (base_id, merge_char_pos, match_counts, flags, tier_used).
    base_id: 'fitp' | 'rof' | 'extended_rof' | 'mating_ball' | 'mtva' | 'unknown'
    tier_used: 1 | 2 | 3  (3 + 'unknown' = all tiers failed → caller should check overrides)
    """
    body_lower = body.lower()
    flags = []

    # Tier 1 — Exact phrase probes
    base_id, merge_pos, match_counts, t1_flags = detect_base(body)
    flags.extend(t1_flags)

    if base_id != 'unknown':
        # Extended ROF sub-detection: upgrade 'rof' if extended probes fire deep in base
        if base_id == 'rof' and merge_pos is not None:
            for ext_probe in EXTENDED_ROF_PROBES:
                ext_pos = body_lower.find(ext_probe)
                if ext_pos >= 0 and ext_pos > merge_pos + EXTENDED_ROF_MIN_OFFSET:
                    base_id = 'extended_rof'
                    flags.append('extended_rof_detected')
                    break
        return base_id, merge_pos, match_counts, flags, 1

    # Tier 2 — POV-variant probes (third-person reworks)
    pov_counts = {}
    for base_name, probe_groups in PROBES.items():
        pov_probes = probe_groups.get('pov_variant', [])
        count = sum(1 for p in pov_probes if p in body_lower)
        if count > 0:
            pov_counts[base_name] = count

    if pov_counts:
        best = max(pov_counts, key=pov_counts.get)
        pov_probes = PROBES[best].get('pov_variant', [])
        positions = [body_lower.find(p) for p in pov_probes if body_lower.find(p) >= 0]
        merge_pos = min(positions) if positions else None
        flags.append('pov_variant_detection')
        return best, merge_pos, pov_counts, flags, 2

    # Tier 3 — Claude-driven beat-sequence comparison.
    # Tier 1 + Tier 2 both failed. Caller must:
    #   1. Check merge_detection_overrides.md (Tier 0) for a manual override.
    #   2. If no override: spawn a Claude agent with the script body + BEAT_SEQUENCES
    #      for the suspected base, ask it to identify where the base narrative begins,
    #      and use the returned merge_text to compute q1_pct.
    # Trigger condition (checked by caller): base == 'unknown' OR q1_pct > 50%.
    return 'unknown', None, {}, flags, 3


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

            base, merge_pos, match_counts, flags, tier = detect_base_layered(body)
            merge_pct = round(100.0 * merge_pos / total_chars, 1) if (merge_pos is not None and total_chars > 0) else None
            conflicts = [b for b in match_counts if b != base] if len(match_counts) > 1 else []

            results.append({
                'code': code, 'length': length, 'base': base,
                'merge_pos': merge_pos, 'merge_pct': merge_pct,
                'body_len': total_chars, 'match_counts': match_counts,
                'conflicts': conflicts, 'flags': flags, 'tier': tier,
            })
            base_counts[base] = base_counts.get(base, 0) + 1

    total = len(results)
    print("=" * 65)
    print(f"BASE DETECTION RESULTS — {total} scripts")
    print("=" * 65)
    for base, count in sorted(base_counts.items(), key=lambda x: -x[1]):
        pct = 100.0 * count / total if total else 0
        print(f"  {base:<20} : {count:4d}  ({pct:.1f}%)")

    unknowns = [r for r in results if r['base'] == 'unknown']
    print(f"\nUNKNOWN: {len(unknowns)} scripts (first 30):")
    for r in unknowns[:30]:
        print(f"    {r['code']:<14} len={r['body_len']:6d}  length_tag={r['length']}")

    conflicts_list = [r for r in results if r.get('conflicts')]
    print(f"\nMULTI-BASE CONFLICTS: {len(conflicts_list)} scripts")
    for r in conflicts_list[:15]:
        print(f"  {r['code']}: detected={r['base']}, also matched {r['conflicts']}, counts={r['match_counts']}")

    flagged = [r for r in results if r.get('flags')]
    print(f"\nFLAGGED: {len(flagged)} scripts")
    for r in flagged:
        print(f"  {r['code']}: {r['flags']}")

    detected = [r for r in results if r['base'] not in ('unknown', 'empty') and r['merge_pct'] is not None]
    print(f"\nMERGE POINT STATS — {len(detected)} scripts with detected merge position")
    if detected:
        pcts = [r['merge_pct'] for r in detected]
        print(f"  Median: {statistics.median(pcts):.1f}%  Mean: {statistics.mean(pcts):.1f}%"
              f"  Min: {min(pcts):.1f}%  Max: {max(pcts):.1f}%")

    suspicious = [r for r in detected if r['merge_pct'] > 80 or r['merge_pct'] < 5]
    print(f"\nSUSPICIOUS MERGE POINTS (>80% or <5%): {len(suspicious)}")
    for r in suspicious[:20]:
        print(f"  {r['code']:<14} base={r['base']:<14} merge={r['merge_pct']:5.1f}%  body_len={r['body_len']}")

    print("\nPer-base merge point stats:")
    for base_id in SCOPE_BASES:
        subset = [r for r in detected if r['base'] == base_id]
        if subset:
            p = [r['merge_pct'] for r in subset]
            print(f"  {base_id:<14}: n={len(subset):3d}  median={statistics.median(p):.1f}%  "
                  f"min={min(p):.1f}%  max={max(p):.1f}%")


if __name__ == '__main__':
    main()
