# Knowledge Base — Known Issues Register

**Created 2026-08-18.** Produced by a systematic audit: six field-inventory agents covering all 8,989 lines of the knowledge base (coverage proven by contiguous line-range tiling, verified arithmetically), followed by four contradiction sweeps.

**~120 internal contradictions found across all six dense files.** All six dense files were eventually swept. `fitp_merge_targets.md`, `rof_merge_targets.md` and `failure_seeds.md` were not — expect a similar density there.

**Caution on concurrent edits:** one sweep agent observed `fitp_winner_templates.md` change from 902 to 1080 lines while it was reading (the schema normalisation in commit 0c1581c). It re-anchored its line numbers correctly, but roughly 178 lines of that restructure were not re-read verbatim. If any line number below does not resolve, re-locate by quoted string.

A contradiction here means: the corpus states two things that cannot both be true. Stylistic inconsistency, duplication and verbosity are excluded.


---

## RELIABILITY OF THIS REGISTER — MEASURED 2026-08-18, READ BEFORE USING IT

**This register is unvalidated agent output. A five-item sample was mechanically checked. One survived intact.**

| Sampled item | Result |
|---|---|
| `power_destroyed` one-beat conflict (S2, midpoint) | **CONFIRMED** — both sides quote verbatim and genuinely conflict |
| `altitude_collapse` beat threshold (S2, premerge) | **STALE** — already fixed 2026-08-18; register never updated |
| SEVERITY "four of six scripts $8–$10" | **MISFILED** — it is 3 of 6 strictly, 4 if $10.11 rounds down. Cosmetic, not Severity 2 |
| Template D "three scripts rostered elsewhere" | **UNRESOLVABLE as written** — line numbers drifted, needs re-derivation |
| RW6 Move-1 vs close | **MIS-CITED** — the cited line does not say what the register claims |

**Precedent that forced this check:** a headline finding produced by the same audit — *"16 scripts / 36 citations diagnose base content"* — was **withdrawn** after Abhi supplied RCPI6414's true merge text. The agents had matched beat summaries against base scene *descriptions*: resemblance, not proof. It was never a real issue.

**The three classes in here are not equally reliable, and the register presents them as if they were:**

1. **Verified against a source of truth** (S1-A, S1-B — checked against the Drive base). These held up. Trust them.
2. **Both sides quoted verbatim from one file** (S2-1). Mechanically checkable in seconds. Mostly trustworthy.
3. **Agent inference over prose** (the withdrawn merge finding; S2-4; S2-5). **This class produced the one finding known to be false.** Do not act on it without independent verification.

**Line numbers decay.** Several items above could not be resolved because the files were edited after the sweep. Anchor by quoted string, never by line number.

**Do not treat item counts here as findings.** The "~120" is a count of agent assertions, not of confirmed defects.

---

## WHY THESE EXIST

The corpus was written by many agents across many sessions, in prose, with heavy cross-referencing between entries — and no mechanical consistency check. Beat numbers drift between fields of the same entry. Scripts appear in one roster and another entry's evidence. Rules are stated absolutely and then violated by the entry's own exemplar. The 2026-08-14 file split was mechanical and normalised nothing.

**Most of these cannot be resolved from the files alone.** Deciding which beat number is correct requires the beat-table JSON. That is a research project, not an edit.

---

## THE HANDLING DECISION

Fixing 83+ items individually is impractical and risks propagating errors — during this audit the ROF router table was built by compressing a source containing contradictions, and inherited three of them.

**The recommended handling is precedence rules in the tool, not edits to every instance.** Six rules neutralise most of the register and, critically, protect against the contradictions in the two unswept files and any not yet found:

1. **Ground truth for base text.** `base_verbatim_extracts.md` is verified against the Drive source and is the ONLY permitted source for base quotes. Base text quoted anywhere else that conflicts with it is wrong.
2. **Base content is never a fix target.** Check any beat named in a fix against the base scene map. If it is base content, drop the instruction — the merge point is likely mis-set.
3. **Never cite a beat number that appears differently in two fields.** Describe the beat instead.
4. **When a signature's fields disagree on fix scope, the widest stored scope decides** *(revised 2026-08-20 — the counting test that stood here is retired; see `architecture.md` §4B THE SCOPE PROCEDURE)*.
5. **When the PS compatibility table and a pattern entry disagree, the entry wins** — entries cite named scripts and CPIs; the table cites nothing.
6. **Never cite a script as a clean exemplar if it also appears in a loser roster.**

---

## SEVERITY 1 — would produce a wrong verdict, a fabricated quote, or an impossible instruction

### S1-A — FIXED 2026-08-18. Fabricated base verbatim: "Mine" vs "Mate"
`rof_winner_templates.md` quoted Damon's ROF-E recognition as **"Mine"** and built two paragraphs on it. Both ground-truth sources say **"Mate."** Corrected in place; the ROF router table had propagated it and was corrected too.

