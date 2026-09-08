"""
EVERY QUESTION ABOUT A BEAT IS ANSWERED ONCE, IN ONE PLACE, BEFORE ANY OF THE BRIEF IS WRITTEN.

WHY. The brief's seven parts are written at the same time, none able to see the others, and each
was free to reach its own verdict about the same beat. Measured on Shlok's Catalyst, 2026-09-07:
one part told him beats 4 and 5 hand the middle stretch a fully seeded compulsion; the next told
him they carry no compulsion signal at all. Same question, opposite answers, both printed.

WHAT A CONTRADICTION IS, EXACTLY — Abhi, 2026-09-07. Two different answers to the SAME question
about the same beat. Two different answers to DIFFERENT questions about the same beat are not a
contradiction and must never be collapsed into one: beat 1 can fail to catch what the PS promised
and still do the opening's job correctly, and a writer needs both. So a beat does not get A
verdict. It gets ONE ROW PER JOB IT CARRIES, each naming its job, each answered once.

    job                     where the requirement comes from
    the PS handoff          the writer's own PS, against their beat 1
    the opening             the named shape's Opening arc cells
    the midpoint            the named shape's Midpoint arc cells
    the pre-merge           the named shape's Pre-merge arc cells
    the handover            the merge entry's required states and diagnostic test

A shape that was not named contributes NO rows. That is the point: when the router cannot tell
two shapes apart, nothing is graded against either — see write.fields_for_section.

COUNTED, NOT REVIEWED, like the per-beat curve. Any requirement that comes back without a
verdict is asked again on its own; one still unanswered is reported as unjudged, and the run says
so rather than passing quietly.

    python3 checks.py CODE
"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import beatsource
import kb
import llm

VERDICTS = ('delivered', 'not_delivered', 'partly', 'no_beat')

# Which corpus fields carry a requirement a writer's beats can be measured against, and the job
# each one belongs to. A field not listed here states what a shape IS, not what a beat must do,
# and is description rather than a test.
JOBS = [
    # THE PS IS A JOB — Abhi, 2026-09-07. It was the most-discussed thing in a brief (six of eight
    # sections touched it) and the only major one with nothing settled about it, which is exactly
    # why it drifted in six places. Its requirement is measured against the writer's PS, not
    # their beats, so these rows carry subject='ps'.
    ('the PS',        'ps_win',   ('PS EXIT STATE', 'HOW IT BUILDS', 'FINAL LINE DELIVERY'), 'ps'),
    ('the PS',        'ps_fail',  ('WHICH MOVE BREAKS IT', 'WRONG EXIT STATE DELIVERED'), 'ps'),
    ('the opening',   'arc',      ('Opening / CHARACTER ARC', 'Opening / LISTENER ARC',
                                   'Opening / STAGE TRANSITION SIGNAL'), 'beats'),
    ('the midpoint',  'arc',      ('Midpoint / CHARACTER ARC', 'Midpoint / LISTENER ARC',
                                   'Midpoint / STAGE TRANSITION SIGNAL'), 'beats'),
    ('the pre-merge', 'arc',      ('Pre-merge / CHARACTER ARC', 'Pre-merge / LISTENER ARC'), 'beats'),
    ('the handover',  'handover', ('REQUIRED CHARACTER STATE', 'REQUIRED LISTENER STATE',
                                   'THE DIAGNOSTIC TEST'), 'beats'),
]

# THE FIX TRAVELS WITH THE FINDING. Fix material used to be routed to a section by the name of
# the field it lived in, so a failing opening was told "the corpus does not offer a recovery
# instruction" while that shape's worked paths for the opening — three of them, with script codes
# — sat unread in the same entry. Measured 2026-09-07: three of the four kinds of problem have
# repair material in the corpus and only the merge genuinely has none.
FIX_FIELDS = {
    'the opening':   ('Opening / ILLUSTRATIVE PATHS',),
    'the midpoint':  ('Midpoint / ILLUSTRATIVE PATHS',),
    'the pre-merge': ('Pre-merge / ILLUSTRATIVE PATHS',),
    'the PS':        ('THE FIX', 'WRITING GUIDANCE'),
    'the handover':  (),          # measured: zero fix fields across all 10 handover entries
    'the PS handoff': (),         # their own PS against their own beat 1 — no corpus repair exists
}

SYSTEM = (
 "You are given a writer's numbered beats and ONE requirement, copied from a corpus of scripts "
 "that work. You answer one question and nothing else: do these beats deliver that requirement, "
 "and which beat settles it.\n\n"
 "  delivered      the beats meet it\n"
 "  partly         some of it is there and some is not\n"
 "  not_delivered  the beats reach this point and do something else\n"
 "  no_beat        the beats stop before this could happen at all — NOT a fault, say so plainly\n\n"
 "RULES:\n"
 "- Judge only against the requirement given. Do not import what you know about this kind of "
 "story, and do not judge the writing's quality.\n"
 "- Name the ONE beat number that settles it, or 0 if no beat does.\n"
 "- A requirement about a scene that comes AFTER the beats end is `no_beat`, never "
 "`not_delivered`. The writer has not failed to write a scene they have not reached.\n"
 "- The reason must quote or point at what the beat actually says, in under 25 words.\n\n"
 "Reply with exactly three lines and nothing else:\n"
 "VERDICT: <delivered|partly|not_delivered|no_beat>\n"
 "BEAT: <number, or 0>\n"
 "WHY: <under 25 words>")

PS_REQUIREMENT = (
 "The listener arrives at beat 1 holding whatever state the writer's own PS just put them in. "
 "Beat 1 must take up that state — spending the specific promise, question or expectation the PS "
 "created, rather than opening on something the PS did not point at.\n\n"
 "=== THE PS, IN THE WRITER'S OWN WORDS ===\n")


def _ask(job, field, requirement, beats, subject='beats', fix='', ps=''):
    material = (f"=== THE WRITER'S OWN PS ===\n{ps}" if subject == 'ps' else beats)
    u = (f'{material}\n\n=== THE REQUIREMENT — {job}, from the corpus field "{field}" ===\n'
         f'{requirement}\n\nAnswer for this requirement only.')
    try:
        txt, _ = llm.ask(SYSTEM, u, max_tokens=1200, retries=4, timeout=300)
    except Exception:
        return None
    v = re.search(r'VERDICT:\s*(\w+)', txt or '', re.I)
    b = re.search(r'BEAT:\s*(\d+)', txt or '', re.I)
    w = re.search(r'WHY:\s*(.+)', txt or '', re.I)
    if not v or v.group(1).lower() not in VERDICTS:
        return None
    return dict(job=job, field=field, requirement=requirement.strip(),
                verdict=v.group(1).lower(), beat=int(b.group(1)) if b else 0,
                why=(w.group(1).strip()[:150] if w else ''), subject=subject, fix=fix)


def requirements(code, plan):
    """Every requirement these beats will be measured against, and where each came from."""
    out = []
    tbl = beatsource.load(code)
    ps = (tbl.get('ps') or '').strip()
    if ps and ps.lower() != 'base':
        out.append(('the PS handoff', 'the writer\'s own PS', PS_REQUIREMENT + ps,
                    'beats', ''))
    idx = kb.load_index()
    for eid, delivered in plan:
        kind = idx.get(eid, {}).get('kind')
        for job, want_kind, fields, subject in JOBS:
            if kind != want_kind:
                continue
            fix = ''
            for ff in FIX_FIELDS.get(job, ()):
                if ff in idx[eid]['fields']:
                    t = kb.fetch(eid, [ff], caller='checks:fix')
                    body = t.split(ff, 1)[-1].strip()
                    if body:
                        fix = f'{ff} (from {eid})\n{body}'
                        break
            for f in fields:
                # ONLY what the plan actually delivered. A shape the router could not name is
                # delivered as description, so none of its cells appear here and nothing is
                # graded against it.
                if f in (delivered or []) and f in idx[eid]['fields']:
                    txt = kb.fetch(eid, [f], caller='checks')
                    body = txt.split(f, 1)[-1].strip()
                    if body:
                        out.append((job, f'{eid} / {f}', body, subject, fix))
    return out


def run(code, plan):
    reqs = requirements(code, plan)
    if not reqs:
        return [], []
    beats = beatsource.render(code, 'checks')
    ps = (beatsource.load(code).get('ps') or '').strip()
    go = lambda a: _ask(a[0], a[1], a[2], beats, a[3], a[4], ps)
    rows = [None] * len(reqs)
    with ThreadPoolExecutor(max_workers=4) as ex:
        for i, r in enumerate(ex.map(go, reqs)):
            rows[i] = r
    # COUNTED, NOT REVIEWED — anything unanswered is asked again on its own.
    missing = [i for i, r in enumerate(rows) if r is None]
    if missing:
        with ThreadPoolExecutor(max_workers=3) as ex:
            for i, r in zip(missing, ex.map(lambda i: go(reqs[i]), missing)):
                rows[i] = r
    unjudged = [reqs[i][1] for i, r in enumerate(rows) if r is None]
    return [r for r in rows if r], unjudged


# ONE JOB, ONE OWNER — Abhi's call, 2026-09-07, after the cause was measured: the PS was passed
# judgement on by six of eight sections, beat 1 by six, the merge by five. The midpoint and the
# pre-merge, the only two owned by a single section, never once contradicted themselves in any
# rebuild. Six sections judging one thing will eventually judge it two ways, and no rule prevents
# that — six rules were added and each one reduced it without ending it.
#
# So a job's verdict is STATED in exactly one section. Others may still talk about the beat, the
# story and the craft; they simply stop issuing second opinions, and where they need a verdict
# they point at it rather than reword it. The reading order does not change.
#
# `stages` and `failure` split the same rows between them BY VERDICT, so a stage lands in one or
# the other and never in both — which is what let them disagree about beats 4 and 5.
OWNS = {
    'hook':     lambda r: r['job'] in ('the PS', 'the PS handoff'),
    'stages':   lambda r: r['job'] in ('the opening', 'the midpoint', 'the pre-merge')
                          and r['verdict'] == 'delivered',
    'failure':  lambda r: r['job'] in ('the opening', 'the midpoint', 'the pre-merge')
                          and r['verdict'] in ('not_delivered', 'partly'),
    'handover': lambda r: r['job'] == 'the handover',
}


def as_text(rows, unjudged, section=None):
    """The settled verdicts. With `section`, only the ones that section OWNS are stated."""
    if not rows and not unjudged:
        return ''
    mine, theirs = rows, []
    if section is not None:
        own = OWNS.get(section)
        if own is None:
            mine, theirs = [], rows
        else:
            mine = [r for r in rows if own(r)]
            theirs = [r for r in rows if not own(r)]
    out = ['THE SETTLED VERDICTS — every question about a beat, answered once, before any of this',
           'brief was written. THESE ARE FIXED. Quote them. Do not re-judge a beat, do not soften',
           'or strengthen a verdict, and never write a sentence that contradicts one.',
           '',
           'A beat may hold several rows because it has several jobs. A beat can be `delivered`',
           'for one job and `not_delivered` for another — that is not a conflict, and BOTH must',
           'reach the writer, each said in terms of the job it belongs to.',
           '',
           'USE THE VERDICT WORD THE ROW USES. Do not invent a vocabulary for it. `no_beat` means',
           'the beats stop before this could happen and IS NOT A FAULT — never render it as "not',
           'delivered", never as a failure, never as three different phrases in one section. One',
           'section rendered a single `no_beat` row as "NOT DELIVERED", "NOT ASSESSABLE" and "NOT',
           'DELIVERED (no beat)" in three consecutive paragraphs.',
           '',
           'NEVER PUT A BEAT ON A "DO NOT TOUCH" OR "PROTECT THIS" LIST IF ANY ROW BELOW MARKS IT',
           '`not_delivered` OR `partly`. That is the fault this whole step exists to remove: one',
           'part of a brief telling a writer to leave beat 9 alone while another tells them to',
           'change it. If part of such a beat is worth keeping, say WHICH PART — name the thing to',
           'keep and the thing to change in the same sentence, so the writer is never handed two',
           'instructions and left to choose. A beat every row marks `delivered` may be protected',
           'freely.',
           '']
    for job in dict.fromkeys(r['job'] for r in mine):
        out.append(f'  {job.upper()}')
        for r in [x for x in mine if x['job'] == job]:
            where = f'beat {r["beat"]}' if r['beat'] else 'no beat'
            out.append(f'    {r["verdict"]:<14} {where:<9} {r["why"]}')
            out.append(f'                   requirement: {r["field"]}')
            if r.get('fix'):
                out.append('       THE CORPUS\'S OWN REPAIR FOR THIS, to be delivered rather than '
                           'composed:')
                for ln in r['fix'].splitlines():
                    out.append(f'         {ln}')
            elif r['verdict'] in ('not_delivered', 'partly'):
                out.append('       NO REPAIR EXISTS IN THE CORPUS for this one. Give the two ends '
                           '— the beat they reach and the state required — and stop.')
        out.append('')
    if theirs:
        out += ['SETTLED ELSEWHERE — these are answered in another part of the brief and are NOT',
                'yours to judge. You may mention the beat and the story; you may not state, soften,',
                'strengthen or reword a verdict on these. Point at them instead:',
                '  ' + '; '.join(sorted({f"{r['job']} (beat {r['beat']})" if r['beat']
                                         else r['job'] for r in theirs})),
                '']
    # THE PROTECT LIST IS COMPUTED, NOT WORKED OUT. Told the rule, a section still wrote "Do not
    # touch beat 10 ... no row marks it not_delivered" in the same brief that marked beat 10
    # not_delivered — twice, on two different beats, in two rebuilds. It was deriving a claim
    # about the rows instead of reading one. So the derivation is done here, once, and handed over.
    flagged = sorted({r['beat'] for r in rows
                      if r['beat'] and r['verdict'] in ('not_delivered', 'partly')})
    clean = sorted({r['beat'] for r in rows if r['beat']} - set(flagged))
    out += ['WHICH BEATS MAY BE PROTECTED — computed from the rows above, not to be worked out',
            'again:',
            f'  a row marks these, so they may NEVER go on a "do not touch" list : '
            f'{flagged or "none"}',
            f'  no row marks these, so they may be protected freely              : '
            f'{clean or "none"}',
            '  Any beat named in neither list has no row at all: it was read and judged for',
            '  movement but measured against no requirement, so say that rather than protecting it.',
            '']
    if unjudged:
        out += ['REQUIREMENTS THAT COULD NOT BE JUDGED — say so plainly; no finding may rest on',
                'them: ' + '; '.join(unjudged), '']
    return '\n'.join(out)


def scope(plan):
    """HOW BIG THE REPAIR IS — delivered from the corpus, never computed.

    28 of the 29 recorded mistakes carry a stored FIX SCOPE, each written by someone who read
    the scripts in that cluster. Reading them, the corpus's own reasoning is the unit test stated
    28 times over: every beat-level entry names one or two specific beats, every arc-level entry
    names a whole section or stage, and the single concept-level entry names a premise.

    THE TOOL DOES NOT COMPUTE ONE. Two reasons, both measured 2026-09-07. A fix's own text does
    not state its size — half say nothing explicit, and one entry stored as Arc-level has a fix
    text reading "one beat". And a computed scope cannot be validated: of the 32 scripts the ROF
    failure entries cite, ZERO are placed in a winning shape, so the stage verdicts a computation
    would need can never be produced for the very scripts whose scope the corpus records. The
    two libraries are disjoint by construction. An earlier attempt to compute it — counting the
    beats that change — scored a five-beat removal as beat-level and was retired.

    So: a scope is delivered when a mistake fires, and NOT ASSIGNED when none does.
    Where two fire and disagree, the WIDEST wins, per the corpus.
    """
    idx = kb.load_index()
    RANK = {'concept': 3, 'arc': 2, 'beat': 1}
    best = None
    for eid, delivered in plan:
        if idx.get(eid, {}).get('kind') != 'failure':
            continue
        if 'FIX SCOPE' not in idx[eid]['fields']:
            continue
        body = ' '.join(kb.fetch(eid, ['FIX SCOPE'], caller='checks:scope')
                        .split('FIX SCOPE', 1)[-1].split())
        lvl = next((k for k in RANK if body.lower().startswith(k)), None)
        if lvl and (best is None or RANK[lvl] > RANK[best[0]]):
            best = (lvl, body, eid)
    return best


def tally(rows):
    """THE VERDICT THE TOOL ALREADY HAS, and never said.

    Abhi, 2026-09-08: the day-one tool told him whether an arc would work; this one refuses,
    because an ungrounded verdict is what produced an invented finding. But a grounded one is
    already sitting here — twelve requirements were settled on one submission, each judged, each
    with a deciding beat, and the brief reported the parts and never added them up.

    This is a COUNT, not a prediction. It says what the arc delivers of what the corpus asks;
    it never says the arc will or will not succeed.
    """
    judged = [r for r in rows if r['verdict'] != 'no_beat']
    ok = [r for r in judged if r['verdict'] == 'delivered']
    part = [r for r in judged if r['verdict'] == 'partly']
    bad = [r for r in judged if r['verdict'] == 'not_delivered']
    ahead = [r for r in rows if r['verdict'] == 'no_beat']
    return dict(judged=len(judged), delivered=len(ok), partly=len(part),
                not_delivered=len(bad), past_the_end=len(ahead),
                failing=[(r['job'], r['beat']) for r in part + bad])


def summary(rows, unjudged, fix_scope=None):
    """The one list at the end, assembled FROM the verdicts rather than written afresh.

    Written freshly it would be a summary that can disagree with the brief above it, which is
    the fault it exists to remove. A stage with nothing wrong says so out loud, so a writer can
    tell 'this is fine' from 'nobody looked at this'."""
    t = tally(rows)
    out = []
    if t['judged']:
        line = (f"{t['delivered']} of {t['judged']}" if t['judged'] else 'none')
        out += ['WHAT THIS ARC DELIVERS — the count, and it opens the closing list before anything',
                'else. It is a COUNT of what was measured, never a prediction that the arc will or',
                'will not work. Say it in the writer\'s terms, with the number:',
                f'  delivers {line} of the things the corpus asks of it',
                f'  fully delivered {t["delivered"]} · partly {t["partly"]} · '
                f'not delivered {t["not_delivered"]}'
                + (f' · {t["past_the_end"]} sit past where the beats end and are not faults'
                   if t['past_the_end'] else ''),
                ('  what it misses: ' + '; '.join(f'{j} (beat {b})' if b else j
                                                  for j, b in t['failing'])
                 if t['failing'] else '  it misses none of them'),
                '']
    if fix_scope:
        lvl, body, eid = fix_scope
        out += ['HOW BIG THIS REPAIR IS — the corpus\'s own answer, recorded against the mistake',
                'that fired. Open the closing list with it, in the writer\'s terms, before any',
                'stage line. Do not soften it, do not widen it, do not recompute it:',
                f'  {body}',
                f'  (from {eid})', '']
    else:
        out += ['HOW BIG THIS REPAIR IS — NOT ASSIGNED. No recorded mistake fired, and the corpus',
                'stores a repair size only against its recorded mistakes. Say plainly that the size',
                'of the job is not something this run can tell them, rather than estimating it.', '']
    out += ['THE STAGE-BY-STAGE LIST FOR THE END OF THE BRIEF — build it from exactly these rows,',
            'one line per job, in this order, changing nothing:', '']
    order = ['the PS handoff', 'the opening', 'the midpoint', 'the pre-merge', 'the handover']
    for job in order:
        mine = [r for r in rows if r['job'] == job]
        if not mine:
            # NOT "NOT CHECKED". Every beat of this stage was read, judged for movement, and
            # tested against every documented failure. The one thing that did not happen is the
            # comparison against a shape's rules for this stage, because no shape was named.
            # Written as NOT CHECKED it read to Abhi as though nobody had looked at the stage
            # at all — which is the opposite of what the brief above it actually does.
            out.append(f'  {job}: READ BUT NOT MEASURED AGAINST A SHAPE. Say exactly that: these')
            out.append('     beats were read and judged, and no known mistake was found in them,')
            out.append('     but they were not compared with what a particular shape requires,')
            out.append('     because the shape could not be named. Point the writer at what the')
            out.append('     brief above DOES say about these beats rather than implying silence.')
            continue
        bad = [r for r in mine if r['verdict'] in ('not_delivered', 'partly')]
        none = [r for r in mine if r['verdict'] == 'no_beat']
        if bad:
            for r in bad:
                out.append(f'  {job}: CHANGE — {r["verdict"]} at '
                           f'{"beat " + str(r["beat"]) if r["beat"] else "no beat"} — {r["why"]}')
        elif none and len(none) == len(mine):
            out.append(f'  {job}: the beats stop before this — nothing to change yet.')
        else:
            out.append(f'  {job}: nothing to change.')
    if unjudged:
        out.append(f'  plus {len(unjudged)} requirement(s) that could not be judged — name them.')
    return '\n'.join(out)


def main():
    import pick
    code = sys.argv[1]
    sels = [pick.select_arc(code, 'rof', beatsource.render(code, 'checks'))]
    plan = pick.fetch_plan(sels)
    rows, unjudged = run(code, plan)
    print(as_text(rows, unjudged))
    print(summary(rows, unjudged))
    print(f'\n  {len(rows)} requirement(s) judged, {len(unjudged)} unjudged')


if __name__ == '__main__':
    main()
