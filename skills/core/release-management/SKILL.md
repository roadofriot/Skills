# Release Management

## Description
Plan, version, and ship releases with rollback safety.

## When to Use
- Cut a patch release
- Plan a major release

## When NOT to Use
- There is nothing to release
- The release process is automated

## Workflow
1. Define the release scope.
2. Bump versions semantically.
3. Run full regression.
4. Cut the release.
5. Monitor post-release.

## Rules
- Use semantic versioning.
- Run full regression before release.
- Have a rollback plan.

## Anti-Patterns
- Do not release without regression.
- Do not skip the changelog.
- Do not release untested code.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
