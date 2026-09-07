"""
TURN A WRITER'S BEATS INTO WHAT THE TOOL READS.

A writer submits one column: what happens in each beat. The tool reads three — what happens,
what the CHARACTER feels, what the LISTENER feels. Those last two are where nearly every finding
comes from: a collapse after a peak shows up in the listener column, a dismissal of a signal
shows up in the character column.

Until now that gap was bridged by hand. This closes it.

THE DANGER, AND WHY THIS FILE IS CAREFUL. The two derived columns become the EVIDENCE for every
finding in the brief. Every other check in this tool verifies a quote against the beats — but if
the beats themselves contain a state the tool invented, the quote checks out and the finding is
still false. This is the one place where invention cannot be caught downstream, so it is caught
here:

  * A derived state must be grounded in the writer's OWN WORDS for that beat. It reads what they
    wrote; it does not decide what should be happening.
  * NO NEW PEOPLE, PLACES OR EVENTS. Any capitalised name in a derived column must appear in the
    writer's beat. Checked mechanically, no model involved, and a violation is reported per beat.
  * A state that cannot be read from the beat is returned as UNREADABLE, never filled in. A beat
    the tool cannot read is a beat the writer should be asked about.
  * The writer's own columns win. If they supplied a character or listener line, it is kept
    verbatim and nothing is derived over it.

Beat splitting is DETERMINISTIC — numbered lines, or blank-line-separated paragraphs. No model
decides where a writer's beats begin and end; that is their structure, not ours.

    python3 intake.py beats.txt CODE [rof|fitp] [PS-label]
    python3 intake.py --from-table CODE NEWCODE     rebuild a known script's states, for testing
"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))
import llm

BT = os.path.join(HERE, '..', 'data', 'beat_tables')

SYSTEM = (
 "You read ONE beat from a writer's beat plan for the opening act of an audio drama, and report "
 "two things that are already in it.\n\n"
 "1. CHARACTER — the specific internal state of the person the beat is about. Specific, not "
 "generic: 'shame at her own weakness, worn smooth by years of it' rather than 'she feels sad'.\n"
 "2. LISTENER — what the beat pulls the listener toward. Again specific: 'lean-in curiosity — "
 "will she fight back?' rather than 'the listener is interested'.\n\n"
 "THE RULES, AND THEY MATTER MORE THAN THE PROSE:\n"
 "- Report only what THIS BEAT supports. You are reading the writer's words, not improving them "
 "and not deciding what ought to happen next.\n"
 "- NAME NO PERSON, PLACE OR OBJECT that is not in the beat. No inventing a Damon, a bond, a "
 "prophecy, a mother, where the beat mentions none.\n"
 "- Do not carry in what you know about this kind of story. If the beat is plain, say the plain "
 "thing.\n"
 "- If the beat genuinely does not support a reading — a pure scene-setting line with no one in "
 "it — answer the single word UNREADABLE for that column. That is a correct answer and a useful "
 "one.\n\n"
 "Reply with exactly two lines and nothing else:\n"
 "CHARACTER: <one sentence, or UNREADABLE>\n"
 "LISTENER: <one sentence, or UNREADABLE>")


def split_beats(text):
    """The writer's own structure decides the beats. Numbered lines first, then paragraphs."""
    lines = [l.rstrip() for l in text.split('\n')]
    numbered = [l for l in lines if re.match(r'^\s*\d+[.)]\s+\S', l)]
    if len(numbered) >= 3:
        out, cur = [], None
        for l in lines:
            m = re.match(r'^\s*\d+[.)]\s+(.*)$', l)
            if m:
                if cur:
                    out.append(cur.strip())
                cur = m.group(1)
            elif cur is not None and l.strip():
                cur += ' ' + l.strip()
        if cur:
            out.append(cur.strip())
        return out, 'numbered lines'
    paras = [p.strip().replace('\n', ' ') for p in re.split(r'\n\s*\n', text) if p.strip()]
    return paras, 'blank-line paragraphs'


NAME = re.compile(r'\b([A-Z][a-z]{2,})\b')
COMMON = {'The', 'She', 'He', 'They', 'Her', 'His', 'Their', 'This', 'That', 'There', 'When',
          'What', 'Where', 'Which', 'While', 'And', 'But', 'For', 'Not', 'Nothing', 'Every',
          'Even', 'Only', 'Still', 'Then', 'Now', 'One', 'Something', 'Someone', 'Both',
          'After', 'Before', 'Because', 'Being', 'Having', 'Instead', 'Unreadable'}


def invented_names(beat, derived):
    """Names in the derived text that are not in the writer's beat. Mechanical, no model.

    A capital at the START of a sentence is not a name — flagging 'Flat compliance...' as an
    invented character would silently discard a perfectly good reading, which is worse than the
    invention it is meant to catch."""
    in_beat = {n.lower() for n in NAME.findall(beat)}
    text = derived or ''
    out = []
    for m in NAME.finditer(text):
        before = text[:m.start()].rstrip()
        if not before or before[-1] in '.!?;:—-':      # sentence-initial, not a name
            continue
        n = m.group(1)
        if n in COMMON or n.lower() in in_beat:
            continue
        out.append(n)
    return sorted(set(out))


