"""
Mark the two upstream stage boundaries on a beat plan, WITHOUT knowing its shape.

WHY THIS EXISTS
    tool_spec.md L435 locates a stage boundary by "scanning beats sequentially and checking when
    the required exit states are achieved" - and those states are per-template. So an arc whose
    shape is unknown cannot even have its boundaries located, let alone graded, and four of the
    six upstream state gates go dark. That is the circular dependency this breaks.

WHERE THE DEFINITION COMES FROM
    Not from me. All twelve shapes state a STAGE TRANSITION SIGNAL, and every one of them names an
    EVENT, not a required state. Read together they say the same two things in twelve vocabularies:

    Opening ends - the first irreversible thing:
      A  "the Damon-sent narrator intrusion"            B  "the ellipsis itself"
      C  "Damon's involuntary response fires"           D  "the present-day action begins"
      E  "the confirmation beat - the two arcs visibly and supernaturally connect"
      F  "the first beat where he fails to suppress the compulsion"
      G  "the stolen object is in Marcy's possession ... Talia has made the decision to act"
      T1 "Damon makes an active choice to pursue the dream's source"
      T2 "Talia makes contact with the sacred object"
      T3 "Damon begins actively seeking the source of the scent"
      T4 "the two threads make their first causal contact"
      T5 "Fate's mechanism has declared its answer"

    Midpoint ends - the approach becomes unavoidable:
      A  "Talia unaware and approaching in servant-mode"
      C  "maximum urgency about the unavoidable reckoning"
      D  "the forced errand is issued and Talia has accepted it ... the towels are in her hands"
      E  "both characters arrive at the maximum point of their parallel arcs"
      F  "the approach beat"                            G  "Talia is at or inside the threshold"
      T1 "Damon's wolf responds specifically and distinctively to Talia"
      T2 "the power surge has halted the immediate violence"
      T3 "the black wolf vision"                        T4 "the thwarted convergence culminates"
      T5 "the public wrong is complete and irrevocable"

    Every one is an event a reader can point at in a beat. None needs a template.

BLINDNESS
    The marker is never shown the script's shape, its template's own signal, or its outcome.
    Enforced in code - build_prompt raises if any leaks in.
"""
import json, os, re, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import llm
import beatsource

BT = os.path.join(HERE, "../../data/beat_tables")
CACHE = os.path.join(HERE, "boundary_cache")

SYSTEM = (
 "You read a numbered beat plan for the opening act of an audio drama and mark two boundaries in "
 "it. You are not judging quality - never say whether the plan is good or bad.\n\n"
 "BOUNDARY 1 - where the OPENING ends.\n"
 "The last beat before the FIRST IRREVERSIBLE THING happens. Up to that point the plan is "
 "establishing a world and a situation. After it, something is in motion that cannot be called "
 "back: a character commits to an act, two separate threads make contact for the first time, "
 "something supernatural touches someone, a declaration is made that fixes an outcome, or a body "
 "reacts before its owner decides. Mark the beat BEFORE that thing, so boundary 1 is the last "
 "beat of the establishing run.\n\n"
 "BOUNDARY 2 - where the MIDDLE ends.\n"
 "The last beat before the ending becomes unavoidable. After it the plan is committed: someone is "
 "at a threshold, an errand or approach has been accepted, a wrong has been sealed and cannot be "
 "undone, or two characters are about to occupy the same space. Boundary 2 is the last beat before "
 "that commitment closes.\n\n"
 "RULES\n"
 "- Boundary 1 < boundary 2 < the final beat number. Never equal, never out of order.\n"
 "- If the plan is too short or too undramatised to have a boundary, answer 0 for it and say why. "
 "0 is a real answer; do not force a number.\n"
 "- Quote a few words from the beat that decided each one.\n"
 "- Reply with exactly two lines and nothing else:\n"
 "  OPENING_ENDS | <beat number> | <few words quoted> | <under 15 words why>\n"
 "  MIDDLE_ENDS | <beat number> | <few words quoted> | <under 15 words why>"
)

LEAK = re.compile(r'\bTemplate\s+[A-G]\b|\bFITP-T\d\b|STAGE TRANSITION SIGNAL', re.I)

def build_prompt(beats, code=None):
    # Beat text comes ONLY from beatsource.render, which emits every beat and all three
    # columns and raises on any partial read. Never build this string by hand here.
    body = beatsource.render(code, "stage_boundaries") if code else None
    if body is None:
        raise AssertionError("stage_boundaries requires a script code so the full read can be verified")
    L = [body, "", f"Mark the two boundaries. Beat numbers must be between 1 and {len(beats)}."]
    p = "\n".join(L)
    if LEAK.search(p):
        raise AssertionError("BLINDNESS VIOLATION — shape information reached the marker")
    return p

def mark(code, use_cache=True):
    beats = beatsource.load(code)["beats"]
    prompt = build_prompt(beats, code)
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1((code + "|" + prompt + "|" + SYSTEM).encode()).hexdigest()[:16]
    cf = os.path.join(CACHE, f"{key}.json")
    if use_cache and os.path.exists(cf):
        return json.load(open(cf))
    txt, _ = llm.ask(SYSTEM, prompt, max_tokens=2500)
    out = {"code": code, "n_beats": len(beats), "opening_ends": None, "middle_ends": None,
           "evidence": {}, "raw": txt}
    for line in txt.splitlines():
        if "|" not in line: continue
        p = [x.strip() for x in line.split("|")]
        tag = p[0].lstrip("-* ").upper()
        m = re.search(r"\d+", p[1]) if len(p) > 1 else None
        if m is None: continue
        v = int(m.group())
        slot = "opening_ends" if "OPENING" in tag else ("middle_ends" if "MIDDLE" in tag else None)
        if slot:
            out[slot] = v
            out["evidence"][slot] = {"quote": p[2] if len(p) > 2 else "",
                                     "why": p[3] if len(p) > 3 else ""}
    a, b, n = out["opening_ends"], out["middle_ends"], len(beats)
    out["valid"] = bool(a and b and 0 < a < b < n)
    out["invalid_reason"] = None if out["valid"] else \
        f"need 0 < opening({a}) < middle({b}) < n_beats({n})"
    json.dump(out, open(cf, "w"), indent=1)
    return out

if __name__ == "__main__":
    for c in sys.argv[1:]:
        r = mark(c)
        print(f"{c}: {r['n_beats']} beats -> opening ends {r['opening_ends']}, "
              f"middle ends {r['middle_ends']}  valid={r['valid']}")
        for k, v in r["evidence"].items():
            print(f"    {k}: \"{v['quote'][:60]}\" — {v['why'][:60]}")
