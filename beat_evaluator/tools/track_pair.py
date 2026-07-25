#!/usr/bin/env python3
"""
Post a beat pair result to the Google Sheet tracker.
Called automatically at the end of every /beat-pair analysis.

Usage:
    python3 beat_evaluator/tools/track_pair.py \
        --pair 11 \
        --winner RCPI4787 \
        --loser RCPI3978 \
        --base fitp \
        --pattern "Pattern name" \
        --failure_mode "Failure mode" \
        --notes "Optional notes"
"""
import subprocess, sys, json, argparse

WEBHOOK = (
    "https://script.google.com/macros/s/"
    "AKfycbyOjbLGIwM5_X6_18j1_P8n6wfLY3HD64NJDBba24lf8Mwo7sPhzdcfqgdApE9gTgt2pw"
    "/exec"
)

def post_pair(data: dict) -> dict:
    payload = json.dumps(data)
    # Step 1: POST to exec URL, capture redirect Location
    r1 = subprocess.run(
        ["curl", "-s", "-X", "POST", WEBHOOK,
         "-H", "Content-Type: application/json",
         "-d", payload,
         "-D", "-"],
        capture_output=True, text=True
    )
    location = None
    for line in r1.stdout.splitlines():
        if line.lower().startswith("location:"):
            location = line.split(":", 1)[1].strip()
            break
    if not location:
        return {"success": False, "error": "no redirect location"}
    # Step 2: GET the echo URL to retrieve response
    r2 = subprocess.run(
        ["curl", "-s", location],
        capture_output=True, text=True
    )
    try:
        return json.loads(r2.stdout)
    except Exception:
        return {"success": False, "raw": r2.stdout[:200]}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--pair", required=True)
    p.add_argument("--winner", required=True)
    p.add_argument("--loser", required=True)
    p.add_argument("--base", required=True)
    p.add_argument("--pattern", required=True)
    p.add_argument("--failure_mode", required=True)
    p.add_argument("--notes", default="")
    args = p.parse_args()

    result = post_pair({
        "pair": args.pair,
        "winner": args.winner,
        "loser": args.loser,
        "base": args.base,
        "pattern": args.pattern,
        "failure_mode": args.failure_mode,
        "notes": args.notes,
    })
    if result.get("success"):
        print(f"✓ Pair {args.pair} logged to Beat Pair Tracker sheet")
    else:
        print(f"✗ Sheet write failed: {result}")
        sys.exit(1)
