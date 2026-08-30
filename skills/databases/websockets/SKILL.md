# WebSockets

## Description
Build real-time applications with WebSockets.

## When to Use
- Build a WebSocket server
- Add real-time updates

## When NOT to Use
- Polling is sufficient
- No real-time need

## Workflow
1. Choose a server framework.
2. Implement the protocol.
3. Handle reconnection.
4. Scale with a pub/sub backend.
5. Test.

## Rules
- Handle reconnection.
- Scale with pub/sub.
- Authenticate the upgrade.

## Anti-Patterns
- Do not ignore reconnection.
- Do not broadcast indiscriminately.
- Do not skip auth.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
