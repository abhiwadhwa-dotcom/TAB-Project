"""Build a show's map of every promo tried.

Usage: python3 pipeline/ideas_tool/tools/build_map.py <show folder> <ad sheet, relative to the show folder> ["Show title"]
The ad sheet is the numbers sheet as a CSV export, or the Sheets connector's JSON {"values": [[header...], ...]}, with the columns
'Ad name', 'Amount spent (USD)' and 'Cost per Install'; the promo code (RCPI/NCPI + digits) is read from 'Ad name'.
Reads the helpers' entries from <show>/ideas/map_reads/group_*.md and hand-written lines for openings already
described in depth from <show>/ideas/known_lines.json. Writes <show>/ideas/tried_map.md.
"""
import csv, glob, json, os, re, sys

S = os.path.abspath(sys.argv[1]) + '/'
T = f' — {sys.argv[3]}' if len(sys.argv) > 3 else ''
p = S + sys.argv[2]
d = [r for r in csv.reader(open(p, newline='', encoding='utf-8-sig'))] if p.lower().endswith('.csv') else json.load(open(p))['values']
h = [c.strip() for c in d[0]]
ia, isp, ic = h.index('Ad name'), h.index('Amount spent (USD)'), h.index('Cost per Install')
num = {}
for r in d[1:]:
    r = r + [''] * (len(h) - len(r)); m = re.search(r'(RCPI|NCPI)\d+', r[ia])
    if m: num[m.group(0)] = (r[isp], r[ic] or '—', r[ia].split('||')[-1].strip())
known = json.load(open(S + 'ideas/known_lines.json')) if os.path.exists(S + 'ideas/known_lines.json') else {}
blocks = {}
for f in sorted(glob.glob(S + 'ideas/map_reads/group_*.md')):
    for blk in re.split(r'\n(?=### )', open(f).read())[1:]:
        blocks[re.match(r'### (\S+)', blk).group(1)] = blk.strip()
oneline = lambda b: (re.search(r'\*\*In one line:\*\*\s*(.*)', b) or [None, ''])[1].strip()
money = lambda c: f'CPI {num[c][1]} on {num[c][0]}' if c in num else 'not in the ad sheet'
codes = sorted(set(num) | set(blocks) | set(known))
rows = []
for c in codes:
    if c in known: src, line = 'read — `07_winning_openings.md`', known[c]
    elif c in blocks: src, line = 'read — below', oneline(blocks[c])
    else: src, line = 'not read — no script saved', 'Ad name only: ' + re.sub(r'^(RCPI|NCPI)\d+_', '', num[c][2]).replace('_', ' ')[:90]
    rows.append(f'| {c} | {line} | {money(c)} | {src} |')
unread = len(codes) - len(known) - len(blocks)
out = ['# What has been tried' + T, '',
       'Every promo this show has run, as one line: the situation and how it is told. The ideas tool checks every new idea against this list; an idea whose situation and telling already sit here is a repeat, whatever source it came from.', '',
       f'{len(codes)} promos: {len(known)} described in `07_winning_openings.md`, {len(blocks)} read for this map (full entries below), {unread} known only by ad name. Cost per download and spend are from the ad sheet; they were added after the reading, and the entries describe the openings, not their results.', '',
       '| Code | In one line | Result | Source |', '|---|---|---|---|'] + rows + ['', '---', '', '## Full entries', '',
       'Each entry: what the opening was adapted from, its PS, the situation, how it is told, what it sells, its turn, its handover.', '']
for c in sorted(blocks):
    b = blocks[c].split('\n'); b[0] += f'  ·  {money(c)}'; out += ['\n'.join(b), '']
open(S + 'ideas/tried_map.md', 'w').write('\n'.join(out))
print(len(codes), 'promos;', len(blocks), 'read;', len(known), 'from 07;', unread, 'by name only')
