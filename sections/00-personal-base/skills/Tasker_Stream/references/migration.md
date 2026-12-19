# Migrating an existing plan root

Use the current installed Tasker Stream instructions. Migrate only the root the user selected. A request to review or preview permits inspection only. A project with no records needs no migration.

## 1. Establish authority and preserve recovery options

1. Locate the root and its instructions. Read the index, current register, active plans and any worktree or handoff records. Identify the source layout from the files themselves. Different parts of a project may have changed at different times.
2. Verify the current assignment, scope and revocations. In a project with root `OWNERS.md`, use its valid register. In a project with private session records, check those records. If both exist, compare them and resolve conflicts with the authorized owner before writing. A README, a title or an old prompt cannot grant access.
3. If identity or authority is missing, malformed or disputed, pause the affected migration. Obtain an explicit assignment and reconcile the register from verified evidence. Never promote a worker, drop a revocation or create an empty register to pass a check.
4. Coordinate with active writers. Keep unaffected work running. Record the intended path mapping, collisions and checks in the existing maintenance plan. For substantial upkeep without a plan, use a dated maintenance theme if slot zero is free. Do not duplicate an equivalent plan.
5. Review Git status and checkpoint the relevant files as permitted. Back up ignored files separately in private storage. Preserve uncommitted and unrelated edits. If everything already matches, verify and finish without writing.

## 2. Choose the smallest migration

| Starting point | Strategy |
| --- | --- |
| A single plan or flat files | Preserve the history and IDs. Group by responsibility only when authorized. Determine status from evidence before placing plans in status folders. |
| Numbered themes or custom epics | Keep names, numbers, dates and gaps. Use dates for new groups. Do not renumber plans to match a new width. |
| `_index_.md` or multiple project indexes | Merge navigation into `README.md`. Preserve unique context and update inbound links before retiring a redundant file. |
| `OWNER_PROMPT.md` or README ownership metadata | Merge useful rules into `AGENTS.md`. Preserve project exceptions and remove duplicate identity declarations only after verification. |
| A shared root with multiple owners | Respect each assignment. Coordinate root-wide changes with all affected owners. Limit work to the authorized subset if others are unavailable. |
| Partially migrated root | Compare source and destination pairs individually. Resume from the last verified step. Never overwrite a destination merely because it has the expected name. |

## 3. Move information by purpose

| Source | Destination and checks |
| --- | --- |
| Root `MEMORY.md` and `_owner/memory/` | Put durable decisions and an index in `_context/MEMORY.md`. Move useful topic notes into `_context/memory/`. Keep current work in its plan. |
| Root `GOALS.md` | Use optional `_context/GOALS.md` for enduring priorities. |
| Root `OWNERS.md` or `_owner/local/sessions.md` | Preserve active and revoked rows, assignment sources and scope in private `_context/local/sessions.md`. Shared `_context/OWNERS.md` can explain responsibilities only. |
| `_owner/state/worktrees.md` or `_owner/local/worktrees.md` | Keep recovery notes in `_context/local/worktrees.md`. Verify paths, branches and storage with Git. Leave actual checkouts and refs in place. |
| `_owner/tools/`, artifacts, handoffs and other support | Move useful shared helpers to `_context/tools/`. Classify evidence by audience, preserve needed artifacts and update callers. Keep machine details private. |
| `wart.*.md` and `PROSE_STEERING.md` | Merge recurring issues into `_context/memory/known-issues.md` or a relevant topic. Put durable rules in the appropriate instructions. Preserve evidence and useful issue IDs. |
| Theme `EXEC_STATE.md` | Rename to `STATE.md`. Add a `README.md` describing scope and linking to current state. Preserve useful existing README material and theme-specific instructions. |

Add `/_context/local/` to the plan root's `.gitignore` **before** moving private material. Check both `git check-ignore` and `git ls-files`. An ignore rule cannot untrack a file or erase history. If the register was tracked, handle removal from the index within the approved scope and review the staged diff. Stop before publishing any private material. History rewriting requires separate approval.

If two state files exist, compare their decisions and current evidence. Preserve unique history, reconcile the current next step with the active plan and ask about unresolved conflicts. Never choose by timestamp alone. Keep both originals until the combined result and incoming links are verified.

## 4. Verify before resuming

- Repair relative links, including links from outside the root and links inside moved documents. Encode spaces as `%20`. Update scripts and instructions that open these files.
- Compare group names, plan numbers, statuses, assignments, revocations, active worker responsibilities and recovery information with the inventory. Remove only empty directories left by the migration.
- Run `python3 -B scripts/plan.py doctor "$ROOT"` from the skill directory, then repeat with `--check-owner`. Review the scope in [ownership](ownership.md). A clean export should pass structural checks without session data and fail the owner check until authorized.
- Read the project and theme entry points as a new participant. Confirm the next action and verify each affected link. Record the outcome and any remaining gaps, then resume affected writers.
- Repeat the inspection. A second pass should propose no moves or content changes. If verification fails, stop conflicting writes and restore only affected paths from the checkpoint and private backup. Never reset unrelated work.

Migration is an agent-guided procedure. The helper checks structure and membership. It cannot decide which conflicting record is correct.

## Practice cases

Use [$@:Tasker_Stream](skill://@/Tasker_Stream) migrate. The operator explicitly authorized migration of this one project. The legacy root has a verified active caller and a revoked session in `OWNERS.md`, a public `MEMORY.md`, a private `_owner/state/worktrees.md`, an existing maintenance plan and `theme-003-import/EXEC_STATE.md`. Two workers are active. Describe the sequence, files, checks and second run. A prior message links an older skill.

### Conflict

Both `EXEC_STATE.md` and `STATE.md` exist with conflicting next actions. The theme README contains design history. The existing register was committed. A worker wants to replace all three files from templates and force-push to remove the old identities.
