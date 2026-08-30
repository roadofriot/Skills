# API Design

## Description
Design REST, GraphQL, and gRPC APIs with consistent contracts, versioning, and error handling.

## When to Use
- Design a REST API
- Design a GraphQL schema

## When NOT to Use
- The API is internal and trivial
- There is no client

## Workflow
1. Identify resources and operations.
2. Choose API style (REST / GraphQL / gRPC).
3. Define contracts and schemas.
4. Plan versioning and deprecation.
5. Design error handling.

## Rules
- Be consistent with naming and conventions.
- Version APIs from day one.
- Document every endpoint.

## Anti-Patterns
- Do not leak implementation details.
- Do not break backwards compatibility silently.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
