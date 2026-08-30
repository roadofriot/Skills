# Tool Calling

## Description
Design and use tool-calling interfaces for LLM agents.

## When to Use
- Add a web search tool
- Add a file read tool

## When NOT to Use
- The model does not support tool calling
- The task needs no tools

## Workflow
1. Define the tool schema.
2. Register the tool with the model.
3. Call the tool when the model requests it.
4. Validate inputs and outputs.
5. Handle errors.

## Rules
- Validate all tool inputs.
- Make schemas explicit.
- Handle tool errors gracefully.

## Anti-Patterns
- Do not expose dangerous tools without authorization.
- Do not trust tool outputs blindly.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
