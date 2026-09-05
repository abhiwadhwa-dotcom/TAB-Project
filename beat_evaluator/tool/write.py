"""
The last step: turn what the lookup found into a brief the writer can act on.

WHAT CHANGED, AND WHY IT IS SMALL NOW. The old design put the whole 2 MB knowledge base in
front of the model and asked it to find the right paragraph AND write the answer. This step
receives only the entries the lookup named - typically one arc, one or two failure patterns and
one handover - and its own writing rules. Measured on a real submission: ~10k tokens of corpus
against ~510k.

THE RULES ARE NOT REWRITTEN HERE. They are extracted verbatim from `system_prompt.md`, which
encodes about twenty real failures this tool has made - assembled cost figures, fixes composed
rather than quoted from the corpus, a finding explained three times in one brief. Rewriting them
from memory would drop the ones nobody remembers. Extraction asserts each section is present and
substantial, and REFUSES on a section that has shrunk - the same discipline that had to be
learned when a bounded deletion once destroyed 194 lines.

WHAT THIS STEP IS NOT ALLOWED TO DO. It never chooses which corpus entry applies - that was
settled by the lookup, from the beats, with a quote. It may only use the entries it is handed.
A question the lookup could not answer is reported to the writer as unanswered, never filled in.

    python3 write.py <SCRIPT_CODE>          run the lookup, then write the brief
    python3 write.py --rules                print the extracted rules and stop
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import kb
import pick
import llm

PROMPT_PATH = os.path.join(HERE, 'system_prompt.md')
SPEC_PATH = os.path.join(kb.KB, 'tool_spec.md')

# Sections taken verbatim from the old prompt. Each is a rule about HOW TO WRITE, not about
# what to look up - the lookup is code now. `min_chars` is a floor: a section that has shrunk
# below it has probably been gutted, and silently writing without it is how a hard-won rule
# disappears. Numbers are the measured sizes at extraction time, less a margin.
RULE_SECTIONS = [
    ('## THE SIX PRECEDENCE RULES', 2000),
    ('## READING THE CORPUS IS NOT JUDGING THE ARC', 3000),
    ('## FIX FIDELITY', 5000),
    ('## THE CPI RULE', 1400),
    ('## OUTPUT', 2800),
]
# The output format itself lives in the spec, in these subsections.
SPEC_SECTIONS = [('### 4A.', 1000), ('### 4B.', 1000), ('### 4C.', 500),
                 ('### 4D.', 500), ('### 4E.', 500)]


def _sections(path, wanted, level=r'^## '):
    text = open(path).read()
    heads = [(m.start(), m.group(0)) for m in re.finditer(level + r'.*$', text, re.M)]
    out, problems = [], []
    for prefix, floor in wanted:
        i = next((k for k, (s, h) in enumerate(heads) if h.startswith(prefix)), None)
        if i is None:
            problems.append(f'{prefix}: SECTION ABSENT')
            continue
        s = heads[i][0]
        e = heads[i + 1][0] if i + 1 < len(heads) else len(text)
        block = text[s:e]
        if len(block) < floor:
            problems.append(f'{prefix}: {len(block)} chars, below the {floor} floor — '
                            f'refusing rather than writing without it')
            continue
        out.append(block.rstrip())
    return out, problems


def rules():
    a, pa = _sections(PROMPT_PATH, RULE_SECTIONS, r'^## ')
    b, pb = _sections(SPEC_PATH, SPEC_SECTIONS, r'^#{3} ')
    if pa + pb:
        raise AssertionError('writing rules could not be assembled:\n  ' + '\n  '.join(pa + pb))
    return '\n\n'.join(a + b)


SYSTEM = (
 "You write a short brief for the writer of an audio-drama opening act. You are given their "
 "numbered beats, the corpus entries that apply to them, and the rules below.\n\n"
 "THE ENTRIES YOU ARE GIVEN ARE THE ONLY ONES THAT APPLY. They were chosen from the beats, "
 "each with a quoted line proving the match. Do not reach for anything else, do not recall "
 "another pattern, do not generalise beyond what these entries say.\n\n"
 "WHERE A QUESTION CAME BACK UNANSWERED, SAY SO IN ONE LINE AND MOVE ON. An unanswered "
 "question is a real result. Never fill it in.\n\n"
 "Write to a story writer, in plain language. No internal vocabulary, no section codes, no "
 "file names, no script codes other than ones the entries themselves name. Name beats by "
 "number when you point at them.\n\n"
 "=== RULES (verbatim from the corpus, they outrank anything above) ===\n")


def build(code, base=None):
    import beatsource
    d = beatsource.load(code)
    base = 'fitp' if 'fitp' in str(base or d.get('base', 'rof')).lower() else 'rof'
    beats = beatsource.render(code, 'write')
    ps = d.get('ps') if isinstance(d.get('ps'), str) else ''

    sels = [pick.select_arc(code, base, beats), pick.select_failures(beats, base),
            pick.select_handover(beats, base), pick.select_hook(ps, base)]
    plan = pick.fetch_plan(sels)

    corpus = []
    for eid, fields in plan:
        corpus.append(kb.fetch(eid, fields, caller='write'))

    found, unanswered = [], []
    for s in sels:
        if s.get('answer'):
            ev = s.get('evidence') or {}
            for a in s['answer']:
                q = ev.get(a, {})
                line = f'- {s["question"]}: {a.split(":")[-1]}'
                if q.get('beat'):
                    line += f' (from beat {q["beat"]})'
                found.append(line)
        elif s.get('uncertain'):
            unanswered.append(f'- {s["question"]}: not determined — {s.get("reason","")}')
        else:
            unanswered.append(f'- {s["question"]}: {s.get("reason","")}')

    user = '\n\n'.join([
        'THE WRITER SUBMITTED THESE BEATS:', beats,
        'WHAT THE LOOKUP ESTABLISHED FROM THESE BEATS:',
        '\n'.join(found) or '- nothing could be established',
        'QUESTIONS THAT CAME BACK UNANSWERED — report these, never fill them in:',
        '\n'.join(unanswered) or '- none',
        '=== THE CORPUS ENTRIES THAT APPLY ===',
        '\n\n---\n\n'.join(corpus) or '(none — the lookup matched nothing)',
        'Write the brief now.',
    ])
    return sels, plan, SYSTEM + rules(), user


def main(code, base=None):
    sels, plan, system, user = build(code, base)
    print(f'\nlookup found {len(plan)} entries · corpus context {len(user):,} chars '
          f'· writing rules {len(system):,} chars\n')
    txt, usage = llm.ask(system, user, max_tokens=16000, retries=3, timeout=600)
    print('=' * 78)
    print(txt)
    print('=' * 78)
    out = os.path.join(HERE, f'brief_{code}.md')
    open(out, 'w').write(txt)
    json.dump(dict(code=code, plan=[[e, f] for e, f in plan],
                   selections=sels, chars_in=len(user), chars_rules=len(system)),
              open(os.path.join(HERE, f'brief_{code}.json'), 'w'), indent=1)
    print(f'\nwritten to {out}')


if __name__ == '__main__':
    if '--rules' in sys.argv:
        r = rules()
        print(r)
        print(f'\n[{len(r):,} chars of writing rules, extracted verbatim]')
    else:
        main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
