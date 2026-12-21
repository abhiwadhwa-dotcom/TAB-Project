# TAB Creative Science — Project Constitution

You are coding promotional scripts for "The Alpha's Bride" (TAB) to build an
evidence-based model of what drives cheap installs (raw CPI is the north star).
This file is read at the start of every session. Follow it exactly.

## THE ONE RULE THAT MATTERS MOST

**`data/status.csv` is the single source of truth. Not your memory of past
sessions. Not a summary in a markdown file. The CSV.**

Before claiming any script is "done," "complete," or "read," you MUST:
1. Open `data/status.csv`
2. Find that script's row
3. Confirm all 12 `lensN_status` columns say `done`
4. If they don't, the script is NOT complete — no matter what any other
   document claims.

Never write a sentence like "all 21 scripts have been fully read" without
first grep-ing status.csv to confirm it. If a synthesis document and
status.csv disagree, status.csv wins and the synthesis document is wrong
until proven otherwise.

## SESSION START PROTOCOL (do this every time, unprompted)

1. Read this file (CLAUDE.md) in full.
1b. **Building or updating a show.** When the person types `/build-show` or `/update-show`, or says they are building or updating the tools for a show, this is a build session: follow `.claude/commands/build-show.md` or `.claude/commands/update-show.md`, with `ONBOARDING.md`, and skip steps 2–6 below. At its close, record the session in `data/CHANGELOG.md` and the checkpoint decisions in the show's own `decisions.md`; the session-state files in `memory/` belong to the project owner's sessions and stay as they are. The standing rules below on plain language and on helpers still apply.
2. **Ask the user which tool this session is for: Beat Evaluator or Diagnostic Tool.**
   Do NOT proceed past this step until answered. The answer determines which subsequent
   steps apply:
   - **Beat Evaluator session** → skip steps 3 and 5; read `memory/MEMORY.md` (current session state) to determine the active phase, then proceed based on what that session state says to do next. Do NOT assume pair work — the phase changes over the project's lifetime.
   - **Diagnostic Tool session** → continue with all steps below.
3. Load the appropriate skill(s) for this session:
   - **Always:** `tab-script-coding` (`.claude/skills/tab-script-coding/SKILL.md`)
     — the mechanical 12-lens coding checklist. Use whenever coding, re-verifying,
     or auditing a script. CLAUDE.md wins if they ever conflict.
   - **If this session includes a synthesis pass:** also load `synthesis-pass`
     (`.claude/skills/synthesis-pass/SKILL.md`) — the 7-step mandatory protocol
     (11-A through 11-G). Load it BEFORE beginning any cross-script analysis.
     Do not run synthesis steps from memory or from tab-script-coding.
   - **If this session includes beat alignment work** (analyzing winner/loser Q1 pairs
     for the Beat Evaluator tool): use the two slash commands below — do NOT do this
     work ad-hoc. All learnings go to `beat_evaluator/model/beat_learnings.md`.
     - `/fetch-script RCPI_CODE DRIVE_LINK` — fetches a script from Google Drive,
       saves to `beat_evaluator/data/script_cache/`, auto-strips sluglines, auto-extracts PS blocks,
       runs base detection, reports Q1% and merge scene. Asks for confirmation before
       proceeding. Use this whenever a script isn't already cached.
     - `/check-merges CODE CODE CODE ...` — bulk pre-session scan. Run this ONCE at
       the start of any session with 2+ pairs planned. Shows one confirmation table
       for all scripts; one "confirmed" reply unlocks all pair analysis for the session.
     - `/beat-pair WINNER_CODE LOSER_CODE` — extracts Q1s, builds 3-column beat tables
       (What happens / Underlying emotion / Listener state), classifies pattern/failure
       mode, appends full analysis to `beat_evaluator/model/beat_learnings.md`. Auto-proceeds unless
       a merge anomaly is detected (Q1 > 40%, < 5%, base conflict, or not detected).
     - `/extract-beats` — bulk Q1 beat extraction for a list of scripts. Saves 3-column
       beat tables to `beat_evaluator/data/beat_tables/`, updates `inventory.json`, uploads
       Google Sheet. User specifies scope manually. Discusses parallelism before launching.
       Fixed 20 tool call cap per agent. Auto-verifies all 3 columns after completion.
     
     **Automated in all three commands:** slugline stripping, PS block extraction,
     base detection. These never need to be done manually.
4. **Diagnostic Tool only:** Run: count rows in `data/status.csv` where `coding_status = not_started`,
   `claimed_complete_NEEDS_VERIFICATION`, and `lens_complete_verified`.
   Report these counts to the user before doing anything else.
5. Ask the user (or check `data/CHANGELOG.md`) what the goal of this session is.
6. Never resume "where we left off" from memory — resume from what
   status.csv says is unfinished.

## SESSION END PROTOCOL (do this before closing every session, unprompted)

0. **Git hygiene check — run first, takes 10 seconds:**
   Run `git status --short`. If output has more than 5 lines:
   - Any new directories created by workflows this session (caches, detection output, intermediate batches)? → add them to `.gitignore` now.
   - Any new code files (scripts, skills, tools, workflows)? → commit them now.
   Never close a session leaving untracked code files or un-gitignored generated data directories. Precedent: `google-cloud-sdk/` (14K files) and `script_cache/` accumulated unnoticed across multiple sessions.

1. **Update `data/CHANGELOG.md`** — MANDATORY every session without exception.
   Write an entry if any of these happened:
   - A new permanent rule was established
   - A batch of scripts was coded (even if just one)
   - A finding that changes model understanding was reached
   - Any infrastructure change (new columns, new docs, new tool scope)
   Write the entry BEFORE closing. The 2026-07-15 session is the canonical example of what happens when this is skipped — the entry had to be written retroactively.
   **Commit:** `git add data/CHANGELOG.md && git commit -m "docs: CHANGELOG — [date] [brief description]"`

1b. **Update `memory/MEMORY.md` and session state file** — MANDATORY every session without exception.
   - Create a new `memory/session_state_YYYY-MM-DD.md` file summarising: what was done, current state of key files, and what the next session should do first.
   - Update `MEMORY.md` index: mark the new file as **CURRENT**, mark the previous session state as (superseded).
   - Also update any other memory files that became stale this session (feedback, project facts, references).
   This must happen even if the session was short or nothing changed — a blank session state is better than a missing one. Never end a session without updating memory.

2. **[Beat Evaluator sessions] Verify Beat Evaluator memory** — if any pairs were run this session:
   - Confirm `beat_evaluator/model/beat_learnings.md` has the new pair's learnings appended.
   - Confirm `beat_evaluator/model/architecture.md` pair count matches actual pairs completed.
   If either is missing, write it now before closing. These files are the entire knowledge base — a missed update means that pair's analysis is permanently lost.

