"""Step 0 — check a show's intake before any work starts, and sort its promos into winners, near-misses and losers.

Usage: python3 pipeline/beat_evaluator/tools/check_intake.py <show folder>
Reads <show>/show.json (copy templates/show.json and fill it). Checks the base, the chapters and the ad sheet exist;
that the ad sheet has the columns the process needs; which promo scripts are saved and which must be fetched; and
writes <show>/intake.json with every promo's code, spend, cost per download, PS that ran, script link, script saved
or not, and its group by the company lines. Prints what is missing — ask the team for exactly that, once.
"""
import json, os, re, sys

CH = r'(?im)^\s*(?:chapter|ch\.?|episode|ep\.?)\s*(\d+)\b'

S = os.path.abspath(sys.argv[1]) + '/'
cfg = json.load(open(S + 'show.json'))
L = cfg['lines']
missing = []
for k in ('base', 'chapters', 'ad_sheet'):
    if not os.path.exists(S + cfg['inputs'][k]): missing.append(f"{k}: {cfg['inputs'][k]} not found")
if missing:
    print('MISSING:'); [print('  ', m) for m in missing]; sys.exit(1)

ch = open(S + cfg['inputs']['chapters']).read()
nch = len(set(re.findall(CH, ch)))
print(f"chapters: {nch} chapter headings found" + ('' if nch >= 50 else '  <- fewer than 50: ask for the first 100'))

d = json.load(open(S + cfg['inputs']['ad_sheet']))['values']; h = d[0]
need = {'name': 'Ad name', 'link': 'Script Link', 'spend': 'Amount spent (USD)', 'cpi': 'Cost per Install', 'ps': 'PS Number'}
cols = {}
for k, c in need.items():
    if c in h: cols[k] = h.index(c)
    else: missing.append(f"ad sheet column '{c}'")
if missing:
    print('MISSING:'); [print('  ', m) for m in missing]; sys.exit(1)

def num(x):
    try: return float(str(x).replace('$', '').replace(',', '').strip())
    except ValueError: return None
rows = []
for r in d[1:]:
    r = r + [''] * (len(h) - len(r))
    m = re.search(r'(RCPI|NCPI|MCPI)\d+', r[cols['name']])
    if not m: continue
    code, sp, cp = m.group(0), num(r[cols['spend']]), num(r[cols['cpi']])
    if cp is not None and sp is not None and cp < L['win_cpi'] and sp >= L['win_spend']: g = 'winner'
    elif cp is not None and sp is not None and cp > L['loss_cpi'] and sp >= L['loss_spend']: g = 'loser'
    elif cp is not None and L['win_cpi'] <= cp <= L['loss_cpi']: g = 'near-miss'
    else: g = 'too little spend to count'
    rows.append({'code': code, 'spend': sp, 'cpi': cp, 'ps_ran': r[cols['ps']], 'link': r[cols['link']],
                 'saved': os.path.exists(S + f'inputs/{code}.txt'), 'group': g})
json.dump(rows, open(S + 'intake.json', 'w'), indent=1)
from collections import Counter
print('promos:', len(rows), dict(Counter(x['group'] for x in rows)))
nos = [x['code'] for x in rows if not x['saved'] and x['group'] != 'too little spend to count']
print(f"scripts to fetch from Drive ({len(nos)}):", ' '.join(nos) if nos else 'none')
nops = [x['code'] for x in rows if x['group'] == 'winner' and not str(x['ps_ran']).strip()]
if nops: print('winners with no PS recorded (ask which ran, or confirm base-only):', ' '.join(nops))
print('written:', S + 'intake.json')
