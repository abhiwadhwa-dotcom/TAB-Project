"""
Set the routing questions' WEIGHTS and ELIMINATION rights from measurement, not by hand.

Built 2026-09-04 after the as-built router measured 24/58 correct on scripts whose shape is
known. Two defects were found and both are in the instrument, not in the reading:

  1. THE WEIGHTING IS INVERTED. In ROF the four questions carrying the LEAST information were
     the four weighted 3 and given the power to eliminate a shape. The two carrying the most
     (what the first beat performs; how she reaches the handover) were weighted 2 and could
     eliminate nothing. In FITP one eliminating question carries ZERO information - every FITP
     script has Q1 story content, so the answer never varies.

  2. ELIMINATION IS UNEARNED. A question may only be allowed to kill a shape if that shape's
     OWN member scripts nearly all agree on it. Measured against recheck_{rof,fitp}.json, NOT
     ONE of the nine passes. The question doing most of the killing claims Damon opens the
     compulsion shape - true for 2 of its 6 scripts in ROF and 0 of 3 in FITP.

Effect of this file, replayed on the same 58 scripts with no new reading:
     as built              24/58 = 41%   11 confidently wrong   16 dead-ends
     profiles repaired     25/58 = 43%    7 confidently wrong   12 dead-ends
     this file             35/58 = 60%    4 confidently wrong    4 dead-ends
     true shape in top 2   46/58 = 79%

RE-RUN THIS whenever the shape membership changes or a question is added or reworded. The
weights are DERIVED - never edit them by hand in questions_*.json, or the next run of this
script silently overwrites the edit and nobody can tell it happened.

    python3 calibrate_questions.py            # report only
    python3 calibrate_questions.py --write     # write questions_*.json and profiles_*.json
"""
import collections, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# A question may ELIMINATE a shape only if both hold. Neither number is arbitrary:
# UNANIMITY - below this the shape's own scripts disagree with the requirement, so a
#   mismatch is evidence about the script, not about the shape.
# MIN_INFO  - a question that cannot separate shapes cannot justify removing one.
UNANIMITY = 0.90
MIN_INFO  = 0.25
# Below this a shape's members disagree so much the question does not constrain it at all.
MAJORITY  = 0.60


def _load(name):
    return json.load(open(os.path.join(HERE, name)))


def info_gain(base, runs):
    """How much each question tells you about the true shape, 0..1. Measured on the
    known-answer set - the same answers the as-built router produced, so the comparison
    isolates the instrument from the reading."""
    rows = [r for r in runs if r['base'] == base]
    if not rows:
        return {}
    n = len(rows)
    shapes = [r['truth'] for r in rows]
    Hs = -sum((c / n) * math.log2(c / n) for c in collections.Counter(shapes).values())
    out = {}
    for q in rows[0]['answers']:
        pairs = [(r['answers'].get(q), r['truth']) for r in rows
                 if r['answers'].get(q) not in (None, 'unknown')]
        if not pairs or not Hs:
            out[q] = 0.0
            continue
        by = collections.defaultdict(list)
        for a, t in pairs:
            by[a].append(t)
        cond = sum((len(v) / len(pairs)) *
                   (-sum((k / len(v)) * math.log2(k / len(v))
                         for k in collections.Counter(v).values()))
                   for v in by.values())
        out[q] = max(0.0, (Hs - cond) / Hs)
    return out


def support(base):
    """For each question, how strongly each shape's own scripts agree on it."""
    out = collections.defaultdict(dict)
    for r in _load(f'recheck_{base}.json'):
        spread = r.get('spread') or {}
        if not spread:
            continue
        top, c = max(spread.items(), key=lambda kv: kv[1])
        out[r['question']][r['shape']] = (top, c / sum(spread.values()))
    return out


def calibrate(base, runs):
    gains = info_gain(base, runs)
    sup = support(base)
    mx = max(gains.values()) or 1.0

    weights, hard = {}, {}
    for q, g in gains.items():
        weights[q] = max(1, round(5 * g / mx))
        agree = [v[1] for v in sup.get(q, {}).values()]
        hard[q] = bool(agree) and min(agree) >= UNANIMITY and g >= MIN_INFO

    # profiles: what each shape's own scripts actually contain, not what its prose claims
    prof = _load(f'profiles_{base}.json')
    corrected = 0
    for q, per_shape in sup.items():
        for shape, (top, frac) in per_shape.items():
            t = prof['templates'].get(shape)
            if not t:
                continue
            new = top if frac >= MAJORITY else 'any'
            if t['profile'].get(q) != new:
                t['profile'][q] = new
                corrected += 1
    return gains, weights, hard, prof, corrected


def main(write=False):
    runs = _load('score_run0.json')
    for base in ('rof', 'fitp'):
        gains, weights, hard, prof, corrected = calibrate(base, runs)
        qf = _load(f'questions_{base}.json')
        print(f'\n=== {base.upper()} ===')
        print(f'{"question":<28}{"info":>7}{"was":>6}{"now":>6}   elimination')
        for x in sorted(qf['questions'], key=lambda x: -gains.get(x['id'], 0)):
            q = x['id']
            was_hard = 'YES -> dropped' if x.get('hard') and not hard[q] else (
                       'earned' if hard[q] else '-')
            print(f'{q:<28}{gains.get(q,0):>6.0%}{x["weight"]:>6}{weights[q]:>6}   {was_hard}')
        earned = [q for q, v in hard.items() if v]
        _none = 'NONE - no question is near-unanimous within its own shapes AND informative'
        print(f'  questions that EARN elimination: {earned or _none}')
        print(f'  profile cells corrected from the shapes\' own scripts: {corrected}')

        if write:
            for x in qf['questions']:
                x['weight'] = weights[x['id']]
                if hard[x['id']]:
                    x['hard'] = True
                else:
                    x.pop('hard', None)
            qf['calibration'] = {
                'derived_by': 'calibrate_questions.py',
                'measured_on': 'score_run0.json - scripts whose shape is known',
                'note': 'WEIGHTS ARE DERIVED. Never hand-edit; re-run the script instead.',
                'info_gain': {k: round(v, 3) for k, v in gains.items()},
                'elimination_rule': f'info >= {MIN_INFO} AND every member shape agrees >= {UNANIMITY}',
            }
            json.dump(qf, open(os.path.join(HERE, f'questions_{base}.json'), 'w'), indent=1)
            json.dump(prof, open(os.path.join(HERE, f'profiles_{base}.json'), 'w'), indent=1)
            print('  WRITTEN')


if __name__ == '__main__':
    main('--write' in sys.argv)
