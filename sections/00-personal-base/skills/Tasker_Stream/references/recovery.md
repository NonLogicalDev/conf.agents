# Recovering a checkout

From the skill directory, use an absolute plan root inside the relevant Git checkout.

```sh
python3 -B scripts/plan.py worktree list "$ROOT"
python3 -B scripts/plan.py worktree refresh "$ROOT"
```

Listing is read-only. Refresh requires an authorized owner and writes a generated snapshot in `_context/local/git-worktrees.md`. It covers the containing repository and its linked worktrees. Inspect other repositories separately.

Keep handwritten recovery information in private `_context/local/worktrees.md`. Include the checkout's purpose, plan, machine, repository, unusual setup, storage lifetime and how to restore it. Keep local paths out of shared plans.

Before changing a checkout, verify the actual branch, HEAD, tracking ref, merge base, sparse checkout settings, uncommitted work and Git common directory. Local tracking refs can be stale. Check the remote when current publication matters.

Checkpoint meaningful work according to project policy. Verify which refs or backups survive machine loss. Record any unprotected changes. A hash alone cannot restore missing objects.

After a loss, first locate a surviving repository or backup. Verify the required objects and restore each checkout at its known revision without disturbing unrelated work. Reapply sparse settings and verify builds and tests. Report unsaved changes as unrecovered unless evidence proves otherwise. Obtain separate permission for publication or destructive recovery.