### S1-B — FIXED 2026-08-18. Fabricated base verbatim: FITP hospital opening
`fitp_merge_targets.md` carried a "verbatim" hospital opening with sluglines and a line beginning "The next conscious memory were the constant soft beeps". Verified against the Drive source: that phrase and "After four endless days" return ZERO matches, and the base contains no sluglines at all. Warning block inserted; `base_verbatim_extracts.md` is authoritative.

### S1-C — OPEN (class 3 — inference-based, unverified against source). `damon_pov_lockout` instructs writers to rewrite base content
`rof_failures_midpoint.md` L551, L553. The entry lists beats 22–30 as Q1 gaps — "Damon searches the packhouse, the kitchen encounter at 2am, Nora in his bed, the conversation with Caden" — all of which are base scenes (ROF-F, ROF-G, ROF-H). It then instructs: *"the kitchen encounter (beat 24): when Damon cups her chin … the writer should enter her experience of that moment."* That scene is fixed base text. RCPI6608's actual merge is quoted in the same entry at L525 as the ROF-E suite encounter — roughly ten beats earlier.
**Same defect for RCPI6373** at L539 (merge placed at beat 19, seven beats past its own ROF-E quote at L495).
**Handled by rule 2.** A proper fix requires resetting both merge points and recomputing the cut prescriptions.

### S1-D — OPEN. `grief_accumulation`'s prescribed fix preserves its own root cause
`rof_failures_premerge.md` L173/L271 define the root cause as a listener whose urgent question is directed at a past mate rather than Damon. L255/L257 then prescribe protecting beat 20 as the peak and carrying its question into the merge — but beat 20 IS the James mate-scent recognition (L201). The fix perpetuates the failure it diagnoses.

### S1-E — OPEN. Template F forbids what its own exemplar does
`rof_winner_templates.md` L850 states the template runs "before any direct encounter with Talia is shown", and its Opening Wrong Move 1 (L957) calls an in-Q1 first meeting an unrecoverable break. But canonical exemplar RCPI5956 stages a grand-hall eye-lock (L1005) and rostered member RCPI3294 has Damon falling onto Talia (L927). A documented winner would be flagged as a fatal failure. **Router cell corrected 2026-08-18; the source rule at L850 and the wrong-move at L957 remain open.**

### S1-F — OPEN. Template G wrong move forbids what half the template does
`rof_winner_templates.md` L1158/L1163 declare a completed retrieval before the threshold structurally unrecoverable. RCPI2470 — one of G's two scripts — recovers the ring before the threshold (L1086).

### S1-G — OPEN. Two documented losers cited as winner PS exemplars
`ps_winner_patterns.md` L535 cites RCPI4162 ($7.00) and L742 cites RCPI3496 ($7.29) as winning exemplars. Both appear in FITP loser rosters. **Handled by rule 6.**

### S1-H — OPEN. RW6 detection signal contradicts its own exemplar
`ps_winner_patterns.md` L362 requires recognition "at or before Move 1"; L406 requires it "at or near the close"; the exemplar RCPI6370 fires it at Move 6 (L380). L406 matches the evidence. Note this propagates into `ps_q1_mapping.md` L127, which quotes the Move-1 wording.

### S1-I — OPEN. ROF base described as both first-contact and post-meeting architecture
`ps_winner_patterns.md` L220/L339/L402 describe ROF as delivering first contact; L583/L720/L790 describe ROF as presupposing the meeting already happened. Every ROF-cluster entry says the former; every FITP entry's "why not ROF" paragraph says the latter. The former is correct.

### S1-J — OPEN, WIDEST INSTANCE. Damon placed in FITP base scenes he is not in
`fitp_winner_templates.md` L178, L186, L389, L396, L707, L753, L949 describe the FITP base entry as *"Alpha Edward's public cruelty toward Talia in Damon's presence"*, with *"Damon's witness of it"* and *"Damon's eventual intervention"*. L119 of the same file states correctly: *"Damon is not present at this merge point."*

**Verified against the Drive source** (`1VJCJXWvfep3H0B7XnuTQiQNszBr6Ov5Adl863m_Z4YU`): Damon's FIRST mention in the entire FITP base is at 84% of the script, and it is a name spoken by another character, not a presence. He is absent from the wolfsbane beating and from the hospital sequence (which the base renders as Talia waking alone).

Multiple templates' `WHY THIS STATE MAKES THE BASE LAND` reasoning is therefore built on a character who is not in the scene. Every affected template's base-landing rationale must be re-derived without him.

---

## THE PATTERN THESE THREE SHARE

S1-A ("Mine" for "Mate"), S1-B (the FITP hospital text), and S1-J (Damon at the FITP entry) are the same failure: **synthesis agents wrote base content from memory instead of from the source.**

This was already known. `base_scene_map.md` L9-12 records it:

> *"'Damon sits beside Talia in the hospital' — this scene does not exist in FITP. It was fabricated by synthesis agents."*

