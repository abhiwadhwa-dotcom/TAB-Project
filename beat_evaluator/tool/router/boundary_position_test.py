"""Where do the corpus's OWN stage boundaries actually sit, as a % of the plan?

RUN 2026-09-04. Result: boundary_position_result.json. This is the measurement behind the
STAGE DIVISION lock in tool_spec.md - do not re-derive the lock without re-running this.

Ground truth = each shape's own STAGE TRANSITION SIGNAL, quoted verbatim, judged against
the full beat table. Same method as setup_motion_test.py's 'sighted' arm, which is the
arm that was NOT retired (the retired arm was the shape-free 'setup completes' reading).

Tests BOTH cut points Abhi proposed: opening ends at 25%, midpoint ends at 75%.
Full reads enforced via beatsource.render. Cap: 1 call per script per boundary.
"""
import json, os, re, sys, collections
from concurrent.futures import ThreadPoolExecutor
HERE = "/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/tool/router"
sys.path.insert(0, HERE)
import llm, beatsource

KB = "/Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/model/knowledge_base"

def parse(fn, base):
    txt = open(os.path.join(KB, fn)).read().split("## APPENDIX")[0]
    parts = re.split(r'^#{0,4}\s*Template ([A-Z0-9]+) — .*$', txt, flags=re.M)
    out = {}
    for i in range(1, len(parts), 2):
        code, body = parts[i], parts[i+1]
        m = re.search(r'Scripts in this template:\s*(.+)', body)
        if not m: continue
        scripts = re.findall(r'\b((?:RCPI|JUN)\w+)', m.group(1))
        sigs = re.findall(r'STAGE TRANSITION SIGNAL:?\*?\*?\s*(.+?)(?=\n\s*\n|\Z)', body, flags=re.S)
        sigs = [re.sub(r'\s+', ' ', s).strip()[:700] for s in sigs]
        if len(sigs) < 2: continue
        out[f"{base}-{code}"] = dict(scripts=scripts, open_sig=sigs[0], mid_sig=sigs[1])
    return out

SHAPES = {**parse("rof_winner_templates.md", "ROF"), **parse("fitp_winner_templates.md", "FITP")}

SYS = ("You read a numbered beat plan for the opening act of an audio drama and mark ONE boundary, "
       "using only the definition given.\n\nDEFINITION (quoted verbatim from the story bible for this "
       "arc shape):\n\"{sig}\"\n\nMark the LAST beat before that shift.\n"
       "Reply with exactly one line: <beat number> ||| <few words quoted from that beat>")

def ask(code, sig, tag):
    try:
        body = beatsource.render(code, f"pcttest_{tag}")
    except Exception as e:
        return None, f"READFAIL {type(e).__name__}"
    try:
        txt, _ = llm.ask(SYS.format(sig=sig), body + "\n\nMark the boundary.", max_tokens=300)
    except Exception as e:
        return None, f"LLMFAIL {type(e).__name__}"
    line = next((l for l in txt.splitlines() if "|||" in l), txt)
    f = [x.strip() for x in line.split("|||")]
    m = re.search(r"\d+", f[0]) if f else None
    return (int(m.group()) if m else None), (f[1][:50] if len(f) > 1 else "")

jobs = []
for shape, d in SHAPES.items():
    for c in d["scripts"]:
        jobs.append((shape, c, d["open_sig"], "open"))
        jobs.append((shape, c, d["mid_sig"], "mid"))
print(f"{len(SHAPES)} shapes, {len(jobs)} calls", file=sys.stderr)

def one(j):
    shape, code, sig, tag = j
    b, q = ask(code, sig, tag)
    try: n = len(beatsource.load(code)["beats"])
    except Exception: n = None
    return dict(shape=shape, code=code, boundary=tag, n=n, beat=b, quote=q)

with ThreadPoolExecutor(max_workers=6) as ex:
    res = list(ex.map(one, jobs))
json.dump(res, open("boundary_position_result.json","w"), indent=1)
print("spend:", llm.spend() if hasattr(llm,'spend') else "", file=sys.stderr)
ok = [r for r in res if r["beat"] and r["n"]]
print(f"usable {len(ok)}/{len(res)}")