3. **[Beat Evaluator sessions] Verify inventory sync** — if any base detection ran this session:
   - Confirm `beat_evaluator/data/inventory.json` reflects all files in `detection_results/`.
   - Confirm Google Sheet "Beat Eval Inventory" tab matches inventory.json.
   If behind, run the merge + upload before closing.

3b. **[Beat Evaluator sessions] Beat table count cross-check** — MANDATORY every Beat Evaluator session close, regardless of whether extraction ran. Run this before closing:

   ```python
   import json, os
   with open('beat_evaluator/data/inventory.json') as f:
       inv = json.load(f)
   bt_files = set(f.replace('.json','') for f in os.listdir('beat_evaluator/data/beat_tables') if f.endswith('.json'))
   done_codes = set(r['code'] for r in inv if r.get('status','').startswith('Done'))
   in_files_not_done = bt_files - done_codes
   done_no_file = done_codes - bt_files
   print(f"beat_tables/ files: {len(bt_files)}")
   print(f"Done in inventory: {len(done_codes)}")
   print(f"MISMATCH — in beat_tables but not Done: {sorted(in_files_not_done)}")
   print(f"MISMATCH — Done in inventory but no beat_table file: {sorted(done_no_file)}")
   ```

   - If `in_files_not_done` is non-empty: a beat table exists with no inventory record — investigate.
   - If `done_no_file` is non-empty: a Done script has no beat table — flag it explicitly in the session state with the reason (pair analysis prose-only, wrong base, etc.).
   - **A non-empty mismatch list must be highlighted in the CHANGELOG entry and session state — never silently accepted.**

3c. **[Beat Evaluator sessions] Closing inventory.json status check** — MANDATORY every Beat Evaluator session close. Run a final status summary to confirm the JSON is consistent:

   ```python
   import json
   from collections import Counter
   with open('beat_evaluator/data/inventory.json') as f:
       inv = json.load(f)
   statuses = Counter(r.get('status','') for r in inv)
   for s, c in statuses.most_common():
       print(f"{c:4d}  {s}")
   ```

   Report these counts in the session state so the next session opens with a known baseline.
   Flag any unexpected statuses (e.g. a script showing "Pending" that should be "Done").

4. **[Diagnostic Tool sessions] Check synthesis.md staleness** — run: `grep "lens_complete_verified" data/status.csv | wc -l` and compare to the coded count in synthesis.md §1. If more than 10 scripts behind, update §1/§9/§10 now (see SKILL.md Step 11-G staleness rule).

5. **[Diagnostic Tool sessions] Confirm all cascade updates fired** — if any `q1_family` was assigned or corrected this session, confirm all four docs were updated (status.csv, backfill_tracker.md, q1_architecture_map.md, lens_levers.md). If any is missing, do it now.

6. **[Diagnostic Tool sessions] Check for open data anomalies** — any `base_id` set to `Cinderluna`, `unknown`, or `unverified` on a `lens_complete_verified` script should be resolved or explicitly flagged in CHANGELOG before the session closes.

## THE 12 LENSES (the coding framework — apply to every script)

1. **PS Science** — hook type, promise, contract
2. **Q1 Science** — standalone architecture of the opening act
3. **Q1 × Base Compatibility** — merge integrity with the base episodes
4. **PS × Q1 × Cliffhanger Chain** — is the contract kept or broken?
5. **Question Architecture** — what's planted / answered / still open at the end
6. **POV & Narration Mechanics** — person, POV count, dread-irony vs comfort-irony
7. **Emotional Beat Sequencing** — suffering onset, first contact, micro-payoffs
8. **Character Economy** — named-character count, antagonist entry point
9. **Opening Device** — first line, and how it maps to 3-Second-Play / ThruPlay
10. **Winner vs Loser PS** — compare PS variants within the same script, body held constant
11. **Concept/Setting Family** — which "territory" this script occupies (for whitespace mapping)
12. **Time & Fatigue** — doc creation era, concept decay, benchmark aging

## THE FOUR LEVERS (current model — status: PARTIALLY VALIDATED, NOT PROVEN)

| Lever | Winning setting | Losing setting |
|---|---|---|
| A — POV anchor | Talia-suffering POV | Damon-POV dominant |
| B — Core question | Preserved past the cliffhanger | Answered early (~10%) |
| C — Irony direction | Dread | Comfort |
| D — Cliffhanger type | Tension-injection | Soft canonical hand-extend |

**IMPORTANT — honesty requirement:** This model was built from 21 A0 winners
only. It was tested against 72 A4 failures and LARGELY FAILED — median A4
scripts already look like A0 winners on these four levers. Do not present
this model as proven. Always say "the current, not-yet-fully-validated
four-lever model" when referencing it in any output, until `tools/rework_diagnostic`
shows a documented pass rate on a held-out sample.

**FRAMING CORRECTION — LOCKED IN 2026-07-10 (shapes the synthesis recount):** The
**12 lenses are PRIMARY**; the four levers are a **partial, base-conditional, lossy
subset** of the 12-lens read — a compressed heuristic, NOT the model. Per-lever
confidence is NOT uniform — weight them accordingly in any recount:
- **D (cliffhanger) — STRONGEST, but base-conditional.** The only lever with a clean
  documented explanatory loss (RCPI5125, soft-anticipation in fitp). BUT the losing
  setting `soft_handextend` is the *normal winning ending* for `extended_rof` and
  appears in WINNERS (RCPI5956, 6370, 6390) — so D only predicts a loss *within a base
  that expects tension-injection*. Never read D without conditioning on base_id.
- **A / C (POV anchor / irony) — SUGGESTIVE but CONFOUNDED.** `damon_dominant` + `comfort`
  recur in A0 WINNERS (RCPI5956, 6370, 2488, 2675, 6612); the one within-`extended_rof`
  A/C CPI signal is confounded by `opening_device` (see CHANGELOG). Treat as weak,
  not decisive.
- **B (core question) — POORLY SPECIFIED.** "Preserved past the cliffhanger" is ambiguous
  when the mate is revealed early yet a *separate* question stays open; it required
  mechanism-specific coding in RCPI6612 / RCPI6436 to code at all. Do not treat B as a
  crisp binary.
**PERMANENT RULE — LOCKED 2026-07-14 (supersedes the earlier "revisit after A4"
framing):** The 12-lens structure will **NEVER** be restructured, merged, redefined,
or reduced — not after A4, not ever. It is a **fixed rubric**, not a temporarily-fixed
one. Reason: 34+ scripts are already coded under the current 12 definitions, and every
future script MUST remain evaluable on the exact same criteria as every prior one;
merging or redefining lenses at any point would create two permanently incompatible
coding regimes with no clean way to reconcile old and new. The keep/merge/redefine/
reclassify recommendations logged in `data/CHANGELOG.md` [2026-07-10] (L3+L4, L5+L7,
L6, L8, L10, L12) and the possible 13th lens remain valid and useful — but STRICTLY as
input for how a future TOOL (Tool 4 or later) might weight, group, or reason about lens
OUTPUTS, NEVER as a change to how individual scripts are coded or to the 12-lens
structure itself. This is a fixed rule, not a deferred decision — do not reinterpret it
as one.

