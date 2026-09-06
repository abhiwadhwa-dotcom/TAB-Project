"""
DO THE SHAPE DESCRIPTIONS STILL ASSERT CLAIMS THEIR OWN SCRIPTS CONTRADICT?

On 2026-08-30 fifteen claims were measured as disagreeing with the member scripts they describe.
Today's calibration corrected those cells in the ROUTING DATA. Nobody corrected the PROSE.

That gap just misled a live decision. Asked to derive a question separating FITP T3 from T5, a
reader was given T3's description - which asserts recognition fires from both sides - and
predicted accordingly. All three of T3's scripts answered only-Damon's-side. The prediction came
out inverted and the question was scored as failing, when the mapping was simply backwards. The
retired claim is still in the file, still being read.

This matters more than a routing bug: THE DESCRIPTIONS ARE WHAT THE WRITER-FACING BRIEF QUOTES.
A wrong claim in the routing data mis-sorts an arc; a wrong claim in the prose is printed to the
writer as fact.

METHOD - AND THE FIRST VERSION OF IT FAILED ITS OWN CONTROL. Asking one question of a whole
entry returned "prose matches the scripts" for the one case verified by hand, where the summary
plainly asserts the retired claim. The reason is the real finding: A DESCRIPTION CAN SAY BOTH
THINGS IN DIFFERENT PLACES. That entry's summary asserts recognition fires from both sides while
a stage section says she never knows, and a judge reading the whole entry lands on one or the
other. Averaging an entry into a single verdict hides exactly the defect being looked for.

So each FIELD is judged separately and the fields are then compared with each other. A shape
whose fields disagree is reported as SELF-CONTRADICTORY, which is worse than a stale claim: both
readings are quotable, and whichever a reader lands on, one of them is wrong.

Judged blind - two statements as A and B in randomised order, no indication which is the retired
claim. Told which answer is 'correct', a judge will find it.

    python3 prose_vs_data.py
"""
import json, os, random, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, TOOL)
import kb
import llm

SEED = 20260906
OUT = os.path.join(HERE, 'prose_vs_data_result.json')
LEAK = re.compile(r'\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b')

# Which description fields could carry the claim. Read at run time; nothing quoted here.
FIELDS = ['WHAT THIS TEMPLATE ACHIEVES', 'UNDERLYING MECHANISM', 'PREAMBLE',
          'Opening / CHARACTER ARC', 'Opening / LISTENER ARC']

JUDGE = (
 "You read one section of a description of how an arc shape for an audio-drama opening act is "
 "built, and two statements about it.\n\n"
 "Say which statement THIS SECTION ASSERTS. Judge only what the text says - not what sounds more "
 "plausible, not what you would expect of such a story.\n\n"
 "SILENCE IS NOT AN ASSERTION. This is the most important rule here. If the section simply does "
 "not discuss the point, answer 'neither' - even when one of the statements is a negative "
 "('none', 'no', 'not applicable') and the section's silence happens to be consistent with it. "
 "A section that never mentions a thing is not claiming the thing is absent. Only answer A or B "
 "where the text makes the claim, and you can point at the words that make it.\n\n"
 "- Answer A or B only with words you can point at. Otherwise answer 'neither'.\n"
 "- Reply with ONE LINE: <A|B|neither> | <under 15 words quoting the words that decided it>")

# SECOND CONTROL, added after the first version over-reported. Eight of its ten findings were
# claims whose retired value is a NEGATIVE, where a forced A/B choice cannot separate "this
# section says X does not happen" from "this section never mentions X". The judge's own reasons
# gave it away - "Description doesn't mention Talia at all" was scored as asserting 'none'.
# The first control could not catch this: it was a POSITIVE claim, the one direction that worked.
NEGATIVE_VALUES = {'none', 'no', 'not_applicable', 'absent'}


def description(base, code):
    eid = f'arc:{base}:{code}'
    idx = kb.load_index()
    have = [f for f in FIELDS if f in idx[eid]['fields']]
    return LEAK.sub('a script', kb.fetch(eid, have, caller='prose_vs_data'))


def phrase(question, value):
    """Turn a coded answer back into a plain statement, using the question's own wording."""
    for base in ('rof', 'fitp'):
        q = json.load(open(os.path.join(HERE, f'questions_{base}.json')))
        for x in q['questions']:
            if x['id'] == question:
                return f'{x["text"].split("?")[0]}? — the answer is "{value}"'
    return f'{question} = {value}'


