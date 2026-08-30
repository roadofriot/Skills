# Database Design

## Description
Design database schemas, indexes, and access patterns for relational and non-relational stores.

## When to Use
- Design a Postgres schema
- Model a many-to-many relationship

## When NOT to Use
- The data is ephemeral
- There is no persistence requirement

## Workflow
1. Identify entities and relationships.
2. Normalize to an appropriate level.
3. Define indexes for access patterns.
4. Plan migrations.
5. Produce a schema document.

## Rules
- Design for the access patterns, not just the data.
- Index for queries, not for completeness.
- Plan migrations from day one.

## Anti-Patterns
- Do not over-normalize.
- Do not ignore write amplification.
- Do not skip migrations.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
