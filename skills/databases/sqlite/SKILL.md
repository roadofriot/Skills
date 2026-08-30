# SQLite

## Description
Use SQLite for embedded and small-scale databases.

## When to Use
- Add a SQLite database
- Use SQLite for a CLI

## When NOT to Use
- High concurrency is required
- A server DB is mandated

## Workflow
1. Choose SQLite for the right scale.
2. Design the schema.
3. Write queries.
4. Handle concurrency.
5. Back up.

## Rules
- Use SQLite for the right scale.
- Use WAL for concurrency.
- Back up regularly.

## Anti-Patterns
- Do not use SQLite for high-write concurrency.
- Do not ignore backups.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
