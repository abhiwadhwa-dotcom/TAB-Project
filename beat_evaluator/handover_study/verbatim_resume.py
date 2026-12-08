"""Where the base's own words resume in each script, and which base scene that is."""
import re,json,sys
def norm(t): return t.lower().replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
def words(t): return re.findall(r"[a-z']+",norm(t))
def scene_starts(base):
    md=open(f'handover_study/base_scenes_{base}.md').read()
    btxt=norm(open(f'data/script_cache/BASE_{base.upper()}.txt').read())
    out=[]
    for m in re.finditer(r'### (\S+) ·.*?\*\*Resumes at:\*\* \*"?(.+?)"?\*\s*$',md,re.S|re.M):
        lab,line=m.group(1),norm(m.group(2)).strip(' "*')
        k=btxt.find(line[:40])
        out.append((lab,k))
    return btxt,out
def resume(path,base,n=8,win=400,frac=0.6):
    btxt,starts=scene_starts(base)
    bw=words(btxt); s=open(path).read(); w=words(s)
    idx={}
    for i in range(len(bw)-n): idx.setdefault(tuple(bw[i:i+n]),i)
    hit=[idx.get(tuple(w[i:i+n])) for i in range(len(w)-n)]
    for i in range(len(hit)-win):
        if hit[i] is not None and sum(h is not None for h in hit[i:i+win])>=win*frac:
            # base word index -> char offset approx: rebuild
            bi=hit[i]; prefix=' '.join(bw[:bi])
            # map to scene by word counts of scene starts
            sc=None
            for lab,k in starts:
                if k>=0 and len(words(btxt[:k]))<=bi: sc=lab
            return dict(pos=round(i/len(w),3),scene=sc,text=' '.join(w[i:i+12]))
    return dict(pos=None,scene=None,text=None)
if __name__=='__main__':
    btxt,st=scene_starts(sys.argv[1]); print(st)
