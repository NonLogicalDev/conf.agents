# Working with plans

## Initialization

Use a genuinely new, empty directory. Set `ROOT` to its absolute path. Run the commands from the skill directory with a verified session. See [ownership](ownership.md) for other runtimes.

```sh
python3 -B scripts/plan.py init "$ROOT" --authorization "Assigned to maintain the shell project"
python3 -B scripts/plan.py group create "$ROOT" shell-tools "Configure shells"
python3 -B scripts/plan.py status "$ROOT"
```

Use the actual assignment in place of the example. Initialization creates a [project index](../templates/project-readme.md), [project rules](../templates/project-agents.md), [memory](../templates/memory.md), and a private register. It sets up [ignore rules](ownership.md#private-files) when the plans are under version control. It creates no theme. Group creation prints the first plan's path. The helper links the first theme in an untouched index. Add later themes to the index yourself, preserving existing entries.

## Themes

Decide which responsibility owns the change before allocating a number. Related fixes can share a theme while keeping separate outcomes. Establish a new theme only for a distinct responsibility. A theme may expand as the work reveals a broader domain. Update its purpose without changing the user's assignment.

- The [theme README](../templates/theme-readme.md) describes enduring responsibilities and boundaries. Link to the state file.
- [STATE.md](../templates/execution-state.md) gives the current result, next action and blockers. Link each active plan once. Keep details in the plan.
- For a maintenance effort, use the reserved `theme-000 YYYY-MM-DD meta/` with the same files. Create it manually when needed. Preserve occupied slots and equivalent records. Leave a standing maintenance plan active while the responsibility continues.
- Pass an explicit type before the slug for custom groups. Use `--digits` for a specified width. For issue groups, use a verified identifier such as `ext-DEMO-42 YYYY-MM-DD shell-tools/`. Keep it outside local numbering.

## Plans

Maintain [assumptions, conditions and rules](assumptions.md) in every numbered plan. Replace the initial reminder before relying on the plan.

Set `THEME` to the actual theme directory. Use [the plan template](../templates/plan.md) for manual creation. The helper scans every status folder for the highest plan number.

```sh
python3 -B scripts/plan.py next-plan "$THEME" "Verify completion"
python3 -B scripts/plan.py plan create "$THEME" "Verify completion" --status backlog
python3 -B scripts/plan.py plan chat "$ROOT"
python3 -B scripts/plan.py plan check "$PLAN"
python3 -B scripts/plan.py plan move "$PLAN" active --dry-run
python3 -B scripts/plan.py plan move "$PLAN" active
```

Set `PLAN` to the path printed by creation or a previous move. Review the preview and resulting diff. The helper adjusts relative Markdown links in the plan root. Check external references, prose, custom links and the theme summary yourself.

- `backlog/` holds accepted future work. Move a plan to `active/` before starting it. Keep blocked work active with an explicit next step.
- `completed/` holds verified outcomes. Record what was checked and any limits. Moving to completed requires a reviewed assumptions section. The root doctor checks layout separately.
- `archived/` preserves work that ended without completion. For a replacement, explain why and link both plans.
- The folder supplies status. Keep any explicit status line consistent. Use `status --all` for the full inventory.

Keep a short log only when a decision, result or handoff needs explanation. Avoid copying the same history into the theme and root.
