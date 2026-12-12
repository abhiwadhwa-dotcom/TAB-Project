"""Check every quote, PS text and handover sentence in the opening reads against its script."""
import json,glob,re
def norm(s): return re.sub(r'\s+',' ',s.replace('\\','').replace('**','').replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('—','-').replace('–','-').replace('…','...')).strip().lower().strip(' "\'')
def quotes(o,key=None):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('quote','ps_text','q1_last_sentence','base_first_sentence') and isinstance(v,str) and v.strip(): yield k,v
            else: yield from quotes(v)
    elif isinstance(o,list):
        for x in o: yield from quotes(x)
tot=bad=0
for p in sorted(glob.glob('/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/openings/results/batch_*.json')):
    for s in json.load(open(p)):
        src=norm(open(f"/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/inputs/{s['code']}.txt").read())
        qs=list(quotes(s)); miss=[]
        for k,q in qs:
            parts=[x for x in re.split(r'\s*(?:\.\.\.|…|/)\s*',q) if len(x.strip())>3] if k!='ps_text' else [l for l in q.split('\n') if l.strip()]
            if not all(norm(x) in src for x in parts): miss.append((k,q))
        tot+=len(qs); bad+=len(miss)
        print(f"{s['code']}: {len(qs)} checked, {len(miss)} not found, {len(s.get('beats',[]))} beats", '| UNFINISHED' if s.get('unfinished') else '')
        for k,q in miss[:4]: print('    MISSING',k,':',q[:110])
print('TOTAL',tot,'checked,',bad,'not found')
