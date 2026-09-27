#!/usr/bin/env python3
"""Measure a draft's prose against the winning Q1s.

Usage:
    python3 beat_evaluator/tools/prose_scan.py <draft.txt> [more.txt ...]
    python3 beat_evaluator/tools/prose_scan.py --winners     # just print the baseline

Prints every figure in tool/restore_2026_08_13/tab_prose.md (the sound of the
prose, as densities per 1,000 words) and in tool/restore_2026_08_13/writing_rules.md
(how a scene is built and how the prose keeps a listener with it, as percentages) next to
the winners' median and full range, and flags anything outside that range.

The orientation figures are measured on the raw text, because they depend on scene
markers and line breaks that strip_markup removes, and script by script rather than
on the winners concatenated — a join between two scripts otherwise reads as one line
of speech following another.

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


TIE_BACK = (r'^(but|and|so|then|yet|still|until|even|meanwhile|back|later|now|as|when|after|before|since|'
            r'one day|that night|that morning|that evening|from that|by the|by dawn|by morning|outside|'
            r'inside|downstairs|upstairs|below|above|not far|the moment|the next|hours|minutes|while|'
            r'on the other side|elsewhere|far away|somewhere|behind her|behind him|three days|four hundred)\b')

SPEECH_TAG = (r"\b(said|asked|replied|snapped|whispered|shouted|murmured|growled|barked|muttered"
              r"|purred|hissed|called|answered|added|repeated|spat|sneered|demanded|ordered|breathed"
              r"|laughed|screamed|cried|roared|told|insisted|continued|stammered|sobbed|yelled|echoed"
              r"|commanded|scoffed|chuckled|smirked|urged|warned|declared|decreed)\b")
CAST = r"\b(Talia|Damon|Marcy|Anna|Layla|Edward|Nora|Caden|Maya|Rosie)\b"
ROLE = (r"\b(omega|alpha|luna|princess|prince|beta|elder|ringleader|sister|daughter|mother|father"
        r"|friend|maid|cook|leader|head|betrothed|servant|guard|pack|whipping girl)\b")
# Markers are matched wherever they sit. Three winners write them inline, mid-paragraph,
# and a line-anchored pattern reads those scripts as a single scene.
SCENE_MARKER = r"\**\\?\[[^\]]{5,400}\\?\]\**"


def _normalise(raw):
    """Keep scene markers and line breaks; only smooth escapes and curly quotes."""
    for a, b in [("\\[", "["), ("\\]", "]"), ("\\!", "!"),
                 ("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"')]:
        raw = raw.replace(a, b)
    return raw


def _speech_lines(raw):
    """Each line that is primarily speech, with whether its owner is named on that line."""
    out = []
    for line in raw.split("\n"):
        clean = line.strip().lstrip("*_ ").strip()
        if not clean.startswith('"'):
            out.append(None)          # narration or blank: it breaks a bare run
            continue
        outside = re.sub(r'"[^"]*"', "", clean)
        tagged = bool(re.search(SPEECH_TAG, outside, re.I) or re.search(CAST, outside))
        quoted = re.findall(r'"([^"]+)"', clean)
        out.append((tagged, len(quoted[0].split()) if quoted else 0))
    return out


def _scenes(raw):
    parts = re.split(SCENE_MARKER, raw)
    return [p for p in parts[1:] if p.strip()]


def _first_line(body):
    for line in body.split("\n"):
        line = line.strip().lstrip("*_# ").strip()
        if len(line) > 2:
            return line
    return ""


def _last_line(body):
    lines = [l.strip() for l in body.split("\n") if l.strip()]
    return lines[-1] if lines else ""


def orientation(raw):
    """The measures that depend on scene markers and line breaks, from writing_rules.md."""
    raw = _normalise(raw)
    seq = _speech_lines(raw)
    speech = [s for s in seq if s]
    runs, cur = [], 0
    for item in seq:
        if item and not item[0]:
            cur += 1
        else:
            if cur:
                runs.append(cur)
            cur = 0
    if cur:
        runs.append(cur)
    in_long_run = sum(r for r in runs if r >= 3)
    tiny_bare = sum(1 for tagged, n in speech if not tagged and n <= 2)

    scenes = _scenes(raw)
    reaches_back = 0
    for s in scenes[1:]:
        first = _first_line(s)
        if re.match(TIE_BACK, first.strip().lower()):
            reaches_back += 1

    firsts_total = firsts_labelled = 0
    for name in ["Anna", "Nora", "Edward", "Layla", "Caden", "Maya", "Rosie", "Marcy", "Damon"]:
        m = re.search(r"\b" + name + r"\b", raw)
        if not m:
            continue
        firsts_total += 1
        if re.search(ROLE, raw[max(0, m.start() - 90):m.end() + 90], re.I):
            firsts_labelled += 1

    pct = lambda a, b: 100.0 * a / b if b else 0.0
    return {
        "voice: speech in 3+ bare run %": pct(in_long_run, len(speech)),
        "voice: longest bare run": float(max(runs) if runs else 0),
        "voice: bare 1-2 word speech %": pct(tiny_bare, len(speech)),
        "arrival: first mentions unlabelled %": pct(firsts_total - firsts_labelled, firsts_total),
        "scene open: reaches back %": pct(reaches_back, max(len(scenes) - 1, 1)),
    }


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
        **orientation(raw),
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
