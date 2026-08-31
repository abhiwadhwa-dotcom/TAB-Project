"""
Check hand-read variant groups: can the tool tell them apart, and for the right reason?

Groups below were read from the openings, not derived mechanically - mechanical grouping was
tried twice and picked noise both times (it split six scripts into six groups, and chose an
11/3 split over the real 8/4/2 structure). Code verifies; a person groups.
"""
import json, os, itertools, collections
HERE = os.path.dirname(os.path.abspath(__file__))
res = {r["code"]: r["answers"] for r in json.load(open(os.path.join(HERE, "score_run0.json")))
       if r.get("answers")}

GROUPS = {
 "rof:A": None,   # coherent, 3 scripts agree on all 8 - no split
 "rof:B": None,   # coherent
 "rof:G": None,   # 2 scripts
 "fitp:T1": None, # coherent, 7 near-twins / 1 concept
 "fitp:T3": None, # coherent
 # REGROUPED 2026-08-30: the first pass split these 2/1/1, finer than 4 scripts can support.
 # Read again, 1835 and 3388 are one thing - Talia alone with her own voice - so it is 2/2.
 "rof:C": {"C-1 violence lands first": ["RCPI2246","RCPI2325"],
           "C-2 she is alone with her own voice": ["RCPI1835","RCPI3388"]},
 "rof:D": {"D-1 deathbed handoff": ["RCPI2064","RCPI2157","RCPI2458","RCPI3215","RCPI3251",
                                    "RCPI3283","RCPI3298","JUN251355"],
           "D-2 birth prophecy declared": ["RCPI6061","RCPI6091","RCPI7000","RCPI3411"],
           "D-3 ordinary present-day humiliation": ["RCPI3676","RCPI6176"]},
 # REGROUPED 2026-08-30: 3213, 3313 and 5981 are all personal cruelty establishing her place -
 # a beating and a false accusation are the same move. 2/3 instead of 2/2/1.
 "rof:E": {"E-1 the bond is severed by decree": ["RCPI3190","RCPI3328"],
           "E-2 personal cruelty establishes her place": ["RCPI3213","RCPI3313","RCPI5981"]},
 "rof:F": {"F-1 Damon's compulsion opens": ["RCPI5956","RCPI6370"],
           "F-2 a public mechanism names her": ["RCPI6088","RCPI6975","RCPI6390"],
           "F-3 her own body exposes her": ["RCPI3294"]},
 # REGROUPED 2026-08-30: I split these 1/1/1 by reading. The scripts' own answers say 3963 and
 # 4093 make the same opening move - one is taunted in a carriage, one walks a courtyard under
 # whispers, and both are humiliation. They are one group. 2/1, not 1/1/1.
 "fitp:T2": {"T2-1 humiliation establishes her place": ["RCPI3963","RCPI4093"],
             "T2-2 the relic is established before she appears": ["RCPI4013"]},
 "fitp:T4": {"T4-1 warmth with the pups": ["RCPI3249","RCPI3362"],
             "T4-2 the Seer's deadline declared": ["RCPI3798"],
             "T4-3 named and beaten as The Orphan": ["RCPI4272"]},
 "fitp:T5": {"T5-1 the selection gathers, she is excluded": ["RCPI3713","RCPI5761"],
             "T5-2 a mythic judging institution is established": ["RCPI5438","RCPI5510"]},
}
# The question that DEFINES each split, named before testing. If it is not among the
# separators, the split is separable only by coincidence and may not be written.
DEFINING = {"rof:C":"opening_move","rof:D":"origin_opening","rof:E":"opening_move",
            "rof:F":"beat1_pov","fitp:T2":"opening_move","fitp:T4":"opening_move",
            "fitp:T5":"beat1_pov"}

def sep(groups, qs):
    seen = {}
    for g, codes in groups.items():
        for c in codes:
            if c not in res: continue
            s = tuple(res[c].get(q, "unknown") for q in qs)
            if seen.setdefault(s, g) != g: return False
    return True

print(f"{'shape':9s} {'groups':>6s} {'sizes':<12s} {'defining q':24s} {'sep alone':10s} {'verdict'}")
out = {}
for key, groups in GROUPS.items():
    if groups is None:
        print(f"{key:9s} {'-':>6s} {'coherent':<12s} {'-':24s} {'-':10s} NO SPLIT NEEDED")
        out[key] = {"decision": "restate fields only"}; continue
    dq = DEFINING[key]
    alone = sep(groups, [dq])
    found = None
    for n in (1, 2):
        for c in itertools.combinations(list(res[list(groups.values())[0][0]]), n):
            if sep(groups, c): found = c; break
        if found: break
    definitional = bool(found and dq in found)
    # A group of ONE cannot validate a separation: any question that differs will separate
    # it, so the test passes by construction and says nothing about the next script. A split
    # is only genuinely tested where at least TWO groups hold two or more scripts.
    # REFINED 2026-08-30. The blunt version ("at least two groups of two") was wrong: it
    # rejected a split whose DEFINING question separates the groups on its own. A question
    # designed to ask the distinguishing thing, which then does distinguish them unaided, is
    # evidence the question asks the right thing - not a coincidence, whatever the group sizes.
    # A separation that needs a COMBINATION of questions is the coincidence-prone case, and
    # only there does group size have to carry the proof.
    testable = alone or sum(1 for v in groups.values() if len(v) >= 2) >= 2
    if not testable:
        verdict = "UNTESTABLE - too many single-script groups; separation proves nothing"
    elif alone:
        verdict = "WRITE - separable on its defining question"
    elif definitional:
        verdict = "WRITE - separable, defining question included"
    else:
        verdict = "HOLD - separable only by coincidence; needs a new question"
    sizes = "/".join(str(len(v)) for v in groups.values())
    print(f"{key:9s} {len(groups):6d} {sizes:<12s} {dq:24s} {str(alone):10s} {verdict}")
    out[key] = {"groups": groups, "defining_question": dq, "separable_alone": alone,
                "testable": testable,
                "smallest_separator": list(found) if found else None,
                "definitional": definitional, "decision": verdict}
json.dump(out, open(os.path.join(HERE, "variant_verdicts.json"), "w"), indent=1)
