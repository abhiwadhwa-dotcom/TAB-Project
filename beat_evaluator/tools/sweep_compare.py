#!/usr/bin/env python3
"""Compare the per-shape sweep files without loading all of them into a conversation.

Usage:
    python3 beat_evaluator/tools/sweep_compare.py            # status + shared findings per shape
    python3 beat_evaluator/tools/sweep_compare.py --cast     # who appears in which shape
    python3 beat_evaluator/tools/sweep_compare.py --shared   # shared-findings text, shape by shape

Each agent writes one file per shape to beat_evaluator/model/sweep/. This pulls out the
"WHAT ALL ... SHARE" and "WHERE THEY DIFFER" blocks so requirements can be compared across
shapes rather than read one file at a time.
"""
import re
import sys
from pathlib import Path

SWEEP = Path(__file__).resolve().parents[1] / "model" / "sweep"
ORDER = ["ROF-A", "ROF-B", "ROF-C", "ROF-D", "ROF-E", "ROF-F", "ROF-G",
         "FITP-T1", "FITP-T2", "FITP-T3", "FITP-T4", "FITP-T5"]
CAST = ["Talia", "Damon", "Marcy", "Edward", "Layla", "Nora", "Anna",
        "George", "Caden", "Maya", "Sylvie", "Liseli", "Cassandra", "Diane"]


def files():
    return {p.stem: p for p in sorted(SWEEP.glob("*.md"))}


def block(text, *headings):
    """Return the section under the first matching heading, up to the next heading of same level."""
    for h in headings:
        m = re.search(r"^(#{1,4})\s*.*" + h + r".*$", text, re.M | re.I)
        if not m:
            continue
        level = len(m.group(1))
        rest = text[m.end():]
        nxt = re.search(r"^#{1," + str(level) + r"}\s", rest, re.M)
        return rest[: nxt.start()] if nxt else rest
    return ""


def bullets(text):
    items = re.findall(
        r"^\s*(?:\*\*\s*\d{1,2}[.)]\s*|\d{1,2}[.)]\s+|[-*]\s+)(.*)$", text, re.M)
    return [re.sub(r"\s+", " ", b).strip() for b in items if b.strip()]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--status"
    have = files()
    missing = [s for s in ORDER if s not in have]

    print(f"sweep files: {len(have)}/{len(ORDER)}")
    if missing:
        print(f"still missing: {', '.join(missing)}")
    print()

    if mode == "--cast":
        print(f"{'shape':9} " + " ".join(f"{c[:6]:>7}" for c in CAST))
        for s in ORDER:
            if s not in have:
                continue
            t = have[s].read_text()
            row = []
            for c in CAST:
                n = len(re.findall(r"\b" + c + r"\b", t, re.I))
                row.append(f"{n:>7}" if n else f"{'-':>7}")
            print(f"{s:9} " + " ".join(row))
        return

    for s in ORDER:
        if s not in have:
            continue
        t = have[s].read_text()
        shared = bullets(block(t, "WHAT ALL", "WHAT BOTH"))
        differ = bullets(block(t, "WHERE THEY DIFFER"))
        if mode == "--shared":
            print(f"===== {s}  ({len(shared)} shared) =====")
            for b in shared:
                print(f"  - {b}")
            print()
        else:
            print(f"{s:9} {len(t.split()):6} words   {len(shared):3} shared   {len(differ):3} differences")


if __name__ == "__main__":
    main()
