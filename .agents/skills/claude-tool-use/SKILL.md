# Claude Tool Use

## Description
Design tool use for Claude with clear schemas and error handling.

## When to Use
- Add tools to Claude
- Design a tool schema

## When NOT to Use
- Tool use is not supported
- The task needs no tools

## Workflow
1. Define tool schemas.
2. Register with Claude.
3. Call tools when requested.
4. Validate inputs and outputs.
5. Handle errors.

## Rules
- Make schemas explicit.
- Validate all inputs.
- Handle errors gracefully.

## Anti-Patterns
- Do not expose dangerous tools.
- Do not trust tool outputs blindly.
- Do not skip validation.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
