# Claude Debugging

## Description
Use Claude's agentic debugging loop with bisection and subagents.

## When to Use
- Debug with Claude
- Bisect a regression

## When NOT to Use
- The bug cannot be reproduced
- The bug is already fixed

## Workflow
1. Reproduce the bug.
2. Gather traces.
3. Bisect with subagents.
4. Form a hypothesis.
5. Apply a minimal fix.
6. Add a regression test.
7. Verify.

## Rules
- Reproduce before fixing.
- Use subagents for broad searches.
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