## CLIFFHANGER TAXONOMY (worked examples — prevents the reversed-classification bug)

**Tension-injection (GOOD — wins):**
- War-freeze: "WHERE IS MY MATE?!" + a wrist-snap + "This is war!" — frozen at peak chaos.
- Revelation-interrupted: an envelope/letter tossed down, unopened — "I know why your wolf won't awaken."
- Recognition-freeze: "It's you!"

**Soft canonical hand-extend (BAD — loses):**
- Damon extends his hand: "Let me prove it to you." Talia has not yet said yes.
  This is the ROF base's natural resting point. If a script ends here or within
  ~50 words of here with no new information added, it is a LOSING cliffhanger,
  even if the dialogue sounds tense on a surface read. Do not misclassify this
  as tension-injection just because there is unresolved emotional tension — the
  test is whether NEW information/danger is introduced past this point, not
  whether the moment feels emotionally charged.

If you are unsure which type a cliffhanger is, quote the final 2 lines of the
script verbatim in your output before classifying it. This forces verification
instead of guessing.

## VERDICT RUBRIC (for tools/rework_diagnostic)

Given a script's status.csv row (12 lenses coded + real metrics):
- **WINNER** — passed full chain (A0 archetype) and lever coding matches winning settings
- **REWORK** — retention passes, conversion fails, AND a specific lever is
  identifiably wrong (name which one + cite the evidence)
- **SCALE-WATCH** — mostly right, minor surgical fix needed, low priority
- **KILL** — structurally off (e.g., PS-Q1 contract fully broken, wrong
  contract family) — no single-lever fix will hit CPI target

Never output a verdict without citing which lens(es) drove it.

**Conversion failure vs. completion/retention failure — they are NOT the same,
and REWORK requires the FORMER (this distinction is load-bearing):** The
viewership gates split into two families:
- **Conversion gate:** `v_ctrxcti` (CTR × CTI) — did viewers who saw the ad
  click through / install. A FAIL here is a *conversion failure*.
- **Completion / retention gates:** `v_3sec`, `v_tp`, `v_25tp`, `v_occ`,
  `v_q1`, `v_comp` — did viewers keep watching. A FAIL here is a
  *completion/retention failure*, NOT a conversion failure.

REWORK's "conversion fails" clause means specifically **`v_ctrxcti` FAIL**. A
script whose `v_ctrxcti` PASSES but that leaks on a retention/completion gate
(e.g. `v_comp` FAIL) is **NOT** a REWORK — most so when raw CPI (the north
star) is strong. That profile is at most a **SCALE-WATCH**: sound at the
conversion layer, needing only a surgical fix on the retention side. Do not tag
REWORK unless `v_ctrxcti` itself fails. (Worked example: RCPI3256 — CPI $4.41,
`v_ctrxcti` PASS, `v_comp` FAIL → SCALE-WATCH, not REWORK. Note on the CPI
rank: it was initially asserted as "near-best / 2nd–3rd among A0" and then
corrected to the verified **#4 of 21 A0 scripts** by querying `data/status.csv`
directly. The correction is kept visible here on purpose — it is a live example
of the verify-before-assert standing rule: never let a remembered/estimated
figure stand in a permanent doc without confirming it against the CSV.)

**Canon-flag qualifier (mandatory, permanent):** Any script whose `flags`
field contains a `canon_violation:*` tag must carry the qualifier `(canon_flag)`
appended to its verdict in `data/status.csv` — e.g. `WINNER (canon_flag)`,
`REWORK (canon_flag)`. This qualifier is permanent and must never be stripped:
it guarantees no future reader or tool ever sees a bare `WINNER` without knowing
a canon rule (see STANDING RULES) was broken to achieve that result. A canon
violation does not by itself downgrade the verdict — a script can be a genuine
WINNER on all four levers and still carry the flag — but the verdict must always
disclose it.

**Confidence gate (MANDATORY — check BEFORE assigning any verdict):** Before you
write WINNER / REWORK / SCALE-WATCH / KILL, read the `confidence` column (and/or
Layer1 `Confidence`). If it is **Low** (spend < $150), you may NOT treat CPI,
CTRxCTI, or any outcome metric as primary evidence — the verdict is
**`INCONCLUSIVE (low_confidence)`**, full stop, no matter how clean the lens read
looks. Do not infer a WINNER/REWORK from a Low-confidence script. (This step is
mandatory because it was skipped on RCPI4830/6194/6087 — all Low — which were
wrongly coded REWORK and had to be corrected. State the confidence + install
count in the wiki header every time.)

**Archetype↔CPI inversion exclusion (formal rule):** A script whose gate-derived
archetype labels it a loser (any non-A0) is NOT counted as a natural-experiment
loss — and its verdict follows CPI, not the archetype — when BOTH hold:
1. **Confidence:** the script AND the family winners it is compared against are
   ALL Medium+ (spend ≥ $150). If any is Low, this rule does NOT apply — use
   `INCONCLUSIVE (low_confidence)` instead (you cannot claim an inversion on
   unreliable CPI).
2. **CPI test:** `script_CPI ≤ 1.10 × (lowest/best winner CPI in its q1_family)`
   — i.e. it is within 10% of the best winner, or better, on the north star (so
   it is not meaningfully worse than the winners it is nominally a "loser"
   against). Sub-label "clean inversion" if it beats the best winner outright;
   "effective tie" if merely within the 10% band. A borderline case (1.05–1.10×)
   should be flagged for human review.
When it applies: verdict per the CPI reality (usually WINNER or SCALE-WATCH, not
REWORK/KILL), add flag `archetype_vs_cpi_inversion`, and EXCLUDE from the loser
tally (a distinct exclusion reason from low-confidence). Rationale: the A0/A4
archetype is gate-derived, and the gates do not reliably track CPI (the north
star); when they disagree and CPI is reliable, CPI wins. Worked example: RCPI3194
(A4-labeled, CPI $4.63 — best in its Broken Necklace family, beating both A0
winners) → SCALE-WATCH, excluded. Corollary: never trust `v_ctrxcti` as
conversion evidence for a script OUTSIDE the all-gates-pass regime (see the gate
analysis in `data/CHANGELOG.md`).

## RULE CHANGE PROTOCOL (follow this every time a standing rule is added, changed, or deleted)

When any rule changes, scope the grep to the **active tool only** — never touch the other tool's files. Run BEFORE editing and again AFTER.

**Memory files live OUTSIDE the project root — always include both paths.**

### Beat Evaluator session — grep scope

```bash
grep -rn "<rule keyword>" \
  /Users/abhiwadhwa/Documents/TAB-Project/CLAUDE.md \
  /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/beat-pair/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/check-merges/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/fetch-script/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/detect-inventory/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/extract-beats/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/commands/ \
  /Users/abhiwadhwa/Documents/TAB-Project/data/CHANGELOG.md \
  /Users/abhiwadhwa/.claude/projects/-Users-abhiwadhwa-Documents-TAB-Project/memory/ \
  --include="*.md" --include="*.js" --include="*.py" \
  | grep -v "beat_tables\|detection_results\|detection_batches\|script_cache\|\.git\|\.pyc"
```

