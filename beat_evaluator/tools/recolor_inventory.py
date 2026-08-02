#!/usr/bin/env python3
"""
Recolor all rows in the Beat Eval Inventory sheet based on column D (status).

Color scheme:
  Winner (Done — *Winner*, Done — Winner Pass) → light green
  Loser  (Done — *Loser*)                      → light red
  Pending                                       → light yellow
  SKIP (Short)                                  → mid gray
  SKIP (Other IP / any other SKIP)              → light gray

Usage:
    python3 beat_evaluator/tools/recolor_inventory.py
"""

import json, subprocess, sys

WEBHOOK = (
    "https://script.google.com/macros/s/"
    "AKfycbwj0QEFDfeYBwPNHyDRsV5rr_D-9JuYQTQdS3gDJATrfCQ-r9sQGNH4bCv4dFLX5WHRXQ"
    "/exec"
)


def post(data: dict) -> dict:
    payload = json.dumps(data)
    r1 = subprocess.run(
        ["curl", "-s", "-X", "POST", WEBHOOK,
         "-H", "Content-Type: application/json",
         "-d", payload, "-D", "-"],
        capture_output=True, text=True
    )
    location = None
    for line in r1.stdout.splitlines():
        if line.lower().startswith("location:"):
            location = line.split(":", 1)[1].strip()
            break
    if not location:
        return {"success": False, "error": "no redirect", "raw": r1.stdout[:300]}
    r2 = subprocess.run(["curl", "-s", location], capture_output=True, text=True)
    try:
        return json.loads(r2.stdout)
    except Exception:
        return {"success": False, "raw": r2.stdout[:200]}


def main():
    print("Sending recolor_inventory request...")
    result = post({"action": "recolor_inventory"})
    if result.get("success"):
        print(f"Done — {result.get('rows_colored', '?')} rows recolored.")
    else:
        print(f"ERROR: {result}")
        sys.exit(1)


if __name__ == "__main__":
    main()
