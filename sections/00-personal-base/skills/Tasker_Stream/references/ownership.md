# Project responsibility and local sessions

A person or agent may own a project across several sessions. Record stable responsibilities and scope in optional `_context/OWNERS.md`. Keep runtime identities, assignment evidence and revocations only in `_context/local/sessions.md`.

## Private files

Use the VCS that manages the plan directory. If none does, no ignore file is needed. When adding version control later, exclude `_context/local/` before the first snapshot.

For a new plan root, `init` reuses effective rules or adds a scoped rule before writing the register. For existing roots, `doctor` checks the rule and whether any private files are tracked.

- Git and Git-backed Jujutsu use `/_context/local/` in the plan root's `.gitignore`. The helper uses Git to check these rules and checks Jujutsu without taking a snapshot.
- Sapling uses the same `/_context/local/` rule in the plan root’s `.gitignore`. The helper checks it with `sl`.
- Mercurial uses a path relative to the repository root in `.hgignore`. For `docs/plans/`, use `regexp:^docs/plans/_context/local(/|$)`.
- For another VCS, use its native ignore mechanism and verify that the directory is excluded and its files are untracked. Manage private records manually when the helper cannot verify that VCS.

## Check before writing

1. Confirm the actual assignment, project, theme and permissions. Read local scope restrictions as well as the table. Membership alone cannot extend a theme assignment.
2. Use the current runtime identity. Codex supplies `CODEX_THREAD_ID`. Where it is absent, pass a verified `--owner-thread` such as `opencode://sessions/ses_example`. Runtime URIs use `<runtime>://sessions/<id>` or `<runtime>://threads/<id>`. Never invent an ID or substitute another session.
3. Run `doctor "$ROOT" --check-owner`. Require an active matching row. A missing, malformed, ambiguous or revoked entry blocks owner writes. The helper checks membership, while the agent checks scope. These records coordinate work and do not authenticate callers.
4. Allow only one writer to update shared state at a time. Recheck after changes to assignments or instructions. Workers may perform their authorized work without becoming owners.

## Register a session

The helper keeps a Markdown table under `## Owners` with columns `Thread`, `Status` and `Authorization`. Use raw URIs, `active` or `revoked`, and a single line of evidence without a pipe. Keep scope notes below the table in a separate section. Record authorization only from an actual assignment.

From the skill directory, replace the example values with verified evidence.

```sh
python3 -B scripts/plan.py owner show "$ROOT"
python3 -B scripts/plan.py owner register "$ROOT" "$SESSION" --authorization "$ASSIGNMENT"
python3 -B scripts/plan.py owner revoke "$ROOT" "$SESSION" --authorization "$REASON"
```

An active authorized owner makes membership changes. Preserve previous grants and revocations. Transfer responsibility before revoking the final active owner. Keep private records out of shared logs.

## Fresh checkout

Read shared plans and run structural checks without a session. If this checkout has no local records, first confirm the assignment and coordinate with existing owners. Only then register the verified current session using `owner register "$ROOT" --bootstrap --authorization "$ASSIGNMENT"`. Check ownership afterward. If local records were lost or conflict, recover them and reconcile authority first. Never use bootstrap to replace a missing grant or bypass a revocation.
