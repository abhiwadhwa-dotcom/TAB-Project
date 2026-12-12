"""Check every quote in the story-bible part files appears word for word in its chapter file."""
import json,glob,re,sys
def norm(s): return re.sub(r'\s+',' ',s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('—','-').replace('–','-')).strip().lower()
def quotes(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='quote' and isinstance(v,str): yield v
            else: yield from quotes(v)
    elif isinstance(o,list):
        for x in o: yield from quotes(x)
tot=bad=0
for p in sorted(glob.glob('/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/story_bible/parts/part_*.json')):
    a,b=re.findall(r'(\d{3})',p)[-2:]
    src=norm(open(f'/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/inputs/chapters_{a}_{b}.txt').read())
    d=json.load(open(p)); qs=list(quotes(d)); miss=[q for q in qs if norm(q).strip('"\' .') not in src and norm(q) not in src]
    tot+=len(qs); bad+=len(miss)
    print(f'{p.split("/")[-1]}: {len(qs)} quotes, {len(miss)} not found', '| unfinished' if d.get('unfinished') else '')
    for q in miss[:5]: print('   MISSING:',q[:120])
print('TOTAL',tot,'quotes,',bad,'not found')
