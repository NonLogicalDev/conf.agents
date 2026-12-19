# Mercurial checkpoints

Use the [bundled message generator](../scripts/vcs-checkpoint-msg) for the message. `--addremove` includes new files and records deletions.

## Repository

```sh
hg commit --addremove -m "$(sh "$helper" --role agent)"
```

## Task

Name the task paths, including any new or deleted files.

```sh
hg commit --addremove -m "$(sh "$helper" --role agent)" -- parser test
```
