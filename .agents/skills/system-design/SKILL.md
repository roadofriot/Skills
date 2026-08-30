# System Design

## Description
Design individual systems or subsystems with clear interfaces, failure modes, and scaling characteristics.

## When to Use
- Design a rate limiter
- Design a notification system

## When NOT to Use
- The system is trivial
- The system already exists and works

## Workflow
1. Define the system's inputs, outputs, and SLAs.
2. Identify internal modules and their interfaces.
3. Design failure modes and graceful degradation.
4. Plan scaling characteristics.
5. Produce a system design doc.

## Rules
- Design for failure.
- Make interfaces explicit and versioned.
- Prefer idempotent operations.

## Anti-Patterns
- Do not assume infinite resources.
- Do not ignore failure modes.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
