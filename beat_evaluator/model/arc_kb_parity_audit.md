# Parity audit of the arc sections — what each arc has, and what "equal depth" should mean

**Run 2026-09-15, after the ROF-F split and the FITP-T5 retirement.** Every arc section in
`winner_templates.md` was segmented and its sections counted.

## 1. Nothing was lost in the split — verified

`git diff` across the split commits: **131 lines added, 19 removed.** Every one of the 19 removed
lines was replaced by a longer, corrected version of itself — checked line by line. Specifically:
- ROF-F's **eleven every-winner items are all still present**, unedited.
- The underlying-mechanism paragraph survives in full; only its final sentence was re-scoped, and the
  phrase "Premature proximity without established compulsion" still appears, inside the correction.
- All **14** of ROF-F's section headers are still present.
- Nothing was deleted from `relationships.md`; the ROF-F row was replaced by two rows.

## 2. Section counts per arc, as they stand

| Arc | lines | sections | has a tested failure list? |
|---|---|---|---|
| ROF-A | 803 | 14 | yes |
| **ROF-B** | 158 | **7** | **no — no losers aim at it** |
| ROF-C | 912 | 14 | yes |
| ROF-D | 1194 | 14 | yes |
| ROF-E | 1040 | 14 | yes |
| **ROF-F (F1 + F2, still one section)** | 1468 | 14 | **F1 yes, F2 no** |
| **ROF-G** | 263 | **7** | **no — no losers aim at it** |
| FITP-T1 | 998 | 16 | yes |
| FITP-T2 | 778 | 15 | yes |
| FITP-T3 | 439 | 13 | yes |
| FITP-T4 | 522 | 13 | yes |
| **FITP-T5** | 476 | **9** | retired as a destination |

## 3. Equal depth is the WRONG target, and here is why

The seven-section arcs are not incomplete by neglect. **ROF-B and ROF-G have seven sections because no
losing script aims at them** — there is no failure list to write, and the file says so explicitly. The
fourteen-section arcs have seven extra sections because each has losers that were tested against it.

**The ten-loser re-assignment puts ROF-F2 in the same position.** All ten ROF-F losers aim at ROF-F1.
So after the split:
- **ROF-F1** owns the full failure list — six faults confirmed across more than one story, four seen in
  one story, the not-a-fault section, and the stage-by-stage wrong moves. Fourteen sections' worth.
- **ROF-F2** has three winners, two distinct concepts and **no tested loss**. Seven sections is its
  true state.

**So forcing the two halves to equal depth would mean inventing failure material for ROF-F2 that no
loser supports.** That is precisely the defect that retired `failure_signatures.md`. The correct
outcome is unequal depth, clearly labelled — which is now done: ROF-F2 is recorded alongside ROF-B and
ROF-G in the live prompt's "arcs with no losing script aiming at them" list.

## 4. What IS still owed on parity

1. **The ROF-F section is still one section, not two.** The split is declared in the header, the
   failure list is targeted at ROF-F1, and the two mis-scoped faults are corrected in place — but the
   body has not been physically divided into an F1 section and an F2 section. Everything a reader
   needs to tell them apart is at the top of the section; the entries themselves are still shared.
   **Deciding whether to physically split 1,468 lines is a separate job**, and it should happen only
   after the per-fault winner grounding is recounted (see below).
2. **The per-fault winner tallies have not been recounted.** The losers are correctly targeted now.
   But inside each fault, "confirmed across N stories" was counted over both halves' winners AND over
   RCPI3294, which is not a member. Every such count in ROF-F's section is still a mixture count.
3. **CORRECTION — I reported one gap that does not exist.** I said FITP-T4 has no limits section.
   **It has one**, at line 8613, headed *"What is not settled"*. My audit missed it because the
   keyword list I searched with did not include that phrasing. The audit instrument was wrong, not the
   file. This is the failure mode the project's own rule warns about — run a control before reporting a
   measured finding — and the control here would have been to list every heading in the file and read
   them, which is what I did on the second pass.

4. **What the second pass actually found: the content is all there, and only the WORDING was
   inconsistent.** Five different names were in use for the same section:
   - *"What is NOT a fault — the winners do this too"* — 8 arcs · *"What looks like a fault and is
     not"* — FITP-T3 only
   - *"Limits on what is known here"* — ROF-A, ROF-C, FITP-T2 · *"What is not known"* — ROF-E, ROF-F,
     FITP-T1, FITP-T3 · *"What is not yet confirmed"* — ROF-D · *"What is not settled"* — FITP-T4
   - and two of them (ROF-E, FITP-T1) used a single `#` where every other arc used `##`, which breaks
     the document's heading hierarchy.

   **All standardised 2026-09-15** to "What is NOT a fault — the winners do this too" and "Limits on
   what is known here", at the same heading level, with a one-line note under each renamed heading
   recording its old name. **No content was added, removed or moved** — 11 of each heading now, zero
   variants remaining.

5. **FITP-T5** has a "confirmed across more than one story" section but no "seen in one story", no
   "not a fault" and no stage-by-stage wrong moves — consistent with it never having cohered as a
   shape. Left as is; it is retired as a destination.