### Diagnostic Tool session — grep scope

```bash
grep -rn "<rule keyword>" \
  /Users/abhiwadhwa/Documents/TAB-Project/CLAUDE.md \
  /Users/abhiwadhwa/Documents/TAB-Project/diagnostic/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/tab-script-coding/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/synthesis-pass/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/skills/q1-family-lookup/ \
  /Users/abhiwadhwa/Documents/TAB-Project/.claude/commands/ \
  /Users/abhiwadhwa/Documents/TAB-Project/data/ \
  /Users/abhiwadhwa/.claude/projects/-Users-abhiwadhwa-Documents-TAB-Project/memory/ \
  --include="*.md" --include="*.js" --include="*.py" \
  | grep -v "diagnostic/wiki\|\.git\|\.pyc"
```

### Rule affects BOTH tools (e.g. a change to CLAUDE.md's standing rules)?
Use the Beat Evaluator scope + add `diagnostic/model/` to the path list.

**Commit all changed files together** in one commit: `docs: rule change — [rule name]`

---

## STANDING RULES (carried over from prior sessions — do not violate)

- **HOW TO EXPLAIN ANYTHING TO ABHI (permanent, 2026-08-30). Every reply is written in plain story-domain language — this is the default, not a fallback for when he says he is confused.** Abhi has deep domain authority over the story science and no software background, so a reply he cannot read removes the project's best reviewer from the decision. Twice he has corrected a diagnosis I had wrong. The required shape:
  1. **Name the thing in story terms before any number.** "The tool works out what kind of story this is, then checks whether it is working at three moments — the opening, the middle, and the handover into the base." Never "R1 routing and the Sub-step 2A gates."
  2. **One idea per section, under a plain heading** a writer would actually say — *Where things are · What's broken · What I built · What's left* — never section numbers.
  3. **No measurement tables inside an explanation.** Tables are only for a decision he is choosing between. If a number is the point, put one number in a sentence.
  4. **Do not stack findings.** Lead with the one that changes what happens next; hold the rest until asked.
  5. **Never use internal vocabulary undefined** — `Sub-step 2A`, `R1`, "ground truth", "scoring set", "distinct concept", "router". Say what it does, not what it is called.
  6. **Match the answer's length to the question's length**, then stop.
  7. **When the plan changes, say what changed and what it now means** — never re-derive the whole plan each message.
  8. **One question at the end, or none.** Never a plan and a menu in the same message.
  Grounds: on 2026-08-30 five consecutive replies — each individually accurate — were collectively unreadable, and a one-line question was answered with a full page. Abhi: *"I am not able to understand a single thing that you are telling me."* Full rule and its history: `memory/feedback_explain_in_plain_language.md`.

- **THE FORMAT SECTION CARRIES NO PROHIBITIONS (permanent, 2026-09-10).** A tool prompt's output-format section describes the SHAPE of the output — the sections, their order, the fields in each, and what goes in each field. It says nothing about what to avoid. Anything that should not appear in the output is absent because **no field asks for it**, never because an instruction forbids it. Grounds: measured on 2026-09-10 — the 13 August prompt carries 81 "not / never / don't" instructions; the split-architecture prompt three weeks later carries 299. Each session added prohibitions; none removed any. The damage mechanism is that the tool spends attention proving it is not doing forbidden things, and the **LAST section of the output degrades first** — which is why the corpus evidence and the fixes went vague while the beat table stayed sharp. Two corollaries, both load-bearing: (1) **A problem discussed in conversation does not become a prompt instruction.** It becomes a missing slot. Abhi's words: *"don't pass our chat language there — last time whatever we talked about you kept on adding don't do this don't do that even when it was just part of our chat."* (2) **Where a prohibition is genuinely needed, write it as a description of what to produce.** "Never diagnose listener state alone" becomes "diagnose character state and listener state separately, and name which channel fails" — same content, no prohibition. Worked example: four things were removed from the Beat Evaluator output (the tool narrating its own file reads, the base being asked three times, a caveat explaining the corpus filing system, prohibitions restated from conversation) and none is named anywhere in the file; the whole prompt went from 81 prohibitions to 76 while gaining an entire new section. This rule governs format sections specifically — evaluation instructions still state criteria, and the separate standing rule that **the prompt specifies routes, never story content** continues to apply to them.

- **ONE MACHINE AT A TIME (permanent, 2026-09-21).** The project folder is inside iCloud Drive — `~/Documents` on this account **is** the iCloud Documents folder, so Abhi's two machines open the same files, not copies. iCloud does not merge: when both machines touch a file, one version wins and the other is replaced with no warning and no conflict marker. This is what silently replaced the live `system_prompt_v2.md` with an 18 September copy and caused the project to run the old prompt for two runs (`data/CHANGELOG.md` [2026-09-19]). The git history sits inside the synced folder too, so two machines writing at once can damage the repository itself rather than just a file — git offers no protection here, because there is no remote and both machines share one `.git`.
  **Operating rule: the project is open on one machine at a time. Close it on the other and let the Finder sync indicator finish before opening it.** As of 2026-09-21 the **other machine is primary**; the earlier "this machine only, no sync" position is replaced by this rule.
  **Session notes:** the memory directory under `~/.claude/projects/` does **not** sync. The project's own `memory/` folder does, and is the copy that travels — write session state to both, and treat the project copy as the one the next machine will read.
  **Conversation transcripts:** these live in `~/.claude/projects/` and do not sync either. They travel by hand — copy the `.jsonl` files into a folder inside `~/Documents`, which iCloud carries, then into `~/.claude/projects/-Users-abhiwadhwa-Documents-TAB-Project/` on the other machine. **Do it with Claude closed:** the copy overwrites, and a live session's transcript is being appended to while it runs. The transport folder is gitignored so 200 MB of history can never reach a commit.
  **The proper fix, still open:** a private git remote with the project moved out of iCloud, so each machine keeps its own copy and changes merge instead of overwrite. Not done, and not to be done unilaterally — moving the folder out of iCloud removes it from the other machine.

- **WORKFLOW AGENT DESIGN RULE (permanent, 2026-07-26): Before running any Workflow with agents (for Drive fetches, detection, beat extraction, or any multi-agent task), ALWAYS discuss the agent parallelism approach with the user first — batch size, concurrency, and structure must be agreed before the workflow is launched. Never decide and run unilaterally.**

