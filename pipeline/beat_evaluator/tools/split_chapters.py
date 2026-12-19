"""Split a show's chapters file into files of 20 chapters each, for the story-bible readers.

Usage: python3 pipeline/beat_evaluator/tools/split_chapters.py <show folder>
Reads the chapters file named in <show>/show.json; a chapter starts at a line beginning 'Chapter N', 'Ch N',
'Episode N' or 'Ep N'. Writes <show>/inputs/chapters_001_020.txt, chapters_021_040.txt, ... and prints the
chapter count and any number missing from the run.
"""
import json, os, re, sys
S = os.path.abspath(sys.argv[1]) + '/'
cfg = json.load(open(S + 'show.json'))
t = open(S + cfg['inputs']['chapters']).read()
CH = r'(?im)^\s*(?:chapter|ch\.?|episode|ep\.?)\s*(\d+)\b'
starts = [(int(m.group(1)), m.start()) for m in re.finditer(CH, t)]
seen, chs = set(), []
for i, (n, pos) in enumerate(starts):
    if n in seen: continue
    seen.add(n); end = starts[i + 1][1] if i + 1 < len(starts) else len(t)
    chs.append((n, t[pos:end]))
chs.sort()
nums = [n for n, _ in chs]
gaps = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []
for a in range(1, (max(nums) if nums else 0) + 1, 20):
    part = [c for n, c in chs if a <= n < a + 20]
    if part: open(S + f'inputs/chapters_{a:03d}_{a + 19:03d}.txt', 'w').write(''.join(part))
print(len(chs), 'chapters;', 'missing:', gaps or 'none')
