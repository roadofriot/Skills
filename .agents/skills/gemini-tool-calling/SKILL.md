# Gemini Tool Calling

## Description
Use Gemini's function calling for agents.

## When to Use
- Add tools to Gemini
- Build a Gemini agent

## When NOT to Use
- Tool calling is not supported
- The task needs no tools

## Workflow
1. Define function schemas.
2. Register with Gemini.
3. Call functions when requested.
4. Validate inputs and outputs.
5. Handle errors.

## Rules
- Make schemas explicit.
- Validate inputs.
- Handle errors.

## Anti-Patterns
- Do not expose dangerous functions.
- Do not trust outputs blindly.
- Do not skip validation.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
