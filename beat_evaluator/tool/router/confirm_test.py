"""
MECHANISM CONFIRMATION — does a second, independent check find the right arc?

The router decides from nine abstract multiple-choice answers. Verifying that decision by
re-asking those same questions only measures how stable the reader is, not whether the answer
is right - the check and the decision share a failure mode. This asks a DIFFERENT question
against DIFFERENT evidence: does this arc actually RUN the mechanism the shape is built on?

Design, and every part of it is load-bearing:
  * CANDIDATES ARE MIXED KINDS. Each arc is offered its true mechanism plus a rival of the
    same kind plus two of the other kind (winner mechanisms for a losing arc, and the
    reverse). That is the real question - can the tool tell "this is failure X" apart from
    "this is winner Y" - and a same-kind-only test would never expose it.
  * BLIND. Mechanism text is stripped of shape names, signature labels and script codes, and
    presented in shuffled order as Mechanism 1..4. Asserted in code below, not intended: a
    leak raises rather than quietly biasing the result.
  * QUOTE OR IT DIDN'T HAPPEN. Every 'yes' must carry a verbatim line from a numbered beat.
    That quote is then checked mechanically against the beat table. A quote that is not in
    the beats is a fabrication and is counted as one - this is the check the whole design
    rests on, so it is measured rather than assumed.
  * FIXED SEED. Sample selection is reproducible; the run is not (the endpoint refuses
    temperature), which is itself why the quote check exists.

Mechanisms are READ FROM THE CORPUS at run time - the winner file's WHAT THIS TEMPLATE
ACHIEVES and the failures file's BEAT PATTERN SIGNATURE. None is written here. A criterion
copied into a script is read on every run and outranks the file it came from.

    python3 confirm_test.py [n_per_kind]      default 10 winners + 10 losers
"""
import collections, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beatsource, llm

KB = os.path.join(HERE, '..', '..', 'model', 'knowledge_base')
BT = os.path.join(HERE, '..', '..', 'data', 'beat_tables')
SEED = 20260904
LEAK = re.compile(r'\bTemplate\s+[A-G]\b|\bFITP[- ]T\d\b|\bROF[- ][A-G]\b|'
                  r'\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b', re.I)


def _scrub(t):
    """Remove every handle that would let the reader recognise the shape by name."""
    t = LEAK.sub('a script', t)
    return ' '.join(t.split())[:1100]


def load_mechanisms():
    have = set(f[:-5] for f in os.listdir(BT) if f.endswith('.json'))
    win, fail = {}, {}
    for fn, base in (('rof_winner_templates.md', 'rof'), ('fitp_winner_templates.md', 'fitp')):
        txt = open(os.path.join(KB, fn)).read().split('## APPENDIX')[0]
        parts = re.split(r'^#{0,4}\s*Template ([A-Z0-9]+) — .*$', txt, flags=re.M)
        for i in range(1, len(parts), 2):
            code, body = parts[i], parts[i + 1]
            m = re.search(r'WHAT THIS TEMPLATE ACHIEVES\s*\n(.+?)(?=\n\s*\n)', body, re.S)
            s = re.search(r'Scripts in this template:\s*(.+)', body)
            if m and s:
                win[f'{base}:W:{code}'] = dict(
                    base=base, kind='winner', mech=_scrub(m.group(1)),
                    members=[c for c in re.findall(r'\b(?:RCPI|JUN)\w+', s.group(1)) if c in have])
    for fn in os.listdir(KB):
        if 'failures' not in fn:
            continue
        base = 'rof' if fn.startswith('rof') else 'fitp'
        txt = open(os.path.join(KB, fn)).read()
        ents = re.split(r'^### ((?:ROF|FITP) — .+)$', txt, flags=re.M)
        for i in range(1, len(ents), 2):
            name = ents[i].split('⚠')[0].strip()
            body = ents[i + 1]
            bp = re.search(r'BEAT PATTERN SIGNATURE\s*\n(.+?)(?=\n\s*\n)', body, re.S)
            ev = re.search(r'SCRIPTS \+ EVIDENCE(.{0,4000})', body, re.S)
            codes = sorted(set(re.findall(r'\b(?:RCPI|JUN)\d{4,9}', ev.group(1)))) if ev else []
            mem = [c for c in codes if c in have]
            if bp and mem:
                fail[f'{base}:F:{name}'] = dict(base=base, kind='failure',
                                                mech=_scrub(bp.group(1)), members=mem)
    return win, fail


SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama, and a numbered list of "
 "MECHANISMS - each a description of what some arc is built on.\n\n"
 "For EVERY mechanism, judge only this: does THIS beat plan actually run that mechanism?\n"
 "You are not judging quality. You are not asked which is best written. Only which is present.\n\n"
 "Rules:\n"
 "- Answer yes only if you can quote a line from a numbered beat that shows the mechanism "
 "operating. If you cannot quote one, the answer is no.\n"
 "- The quote must be copied VERBATIM from the beat plan. Never paraphrase, never compose.\n"
 "- partly = some of the mechanism is present and a named part of it is missing.\n"
 "- Most mechanisms will be no. Answering yes to several is a sign you are matching theme "
 "rather than mechanism.\n"
 "- Reply with ONE LINE PER MECHANISM and nothing else, exactly:\n"
 "  <number> | yes|partly|no | <beat number or 0> | <verbatim quote, or the word absent>")


