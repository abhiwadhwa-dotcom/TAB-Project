"""
DOES THE FAILURE STEP ACCUSE WINNERS?

The first full run flagged two failure patterns on a script the corpus itself names as the
cleanest example of its arc - and one of the cheapest-performing in the corpus. That may be
legitimate (a winning script can still carry a weakness) or it may be the step matching on
subject matter rather than on the failure. A wrong failure sends a writer to rewrite something
that was working, which is the most expensive mistake this tool can make.

So this measures one thing: how often does the failure step fire on a script that WON, against
how often it fires on a script that LOST.

    a good result: fires on most losers, rarely on winners
    a bad result:  fires at the same rate on both - it is matching subject matter, not failure

Ground truth is the corpus's own membership: a script listed under an arc is a winner, a script
listed in a failure signature's SCRIPTS + EVIDENCE is a loser, and for the losers we also know
WHICH pattern it should be - so this reports precision twice over, "any failure" and "the right
failure".

Only verified matches count - a fired pattern whose quote is not in the beats is discarded
before scoring, exactly as the tool does at run time.

    python3 failure_precision_test.py [n_per_side]      default 8 winners + 8 losers
"""
import collections, json, os, random, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import beatsource
import kb
import pick

SEED = 20260906
OUT = os.path.join(HERE, 'failure_precision_result.json')


def truth_sets():
    """Winners from arc membership, losers from failure-signature membership."""
    have = set(f[:-5] for f in os.listdir(os.path.join(HERE, '..', 'data', 'beat_tables'))
               if f.endswith('.json'))
    idx = kb.load_index()
    winners, losers = {}, {}
    for fn, base in (('rof_winner_templates.md', 'rof'), ('fitp_winner_templates.md', 'fitp')):
        txt = open(os.path.join(kb.KB, fn)).read().split('## APPENDIX')[0]
        for m in re.finditer(r'^#{0,4}\s*Template ([A-Z0-9]+) — .*$', txt, re.M):
            seg = txt[m.end():m.end() + 4000]
            s = re.search(r'Scripts in this template:\s*(.+)', seg)
            if not s:
                continue
            for c in re.findall(r'\b(?:RCPI|JUN)\w+', s.group(1)):
                if c in have:
                    winners.setdefault(c, (base, f'arc:{base}:{m.group(1)}'))
    for eid, e in idx.items():
        if e['kind'] != 'failure' or e.get('status') == 'unresolved':
            continue
        if 'SCRIPTS + EVIDENCE' not in e['fields']:
            continue
        a, b = e['fields']['SCRIPTS + EVIDENCE']
        src = open(os.path.join(kb.KB, e['file'])).read()[a:b]
        for c in set(re.findall(r'\b(?:RCPI|JUN)\d{4,9}', src)):
            if c in have and c not in winners:
                losers.setdefault(c, (e['base'], eid))
    return winners, losers


def one(job):
    code, base, truth, side = job
    try:
        beats = beatsource.render(code, 'failure_precision')
        r = pick.select_failures(beats, base)
    except Exception as e:
        return dict(code=code, side=side, error=f'{type(e).__name__}: {e}'[:120])
    return dict(code=code, side=side, base=base, truth=truth,
                fired=r.get('answer') or [],
                unstable=r.get('unstable') or [],
                repeats=r.get('repeats'),
                considered=r.get('candidates_considered'))


def main(n=8):
    rnd = random.Random(SEED)
    winners, losers = truth_sets()
    w = [(c, b, t, 'winner') for c, (b, t) in winners.items()]
    l = [(c, b, t, 'loser') for c, (b, t) in losers.items()]
    rnd.shuffle(w); rnd.shuffle(l)
    jobs = w[:n] + l[:n]
    print(f'ground truth: {len(winners)} winners, {len(losers)} losers with beat tables')
    print(f'testing {len(jobs)} scripts ({min(n,len(w))} winners, {min(n,len(l))} losers)\n', flush=True)

    with ThreadPoolExecutor(max_workers=3) as ex:
        rows = list(ex.map(one, jobs))
    json.dump(rows, open(OUT, 'w'), indent=1)

    for r in rows:
        if r.get('error'):
            print(f"  !  {r['code']:<11} {r['side']:<7} {r['error']}", flush=True)
            continue
        hit = 'RIGHT ONE' if r['truth'] in r['fired'] else (
              'right one only UNSTABLE' if r['truth'] in r.get('unstable', []) else '')
        print(f"  {r['code']:<11} {r['side']:<7} held {len(r['fired'])}"
              f"  unstable {len(r.get('unstable',[]))}"
              f"  {[x.split(':')[-1][:24] for x in r['fired']]} {hit}", flush=True)

    ok = [r for r in rows if not r.get('error')]
    for side in ('winner', 'loser'):
        s = [r for r in ok if r['side'] == side]
        if not s:
            continue
        acc = sum(1 for r in s if r['fired'])
        print(f'\n  {side}s tested            : {len(s)}')
        print(f'    at least one failure fired: {acc}/{len(s)} ({100*acc/len(s):.0f}%)')
        print(f'    average patterns fired    : {sum(len(r["fired"]) for r in s)/len(s):.1f}')
        if side == 'loser':
            right = sum(1 for r in s if r['truth'] in r['fired'])
            print(f'    fired the RIGHT pattern   : {right}/{len(s)}')
    wa = [r for r in ok if r['side'] == 'winner']
    la = [r for r in ok if r['side'] == 'loser']
    if wa and la:
        wr, lr = sum(1 for r in wa if r['fired'])/len(wa), sum(1 for r in la if r['fired'])/len(la)
        print(f'\n  VERDICT: fires on {wr:.0%} of winners and {lr:.0%} of losers.', end=' ')
        print('It is telling them apart.' if lr - wr >= 0.3 else
              'It is NOT telling them apart — the step needs tightening before a writer sees it.')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
