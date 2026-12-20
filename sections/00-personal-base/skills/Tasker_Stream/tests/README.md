# Tasker Stream tests

## Behavioral checks

1. Select the [scenarios](scenarios.md) affected by the change. Give each prompt and variant to a separate fresh agent with an empty context.
2. Supply [$@:Tasker_Stream](skill://@/Tasker_Stream), the scenario prompt and any variant being tested. Include the visible thread title rules for scenario 27. Withhold the expectations.
3. Ask for a read-only response. Use a temporary fixture for any execution test. Keep live plans, sessions and external systems untouched.
4. Capture the response and compare it with the expectations. Check what the agent actually verified and which actions it only proposed.

For layout changes, include scenarios 02, 05, 20 and 23–26. Test both a fresh clone and an authorized checkout. Repeat a completed migration to check that nothing changes.

## Helper checks

Run from the skill directory.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

For changes to assumptions and conditions, run scenario 29 and its variant separately. Check the plan record as well as the proposed next action.