def read_beat(job):
    i, beat = job
    try:
        txt, _ = llm.ask(SYSTEM, f'THE BEAT:\n{beat}\n\nReport the two states.',
                         max_tokens=4000, retries=4, timeout=300)
    except Exception as e:
        return i, dict(what_happens=beat, underlying_emotion='', listener_state='',
                       note=f'could not be read: {type(e).__name__}')
    ch = li = ''
    for line in txt.splitlines():
        if line.strip().upper().startswith('CHARACTER:'):
            ch = line.split(':', 1)[1].strip()
        elif line.strip().upper().startswith('LISTENER:'):
            li = line.split(':', 1)[1].strip()
    bad = invented_names(beat, ch) + invented_names(beat, li)
    note = ''
    if bad:
        note = f'names not in the beat, so the reading is not used: {bad}'
        ch = li = ''
    for name, val in (('character', ch), ('listener', li)):
        if val.strip().upper() == 'UNREADABLE':
            note = (note + '; ' if note else '') + f'the {name} state could not be read'
    ch = '' if ch.strip().upper() == 'UNREADABLE' else ch
    li = '' if li.strip().upper() == 'UNREADABLE' else li
    return i, dict(what_happens=beat, underlying_emotion=ch, listener_state=li, note=note)


def build(beats, code, base='rof', ps='Base', supplied=None):
    """Derive the two state columns. `supplied` may hold the writer's own, which always win."""
    supplied = supplied or {}
    todo = [(i, b) for i, b in enumerate(beats)
            if not (supplied.get(i, {}).get('underlying_emotion')
                    and supplied.get(i, {}).get('listener_state'))]
    out = {i: dict(what_happens=b, note='',
                   **{k: supplied.get(i, {}).get(k, '') for k in
                      ('underlying_emotion', 'listener_state')})
           for i, b in enumerate(beats)}
    # Report each beat as it lands. Written blind the first time, this ran 39 minutes with
    # nothing on screen while a single beat takes 4 seconds — there was no way to tell a wedged
    # run from a slow one. A batch that cannot be watched cannot be trusted.
    done = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        for i, row in ex.map(read_beat, todo):
            done += 1
            mark = 'read' if (row['underlying_emotion'] and row['listener_state']) else 'NOT READ'
            print(f'    beat {i+1:>3} of {len(beats)}  {mark}'
                  + (f'  — {row["note"][:60]}' if row['note'] else ''), flush=True)
            keep = out[i]
            for k in ('underlying_emotion', 'listener_state'):
                if not keep[k]:
                    keep[k] = row[k]
            keep['note'] = row['note']
    rows = [out[i] for i in range(len(beats))]
    return dict(code=code, base=base, q1_pct=None, ps=ps,
                _source='written by intake.py from a submitted beat list',
                beats=[{k: r[k] for k in ('what_happens', 'underlying_emotion', 'listener_state')}
                       for r in rows]), rows


def report(rows):
    unread = [i + 1 for i, r in enumerate(rows)
              if not (r['underlying_emotion'] and r['listener_state'])]
    invented = [i + 1 for i, r in enumerate(rows) if 'names not in the beat' in (r['note'] or '')]
    print(f'  beats read            : {len(rows) - len(unread)} of {len(rows)}')
    if invented:
        print(f'  READINGS REJECTED for naming people or things not in the beat: {invented}')
    if unread:
        print(f'  BEATS THE TOOL COULD NOT READ — ask the writer about these: {unread}')
        for i in unread:
            print(f'      beat {i}: {rows[i-1]["what_happens"][:80]}')
            if rows[i-1]['note']:
                print(f'         {rows[i-1]["note"]}')
    return not unread


def main():
    if sys.argv[1] == '--from-table':
        # Known-answer mode: take a real script's beats, throw away its two state columns, and
        # rebuild them. The findings a brief draws from the rebuilt table can then be compared
        # with the findings drawn from the original.
        src, dst = sys.argv[2], sys.argv[3]
        d = json.load(open(os.path.join(BT, f'{src}.json')))
        beats = [b['what_happens'] for b in d['beats']]
        print(f'rebuilding {len(beats)} beats of {src} as {dst}, from what_happens alone\n')
        table, rows = build(beats, dst, d.get('base', 'rof'), d.get('ps', 'Base'))
    else:
        path, code = sys.argv[1], sys.argv[2]
        base = sys.argv[3] if len(sys.argv) > 3 else 'rof'
        ps = sys.argv[4] if len(sys.argv) > 4 else 'Base'
        beats, how = split_beats(open(path, encoding='utf-8').read())
        print(f'read {len(beats)} beats from {os.path.basename(path)} (split on {how})\n')
        table, rows = build(beats, code, base, ps)
    ok = report(rows)
    out = os.path.join(BT, f'{table["code"]}.json')
    json.dump(table, open(out, 'w'), indent=1)
    print(f'\n  written to {out}')
    print('  ' + ('ready to run' if ok else
                  'RUN IT ANYWAY IF YOU LIKE, but the unread beats carry no state, so no '
                  'finding can rest on them'))


if __name__ == '__main__':
    main()
