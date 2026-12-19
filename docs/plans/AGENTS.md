# Working on the configuration

- Use the [theme index](README.md) to find the relevant theme and its current plan. Keep workstation deployment logs in the workstation's own records.
- Confirm the assignment and run the [plan helper](../../sections/00-personal-base/skills/Tasker_Stream/scripts/plan.py) with `doctor docs/plans --check-owner` before changing shared plans. Keep session IDs and checkout paths in ignored `_context/local/`.
- Keep a theme's purpose in its README.md and its next action in STATE.md. Link to numbered plans using relative links. Encode spaces as `%20`.
- For a skill change, run its tests and preview the affected clients using the [repository guide](../../README.md). Check that the shared tree passes `doctor docs/plans` without private records.
