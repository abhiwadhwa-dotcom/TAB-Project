"""Writing-rule measures from beat_evaluator/tools/prose_scan.py, with Bride of a Dragon's cast and roles."""
import re,sys,json,glob,statistics as S
sys.path.insert(0,'beat_evaluator/tools'); import prose_scan as P
P.CAST=r"\b(Isobel|Damon|Gareth|Lira|Selene|Kaelion|Ronan|Myron|Soren|Alaric|Astra)\b"
P.ROLE=(r"\b(king|queen|princess|prince|maid|uncle|aunt|guard|guards|council|councilman|elder|envoy|ambassador|lover|mistress"
        r"|brother|sister|mother|father|dowager|healer|jailer|servant|daughter|son|bride|husband|wife|dragon king)\b")
NAMES=["Gareth","Lira","Selene","Kaelion","Ronan","Myron","Alaric","Damon"]
def orientation(raw):
    raw=P._normalise(raw); seq=P._speech_lines(raw); speech=[s for s in seq if s]
    staged=sum(1 for t,n in speech if t)
    scenes=P._scenes(raw); rb=sum(1 for s in scenes[1:] if re.match(P.TIE_BACK,P._first_line(s).strip().lower()))
    ft=fl=0
    for name in NAMES:
        m=re.search(r"\b"+name+r"\b",raw)
        if not m: continue
        ft+=1
        if re.search(P.ROLE,raw[max(0,m.start()-90):m.end()+90],re.I): fl+=1
    pct=lambda a,b:100.0*a/b if b else 0.0
    return {"voice staged %":pct(staged,len(speech)),"speech turns":len(speech),"first mentions unlabelled %":pct(ft-fl,ft),"names":ft,"scene open reaches back %":pct(rb,max(len(scenes)-1,1)),"scenes":len(scenes)}
if __name__=='__main__':
    B='shows/boad/'
    op={}
    for p in glob.glob(B+'openings/results/batch_*.json'):
        for s in json.load(open(p)): op[s['code']]=s
    def opening(code):
        raw=open(B+f'inputs/{code}.txt').read()
        q=op[code]['handover']['q1_last_sentence'].replace('\\','').replace('**','')
        r2=raw.replace('\\','')
        m=[x.end() for x in re.finditer(r'\n\s*\**(Base Script:|Script:|SCRIPT:?)',r2)]
        start=m[0] if m else 0; e=r2.replace('**','').find(q[:40])
        e2=r2.find(q[:25],start)
        return r2[start:(e2+len(q)) if e2>0 else len(r2)]
    print('BASE (RCPI8818 base text):',orientation(open(B+'inputs/base_RCPI8818.txt').read()))
    rows={c:orientation(opening(c)) for c in sorted(op)}
    for c,r in rows.items(): print(c,{k:round(v,1) for k,v in r.items()})