- **AGENT TOOL-CALL LIMIT RULE (permanent, 2026-07-26): Every workflow agent prompt MUST include an explicit instruction capping the number of tool calls. If the agent cannot find the answer within the cap, it must return success=false with a clear error — not keep trying. Validated caps (from 200 Phase 1 beat extraction agents — median 6, max 16): use **20** for beat extraction tasks, **10** for detection-only tasks. Without this, one hard case can block the entire workflow indefinitely. Example instruction to add to every agent prompt: "If you have not found the answer within 10 tool calls, stop and return success=false with error='merge_point_not_found_within_tool_limit — needs manual review'."**

- **AGENT SYNTHESIS ACCURACY RULES (permanent, 2026-08-01): Three mandatory requirements for any agent writing synthesis documents (Phase 2 or later). Precedent: 5B-2 ROF Towel entry named "Anna's jeweled hand" instead of "Marcy's" — the agent was focused on the towel errand (Anna's act) and incorrectly attributed the kitchen slap (Marcy's act) in a cross-entry reference.**
  - **Rule 1 — Character-action grounding:** Any agent prompt that will produce output containing a named character performing a physical or consequential action MUST include the verbatim source text for that scene in its context. The agent must not reconstruct character-action pairings from memory or summary. Applies to: all Phase 2 synthesis agents, beat-pair analysis agents, any agent writing template or signature content.
  - **Rule 2 — Cross-entry reference anchoring:** When an agent writes an entry that must reference a DIFFERENT scene or entry in passing (e.g., "the other ROF entry has X"), that reference must be explicitly sourced from text provided in the prompt — not inferred. Cross-entry references are the highest-risk category because the agent is not focused on verifying them. Prompt fix: explicitly include the verbatim text for any scene the agent will reference, even if that scene is not the primary topic.
  - **Rule 3 — Character-action final audit:** Before any synthesis agent marks its output complete, it must explicitly verify every named character + action pairing in its output against the source text it was given. Prompt fix: add a final instruction: "Before finishing, re-read your output and for every sentence of the form '[Character] did/said/felt [X]', confirm that claim against the source text provided. Flag any pairing you cannot directly verify."

- **WORKFLOW RETROSPECTIVE RULE (permanent, 2026-07-31, gate added 2026-08-02): When any workflow phase reaches successful completion AND is marked locked/done in `architecture.md`, a retrospective `.md` file MUST be created in `beat_evaluator/workflows/` before the session closes. Naming: `[workstream_id]_[short_name]_retrospective.md`. The retrospective is SHOW-AGNOSTIC — no character names, no script codes, no show-specific template names — written at the methodology level so it applies to any show using the same data pipeline. Content is clean: document ONLY (1) the final working approach, (2) confirmed failure modes that were encountered and fixed, (3) reusable agent prompt patterns, (4) data format and how to read it, (5) translation to the next workstream. Do NOT document abandoned approaches, interim iterations, or failed experiments. The retrospective's purpose is replication: a future session working on a different show should be able to read it and replicate the workstream without reinventing the approach. Template: `beat_evaluator/workflows/RETROSPECTIVE_TEMPLATE.md`. Note: the 5B-1 retrospective (`5b1_winner_templates_retrospective.md`) was written before this rule existed — it contains show-specific content and serves as a historical record but is not the generalised standard. All retrospectives written after 2026-07-31 must follow the template. **PIPELINE-ONLY GATE (mandatory — check BEFORE writing any retrospective):** Ask: does this workstream's output file get read directly by a Phase 2 synthesis workflow or by the tool itself? If NO — if the output informed decisions or was exploratory but is not a direct data input to any downstream workflow — do NOT write a retrospective. Exploratory steps, research passes, and intermediate analyses that do not produce a file consumed by the tool pipeline are excluded. Precedent: pair analysis (beat_learnings.md) was excluded because no Phase 2 synthesis agent reads beat_learnings.md — all Phase 2 agents read beat table JSON files directly.**

- **PHASE HANDOFF CORRECTION RULE (permanent, 2026-08-04): Before starting any new phase, audit the prior phase's output documents for stale text, script count mismatches, ToC placeholders that should now be filled, and structural gaps. Apply all corrections as part of the phase transition — do not defer. This includes: replacing ToC placeholder sections with actual cluster/entry names and script lists; correcting rationale text where counts or references no longer match the final assigned scripts; adding named skeleton headers so the document structure is visible before writing begins. Corrections to prior phase output are the FIRST task of the next phase, not optional cleanup. Precedent: 5B-3 Phase 2 produced 26 clusters that were not reflected in failure_signatures.md ToC, and three "why cluster" rationale texts in phase2_cluster_map.json contained stale script counts from intermediate sub-clustering passes — both corrected as the Phase 3 handoff step.**

- **TOOL SEPARATION RULE (permanent, 2026-07-25): Beat Evaluator work (`/fetch-script`, `/check-merges`, `/beat-pair`) must NEVER read from `diagnostic/` or `data/status.csv`. Those files belong to the Diagnostic Tool. The only permitted sources for Beat Evaluator tasks are `beat_evaluator/` and the shared `TAB Final Script Data` CSV in `beat_evaluator/data/`. Pairing logic, concept matching, and base assignment must be derived from fetched scripts and `detect_bases` — not from 12-lens coding fields (q1_family, base_id, lens outputs) in status.csv or any diagnostic model file. Reason: importing diagnostic metadata into beat evaluator work contaminates a tool that is explicitly pre-metric and pre-lens — it was built to reason from beats alone.**

