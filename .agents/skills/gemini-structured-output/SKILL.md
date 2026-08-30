# Gemini Structured Output

## Description
Use Gemini for structured JSON output with schemas.

## When to Use
- Get structured output from Gemini
- Build a JSON API

## When NOT to Use
- Structured output is not supported
- The task does not need JSON

## Workflow
1. Define the JSON schema.
2. Configure Gemini for structured output.
3. Validate the output.
4. Handle parse errors.
5. Test.

## Rules
- Define explicit schemas.
- Validate outputs.
- Handle parse errors.

## Anti-Patterns
- Do not trust raw outputs.
- Do not ignore parse errors.
- Do not use untyped JSON.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
