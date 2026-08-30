# PostgreSQL

## Description
Design, query, and optimize PostgreSQL databases.

## When to Use
- Design a Postgres schema
- Optimize a slow query

## When NOT to Use
- No relational store is needed
- A different DB is mandated

## Workflow
1. Design the schema.
2. Write queries.
3. Add indexes for access patterns.
4. Use migrations.
5. Optimize slow queries.

## Rules
- Use migrations.
- Index for queries.
- Use EXPLAIN ANALYZE.

## Anti-Patterns
- Do not use SELECT *.
- Do not ignore N+1.
- Do not skip migrations.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
