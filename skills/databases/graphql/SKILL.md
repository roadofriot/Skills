# GraphQL

## Description
Design and implement GraphQL APIs with schemas and resolvers.

## When to Use
- Build a GraphQL API
- Add a resolver

## When NOT to Use
- REST is mandated
- The API is internal and trivial

## Workflow
1. Design the schema.
2. Implement resolvers.
3. Add data loaders for N+1.
4. Add auth.
5. Test.

## Rules
- Design the schema first.
- Use data loaders.
- Keep resolvers thin.

## Anti-Patterns
- Do not create N+1 resolvers.
- Do not expose internal fields.
- Do not skip auth.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