That instance was found and corrected in 2026-08-11. **This audit found three more.** The problem is systemic, not isolated, and there is no reason to assume these three are the last.

**This is why precedence rule 1 is not optional.** No amount of correcting individual instances protects against the ones still undiscovered. The only durable defence is: the tool quotes base text from `base_verbatim_extracts.md` and nowhere else, and treats base descriptions in any other file as unreliable.


---

## SEVERITY 2 — would confuse the tool or produce inconsistent output

Recorded compactly. Each is a real conflict with both sides quoted in the source sweep transcripts.

**`rof_failures_midpoint.md`** — FIX SCOPE vs RECOVERY WINDOW disagree on whether one beat can fix `power_destroyed` (L19/L64) · `damon_pov_lockout` FIX SCOPE forbids the one-beat fix its own entry prescribes (L345/L553) · `self_cancellation` FIX SCOPE forbids changes the entry prescribes (L131/L307) · SEVERITY RANGE "four of six" contradicts its own CPI list (L16) · `structural_constraint_early` range excludes two of its own scripts (L596/L761) · "longest Q1 in the ROF loser dataset" contradicted twice in the same file (L763) · RCPI6891 dismissal-beat ordering (L255/L309) · `power_test_failure` external trigger both absent and identified as beat 11 (L986/L988) · "two variants" then three documented (L607/L791) · `self_cancellation` routing question routes its own flagship script out (L315/L243) · `damon_pov_lockout` fixes the entry point to kitchen slap while three of five scripts merge at ROF-E (L469)

**`rof_failures_premerge.md`** — altitude_collapse threshold does not fire on two of its own members (L34/L83) · RCPI6239's descent both the thing to cut and the winning pattern (L100/L112) · RCPI3543 routing rule vs evidence (L79/L121) · RCPI3621 in both variant lists (L26) · scrubbing-floors beat attributed to two scripts (L26/L51) · RCPI2130 merge-approach cites a post-merge beat (L55/L87) · CPI rank error, third instance of the inversion (L83) · grief_accumulation defines altitude_collapse incompatibly with altitude_collapse's own entry (L279/L122) · premature_warmth FIX SCOPE vs fix section (L308/L451) · beat 26 both payoff and already-correct (L423/L451) · avoidance_posture beat 13 both keep and replace (L547/L562) · redirect mechanism internal vs external (L525/L549) · antagonist_arc break beat 22 vs 17–18 (L772/L828) · cut 4–5 beats while maintaining total count (L864)

**`rof_winner_templates.md`** — D-vs-G discriminator contradicted by RCPI2470 · router put the recognition inside Q1 (corrected) · Template D claims three scripts rostered elsewhere (L482/L536) · Template A narrator intrusion claimed by both Opening and Midpoint (L45/L72) · temple prayer both Opening exit and Midpoint path (L38/L92) · Template E confirmation beat both Opening-transition and "end of Q1" (L718/L762) · Template E parallel-despair beat filed under Opening but assigned to Midpoint (L715/L743) · RCPI6088 Pre-merge beat 13 precedes Midpoint beat 14 (L907/L938) · Template D "pure servant-mode" absolute vs RCPI3676 exception (L616/L526) · Template G threshold beat both Opening path and Midpoint exit (L1074/L1086)

**PS files** — RW6 Template D both incompatible and compatible (`ps_q1_mapping.md` L28 vs `ps_winner_patterns.md` L394) · compatibility table disagrees with five more entries (RW2, RW3, RW7, FW2, FW3) · six clusters certified `ps_structurally_sound=true` have documented PS failures · FW3 rule vs its own exemplars on naming the mate · "fate had other plans" both valid and invalid final line (L384/L466) · "drop inside" is Move-1-only but two winners defer to Move 3 · the RW7/FW5 warning-suppression exception points at the wrong column and can never fire (`ps_q1_mapping.md` L17) · fabricated composite quote for RCPI6994 (L125/L348)

---

## SEVERITY 3 — cosmetic, stale, or harmless

Concept-count arithmetic in Templates D and F · RCPI6786 beat count 17 vs 18 · RCPI3621 descent 8 vs 9 · grief_accumulation Q1 length 29 vs 30 · RCPI1956 merge load five vs six · RCPI2470 ring on finger vs wrist · router G POV cell describes one of two scripts · router cross-reference points at a horizontal rule · RCPI3256/3388 three moves vs four · FW1 "base not implicated" then names a merge misalignment · four "to be added" cross-references in a file declaring the series complete · `ps_q1_mapping.md` self-citations point at wrong lines · FW4 names two different loser pairs · file-level stage claim vs power_destroyed's own arc stage

---

## NOT SWEPT

`fitp_failures_opening.md` · `fitp_failures_midpoint.md` · `fitp_merge_targets.md` · `rof_merge_targets.md` · `failure_seeds.md`

Sweeping these would likely add 40–60 more. The precedence rules above are designed so that this does not block the tool.
