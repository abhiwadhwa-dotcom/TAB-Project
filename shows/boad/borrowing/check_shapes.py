"""Mechanical checks on the opening-shape entries. Prints every problem found; silence means clean."""
import re,glob,json,sys
B='/Users/abhiwadhwa/Documents/TAB-Project/shows/boad/'
def norm(s): return re.sub(r'\s+',' ',s.replace('\\','').replace('**','').replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('—','-').replace('–','-').replace('…','...')).strip().lower().strip(' "\'.,')
SRC=norm(' '.join(open(f).read() for f in [B+'inputs/boad_chapters_1_100.txt',B+'inputs/base_RCPI8818.txt']+glob.glob(B+'inputs/[RN]CPI*.txt')+glob.glob(B+'knowledge/*.md')))
TAB=r'\b(Talia|Marcy|Edward|Anna|Nora|Caden|Maya|Layla|Sylvie|Liseli|George|Diane|Red Moon|Dark Howlers|omega|alpha|luna|pack|wolf|wolves|werewolf|mate|mates|mating|scent|towel|attic|Moon Goddess|RCPI(?!8818|8858|8442|8645|8298|8819|9087|8820|8612|8967|9085)\d{4})\b'
GUARD=r'\b(bloodline|pendant|grandmother|Alora|curse[ds]?|secret in (?:her|my) blood|dragon blood|prophecy|destiny|chosen)\b'
NEG=r"\b(no|not|nothing|never|without|absent|avoid|held back|holds back|leaves out|kept out|none|does not|doesn't|instead|rather than|replac|cut|drop|removed|stays out|unexplained|ahead of the show|lost (?:its|their) listeners|this show\)|names for this show)\b"
DATA=json.load(open(B+'results_merge_points.json')); TFG={m['n']:len(m['takes_for_granted']) for m in DATA['merge_points']}
need=['Status','The shape','Opening','Middle','Run-up','Handover','The turn','What breaks it','example path']
for f in sorted(glob.glob(B+'borrowing/shapes/shape_*.md')):
    t=open(f).read(); name=f.split('/')[-1]; probs=[]
    for k in need:
        if k.lower() not in t.lower(): probs.append(f'missing part: {k}')
    for i,l in enumerate(t.split('\n'),1):
        for m in re.finditer(TAB,l,re.I):
            if m.group(0).lower()=='pack' and 'pack' in l.lower() and re.search(r'\bpack(ed|ing)?\b',l) is None: pass
            probs.append(f'L{i} TAB word "{m.group(0)}": {l.strip()[:120]}')
        if re.search(GUARD,l,re.I) and not re.search(NEG,l,re.I):
            probs.append(f'L{i} guarded word without absence: {l.strip()[:140]}')
    sc=re.findall(r'(?:merge point|hands? over)[^.\n]{0,60}?scene\s+(\d+)',t,re.I)
    scs=sorted(set(int(x) for x in sc))
    if not scs: probs.append('no merge point scene found')
    elif any(s>3 for s in scs): probs.append(f'merge point outside 1-3: {scs}')
    qs=[q for q in re.findall(r'\*"([^"\n*]{12,}?)"\*|(?<![\w*])"([^"\n*]{20,}?)"(?![\w*])',t) for q in q if q]
    miss=[q for q in qs if not all(norm(p) in SRC for p in re.split(r'\s*(?:\.\.\.|…|/)\s*',q) if len(p.strip())>6)]
    for q in miss: probs.append(f'quote not found in BoaD text: "{q[:110]}"')
    print(f'== {name}: {len(probs)} problem(s); quotes checked {len(qs)}; merge scenes {scs}')
    for p in probs: print('   ',p)
