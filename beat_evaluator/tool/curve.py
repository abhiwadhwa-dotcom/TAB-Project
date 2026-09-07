"""
ONE RECORDED VERDICT PER BEAT — the guard that stops the tool grading only the handover.

WHY THIS EXISTS, in the corpus's own words: "Grading the merge alone is the failure this
replaces (measured 2026-08-21: the merge carried 8 gates while Opening and Midpoint carried 0,
so fix scope could only ever under-price)... every submitted beat receives its own recorded
verdict... A run with fewer per-beat verdicts than the plan has beats is incomplete and is
rejected. Counted, not reviewed."

It was locked on 2026-09-04 precisely so the tool could not collapse back to the handover, and
it was never built. Measured on the first real writer submission, 2026-09-07: her brief named
beats 3, 4, 5, 9 and 10 and never mentioned 1, 2, 6, 7 or 8. The opening appeared once, the
midpoint not at all. Two of my own decisions stacked to cause it — a shortlisted arc carries no
stage material, and when no failure fires nothing else speaks about the early beats — and the
handover was left as the only part of the tool with anything to say.

THIS READS FROM THE BEATS AND NOTHING ELSE. No shape, no failure entry, no corpus lookup. So it
covers every beat of every submission whether or not an arc was named and whether or not a
failure fired — which is exactly why it is the answer to that gap rather than a patch over it.

    listener   rising · holding · falling      is the listener leaning further in, or slackening
    character  widening · holding · narrowing  is that character's range opening up or closing down
    whose      the person whose interior the beat renders — WITHOUT this, a section writes
               "Talia's range widens at beat 2" and another writes "Talia's range opens only at
               the last beat", because the reading never said whose range moved. Measured on
               Shlok's Catalyst, 2026-09-07, after the lists were added and did not reach it.
    turn       yes/no                          is this the beat where the arc changes direction

COMPLETENESS IS MECHANICAL, NOT TRUSTED. The beats are read in one pass; any beat that comes
back without a verdict is asked again on its own; a beat still unanswered after that is reported
as unjudged and the run is marked incomplete. A partial curve never passes silently — that is
the "counted, not reviewed" clause, and it is the difference between this guard and a promise.

    python3 curve.py CODE
"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import beatsource
import llm

LISTENER = ('rising', 'holding', 'falling')
CHARACTER = ('widening', 'holding', 'narrowing')

SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama and record ONE verdict for "
 "EVERY beat. Not a summary — a row per beat, in order, none skipped.\n\n"
 "For each beat, judged against the beat BEFORE it:\n"
 "  LISTENER   rising | holding | falling      — is the listener leaning further in than they "
 "were, holding where they are, or slackening? Read the LISTENER FEELS line.\n"
 "  CHARACTER  widening | holding | narrowing  — is that person's emotional range opening up, "
 "steady, or closing down? Read the CHARACTER FEELS line.\n"
 "  WHOSE      the ONE person whose interior this beat renders, named exactly as the beat names "
 "them. If the line renders no one's interior, answer nobody. If it renders two, name the one "
 "the beat is chiefly about.\n"
 "  TURN       yes | no                        — is this the beat where the arc changes "
 "direction? Most beats are no.\n\n"
 "Rules:\n"
 "- Beat 1 has nothing before it: judge it against a listener arriving cold.\n"
 "- Judge movement, not quality. A beat can be beautifully written and still be a fall.\n"
 "- Do not skip a beat because it is uneventful. Uneventful is usually 'holding', which is a "
 "verdict.\n"
 "- Reply with ONE LINE PER BEAT and nothing else, exactly:\n"
 "  <beat number> | <listener> | <character> | <whose> | <turn> | <under 12 words why>")


def _parse(txt, n):
    out = {}
    for line in (txt or '').splitlines():
        if '|' not in line:
            continue
        f = [x.strip() for x in line.split('|')]
        m = re.match(r'\s*(\d+)', f[0])
        if not m or len(f) < 4:
            continue
        i = int(m.group(1))
        if not 1 <= i <= n:
            continue
        li = f[1].lower().strip()
        ch = f[2].lower().strip()
        if li not in LISTENER or ch not in CHARACTER:
            continue
        who = f[3].strip()[:24] if len(f) > 3 else ''
        tu = f[4].lower().strip().startswith('y') if len(f) > 4 else False
        out[i] = dict(beat=i, listener=li, character=ch, whose=who, turn=tu,
                      why=(f[5][:90] if len(f) > 5 else ''))
    return out


def _one_beat(job):
    """Ask again for a single beat that came back without a verdict."""
    code, i, beats = job
    lo, hi = max(1, i - 2), min(len(beats), i + 1)
    window = '\n'.join(
        f'{k}. WHAT HAPPENS: {beats[k-1].get("what_happens","")}\n'
        f'   CHARACTER FEELS: {beats[k-1].get("underlying_emotion","")}\n'
        f'   LISTENER FEELS: {beats[k-1].get("listener_state","")}'
        for k in range(lo, hi + 1))
    try:
        txt, _ = llm.ask(SYSTEM, f'{window}\n\nRecord the verdict for beat {i} ONLY.',
                         max_tokens=4000, retries=4, timeout=300)
    except Exception:
        return i, None
    got = _parse(txt, len(beats))
    return i, got.get(i)


def read(code, caller='curve'):
    """Every beat, judged. Returns (rows, missing) — `missing` empty means complete."""
    beats = beatsource.load(code)['beats']
    n = len(beats)
    body = beatsource.render(code, caller)
    rows = {}
    try:
        txt, _ = llm.ask(SYSTEM, f'{body}\n\nRecord a verdict for all {n} beats.',
                         max_tokens=16000, retries=4, timeout=600)
        rows = _parse(txt, n)
    except Exception:
        rows = {}

    # COUNTED, NOT REVIEWED. Anything the first pass skipped is asked for on its own.
    missing = [i for i in range(1, n + 1) if i not in rows]
    if missing:
        with ThreadPoolExecutor(max_workers=4) as ex:
            for i, row in ex.map(_one_beat, [(code, i, beats) for i in missing]):
                if row:
                    rows[i] = row
    still = [i for i in range(1, n + 1) if i not in rows]
    return [rows.get(i) for i in range(1, n + 1)], still


def shape(rows):
    """What the curve says, in beats — never in stages. Runs, turns, and the longest fall."""
    got = [r for r in rows if r]
    if not got:
        return {}
    runs, cur = [], None
    for r in got:
        if cur and cur['listener'] == r['listener']:
            cur['to'] = r['beat']
        else:
            cur = dict(listener=r['listener'], **{'from': r['beat'], 'to': r['beat']})
            runs.append(cur)
    falls = [x for x in runs if x['listener'] == 'falling']
    longest = max(falls, key=lambda x: x['to'] - x['from'], default=None)
    return dict(
        beats=len(rows),
        judged=len(got),
        rising=[r['beat'] for r in got if r['listener'] == 'rising'],
        falling=[r['beat'] for r in got if r['listener'] == 'falling'],
        narrowing=[r['beat'] for r in got if r['character'] == 'narrowing'],
        widening=[r['beat'] for r in got if r['character'] == 'widening'],
        per_person=[(w,
                     [r['beat'] for r in got if (r.get('whose') or '') == w
                      and r['character'] == 'widening'],
                     [r['beat'] for r in got if (r.get('whose') or '') == w
                      and r['character'] == 'narrowing'])
                    for w in dict.fromkeys((r.get('whose') or '') for r in got)
                    if w and w.lower() != 'nobody'],
        holding_listener=[r['beat'] for r in got if r['listener'] == 'holding'],
        turns=[r['beat'] for r in got if r['turn']],
        longest_fall=(dict(start=longest['from'], end=longest['to'],
                           length=longest['to'] - longest['from'] + 1) if longest else None),
        runs=[dict(direction=x['listener'], start=x['from'], end=x['to']) for x in runs],
    )


def as_text(rows, missing):
    """The curve as the writing step receives it — a row per beat, and the gaps named."""
    out = ['THE ARC READ BEAT BY BEAT — one verdict per beat, computed from the beats themselves.',
           'listener: is the listener leaning further in, holding, or slackening.',
           'character: is the character\'s range widening, holding, or narrowing.',
           '']
    for r in rows:
        if not r:
            continue
        out.append(f'beat {r["beat"]:>3} | listener {r["listener"]:<8} | '
                   f'{(r.get("whose") or "nobody")[:14]:<14} {r["character"]:<10} | '
                   f'{"TURN" if r["turn"] else "    "} | {r["why"]}')
    s = shape(rows)
    # THE LISTS, SPELLED OUT. Every section was working out its own "the first widen since beat
    # 2" from the rows above, and two sections reached different answers in the same brief —
    # caught by contradict.py on 2026-09-07, after the settled-verdicts fix had removed the other
    # kind of conflict. A claim of first / only / last is now READ OFF these lines, never derived.
    out += ['',
            'READ ANY "first", "only" or "last" CLAIM OFF THESE LINES. Never work one out '
            'yourself from the rows above — two sections did that and disagreed inside one brief.',
            'AND NEVER RESTATE A BEAT\'S DIRECTION FROM MEMORY. If you say a beat holds, rises, '
            'slackens, opens up or closes down, copy it from that beat\'s row. One section wrote '
            '"beats 4 and 5 both hold" while the list beside it showed beat 5 rising.',
            f'  beats where the listener leans further in : {s.get("rising") or "none"}',
            f'  beats where the listener slackens         : {s.get("falling") or "none"}',
            f'  beats where the listener holds            : {s.get("holding_listener") or "none"}',
            f'  beats where a character opens up          : {s.get("widening") or "none"}',
            f'  beats where a character closes down       : {s.get("narrowing") or "none"}',
            '  WHOSE range moves, per person — never name a person the row does not name:'] + [
            f'    {w:<16} opens up at {o or "no beat"}, closes down at {c or "no beat"}'
            for w, o, c in s.get('per_person', [])] + [
            f'  beats where the arc turns                 : {s.get("turns") or "none"}']
    if s.get('longest_fall') and s['longest_fall']['length'] >= 3:
        f = s['longest_fall']
        out += ['', f'The longest slackening run is beats {f["start"]} to {f["end"]} — '
                    f'{f["length"]} beats in a row where the listener leans out.']
    if s.get('turns'):
        out.append(f'The arc turns at beat(s): {", ".join(str(b) for b in s["turns"])}.')
    if missing:
        out += ['', f'BEATS THAT COULD NOT BE JUDGED: {missing}. Say so plainly in the brief — '
                    f'these beats have no reading behind them and no finding may rest on them.']
    return '\n'.join(out)


def main():
    code = sys.argv[1]
    rows, missing = read(code)
    print(as_text(rows, missing))
    s = shape(rows)
    print(f'\n  {s.get("judged", 0)} of {s.get("beats", 0)} beats judged'
          + (f' — UNJUDGED: {missing}' if missing else ' — complete'))
    sys.exit(0 if not missing else 1)


if __name__ == '__main__':
    main()