def ask(code, cands):
    body = beatsource.render(code, 'confirm_test')
    lines = [body, '', 'MECHANISMS:']
    for i, c in enumerate(cands, 1):
        lines.append(f'{i}. {c["mech"]}')
    user = '\n'.join(lines) + '\n\nJudge every mechanism.'
    assert not LEAK.search('\n'.join(f'{i}. {c["mech"]}' for i, c in enumerate(cands, 1))), \
        'a shape name or script code leaked into the candidate list'
    txt, _ = llm.ask(SYSTEM, user, max_tokens=1200, retries=5)
    out = {}
    for line in txt.splitlines():
        if '|' not in line:
            continue
        f = [x.strip() for x in line.split('|')]
        m = re.match(r'\s*(\d+)', f[0])
        if not m or len(f) < 4:
            continue
        idx = int(m.group(1))
        if 1 <= idx <= len(cands):
            out[idx] = dict(verdict=f[1].lower(), beat=f[2], quote=f[3])
    return out


def quote_is_real(code, beat, quote):
    """Mechanical. No model. A quote that is not in the beats is a fabrication."""
    if not quote or quote.lower().startswith('absent'):
        return None
    beats = beatsource.load(code)['beats']
    norm = lambda s: ' '.join(re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split())
    hay = norm(' '.join(f"{b.get('what_happens','')} {b.get('underlying_emotion','')} "
                        f"{b.get('listener_state','')}" for b in beats))
    words = norm(quote).split()
    if len(words) < 4:
        return None
    for n in range(min(8, len(words)), 3, -1):
        if ' '.join(words[:n]) in hay:
            return True
    return False


def main(n_each=10):
    rnd = random.Random(SEED)
    win, fail = load_mechanisms()
    allm = {**win, **fail}
    pool = []
    for key, v in allm.items():
        for c in v['members']:
            pool.append((c, key, v['kind'], v['base']))
    seen = {}
    for c, key, kind, base in pool:
        seen.setdefault(c, (key, kind, base))          # one truth per script
    winners = [(c, *v) for c, v in seen.items() if v[1] == 'winner']
    losers = [(c, *v) for c, v in seen.items() if v[1] == 'failure']
    rnd.shuffle(winners); rnd.shuffle(losers)
    sample = winners[:n_each] + losers[:n_each]
    print(f'sample: {len(sample)} arcs ({sum(1 for s in sample if s[2]=="winner")} winner-shaped, '
          f'{sum(1 for s in sample if s[2]=="failure")} failure-shaped)\n')

    def one(args):
        code, truth, kind, base = args
        same = [k for k, v in allm.items()
                if v['base'] == base and v['kind'] == kind and k != truth]
        other = [k for k, v in allm.items() if v['base'] == base and v['kind'] != kind]
        cand_keys = [truth] + rnd.sample(same, min(1, len(same))) + rnd.sample(other, min(2, len(other)))
        rnd.shuffle(cand_keys)
        cands = [allm[k] for k in cand_keys]
        try:
            res = ask(code, cands)
        except Exception as e:
            print(f'  {code}: CALL FAILED {type(e).__name__}', flush=True)
            return None
        scored = []
        for i, k in enumerate(cand_keys, 1):
            r = res.get(i, {})
            v = r.get('verdict', 'no')
            real = quote_is_real(code, r.get('beat'), r.get('quote')) if v in ('yes', 'partly') else None
            scored.append(dict(key=k, verdict=v, quote_real=real, quote=r.get('quote', '')[:60]))
        yes = [s for s in scored if s['verdict'] == 'yes']
        pick = (yes[0]['key'] if len(yes) == 1 else
                ('AMBIGUOUS' if len(yes) > 1 else 'NONE'))
        return dict(code=code, truth=truth, kind=kind, pick=pick, scored=scored)

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=2) as ex:
        rows = [r for r in ex.map(one, sample) if r]
    for r in rows:
        ok = '+' if r['pick'] == r['truth'] else ('~' if r['pick'] in ('AMBIGUOUS','NONE') else 'X')
        print(f"  {ok} {r['code']:<11} truth {r['truth'][:38]:<40} picked {str(r['pick'])[:38]}", flush=True)

    json.dump(rows, open(os.path.join(HERE, 'confirm_test_result.json'), 'w'), indent=1)
    n = len(rows)
    exact = sum(1 for r in rows if r['pick'] == r['truth'])
    wrongcommit = sum(1 for r in rows if r['pick'] not in ('AMBIGUOUS', 'NONE') and r['pick'] != r['truth'])
    amb = sum(1 for r in rows if r['pick'] == 'AMBIGUOUS')
    none = sum(1 for r in rows if r['pick'] == 'NONE')
    truth_yes = sum(1 for r in rows
                    if any(s['key'] == r['truth'] and s['verdict'] == 'yes' for s in r['scored']))
    quotes = [s for r in rows for s in r['scored'] if s['quote_real'] is not None]
    fabs = [s for s in quotes if s['quote_real'] is False]
    print(f'\n  arcs judged                       : {n}')
    print(f'  exactly right                     : {exact}/{n} ({100*exact/n:.0f}%)')
    print(f'  CONFIDENTLY WRONG                 : {wrongcommit}/{n}')
    print(f'  said several / said none          : {amb} / {none}')
    print(f'  true mechanism marked present     : {truth_yes}/{n} ({100*truth_yes/n:.0f}%)')
    print(f'  quotes checked against the beats  : {len(quotes)}, fabricated: {len(fabs)}')
    bykind = collections.Counter((r['kind'], r['pick'] == r['truth']) for r in rows)
    for k in ('winner', 'failure'):
        t = bykind[(k, True)] + bykind[(k, False)]
        if t:
            print(f'    {k+"-shaped arcs":<22}: {bykind[(k,True)]}/{t} exactly right')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
