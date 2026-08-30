# Cloudflare

## Description
Use Cloudflare Workers, D1, R2, and AI Gateway.

## When to Use
- Build a Worker
- Set up D1

## When NOT to Use
- Cloudflare is not chosen
- A different platform is mandated

## Workflow
1. Choose the right Cloudflare product.
2. Implement Workers.
3. Configure bindings.
4. Deploy.
5. Monitor.

## Rules
- Use Workers for edge logic.
- Use D1/R2 judiciously.
- Minimize cold starts.

## Anti-Patterns
- Do not hardcode secrets.
- Do not ignore limits.
- Do not bypass the edge.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
