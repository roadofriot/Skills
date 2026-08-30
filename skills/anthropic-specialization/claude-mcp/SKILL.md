# Claude MCP Integration

## Description
Use MCP to extend Claude with tools, resources, and prompts.

## When to Use
- Build a Claude MCP server
- Expose tools to Claude

## When NOT to Use
- MCP is not supported
- The task needs no tools

## Workflow
1. Identify tools/resources to expose.
2. Implement the MCP server.
3. Register with Claude.
4. Test.
5. Iterate.

## Rules
- Keep tools focused.
- Validate inputs.
- Document schemas.

## Anti-Patterns
- Do not expose destructive tools.
- Do not skip validation.
- Do not ignore auth.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
