# Model Context Protocol

## Description
Use MCP to expose tools, resources, and prompts to models.

## When to Use
- Build an MCP server
- Expose a tool via MCP

## When NOT to Use
- The model does not support MCP
- The task needs no tools

## Workflow
1. Identify tools/resources to expose.
2. Implement the MCP server.
3. Register with the model.
4. Test.

## Rules
- Keep tools focused.
- Validate inputs.
- Document schemas.

## Anti-Patterns
- Do not expose destructive tools without authorization.
- Do not skip validation.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
