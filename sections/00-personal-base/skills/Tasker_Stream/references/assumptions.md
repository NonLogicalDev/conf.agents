# Assumptions, conditions and rules

Keep one required section in each numbered plan. Review it before relying on inherited work, whenever an item changes, and before reporting a blocker, handing off or completing the plan. Add it to an older plan when resuming it. Leave unrelated history alone.

## Decide what actually binds the work

- **Human** means a person explicitly requested, allowed or prohibited something. Cite the instruction and preserve its scope. Permission to use an option does not require that option.
- **External** means an independent source establishes a limit or rule. Cite the applicable policy, contract, documentation or observed test and its scope. A failed attempt establishes what failed under those conditions.
- **Agent** means an agent inferred, proposed or chose something, including a precaution, default, threshold or approval step. Treat it as revisable. A worker report, a written plan, repetition, elapsed time and operator silence cannot turn it into an obligation.
- **Unknown** means the original source cannot be established. Say what evidence is missing. Verify before relying on it. Preserve applicable safety and permission boundaries while checking.

Before stopping or asking for approval, identify the exact constraint and check its authority. If an agent introduced it, change or drop it and continue within the authorized scope. Correct the plan and any guidance or implementation that enforces the mistaken restriction. If a real boundary remains, cite it, explain what it prevents and continue independent work. Ask only for an actual unresolved decision. If a person later adopts an agent proposal, record a new human decision with the scope and evidence of that adoption. Preserve the original attribution.

## Keep the current view and the history together

Use one bullet per material item in the format below. Use letters followed by digits for the ID and `chat-` plus lowercase letters or digits for the alias. Keep changes in the same bullet. Include inherited items still in force, new ones and changes. Omit routine guesses that cannot affect the work.

- Give each item a stable plan-local ID, kind (assumption, condition or rule), origin (human, external, agent or unknown), originating chat reference, current effect and evidence. Distinguish an unverified belief, a revisable choice, permission and a binding requirement.
- Keep the latest position first. On change, retain the previous value, its source and originating chat, who changed it and where, the reason, and whether the old item was confirmed, corrected, superseded or withdrawn. Link replacements by ID. Record a verification step for uncertainty that could change the outcome.
- If no items apply after review, write `None after review.` Never leave the initial reminder or silently delete history. Workers report new or changed items to the owner, who updates the plan. Link shared decisions to their authoritative record.

## Attribute the chat privately

Use a stable local alias such as `chat-1` in shared text. Run `python3 -B scripts/plan.py plan chat "$ROOT"` as the authorized owner to get the current chat alias. The helper maps it to the verified runtime URI in ignored `_context/local/attribution.tsv` after checking [privacy](ownership.md#private-files). Reuse aliases across handoffs in the same root. Keep mappings separate from owner grants. Never publish session IDs, private links or checkout paths.

For a human instruction, identify the chat where it was given. For an agent decision, identify the deciding chat. For an external condition, cite the independent source and identify the chat that discovered it. For another verified chat, the owner can append a unique alias, a tab and the verified URI to that file after checking privacy. Distinguish a worker or earlier proposer from the recorder. Use `unknown` for missing attribution and explain the gap. Never assign an inherited decision to the current chat by default. A fresh clone may lack the private mapping. Preserve existing aliases and never guess or reassign them.

## Example

```markdown
## Assumptions and conditions

- A1 | assumption | agent | chat-1 | Withdrawn. I assumed a staging server was mandatory without a source. In chat-2 the agent verified that the requested check runs locally and removed the staging prerequisite.
- C1 | condition | external | chat-2 | Binding for uploads. The provider’s upload guide caps requests at 25 MB. This supersedes the 100 MB estimate made by the agent in chat-1.
- R1 | rule | human | chat-1 | Binding. The operator prohibited publishing the export. In chat-2 the operator allowed a local preview only.
- C2 | condition | agent | chat-2 | Revisable. Use 20 MB batches for headroom under C1. Increase the batch size if useful within the provider limit.
```

Run `python3 -B scripts/plan.py plan check "$PLAN"` before handoff or completion. It checks the record format. Verify the actual sources, private attribution, continued applicability and changes yourself.
