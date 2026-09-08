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
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import kb
import pick
import quotes
import checks
import contradict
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
    # Anti-fabrication, not layout. These three lived inside `## OUTPUT` and were lost when
    # that section was dropped with the old format — measured on Shlok's brief as 6 of 39
    # quotes drifted from verbatim. They stand on their own now so a layout change cannot
    # take them again.
    ('## QUOTING — NOTHING INSIDE QUOTE MARKS IS EVER RESHAPED', 2200),
]
# THE OLD OUTPUT FORMAT IS GONE, deliberately (Abhi, 2026-09-07: "old format was very poor").
# It organised a brief by CORPUS ENTRY — one block per matched entry — which is the tool's filing
# system, not the writer's story. A writer received "here is the altitude_collapse entry" instead
# of "here is what happens at beat 12". The six numbered sections and their §4A-§4E specification
# are no longer extracted.
#
# WHAT IS KEPT FROM IT, because it cost real mistakes to learn and none of it is layout: the
# precedence rules · reading the corpus is not judging the arc · fix fidelity, which forbids
# composing a fix instead of delivering the corpus's · the CPI rule, which forbids assembling a
# cost range out of separate figures.
SPEC_SECTIONS = []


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
    if pa:
        raise AssertionError('writing rules could not be assembled:\n  ' + '\n  '.join(pa))
    return '\n\n'.join(a)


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


SECTIONS = [
    ('What you have built', 'arc',
     'Name the arc they are building and what that arc is FOR, in their own story\'s terms. If '
     'two shapes were shortlisted, say so plainly, say what distinguishes them, and ask the one '
     'question that would settle it. Say how well it matched and where their arc departs from '
     'that shape\'s own scripts. Never tell them their arc is novel.'),

    ('Your hook, and where it leaves the listener', 'hook',
     'Read THEIR PS first, in their own words, and say what it does: its first line, how it '
     'builds, how it closes, and the state it leaves the listener in. Only then compare it to '
     'the library. If no library pattern matched, that is a fact about the library, not a '
     'verdict on their hook — say so and read their hook anyway. Then: what the pattern does '
     'and how it builds — its first line, how it closes, the state it should '
     'leave the listener in at beat 1 — and whether their beat 1 receives that state or a '
     'different one. Show the losing version of the pattern for contrast, labelled as such. If no '
     'hook was used, say what beat 1 must carry alone. If the hook could not be read, say so.'),

    ('How your arc moves', 'curve',
     'Walk the arc beat by beat from the reading you are given. Where it climbs, where it '
     'slackens and for how many beats in a row, where it turns. Name beats, never stages. A '
     'description of movement, not a list of faults. EVERY BEAT NUMBER MUST APPEAR in this '
     'section — a beat that was judged and then left out of the writing is a beat the writer '
     'never hears about, which is the gap this reading exists to close.'),

    ('What is working — protect this', 'stages',
     'Which of their beats are doing the job this arc needs, by number, and why — stage by stage, '
     'in the writer\'s language. Where the corpus shows how winning scripts did the same thing, '
     'show it, labelled as another script\'s construction and never as their beat. Say what each '
     'stage has to hand the next. End with what must not be touched.'),

    ('What is going wrong', 'failure',
     'One block per finding, in this order: the shape of the problem in the corpus\'s words · '
     'where it breaks in THEIR beats, by number · why it breaks the story · the CHEAPEST change '
     'first, from the recovery window · what to write instead · the kind of beat that would do '
     'it, marked as an example and never as their beat · what not to do · the near-miss to avoid '
     'while fixing. Where the corpus names how this arc breaks — the move that does it, why it '
     'looks right, what it produces and what it costs — use that. If nothing was found, say so '
     'in one line and move on.'),

    ('Where you hand over', 'handover',
     'What the base scene needs the character and the listener to arrive in, what must NOT be '
     'present or resolved, and whether their final beats deliver it, by number. Run the corpus\'s '
     'own diagnostic test for this handover, signal by signal. Say what wrong arrival looks like. '
     'Then show them the base scene itself, so they can see what they are writing toward.'),

    ('Where this comes from', 'evidence',
     'The scripts behind each finding, each figure copied with its own code — never a range built '
     'across scripts. How bad it is if left. The one script worth studying and what to look for '
     'in it. Keep it short.'),
]