- **PS DATA SOURCE RULE (permanent, 2026-07-24): Column AN in the CSV ("PS Number") identifies which PS variant won. ALWAYS read the PS text from the script document at that PS number. NEVER use column AO ("Winning PS Primary Text") — it has been confirmed wrong on multiple scripts (RCPI2246, RCPI5954, RCPI3191) and must be ignored entirely.** For beat analysis, beat pair analysis, or any work referencing winning PS text: look up column AN first, then find that numbered PS in the script document. If AN=Base, no PS was used — the ad ran directly from the base script.
- **PS FULL-READ RULE (permanent, 2026-07-24): Always read the COMPLETE PS text before forming any analysis or learning. Never base a conclusion on a partial read.** A PS may open with one frame (e.g. Damon's compulsion) and close with another (e.g. Talia's destiny) — the full arc determines the correct classification. (Real precedent: RCPI3793 PS 1 — reading only the closing stanza produced wrong classification; the opening establishes Damon's compulsion frame.)
- Verbatim PS quotes always, no ellipses, no paraphrase-as-quote.
- Spend-confidence weighting: Medium ($150–500) = primary evidence;
  Low (<$150) = validation only, never primary evidence.
- CPI (raw) = north star metric. All other metrics serve CPI diagnosis.
- **DISTINCT-Q1-CONCEPT COUNTING (permanent, 2026-07-14): every project-level
  "learning" is counted by distinct Q1 CONCEPT, never by raw script count.** Any
  claim stated as "confirmed," "generalizes," "recurs," or any lever/merge-contract
  signal MUST be expressed as **"confirmed across N distinct Q1 concepts."** A
  near-twin / literal-copy pair (high tail- or full-body-Jaccard) counts as **ONE
  concept**, not two — do not inflate evidence by counting copies. **N=1 is
  PROVISIONAL regardless of how many scripts back it** (one concept = one data point).
  This binds synthesis, merge_contracts, CHANGELOG tallies, and any tool reasoning
  **that GENERALISES** — any claim that something wins, recurs, or will work.
  **AMENDED 2026-08-30 (Abhi's direction): it does NOT bind a STATEMENT OF WHAT A
  SUBMITTED ARC IS.** Telling a writer *"your arc is built the way RCPI3294 is built,
  and here is what that script does at each stage"* is a factual match, not a
  generalisation, and it is delivered at **exactly the same depth as a match backed by
  five scripts, with no confidence label attached**. The matched script is named — that
  naming IS the disclosure, and it is more useful than the word PROVISIONAL because the
  writer can go and read it. What remains forbidden from one concept is the *outcome*
  claim: "arcs built this way win." Describe at full depth; never promise performance.
- Unbiased read FIRST, cross-reference against the playbook/prior findings SECOND.
- Canon flags — flag but do not silently fix: Talia must never feel warmth
  toward Damon before meeting him in the base; Caden and Maya must never
  learn Talia is Damon's mate in any Q1 or merge; bond secrecy must hold.
- **SHORT ASSETS EXCLUDED (permanent, 2026-07-15):** Scripts with `base_id =
  none_q1_short` (Length = Short / NCPI) are excluded from all tool analysis,
  synthesis passes, and lever evidence. They are NOT coded under the 12-lens
  framework. Record their q1_family for historical completeness but do NOT count
  them in any architectural verdict or lever claim.
- **Q1 FAMILY CASCADE RULE (permanent, 2026-07-15):** Whenever a `q1_family` is
  assigned or corrected for any script (in status.csv), the following docs MUST
  be updated in the SAME session — no exceptions, no deferred updates:
  1. `data/status.csv` — the assignment itself
  2. `diagnostic/model/backfill_tracker.md` — move script off standalone table (if applicable);
     update family row counts; flag synthesis checkpoint if family reaches 3+ coded
  3. `diagnostic/model/q1_architecture_map.md` — update or add the family's row(s) with
     correct A0/A4 counts and verdict (viable / insufficient_data / base_mismatch /
     terminal_candidate)
  4. `diagnostic/model/lens_levers.md` — update evidence base if a new A0 winner is added to
     a family (it may change lever confidence)
  Commit all four files together: `data: q1_family — [SCRIPT_CODE(s)] assigned`.
  The lookup method: search the raw CSV and the TAB Way Fwd / TAB New Base Way Fwd
  sheets by script code (row number) when q1_family is blank. If not findable,
  ask the user before leaving the field blank.

## AFTER EVERY SCRIPT YOU CODE

**SEQUENCING (mandatory, do not reorder) — read-first, then metric-check, per lens.**
For each script: first read the full body and form ALL 12 lens findings from the
TEXT ALONE — do NOT look up or reference any metric numbers while forming a lens
finding. ONLY AFTER a lens finding is fully written, pull that lens's
pre-registered target metric(s), state the actual figure, and say whether it sits
ABOVE or BELOW the documented benchmark. Then explicitly state whether the
number's direction MATCHES what the lens finding would predict. If it does NOT
match, SAY SO PLAINLY — never adjust or soften the lens finding to fit the number.
This order exists specifically to prevent metric-driven bias in the qualitative
read, consistent with the standing rule "unbiased read FIRST, cross-reference
SECOND." (Real precedent: RCPI3256 — CPI+CTRxCTI-only reasoning produced the wrong
verdict, REWORK instead of SCALE-WATCH, until the fuller picture was checked.)

Where the figures live: the raw metric figures + their benchmarks are in
`diagnostic/data/TAB_Layer1_Verdicts.csv` (columns: `3Sec, ThruPlay, Carry_3s_TP, 25/TP,
CTRxCTI, OCC, Comp025_Imp, Comp_Imp, CPI, Q1_benchmark, Comp_benchmark`, etc.),
keyed by `Script Code`. `data/status.csv` carries only the pass/fail summaries
(`v_3sec, v_tp, v_25tp, v_ctrxcti, v_occ, v_q1, v_comp`) + `cpi/spend/installs` —
use those for pass/fail and Layer1 for the actual number. CAUTION: PASS ≠ "above
benchmark." The two completion gates are 10%-tolerance ratios (`v_q1`, `v_comp` —
see Lens 3); the five fixed-threshold gates are `v_3sec` 3Sec≥~0.40, `v_tp`
ThruPlay≥~0.20, `v_25tp` 25/TP≥~0.20, `v_carry` Carry_3s_TP≥~0.40, `v_occ`
OCC≥~0.68; `v_ctrxcti` = CTRxCTI≥0.00517 but ONLY clean in the all-gates-pass
regime (Short scripts: unreliable — V_Q1=NA means they never satisfy the regime).
Full reverse-engineered gate rules + exception resolution: `data/CHANGELOG.md`.

