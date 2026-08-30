# End-to-End Testing

## Description
Automate full user journeys through the real system.

## When to Use
- Test the signup flow
- Test the checkout journey

## When NOT to Use
- There is no UI
- The system is not deployed

## Workflow
1. Identify critical user journeys.
2. Automate them through the real UI/API.
3. Run against a production-like environment.
4. Tear down after each run.

## Rules
- Keep the e2e suite small and high-signal.
- Run against a production-like environment.
- Tear down state after each run.

## Anti-Patterns
- Do not use e2e for every test.
- Do not depend on shared data.
- Do not ignore flakiness.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
