"""Write one rebuild proposal per winner shape, from measured evidence. Applies nothing."""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "proposals")
Q_LABEL = {
 "q1_story_content":"is there a dramatised story, or only a hook",
 "beat1_pov":"whose emotional state beat 1 tracks",
 "collision_in_q1":"do the two meet on screen",
 "dual_thread_supernatural":"two storylines intercut, joined supernaturally",
 "talia_agency_to_merge":"how Talia arrives where the beats leave her",
 "legacy_frame":"what the listener holds about her destiny",
 "damon_in_q1":"how Damon appears",
 "origin_opening":"what the arc opens on",
 "recognition_in_q1":"does Damon's wolf react on screen",
 "supernatural_acts_on_talia":"does a supernatural mechanism act on her",
 "revelation_outcome":"what happens to what was revealed",
 "sylvie_position":"where Sylvie first speaks",
 "transformation_in_q1":"does her power visibly activate"}

def health(sh, sp):
    t = len(sh) + len(sp)
    r = len(sh) / t if t else 0
    return ("COHERENT" if r >= 0.75 else "MIXED" if r >= 0.5 else "A BIN, NOT A SHAPE"), r

def main():
    os.makedirs(OUT, exist_ok=True)
    ev = json.load(open(os.path.join(HERE, "rebuild_evidence.json")))
    rec = {b: json.load(open(os.path.join(HERE, f"recheck_{b}.json"))) for b in ("rof", "fitp")}
    index = []
    for key, v in ev.items():
        base, shape = v["base"], v["shape"]
        verdict, ratio = health(v["shared"], v["split"])
        contra = [r for r in rec[base] if r["shape"] == shape and r["disagrees"]]
        L = []
        A = L.append
        A(f"# PROPOSAL — rebuilt identifying fields for {base.upper()} {shape}")
        A(f"**{v['name']}**\n")
        A("**Nothing here is applied.** Generated 2026-08-30 from all member scripts, read blind "
          "from their beat tables.\n")
        A(f"- Scripts: **{v['n_scripts']}** · distinct concepts: **{v['n_concepts']}** · read: {v['answered']}"
          + (f" · MISSING: {v['missing']}" if v["missing"] else ""))
        A(f"- Members agree on **{len(v['shared'])} of {len(v['shared'])+len(v['split'])}** identifying "
          f"questions → **{verdict}**\n")
        A("---\n\n## 1. What every member shares — claims that can be made safely\n")
        if v["shared"]:
            A("| question | all members |\n|---|---|")
            for q, a in v["shared"].items():
                A(f"| {Q_LABEL.get(q,q)} | **{a}** |")
        else:
            A("*Nothing. No claim about this shape holds for all its scripts.*")
        A("\n## 2. Where members disagree — every claim here needs its scripts named\n")
        if v["split"]:
            for q, groups in v["split"].items():
                A(f"**{Q_LABEL.get(q,q)}**\n")
                for val, codes in sorted(groups.items(), key=lambda x: -len(x[1])):
                    A(f"- `{val}` — {len(codes)}: {', '.join(codes)}")
                A("")
        else:
            A("*None. Every member answers every identifying question the same way.*\n")
        if contra:
            A("## 3. Claims the current description makes that its own scripts contradict\n")
            A("| the description says | its scripts say | support |\n|---|---|---|")
            for c in contra:
                A(f"| {Q_LABEL.get(c['question'],c['question'])} = **{c['claim']}** | "
                  f"**{c['scripts_say']}** | {c['claim_support']}/{c['of']} |")
            A("")
        A("## 4. Each member's opening beat — so the grouping is checkable\n")
        for code, (what, feels) in sorted(v["openings"].items()):
            A(f"- **{code}** — {what[:150]}")
            A(f"  - *feels:* {feels[:120]}")
        A("\n## 5. Decision required\n")
        if ratio >= 0.75:
            A("**None.** Members are consistent. Rewrite the identifying fields to state the shared "
              "claims above, cite every member, and mark any single-script claim PROVISIONAL.")
        else:
            big = max(v["split"].items(), key=lambda x: len(x[1]))
            A(f"**Split or rename.** Members diverge on {len(v['split'])} identifying questions. The "
              f"widest is *{Q_LABEL.get(big[0],big[0])}*, which divides them "
              f"{'/'.join(str(len(c)) for _,c in sorted(big[1].items(), key=lambda x:-len(x[1])))}.\n")
            A("Two defensible options, and the choice is a story judgement, not a technical one:\n")
            A("1. **Split** into separate shapes, one per group. Sharper advice; less evidence behind each.")
            A("2. **Rename** to what all members share and carry the groups as variants beneath it. "
              "Safer ground; less specific advice.\n")
            A("**The question for a human:** do these groups ask *different things of a writer*, or are "
              "they the same story entered through different doors?")
        A("\n---\n\n*Rule followed: a sentence describing the shape must hold for every script filed "
          "under it, or name the scripts it holds for. Every member is cited. A claim resting on one "
          "script is PROVISIONAL. Disagreement is written down, never averaged away.*")
        fn = f"{base}_{shape}_rebuild.md"
        open(os.path.join(OUT, fn), "w").write("\n".join(L))
        index.append((base, shape, v["name"], v["n_scripts"], v["n_concepts"],
                      len(v["shared"]), len(v["split"]), verdict, fn))
    idx = ["# Rebuild proposals — all 12 winner shapes\n",
           "Generated 2026-08-30. **Nothing is applied.** Each file states what its shape's scripts "
           "actually share, where they disagree, and which current claims they contradict.\n",
           "| base | shape | name | scripts | concepts | agree | differ | verdict |",
           "|---|---|---|---|---|---|---|---|"]
    for b, s, n, ns, nc, sh, sp, vd, fn in sorted(index, key=lambda x: (x[5]/(x[5]+x[6]))):
        idx.append(f"| {b} | [{s}]({fn}) | {n[:44]} | {ns} | {nc} | {sh} | {sp} | **{vd}** |")
    idx.append("\nSorted worst first. A shape whose members agree on one question out of eight is not a "
               "shape the tool can match against — it is a bin.")
    open(os.path.join(OUT, "INDEX.md"), "w").write("\n".join(idx))
    print("\n".join(idx))

main()
