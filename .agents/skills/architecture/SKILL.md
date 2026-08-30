# Architecture

## Description
Design end-to-end system architecture: service boundaries, data flow, technology choices, and trade-offs.

## When to Use
- Design a multi-service backend
- Choose between monolith and microservices

## When NOT to Use
- The task is a one-off script
- The architecture is already fixed

## Workflow
1. Identify major components and their responsibilities.
2. Define service boundaries and contracts.
3. Choose data stores and communication patterns.
4. Document trade-offs and alternatives considered.
5. Produce an architecture document.

## Rules
- Prefer simple architecture over unnecessary microservices.
- Separate concerns cleanly.
- Document non-functional requirements (latency, availability, cost).
- Reuse existing infrastructure.

## Anti-Patterns
- Do not introduce a database unless persistence is required.
- Do not hardcode technology choices without justification.
- Do not ignore operational concerns.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