# EVERY FIELD THE CORPUS ROUTES TO A WRITER BELONGS TO EXACTLY ONE SECTION.
#
# Assigned by rule rather than hand-listed, and checked: `orphans()` returns anything no section
# asks for, and write.py refuses to run while that list is non-empty. Hand-listing left 83 of 126
# fields unasked-for on the first attempt — the whole hook craft, every way-it-breaks block, and
# every stage transition signal — which is exactly the failure this rebuild exists to end.
def section_for(kind, field):
    f = field
    if kind in ('ps_win', 'ps_fail'):
        return 'hook'
    if kind == 'handover' or kind == 'base_scene':
        return 'handover'
    if kind == 'failure':
        return 'evidence' if f in ('SCRIPTS + EVIDENCE', 'SEVERITY RANGE') else 'failure'
    if kind == 'arc':
        if f in ('PS STAGE', 'Cold start') or 'entry state at Q1 beat 1' in f:
            return 'hook'
        if f in ('CANONICAL EXEMPLAR', 'SUPPORTING SCRIPTS'):
            return 'evidence'
        if f in ('PREAMBLE', 'WHAT THIS TEMPLATE ACHIEVES', 'UNDERLYING MECHANISM'):
            return 'arc'
        # everything the corpus writes about how this arc breaks
        if 'BREAKS' in f or 'CASCADE' in f or 'WHAT THE WRITER DOES' in f \
                or 'WHY IT LOOKS RIGHT' in f or 'CANNOT BE RECOVERED' in f \
                or 'EXACT CHARACTER STATE PRODUCED' in f or 'EXACT LISTENER STATE PRODUCED' in f \
                or 'WRONG EXIT STATE' in f or 'WHICH MOVE BREAKS' in f:
            return 'failure'
        return 'stages'          # the stage cells, paths, signals and hand-offs
    return None


def fields_for_section(idx, eid, section, delivered=None):
    """The fields of ONE entry that belong to ONE section.

    `delivered` is the plan's own field list for this entry, and it is the DECISION, not a
    suggestion. When the router cannot tell two shapes apart it shortlists them and the plan
    hands over two descriptive fields each — deliberately, so a shape nobody is sure of cannot
    be used as a standard to grade against. This function used to throw that list away and
    restore the full delivery set from DELIVER_FIELDS.

    Measured on Shlok's Catalyst, 2026-09-07: the router honestly reported it could not tell
    template F from template C. The plan delivered two fields each. The section that decides
    what is going wrong was then handed seventy-three fields — both shapes' complete
    requirements, cascade failures included — and graded his arc against the half of a shape it
    does not belong to. The finding had no fix because no failure had matched; it came from a
    shape that was a coin-flip.
    """
    kind = idx[eid]['kind']
    import pick as _p
    allowed = (set(delivered) if delivered
               else (set(_p.DELIVER_FIELDS.get(kind, [])) or set(idx[eid]['fields'])))
    return sorted(f for f in idx[eid]['fields']
                  if f in allowed and section_for(kind, f) == section)


def orphans():
    """Delivered fields no section asks for. Must be empty."""
    import pick as _p
    out = []
    for kind in ('arc', 'failure', 'handover', 'ps_win', 'ps_fail'):
        for f in _p.DELIVER_FIELDS.get(kind, []):
            if section_for(kind, f) is None:
                out.append(f'{kind}/{f}')
    return sorted(out)


