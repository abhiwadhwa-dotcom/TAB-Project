"""
Measure how deep each field currently is, so a rebuilt or newly-added entry can be held to
the same standard instead of to an opinion.

Uses the validated four-shape reader from routing_audit.py. A known-answer control runs first
and the script refuses to print counts if it fails - a zero from a broken reader is
indistinguishable from a clean result, which is how four earlier checks went wrong.
"""
import os, sys, re, json, collections, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from routing_audit import PATTERNS
KB = os.path.join(HERE, "../../model/knowledge_base")

# Some fields are CONTAINERS whose content lives in nested blocks beneath them.
# `WHAT BREAKS THIS TEMPLATE:` has 0 words directly under it in 6 of 7 ROF shapes - its
# content is the wrong-move blocks below. Measured naively it looks empty; measured to the
# next TOP-LEVEL field it is 1,250-1,900 words. Depth for these is measured to the next
# top-level field, not to the next heading of any kind.
TOP_LEVEL = ["WHAT THIS TEMPLATE ACHIEVES", "PS STAGE", "ARC STAGES", "UNDERLYING MECHANISM",
             "WHAT BREAKS THIS TEMPLATE", "CANONICAL EXEMPLAR", "SUPPORTING SCRIPTS",
             "PAIRED PS PATTERN", "Scripts in this template", "Distinct concepts",
             "BEAT PATTERN SIGNATURE", "BASE SCOPE", "SEVERITY RANGE", "FIX SCOPE",
             "WHAT THIS FAILURE IS", "PS CONTRIBUTION", "EARLY WARNING SIGNAL",
             "WHERE IT BREAKS", "CHARACTER STATE CHAIN", "LISTENER STATE CHAIN",
             "RECOVERY WINDOW", "WHY THIS STATE FAILS AT MERGE", "SCRIPTS + EVIDENCE",
             "STRUCTURAL FIX", "RELATED FAILURES", "TEMPLATE NOTE"]
# Discovered by the control failing, one at a time - each of these has 0 words directly
# beneath it because its content is nested sub-fields (`Arc stage:`, `Before break:`,
# `Verbatim from beat table:`). Any field the control reports as empty belongs here.
CONTAINERS = {"what breaks this template", "arc stages", "ps stage",
              "where it breaks", "character state chain", "listener state chain",
              "scripts + evidence", "structural fix", "recovery window"}


def blocks(path):
    """[(field_name, word_count)] for every heading in the file, in order."""
    lines = open(os.path.join(KB, path)).read().splitlines()
    hits = []
    for i, line in enumerate(lines):
        for nm, rx in PATTERNS:
            m = rx.match(line)
            if m:
                name = (m.group(2) if nm == "numbered" else m.group(1)).strip()
                # Content often sits ON the heading line - `Entry: Talia enters Q1 in myth-mode...`
                # An earlier version counted only the lines BELOW, so every inline field
                # measured 0 words and looked empty. The control below now catches that.
                inline = line[m.end():].strip().lstrip(':*').strip()
                hits.append((i, name, inline))
                break
    tl = {t.lower() for t in TOP_LEVEL}
    out = []
    for j, (i, name, inline) in enumerate(hits):
        if name.lower() in CONTAINERS:
            end = next((hits[k][0] for k in range(j+1, len(hits))
                        if hits[k][1].lower() in tl), len(lines))
        else:
            end = hits[j+1][0] if j+1 < len(hits) else len(lines)
        body = (inline + " " + " ".join(lines[i+1:end])).split()
        out.append((name, len(body)))
    return out

def baseline(paths, min_occ=3):
    per = collections.defaultdict(list)
    for p in paths:
        for name, w in blocks(p):
            per[name.lower()].append(w)
    return {k: v for k, v in per.items() if len(v) >= min_occ}

WIN = ["rof_winner_templates.md", "fitp_winner_templates.md"]
FAIL = [f"{b}_failures_{s}.md" for b in ("rof", "fitp") for s in ("opening", "midpoint", "premerge")]

if __name__ == "__main__":
    # CONTROL: these must be found, with non-zero depth, or the reader is broken.
    # Controls deliberately include INLINE fields (`Entry:`, `Scripts in this template:`),
    # which the first version measured as 0 words because their content is on the heading line.
    ctrl = {"what breaks this template": WIN, "structural fix": FAIL, "recovery window": FAIL,
            "entry": WIN, "scripts in this template": WIN, "where it breaks": FAIL}
    bad = []
    for name, paths in ctrl.items():
        b = baseline(paths, min_occ=1)
        if name not in b or st.median(b[name]) == 0: bad.append(name)
    print("CONTROL:", "PASS" if not bad else f"FAIL — unseen or empty: {bad}. COUNTS MEANINGLESS.")
    if bad: sys.exit(1)

    for label, paths in (("WINNER TEMPLATE FIELDS", WIN), ("FAILURE SIGNATURE FIELDS", FAIL)):
        b = baseline(paths)
        print(f"\n{'='*88}\n{label} — words per block, across all entries\n")
        print(f"  {'field':44s} {'n':>3s} {'min':>5s} {'med':>5s} {'max':>5s}")
        rows = sorted(b.items(), key=lambda x: -st.median(x[1]))
        for k, v in rows[:22]:
            print(f"  {k[:43]:44s} {len(v):3d} {min(v):5d} {int(st.median(v)):5d} {max(v):5d}")
        json.dump({k: {"n": len(v), "min": min(v), "median": int(st.median(v)), "max": max(v)}
                   for k, v in b.items()},
                  open(os.path.join(HERE, f"depth_baseline_{label.split()[0].lower()}.json"), "w"), indent=1)
    print("\nbaselines written")
