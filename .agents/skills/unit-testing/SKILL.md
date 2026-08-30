# Unit Testing

## Description
Write isolated unit tests with mocks and stubs for dependencies.

## When to Use
- Test a function
- Test a class method

## When NOT to Use
- The unit has no logic
- The unit is a thin wrapper

## Workflow
1. Identify the unit under test.
2. Mock or stub its dependencies.
3. Write tests for happy and error paths.
4. Run and verify.

## Rules
- One assert concept per test.
- Name tests by behavior.
- Mock at the boundary.

## Anti-Patterns
- Do not mock the unit under test.
- Do not test multiple units in one test.
- Do not rely on test order.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
