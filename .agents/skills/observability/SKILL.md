# Observability

## Description
Implement logging, metrics, and tracing for production systems.

## When to Use
- Add structured logging
- Set up tracing

## When NOT to Use
- There is no production system
- The system is trivial

## Workflow
1. Identify key metrics and SLIs.
2. Add structured logging.
3. Add distributed tracing.
4. Set up dashboards and alerts.
5. Document runbooks.

## Rules
- Log structured events.
- Trace critical paths.
- Alert on symptoms, not causes.

## Anti-Patterns
- Do not log secrets.
- Do not alert on noise.
- Do not skip tracing.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
