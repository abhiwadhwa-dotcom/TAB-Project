"""
WHY DOES THE FAILURE STEP GIVE A DIFFERENT ANSWER EACH TIME?

Measured 2026-09-06: of 12 scripts read twice, only 4 got the same number of findings the
second time. Same beats, same corpus, different answers. Nothing downstream can be tuned on an
instrument that will not repeat itself.

The endpoint offers no determinism control. `temperature` and `top_p` are rejected outright;
`seed` is ACCEPTED AND IGNORED - the same seed twice returned different answers, which is worse
than a rejection because it looks like a fix. So the remedy has to be structural.

THE HYPOTHESIS UNDER TEST: asking thirteen patterns in ONE call splits the reader's attention
across thirteen decisions and one noisy judgement drags others with it. Asking each pattern on
its own makes every call a single yes/no against the same beats, which should repeat better.

    BATCHED  - all patterns in one call, N times          (what the tool does today)
    PER-TEST - one pattern per call, N times              (the candidate)

Reported for each: the exact set of patterns that fired on each repeat, how many repeats agreed
completely, and - the number that matters - how many patterns were UNSTABLE, meaning they fired
on some repeats and not others.

    python3 stability_test.py [CODE] [repeats]      default RCPI3298, 3 repeats
"""
import collections, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import beatsource
import kb
import llm
import pick

MAX_WORKERS = 4

ONE_SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama, and ONE test describing "
 "how to recognise a specific failure in a beat plan.\n\n"
 "Apply the test to this beat plan. Report only whether it is present.\n\n"
 "Rules:\n"
 "- Answer yes only if you can quote a line from a numbered beat that shows it. No quote means "
 "the answer is no.\n"
 "- The quote must be copied VERBATIM from the beat plan. Never paraphrase, never compose.\n"
 "- Judge only what the test asks. Subject matter in common is not the test being met.\n"
 "- Reply with ONE LINE and nothing else, exactly:\n"
 "  yes|no | <beat number or 0> | <verbatim quote, or the word absent>")


def one_test(args):
    beats, eid, field, run = args
    body = kb.fetch(eid, [field], caller='stability')
    try:
        txt, _ = llm.ask(ONE_SYSTEM, f'{beats}\n\nTEST:\n{body}\n\nApply the test.',
                         max_tokens=16000, retries=3, timeout=300)
    except Exception:
        return eid, run, None
    line = next((l for l in txt.splitlines() if '|' in l), '')
    f = [x.strip() for x in line.split('|')]
    if len(f) < 3 or f[0].lower() != 'yes':
        return eid, run, False
    return eid, run, bool(pick.quote_in(beats, f[2]))


def main(code='RCPI3298', repeats=3):
    d = beatsource.load(code)
    base = 'fitp' if 'fitp' in str(d.get('base', 'rof')).lower() else 'rof'
    beats = beatsource.render(code, 'stability')
    cands = pick.candidates('failure', base)
    print(f'{code} — base {base.upper()}, {len(d["beats"])} beats, '
          f'{len(cands)} failure patterns, {repeats} repeats each way\n', flush=True)

    # ---- BATCHED: what the tool does today
    batched = []
    for i in range(repeats):
        r = pick.select_failures(beats, base)
        batched.append(set(r.get('answer') or []))
        print(f'  batched  run {i+1}: {sorted(x.split(":")[-1][:26] for x in batched[-1])}', flush=True)

    # ---- PER-TEST: one pattern per call
    jobs = [(beats, eid, field, run)
            for run in range(repeats) for eid, field in cands]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        res = list(ex.map(one_test, jobs))
    per = [set() for _ in range(repeats)]
    errs = 0
    for eid, run, fired in res:
        if fired is None:
            errs += 1
        elif fired:
            per[run].add(eid)
    for i, s in enumerate(per):
        print(f'  per-test run {i+1}: {sorted(x.split(":")[-1][:26] for x in s)}', flush=True)
    if errs:
        print(f'  ({errs} of {len(jobs)} single-pattern calls failed)')

    def report(name, runs):
        allp = set().union(*runs) if runs else set()
        always = set.intersection(*runs) if runs else set()
        unstable = allp - always
        ident = len({frozenset(r) for r in runs}) == 1
        print(f'\n  {name}')
        print(f'    identical on every repeat : {"YES" if ident else "no"}')
        print(f'    patterns that ever fired  : {len(allp)}')
        print(f'    fired on EVERY repeat     : {len(always)}  {sorted(x.split(":")[-1][:24] for x in always)}')
        print(f'    UNSTABLE (some repeats)   : {len(unstable)}  {sorted(x.split(":")[-1][:24] for x in unstable)}')
        return len(unstable), len(always)

    ub, sb = report('BATCHED — all patterns in one call', batched)
    up, sp = report('PER-TEST — one pattern per call', per)

    print(f'\n  VERDICT: unstable patterns {ub} batched vs {up} per-test.', end=' ')
    print('Per-test is steadier.' if up < ub else
          'No improvement — the instability is not caused by batching.' if up >= ub else '')

    json.dump(dict(code=code, repeats=repeats,
                   batched=[sorted(x) for x in batched],
                   per_test=[sorted(x) for x in per], call_errors=errs),
              open(os.path.join(HERE, f'stability_{code}.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'RCPI3298',
         int(sys.argv[2]) if len(sys.argv) > 2 else 3)