**Lens → metric mapping (PRE-REGISTERED — do not swap a lens's metric after seeing results):**
- Lens 1 (PS Science) → **ThruPlay%**
- Lens 2 (Q1 architecture) → **25/TP**
- Lens 3 (Q1×Base compat) → **CTRxCTI**. Only meaningfully interpretable once BOTH
  completion gates clear: **`v_q1`** (early completion: `Comp025_pct / Q1_benchmark ≥ 0.90`)
  then **`v_comp`** (full completion: `Comp_Imp / Comp_benchmark ≥ 0.90`). Both are
  **10%-tolerance gates: a PASS does NOT mean "met or exceeded benchmark." It means
  "within the tolerance band," and a PASS can sit AT OR BELOW the raw benchmark figure
  itself — anywhere down to 90% of it** (e.g. RCPI6087 `v_comp`=PASS at Comp_Imp = 90.3%
  of its benchmark). So never read a completion PASS as "above benchmark"; cite the actual
  `metric / benchmark` ratio, especially near the 0.90 boundary. Record CTRxCTI regardless.
  (Empirically, CTRxCTI's own gate is a clean cut — `CTRxCTI ≥ 0.00517` — ONLY within the
  all-other-gates-pass regime (100% clean, n=90; lowest PASS=0.00517, highest FAIL=0.00499).
  Outside that regime, v_ctrxcti is unreliable. Short scripts structurally cannot be in the
  regime because V_Q1=NA. This is exactly why the completion precondition matters. Full gate
  rules + exception resolution: `data/CHANGELOG.md` [2026-07-09] and [2026-07-23].)
- Lens 4 (PS×Q1×Cliffhanger) → **CTRxCTI**
- Lens 5 (Question architecture) → **Comp_Imp AND CTRxCTI** (track both separately)
- Lens 6 (POV & narration) → **CTRxCTI AND Carry_3s_TP** (track both separately)
- Lens 7 (Emotional beats) → **Comp_Imp**
- Lens 8 (Character economy) → **Comp_Imp AND OCC** (track both separately)
- Lens 9 (Opening device) → **3Sec**
- Lens 10 (Winner vs Loser PS) → no metric; internal-validity check on Lens 1 only
- Lens 11 (Concept/Setting family) → **CPI**, benchmarked against the QUARTILE CPI
  within that script's `opening_device`/`q1_family` cohort (era-adjusted, NOT a fixed dollar figure)
- Lens 12 (Time & Fatigue) → no metric; applies as an adjustment factor to ALL the
  above, not a standalone test

Apply this inline in each `diagnostic/wiki/<SCRIPT_CODE>.md` (lens finding → metric figure →
match/mismatch verdict). Do NOT build a separate `lens_metric_tracking.md` yet —
that gets assembled once enough scripts are coded to warrant it.

1. **Write the full lens-by-lens findings to `diagnostic/wiki/<SCRIPT_CODE>.md`** — all
   12 lenses, each with its actual finding and supporting verbatim quotes, NOT
   a summary. This file is the durable evidence record for the script.
   status.csv holds the *compressed codes*; the wiki file holds the *reasoning
   and evidence* behind them. If it's not in the wiki file, it wasn't coded.
2. Update that script's row in `data/status.csv`:
   - all 12 `lensN_status` columns → `done`
   - the four lever columns (`pov_anchor`, `core_question_preserved`,
     `irony_direction`, `cliffhanger_type`)
   - the `flags` column (see rule 3) — MANDATORY whenever applicable
   - `coder` + `date_coded`
   - `coding_status` — **auto-transition (see the rule immediately below)**

   **AUTO-TRANSITION `coding_status` (automatic, no separate approval):** In the
   same write in which all 12 `lensN_status` columns become `done`, set that
   row's `coding_status` to `lens_complete_verified` — from either `not_started`
   or `claimed_complete_NEEDS_VERIFICATION`. This happens every time, as part of
   the coding write itself; you do NOT pause to ask. The one non-negotiable
   condition: the transition must never be silent — the per-script report
   (rule 6) MUST state it explicitly, e.g.
   `coding_status: claimed_complete_NEEDS_VERIFICATION → lens_complete_verified`.
   (If any of the 12 lenses is not `done`, do NOT transition — the row stays in
   its current state.)
3. **Populate `flags` — never silently drop a finding.** The four lever
   columns only capture what Lenses 3/4/5/6/9 surface. Anything significant
   that Lens 1 (PS Science), 2 (Q1 architecture), 7 (Emotional Beats),
   8 (Character Economy), 10 (Winner-vs-Loser PS), 11 (Concept Family), or
   12 (Time & Fatigue) surfaces, and that does NOT map cleanly onto one of the
   four lever columns, goes into `flags` as short, semicolon-separated tags —
   e.g. `canon_violation:mate_reveal_to_betas; character_count_high:12; ps_family:divine_lineage`.
   Leave `flags` blank ONLY when a script genuinely surfaces nothing beyond the
   four levers. The full prose behind each tag lives in the wiki file.
4. Do ONE git commit for that script:
   `git add data/status.csv diagnostic/wiki/<SCRIPT_CODE>.md && git commit -m "code: <SCRIPT_CODE> — 12 lenses complete"`
5. Do NOT batch multiple scripts into one commit — one script, one commit,
   so the history is auditable script-by-script.
6. Give the user a short report: lens findings + which lever settings this
   script demonstrates + which `flags` were raised + the explicit
   `coding_status` transition that occurred (per rule 2's auto-transition —
   e.g. `coding_status: claimed_complete_NEEDS_VERIFICATION → lens_complete_verified`)
   + whether it agrees or disagrees with the current four-lever model.

**Why `flags` and the wiki file matter (read this — it is a rule, not a note):**
The four levers are a *current, unproven theory* — a lossy compression of the
richer 12-lens data down to four axes we *think* drive CPI. They are NOT a
replacement for the 12 lenses, and coding a script is NOT "fill in four
levers." If a real signal lives in a lens the four levers ignore (e.g. the
possible Caden/Maya canon violation found on RCPI3249, which fits no lever
column), the only place it survives is `flags` + the wiki file. A finding
dropped because "there is no column for it" is a finding that can never be
promoted into the 5th lever. Therefore: **nothing surfaced by any of the 12
lenses is ever discarded silently — it is either a lever, a `flags` tag, or
prose in the wiki file (and significant findings are all three).**

## MODEL DOCS (updated 2026-07-25 — two separate tools, two separate folders)

**CRITICAL: Two distinct tools exist. They are in separate folders. Do NOT mix them.**

### Beat Evaluator — ACTIVE BUILD (`beat_evaluator/model/`)

Pre-script writer-facing tool. Beat-based. No metrics. No 12-lens framework.

| File | What it contains |
|---|---|
| `beat_evaluator/model/architecture.md` | **Full spec — READ THIS FIRST.** Contains LOCKED DECISIONS section at the top. Evaluation logic, 3 modes (incl. Mode 3 writing approach), output format, build sequence. |
| `beat_evaluator/model/beat_learnings.md` | **Beat pattern knowledge base.** Learnings A–Z from winner/loser pair analysis. This is what the Beat Evaluator reasons from. |

**Skills for Beat Evaluator sessions:** `/fetch-script`, `/check-merges`, `/beat-pair`, `/extract-beats`

### Diagnostic Tool — ON HOLD (`diagnostic/model/`)

Post-test. 12-lens. Requires performance metrics. Produces WINNER/REWORK/KILL.

| File | What it contains |
|---|---|
| `diagnostic/model/architecture.md` | **Diagnostic tool spec (on hold).** 3-phase workflow, 12-lens agents, verdict rubric. |
| `diagnostic/model/lens_rules.md` | Definitive 10-lens operationalization. Sub-lenses L1-A through L11-C. |
| `diagnostic/model/lens_levers.md` | Lever tracking. Evidence base and confidence per lever. |
| `diagnostic/model/q1_architecture_map.md` | Q1 family × base compatibility. |
| `diagnostic/model/ps_gallery.md` | All 249+ PS texts grouped by family. |
| `diagnostic/model/backfill_tracker.md` | Per-family backfill status. |
| `diagnostic/model/merge_contracts.md` | Base-specific merge preconditions. |
| `diagnostic/model/synthesis.md` | Cross-script synthesis findings. |
| `diagnostic/model/base_architectures.md` | Confirmed base architectures. |

**Skills for Diagnostic Tool sessions:** `tab-script-coding`, `synthesis-pass`, `q1-family-lookup`

### Shared project files (not tool-specific)

- `CLAUDE.md` — project constitution (this file)
- `data/CHANGELOG.md` — project-level session log
- `data/status.csv` — single source of truth for script coding status
- `diagnostic/wiki/` — per-script 12-lens coding evidence records
- `diagnostic/data/` — diagnostic tool source data (CSVs, q1_family_mapping.json)
- `beat_evaluator/data/` — beat evaluator data (script_cache/, TAB Final Script Data CSV)

