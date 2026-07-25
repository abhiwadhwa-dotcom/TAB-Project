# Merge Detection Overrides

Manual merge point assignments for scripts where auto-detection failed.
Loaded by check-merges and fetch-script before running probe detection (Tier 0).

Format: `| CODE | base_id | merge_text |`
`merge_text` = the first distinctive line of the base body at the merge point (verbatim, lowercase-matched).

| CODE | base_id | merge_text |
|------|---------|------------|
| RCPI3978 | fitp | the iris of her left eye was violet |
