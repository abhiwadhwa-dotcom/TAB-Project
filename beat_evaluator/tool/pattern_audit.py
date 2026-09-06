"""
WHICH FAILURE PATTERNS ACTUALLY DISCRIMINATE, AND WHICH FIRE ON EVERYTHING?

Two candidate fixes for the failure step are already tested and dead: one-pattern-per-call was
exactly as unstable as batching, and requiring agreement across three reads threw away true
findings as fast as false ones. That second result is the important one - it says the
instability is not noise sitting on a clean signal, because a clean signal would have survived
repetition. The signal itself is weak.

So this asks the question that fixed routing this morning, of the failure library instead:
measured one at a time, WHICH tests carry information? Routing went from 41% to 60% once it
turned out the four most-trusted questions were the four emptiest. The corpus has already
caught one of its own tests doing this - a keyword test retired for clearing 100% of ROF
scripts, which could therefore never fire.

Three numbers per pattern, and the third is the one that condemns a test outright:

    fires on winners   - a pattern that fires on scripts that WON is accusing the innocent
    fires on losers    - what it is for
    fires on its OWN   - the corpus records which scripts each pattern describes. A pattern
                         that does not fire on its own scripts has a broken test, full stop,
                         and no tuning elsewhere can rescue it.

One call per script gives a verdict for every pattern at once, so this is cheap: 40 calls for
40 scripts, 13-15 observations each.

    python3 pattern_audit.py [n_per_side]        default 20 winners + 20 losers
"""
import collections, json, os, random, re, sys, threading
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import beatsource
import kb
import pick
from failure_precision_test import truth_sets

SEED = 20260906
OUT = os.path.join(HERE, 'pattern_audit_result.json')
_lock = threading.Lock()


def own_scripts():
    """Which scripts the corpus itself records under each pattern."""
    idx = kb.load_index()
    own = {}
    for eid, e in idx.items():
        if e['kind'] != 'failure' or e.get('status') == 'unresolved':
            continue
        if 'SCRIPTS + EVIDENCE' not in e['fields']:
            own[eid] = set()
            continue
        a, b = e['fields']['SCRIPTS + EVIDENCE']
        src = open(os.path.join(kb.KB, e['file'])).read()[a:b]
        own[eid] = set(re.findall(r'\b(?:RCPI|JUN)\d{4,9}', src))
    return own


def one(job):
    code, base, side = job
    try:
        beats = beatsource.render(code, 'pattern_audit')
        cands = pick.candidates('failure', base)
        fired, err = pick._apply_tests(beats, cands, 'pattern_audit')
        if err:
            return dict(code=code, side=side, base=base, error=err)
        good = {k for k, v in (fired or {}).items() if v['quote_verified'] is True}
    except Exception as e:
        return dict(code=code, side=side, base=base, error=f'{type(e).__name__}: {e}'[:100])
    r = dict(code=code, side=side, base=base,
             asked=[e for e, _ in cands], fired=sorted(good))
    with _lock:
        print(f"    {code:<11} {side:<7} {len(good)} of {len(cands)} fired", flush=True)
    return r


def main(n=20):
    rnd = random.Random(SEED)
    winners, losers = truth_sets()
    own = own_scripts()
    w = [(c, b, 'winner') for c, (b, _t) in winners.items()]
    l = [(c, b, 'loser') for c, (b, _t) in losers.items()]
    rnd.shuffle(w); rnd.shuffle(l)
    jobs = w[:n] + l[:n]
    print(f'auditing {len(pick.candidates("failure","rof"))} ROF and '
          f'{len(pick.candidates("failure","fitp"))} FITP patterns '
          f'over {len(jobs)} scripts\n', flush=True)

    rows = []
    with ThreadPoolExecutor(max_workers=3) as ex:
        for f in as_completed([ex.submit(one, j) for j in jobs]):
            rows.append(f.result())
    json.dump(rows, open(OUT, 'w'), indent=1)
    ok = [r for r in rows if not r.get('error')]
    bad = [r for r in rows if r.get('error')]
    if bad:
        print(f'\n  {len(bad)} script(s) failed to read: {[r["code"] for r in bad]}')

    stat = collections.defaultdict(lambda: dict(w=0, wn=0, l=0, ln=0))
    for r in ok:
        for eid in r['asked']:
            s = stat[eid]
            hit = eid in r['fired']
            if r['side'] == 'winner':
                s['wn'] += 1; s['w'] += hit
            else:
                s['ln'] += 1; s['l'] += hit

    print(f'\n{"pattern":<44}{"winners":>9}{"losers":>9}{"gap":>7}   own scripts')
    print('-' * 92)
    out = []
    for eid, s in stat.items():
        if not (s['wn'] and s['ln']):
            continue
        wr, lr = s['w'] / s['wn'], s['l'] / s['ln']
        mine = own.get(eid, set())
        tested_own = [r for r in ok if r['code'] in mine]
        own_hit = sum(1 for r in tested_own if eid in r['fired'])
        out.append((lr - wr, eid, wr, lr, own_hit, len(tested_own), len(mine)))
    out.sort(reverse=True)
    for gap, eid, wr, lr, oh, ot, nm in out:
        own_s = f'{oh}/{ot} of {nm}' if ot else f'none of its {nm} in sample'
        flag = ''
        if wr >= 0.5:
            flag = '  <-- fires on half the winners'
        if ot and oh == 0:
            flag = '  <-- MISSES ITS OWN SCRIPTS'
        print(f'{eid.split(":")[-1][:42]:<44}{wr:>8.0%}{lr:>9.0%}{gap:>+7.0%}   {own_s}{flag}')

    strong = [o for o in out if o[0] >= 0.25 and o[2] < 0.4]
    noisy = [o for o in out if o[2] >= 0.5]
    silent = [o for o in out if o[3] == 0 and o[2] == 0]
    print(f'\n  patterns that discriminate (gap >= 25 pts, under 40% on winners): {len(strong)} of {len(out)}')
    print(f'    {sorted(o[1].split(":")[-1][:28] for o in strong)}')
    print(f'  patterns firing on half or more of the WINNERS: {len(noisy)}')
    print(f'    {sorted(o[1].split(":")[-1][:28] for o in noisy)}')
    print(f'  patterns that never fired at all: {len(silent)}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
