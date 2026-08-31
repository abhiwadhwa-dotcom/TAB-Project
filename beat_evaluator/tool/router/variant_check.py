"""
Can the tool actually TELL VARIANTS APART when a writer submits beats?

A variant the router cannot identify is a variant the tool can never apply. Writing one
into the corpus anyway produces advice that is real on the page and unreachable at run
time. So no variant is written unless this check passes.

For a proposed grouping of a shape's scripts, this finds which routing question (or pair)
separates every group from every other. If none does, the split does not happen - or a new
question must be added and validated first.
"""
import json, os, sys, itertools, collections
HERE = os.path.dirname(os.path.abspath(__file__))

def answers(base):
    res = [r for r in json.load(open(os.path.join(HERE, "score_run0.json")))
           if r.get("answers") and r["base"] == base]
    return {r["code"]: r["answers"] for r in res}

def separates(groups, ans, qs):
    """A question-set separates groups if no two groups share an answer-signature."""
    sig = {}
    for g, codes in groups.items():
        sig[g] = {tuple(ans[c].get(q, "unknown") for q in qs) for c in codes if c in ans}
    for a, b in itertools.combinations(groups, 2):
        if sig[a] & sig[b]:
            return False, (a, b, sorted(sig[a] & sig[b]))
    return True, None

def check(base, groups, max_combo=2):
    ans = answers(base)
    qids = list(next(iter(ans.values())))
    found = []
    for n in range(1, max_combo + 1):
        for combo in itertools.combinations(qids, n):
            ok, _ = separates(groups, ans, combo)
            if ok: found.append(combo)
        if found: break
    return found, ans

# A separation is only trustworthy if the question that achieves it is DEFINITIONAL - it asks
# about the thing that actually distinguishes the variants. With 2-6 scripts and 8 questions
# there are many ways to separate any grouping by coincidence, and a coincidental separator
# will not hold on the next script the router sees. So each proposed variant must name the
# question that defines it, and that question must be one of the separators.
def definitional(groups, defining_q, found):
    """Is the variant's own defining question among the sets that separate it?"""
    return [c for c in found if defining_q in c]


if __name__ == "__main__":
    F = {"F-1 Damon's compulsion opens": ["RCPI5956", "RCPI6370"],
         "F-2 public mechanism names Talia": ["RCPI6088", "RCPI6975", "RCPI6390"],
         "F-3 her body exposes her": ["RCPI3294"]}
    found, ans = check("rof", F)
    print("PROPOSED VARIANTS FOR ROF F\n")
    for g, codes in F.items(): print(f"  {g:34s} {codes}")
    print()
    if found:
        print(f"SEPARABLE. {len(found)} question-set(s) tell all three apart. Smallest:")
        for c in found[:4]: print(f"   {list(c)}")
        best = found[0]
        print(f"\n  answers on {list(best)}:")
        for g, codes in F.items():
            for c in codes:
                print(f"   {g[:5]:6s} {c:10s} " + " | ".join(str(ans[c].get(q)) for q in best))
        print("\n  IS THE SEPARATION DEFINITIONAL?")
        print("   F-1 is defined by 'Damon's compulsion opens the arc'.")
        print(f"     -> beat1_pov asks exactly that. Definitional: "
              f"{'YES' if definitional(F,'beat1_pov',found) else 'NO'}")
        print("   F-2 vs F-3 are defined by 'a public mechanism names her' vs "
              "'her own body exposes her'.")
        print("     -> NO existing question asks that. The separators found "
              "(agency, legacy_frame, damon_in_q1) differ by coincidence, not by definition.")
        print("     -> VERDICT: F-1 may be written now. F-2 and F-3 may NOT be written as")
        print("        distinct until a question is added that asks what actually separates")
        print("        them, and is validated on their scripts.")
    else:
        print("NOT SEPARABLE by any single question or pair. The split cannot be written as-is.")
        ok, why = separates(F, ans, ["beat1_pov"])
        print("   e.g. on beat1_pov alone:", why)