def main(code, base=None):
    missing = orphans()
    if missing:
        raise AssertionError('these corpus fields belong to no section of the brief, so no '
                             'writer would ever see them: ' + ', '.join(missing))
    sels, plan, system, user = build(code, base)
    json.dump(dict(code=code, plan=[[e, f] for e, f in plan], selections=sels),
              open(os.path.join(HERE, f'brief_{code}.json'), 'w'), indent=1)

    import beatsource
    import curve as _curve
    beats = beatsource.render(code, 'write')
    rules = SYSTEM + rules_text()
    idx = kb.load_index()

    print('  reading the arc beat by beat...', flush=True)
    curve_rows, curve_missing = _curve.read(code, 'write')
    curve_text = _curve.as_text(curve_rows, curve_missing)
    print(f'    {sum(1 for r in curve_rows if r)} of {len(curve_rows)} beats judged'
          + (f' — UNJUDGED: {curve_missing}' if curve_missing else ' — complete'), flush=True)

    found, unanswered, maybes, diffs = [], [], [], []
    planned = {eid: list(fl) for eid, fl in plan}
    by_kind = {}
    for sel in sels:
        for eid in (sel.get('answer') or []) + (sel.get('candidates') or []):
            if eid in idx:
                by_kind.setdefault(idx[eid]['kind'], []).append(eid)
        if sel.get('answer'):
            for a in sel['answer']:
                line = f'- {sel["question"]}: {a.split(":")[-1]}'
                st = sel.get('strength')
                if st:
                    line += f' — {st["reading"]} (scored {st["top"]}, next {st["runner_up"]})'
                found.append(line)
        elif sel.get('candidates'):
            names = ' or '.join(c.split(':')[-1] for c in sel['candidates'])
            sep = ', '.join(sel.get('separating_questions') or [])
            unanswered.append(f'- {sel["question"]}: one of TWO — {names}'
                              + (f'; the corpus separates them on {sep}' if sep else ''))
        else:
            unanswered.append(f'- {sel["question"]}: {sel.get("reason", "not determined")}')
        for a in (sel.get('weak') or []):
            maybes.append(f'- {a.split(":")[-1]} (one pattern only — the noise floor)')
        for d in (sel.get('differs_from_shape') or [])[:5]:
            diffs.append(f"- on {d['question']} this arc is {d['arc_answered']!r}; "
                         f"{d['share_of_members']:.0%} of that shape's scripts are")

    facts = ('WHAT THE LOOKUP ESTABLISHED:\n' + ('\n'.join(found) or '- nothing established')
             + '\n\nCAME BACK UNANSWERED — report, never fill in:\n'
             + ('\n'.join(unanswered) or '- none')
             + (('\n\nWHERE THIS ARC DEPARTS FROM THE SHAPE MATCHED:\n' + '\n'.join(diffs))
                if diffs else '')
             + (('\n\nWORTH A LOOK, NOT A FINDING — one pattern only, and two thirds of scripts '
                 'that PERFORMED WELL also match one. A sentence each, at the end:\n'
                 + '\n'.join(maybes)) if maybes else ''))

    ps_written = ''
    try:
        _lab = beatsource.load(code).get('ps')
        _txt, _why = pick.hook_text(code, _lab if isinstance(_lab, str) else '')
        if _txt:
            ps_written = ('=== THE PS THE WRITER ACTUALLY SUBMITTED — their own words ===\n'
                          + _txt.strip())
        else:
            ps_written = f'(no PS text available to read — {_why})'
    except Exception as e:
        ps_written = f'(the PS could not be read — {type(e).__name__})'

    def material(section):
        """The corpus text one section rests on — whole fields, never summarised."""
        if section == 'curve':
            return ''
        out = []
        for kind, eids in sorted(by_kind.items()):
            for eid in eids:
                f = fields_for_section(idx, eid, section, planned.get(eid))
                if f:
                    out.append(kb.fetch(eid, f, caller=f'write:{section}'))
        # WHAT WAS CHECKED AND NOT FOUND. Thirteen recorded mistakes are tested against every
        # submission, and when none fires the writer is told nothing at all — so a clean result
        # reads as an absence of work rather than as thirteen tests passed. Abhi, 2026-09-08:
        # a brief that sees 2% of the corpus reads as useless, and this is corpus the tool
        # already looked at.
        if section == 'failure':
            fired = set()
            for sel in sels:
                if sel.get('question') == 'what is going wrong':
                    fired = set(sel.get('answer') or []) | set(sel.get('weak') or [])
            clear = []
            for eid, fld in pick.candidates('failure', base or 'rof'):
                if eid in fired:
                    continue
                one_line = kb.fetch(eid, [fld], caller='write:cleared')
                clear.append(f'- {idx[eid]["title"]}: '
                             + ' '.join(one_line.split('\n', 1)[-1].split())[:180])
            if clear:
                out.append('=== RECORDED MISTAKES TESTED AGAINST THESE BEATS AND NOT FOUND ===\n'
                           'Each was read against the beats on its own and did not fire. This is '
                           'a result, not an absence — say how many were checked and name the '
                           'ones most worth the writer knowing they avoided. Never present a '
                           'cleared test as a finding.\n' + '\n'.join(clear))

        # THE WRITER'S OWN PS, ALWAYS — not only when a library pattern matched it.
        # Measured on the first real submission: she wrote a full PS, no pattern matched, so no
        # PS entry entered the plan and the hook section never saw a word she had written. It
        # discussed her beat 1 instead and told her "no hook pattern matched", which is a fact
        # about the library, not about her hook. Her text is hers; it is read either way.
        if section == 'hook' and ps_written:
            out.insert(0, ps_written)
        return '\n\n---\n\n'.join(out)

    def base_scene_text():
        """The base scene, appended VERBATIM — never routed through the writing step.

        Given it as material, the writing step described the scene instead of showing it: the
        writer got 'Damon alone in the packhouse at 2am' and not one line of the scene. It is
        the corpus's own text, it must reach the writer unaltered, and there is no reason for a
        model to retype it. Appended mechanically so it cannot be paraphrased away."""
        out = []
        for eid in by_kind.get('handover', []):
            scene, why = pick.base_scene_for(eid)
            if scene:
                body = kb.fetch(scene, sorted(idx[scene]['fields']), caller='write:base_scene')
                title = body.split('\n', 1)[0]
                rest = body.split('\n', 1)[1] if '\n' in body else ''
                rest = re.sub(r'^\s*FULL TEXT\s*\n', '', rest)
                out.append(f'### The scene you are handing into — {title}\n\n'
                           f'*This is the base episode\'s own text, word for word. Your final '
                           f'beats have to arrive here.*\n\n{rest.strip()}')
            else:
                out.append(f'### The scene you are handing into\n\n*The corpus does not record '
                           f'which base scene this handover leads into, so none is shown rather '
                           f'than the wrong one. ({why})*')
        return '\n\n'.join(out)

    # EVERY QUOTE IS COUNTED, NOT TRUSTED. Written as a rule first; measured on the next brief,
    # 4 of 32 quotes still drifted — a name swapped for a pronoun, a full stop turned into a
    # dash, a quote run on past where the corpus ends, a question composed outright. In the
    # sentence each one reads as ordinary sentence-fitting, which is why asking harder does not
    # fix it. A section's quotes are checked against the writer's own beats and the corpus, and
    # any that are not copies are named back to be repaired.
    # THE SAME HAYSTACK THE AUDIT USES — quotes.for_code. Built here by hand once, it left the
    # writer's PS out, so a writer quoting his own hook was told four times that he had not.

    def one(job):
        title, section, instruction = job
        corpus = material(section)
        u = (f'{beats}\n\n{curve_text}\n\n'
             + (settled_for.get(section, '') + '\n\n' if settled_for.get(section) else '')
             + f'{facts}\n\n'
             + (f'=== THE CORPUS MATERIAL THIS SECTION RESTS ON ===\n{corpus}\n\n'
                if corpus else 'No corpus entry applies to this section.\n\n')
             + f'Write ONLY this section of the brief: "{title}".\n{instruction}\n'
             f'Open with a heading of your own words for this section. Do not write any other '
             f'section — they are written separately and the reader will reach them.')
        txt = None
        try:
            txt, _ = llm.ask(rules, u, max_tokens=8000, retries=5, timeout=600)
        except Exception as e:
            print(f'    {title[:42]:<44} FAILED — {str(e)[:44]}', flush=True)
            return title, None

        for attempt in (1, 2):
            bad = quotes.drifted(txt, BIG)
            if not bad:
                break
            listed = '\n'.join(f'  - "{q}"' for q in bad)
            fix = (f'{u}\n\n=== YOUR DRAFT ===\n{txt}\n\n'
                   f'=== {len(bad)} QUOTED RUN(S) IN THAT DRAFT ARE NOT COPIES ===\n{listed}\n\n'
                   f'Each was checked, character by character, against the writer\'s own beats and '
                   f'against the corpus, and does not appear in either. Something in it was '
                   f'changed — a tense, a name swapped for a pronoun, a dropped or added word, a '
                   f'full stop turned into a dash, or the whole run composed.\n\n'
                   f'Rewrite the section. Keep every finding, every beat number and the length. '
                   f'Change ONLY those quoted runs, each in one of two ways: quote a SHORTER run '
                   f'that is an exact copy, or remove the quote marks and say it in your own '
                   f'words. Do not repair a quote by guessing at the original wording.')
            try:
                txt, _ = llm.ask(rules, fix, max_tokens=8000, retries=4, timeout=600)
            except Exception:
                break

        left = quotes.drifted(txt, BIG)
        note = ('' if not left else
                f'  — {len(left)} quote(s) STILL NOT VERBATIM after {2} repairs')
        print(f'    {title[:42]:<44} written ({len(txt):,} chars){note}', flush=True)
        return title, txt

    # EVERY QUESTION ABOUT A BEAT, ANSWERED ONCE, BEFORE ANY SECTION IS WRITTEN. Written in
    # parallel and blind to each other, two sections each reached their own verdict about beats
    # 4 and 5 of Shlok's Catalyst and printed opposite answers. They now read verdicts rather
    # than form them. A shape the router could not name contributes no requirement, so nothing
    # is graded against a shape nobody is sure of.
    print('\n  settling every requirement before anything is written...', flush=True)
    chk_rows, chk_unjudged = checks.run(code, plan)
    settled = checks.as_text(chk_rows, chk_unjudged)          # the whole table, for the repair step
    settled_for = {sec: checks.as_text(chk_rows, chk_unjudged, sec)
                   for _t, sec, _i in SECTIONS}

    # SOMETHING IS WRONG IF A REQUIREMENT FAILED — not only if a library mistake fired. The plan
    # is built before the requirements are judged, and it decides how much of an entry to deliver
    # by asking whether anything is going wrong; that question was answered by the mistakes step
    # alone. Measured on the Cruel Princess: it failed stage requirements, no library mistake
    # fired, so it was treated as a clean arc and handed 12 of its shape's 61 fields — every
    # worked path and every repair block withheld from the one brief that needed them.
    if any(r['verdict'] in ('not_delivered', 'partly') for r in chk_rows):
        _idx = kb.load_index()
        upgraded = 0
        for _i, (_eid, _fl) in enumerate(plan):
            if _idx.get(_eid, {}).get('kind') != 'arc':
                continue
            full = [f for f in pick.DELIVER_FIELDS.get('arc', []) if f in _idx[_eid]['fields']]
            if len(full) > len(_fl):
                plan[_i] = (_eid, full)
                upgraded += len(full) - len(_fl)
        if upgraded:
            planned = {eid: list(fl) for eid, fl in plan}
            print(f'    a requirement failed, so the shape delivers its repair material too '
                  f'(+{upgraded} fields)', flush=True)

    # THE SETTLED VERDICTS ARE A SOURCE TOO, and the haystack is built HERE because that is the
    # first point at which they exist. Built earlier it crashed the run outright — `settled` is
    # computed fifty lines below where the haystack used to be assembled.
    # A brief quoting its own recorded verdict was otherwise flagged as fabricating it.
    # EVERYTHING A SECTION IS HANDED IS A SOURCE IT MAY QUOTE. Sources were added one at a
    # time — the writer's beats, then their PS, then the base scene, then the settled verdicts —
    # and each time the next brief quoted the one source nobody had added yet and was accused of
    # fabricating it. The beat-by-beat curve was the third such round. So the haystack is now
    # assembled from the same material the sections receive, by construction rather than by list.
    _, BIG = quotes.for_code(code)
    # The section titles are the tool's own words and a brief may name them; without this a
    # heading in quote marks reads as a fabricated quote.
    _given = [base_scene_text(), curve_text, settled, facts, beats,
              '\n'.join(t for t, _s, _i in SECTIONS)]
    _given += [v for v in settled_for.values() if v]
    _given += [material(sec) for _t, sec, _i in SECTIONS]
    BIG = quotes.haystack(BIG, *[g for g in _given if g])
    # SAVED, so the independent audit reads the SAME haystack. Adding a source to the writing
    # step and not to the audit is the two-haystacks bug over again — it was fixed this morning
    # and I reintroduced it within hours.
    open(os.path.join(HERE, f'verdicts_{code}.txt'), 'w', encoding='utf-8').write(
        '\n\n'.join(g for g in _given if g))
    print(f'    {len(chk_rows)} requirement(s) judged'
          + (f', {len(chk_unjudged)} UNJUDGED' if chk_unjudged else '')
          + (' — no shape was named, so no stage requirement applies' if not chk_rows else ''),
          flush=True)

    print(f'\n  writing {len(SECTIONS)} sections, in the order a writer reads them\n', flush=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=2) as ex:
        written = list(ex.map(one, SECTIONS))

    # THE LIST AT THE END — assembled from the settled verdicts, written LAST, with every other
    # section in front of it. It is the writer's one place to see what to change at each stage,
    # and a stage with nothing wrong says so out loud so it cannot be mistaken for a stage nobody
    # looked at. Because its lines come from the same verdicts the sections quote, it cannot
    # disagree with them.
    if chk_rows or chk_unjudged:
        body_so_far = '\n\n'.join(t for _n, t in written if t)
        u = (checks.summary(chk_rows, chk_unjudged, checks.scope(plan))
             + '\n\n=== THE BRIEF THIS CLOSES ===\n' + body_so_far
             + '\n\nWrite the final section: "What to change, stage by stage".\n'
               'OPEN with the count — how many of the things the corpus asks of this arc it '
               'delivers — in the writer\'s terms, before any stage line. It is a count of what '
               'was measured, never a prediction that the arc will or will not work; do not turn '
               'it into one. Then one short line per stage, in the order given, using the '
               'verdicts above and '
               'changing none of them. Where a stage says CHANGE, say what to change in the '
               'writer\'s own beat numbers. Where it says nothing to change, say so in one line '
               'and move on — do not pad it. Where a stage says READ BUT NOT MEASURED AGAINST A '
               'SHAPE, say that those beats WERE read and judged and that no known mistake '
               'was found in them, and that what did not happen is the comparison with a '
               'shape\'s requirements — because the shape could not be named. Never write '
               'that a stage was not checked; it was.\n'
               'This closes the brief, so add no new finding, no new fix and no encouragement.')
        try:
            txt, _ = llm.ask(rules, u, max_tokens=4000, retries=4, timeout=600)
            written.append(('What to change, stage by stage', txt))
            print(f'    {"What to change, stage by stage":<44} written ({len(txt):,} chars)',
                  flush=True)
        except Exception as e:
            print(f'    the closing list FAILED — {str(e)[:44]}', flush=True)

    scene_block = base_scene_text()
    # THE BRIEF IS READ BACK BEFORE IT IS SAVED. An audit after the fact found one contradiction
    # per rebuild, three rebuilds running — each a different cause, each real. Rules alone did not
    # reach it, exactly as with quoting, and quoting only went to zero when the check became a
    # repair loop rather than a report. So it becomes one here too.
    for attempt in (1, 2):
        assembled = '\n\n'.join(t for _n, t in written if t)
        try:
            clashes = contradict.find_stable(assembled, runs=3)
        except Exception as e:
            print(f'  the contradiction check could not run — {str(e)[:50]}', flush=True)
            break
        if not clashes:
            if attempt == 1:
                print('  read back for contradictions: none', flush=True)
            break
        print(f'  read back for contradictions: {len(clashes)} — repairing', flush=True)
        # LOCATE BY WORD RUN, NOT BY EXACT SUBSTRING — the reader quotes in its own hand, and
        # exact matching found one side of a conflict and missed the other, so half the offending
        # sections were never rewritten and the count never fell.
        texts = [t or '' for _n, t in written]
        hit = set()
        for c in clashes:
            found = set(contradict.locate(c.get('a') or '', texts)) \
                    | set(contradict.locate(c.get('b') or '', texts))
            # A conflict whose sides cannot be located goes to EVERY section rather than to none.
            hit |= found if found else set(range(len(texts)))
        listed = '\n'.join(
            f'  - about beat {c["beat"]}, both answering: {c["question"]}\n'
            f'      one place says: {c["a"]}\n      another says: {c["b"]}' for c in clashes)
        for i in sorted(hit):
            title, txt = written[i]
            u = (settled + '\n\n' + curve_text
                 + f'\n\n=== YOUR SECTION, "{title}" ===\n{txt}\n\n'
                 + f'=== THIS BRIEF CONTRADICTS ITSELF ===\n{listed}\n\n'
                   'Rewrite YOUR section only. Keep every finding and every beat number. Change '
                   'only what is needed so your section no longer conflicts, and settle it by '
                   'the verdicts above — they are fixed, and whichever statement disagrees with '
                   'them is the one that is wrong. If a beat is right for one job and wrong for '
                   'another, say both and name the job each belongs to. Do not resolve it by '
                   'deleting a finding.')
            try:
                new_txt, _ = llm.ask(rules, u, max_tokens=8000, retries=4, timeout=600)
                new_txt = re.sub(r'\A#{1,6} [^\n]*\n+', '', new_txt.lstrip())
                # A REWRITE CAN INTRODUCE A FABRICATED QUOTE, and the quote repair ran long
                # before this. Measured on the Cruel Princess: three composed quotes reached the
                # saved brief, all in sections this loop had rewritten. Re-check here, and keep
                # the rewrite only if it is at least as clean as what it replaced.
                before = len(quotes.drifted(txt, BIG))
                after = quotes.drifted(new_txt, BIG)
                if len(after) > before:
                    listed2 = '\n'.join(f'  - "{q}"' for q in after)
                    try:
                        new_txt2, _ = llm.ask(
                            rules,
                            f'{u}\n\n=== YOUR REWRITE ===\n{new_txt}\n\n'
                            f'=== IT INTRODUCED {len(after)} QUOTE(S) THAT ARE NOT COPIES ===\n'
                            f'{listed2}\n\nRewrite again. Keep the contradiction fixed and every '
                            f'finding. Quote a SHORTER run that is an exact copy, or drop the '
                            f'quote marks and say it in your own words.',
                            max_tokens=8000, retries=3, timeout=600)
                        new_txt2 = re.sub(r'\A#{1,6} [^\n]*\n+', '', new_txt2.lstrip())
                        if len(quotes.drifted(new_txt2, BIG)) <= len(after):
                            new_txt = new_txt2
                    except Exception:
                        pass
                written[i] = (title, new_txt)
            except Exception:
                pass
    else:
        left = 0
        try:
            left = len(contradict.find_stable('\n\n'.join(t for _n, t in written if t), runs=3))
        except Exception:
            pass
        if left:
            print(f'  {left} CONTRADICTION(S) STILL IN THE BRIEF after 2 repairs', flush=True)

    # ASSEMBLED AFTER THE READ-BACK, NOT BEFORE. It used to be built here-minus-fifty-lines, so
    # every repair the loop made was written into `written` and then discarded when this stale
    # `body` was saved. The file on disk never once held a repaired section — which is why an
    # audit of the saved brief kept finding contradictions the loop had reported repairing, and
    # why the count never fell no matter what was fixed upstream of it. Assemble last.
    body = [f'# Brief for the writer — {code}', '']
    for title, txt in written:
        if title.startswith('Where you hand over') and txt and scene_block:
            txt = txt.rstrip() + '\n\n' + scene_block
        # THE SEVEN SECTION HEADINGS ARE THE TOOL'S, NOT THE MODEL'S. Left to choose, it wrote
        # six sections at one level and the seventh at another, so the brief read as six parts
        # with a footnote — and a reader scanning for a part could miss it. Any heading the model
        # opened with is replaced by the agreed title, at one level, in the agreed order.
        body.append(f'# {title}\n\n' + (re.sub(r'\A#{1,6} [^\n]*\n+', '', txt.lstrip()) if txt else
                    f'*(this section could not be written — the material it rests '
                    f'on is recorded in brief_{code}.json)*'))
        body.append('\n---\n')

    out = os.path.join(HERE, f'brief_{code}.md')
    open(out, 'w').write('\n'.join(body))
    ok = sum(1 for _t, x in written if x)
    print(f'\n  {ok} of {len(written)} sections written · brief at {out}')


if __name__ == '__main__':
    if '--rules' in sys.argv:
        r = rules_text()
        print(r)
        print(f'\n[{len(r):,} chars of writing rules, extracted verbatim]')
    else:
        main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
