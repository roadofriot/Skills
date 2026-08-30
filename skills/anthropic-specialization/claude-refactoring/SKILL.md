# Claude Refactoring

## Description
Use Claude for behavior-preserving refactoring with tests.

## When to Use
- Refactor with Claude
- Extract a module

## When NOT to Use
- There are no tests
- The code is not understood

## Workflow
1. Establish a green test baseline.
2. Identify the refactoring target.
3. Apply small changes.
4. Run tests after each.
5. Commit incrementally.

## Rules
- Keep tests green.
- Refactor in small steps.
- Commit frequently.

## Anti-Patterns
- Do not mix with feature work.
- Do not refactor without tests.
- Do not change behavior.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
