# Dependency Management

## Description
Manage dependencies: pinning, updating, auditing, and locking.

## When to Use
- Audit npm packages
- Update Python deps

## When NOT to Use
- There are no dependencies
- The project is vendored

## Workflow
1. Audit current dependencies.
2. Pin versions.
3. Update in controlled batches.
4. Run tests after each update.
5. Remove unused dependencies.

## Rules
- Pin versions.
- Update in small batches.
- Audit for vulnerabilities.

## Anti-Patterns
- Do not use unscoped versions.
- Do not update without tests.
- Do not keep unused dependencies.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
