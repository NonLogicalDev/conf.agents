# Jujutsu checkpoints

Use `jj` in a Jujutsu workspace, including one colocated with Git. Use the [bundled message generator](../scripts/vcs-checkpoint-msg) for the description.

## Repository

Commit the working copy and start a new change.

```sh
jj commit -m "$(sh "$helper" --role agent)"
```

## Task

Name the task paths. Other edits remain in the new working copy.

```sh
jj commit -m "$(sh "$helper" --role agent)" -- parser test
```
