# Rollback

## Description
Plan and execute safe rollbacks.

## When to Use
- Plan a rollback strategy
- Execute a rollback

## When NOT to Use
- There is no deployment
- The system is immutable

## Workflow
1. Plan rollback before deploy.
2. Automate rollback.
3. Test rollback in staging.
4. Monitor after rollback.

## Rules
- Plan rollback before deploy.
- Automate.
- Test in staging.

## Anti-Patterns
- Do not deploy without rollback.
- Do not rollback blindly.
- Do not ignore post-rollback monitoring.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
