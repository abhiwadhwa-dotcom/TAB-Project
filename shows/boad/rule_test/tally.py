"""Tally the rule audit: which rules separate winners from losers, across BOAD winners, TAB winners and BOAD losers."""
import json,glob,os,collections as C
R='/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/rule_test/'
rules={r['id']:r for r in json.load(open(R+'rules.json'))}
def load(prefix):
    out={}
    for f in sorted(glob.glob(R+f'results/{prefix}*.json')):
        for o in json.load(open(f)): out[o['code']]=o.get('marks',{})
    return out
BW,TW,BL=load('w'),load('t'),load('l')
print(f'scripts audited: BOAD winners {len(BW)} · TAB winners {len(TW)} · BOAD losers {len(BL)}')
def who(group,rid): return [c for c,m in group.items() if (m.get(rid) or {}).get('mark')=='does']
def applies(group,rid): return [c for c,m in group.items() if (m.get(rid) or {}).get('mark') in ('does','does not')]
rows=[]
for rid,r in rules.items():
    bw,tw,bl=who(BW,rid),who(TW,rid),who(BL,rid)
    if r['kind'] in('fault','not_a_fault_here'):
        if bw or tw: g='NOT A FAULT — a winner does it'
        elif len(bl)>=2: g='HOLDS — no winner, 2+ losers'
        elif len(bl)==1: g='LEAD — no winner, 1 loser'
        else: g='NEVER SEEN'
    else:
        W=len(BW)+len(TW); wr=(len(bw)+len(tw))/W if W else 0; lr=len(bl)/len(BL) if BL else 0
        g=f'SHARED HABIT — winners {wr:.0%} vs losers {lr:.0%}' + (' — SEPARATES' if wr-lr>=0.25 else '')
    rows.append((rid,r['shape'],r['kind'],g,len(bw),len(tw),len(bl),r['text'][:90]))
cnt=C.Counter(x[3].split(' —')[0] for x in rows if x[2]!='shared'); print('faults:',dict(cnt))
for x in rows: print(f'{x[0]:4} {x[3][:60]:60} BW{x[4]:2} TW{x[5]:2} BL{x[6]:2} | {x[1][:18]} | {x[7]}')
