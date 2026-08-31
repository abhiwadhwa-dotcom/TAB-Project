"""
Score the router against the corpus's own template assignments.

Reports accuracy TWO ways. Per script is the headline everyone expects; per distinct
concept is the one that means anything, because Template T1 is 7 scripts but 1 concept -
getting all 7 right is one data point, not seven. CLAUDE.md's counting rule governs.
"""
import sys, os, json, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import classify, route, llm

def ground_truth():
    gt = {}
    for base in ("rof", "fitp"):
        p = json.load(open(os.path.join(HERE, f"profiles_{base}.json")))
        for name, t in p["templates"].items():
            for c in t["scripts"]:
                gt[c] = (base, name, t["concepts"], len(t["scripts"]))
    return gt

def run_one(item, run=0):
    code, (base, truth, concepts, n) = item
    try:
        beats, _ = classify.load_beats(code)
        ans, ev = classify.classify(base, beats, code=code, run=run)
        r = route.route(base, ans)
        got = r.get("template")
        return dict(code=code, base=base, truth=truth, got=got, verdict=r["verdict"],
                    candidates=r.get("candidates"), survivors=len(r["ranked"]),
                    answers=ans, evidence=ev, concepts=concepts, n=n,
                    top=(r["ranked"][0]["template"], r["ranked"][0]["score"]) if r["ranked"] else None,
                    eliminated=r.get("eliminated", {}))
    except Exception as e:
        return dict(code=code, base=base, truth=truth, got=None, verdict="ERROR",
                    error=f"{type(e).__name__}: {e}", concepts=concepts, n=n, survivors=0)

def main(run=0, workers=6):
    gt = ground_truth()
    items = sorted(gt.items())
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(lambda it: run_one(it, run), items))
    json.dump(res, open(os.path.join(HERE, f"score_run{run}.json"), "w"), indent=1)

    for base in ("rof", "fitp"):
        R = [r for r in res if r["base"] == base]
        hit = [r for r in R if r["got"] == r["truth"]]
        print(f"\n{'='*80}\n{base.upper()}   {len(hit)}/{len(R)} scripts correct ({len(hit)/len(R):.0%})")
        # per distinct concept: credit a template's concepts pro-rata by its hit rate
        by_t = collections.defaultdict(lambda: [0, 0, 0])
        for r in R:
            b = by_t[r["truth"]]; b[1] += 1; b[2] = r["concepts"]
            if r["got"] == r["truth"]: b[0] += 1
        cw = sum(v[2] * v[0] / v[1] for v in by_t.values())
        ct = sum(v[2] for v in by_t.values())
        print(f"{'':>5}{cw:.1f}/{ct} distinct concepts correct ({cw/ct:.0%})  <- the number that counts")
        print(f"\n  {'shape':6s} {'scripts':>8s} {'right':>6s} {'concepts':>9s}   verdicts")
        for t in sorted(by_t):
            v = collections.Counter(r["verdict"] for r in R if r["truth"] == t)
            print(f"  {t:6s} {by_t[t][1]:8d} {by_t[t][0]:6d} {by_t[t][2]:9d}   {dict(v)}")
        miss = [r for r in R if r["got"] != r["truth"]]
        if miss:
            print(f"\n  MISSES ({len(miss)}):")
            for r in miss:
                got = r["got"] or f"[{r['verdict']}]"
                extra = ""
                if r["verdict"] == "ambiguous":
                    extra = f" candidates={r.get('candidates')}"
                if r["verdict"] == "ERROR":
                    extra = " " + r.get("error", "")[:70]
                if r["verdict"] == "novel" and r.get("eliminated"):
                    k = r["eliminated"].get(r["truth"])
                    extra = f" | eliminated because {k}" if k else ""
                print(f"    {r['code']:10s} truth {r['truth']:4s} -> {got:12s}{extra}")
    print(f"\n{llm.spend_report()}")

if __name__ == "__main__":
    main(run=int(sys.argv[1]) if len(sys.argv) > 1 else 0)
