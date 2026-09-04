"""
Do the beat tables preserve WHERE the boundaries are?

The tool must work on beats - a writer submits beats and nothing else. But a beat table is
somebody's summary of a script. If summarising blurred the structure, a boundary found in
the summary is not the boundary in the script, and nothing downstream would ever reveal it
because nothing downstream looks at the script.

So, per script, two independent passes that never see each other:
  A. the beat marker reads the BEAT TABLE and names a beat number
  B. a prose reader reads the SCRIPT and quotes the sentence where the boundary falls
  C. a mapper is given the numbered beats and B's quote, and says which beat covers it

Agreement between A and C is the measure. B never sees the beats; C never sees A's answer.

If they disagree badly, the beat tables are too lossy for this and the approach changes.
"""
import json, os, re, sys, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import llm, beatsource
import stage_boundaries as SB

SCRIPTS = os.path.join(HERE, "../../data/script_cache")
MERGE = {x["code"]: x for x in json.load(open(os.path.join(HERE, "../../data/merge_truth_rof.json")))["scripts"]}


def promo_only(code):
    """The script cut at the point the BASE begins, so prose and beats cover the same span.

    Without this the test is invalid: the cached script is the WHOLE episode, so the prose
    reader finds "the ending becomes unavoidable" inside the BASE - it returned "Come with
    me", "His hunt led him to the kitchen", "I know why your wolf won't awaken", all base
    scenes the beat table never covers. That produced 25% agreement and looked like the beat
    tables were lossy. They were not; the two passes were reading different spans.

    The cut point is model-free: merge_truth_rof.json's merge_passage was found by matching
    promo text against the base text.
    """
    t = open(os.path.join(SCRIPTS, code + ".txt")).read()
    mp = (MERGE.get(code) or {}).get("merge_passage")
    if not mp:
        return None, "no merge passage recorded"
    i = t.find(mp[10:70])
    if i < 0:
        return None, "merge passage not locatable in the cached script"
    return t[:i], None

DEFN = {
 "opening_ends": ("the FIRST IRREVERSIBLE THING. Before it the story is establishing a world and a "
   "situation. After it something is in motion that cannot be called back: a character commits to an "
   "act, two threads make contact for the first time, something supernatural touches someone, a "
   "declaration fixes an outcome, or a body reacts before its owner decides."),
 "middle_ends": ("the moment the ENDING BECOMES UNAVOIDABLE. After it the story is committed: someone "
   "is at a threshold, an errand or approach has been accepted, a wrong has been sealed, or two "
   "characters are about to occupy the same space."),
}

PROSE = ("You read a script and find one structural moment in it. Quote the sentence at which it "
 "happens - copied exactly from the script, 8 to 25 words, no ellipsis. Ignore any promotional hook "
 "at the top; start from the story itself.\n"
 "Reply with exactly one line: QUOTE ||| <the sentence> ||| <under 15 words on why that is the moment>")

MAP = ("You are given a numbered beat plan and one sentence quoted from the script those beats "
 "summarise. Say which beat covers the moment that sentence describes.\n"
 "Reply with exactly one line: <beat number> ||| <under 12 words on the match>. "
 "If no beat covers it, reply: 0 ||| not covered")

def prose_boundary(code, slot):
    t, err = promo_only(code)
    if err: raise RuntimeError(err)
    p = (f"SCRIPT — the promotional opening act only, ending exactly where the pre-written base "
         f"script takes over:\n\n{t}\n\nFind {DEFN[slot]}\n\nQuote the sentence where it happens.")
    txt, _ = llm.ask(PROSE, p, max_tokens=1200)
    line = next((l for l in txt.splitlines() if "|||" in l), "")
    f = [x.strip() for x in line.split("|||")]
    return (f[1] if len(f) > 1 else "", f[2] if len(f) > 2 else "")

def map_to_beat(code, quote):
    body = beatsource.render(code, "fidelity")
    p = f"{body}\n\nQUOTED SENTENCE FROM THE SCRIPT:\n\"{quote}\"\n\nWhich beat covers this moment?"
    txt, _ = llm.ask(MAP, p, max_tokens=600)
    line = next((l for l in txt.splitlines() if "|||" in l), txt)
    m = re.search(r"\d+", line)
    return int(m.group()) if m else 0

def one(code):
    out = {"code": code}
    try:
        mk = SB.mark(code)
        out["n_beats"] = mk["n_beats"]
        for slot in ("opening_ends", "middle_ends"):
            q, why = prose_boundary(code, slot)
            b = map_to_beat(code, q) if q else 0
            out[slot] = {"from_beats": mk[slot], "from_script_quote": q[:110],
                         "mapped_to_beat": b,
                         "delta": (abs(mk[slot] - b) if (mk[slot] and b) else None)}
    except Exception as e:
        out["error"] = f"{type(e).__name__}: {str(e)[:70]}"
    return out

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    inv = {r["code"]: r for r in json.load(open(os.path.join(HERE, "../../data/inventory.json")))}
    bt = set(f[:-5] for f in os.listdir(os.path.join(HERE, "../../data/beat_tables")) if f.endswith(".json"))
    cache = set(f.split(".")[0] for f in os.listdir(SCRIPTS))
    pool = sorted(c for c in (bt & cache)
                  if inv.get(c, {}).get("base") in ("rof", "fitp") and promo_only(c)[0])
    print(f"pool: {len(pool)} scripts with a cached prose script, a beat table, and an exact merge cut")
    import random; random.seed(11)
    codes = random.sample(pool, n)
    print(f"fidelity check on {n} scripts: {codes}\n")
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, codes))
    deltas = collections.Counter()
    for r in res:
        if "error" in r: print(f"  {r['code']}: ERROR {r['error']}"); continue
        print(f"  {r['code']} ({r['n_beats']} beats)")
        for slot in ("opening_ends", "middle_ends"):
            d = r[slot]
            mark = "same" if d["delta"] == 0 else (f"off by {d['delta']}" if d["delta"] is not None else "unmapped")
            deltas[d["delta"] if d["delta"] is not None else "unmapped"] += 1
            print(f"     {slot:13s} beats say {str(d['from_beats']):>3s} | script maps to {str(d['mapped_to_beat']):>3s} | {mark}")
            print(f"        script quote: \"{d['from_script_quote'][:95]}\"")
    tot = sum(deltas.values())
    agree = sum(v for k, v in deltas.items() if isinstance(k, int) and k <= 1)
    print(f"\n  within 1 beat: {agree}/{tot} ({agree/tot:.0%})   distribution: {dict(deltas)}")
    json.dump(res, open(os.path.join(HERE, "fidelity_result.json"), "w"), indent=1)
    print(f"  {llm.spend_report()}")
