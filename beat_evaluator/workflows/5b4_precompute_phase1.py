#!/usr/bin/env python3
"""
5B-4 Phase 1 pre-computation script.

Builds consolidated agent input files for the two clustering agents:
  beat_evaluator/data/5b4_rof_agent_input.json
  beat_evaluator/data/5b4_fitp_agent_input.json

Each record contains:
  code, base, cpi, label (winner/loser by median CPI per base),
  ps_move_count,
  exit_state_text  -- final move listener_state verbatim,
  exit_question    -- final move question verbatim,
  first_line_text  -- move 1 verbatim_text (for hook type reference),
  pattern_flags    -- any PATTERN FLAG notes found in listener_state fields,
  beat1_what_happens, beat1_underlying_emotion, beat1_listener_state,
  opening_beats    -- first min(5, len/3) beats from beat table

Agents read ONE file, use ~1-3 tool calls for I/O, leaving ~17-19 for analysis.
"""

import json
import os
import statistics

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PS_DIR   = os.path.join(BASE_DIR, 'data', 'ps_extractions')
BT_DIR   = os.path.join(BASE_DIR, 'data', 'beat_tables')
INV_PATH = os.path.join(BASE_DIR, 'data', 'inventory.json')
OUT_DIR  = os.path.join(BASE_DIR, 'data')

TARGET_BASES = ['rof', 'fitp']


def load_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception as e:
        return None


def main():
    inv = load_json(INV_PATH)
    if not inv:
        print("ERROR: could not load inventory.json")
        return

    # Build CPI map from inventory
    cpi_map = {}
    for r in inv:
        code = r.get('code', '').strip()
        raw  = r.get('cpi', '')
        try:
            cpi = float(str(raw).replace('$', '').replace(',', ''))
        except Exception:
            cpi = None
        if code and cpi is not None:
            cpi_map[code] = cpi

    ps_files = sorted(f for f in os.listdir(PS_DIR) if f.endswith('.json'))

    by_base = {b: [] for b in TARGET_BASES}
    skipped = []

    for fname in ps_files:
        d = load_json(os.path.join(PS_DIR, fname))
        if d is None:
            skipped.append((fname, 'json_parse_error'))
            continue

        code  = d.get('code', fname.replace('.json', ''))
        base  = d.get('base', '')
        moves = d.get('moves', [])

        if base not in TARGET_BASES:
            skipped.append((code, f'base={base or "missing"}'))
            continue

        if not moves:
            skipped.append((code, 'no_moves'))
            continue

        cpi = cpi_map.get(code)
        if cpi is None:
            skipped.append((code, 'no_cpi_in_inventory'))
            continue

        # Final move — PS exit state
        final = moves[-1]
        exit_state_text = final.get('listener_state', '')
        exit_question   = final.get('question', '')

        # First move text — hook type reference
        first_line_text = moves[0].get('verbatim_text', '')

        # Pattern flags: any PATTERN FLAG note in any listener_state
        pattern_flags = []
        for m in moves:
            ls = m.get('listener_state', '')
            if 'PATTERN FLAG' in ls:
                pattern_flags.append(f"move_{m.get('move_number', '?')}")

        # Beat table
        bt = load_json(os.path.join(BT_DIR, f'{code}.json'))
        beat1_what     = ''
        beat1_emotion  = ''
        beat1_listener = ''
        opening_beats  = []

        if bt and bt.get('beats'):
            beats = bt['beats']
            if beats:
                b1 = beats[0]
                beat1_what     = b1.get('what_happens', '')
                beat1_emotion  = b1.get('underlying_emotion', '')
                beat1_listener = b1.get('listener_state', '')
                n = min(5, max(3, len(beats) // 3))
                opening_beats  = beats[:n]

        by_base[base].append({
            'code':            code,
            'base':            base,
            'cpi':             cpi,
            'label':           None,      # set after median
            'ps_move_count':   len(moves),
            'first_line_text': first_line_text,
            'exit_state_text': exit_state_text,
            'exit_question':   exit_question,
            'pattern_flags':   pattern_flags,
            'beat1_what_happens':      beat1_what,
            'beat1_underlying_emotion':beat1_emotion,
            'beat1_listener_state':    beat1_listener,
            'opening_beats':   opening_beats,
        })

    # Label winner/loser using median CPI per base
    print("\n=== 5B-4 Phase 1 pre-computation ===\n")
    for base in TARGET_BASES:
        records = by_base[base]
        if not records:
            print(f"{base.upper()}: no records — skipping")
            continue

        cpis        = [r['cpi'] for r in records]
        median_cpi  = statistics.median(cpis)
        for r in records:
            r['label'] = 'winner' if r['cpi'] <= median_cpi else 'loser'

        winners = [r for r in records if r['label'] == 'winner']
        losers  = [r for r in records if r['label'] == 'loser']

        output = {
            'base':          base,
            'total':         len(records),
            'median_cpi':    round(median_cpi, 2),
            'winner_count':  len(winners),
            'loser_count':   len(losers),
            'cpi_range':     [round(min(cpis), 2), round(max(cpis), 2)],
            'records':       records,
        }

        out_path = os.path.join(OUT_DIR, f'5b4_{base}_agent_input.json')
        with open(out_path, 'w') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)

        print(f"{base.upper()}: {len(records)} scripts | "
              f"median CPI ${median_cpi:.2f} | "
              f"{len(winners)} winners / {len(losers)} losers")
        print(f"  CPI range: ${min(cpis):.2f} – ${max(cpis):.2f}")
        print(f"  Pattern flags found: {sum(1 for r in records if r['pattern_flags'])}")
        print(f"  Missing beat tables: {sum(1 for r in records if not r['beat1_what_happens'])}")
        print(f"  Written: {out_path}\n")

        # Spot-check: show 2 winner + 2 loser exit states so we can verify quality
        print(f"  --- Winner exit states (bottom 2 CPI) ---")
        for r in sorted(winners, key=lambda x: x['cpi'])[:2]:
            preview = r['exit_state_text'][:200].replace('\n', ' ')
            print(f"  {r['code']} (${r['cpi']:.2f}): {preview}...")
        print(f"  --- Loser exit states (top 2 CPI) ---")
        for r in sorted(losers, key=lambda x: x['cpi'], reverse=True)[:2]:
            preview = r['exit_state_text'][:200].replace('\n', ' ')
            print(f"  {r['code']} (${r['cpi']:.2f}): {preview}...")
        print()

    if skipped:
        print(f"Skipped ({len(skipped)}):")
        for code, reason in skipped:
            print(f"  {code}: {reason}")

    print("\nDone. Review both output files and the spot-checks above before launching Phase 1 workflow.")


if __name__ == '__main__':
    main()
