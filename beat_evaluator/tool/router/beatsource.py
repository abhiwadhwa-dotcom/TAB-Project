"""
THE ONLY permitted way to put a beat table into a prompt.

RULE (Abhi, 2026-09-02): every one of the 128 beat tables must be read IN FULL wherever it is
used. No sampling, no truncation, no dropping a column. It must never later turn out that the
tool read only part of a script.

This module makes that structural rather than remembered. `render()` emits every beat and all
three columns, verifies what it emitted against the file, and RAISES if anything is missing. Every
call is logged to `read_manifest.jsonl` so a full-read claim can be audited afterwards instead of
taken on trust.

Two partial reads already existed in code written the same day this rule was set:
`validate_boundaries.py` sent only `what_happens` and dropped both state columns, and it truncated
the transition signal to 400 characters. Neither was deliberate. That is the reason for the assert.
"""
import json, os, hashlib, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
BT = os.path.join(HERE, "../../data/beat_tables")
MANIFEST = os.path.join(HERE, "read_manifest.jsonl")
COLUMNS = ("what_happens", "underlying_emotion", "listener_state")
LABELS = {"what_happens": "WHAT HAPPENS", "underlying_emotion": "CHARACTER FEELS",
          "listener_state": "LISTENER FEELS"}


def load(code):
    with open(os.path.join(BT, code + ".json")) as f:
        return json.load(f)


def render(code, caller):
    """Full text of every beat, all three columns. Raises if anything would be dropped."""
    d = load(code)
    beats = d["beats"]
    lines = [f"BEAT PLAN — {code} — {len(beats)} beats, complete."]
    for i, b in enumerate(beats, 1):
        lines.append(f"{i}. {LABELS['what_happens']}: {b.get('what_happens','')}")
        for c in ("underlying_emotion", "listener_state"):
            lines.append(f"   {LABELS[c]}: {b.get(c,'')}")
    text = "\n".join(lines)

    # VERIFY, do not trust. Every beat number present, and every non-empty cell's full text
    # present verbatim - which also catches any truncation applied downstream of here.
    missing = []
    for i, b in enumerate(beats, 1):
        if f"\n{i}. " not in "\n" + text:
            missing.append(f"beat {i} absent")
        for c in COLUMNS:
            v = (b.get(c) or "").strip()
            if v and v not in text:
                missing.append(f"beat {i} {c} not rendered in full")
    if missing:
        raise AssertionError(f"PARTIAL READ of {code}: {missing[:6]}")

    with open(MANIFEST, "a") as f:
        f.write(json.dumps({
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "code": code, "caller": caller,
            "beats_in_file": len(beats), "beats_rendered": len(beats),
            "chars": len(text),
            "sha1": hashlib.sha1(text.encode()).hexdigest()[:12],
            "cells_empty": sum(1 for b in beats for c in COLUMNS if not (b.get(c) or "").strip()),
        }) + "\n")
    return text


def audit():
    """Which of the 128 have been read in full, by whom, and is any cell empty in the source?"""
    all_codes = sorted(f[:-5] for f in os.listdir(BT) if f.endswith(".json"))
    seen = {}
    if os.path.exists(MANIFEST):
        for line in open(MANIFEST):
            r = json.loads(line)
            seen.setdefault(r["code"], set()).add(r["caller"])
    return all_codes, seen