def one(job):
    """Judge ONE FIELD of one shape. Per-field is the whole point - see METHOD."""
    base, shape, question, claim, scripts_say, field = job
    rnd = random.Random(f'{SEED}{shape}{question}{field}')
    a_is_claim = rnd.random() < 0.5
    A = phrase(question, claim if a_is_claim else scripts_say)
    B = phrase(question, scripts_say if a_is_claim else claim)
    eid = f'arc:{base}:{shape}'
    text = LEAK.sub('a script', kb.fetch(eid, [field], caller='prose_vs_data'))
    body = (f'ONE SECTION OF A DESCRIPTION:\n{text}\n\n'
            f'STATEMENT A: {A}\nSTATEMENT B: {B}\n\nWhich does THIS SECTION assert?')
    try:
        txt, _ = llm.ask(JUDGE, body, max_tokens=4000, retries=3, timeout=300)
    except Exception as e:
        return dict(base=base, shape=shape, question=question, field=field, error=str(e)[:80])
    line = next((l for l in txt.splitlines() if '|' in l), txt)
    pick = line.split('|')[0].strip().upper()[:1]
    why = line.split('|', 1)[1].strip()[:90] if '|' in line else ''
    if pick not in ('A', 'B'):
        asserts = 'silent'
    else:
        asserts = 'retired claim' if (pick == 'A') == a_is_claim else 'matches its scripts'
    return dict(base=base, shape=shape, question=question, field=field, claim=claim,
                scripts_say=scripts_say, asserts=asserts, why=why)


# THE CONTROL — and the first one chosen was WRONG, which is worth keeping.
#
# FITP T3 / recognition_in_q1 was picked because its summary says recognition fires "from both
# sides within the same Q1". The check reported it as matching its scripts, and that looked like
# the instrument failing. It was not. The question asks whether Damon reacts WITH TALIA AWARE IN
# THAT SAME MOMENT; T3's text describes two recognition events at DIFFERENT times, Opening and
# Pre-merge. The description never asserts the thing the question asks about. The control was
# built from a partial reading of the question - the exact failure this project keeps repeating.
#
# The control below is verified verbatim instead: ROF F's description says "Damon enters Q1 in a
# state of controlled invulnerability" and "established in beats 1-2", so it plainly asserts
# Damon at beat 1. Its own scripts answer talia 3, damon 2, narrator 1 (measured 2026-08-30).
# A run that does not flag this one is not measuring.
CONTROL = ('rof', 'F', 'beat1_pov')


def main():
    idx = kb.load_index()
    jobs = []
    for base in ('rof', 'fitp'):
        for r in json.load(open(os.path.join(HERE, f'recheck_{base}.json'))):
            if not r.get('disagrees'):
                continue
            eid = f'arc:{base}:{r["shape"]}'
            for f in FIELDS:
                if f in idx[eid]['fields']:
                    jobs.append((base, r['shape'], r['question'], r['claim'], r['scripts_say'], f))
    print(f'{len({(j[0],j[1],j[2]) for j in jobs})} measured disagreements '
          f'x their fields = {len(jobs)} judgements\n', flush=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows = list(ex.map(one, jobs))
    json.dump(rows, open(OUT, 'w'), indent=2)

    # ---- CONTROL FIRST. A count from an uncontrolled instrument is not a finding.
    ctl = [r for r in rows if (r['base'], r['shape'], r['question']) == CONTROL
           and r.get('asserts') == 'retired claim']
    print('CONTROL 1 (positive claim, verified verbatim) — must be FOUND:')
    print(f'    {"FOUND in " + str(len(ctl)) + " field(s)" if ctl else "NOT FOUND — instrument is not measuring"}')
    negflagged = [r for r in rows if r.get('asserts') == 'retired claim'
                  and r['claim'] in NEGATIVE_VALUES]
    print('CONTROL 2 (silence must not read as a negative claim):')
    print(f'    fields flagged on a negative claim: {len(negflagged)} '
          f'(was 12 of 17 before the rule; each must now point at words that make the claim)\n')

    by = {}
    for r in rows:
        if r.get('error'):
            continue
        by.setdefault((r['base'], r['shape'], r['question']), []).append(r)

    contradictory, stale_only, clean = [], [], []
    print(f'  {"shape / claim":<44}{"fields asserting the":>22}')
    print(f'  {"":<44}{"retired claim":>12}{"its scripts":>14}{"silent":>9}   verdict')
    print('  ' + '-' * 96)
    for k, v in sorted(by.items()):
        st = [r for r in v if r['asserts'] == 'retired claim']
        okf = [r for r in v if r['asserts'] == 'matches its scripts']
        si = [r for r in v if r['asserts'] == 'silent']
        if st and okf:
            verdict = 'SELF-CONTRADICTORY'; contradictory.append((k, st, okf))
        elif st:
            verdict = 'stale throughout'; stale_only.append((k, st))
        elif okf:
            verdict = 'correct'; clean.append(k)
        else:
            verdict = 'says nothing either way'
        print(f'  {k[0].upper() + " " + k[1] + " / " + k[2]:<44}{len(st):>12}{len(okf):>14}{len(si):>9}   {verdict}')

    print(f'\n  SELF-CONTRADICTORY (some sections say one thing, others the opposite): {len(contradictory)}')
    for k, st, okf in contradictory:
        print(f'    {k[0].upper()} {k[1]} — "{st[0]["claim"]}" in {[r["field"][:26] for r in st]}')
        print(f'       vs "{st[0]["scripts_say"]}" in {[r["field"][:26] for r in okf]}')
    print(f'\n  stale in every section that addresses it: {len(stale_only)}')
    for k, st in stale_only:
        print(f'    {k[0].upper()} {k[1]} / {k[2]}: says "{st[0]["claim"]}", '
              f'its scripts show "{st[0]["scripts_say"]}"')
    print(f'  correct throughout: {len(clean)}')


if __name__ == '__main__':
    main()
