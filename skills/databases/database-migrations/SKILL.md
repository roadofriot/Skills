# Database Migrations

## Description
Manage schema changes with forward-only migrations.

## When to Use
- Add a migration
- Plan a zero-downtime migration

## When NOT to Use
- There is no schema
- The DB is ephemeral

## Workflow
1. Write forward-only migrations.
2. Test up and down.
3. Run in CI.
4. Plan rollback.
5. Zero-downtime where possible.

## Rules
- Forward-only migrations.
- Test up and down.
- Plan rollback.
- Aim for zero-downtime.

## Anti-Patterns
- Do not edit applied migrations.
- Do not skip rollback planning.
- Do not do destructive migrations without care.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
