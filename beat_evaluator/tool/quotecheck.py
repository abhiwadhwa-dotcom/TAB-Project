"""
EVERY QUOTED RUN IN A BRIEF, TRACED TO ITS SOURCE — the check that the brief's authority is real.

A brief's whole standing with a writer is that each claim quotes the line it rests on. Measured on
the first brief nobody checked (Shlok, 2026-09-07): 32 of 39 quotes were exact and 7 had drifted —
a tense changed in the writer's own beat, his name swapped for a pronoun, dropped words, a corpus
question reworded into one the corpus never asks. None of it changed a finding, and all of it is
the kind of thing a writer notices when they check their own line.

The writing step now repairs drifted quotes as it goes (write.py). This is the independent audit
of the finished brief, and it uses the same definition of a quote — `quotes.py` — so the two can
never disagree about what counts.

    python3 quotecheck.py CODE

Checked against the only three places a quote may come from: the writer's own beat table, the
corpus, and the base episode text.
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import quotes

KB = os.path.join(HERE, '..', 'model')
BT = os.path.join(HERE, '..', 'data', 'beat_tables')


def sources(code):
    tbl = json.load(open(os.path.join(BT, f'{code}.json'), encoding='utf-8'))
    hay = [tbl.get('ps') or '']
    for b in tbl['beats']:
        hay += [b.get('what_happens', ''), b.get('underlying_emotion', ''), b.get('listener_state', '')]
    for f in glob.glob(os.path.join(KB, '**', '*.md'), recursive=True):
        hay.append(open(f, encoding='utf-8').read())
    return tbl, quotes.haystack(*hay)


def main():
    # CONTROLS FIRST. The first version of this audit used a regex per quote style and reported
    # 48 drifted quotes where there were 7. No count below means anything unless these hold.
    print(f'CONTROL 1  the shared quote module\'s own controls pass: {quotes.selftest()}')

    code = sys.argv[1]
    tbl, big = sources(code)
    real = tbl['beats'][0]['what_happens'][:120]
    fake = 'The moon goddess wept openly as the seventh candle guttered in the northern hall.'
    r, f = quotes.is_verbatim(real, big), quotes.is_verbatim(fake, big)
    print(f'CONTROL 2  a real sentence from the beat table is found: {r}   (must be True)')
    print(f'           an invented sentence is found: {f}   (must be False)')
    if not r or f:
        sys.exit('CONTROL 2 FAILED — the haystack is wrong.')

    brief = open(os.path.join(HERE, f'brief_{code}.md'), encoding='utf-8').read()
    qs = quotes.extract(brief)
    bad = quotes.drifted(brief, big)
    print(f'\n  {len(qs)} distinct quoted runs of 25+ characters in the brief')
    print(f'  traced to the writer\'s beats, the corpus, or the base text: {len(qs) - len(bad)}')
    print(f'  NOT FOUND ANYWHERE — composed, not copied: {len(bad)}')
    for q in bad:
        print(f'    - {q[:170]}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
