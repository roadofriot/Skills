# Redis

## Description
Use Redis for caching, queues, and pub/sub.

## When to Use
- Add a Redis cache
- Build a queue with Redis

## When NOT to Use
- No cache is needed
- A different store is mandated

## Workflow
1. Choose the right data structure.
2. Set TTLs.
3. Use pipelines.
4. Handle eviction.
5. Monitor.

## Rules
- Choose the right data structure.
- Set TTLs.
- Use pipelines.

## Anti-Patterns
- Do not store large values.
- Do not ignore eviction policies.
- Do not use KEYS in production.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
