# Codex Debugging

## Description
Use Codex for systematic debugging and bisection.

## When to Use
- Debug with Codex
- Bisect a regression

## When NOT to Use
- The bug cannot be reproduced
- The bug is already fixed

## Workflow
1. Reproduce the bug.
2. Gather traces.
3. Bisect.
4. Form a hypothesis.
5. Apply a minimal fix.
6. Add a regression test.
7. Verify.

## Rules
- Reproduce before fixing.
- Bisect to localize.
- Add a regression test.

## Anti-Patterns
- Do not fix symptoms.
- Do not introduce new bugs.
- Do not skip the regression test.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
