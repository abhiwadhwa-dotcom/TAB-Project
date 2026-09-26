---
name: reference-cracked-scripts-sheet
description: The cross-show "Cracked Scripts" Google Sheet — its DR scripts tab, and the hard fact that the Drive connector can only return 73 of its 373 rows.
metadata:
  type: reference
---

**Sheet: "Cracked Scripts"** — id `1WGKIw2Z_ft6-0T2-OLlppZ-jZasOQJCX7l5q7kVukL0`, owner
`suryansh.agarwal@pocketfm.com`, 8.39 MB, shared with Abhi. Source data for
[[project-cross-show-shapes]].

**The "DR scripts" tab** (`gid=1359789420`) is the Drama/Romance cracked list: **373 assets across
~55 shows**. Its own pivot gives per-show counts — The Duke's Masked Bride 27, The Royal Accident 27,
Heir In Hiding 33, The Alpha's Bride 14. Sibling tabs cover Werewolf and Fantasy in the same shape.

**THE CONNECTOR CANNOT DELIVER A TAB (verified 2026-09-26 — do not re-derive).**
- `read_file_content` returns the whole workbook as ~1.57 M characters and **truncates each tab by
  character budget**. The DR tab arrives as **73 of 373 rows, newest first**. Wide tabs lose the most.
- The dump carries **no tab names**. Tabs must be identified by header row and contents.
- `download_file_content` as xlsx → **"File too large for export."**
- The direct `…/export?format=csv&gid=…` URL → **HTTP 401**; it needs a sign-in the connector cannot do.
- **The fix is a manual CSV export of the single tab** (File → Download → Comma-separated values with
  that tab active), dropped into the project folder.

**What the tab carries once exported.** A `Script Link` column with real `drive.google.com/open?id=…`
URLs on many rows — some rows instead repeat the display name, being hyperlinked-text cells whose URL
was never extracted. Plus ad name, show, date created, impressions, spend, CPI, CPM, CTR*CTI,
completion/impression and the usual gate metrics.

**Two traps in this workbook.**
1. **A different tab holds the same shows' TESTED assets, not cracked ones** — its Duke's Masked Bride
   rows run $7.40 to $26.00 CPI. Do not mistake it for the cracked list.
2. **Duplicate show names in the pivot** — "Heir In Hiding" (33) vs "Heir is Hiding" (12); "The Royal
   Accident" (27) vs "The Royal Accident " (1, trailing space). Merge these before computing any
   show's median CPI, or the comparability filter is wrong.