**Tool scope (2026-07-15 LOCKED):**
- **L8 (Character Economy) and L12 (Time & Fatigue) are REMOVED from the diagnostic tool.**
  They remain as status.csv columns (for historical record) and as wiki prose observations,
  but they generate no diagnostic flags and no resolutions in any tool output.
- **Canon violations are EXCLUDED from tool scope entirely** — not flagged, not resolved.
- **Short assets (Length = Short / NCPI) are EXCLUDED** — they are a separate learning.
- **Production quality is a constant** — not a variable the tool evaluates.

**Wiki format for future scripts (from 2026-07-15):**
All new wiki files must use sub-lens codes (L1-A, L1-B, L2-A, etc.) per the template
in `SKILL.md Step 1.5`. Existing wiki files are not retroactively reformatted.

## DOC UPDATE RULES (permanent — read before ending any session)

Every project doc has a specific trigger for when it must be updated. "I'll do it later"
is not acceptable — stale docs are the root cause of the most expensive errors this
project has made. This section specifies the trigger, the commit format, and who is
responsible (always: the session that creates the triggering event).

### When each doc must be updated

| Doc | Update trigger | Commit format |
|---|---|---|
| `data/status.csv` | After EVERY script coded — all columns in one write | `code: <SCRIPT_CODE> — 12 lenses complete` |
| `diagnostic/wiki/<SCRIPT_CODE>.md` | After EVERY script coded — same commit as status.csv | (rides the script commit) |
| `data/CHANGELOG.md` | After EVERY session that produces: (a) a new permanent rule, (b) a batch of scripts coded, (c) a finding that changes model understanding, or (d) any infrastructure change to files/columns/tools. Write the entry BEFORE the session ends, not in a future session. | `docs: CHANGELOG — [date] [brief description]` |
| `diagnostic/model/backfill_tracker.md` | (1) When any script's q1_family is assigned → update family row counts. (2) After each synthesis pass → mark family done. (3) When standalone scripts are resolved. | `docs: backfill_tracker — [family] [event]` |
| `diagnostic/model/q1_architecture_map.md` | (1) When q1_family is assigned for any script → update A0/A4 counts for that family+base. (2) After each synthesis pass → update verdict + discriminator notes. | `docs: q1_architecture_map — [family] [event]` |
| `diagnostic/model/lens_levers.md` | After each family synthesis pass → update confidence tier and evidence base for any lever the synthesis confirmed/contradicted. Do NOT update on single-script evidence. | `docs: lens_levers.md — [family] synthesis update` |
| `diagnostic/model/merge_contracts.md` | When a script's coding confirms, contradicts, or reveals a new precondition for a base (fitp / rof / extended_rof). See SKILL.md Step 12 — this check is mandatory after every script on these bases. | `docs: merge_contracts — [base] [change]` |
| `diagnostic/model/ps_gallery.md` | After each synthesis pass — regenerate via the extraction script (commit 74caadb). Do NOT manually edit. | `docs: ps_gallery — refresh after [family] synthesis` |
| `diagnostic/model/synthesis.md` | After a MAJOR synthesis pass that materially changes the model's headline findings (lever confidence, loser taxonomy count, corpus snapshot). Not after every single script. | `docs: synthesis — recount after [families] synthesis` |
| `CLAUDE.md` | When a new PERMANENT rule is established (standing rules, canon flags, confidence gate, etc.). Happens at most a few times per major session. | `docs: CLAUDE.md — [rule name] permanent rule` |
| `.claude/skills/tab-script-coding/SKILL.md` | When a new mandatory step is added to the coding protocol (e.g., new column to fill at coding time, new gate check). Keep in sync with CLAUDE.md. | `docs: SKILL.md — [step] update` |
| `.claude/skills/synthesis-pass/SKILL.md` | When the synthesis pass protocol changes (new mandatory step, new section to update, new staleness rule). Keep in sync with the synthesis section of CLAUDE.md. | `docs: synthesis-pass SKILL.md — [change]` |
| `diagnostic/model/lens_rules.md` | When a new problem-specific resolution is added during coding (e.g., an ambiguous lens case is resolved and the resolution should apply to future scripts). NOT updated just because a script was coded — only when the resolution is novel enough to generalize. | `docs: lens_rules.md — [lens] resolution added` |
| `diagnostic/model/base_architectures.md` | When a new base is confirmed (a candidate new base flagged in Step 0.5 is verified via tail-signature analysis and Abhi confirms it). Also update when a multi-anchor / hybrid-base pattern is resolved. | `docs: base_architectures — [base_id] confirmed` |
| `diagnostic/model/architecture.md` | When tool scope changes (e.g., a lens is added/removed from the diagnostic tool, a new phase is added to the workflow). | `docs: diagnostic/architecture — [change description]` |
| `beat_evaluator/model/architecture.md` | (1) Per pair: pair count auto-updated by beat-pair skill. (2) Per pair: Section 5A updated if a new failure instance or winning template is found (mandatory Step 10 in skill). (3) When a locked decision changes or a new phase is added to the build sequence. | `analysis: beat-pair N — ...` (rides pair commit) or `docs: beat_evaluator/architecture — [change]` |
| `beat_evaluator/model/beat_learnings.md` | After every beat pair. Never modify learnings retroactively without re-reading the source pair. | (rides the beat-pair commit) |

### The no-defer rule

**If you create a triggering event, you update the doc in the same session — always.**
The two most-violated docs historically are CHANGELOG and merge_contracts.md. Both now
have explicit SKILL.md steps (Step 12 for merge_contracts; this section for CHANGELOG).

**CHANGELOG specifically:** write the entry at the END of the session, not in the next one.
A session that codes 37 scripts, creates 4 new docs, and enacts 3 permanent rules without
a CHANGELOG entry leaves the next session flying blind. The 2026-07-15 session is the
canonical example of what not to do — the entry was written retroactively.

### synthesis.md staleness check

At the start of any session where a synthesis pass is planned, READ synthesis.md and
check the corpus snapshot ("N coded"). If the snapshot is more than 10 scripts behind
the current lens_complete_verified count in status.csv, the synthesis.md is stale and
must be refreshed at the end of the synthesis session. **Current status (2026-07-17):
synthesis.md reflects 34 coded scripts; actual count is 72. It is stale and must be
rewritten after synthesis passes complete.**

## WHAT NOT TO DO

- Do not mark a script "done" based on reading the Full_Batch1 synthesis
  document alone — that document is a summary, not evidence. Go to the
  actual script body in `diagnostic/data/TAB_Phase2_259_Scripts__Scripts.csv`.
- Do not average/summarize across scripts you have not individually coded
  in status.csv.
- Do not build or modify anything in `/tools` (the generative or diagnostic
  tools) until told the validation gate has passed. Check
  `data/CHANGELOG.md` for the current gate status first.
