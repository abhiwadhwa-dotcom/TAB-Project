"""
DERIVE THE MISSING QUESTIONS FOR THE SHAPE PAIRS THAT CANNOT BE TOLD APART.

Measured 2026-09-06 across 40 scripts: routing's binding constraint is no longer reading the
beats (broken arcs answer 89% of questions against winners' 95%) - it is CHOOSING. Of the
scripts whose beats answered fine, 13 still came back ambiguous or novel.

Three pairs have NO separating question at all, so no amount of better reading can split them:

    ROF  C vs F    - collided 4 times in 40 scripts, the real one
    ROF  D vs F
    FITP T3 vs T5  - collided twice

The corpus already shows the method. When its own appendix hit this between two other shapes it
did not invent a question; it asked what the LISTENER IS LEFT HOLDING - a promise already
answered, or a debt unpaid - and the pair came apart on that one column.

TWO STAGES, AND THE SECOND IS THE POINT:

  1. PROPOSE. A reader is given both shapes' own mechanism text (read from the corpus at run
     time, never written here) and asked for one factual question, answerable from beats alone,
     that the two shapes would answer differently.

  2. VALIDATE, BLIND. The proposed question is then answered against every member script of
     both shapes - with no shape names, no script codes, nothing but the beats and the question.
     A question is kept ONLY if the answers actually split the two memberships. Anything else
     is a question that sounds right, which is exactly what this project keeps having to
     retract.

A proposal that fails validation is reported as failed, not quietly dropped - a pair that
cannot be separated from the corpus as written is itself a finding about the corpus.

    python3 separator_test.py
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, TOOL)
import beatsource
import kb
import llm
import route

OUT = os.path.join(HERE, 'separator_result.json')

PAIRS = [('rof', 'C', 'F'), ('rof', 'D', 'F'), ('fitp', 'T3', 'T5')]
MECH_FIELDS = ['WHAT THIS TEMPLATE ACHIEVES', 'UNDERLYING MECHANISM']
LEAK = re.compile(r'\bTemplate\s+[A-G]\b|\bFITP[- ]T\d\b|\bROF[- ][A-G]\b|'
                  r'\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b', re.I)


def members(base, code):
    fn = f'{base}_winner_templates.md'
    txt = open(os.path.join(kb.KB, fn)).read().split('## APPENDIX')[0]
    m = re.search(rf'^#{{0,4}}\s*Template {code} — .*$', txt, re.M)
    seg = txt[m.end():m.end() + 4000]
    s = re.search(r'Scripts in this template:\s*(.+)', seg)
    have = set(f[:-5] for f in os.listdir(os.path.join(TOOL, '..', 'data', 'beat_tables'))
               if f.endswith('.json'))
    return [c for c in re.findall(r'\b(?:RCPI|JUN)\w+', s.group(1)) if c in have]


def mech(base, code):
    eid = f'arc:{base}:{code}'
    idx = kb.load_index()
    fields = [f for f in MECH_FIELDS if f in idx[eid]['fields']]
    return LEAK.sub('this shape', kb.fetch(eid, fields, caller='separator'))


PROPOSE = (
 "You are given two descriptions of how two different arc shapes for an audio-drama opening act "
 "are built. A tool must tell them apart by asking ONE factual question about a writer's "
 "numbered beat plan.\n\n"
 "Propose that question.\n\n"
 "Requirements:\n"
 "- It must be answerable by reading the beats alone. No judgement of quality, no guessing at "
 "intent, nothing requiring outside knowledge.\n"
 "- The two shapes must answer it DIFFERENTLY. Say which answer belongs to which.\n"
 "- Give 2 to 4 answer options, one of which is 'unknown'.\n"
 "- Ask about what the arc DOES - an event, an act, a thing present or absent - not about how "
 "it feels or how good it is.\n"
 "- Never name a shape, a script, or a character the descriptions do not name.\n\n"
 "Reply in exactly this form and nothing else:\n"
 "QUESTION: <the question, one sentence, addressed to someone reading the beats>\n"
 "OPTIONS: <comma-separated, including unknown>\n"
 "SHAPE_ONE: <the option the first description implies>\n"
 "SHAPE_TWO: <the option the second description implies>")

ANSWER = (
 "You read a numbered beat plan for the opening act of an audio drama and answer ONE factual "
 "question about it.\n\n"
 "Rules:\n"
 "- Answer with exactly one option, copied verbatim from the list given.\n"
 "- Answer 'unknown' if the beats genuinely do not settle it. That is a correct answer.\n"
 "- Judge only what is observably in the beats. Never judge quality.\n"
 "- Reply with ONE LINE: <option> | <beat number or 0> | <under 12 words why>")


def propose(base, a, b):
    body = (f'DESCRIPTION ONE:\n{mech(base, a)}\n\nDESCRIPTION TWO:\n{mech(base, b)}\n\n'
            'Propose the question.')
    txt, _ = llm.ask(PROPOSE, body, max_tokens=4000, retries=3, timeout=300)
    out = {}
    for line in txt.splitlines():
        for k in ('QUESTION', 'OPTIONS', 'SHAPE_ONE', 'SHAPE_TWO'):
            if line.strip().upper().startswith(k + ':'):
                out[k] = line.split(':', 1)[1].strip()
    if not all(k in out for k in ('QUESTION', 'OPTIONS', 'SHAPE_ONE', 'SHAPE_TWO')):
        return None
    out['OPTIONS'] = [o.strip() for o in out['OPTIONS'].split(',') if o.strip()]
    if LEAK.search(out['QUESTION']):
        return None
    return out


def answer(code, q, opts):
    beats = LEAK.sub('this submission', beatsource.render(code, 'separator'))
    body = f'{beats}\n\nQUESTION: {q}\nOPTIONS: {", ".join(opts)}\n\nAnswer.'
    txt, _ = llm.ask(ANSWER, body, max_tokens=4000, retries=3, timeout=300)
    line = next((l for l in txt.splitlines() if '|' in l), txt)
    return line.split('|')[0].strip().lower()


def main():
    results = []
    for base, a, b in PAIRS:
        ma, mb = members(base, a), members(base, b)
        print(f'\n=== {base.upper()} {a} vs {b} — {len(ma)} and {len(mb)} scripts ===', flush=True)
        p = propose(base, a, b)
        if not p:
            print('    the reader did not return a usable question'); continue
        print(f'    proposed: {p["QUESTION"]}')
        print(f'    options : {p["OPTIONS"]}')
        print(f'    expects : {a} -> {p["SHAPE_ONE"]}   |   {b} -> {p["SHAPE_TWO"]}', flush=True)

        from concurrent.futures import ThreadPoolExecutor
        jobs = [(c, a) for c in ma] + [(c, b) for c in mb]
        with ThreadPoolExecutor(max_workers=3) as ex:
            got = list(ex.map(lambda j: (j[0], j[1], answer(j[0], p['QUESTION'], p['OPTIONS'])), jobs))

        want = {a: p['SHAPE_ONE'].lower(), b: p['SHAPE_TWO'].lower()}
        right = sum(1 for _c, sh, ans in got if ans == want[sh])
        unk = sum(1 for _c, _s, ans in got if ans == 'unknown')
        by = collections.defaultdict(collections.Counter)
        for _c, sh, ans in got:
            by[sh][ans] += 1
        print(f'    ANSWERS  {a}: {dict(by[a])}')
        print(f'    ANSWERS  {b}: {dict(by[b])}')
        verdict = ('SEPARATES' if right / len(got) >= 0.75 and unk <= len(got) * 0.25
                   else 'does NOT separate')
        print(f'    -> {right}/{len(got)} landed as predicted, {unk} unknown  ==>  {verdict}', flush=True)
        results.append(dict(base=base, a=a, b=b, question=p['QUESTION'], options=p['OPTIONS'],
                            expect=want, answers=[list(g) for g in got],
                            correct=right, total=len(got), unknown=unk, verdict=verdict))
    json.dump(results, open(OUT, 'w'), indent=2)
    print(f'\n  {sum(1 for r in results if r["verdict"]=="SEPARATES")} of {len(results)} '
          f'proposed questions actually separate their pair.')


if __name__ == '__main__':
    main()
