# Git checkpoints

Use the [bundled message generator](../scripts/vcs-checkpoint-msg) for the subject.

## Repository

Rebuild the index from the working tree so the checkpoint includes the current contents of partially staged files.

```sh
git reset && git add -A && git commit -m "$(sh "$helper" --role agent)"
```

## Task

Commit the task paths. Add any new task files first. Other staged files stay staged.

```sh
git commit -m "$(sh "$helper" --role agent)" -- parser test
```
