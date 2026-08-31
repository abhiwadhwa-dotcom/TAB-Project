"""
Write the rebuilt identifying fields for every winner shape.

STRUCTURE, and the reason for it:

  Tier 1 - SHAPE LEVEL. Every claim holds for EVERY script under the shape. Always applied,
           whenever an arc routes here at all. This is where `WHAT BREAKS THIS SHAPE` lives,
           written from all members.
  Tier 2 - VARIANT LEVEL. Applies only when the router has identified which variant an arc is.
           Written at full depth with no confidence label, however many scripts back it, and
           the scripts are named.

Why two tiers rather than one entry per variant: the router can fail to identify a variant. If
every warning lives at variant level, an arc it cannot place receives nothing - the same hole
that made novel arcs thinner than routed ones. Tier 1 always fires.

Variants are written INSIDE their shape, not promoted to new shapes. That keeps Tier 1's
evidence intact (built on all members) while giving variant-specific detail to arcs the router
can place.
"""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "proposals")

def load():
    res = {r["code"]: r for r in json.load(open(os.path.join(HERE, "score_run0.json")))
           if r.get("answers")}
    ev = json.load(open(os.path.join(HERE, "rebuild_evidence.json")))
    vv = json.load(open(os.path.join(HERE, "variant_verdicts.json")))
    return res, ev, vv

QL = {"q1_story_content":"is there a dramatised story, or only a hook",
      "beat1_pov":"whose emotional state beat 1 tracks",
      "collision_in_q1":"do the two meet on screen",
      "dual_thread_supernatural":"two storylines intercut, joined supernaturally",
      "talia_agency_to_merge":"how Talia arrives where the beats leave her",
      "legacy_frame":"what the listener holds about her destiny",
      "damon_in_q1":"how Damon appears","origin_opening":"what the arc opens on",
      "opening_move":"what the first beat does",
      "recognition_in_q1":"does Damon's wolf react on screen",
      "supernatural_acts_on_talia":"does a supernatural mechanism act on her",
      "revelation_outcome":"what happens to what was revealed",
      "sylvie_position":"where Sylvie first speaks",
      "transformation_in_q1":"does her power visibly activate"}

def write(key, res, ev, vv):
    v = ev[key]; base, shape = v["base"], v["shape"]
    members = sorted(v["openings"])
    ver = vv.get(key, {})
    groups = ver.get("groups")
    L = []; A = L.append
    A(f"# REBUILT — {base.upper()} {shape}\n**{v['name']}**\n")
    A(f"*Proposal. Not applied. Written 2026-08-30 from all {len(members)} member scripts, read "
      f"blind from their beat tables.*\n")
    A("---\n\n## TIER 1 — the shape. Holds for every script under it, and always applies.\n")
    shared = {q: a for q, a in v["shared"].items()}
    if shared:
        A("| | every member |\n|---|---|")
        for q, a in shared.items(): A(f"| {QL.get(q,q)} | **{a}** |")
    else:
        A("**Nothing yet holds for all members.** That is a fact to report, not a gap to fill by "
          "promoting a variant's claim — promoting one is exactly how a single template's cell "
          "became a universal rule.")
    A(f"\n**Members ({len(members)}):** {', '.join(members)} — every one is cited below.\n")
    A("### WHAT BREAKS THIS SHAPE — Tier 1\n")
    A("*To be written from all members. The current corpus entry for this field rests on fewer "
      "scripts than the shape has; it moves to Tier 2 under the variant it was written from.*\n")
    if groups:
        A("## TIER 2 — variants. Apply only when the router identifies which one.\n")
        A(f"**Identified by:** `{ver['defining_question']}`"
          + (" — separates the variants on its own." if ver.get("separable_alone")
             else f" — with `{', '.join(ver['smallest_separator'] or [])}`.") + "\n")
        for g, codes in groups.items():
            A(f"### {g}\n")
            A(f"**Scripts ({len(codes)}):** {', '.join(codes)}\n")
            for c in codes:
                if c in v["openings"]:
                    A(f"- **{c}** — {v['openings'][c][0][:140]}")
            A("")
            A("**What breaks this variant — Tier 2.** *(full depth, no confidence label, "
              "whatever the script count)*\n")
    A("\n---\n\n*Rules: every claim holds for every script it is filed under, or names its scripts. "
      "Every member is cited. No confidence label on any match. Disagreement is written down, "
      "never averaged away.*")
    open(os.path.join(OUT, f"FINAL_{base}_{shape}.md"), "w").write("\n".join(L))
    return f"FINAL_{base}_{shape}.md"

if __name__ == "__main__":
    res, ev, vv = load()
    for k in ev: print(" wrote", write(k, res, ev, vv))
