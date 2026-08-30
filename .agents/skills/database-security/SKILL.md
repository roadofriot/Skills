# Database Security

## Description
Secure databases: least privilege, encryption, RLS, secrets.

## When to Use
- Audit DB security
- Add RLS policies

## When NOT to Use
- The DB is local-only
- There is no sensitive data

## Workflow
1. Audit privileges.
2. Encrypt at rest and in transit.
3. Apply RLS where supported.
4. Rotate credentials.
5. Audit access.

## Rules
- Least privilege.
- Encrypt at rest and in transit.
- Use RLS where supported.

## Anti-Patterns
- Do not use admin credentials in apps.
- Do not store secrets in code.
- Do not skip access audits.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
