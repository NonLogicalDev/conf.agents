---
name: VCS_Checkpoint
description: Save a local checkpoint with the project's usual version control tool.
---

# Source control checkpoint

Use the scope the user specifies. Otherwise choose by who initiated the checkpoint.

- **Repository** — When the user asks for a checkpoint, save the whole working tree.
- **Task** — When you checkpoint your own progress, save only the task’s changes.

Include new files and deletions in scope. Use the project’s usual local command or wrapper and hooks. Skip empty checkpoints unless requested. If the project has no way to save a checkpoint locally, say so.

## Checkpoint message

Set `helper` to the absolute path of the [bundled message generator](scripts/vcs-checkpoint-msg). It only prints the subject. Pass `--role agent` unless the user specifies a different role.

For example, `sh "$helper" --role agent "keep cache-key fix and test"` prints `checkpoint:agent - keep cache-key fix and test`. Omit the note to use local time in `YYYY-DD-MMThh-mm-ss` order, for example `checkpoint:agent - 2031-17-02T14-05-06`.

## Save the changes

Use the command output to report the result.

- [Git](references/checkpoint_git.md)
- [Jujutsu](references/checkpoint_jj.md), including colocated workspaces
- [Sapling](references/checkpoint_sl.md)
- [Mercurial](references/checkpoint_hg.md)

## Tests

When changing this skill, follow the [test guide](tests/README.md). Run the relevant scenarios with fresh agents.
