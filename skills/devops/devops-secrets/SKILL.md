# Secrets Management

## Description
Manage secrets across environments safely.

## When to Use
- Set up a secrets store
- Rotate credentials

## When NOT to Use
- There are no secrets
- The system is local-only

## Workflow
1. Choose a secrets store.
2. Inject secrets at runtime.
3. Rotate regularly.
4. Audit access.
5. Never commit.

## Rules
- Inject secrets at runtime.
- Rotate regularly.
- Audit access.

## Anti-Patterns
- Do not commit secrets.
- Do not log secrets.
- Do not share secrets across environments.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
