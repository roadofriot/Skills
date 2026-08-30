# Query Optimization

## Description
Profile and optimize slow database queries.

## When to Use
- Optimize a slow query
- Fix an N+1

## When NOT to Use
- There are no slow queries
- The DB is trivial

## Workflow
1. Identify slow queries.
2. Read EXPLAIN.
3. Add or fix indexes.
4. Rewrite the query.
5. Re-measure.

## Rules
- Measure first.
- Read EXPLAIN.
- Index for the query.

## Anti-Patterns
- Do not add indexes blindly.
- Do not rewrite without measuring.
- Do not ignore write cost.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
