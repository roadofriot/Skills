# Logging

## Description
Implement structured, centralized logging.

## When to Use
- Add structured logging
- Centralize logs

## When NOT to Use
- There is no production system
- The system is trivial

## Workflow
1. Choose a log format (JSON).
2. Centralize logs.
3. Add correlation IDs.
4. Set retention.
5. Alert on anomalies.

## Rules
- Use structured JSON logs.
- Add correlation IDs.
- Set retention.

## Anti-Patterns
- Do not log secrets.
- Do not log PII unnecessarily.
- Do not ignore retention.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
