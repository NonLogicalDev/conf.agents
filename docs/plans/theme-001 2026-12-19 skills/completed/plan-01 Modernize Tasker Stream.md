# Modernize Tasker Stream

## Goal

Make the common workflow short enough to read at the start of a task. Keep the dated themes, numbered plans and project history useful across runtimes.

## Decisions

- Use `_context/` for shared project knowledge and ignore `_context/local/` for private session and checkout data.
- Give each theme a README for its purpose and STATE.md for current work. Add AGENTS.md only for extra theme rules.
- Load focused guides as needed. Keep [migration strategies](../../../../sections/00-personal-base/skills/Tasker_Stream/references/migration.md) separate from daily instructions.

## Verification

- All 74 Python tests passed. Eight independent readers checked setup, naming, recovery, maintenance, authority, migration and conflict handling.
- A clean export passed structural validation and refused owner access. The local checkout passed both checks.
- Codex, OpenCode and Claude previews included the guides and helper. The installed Codex skill matched the generated package.
