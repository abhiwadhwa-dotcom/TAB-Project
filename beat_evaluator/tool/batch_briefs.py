"""
PRODUCE REAL BRIEFS FOR A HUMAN TO JUDGE.

Everything measured so far is a number the tool produced about its own work: it does not invent
quotes, it finds planted flaws at the right beats, it admits doubt, it names the right shape 60%
of the time and the wrong one 3%. None of that says whether the ADVICE IS ANY GOOD - and no
harness here can say it. A person who knows the material can, in about ten minutes per brief,
because every finding names a beat and quotes the line it rests on.

So this writes briefs, it does not score them. A mix of scripts that performed well and badly,
so the reader can see both what it says to someone whose arc works and to someone whose does
not. Each brief lands as a file the moment it is finished, so reading can start before the batch
does.

An INDEX is written alongside, listing for each script what the four questions answered and how
many sections were written - so a brief that came out thin can be told apart from a brief whose
lookup found nothing, which are different failures.

    python3 batch_briefs.py [n] [workers]        default 20 scripts, 2 at a time
"""
import json, os, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
SEED = 20260906
INDEX = os.path.join(HERE, 'briefs_index.md')


def sample(n):
    from failure_precision_test import truth_sets
    winners, losers = truth_sets()
    rnd = random.Random(SEED)
    w = [(c, 'performed well') for c in winners]
    l = [(c, 'performed badly') for c in losers]
    rnd.shuffle(w); rnd.shuffle(l)
    half = n // 2
    return w[:half] + l[:n - half]


def one(job):
    code, side = job
    t = time.time()
    r = subprocess.run([sys.executable, 'write.py', code], cwd=HERE,
                       capture_output=True, text=True, timeout=3600)
    md = os.path.join(HERE, f'brief_{code}.md')
    js = os.path.join(HERE, f'brief_{code}.json')
    sections = None
    if os.path.exists(js):
        d = json.load(open(js))
        sections = len(d.get('plan') or [])
    ok = os.path.exists(md) and os.path.getsize(md) > 500
    print(f'  {code:<11} {side:<15} {"written" if ok else "FAILED"}'
          f'  {os.path.getsize(md) if ok else 0:>7,} chars  {time.time()-t:>5.0f}s', flush=True)
    return dict(code=code, side=side, ok=ok, sections=sections,
                chars=(os.path.getsize(md) if ok else 0))


def main(n=20, workers=2):
    jobs = sample(n)
    print(f'writing {len(jobs)} briefs, {workers} at a time — each lands as a file when done\n',
          flush=True)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        rows = list(ex.map(one, jobs))

    lines = ['# Briefs to read', '',
             'Written by the tool, not scored by it. Every finding in each brief names a beat and',
             'quotes the line it rests on, so any claim can be checked against the script itself.', '']
    for r in sorted(rows, key=lambda x: (x['side'], x['code'])):
        if not r['ok']:
            lines.append(f"- **{r['code']}** ({r['side']}) — no brief produced")
            continue
        d = json.load(open(os.path.join(HERE, f"brief_{r['code']}.json")))
        bits = []
        for s in d['selections']:
            a = s.get('answer')
            if a:
                bits.append(f"{s['question']}: {', '.join(x.split(':')[-1] for x in a)}")
            elif s.get('candidates'):
                bits.append(f"{s['question']}: shortlisted "
                            f"{' / '.join(x.split(':')[-1] for x in s['candidates'])}")
            else:
                bits.append(f"{s['question']}: not determined")
        lines.append(f"- **[{r['code']}](brief_{r['code']}.md)** ({r['side']}, "
                     f"{r['chars']:,} chars)")
        for b in bits:
            lines.append(f"    - {b}")
    ok = sum(1 for r in rows if r['ok'])
    lines += ['', f'{ok} of {len(rows)} briefs written.']
    open(INDEX, 'w').write('\n'.join(lines))
    print(f'\n  {ok} of {len(rows)} written · index at {INDEX}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20,
         int(sys.argv[2]) if len(sys.argv) > 2 else 2)
