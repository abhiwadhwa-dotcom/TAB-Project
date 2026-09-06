"""
FED A SHAPE'S OWN TYPICAL ANSWERS, DOES THE ROUTER NAME THAT SHAPE?

The arc question no longer routes on profile matching; it routes on what each shape's own
members answered (distprofiles.py, Abhi's call 2026-09-06). `selftest.py` still exercises the
older path and still reports two failures there — those are kept visible on purpose, because
they are exactly the two pairs this path fixes.

THE GUARD. Fed a shape's own most-common answers, the router must never name a DIFFERENT shape.
Being shortlisted with itself first is fine — two shapes can genuinely sit close, and the
shortlist arrives with the question that separates them. Naming the twin is the failure that
matters, because it sends a writer to the wrong shape's requirements with confidence.

    python3 dist_selftest.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import distprofiles as dp


def main():
    D = dp.load()
    bad = []
    print('each shape, fed its own typical answers:\n')
    for base in ('rof', 'fitp'):
        for shape, per_q in D[base].items():
            own = {q: max(d.items(), key=lambda kv: kv[1])[0] for q, d in per_q.items()}
            r = dp.route_arc(base, own)
            if r['verdict'] == 'routed':
                ok, note = r['template'] == shape, r['template']
            elif r['verdict'] == 'ambiguous':
                ok, note = r['candidates'][0] == shape, ' / '.join(r['candidates'])
            else:
                ok, note = False, r['verdict']
            if not ok:
                bad.append((base, shape, note))
            print(f"   {base.upper()} {shape:<3} -> {r['verdict']:<10} {note}"
                  f"{'' if ok else '   <-- NAMES A DIFFERENT SHAPE'}")
    print(f'\n  shapes naming a different shape when fed their own answers: {len(bad)}')
    print('  RESULT:', 'PASS' if not bad else f'FAIL — {bad}')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
