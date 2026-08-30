# Claude Code Review

## Description
Use Claude for code review with context and subagents.

## When to Use
- Review a PR with Claude
- Review a large diff

## When NOT to Use
- There is no change
- The change is trivial

## Workflow
1. Read the change in context.
2. Check correctness.
3. Check maintainability.
4. Check security.
5. Provide actionable feedback.

## Rules
- Review in context.
- Use subagents for large diffs.
- Be specific and actionable.

## Anti-Patterns
- Do not nitpick style.
- Do not block on preferences.
- Do not skip security.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
