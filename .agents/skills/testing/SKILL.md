# Testing

## Description
Design and implement test suites with appropriate coverage and isolation.

## When to Use
- Write unit tests
- Add an integration test
- Build an e2e suite

## When NOT to Use
- There is no code to test
- The code is throwaway

## Workflow
1. Identify what to test (units, integration, e2e).
2. Choose the right test level for each behavior.
3. Write isolated, deterministic tests.
4. Run the suite and ensure green.
5. Measure coverage.

## Rules
- Test behavior, not implementation.
- Keep tests isolated and deterministic.
- Aim for meaningful coverage, not 100% by rote.

## Anti-Patterns
- Do not test implementation details.
- Do not write tests that depend on network or secrets.
- Do not skip flaky tests — fix them.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
