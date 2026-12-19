"""Mechanical checks on a show's opening-shapes file (or draft shape entries). Prints every problem; silence means clean.

Usage: python3 pipeline/beat_evaluator/tools/check_shapes.py <show folder> [entry files...]
With no entry files, checks <show>/knowledge/09_opening_shapes.md shape by shape. Reads <show>/show.json for the
names of shows this one borrows from (source_shows, source_show_words) and what this show holds back (held_back_words),
and the merge points from the scene headings of <show>/knowledge/01_base_anchors.md ("### Scene N — merge point"). Checks, per shape:
- every heading of the standard layout is present, in order;
- no word from another show's world appears, unless the line marks it as not carried over or names a source;
- held-back words in a line that neither states their absence nor marks them a fault are listed to review by eye
  (a show's own winner may carry one legitimately);
- the merge scene named is one of the base's merge points;
- every quoted line is found in the show's own text (chapters, base, promo scripts, knowledge files) — example
  wording a path or example path marks as such is skipped.
"""
import glob, json, os, re, sys

S = os.path.abspath(sys.argv[1]) + '/'
cfg = json.load(open(S + 'show.json'))
def norm(s): return re.sub(r'\s+', ' ', s.replace('\\', '').replace('**', '').replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-').replace('…', '...')).strip().lower().strip(' "\'.,')
SRC = norm(' '.join(open(f).read() for f in [S + cfg['inputs']['chapters'], S + cfg['inputs']['base']] + glob.glob(S + 'inputs/[RNM]CPI*.txt') + glob.glob(S + 'knowledge/*.md')))
words = lambda ws: r'\b(' + '|'.join(re.escape(w) for w in ws) + r')\b' if ws else r'(?!x)x'
OTHER = words(cfg.get('source_show_words', []))
HELD = words(cfg.get('held_back_words', []))
MARKED = r"(not carried over|borrowed from|\(from |source|translated|re-aimed|instead of|rather than|has no|lacks|does not|doesn't|no |" + '|'.join(re.escape(x) for x in cfg.get('source_shows', [])) + ")"
ABSENT = r"\b(no|not|nothing|never|without|absent|held back|holds back|none|does not|doesn't|instead|rather than|drop|cut|removed|unexplained|fault|breaks|what lost|ahead of the show)\b"
# the merge points are the scenes 01_base_anchors.md heads as merge points
MERGE = {int(n) for n in re.findall(r'(?im)^#+\s*scene\s+(\d+)\s*[—-]+\s*merge point', open(S + 'knowledge/01_base_anchors.md').read())}
LAYOUT = ['**Status.**', '**The shape.**', '**How it differs', '### What every winner of this shape does', '**Where its winners differ',
          '### Stages', '#### Opening', '#### Middle', '#### Run-up', '#### Handover', '*Illustrative paths*',
          '### The turn', '### The handover', '### What breaks it', '#### Not a fault on this show', '### An example path']

if len(sys.argv) > 2: entries = [(f.split('/')[-1], open(f).read()) for f in sys.argv[2:]]
else:
    t = open(S + 'knowledge/09_opening_shapes.md').read()
    entries = [(sec.split('\n')[0], sec) for sec in re.split(r'\n(?=## \d+\. )', t)[1:]]
for name, t in entries:
    probs = []
    pos = 0
    for h in LAYOUT:
        i = t.find(h, pos)
        if i < 0: probs.append(f'heading missing or out of order: {h}')
        else: pos = i
    # read whole bullets and paragraphs, so a sentence wrapped across lines is read as one
    units = [u for u in re.split(r'\n(?=\s*(?:- |\d+\. |#|\|))|\n\s*\n', t) if u.strip()]
    review = []
    for u in units:
        one = re.sub(r'\s*\n\s*', ' ', u).strip()
        for m in re.finditer(OTHER, one, re.I):
            if not re.search(MARKED, one, re.I): probs.append(f'another show\'s word "{m.group(0)}" with no source marked: {one[:140]}')
        if re.search(HELD, one, re.I) and not re.search(ABSENT, one, re.I):
            review.append(one[:140])
    scs = sorted({int(x) for x in re.findall(r'(?:merge point|merge|hands? over)[^.\n]{0,60}?scene\s+(\d+)', t, re.I)})
    if not scs: probs.append('no merge scene found')
    elif MERGE and any(s not in MERGE for s in scs): probs.append(f'merge scene not a merge point of the base: {scs} vs {sorted(MERGE)}')
    body = t
    for cut in ['### An example path']:
        if cut in t and 'example wording' in t.split(cut, 1)[1][:400].lower(): body = t.split(cut, 1)[0]
    qs = [q for pair in re.findall(r'\*"([^"\n*]{12,}?)"\*|(?<![\w*])"([^"\n*]{20,}?)"(?![\w*])', body) for q in pair if q]
    qs = [q for q in qs if not re.search(r'in example wording[^.]{0,40}$', body[:body.find(q)][-80:], re.I)]
    for q in qs:
        if not all(norm(p) in SRC for p in re.split(r'\s*(?:\.\.\.|…|/)\s*', q) if len(p.strip()) > 6):
            probs.append(f'quote not found in the show\'s text: "{q[:110]}"')
    print(f'== {name[:60]}: {len(probs)} problem(s); quotes checked {len(qs)}; merge scenes {scs}')
    for p in probs: print('   ', p)
    if review:
        print(f'   to review by eye — a held-back word in a line that does not mark it absent or a fault ({len(review)}):')
        for r in review: print('      ', r)
