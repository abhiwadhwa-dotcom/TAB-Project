"""Find near-copies among a show's opening reads, so evidence is counted in separate stories.

Usage: python3 pipeline/beat_evaluator/tools/near_copies.py <show folder> [results folder ...] [--out <file>]
Reads every opening read (JSON lists, as briefs/opening_read.md writes them) in the folders given — default
<show>/openings/results — and measures, for every pair, the share of content words their beat tables have in common
(what happens + underlying emotion + listener state). Prints pairs at or above 0.40 as near-copies, and 0.22–0.40 as
pairs to settle by reading (0.30–0.40 is where TAB's near-copies sat, so read those first), and writes <show>/openings/copies.json (or the --out file): {"groups": [[codes that are one story], ...],
"to_read": [[a, b, score], ...]}. A pair to read is settled by reading both beat tables and added to a group by hand.
The thresholds come from TAB, where near-copies measured 0.34–0.38 and separate stories under 0.25.
"""
import glob, itertools, json, os, re, sys
S = os.path.abspath(sys.argv[1]) + '/'
args = sys.argv[2:]
OUT = S + 'openings/copies.json'
if '--out' in args:
    i = args.index('--out'); OUT = os.path.abspath(args[i + 1]); del args[i:i + 2]
dirs = args or [S + 'openings/results']
STOP = set('the a an and of to in her his she he it is was that with for on at as by from they them their this into but not be had have has who what when then all out up one so no than its were are or i me my we you'.split())
reads = {}
for d in dirs:
    for f in glob.glob(os.path.join(d if d.startswith('/') else S + d, '*.json')):
        for s in json.load(open(f)):
            if isinstance(s, dict) and s.get('beats'):
                txt = ' '.join(' '.join(str(b.get(k, '')) for k in ('what_happens', 'underlying_emotion', 'listener_state')) for b in s['beats'])
                reads[s['code']] = {w for w in re.findall(r"[a-z']+", txt.lower()) if w not in STOP and len(w) > 2}
pairs = sorted(((len(reads[a] & reads[b]) / len(reads[a] | reads[b]), a, b) for a, b in itertools.combinations(sorted(reads), 2)), reverse=True)
parent = {c: c for c in reads}
def find(c):
    while parent[c] != c: c = parent[c]
    return c
to_read = []
for sc, a, b in pairs:
    if sc >= 0.40: parent[find(a)] = find(b); print(f'near-copy  {sc:.3f}  {a} {b}')
    elif sc >= 0.22: to_read.append([a, b, round(sc, 3)]); print(f"to read    {sc:.3f}  {a} {b}" + ('   <- read first' if sc >= 0.30 else ''))
groups = {}
for c in reads: groups.setdefault(find(c), []).append(c)
out = {'groups': sorted(sorted(g) for g in groups.values() if len(g) > 1), 'to_read': to_read}
os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(out, open(OUT, 'w'), indent=1)
print(len(reads), 'openings;', len(out['groups']), 'near-copy groups;', len(to_read), 'pairs to settle by reading')
