"""
Do the twelve shape signals share an operable shape-free form?

All twelve say the same thing in different vocabularies: the opening ends where the SETUP
COMPLETES and the MOTION BEGINS. If that abstraction is real, marking a boundary by it -
blind, without knowing the shape - must land where the shape's OWN signal lands.

Test: Template D's 11 scripts, marked two ways.
  A. blind: "setup completes, motion begins", judge never told the shape
  B. sighted: Template D's own signal, quoted verbatim into the prompt

Agreement within one beat = the abstraction operates. Disagreement = it is a nice sentence
that does not work, and the shape-specific signals stay the only rule.

Full reads enforced via beatsource.render.
"""
import json, os, re, sys, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import llm, beatsource

D = ["RCPI2064","RCPI3298","RCPI3215","RCPI3251","RCPI3283","RCPI2458",
     "RCPI6091","RCPI7000","RCPI6061","RCPI3676","RCPI6176"]

BLIND = ("You read a numbered beat plan for the opening act of an audio drama and mark one boundary.\n\n"
 "THE OPENING ENDS where the SETUP COMPLETES AND THE MOTION BEGINS. Up to that point the plan is "
 "establishing a situation - who these people are, what was done to them, what the world is like. "
 "After it something is actively in motion: a character commits to an act, two separate threads make "
 "contact, a mechanism delivers a result, or someone stops being passive and starts pursuing.\n\n"
 "Mark the LAST beat of the establishing run.\n"
 "Reply with exactly one line: <beat number> ||| <few words quoted from that beat> ||| <under 15 words why>")

SIGHTED = ("You read a numbered beat plan and mark where its opening ends, using the definition given.\n\n"
 "DEFINITION (quoted from the story bible for this arc shape):\n"
 "\"Opening ends when the listener has received the full accumulated ledger and the present-day action "
 "begins. The transition signal is usually the scene that establishes the present-day stakes context - "
 "the mating-season ceremony, Damon's arrival rippling through the pack, the 'today feels different' "
 "premonition - which marks the shift from backstory accumulation to present-day convergence approach.\"\n\n"
 "Mark the LAST beat before that shift.\n"
 "Reply with exactly one line: <beat number> ||| <few words quoted from that beat> ||| <under 15 words why>")

def ask(code, system, tag):
    body = beatsource.render(code, f"setup_motion_{tag}")
    try:
        txt, _ = llm.ask(system, body + "\n\nMark the boundary.", max_tokens=900)
    except Exception as e:
        return None, f"{type(e).__name__}"
    line = next((l for l in txt.splitlines() if "|||" in l), txt)
    f = [x.strip() for x in line.split("|||")]
    m = re.search(r"\d+", f[0]) if f else None
    return (int(m.group()) if m else None), (f[1][:60] if len(f) > 1 else "")

def one(code):
    a, qa = ask(code, BLIND, "blind")
    b, qb = ask(code, SIGHTED, "sighted")
    return dict(code=code, n=len(beatsource.load(code)["beats"]),
                blind=a, blind_q=qa, sighted=b, sighted_q=qb,
                delta=(abs(a-b) if (a and b) else None))

if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, D))
    print(f"{'script':11s} {'beats':>5s} {'blind':>6s} {'sighted':>8s} {'delta':>6s}")
    ds = []
    for r in res:
        d = r["delta"]; ds.append(d)
        print(f"{r['code']:11s} {r['n']:5d} {str(r['blind']):>6s} {str(r['sighted']):>8s} {str(d):>6s}")
        print(f"            blind:  \"{r['blind_q']}\"")
        print(f"            sighted:\"{r['sighted_q']}\"")
    ok = [d for d in ds if d is not None]
    within = sum(1 for d in ok if d <= 1)
    print(f"\n  within 1 beat: {within}/{len(ok)}   deltas: {sorted(x for x in ok)}")
    print(f"  VERDICT: " + ("the shape-free form OPERATES — it reproduces the shape's own signal"
          if within >= len(ok)*0.8 else
          "the shape-free form DOES NOT operate — it is an abstraction that does not mark the same place"))
    json.dump(res, open(os.path.join(HERE, "setup_motion_result.json"), "w"), indent=1)
    print(f"  {llm.spend_report()}")
