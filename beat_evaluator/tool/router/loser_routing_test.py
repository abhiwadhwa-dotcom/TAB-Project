"""
DOES THE ARC QUESTION WORK ON BROKEN ARCS?

Everything known about routing was measured on WINNING scripts. The 58-script set whose shape
is known is, by construction, the winner corpus - that is where the ground truth comes from. So
41%, then 60%, then "true shape in the top two 79%" are all figures for arcs that already work.

The tool exists for writers whose arcs do not work yet. The first failing script put through it
came back unroutable: only 11% of the routing weight was answerable from its beats.

That is either one awkward script or a systematic failure, and the difference matters. The most
useful thing a brief can tell a writer whose arc is broken is what they were REACHING FOR - and
that is precisely the half that goes missing when routing goes dark.

WHAT THIS MEASURES. Losing scripts have no known true shape, so accuracy cannot be scored. What
CAN be scored is whether the questions are answerable at all, which is the thing that failed:

    coverage      - the fraction of routing weight actually answered, not 'unknown'
    verdict mix   - routed / ambiguous / novel / insufficient_input
    per question  - which questions go dark on a broken arc, and which stay answerable

The per-question column is the actionable one. If specific questions are unanswerable on broken
arcs, that is a question-wording problem with a known fix. If everything degrades evenly, the
problem is the beats themselves and routing cannot be rescued from this direction.

A matched sample of winners is run alongside as the control, through the identical path, so the
comparison is not against a remembered figure from a different code version.

    python3 loser_routing_test.py [n_per_side]      default 20 losers + 20 winners
"""
import collections, json, os, random, sys
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, TOOL)
import beatsource
import classify
import route

SEED = 20260906
OUT = os.path.join(HERE, 'loser_routing_result.json')
_lock = __import__('threading').Lock()


def sample(n):
    sys.path.insert(0, TOOL)
    from failure_precision_test import truth_sets
    winners, losers = truth_sets()
    rnd = random.Random(SEED)
    w = [(c, b, 'winner') for c, (b, _t) in winners.items()]
    l = [(c, b, 'loser') for c, (b, _t) in losers.items()]
    rnd.shuffle(w); rnd.shuffle(l)
    return l[:n] + w[:n]


def one(job):
    code, base, side = job
    try:
        answers, evidence = classify.classify(base, None, code=code, use_cache=False)
        r = route.route(base, answers)
    except Exception as e:
        with _lock:
            print(f'    {code:<11} {side:<7} FAILED {type(e).__name__}', flush=True)
        return dict(code=code, side=side, base=base, error=str(e)[:120])
    unknown = [q for q, a in answers.items() if a in (None, 'unknown')]
    out = dict(code=code, side=side, base=base, verdict=r['verdict'],
               coverage=r.get('coverage'), answers=answers, unknown=unknown,
               template=r.get('template'), candidates=r.get('candidates'))
    with _lock:
        print(f"    {code:<11} {side:<7} {r['verdict']:<18} coverage {r.get('coverage',0):.0%}"
              f"   unanswered: {len(unknown)}", flush=True)
    return out


def main(n=20):
    jobs = sample(n)
    print(f'routing {len(jobs)} scripts '
          f'({sum(1 for j in jobs if j[2]=="loser")} losers, '
          f'{sum(1 for j in jobs if j[2]=="winner")} winners) through the identical path\n', flush=True)
    rows = []
    with ThreadPoolExecutor(max_workers=3) as ex:
        for f in as_completed([ex.submit(one, j) for j in jobs]):
            rows.append(f.result())
    json.dump(rows, open(OUT, 'w'), indent=1)

    ok = [r for r in rows if not r.get('error')]
    print()
    for side in ('winner', 'loser'):
        s = [r for r in ok if r['side'] == side]
        if not s:
            continue
        v = collections.Counter(r['verdict'] for r in s)
        cov = sum(r['coverage'] for r in s) / len(s)
        placed = v['routed']
        print(f'  {side}s ({len(s)})')
        print(f'    average coverage         : {cov:.0%}')
        print(f'    given a shape (routed)   : {placed}/{len(s)} ({100*placed/len(s):.0f}%)')
        print(f'    verdicts                 : {dict(v)}')
        print(f'    average questions unanswered: {sum(len(r["unknown"]) for r in s)/len(s):.1f} of 9')

    print(f'\n  WHICH QUESTIONS GO DARK  (share answered "unknown")')
    print(f'  {"question":<30}{"winners":>10}{"losers":>10}{"gap":>8}')
    per = collections.defaultdict(lambda: dict(w=0, wn=0, l=0, ln=0))
    for r in ok:
        for q, a in r['answers'].items():
            d = per[q]
            dark = a in (None, 'unknown')
            if r['side'] == 'winner':
                d['wn'] += 1; d['w'] += dark
            else:
                d['ln'] += 1; d['l'] += dark
    out = []
    for q, d in per.items():
        if not (d['wn'] and d['ln']):
            continue
        out.append((d['l'] / d['ln'] - d['w'] / d['wn'], q, d['w'] / d['wn'], d['l'] / d['ln']))
    for gap, q, wr, lr in sorted(out, reverse=True):
        flag = '  <-- dark far more often on broken arcs' if gap >= 0.25 else ''
        print(f'  {q:<30}{wr:>9.0%}{lr:>10.0%}{gap:>+8.0%}{flag}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
