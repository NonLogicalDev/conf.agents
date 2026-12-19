# Maintaining these plans

- Read [MEMORY.md](MEMORY.md) first. Use this directory for plans about the configuration source. Keep workstation setup and deployment logs in the workstation's own records.
- Check the local `OWNERS.md` before changing shared plan state. If the register is missing in a new clone, confirm the assignment before initializing it. Keep thread identifiers and machine paths local.
- Reuse the theme that owns the work. For a new responsibility, use `theme-NNN YYYY-MM-DD slug/` with the local creation date. Reserve zero for [plan maintenance](theme-000%202026-12-19%20meta/EXEC_STATE.md).
- Summarize each theme in `EXEC_STATE.md`. Put numbered plans such as `plan-01 Example.md` in `active/`, `backlog/`, `completed/` or `archived/` as appropriate. Keep links relative and encode spaces as `%20`.
- Follow the [repository guide](../../README.md) to check affected clients. Verify links and run the [plan helper](../../sections/00-personal-base/skills/Tasker_Stream/scripts/plan.py) with `doctor docs/plans` from the repository root.
