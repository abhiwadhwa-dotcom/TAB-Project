#!/usr/bin/env python3
"""Measure a draft's prose against the winning Q1s.

Usage:
    python3 beat_evaluator/tools/prose_scan.py <draft.txt> [more.txt ...]
    python3 beat_evaluator/tools/prose_scan.py --winners     # just print the baseline

Prints every figure in tool/restore_2026_08_13/tab_prose.md — per 1,000 words —
next to the winners' median and full range, and flags anything outside that range.

The baseline is read live from tool/restore_2026_08_13/winning_openings.md, so it
updates by itself whenever an entry is added to or removed from that file.
RCPI2246 is excluded from the baseline: its Q1 is 105 characters, too short to measure.
"""
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPENINGS = ROOT / "tool" / "restore_2026_08_13" / "winning_openings.md"
TOO_SHORT_TO_MEASURE = {"RCPI2246"}


def strip_markup(text):
    """Drop sluglines and markdown emphasis so only narration and dialogue remain."""
    text = re.sub(r"\*\*\\?\[[^\]]*\\?\]\*\*", "", text)
    text = re.sub(r"\[[^\]]{0,160}\]", "", text)
    return re.sub(r"[\\*]", "", text)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?…])\s+", text) if len(s.strip()) > 1]


def measure(raw):
    text = strip_markup(raw)
    words = len(text.split())
    if words == 0:
        return None
    per_k = 1000.0 / words
    lengths = [len(s.split()) for s in sentences(text)]
    return {
        "words": words,
        "dialogue lines": len(re.findall(r"[“\"][^”\"]{3,}[”\"]", text)) * per_k,
        "internal questions": text.count("?") * per_k,
        "negation pairs": len(re.findall(
            r"\b(?:not|wasn.t|isn.t|never)\b[^.\n]{0,70}\.\s*(?:It was|It |That was|Something)",
            text, re.I)) * per_k,
        "short sentences %": 100.0 * sum(1 for n in lengths if n <= 4) / max(len(lengths), 1),
        "em-dashes": text.count("—") * per_k,
        "ellipses": (text.count("…") + text.count("...")) * per_k,
    }


def baseline():
    if not OPENINGS.exists():
        sys.exit(f"cannot find {OPENINGS}")
    entries = re.findall(r"## (\w+) — \w+.*?```\n(.*?)\n```", OPENINGS.read_text(), re.S)
    rows = {code: measure(q) for code, q in entries if code not in TOO_SHORT_TO_MEASURE}
    rows = {c: m for c, m in rows.items() if m}
    if not rows:
        sys.exit("no measurable winner entries found")
    stats = {}
    for key in next(iter(rows.values())):
        vals = [m[key] for m in rows.values()]
        stats[key] = (statistics.median(vals), min(vals), max(vals))
    return stats, len(rows)


def report(label, m, stats):
    print(f"\n=== {label}  ({m['words']} words) ===")
    print(f"{'':20} {'draft':>8} {'winners med':>12} {'winners range':>18} {'x median':>9}   flag")
    for key, (med, lo, hi) in stats.items():
        if key == "words":
            continue
        val = m[key]
        if val > hi:
            flag = "OUTSIDE (high) -> rule"
        elif val < lo:
            flag = "OUTSIDE (low) -> rule"
        else:
            flag = ""
        ratio = f"{val / med:8.2f}x" if med > 0 else "       --"
        print(f"{key:20} {val:8.1f} {med:12.1f} {lo:8.1f}-{hi:<9.1f} {ratio}   {flag}")


def main():
    args = sys.argv[1:]
    stats, n = baseline()
    print(f"baseline: {n} winning Q1s from {OPENINGS.name} (all figures per 1,000 words)")
    if not args or args[0] == "--winners":
        for key, (med, lo, hi) in stats.items():
            if key != "words":
                print(f"   {key:20} median {med:7.1f}   range {lo:.1f}-{hi:.1f}")
        return
    for path in args:
        p = Path(path)
        if not p.exists():
            print(f"\n!! {path} not found")
            continue
        m = measure(p.read_text(encoding="utf-8", errors="replace"))
        if m is None:
            print(f"\n!! {path} is empty")
            continue
        report(p.name, m, stats)


if __name__ == "__main__":
    main()
