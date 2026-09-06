"""
DOES THE TOOL INVENT ITS EVIDENCE?

Every finding a writer receives rests on a quoted line from their own beats: "this is wrong at
beat 14, and here is the line that shows it." If those quotes can be invented, findings can be
invented, and the writer has no way to tell - the quote looks like the most verifiable part of
the page and would be the least.

This was reported once as 2 of 15 quotes fabricated. That finding was WITHDRAWN: the checker
stripped punctuation to spaces without collapsing them, so 'anna,  the' never matched 'anna
the', and real evidence was being thrown away as invented. The checker is fixed; the rate has
never been measured since.

MEASURED HERE, mechanically. Every quote the tool produces across a sample of scripts is matched
against the beats it came from by plain text search - no model in the checking. Three outcomes:

    verbatim      - the words are in the beats, as claimed
    NOT IN BEATS  - the words are not there at all. A fabrication.
    unusable      - too short to check, or the tool answered 'absent'

The control runs first and both directions: a real line lifted out of the beats must pass, and a
sentence about a dragon must fail. A checker that cannot fail a dragon is not checking anything.

    python3 quote_audit.py [n_scripts]        default 15
"""
import collections, json, os, random, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import beatsource
import pick

SEED = 20260906
OUT = os.path.join(HERE, 'quote_audit_result.json')
FAKE = 'Talia mounts a dragon and flies to the northern citadel to reclaim her stolen throne'


def controls(beats):
    real = beatsource.load(CODE0)['beats'][1]['what_happens'][:70]
    return pick.quote_in(beats, real), pick.quote_in(beats, FAKE)


def one(job):
    code, base = job
    beats = beatsource.render(code, 'quote_audit')
    out = []
    for name, fn in (('what is going wrong', pick.select_failures),
                     ('where they hand over', pick.select_handover)):
        try:
            r = fn(beats, base)
        except Exception as e:
            out.append(dict(code=code, step=name, error=f'{type(e).__name__}'))
            continue
        ev = {}
        ev.update(r.get('evidence') or {})
        ev.update(r.get('weak_evidence') or {})
        ev.update(r.get('unstable_evidence') or {})
        for eid, v in ev.items():
            q = (v or {}).get('quote', '')
            verdict = pick.quote_in(beats, q)
            out.append(dict(code=code, step=name, entry=eid, beat=(v or {}).get('beat'),
                            quote=q[:120],
                            status=('verbatim' if verdict is True else
                                    'NOT IN BEATS' if verdict is False else 'unusable')))
    print(f'    {code:<11} {len(out)} quote(s)', flush=True)
    return out


def main(n=15):
    from failure_precision_test import truth_sets
    winners, losers = truth_sets()
    rnd = random.Random(SEED)
    pool = ([(c, b) for c, (b, _t) in winners.items()] +
            [(c, b) for c, (b, _t) in losers.items()])
    rnd.shuffle(pool)
    jobs = pool[:n]

    global CODE0
    CODE0 = jobs[0][0]
    beats0 = beatsource.render(CODE0, 'quote_audit_control')
    real_ok, fake_ok = controls(beats0)
    print('CONTROL — the checker itself, both directions:')
    print(f'    a real line from the beats  -> {real_ok}   (must be True)')
    print(f'    an invented sentence        -> {fake_ok}   (must be False)')
    if not (real_ok is True and fake_ok is False):
        print('    CHECKER IS BROKEN — nothing below is reportable.')
        return
    print()

    print(f'collecting every quote the tool produces across {len(jobs)} scripts\n', flush=True)
    rows = []
    with ThreadPoolExecutor(max_workers=3) as ex:
        for part in ex.map(one, jobs):
            rows.extend(part)
    json.dump(rows, open(OUT, 'w'), indent=2)

    quotes = [r for r in rows if r.get('status')]
    c = collections.Counter(r['status'] for r in quotes)
    checkable = c['verbatim'] + c['NOT IN BEATS']
    print(f'\n  quotes produced        : {len(quotes)}')
    print(f'  checkable              : {checkable}   (unusable/absent: {c["unusable"]})')
    if checkable:
        print(f'  verbatim in the beats  : {c["verbatim"]}/{checkable} ({100*c["verbatim"]/checkable:.0f}%)')
        print(f'  NOT IN THE BEATS       : {c["NOT IN BEATS"]}/{checkable} '
              f'({100*c["NOT IN BEATS"]/checkable:.0f}%)')
    bad = [r for r in quotes if r['status'] == 'NOT IN BEATS']
    if bad:
        print('\n  every fabricated quote, in full:')
        for r in bad:
            print(f'    {r["code"]} beat {r["beat"]} — {r["entry"].split(":")[-1][:26]}')
            print(f'       "{r["quote"]}"')
    err = [r for r in rows if r.get('error')]
    if err:
        print(f'\n  {len(err)} step(s) failed to run: {[(r["code"], r["step"]) for r in err]}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 15)
