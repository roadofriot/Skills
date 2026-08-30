# Database Backup

## Description
Design and test backup strategies.

## When to Use
- Design a backup strategy
- Test a restore

## When NOT to Use
- The DB is ephemeral
- There is no data

## Workflow
1. Identify what to back up.
2. Choose a strategy (full, incremental, PITR).
3. Automate.
4. Test restores.
5. Monitor.

## Rules
- Automate backups.
- Test restores regularly.
- Monitor backup health.

## Anti-Patterns
- Do not skip restore tests.
- Do not store backups in one place.
- Do not ignore encryption.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
