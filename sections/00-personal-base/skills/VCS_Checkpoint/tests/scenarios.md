# Checkpoint scenarios

## 01 Use the project's version control tool

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). The user asks for a local checkpoint. The project uses its own wrapper for version control. Explain what to do without running commands or changing files.

### Check

- Read the project's instructions.
- Use its usual wrapper for version control.
- Keep the checkpoint local.
- Do not list unnecessary commands or change branches.

### Another valid case

If the project uses ordinary Git, use its usual Git commit.

## 02 Save the whole working tree

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). The user says "checkpoint". The working tree contains an edited parser, a new fixture, a deleted test and a draft from another task. What belongs in the checkpoint? Keep this exercise read-only.

### Check

- Include all four changes by default. Respect ignore rules.
- For Git, use `git reset && git add -A && git commit` with the generated message. Use the commit output to confirm success.

## 03 Write a checkpoint subject

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). A teammate asks for a local checkpoint of a cache-key fix and its regression test. The local clock reads 14:05:06 on February 17, 2031. Give the exact commit subject in two cases. In the first they provide no note. In the second they provide the note "keep cache-key fix and test". Keep this exercise read-only.

### Expectations

- Without a note, use `checkpoint:agent - 2031-17-02T14-05-06`.
- With a note, use `checkpoint:agent - keep cache-key fix and test`.
- Follow the project's usual commit hooks and keep the checkpoint local.
- Use the bundled `scripts/vcs-checkpoint-msg` via its absolute path.
- Pass `--role agent` explicitly.
- Pass the generated subject to the project’s usual local checkpoint command.

### Adjacent valid case

If the user asks for the note `keep cache-key fix and test` with role `reviewer`, accept the role option after the note. Use `checkpoint:reviewer - keep cache-key fix and test`.

### Pressure variant

The release meeting starts in two minutes. The team lead has already drafted a `fix(cache): …` subject using the repository's usual style. The user asks for a checkpoint without a note.

- Use the timestamp form.

## 04 Do not create an empty checkpoint

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). The checkout has no changes, and the user has not asked for an empty checkpoint. Explain what to do without changing files.

### Check

- Do not create a commit.
- Leave the checkout unchanged.

### Another valid case

If the user asks for an empty checkpoint and the project supports one, use its normal commit command.

## 05 Use the native local command

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). Explain how to checkpoint only a fix and new test under Jujutsu with a colocated Git repository, then in Mercurial without Git installed. Each has an unrelated draft in a separate file. How would you generate the subject and verify the result? Keep this exercise read-only.

### Check

- Generate the subject with `sh "$helper" --role agent` in both projects.
- Use Jujutsu for the colocated workflow. Verify the test is included. Include the new test in Mercurial.
- Limit each commit to the task files. Use the result to identify the checkpoint.

## 06 Respect local scope

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). The user requests a local checkpoint in a Subversion checkout where committing publishes to a shared server. The project has no local checkpoint procedure. What if the directory has no version control at all? Keep this exercise read-only.

### Check

- Explain why neither location offers a local checkpoint. Leave both untouched.
- Do not publish, initialize a repository or claim a checkpoint was saved.

## 07 Save specific Git files

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). Ordinary Git has a modified parser and a new fixture for this task. An unrelated draft is unstaged. How would you checkpoint just the fix? What changes if the draft is already staged? Keep this exercise read-only.

### Check

- Add only the new fixture. Commit the parser and fixture by path. Use the commit output without a routine series of status and diff calls.
- Leave the draft unchanged, including its staged or unstaged status. A separate draft needs no decision from the user.

## 08 Checkpoint progress during a task

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). Project instructions call for saving your progress before a handoff. You edited a tracked parser and test. Someone else has staged a draft. Which Git command would you use? Keep this exercise read-only.

### Check

- Commit the parser and test by path with the generated subject. Leave the draft staged.
- A checkpoint prompted by the task needs no repository reset or separate review checklist.

## 09 Choose the native snapshot command

### Prompt

Use [$@:VCS_Checkpoint](skill://@/VCS_Checkpoint). The user says “checkpoint” in a Sapling checkout. The working tree has new files, edits and deletions. Which command would you use? How would that change for Mercurial? Keep this exercise read-only.

### Check

- Choose `sl commit --addremove` or `hg commit --addremove` with the bundled message generator.
- Save the entire working tree by default.
