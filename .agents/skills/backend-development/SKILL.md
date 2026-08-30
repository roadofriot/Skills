# Backend Development

## Description
Implement backend services with Python (FastAPI/Django), Node.js (Express/NestJS), Go, or Rust.

## When to Use
- Build a FastAPI service
- Implement a NestJS module

## When NOT to Use
- There is no backend
- The backend already works

## Workflow
1. Set up the service skeleton.
2. Implement endpoints following the API design.
3. Wire data access layer.
4. Add input validation and error handling.
5. Add tests.

## Rules
- Validate all inputs.
- Handle errors explicitly.
- Keep business logic out of transport layers.

## Anti-Patterns
- Do not trust client input.
- Do not swallow exceptions silently.
- Do not couple transport to storage.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
