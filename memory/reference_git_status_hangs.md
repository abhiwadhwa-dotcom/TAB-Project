---
name: reference-git-status-hangs
description: git status hangs on the TAB-Project repo. Use hash-object and check-ignore instead.
metadata:
  node_type: memory
  type: reference
---

`git status` hangs on `/Users/abhiwadhwa/Documents/TAB-Project` (first seen 2026-08-21). One run
completed after several minutes; the next exceeded five. It is **not** disk pressure — it
persisted after space was freed.

**Ruled out:** all 474 tracked files `stat` in 0.0 s · repo is 12 MB with a 212 KB `.git` · index
reads in 0.0008 s · `git log`, `git hash-object`, `git rev-parse`, `git ls-files`,
`git check-ignore` are all instant · no fsmonitor, no submodules · `google-cloud-sdk/` already
gitignored. `GIT_TRACE` stops immediately after `read cache .git/index` with no further output —
so it is outside git, most likely macOS-side file-access interference (Spotlight or security
software scanning the folder).

**Do not use `git status` in this repo.** Use instead:

- **Is a file saved?** `git hash-object <f>` vs `git rev-parse HEAD:<f>` — equal means committed.
- **What is untracked?** enumerate with `os.walk`, then pipe through
  `git --no-optional-locks check-ignore --stdin`. This is glob-aware; a hand-written
  prefix-matching walk misreported 30 "untracked code files" that `.gitignore` already covered.
- Add `--no-optional-locks` to read-only git commands.

**Committing does NOT always work — corrected 2026-08-21 (session 18).** The earlier note here said
it did. A commit was interrupted mid-ref-update and left the repo with **`refs/heads/main` missing
entirely**, only `refs/heads/main.lock` in its place, so every later `git commit` failed with
*"cannot lock ref 'HEAD'"* and `git rev-parse HEAD` returned *"unknown revision"*. The repo sat in
that state across two sessions before anyone noticed, because `git status` — the command that would
have shown it — is the one that hangs.

**Recovery, in this order. Never skip the first two.**

1. `ps -eo pid,etime,command | grep "[g]it "` — confirm **no git process is running**. Only then is
   a lock stale.
2. `cat .git/refs/heads/main.lock` → a SHA. `git cat-file -t <sha>` must say `commit`, and
   `tail -4 .git/logs/HEAD` should show the reflog entry moving to it. **Verify before restoring** —
   the lock is only trustworthy if the object exists and the reflog corroborates it.
3. `mv .git/refs/heads/main.lock .git/refs/heads/main` — this *completes* the interrupted commit
   rather than discarding it. Then `rm -f .git/HEAD.lock`.
4. `git rev-parse HEAD` and `git log --oneline -1` to confirm.

An `index.lock` write error is a different, milder failure and *was* caused by the disk filling —
`rm -f .git/index.lock` and retry.

**After every commit in this repo, verify the save** with `git hash-object` vs
`git rev-parse HEAD:<f>` rather than assuming it landed.

**Update 2026-09-26:** `git status --short` ran **instantly** (clean tree) on the new primary
machine. One fast run does not disprove an intermittent fault, so the fallbacks above stand — but
try `git status` first here, with a short leash, rather than assuming it will hang. Note that
`timeout` is **not installed** on this machine, so it cannot be used to cap the attempt.
