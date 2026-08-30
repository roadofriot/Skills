# Integration Testing

## Description
Test interactions between modules and external systems with controlled fixtures.

## When to Use
- Test API + DB integration
- Test service-to-service contract

## When NOT to Use
- There are no integration points
- The system is a single unit

## Workflow
1. Identify integration points.
2. Set up controlled fixtures or test doubles.
3. Write tests that exercise real integration paths.
4. Clean up state between tests.

## Rules
- Use real components where practical.
- Control external dependencies via fixtures.
- Clean up state.

## Anti-Patterns
- Do not mock everything (that is a unit test).
- Do not depend on shared mutable state.
- Do not leave state behind.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
