"""Update Step U0 — compare a show's new ad sheet with what the show's files were built from.

Usage: python3 pipeline/beat_evaluator/tools/diff_intake.py <show folder> <new ad sheet .csv or .json> <update folder>
Reads <show>/intake.json (the promos the files were built from) and the new sheet, sorts every promo in the new
sheet by the company lines in show.json, and writes <update folder>/new_results.json with three lists:
  new       — promos not in intake.json, with their group;
  changed   — promos already in intake.json whose group is different now (more spend moved it), old and new group;
  same      — count only.
Prints the counts and the scripts to fetch (new or changed promos that now count, with no script saved).
intake.json is left as it is; it is replaced only when the update is accepted.
"""
import csv, json, os, re, sys
from collections import Counter

S = os.path.abspath(sys.argv[1]) + '/'
sheet, out = sys.argv[2], os.path.abspath(sys.argv[3]) + '/'
cfg = json.load(open(S + 'show.json'))
L = cfg['lines']
old = {r['code']: r for r in json.load(open(S + 'intake.json'))}

if sheet.lower().endswith('.csv'):
    d = [r for r in csv.reader(open(sheet, newline='', encoding='utf-8-sig'))]
else:
    d = json.load(open(sheet))['values']
h = [c.strip() for c in d[0]]
need = {'name': 'Ad name', 'link': 'Script Link', 'spend': 'Amount spent (USD)', 'cpi': 'Cost per Install', 'ps': 'PS Number'}
miss = [c for c in need.values() if c not in h]
if miss:
    print('MISSING ad sheet columns:', ', '.join(miss)); sys.exit(1)
cols = {k: h.index(c) for k, c in need.items()}

def num(x):
    try: return float(str(x).replace('$', '').replace(',', '').strip())
    except ValueError: return None

def group(sp, cp):
    if cp is None or sp is None: return 'too little spend to count'
    if cp < L['win_cpi'] and sp >= L['win_spend']: return 'winner'
    if cp > L['loss_cpi'] and sp >= L['loss_spend']: return 'loser'
    if L['win_cpi'] <= cp <= L['loss_cpi'] and sp >= L['win_spend']: return 'near-miss'
    return 'too little spend to count'

new, changed, same, seen = [], [], 0, set()
for r in d[1:]:
    r = r + [''] * (len(h) - len(r))
    m = re.search(r'(RCPI|NCPI|MCPI)\d+', r[cols['name']])
    if not m or m.group(0) in seen: continue
    code = m.group(0); seen.add(code)
    sp, cp = num(r[cols['spend']]), num(r[cols['cpi']])
    row = {'code': code, 'spend': sp, 'cpi': cp, 'ps_ran': r[cols['ps']], 'link': r[cols['link']],
           'saved': os.path.exists(S + f'inputs/{code}.txt'), 'group': group(sp, cp)}
    if code not in old: new.append(row)
    elif old[code]['group'] != row['group']:
        row['old_group'] = old[code]['group']; row['old_spend'] = old[code]['spend']; row['old_cpi'] = old[code]['cpi']
        changed.append(row)
    else: same += 1

os.makedirs(out, exist_ok=True)
json.dump({'new': new, 'changed': changed, 'same': same}, open(out + 'new_results.json', 'w'), indent=1)
print('new promos:', len(new), dict(Counter(x['group'] for x in new)))
print('changed group:', len(changed), [f"{x['code']} {x['old_group']} -> {x['group']}" for x in changed])
print('unchanged:', same)
gone = sorted(set(old) - seen)
if gone: print('in the files but not in the new sheet (left as they are):', ' '.join(gone))
fetch = [x['code'] for x in new + changed if not x['saved'] and x['group'] != 'too little spend to count']
print(f'scripts to fetch from Drive ({len(fetch)}):', ' '.join(fetch) if fetch else 'none')
print('written:', out + 'new_results.json')
