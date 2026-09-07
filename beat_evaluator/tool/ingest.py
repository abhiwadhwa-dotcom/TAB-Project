"""
A WRITER'S SUBMISSION BECOMES A BEAT TABLE — mechanically, with nothing retyped by hand.

The intake page saves what a writer sends into the artifact's own store; those rows are pulled
down as JSON. Everything after that used to be me copying their beats into a file and passing
their PS on a command line, which is exactly the step where a writer's own words get quietly
reshaped — a smart quote normalised, a line wrapped, an ellipsis tidied. Their words are the
evidence the whole brief rests on, so they are moved across byte for byte and the move is
checked before anything is read.

    python3 ingest.py subs/submissions/sub_1788777196653_a4kr4.json          derives the code
    python3 ingest.py subs/submissions/sub_....json SHLOK01                  names it
    python3 ingest.py --list subs/submissions                                who has submitted

WHAT IT REFUSES TO DO:
  * It does not clean up, reflow, renumber or spell-correct a writer's beats. Their structure is
    their structure; intake.py splits on it and a wrong split is visible rather than silent.
  * It does not invent a base. If the writer chose one on the page, that is the one used.
  * It does not proceed if the text it wrote out differs by a single character from the text the
    writer sent.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'router'))

SUBS = os.path.join(HERE, 'submissions')
BT = os.path.join(HERE, '..', 'data', 'beat_tables')


def load(path):
    """The submission as the writer sent it. The db wraps rows; older dumps do not."""
    d = json.load(open(path, encoding='utf-8'))
    return d.get('data', d)


def code_for(sub, taken):
    """WRITER01, WRITER02 — their own name, so a brief is findable by who wrote it."""
    stem = re.sub(r'[^A-Z]', '', (sub.get('who') or 'WRITER').upper())[:10] or 'WRITER'
    n = 1
    while f'{stem}{n:02d}' in taken:
        n += 1
    return f'{stem}{n:02d}'


def existing():
    return ({f[:-5] for f in os.listdir(BT) if f.endswith('.json')}
            | {f[:-4] for f in os.listdir(SUBS) if f.endswith('.txt')})


def listing(d):
    rows = []
    for f in sorted(os.listdir(d)):
        if not f.endswith('.json'):
            continue
        s = load(os.path.join(d, f))
        rows.append((s.get('sent', ''), s.get('who', '?'), s.get('title', ''),
                     s.get('base', '?'), s.get('beats', '?'), f))
    for sent, who, title, base, n, f in sorted(rows):
        print(f'  {sent[:16]:<17} {who:<12} {str(n):>3} beats  {base:<5} {title[:28]:<30} {f}')
    print(f'\n  {len(rows)} submission(s) in {d}')


def main():
    if sys.argv[1] == '--list':
        return listing(sys.argv[2])

    path = sys.argv[1]
    sub = load(path)
    text, ps = sub.get('text') or '', (sub.get('ps') or '').strip()
    base = (sub.get('base') or 'rof').strip().lower()
    if not text.strip():
        sys.exit('the submission carries no beats — nothing to read')
    code = sys.argv[2] if len(sys.argv) > 2 else code_for(sub, existing())

    print(f'  {sub.get("who","?")} — "{sub.get("title","")}" — {sub.get("beats","?")} beats, '
          f'base {base}, sent {sub.get("sent","?")[:16]}')
    print(f'  filed as {code}\n')

    out = os.path.join(SUBS, f'{code}.txt')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    # VERIFY THE MOVE, DO NOT TRUST IT. Their words are the evidence; a character lost here is a
    # quote in the brief that does not match what they wrote.
    back = open(out, encoding='utf-8').read()
    if back != text:
        sys.exit(f'the beats did not survive being written out — {len(text)} chars in, '
                 f'{len(back)} out. Nothing further has run.')
    print(f'  beats written verbatim to {os.path.relpath(out, HERE)} ({len(text):,} chars)')
    if ps:
        print(f'  PS carried across ({len(ps):,} chars): "{ps[:72]}..."')
    else:
        print('  no PS submitted — the hook section will read beat 1 alone')

    import intake
    beats, how = intake.split_beats(text)
    print(f'\n  split into {len(beats)} beats on {how}')
    if str(sub.get('beats')) not in ('', 'None', str(len(beats))):
        print(f'  NOTE — the page counted {sub.get("beats")} beats, the split found {len(beats)}. '
              f'Their numbering is being followed; check it if that gap looks wrong.')
    print()
    table, rows = intake.build(beats, code, base, ps or 'Base')
    ok = intake.report(rows)
    dst = os.path.join(BT, f'{code}.json')
    json.dump(table, open(dst, 'w'), indent=1)
    print(f'\n  beat table written to {os.path.relpath(dst, HERE)}')
    print(f'  next:  python3 write.py {code}')
    sys.exit(0 if ok else 0)


if __name__ == '__main__':
    main()
