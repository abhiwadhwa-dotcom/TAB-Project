"""The writing-rule measures, run with a show's own cast and role words.

Usage: python3 pipeline/beat_evaluator/tools/prose_scan_show.py <show folder> <text files...>
Uses beat_evaluator/tools/prose_scan.py (the measures built and tested on TAB) with the cast and roles from
<show>/show.json, and prints per file: share of speech staged with the speaker's body, share of named people's first
mentions that arrive without a role, share of scene openings that reach back. Run it on the show's winning openings
and its base; the show's ranges become `11_writing_rules.md`, stated as what winners do, each with the winners it fails in.
"""
import json, os, re, sys
ROOT = os.path.abspath(os.path.dirname(__file__) + '/../../../')
sys.path.insert(0, ROOT + '/beat_evaluator/tools'); import prose_scan as P
S = os.path.abspath(sys.argv[1]) + '/'
cfg = json.load(open(S + 'show.json'))
P.CAST = r'\b(' + '|'.join(re.escape(c) for c in cfg['cast']) + r')\b'
P.ROLE = r'\b(' + '|'.join(re.escape(r) for r in cfg['roles']) + r')\b'
NAMES = [c for c in cfg['cast'] if c != cfg['protagonist']]
def orientation(raw):
    raw = P._normalise(raw); speech = [s for s in P._speech_lines(raw) if s]
    staged = sum(1 for t, n in speech if t)
    scenes = P._scenes(raw); rb = sum(1 for s in scenes[1:] if re.match(P.TIE_BACK, P._first_line(s).strip().lower()))
    ft = fl = 0
    for name in NAMES:
        m = re.search(r'\b' + name + r'\b', raw)
        if not m: continue
        ft += 1
        if re.search(P.ROLE, raw[max(0, m.start() - 90):m.end() + 90], re.I): fl += 1
    pct = lambda a, b: round(100.0 * a / b, 1) if b else 0.0
    return {'speech staged %': pct(staged, len(speech)), 'speech turns': len(speech), 'first mentions without a role %': pct(ft - fl, ft),
            'named people': ft, 'scene openings reaching back %': pct(rb, max(len(scenes) - 1, 1)), 'scenes': len(scenes)}
for f in sys.argv[2:]:
    print(f.split('/')[-1], orientation(open(f).read()))
