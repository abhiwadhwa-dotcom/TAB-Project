"""
Attribute every 'what goes wrong' block to REAL loser scripts.

63 wrong-move blocks exist across the two winner files. 27 already cite a script; 36 cite
nothing and read as observation while describing a mistake nobody is recorded as making.

Method, inverted for recall: for each LOSER script, show its beat table and the candidate
wrong-moves for its own base, and ask which it actually exhibits, with the beat cited. Asking
per-loser rather than per-block means every loser is examined against every candidate, and a
block with no real instance stays empty rather than being forced onto the nearest script.

Cross-base matching is a routing error, not a tie: ROF blocks are offered only to ROF losers.
"""
import os, re, sys, json, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import llm
KB = os.path.join(HERE, "../../model/knowledge_base")
BT = os.path.join(HERE, "../../data/beat_tables")
CODE = re.compile(r'\b(?:RCPI|JUN|LFRW|MCPI)\d{4,9}\b')

def wrong_moves(base):
    """[(id, shape, stage-name, one-line mistake, already_cited)]"""
    f = f"{base}_winner_templates.md"
    t = open(os.path.join(KB, f)).read()
    if base == "rof":
        heads = [(m.start(), m.group(1)) for m in re.finditer(r'^Template ([A-G]) — ', t, re.M)]
    else:
        heads = [(m.start(), m.group(1)) for m in re.finditer(r'^## (FITP-T\d)', t, re.M)]
    pat = re.compile(r'^(?:\*\*)?((?:Opening|Midpoint|Pre-merge)[^\n]{0,70}?[Ww]rong [Mm]ove \d[^\n]{0,60})(?:\*\*)?:?\s*$', re.M)
    out = []
    for m in pat.finditer(t):
        shape = next((n for s, n in reversed(heads) if s < m.start()), "?")
        seg = t[m.end(): m.end() + 2500]
        does = re.search(r'\(1\)\s*WHAT THE WRITER DOES:?\s*(.{0,320})', seg, re.S)
        one = " ".join((does.group(1) if does else seg[:320]).split())
        out.append(dict(id=f"{base}:{shape}:{len(out)}", shape=shape, name=m.group(1).strip(),
                        mistake=one, already=sorted(set(CODE.findall(seg)))))
    return out

def losers(base):
    inv = json.load(open(os.path.join(HERE, "../../data/inventory.json")))
    bt = set(x[:-5] for x in os.listdir(BT) if x.endswith(".json"))
    return sorted(r["code"] for r in inv
                  if r.get("base") == base and "Loser" in (r.get("status") or "") and r["code"] in bt)

SYSTEM = ("You are shown a numbered beat plan for the opening act of an audio drama, and a list of "
 "named construction mistakes. Decide which mistakes THIS beat plan actually makes.\n\n"
 "Rules:\n"
 "- Only report a mistake the beats demonstrably make. A plan that merely could have made it does not count.\n"
 "- Most plans make NONE or ONE of them. Reporting many is almost always wrong.\n"
 "- Cite the beat number that shows it.\n"
 "- Output one line per mistake found: <mistake_id> | <beat number> | <under 15 words on what shows it>\n"
 "- If none apply, output exactly: NONE\n"
 "- No preamble, no other text.")

CHUNK = 8   # candidates per call. Measured: with 8 the model answers in ~5 tokens; with 16 it
            # deliberates past 1000 and returns EMPTY content with finish_reason=length, and with
            # 38 plus a full beat table it passes 4000. An empty completion parses as "no matches",
            # so the first run reported 0 hits across 33 losers x 38 mistakes and looked like a
            # clean negative. Small chunks keep every answer crisp and every zero real.


def ask_one(base, code, moves):
    beats = json.load(open(os.path.join(BT, code + ".json")))["beats"]
    L = [f"BEAT PLAN ({code}):"]
    for i, b in enumerate(beats, 1):
        L.append(f"{i}. {b.get('what_happens','')}")
        L.append(f"   character feels: {b.get('underlying_emotion','')}")
        L.append(f"   listener feels: {b.get('listener_state','')}")
    L.append("\nCANDIDATE MISTAKES:")
    for m in moves:
        L.append(f"- id {m['id']} :: {m['mistake'][:260]}")
    L.append("\nWhich does this beat plan actually make?")
    try:
        # 500 was too small: this endpoint returned finish_reason=length with EMPTY content
        # on every call, so 33 losers x 38 mistakes produced zero matches and looked like a
        # clean negative result. A zero from a truncated call is indistinguishable from
        # "no mistakes found" - which is exactly the trap flagged earlier this session.
        txt, _ = llm.ask(SYSTEM, "\n".join(L), max_tokens=2000)
    except Exception as e:
        return code, [], f"{type(e).__name__}: {e}"
    hits = []
    for line in txt.splitlines():
        if "|" not in line: continue
        p = [x.strip() for x in line.split("|")]
        mid = p[0].lstrip("-* ").replace("id ", "").strip()
        if any(mid == m["id"] for m in moves):
            bm = re.search(r"\d+", p[1]) if len(p) > 1 else None
            hits.append(dict(move=mid, beat=int(bm.group()) if bm else None,
                             why=p[2] if len(p) > 2 else ""))
    return code, hits, None

def run(base, workers=6):
    moves = wrong_moves(base)
    ls = losers(base)
    print(f"{base}: {len(moves)} wrong-move blocks ({sum(1 for m in moves if not m['already'])} "
          f"unattributed) x {len(ls)} loser scripts")
    chunks = [moves[i:i+CHUNK] for i in range(0, len(moves), CHUNK)]
    jobs = [(c, ch) for c in ls for ch in chunks]
    print(f"   {len(ls)} losers x {len(chunks)} chunks of {CHUNK} = {len(jobs)} calls")
    with ThreadPoolExecutor(workers) as ex:
        raw = list(ex.map(lambda j: ask_one(base, j[0], j[1]), jobs))
    merged = collections.defaultdict(list); errs = {}
    for code, hits, err in raw:
        merged[code].extend(hits)
        if err: errs[code] = err
    return moves, [(c, merged[c], errs.get(c)) for c in ls]

if __name__ == "__main__":
    base = sys.argv[1]
    moves, res = run(base)
    json.dump({"moves": moves,
               "hits": {c: h for c, h, e in res},
               "errors": {c: e for c, h, e in res if e}},
              open(os.path.join(HERE, f"attribution_{base}.json"), "w"), indent=1)
    per = collections.Counter()
    for c, h, e in res:
        for x in h: per[x["move"]] += 1
    named = {m["id"]: m for m in moves}
    matched = [m for m in moves if per.get(m["id"])]
    print(f"\nblocks now backed by >=1 real loser: {len(matched)}/{len(moves)}")
    print(f"errors: {len([1 for c,h,e in res if e])}")
    print(f"\n{llm.spend_report()}")
