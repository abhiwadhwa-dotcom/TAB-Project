"""
DO THE FAILURE SIGNATURES DESCRIBE WHAT THEIR OWN SCRIPTS ACTUALLY DO?

The winner side has a measured answer: 8 shape claims are asserted in prose that the shape's own
member scripts contradict, plus 2 shapes that contradict themselves between sections. The
failure side has never been checked for the same defect.

It matters for the same reason. A failure entry's prose is quoted into the writer's brief as the
description of what has gone wrong in their arc. If that prose describes something its own
evidence scripts do not do, the writer is told to fix a thing that was never the problem.

METHOD. Each signature names its own scripts in SCRIPTS + EVIDENCE. For every one of those
scripts that has a beat table, the signature's own BEAT PATTERN SIGNATURE is read against the
beats and judged: does this beat plan run this pattern? Blind - the signature's name and the
script's code are stripped, so nothing can be recognised by label.

A signature whose own scripts do not run its stated pattern has prose that describes something
else. That is the failure-side equivalent of the winner-side defect and is reported per entry,
never averaged into a corpus-wide number.

Note what this does NOT claim. A single script failing its own signature is weak evidence - the
judge is not perfect. A signature whose scripts ALL fail it is the finding.

    python3 failure_prose_check.py
"""
import collections, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, TOOL)
import beatsource
import kb
import llm

OUT = os.path.join(HERE, 'failure_prose_result.json')
LEAK = re.compile(r'\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b')

JUDGE = (
 "You read a numbered beat plan for the opening act of an audio drama, and a description of one "
 "specific way such an arc can go wrong.\n\n"
 "Judge only this: does THIS beat plan run the pattern described?\n\n"
 "Rules:\n"
 "- Answer yes only if you can quote a line from a numbered beat that shows the pattern "
 "operating. No quote means no.\n"
 "- The quote must be copied VERBATIM from the beat plan.\n"
 "- Shared subject matter is not the pattern being present. Judge the mechanism described.\n"
 "- Reply with ONE LINE: <yes|no> | <beat number or 0> | <verbatim quote, or the word absent>")


def signatures():
    idx = kb.load_index()
    have = set(f[:-5] for f in os.listdir(os.path.join(TOOL, '..', 'data', 'beat_tables'))
               if f.endswith('.json'))
    out = {}
    for eid, e in idx.items():
        if e['kind'] != 'failure' or e.get('status') == 'unresolved':
            continue
        if 'SCRIPTS + EVIDENCE' not in e['fields'] or 'BEAT PATTERN SIGNATURE' not in e['fields']:
            continue
        a, b = e['fields']['SCRIPTS + EVIDENCE']
        src = open(os.path.join(kb.KB, e['file'])).read()[a:b]
        mine = sorted(c for c in set(re.findall(r'\b(?:RCPI|JUN)\d{4,9}', src)) if c in have)
        if mine:
            out[eid] = mine
    return out


def one(job):
    eid, code = job
    pattern = LEAK.sub('a script', kb.fetch(eid, ['BEAT PATTERN SIGNATURE'], caller='failure_prose'))
    pattern = re.sub(r'^[^\n]*\n', '', pattern, count=1)          # drop the entry's own title
    beats = LEAK.sub('this submission', beatsource.render(code, 'failure_prose'))
    body = f'{beats}\n\nTHE PATTERN:\n{pattern}\n\nDoes this beat plan run it?'
    try:
        txt, _ = llm.ask(JUDGE, body, max_tokens=6000, retries=3, timeout=300)
    except Exception as e:
        return dict(entry=eid, code=code, error=str(e)[:80])
    line = next((l for l in txt.splitlines() if '|' in l), txt)
    f = [x.strip() for x in line.split('|')]
    yes = len(f) >= 3 and f[0].lower().startswith('yes')
    return dict(entry=eid, code=code, runs_it=yes,
                beat=(f[1] if len(f) > 1 else ''), quote=(f[2][:120] if len(f) > 2 else ''))


def main():
    sigs = signatures()
    jobs = [(eid, c) for eid, cs in sigs.items() for c in cs]
    print(f'{len(sigs)} failure signatures, {len(jobs)} of their own scripts to check\n', flush=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows = list(ex.map(one, jobs))
    json.dump(rows, open(OUT, 'w'), indent=2)

    by = collections.defaultdict(list)
    for r in rows:
        if not r.get('error'):
            by[r['entry']].append(r)
    broken, partial, fine = [], [], []
    print(f'  {"signature":<46}{"own scripts running its own pattern":>38}')
    print('  ' + '-' * 86)
    for eid in sorted(by):
        v = by[eid]
        hit = sum(1 for r in v if r['runs_it'])
        tag = ('DESCRIBES SOMETHING ELSE' if hit == 0 else
               'partial' if hit < len(v) else 'ok')
        (broken if hit == 0 else partial if hit < len(v) else fine).append((eid, hit, len(v)))
        print(f'  {eid.split(":")[1].upper() + " " + eid.split(":")[-1][:34]:<46}{hit}/{len(v):<6}  {tag}')
    err = [r for r in rows if r.get('error')]
    print(f'\n  signatures whose OWN scripts do not run their stated pattern: {len(broken)}')
    for eid, h, n in broken:
        print(f'    {eid.split(":")[1].upper()} {eid.split(":")[-1]}  (0 of {n})')
    print(f'  partially matched: {len(partial)}    fully matched: {len(fine)}'
          + (f'    calls failed: {len(err)}' if err else ''))


if __name__ == '__main__':
    main()
