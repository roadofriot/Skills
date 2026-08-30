# Security Review

## Description
Review code and configurations for vulnerabilities, secrets, and policy violations.

## When to Use
- Review auth code
- Audit a Dockerfile

## When NOT to Use
- There is no code
- The code is non-production

## Workflow
1. Identify trust boundaries.
2. Check input validation and output encoding.
3. Scan for secrets and vulnerable dependencies.
4. Check authorization and authentication.
5. Produce a security report.

## Rules
- Never trust client input.
- Validate at trust boundaries.
- Scan for secrets before merge.

## Anti-Patterns
- Do not store secrets in code.
- Do not disable security checks silently.
- Do not ignore findings.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
