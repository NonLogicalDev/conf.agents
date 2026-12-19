## Where information belongs

```text
<plan-root>/
├── README.md                         Project and theme index
├── AGENTS.md                         Project rules
├── _context/
│   ├── MEMORY.md                     Durable decisions and sources
│   └── local/                        Private session and checkout data
│       └── sessions.md               Verified assignments and revocations
└── theme-001 2026-12-19 shell-tools/
    ├── README.md                     Purpose and boundaries
    ├── STATE.md                      Current work and next action
    └── active/
        └── plan-01 Configure shells.md
```

- If a VCS manages the plans, [exclude `_context/local/`](references/ownership.md#private-files) before writing private files.
- Group related work by lasting responsibility. Broaden an existing theme when the evidence warrants it. Preserve its identity and history. Give each substantial goal its own plan.
- Name new groups `<type>-<number> YYYY-MM-DD <slug>/` using the local creation date. Keep existing names, types and digit widths. Continue the sequence past the highest local number. Verified ticket IDs use a separate sequence.
- Default to `theme-001` for delivery. Reserve zero for substantial project upkeep. Create a maintenance plan only when needed.
- Put numbered plans in `active/`, `backlog/`, `completed/` or `archived/`. Create folders as needed. Quote paths in shell commands and encode spaces as `%20` in Markdown destinations.
- Add a theme's own `AGENTS.md` only for rules unique to that theme. Keep optional goals, supporting notes, tools and local recovery records under `_context/`.
