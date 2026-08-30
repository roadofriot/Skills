# Refactoring

## Description
Improve code structure without changing behavior, with tests as a safety net.

## When to Use
- Extract a function
- Rename across files
- Remove dead code

## When NOT to Use
- There are no tests
- The code is not understood

## Workflow
1. Establish a green test baseline.
2. Identify the refactoring target.
3. Apply small, behavior-preserving changes.
4. Run tests after each change.
5. Commit incrementally.

## Rules
- Refactor in small steps.
- Keep tests green at every step.
- Commit frequently.

## Anti-Patterns
- Do not mix refactoring with feature work.
- Do not refactor without tests.
- Do not change behavior.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
