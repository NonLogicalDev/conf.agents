## Tools and checks

Run [the plan helper](scripts/plan.py) with Python 3.10 or newer. The examples below use the skill directory as the working directory and `ROOT` for an absolute plan root.

```sh
python3 -B scripts/plan.py status "$ROOT"
python3 -B scripts/plan.py doctor "$ROOT"
python3 -B scripts/plan.py doctor "$ROOT" --check-owner
```

The root doctor validates structure. The owner option also checks the session. Use [plan check](references/assumptions.md) for individual reviews. Verify the assigned scope and follow relevant links yourself. See [plans](references/plans.md) for creation and moves, and [ownership](references/ownership.md) for session changes.

When editing this skill, follow [the test guide](tests/README.md). Run the helper tests and use fresh agents for the affected behavioral scenarios.
