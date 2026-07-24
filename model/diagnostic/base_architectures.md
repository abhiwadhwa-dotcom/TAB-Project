# TAB Base Architectures — working reference

Purpose: define each TAB `base_id` (the reusable merge target a script builds on) from reading
exemplars. There are **three real bases**, using Abhi's actual names. A script's Q1 opening is tracked
separately in the `opening_device` column — the Q1 openings (CBF, Buried Alive, Magic Mirror, Damon's
Dream) are portable openings *tested across* these three bases; they are NOT bases themselves.

## History note (2026-07-09)
An earlier draft of this file used invented placeholder base labels and mis-treated Q1 openings as
bases. Corrected per Abhi to the three real base names below (`fitp`, `rof`, `extended_rof`). `base_id`
is defined by the shared TAIL / ending; Q1 openings live in the `opening_device` axis.

---

## base_id = `fitp`
The dominant shared base. Defined by its tail/ending. Shared tail markers (appear verbatim regardless
of which Q1 opening is bolted on; earliest occurrence ≈ Q1→base merge point):
- "Alpha Edward, what can I do for you" (Talia summoned; hands clasped, trying to look small)
- Marcy's eye-gouge attempt → **time freezes** → violet burst that burns Marcy
- George caught in flagrante with Marcy → George attacks Talia later
- Maya (Beta's mate) suite inspection — notices Talia's bruises / hidden eyes
- Alpha's-suite walk-in (Marcy undoing Damon's belt) → Damon "**Mine**"
- Marcy lunges → **Damon snaps her wrist** → Edward "**This is war!**"
- **Ending: "WHERE IS MY MATE?!"** — tension-injection war-freeze cliffhanger

Merge anchors for Q1-segmentation (take earliest present): `"is this what being dead is like"`,
`"alpha edward what can i do for you"`, `"marcy reaches forward and claps the back of my neck"`.

Classified exemplars: RCPI3249, RCPI4869, RCPI2122, RCPI3963.

## base_id = `rof`
A separate base with a different tail. Exemplars RCPI2488, RCPI2675. Tail markers: mother's emerald
necklace + letter, wine closet, kitchen/fridge encounter, Damon tracks scent, **Nora** in his bed,
Caden/Maya beta scene, Edward-office confrontation, Marcy strip-and-dismiss, attic rescue (wrist-lick
heal), and the **envelope-revelation** ending — "*I know why your wolf won't awaken*"
(tension-injection). Merge anchor: `"scared the soul out of her"`.

Classified exemplars: RCPI2488, RCPI2675, RCPI3256.

## base_id = `extended_rof`
Its OWN base (NOT a tweak/flag on `rof`). Exemplar RCPI4561. Shares much of the `rof` machinery (attic,
Nora, Caden/Maya, Edward office, Marcy strip, attic rescue, wrist-lick) but is defined by a **different
ending — the soft canonical hand-extend**:
> "He extended his hand toward Talia, palm up. 'Let me prove it to you.'"
followed by a calm leave-together denouement (Damon and betas depart the Red Moon pack; Edward gives
Marcy "one week"). Also characteristically features an expanded mid-section (Nora escorts Damon on a
long search for the omega). This is the ROF base's natural resting point — the losing cliffhanger per
the CLIFFHANGER TAXONOMY in CLAUDE.md; RCPI4561's A4 status is consistent with that.

Classified exemplar: RCPI4561.

---

## `opening_device` axis (Q1 openings — tracked separately, NOT bases)
The Q1 openings are portable and tested across all three bases. Abhi's Q1 names: **CBF**,
**Buried Alive**, **Magic Mirror**, **Damon's Dream**. Confirmed mappings so far:
- `buried_alive` — RCPI2122 (coffin-of-rats fear ritual → near-death vision → violet eyes), on `fitp`.
- `magic_mirror` — RCPI3963 (Moon-Goddess temple + legendary mirror), on `fitp`.
- Other `opening_device` values currently in status.csv (`violet_eyes_rejection` RCPI3249,
  `celestial_prophecy` RCPI4869, `necklace_party` RCPI2488/2675, `walkin` RCPI3256/RCPI4561) are
  PROVISIONAL descriptive labels — they need to be reconciled against the canonical Q1 names
  (CBF / Damon's Dream / etc.); mapping pending from Abhi.

## Known caveat: multi-anchor / hybrid scripts
Some scripts carry merge anchors of more than one base (e.g. RCPI6129/6194 carry both a `fitp` and a
`rof` anchor). Segment at the EARLIEST anchor. Flagged category for later investigation (see CHANGELOG
2026-07-09).
