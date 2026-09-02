"""
Field parity across ROF and FITP, in BOTH the winner files and the failure files.

USES THE EXISTING FOUR-SHAPE HEADING READER from routing_audit.py. It does not define its
own. Three separate checks in this project have now produced a confident wrong number by
writing a fresh regex that read only one heading shape - the newest reported 36 fields
"missing from FITP" that were all present as `### NAME` instead of `NAME:`. routing_audit.py's
own docstring already recorded this failure ("204 blocks were invisible to it. The audit
verified its own parser, not the corpus."). One reader, one home.

A known-answer assertion runs before any count is printed.
"""
import os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from routing_audit import PATTERNS

KB = os.path.join(HERE, "../../model/knowledge_base")
WINNER = {"rof": "rof_winner_templates.md", "fitp": "fitp_winner_templates.md"}
FAILURE = {"rof": ["rof_failures_opening.md", "rof_failures_midpoint.md", "rof_failures_premerge.md"],
           "fitp": ["fitp_failures_opening.md", "fitp_failures_midpoint.md", "fitp_failures_premerge.md"]}

def headings(text):
    out = collections.Counter()
    for line in text.splitlines():
        for name, rx in PATTERNS:
            m = rx.match(line)
            if m:
                out[(m.group(2) if name == "numbered" else m.group(1)).strip()] += 1
                break
    return out

def read(paths):
    c = collections.Counter()
    for p in paths:
        c.update(headings(open(os.path.join(KB, p)).read()))
    return c

def compare(label, rof_paths, fitp_paths, min_occ=2):
    R, F = read(rof_paths), read(fitp_paths)
    R = collections.Counter({k: v for k, v in R.items() if v >= min_occ})
    F = collections.Counter({k: v for k, v in F.items() if v >= min_occ})
    onlyR = sorted(set(R) - set(F)); onlyF = sorted(set(F) - set(R))
    print(f"\n{'='*94}\n{label}\n  recurring fields: ROF {len(R)} · FITP {len(F)} · shared {len(set(R)&set(F))}")
    print(f"\n  IN ROF ONLY ({len(onlyR)}):")
    for k in onlyR: print(f"     {k[:60]:62s} ROF x{R[k]}")
    print(f"\n  IN FITP ONLY ({len(onlyF)}):")
    for k in onlyF: print(f"     {k[:60]:62s} FITP x{F[k]}")
    return R, F

if __name__ == "__main__":
    # KNOWN-ANSWER CONTROL. These five are present in BOTH winner files - verified by direct
    # grep on 2026-09-02. If the reader cannot see them, its counts mean nothing.
    Rw = read([WINNER["rof"]]); Fw = read([WINNER["fitp"]])
    ctrl = ["WHAT BREAKS THIS TEMPLATE", "UNDERLYING MECHANISM", "CANONICAL EXEMPLAR",
            "SUPPORTING SCRIPTS", "PAIRED PS PATTERN"]
    bad = [c for c in ctrl if not (Rw.get(c) and Fw.get(c))]
    print("CONTROL - five fields known present in both winner files:",
          "PASS" if not bad else f"FAIL, unseen: {bad}  -> READER IS BROKEN, COUNTS MEANINGLESS")
    if bad: sys.exit(1)
    compare("WINNER TEMPLATES", [WINNER["rof"]], [WINNER["fitp"]])
    compare("FAILURE SIGNATURES", FAILURE["rof"], FAILURE["fitp"])
