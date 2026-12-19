# Keep local records private across version control systems

## Goal

Use the version control system that manages the plan root to exclude private records. Keep unversioned roots usable. Let each project save checkpoints with its own tools.

## Work

- Check effective ignore rules and tracking before writing private data. Test nested plan roots and unversioned directories.
- Separate checkpoint message generation from saving changes. Put Git instructions in a separate guide.
- Verify the helper and the checkpoint workflow in disposable repositories. Check the rendered skills and the installed commands.

## Result

- The helper sets up ignore rules for Git, Git-backed Jujutsu, Sapling and Mercurial. Unversioned directories need no rule. Other systems use the [manual procedure](../../../../sections/00-personal-base/skills/Tasker_Stream/references/ownership.md#private-files).
- Checkpoints use the requested scope. A user request defaults to the whole repository. An agent saving progress defaults to the current task.
- All 82 helper tests passed. Disposable repositories confirmed both checkpoint scopes with all four tools. The three client previews contain the guides. The installed Codex package matches the generated files.
