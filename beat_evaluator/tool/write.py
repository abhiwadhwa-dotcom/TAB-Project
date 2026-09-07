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


def rules_text():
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
            pick.select_handover(beats, base), pick.select_hook(ps, base, code)]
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
    return sels, plan, SYSTEM + rules_text(), user


def main(code, base=None):
    sels, plan, system, user = build(code, base)

    # SAVE THE ANALYSIS BEFORE WRITING ANYTHING. The writing call is the fragile step; when it
    # failed on TESTSUB01 the four answers went with it, and they were the expensive part.
    json.dump(dict(code=code, plan=[[e, f] for e, f in plan], selections=sels),
              open(os.path.join(HERE, f'brief_{code}.json'), 'w'), indent=1)

    import beatsource
    import curve as _curve
    beats = beatsource.render(code, 'write')
    rules = SYSTEM + rules_text()

    # THE ARC READ BEAT BY BEAT — always, before anything else is written. This is the guard that
    # stops the brief collapsing onto the handover: it is computed from the writer's own beats,
    # needs no shape and no failure to fire, and therefore covers every beat of every submission.
    # Locked 2026-09-04 for exactly this reason; measured missing 2026-09-07 on the first real
    # submission, whose brief named 5 of her 10 beats and mentioned the midpoint not at all.
    print('  reading the arc beat by beat...', flush=True)
    curve_rows, curve_missing = _curve.read(code, 'write')
    curve_text = _curve.as_text(curve_rows, curve_missing)
    judged = sum(1 for r in curve_rows if r)
    print(f'    {judged} of {len(curve_rows)} beats judged'
          + (f' — UNJUDGED: {curve_missing}' if curve_missing else ' — complete'), flush=True)

    found, unanswered, maybes = [], [], []
    for sel in sels:
        if sel.get('answer'):
            for a in sel['answer']:
                line = f'- {sel["question"]}: {a.split(":")[-1]}'
                st = sel.get('strength')
                if st:
                    line += (f' — {st["reading"]} (it scored {st["top"]}, next nearest '
                             f'{st["runner_up"]})')
                found.append(line)
        elif sel.get('candidates'):
            names = ' or '.join(c.split(':')[-1] for c in sel['candidates'])
            sep = ', '.join(sel.get('separating_questions') or [])
            unanswered.append(
                f'- {sel["question"]}: it reads as one of TWO — {names}. Both are given to you '
                f'below. Tell the writer plainly that it is one of these two, say in your own '
                f'words what distinguishes them, and ASK the one question that would settle it'
                + (f' (the corpus separates them on: {sep})' if sep else '') + '.')
        else:
            unanswered.append(f'- {sel["question"]}: {sel.get("reason", "not determined")}')
        # A SINGLE FIRING IS NOT A FINDING, BUT IT IS NOT NOTHING EITHER. Two thirds of winning
        # scripts trip one pattern, so one on its own cannot be reported as a problem. Dropping
        # it silently was worse: on RCPI1937 the single pattern that fired was that script's own
        # recorded failure, and the writer received a brief saying nothing at all.
        for a in (sel.get('weak') or []):
            maybes.append(f'- {a.split(":")[-1]}')
    diffs = []
    for sel in sels:
        for d in (sel.get('differs_from_shape') or [])[:5]:
            diffs.append(f"- on {d['question']}, this arc is {d['arc_answered']!r}; "
                         f"{d['share_of_members']:.0%} of that shape's own scripts are")
    summary = (curve_text + '\n\n'
               + 'WHAT THE LOOKUP ESTABLISHED FROM THESE BEATS:\n'
               + ('\n'.join(found) or '- nothing could be established')
               + '\n\nQUESTIONS THAT CAME BACK UNANSWERED — report these, never fill them in:\n'
               + ('\n'.join(unanswered) or '- none')
               + ('\n\nWHERE THIS ARC DEPARTS FROM THE SHAPE IT WAS MATCHED TO — say this to the '
                  'writer plainly, in one short passage, in your own words. It is not a fault: it '
                  'is either the variation they are writing or a sign their arc is doing something '
                  'the library has not seen. Do NOT tell them their arc is novel — that is not a '
                  'judgement this tool can make:\n' + '\n'.join(diffs) if diffs else '')
               + ('\n\nWORTH A LOOK, BUT NOT A FINDING — each of these matched on ONE pattern '
                  'only, and two thirds of scripts that PERFORMED WELL also match one. Mention '
                  'them once, at the end, in a sentence each, explicitly as things to check '
                  'rather than things to fix. Never write them up as findings:\n'
                  + '\n'.join(maybes) if maybes else ''))

    # ONE CALL PER ENTRY, not one call for everything. Measured 2026-09-06: a single call
    # carrying five entries failed five times running with an empty completion, while the same
    # five entries asked one at a time all succeeded, in 16 to 94 seconds each. A big prompt
    # does not fail more loudly, it fails more often - and one failed part must not cost the
    # whole brief.
    def part(job):
        eid, fields = job
        body = kb.fetch(eid, fields, caller='write')
        u = (f'{beats}\n\n{summary}\n\n=== THE ONE CORPUS ENTRY THIS SECTION RESTS ON ===\n{body}'
             f'\n\nWrite ONLY the part of the brief this entry supports. No preamble, no verdict, '
             f'no summary of the whole submission — those are written separately.')
        try:
            txt, _ = llm.ask(rules, u, max_tokens=8000, retries=5, timeout=600)
            print(f'    {eid.split(":")[-1][:38]:<40} written ({len(txt):,} chars)', flush=True)
            return eid, txt
        except Exception as e:
            print(f'    {eid.split(":")[-1][:38]:<40} FAILED — {str(e)[:50]}', flush=True)
            return eid, None

    print(f'\nlookup found {len(plan)} entries · writing them one at a time\n', flush=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=2) as ex:
        parts = list(ex.map(part, plan))

    # THE OPENING IS WRITTEN LAST, AND IT SEES THE SECTIONS. Written first and blind, it
    # truthfully reported having no corpus material — 'no signature text, no required-state
    # fields, no diagnostic signals were supplied to me for this arc' — which reads to a writer
    # as though the tool knows nothing, while the sections below it carry the full entries. The
    # verdict has to be written by something that has seen the findings.
    written = '\n\n'.join(t for _e, t in parts if t)
    head_u = (f'{beats}\n\n{summary}\n\n=== THE SECTIONS OF THIS BRIEF, ALREADY WRITTEN ===\n'
              f'{written}\n\nWrite ONLY the opening: what this arc is, the verdict, and what is '
              f'working and should be protected. Name beats by number. Do NOT restate the fixes — '
              f'they are written above and the reader will reach them. Draw the verdict from what '
              f'those sections found; cite nothing that is not in them or in the beats.')
    try:
        head, _ = llm.ask(rules, head_u, max_tokens=8000, retries=5, timeout=600)
    except Exception as e:
        head = f'*(the opening section could not be written: {str(e)[:60]})*'

    curve_u = (f'{beats}\n\n{curve_text}\n\nWrite ONLY the section that reports this '
               f'beat-by-beat reading to the writer. Name beats by number, never stages. Say '
               f'where the arc climbs, where it slackens and for how many beats, and where it '
               f'turns. Do not diagnose a named failure here and do not prescribe a fix — those '
               f'are written elsewhere. If any beat could not be judged, say so plainly.')
    try:
        curve_section, _ = llm.ask(rules, curve_u, max_tokens=8000, retries=5, timeout=600)
    except Exception as e:
        curve_section = ('*(the beat-by-beat section could not be written: '
                         f'{str(e)[:60]})*\n\n```\n' + curve_text + '\n```')

    body = [f'# Brief for the writer — {code}', '', head,
            '\n---\n', curve_section]
    for eid, txt in parts:
        body.append('\n---\n')
        body.append(txt if txt else
                    f'*(the section for `{eid.split(":")[-1]}` could not be written — '
                    f'the matched entry is recorded in brief_{code}.json)*')
    out = os.path.join(HERE, f'brief_{code}.md')
    open(out, 'w').write('\n'.join(body))
    ok = sum(1 for _e, t in parts if t)
    print(f'\n  {ok} of {len(parts)} sections written · brief at {out}')


if __name__ == '__main__':
    if '--rules' in sys.argv:
        r = rules_text()
        print(r)
        print(f'\n[{len(r):,} chars of writing rules, extracted verbatim]')
    else:
        main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
