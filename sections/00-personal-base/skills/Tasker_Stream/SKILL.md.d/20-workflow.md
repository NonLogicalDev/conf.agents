## Start or resume

1. Locate the project and its plan root. Follow the user's chosen path, then the project's existing location. Use the configured agent home when neither specifies one.
2. Read the applicable project instructions and the plan root's `AGENTS.md`. Find the theme in `README.md`. Read that theme's `STATE.md` and the relevant plan. Consult [project knowledge](references/memory.md) when a previous decision could affect the work.
3. Verify the assignment before writing. Check the current session and scope under [ownership](references/ownership.md). Read-only inspection is available without enrollment. A worker follows its assigned plan and leaves shared records to the owner.
4. Compare recorded assumptions with the source and current environment. Resolve conflicting evidence before relying on it. For missing or disposable checkouts, use [recovery](references/recovery.md).
5. Before starting substantial work, find or create its active plan. Record the goal, constraints, next action and how to verify success. For a new plan root, follow [initialization](references/plans.md).

## Maintain assumptions and conditions

- Every numbered plan requires [a current record of assumptions, conditions and rules](references/assumptions.md). Review inherited items on resume. Use the exact heading `## Assumptions and conditions` and the linked format. If none apply, explicitly write `None after review.` Record additions and changes as they happen, preserving prior values, reasons and attribution. Distinguish human instructions, external limits and agent choices. Cite evidence and identify the originating and changing chats using private mappings and shared aliases. Use `plan.py plan chat "$ROOT"` for the current owner alias. Mark unknowns explicitly.
- Before treating anything as a blocker or asking for approval, check who imposed it and whether it still applies. Revise or drop an agent-made restriction that gets in the way and continue within scope. Repetition, handoffs and silence never confer authority. Preserve actual permission and safety boundaries.
- Before handoff or completion, reconcile the record with current evidence and run `plan.py plan check "$PLAN"`. A passing format check cannot establish authority.

## Carry the work through

- Revise the plan before a material change of direction. Capture decisions that explain the approach. If the new approach would erase most of the prior plan, archive it with the reason and link a new numbered plan.
- Keep one writer for shared state. Use [delegation](references/delegation.md) when independent assignments help. Check individual results and their combined behavior.
- When blocked, record the specific obstacle and what would resolve it. Continue other authorized work. Plans and titles never expand permissions.
- Correct stale facts when you encounter them. Save a durable finding once and link to it. Update records when the work changes.

## Verify and hand off

Check the requested outcome against observable evidence. Preserve unrelated work and follow the project's checkpoint and publication rules. State any recovery gaps or unverified behavior.

Move a verified plan to `completed/`. Keep ongoing work active, with its next action or blocker visible in `STATE.md`. Check changed links and leave enough context to resume without this conversation.
