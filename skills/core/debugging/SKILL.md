# Debugging

## Description
Systematically diagnose and fix bugs using trace analysis, bisection, and subagent delegation.

## When to Use
- Fix a failing test
- Diagnose a crash
- Bisect a regression

## When NOT to Use
- The bug cannot be reproduced
- The bug is already fixed

## Workflow
1. Reproduce the bug reliably.
2. Gather traces and logs.
3. Bisect to localize the cause.
4. Form a hypothesis.
5. Apply a minimal fix.
6. Add a regression test.
7. Verify the fix.

## Rules
- Reproduce before fixing.
- Prefer the minimal fix.
- Add a regression test for every bug.
- Delegate broad searches to subagents when available.

## Anti-Patterns
- Do not fix symptoms without understanding the cause.
- Do not introduce new bugs while fixing.
- Do not skip the regression test.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
