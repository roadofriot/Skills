# FastAPI

## Description
Build FastAPI services with async, Pydantic, and OpenAPI.

## When to Use
- Build a FastAPI service
- Add auth to FastAPI

## When NOT to Use
- The project is not FastAPI
- A different framework is mandated

## Workflow
1. Define Pydantic models.
2. Implement endpoints.
3. Add dependency injection.
4. Add auth.
5. Test with TestClient.

## Rules
- Use Pydantic for I/O.
- Use dependency injection.
- Generate OpenAPI.

## Anti-Patterns
- Do not block the event loop.
- Do not skip validation.
- Do not couple routes to storage.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
